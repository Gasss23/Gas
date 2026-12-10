"""Mani alla voce, fetta F3 (2026-11-26, piano in reports/mani_voce_piano.md §3 e §4bis):
Gas sul Mac e la «cassetta delle lettere» delle richieste di sviluppo.

Tre cose, tutte col token DEDICATO delle richieste (`modules/sviluppo/richieste.py`):

1. `avviso_accodata`: il testo dell'avviso che parte SUBITO quando una richiesta viene
   accodata (al posto della firma a voce, rifiutata dall'operatore il 26/11): numero, titolo,
   e il comando per annullarla.
2. `annulla(numero)`: «annulla richiesta N» da Telegram. Chiude la issue con l'etichetta
   `annullata`, SOLO se è una issue aperta con l'etichetta `da-gas` nel repo privato.
   L'esecutore (F5) non tocca issue chiuse né `annullata`.
3. `controlla_esiti()`: ogni pochi minuti (dal loop del bot Telegram) legge i commenti nuovi
   del repo delle richieste e, per ogni commento ESITO valido (formato fisso di
   `modules/sviluppo/esiti.py`) scritto da un autore AMMESSO (`GAS_RICHIESTE_AUTORI`,
   elenco di login separati da virgole: senza elenco non legge niente) su una issue `da-gas`,
   manda all'operatore la frase di `frase_esito`. Ricorda, per ogni richiesta, la PR per cui
   la domanda di merge è stata fatta davvero (R-873MV-1: F4 accetterà «mergia N» solo per
   quella). Stato in `.gas_richieste_esiti.json` (0600): commenti già visti, ultimo controllo,
   domande aperte.

Fail-safe §9: nessuna eccezione esce; ogni errore è un testo «Operazione negata: …» o un
controllo saltato, scritto in gas_debug.log (mai il token). Un commento scartato si scrive nel
log (cosmetica 5 di #409).

Regola per l'esecutore (F5, bot #412 V-1): un ESITO è sempre un commento NUOVO. Un commento già
letto e poi modificato non viene riletto. Consegna: al più una volta (lo stato si scrive prima
dell'invio).
"""
from __future__ import annotations

import json
import logging
import os
import re
import secrets
import threading
import time
from datetime import datetime, timedelta, timezone
from pathlib import Path
from typing import Any, Callable, Dict, List, Optional, Tuple

from modules.sviluppo import esiti
from modules.sviluppo.richieste import API, ETICHETTA, Http, _REPO_RE, _http, _token

log = logging.getLogger(__name__)

ETICHETTA_ANNULLATA = "annullata"
STATO_FILENAME = ".gas_richieste_esiti.json"
VISTI_MAX = 1000            # id di commenti ricordati
PAGINA = 100                # commenti letti per controllo (per_page dell'API)
MARGINE_S = 120             # «since» un po' indietro: orologi diversi, commenti in ritardo
INTERVALLO_MIN_DEFAULT = 5  # GAS_RICHIESTE_CONTROLLO_MIN
ATTESA_ESECUTORE_MIN = 30   # finestra per annullare prima che l'esecutore parta (F5)
# login GitHub, anche di una GitHub App («nome[bot]», per F5: R-879MV-5)
_LOGIN_RE = re.compile(r"^[A-Za-z0-9](?:[A-Za-z0-9-]{0,38})(?:\[bot\])?$")
_ISO_RE = re.compile(r"^[0-9]{4}-[0-9]{2}-[0-9]{2}T[0-9]{2}:[0-9]{2}:[0-9]{2}Z$")
ESITI_PER_CONTROLLO = 5       # avvisi di esito al massimo per controllo (R-879MV-2)
ESITI_GIORNO_DEFAULT = 20     # GAS_RICHIESTE_ESITI_GIORNO
SOSPESI_MAX = 20              # esiti di autori non (ancora) ammessi, riprovati
PAGINE_MAX = 50               # pagine lette con lo stesso «since» (5000 commenti) prima di ripartire
_AVVISATO_SENZA_AUTORI = False
LETTURE_MAX = 5               # esiti in attesa di essere detti a voce
LETTURE_ORE = 24              # oltre, non si dicono più a voce (restano su Telegram)
LETTI_PER_TURNO = 2           # esiti detti a voce in un turno
# R-884MV-1: i «già detti a voce» stanno in un file a parte, scritto SOLO dal server voce;
# .gas_richieste_esiti.json lo scrive SOLO il thread del bot. Un file, uno scrittore: niente
# corse fra i due processi (che riporterebbero indietro visti, domande o letture).
LETTI_FILENAME = ".gas_richieste_letti_voce.json"
LETTI_MEMORIA = 100           # id ricordati come già detti
# «annulla richiesta 12», «annulla la richiesta #12»: frase intera, solo ASCII (come «mergia N»)
# Bot #414 V-2: «annulla richiesta» senza un numero in cifre (es. detto in lettere): risposta
# chiara invece di un turno del modello che potrebbe dire di aver annullato
# R-886MV-1: solo «annulla (la) richiesta (numero) <una o due parole>» senza cifre, così
# «annulla la richiesta di ferie per domani» va al modello come una frase normale
_ANNULLA_SENZA_NUMERO_RE = re.compile(
    r"^\s*annulla\s+(?:la\s+)?richiesta(?:\s+numero)?(?:\s+[a-z]+){0,2}\s*[.!]?\s*$",
    re.IGNORECASE | re.ASCII)
_PAROLE_NON_NUMERO = frozenset({"di", "che", "per", "del", "della", "a", "da", "su", "in", "con"})
_ANNULLA_RE = re.compile(r"^\s*annulla\s+(?:la\s+)?richiesta\s+(?:numero\s+|n\.\s*)?#?([1-9][0-9]{0,6})\s*[.!]?\s*$",
                         re.IGNORECASE | re.ASCII)

Invia = Callable[[str], Tuple[bool, str]]


# ---------------------------------------------------------------- configurazione

def _repo() -> Optional[str]:
    repo = (os.environ.get("GAS_RICHIESTE_REPO") or "").strip()
    return repo if _REPO_RE.fullmatch(repo) else None


def autori_ammessi() -> frozenset:
    """Login GitHub da cui si accettano gli ESITO (minuscoli). Vuoto = nessuno (fail-closed)."""
    grezzo = os.environ.get("GAS_RICHIESTE_AUTORI") or ""
    return frozenset(x.strip().lower() for x in grezzo.split(",")
                     if _LOGIN_RE.fullmatch(x.strip()))


def intervallo_s() -> float:
    try:
        minuti = float(os.environ.get("GAS_RICHIESTE_CONTROLLO_MIN", INTERVALLO_MIN_DEFAULT))
    except ValueError:
        minuti = INTERVALLO_MIN_DEFAULT
    if not (minuti == minuti) or minuti < 1:  # NaN o troppo spesso
        minuti = INTERVALLO_MIN_DEFAULT
    return min(minuti, 24 * 60) * 60


# ---------------------------------------------------------------- 1. avviso alla creazione

def avviso_accodata(numero: int, titolo: Any, da_voce: bool) -> str:
    """Il testo dell'avviso subito dopo la creazione della issue (§4bis del piano)."""
    origine = "Arrivata a voce." if da_voce else "Arrivata da Telegram o dal terminale."
    return (f"📨 Richiesta di sviluppo #{int(numero)} accodata: «{esiti._citato(titolo, 120)}». "
            f"{origine} L'esecutore non la prende prima di {ATTESA_ESECUTORE_MIN} minuti. "
            f"Se non è tua, scrivimi o dimmi «annulla richiesta {int(numero)}».")


# ---------------------------------------------------------------- 2. annullo

def comando_annulla(testo: Any) -> Optional[int]:
    """«annulla richiesta N» → N; altro → None. Solo frasi intere e corte."""
    try:
        if not isinstance(testo, str) or len(testo) > 60:
            return None
        m = _ANNULLA_RE.match(testo)
        return int(m.group(1)) if m else None
    except Exception:  # §9
        return None


def _privato(repo: str, token: str, http: Http) -> Optional[str]:
    """None se il repo è privato e raggiungibile, altrimenti il motivo (fail-closed)."""
    codice, info = http("GET", f"{API}/repos/{repo}", token, None)
    if codice != 200 or not isinstance(info, dict):
        return f"repo delle richieste non raggiungibile (HTTP {codice})"
    if info.get("private") is not True:
        return "il repo delle richieste non è PRIVATO"
    return None


def _etichette(issue: Dict[str, Any]) -> List[str]:
    return [e.get("name") for e in issue.get("labels") or [] if isinstance(e, dict)]


def _issue_annullabile(numero: int, repo: str, token: str,
                       http: Http) -> Tuple[Optional[Dict[str, Any]], Optional[str]]:
    """(issue, None) se la #numero è una richiesta di Gas aperta; (issue, motivo) se è una
    richiesta di Gas già chiusa (G1: i «no» dell'annullo si scrivono lo stesso); altrimenti
    (None, motivo)."""
    codice, issue = http("GET", f"{API}/repos/{repo}/issues/{numero}", token, None)
    if codice != 200 or not isinstance(issue, dict):
        return None, f"Operazione negata: richiesta #{numero} non trovata (HTTP {codice})."
    if issue.get("pull_request") is not None or ETICHETTA not in _etichette(issue):
        return None, f"Operazione negata: la #{numero} non è una richiesta di sviluppo di Gas."
    if issue.get("state") != "open":
        return issue, f"La richiesta #{numero} era già chiusa: niente da annullare."
    return issue, None


def annulla(numero: Any, root: Path, http: Optional[Http] = None) -> str:
    """Chiude la richiesta #numero con l'etichetta `annullata`. Solo issue (non PR) aperte
    con l'etichetta `da-gas`, nel repo privato. Testo per l'operatore, mai eccezioni."""
    http = http or _http
    try:
        if isinstance(numero, bool) or not isinstance(numero, int) or not 0 < numero <= esiti.PR_MAX:
            return "Operazione negata: numero di richiesta non valido."
        repo, token = _repo(), _token()
        if not repo or not token:
            return "Operazione negata: repo o token delle richieste non configurati."
        motivo = _privato(repo, token, http)
        if motivo:
            return f"Operazione negata: {motivo}."
        issue, errore = _issue_annullabile(numero, repo, token, http)
        if issue is None:
            return errore
        # 4ª revisione di sicurezza #435 G1: un MERGIA già dato su questa richiesta tornerebbe
        # valido se qualcuno la riapre o toglie l'etichetta: prima di tutto un NO per ogni PR con
        # un MERGIA recente, registrato e ricontrollato come gli altri (F3); anche se è chiusa
        nota_no = _no_per_annullo(numero, repo, token, Path(root), http)
        if errore:
            return errore + nota_no
        codice, _ = http("POST", f"{API}/repos/{repo}/issues/{numero}/labels", token,
                         {"labels": [ETICHETTA_ANNULLATA]})
        if codice != 200:
            return (f"Operazione negata: etichetta «{ETICHETTA_ANNULLATA}» non messa "
                    f"(HTTP {codice}): la richiesta #{numero} NON è annullata.")
        codice, chiusa = http("PATCH", f"{API}/repos/{repo}/issues/{numero}", token,
                              {"state": "closed", "state_reason": "not_planned"})
        if codice != 200 or not isinstance(chiusa, dict) or chiusa.get("state") != "closed":
            # l'etichetta c'è già: l'esecutore la salta lo stesso, ma lo si dice
            return (f"Richiesta #{numero} segnata «{ETICHETTA_ANNULLATA}» ma non chiusa "
                    f"(HTTP {codice}): l'esecutore non la prende; chiudila a mano se vuoi."
                    + nota_no)
        return f"Richiesta #{numero} annullata: l'esecutore non la prenderà." + nota_no
    except Exception as e:  # §9
        log.warning("cassetta: annullo non riuscito (%s)", type(e).__name__)
        return "Operazione negata: annullo non riuscito (errore interno, dettagli nel log)."


def _no_per_annullo(numero: int, repo: str, token: str, root: Path, http: Http) -> str:
    """G1: «NO #pr» sulla richiesta per ogni PR con un MERGIA dato su di lei negli ultimi
    FIRMA_GIORNI + 1 giorni. Il testo da aggiungere alla risposta ("" se nessuno). Mai
    eccezioni."""
    try:
        from modules.sviluppo import firma
        limite = _iso(datetime.now(timezone.utc) - timedelta(days=firma.FIRMA_GIORNI + 1))
        prs: Dict[int, str] = {}
        for x in _comandi(root) or []:
            if (x.get("richiesta") == numero and x.get("azione") == "MERGIA"
                    and isinstance(x.get("pr"), int) and str(x.get("il")) >= limite):
                prs.setdefault(x["pr"], str(x.get("quando") or ""))
        scritti, falliti = [], []
        for pr, quando in sorted(prs.items()):
            codice, _ = _scrivi_no(numero, pr, quando, repo, token, root, http)
            (scritti if codice == 201 else falliti).append(f"#{pr}")
        nota = ""
        if scritti:
            nota += f" Ho scritto anche «no» per la PR {', '.join(scritti)}."
        if falliti:
            nota += (f" ATTENZIONE: il «no» per la PR {', '.join(falliti)} NON è scritto: "
                     "riprova l'annullo.")
        return nota
    except Exception as e:  # §9
        log.warning("cassetta: NO dell'annullo non scritti (%s)", type(e).__name__)
        return " ATTENZIONE: non so se i «no» per le PR già confermate sono scritti: riprova."


# ---------------------------------------------------------------- 3. lettura degli esiti

def _leggi_stato(root: Path) -> Dict[str, Any]:
    p = Path(root) / STATO_FILENAME
    try:
        d = json.loads(p.read_text(encoding="utf-8"))
        if isinstance(d, dict):
            return d
    except FileNotFoundError:
        pass
    except Exception as e:
        log.warning("cassetta: stato illeggibile (%s), riparto da adesso", type(e).__name__)
    return {}


def _scrivi_stato(root: Path, stato: Dict[str, Any]) -> bool:
    p = Path(root) / STATO_FILENAME
    tmp = p.with_suffix(f".tmp.{os.getpid()}.{secrets.token_hex(4)}")
    try:
        fd = os.open(tmp, os.O_WRONLY | os.O_CREAT | os.O_TRUNC, 0o600)
        with os.fdopen(fd, "w", encoding="utf-8") as f:
            json.dump(stato, f, ensure_ascii=False)
        os.replace(tmp, p)
        return True
    except Exception as e:
        log.warning("cassetta: stato non scritto (%s)", type(e).__name__)
        try:
            tmp.unlink()
        except Exception:
            pass
        return False


def _iso(t: datetime) -> str:
    return t.astimezone(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def _numero_issue(commento: Dict[str, Any], repo: str) -> Optional[int]:
    url = commento.get("issue_url")
    prefisso = f"{API}/repos/{repo}/issues/".lower()  # R-879MV-3: GitHub ignora le maiuscole
    if not isinstance(url, str) or not url.lower().startswith(prefisso):
        return None
    coda = url[len(prefisso):]
    return int(coda) if coda.isdigit() and 0 < int(coda) <= esiti.PR_MAX else None


def _invia_default(testo: str) -> Tuple[bool, str]:
    from modules.telegram import bot
    return bot.invia_notifica(testo)


def domanda_aperta(root: Path, numero_richiesta: int) -> Optional[int]:
    """La PR per cui Gas ha chiesto davvero «vuoi che la mergi?» sulla richiesta, o None.
    Per F4 (R-873MV-1). Mai eccezioni."""
    try:
        voce = (_leggi_stato(root).get("domande") or {}).get(str(int(numero_richiesta)))
        pr = voce.get("pr") if isinstance(voce, dict) else voce
        return pr if isinstance(pr, int) and not isinstance(pr, bool) else None
    except Exception:
        return None


def _tetto_giorno() -> int:
    """Avvisi di esito al giorno (GAS_RICHIESTE_ESITI_GIORNO, default 20, tetto 100)."""
    try:
        n = int(os.environ.get("GAS_RICHIESTE_ESITI_GIORNO", ESITI_GIORNO_DEFAULT))
    except ValueError:
        n = ESITI_GIORNO_DEFAULT
    return max(1, min(n, 100))


def _quando(c: Dict[str, Any]) -> Optional[str]:
    """La data più recente del commento (GitHub filtra «since» sulla modifica): R-879MV-4."""
    date = [c.get(k) for k in ("updated_at", "created_at")
            if isinstance(c.get(k), str) and _ISO_RE.fullmatch(c.get(k))]
    return max(date) if date else None


def controlla_esiti(root: Path, http: Optional[Http] = None, invia: Optional[Invia] = None,
                    adesso: Optional[datetime] = None) -> int:
    """Un controllo: legge i commenti nuovi e avvisa l'operatore per ogni ESITO valido.
    Ritorna quanti avvisi sono partiti. Mai eccezioni (§9).
    - R-879MV-2: al massimo ESITI_PER_CONTROLLO avvisi a controllo e _tetto_giorno() al giorno;
      oltre, i commenti restano per i controlli dopo (non si perdono).
    - R-879MV-3: un ESITO scartato per un motivo di CONFIGURAZIONE (autore non nell'elenco)
      non si perde: resta «in sospeso» (al massimo SOSPESI_MAX) e si riprova a ogni controllo,
      così aggiungere l'autore a GAS_RICHIESTE_AUTORI lo recupera.
    - R-879MV-4 e R-880MV-1: con la pagina piena «since» resta e si legge la pagina dopo; con
      la pagina non piena «since» avanza alla data più recente letta (meno un margine). Così la
      lettura non si blocca e niente si perde."""
    http = http or _http
    invia = invia or _invia_default
    global _AVVISATO_SENZA_AUTORI
    try:
        repo, token, ammessi = _repo(), _token(), autori_ammessi()
        if not repo or not token:
            return 0
        if not ammessi:
            if not _AVVISATO_SENZA_AUTORI:  # R-879MV-5: una volta per processo, non ogni 5 min
                log.warning("cassetta: GAS_RICHIESTE_AUTORI vuoto: nessun esito letto")
                _AVVISATO_SENZA_AUTORI = True
            return 0
        root = Path(root)
        motivo_repo = _privato(repo, token, http)  # ve #412 V-4: come annulla, fail-closed
        if motivo_repo:
            log.warning("cassetta: esiti non letti: %s", motivo_repo)
            return 0
        ora = adesso or datetime.now(timezone.utc)
        oggi = ora.date().isoformat()
        stato = _leggi_stato(root)
        # 3ª revisione di sicurezza #435 F3: i NO di Gas sono ancora sulle issue?
        _ricontrolla_no(root, repo, token, http, invia, stato, ora)
        visti: List[int] = [x for x in stato.get("visti") or [] if isinstance(x, int)]
        sospesi: List[int] = [x for x in stato.get("sospesi") or [] if isinstance(x, int)]
        domande: Dict[str, Any] = {k: v for k, v in (stato.get("domande") or {}).items()
                                   if isinstance(k, str) and isinstance(v, (int, dict))}
        uso = stato.get("uso") if isinstance(stato.get("uso"), dict) else {}
        n_oggi = uso.get("n") if uso.get("giorno") == oggi and isinstance(uso.get("n"), int) else 0
        since = stato.get("since")
        if not isinstance(since, str) or not _ISO_RE.fullmatch(since):
            # primo controllo: si parte da adesso, niente valanga di esiti vecchi
            stato.update(since=_iso(ora - timedelta(seconds=MARGINE_S)), visti=visti,
                         sospesi=sospesi, domande=domande)
            _scrivi_stato(root, stato)
            return 0
        pagina = stato.get("pagina")
        pagina = pagina if isinstance(pagina, int) and not isinstance(pagina, bool) and \
            1 <= pagina <= PAGINE_MAX else 1
        codice, commenti = http(
            "GET", f"{API}/repos/{repo}/issues/comments?sort=created&direction=asc"
                   f"&per_page={PAGINA}&page={pagina}&since={since}", token, None)
        if codice != 200 or not isinstance(commenti, list):
            log.warning("cassetta: commenti non letti (HTTP %s)", codice)
            return 0
        pagina_piena = len(commenti) >= PAGINA
        if pagina > 1:
            # R-881MV-1: un commento cancellato fra la lettura della pagina N e della N+1 sposta
            # tutto indietro di uno e il primo della N+1 finirebbe sulla N, già letta. Si
            # rilegge anche la pagina prima: i doppioni li scarta «visti».
            cp, pagina_prima = http(
                "GET", f"{API}/repos/{repo}/issues/comments?sort=created&direction=asc"
                       f"&per_page={PAGINA}&page={pagina - 1}&since={since}", token, None)
            if cp != 200 or not isinstance(pagina_prima, list):
                log.warning("cassetta: pagina precedente non riletta (HTTP %s)", cp)
                return 0
            commenti = pagina_prima + commenti
        # i sospesi si rileggono uno per uno (pochi): forse ora l'autore è ammesso
        da_vedere: List[Any] = []
        for cid in list(sospesi):
            cs, c = http("GET", f"{API}/repos/{repo}/issues/comments/{cid}", token, None)
            if cs == 200 and isinstance(c, dict):
                da_vedere.append(c)
            elif cs == 404:
                sospesi.remove(cid)  # commento cancellato
        da_vedere += commenti
        inviati = 0
        ultimo = since
        titoli: Dict[int, Optional[Tuple[str, bool, Dict[str, Any]]]] = {}
        firmate: Dict[int, Optional[bool]] = {}
        gia = set(visti)
        for c in da_vedere:
            if not isinstance(c, dict) or not isinstance(c.get("id"), int):
                continue
            cid = c["id"]
            quando = _quando(c)
            if quando and cid not in sospesi:
                ultimo = max(ultimo, quando)
            if cid in gia:
                continue
            corpo = c.get("body")
            if not (isinstance(corpo, str) and esiti.MARCA_ESITO in corpo):
                visti.append(cid); gia.add(cid)  # commento qualunque (anche i COMANDO di Gas)
                continue
            autore = str((c.get("user") or {}).get("login") or "").lower()
            numero = _numero_issue(c, repo)
            esito = esiti.leggi_esito(corpo)
            if numero is None or esito is None:
                log.warning("cassetta: commento %s scartato (%s)", cid,
                            "issue non riconosciuta" if numero is None else "formato non valido")
                visti.append(cid); gia.add(cid)
                if cid in sospesi:  # bot #412 V-1: uno scarto definitivo esce dai sospesi
                    sospesi.remove(cid)
                continue
            if autore not in ammessi:
                if cid not in sospesi:
                    log.warning("cassetta: esito %s di «%s», autore non in GAS_RICHIESTE_AUTORI: "
                                "in sospeso", cid, autore[:39])
                    sospesi.append(cid)
                continue
            if inviati >= ESITI_PER_CONTROLLO or n_oggi >= _tetto_giorno():
                log.warning("cassetta: tetto degli avvisi di esito raggiunto: il resto al prossimo "
                            "controllo")
                break
            if numero not in titoli:
                ci, issue = http("GET", f"{API}/repos/{repo}/issues/{numero}", token, None)
                titoli[numero] = ((str(issue.get("title") or ""),
                                   ETICHETTA in _etichette(issue)
                                   and issue.get("pull_request") is None, issue)
                                  if ci == 200 and isinstance(issue, dict)
                                  else ("", False, {}) if ci in (404, 410) else None)
            info = titoli[numero]
            if info is None:
                break  # errore transitorio (rete, 5xx, 403): si riprova al prossimo controllo
            # ve #412 V-2: issue sparita (404/410) = scarto definitivo, non blocca la fila
            titolo, nostra, dati_issue = info
            if not nostra:
                log.warning("cassetta: commento %s su #%s scartato (issue sparita o non da-gas)",
                            cid, numero)
                visti.append(cid); gia.add(cid)
                if cid in sospesi:
                    sospesi.remove(cid)
                continue
            # ve #412 V-1 (gravità media): PRIMA si scrive lo stato con il commento già visto, il
            # conto del giorno e la domanda nuova, POI si invia. Se lo stato non si scrive non si
            # invia niente: con il file non scrivibile niente avvisi ripetuti (al più una
            # consegna: un crash fra scrittura e invio perde l'avviso invece di duplicarlo).
            # bot #412 V-3 e R-882MV-1/2: la domanda ricordata cambia solo per un esito PIÙ
            # RECENTE; un esito senza domanda lascia una «lapide» con la data (pr None), così un
            # esito vecchio recuperato dopo non la riapre; e la domanda va nello stato insieme al
            # segno di visto, prima dell'invio.
            creato = c.get("created_at") if isinstance(c.get("created_at"), str) else ""
            voce = domande.get(str(numero))
            prec = voce.get("quando") if isinstance(voce, dict) else None
            vecchio = isinstance(prec, str) and bool(prec) and (not creato or creato < prec)
            domande_prima = dict(domande)
            # revisione di sicurezza #435 N-3: la domanda di merge solo se la richiesta porta la
            # RICHIESTA firmata di Gas valida; altrimenti l'avviso lo dice e non chiede niente
            firmata = True
            if esiti.propone_merge(esito):
                if numero not in firmate:
                    firmate[numero] = _richiesta_firmata(repo, token, numero, dati_issue, http)
                if firmate[numero] is None:
                    break  # errore transitorio: si riprova al prossimo controllo
                firmata = bool(firmate[numero])
            pr_domanda = esito["pr"] if esiti.propone_merge(esito) and firmata else None
            # 3ª revisione di sicurezza #435: niente domanda su una richiesta annullata o chiusa
            # (nota bassa) né per una PR già proposta da un'ALTRA richiesta con una domanda viva
            # (F2: un «no» potrebbe finire sulla richiesta sbagliata)
            niente = ""
            if pr_domanda is not None and not vecchio:
                if (ETICHETTA_ANNULLATA in _etichette(dati_issue)
                        or dati_issue.get("state", "open") != "open"):
                    pr_domanda, niente = None, "la richiesta è annullata o chiusa."
                else:
                    altre = [k for k, v in domande.items()
                             if k != str(numero) and isinstance(v, dict)
                             and v.get("pr") == pr_domanda and _domanda_fresca(v, ora)]
                    if altre:
                        pr_domanda = None
                        niente = (f"la PR #{esito['pr']} è già proposta dalla richiesta "
                                  f"#{altre[0]}: due richieste per la stessa PR non sono "
                                  "normali, guardale sulle issue.")
            # 4ª revisione di sicurezza #435 G2: Gas ricorda gli SHA interi avvisati per ogni
            # PR (DOMANDA_GIORNI). Un commit diverso da uno di prima → «VERSIONE NUOVA» in testa
            # all'avviso; stesse prime cifre ma SHA diverso (commit costruito apposta) → allarme
            # e niente domanda
            versioni = stato.get("versioni") if isinstance(stato.get("versioni"), dict) else {}
            sha_esito = esito.get("sha") if isinstance(esito.get("sha"), str) else ""
            nuova = False
            if esiti.propone_merge(esito) and sha_esito and not vecchio:
                altri = _altre_versioni(versioni, esito["pr"], sha_esito, ora)
                nuova = bool(altri)
                # H6: le prime 7 cifre uguali comprendono le 16 mostrate
                if any(a[:7] == sha_esito[:7] for a in altri):
                    pr_domanda = None
                    niente = (f"ATTENZIONE: questa versione della PR #{esito['pr']} ha le stesse "
                              "prime cifre di una versione diversa già avvisata (un commit "
                              "costruito apposta?). Non chiedo il merge: dillo a chi segue lo "
                              "sviluppo.")
                versioni = _con_versione(versioni, esito["pr"], sha_esito, ora)
            # F1: un codice NUOVO a ogni avviso con la domanda; il MERGIA vale solo con lui (G2:
            # mai uguale a uno dei codici di prima della stessa richiesta, che si ricordano per
            # dire «avviso vecchio» a chi li usa)
            vecchi = _codici_vecchi(voce)
            codice_nuovo = (_nuovo_codice(vecchi) if pr_domanda is not None and not vecchio
                            else "")
            # R-924MV-1: «c'era già un avviso di merge vivo e senza risposta su questa richiesta»
            # si porta dietro attraverso QUALUNQUE ESITO (lapide, «ferma», altra PR) finché
            # l'operatore non risponde: un ESITO in mezzo non lo azzera
            gia_vivo = _avviso_vivo(root, numero, voce)
            if not vecchio:
                # R-883MV-1: prima dell'invio solo la «lapide» (pr None); la PR si ricorda DOPO
                # l'invio riuscito, così un avviso mai partito non lascia una domanda fantasma
                domande[str(numero)] = {"pr": None, "quando": creato, "cambiata": gia_vivo,
                                        "codici_prima": vecchi}
            elif esiti.propone_merge(esito) and isinstance(voce, dict):
                # R-925MV-1: un ESITO vecchio recuperato dopo uno nuovo fa comunque un avviso con
                # la domanda: la domanda viva resta quella nuova, ma da qui vale solo con lo SHA
                domande[str(numero)] = dict(voce, cambiata=True)
            visti.append(cid); gia.add(cid)
            n_oggi += 1
            prima = {k: stato.get(k) for k in ("visti", "uso", "domande", "da_leggere",
                                               "versioni")}
            # F3b e bot #414 V-3: la frase corta a voce (solo parti fisse) entra nella stessa
            # scrittura prima dell'invio; se l'invio fallisce si toglie con il resto
            da_voce = [x for x in stato.get("da_leggere") or [] if isinstance(x, dict)]
            da_voce.append({"id": cid, "frase": frase_voce(numero, esito), "quando": _iso(ora)})
            stato["da_leggere"] = da_voce[-LETTURE_MAX:]
            stato["visti"] = visti[-VISTI_MAX:]
            stato["uso"] = {"giorno": oggi, "n": n_oggi}
            stato["domande"] = domande
            stato["versioni"] = versioni
            if not _scrivi_stato(root, stato):
                log.warning("cassetta: stato non scrivibile: esito %s NON avvisato (niente "
                            "ripetizioni)", cid)
                visti.pop(); gia.discard(cid); n_oggi -= 1
                domande.clear(); domande.update(domande_prima)
                stato.update(prima)
                return inviati
            # R-926MV-1: un ESITO vecchio non fa MAI la domanda di merge (nessuna domanda
            # viva senza risposta che si possa confondere con quella dell'ESITO nuovo)
            ok, motivo = invia(esiti.frase_esito(numero, titolo, esito, domanda=firmata,
                                                 superato=vecchio, codice=codice_nuovo,
                                                 niente_domanda=niente,
                                                 versione_nuova=nuova))
            if not ok:
                log.warning("cassetta: avviso dell'esito %s non partito (%s): riprovo", cid, motivo)
                visti.pop(); gia.discard(cid); n_oggi -= 1
                domande.clear(); domande.update(domande_prima)
                stato["da_leggere"] = prima.get("da_leggere") or []
                break  # in ordine: questo e i successivi al prossimo controllo
            inviati += 1
            if not vecchio and pr_domanda is not None:
                # bot #415 V-1: «chiesto» = quando Gas ha fatto la domanda (per la scadenza)
                # firma del 2/12: lo SHA della PR scritto nell'ESITO, che il COMANDO firma
                # revisione di sicurezza #435 V-5: anche l'id del commento ESITO, che il COMANDO
                # firma (l'esecutore lo accetta solo se risponde all'ULTIMO ESITO)
                # N-1: «cambiata» se c'era già una domanda viva per questa richiesta: due avvisi
                # per la stessa PR con versioni diverse; allora «mergia N» da solo non basta,
                # serve il codice casuale dell'ultimo avviso (F1; a voce niente MERGIA)
                cambiata = gia_vivo
                domande[str(numero)] = {"pr": pr_domanda, "quando": creato, "chiesto": _iso(ora),
                                        "sha": esito.get("sha"), "esito_id": cid,
                                        "cambiata": cambiata, "codice": codice_nuovo,
                                        "codici_prima": vecchi}
                # bot #415 V-4: la domanda va su disco SUBITO dopo l'invio riuscito, non solo alla
                # fine del controllo (un'uscita anticipata non la perde)
                stato["domande"] = domande
                if not _scrivi_stato(root, stato):
                    log.warning("cassetta: domanda di merge per #%s non salvata ora: riprovo "
                                "alla fine", numero)
            if cid in sospesi:
                sospesi.remove(cid)
        else:
            # pagina letta tutta (R-879MV-4, R-880MV-1). L'API filtra su updated_at e ordina per
            # created_at: con la pagina piena «since» NON si tocca e la prossima volta si legge
            # la pagina dopo (un commento vecchio modificato di recente non fa saltare niente);
            # con la pagina non piena si è visto tutto da «since»: si avanza alla data più
            # recente letta, meno il margine, e si torna alla pagina 1.
            if pagina_piena and pagina < PAGINE_MAX:
                stato["pagina"] = pagina + 1
            else:
                if pagina_piena:
                    log.warning("cassetta: più di %s pagine di commenti nuovi: riparto da adesso",
                                PAGINE_MAX)
                    ultimo = max(ultimo, _iso(ora))
                stato["pagina"] = 1
                if ultimo != since:
                    try:
                        t = datetime.strptime(ultimo, "%Y-%m-%dT%H:%M:%SZ").replace(
                            tzinfo=timezone.utc)
                        stato["since"] = _iso(min(t, ora) - timedelta(seconds=MARGINE_S))
                    except ValueError:
                        pass
        stato["visti"] = visti[-VISTI_MAX:]
        if len(sospesi) > SOSPESI_MAX:  # ve #412 V-3: il taglio lascia traccia
            log.warning("cassetta: %s esiti in sospeso scartati (oltre %s)",
                        len(sospesi) - SOSPESI_MAX, SOSPESI_MAX)
        stato["sospesi"] = sospesi[-SOSPESI_MAX:]
        stato["domande"] = _domande_potate(domande)
        stato["uso"] = {"giorno": oggi, "n": n_oggi}
        _scrivi_stato(root, stato)
        return inviati
    except Exception as e:  # §9
        log.warning("cassetta: controllo degli esiti non riuscito (%s)", type(e).__name__)
        return 0


DOMANDE_MAX = 1000  # richieste ricordate (lapidi comprese), le più recenti. R-899MV-1: oltre
#                    il massimo vivo, 100 esiti al giorno × DOMANDA_GIORNI (7) = 700


RIPROVA_NO_MIN = 10      # G3, R-930MV-1: dopo una riscrittura fallita si riprova fra 10 minuti


def coppie_da_difendere(dati: List[Dict[str, Any]], ora: datetime) -> Dict[Tuple[int, int], Dict[str, Any]]:
    """5ª revisione di sicurezza #435 H1: le coppie (richiesta, PR) con un NO (con l'id del
    commento) e un MERGIA nel registro degli ultimi FIRMA_GIORNI + 1 giorni (senza un MERGIA
    firmato un NO non ha niente da fermare). Per ogni coppia il NO più recente: è quello che Gas
    ricontrolla. Si conta per coppia e non per riga, così tanti «no» su altre PR non fanno
    uscire dal controllo quello giusto. R-933MV-1: anche se dopo il NO è arrivato un MERGIA
    nuovo (l'operatore ci ha ripensato su un esito nuovo) il NO si difende: chi cancella
    l'ESITO nuovo e il NO farebbe tornare valido il MERGIA vecchio; riscrivere il NO al più
    blocca il merge (il lato sicuro). Mai eccezioni."""
    from modules.sviluppo import firma
    limite = _iso(ora - timedelta(days=firma.FIRMA_GIORNI + 1))
    ultimo_no: Dict[Tuple[int, int], Dict[str, Any]] = {}
    con_mergia = set()
    for x in dati:
        n, pr = x.get("richiesta"), x.get("pr")
        if (not isinstance(n, int) or isinstance(n, bool) or not isinstance(pr, int)
                or isinstance(pr, bool) or str(x.get("il")) < limite):
            continue
        if x.get("azione") == "MERGIA":
            con_mergia.add((n, pr))
        if (x.get("azione") == "NO" and isinstance(x.get("id"), int)
                and not isinstance(x.get("id"), bool)):
            ultimo_no[(n, pr)] = x  # il registro è in ordine di scrittura
    return {k: v for k, v in ultimo_no.items() if k in con_mergia}


COPPIE_MAX = 50  # H1: coppie (richiesta, PR) ricontrollate per giro; oltre, un avviso
AVVISO_NO_MIN = 60  # H4: al massimo un avviso all'ora per coppia (la riscrittura resta a ogni giro)
# H3: tetti in memoria del processo, che valgono anche quando lo stato non si salva
_MEMORIA_NO: Dict[str, Dict[str, Any]] = {"tentati": {}, "avvisi": {}, "riscritti": {}}


def _recente(quando: Any, ora: datetime, minuti: int) -> bool:
    return bool(quando) and str(quando) > _iso(ora - timedelta(minutes=minuti))


def _ricontrolla_no(root: Path, repo: str, token: str, http: Http, invia: Invia,
                    stato: Dict[str, Any], ora: datetime) -> None:
    """3ª revisione di sicurezza #435 F3: un NO cancellato o modificato (R-928MV-1) farebbe
    tornare valido un MERGIA firmato prima. A ogni controllo Gas guarda, per ogni coppia
    (richiesta, PR) di `coppie_da_difendere` (H1), che il suo NO sia ancora sulla issue e ancora
    un «NO #pr»; se manca o è cambiato lo riscrive (un NO, anche senza firma, ferma e basta).
    Il tentativo si salva prima e, se fallisce, si riprova dopo RIPROVA_NO_MIN (G3, R-930MV-1);
    se lo stato non si salva si riscrive lo stesso, col tetto tenuto in memoria del processo,
    e l'operatore lo sa (H3). Avvisi: al massimo uno all'ora per coppia (H4). Gli id dei NO
    riscritti stanno nello stato degli esiti (`no_riscritti`), che scrive solo questo thread.
    Mai eccezioni."""
    try:
        from modules.sviluppo import firma
        coppie = coppie_da_difendere(_comandi(root) or [], ora)
        riscritti = stato.get("no_riscritti") if isinstance(stato.get("no_riscritti"), dict) else {}
        # R-933MV-2: i NO riscritti anche in memoria, così con lo stato non scrivibile un NO
        # cancellato una volta non si riscrive di nuovo a ogni giro. R-934MV-1: vince la
        # memoria, che questo thread scrive sempre dopo lo stato (è la più nuova)
        mem_r = _MEMORIA_NO.setdefault("riscritti", {})
        riscritti = {**riscritti, **mem_r}
        tentati = stato.get("no_tentati") if isinstance(stato.get("no_tentati"), dict) else {}
        avvisi = stato.get("no_avvisi") if isinstance(stato.get("no_avvisi"), dict) else {}
        mem_t, mem_a = _MEMORIA_NO["tentati"], _MEMORIA_NO["avvisi"]
        vecchio = _iso(ora - timedelta(days=firma.FIRMA_GIORNI + 1))

        def avvisa(chiave: str, testo: str) -> bool:
            if _recente(avvisi.get(chiave), ora, AVVISO_NO_MIN) or \
                    _recente(mem_a.get(chiave), ora, AVVISO_NO_MIN):
                return False
            avvisi[chiave] = mem_a[chiave] = _iso(ora)
            invia(testo)
            return True

        cambiato = False
        elenco = sorted(coppie.items(), key=lambda kv: str(kv[1].get("il")))
        if len(elenco) > COPPIE_MAX:
            cambiato |= avvisa("troppi", f"Attenzione: hai detto «no» a più di {COPPIE_MAX} PR "
                               "negli ultimi giorni e non riesco a ricontrollarli tutti: per "
                               "fermare davvero una richiesta scrivimi «annulla richiesta N».")
        stato_ok = True
        for (numero, pr), x in elenco[-COPPIE_MAX:]:
            attuale = riscritti.get(str(x["id"]), x["id"])
            if not isinstance(attuale, int):
                continue
            ci, letto = http("GET", f"{API}/repos/{repo}/issues/comments/{attuale}", token, None)
            # R-928MV-1: cancellarlo o modificarlo in un testo che non è più un NO per quella
            # PR è lo stesso attacco; si riscrive in tutti e due i casi
            if ci == 200 and isinstance(letto, dict) and _e_il_no(letto.get("body"), pr):
                continue
            if ci != 404 and ci != 200:
                continue  # errore transitorio: si riguarda al prossimo controllo
            # G3 e R-930MV-1: il tetto vale per il commento che si controlla ADESSO e solo per
            # RIPROVA_NO_MIN dopo un tentativo; H3: anche in memoria, se lo stato non si salva
            if _recente(tentati.get(str(attuale)), ora, RIPROVA_NO_MIN) or \
                    _recente(mem_t.get(str(attuale)), ora, RIPROVA_NO_MIN):
                continue
            tentati[str(attuale)] = mem_t[str(attuale)] = _iso(ora)
            stato["no_tentati"] = {k: v for k, v in tentati.items() if str(v) >= vecchio}
            if stato_ok and not _scrivi_stato(root, stato):
                stato_ok = False
                log.warning("cassetta: stato non scrivibile: i NO si riscrivono col tetto in "
                            "memoria")
                avvisa("stato", "Attenzione: non riesco a salvare lo stato della cassetta (disco "
                       "pieno o permessi?): i tuoi «no» li controllo e riscrivo lo stesso, ma "
                       "se riavvio Gas posso perderne traccia. Controlla il Mac.")
            cp, nuovo = http("POST", f"{API}/repos/{repo}/issues/{numero}/comments", token,
                             {"body": esiti.scrivi_comando("NO", pr)})
            chiave = f"{numero}:{pr}"
            if cp == 201 and isinstance(nuovo, dict) and isinstance(nuovo.get("id"), int):
                riscritti[str(x["id"])] = mem_r[str(x["id"])] = nuovo["id"]
                cambiato = True
                log.warning("cassetta: NO per #%s cancellato o modificato e riscritto", numero)
                avvisa(chiave, f"Attenzione: qualcuno ha cancellato o modificato il tuo «no {pr}» "
                       f"sulla richiesta #{numero}. L'ho riscritto, così la PR non si mergia. Se "
                       "non sei stato tu, dillo a chi segue lo sviluppo.")
            else:
                log.warning("cassetta: NO per #%s cancellato o modificato e NON riscritto "
                            "(HTTP %s)", numero, cp)
                cambiato |= avvisa(chiave, f"Attenzione: qualcuno ha cancellato o modificato il "
                                   f"tuo «no {pr}» sulla richiesta #{numero} e non riesco a "
                                   f"riscriverlo: per fermarla scrivimi «annulla richiesta "
                                   f"{numero}».")
        if cambiato:
            stato["no_riscritti"] = riscritti
            stato["no_avvisi"] = {k: v for k, v in avvisi.items() if str(v) >= vecchio}
            _scrivi_stato(root, stato)
    except Exception as e:  # §9
        log.warning("cassetta: NO non ricontrollati (%s)", type(e).__name__)


VERSIONI_PER_PR = 100  # SHA ricordati per PR (G2; H6: 100)
VERSIONI_GIORNI = 30   # H6: gli SHA avvisati si ricordano 30 giorni (allarme e «VERSIONE NUOVA»)


def _altre_versioni(versioni: Dict[str, Any], pr: Any, sha: str, ora: datetime,
                    giorni: int = VERSIONI_GIORNI) -> List[str]:
    """G2: gli SHA interi diversi da `sha` avvisati per la PR negli ultimi `giorni` (H6: 30
    per l'allarme e la «VERSIONE NUOVA»; DOMANDA_GIORNI per il «sì» a voce)."""
    limite = ora - timedelta(days=giorni)
    altri = []
    for v in versioni.get(str(pr)) or []:
        try:
            il = datetime.strptime(str(v.get("il")), "%Y-%m-%dT%H:%M:%SZ").replace(
                tzinfo=timezone.utc)
        except (ValueError, AttributeError):
            continue
        if il >= limite and isinstance(v.get("sha"), str) and v["sha"] != sha:
            altri.append(v["sha"])
    return altri


def _con_versione(versioni: Dict[str, Any], pr: Any, sha: str, ora: datetime) -> Dict[str, Any]:
    """G2: le versioni con `sha` aggiunto per la PR (le più recenti, VERSIONI_PER_PR); le PR
    senza versioni recenti si dimenticano."""
    limite = _iso(ora - timedelta(days=VERSIONI_GIORNI + 1))
    nuove = {k: [v for v in (lst or []) if isinstance(v, dict) and str(v.get("il")) >= limite]
             for k, lst in versioni.items() if isinstance(lst, list)}
    lista = [v for v in nuove.get(str(pr), []) if v.get("sha") != sha]
    nuove[str(pr)] = (lista + [{"sha": sha, "il": _iso(ora)}])[-VERSIONI_PER_PR:]
    return {k: v for k, v in nuove.items() if v}


def _versioni_diverse(root: Path, pr: int, sha: Any) -> bool:
    """G2: True se negli ultimi DOMANDA_GIORNI Gas ha avvisato per la PR un commit diverso da
    `sha` (anche con la domanda già risposta). Nel dubbio True (fail-closed)."""
    try:
        versioni = _leggi_stato(Path(root)).get("versioni")
        versioni = versioni if isinstance(versioni, dict) else {}
        return bool(_altre_versioni(versioni, pr, str(sha), datetime.now(timezone.utc),
                                    DOMANDA_GIORNI))
    except Exception:  # §9
        return True


def _codici_vecchi(voce: Any) -> List[str]:
    """G2: i codici degli avvisi di prima della stessa richiesta (gli ultimi 10)."""
    if not isinstance(voce, dict):
        return []
    vecchi = [x for x in voce.get("codici_prima") or [] if isinstance(x, str)]
    if isinstance(voce.get("codice"), str) and voce["codice"]:
        vecchi.append(voce["codice"])
    return vecchi[-10:]


def _e_il_no(corpo: Any, pr: int) -> bool:
    """R-928MV-1: True se il corpo è ancora un COMANDO con la riga «NO #pr». Mai eccezioni."""
    try:
        return any(f"NO #{pr}" in (esiti._righe(corpo, marca) or [])
                   for marca in (esiti.MARCA_COMANDO, esiti.MARCA_COMANDO_FIRMATO))
    except Exception:  # §9
        return False


def _avviso_vivo(root: Path, numero: int, voce: Any) -> bool:
    """N-1 e R-924MV-1: True se sulla richiesta c'era già un avviso di merge vivo (una domanda
    con PR, oppure il segno «cambiata» portato da una voce precedente) e l'operatore non ha
    ancora risposto. Allora la domanda è «cambiata»: a voce niente MERGIA (l'operatore
    potrebbe rispondere a un avviso vecchio). Nel dubbio True (fail-closed)."""
    try:
        if not isinstance(voce, dict):
            return False
        vivo = ((isinstance(voce.get("pr"), int) and not isinstance(voce.get("pr"), bool))
                or voce.get("cambiata") is True)
        if not vivo:
            return False
        dati = _comandi(root)
        if dati is None:
            return True
        risposte = {(x.get("richiesta"), x.get("quando")) for x in dati}
        return (numero, voce.get("quando")) not in risposte
    except Exception:
        return True


def _richiesta_firmata(repo: str, token: str, numero: int, issue: Dict[str, Any],
                       http: Http) -> Optional[bool]:
    """N-3: True se la issue porta una RICHIESTA firmata di Gas valida per il titolo e il corpo
    di adesso; False se no (o senza chiave pubblica); None se i commenti non si leggono ora."""
    try:
        from modules.sviluppo import esecutore, firma
        chiave = firma.chiave_pubblica()
        if chiave is None or not isinstance(issue, dict):
            return False
        commenti: List[Any] = []
        for pagina in range(1, 4):
            ci, dati = http("GET", f"{API}/repos/{repo}/issues/{numero}/comments?per_page=100"
                                   f"&page={pagina}", token, None)
            if ci != 200 or not isinstance(dati, list):
                return None
            commenti += dati
            if len(dati) < 100:
                break
        # con login uguali per costruzione: qui conta solo la firma (l'autore non si filtra)
        ok, _ = esecutore.richiesta_firmata(issue, commenti, repo, chiave, "gas", "gas")
        return ok
    except Exception as e:  # §9
        log.warning("cassetta: firma della richiesta #%s non controllata (%s)", numero,
                    type(e).__name__)
        return None


def _domande_potate(domande: Dict[str, Any]) -> Dict[str, Any]:
    """Nota bassa del 29/11: le domande (anche scadute) restano come lapidi, che servono a non
    far riaprire una domanda da un esito vecchio; si tengono le DOMANDE_MAX più recenti per data
    dell'esito, così lo stato non cresce senza fine."""
    if len(domande) <= DOMANDE_MAX:
        return domande
    adesso = datetime.now(timezone.utc)

    def viva(v: Any) -> bool:
        # bot #418 V-1: una domanda ancora valida non si pota mai, qualunque sia la data
        # dell'esito (un esito vecchio recuperato dai sospesi apre una domanda fresca)
        return (isinstance(v, dict) and isinstance(v.get("pr"), int)
                and not isinstance(v.get("pr"), bool) and _domanda_fresca(v, adesso))

    def data(kv: Tuple[str, Any]) -> str:
        v = kv[1]
        if not isinstance(v, dict):
            return ""
        date = [x for x in (v.get("quando"), v.get("chiesto")) if isinstance(x, str)]
        return max(date) if date else ""
    vive = {k: v for k, v in domande.items() if viva(v)}
    altre = sorted(((k, v) for k, v in domande.items() if k not in vive), key=data)
    posto = max(0, DOMANDE_MAX - len(vive))
    return {**dict(altre[len(altre) - posto:] if posto else []), **vive}


class Cronometro:
    """Per il loop del bot: un controllo alla volta, al massimo ogni intervallo_s()."""

    def __init__(self) -> None:
        self.prossimo = 0.0
        self.in_corso = False

    def tocca(self, ora: Optional[float] = None) -> bool:
        ora = time.monotonic() if ora is None else ora
        if self.in_corso or ora < self.prossimo:
            return False
        self.prossimo = ora + intervallo_s()
        return True


_CRONO = Cronometro()


def controllo_in_sottofondo(root: Path,
                            lavoro: Optional[Callable[[Path], Any]] = None) -> bool:
    """Per il loop del bot Telegram: se è ora (e nessun controllo è in corso) lancia
    controlla_esiti in un thread demone, così una chiamata GitHub lenta non ferma il polling.
    Il thread fa SOLO rete GitHub + invia_notifica + il file di stato: niente update, firme o
    kernel. True se lanciato. Mai eccezioni (§9)."""
    try:
        if not _CRONO.tocca():
            return False
        _CRONO.in_corso = True
        fare = lavoro or controlla_esiti

        def _lavora() -> None:
            try:
                fare(Path(root))
            except Exception as e:  # §9
                log.warning("cassetta: controllo in sottofondo fallito (%s)", type(e).__name__)
            finally:
                _CRONO.in_corso = False

        threading.Thread(target=_lavora, name="esiti-richieste", daemon=True).start()
        return True
    except Exception as e:  # §9
        _CRONO.in_corso = False
        log.warning("cassetta: controllo non avviato (%s)", type(e).__name__)
        return False


# ---------------------------------------------------------------- F3b: esiti letti a voce

def frase_voce(numero: int, esito: Dict[str, Any]) -> str:
    """La frase CORTA da dire a voce: SOLO parti fisse (numero, stato, PR, controlli), MAI i testi
    liberi dell'esecutore (R-873MV-1: a voce le «» non si sentono, quindi niente testo che possa
    imitare una domanda). I dettagli stanno su Telegram."""
    try:
        n = int(numero)
        stato = esito.get("esito")
        pr = esito.get("pr")
        pr_txt = f", PR {pr}" if isinstance(pr, int) and not isinstance(pr, bool) else ""
        if stato == "pronta":
            if esiti.propone_merge(esito):
                coda = (f"CI verde, bot {str(esito.get('bot')).lower()}: ti ho chiesto su Telegram "
                        "se mergiarla")
            else:
                coda = "ma non è pronta per il merge, i dettagli sono su Telegram"
            return f"La richiesta di sviluppo numero {n} è fatta{pr_txt}, {coda}."
        if stato == "fallita":
            return f"La richiesta di sviluppo numero {n} non è riuscita{pr_txt}. Dettagli su Telegram."
        if stato == "mergiata":
            return f"La richiesta di sviluppo numero {n} è mergiata{pr_txt}."
        return f"Sulla richiesta di sviluppo numero {n} l'esecutore si è fermato: serve te. Dettagli su Telegram."
    except Exception:  # §9
        return "C'è un esito nuovo di una richiesta di sviluppo: dettagli su Telegram."


def _letti_voce(root: Path) -> List[int]:
    try:
        d = json.loads((Path(root) / LETTI_FILENAME).read_text(encoding="utf-8"))
        return [x for x in d.get("letti") or [] if isinstance(x, int)] if isinstance(d, dict) else []
    except FileNotFoundError:
        return []
    except Exception as e:
        log.warning("cassetta: letti a voce illeggibili (%s)", type(e).__name__)
        return []


def da_leggere_voce(root: Path, adesso: Optional[datetime] = None) -> List[Dict[str, Any]]:
    """Gli esiti non ancora detti a voce, delle ultime LETTURE_ORE, i più vecchi prima, al massimo
    LETTI_PER_TURNO. Legge lo stato del bot e il file dei letti (solo lettura). Mai eccezioni."""
    try:
        ora = adesso or datetime.now(timezone.utc)
        limite = _iso(ora - timedelta(hours=LETTURE_ORE))
        letti = set(_letti_voce(root))
        voci = [x for x in _leggi_stato(Path(root)).get("da_leggere") or []
                if isinstance(x, dict) and isinstance(x.get("id"), int)
                and isinstance(x.get("frase"), str) and isinstance(x.get("quando"), str)
                and x["quando"] >= limite and x["id"] not in letti]
        return voci[:LETTI_PER_TURNO]
    except Exception as e:
        log.warning("cassetta: esiti da leggere a voce non letti (%s)", type(e).__name__)
        return []


def segna_letti_voce(root: Path, voci: List[Dict[str, Any]]) -> None:
    """Segna come detti a voce gli esiti appena consegnati, nel file a parte (R-884MV-1: mai
    nello stato del bot). Mai eccezioni."""
    try:
        ids = [x.get("id") for x in voci if isinstance(x, dict) and isinstance(x.get("id"), int)]
        if not ids:
            return
        letti = _letti_voce(root)
        letti += [i for i in ids if i not in letti]
        p = Path(root) / LETTI_FILENAME
        tmp = p.with_suffix(f".tmp.{os.getpid()}.{secrets.token_hex(4)}")
        fd = os.open(tmp, os.O_WRONLY | os.O_CREAT | os.O_TRUNC, 0o600)
        with os.fdopen(fd, "w", encoding="utf-8") as f:
            json.dump({"letti": letti[-LETTI_MEMORIA:]}, f)
        os.replace(tmp, p)
    except Exception as e:
        log.warning("cassetta: segno di lettura a voce non scritto (%s)", type(e).__name__)


def annulla_parlato(testo: Any, root: Path) -> Optional[str]:
    """F3b: «annulla richiesta N» detto a voce (microfono del Mac o vocale Telegram). None se
    la frase non è il comando; altrimenti il testo da dire o scrivere. Mai eccezioni."""
    try:
        numero = comando_annulla(testo)
        if numero is None:
            if (isinstance(testo, str) and len(testo) <= 60
                    and _ANNULLA_SENZA_NUMERO_RE.match(testo)
                    and not (set(testo.lower().split()) & _PAROLE_NON_NUMERO)):
                return ("Per annullare una richiesta di sviluppo mi serve il numero in cifre: "
                        "«annulla richiesta 12». Lo trovi nell'avviso su Telegram.")
            return None
        return annulla(numero, Path(root))
    except Exception as e:  # §9
        log.warning("cassetta: annullo a voce non riuscito (%s)", type(e).__name__)
        return "Operazione negata: annullo non riuscito (errore interno, dettagli nel log)."


# ------------------------------------------- annullo a voce CON conferma (decisione del 29/11)

CONFERMA_S = 60  # il «sì» vale solo nel turno successivo ed entro 60 secondi
_SI_RE = re.compile(r"^\s*(?:s[iìí]|s[iìí],?\s+confermo|confermo)\s*[.!]?\s*$", re.IGNORECASE)


class Conferme:
    """Le domande «confermi l'annullo?» in attesa, una per canale («mac», «tg:<chat>»).
    In memoria (un riavvio le dimentica: fail-closed). Thread-safe."""

    def __init__(self) -> None:
        self._dati: Dict[str, Tuple[int, float, Any]] = {}
        self._lock = threading.Lock()

    def metti(self, canale: str, numero: Any, ora: Optional[float] = None,
              mittente: Any = None) -> None:
        """`numero`: il numero della richiesta da annullare (int) oppure, per il merge a voce
        (revisione di sicurezza #435 V-7), la tupla ("merge", testo del comando)."""
        ora = time.monotonic() if ora is None else ora
        with self._lock:
            self._dati[canale] = (numero, ora + CONFERMA_S, mittente)

    def togli(self, canale: str, ora: Optional[float] = None,
              mittente: Any = None) -> Any:
        """Toglie la domanda del canale; il valore messo se era ancora valida e il mittente è lo
        stesso che l'ha aperta (R-894MV-1: in una chat di gruppo un altro ammesso non conferma),
        altrimenti None."""
        ora = time.monotonic() if ora is None else ora
        with self._lock:
            voce = self._dati.pop(canale, None)
        if voce is None or ora > voce[1] or voce[2] != mittente:
            return None
        return voce[0]

    def in_attesa(self, canale: str) -> bool:
        with self._lock:
            return canale in self._dati


CONFERME = Conferme()


def e_si(testo: Any) -> bool:
    return isinstance(testo, str) and len(testo) <= 30 and bool(_SI_RE.match(testo))


def conferma_annullo(testo: Any, root: Path, canale: str, http: Optional[Http] = None,
                     ora: Optional[float] = None, mittente: Any = None) -> Optional[str]:
    """Da chiamare a OGNI turno del canale, da un mittente fidato: consuma la domanda in attesa
    (vale solo il turno successivo). Se era valida (entro CONFERMA_S) e il testo è «sì», annulla
    e dà il testo da dire; altrimenti None (la domanda è caduta, il turno prosegue). Mai eccezioni."""
    try:
        numero = CONFERME.togli(canale, ora, mittente)
        if numero is None:
            return None
        if not e_si(testo):
            log.info("cassetta: %s non confermato (risposta diversa da «sì»)",
                     "merge" if isinstance(numero, tuple) else f"annullo di #{numero}")
            return None
        if isinstance(numero, tuple):  # V-7: «mergia N» / «no N» detto a voce e confermato
            # N-1: vale solo per la versione della domanda (sha e id dell'ESITO di allora)
            atteso = (numero[2], numero[3]) if len(numero) == 4 else (None, None)
            return rispondi_merge(numero[1], Path(root), http, atteso=atteso)
        if isinstance(numero, bool) or not isinstance(numero, int):
            return None
        return annulla(numero, Path(root), http)
    except Exception as e:  # §9
        log.warning("cassetta: conferma dell'annullo non riuscita (%s)", type(e).__name__)
        return "Operazione negata: annullo non riuscito (errore interno, dettagli nel log)."


def annulla_a_voce(testo: Any, root: Path, canale: str, http: Optional[Http] = None,
                   ora: Optional[float] = None, mittente: Any = None) -> Optional[str]:
    """Decisione del 29/11: a voce (microfono del Mac, vocale Telegram) «annulla richiesta N»
    NON annulla subito: Gas ripete numero e titolo e chiede «sì» entro CONFERMA_S nel turno
    successivo (`conferma_annullo`). A testo su Telegram resta `annulla_parlato` (subito).
    None se la frase non è il comando. Mai eccezioni."""
    http = http or _http
    try:
        numero = comando_annulla(testo)
        if numero is None:
            return annulla_parlato(testo, Path(root))  # solo l'aiuto «mi serve il numero»
        repo, token = _repo(), _token()
        if not repo or not token:
            return "Operazione negata: repo o token delle richieste non configurati."
        motivo = _privato(repo, token, http)
        if motivo:
            return f"Operazione negata: {motivo}."
        issue, errore = _issue_annullabile(numero, repo, token, http)
        if issue is None:  # G1: anche una richiesta già chiusa (l'annullo scrive i «no»)
            return errore
        CONFERME.metti(canale, numero, ora, mittente)
        return (f"Vuoi annullare la richiesta {numero}, «{esiti._citato(issue.get('title'), 80)}»? "
                f"Dimmi «sì» entro un minuto; qualsiasi altra risposta la lascia com'è.")
    except Exception as e:  # §9
        log.warning("cassetta: domanda di annullo a voce non riuscita (%s)", type(e).__name__)
        return "Operazione negata: annullo non riuscito (errore interno, dettagli nel log)."


# ---------------------------------------------------------------- F4: «mergia N» / «no N»

COMANDI_FILENAME = ".gas_richieste_comandi.json"  # scritto SOLO dal bot Telegram (thread principale)
COMANDI_MAX = 200
DOMANDA_GIORNI = 7  # bot #415 V-1: dopo 7 giorni la domanda di merge scade (si rifà con un esito nuovo)
RISPOSTA_SOLO_TELEGRAM = ("Il merge me lo confermi su Telegram: scrivimi «mergia N» o «no N». "
                          "A voce dal Mac non lo prendo.")


def _comandi(root: Path) -> Optional[List[Dict[str, Any]]]:
    """I comandi già dati; [] se il file non c'è; None se c'è ma non si legge (R-888MV-2: allora
    nessun comando nuovo, così «una volta sola» non salta)."""
    try:
        d = json.loads((Path(root) / COMANDI_FILENAME).read_text(encoding="utf-8"))
        if not isinstance(d, dict) or not isinstance(d.get("dati", []), list):
            return None
        return [x for x in d.get("dati") or [] if isinstance(x, dict)]
    except FileNotFoundError:
        return []
    except Exception as e:
        log.warning("cassetta: comandi illeggibili (%s)", type(e).__name__)
        return None


def _scrivi_comandi(root: Path, dati: List[Dict[str, Any]]) -> bool:
    p = Path(root) / COMANDI_FILENAME
    tmp = p.with_suffix(f".tmp.{os.getpid()}.{secrets.token_hex(4)}")
    try:
        fd = os.open(tmp, os.O_WRONLY | os.O_CREAT | os.O_TRUNC, 0o600)
        with os.fdopen(fd, "w", encoding="utf-8") as f:
            json.dump({"dati": dati[-COMANDI_MAX:]}, f, ensure_ascii=False)
        os.replace(tmp, p)
        return True
    except Exception as e:
        log.warning("cassetta: comandi non scritti (%s)", type(e).__name__)
        try:
            tmp.unlink()
        except Exception:
            pass
        return False


def _domanda_fresca(v: Dict[str, Any], adesso: datetime) -> bool:
    """bot #415 V-1: la domanda vale solo per DOMANDA_GIORNI dal momento in cui Gas l'ha fatta.
    Senza data leggibile, o con una data nel futuro, non vale (fail-closed)."""
    try:
        t = datetime.strptime(str(v.get("chiesto")), "%Y-%m-%dT%H:%M:%SZ").replace(
            tzinfo=timezone.utc)
    except ValueError:
        return False
    return timedelta(minutes=-5) <= adesso - t <= timedelta(days=DOMANDA_GIORNI)


def richieste_della_pr(root: Path, pr: int, adesso: Optional[datetime] = None,
                       per_no: bool = False) -> List[Tuple[int, str]]:
    """TUTTE le richieste (numero, quando) per cui Gas ha chiesto davvero il merge della PR
    `pr` e che non hanno già avuto risposta (per un NO: un NO, N-4). 3ª revisione di sicurezza
    #435: F2, più richieste possono avere una domanda per la stessa PR (un NO va su tutte, un
    MERGIA è ambiguo); F4, per un NO la domanda non scade (un NO è sempre sicuro, il MERGIA
    firmato vale FIRMA_GIORNI dalla firma). Mai eccezioni: nel dubbio []."""
    try:
        ora = adesso or datetime.now(timezone.utc)
        dati = _comandi(root)
        if dati is None:
            return []
        risposte = {(x.get("richiesta"), x.get("quando")) for x in dati
                    if not per_no or x.get("azione") == "NO"}
        trovate = []
        for k, v in (_leggi_stato(Path(root)).get("domande") or {}).items():
            if (isinstance(v, dict) and isinstance(v.get("pr"), int)
                    and not isinstance(v.get("pr"), bool) and v.get("pr") == pr and k.isdigit()
                    and (int(k), v.get("quando")) not in risposte
                    and (per_no or _domanda_fresca(v, ora))):
                trovate.append((int(k), str(v.get("quando") or "")))
        return sorted(trovate)
    except Exception:
        return []


def richiesta_della_pr(root: Path, pr: int, adesso: Optional[datetime] = None,
                       per_no: bool = False) -> Optional[Tuple[int, str]]:
    """La richiesta per cui Gas ha chiesto il merge della PR `pr`, se è UNA sola (vedi
    `richieste_della_pr`); None se nessuna o più d'una. Mai eccezioni."""
    trovate = richieste_della_pr(root, pr, adesso, per_no)
    return trovate[0] if len(trovate) == 1 else None


def _non_chiesto(pr: int, azione: str = "MERGIA") -> str:
    testo = (f"Non ti ho chiesto il merge della PR #{pr}, oppure mi hai già risposto, "
             f"oppure la domanda ha più di {DOMANDA_GIORNI} giorni: niente fatto. "
             "Guarda l'ultimo avviso su Telegram per il numero giusto. Se invece "
             "rispondevi a qualcos'altro, riscrivilo con altre parole: «mergia N» e "
             "«no N» da soli li prendo sempre come risposta al merge.")
    if azione == "NO":  # F4: il modo che c'è sempre per fermare una richiesta
        testo += " Per fermare comunque una richiesta: «annulla richiesta N» (N = la richiesta)."
    return testo


CODICE_ALFABETO = esiti.CODICE_ALFABETO  # uno solo, quello che il lettore dei comandi accetta
CODICE_LUNGHEZZA = esiti.CODICE_LUNGHEZZA


def _nuovo_codice(prima: Any = None) -> str:
    """3ª revisione di sicurezza #435 F1: il codice casuale di una domanda di merge, scelto da
    Gas e scritto SOLO nell'avviso all'operatore (chi scrive gli ESITO non lo vede e non lo
    sceglie); mai uguale a quello della domanda prima."""
    while True:
        codice = "".join(secrets.choice(CODICE_ALFABETO) for _ in range(CODICE_LUNGHEZZA))
        if codice != prima and not (isinstance(prima, list) and codice in prima):
            return codice


def rispondi_merge(testo: Any, root: Path, http: Optional[Http] = None,
                   adesso: Optional[datetime] = None,
                   atteso: Optional[Tuple[Any, Any]] = None) -> Optional[str]:
    """F4: «mergia N <codice>» / «no N» dall'operatore su Telegram. None se il testo non è il
    comando. Vale SOLO se N è la PR per cui Gas ha chiesto davvero il merge (R-873MV-1,
    R-883MV-1) e la domanda non ha già avuto risposta. Allora scrive il commento COMANDO a
    formato fisso sulla issue: il merge vero lo fa l'esecutore (F5), che ricontrolla CLAUDE.md
    §10. 3ª revisione di sicurezza #435: un MERGIA vale solo col codice dell'ultimo avviso (F1,
    o con il «sì» a voce legato alla versione, `atteso`); se più richieste hanno una domanda per
    la stessa PR, un MERGIA è ambiguo e si rifiuta, un NO si scrive su tutte (F2). Mai
    eccezioni."""
    http = http or _http
    try:
        cmd = esiti.comando_operatore(testo)
        if cmd is None:
            # bot #445 V-1: «no 412 aspetta» per una PR con una domanda o un comando vivo è un
            # NO (un NO in più è innocuo); «mergia 412 xyz» riceve il modo giusto, mai il modello
            largo = _largo_vivo(testo, Path(root), adesso)
            if largo is None:
                return None
            if largo[0] == "NO":
                return _rispondi_no(largo[1], Path(root), http, adesso)
            return (f"Operazione negata: per mergiare la PR #{largo[1]} scrivi solo «mergia "
                    f"{largo[1]}» seguito dal codice di {esiti.CODICE_LUNGHEZZA} caratteri "
                    "dell'ultimo avviso su Telegram, niente altro. Niente fatto.")
        azione, pr = cmd
        if azione == "NO":  # 4ª revisione di sicurezza #435 G1: un NO ferma sempre e comunque
            return _rispondi_no(pr, Path(root), http, adesso)
        trovate = richieste_della_pr(root, pr, adesso)
        if not trovate:
            return _non_chiesto(pr, azione)
        if len(trovate) > 1:
            elenco = ", ".join(f"#{n}" for n, _ in trovate)
            return (f"Operazione negata: la PR #{pr} è proposta da più richieste ({elenco}): non "
                    "so a quale rispondi, e due richieste per la stessa PR non sono normali. "
                    "Niente merge; guarda le richieste sulle issue.")
        return "\n".join(_rispondi_una(testo, azione, pr, numero, quando, Path(root), http,
                                        atteso) for numero, quando in trovate)
    except Exception as e:  # §9
        log.warning("cassetta: risposta di merge non riuscita (%s)", type(e).__name__)
        return "Operazione negata: risposta non scritta (errore interno, dettagli nel log)."


def bersagli_no(root: Path, pr: int, adesso: Optional[datetime] = None) -> List[Tuple[int, str]]:
    """4ª revisione di sicurezza #435 G1: le richieste (numero, quando) su cui va un «no N»:
    TUTTE quelle con una domanda di merge per la PR N nello stato (con o senza risposta, fresca o
    no) e tutte quelle con un comando per la PR N nel registro degli ultimi FIRMA_GIORNI + 1
    giorni (anche se la domanda è stata sostituita da una lapide). Nessun controllo di stato
    della issue: chiusa, annullata o riaperta, un NO ferma e basta. Mai eccezioni: nel dubbio
    le domande dello stato."""
    from modules.sviluppo import firma
    ora = adesso or datetime.now(timezone.utc)
    trovate: Dict[int, str] = {}
    try:
        for k, v in (_leggi_stato(Path(root)).get("domande") or {}).items():
            if (isinstance(v, dict) and k.isdigit() and v.get("pr") == pr
                    and not isinstance(v.get("pr"), bool)):
                trovate[int(k)] = str(v.get("quando") or "")
        limite = _iso(ora - timedelta(days=firma.FIRMA_GIORNI + 1))
        for x in _comandi(root) or []:
            n = x.get("richiesta")
            if (x.get("pr") == pr and isinstance(n, int) and not isinstance(n, bool) and n > 0
                    and str(x.get("il")) >= limite):
                trovate.setdefault(n, str(x.get("quando") or ""))
    except Exception as e:  # §9
        log.warning("cassetta: richieste per il NO non tutte lette (%s)", type(e).__name__)
    return sorted(trovate.items())


def _scrivi_no(numero: int, pr: int, quando: str, repo: str, token: str, root: Path,
               http: Http) -> Tuple[int, Optional[Dict[str, Any]]]:
    """Scrive «NO #pr» (COMANDO v1: un NO leggibile ferma anche senza firma, V-4) sulla
    richiesta e lo registra con l'id, così il controllo degli esiti lo ricontrolla (F3).
    (codice HTTP, commento). Mai eccezioni."""
    try:
        codice, risposta = http("POST", f"{API}/repos/{repo}/issues/{numero}/comments", token,
                                {"body": esiti.scrivi_comando("NO", pr)})
        if codice == 201 and isinstance(risposta, dict) and isinstance(risposta.get("id"), int):
            dati = _comandi(root)
            voce = {"richiesta": numero, "quando": quando, "pr": pr, "azione": "NO",
                    "il": _iso(datetime.now(timezone.utc)), "id": risposta["id"]}
            if dati is None or not _scrivi_comandi(root, dati + [voce]):
                log.warning("cassetta: NO per #%s scritto ma non registrato", numero)
        return codice, risposta if isinstance(risposta, dict) else None
    except Exception as e:  # §9
        log.warning("cassetta: NO non scritto (%s)", type(e).__name__)
        return 0, None


def _rispondi_no(pr: int, root: Path, http: Http, adesso: Optional[datetime] = None) -> str:
    """G1: «no N» su TUTTE le richieste di `bersagli_no`, senza altre condizioni. Mai
    eccezioni."""
    try:
        trovate = bersagli_no(root, pr, adesso)
        if not trovate:
            return _non_chiesto(pr, "NO")
        repo, token = _repo(), _token()
        if not repo or not token:
            return "Operazione negata: repo o token delle richieste non configurati."
        motivo = _privato(repo, token, http)
        if motivo:
            return f"Operazione negata: {motivo}."
        righe = []
        for numero, quando in trovate:
            codice, _ = _scrivi_no(numero, pr, quando, repo, token, root, http)
            if codice == 201:
                ci, issue = http("GET", f"{API}/repos/{repo}/issues/{numero}", token, None)
                titolo = esiti._citato(issue.get("title"), 80) if (
                    ci == 200 and isinstance(issue, dict)) else ""
                righe.append(f"Fatto: ho detto all'esecutore di NON mergiare la PR #{pr} "
                             f"(richiesta #{numero}" + (f", «{titolo}»" if titolo else "") + ").")
            else:
                righe.append(f"Operazione negata: il «no» per la PR #{pr} NON è scritto sulla "
                             f"richiesta #{numero} (HTTP {codice}). Riprova, oppure scrivimi "
                             f"«annulla richiesta {numero}».")
        return "\n".join(righe)
    except Exception as e:  # §9
        log.warning("cassetta: NO non riuscito (%s)", type(e).__name__)
        return "Operazione negata: risposta non scritta (errore interno, dettagli nel log)."


def _rispondi_una(testo: Any, azione: str, pr: int, numero: int, quando: str, root: Path,
                  http: Http, atteso: Optional[Tuple[Any, Any]]) -> str:
    """Il comando per UNA richiesta (vedi rispondi_merge). Mai eccezioni."""
    try:
        repo, token = _repo(), _token()
        if not repo or not token:
            return "Operazione negata: repo o token delle richieste non configurati."
        motivo = _privato(repo, token, http)
        if motivo:
            return f"Operazione negata: {motivo}."
        # R-888MV-1: la richiesta deve essere ancora una issue aperta da-gas, non annullata
        ci, issue = http("GET", f"{API}/repos/{repo}/issues/{numero}", token, None)
        if ci != 200 or not isinstance(issue, dict):
            return f"Operazione negata: richiesta #{numero} non leggibile (HTTP {ci})."
        etichette = _etichette(issue)
        if (issue.get("pull_request") is not None or ETICHETTA not in etichette
                or ETICHETTA_ANNULLATA in etichette or issue.get("state") != "open"):
            return (f"Operazione negata: la richiesta #{numero} è chiusa o annullata: "
                    "niente merge.")
        # decisione del 2/12: il COMANDO porta la firma Ed25519 del Mac sullo SHA della PR
        # dell'esito; senza SHA o senza chiave non si scrive niente (l'esecutore lo ignorerebbe)
        voce_domanda = (_leggi_stato(Path(root)).get("domande") or {}).get(str(numero))
        sha = voce_domanda.get("sha") if isinstance(voce_domanda, dict) else None
        esito_id = voce_domanda.get("esito_id") if isinstance(voce_domanda, dict) else None
        if not isinstance(sha, str) or not sha:
            return (f"Operazione negata: l'esito della richiesta #{numero} non dice lo SHA della "
                    "PR, quindi non posso firmare il comando: niente fatto.")
        if isinstance(esito_id, bool) or not isinstance(esito_id, int) or esito_id <= 0:
            return (f"Operazione negata: non so a quale ESITO della richiesta #{numero} stai "
                    "rispondendo (domanda di prima dell'aggiornamento), quindi non posso firmare "
                    "il comando: serve un esito nuovo. Niente fatto.")
        corto = esiti.sha_corto(sha)
        if azione == "MERGIA" and atteso is not None:
            # a voce (V-7, N-1): il «sì» vale solo per la versione della domanda, e mai se di
            # questa PR sono arrivate più versioni (F1: lì serve il codice, per scritto)
            if voce_domanda.get("cambiata") is True or _versioni_diverse(root, pr, sha):
                return (f"Operazione negata: della PR #{pr} sono arrivate più versioni: il merge "
                        "me lo confermi per scritto su Telegram, col codice dell'ultimo avviso. "
                        "Niente fatto.")
            if atteso[0] != sha or atteso[1] != esito_id:
                return (f"Operazione negata: la PR #{pr} è cambiata dopo la mia domanda. "
                        "Guarda l'avviso nuovo su Telegram e rispondi col suo codice. "
                        "Niente fatto.")
        elif azione == "MERGIA":
            # 3ª revisione di sicurezza #435 F1: SOLO col codice dell'ultimo avviso (scelto da
            # Gas, mai detto nel diniego: l'operatore deve leggerlo dall'avviso)
            atteso_codice = voce_domanda.get("codice")
            scritto = esiti.codice_del_comando(testo)
            if not isinstance(atteso_codice, str) or not atteso_codice:
                return (f"Operazione negata: la domanda della richiesta #{numero} non ha un "
                        "codice (domanda di prima dell'aggiornamento): serve un esito nuovo. "
                        "Niente fatto.")
            if scritto and scritto in _codici_vecchi(dict(voce_domanda, codice=None)):
                # G2: il codice di un avviso vecchio → la PR è cambiata dopo
                return (f"Operazione negata: il codice è di un avviso vecchio: la PR #{pr} è "
                        "cambiata dopo. Guarda la versione nuova nell'ultimo avviso prima di "
                        "rispondere. Niente fatto.")
            if scritto != atteso_codice:
                return (f"Operazione negata: per mergiare la PR #{pr} scrivi «mergia {pr}» "
                        "seguito dal codice che trovi nell'ULTIMO avviso su Telegram"
                        + (" (questo codice non è quello)" if scritto else "") + ". Niente fatto.")
        from modules.sviluppo import firma
        # bot #435 V-1: prima di prenotare, le chiavi devono essere quelle che l'esecutore
        # accetta; altrimenti si direbbe «Fatto» e il comando verrebbe ignorato in silenzio
        problema = firma.problema_chiavi()
        if problema:
            log.warning("cassetta: comando non firmato (%s)", problema[:60])
            return f"Operazione negata: {problema}. Niente fatto."
        try:
            firmati = firma.firma(repo, numero, azione, pr, sha, esito_id)
            corpo = esiti.scrivi_comando_firmato(azione, pr, firmati)
        except Exception as e:
            log.warning("cassetta: comando non firmato (%s)", type(e).__name__)
            return ("Operazione negata: non riesco a firmare il comando (chiave privata mancante "
                    "o illeggibile sul Mac: si crea con «python gas.py firma-chiavi»). Niente fatto.")
        # R-888MV-2: il comando si PRENOTA in locale prima di scriverlo su GitHub (se non si
        # prenota non si scrive), così la stessa domanda non riceve mai due comandi
        dati = _comandi(root)
        if dati is None:
            return "Operazione negata: elenco dei comandi illeggibile: controllalo nel log."
        voce = {"richiesta": numero, "quando": quando, "pr": pr, "azione": azione,
                "il": _iso(datetime.now(timezone.utc))}
        if not _scrivi_comandi(root, dati + [voce]):
            return "Operazione negata: elenco dei comandi non scrivibile: niente fatto."
        codice, risposta = http("POST", f"{API}/repos/{repo}/issues/{numero}/comments", token,
                                {"body": corpo})
        if codice == 0 or codice >= 500:
            # bot #415 V-1 su 99b50bc9 (R-889MV-1, R-892MV-1): risposta persa (timeout, rete) o
            # errore del server (un 502/504 può arrivare a commento già creato): il commento
            # POTREBBE essere sulla issue. La prenotazione RESTA (fail-closed): niente secondo
            # MERGIA (un NO invece si scrive sempre, N-4); l'operatore controlla la issue
            return (f"Non so se la risposta è arrivata sulla richiesta #{numero} (nessuna "
                    "risposta da GitHub). Non la riscrivo: controlla la issue. Se il comando "
                    "non c'è, la risposta è persa: dillo a chi segue lo sviluppo.")
        if codice != 201:
            if not _scrivi_comandi(root, dati):  # si toglie la prenotazione: si può riprovare
                log.warning("cassetta: prenotazione del comando per #%s non tolta", numero)
            return (f"Operazione negata: risposta non scritta sulla richiesta #{numero} "
                    f"(HTTP {codice}). Riprova tra poco.")
        # decisione del 29/11: il titolo, così l'operatore vede che cosa ha confermato (il titolo
        # della PR non si legge col token delle richieste: si dice quello della richiesta)
        titolo = esiti._citato(issue.get("title"), 80)
        if azione == "MERGIA":
            return (f"Fatto: ho detto all'esecutore di mergiare la PR #{pr}, versione {corto} "
                    f"(richiesta #{numero}, «{titolo}»). "
                    "La mergia al prossimo giro solo se CI, bot e conflitti sono a posto; "
                    "ti avviso quando è fatta.")
        return (f"Fatto: ho detto all'esecutore di NON mergiare la PR #{pr} "
                f"(richiesta #{numero}, «{titolo}»).")
    except Exception as e:  # §9
        log.warning("cassetta: risposta di merge non riuscita (%s)", type(e).__name__)
        return "Operazione negata: risposta non scritta (errore interno, dettagli nel log)."


RISPOSTA_MERGIA_PER_SCRITTO = ("Il merge della PR #{pr} me lo confermi per scritto su Telegram, con "
                               "«mergia {pr}» e il codice dell'ultimo avviso.")


def merge_a_voce(testo: Any, root: Path, canale: str, ora: Optional[float] = None,
                 mittente: Any = None, adesso: Optional[datetime] = None) -> Optional[str]:
    """Revisione di sicurezza #435 V-7 (come l'annullo, decisione del 29/11): «mergia N» /
    «no N» in un VOCALE Telegram non scrive subito: Gas ripete PR e richiesta e chiede «sì» entro
    CONFERMA_S nel turno successivo (`conferma_annullo` lo gira a `rispondi_merge`). Scritto
    su Telegram resta senza conferma. None se la frase non è il comando. Mai eccezioni."""
    try:
        cmd = esiti.comando_operatore(testo)
        if cmd is None:
            # bot #445 V-1: la forma larga per una PR con una domanda o un comando vivo: il NO
            # chiede «sì» come gli altri; il MERGIA riceve il modo giusto, mai il modello
            cmd = _largo_vivo(testo, Path(root), adesso)
            if cmd is None:
                return None
            if cmd[0] == "MERGIA":
                return RISPOSTA_MERGIA_PER_SCRITTO.format(pr=cmd[1])
        azione, pr = cmd
        # G1: un NO va su tutte le richieste di `bersagli_no`
        trovate = (bersagli_no(root, pr, adesso) if azione == "NO"
                   else richieste_della_pr(root, pr, adesso))
        if not trovate:
            # R-920MV-2: il testo del diniego e basta, mai rispondi_merge: una domanda aperta
            # nel frattempo dal thread degli esiti verrebbe firmata senza «sì»
            return _non_chiesto(pr, azione)
        if azione == "MERGIA" and len(trovate) > 1:  # F2: ambiguo, niente merge
            return (f"Operazione negata: la PR #{pr} è proposta da più richieste: niente merge; "
                    "guarda le richieste sulle issue.")
        trovata = trovate[0]
        # N-1: il «sì» conferma QUESTA versione (sha e id dell'ESITO di adesso); se al «sì» la
        # domanda è cambiata, rispondi_merge rifiuta
        voce = (_leggi_stato(Path(root)).get("domande") or {}).get(str(trovata[0]))
        if azione == "MERGIA" and isinstance(voce, dict) and (
                voce.get("cambiata") is True or _versioni_diverse(root, pr, voce.get("sha"))):
            # 3ª revisione di sicurezza #435 F1: con più versioni il merge solo per scritto,
            # col codice dell'ultimo avviso (un codice a voce non si controlla bene)
            return (f"Della PR #{pr} sono arrivate più versioni: il merge me lo confermi per "
                    "scritto su Telegram, con «mergia N» e il codice dell'ultimo avviso.")
        sha = voce.get("sha") if isinstance(voce, dict) else None
        esito_id = voce.get("esito_id") if isinstance(voce, dict) else None
        CONFERME.metti(canale, ("merge", f"{'mergia' if azione == 'MERGIA' else 'no'} {pr}",
                                sha, esito_id), ora, mittente)
        cosa = "MERGIARE" if azione == "MERGIA" else "NON mergiare"
        corto = esiti.sha_corto(sha)
        versione = f", versione {corto}" if corto else ""
        dove = ", ".join(f"#{n}" for n, _ in trovate)
        return (f"Ho capito «{azione.lower()} {pr}»: vuoi che dica all'esecutore di {cosa} la PR "
                f"#{pr}{versione} (richiesta {dove})? Dimmi «sì» entro un minuto; "
                "qualsiasi altra risposta non fa niente.")
    except Exception as e:  # §9
        log.warning("cassetta: domanda di merge a voce non riuscita (%s)", type(e).__name__)
        return "Operazione negata: risposta non scritta (errore interno, dettagli nel log)."


def _largo_vivo(testo: Any, root: Optional[Path],
                adesso: Optional[datetime] = None) -> Optional[Tuple[str, int]]:
    """Bot #445 V-1: la forma larga di un comando (`esiti.comando_largo`) SOLO se la PR N ha una
    domanda di merge o un comando nel registro (`bersagli_no`); altrimenti None («no 3 volte»
    resta una frase normale). Mai eccezioni."""
    try:
        largo = esiti.comando_largo(testo)
        if largo is None or root is None:
            return None
        return largo if bersagli_no(Path(root), largo[1], adesso) else None
    except Exception:  # §9
        return None


def e_comando_merge(testo: Any, root: Optional[Path] = None) -> bool:
    """True se il testo è «mergia N» / «no N» (per rifiutarlo dove non vale, es. a voce dal Mac),
    oppure, con `root`, la sua forma larga per una PR con una domanda o un comando vivo (bot #445
    V-1, V-3)."""
    return esiti.comando_operatore(testo) is not None or _largo_vivo(testo, root) is not None

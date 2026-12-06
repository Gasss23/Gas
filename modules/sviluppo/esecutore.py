"""Mani alla voce, fetta F5 (2026-11-29, in versione «fantasma»: niente scheduled task attiva
finché l'operatore non dà l'ok; passi di attivazione in reports/mani_voce_piano.md §7).

Le regole DETERMINISTICHE dell'esecutore delle richieste di sviluppo, quello che una sessione
cloud nuova esegue a ogni scatto della scheduled task col prompt fisso
`.claude/esecutore_richieste.md`. La sessione NON decide queste cose da sé: lancia

    python -m modules.sviluppo.esecutore scegli         → quale richiesta prendere (o nessuna)
    python -m modules.sviluppo.esecutore merge          → quali MERGIA applicare (o nessuno)

e segue l'output. Il lavoro vero sulla richiesta (sotto-chat con tutte le regole di CLAUDE.md:
revisore, CI, bot, verifica esterna) lo fa la sessione; queste funzioni decidono solo:

1. SE si lavora ora: finestra 8–22 ora di Roma (`ora_ammessa`), al massimo
   `TETTO_GIORNO` = 2 richieste prese al giorno (segno PRESA a formato fisso sulla issue).
2. QUALE richiesta: issue aperta, etichetta `da-gas`, senza `annullata`, non una PR, aperta da
   almeno `ATTESA_MIN` = 30 minuti (il tempo per annullarla), creata dal login di Gas
   (`GAS_LOGIN`), con un commento RICHIESTA firmato dal Mac valido per il titolo e il corpo di
   adesso (revisione di sicurezza #435 V-2), senza PRESA né ESITO. La più vecchia per prima.
3. SE mergiare: solo dopo un ESITO dell'esecutore che propone il merge (`esiti.propone_merge`),
   solo se TUTTI i COMANDO VALIDI dopo l'ultimo ESITO sono `MERGIA` per la PR dell'esito
   (R-889MV-1, R-892MV-1); comandi discordanti = niente merge, e QUALUNQUE NO leggibile dopo
   l'ultimo ESITO, firmato o no, blocca (revisione di sicurezza #435 V-4). Un COMANDO MERGIA è
   valido solo se porta la firma Ed25519 del Mac (`firma.py`, decisione del 2/12) sull'id
   dell'ULTIMO ESITO (V-5). Poi i controlli di CLAUDE.md §10 sulla PR VIVA (`controlli_pr`):
   aperta, non mergiata, verso main, senza conflitti, ramo `claude/richiesta-<N>-…` di
   Gasss23/Gas (V-6), CI richiesta verde, check `verifica-bot` SOLO success (V-6: una PR sulla
   macchina del bot, che prende neutral, la mergia l'operatore fuori da questo flusso), commit
   di testa uguale allo SHA scritto nell'ESITO (R-896MV-1).

Fail-closed e fail-safe §9: nel dubbio «niente», mai eccezioni dalle funzioni di decisione.
La firma dei COMANDO (2/12) sostituisce il vecchio prerequisito dei due login diversi
(R-896MV-2): l'esecutore non ha la chiave privata, quindi non può scrivere un COMANDO valido
nemmeno per errore. Con login diversi il filtro sull'autore resta come difesa in più. Il prompt
fisso vieta comunque all'esecutore di scrivere COMANDO.

LIMITE (revisione di sicurezza #435 V-1): la firma ferma gli errori di un esecutore che segue il
prompt; un esecutore INGANNATO (da testo che legge: richiesta, codice, log, pagine web) può
mergiare da solo qualunque PR con i check verdi chiamando l'API di GitHub, senza toccare questi
file. La barriera vera è il ruleset di main; prima di accendere F5 l'operatore decide se
aggiungere «Restrict updates» con bypass solo per un attore dedicato (piano §7).
"""
from __future__ import annotations

import json
import logging
import os
import re
import subprocess
import sys
from datetime import datetime, timedelta, timezone
from typing import Any, Callable, Dict, List, Optional, Tuple
from zoneinfo import ZoneInfo

from modules.sviluppo import esiti, firma

log = logging.getLogger(__name__)

ROMA = ZoneInfo("Europe/Rome")
ORA_INIZIO, ORA_FINE = 8, 22        # si lavora dalle 8:00 alle 21:59, ora di Roma
TETTO_GIORNO = 2                     # richieste prese al giorno (decisione del 26/11)
ATTESA_MIN = 30                      # minuti dalla creazione: il tempo per annullare
ETICHETTA, ETICHETTA_ANNULLATA = "da-gas", "annullata"
MARCA_PRESA = "<!-- gas-presa v1 -->"
REPO_GAS = "Gasss23/Gas"             # dove stanno le PR
CHECK_CI = ("unit-suite", "handoff-check")
CHECK_BOT = "verifica-bot"
# verifica esterna #418 V-3: ogni check vale solo dall'app che lo pubblica davvero
APP_CI, APP_BOT = "github-actions", "gas-verificatore"
_LOGIN_RE = re.compile(r"^[A-Za-z0-9](?:[A-Za-z0-9-]{0,38})(?:\[bot\])?$")
_ISO_RE = re.compile(r"^[0-9]{4}-[0-9]{2}-[0-9]{2}T[0-9]{2}:[0-9]{2}:[0-9]{2}Z$")
_REPO_RE = re.compile(r"^[A-Za-z0-9_.-]{1,100}/[A-Za-z0-9_.-]{1,100}$")

Gh = Callable[[List[str]], Tuple[bool, Any]]


# ---------------------------------------------------------------- piccoli pezzi

def _data(t: Any) -> Optional[datetime]:
    if not isinstance(t, str) or not _ISO_RE.fullmatch(t):
        return None
    return datetime.strptime(t, "%Y-%m-%dT%H:%M:%SZ").replace(tzinfo=timezone.utc)


def _login(c: Any) -> str:
    u = c.get("user") if isinstance(c, dict) else None
    login = u.get("login") if isinstance(u, dict) else None
    return login.lower() if isinstance(login, str) and _LOGIN_RE.fullmatch(login) else ""


def _etichette(issue: Dict[str, Any]) -> List[str]:
    return [e.get("name") for e in issue.get("labels") or [] if isinstance(e, dict)]


def _ordinati(commenti: Any) -> List[Dict[str, Any]]:
    """I commenti con data e id validi, in ordine di creazione (poi di id)."""
    buoni = [c for c in commenti or [] if isinstance(c, dict) and _data(c.get("created_at"))
             and isinstance(c.get("id"), int) and not isinstance(c.get("id"), bool)]
    return sorted(buoni, key=lambda c: (c["created_at"], c["id"]))


def scrivi_presa(numero: int) -> str:
    """Il commento PRESA: l'esecutore lo scrive PRIMA di iniziare il lavoro."""
    if isinstance(numero, bool) or not isinstance(numero, int) or not 0 < numero <= esiti.PR_MAX:
        raise ValueError("numero non valido")
    return f"{MARCA_PRESA}\nPRESA #{numero}"


def e_presa(corpo: Any) -> bool:
    righe = esiti._righe(corpo, MARCA_PRESA)
    return righe is not None and len(righe) == 1 and bool(re.fullmatch(r"PRESA #[1-9][0-9]{0,6}", righe[0]))


# ---------------------------------------------------------------- 1. se lavorare ora

def ora_ammessa(adesso: datetime) -> bool:
    """Dalle 8:00 alle 21:59 ora di Roma (anche col cambio d'ora)."""
    try:
        return ORA_INIZIO <= adesso.astimezone(ROMA).hour < ORA_FINE
    except Exception:
        return False


def prese_oggi(commenti: Any, login_esecutore: str, adesso: datetime) -> int:
    """Quante richieste l'esecutore ha preso nel giorno di Roma di `adesso` (segni PRESA)."""
    oggi = adesso.astimezone(ROMA).date()
    n = 0
    for c in _ordinati(commenti):
        if _login(c) == login_esecutore.lower() and e_presa(c.get("body")) \
                and _data(c["created_at"]).astimezone(ROMA).date() == oggi:
            n += 1
    return n


# ---------------------------------------------------------------- 2. quale richiesta

def richiesta_firmata(issue: Dict[str, Any], commenti: Any, repo: str, chiave: Any,
                      login_gas: str, login_esecutore: str) -> Tuple[bool, str]:
    """Revisione di sicurezza #435 V-2: (True, "") se fra i commenti della issue c'è una
    RICHIESTA firmata dal Mac valida per questo repo, questo numero e il titolo e il corpo di
    ADESSO (con login diversi, scritta dal login di Gas). Mai eccezioni."""
    try:
        n = issue.get("number")
        filtra_autore = login_gas.lower() != login_esecutore.lower()
        motivo = "nessuna RICHIESTA firmata"
        for c in _ordinati(commenti):
            letta = esiti.leggi_richiesta_firmata(c.get("body"))
            if letta is None:
                continue
            numero, campi = letta
            if numero != n:
                motivo = "RICHIESTA firmata per un'altra issue"
                continue
            if filtra_autore and _login(c) != login_gas.lower():
                motivo = "RICHIESTA firmata scritta da un login diverso da quello di Gas"
                continue
            ok, perche = firma.verifica_richiesta(campi, repo, n, issue.get("title"),
                                                  issue.get("body"), chiave)
            if ok:
                return True, ""
            motivo = perche
        return False, motivo
    except Exception as e:  # §9
        return False, f"errore interno ({type(e).__name__})"


def scegli_richiesta(issues: Any, commenti_per_issue: Dict[int, Any], login_gas: str,
                     login_esecutore: str, adesso: datetime,
                     commenti_tutti: Any = None, repo: str = "",
                     chiave: Any = None) -> Tuple[Optional[int], str]:
    """(numero, motivo) della richiesta da prendere ora, oppure (None, motivo). Senza chiave
    pubblica nessuna richiesta (le richieste valgono solo firmate, V-2). Mai eccezioni."""
    try:
        if not _LOGIN_RE.fullmatch(login_gas or "") or not _LOGIN_RE.fullmatch(login_esecutore or ""):
            return None, "login di Gas o dell'esecutore non configurato: niente lavoro"
        if chiave is None:
            return None, "chiave pubblica dei comandi assente: nessuna richiesta vale (V-2)"
        if not ora_ammessa(adesso):
            return None, "fuori dalla finestra 8-22 (ora di Roma): niente lavoro"
        if commenti_tutti is None:
            commenti_tutti = [c for v in commenti_per_issue.values() for c in v or []]
        fatte = prese_oggi(commenti_tutti, login_esecutore, adesso)
        if fatte >= TETTO_GIORNO:
            return None, f"tetto di {TETTO_GIORNO} richieste al giorno raggiunto: le altre aspettano"
        candidate, scartate = [], []
        for i in issues or []:
            if not isinstance(i, dict) or isinstance(i.get("number"), bool) \
                    or not isinstance(i.get("number"), int):
                continue
            n = i["number"]
            et = _etichette(i)
            creata = _data(i.get("created_at"))
            if (i.get("pull_request") is not None or i.get("state") != "open"
                    or ETICHETTA not in et or ETICHETTA_ANNULLATA in et or creata is None
                    or _login(i) != login_gas.lower()):
                continue
            if adesso - creata < timedelta(minutes=ATTESA_MIN):
                continue  # c'è ancora tempo per annullarla
            commenti = commenti_per_issue.get(n)
            if commenti is None:
                continue  # commenti non letti: nel dubbio non la prendo
            if any(e_presa(c.get("body")) or esiti.leggi_esito(c.get("body")) is not None
                   for c in commenti if isinstance(c, dict)):
                continue  # già presa o già con un esito
            ok, perche = richiesta_firmata(i, commenti, repo, chiave, login_gas, login_esecutore)
            if not ok:
                scartate.append(f"#{n}: {perche}")
                continue  # V-2: senza RICHIESTA firmata valida non si prende
            candidate.append((creata, n))
        if not candidate:
            traccia = ("; " + "; ".join(scartate)) if scartate else ""
            return None, "nessuna richiesta pronta" + traccia
        return min(candidate)[1], "presa la richiesta più vecchia"
    except Exception as e:  # §9
        return None, f"errore interno ({type(e).__name__}): niente lavoro"


PRESA_ORE = 6  # bot #417 V-1: un PRESA senza ESITO dopo 6 ore è un lavoro interrotto


def prese_bloccate(issues: Any, commenti_per_issue: Dict[int, Any], login_gas: str,
                   login_esecutore: str, adesso: datetime) -> List[int]:
    """Bot #417 V-1: le richieste aperte con un PRESA dell'esecutore più vecchio di PRESA_ORE e
    nessun ESITO dopo: la sessione è morta o si è fermata. La sessione scrive su ognuna un
    ESITO «ferma», così Gas avvisa l'operatore invece di lasciarla bloccata in silenzio.
    Mai eccezioni."""
    bloccate: List[int] = []
    for i in (issues if isinstance(issues, list) else []):
        try:  # ve #419 V-2: una issue con dati strani non azzera la lista delle altre
            if not isinstance(i, dict) or isinstance(i.get("number"), bool) \
                    or not isinstance(i.get("number"), int) or i.get("state") != "open":
                continue
            et = _etichette(i)
            # R-901MV-1: gli stessi filtri di scegli_richiesta (mai toccare un'annullata)
            if (i.get("pull_request") is not None or ETICHETTA not in et
                    or ETICHETTA_ANNULLATA in et or _login(i) != login_gas.lower()):
                continue
            ordinati = _ordinati(commenti_per_issue.get(i["number"]))
            prese = [c for c in ordinati if _login(c) == login_esecutore.lower()
                     and e_presa(c.get("body"))]
            if not prese:
                continue
            # ve #419 V-4: conta il PRESA scritto per PRIMO (quello che va avanti, prompt 2b): un
            # secondo PRESA non sposta in avanti l'avviso se la prima sessione muore
            prima_presa = prese[0]
            dopo = ordinati[ordinati.index(prima_presa) + 1:]
            if any(_login(c) == login_esecutore.lower()  # solo un ESITO dell'esecutore sblocca
                   and esiti.leggi_esito(c.get("body")) is not None for c in dopo):
                continue
            if adesso - _data(prima_presa["created_at"]) >= timedelta(hours=PRESA_ORE):
                bloccate.append(i["number"])
        except Exception as e:  # §9: la issue si salta, ma resta traccia (cosmetica #905-MV)
            log.warning("esecutore: issue saltata nel controllo delle bloccate (%s)", type(e).__name__)
            continue
    return bloccate


# ---------------------------------------------------------------- 3. se mergiare

def decidi_merge(commenti: Any, login_gas: str, login_esecutore: str, repo: str = "",
                 issue: int = 0, chiave: Any = None,
                 adesso: Optional[datetime] = None) -> Tuple[Optional[int], str, Optional[str]]:
    """(pr, motivo, sha_esito) se i commenti della issue autorizzano il merge, altrimenti
    (None, motivo, None). Regola (piano §3, F5): l'ultimo ESITO dell'esecutore propone il
    merge e dice lo SHA della PR; TUTTI i COMANDO VALIDI dopo di lui sono MERGIA per la PR
    dell'esito (almeno uno). Un NO valido o comandi discordanti = niente merge.

    Decisione del 2/12: un COMANDO vale solo se è un COMANDO v2 con la firma Ed25519 del Mac
    valida (modules/sviluppo/firma.py) per QUESTO repo, issue, comando, PR, SHA e id dell'ULTIMO
    ESITO (revisione di sicurezza #435 V-5), entro FIRMA_GIORNI, con un nonce nuovo. Qualunque
    NO leggibile dopo l'ultimo ESITO blocca, anche senza firma (V-4). I COMANDO senza firma valida (anche quelli
    v1 di prima) si ignorano e il motivo resta in `motivo`. La firma sostituisce il requisito dei
    due login diversi (R-896MV-2): con login uguali il codice ora mergia, perché senza la chiave
    privata (che sta solo sul Mac) l'esecutore non può firmare un comando; con login diversi il
    filtro sull'autore resta come difesa in più. Mai eccezioni."""
    try:
        if not _LOGIN_RE.fullmatch(login_gas or "") or not _LOGIN_RE.fullmatch(login_esecutore or ""):
            return None, "login non configurati", None
        if chiave is None:
            return None, "chiave pubblica dei comandi assente: niente merge", None
        ora = adesso or datetime.now(timezone.utc)
        ordinati = _ordinati(commenti)
        ultimo = None
        for k, c in enumerate(ordinati):
            if _login(c) == login_esecutore.lower() and esiti.leggi_esito(c.get("body")) is not None:
                ultimo = k
        if ultimo is None:
            return None, "nessun ESITO dell'esecutore", None
        esito = esiti.leggi_esito(ordinati[ultimo].get("body"))
        if not esiti.propone_merge(esito):
            return None, "l'ultimo ESITO non propone il merge", None
        pr = esito["pr"]
        if not esito.get("sha"):
            return None, "l'ultimo ESITO non dice lo SHA della PR: niente merge", None
        esito_id = ordinati[ultimo]["id"]
        filtra_autore = login_gas.lower() != login_esecutore.lower()
        # R-911MV-1: i nonce dei COMANDO v2 scritti PRIMA dell'ultimo ESITO contano già come
        # usati, così un comando vecchio ricopiato dopo un ESITO nuovo non vale una seconda volta
        nonce_visti: set = set()
        for c in ordinati[:ultimo]:
            vecchio = esiti.leggi_comando_firmato(c.get("body"))
            if vecchio is not None and isinstance(vecchio[2].get("nonce"), str):
                nonce_visti.add(vecchio[2]["nonce"])
        # revisione di sicurezza #435 V-4: QUALUNQUE NO leggibile dopo l'ultimo ESITO (v1 o v2,
        # firmato o no, di chiunque) blocca: un NO falso al massimo ferma un merge
        for c in ordinati[ultimo + 1:]:
            if esiti.contiene_no(c.get("body")):
                return None, f"un NO dopo l'ultimo ESITO (commento {c['id']}): niente merge", None
        comandi, scartati = [], []
        for c in ordinati[ultimo + 1:]:
            corpo = c.get("body")
            if esiti.leggi_comando(corpo) is not None:
                scartati.append(f"commento {c['id']}: COMANDO senza firma (ignorato)")
                continue
            letto = esiti.leggi_comando_firmato(corpo)
            if letto is None:
                continue
            azione, pr_cmd, campi = letto
            if filtra_autore and _login(c) != login_gas.lower():
                scartati.append(f"commento {c['id']}: COMANDO di un login diverso da quello di Gas")
                continue
            ok, perche = firma.verifica(campi, repo, issue, azione, pr_cmd, esito["sha"],
                                        esito_id, ora, chiave, nonce_visti)
            if not ok:
                scartati.append(f"commento {c['id']}: {perche} (ignorato)")
                continue
            comandi.append((azione, pr_cmd))
        traccia = ("; " + "; ".join(scartati)) if scartati else ""
        if not comandi:
            return None, "nessun COMANDO firmato dell'operatore dopo l'ultimo ESITO" + traccia, None
        if any(c != ("MERGIA", pr) for c in comandi):
            return (None, "comandi discordanti o un NO dopo l'ultimo ESITO: niente merge" + traccia,
                    None)
        return pr, "MERGIA firmato dell'operatore per la PR dell'esito" + traccia, esito["sha"]
    except Exception as e:  # §9
        return None, f"errore interno ({type(e).__name__})", None


def controlli_pr(pr: Dict[str, Any], check_runs: Any, sha_esito: Any,
                 richiesta: Any = None) -> Tuple[bool, str]:
    """CLAUDE.md §10 sulla PR VIVA, col MERGIA dell'operatore già dato: (True, "") solo se la
    PR è aperta, non mergiata, verso main, senza conflitti, dal ramo `claude/richiesta-<N>-…`
    di Gasss23/Gas per la richiesta N (revisione di sicurezza #435 V-6: niente PR da fork, niente
    PR di un'altra richiesta), con unit-suite e handoff-check success, verifica-bot SOLO success
    (V-6: neutral vuol dire macchina del bot, la mergia l'operatore fuori da qui), e il commit
    di testa è ESATTAMENTE quello scritto nell'ESITO (R-896MV-1). Mai eccezioni."""
    try:
        if not isinstance(pr, dict) or pr.get("state") != "open" or pr.get("merged") is True:
            return False, "PR non aperta o già mergiata"
        if pr.get("mergeable") is not True or pr.get("mergeable_state") != "clean":
            return False, f"PR non mergiabile ora (stato {pr.get('mergeable_state')!r})"
        if (pr.get("base") or {}).get("ref") != "main":
            return False, "la PR non va verso main"
        if isinstance(richiesta, bool) or not isinstance(richiesta, int) or richiesta <= 0:
            return False, "richiesta della PR non indicata"
        testa = pr.get("head") or {}
        ref = testa.get("ref")
        if not isinstance(ref, str) or not ref.startswith(f"claude/richiesta-{richiesta}-"):
            return False, f"il ramo della PR non è claude/richiesta-{richiesta}-…"
        if ((testa.get("repo") or {}).get("full_name") or "") != REPO_GAS:
            return False, f"la PR non viene da {REPO_GAS} (fork?)"
        head = (pr.get("head") or {}).get("sha")
        if not isinstance(head, str) or not isinstance(sha_esito, str) or head != sha_esito:
            return False, "il commit di testa non è quello dell'ESITO: serve un ESITO nuovo"
        esiti_check: Dict[str, List[str]] = {}
        for r in (check_runs or {}).get("check_runs") or []:
            if not isinstance(r, dict) or r.get("head_sha") != head:
                continue
            nome = r.get("name")
            app = (r.get("app") or {}).get("slug")
            atteso = APP_BOT if nome == CHECK_BOT else APP_CI
            if app != atteso:
                continue  # un check omonimo di un'altra app non conta
            esiti_check.setdefault(nome, []).append(r.get("conclusion"))
        for nome in CHECK_CI:
            if not esiti_check.get(nome) or any(x != "success" for x in esiti_check[nome]):
                return False, f"check {nome} non verde"
        bot = esiti_check.get(CHECK_BOT)
        if not bot or any(x != "success" for x in bot):
            return False, "check verifica-bot non success (neutral: la decide l'operatore)"
        return True, ""
    except Exception as e:  # §9
        return False, f"errore interno ({type(e).__name__})"


# ---------------------------------------------------------------- riga di comando

def _gh_default(args: List[str]) -> Tuple[bool, Any]:
    """`gh api <args>` → (ok, json). Mai eccezioni."""
    try:
        r = subprocess.run(["gh", "api", *args], capture_output=True, text=True, timeout=60)
        if r.returncode != 0:
            return False, None
        return True, json.loads(r.stdout or "null")
    except Exception:
        return False, None


def _config() -> Tuple[str, str, str]:
    return (os.environ.get("GAS_RICHIESTE_REPO", "").strip(),
            os.environ.get("GAS_LOGIN", "").strip(),
            os.environ.get("GAS_LOGIN_ESECUTORE", "").strip())


def _pagine(gh: Gh, percorso: str, pagine_max: int = 10) -> Optional[List[Any]]:
    tutti: List[Any] = []
    for p in range(1, pagine_max + 1):
        sep = "&" if "?" in percorso else "?"
        ok, dati = gh([f"{percorso}{sep}per_page=100&page={p}"])
        if not ok or not isinstance(dati, list):
            return None
        tutti.extend(dati)
        if len(dati) < 100:
            return tutti
    return None  # troppe pagine: nel dubbio niente


def comando_scegli(gh: Gh = _gh_default, adesso: Optional[datetime] = None) -> Dict[str, Any]:
    repo, login_gas, login_es = _config()
    adesso = adesso or datetime.now(timezone.utc)
    if not _REPO_RE.fullmatch(repo):
        return {"richiesta": None, "motivo": "GAS_RICHIESTE_REPO non configurato"}
    ok, info = gh([f"repos/{repo}"])
    if not ok or not isinstance(info, dict) or info.get("private") is not True:
        return {"richiesta": None, "motivo": "repo delle richieste non privato o non raggiungibile"}
    issues = _pagine(gh, f"repos/{repo}/issues?state=open&labels={ETICHETTA}")
    if issues is None:
        return {"richiesta": None, "motivo": "issue non lette"}
    commenti: Dict[int, Any] = {}
    for i in issues:
        n = i.get("number") if isinstance(i, dict) else None
        if isinstance(n, int) and not isinstance(n, bool):
            commenti[n] = _pagine(gh, f"repos/{repo}/issues/{n}/comments")
    giorno = (adesso - timedelta(days=1)).strftime("%Y-%m-%dT%H:%M:%SZ")
    tutti = _pagine(gh, f"repos/{repo}/issues/comments?since={giorno}")
    if tutti is None:
        return {"richiesta": None, "motivo": "commenti del giorno non letti: tetto non verificabile"}
    n, motivo = scegli_richiesta(issues, commenti, login_gas, login_es, adesso, tutti,
                                 repo, firma.chiave_pubblica())
    bloccate = (prese_bloccate(issues, commenti, login_gas, login_es, adesso)
                if _LOGIN_RE.fullmatch(login_es or "") and _LOGIN_RE.fullmatch(login_gas or "")
                else [])
    # revisione di sicurezza #435 N-2: titolo e corpo VERIFICATI dalla firma: l'esecutore
    # lavora solo su questi, non su quello che rilegge dalla issue né sugli altri commenti
    scelta = next((i for i in issues if isinstance(i, dict) and i.get("number") == n), None) \
        if n is not None else None
    return {"richiesta": n, "motivo": motivo,
            "titolo": scelta.get("title") if scelta else None,
            "corpo": scelta.get("body") if scelta else None,
            "impronte": ({"titolo": firma.impronta(scelta.get("title")),
                          "corpo": firma.impronta(scelta.get("body"))} if scelta else None),
            "presa": scrivi_presa(n) if n is not None else None,
            "bloccate": bloccate,
            "esito_bloccate": e_bloccata() if bloccate else None}


def comando_verifica(numero: Any, gh: Gh = _gh_default) -> Dict[str, Any]:
    """Revisione di sicurezza #435 N-2: prima di scrivere l'ESITO la sessione rilancia il
    controllo della RICHIESTA firmata sulla issue VIVA. {"valida": False, ...} se il titolo o il
    corpo sono cambiati dopo la firma, o la firma non c'è più: allora ESITO «ferma». Mai
    eccezioni."""
    try:
        repo, login_gas, login_es = _config()
        if isinstance(numero, bool) or not isinstance(numero, int) or numero <= 0:
            return {"valida": False, "motivo": "numero della richiesta non valido"}
        if not _REPO_RE.fullmatch(repo):
            return {"valida": False, "motivo": "GAS_RICHIESTE_REPO non configurato"}
        ok, issue = gh([f"repos/{repo}/issues/{numero}"])
        commenti = _pagine(gh, f"repos/{repo}/issues/{numero}/comments")
        if not ok or not isinstance(issue, dict) or commenti is None:
            return {"valida": False, "motivo": "issue o commenti non letti"}
        if not _LOGIN_RE.fullmatch(login_gas or "") or not _LOGIN_RE.fullmatch(login_es or ""):
            return {"valida": False, "motivo": "login non configurati"}
        # 3ª revisione di sicurezza #435 (nota): una richiesta chiusa o annullata non vale più
        if (issue.get("state") != "open" or ETICHETTA not in _etichette(issue)
                or ETICHETTA_ANNULLATA in _etichette(issue) or issue.get("pull_request") is not None):
            return {"valida": False, "motivo": "richiesta chiusa, annullata o senza etichetta da-gas"}
        valida, perche = richiesta_firmata(issue, commenti, repo, firma.chiave_pubblica(),
                                           login_gas, login_es)
        return {"valida": valida, "motivo": perche or "RICHIESTA firmata ancora valida"}
    except Exception as e:  # §9
        return {"valida": False, "motivo": f"errore interno ({type(e).__name__})"}


def e_bloccata() -> str:
    """L'ESITO «ferma» per una richiesta presa e mai finita (bot #417 V-1)."""
    return esiti.scrivi_esito("ferma", f"lavoro interrotto: PRESA senza ESITO da oltre {PRESA_ORE} ore; "
                                       "serve te per decidere se rifarla")


def comando_merge(gh: Gh = _gh_default) -> Dict[str, Any]:
    """Le PR da mergiare ORA (solo i controlli: il merge lo fa la sessione, una per volta)."""
    repo, login_gas, login_es = _config()
    if not _REPO_RE.fullmatch(repo):
        return {"da_mergiare": [], "motivo": "GAS_RICHIESTE_REPO non configurato"}
    ok, info = gh([f"repos/{repo}"])
    if not ok or not isinstance(info, dict) or info.get("private") is not True:
        return {"da_mergiare": [], "motivo": "repo delle richieste non privato o non raggiungibile"}
    issues = _pagine(gh, f"repos/{repo}/issues?state=open&labels={ETICHETTA}")
    if issues is None:
        return {"da_mergiare": [], "motivo": "issue non lette"}
    chiave = firma.chiave_pubblica()  # None = niente merge (fail-closed)
    pronte, scartate = [], []
    for i in issues:
        if not isinstance(i, dict) or ETICHETTA_ANNULLATA in _etichette(i) \
                or i.get("pull_request") is not None or not isinstance(i.get("number"), int) \
                or isinstance(i.get("number"), bool):
            continue
        n = i["number"]
        commenti = _pagine(gh, f"repos/{repo}/issues/{n}/comments")
        if commenti is None:
            scartate.append({"richiesta": n, "motivo": "commenti non letti"})
            continue
        # N-3: niente merge per una issue senza RICHIESTA firmata valida
        firmata, perche_f = richiesta_firmata(i, commenti, repo, chiave, login_gas, login_es)
        if not firmata:
            if chiave is not None:
                scartate.append({"richiesta": n, "motivo": f"richiesta non firmata: {perche_f}"})
            else:
                scartate.append({"richiesta": n, "motivo": "chiave pubblica dei comandi assente"})
            continue
        pr, motivo, sha = decidi_merge(commenti, login_gas, login_es, repo, n, chiave)
        if pr is None:
            # bot #435 V-1: anche «chiave pubblica assente» lascia traccia
            if "ignorato" in motivo or "login diverso" in motivo or "chiave pubblica" in motivo:
                scartate.append({"richiesta": n, "motivo": motivo})  # traccia dei rifiutati
            continue
        # i check si leggono sullo SHA dell'ESITO: se la testa è cambiata, controlli_pr ferma
        ok1, dati_pr = gh([f"repos/{REPO_GAS}/pulls/{pr}"])
        ok3, runs = gh([f"repos/{REPO_GAS}/commits/{sha}/check-runs?per_page=100"])
        if not (ok1 and ok3 and isinstance(dati_pr, dict)):
            scartate.append({"richiesta": n, "pr": pr, "motivo": "PR non letta"})
            continue
        va, perche = controlli_pr(dati_pr, runs, sha, n)
        (pronte if va else scartate).append({"richiesta": n, "pr": pr, "sha": sha,
                                             "motivo": perche or motivo})
    return {"da_mergiare": pronte, "non_ora": scartate}


def main(argv: List[str]) -> int:
    valido = (len(argv) == 1 and argv[0] in ("scegli", "merge")) or (
        len(argv) == 2 and argv[0] == "verifica" and re.fullmatch(r"[1-9][0-9]{0,6}", argv[1]))
    if not valido:
        print("uso: python -m modules.sviluppo.esecutore scegli|merge|verifica N", file=sys.stderr)
        return 2
    try:
        if argv[0] == "verifica":
            risultato = comando_verifica(int(argv[1]))
        else:
            risultato = comando_scegli() if argv[0] == "scegli" else comando_merge()
    except Exception as e:  # §9: un JSON di diniego, mai un traceback a metà
        risultato = {"richiesta": None, "da_mergiare": [],
                     "motivo": f"errore interno ({type(e).__name__}): niente lavoro"}
    print(json.dumps(risultato, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))

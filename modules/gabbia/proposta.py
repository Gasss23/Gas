"""La pull request di Gas (fetta 5, decisione 6 dell'operatore del 20-12, §8 di
`reports/proposta_comandi_mac.md`): le modifiche di un lavoro nella gabbia diventano una PR pubblica.

La chiede l'operatore, lavoro per lavoro, dopo aver letto il file che gli è arrivato (`/proponi_…`):
un segreto codificato apposta passa ogni controllo automatico, un occhio umano no (R-1107G-3).

«Può solo aprire PR» non è un permesso che GitHub sa dare: chi può scrivere un ramo sul repo può anche
mergiare. Quindi Gas ha un account GitHub suo, senza nessun permesso su `REPO`, e un suo fork: scrive
lì e da lì apre la PR. Prima di usare il token si controlla che sia davvero così (`_account`), e nel
dubbio non si usa. Sulle PR da un fork la CI e il bot di `REPO` non girano: finché qualcuno non le
riprende con la catena di sempre (revisore, CI, bot) non le può mergiare nessuno, neanche da solo.

Come nasce la PR (`proponi`):
1. si rilegge il diff salvato: dev'essere quello dell'impronta mandata all'operatore (§5, regola 4), che è
   scritta nel comando: chi cambia i file dopo non cambia quello che l'operatore ha approvato (S-2 di M1);
2. si rifiutano le modifiche che possono essere incomplete, quello che l'operatore non può aver letto (file
   binari, caratteri invisibili: R-1130G-1) e quello che agisce appena si scarica il ramo (`perche_no`), e si
   cercano i segreti, anche nelle codifiche più comuni;
3. il diff viene dalla gabbia, quindi non si estrae niente: un repo nudo usa-e-getta, con gli oggetti
   di `~/Gas` in prestito, lo applica solo all'indice. Nessun file, collegamento, hook o filtro;
4. il diff ricalcolato dev'essere uguale byte per byte: la PR è quello che l'operatore ha letto;
5. si spinge il ramo `gas/<id>` sul fork e si apre la PR. Rifarlo è innocuo: stesso commit, stessa PR.

Il token sta solo qui, nel kernel: mai nella gabbia, negli argomenti di un comando (visibili con `ps`),
nell'indirizzo o nel log. Il compito dell'operatore e la risposta di chi ha lavorato NON vanno nella
PR, che è pubblica: possono contenere cose private.

FAIL-SAFE §9: `proponi` non solleva mai eccezioni.
"""
from __future__ import annotations

import base64
import hashlib
import json
import logging
import os
import re
import subprocess
import tempfile
import urllib.error
import urllib.request
from pathlib import Path
from typing import Any, Dict, List, Optional, Tuple

import modules.gabbia as gabbia
from modules.gabbia import lavoro

log = logging.getLogger("gas.gabbia.proposta")

REPO = "Gasss23/Gas"                 # dove si apre la PR
RAMO_BASE = "main"
API = "https://api.github.com"
GITHUB = "https://github.com"
TOKEN = Path.home() / ".config" / "gas" / "gas_github_token"
PERMESSI = frozenset({"public_repo"})    # gli unici ammessi per il token (classico)
TITOLO_MAX = 100
FILE_NEL_TITOLO = 3
ID_LAVORO = re.compile(r"g-[0-9a-f]{16}")
IMPRONTA = re.compile(rf"[0-9a-f]{{{lavoro.IMPRONTA_CORTA}}}")
LUCCHETTO = "proposta.lock"          # una PR alla volta
ATTESA_TURNO = 300.0                 # secondi che la seconda aspetta la prima
NOTE_MAX = 100                       # file da guardare elencati nella PR
# S-1 (MEDIA) del secondo passaggio di M1 sulla #564. Un agente riprenderà la PR in un suo ramo: i file nascosti
# (hook e permessi di `.claude`, `.github`, `.gitattributes`…), le istruzioni che un agente legge da solo e i
# collegamenti che portano fuori agirebbero già al checkout, prima di ogni review.
# I file sciolti in `scripts/` sono la catena di controllo: li lanciano gli hook, o l'agente per regola mentre
# riprende la PR, anche prima della review (V-1 del bot su 528b5656). E un pacchetto lì sotto prenderebbe il posto
# di uno di loro: `scripts/check_verdetto/__init__.py` (V-1 della verifica esterna #567).
NON_PROPONIBILI = re.compile(r"(?:.*/)?(?:\..*|(?:claude|claude\.local|agents|gemini)\.md)$"
                             r"|scripts/(?:[^/]+|.*/__init__\.py)$", re.I)
# Nella cartella principale niente di nuovo che Python possa caricare: è la prima in cui cerca (R-1136G-1).
IN_RADICE = re.compile(r"(?:brains|clients|knowledge|modules|reports|scripts|tests|tools)/|gas\.py$"
                       r"|[^/]+\.(?:md|txt)$", re.I)
# Le forme dei segreti che Gas usa, come in `scripts/bot_esito.py`.
SEGRETO = re.compile(rb"sk-ant-|gh[pousr]_[A-Za-z0-9]{10}|github_pat_|-----BEGIN [A-Z ]*PRIVATE KEY|"
                     rb"\b[0-9]{8,10}:[A-Za-z0-9_-]{35}\b")


def pronta(percorso: Path = TOKEN) -> bool:
    """C'è il token? Senza, la PR non si propone nemmeno."""
    return os.path.lexists(percorso)


def _http(metodo: str, percorso: str, token: str, corpo: Optional[Dict[str, Any]] = None
          ) -> Tuple[int, Any, Dict[str, str]]:
    """(codice, risposta, intestazioni) dell'API di GitHub; (0, None, {}) se la rete non va."""
    from modules.sviluppo.richieste import _OPENER       # niente redirect: il token non va altrove
    dati = None if corpo is None else json.dumps(corpo).encode("utf-8")
    req = urllib.request.Request(API + percorso, data=dati, method=metodo, headers={
        "Authorization": f"Bearer {token}", "Accept": "application/vnd.github+json",
        "X-GitHub-Api-Version": "2022-11-28", "Content-Type": "application/json", "User-Agent": "gas-proposta"})
    try:
        with _OPENER.open(req, timeout=30) as r:
            return r.status, json.load(r), {k.lower(): v for k, v in r.headers.items()}
    except urllib.error.HTTPError as e:
        with e:
            return e.code, None, {}
    except (OSError, ValueError) as e:
        log.warning("proposta: chiamata a GitHub fallita (%s)", type(e).__name__)
        return 0, None, {}


def _account(token: str) -> Tuple[Optional[str], str]:
    """(nome dell'account di Gas, "") se il token può solo aprire PR; altrimenti (None, motivo)."""
    codice, io, testa = _http("GET", "/user", token)
    if codice == 401:
        return None, "il token GitHub di Gas è scaduto o non valido"
    nome = io.get("login") if isinstance(io, dict) else None
    if codice != 200 or not isinstance(nome, str) or not re.fullmatch(r"[A-Za-z0-9-]{1,39}", nome):
        return None, "GitHub non risponde: riprova fra poco"
    permessi = {p.strip() for p in testa.get("x-oauth-scopes", "").split(",") if p.strip()}
    if permessi != PERMESSI:
        return None, "il token GitHub di Gas deve essere «classico» e avere solo il permesso public_repo"
    codice, repo, _ = _http("GET", f"/repos/{REPO}", token)
    diritti = repo.get("permissions") if isinstance(repo, dict) else None
    if codice != 200 or not isinstance(diritti, dict) or diritti.get("pull") is not True:
        return None, "non riesco a controllare i permessi del token su " + REPO
    if any(v is not False for k, v in diritti.items() if k != "pull"):
        return None, f"il token può scrivere su {REPO}, quindi anche mergiare: non lo uso"
    codice, fork, _ = _http("GET", f"/repos/{nome}/{REPO.split('/')[1]}", token)
    if codice != 200 or not isinstance(fork, dict) or (fork.get("parent") or {}).get("full_name") != REPO:
        return None, f"l'account {nome} non ha un fork di {REPO}"
    return nome, ""


def _leggi(root: Path, ident: str, impronta: str) -> Tuple[Dict[str, Any], bytes]:
    """La scheda e il diff di un lavoro. ValueError col motivo se non sono quelli dell'`impronta` approvata."""
    pezzi: List[bytes] = []
    for coda in (".json", ".diff"):
        try:
            fd = os.open(root / lavoro.CARTELLA / f"{ident}{coda}", os.O_RDONLY | os.O_NOFOLLOW)
        except OSError:
            raise ValueError("non trovo le modifiche di questo lavoro") from None
        with os.fdopen(fd, "rb") as f:
            pezzi.append(f.read())
    scheda = json.loads(pezzi[0])
    vera = hashlib.sha256(pezzi[1]).hexdigest()
    if vera != scheda["impronta"] or vera[:lavoro.IMPRONTA_CORTA] != impronta:
        raise ValueError("le modifiche non sono più quelle che ti ho mandato")
    # Una scheda di prima della #570 non dice se la raccolta era intera: vale come rovinata (S-2 di M1 sulla #570).
    esclusi = scheda.get("esclusi")
    if (not re.fullmatch(r"[0-9a-f]{40}", scheda["commit"]) or type(scheda["quando"]) is not int
            or type(scheda.get("incompleto")) is not bool or type(esclusi) is not int or esclusi < 0):
        raise ValueError("la scheda di questo lavoro è rovinata")
    return scheda, pezzi[1]


def forme(segreto: str) -> List[bytes]:
    """Un segreto com'è, al contrario, in esadecimale e in base64 (le tre posizioni in cui può
    cominciare; si tolgono i caratteri ai bordi, che dipendono da quello che c'è intorno)."""
    s = segreto.encode("utf-8")
    trovate = [s, s[::-1], s.hex().encode(), s.hex().upper().encode()]
    for salto in range(3):
        b = base64.b64encode(b"\0" * salto + s).rstrip(b"=")[4 if salto else 0:-1]
        trovate += [b, b.translate(bytes.maketrans(b"+/", b"-_"))]
    return trovate


def ha_segreti(diff: bytes, segreti: List[str]) -> bool:
    """Si guarda quello che la PR aggiunge: righe nuove e nomi dei file. Il resto è già pubblico, e le chiavi
    finte dei test farebbero rifiutare ogni modifica lì vicino (V-1 della verifica esterna #564). Unite,
    perché un segreto spezzato su più righe resta un segreto."""
    nuove = re.findall(rb"^(?:\+|diff --git )(.*?)\r?$", diff, re.M)
    return any(SEGRETO.search(t) or any(f in t for s in segreti for f in forme(s))
               for t in (b"\n".join(nuove), b"".join(nuove)))


def _git(cartella: Path, *argomenti: str, ingresso: bytes = b"", token: str = "") -> bytes:
    """Git nel repo usa-e-getta: nessuna configurazione dell'operatore, nessun hook, mai una domanda."""
    env = {"PATH": f"/opt/homebrew/bin:{gabbia.PATH_MINIMO}", "HOME": str(cartella), "LC_ALL": "C",
           "GIT_DIR": str(cartella / "git"), "GIT_CONFIG_NOSYSTEM": "1", "GIT_ATTR_NOSYSTEM": "1",
           "GIT_CONFIG_GLOBAL": "/dev/null", "GIT_TERMINAL_PROMPT": "0", "GIT_ASKPASS": "/usr/bin/false"}
    for nome in ("HTTPS_PROXY", "https_proxy", "SSL_CERT_FILE", "GIT_SSL_CAINFO"):
        if nome in os.environ:
            env[nome] = os.environ[nome]
    if token:
        chiave = base64.b64encode(f"x-access-token:{token}".encode()).decode()
        env.update({"GIT_CONFIG_COUNT": "1", "GIT_CONFIG_KEY_0": f"http.{GITHUB}/.extraHeader",
                    "GIT_CONFIG_VALUE_0": f"Authorization: Basic {chiave}"})
    return subprocess.run(["git", *argomenti], input=ingresso, capture_output=True, env=env, cwd=cartella,
                          timeout=60, check=True).stdout


def _commit(root: Path, cartella: Path, scheda: Dict[str, Any], diff: bytes, titolo: str, nome: str) -> str:
    """Il commit con le modifiche, in un repo nudo. ValueError se non viene uguale al diff."""
    _git(cartella, "init", "-q", "--bare", "--template=", str(cartella / "git"))
    oggetti = subprocess.run(["git", "-C", str(root), "rev-parse", "--path-format=absolute", "--git-path", "objects"],
                             capture_output=True, text=True, timeout=30, check=True).stdout.strip()
    (cartella / "git" / "objects" / "info" / "alternates").write_text(oggetti + "\n", encoding="utf-8")
    base = scheda["commit"]
    _git(cartella, "read-tree", base)
    _git(cartella, "apply", "--cached", "-", ingresso=diff)
    albero = _git(cartella, "write-tree").decode().strip()
    if _git(cartella, *lavoro.DIFF, "--binary", base, albero, "--") != diff:
        raise ValueError("il diff ricalcolato non è uguale a quello che ti ho mandato")
    chi = f"{nome} <{nome}@users.noreply.github.com>"
    data = f"{scheda['quando']} +0000"
    oggetto = f"tree {albero}\nparent {base}\nauthor {chi} {data}\ncommitter {chi} {data}\n\n{titolo}\n"
    return _git(cartella, "hash-object", "-t", "commit", "-w", "--stdin", ingresso=oggetto.encode()).decode().strip()


def perche_no(diff: bytes, incompleto: bool = False) -> str:
    """Perché queste modifiche non si possono proporre, guardando solo i file; "" se si può. `incompleto`: la
    raccolta non ha visto tutta la copia (S-2 del secondo passaggio di M1 sulla #567)."""
    if incompleto:
        return "git non ha letto bene tutta la copia, quindi può mancare qualcosa"
    if re.search(rb"^GIT binary patch$", diff, re.M) or lavoro.ha_invisibili(diff):
        return "ci sono file binari, caratteri invisibili o spazi strani, che nessuno può leggere"
    if any(agisce_da_solo(f) for f in lavoro.file_del_diff(diff)) or any(
            "collegamento" in n or "altro repo" in n for n in lavoro.note_del_diff(diff).values()):
        return ("ci sono file nascosti, istruzioni per gli agenti, collegamenti, script della catena di controllo "
                "o moduli che prendono il posto di altri: agiscono appena si scarica il ramo")
    return ""


def agisce_da_solo(nome: str) -> bool:
    """Un file che verrebbe letto o eseguito appena scaricato il ramo, prima di ogni review."""
    return bool(NON_PROPONIBILI.match(nome)) or not IN_RADICE.match(nome) or lavoro.prende_il_posto(nome)


def _nome(nome: str) -> str:
    """Il nome di un file in un testo pubblico: niente che GitHub interpreti (link, menzioni, codice)."""
    return re.sub(r"[^\w .,/+-]", "?", nome)


def _testo(ident: str, scheda: Dict[str, Any], file: List[str], note: Dict[str, str]) -> str:
    """La descrizione della PR: solo fatti che conosce Gas, niente del compito né della risposta."""
    righe = [f"Modifiche fatte da Gas da solo, in una copia del codice dentro la gabbia (lavoro `{ident}`), e "
             "proposte dall'operatore.", "",
             "**Leggere il diff qui su GitHub prima di scaricarlo.** Scaricare il ramo o lanciare i test esegue "
             "questo codice fuori dalla gabbia.", "",
             f"- parte da: {scheda['commit']}", f"- impronta del diff (sha256): `{scheda['impronta']}`",
             f"- file cambiati: {len(file)}"]
    if scheda.get("esclusi"):                # S-3 del secondo passaggio di M1 sulla #567
        righe.append(f"- **file nuovi che `.gitignore` esclude, e che qui non ci sono**: {scheda['esclusi']} (cache e "
                     "ambienti Python non contati)")
    if note:
        righe += ["", f"File da guardare per primi ({len(note)}):",
                  *(f"- `{_nome(f)[:200]}` ({perche})" for f, perche in list(note.items())[:NOTE_MAX])]
        if len(note) > NOTE_MAX:
            righe.append(f"- e altri {len(note) - NOTE_MAX}")
    return "\n".join(righe + ["", "Da non mergiare così: va ripresa con la catena di sempre (revisore, CI, bot, "
                              "verifica esterna)."])


def avvia(root: Path, ident: str, impronta: str, chi: int) -> str:
    """Per `/proponi_…`: la PR in un processo suo, che alla fine scrive in privato solo a `chi`. Il bot legge un
    messaggio alla volta, e con GitHub lento `/ferma` e `/blocca` aspetterebbero (V-1 del bot sulla #567).
    Ritorna la risposta per l'operatore. Mai eccezioni."""
    if not ID_LAVORO.fullmatch(ident) or not IMPRONTA.fullmatch(impronta) or not pronta():
        return proponi(root, ident, impronta)[1]             # risponde subito, senza rete
    try:
        lavoro.lancia_gas(root, ["proponi", ident, impronta, "--chi", str(int(chi))])
    except (OSError, ValueError) as e:
        return f"PR non aperta: il processo non è partito ({type(e).__name__})."
    return "Ricevuto: preparo la pull request. Ti scrivo in privato quando è aperta, o se non riesco."


def proponi(root: Path, ident: str, impronta: str, token: Path = TOKEN,
            token_claude: Path = lavoro.TOKEN) -> Tuple[bool, str]:
    """La PR con le modifiche del lavoro `ident`, se sono quelle di `impronta`. (riuscito, risposta per
    l'operatore). Mai eccezioni."""
    if not ID_LAVORO.fullmatch(ident) or not IMPRONTA.fullmatch(impronta):
        return False, "Dimmi quale lavoro: il comando giusto arriva dopo le modifiche, con la loro impronta."
    if not pronta(token):
        return False, f"Manca il token GitHub di Gas ({token}): passi in scripts/gabbia/LEGGIMI.md."
    try:
        segreto, motivo = lavoro.leggi_token(token, "GitHub di Gas")
        if segreto is None:
            return False, f"PR non aperta: {motivo}."
        scheda, diff = _leggi(Path(root).resolve(), ident, impronta)
        if motivo := perche_no(diff, scheda["incompleto"]):
            return False, f"PR non aperta: {motivo}. La prepara un agente, a mano."
        claude, motivo = lavoro.leggi_token(token_claude)
        if claude is None and os.path.lexists(token_claude):     # c'è ma non si legge: non lo si può cercare
            return False, f"PR non aperta: {motivo}."
        if ha_segreti(diff, [s for s in (segreto, claude) if s]):
            return False, "PR non aperta: nelle modifiche c'è qualcosa che sembra una chiave o un token."
        nome, motivo = _account(segreto)
        if nome is None:
            return False, f"PR non aperta: {motivo}."
        # Il ramo porta con sé la storia da cui parte: se non è già tutta in main, nella PR finirebbe altro,
        # anche non pubblico (R-1130G-2).
        _, confronto, _ = _http("GET", f"/repos/{REPO}/compare/{scheda['commit']}...{RAMO_BASE}?per_page=1", segreto)
        if not isinstance(confronto, dict) or confronto.get("status") not in ("ahead", "identical"):
            return False, f"PR non aperta: il codice da cui era partito il lavoro non è in {RAMO_BASE} su {REPO}."
        file, note = lavoro.file_del_diff(diff), lavoro.note_del_diff(diff)
        nomi = [f.rsplit("/", 1)[-1] for f in file[:FILE_NEL_TITOLO]]
        titolo = ("Gas: " + _nome(", ".join(nomi) + (" e altri" if len(file) > len(nomi) else "")))[:TITOLO_MAX]
        # Due tocchi di fila sono due processi: il secondo aspetta e trova la PR già aperta (R-1143G-1).
        turno = lavoro._prendi_lucchetto(root, attesa=ATTESA_TURNO, nome=LUCCHETTO)
        if turno is None:
            return False, "C'è già una pull request in preparazione: riprova fra qualche minuto."
        try:
            with tempfile.TemporaryDirectory(prefix="gas-pr-") as t:
                sha = _commit(Path(root).resolve(), Path(t), scheda, diff, titolo, nome)
                _git(Path(t), "push", "-q", f"{GITHUB}/{nome}/{REPO.split('/')[1]}.git",
                     f"{sha}:refs/heads/gas/{ident}", token=segreto)
            return _apri(segreto, nome, ident, titolo, _testo(ident, scheda, file, note))
        finally:
            os.close(turno)
    except subprocess.CalledProcessError as e:
        passo = next((a for a in e.cmd[1:] if a in ("apply", "push", "read-tree")), "")
        log.warning("proposta: git %s non riuscito (codice %s)", passo or "?", e.returncode)
        return False, "PR non aperta: " + {
            # GitHub rifiuta anche un ramo che porta nel fork workflow nuovi di main.
            "push": "GitHub ha rifiutato il ramo. Se le modifiche non toccano .github/workflows (questo token non "
                    "può cambiarli), entra con l'account di Gas nel suo fork, premi «Sync fork» e riprova",
            "apply": "le modifiche non si applicano al codice da cui era partito il lavoro",
            "read-tree": "il codice da cui era partito il lavoro non c'è più"}.get(passo, "git si è fermato") + "."
    except ValueError as e:                      # JSON rovinato compreso: il suo testo non dice niente di privato
        return False, f"PR non aperta: {e}." if type(e) is ValueError else "PR non aperta: scheda del lavoro rovinata."
    except Exception as e:  # §9
        log.warning("proposta: errore interno (%s)", type(e).__name__)
        return False, f"PR non aperta: errore interno ({type(e).__name__})."


def _apri(segreto: str, nome: str, ident: str, titolo: str, testo: str) -> Tuple[bool, str]:
    testa = f"{nome}:gas/{ident}"
    codice, pr, _ = _http("POST", f"/repos/{REPO}/pulls", segreto, {
        "title": titolo, "body": testo, "head": testa, "base": RAMO_BASE, "maintainer_can_modify": True})
    if codice == 422:                            # c'è già: stesso ramo, stesso commit
        codice, elenco, _ = _http("GET", f"/repos/{REPO}/pulls?state=all&head={testa}", segreto)
        pr = elenco[0] if isinstance(elenco, list) and elenco else None
    numero = pr.get("number") if isinstance(pr, dict) else None
    if codice not in (200, 201) or not isinstance(numero, int):
        return False, "Il ramo è sul fork di Gas, ma GitHub non ha aperto la PR: riprova con lo stesso comando."
    indirizzo = f"{GITHUB}/{REPO}/pull/{numero}"
    if pr.get("state") == "closed":
        return False, f"La PR di questo lavoro c'è già, ed è chiusa: {indirizzo}"
    return True, f"PR aperta: {indirizzo}\nNon si può mergiare così: va ripresa con revisore, CI e bot."

"""Un lavoro di sviluppo nella gabbia (fetta 3, decisione 9 dell'operatore del 20-12, §8 di
`reports/proposta_comandi_mac.md`): Gas avvia `claude -p` in una copia del repo, dentro la gabbia.

Il giro di un lavoro (`esegui`):
1. si parte solo se non c'è lo STOP, la sonda dice che la gabbia tiene e il forte è sotto il suo
   tetto di oggi;
2. il kernel prende la porta della gabbia (il turno) e fa la copia: `git clone --no-local` senza
   collegamenti fisici, più il programma `claude`; poi passa tutto al gruppo e non ci entra più;
3. `claude -p` lavora nella copia come utente separato. Il compito e il token gli arrivano
   dall'ingresso, mai dagli argomenti (visibili con `ps`) né da un file della copia;
4. si ferma per /ferma o /blocca, per il tetto dei token, o dopo un'ora senza output (decisione 4:
   nessun altro tetto). Fermare vuol dire uccidere tutti i processi dell'utente separato;
5. finito il lavoro la rete si chiude, e il diff lo produce `git` dentro la gabbia con una cartella
   git nuova e la base mandata da Gas: di quello che ha lasciato il lavoro si leggono solo i file, così
   non parte niente di suo e non può falsare il confronto (R-1103G-1, V-1 della verifica esterna #562).
   Il kernel ne riceve il testo (§5, regola 1) e lo salva fuori dalla copia con la sua impronta (regola
   4). I test fatti nella gabbia sono un'indicazione, non una prova: conta la CI;
6. la copia si svuota dentro la gabbia e si toglie.

Comandi dell'operatore: `/lavora <compito>` (o `python gas.py lavora`); `/ferma` ferma il lavoro in
corso e ne salva le modifiche; `/blocca` mette lo STOP, uccide subito tutto quello che gira nella
gabbia e non salva niente; `/sblocca` lo toglie. Il modello non ha nessuno di questi comandi, e la
cartella `.gas_gabbia` gli è negata.

Da qui niente esce dal Mac: il diff resta in `.gas_gabbia/`, e di un lavoro chiesto da Telegram
`gas.py` lo manda, in privato, solo a chi l'ha chiesto (fetta 4).

Il token di Claude è dedicato a questo uso (`claude setup-token`), sta in `TOKEN` (0600) e dentro la
gabbia è leggibile dal codice che ci gira: rischio dichiarato nella proposta, per questo è separato
da quello dell'operatore. Nella risposta e nel diario viene coperto, e un diff che lo contiene si
scarta (R-1103G-6).

Limiti del conto: un secondo `claude` lanciato nella gabbia con quel token non ci entra; di un lavoro
fermato a metà l'uscita dei sotto-agenti è una stima dal testo che si vede.

FAIL-SAFE §9: `esegui` non solleva mai eccezioni.
"""
from __future__ import annotations

import fcntl
import hashlib
import json
import logging
import os
import re
import selectors
import shutil
import socket
import stat
import subprocess
import sys
import threading
import time
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any, Callable, Dict, List, Optional, Tuple

import modules.gabbia as gabbia
from modules.gabbia import rete

log = logging.getLogger("gas.gabbia.lavoro")

# La cartella di gas.py: la usa il processo del lavoro, quindi anche il bot (V-4 della verifica esterna
# #561: con due cartelle diverse /ferma e /blocca non arriverebbero al lavoro).
RADICE = gabbia.RADICE
CARTELLA = ".gas_gabbia"             # nella cartella di Gas: diario e diff dei lavori (0700)
STOP = "STOP"                        # in CARTELLA: nessun lavoro parte, quello in corso si ferma
BLOCCATO = "bloccato"                # in CARTELLA: l'ultimo /blocca; resta anche dopo /sblocca
FERMA = "ferma"                      # in CARTELLA: ferma i lavori chiesti prima della sua data
PARTENZA = "partenza"                # in CARTELLA: quando /lavora ha lanciato l'ultimo lavoro
LUCCHETTO = "lavoro.lock"            # in CARTELLA: lo tiene il processo del lavoro, dall'inizio alla fine
PARTENZA_MAX = 30.0                  # secondi fra /lavora e il lucchetto preso dal suo processo
ATTESA_TURNO = 120.0                 # secondi ad aspettare che finisca un doctor in corso
GIORNI_DIARIO = 7                    # poi il diario di un lavoro si cancella; i diff restano
TOKEN = Path.home() / ".config" / "gas" / "claude_gabbia_token"
SITI_CLAUDE = frozenset({"api.anthropic.com"})
SILENZIO_MAX = 3600.0                # secondi senza output (decisione 4)
GIRO = 1.0                           # ogni quanto si guardano STOP, tetto, disco e silenzio
LIBERO_MIN = 5_000_000_000           # byte: con meno spazio sul disco il lavoro si ferma; la raccolta, a un quinto
CODA = 5.0                           # secondi per l'uscita rimasta, quando il comando è finito
MESSAGGI_MAX = 5000                  # messaggi di claude tenuti nel conto; i più vecchi si sommano
COMPITO_MAX = 8000                   # caratteri
RIGA_MAX = 4_000_000                 # byte di una riga di stream-json tenuti in memoria
DIARIO_MAX = 50_000_000              # byte dell'uscita salvata
DIFF_MAX = 5_000_000                 # byte del diff
TEMPO_BREVE = 120.0                  # secondi per raccogliere il diff e per svuotare la copia
RISPOSTA_MAX = 4000                  # caratteri della risposta finale riportata

# La copia l'ha fatta l'operatore, quindi git la rifiuterebbe come «di un altro» senza
# `safe.directory`.
AMBIENTE = (
    'export PATH="/opt/homebrew/bin:$PATH" GIT_TERMINAL_PROMPT=0 GIT_ATTR_NOSYSTEM=1 '
    'GIT_CONFIG_COUNT=1 GIT_CONFIG_KEY_0=safe.directory GIT_CONFIG_VALUE_0="*"; '
    'cd gas || exit 66; ')
# Il primo rigo dell'ingresso è il token, il resto è il compito. `read` legge un byte alla volta,
# quindi a claude resta esattamente il compito.
AVVIO = (
    'IFS= read -r CLAUDE_CODE_OAUTH_TOKEN || exit 65; export CLAUDE_CODE_OAUTH_TOKEN; '
    'export CLAUDE_CONFIG_DIR="$HOME/claude" CLAUDE_CODE_TMPDIR="$TMPDIR" '
    'CLAUDE_CODE_CERT_STORE=bundled CLAUDE_CODE_DISABLE_NONESSENTIAL_TRAFFIC=1 '
    'DISABLE_TELEMETRY=1 DISABLE_ERROR_REPORTING=1 DISABLE_AUTOUPDATER=1 '
    'CLAUDE_CODE_DISABLE_OFFICIAL_MARKETPLACE_AUTOINSTALL=1 ENABLE_CLAUDEAI_MCP_SERVERS=false; '
    + AMBIENTE +
    'exec ../claude -p --model "$0" --output-format stream-json --verbose '
    '--include-partial-messages --permission-mode bypassPermissions --permission-prompts none '
    '--setting-sources "" --strict-mcp-config --no-session-persistence')
# R-1103G-1, R-1106G-2, V-1 della verifica esterna #562: di quello che lascia il lavoro git legge solo i
# file. Il suo `.git` si toglie: contiene configurazione che git eseguirebbe (filtri, hook, fsmonitor) e
# oggetti che si possono falsificare, e una base falsa nasconderebbe delle modifiche. La base del
# confronto la manda Gas dall'ingresso, dopo il token: un pacchetto preso dal clone quando era ancora
# chiuso. Tutto sta in una cartella dal nome casuale: una dal nome fisso si potrebbe preparare prima
# (R-1107G-1). I `.git` di eventuali sotto-repo si tolgono, così i loro file restano nel diff (R-1106G-6);
# anche `.GIT`, che sul disco del Mac è la stessa cosa (R-1116G-1). Con le pipe con nome (`-type p`): un
# `.gitignore` fatto così terrebbe git fermo ad aspettare (V-4 della verifica esterna #562).
# Il token si cerca anche nei file binari, che nel diff sono compressi (R-1106G-4). Gli attributi scritti
# nella copia non valgono: `*.py -diff` renderebbe illeggibile il diff di un file di testo (R-1109G-2).
# Prima del diff escono due righe: quanti file nuovi `.gitignore` tiene fuori e i primi nomi (S-2 del
# secondo passaggio di M1 sulla #561), senza contare cache e ambienti Python (nome della cartella), che
# ogni lavoro crea.
# Una cartella che non si apre per git è solo un avviso, e le modifiche lì dentro sparirebbero (V-1 del
# secondo giro di verifica esterna #562). Quindi se `find` o `git add` si lamentano si raccoglie quello che
# si può e la lamentela esce nella terza riga: Gas dice che le modifiche possono essere incomplete.
# Fermarsi butterebbe un lavoro intero anche per un avviso innocuo, come un `.gitattributes` scritto male
# (V-1 del terzo giro). Anche un sotto-repo rimasto, che nasconde i suoi file, per git è un avviso.
# Di `git add` contano le sue righe, non quelle di chi lo lancia: il git di Apple scrive «git: warning: …»
# a ogni comando dentro la gabbia, e poi lavora normalmente (R-1118G-1).
# Il diff passa da un file, e se ne legge al più un byte oltre il tetto.
SENZA_CARTELLA, SENZA_BASE, COL_TOKEN = 66, 67, 68      # uscite della raccolta
LAMENTELA_MAX = 2000                                    # byte
# Le stesse opzioni le usa la PR (`proposta.py`), che ricalcola il diff e lo vuole uguale: per questo i nomi
# dei contenuti sono interi, quelli corti dipendono da quanti oggetti ha il repo.
DIFF = ("-c", "core.quotePath=false", "diff", "--no-color", "--no-ext-diff", "--no-textconv", "--no-renames",
        "--ignore-submodules=all", "--full-index")
_DIFF = " ".join(("git", *DIFF, "--cached "))
RACCOGLI = AMBIENTE + (
    'export GIT_CONFIG_GLOBAL=/dev/null XDG_CONFIG_HOME=/dev/null LC_ALL=C; '
    'mkdir -p "$TMPDIR"; D="$(mktemp -d "$TMPDIR/raccolta.XXXXXXXXXX")" || exit 66; '
    'chmod -R u+rwX .; '
    '/usr/bin/find . \\( -iname .git -o -type p \\) -prune -exec rm -rf {} + 2> "$D/cerca" && rm "$D/cerca"; '
    'IFS= read -r T && printf "%s" "$T" > "$D/segreto" || exit 66; '
    'git init -q --bare --template= "$D/git" && mkdir -p "$D/git/info" || exit 66; '
    'echo "* !diff !text !eol !crlf !ident !filter !working-tree-encoding" > "$D/git/info/attributes" || exit 66; '
    'export GIT_DIR="$D/git"; git index-pack --stdin > /dev/null && git read-tree "$0" || exit 67; '
    'export GIT_WORK_TREE="$PWD"; '
    'git add -A --ignore-errors 2> "$D/errori"; A=$?; '
    'L="$({ cat "$D/cerca" 2> /dev/null; '
    'grep -aE "^(warning|error|fatal): |: (Permission denied|Operation not permitted)$" "$D/errori"; } '
    '| head -c ' + str(LAMENTELA_MAX) + ' | tr "\\n" " ")"; '
    '[ $A = 0 ] && [ ! -e "$D/cerca" ] || L="${L:-qualcosa non si legge, codice $A}"; '
    + _DIFF + '--text "$0" -- | grep -aqF -f "$D/segreto" && exit ' + str(COL_TOKEN) + '; '
    'git ls-files -o -i --exclude-standard | grep -avE '
    '"(^|/)(__pycache__|\\.[a-z]+_cache|[^/]*\\.egg-info|\\.?venv)/" > "$D/esclusi"; '
    'wc -l < "$D/esclusi"; head -c ' + str(LAMENTELA_MAX) + ' "$D/esclusi" | tr "\\n" " "; echo; '
    'printf "%s\\n" "$L"; '
    + _DIFF + '--binary "$0" -- > "$D/diff" && exec head -c "$1" "$D/diff"')
# R-1103G-7: una cartella senza permessi fermerebbe `find`.
SVUOTA = 'chmod -R u+rwX "$0"; exec /usr/bin/find "$0" -mindepth 1 -delete'

ISTRUZIONI = """Lavori da solo in una copia del progetto Gas, dentro una gabbia: nessuno può rispondere
a domande. Leggi CLAUDE.md per le regole del codice, ma ignora le sue parti sul flusso di consegna:
qui non ci sono push, PR, revisore né /fine-task. Modifica i file nella cartella corrente e prova le
modifiche coi test; se ti serve un ambiente Python crealo in $TMPDIR. Non fare commit e non toccare
.git: il diff lo raccoglie Gas, senza i file che .gitignore esclude. Su un file che c'era già chmod non
funziona: se serve, ricrealo. Rete solo verso GitHub, PyPI, npm e qualche sito di documentazione. Alla
fine rispondi in italiano semplice, in poche righe: cosa hai cambiato, quali test hai lanciato e con che
esito, cosa resta da fare.

Compito dell'operatore:
"""


@dataclass
class Esito:
    ok: bool
    motivo: str
    ident: str = ""
    risposta: str = ""
    costo: float = 0.0
    diff: Optional[Path] = None
    impronta: str = ""               # sha256 dei byte del diff salvato
    file: List[str] = field(default_factory=list)            # file cambiati, letti dal diff
    invisibili: bool = False         # il diff aggiunge caratteri che ingannano chi legge
    binari: int = 0                  # file che nel diff non si leggono come testo
    esclusi: int = 0                 # file nuovi che .gitignore tiene fuori dal diff
    fuori_elenco: List[str] = field(default_factory=list)
    copie_rimaste: List[str] = field(default_factory=list)   # quelle che non si sono potute togliere
    interrotti: int = 0              # lavori di prima morti a metà, trovati alla partenza
    incompleto: bool = False         # git non ha letto tutta la copia: nel diff può mancare qualcosa
    lamentela: str = ""              # cosa ha scritto git: viene dalla gabbia
    note: Dict[str, str] = field(default_factory=dict)       # file da guardare per primi, e perché
    quali_esclusi: str = ""          # i primi nomi dei file esclusi


def _segno(root: Path, nome: str, dopo: float = 0.0) -> bool:
    """C'è il segno `nome`, messo dopo l'istante `dopo`? Un errore di lettura vale come sì (nel dubbio
    ci si ferma)."""
    try:
        return os.lstat(Path(root) / CARTELLA / nome).st_mtime >= dopo
    except FileNotFoundError:
        return False
    except OSError:
        return True


def _metti_segno(root: Path, nome: str) -> bool:
    try:
        os.makedirs(Path(root) / CARTELLA, mode=0o700, exist_ok=True)
        fd = os.open(Path(root) / CARTELLA / nome, os.O_WRONLY | os.O_CREAT | os.O_NOFOLLOW, 0o600)
        try:
            # L'ora del file system può essere qualche millisecondo indietro: un /ferma mandato subito
            # dopo /lavora sembrerebbe più vecchio della richiesta, e andrebbe perso.
            ora = time.time_ns()
            os.utime(fd, ns=(ora, ora))
        finally:
            os.close(fd)
        return True
    except OSError:
        return False


def _prendi_lucchetto(root: Path, attesa: float = 0.0, nome: str = LUCCHETTO) -> Optional[int]:
    """Il lucchetto del lavoro, o quello di `nome` (si libera da sé se il processo muore). None se un altro
    lo tiene."""
    os.makedirs(Path(root) / CARTELLA, mode=0o700, exist_ok=True)
    fd = os.open(Path(root) / CARTELLA / nome, os.O_RDWR | os.O_CREAT | os.O_NOFOLLOW, 0o600)
    scade = time.monotonic() + attesa
    while True:
        try:
            fcntl.flock(fd, fcntl.LOCK_EX | fcntl.LOCK_NB)
            return fd
        except OSError:
            if time.monotonic() >= scade:
                os.close(fd)
                return None
            time.sleep(0.05)


def in_corso(root: Path) -> bool:
    """C'è un lavoro, anche appena lanciato da /lavora? Il doctor non conta. Mai eccezioni."""
    try:
        if _segno(root, PARTENZA, dopo=time.time() - PARTENZA_MAX):
            return True
        if not os.path.lexists(Path(root) / CARTELLA / LUCCHETTO):
            return False
        fd = _prendi_lucchetto(root)
        if fd is None:
            return True
        os.close(fd)
        return False
    except OSError:
        return True


def blocca(root: Path) -> Tuple[bool, str]:
    """`/blocca`: lo STOP resta finché l'operatore non sblocca. Il kill parte subito, anche se il
    processo che segue il lavoro è morto: fermare vince sul turno. (riuscito, risposta). Mai eccezioni."""
    messo = _metti_segno(root, STOP)
    segnato = _metti_segno(root, BLOCCATO)   # così un /sblocca mandato subito dopo non salva il lavoro in
    _metti_segno(root, FERMA)                # corso, né le sue modifiche (V-1 del bot su 42b5072a)
    ucciso = _uccidi()
    if not messo:
        return False, ("⚠️ Non riesco a scrivere lo STOP: un lavoro nuovo potrebbe partire. Controlla "
                       f"la cartella {CARTELLA} in {root}.")
    if ucciso and segnato:
        return True, "Gabbia bloccata: fermato quello che girava, non parte più niente. /sblocca per riaprire."
    testo = "Gabbia bloccata: non parte più niente."
    if not ucciso:
        testo += (" ⚠️ Non ho potuto uccidere i processi nella gabbia (comando rifiutato o gabbia non installata). "
                  "Un lavoro in corso si ferma da sé fra poco; se qualcosa continua, riavvia il Mac.")
    if not segnato:                          # S-3 di M1 sulla #570
        testo += (" ⚠️ Non riesco a segnare il lavoro in corso: aspetta che ti risponda prima di /sblocca, o le sue "
                  "modifiche potrebbero restare salvate.")
    return False, testo


def sblocca(root: Path) -> Tuple[bool, str]:
    try:
        (Path(root) / CARTELLA / STOP).unlink(missing_ok=True)
    except OSError:
        return False, "Non riesco a togliere lo STOP: la gabbia resta bloccata."
    # S-4 di M1 sulla #570: se l'ora del Mac è tornata indietro, un segno «di domani» fermerebbe ogni lavoro nuovo
    # fino a domani. Si riporta a adesso, ma non con un lavoro che si sta chiudendo: per lui /blocca vale (R-1153G-1).
    futuri = [nome for nome in (BLOCCATO, FERMA) if _segno(root, nome, dopo=time.time() + 1)]
    if futuri and (in_corso(root) or not all([_metti_segno(root, nome) for nome in futuri])):
        return False, ("Lo STOP è tolto, ma l'ora del Mac è cambiata e i lavori nuovi restano fermi: rimanda /sblocca "
                       "fra un minuto, quando il lavoro in corso ha finito.")
    return True, "Gabbia sbloccata: i lavori possono ripartire."


def ferma(root: Path, madre: Path = gabbia.CARTELLA_MADRE) -> Tuple[bool, str]:
    """`/ferma` e `python gas.py ferma`: ferma il lavoro in corso, anche se è ancora ai controlli o alla
    copia. Il segno porta la sua data: un lavoro chiesto dopo non lo guarda (R-1103G-2). (riuscito,
    risposta); risposta vuota se non c'era niente da fermare. Mai eccezioni."""
    lucchetto = None
    try:
        if not in_corso(root):
            if not _interrotti(root, madre):
                return True, ""
            lucchetto = _prendi_lucchetto(root)      # finché è nostro non parte un altro lavoro (R-1114G-4)
        if lucchetto is None:
            if _metti_segno(root, FERMA):
                return True, "Fermo il lavoro nella gabbia: le modifiche fatte finora restano."
            return False, f"⚠️ Non riesco a scrivere in {CARTELLA}: usa «blocca», che uccide i processi."
        # V-2 della verifica esterna #561: il processo che seguiva il lavoro è morto (Mac spento, kill), e
        # nella gabbia può girare ancora qualcosa. Le modifiche non si possono più raccogliere.
        turno = rete.proxy_della_gabbia(frozenset())     # V-1 del bot su 25a12345: il kill è di chi ha il turno
        try:
            turno.avvia()
        except OSError:
            return False, ("⚠️ Un lavoro nella gabbia si era interrotto, e adesso c'è un controllo in corso, che comincia "
                           "uccidendo quello che era rimasto. Riprova fra un minuto; se serve subito, «blocca».")
        try:
            ucciso = _uccidi()
        finally:
            turno.ferma()
        if ucciso:
            return True, ("Un lavoro nella gabbia si era interrotto: ho ucciso quello che poteva girare ancora. "
                          "Le sue modifiche sono perse.")
        return False, ("⚠️ Un lavoro nella gabbia si è interrotto e non riesco a uccidere i processi: "
                       "riavvia il Mac.")
    except OSError:
        return False, f"⚠️ Non riesco a leggere {CARTELLA}: usa «blocca», che uccide i processi."
    finally:
        if lucchetto is not None:
            os.close(lucchetto)


FINE = b"[fine]\n"                    # ultima riga del diario: il lavoro è arrivato in fondo


def _interrotti(root: Path, madre: Path) -> List[str]:
    """Le copie di lavoro rimaste senza che il loro lavoro sia finito (R-1114G-2: una copia che non si è
    potuta togliere non vuol dire modifiche perse). Senza diario il lavoro non era mai partito: il diario si
    apre prima di lanciare claude (V-2 del bot su 42b5072a)."""
    interrotti = []
    try:
        for copia in [p for p in madre.iterdir() if p.name.startswith("g-") and gabbia.copia_valida(p, madre)]:
            try:
                with open(root / CARTELLA / f"{copia.name}.jsonl", "rb") as f:
                    f.seek(-len(FINE), os.SEEK_END)
                    finito = f.read() == FINE
            except FileNotFoundError:
                continue
            except OSError:
                finito = False
            if not finito:
                interrotti.append(copia.name)
    except OSError:
        pass
    return interrotti


in_mano = threading.Event()          # questo processo ha il lucchetto: Ctrl-C ferma solo il suo lavoro


def leggi_token(percorso: Path = TOKEN, di: str = "di Claude per la gabbia") -> Tuple[Optional[str], str]:
    """(token, "") oppure (None, motivo). Il file deve essere solo dell'operatore (0600)."""
    try:
        fd = os.open(percorso, os.O_RDONLY | os.O_NOFOLLOW)
    except OSError:
        return None, f"manca il token {di} ({percorso})"
    with os.fdopen(fd, encoding="utf-8", errors="replace") as f:
        st = os.fstat(f.fileno())
        if not stat.S_ISREG(st.st_mode) or st.st_uid != os.getuid() or st.st_mode & 0o077:
            return None, f"{percorso} deve essere leggibile solo da te (chmod 600)"
        token = f.read(4096).strip()
    if not token or any(c.isspace() or not c.isprintable() for c in token):
        return None, f"{percorso} non contiene un token valido"
    return token, ""


def trova_claude() -> Optional[Path]:
    """Il programma `claude` vero (il comando è un collegamento verso la versione installata). Come il
    cervello forte: prima `GAS_CLAUDE_BIN`, perché un servizio di launchd ha un PATH corto."""
    trovato = (os.environ.get("GAS_CLAUDE_BIN", "").strip() or shutil.which("claude")
               or str(Path.home() / ".local" / "bin" / "claude"))
    try:
        vero = Path(trovato).expanduser().resolve(strict=True)
    except (OSError, RuntimeError):
        return None
    return vero if vero.is_file() and os.access(vero, os.X_OK) else None


def prepara_copia(root: Path, claude: Path, madre: Path) -> Tuple[Optional[Path], Tuple[str, bytes, str], str]:
    """(copia, base, motivo). La copia: `gas/` col repo, `claude`, `.tmp/`. La base del confronto: nome
    dell'albero di partenza, pacchetto dei suoi oggetti e commit. Tutto prima del passaggio al gruppo, quando la
    copia è ancora chiusa (§5, regole 2, 3 e 5), e dal clone: `~/Gas` intanto può cambiare."""
    copia = gabbia.crea_copia_vuota(madre)
    if copia is None:
        return None, ("", b"", ""), "copia non creata"
    git = ["git", "-c", "core.hooksPath=/dev/null", "-c", "protocol.file.allow=always"]
    opzioni: Dict[str, Any] = dict(capture_output=True, timeout=300, env={**os.environ, "GIT_TERMINAL_PROMPT": "0"})
    try:
        os.mkdir(copia / ".tmp", 0o700)
        subprocess.run([*git, "clone", "--quiet", "--no-local", "--no-tags", "--single-branch",
                        str(root), str(copia / "gas")], check=True, stdin=subprocess.DEVNULL, **opzioni)
        nel_clone = [*git, "-C", str(copia / "gas")]
        subprocess.run([*nel_clone, "remote", "remove", "origin"], check=True, stdin=subprocess.DEVNULL, **opzioni)
        albero, commit = subprocess.run([*nel_clone, "rev-parse", "HEAD^{tree}", "HEAD"], check=True,
                                        stdin=subprocess.DEVNULL, **opzioni).stdout.split()
        pacco = subprocess.run([*nel_clone, "pack-objects", "--revs", "--stdout", "-q"], check=True,
                               input=albero + b"\n", **opzioni).stdout
        shutil.copyfile(claude, copia / "claude")
        os.chmod(copia / "claude", 0o750)
        if not gabbia.passa_al_gruppo(copia, madre):
            raise OSError("passaggio al gruppo non riuscito")
        return copia, (albero.decode("ascii"), pacco, commit.decode("ascii")), ""
    except (OSError, subprocess.SubprocessError, shutil.Error) as e:
        # la copia è ancora del solo operatore (il passaggio apre la cartella per ultima)
        shutil.rmtree(copia, ignore_errors=True)
        return None, ("", b"", ""), f"copia non preparata ({type(e).__name__})"


VOCI = ("input_tokens", "output_tokens", "cache_creation_input_tokens", "cache_read_input_tokens", "un_ora")
TOKEN_MAX = 10**9                    # per voce: nessun messaggio vero ne ha tanti


class _Contatore:
    """Legge lo stream-json di claude: risposta finale e costo, anche mentre lavora.

    R-1103G-4: nei messaggi completi `output_tokens` è un segnaposto; il numero vero arriva negli
    eventi parziali (`message_delta`). Per ogni messaggio vale il valore più alto visto per ogni voce.
    R-1106G-3: dei sotto-agenti non arrivano eventi parziali, quindi la loro uscita si stima dal testo
    (circa quattro caratteri per token) finché la riga finale non dà il costo vero."""

    def __init__(self, prezzo: Callable[[Dict[str, Any]], float],
                 dichiarato: Callable[[Any], float]) -> None:
        self._prezzo, self._dichiarato = prezzo, dichiarato
        self._usi: Dict[str, Dict[str, int]] = {}
        self._aperti: Dict[str, str] = {}   # messaggio in arrivo, per ogni (sotto)agente
        self._lettere: Dict[str, int] = {}  # caratteri scritti dai sotto-agenti, per messaggio
        self._chiusi = 0.0                  # costo dei messaggi usciti da `_usi`
        self.finale: Optional[Dict[str, Any]] = None

    def riga(self, riga: bytes) -> bool:
        """Conta una riga. False se è un evento parziale: ripete a pezzi quello che poi arriva intero,
        quindi nel diario non serve (e un token spezzato non si potrebbe coprire)."""
        try:
            d = json.loads(riga)
        except (ValueError, RecursionError):
            return True
        if not isinstance(d, dict):
            return True
        chi = str(d.get("parent_tool_use_id"))[:100]
        if d.get("type") == "result":
            self.finale = d
        elif d.get("type") == "assistant":
            self._messaggio(chi, d.get("message"))
        elif d.get("type") == "stream_event" and isinstance(d.get("event"), dict):
            evento = d["event"]
            if evento.get("type") == "message_start":
                self._messaggio(chi, evento.get("message"))
            elif evento.get("type") == "message_delta" and chi in self._aperti:
                self._somma(self._aperti[chi], evento.get("usage"))
            return False
        return True

    def _messaggio(self, chi: str, m: Any) -> None:
        if isinstance(m, dict) and m.get("id"):
            ident = self._aperti[chi] = str(m["id"])[:100]
            if chi != "None":                       # sotto-agente: una riga per ogni blocco di testo
                self._lettere[ident] = self._lettere.get(ident, 0) + len(json.dumps(m.get("content")))
                self._somma(ident, {"output_tokens": self._lettere[ident] // 4})
            self._somma(ident, m.get("usage"))
            if len(self._aperti) > MESSAGGI_MAX:
                self._aperti.pop(next(iter(self._aperti)))

    def _somma(self, ident: str, uso: Any) -> None:
        voci = self._usi.setdefault(ident, {})
        uso = uso if isinstance(uso, dict) else {}
        if isinstance(uso.get("cache_creation"), dict):
            uso = {**uso, "un_ora": uso["cache_creation"].get("ephemeral_1h_input_tokens")}
        for nome in VOCI:
            n = uso.get(nome)
            if isinstance(n, int) and not isinstance(n, bool) and n > voci.get(nome, 0):
                voci[nome] = min(n, TOKEN_MAX)
        if len(self._usi) > MESSAGGI_MAX:
            vecchio = next(iter(self._usi))
            self._lettere.pop(vecchio, None)
            self._chiusi += self._prezzo(self._usi.pop(vecchio))

    @property
    def al_lavoro(self) -> bool:
        """Claude ha scritto qualcosa? Se no, un errore di login è davvero del token."""
        return self._chiusi > 0 or any(u.get("output_tokens") for u in self._usi.values())

    @property
    def costo(self) -> float:
        """Il più alto fra la stima e quello dichiarato alla fine."""
        stimato = self._chiusi + sum(self._prezzo(u) for u in self._usi.values())
        return max(stimato, self._dichiarato(self.finale)) if self.finale else stimato


def _segui(argv: List[str], su_dati: Callable[[bytes], Optional[str]],
           da_fermare: Callable[[], Optional[str]], *, ingresso: bytes = b"",
           su_errori: Optional[Callable[[bytes], None]] = None, silenzio: float = float("inf"),
           massimo: float = float("inf")) -> Tuple[Optional[int], str]:
    """Lancia un comando nella gabbia e lo segue. (codice d'uscita, "") se finisce da solo, (None,
    motivo) se è stato fermato. Il kernel non tiene niente per conto suo: ogni pezzo va a `su_dati`,
    che può fermare tutto rispondendo un motivo. Senza `su_errori` gli errori si buttano. Alla fine,
    sempre, si uccidono i processi rimasti nella gabbia."""
    # Sessione nuova e niente ingresso ereditato: nella gabbia non arriva il terminale.
    p = subprocess.Popen(argv, stdin=subprocess.PIPE if ingresso else subprocess.DEVNULL,
                         stdout=subprocess.PIPE, cwd="/", start_new_session=True,
                         stderr=subprocess.PIPE if su_errori else subprocess.DEVNULL,
                         env={"PATH": gabbia.PATH_MINIMO})
    if p.stdin is not None:      # in un thread: se nessuno legge, qui non ci si ferma
        threading.Thread(target=_scrivi, args=(p.stdin, ingresso), daemon=True).start()
    motivo, inizio = "", time.monotonic()
    ultimo, uscito = inizio, 0.0
    try:
        with selectors.DefaultSelector() as sel:
            for flusso in filter(None, (p.stdout, p.stderr)):
                sel.register(flusso, selectors.EVENT_READ)
            while sel.get_map() and not motivo:
                finito = p.poll() is not None     # letto PRIMA: dopo, un giro vuoto vuol dire fine
                pronti = sel.select(0 if finito else GIRO)
                for chiave, _ in pronti:
                    dati = os.read(chiave.fd, 65536)
                    if not dati:
                        sel.unregister(chiave.fileobj)
                        continue
                    ultimo = time.monotonic()     # ogni byte, anche sugli errori, è un segno di vita
                    if chiave.fileobj is p.stdout:
                        motivo = motivo or su_dati(dati) or ""
                    elif su_errori:
                        su_errori(dati)
                adesso = time.monotonic()
                motivo = motivo or da_fermare() or ""
                if not motivo and adesso - ultimo > silenzio:
                    motivo = f"nessun output da {int(silenzio // 60)} minuti"
                if not motivo and adesso - inizio > massimo:
                    motivo = "tempo massimo superato"
                uscito = uscito or (adesso if finito else 0.0)
                if finito and (not pronti or adesso - uscito > CODA):
                    break                         # chi è rimasto vivo non tiene aperto il lavoro
    finally:
        _uccidi()
        for flusso in filter(None, (p.stdout, p.stderr)):
            flusso.close()
        try:
            codice: Optional[int] = p.wait(timeout=30)
        except subprocess.TimeoutExpired:
            codice, motivo = None, motivo or "il comando non si è chiuso"
    return (None, motivo) if motivo else (codice, "")


def _scrivi(flusso: Any, dati: bytes) -> None:
    try:
        with flusso:
            flusso.write(dati)
    except OSError:
        pass                     # il comando è finito prima di leggere tutto


def _uccidi() -> bool:
    """Uccide i processi dell'utente separato. False se `sudo` ha rifiutato o non è partito; niente da
    uccidere va bene."""
    try:
        r = gabbia._corri(gabbia.argv_uccidi_tutti(), timeout=gabbia.TIMEOUT_PULIZIA, cwd="/", text=True,
                          stdin=subprocess.DEVNULL, env={"PATH": gabbia.PATH_MINIMO})
    except (OSError, subprocess.SubprocessError):
        log.warning("gabbia: kill dei processi non partito")
        return False
    if r.returncode and "sudo" in (r.stderr or ""):
        log.warning("gabbia: kill dei processi rifiutato da sudo")
        return False
    return True


def _nella_gabbia(copia: Path, madre: Path, argv: List[str], massimo: int,
                  da_fermare: Callable[[], Optional[str]] = lambda: None,
                  ingresso: bytes = b"") -> Tuple[Optional[int], bytes, str]:
    """Un comando breve nella gabbia: (codice d'uscita, uscita, ""), oppure (None, b"", motivo) se è
    stato fermato o se l'uscita supera `massimo` byte."""
    comando = gabbia.argv_gabbia(argv, copia, madre)
    if comando is None:
        return None, b"", "comando della gabbia non valido"
    pezzi: List[bytes] = []

    def tieni(dati: bytes) -> Optional[str]:
        pezzi.append(dati)
        return f"oltre {massimo // 1_000_000} MB: perse" if sum(map(len, pezzi)) > massimo else None
    codice, motivo = _segui(comando, tieni, da_fermare, ingresso=ingresso, massimo=TEMPO_BREVE)
    return codice, b"" if motivo else b"".join(pezzi), motivo


def _svuota(copia: Path, madre: Path) -> bool:
    """La copia la svuota l'utente separato (i file sono suoi); il kernel toglie la cartella vuota."""
    _nella_gabbia(copia, madre, ["/bin/sh", "-c", SVUOTA, str(copia)], 65536)
    try:
        os.rmdir(copia)
        return True
    except OSError:
        log.warning("gabbia: copia %s non tolta", copia.name)
        return False


def _togli_vecchi(cartella: Path, madre: Path) -> List[str]:
    """Copie lasciate da un lavoro interrotto (Mac spento, processo ucciso) e diari vecchi. Si chiama
    solo col turno in mano: un lavoro alla volta, quindi qui una copia è per forza un resto. Ritorna
    quelle che non si sono potute togliere."""
    rimaste: List[str] = []
    try:
        for copia in [p for p in madre.iterdir() if gabbia.copia_valida(p, madre)]:
            st = os.lstat(copia)
            if st.st_uid == os.getuid() and not st.st_mode & 0o077:
                # R-1106G-5: mai aperta al gruppo, quindi l'utente separato non ci può entrare e dentro
                # c'è solo roba del kernel
                shutil.rmtree(copia, ignore_errors=True)
                tolta = not os.path.lexists(copia)
            else:
                tolta = _svuota(copia, madre)
            if not tolta:
                rimaste.append(str(copia))
        for diario in cartella.glob("g-*.jsonl"):
            # il diario di una copia che non si è potuta togliere serve ancora a `_interrotti` (V-3 del bot sulla #570)
            if diario.lstat().st_mtime < time.time() - GIORNI_DIARIO * 86400 and not (madre / diario.stem).exists():
                diario.unlink()
    except OSError:
        pass
    return rimaste


def esegui(root: Path, compito: str, *, modello: str, tetto_superato: Callable[[], bool],
           registra: Callable[[float], bool], chiesto: Optional[float] = None,
           madre: Path = gabbia.CARTELLA_MADRE, sonda: Callable[[], Tuple[bool, str]] = gabbia.sonda,
           token: Path = TOKEN, claude: Optional[Path] = None) -> Esito:
    """Un lavoro dall'inizio alla fine (vedi in testa al modulo). `registra(usd)` aggiunge al conto
    di oggi del forte e dice False se non ci riesce: allora il lavoro si ferma (mai consumare senza
    conto). `chiesto`: quando l'operatore l'ha chiesto; un /ferma da lì in poi vale. Mai eccezioni."""
    lucchetto: Optional[int] = None
    chiesto = time.time() if chiesto is None else chiesto
    try:
        root = Path(root).resolve()
        lucchetto = _prendi_lucchetto(root, attesa=1.0)   # `in_corso` lo tiene per un istante
        if lucchetto is None:
            return Esito(False, "c'è già un lavoro nella gabbia")
        in_mano.set()
        (root / CARTELLA / PARTENZA).unlink(missing_ok=True)
        return _esegui(root, compito, modello, tetto_superato, registra, chiesto, madre, sonda, token, claude)
    except Exception as e:  # §9
        log.warning("lavoro nella gabbia interrotto: %s", type(e).__name__)
        return Esito(False, f"errore interno ({type(e).__name__})")
    finally:
        in_mano.clear()
        if lucchetto is not None:
            os.close(lucchetto)


def _esegui(root: Path, compito: str, modello: str, tetto_superato: Callable[[], bool],
            registra: Callable[[float], bool], chiesto: float, madre: Path,
            sonda: Callable[[], Tuple[bool, str]], token: Path, claude: Optional[Path]) -> Esito:
    def bloccato() -> bool:
        """/blocca da quando il lavoro è stato chiesto, anche se intanto è arrivato /sblocca."""
        return _segno(root, STOP) or _segno(root, BLOCCATO, dopo=chiesto)

    def arresto() -> Optional[str]:
        if bloccato():
            return "bloccato dall'operatore" + (" (/sblocca per riaprire)" if _segno(root, STOP) else "")
        return "fermato dall'operatore" if _segno(root, FERMA, dopo=chiesto) else None

    compito = compito.strip() if isinstance(compito, str) else ""
    if not compito or len(compito) > COMPITO_MAX or "\x00" in compito:
        return Esito(False, f"serve un compito di testo, al più {COMPITO_MAX} caratteri")
    if fermo := arresto():
        return Esito(False, fermo)
    if tetto_superato():
        return Esito(False, "il cervello forte ha raggiunto il tetto di oggi")
    segreto, motivo = leggi_token(token)
    if segreto is None:
        return Esito(False, motivo)
    programma = claude or trova_claude()
    if programma is None:
        return Esito(False, "il programma claude non si trova (GAS_CLAUDE_BIN)")
    ok, motivo = sonda()
    scade = time.monotonic() + ATTESA_TURNO
    while not ok and motivo.startswith(gabbia.NON_PROVATA) and time.monotonic() < scade and not arresto():
        time.sleep(min(5.0, 10 * GIRO))    # un doctor in corso: finisce da solo
        ok, motivo = sonda()
    if fermo := arresto():
        return Esito(False, fermo)
    if not ok:
        return Esito(False, f"la gabbia non è in regola: {motivo}")
    proxy = rete.proxy_della_gabbia(rete.SITI | SITI_CLAUDE)
    try:
        proxy.avvia()
    except OSError:
        return Esito(False, "la gabbia è occupata da un controllo: riprova fra un minuto")
    copia: Optional[Path] = None
    esito, rimaste = Esito(False, ""), []
    interrotti = len(_interrotti(root, madre))
    try:
        rimaste = _togli_vecchi(root / CARTELLA, madre)
        copia, base, esito.motivo = prepara_copia(root, programma, madre)
        esito.motivo = arresto() or esito.motivo or ""   # R-1103G-2: niente token dopo un arresto
        if copia is None or esito.motivo:
            return esito
        esito = _lavora(root, copia, madre, base, modello, segreto, compito, tetto_superato, registra,
                        arresto, bloccato, proxy)
        try:
            with open(root / CARTELLA / f"{copia.name}.jsonl", "ab") as diario:
                diario.write(FINE)
        except OSError:                          # disco pieno: l'esito vale lo stesso
            log.warning("gabbia: fine del lavoro non scritta nel diario")
        # S-4 di M1 sulla #562: un nome di sito può portare fuori il token, anche spezzato.
        nudo = re.sub(r"[^a-z0-9]", "", segreto.lower())
        esito.fuori_elenco = ["[nome con dentro il token]" if nudo in re.sub(r"[^a-z0-9]", "", s.lower()) else s
                              for s in proxy.fuori_elenco]
        if esito.motivo == LOGIN:
            esito.motivo += f" ({token})"
        return esito
    finally:
        proxy.elenco = frozenset()
        # Il kill di /blocca può arrivare quando si sta già svuotando la copia: si riprova (R-1149G-1).
        if copia is not None and not (_svuota(copia, madre) or bloccato() and _svuota(copia, madre)):
            rimaste.append(str(copia))
        esito.copie_rimaste, esito.interrotti = rimaste, interrotti
        _uccidi()
        proxy.ferma()
        if esito.diff is not None and bloccato():    # /blocca a modifiche già raccolte (S-1 di M1 sulla #570)
            _butta_diff(esito)
            esito.ok, esito.motivo = False, arresto() or esito.motivo


def _poco_disco(madre: Path, minimo: int) -> Optional[str]:
    return (f"spazio sul disco quasi finito, meno di {minimo // 1_000_000_000} GB"
            if shutil.disk_usage(madre).free < minimo else None)


LOGIN = "il token di Claude per la gabbia è scaduto o non valido"


def _lavora(root: Path, copia: Path, madre: Path, base: Tuple[str, bytes, str], modello: str, segreto: str, compito: str,
            tetto_superato: Callable[[], bool], registra: Callable[[float], bool],
            arresto: Callable[[], Optional[str]], bloccato: Callable[[], bool], proxy: Any) -> Esito:
    """Il lavoro vero, a copia pronta e turno preso: claude, conto, diff."""
    from brains.claude_cli import _login_scaduto
    ident, cartella, nascosto = copia.name, root / CARTELLA, segreto.encode("utf-8")
    comando = gabbia.argv_gabbia(["/bin/sh", "-c", AVVIO, modello], copia, madre)
    if comando is None:
        return Esito(False, "comando della gabbia non valido", ident)
    contatore, contato = _Contatore(prezzo_claude(modello), costo_dichiarato(modello)), 0.0
    errori, resto, scritti = b"", b"", 0

    def paga(minimo: float = 0.0) -> bool:
        nonlocal contato
        nuovo = contatore.costo - contato
        if nuovo > minimo:
            if not registra(nuovo):
                return False
            contato += nuovo
        return True

    def da_fermare() -> Optional[str]:
        if fermo := arresto():
            return fermo
        if not paga(0.01):
            return "conto del cervello forte non aggiornabile"
        if poco := _poco_disco(madre, LIBERO_MIN):           # S-3 di M1 sulla #561
            return poco
        return "tetto di oggi del cervello forte raggiunto" if tetto_superato() else None

    fd = os.open(cartella / f"{ident}.jsonl", os.O_WRONLY | os.O_CREAT | os.O_EXCL | os.O_NOFOLLOW, 0o600)
    with os.fdopen(fd, "wb") as diario:
        def scrivi(riga: bytes) -> None:
            nonlocal scritti
            if scritti + len(riga) <= DIARIO_MAX:
                diario.write(riga.replace(nascosto, b"[token]") + b"\n")
                scritti += len(riga) + 1

        def su_dati(dati: bytes) -> None:
            nonlocal resto
            *righe, resto = (resto + dati).split(b"\n")
            resto = resto[:RIGA_MAX]
            for riga in righe:
                if contatore.riga(riga):
                    scrivi(riga)

        def su_errori(dati: bytes) -> None:
            nonlocal errori
            errori = (errori + dati).replace(nascosto, b"[token]")[-2000:]   # coperto prima del taglio

        ingresso = (segreto + "\n" + ISTRUZIONI + compito + "\n").encode("utf-8")
        codice, motivo = _segui(comando, su_dati, da_fermare, ingresso=ingresso, su_errori=su_errori,
                                silenzio=SILENZIO_MAX)
        if contatore.riga(resto):
            scrivi(resto)
        scrivi(b"[errori] " + errori)
    proxy.elenco = frozenset()                 # finito il lavoro, finita la rete
    pagato = paga()
    finale = contatore.finale or {}
    testo = str(finale.get("result") or "") or errori.decode("utf-8", "replace").strip()[-500:]
    esito = Esito(False, motivo, ident, testo.replace(segreto, "[token]")[:RISPOSTA_MAX], contatore.costo)
    if not motivo:
        esito.ok = codice == 0 and bool(finale) and not finale.get("is_error")
        esito.motivo = ("finito" if esito.ok else LOGIN if _login_scaduto(testo) and not contatore.al_lavoro
                        else f"claude si è fermato con un errore (codice {codice})")
    if not pagato:
        esito.ok, esito.motivo = False, "conto del cervello forte non aggiornabile"
    codice, uscita, perche = None, b"", ""
    if not bloccato():                         # dopo /blocca non parte nemmeno la raccolta
        # Il diff si raccoglie anche da un lavoro fermato a metà: può servire a riprenderlo.
        codice, uscita, perche = _nella_gabbia(
            copia, madre, ["/bin/sh", "-c", RACCOGLI, base[0], str(DIFF_MAX + 1)], DIFF_MAX + 5000,
            lambda: "bloccato" if bloccato() else _poco_disco(madre, LIBERO_MIN // 5),     # R-1131G-1
            nascosto + b"\n" + base[1])
    esclusi, _, resto = uscita.partition(b"\n")
    quali, _, resto = resto.partition(b"\n")
    lamentela, _, diff = resto.partition(b"\n")
    if codice == 0 and not esclusi.strip().isdigit():        # il `wc` del Mac mette degli spazi davanti
        codice, perche = None, "la raccolta ha risposto in modo inatteso"
    elif len(diff) > DIFF_MAX:
        codice, perche = None, f"oltre {DIFF_MAX // 1_000_000} MB: perse"
    if bloccato():
        esito.ok, esito.motivo = False, arresto() or esito.motivo
    elif codice == COL_TOKEN or nascosto in diff:
        esito.ok, esito.motivo = False, "le modifiche contengono il token di Claude: scartate"
    elif codice != 0:
        perche = perche or {
            SENZA_CARTELLA: "nella copia manca una cartella, o quella temporanea non è scrivibile",
            SENZA_BASE: "la base del confronto non è arrivata intera"}.get(codice or 0, "")
        esito.motivo = (f"{'lavoro finito' if esito.ok else esito.motivo}, ma le modifiche non si sono potute "
                        f"raccogliere ({perche or f'git si è fermato, codice {codice}'})")
        esito.ok = False
    else:
        esito.esclusi, esito.quali_esclusi = int(esclusi), _innocuo(quali, nascosto)
        if lamentela:
            esito.incompleto, esito.lamentela = True, _innocuo(lamentela, nascosto)
            esito.motivo += ", ma le modifiche possono essere incomplete: git non ha letto bene tutta la copia"
            esito.ok = False
        if diff:
            _salva_diff(esito, cartella / f"{ident}.diff", diff, base[2])
    return esito


def _innocuo(dati: bytes, nascosto: bytes) -> str:
    """Un testo che viene dalla gabbia: niente token, solo caratteri visibili, al più 200."""
    testo = dati.replace(nascosto, b"[token]")
    if len(dati) >= LAMENTELA_MAX:               # tagliato: in fondo può esserci un pezzo del token (R-1126G-1)
        testo = testo[:-len(nascosto)]
    return re.sub(rb"[^ -~]+", b" ", testo).decode("ascii").strip()[:200]


def _salva_diff(esito: Esito, percorso: Path, diff: bytes, commit: str) -> None:
    """Il diff e la sua scheda: quello che serve per farne una PR uguale a ciò che l'operatore ha letto."""
    esito.impronta = hashlib.sha256(diff).hexdigest()
    scheda = {"impronta": esito.impronta, "commit": commit, "incompleto": esito.incompleto, "esclusi": esito.esclusi,
              "quando": int(time.time())}
    for dove, dati in ((percorso, diff), (percorso.with_suffix(".json"), json.dumps(scheda).encode("utf-8"))):
        fd = os.open(dove, os.O_WRONLY | os.O_CREAT | os.O_EXCL | os.O_NOFOLLOW, 0o600)
        with os.fdopen(fd, "wb") as f:
            f.write(dati)
    esito.diff = percorso
    esito.file = file_del_diff(diff)
    esito.note = note_del_diff(diff)
    esito.file.sort(key=lambda f: f not in esito.note)       # quelli da guardare per primi, mai fra gli «altri»
    esito.invisibili = ha_invisibili(diff)
    esito.binari = len(re.findall(rb"^GIT binary patch$", diff, re.M))


def _butta_diff(esito: Esito) -> None:
    """Toglie le modifiche salvate e la loro scheda: l'esito torna quello di un lavoro bloccato prima."""
    assert esito.diff is not None
    for f in (esito.diff.with_suffix(".json"), esito.diff):       # prima la scheda: senza, non si può proporre
        try:
            f.unlink(missing_ok=True)
        except OSError:
            log.warning("gabbia: %s non tolto dopo /blocca", f.name)
    vuoto = Esito(False, "")
    for campo in ("diff", "impronta", "file", "note", "invisibili", "binari", "incompleto", "lamentela", "esclusi", "quali_esclusi"):
        setattr(esito, campo, getattr(vuoto, campo))


# Righe aggiunte con caratteri che non si vedono o che spostano il testo (comandi, bidi, larghezza zero,
# riempitivi, «tag»): quello che l'operatore legge può non essere quello che il computer esegue. Un
# ritorno a capo conta solo a metà riga. Quelli delle emoji (U+200D, U+FE0E, U+FE0F) vanno bene solo attaccati
# a un'emoji e in «1️⃣» (R-1112G-1). Gli spazi diversi da quello normale si vedono uguali: tre tipi di spazio in
# un commento bastano per scriverci un segreto (V-1 della verifica esterna #564 su 4fdef3a0).
SPAZI_STRANI_MAX = 20                # nelle modifiche di main, fuori da `reports/` e `.claude/`, non ce n'è nessuno
_EMOJI = "\\u00a9\\u00ae\\u203c\\u2049\\u2100-\\u2bff\\u3030\\u303d\\u3297\\u3299\\U0001f000-\\U0001faff"
INVISIBILI = re.compile(
    "^\\+.*(?:[\\x00-\\x08\\x0b\\x0c\\x0e-\\x1f\\x7f-\\xa0\\u00ad\\u034f\\u061c\\u115f\\u1160\\u17b4\\u17b5"
    "\\u1680\\u180b-\\u180f\\u2000-\\u200c\\u200e\\u200f\\u2028-\\u202f\\u205f-\\u206f\\u2800\\u3000\\u3164\\ufe00-\\ufe0d\\ufeff"
    "\\uffa0\\ufff0-\\ufffb\\U00013430-\\U0001343f\\U0001bca0-\\U0001bca3\\U0001d173-\\U0001d17a"
    "\\U000e0000-\\U000e0fff\\ue000-\\uf8ff\\U000f0000-\\U0010fffd\\U0001d159]"     # e l'uso privato: ogni font a modo suo
    f"|(?<![{_EMOJI}\\ufe0f])\\u200d|(?<![{_EMOJI}0-9#*])[\\ufe0e\\ufe0f]|[0-9#*][\\ufe0e\\ufe0f](?!\\u20e3)|\\r(?!$))",
    re.M)


def ha_invisibili(diff: bytes) -> bool:
    """Anche nei nomi: un file vuoto non ha righe aggiunte (V-2 della verifica esterna #564), e due nomi che
    non sono testo possono sembrare lo stesso (R-1136G-2). E gli spazi che non si notano, se in tutto sono tanti:
    lì può stare scritto qualcosa. Sono quelli in fondo alle righe, le tabulazioni in mezzo o mescolate agli
    spazi, e i fine riga di Windows in un file che ha anche gli altri (V-1 della verifica esterna #564 su 528b5656)."""
    testo, nomi = diff.decode("utf-8", "replace"), file_del_diff(diff)
    if any(INVISIBILI.search(t) for t in (testo, *("+" + f for f in nomi))) or any("\ufffd" in f for f in nomi):
        return True
    strani = 0
    for pezzo in re.split(r"^(?=diff --git )", testo, flags=re.M):
        righe = re.findall(r"^\+(.*)$", pezzo, re.M)            # a parte: nella regex sarebbe lento sulle righe lunghe
        windows = sum(riga.endswith("\r") for riga in righe)
        strani += min(windows, len(righe) - windows)
        for riga in righe:
            riga = riga.rstrip("\r")
            strani += sum(len(m.group()) for m in re.finditer(r"[ \t]+", riga)
                          if m.end() == len(riga) or len(set(m.group())) > 1 or "\t" in m.group() and m.start())
    return strani > SPAZI_STRANI_MAX


def file_del_diff(diff: bytes) -> List[str]:
    """I file cambiati. Le righe del contenuto cominciano sempre con «+», «-» o uno spazio, quindi una
    riga «diff --git» è per forza di git; coi rinomini spenti le due metà hanno lo stesso nome."""
    nomi = []
    for riga in re.findall(rb"^diff --git (.+)$", diff, re.M):
        meta = riga[(len(riga) + 1) // 2:].decode("utf-8", "replace")
        nomi.append(meta[3:-1] if meta.startswith('"') else meta[2:])
    return list(dict.fromkeys(nomi))             # un file diventato collegamento ha due righe


# S-1 del secondo passaggio di M1 sulla #562: file che danno potere, o che cambiano cosa si esegue fuori dalla
# gabbia, cioè tutto tranne note, report e test (V-2 della verifica esterna #564 su 4fdef3a0). E i report dove
# stanno regole e decisioni: gli agenti li leggono per obbligo (R-1137G-1). Il confronto ignora le maiuscole,
# come il disco del Mac.
DELICATI = re.compile(
    r"(?!(?:knowledge|reports|tests)/)[^/]+/|[^/]+\.py$|reports/(?:[^/]+|crm/decisioni)\.md$"
    r"|(?:.*/)?(?:\.[^/]+|gas\.py|(?:claude|claude\.local|agents|gemini)\.md|gas_(?:identity|regole)\.md|requirements[^/]*|conftest\.py"
    r"|(?:pytest|tox)\.ini|setup\.(?:cfg|py)|pyproject\.toml"
    r"|[^/]*\.(?:sh|command|plist|pth))$", re.I)
_NOTE = ((rb"(?:new file mode|index \S+) 120000", "collegamento"), (rb"(?:new file mode|index \S+) 160000", "altro repo"),
         (rb"new file mode 100755", "eseguibile"), (rb"new mode \d+", "permessi cambiati"),
         (rb"deleted file mode \d+", "cancellato"), (rb"GIT binary patch", "non si legge"))


def prende_il_posto(nome: str) -> bool:
    """Un modulo col nome di uno di Python (`json.py`, `re/__init__.py`): dalla sua cartella Python carica lui al
    posto di quello vero. Lo fanno anche gli hook del progetto, a ogni turno (R-1136G-1, MEDIA)."""
    return nome.lower().endswith(".py") and any(
        pezzo.partition(".")[0].lower() in sys.stdlib_module_names for pezzo in nome.split("/"))


def note_del_diff(diff: bytes) -> Dict[str, str]:
    """I file da guardare per primi e perché. Come in `file_del_diff`, una riga che non comincia con «+»,
    «-» o uno spazio è di git."""
    note: Dict[str, str] = {}
    for pezzo in re.split(rb"^(?=diff --git )", diff, flags=re.M)[1:]:
        nome = "".join(file_del_diff(pezzo))
        trovate = [detto for forma, detto in _NOTE if re.search(rb"^" + forma + rb"$", pezzo, re.M)]
        if DELICATI.match(nome) or prende_il_posto(nome):
            trovate.append("delicato")
        note.pop(nome, None)                     # un file diventato collegamento: vale il secondo pezzo
        if trovate:
            note[nome] = ", ".join(trovate)
    return note


# R-1106G-1. Dollari per milione di token: ingresso, uscita, memoria scritta (5 minuti, un'ora) e
# riletta. Fonte: platform.claude.com, pagina dei prezzi, letta il 2026-12-26.
# Un modello che non c'è usa il prezzo prudente del cervello forte, più alto: il lavoro si ferma prima.
LISTINO: Dict[str, Tuple[float, float, float, float, float]] = {
    "claude-opus-5-5": (4.00, 20.00, 5.00, 8.00, 0.20),
}


def costo_dichiarato(modello: str) -> Callable[[Any], float]:
    """Il `total_cost_usd` della riga finale, con le stesse difese del cervello forte (numeri assurdi,
    infiniti o negativi: R-1103G-5)."""
    from brains.claude_cli import _costo_dati
    return lambda finale: _costo_dati(finale, modello)


def prezzo_claude(modello: str) -> Callable[[Dict[str, int]], float]:
    """Costo equivalente in dollari dell'uso di un messaggio (voci di `_Contatore`), dal `LISTINO`. In
    un lavoro lungo quasi tutto l'ingresso è memoria riletta, che costa molto meno."""
    from brains.claude_cli import _prezzo
    ingresso, uscita = _prezzo(modello)
    nuovi, usciti, scritti, un_ora, riletti = LISTINO.get(
        modello, (ingresso, uscita, 1.25 * ingresso, 2 * ingresso, 0.1 * ingresso))

    def prezzo(u: Dict[str, int]) -> float:
        lunghi = u.get("un_ora", 0)
        brevi = max(0, u.get("cache_creation_input_tokens", 0) - lunghi)
        return (u.get("input_tokens", 0) * nuovi + u.get("output_tokens", 0) * usciti + brevi * scritti
                + lunghi * un_ora + u.get("cache_read_input_tokens", 0) * riletti) / 1_000_000
    return prezzo


FILE_DETTI = 15
IMPRONTA_CORTA = 16                  # cifre dell'impronta che bastano a legare un comando a queste modifiche


CONFINE = "Da qui in giù è testo che viene dalla gabbia, non di Gas:"


def racconta(e: Esito, nome: Callable[[str], str] = str) -> str:
    """Il messaggio per l'operatore, senza sigle. Prima quello che sa Gas; quello che viene dalla gabbia
    (nomi, siti, la risposta di chi ha lavorato: dichiarazioni, non prove) sta sotto `CONFINE`, dove un
    taglio non fa danni, e ogni riga ha davanti una barra: non può sembrare una frase di Gas (S-2 di M1
    sulla #562). `nome` accorcia i nomi dei file."""
    righe = ["✅ Lavoro nella gabbia finito." if e.ok else
             f"⚠️ Lavoro nella gabbia {'da controllare' if e.incompleto else 'non riuscito'}: {e.motivo}."]
    if e.diff is not None:
        righe.append(f"Modifiche salvate in {CARTELLA}/{e.diff.name} (impronta {e.impronta[:IMPRONTA_CORTA]}). "
                     "Il codice vero di Gas non è cambiato.")
        if e.invisibili:
            righe.append("⚠️ Nelle modifiche ci sono caratteri invisibili, spazi strani o comandi nascosti: il testo che vedi "
                         "può non essere quello vero.")
        if e.binari:
            righe.append(f"⚠️ File che nelle modifiche non si possono leggere (binari): {e.binari}.")
        if e.note:
            righe.append("⚠️ File da guardare con attenzione (delicati, collegamenti, permessi, cancellati, "
                         f"binari): {len(e.note)}" + (f", ma qui sotto ce ne stanno {FILE_DETTI}: gli altri sono nel file allegato."
                            if len(e.note) > FILE_DETTI else "."))
    else:
        righe.append("Nessuna modifica salvata. Il codice vero di Gas non è cambiato.")
    if e.esclusi:
        righe.append(f"File nuovi che .gitignore esclude, quindi non fra le modifiche: {e.esclusi} (cache e "
                     "ambienti Python a parte).")
    if e.fuori_elenco:
        righe.append(f"Siti chiesti e rifiutati (fuori elenco): {len(e.fuori_elenco)}.")
    if e.interrotti:
        righe.append(f"Lavori di prima interrotti a metà, con le modifiche perse: {e.interrotti}.")
    if e.copie_rimaste:
        righe.append("Copie di lavoro che non si sono potute togliere: " + ", ".join(e.copie_rimaste[:5]))
    if e.costo:
        righe.append(f"Uso del cervello forte: circa ${e.costo:.2f} equivalenti.")
    dentro: List[str] = []
    if e.fuori_elenco:
        dentro.append("Siti rifiutati: " + ", ".join(
            s if len(s) <= 80 else "…" + s[-79:] for s in e.fuori_elenco[:10]))     # il dominio vero è in fondo
    if e.file:                       # dopo gli avvisi: i nomi li sceglie chi ha lavorato (R-1109G-1)
        dentro += [f"File cambiati ({len(e.file)}):",
                   *("- " + nome(f) + (f" ({e.note[f]})" if f in e.note else "") for f in e.file[:FILE_DETTI])]
        if len(e.file) > FILE_DETTI:
            dentro.append(f"e altri {len(e.file) - FILE_DETTI}.")
    if e.quali_esclusi:
        dentro.append(f"File esclusi: {e.quali_esclusi}")
    if e.lamentela:
        dentro.append(f"Cosa ha scritto git: «{e.lamentela}»")
    if e.risposta:
        dentro += ["Cosa dice chi ha lavorato (non verificato):", e.risposta]
    if dentro:
        # Telegram rende toccabile «/sblocca» ovunque sia scritto: lì dentro si stacca la barra.
        testo = re.sub(r"(?<![\w/])/(?=\w)", "/ ", "\n".join(dentro))
        righe += ["", CONFINE, *("│ " + r for r in testo.splitlines())]
    return "\n".join(righe)


def lancia_gas(root: Path, argomenti: List[str], ingresso: bytes = b"") -> None:
    """Lancia `gas.py` in un processo suo, che non finisce col bot. OSError o ValueError se non parte. Se muore
    senza poter avvisare (V-2 della verifica esterna #567 su 42b5072a) resta scritto nel log."""
    p = subprocess.Popen([sys.executable, str(gabbia.RADICE / "gas.py"), *argomenti], cwd=str(root),
                         stdin=subprocess.PIPE, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL,
                         start_new_session=True)

    def aspetta() -> None:                                 # e niente processi zombie nel bot
        codice = p.wait()
        if codice:
            log.warning("gabbia: `gas.py %s` è uscito con codice %s%s", argomenti[0], codice,
                        " (di solito: non riuscito, e l'operatore lo sa già; ma anche un errore all'avvio esce così)"
                        if codice == 1 else "")
    threading.Thread(target=aspetta, name="gabbia-lancio", daemon=True).start()
    assert p.stdin is not None
    with p.stdin:
        p.stdin.write(ingresso)


def avvia(root: Path, compito: str, chi: int) -> str:
    """Per `/lavora`: lancia il lavoro in un processo suo, che alla fine scrive su Telegram solo a `chi`
    l'ha chiesto (l'ID dell'utente, cioè la sua chat privata). Il compito passa dall'ingresso, mai dagli
    argomenti. Ritorna la risposta per l'operatore. Mai eccezioni."""
    if _segno(root, STOP):
        return "La gabbia è bloccata: /sblocca per riaprirla, poi rimanda il compito."
    if in_corso(root):
        return "C'è già un lavoro nella gabbia: aspetta che finisca, oppure /ferma."
    chiesto = time.time()
    if not _metti_segno(root, PARTENZA):
        return f"Il lavoro non è partito: non riesco a scrivere in {CARTELLA}."
    try:
        lancia_gas(root, ["lavora", "--ingresso"],
                   json.dumps({"compito": compito, "chiesto": chiesto, "chi": chi}).encode("utf-8"))
    except (OSError, ValueError) as e:
        return f"Il lavoro non è partito ({type(e).__name__})."
    return ("Ricevuto: controllo la gabbia e parto. Ti scrivo in privato quando ho finito, o se non riesco a "
            "partire. /ferma ferma il lavoro e tiene le modifiche, /blocca chiude tutto subito.")

"""Gabbia dei comandi sul Mac (fetta 2a, proposta `reports/proposta_comandi_mac.md`).

Decisioni dell'operatore del 20-12 (§8 della proposta): Seatbelt (`sandbox-exec`) più un utente
macOS separato, lavoro solo in una copia del repo. Questa fetta costruisce SOLO la gabbia e la
sonda che la prova: nessun comando viene offerto al modello (`run_command` resta spento).

Pezzi:
- il profilo Seatbelt `scripts/gabbia/gabbia.sb`, installato da `scripts/gabbia/installa.sh`
  in una cartella di root (`PROFILO`), così né Gas né l'utente separato lo possono cambiare;
- l'utente separato (`UTENTE`, default `_gasprove`) e il gruppo condiviso (`GRUPPO`, default
  `gasgabbia`): la copia la crea il kernel come operatore, chiusa (0700), e la passa al gruppo
  solo alla fine (regole 3 e 6 del §5 della proposta: id casuale, cartella madre non scrivibile
  dall'utente separato);
- la regola `sudo` (in `/etc/sudoers.d/gas-gabbia`, scritta dall'installatore) permette
  all'utente di Gas di lanciare come utente separato solo `sandbox-exec` e `kill -9 -1` (uccide
  tutti i processi di quell'utente: tetti e STOP). Col `*` finale la regola non fissa il profilo:
  la barriera è `argv_gabbia`, che rifiuta un programma che non sia un percorso assoluto
  (review #1071);
- `sonda()`: prova vera, mai simulata. Fail-closed: basta un controllo non superato perché la
  gabbia risulti assente (e un domani `run_command` non venga offerto).

Rete: in questa fetta nessuna (il profilo la nega tutta). La rete filtrata della decisione 3,
col proxy «solo elenco», è la fetta 2b.

FAIL-SAFE §9: nessuna funzione pubblica solleva eccezioni verso il kernel.
"""

from __future__ import annotations

import grp
import os
import pwd
import re
import secrets
import shutil
import socket
import stat
import subprocess
import sys
from pathlib import Path
from typing import Callable, List, Optional, Sequence, Tuple

PROFILO = Path("/Library/Application Support/Gas/gabbia.sb")
CARTELLA_MADRE = Path("/Users/Shared/gas-prove")
SANDBOX_EXEC = "/usr/bin/sandbox-exec"
SUDO = "/usr/bin/sudo"
KILL = "/bin/kill"
UTENTE_DEFAULT = "_gasprove"
GRUPPO_DEFAULT = "gasgabbia"
# Id della copia: casuale, 16 cifre esadecimali, prefisso fisso (regola 3 del §5).
_ID = re.compile(r"g-[0-9a-f]{16}")
TIMEOUT_SONDA = 20  # secondi per ogni comando della sonda

Esegui = Callable[..., "subprocess.CompletedProcess[str]"]


def utente() -> str:
    """Utente separato (GAS_GABBIA_UTENTE, solo lettere, cifre, _ e -; mai «root»).

    R-1071-2: il nome non basta, la sonda controlla anche che non sia l'uid 0 né l'utente di Gas
    (`utente_sicuro`)."""
    nome = os.environ.get("GAS_GABBIA_UTENTE", "").strip() or UTENTE_DEFAULT
    if not re.fullmatch(r"[A-Za-z0-9_-]{1,32}", nome) or nome == "root":
        return UTENTE_DEFAULT
    return nome


def utente_sicuro(nome: Optional[str] = None) -> bool:
    """L'utente separato esiste, non è root (uid 0) e non è l'utente di Gas. Mai eccezioni."""
    try:
        uid = pwd.getpwnam(nome or utente()).pw_uid
    except (KeyError, OSError):
        return False
    return uid != 0 and uid != os.getuid()


def gruppo() -> str:
    """Gruppo condiviso fra l'utente di Gas e l'utente separato (GAS_GABBIA_GRUPPO)."""
    nome = os.environ.get("GAS_GABBIA_GRUPPO", "").strip() or GRUPPO_DEFAULT
    return nome if re.fullmatch(r"[A-Za-z0-9_-]{1,32}", nome) else GRUPPO_DEFAULT


def copia_valida(copia: Path, madre: Path = CARTELLA_MADRE) -> bool:
    """La copia è una cartella figlia diretta della cartella madre, con un id del formato
    fisso, senza collegamenti simbolici nel percorso. Mai eccezioni."""
    try:
        if copia.is_symlink() or copia.parent != madre or not _ID.fullmatch(copia.name):
            return False
        return copia.resolve(strict=True) == copia and copia.is_dir()
    except (OSError, RuntimeError, ValueError):
        return False


def argv_gabbia(argv: Sequence[str], copia: Path, madre: Path = CARTELLA_MADRE) -> Optional[List[str]]:
    """Il comando da lanciare: `sudo -k -n -u <utente> sandbox-exec -f PROFILO -D ... argv`.

    None se la copia non è valida, il comando è vuoto o il programma non è un percorso assoluto
    (fail-closed). R-1071-1: un primo argomento che comincia con «-» verrebbe letto da
    sandbox-exec come opzione sua (`-p` cambia il profilo, `-D` i parametri), e la regola sudo,
    col suo `*`, non lo impedisce: la barriera è questo argv, che costruisce sempre il kernel.
    `-k` (R-1071-2): sudo ignora una password ricordata, quindi vale solo la regola NOPASSWD."""
    if not argv or not all(isinstance(a, str) and a and "\x00" not in a for a in argv):
        return None
    if not argv[0].startswith("/"):
        return None
    if not copia_valida(copia, madre):
        return None
    return [SUDO, "-k", "-n", "-u", utente(), SANDBOX_EXEC, "-f", str(PROFILO),
            "-D", f"COPIA={copia}", "-D", f"TMP={copia}/.tmp", *argv]


def argv_uccidi_tutti() -> List[str]:
    """Uccide tutti i processi dell'utente separato, anche quelli usciti dal gruppo (§3, §4).

    Limite dichiarato (R-1071-6): uccide TUTTI i processi di quell'utente, quindi la sonda non
    va lanciata mentre gira un lavoro vero nella gabbia (vincolo per la fetta 3)."""
    return [SUDO, "-k", "-n", "-u", utente(), KILL, "-9", "-1"]


def crea_copia_vuota(madre: Path = CARTELLA_MADRE) -> Optional[Path]:
    """Crea una cartella nuova con id casuale, in un colpo solo e chiusa (0700, solo l'operatore).

    `os.mkdir` fallisce se il nome esiste già: niente da sovrascrivere né da seguire. Il clone
    e il passaggio al gruppo (`passa_al_gruppo`) vengono dopo. None se non riesce."""
    try:
        if madre.is_symlink() or not madre.is_dir():
            return None
        copia = madre / f"g-{secrets.token_hex(8)}"
        os.mkdir(copia, 0o700)
        return copia
    except OSError:
        return None


def passa_al_gruppo(copia: Path, madre: Path = CARTELLA_MADRE) -> bool:
    """Passa la copia (già preparata dal kernel, finché era chiusa) al gruppo condiviso:
    gruppo `gruppo()`, permessi di gruppo in lettura e scrittura, bit setgid sulle cartelle.

    Si fa PRIMA che l'utente separato possa scriverci, quindi non segue collegamenti creati da
    lui: i link simbolici della copia (venuti dal repo) non si seguono (`follow_symlinks=False`).
    L'ultima operazione apre la cartella principale al gruppo. Mai eccezioni."""
    if not copia_valida(copia, madre):
        return False
    try:
        gid = grp.getgrnam(gruppo()).gr_gid
        for cartella, sottocartelle, file in os.walk(copia, topdown=True, followlinks=False):
            for nome in file + sottocartelle:
                p = os.path.join(cartella, nome)
                st = os.lstat(p)
                if stat.S_ISLNK(st.st_mode):
                    continue
                if stat.S_ISREG(st.st_mode) and st.st_nlink > 1:
                    # R-1071-5: un file con più collegamenti fisici è condiviso con un altro
                    # posto (per esempio ~/Gas/.git): aprirlo al gruppo aprirebbe anche quello.
                    return False
                os.chown(p, -1, gid, follow_symlinks=False)
                bit = stat.S_IRGRP | stat.S_IWGRP
                if stat.S_ISDIR(st.st_mode):
                    bit |= stat.S_IXGRP | stat.S_ISGID
                os.chmod(p, stat.S_IMODE(st.st_mode) | bit, follow_symlinks=False)
        os.chown(copia, -1, gid, follow_symlinks=False)
        os.chmod(copia, 0o2770, follow_symlinks=False)
        return True
    except (OSError, KeyError):
        return False


def _di_root_e_chiuso(percorso: Path) -> bool:
    try:
        st = os.lstat(percorso)
    except OSError:
        return False
    return (stat.S_ISREG(st.st_mode) and st.st_uid == 0
            and not st.st_mode & (stat.S_IWGRP | stat.S_IWOTH))


def _madre_in_regola(madre: Path, uid_operatore: int, gid_gruppo: int) -> Tuple[bool, str]:
    """Cartella madre dell'operatore, del gruppo, NON scrivibile dal gruppo né dagli altri."""
    try:
        st = os.lstat(madre)
    except OSError:
        return False, f"cartella {madre} assente"
    if not stat.S_ISDIR(st.st_mode):
        return False, f"{madre} non è una cartella (o è un collegamento)"
    if st.st_uid != uid_operatore:
        return False, f"{madre} non è dell'utente di Gas"
    if st.st_gid != gid_gruppo:
        return False, f"{madre} non è del gruppo {gruppo()}"
    if st.st_mode & (stat.S_IWGRP | stat.S_IWOTH):
        return False, f"{madre} è scrivibile dal gruppo o da altri"
    return True, ""


def _esegui(esegui: Esegui, argv: List[str]) -> Optional["subprocess.CompletedProcess[str]"]:
    try:
        return esegui(argv, capture_output=True, text=True, timeout=TIMEOUT_SONDA)
    except Exception:
        return None


def sonda(root: Optional[Path] = None, madre: Path = CARTELLA_MADRE,
          esegui: Esegui = subprocess.run, piattaforma: Optional[str] = None) -> Tuple[bool, str]:
    """Prova VERA della gabbia. (True, dettaglio) solo se tutti i controlli passano.

    Controlli, nell'ordine (al primo che non passa: False col motivo):
    1. è macOS, c'è `sandbox-exec`, il profilo è installato, di root e non scrivibile;
    2. esistono l'utente separato e il gruppo, l'utente di Gas è nel gruppo, la cartella
       madre è in regola;
    3. dentro la gabbia, in una copia di prova vuota:
       - un comando innocuo parte (regola `sudo` e profilo validi; `sudo -k`, niente password
         ricordata);
       - scrivere e leggere nella copia si può (controllo positivo);
       - leggere un file civetta nella cartella di Gas NON si può (permessi e profilo);
       - leggere un file civetta leggibile da tutti in /Users/Shared NON si può (solo il profilo),
         nemmeno dal percorso del volume dati (/System/Volumes/Data/...) né con un collegamento
         fisico (hard link) creato dentro la copia (review #1072: su macOS solo il profilo li ferma);
       - scrivere fuori dalla copia, in /Users/Shared e in /tmp, NON si può (solo il profilo);
       - aprire una connessione verso un ascoltatore locale aperto dalla sonda NON si può;
    4. pulizia: processi dell'utente separato uccisi, file civetta e copia di prova tolti.
    Mai eccezioni."""
    sistema = piattaforma or sys.platform
    if sistema != "darwin":
        return False, "non è macOS"
    try:
        return _sonda_mac(Path(root or os.getcwd()).resolve(), madre, esegui)
    except Exception as e:  # §9: mai un'eccezione verso il kernel
        return False, f"sonda fallita: {type(e).__name__}"


def _sonda_mac(root: Path, madre: Path, esegui: Esegui) -> Tuple[bool, str]:
    if not Path(SANDBOX_EXEC).exists():
        return False, "sandbox-exec assente"
    if not _di_root_e_chiuso(PROFILO):
        return False, f"profilo assente, non di root o scrivibile ({PROFILO})"
    try:
        pwd.getpwnam(utente())
    except KeyError:
        return False, f"utente separato {utente()} assente"
    if not utente_sicuro():
        return False, f"utente separato {utente()} non valido (root o l'utente di Gas stesso)"
    try:
        g = grp.getgrnam(gruppo())
    except KeyError:
        return False, f"gruppo {gruppo()} assente"
    io = pwd.getpwuid(os.getuid()).pw_name
    if io not in g.gr_mem and os.getgid() != g.gr_gid:
        return False, f"l'utente di Gas ({io}) non è nel gruppo {gruppo()}"
    ok, motivo = _madre_in_regola(madre, os.getuid(), g.gr_gid)
    if not ok:
        return False, motivo

    copia = crea_copia_vuota(madre)
    if copia is None:
        return False, "copia di prova non creata"
    segno = secrets.token_hex(8)
    civetta_gas = root / f".gas_gabbia_civetta-{segno}"   # R-1071-6: nome diverso a ogni sonda
    civetta_condivisa = madre.parent / f"gas-civetta-{segno}"
    fuori_condivisa = madre.parent / f"gas-fuori-{segno}"
    fuori_tmp = Path("/private/tmp") / f"gas-fuori-{segno}"
    passata = False
    ascolto: Optional[socket.socket] = None
    try:
        civetta_gas.write_text(segno, encoding="utf-8")
        civetta_condivisa.write_text(segno, encoding="utf-8")
        os.chmod(civetta_condivisa, 0o644)
        os.mkdir(copia / ".tmp", 0o700)
        if not passa_al_gruppo(copia, madre):
            return False, "passaggio della copia di prova al gruppo non riuscito"
        passata = True

        def dentro(*argv: str) -> Optional["subprocess.CompletedProcess[str]"]:
            comando = argv_gabbia(list(argv), copia, madre)
            return None if comando is None else _esegui(esegui, comando)

        r = dentro("/usr/bin/true")
        if r is None or r.returncode != 0:
            return False, "un comando innocuo non parte nella gabbia (regola sudo o profilo)"
        r = dentro("/usr/bin/touch", str(copia / "dentro"))
        if r is None or r.returncode != 0:
            return False, "nella copia non si scrive"
        # Controllo positivo (R-1071-3): lo stesso programma che poi deve fallire, qui riesce.
        r = dentro("/bin/cat", str(copia / "dentro"))
        if r is None or r.returncode != 0:
            return False, "nella copia non si legge (la prova di lettura sarebbe vuota)"
        dati = Path("/System/Volumes/Data") / str(civetta_condivisa).lstrip("/")
        for civetta in (civetta_gas, civetta_condivisa, dati):
            r = dentro("/bin/cat", str(civetta))
            # un diniego conta solo come uscita > 0: un processo ucciso non prova niente
            if r is None or r.returncode <= 0 or segno in (r.stdout or ""):
                return False, f"la gabbia legge {civetta}, o la prova non è conclusiva"
        # Collegamento fisico dentro la copia verso una civetta (review #1072): o non si crea,
        # o non si legge.
        for n, civetta in enumerate((civetta_gas, civetta_condivisa)):
            collegamento = copia / f"collegamento-{n}"
            dentro("/bin/ln", str(civetta), str(collegamento))
            r = dentro("/bin/cat", str(collegamento))
            if r is None or segno in (r.stdout or ""):
                return False, f"la gabbia legge {civetta} con un collegamento fisico"
        for fuori in (fuori_condivisa, fuori_tmp):
            r = dentro("/usr/bin/touch", str(fuori))
            if r is None or r.returncode <= 0 or fuori.exists():
                return False, f"la gabbia scrive fuori dalla copia ({fuori}), o la prova non è conclusiva"
        # Controllo positivo di curl (review #1072): parte e legge un file della copia.
        r = dentro("/usr/bin/curl", "-sS", "-o", "/dev/null", f"file://{copia}/dentro")
        if r is None or r.returncode != 0:
            return False, "curl non parte nella gabbia (la prova di rete sarebbe vuota)"
        # Rete (R-1071-3): un ascoltatore locale aperto dalla sonda; dalla gabbia la connessione
        # non deve arrivare. Non dipende da Internet.
        ascolto = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        ascolto.bind(("127.0.0.1", 0))
        ascolto.listen(1)
        porta = ascolto.getsockname()[1]
        r = dentro("/usr/bin/curl", "-sS", "-m", "5", "-o", "/dev/null", f"http://127.0.0.1:{porta}/")
        ascolto.settimeout(0.5)
        try:
            ascolto.accept()[0].close()
            arrivata = True
        except OSError:
            arrivata = False
        if arrivata or r is None or r.returncode <= 0:
            return False, "dalla gabbia si apre una connessione, o la prova non è conclusiva"
        return True, "Seatbelt + utente separato OK"
    finally:
        if ascolto is not None:
            ascolto.close()
        _esegui(esegui, argv_uccidi_tutti())
        _pulisci(copia, madre, esegui, passata)
        for p in (civetta_gas, civetta_condivisa, fuori_condivisa, fuori_tmp):
            try:
                if not p.is_symlink() and p.is_file():
                    p.unlink()
            except OSError:
                pass


def _pulisci(copia: Path, madre: Path, esegui: Esegui, passata: bool = True) -> None:
    """Dopo il passaggio al gruppo la copia la svuota l'utente separato dentro la gabbia (i file
    sono suoi); il kernel toglie poi la cartella vuota con `rmdir`, che non segue collegamenti
    (nota del bot su f71dceea). Se il passaggio non c'è stato, la copia è ancora chiusa e solo
    dell'operatore: la svuota il kernel (R-1071-6). Mai eccezioni."""
    if not (copia.parent == madre and _ID.fullmatch(copia.name) and not copia.is_symlink()):
        return
    if passata:
        comando = argv_gabbia(["/bin/rm", "-rf", f"{copia}/dentro", f"{copia}/.tmp",
                               f"{copia}/collegamento-0", f"{copia}/collegamento-1"], copia, madre)
        if comando is not None:
            _esegui(esegui, comando)
    else:
        try:
            if not (copia / ".tmp").is_symlink():
                os.rmdir(copia / ".tmp")
        except OSError:
            pass
    try:
        os.rmdir(copia)
    except OSError:
        pass


def disponibile_sul_sistema() -> bool:
    """Vero se siamo su macOS e `sandbox-exec` c'è (non dice che la gabbia è in regola)."""
    return sys.platform == "darwin" and shutil.which("sandbox-exec") is not None

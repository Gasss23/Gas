"""Backup CIFRATO di Gas su iCloud Drive (roadmap R4, deciso dall'operatore il 2026-10-19).

Cosa salva: la memoria (`.gas_memory.db`: diario e rubrica, copiata con l'API di backup di
SQLite, quindi coerente anche con scritture in volo), il file delle chiavi (`.env`) e la
cronologia delle conversazioni (`.gas_history.json`) e, se c'è, il file delle regole fisse
dell'operatore (`gas_regole.md`, decisione di M1 dell'11-12, R-948R6M-2: sta fuori da git
e lo scrive solo l'operatore). I file che mancano si saltano e lo si dice; le regole, che
sono facoltative, si saltano senza dirlo.

Regole:
- **Mai in chiaro fuori dal Mac.** I file finiscono in un'immagine disco cifrata AES-256
  fatta con `hdiutil`, lo strumento standard del Mac; senza `hdiutil` (Linux, VPS) il
  backup cifrato non parte e non ripiega mai su una copia in chiaro.
- **La password non si vede mai.** Si legge dal Portachiavi del Mac con `security`
  (servizio SERVIZIO_PORTACHIAVI) e passa a `hdiutil` sullo standard input (`-stdinpass`):
  mai negli argomenti di un comando, mai a schermo, mai nei log. Va salvata ANCHE nel
  gestore di password: senza di lei le copie su iCloud non si aprono.
- **Dove:** `GAS_BACKUP_CIFRATO_DIR` se impostata, altrimenti la cartella NOME_CARTELLA
  dentro iCloud Drive. Tiene le ultime KEEP copie (`GAS_BACKUP_CIFRATO_KEEP`). L'immagine si
  scrive prima con un nome temporaneo e poi si rinomina: iCloud non vede mai un file a metà.
- **Ripristino:** in una cartella NUOVA, mai sopra i file vivi; poi l'operatore sostituisce
  a mano, a Gas fermo. Lavora su una copia privata dell'immagine, solo se `hdiutil
  isencrypted` la dà per cifrata e se dentro non ci sono collegamenti simbolici.
- **Niente automatismi:** si lancia solo a mano (`python gas.py backup cifrato`); il timer
  di launchd è descritto nella guida ma non è installato.

Le funzioni pubbliche non sollevano mai (§9): ritornano (percorso o None, messaggio).
Unica eccezione voluta: SIGTERM o SIGHUP durante il lavoro diventano SystemExit, così le
copie in chiaro si tolgono prima di uscire (seconda verifica #452).
Il comando esterno si inietta (`esegui`) per i test, che girano senza Mac.
"""
from __future__ import annotations

import contextlib
import getpass
import logging
import os
import re
import shutil
import signal
import sqlite3
import stat
import subprocess
import tempfile
import threading
import time
from datetime import datetime, timedelta
from pathlib import Path
from typing import Callable, Iterator, List, Optional, Sequence, Tuple

log = logging.getLogger(__name__)

SERVIZIO_PORTACHIAVI = "gas-backup-cifrato"
NOME_CARTELLA = "Gas (copie cifrate)"
ICLOUD_DRIVE = Path.home() / "Library" / "Mobile Documents" / "com~apple~CloudDocs"
KEEP = 14
PASSWORD_MIN = 12
FILE_SALVATI = (".gas_memory.db", ".env", ".gas_history.json", "gas_regole.md")
# Facoltativi: se mancano non finiscono in «mancavano» (molti Gas non hanno regole fisse).
# Mai un `.db` qui (R-962R4-2): i facoltativi si copiano con `copyfile`, mentre un database
# vivo va copiato con l'API di backup di SQLite. Lo controlla un test.
FILE_FACOLTATIVI = frozenset({"gas_regole.md"})
_NOME_COPIA = re.compile(r"gas-[0-9]{8}-[0-9]{6}\.dmg")
_NOME_PROVVISORIO = re.compile(r"\.gas-[0-9]{8}-[0-9]{6}\.dmg\.tmp-([0-9]+)")
PROVVISORIO_VECCHIO_S = 3600
_ESADECIMALE = re.compile(r"(?:[0-9a-fA-F]{2})+")
_CIFRATA_SI = re.compile(r"^\s*encrypted:\s*YES\s*$", re.MULTILINE)
TEMPO_MAX_S = 600
TEMPORANEA_VECCHIA_S = 3600  # cartelle gas-backup-*/gas-ripristino-* di un processo ucciso
# #462 MEDIA: Gas tocca solo i nomi che fa mkdtemp (8 caratteri) e solo dentro la sua
# cartella di lavoro gas-lavoro-<uid>: mai le gas-backup-* di altri programmi.
_NOME_TEMPORANEA = re.compile(r"gas-(?:backup|ripristino)-[a-z0-9_]{8}")

Esegui = Callable[..., "subprocess.CompletedProcess[bytes]"]


def _esegui_default(cmd: Sequence[str], **kw) -> "subprocess.CompletedProcess[bytes]":
    return subprocess.run(list(cmd), capture_output=True, timeout=TEMPO_MAX_S, **kw)


def cartella() -> Optional[Path]:
    """GAS_BACKUP_CIFRATO_DIR, altrimenti NOME_CARTELLA in iCloud Drive se iCloud Drive
    c'è. None = nessuna destinazione."""
    v = os.environ.get("GAS_BACKUP_CIFRATO_DIR", "").strip()
    if v:
        return Path(v).expanduser()
    return ICLOUD_DRIVE / NOME_CARTELLA if ICLOUD_DRIVE.is_dir() else None


def _keep() -> int:
    try:
        return max(1, int(os.environ.get("GAS_BACKUP_CIFRATO_KEEP", "").strip() or KEEP))
    except ValueError:
        return KEEP


def _ascii_stampabile(b: bytes) -> bool:
    return all(0x20 <= c < 0x7F for c in b)


def leggi_password(esegui: Esegui = _esegui_default) -> Tuple[Optional[str], str]:
    """Password dal Portachiavi (`security find-generic-password -s SERVIZIO -w`).
    Ritorna (password, "") oppure (None, motivo); il motivo non contiene mai la password."""
    if esegui is _esegui_default and shutil.which("security") is None:
        return None, "comando `security` assente: il backup cifrato funziona solo sul Mac"
    try:
        r = esegui(["security", "find-generic-password", "-a", getpass.getuser(),
                    "-s", SERVIZIO_PORTACHIAVI, "-w"])
    except Exception as e:  # §9
        return None, f"Portachiavi non leggibile ({type(e).__name__})"
    if r.returncode != 0:
        return None, (f"password non trovata nel Portachiavi (servizio "
                      f"«{SERVIZIO_PORTACHIAVI}»): vedi reports/setup_backup_cifrato.md")
    grezza = (r.stdout or b"").rstrip(b"\n")
    if b"\0" in grezza:
        return None, "la password nel Portachiavi contiene un carattere nullo: cambiala"
    # Bot #452 V-1 / ve #452 V-2: con un byte non stampabile (è, à, €, tab…) `security -w`
    # stampa la password in esadecimale e le copie si cifrerebbero con quella forma, che la
    # password vera non apre su un Mac nuovo. Si accetta solo ASCII stampabile; una stringa
    # tutta esadecimale che decodificata non lo è si rifiuta (anche una password fatta solo
    # di cifre e lettere a-f: non si distingue da quella forma).
    if not _ascii_stampabile(grezza) or (
            _ESADECIMALE.fullmatch(grezza.decode("ascii"))
            and not _ascii_stampabile(bytes.fromhex(grezza.decode("ascii")))):
        return None, ("la password nel Portachiavi ha caratteri non ammessi (accenti, €, "
                      "tabulazioni…) oppure è fatta solo di cifre e lettere a-f: usa lettere "
                      "senza accenti, numeri e segni come - _ . ! "
                      "(reports/setup_backup_cifrato.md)")
    pw = grezza.decode("ascii")
    if len(pw) < PASSWORD_MIN:
        return None, f"la password nel Portachiavi è più corta di {PASSWORD_MIN} caratteri"
    return pw, ""


def _prepara(root: Path, cartella_tmp: Path) -> Tuple[List[str], List[str], List[str]]:
    """Copia i FILE_SALVATI in `cartella_tmp` (0700). Il DB con l'API di backup di SQLite.
    Ritorna (salvati, mancanti, non_salvati): i mancanti sono i file obbligatori assenti, i
    non salvati i facoltativi che c'erano ma non si sono copiati (S470-4). Solleva se un file
    non facoltativo c'è ma non si copia; un facoltativo illeggibile (le regole fisse) si
    salta e lo si dice (R-958R4-1), così non fa perdere memoria, chiavi e cronologia."""
    salvati, saltati, non_salvati = [], [], []
    for nome in FILE_SALVATI:
        src = root / nome
        # S470-1 e secondo passaggio di M1 su #477: `is_file()` segue i collegamenti, ed è
        # voluto. Gas legge `.env` e le regole fisse anche attraverso un collegamento (un
        # file tenuto altrove), quindi il backup ne salva il contenuto, nell'immagine
        # cifrata e come file vero. Il ripristino non rimette mai un collegamento.
        if not src.is_file():
            if nome not in FILE_FACOLTATIVI:
                saltati.append(nome)
            continue
        dest = cartella_tmp / nome
        if nome in FILE_FACOLTATIVI:
            if _copia_facoltativo(src, dest):
                salvati.append(nome)
            else:
                non_salvati.append(nome)
            continue
        if nome.endswith(".db"):
            with contextlib.closing(sqlite3.connect(src.resolve().as_uri() + "?mode=ro",
                                                    uri=True)) as s, \
                    contextlib.closing(sqlite3.connect(str(dest))) as d:
                s.backup(d)
        else:
            shutil.copyfile(src, dest)
        os.chmod(dest, 0o600)
        salvati.append(nome)
    return salvati, saltati, non_salvati


def _copia_facoltativo(src: Path, dest: Path) -> bool:
    """Copia un file facoltativo (le regole fisse) con permessi 0600. Se la copia o la
    chmod falliscono (secondo passaggio di M1 su #470, BASSA 2), il file a metà si toglie
    e si torna False: un facoltativo non fa mai perdere il resto del backup. Se però non
    si riesce nemmeno a toglierlo, l'errore risale e il backup non si fa (R-962R4-1): meglio
    un KO visibile che regole tagliate a metà dentro l'immagine."""
    try:
        shutil.copyfile(src, dest)
        os.chmod(dest, 0o600)
        return True
    except OSError as e:
        log.warning("backup cifrato: %s non salvato (%s)", src.name, type(e).__name__)
        with contextlib.suppress(OSError):
            dest.unlink()
        if _esiste_ancora(dest):
            log.warning("backup cifrato: %s non si toglie dalla cartella di lavoro, "
                        "il backup si ferma", src.name)
            raise
        return False


def _esiste_ancora(percorso: Path) -> bool:
    """R-982R4-2: True se `percorso` c'è ancora, anche come collegamento rotto. Solo
    «non esiste» dà False: un altro errore nel controllo conta come «c'è» (chiuso nel
    dubbio), così non diventa un via libera per un file che forse è rimasto."""
    try:
        os.lstat(percorso)
    except FileNotFoundError:
        return False
    except OSError:
        return True
    return True


def _avvisa_se_resta(tmp_dir: Path) -> None:
    """Secondo passaggio di M1 su #477, BASSA 1: `rmtree(ignore_errors=True)` non dice se
    qualcosa è rimasto. Se la cartella di lavoro c'è ancora, possono esserci copie in chiaro:
    si scrive nel log. Restano nella cartella privata 0700 e le toglie il giro dopo
    (`_pulisci_temporanee_vecchie`, oltre TEMPORANEA_VECCHIA_S)."""
    if _esiste_ancora(tmp_dir):
        log.warning("backup cifrato: la cartella di lavoro %s non si è tolta del tutto: "
                    "possono restare copie in chiaro fino al prossimo giro", tmp_dir.name)


def _togli_provvisorio_orfano(provvisorio: Path) -> None:
    """Bot #462 su b3e8235d, V-2: il nome del provvisorio ha data e ora al secondo e il PID.
    Se è rimasto da un processo morto con lo stesso PID e lo stesso secondo (caso raro, per
    esempio con l'orologio riportato indietro), `O_EXCL` farebbe fallire quel backup. Si
    toglie solo se è un file vero (mai un collegamento), dell'utente e più vecchio di
    PROVVISORIO_VECCHIO_S: un file recente o di altri resta, e la copia si ferma come
    prima (O_EXCL). Nella pratica scatta di rado (cosmetica (c) della review #985-R4).
    Mai eccezioni."""
    try:
        st = os.lstat(provvisorio)
    except OSError:
        return
    if (stat.S_ISREG(st.st_mode) and st.st_uid == os.getuid()
            and time.time() - st.st_mtime > PROVVISORIO_VECCHIO_S):
        try:
            provvisorio.unlink()
            log.warning("backup cifrato: tolto un provvisorio orfano col mio PID (%s)",
                        provvisorio.name)
        except OSError as e:
            log.warning("backup cifrato: provvisorio orfano non tolto (%s): %s",
                        provvisorio.name, type(e).__name__)


def _pulisci_provvisori(voci: List[Path]) -> None:
    """Bot #452 V-2: un provvisorio lasciato da un'interruzione brusca (kill -9, blackout)
    si toglie al giro dopo, ma solo se è di un altro processo e più vecchio di
    PROVVISORIO_VECCHIO_S: mai quello di un backup ancora in corso. Mai eccezioni."""
    adesso = time.time()
    for p in voci:
        m = _NOME_PROVVISORIO.fullmatch(p.name)
        if m is None or int(m.group(1)) == os.getpid():
            continue
        try:
            if adesso - p.stat().st_mtime > PROVVISORIO_VECCHIO_S:
                p.unlink()
        except OSError as e:
            log.warning("backup cifrato: provvisorio non tolto (%s): %s",
                        p.name, type(e).__name__)


def _ruota(dest_dir: Path, keep: int, nuova: Path) -> None:
    """Tiene le ultime `keep` copie, contando la `nuova`, che non si tocca MAI (R-929R4-2:
    orologio tornato indietro). Come il CRM (`modules/crm/copia_cifrata.py`, R-858-1): le
    copie con data oltre domani (orologio andato avanti e poi corretto) non contano e non
    si cancellano, con un avviso nel log (R-930R4-2). Una copia che non si cancella (es.
    «Bloccata» nel Finder) non ferma le altre (R-930R4-1). Mai eccezioni (R-929R4-3)."""
    try:
        voci = list(dest_dir.iterdir())
    except OSError as e:
        log.warning("backup cifrato: rotazione non riuscita: %s", type(e).__name__)
        return
    _pulisci_provvisori(voci)
    altre = [p for p in voci if _NOME_COPIA.fullmatch(p.name) and p.name != nuova.name]
    try:
        domani = (datetime.strptime(nuova.name[4:12], "%Y%m%d")
                  + timedelta(days=1)).strftime("%Y%m%d")
    except ValueError:
        domani = None
    if domani is not None:
        futuro = [p for p in altre if p.name[4:12] > domani]
        if futuro:
            log.warning("backup cifrato: %d copie con una data nel futuro (orologio del Mac "
                        "sbagliato?): non contano e non si cancellano", len(futuro))
            altre = [p for p in altre if p.name[4:12] <= domani]
    altre.sort()
    for vecchia in altre[:max(0, len(altre) - (keep - 1))]:
        try:
            vecchia.unlink()
        except OSError as e:
            log.warning("backup cifrato: copia vecchia non cancellata (%s): %s",
                        vecchia.name, type(e).__name__)


def _cartella_lavoro() -> Path:
    """#462 MEDIA (secondo passaggio): le cartelle di lavoro stanno in
    gettempdir()/gas-lavoro-<uid>, che deve essere una cartella vera (mai un
    collegamento) e dell'utente: se non lo è solleva OSError e chi chiama si ferma. Se ha
    permessi per gruppo o altri, si riporta a 0700 (secondo passaggio claude.ai su #462). Nella /tmp condivisa (bit sticky) nessun altro può
    spostarla o sostituirla dopo il controllo; sul Mac la cartella temporanea è già
    dell'utente."""
    uid = os.getuid()
    base = Path(tempfile.gettempdir()) / f"gas-lavoro-{uid}"
    try:
        os.mkdir(base, 0o700)
    except FileExistsError:
        pass
    st = os.lstat(base)
    if stat.S_ISLNK(st.st_mode) or not stat.S_ISDIR(st.st_mode) or st.st_uid != uid:
        raise OSError(f"cartella di lavoro non sicura: {base}")
    if stat.S_IMODE(st.st_mode) & 0o077:
        # Secondo passaggio claude.ai su #462, BASSA 2: una cartella dell'utente con permessi
        # più larghi bloccava il backup per sempre. Si riporta a 0700, ma sul descrittore
        # aperto senza seguire collegamenti, e si ricontrolla: se nel frattempo è cambiata,
        # ci si ferma come prima.
        fd = os.open(base, os.O_RDONLY | getattr(os, "O_DIRECTORY", 0)
                     | getattr(os, "O_NOFOLLOW", 0))
        try:
            st2 = os.fstat(fd)
            if (not stat.S_ISDIR(st2.st_mode) or st2.st_uid != uid
                    or (st2.st_dev, st2.st_ino) != (st.st_dev, st.st_ino)):
                raise OSError(f"cartella di lavoro non sicura: {base}")
            os.fchmod(fd, 0o700)
        finally:
            os.close(fd)
        log.warning("backup cifrato: la cartella di lavoro aveva permessi larghi, "
                    "riportata a 0700")
    return base


def _pulisci_temporanee_vecchie(base: Path) -> None:
    """Seconda verifica #452, BASSA 1: le cartelle di lavoro (`gas-backup-*`, con i file in
    chiaro, e `gas-ripristino-*`) di un processo ucciso restano in `base` (la cartella
    di lavoro di Gas, #462 MEDIA). Si tolgono al giro dopo, solo se il nome è quello di
    mkdtemp, sono cartelle vere (mai i collegamenti), dell'utente, più vecchie di
    TEMPORANEA_VECCHIA_S, e mai con un'immagine ancora montata dentro. Mai eccezioni."""
    try:
        voci = [p for p in base.iterdir() if _NOME_TEMPORANEA.fullmatch(p.name)]
    except OSError as e:
        log.warning("backup cifrato: cartelle temporanee non lette: %s", type(e).__name__)
        return
    adesso = time.time()
    for p in voci:
        try:
            st = p.lstat()
            if (p.is_symlink() or not p.is_dir() or st.st_uid != os.getuid()
                    or adesso - st.st_mtime <= TEMPORANEA_VECCHIA_S
                    or os.path.ismount(p / "punto")):
                continue
            shutil.rmtree(p)
        except OSError as e:
            log.warning("backup cifrato: cartella temporanea non tolta (%s): %s",
                        p.name, type(e).__name__)


@contextlib.contextmanager
def _sigterm_come_eccezione() -> Iterator[None]:
    """Seconda verifica #452, BASSA 1: SIGTERM (il timer o `kill`) e SIGHUP diventano SystemExit, così
    i `finally` tolgono le copie in chiaro e staccano l'immagine prima di uscire. Solo nel
    thread principale (altrove `signal.signal` non si può usare); il gestore di prima
    torna al suo posto all'uscita."""
    if threading.current_thread() is not threading.main_thread():
        yield
        return

    prima: dict = {}

    def _esci(signum, frame):  # noqa: ARG001
        # #462 BASSA 2: dal primo segnale gli altri si ignorano, così un secondo SIGTERM
        # non interrompe i `finally` che tolgono le copie in chiaro. Secondo passaggio
        # claude.ai su #462, BASSA 1: si guarda il gestore installato, non `prima`, che
        # può non essere ancora scritto se il segnale arriva durante la registrazione.
        for sg in segnali:
            if signal.getsignal(sg) is _esci:
                signal.signal(sg, signal.SIG_IGN)
        raise SystemExit(128 + signum)

    # anche SIGHUP: chiudere la finestra del Terminale (cosmetica #951). Solo sopra il
    # gestore di serie (R-952R4-1): un segnale ignorato (`nohup`) o gestito da chi ci
    # chiama resta com'era.
    segnali = [signal.SIGTERM] + ([signal.SIGHUP] if hasattr(signal, "SIGHUP") else [])
    for sg in segnali:
        if signal.getsignal(sg) is signal.SIG_DFL:
            prima[sg] = signal.signal(sg, _esci)
    try:
        yield
    finally:
        for sg, gestore in prima.items():
            signal.signal(sg, gestore)


def _copia_provvisorio(sorgente: Path, provvisorio: Path) -> None:
    """Seconda verifica #452, BASSA 2: il provvisorio nella cartella condivisa si crea con
    O_CREAT|O_EXCL|O_NOFOLLOW e 0600: un collegamento o un file già lì non viene seguito né
    riscritto (OSError). Se la copia fallisce dopo la creazione, il provvisorio si toglie."""
    fd = os.open(provvisorio, os.O_WRONLY | os.O_CREAT | os.O_EXCL
                 | getattr(os, "O_NOFOLLOW", 0), 0o600)
    try:
        with os.fdopen(fd, "wb") as uscita, open(sorgente, "rb") as entrata:
            shutil.copyfileobj(entrata, uscita)
    except BaseException:
        provvisorio.unlink(missing_ok=True)  # l'abbiamo creato noi: via
        raise


def crea_backup_cifrato(root: Path, esegui: Esegui = _esegui_default,
                        adesso: Optional[datetime] = None) -> Tuple[Optional[Path], str]:
    """Crea l'immagine cifrata con i FILE_SALVATI di `root` nella cartella(). Mai eccezioni."""
    dest_dir = cartella()
    if dest_dir is None:
        return None, ("nessuna destinazione: iCloud Drive non trovato e "
                      "GAS_BACKUP_CIFRATO_DIR vuota")
    if esegui is _esegui_default and shutil.which("hdiutil") is None:
        return None, "comando `hdiutil` assente: il backup cifrato funziona solo sul Mac"
    pw, motivo = leggi_password(esegui)
    if pw is None:
        return None, motivo
    nome = f"gas-{(adesso or datetime.now()).strftime('%Y%m%d-%H%M%S')}.dmg"
    lavoro, motivo = _lavoro_o_motivo("backup cifrato")
    if lavoro is None:
        return None, motivo
    _pulisci_temporanee_vecchie(lavoro)
    with _sigterm_come_eccezione():
        return _crea_con_cartella(root, esegui, dest_dir, pw, nome, lavoro)


def _lavoro_o_motivo(cosa: str) -> Tuple[Optional[Path], str]:
    """`_cartella_lavoro()` senza eccezioni (§9): (cartella, "") o (None, messaggio)."""
    try:
        return _cartella_lavoro(), ""
    except OSError as e:
        log.warning("%s: %s", cosa, e)
        return None, (f"{cosa} fermato: la cartella di lavoro temporanea non è sicura o non "
                      "si crea (dettagli nel log)")


def _crea_con_cartella(root: Path, esegui: Esegui, dest_dir: Path, pw: str,
                       nome: str, lavoro: Path) -> Tuple[Optional[Path], str]:
    tmp_dir = Path(tempfile.mkdtemp(prefix="gas-backup-", dir=lavoro))  # 0700, sul Mac
    try:
        dati = tmp_dir / "dati"
        dati.mkdir(mode=0o700)
        salvati, saltati, non_salvati = _prepara(Path(root), dati)
        # Verifica esterna #470 V-1: le sole regole fisse non bastano per un backup.
        if not any(n not in FILE_FACOLTATIVI for n in salvati):
            nota = (f"; non salvati perché non leggibili: {', '.join(non_salvati)}"
                    if non_salvati else "")
            return None, f"nessun file da salvare (memoria, .env e cronologia assenti{nota})"
        immagine = tmp_dir / nome
        r = esegui(["hdiutil", "create", "-quiet", "-encryption", "AES-256", "-stdinpass",
                    "-srcfolder", str(dati), "-format", "UDZO", "-volname", "Gas backup",
                    str(immagine)], input=pw.encode("utf-8") + b"\0")
        if r.returncode != 0 or not immagine.is_file():
            return None, f"hdiutil create non riuscito (codice {r.returncode})"
        dest_dir.mkdir(parents=True, exist_ok=True)
        provvisorio = dest_dir / f".{nome}.tmp-{os.getpid()}"
        _togli_provvisorio_orfano(provvisorio)
        _copia_provvisorio(immagine, provvisorio)  # niente collegamenti seguiti
        try:
            finale = dest_dir / nome
            os.replace(provvisorio, finale)
        except OSError:
            provvisorio.unlink(missing_ok=True)  # R-929R4-3: niente provvisori dimenticati
            raise
        _ruota(dest_dir, _keep(), finale)
        note = ([f"mancavano: {', '.join(saltati)}"] if saltati else []) + (
            [f"non salvati perché non leggibili: {', '.join(non_salvati)}"] if non_salvati else [])
        nota = f" ({'; '.join(note)})" if note else ""
        return finale, f"salvati {', '.join(salvati)}{nota}"
    except Exception as e:  # §9: mai un crash, mai il testo dell'eccezione (può avere path)
        log.warning("backup cifrato non riuscito: %s", type(e).__name__)
        return None, f"backup cifrato non riuscito ({type(e).__name__}, dettagli nel log)"
    finally:
        try:
            shutil.rmtree(tmp_dir, ignore_errors=True)  # niente copie in chiaro rimaste
        finally:  # R-985R4-1: l'avviso anche se un segnale interrompe il rmtree
            _avvisa_se_resta(tmp_dir)


def _immagine_cifrata(immagine: Path, esegui: Esegui) -> bool:
    """True solo se `hdiutil isencrypted` esce con 0 e stampa la riga «encrypted: YES».
    Seconda verifica claude.ai #452 (MEDIA): un'immagine NON cifrata `hdiutil attach` la
    apre con qualunque password (provato sul Mac il 2026-12-10), quindi chi entra in iCloud
    potrebbe sostituire una copia con una sua, con dentro un `.env` suo. Mai eccezioni."""
    try:
        r = esegui(["hdiutil", "isencrypted", str(immagine)])
    except Exception as e:  # §9
        log.warning("hdiutil isencrypted non riuscito: %s", type(e).__name__)
        return False
    uscita = (r.stdout or b"").decode("utf-8", "replace")
    return r.returncode == 0 and _CIFRATA_SI.search(uscita) is not None


def _cartelle_sincronizzate() -> List[Path]:
    """Cartelle che iCloud può sincronizzare (Scrivania, Documenti, iCloud Drive): mai .env
    e memoria in chiaro lì dentro (bot #452 V-1). Calcolate a ogni chiamata."""
    casa = Path.home()
    return [casa / "Documents", casa / "Desktop", casa / "Library" / "Mobile Documents"]


def _antenati_esistenti(p: Path) -> List[Path]:
    """Il percorso con i collegamenti risolti nell'ordine giusto anche con «..» dopo un
    collegamento (R-951R4-2: `os.path.realpath`, come fa il sistema quando scrive), e i
    suoi antenati che esistono, dal più vicino alla radice."""
    reale = Path(os.path.realpath(p))
    return [a for a in [reale, *reale.parents] if a.exists()]


def _in_sincronizzata(dest: Path) -> bool:
    """True se `dest` cadrebbe dentro Scrivania, Documenti o iCloud Drive. Due controlli:
    sul percorso, senza distinguere maiuscole e minuscole (sul Mac APFS di default
    «~/documents» è Documenti, R-951R4-3), e sull'identità delle cartelle (st_dev,
    st_ino) degli antenati che esistono. Nel dubbio (errore di lettura) True."""
    try:
        antenati = _antenati_esistenti(dest)
        reale = Path(os.path.realpath(dest))
        sincronizzate = _cartelle_sincronizzate()
        for c in sincronizzate:
            c_reale = Path(os.path.realpath(c))
            for confronto in {c, c_reale}:
                testo_c, testo_d = str(confronto).casefold(), str(reale).casefold()
                if testo_d == testo_c or testo_d.startswith(testo_c.rstrip("/") + "/"):
                    return True
        identita = set()
        for c in sincronizzate:
            if c.exists():
                st = c.stat()
                identita.add((st.st_dev, st.st_ino))
        for a in antenati:
            st = a.stat()
            if (st.st_dev, st.st_ino) in identita:
                return True
        return False
    except (OSError, ValueError) as e:  # ValueError: percorso con NUL (cosmetica #952)
        log.warning("ripristino: cartella di destinazione non controllabile: %s",
                    type(e).__name__)
        return True


def _crea_superiori_0700(dest: Path, create: List[Path]) -> None:
    """Crea le cartelle superiori di `dest` che mancano, tutte 0700 (seconda verifica #452,
    BASSA 3), e le aggiunge a `create` una per una, così anche un errore a metà lascia
    l'elenco giusto per toglierle. Una cartella nata nel frattempo fa fallire (mkdir
    esclusiva), mai riusata."""
    mancanti: List[Path] = []
    p = dest.parent
    while not p.exists() and not p.is_symlink():
        mancanti.append(p)
        p = p.parent
    for c in reversed(mancanti):
        c.mkdir(mode=0o700)
        create.append(c)
        os.chmod(c, 0o700)  # mkdir applica la umask: si rimettono i bit giusti


def _togli_create(dest: Optional[Path], create: List[Path]) -> None:
    """Toglie SOLO ciò che questa chiamata ha creato: `dest` col suo contenuto (i file in
    chiaro copiati a metà) se l'ha creata lei, poi le superiori create, solo se vuote
    (rmdir, mai rmtree: B-951R4-1). Mai eccezioni; quello che resta va nel log."""
    if dest is not None:
        try:
            shutil.rmtree(dest)
        except OSError as e:
            log.warning("ripristino: cartella con file in chiaro non tolta (%s): %s",
                        dest, type(e).__name__)
    for c in reversed(create):
        try:
            c.rmdir()
        except OSError:
            break


def ripristina_backup_cifrato(immagine: Path, dest: Path, esegui: Esegui = _esegui_default
                              ) -> Tuple[Optional[Path], str]:
    """Apre `immagine` (password dal Portachiavi) e copia i file in `dest`, cartella NUOVA:
    se esiste già, si ferma. Mai sopra i file vivi. Lavora su una copia privata
    dell'immagine; rifiuta un'immagine non cifrata e una con collegamenti simbolici al posto
    dei file. Mai eccezioni."""
    immagine, dest = Path(immagine), Path(dest)
    if not immagine.is_file():
        return None, "immagine non trovata"
    if dest.exists():
        return None, "la cartella di ripristino esiste già: scegline una nuova"
    if _in_sincronizzata(dest):
        return None, ("la cartella di ripristino sta in una cartella sincronizzata con "
                      "iCloud (Scrivania, Documenti o iCloud Drive): .env e memoria "
                      "finirebbero in chiaro fuori dal Mac. Scegline una fuori")
    if esegui is _esegui_default and shutil.which("hdiutil") is None:
        return None, "comando `hdiutil` assente: il ripristino funziona solo sul Mac"
    lavoro, motivo = _lavoro_o_motivo("ripristino")
    if lavoro is None:
        return None, motivo
    _pulisci_temporanee_vecchie(lavoro)
    with _sigterm_come_eccezione():
        return _ripristina_con_cartella(immagine, dest, esegui, lavoro)


def _ripristina_con_cartella(immagine: Path, dest: Path, esegui: Esegui, lavoro: Path
                             ) -> Tuple[Optional[Path], str]:
    base = Path(tempfile.mkdtemp(prefix="gas-ripristino-", dir=lavoro))  # 0700, sul Mac
    punto = base / "punto"
    montata = False
    create: List[Path] = []
    dest_creata = False
    riuscito = False
    try:
        # R-933R4-1: controllo e montaggio sulla STESSA copia privata. Sul percorso in
        # iCloud chi ha accesso potrebbe sostituire il file tra isencrypted e attach.
        copia = base / immagine.name
        shutil.copyfile(immagine, copia)
        if not _immagine_cifrata(copia, esegui):
            return None, ("l'immagine non è cifrata (o hdiutil non lo conferma): non la "
                          "ripristino; può essere stata sostituita")
        pw, motivo = leggi_password(esegui)
        if pw is None:
            return None, motivo
        punto.mkdir(mode=0o700)
        r = esegui(["hdiutil", "attach", "-quiet", "-nobrowse", "-readonly", "-noautoopen",
                    "-stdinpass", "-mountpoint", str(punto), str(copia)],
                   input=pw.encode("utf-8") + b"\0")
        if r.returncode != 0:
            return None, ("immagine non aperta (password sbagliata o file rovinato, "
                          f"codice {r.returncode})")
        montata = True
        # Seconda verifica claude.ai #452 e R-933R4-2: is_file() segue i collegamenti, che
        # porterebbero qui un file qualsiasi del Mac. Gas non ne mette mai in una copia:
        # una copia che si apre con la password e li contiene non l'ha fatta Gas.
        collegamenti = [n for n in FILE_SALVATI if (punto / n).is_symlink()]
        if collegamenti:
            return None, (f"nell'immagine ci sono collegamenti ({', '.join(collegamenti)}) "
                          "che Gas non mette mai: non la ripristino. Qualcuno può conoscere "
                          "la password: vedi reports/setup_backup_cifrato.md")
        _crea_superiori_0700(dest, create)
        # B-951R4-1: `dest` sempre con mkdir esclusiva. Se nel frattempo è nata (anche come
        # collegamento verso i file vivi) si fallisce: mai copiare in una cartella non nostra.
        dest.mkdir(mode=0o700)
        dest_creata = True
        os.chmod(dest, 0o700)
        copiati = []
        for nome in FILE_SALVATI:
            src = punto / nome
            if src.is_file():
                shutil.copyfile(src, dest / nome)
                os.chmod(dest / nome, 0o600)
                copiati.append(nome)
        if not copiati:
            return None, "nell'immagine non c'è nessun file di Gas"
        # S470-3: come la creazione (verifica esterna #470 V-1), le sole regole fisse non
        # fanno una copia di Gas: niente ripristino, e i file copiati si tolgono.
        if not any(n not in FILE_FACOLTATIVI for n in copiati):
            return None, ("nell'immagine ci sono solo le regole fisse, senza memoria, .env e "
                          "cronologia: Gas non fa copie così, non la ripristino")
        riuscito = True
        return dest, f"ripristinati {', '.join(copiati)} in una cartella nuova"
    except Exception as e:  # §9
        log.warning("ripristino non riuscito: %s", type(e).__name__)
        return None, f"ripristino non riuscito ({type(e).__name__}, dettagli nel log)"
    finally:
        if not riuscito:  # BASSA 3: mai file in chiaro a metà, solo ciò che abbiamo creato
            _togli_create(dest if dest_creata else None, create)
        # #462 BASSA 3: un segnale durante `hdiutil attach` può arrivare a montaggio già
        # fatto: prima si stacca, solo dopo si cancella la cartella di lavoro.
        if not montata and os.path.ismount(punto):
            montata = True
        staccata = not montata
        if montata:
            try:
                staccata = esegui(["hdiutil", "detach", "-quiet", str(punto)]).returncode == 0
            except Exception as e:  # §9
                log.warning("immagine non staccata: %s", type(e).__name__)
        if staccata:  # via anche la copia privata dell'immagine
            shutil.rmtree(base, ignore_errors=True)
        else:  # mai cancellare dentro un'immagine ancora montata
            log.warning("immagine ancora montata in %s: staccala con hdiutil detach", punto)

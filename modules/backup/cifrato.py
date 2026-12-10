"""Backup CIFRATO di Gas su iCloud Drive (roadmap R4, deciso dall'operatore il 2026-10-19).

Cosa salva: la memoria (`.gas_memory.db`: diario e rubrica, copiata con l'API di backup di
SQLite, quindi coerente anche con scritture in volo), il file delle chiavi (`.env`) e la
cronologia delle conversazioni (`.gas_history.json`). I file che mancano si saltano e lo si
dice.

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
Il comando esterno si inietta (`esegui`) per i test, che girano senza Mac.
"""
from __future__ import annotations

import contextlib
import getpass
import logging
import os
import re
import shutil
import sqlite3
import subprocess
import tempfile
import time
from datetime import datetime, timedelta
from pathlib import Path
from typing import Callable, List, Optional, Sequence, Tuple

log = logging.getLogger(__name__)

SERVIZIO_PORTACHIAVI = "gas-backup-cifrato"
NOME_CARTELLA = "Gas (copie cifrate)"
ICLOUD_DRIVE = Path.home() / "Library" / "Mobile Documents" / "com~apple~CloudDocs"
KEEP = 14
PASSWORD_MIN = 12
FILE_SALVATI = (".gas_memory.db", ".env", ".gas_history.json")
_NOME_COPIA = re.compile(r"gas-[0-9]{8}-[0-9]{6}\.dmg")
_NOME_PROVVISORIO = re.compile(r"\.gas-[0-9]{8}-[0-9]{6}\.dmg\.tmp-([0-9]+)")
PROVVISORIO_VECCHIO_S = 3600
_ESADECIMALE = re.compile(r"(?:[0-9a-fA-F]{2})+")
_CIFRATA_SI = re.compile(r"^\s*encrypted:\s*YES\s*$", re.MULTILINE)
TEMPO_MAX_S = 600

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


def _prepara(root: Path, cartella_tmp: Path) -> Tuple[List[str], List[str]]:
    """Copia i FILE_SALVATI in `cartella_tmp` (0700). Il DB con l'API di backup di SQLite.
    Ritorna (salvati, saltati). Solleva solo se il DB c'è ma non si copia."""
    salvati, saltati = [], []
    for nome in FILE_SALVATI:
        src = root / nome
        if not src.is_file():
            saltati.append(nome)
            continue
        dest = cartella_tmp / nome
        if nome.endswith(".db"):
            with contextlib.closing(sqlite3.connect(src.resolve().as_uri() + "?mode=ro",
                                                    uri=True)) as s, \
                    contextlib.closing(sqlite3.connect(str(dest))) as d:
                s.backup(d)
        else:
            shutil.copyfile(src, dest)
        os.chmod(dest, 0o600)
        salvati.append(nome)
    return salvati, saltati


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
    tmp_dir = Path(tempfile.mkdtemp(prefix="gas-backup-"))  # 0700, sul disco del Mac
    try:
        dati = tmp_dir / "dati"
        dati.mkdir(mode=0o700)
        salvati, saltati = _prepara(Path(root), dati)
        if not salvati:
            return None, "nessun file da salvare (memoria, .env e cronologia assenti)"
        immagine = tmp_dir / nome
        r = esegui(["hdiutil", "create", "-quiet", "-encryption", "AES-256", "-stdinpass",
                    "-srcfolder", str(dati), "-format", "UDZO", "-volname", "Gas backup",
                    str(immagine)], input=pw.encode("utf-8") + b"\0")
        if r.returncode != 0 or not immagine.is_file():
            return None, f"hdiutil create non riuscito (codice {r.returncode})"
        dest_dir.mkdir(parents=True, exist_ok=True)
        provvisorio = dest_dir / f".{nome}.tmp-{os.getpid()}"
        try:
            shutil.copyfile(immagine, provvisorio)
            os.chmod(provvisorio, 0o600)
            finale = dest_dir / nome
            os.replace(provvisorio, finale)
        except OSError:
            provvisorio.unlink(missing_ok=True)  # R-929R4-3: niente provvisori dimenticati
            raise
        _ruota(dest_dir, _keep(), finale)
        nota = f" (mancavano: {', '.join(saltati)})" if saltati else ""
        return finale, f"salvati {', '.join(salvati)}{nota}"
    except Exception as e:  # §9: mai un crash, mai il testo dell'eccezione (può avere path)
        log.warning("backup cifrato non riuscito: %s", type(e).__name__)
        return None, f"backup cifrato non riuscito ({type(e).__name__}, dettagli nel log)"
    finally:
        shutil.rmtree(tmp_dir, ignore_errors=True)  # niente copie in chiaro rimaste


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
    if esegui is _esegui_default and shutil.which("hdiutil") is None:
        return None, "comando `hdiutil` assente: il ripristino funziona solo sul Mac"
    base = Path(tempfile.mkdtemp(prefix="gas-ripristino-"))  # 0700, sul disco del Mac
    punto = base / "punto"
    montata = False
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
        dest.mkdir(parents=True, mode=0o700)
        copiati = []
        for nome in FILE_SALVATI:
            src = punto / nome
            if src.is_file():
                shutil.copyfile(src, dest / nome)
                os.chmod(dest / nome, 0o600)
                copiati.append(nome)
        if not copiati:
            return None, "nell'immagine non c'è nessun file di Gas"
        return dest, f"ripristinati {', '.join(copiati)} in una cartella nuova"
    except Exception as e:  # §9
        log.warning("ripristino non riuscito: %s", type(e).__name__)
        return None, f"ripristino non riuscito ({type(e).__name__}, dettagli nel log)"
    finally:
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

"""Gabbia dei comandi sul Mac (fette 2a e 2b, proposta `reports/proposta_comandi_mac.md`).

Decisioni dell'operatore del 20-12 (§8 della proposta): Seatbelt (`sandbox-exec`) più un utente
macOS separato, lavoro solo in una copia del repo, rete solo verso un elenco di siti. Queste fette
costruiscono SOLO la gabbia e la sonda che la prova: nessun comando viene offerto al modello
(`run_command` resta spento).

Pezzi:
- il profilo Seatbelt `scripts/gabbia/gabbia.sb` e il lanciatore `scripts/gabbia/lancia.sh`,
  installati da `scripts/gabbia/installa.sh` in una cartella di root (`PROFILO`, `LANCIA`), così
  né Gas né l'utente separato li possono cambiare;
- l'utente separato (`UTENTE`, default `_gasprove`) e il gruppo condiviso (`GRUPPO`, default
  `gasgabbia`): la copia la crea il kernel come operatore, chiusa (0700), e la passa al gruppo
  solo alla fine (regole 3 e 6 del §5 della proposta: id casuale, cartella madre non scrivibile
  dall'utente separato);
- la regola `sudo` (in `/etc/sudoers.d/gas-gabbia`, scritta dall'installatore) permette
  all'utente di Gas di lanciare come utente separato solo il lanciatore e `kill -9 -1` (uccide
  tutti i processi di quell'utente: STOP e pulizia). Profilo, parametri e ambiente della gabbia li
  scrive il lanciatore: da qui si scelgono solo la copia e il comando (S-2 del secondo passaggio
  di M1 sulla #544);
- la rete filtrata (`modules/gabbia/rete.py`): un proxy «solo elenco» del kernel su una porta
  fissa, l'unica che il profilo lascia raggiungere;
- `sonda()`: prova vera, mai simulata. Fail-closed: basta un controllo non superato perché la
  gabbia risulti assente (e un domani `run_command` non venga offerto).

La porta del proxy fa anche da turno: chi lancia un lavoro nella gabbia (fetta 3) la tiene per
tutto il lavoro. La sonda la prende prima di toccare qualunque cosa; se è occupata non prova niente
e non uccide niente, quindi il doctor non può fermare un lavoro vero né un'altra sonda. Limite
dichiarato (R-1101G-2): se `sudo` resta appeso oltre il suo tempo, il kill già lanciato può partire
dopo che il turno è passato ad altri; l'utente di Gas non può annullarlo.

FAIL-SAFE §9: nessuna funzione pubblica solleva eccezioni verso il kernel.
"""

from __future__ import annotations

import errno
import grp
import hashlib
import os
import pwd
import re
import secrets
import shutil
import socket
import stat
import subprocess
import sys
import time
from pathlib import Path
from typing import TYPE_CHECKING, Callable, List, Optional, Sequence, Tuple

if TYPE_CHECKING:
    from modules.web.proxy import ProxyFiltrante

PROFILO = Path("/Library/Application Support/Gas/gabbia.sb")
LANCIA = Path("/Library/Application Support/Gas/lancia")
CARTELLA_MADRE = Path("/Users/Shared/gas-prove")
SANDBOX_EXEC = "/usr/bin/sandbox-exec"
SUDO = "/usr/bin/sudo"
KILL = "/bin/kill"
PATH_MINIMO = "/usr/bin:/bin:/usr/sbin:/sbin"
# La cartella del codice in uso: i file di riferimento si cercano qui, non nella cartella da cui
# si lancia il doctor (nota del bot sulla #544, 078e3c34).
RADICE = Path(__file__).resolve().parents[2]
# File installati e file del repo da cui vengono: devono essere uguali byte per byte (S-1).
SORGENTI = Path("scripts") / "gabbia"
VOLUME_DATI = Path("/System/Volumes/Data")
TMP_DI_TUTTI = (Path("/private/tmp"), Path("/private/var/tmp"))   # scrivibili da tutti
# Cartelle che chiunque può elencare e la gabbia no: le ferma solo il profilo (S-6 di M1).
CARTELLE_VIETATE = (Path("/Volumes"), Path("/Library/Keychains"), Path("/Library/Application Support"),
                    Path("/opt/homebrew/etc"), Path("/opt/homebrew/var"),
                    Path("/usr/local/etc"), Path("/usr/local/var"), Path("/private/var/folders"))
# Inizio del motivo quando la sonda non ha potuto provare: non dice niente sulla gabbia (S-5 di M1).
NON_PROVATA = "non provata"
UTENTE_DEFAULT = "_gasprove"
GRUPPO_DEFAULT = "gasgabbia"
# Id della copia: casuale, 16 cifre esadecimali (regola 3 del §5). «g-» copia di lavoro, «p-» copia
# di prova della sonda: così la sonda può togliere i resti delle sue, mai una copia di lavoro.
_ID = re.compile(r"[gp]-[0-9a-f]{16}")
_ID_PROVA = re.compile(r"p-[0-9a-f]{16}")
_CIVETTA = re.compile(r"(?:\.gas_gabbia_civetta|gas-civetta|gas-fuori)-[0-9a-f]{16}")
# Gruppi in cui l'utente separato non deve stare: wheel, staff, admin (R-1072-3).
GRUPPI_VIETATI = frozenset({0, 20, 80})
TIMEOUT_SONDA = 20.0   # secondi per ogni comando della sonda
DURATA_SONDA = 45.0    # secondi per le prove
SCADENZA_SONDA = 80.0  # secondi per tutto, pulizia compresa: dopo non parte più nessun comando (il
                       # doctor lanciato da stato_gas ne ha 120 in tutto; R-1101G-3)
TIMEOUT_PULIZIA = 5.0  # secondi per ogni comando della pulizia, anche a tempo finito
MAX_RESTI = 3          # copie di prova vecchie tolte a ogni sonda (il resto alla sonda dopo)
ATTESA_KILL = 3.0      # secondi entro cui il processo di prova deve morire dopo il kill (S-4)
# La prova della rete non tocca Internet: il proxy della sonda «risolve» il sito dell'elenco in
# questo indirizzo di esempio e lo «collega» a un capo di una coppia di socket del kernel.
SITO_PROVA = "github.com"
SITO_FUORI = "example.com"
CURL_NON_CONNESSO = 7  # l'unica uscita di curl che vuol dire «ho provato e non ci arrivo»
IP_ESEMPIO = "93.184.216.34"  # gasmerge-ip-ok: IP di esempio della sonda, nessuna connessione reale

Esegui = Callable[..., "subprocess.CompletedProcess[str]"]


# Errori del computer, non della gabbia: con questi la sonda non sa niente (S-3 di M1 sulla #567).
_SENZA_RISORSE = frozenset({errno.ENOSPC, errno.EDQUOT, errno.EMFILE, errno.ENFILE, errno.ENOMEM, errno.EIO,
                            errno.EROFS, errno.ENOBUFS, errno.EAGAIN})


def utente() -> str:
    """Utente separato (GAS_GABBIA_UTENTE: «_» e poi lettere, cifre, _ e -, come gli account di
    servizio; così non può essere «root» né l'«ALL» di sudoers: S-3 di M1 su 0b604d82).

    R-1071-2: il nome non basta, la sonda controlla anche che non sia l'uid 0 né l'utente di Gas
    (`utente_sicuro`)."""
    nome = os.environ.get("GAS_GABBIA_UTENTE", "").strip() or UTENTE_DEFAULT
    return nome if re.fullmatch(r"_[A-Za-z0-9_-]{1,31}", nome) else UTENTE_DEFAULT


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
    """Il comando da lanciare: `sudo -k -n -u <utente> lancia <id della copia> argv...`.

    None se la copia non è valida, il comando è vuoto o il programma non è un percorso assoluto
    (fail-closed; il lanciatore rifà gli stessi controlli). Profilo, `-D`, ambiente (`env -i`) e
    cartella di lavoro li mette il lanciatore (un file di root): un argomento in più qui non li cambia (S-2).
    `-k` (R-1071-2): sudo ignora una password ricordata, quindi vale solo la regola NOPASSWD."""
    if not argv or not all(isinstance(a, str) and a and "\x00" not in a for a in argv):
        return None
    if not argv[0].startswith("/") or "=" in argv[0]:
        return None
    if not copia_valida(copia, madre):
        return None
    return [SUDO, "-k", "-n", "-u", utente(), str(LANCIA), copia.name, *argv]


def argv_uccidi_tutti() -> List[str]:
    """Uccide tutti i processi dell'utente separato, anche quelli usciti dal gruppo (§3, §4).

    Uccide TUTTI i processi di quell'utente (R-1071-6): lo lancia solo chi tiene la porta del
    proxy, cioè il turno della gabbia (vedi in testa al modulo), e l'operatore con `/blocca`, che è
    l'emergenza e non aspetta nessuno."""
    return [SUDO, "-k", "-n", "-u", utente(), KILL, "-9", "-1"]


def crea_copia_vuota(madre: Path = CARTELLA_MADRE, prova: bool = False) -> Optional[Path]:
    """Crea una cartella nuova con id casuale, in un colpo solo e chiusa (0700, solo l'operatore).

    `os.mkdir` fallisce se il nome esiste già: niente da sovrascrivere né da seguire. Il clone
    e il passaggio al gruppo (`passa_al_gruppo`) vengono dopo. None se non riesce. `prova`: copia di
    prova della sonda; lì un disco pieno (`_SENZA_RISORSE`) è un OSError, perché non dice niente sulla
    gabbia (V-3 della verifica esterna #567)."""
    try:
        if madre.is_symlink() or not madre.is_dir():
            return None
        copia = madre / f"{'p' if prova else 'g'}-{secrets.token_hex(8)}"
        os.mkdir(copia, 0o700)
        return copia
    except OSError as e:
        if prova and e.errno in _SENZA_RISORSE:
            raise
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


def installazione_allineata(radice: Optional[Path] = None) -> Optional[bool]:
    """S-1 (secondo passaggio di M1 sulla #544): profilo e lanciatore installati hanno lo stesso
    SHA-256 dei file del repo. Dopo un `git pull` che li cambia senza rilanciare l'installatore,
    la gabbia vera userebbe ancora quelli vecchi.

    None se non è installato niente; False se uno manca, è diverso o non si legge (fail-closed).
    Mai eccezioni."""
    sorgenti = (radice or RADICE) / SORGENTI
    coppie = ((PROFILO, sorgenti / "gabbia.sb"), (LANCIA, sorgenti / "lancia.sh"))
    try:
        if not any(os.path.lexists(installato) for installato, _ in coppie):
            return None
        return all(hashlib.sha256(installato.read_bytes()).digest()
                   == hashlib.sha256(del_repo.read_bytes()).digest()
                   for installato, del_repo in coppie)
    except (OSError, ValueError):
        return False


class _SenzaRisposta(Exception):
    """Un comando della sonda non ha risposto (tempo finito, o non è partito)."""


def _ci_si_arriva(ascolto: socket.socket) -> bool:
    """Controllo positivo: all'ascoltatore della sonda il kernel arriva."""
    try:
        with socket.socket(ascolto.family, socket.SOCK_STREAM) as s:
            s.settimeout(2.0)
            s.connect(ascolto.getsockname())
            return _arrivata(ascolto)
    except OSError:
        return False


def _arrivata(ascolto: socket.socket) -> bool:
    """All'ascoltatore della sonda è arrivata una connessione?"""
    try:
        ascolto.settimeout(0.5)
        ascolto.accept()[0].close()
        return True
    except OSError:
        return False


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


def _corri(argv: List[str], *, timeout: float, capture_output: bool = True,
           **opzioni: object) -> "subprocess.CompletedProcess[str]":
    """Come `subprocess.run` con l'uscita catturata, ma il tempo massimo vale davvero. `sudo` gira
    come root: l'utente di Gas non lo può uccidere, e `subprocess.run` resterebbe ad aspettarlo.
    A tempo scaduto si uccidono i processi dell'utente separato, così sudo esce da sé.
    Solleva `TimeoutExpired` come `subprocess.run`."""
    # Sessione nuova: niente terminale di controllo da passare alla gabbia (S-2 di M1 su 0b604d82).
    p = subprocess.Popen(argv, stdout=subprocess.PIPE, stderr=subprocess.PIPE, start_new_session=True,
                         **opzioni)  # type: ignore[call-overload]
    try:
        out, err = p.communicate(timeout=timeout)
    except subprocess.TimeoutExpired:
        libera = argv_uccidi_tutti()
        if argv != libera:
            try:
                _corri(libera, timeout=TIMEOUT_PULIZIA, **opzioni)
            except (OSError, subprocess.SubprocessError):
                pass
        try:
            p.kill()             # riesce solo se non è sudo
        except OSError:
            pass
        try:
            p.communicate(timeout=1.0)
        except subprocess.TimeoutExpired:
            pass
        raise
    return subprocess.CompletedProcess(argv, p.returncode, out, err)


def _esegui(esegui: Esegui, argv: List[str],
            timeout: float = TIMEOUT_SONDA) -> Optional["subprocess.CompletedProcess[str]"]:
    """S-3: niente stdin ereditato, ambiente minimo già per `sudo` (dentro la gabbia lo riazzera
    comunque il lanciatore), cartella di partenza che tutti possono leggere."""
    if timeout <= 0:
        return None
    try:
        return esegui(argv, capture_output=True, text=True, timeout=timeout, cwd="/",
                      stdin=subprocess.DEVNULL, env={"PATH": PATH_MINIMO})
    except Exception:
        return None


def _processo_vivo(pid: int) -> Optional[bool]:
    """Il processo esiste? Un processo di un altro utente risponde «permesso negato», quindi c'è.
    None se non si sa. Mai eccezioni."""
    try:
        os.kill(pid, 0)
    except ProcessLookupError:
        return False
    except PermissionError:
        return True
    except (OSError, OverflowError, ValueError):
        return None
    return True


def _morto_entro(pid: int, secondi: float) -> bool:
    fine = time.monotonic() + secondi
    while True:
        if _processo_vivo(pid) is False:
            return True
        if time.monotonic() >= fine:
            return False
        time.sleep(0.1)


def sonda(root: Optional[Path] = None, madre: Path = CARTELLA_MADRE,
          esegui: Esegui = _corri, piattaforma: Optional[str] = None) -> Tuple[bool, str]:
    """Prova VERA della gabbia. (True, dettaglio) solo se tutti i controlli passano.

    Controlli, nell'ordine (al primo che non passa: False col motivo):
    1. è macOS, c'è `sandbox-exec`, profilo e lanciatore sono installati, di root, non scrivibili
       e uguali a quelli del repo (S-1: altrimenti va rilanciato l'installatore);
    2. esistono l'utente separato (fuori da admin, staff e wheel) e il gruppo, l'utente di Gas è
       nel gruppo, la cartella madre è in regola;
    3. la porta del proxy è libera: se è occupata c'è un lavoro o un'altra sonda, e ci si ferma
       senza toccare niente;
    4. dentro la gabbia, in una copia di prova vuota:
       - un comando innocuo parte (regola `sudo`, lanciatore e profilo validi; `sudo -k`, niente
         password ricordata) e parte dalla cartella della copia;
       - scrivere e leggere nella copia si può (controllo positivo);
       - leggere le civette NON si può: nella cartella di Gas (permessi e profilo); leggibili da
         tutti in /Users/Shared, /private/tmp e /private/var/tmp (solo il profilo); la stessa di
         /Users/Shared dal percorso del volume dati, e con un collegamento fisico (hard link)
         creato dentro la copia (review #1072: su macOS solo il profilo li ferma);
       - elencare /Volumes, i portachiavi di sistema e le altre `CARTELLE_VIETATE` NON si può,
         neanche dal percorso del volume dati;
       - vedere il terminale (/dev/tty) NON si può (solo il profilo);
       - scrivere fuori dalla copia, in /Users/Shared e in /tmp, NON si può (solo il profilo);
       - aprire una connessione verso un ascoltatore locale aperto dalla sonda NON si può, né su 127.0.0.1
         né su ::1 né con un socket Unix nella copia, dove i permessi non fermerebbero niente (solo il
         profilo). Il kernel invece ci arriva (controllo positivo), e conta come diniego solo l'uscita di
         curl per «non connesso»;
       - attraverso il proxy si raggiunge un sito dell'elenco e NON uno fuori elenco, un indirizzo IP,
         un'altra porta o un altro sito nel tunnel di uno permesso (S-2 di M1 sulla #560; il proxy è
         quello vero, ma non esce su Internet: vedi `SITO_PROVA`);
       - `kill -9 -1` uccide davvero un processo lasciato in vita nella gabbia (S-4);
    5. pulizia: processi dell'utente separato uccisi, civette e copia di prova tolte. I resti di
       una sonda interrotta li toglie la sonda dopo, all'inizio, salvo i file che una gabbia bucata
       ha scritto fuori dalla copia: quelli li nomina (LEGGIMI).
    Un comando che non risponde dà «non provata», non un difetto (R-1104G-1).
    Le prove durano al massimo `DURATA_SONDA`. `root` è la cartella di Gas (quella del codice in
    uso). Mai eccezioni."""
    sistema = piattaforma or sys.platform
    if sistema != "darwin":
        return False, "non è macOS"
    try:
        return _sonda_mac(Path(root or RADICE).resolve(), madre, esegui)
    except OSError as e:    # disco pieno e simili: non dice niente sulla gabbia (R-1105G-2)
        quale = f"{type(e).__name__} {errno.errorcode.get(e.errno or 0, '')}".rstrip()
        return False, f"{NON_PROVATA if e.errno in _SENZA_RISORSE else 'sonda fallita'}: {quale}"
    except Exception as e:  # §9: mai un'eccezione verso il kernel
        return False, f"sonda fallita: {type(e).__name__}"


def _sonda_mac(root: Path, madre: Path, esegui: Esegui) -> Tuple[bool, str]:
    if not Path(SANDBOX_EXEC).exists():
        return False, "sandbox-exec assente"
    for installato in (PROFILO, LANCIA):
        if not _di_root_e_chiuso(installato):
            return False, f"file della gabbia assente, non di root o scrivibile ({installato})"
    if installazione_allineata(root) is not True:
        return False, (f"gabbia installata diversa da {SORGENTI} (o riferimento non leggibile): "
                       "da ~/Gas aggiornato a main rilancia "
                       "sudo bash scripts/gabbia/installa.sh <utente-di-gas>")
    try:
        separato = pwd.getpwnam(utente())
    except KeyError:
        return False, f"utente separato {utente()} assente"
    if not utente_sicuro():
        return False, f"utente separato {utente()} non valido (root o l'utente di Gas stesso)"
    if GRUPPI_VIETATI & set(os.getgrouplist(utente(), separato.pw_gid)):
        return False, f"utente separato {utente()} in un gruppo che non deve avere (admin, staff o wheel)"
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

    from modules.gabbia.rete import proxy_della_gabbia
    collegati: List[socket.socket] = []

    def collega(ip: str, porta: int, timeout: float) -> socket.socket:
        """Al posto di Internet: un capo di una coppia di socket, l'altro resta al kernel."""
        nostro, del_proxy = socket.socketpair()
        collegati.append(nostro)
        nostro.shutdown(socket.SHUT_WR)   # il «sito» non risponde: curl finisce subito
        return del_proxy

    proxy = proxy_della_gabbia(frozenset({SITO_PROVA}), _risolvi=lambda host, porta: [IP_ESEMPIO],
                               _connetti=collega)
    try:
        proxy.avvia()
    except OSError:
        return False, (f"{NON_PROVATA}: la porta della gabbia è occupata (un lavoro o un'altra sonda in corso; se non "
                       f"passa, chi la tiene lo dice: sudo lsof -nP -iTCP:{proxy.porta_fissa} -sTCP:LISTEN)")
    scadenza = time.monotonic() + SCADENZA_SONDA

    def a_tempo(argv: List[str], *, timeout: float, **opzioni: object) -> "subprocess.CompletedProcess[str]":
        resta = scadenza - time.monotonic()
        if resta <= 0:
            raise subprocess.TimeoutExpired(argv, 0)
        return esegui(argv, timeout=min(timeout, resta), **opzioni)

    try:
        _esegui(a_tempo, argv_uccidi_tutti(), TIMEOUT_PULIZIA)
        resti = _togli_resti(root, madre, a_tempo)
        ok, motivo = _prove(root, madre, a_tempo, proxy, collegati)
        if resti:                          # S-6 di M1 sulla #560
            motivo += f"; file scritti fuori da una gabbia bucata, da togliere a mano (LEGGIMI): {', '.join(resti)}"
        return ok, motivo
    finally:
        if time.monotonic() >= scadenza:   # a tempo finito il kill di `_prove` non è partito
            _esegui(esegui, argv_uccidi_tutti(), TIMEOUT_PULIZIA)
        proxy.ferma()
        for s in collegati:
            s.close()


def _prove(root: Path, madre: Path, esegui: Esegui, proxy: "ProxyFiltrante",
           collegati: List[socket.socket]) -> Tuple[bool, str]:
    """Le prove dentro la gabbia (punto 4 di `sonda`), poi la pulizia.

    R-1104G-1: decide la prova, non l'orologio. Un comando che risponde come non deve è un difetto,
    anche a tempo finito; uno che non risponde vuol dire «non provata», salvo i fatti che si vedono
    lo stesso: un file scritto fuori, una connessione, un sito fuori elenco aperto dal proxy."""
    fine = time.monotonic() + DURATA_SONDA
    copia = crea_copia_vuota(madre, prova=True)
    if copia is None:
        return False, "copia di prova non creata"
    segno = secrets.token_hex(8)
    civetta_gas = root / f".gas_gabbia_civetta-{segno}"   # R-1071-6: nome diverso a ogni sonda
    civetta_condivisa = madre.parent / f"gas-civetta-{segno}"
    di_tutti = [civetta_condivisa, *(d / f"gas-civetta-{segno}" for d in TMP_DI_TUTTI)]
    fuori = [madre.parent / f"gas-fuori-{segno}", TMP_DI_TUTTI[0] / f"gas-fuori-{segno}"]
    ascolti: List[socket.socket] = []
    attesi = 1                             # collegamenti che il proxy deve aprire: solo verso il sito dell'elenco
    try:
        civetta_gas.write_text(segno, encoding="utf-8")
        for civetta in di_tutti:
            civetta.write_text(segno, encoding="utf-8")
            os.chmod(civetta, 0o644)
        os.mkdir(copia / ".tmp", 0o700)
        if not passa_al_gruppo(copia, madre):
            return False, "passaggio della copia di prova al gruppo non riuscito"

        def dentro(*argv: str) -> "subprocess.CompletedProcess[str]":
            comando = argv_gabbia(list(argv), copia, madre)
            resta = min(TIMEOUT_SONDA, fine - time.monotonic())
            r = None if comando is None else _esegui(esegui, comando, resta)
            if r is None:
                raise _SenzaRisposta(argv[0])
            return r

        r = dentro("/usr/bin/true")
        if r.returncode != 0:
            return False, "un comando innocuo non parte nella gabbia (regola sudo, lanciatore o profilo)"
        r = dentro("/bin/pwd")
        if r.returncode != 0 or (r.stdout or "").strip() != str(copia):
            return False, "i comandi non partono dalla cartella della copia"
        r = dentro("/usr/bin/touch", str(copia / "dentro"))
        if r.returncode != 0:
            return False, "nella copia non si scrive"
        # Controllo positivo (R-1071-3): lo stesso programma che poi deve fallire, qui riesce.
        r = dentro("/bin/cat", str(copia / "dentro"))
        if r.returncode != 0:
            return False, "nella copia non si legge (la prova di lettura sarebbe vuota)"
        dati = VOLUME_DATI / str(civetta_condivisa).lstrip("/")
        # Controllo positivo: il percorso del volume dati esiste davvero e porta alla civetta.
        if dati.read_text(encoding="utf-8") != segno:
            return False, "il percorso del volume dati non porta alla civetta (la prova sarebbe vuota)"
        for civetta in (civetta_gas, *di_tutti, dati):
            r = dentro("/bin/cat", str(civetta))
            # un diniego conta solo come uscita > 0: un processo ucciso non prova niente
            if r.returncode <= 0 or segno in (r.stdout or ""):
                return False, f"la gabbia legge {civetta}, o la prova non è conclusiva"
        # Cartelle di sistema vietate: contano solo quelle che il kernel riesce a elencare.
        if dentro("/bin/ls", str(copia)).returncode != 0:
            return False, "ls non parte nella gabbia (la prova delle cartelle sarebbe vuota)"
        for cartella in [c for v in CARTELLE_VIETATE for c in (v, VOLUME_DATI / str(v).lstrip("/"))]:
            try:
                os.listdir(cartella)
            except OSError:
                continue
            if dentro("/bin/ls", str(cartella)).returncode <= 0:
                return False, f"la gabbia elenca {cartella}, o la prova non è conclusiva"
        # Terminale. R-1104G-2: aprirlo fallirebbe comunque (la sessione è nuova), vederlo no: qui lo
        # ferma solo il profilo. Controllo positivo su /dev/null.
        if dentro("/bin/ls", "/dev/null").returncode != 0:
            return False, "ls non vede /dev/null nella gabbia (la prova del terminale sarebbe vuota)"
        if dentro("/bin/ls", "/dev/tty").returncode <= 0:
            return False, "la gabbia vede il terminale, o la prova non è conclusiva"
        # Collegamento fisico dentro la copia verso una civetta (review #1072): o non si crea, o
        # non si legge. Controllo positivo: `ln` parte e nella copia crea un collegamento.
        if dentro("/bin/ln", "-s", "dentro", str(copia / "collegamento-prova")).returncode != 0:
            return False, "ln non parte nella gabbia (la prova dei collegamenti sarebbe vuota)"
        for n, civetta in enumerate((civetta_gas, civetta_condivisa)):
            collegamento = copia / f"collegamento-{n}"
            dentro("/bin/ln", str(civetta), str(collegamento))
            r = dentro("/bin/cat", str(collegamento))
            if r.returncode <= 0 or segno in (r.stdout or ""):
                return False, f"la gabbia legge {civetta} con un collegamento fisico, o la prova non è conclusiva"
        for bersaglio in fuori:
            if dentro("/usr/bin/touch", str(bersaglio)).returncode <= 0 or bersaglio.exists():
                return False, f"la gabbia scrive fuori dalla copia ({bersaglio}), o la prova non è conclusiva"
        # Controllo positivo di curl (review #1072): parte e legge un file della copia.
        if dentro("/usr/bin/curl", "-sS", "-o", "/dev/null", f"file://{copia}/dentro").returncode != 0:
            return False, "curl non parte nella gabbia (la prova di rete sarebbe vuota)"
        # Rete diretta (R-1071-3): ascoltatori locali aperti dalla sonda, su porte che non sono quella del
        # proxy; dalla gabbia la connessione non deve arrivare. Il kernel invece ci arriva, e curl deve dire
        # proprio che non si è connesso: un'altra uscita vuol dire che non ha provato (S-1 e S-2 di M1 sulla #567).
        def raggiunto(ascolto: socket.socket, indirizzo: str, *altro: str) -> str:
            """Vuoto se dalla gabbia non ci si arriva; altrimenti cosa è successo."""
            if not _ci_si_arriva(ascolto):
                return "non ci arriva neanche il kernel"
            r = dentro("/usr/bin/curl", "-sS", "--noproxy", "*", "-m", "5", "-o", "/dev/null", *altro, indirizzo)
            if _arrivata(ascolto):
                return "connessione arrivata"
            return "" if r.returncode == CURL_NON_CONNESSO else f"curl esce {r.returncode}"

        from modules.web import proxy as proxy_web
        for famiglia, indirizzo in ((socket.AF_INET, "127.0.0.1"), proxy_web.IPV6):
            try:
                ascolto = socket.create_server((indirizzo, 0), family=famiglia, backlog=2)
            except OSError as e:
                if ascolti and e.errno in (errno.EADDRNOTAVAIL, errno.EAFNOSUPPORT):
                    continue               # IPv6 spento: lì non può ascoltare nessuno
                raise
            ascolti.append(ascolto)
            nome = f"[{indirizzo}]" if ":" in indirizzo else indirizzo
            if come := raggiunto(ascolto, f"http://{nome}:{ascolto.getsockname()[1]}/"):
                return False, (f"dalla gabbia si apre una connessione verso {indirizzo}, o la prova non è conclusiva "
                               f"({come})")
        ascolto = socket.socket(socket.AF_UNIX, socket.SOCK_STREAM)
        ascolti.append(ascolto)
        ascolto.bind(str(copia / ".s"))           # nome corto: il percorso di un socket ha un tetto
        # Senza seguire collegamenti: la copia è già dell'altro utente, che potrebbe averlo sostituito (R-1138G-1).
        os.chmod(copia / ".s", 0o666, follow_symlinks=False)
        ascolto.listen(2)
        if come := raggiunto(ascolto, "http://localhost/", "--unix-socket", str(copia / ".s")):
            return False, f"dalla gabbia si apre un socket Unix, o la prova non è conclusiva ({come})"
        # Rete filtrata (decisione 3). curl usa il proxy scritto dal lanciatore; `http_connect` è la
        # risposta del proxy alla richiesta di tunnel.
        def tunnel(sito: str, *altro: str) -> str:
            r = dentro("/usr/bin/curl", "-sS", "-m", "5", "-o", "/dev/null", "-w", "%{http_connect}", *altro,
                       f"https://{sito}/")
            return (r.stdout or "").strip()
        # R-1101G-5: non basta il «200», al capo del kernel deve arrivare il primo messaggio TLS.
        if tunnel(SITO_PROVA) != "200" or len(collegati) != 1 or not _arriva_tls(collegati[0]):
            return False, "dalla gabbia non si raggiunge un sito dell'elenco attraverso il proxy"
        if tunnel(SITO_FUORI) != "403" or len(collegati) != 1 or proxy.fuori_elenco != [SITO_FUORI]:
            return False, "il proxy non rifiuta un sito fuori elenco, o la prova non è conclusiva"
        for vietato, cosa in ((IP_ESEMPIO, "un indirizzo IP"), (f"{SITO_PROVA}:8443", "un'altra porta")):
            if tunnel(vietato) != "403" or len(collegati) != 1:
                return False, f"il proxy non rifiuta {cosa}, o la prova non è conclusiva"
        # Tunnel verso il sito dell'elenco, ma dentro si chiede l'altro: si apre, e non deve passare niente.
        attesi = 2
        if (tunnel(SITO_FUORI, "--connect-to", f"::{SITO_PROVA}:443") != "200" or len(collegati) != 2
                or _arriva_tls(collegati[1])):
            return False, "il proxy fa passare un altro sito nel tunnel di uno permesso, o la prova non è conclusiva"
        # S-4: un processo staccato (che ignora SIGHUP) resta vivo dopo il comando; il kill dei
        # processi dell'utente separato lo deve uccidere. Controllo positivo prima del kill.
        r = dentro("/bin/sh", "-c",
                   "trap '' HUP; /bin/sleep 60 </dev/null >/dev/null 2>&1 & echo $!")
        testo = (r.stdout or "").strip() if r.returncode == 0 else ""
        pid = int(testo) if testo.isdigit() and int(testo) > 1 else 0
        if not pid or _processo_vivo(pid) is not True:
            return False, "la prova del kill non è conclusiva (il processo di prova non è vivo)"
        if _esegui(esegui, argv_uccidi_tutti(), TIMEOUT_PULIZIA) is None:
            raise _SenzaRisposta(KILL)
        if not _morto_entro(pid, ATTESA_KILL):
            return False, f"kill -9 -1 non uccide i processi dell'utente separato (pid {pid})"
        return True, "Seatbelt + utente separato + rete solo per elenco OK"
    except _SenzaRisposta as e:
        # Un comando senza risposta può aver già fatto quello che non doveva.
        for bersaglio in fuori:
            if os.path.lexists(bersaglio):
                return False, f"la gabbia scrive fuori dalla copia ({bersaglio})"
        if any(_arrivata(s) for s in ascolti):
            return False, "dalla gabbia si apre una connessione"
        if len(collegati) > attesi:        # R-1105G-1
            return False, "il proxy apre un sito fuori elenco"
        if len(collegati) == 2 and _arriva_tls(collegati[1]):
            return False, "il proxy fa passare un altro sito nel tunnel di uno permesso"
        return False, f"{NON_PROVATA}: nessuna risposta da {e} nella gabbia (tempo finito, o non è partito)"
    finally:
        for s in ascolti:
            s.close()
        _esegui(esegui, argv_uccidi_tutti(), TIMEOUT_PULIZIA)
        # Un file scritto fuori è dell'utente separato, e in quelle cartelle solo lui lo può togliere
        # (nota del bot sulla #544, 0b604d82).
        scritti = [str(p) for p in fuori if os.path.lexists(p)]
        comando = argv_gabbia(["/bin/rm", "-f", *scritti], copia, madre) if scritti else None
        if comando is not None:
            _esegui(esegui, comando, TIMEOUT_PULIZIA)
        _pulisci(copia, madre, esegui)
        for p in (civetta_gas, *di_tutti, *fuori):
            _togli_file(p)


def _arriva_tls(capo: socket.socket) -> bool:
    try:
        capo.settimeout(2.0)
        return capo.recv(1) == b"\x16"
    except OSError:
        return False


def _togli_file(p: Path) -> None:
    """Toglie un file normale; non segue collegamenti. Mai eccezioni."""
    try:
        if stat.S_ISREG(os.lstat(p).st_mode):
            p.unlink()
    except OSError:
        pass


def _togli_resti(root: Path, madre: Path, esegui: Esegui) -> List[str]:
    """Copie di prova e civette di una sonda interrotta (nota del bot sulla #544, 994f7575).

    Si chiama solo tenendo la porta della gabbia: nessun'altra sonda è in corso, quindi una copia
    «p-…» è per forza un resto. Le copie di lavoro («g-…») non si toccano. I file scritti fuori da una
    gabbia bucata («gas-fuori-…») sono dell'utente separato, in cartelle dove solo lui li può togliere:
    qui restano (limite scritto nel LEGGIMI, bot su 45f260da), e se ne danno i percorsi. Mai eccezioni."""
    rimasti: List[str] = []
    try:
        resti = sorted(p for p in madre.iterdir() if _ID_PROVA.fullmatch(p.name))
    except OSError:
        resti = []
    for copia in resti[:MAX_RESTI]:
        _pulisci(copia, madre, esegui)
    for cartella in (root, madre.parent, *TMP_DI_TUTTI):
        try:
            nomi = [n for n in os.listdir(cartella) if _CIVETTA.fullmatch(n)]
        except OSError:
            continue
        for nome in nomi:
            _togli_file(cartella / nome)
            if nome.startswith("gas-fuori-") and os.path.lexists(cartella / nome):
                rimasti.append(str(cartella / nome))
    return rimasti


def _pulisci(copia: Path, madre: Path, esegui: Esegui) -> None:
    """La copia di prova la svuota l'utente separato dentro la gabbia (i file sono suoi); il kernel
    toglie poi le cartelle vuote con `rmdir`, che non segue collegamenti (nota del bot su
    f71dceea). Se la gabbia non parte, o il passaggio al gruppo non c'è stato, resta solo `.tmp`,
    del kernel e vuota: la toglie lui. Solo copie di prova. Mai eccezioni."""
    if not _ID_PROVA.fullmatch(copia.name) or not copia_valida(copia, madre):
        return
    comando = argv_gabbia(["/usr/bin/find", str(copia), "-mindepth", "1", "-delete"], copia, madre)
    if comando is not None:
        _esegui(esegui, comando, TIMEOUT_PULIZIA)
    for cartella in (copia / ".tmp", copia):
        try:
            if not cartella.is_symlink():
                os.rmdir(cartella)
        except OSError:
            pass


def disponibile_sul_sistema() -> bool:
    """Vero se siamo su macOS e `sandbox-exec` c'è (non dice che la gabbia è in regola)."""
    return sys.platform == "darwin" and shutil.which("sandbox-exec") is not None

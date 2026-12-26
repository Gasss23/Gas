"""Lista da approvare e invio automatico dei messaggi WhatsApp dal Mac (canale C).

Decisioni dell'operatore (`reports/crm/decisioni.md`): 29 (Gas manda da solo, l'operatore dà
un solo ok sulla lista), 30 (solo quelli che servono), 32 (Va bene / Non va bene / Modifica),
33 (nella lista solo nome e proposta; solo testi nati da un modello approvato), 37-39 (testi
approvati, il 3 è il principale), 40 (per la prova il canale C, gratis: Gas comanda l'app di
WhatsApp sul Mac e preme Invio; si ACCENDE solo dopo l'accettazione scritta del rischio di
blocco del numero).

Cosa garantisce questo modulo, e i test lo provano:
  * niente parte senza una lista APPROVATA (unica eccezione: `invio-prova` con l'invio acceso,
    solo verso il numero dell'operatore in `GAS_CRM_NUMERO_PROVA`), e solo le righe di quella lista; lo stato della
    lista si rilegge prima di ogni messaggio, così un «Non va bene» dato durante l'invio
    ferma i messaggi successivi (R-1087CRM-1);
  * niente parte con l'interruttore spento: `GAS_CRM_WHATSAPP_AUTO=1` nel `.env` del Mac, da
    mettere SOLO dopo l'accettazione scritta del rischio (decisione 40);
  * niente parte fuori orario (`GAS_CRM_INVIO_ORE`, default 9-20) né con lo stop di emergenza
    acceso (file `.gas_crm_invio_stop` accanto al database, comando `invio-stop`);
  * un testo cambiato dopo l'ok non parte (impronta SHA-256 salvata nella lista e
    ricontrollata dallo store nella stessa transazione che segna l'invio, R-1087CRM-3);
  * STOP, consenso, numero e tetto anti-blocco li ricontrolla lo store, nella transazione che
    segna l'invio, PRIMA di premere Invio (meglio un «inviata» senza messaggio, che si vede
    nella lista come errore, che un messaggio mandato due volte);
  * un invio alla volta: un lucchetto (`flock` su `.gas_crm_invio.lock` accanto al database)
    ferma un secondo `lista-invia` o `invio-prova` lanciato mentre ne gira un altro, che
    altrimenti si alternerebbe senza pause e potrebbe premere Invio sulla chat dell'altro
    (verifica del bot sulla #554, V-1);
  * Invio NON si preme se qualcuno ha usato tastiera o mouse da quando la chat è aperta
    (i suoi tasti finirebbero nel messaggio, R-1090CRM-1) né con lo schermo bloccato
    (R-1091CRM-2; `lista-invia` tiene sveglio lo schermo con `caffeinate`): durante l'invio
    il Mac non si usa;
  * l'ok sulla lista scade dopo 72 ore, e un testo scritto in un mese passato non parte
    (direbbe «questo mese» al mese sbagliato, V-3 della verifica esterna #554);
  * pausa variabile tra un messaggio e l'altro (scaglioni, decisione 4);
  * al primo errore del canale ci si ferma: niente raffiche alla cieca.

Limite dichiarato del canale C (R-1087CRM-5): dopo Invio non si legge la chat, quindi
«inviata» vuol dire soltanto «Invio premuto con WhatsApp in primo piano», non «consegnato» e
nemmeno «chat giusta». Un numero che non è su WhatsApp apre un avviso al posto della chat:
ci si aspetta che Invio chiuda l'avviso senza mandare niente, con la riga che risulta lo
stesso «inviata» (da verificare alla prima prova con l'invio acceso). Come si
comporta davvero l'app si vede con `invio-prova` a invio spento (apre e basta), sul numero
dell'operatore e su un numero finto `+39000…`.
"""
from __future__ import annotations

import contextlib
import hashlib
import logging
import os
import random
import re
import subprocess
import sys
import time
from dataclasses import dataclass, field
from datetime import datetime, timedelta
from pathlib import Path
from typing import Any, Callable, Dict, Iterator, List, Optional, Tuple
from urllib.parse import quote

try:  # sul Mac e su Linux c'è; altrove l'invio non parte (il canale C è solo per il Mac)
    import fcntl
except ImportError:  # pragma: no cover
    fcntl = None  # type: ignore[assignment]

from modules.crm import motore
from modules.crm.messaggi import MODELLI_APPROVATI
from modules.crm.store import LISTA_MAX, CRMStore, ErroreCRM

log = logging.getLogger(__name__)

APP_WHATSAPP = Path("/Applications/WhatsApp.app")
FILE_STOP = ".gas_crm_invio_stop"
FILE_LUCCHETTO = ".gas_crm_invio.lock"
CANALE_MAC = "whatsapp_mac"
TESTO_PROVA = ("Prova di Gas: questo è un messaggio automatico di prova del CRM. "
               "Puoi ignorarlo.")
LISTA_VALIDITA_ORE = 72   # l'ok sulla lista scade: dopo 3 giorni si rifà la lista

# Premi Invio SOLO se: (1) nessuno ha toccato tastiera o mouse da quando la chat è stata aperta
# (i tasti dell'operatore finirebbero nel messaggio al cliente, R-1090CRM-1, R-1091CRM-1,
# R-1092CRM-2). L'inattività (`HIDIdleTime`, in millesimi) la legge prima Python, subito prima di
# lanciare lo script, e deve coprire il tempo passato dall'apertura; quella lettura è
# l'argomento 1 (intero): le due letture dentro lo script non devono scendere sotto (errore 7003),
# altrimenti c'è stato un tasto o un movimento in mezzo; (2) in primo piano c'è davvero
# WhatsApp (7001); (3) lo schermo non è bloccato (7004, R-1091CRM-2). Se `ioreg` non risponde lo
# script va in errore e Invio non si preme. Lo script è costante; l'argomento è un intero.
_SCRIPT_INVIO = """on fermo_ms()
    return (do shell script "/usr/sbin/ioreg -c IOHIDSystem | /usr/bin/awk '/HIDIdleTime/ {v=int($NF/1000000); if (v>500000000) v=500000000; print v; exit}'") as integer
end fermo_ms

on run argv
    set minimo to (item 1 of argv) as integer
    try
        set fermo1 to my fermo_ms()
        if fermo1 < minimo then error "tastiera o mouse usati durante l'invio" number 7003
        tell application "WhatsApp" to activate
        delay 1
        tell application "System Events"
            set primo to name of first application process whose frontmost is true
        end tell
        if primo is not "WhatsApp" then error "WhatsApp non in primo piano: " & primo number 7001
        set radice to (do shell script "/usr/sbin/ioreg -n Root -d1")
        if radice contains ("CGSSessionScreenIsLocked" & quote & "=Yes") then error "schermo bloccato" number 7004
        if my fermo_ms() < fermo1 then error "tastiera o mouse usati durante l'invio" number 7003
    on error messaggio number numero
        if numero is in {7001, 7003, 7004} then error messaggio number numero
        error "errore prima del tasto Invio: " & messaggio number 7098
    end try
    try
        tell application "System Events" to key code 36
    on error messaggio
        error "errore sul tasto Invio: " & messaggio number 7099
    end try
end run"""

_FERMO_MAX_MS = 500_000_000   # come nello script: sotto il massimo degli interi di AppleScript
MARGINE_FERMO_MS = 200        # finestra iniziale non coperta: cade prima che la chat sia aperta
# Invio di sicuro non premuto: la bozza resta nella chat (e nel giro la proposta torna da
# approvare, lo aggiunge `_invia_lista`). MAI dire «mandalo a mano»: partirebbe una seconda
# volta con la lista dopo (R-1094CRM-1).
BOZZA_DA_CANCELLARE = ("(il testo resta scritto nella chat di WhatsApp: cancellalo e non "
                       "mandarlo a mano)")
# Errore mentre si apriva la chat: forse si è aperta col testo (V-3 della terza verifica #554).
BOZZA_FORSE = ("(se la chat di WhatsApp si è aperta col testo, cancellalo e non mandarlo "
               "a mano)")

# Prova del permesso Accessibilità SENZA premere niente (V-4 della verifica esterna #554):
# leggere i menu del Finder richiede lo stesso permesso che serve per premere Invio.
_SCRIPT_PERMESSO = """tell application "System Events"
    return count of (menu bars of process "Finder")
end tell"""


class ErroreInvio(Exception):
    """Il canale non ha potuto mandare il messaggio: il messaggio è per l'operatore.
    `non_partito=True` vuol dire che Invio di sicuro NON è stato premuto (la proposta torna
    da approvare); False che non si sa (per esempio osascript fermo: si controlla a mano)."""

    def __init__(self, messaggio: str, non_partito: bool = False) -> None:
        super().__init__(messaggio)
        self.non_partito = non_partito


def impronta(testo: str) -> str:
    return hashlib.sha256((testo or "").encode("utf-8")).hexdigest()


def interruttore_acceso() -> bool:
    """Canale C acceso? Solo con `GAS_CRM_WHATSAPP_AUTO=1` (decisione 40)."""
    return os.environ.get("GAS_CRM_WHATSAPP_AUTO", "").strip() == "1"


def ore_invio() -> Tuple[int, int]:
    """Fascia oraria degli invii, `GAS_CRM_INVIO_ORE` «9-20» (dalle 9:00 alle 19:59). Valore
    sbagliato → default con un avviso nel log, mai un crash (§9)."""
    grezzo = os.environ.get("GAS_CRM_INVIO_ORE", "").strip()
    if grezzo:
        m = re.fullmatch(r"([0-9]{1,2})-([0-9]{1,2})", grezzo)
        if m and 0 <= int(m.group(1)) < int(m.group(2)) <= 24:
            return int(m.group(1)), int(m.group(2))
        log.warning("CRM: GAS_CRM_INVIO_ORE=%r non valido: uso 9-20", grezzo)
    return 9, 20


def pause_invio() -> Tuple[int, int]:
    """Pausa tra due messaggi, in secondi: `GAS_CRM_INVIO_PAUSA` «45-120» (minimo 20)."""
    grezzo = os.environ.get("GAS_CRM_INVIO_PAUSA", "").strip()
    if grezzo:
        m = re.fullmatch(r"([0-9]{1,4})-([0-9]{1,4})", grezzo)
        if m and 20 <= int(m.group(1)) <= int(m.group(2)) <= 3600:
            return int(m.group(1)), int(m.group(2))
        log.warning("CRM: GAS_CRM_INVIO_PAUSA=%r non valido: uso 45-120", grezzo)
    return 45, 120


def file_stop(store: CRMStore) -> Path:
    return store.db_path.parent / FILE_STOP


def stop_acceso(store: CRMStore) -> bool:
    return file_stop(store).exists()


def accendi_stop(store: CRMStore) -> Path:
    """Tasto di emergenza: l'invio in corso si ferma prima del messaggio successivo."""
    f = file_stop(store)
    try:
        f.write_text("stop dell'invio automatico del CRM\n", encoding="utf-8")
    except OSError as e:
        raise ErroreCRM(f"stop non acceso, file non scrivibile ({e.strerror or e})") from None
    return f


def spegni_stop(store: CRMStore) -> bool:
    f = file_stop(store)
    try:
        if f.exists():
            f.unlink()
            return True
    except OSError as e:
        raise ErroreCRM(f"stop non tolto, file non cancellabile ({e.strerror or e})") from None
    return False


@contextlib.contextmanager
def lucchetto_invio(store: CRMStore) -> Iterator[None]:
    """Un solo invio alla volta su questo database. Non aspetta: se un altro processo ha il
    lucchetto solleva ErroreCRM. Il sistema lo toglie da sé anche se il processo muore."""
    if fcntl is None:
        raise ErroreCRM("invio automatico non disponibile su questo sistema")
    percorso = store.db_path.parent / FILE_LUCCHETTO
    try:
        fd = os.open(str(percorso), os.O_RDWR | os.O_CREAT, 0o600)
    except OSError as e:
        raise ErroreCRM(f"lucchetto dell'invio non apribile ({e.strerror or e})") from None
    try:
        try:
            fcntl.flock(fd, fcntl.LOCK_EX | fcntl.LOCK_NB)
        except OSError:
            raise ErroreCRM("c'è già un invio in corso (un altro lista-invia o invio-prova): "
                            "aspetta che finisca o fermalo con invio-stop") from None
        try:
            yield
        finally:
            fcntl.flock(fd, fcntl.LOCK_UN)
    finally:
        os.close(fd)


def tieni_sveglio(piattaforma: Optional[str] = None,
                  avvia: Callable[..., Any] = subprocess.Popen) -> bool:
    """Durante un invio lungo (--attendi) lo schermo del Mac non deve spegnersi né bloccarsi
    (R-1091CRM-2): `caffeinate -d -i -w <pid>` finché questo processo è vivo. Solo sul Mac;
    se non parte si va avanti lo stesso (il controllo dello schermo bloccato resta)."""
    if (piattaforma or sys.platform) != "darwin":
        return False
    try:
        avvia(["/usr/bin/caffeinate", "-d", "-i", "-w", str(os.getpid())],
              stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        return True
    except (OSError, subprocess.SubprocessError) as e:
        log.warning("CRM: caffeinate non partito: %s", e)
        return False


def numero_valido(telefono: Any) -> bool:
    return isinstance(telefono, str) and re.fullmatch(r"\+[0-9]{8,15}", telefono) is not None


# ---------------------------------------------------------------------- canale C


class CanaleWhatsAppMac:
    """Apre la chat in WhatsApp per Mac col testo già scritto (`whatsapp://send`) e, se
    richiesto, preme Invio con AppleScript. Serve il permesso «Accessibilità» per l'app che
    lancia il comando (Impostazioni di Sistema → Privacy e sicurezza → Accessibilità)."""

    nome = CANALE_MAC

    def __init__(self, esegui: Optional[Callable[..., Any]] = None,
                 dormi: Callable[[float], None] = time.sleep,
                 app: Path = APP_WHATSAPP, attesa_apertura: float = 6.0,
                 piattaforma: Optional[str] = None,
                 cronometro: Callable[[], float] = time.monotonic) -> None:
        self._esegui = esegui or (lambda cmd: subprocess.run(
            cmd, capture_output=True, text=True, timeout=60, check=False))
        self._dormi = dormi
        self.app = app
        self.attesa_apertura = attesa_apertura
        self._piattaforma = piattaforma or sys.platform
        self._cronometro = cronometro

    def controlla(self) -> None:
        if self._piattaforma != "darwin":
            raise ErroreInvio("l'invio con WhatsApp funziona solo sul Mac")
        if not self.app.exists():
            raise ErroreInvio(f"WhatsApp non è installato in {self.app}")

    def _lancia(self, cmd: List[str], cosa: str) -> Any:
        """Lancia un comando; un comando che non parte o non finisce (per esempio osascript
        fermo sulla richiesta di permesso di macOS) diventa ErroreInvio, mai un traceback."""
        try:
            return self._esegui(cmd)
        except subprocess.TimeoutExpired:
            raise ErroreInvio(f"{cosa}: nessuna risposta entro 60 secondi (macOS chiede un "
                              "permesso? Guarda lo schermo del Mac)") from None
        except (OSError, subprocess.SubprocessError) as e:
            raise ErroreInvio(f"{cosa}: comando non partito ({type(e).__name__})") from None
        except ValueError as e:   # uscita non leggibile (UnicodeDecodeError): V-2, verifica #554
            raise ErroreInvio(f"{cosa}: risposta non leggibile ({type(e).__name__})") from None

    def apri(self, telefono: str, testo: str) -> None:
        """Apre la chat col messaggio scritto, SENZA premere Invio."""
        if not numero_valido(telefono):
            raise ErroreInvio("numero non valido (serve il formato +39…)")
        self.controlla()
        url = f"whatsapp://send?phone={telefono[1:]}&text={quote(testo, safe='')}"
        r = self._lancia(["open", "-a", str(self.app), url], "apertura di WhatsApp")
        if getattr(r, "returncode", 1) != 0:
            raise ErroreInvio("WhatsApp non si è aperto sulla chat")
        self._dormi(self.attesa_apertura)

    @staticmethod
    def _permesso_mancante(err: str) -> bool:
        e = err.lower()
        return any(x in e for x in ("1002", "1719", "1743", "25211", "assistive", "not allowed",
                                    "not authorized", "non autorizzat"))

    def controlla_permesso(self) -> None:
        """Il permesso «Accessibilità» c'è? Lo prova senza premere niente."""
        self.controlla()
        r = self._lancia(["osascript", "-e", _SCRIPT_PERMESSO], "controllo del permesso")
        if getattr(r, "returncode", 1) == 0:
            return
        err = str(getattr(r, "stderr", "") or "")
        if self._permesso_mancante(err):
            raise ErroreInvio("manca il permesso «Accessibilità» (Impostazioni di Sistema → Privacy "
                              "e sicurezza → Accessibilità, per l'app che lancia il comando, per "
                              "esempio Terminale)")
        raise ErroreInvio("controllo del permesso «Accessibilità» non riuscito")

    def fermo_ms(self) -> int:
        """Da quanti millesimi tastiera e mouse sono fermi (`HIDIdleTime`). Se non si riesce a
        leggerlo, ErroreInvio: meglio non premere Invio."""
        r = self._lancia(["/usr/sbin/ioreg", "-c", "IOHIDSystem"], "controllo della tastiera")
        m = re.search(r'"HIDIdleTime"\s*=\s*(\d+)', str(getattr(r, "stdout", "") or ""))
        if getattr(r, "returncode", 1) != 0 or m is None:
            raise ErroreInvio("inattività di tastiera e mouse non leggibile: Invio NON premuto "
                              + BOZZA_DA_CANCELLARE)
        return min(int(m.group(1)) // 1_000_000, _FERMO_MAX_MS)

    def premi_invio(self, minimo_fermo_ms: int) -> None:
        """Preme Invio se WhatsApp è davanti, lo schermo non è bloccato e l'inattività di
        tastiera e mouse non scende sotto `minimo_fermo_ms` (la lettura fatta da `invia`).
        Un timeout o una risposta illeggibile di osascript restano incerti (Invio forse
        premuto): `non_partito` resta False."""
        minimo = max(int(minimo_fermo_ms), 0)
        r = self._lancia(["osascript", "-e", _SCRIPT_INVIO, str(minimo)], "pressione di Invio")
        rc = getattr(r, "returncode", 1)
        if rc == 0:
            return
        # Sicuri (Invio di sicuro non premuto) SOLO gli errori che lo script dà prima del
        # tasto: 7001, 7003, 7004, permesso mancante e 7098 (qualunque altro errore del primo
        # blocco dello script). Un errore sul tasto stesso
        # (7099: per esempio la risposta di System Events persa dopo che il tasto è partito),
        # un errore sconosciuto o osascript ucciso da un segnale (rc < 0) restano incerti:
        # la proposta resta «inviata», mai un doppio invio (V-1 del bot su fbb1a862,
        # R-1094CRM-3).
        err = str(getattr(r, "stderr", "") or "")
        sicuro = isinstance(rc, int) and rc > 0
        if "7099" in err or "errore sul tasto Invio" in err:
            # Errore sul tasto: SEMPRE incerto, anche se sembra un permesso negato. Cercare
            # parole o numeri nello stderr non è affidabile (osascript mette in testa gli
            # offset dei caratteri, che possono valere 1002: R-1096CRM-1); il permesso si
            # controlla comunque prima di segnare l'invio (`controlla_permesso`).
            raise ErroreInvio("errore proprio sul tasto Invio: non si sa se è stato premuto")
        if "7003" in err or "tastiera o mouse" in err:
            motivo = "qualcuno ha usato tastiera o mouse durante l'invio: Invio NON premuto"
        elif "7004" in err or "schermo bloccato" in err:
            motivo = "schermo del Mac bloccato: Invio NON premuto"
        elif "7001" in err or "primo piano" in err:
            motivo = "WhatsApp non era in primo piano: Invio NON premuto"
        elif self._permesso_mancante(err):
            motivo = ("manca il permesso «Accessibilità» (Impostazioni di Sistema → Privacy e "
                      "sicurezza → Accessibilità): Invio NON premuto")
        elif "7098" in err or "errore prima del tasto Invio" in err:
            # qualunque altro errore dentro il primo `try` dello script: il tasto viene dopo,
            # quindi non premuto (V-1 della quarta verifica esterna #554)
            motivo = "errore di AppleScript prima del tasto Invio: Invio NON premuto"
        elif sicuro:
            raise ErroreInvio("AppleScript ha dato un errore sconosciuto: non si sa se Invio è "
                              "stato premuto")
        else:
            raise ErroreInvio("osascript interrotto (ucciso da un segnale): non si sa se Invio è "
                              "stato premuto")
        if not sicuro:   # rc < 0 anche con un codice riconosciuto: non si sa (R-1095CRM-2)
            raise ErroreInvio(f"osascript interrotto dopo «{motivo}»: non si sa se Invio è "
                              "stato premuto")
        raise ErroreInvio(f"{motivo} {BOZZA_DA_CANCELLARE}", non_partito=True)

    def schermo_bloccato(self) -> bool:
        """Schermo del Mac bloccato? Letto prima di segnare l'invio (R-1091CRM-2). Se non si
        riesce a leggerlo, ErroreInvio: meglio fermarsi che segnare un messaggio a vuoto."""
        self.controlla()
        r = self._lancia(["/usr/sbin/ioreg", "-n", "Root", "-d1"], "controllo dello schermo")
        if getattr(r, "returncode", 1) != 0:
            raise ErroreInvio("stato dello schermo del Mac non leggibile")
        return re.search(r"CGSSessionScreenIsLocked.=Yes", str(getattr(r, "stdout", "") or "")) is not None

    def invia(self, telefono: str, testo: str) -> None:
        # Prima di aprire niente: numero e Mac. Errori sicuri, nessuna bozza.
        if not numero_valido(telefono):
            raise ErroreInvio("numero non valido (serve il formato +39…)", non_partito=True)
        try:
            self.controlla()
        except ErroreInvio as e:
            e.non_partito = True
            raise
        try:
            partenza = self._cronometro()
            self.apri(telefono, testo)
        except ErroreInvio as e:
            raise ErroreInvio(f"{e} {BOZZA_FORSE}", non_partito=True) from None
        try:
            # Prima lettura qui, col cronometro preso subito prima di ioreg: copre il tempo
            # dall'apertura salvo i primi MARGINE_FERMO_MS millesimi più l'avvio di ioreg, una
            # finestra che cade prima che `open` abbia aperto la chat (R-1092CRM-2, R-1093CRM-1).
            # Da qui a Invio la coprono le letture dello script, che non devono scendere sotto.
            passati_ms = int((self._cronometro() - partenza) * 1000)
            fermo = self.fermo_ms()
            if fermo < min(passati_ms - MARGINE_FERMO_MS, _FERMO_MAX_MS):
                raise ErroreInvio("qualcuno ha usato tastiera o mouse durante l'invio: Invio NON "
                                  "premuto")
        except ErroreInvio as e:
            # chat già aperta col testo e script di Invio mai partito: errore sicuro, e la
            # bozza va segnalata in ogni caso (anche ioreg che non parte o non risponde, V-3)
            msg = str(e)
            if "non mandarlo a mano" not in msg:
                msg = f"{msg} {BOZZA_DA_CANCELLARE}"
            raise ErroreInvio(msg, non_partito=True) from None
        self.premi_invio(fermo)


# ---------------------------------------------------------------------- lista


def _descrizione(store: CRMStore, p: Dict[str, Any]) -> str:
    """«Mario Rossi — nuovo servizio: Copy Gestito»: solo nome e proposta (decisione 33)."""
    c = store.cliente(int(p["cliente_id"])) or {}
    nome = str(c.get("nome") or f"cliente #{p['cliente_id']}")
    servizio = None
    if p.get("servizio_id"):
        s = next((x for x in store.servizi() if int(x["id"]) == int(p["servizio_id"])), None)
        servizio = str(s["nome"]) if s else None
    tipo = {"cross_sell": "nuovo servizio", "aumento_capitale": "aumento di capitale",
            "referral": "presentazione di un amico"}.get(str(p["tipo"]), str(p["tipo"]))
    return f"{nome} — {tipo}" + (f": {servizio}" if servizio else "")


def testo_scaduto(store: CRMStore, p: Dict[str, Any]) -> bool:
    """Testo scritto in un mese che non è quello di oggi: dice «questo mese» o cita un
    risultato che non è più il più recente (V-3 della verifica esterna #554)."""
    return str(p.get("creata_il") or "")[:7] != store.oggi().isoformat()[:7]


def candidate(store: CRMStore) -> Tuple[List[Dict[str, Any]], Dict[int, str]]:
    """Proposte da approvare che possono andare in lista, e le escluse col motivo."""
    dentro: List[Dict[str, Any]] = []
    fuori: Dict[int, str] = {}
    gia_in_lista = store.proposte_in_liste_approvate()
    for p in store.proposte():
        if p["stato"] != "da_approvare":
            continue
        pid = int(p["id"])
        if p.get("modello") not in MODELLI_APPROVATI:
            fuori[pid] = "testo non nato da un modello approvato: si approva nella scheda"
            continue
        if testo_scaduto(store, p):
            fuori[pid] = "testo di un mese passato: la prossima scansione lo rifà se il cliente ha ancora i requisiti"
            continue
        if pid in gia_in_lista:   # R-1091CRM-4: una proposta in una sola lista approvata
            fuori[pid] = "già in una lista approvata non ancora finita"
            continue
        c = store.cliente(int(p["cliente_id"])) or {}
        motivo = motore.motivo_non_contattabile(c) if c else "cliente inesistente"
        if motivo:
            fuori[pid] = motivo
            continue
        dentro.append(p)
    return dentro, fuori


def lista_scaduta(l: Dict[str, Any], ora: datetime) -> bool:
    """L'ok su una lista approvata vale LISTA_VALIDITA_ORE; una data illeggibile vale scaduta."""
    try:
        return ora - datetime.fromisoformat(str(l["approvata_il"])) > timedelta(hours=LISTA_VALIDITA_ORE)
    except (TypeError, ValueError):
        return True


def annulla_liste_scadute(store: CRMStore, ora: datetime) -> List[int]:
    """Annulla le liste approvate il cui ok è scaduto, così le loro proposte tornano libere per
    una lista nuova (R-1092CRM-1). Ritorna i numeri delle liste annullate."""
    fatte: List[int] = []
    for lid in sorted({int(r["lista_id"]) for r in store.liste_approvate()}):
        l = store.lista(lid)
        if l is not None and l["stato"] == "approvata" and lista_scaduta(l, ora):
            try:
                store.annulla_lista(lid, autore="sistema",
                                    motivo=f"ok di più di {LISTA_VALIDITA_ORE} ore fa")
                fatte.append(lid)
            except ErroreCRM as e:
                log.warning("CRM: lista %s scaduta non annullata: %s", lid, e)
    return fatte


def _motivi(fuori: Dict[int, str]) -> str:
    conta: Dict[str, int] = {}
    for m in fuori.values():
        conta[m] = conta.get(m, 0) + 1
    return "; ".join(f"{n} {m}" for m, n in sorted(conta.items(), key=lambda x: -x[1]))


def prepara_lista(store: CRMStore) -> Dict[str, Any]:
    """Crea la lista da approvare con le proposte pronte (al più LISTA_MAX). Ritorna {"id",
    "righe", "escluse", "rimaste" (pronte oltre LISTA_MAX), "annullate" (liste scadute)}.
    Solleva ErroreCRM se non c'è niente da mettere in lista."""
    annullate = annulla_liste_scadute(store, store.adesso())
    dentro, fuori = candidate(store)
    if not dentro:
        raise ErroreCRM("nessun messaggio pronto per la lista"
                        + (f" ({len(fuori)} proposte escluse: {_motivi(fuori)})" if fuori else ""))
    rimaste = max(len(dentro) - LISTA_MAX, 0)   # V-4: oltre 200 si fa una lista e il resto dopo
    dentro = dentro[:LISTA_MAX]
    lid = store.crea_lista([(int(p["id"]), impronta(str(p["messaggio"]))) for p in dentro])
    return {"id": lid, "righe": [_descrizione(store, p) for p in dentro], "escluse": fuori,
            "rimaste": rimaste, "annullate": annullate}


def testo_lista(store: CRMStore, lista_id: int) -> str:
    """Testo della lista per l'operatore (Telegram o chat): numero della lista, nomi e
    proposte. Niente telefoni, niente cifre, niente testo dei messaggi (decisione 33)."""
    l = store.lista(int(lista_id))
    if l is None:
        return "Lista inesistente."
    righe = store.righe_lista(int(lista_id))
    stato = {"da_approvare": "da approvare", "approvata": "approvata", "chiusa": "chiusa",
             "annullata": "annullata"}[str(l["stato"])]
    out = [f"Lista #{l['id']} ({stato}): {len(righe)} messaggi"]
    for i, r in enumerate(righe, 1):
        p = store.proposta(int(r["proposta_id"])) or {}
        desc = _descrizione(store, p) if p else f"proposta #{r['proposta_id']}"
        esito = f" — {r['esito']}" + (f" ({r['nota']})" if r.get("nota") else "") if r.get("esito") else ""
        out.append(f"{i}. {desc} [proposta #{r['proposta_id']}]{esito}")
    return "\n".join(out)


# ---------------------------------------------------------------------- invio


@dataclass
class EsitoInvio:
    inviate: List[int] = field(default_factory=list)
    saltate: Dict[int, str] = field(default_factory=dict)
    errore: Optional[str] = None       # perché ci si è fermati prima della fine
    finita: bool = False               # tutte le righe hanno un esito: lista chiusa
    attesa: bool = False               # fermo che passa col tempo (orario, tetto anti-blocco)

    def riassunto(self) -> str:
        parti = [f"{len(self.inviate)} inviati"]
        if self.saltate:
            parti.append(f"{len(self.saltate)} saltati")
        testo = ", ".join(parti)
        if self.errore:
            testo += f". FERMO: {self.errore}"
        elif self.finita:
            testo += ". Lista finita."
        return testo


def invia_lista(store: CRMStore, lista_id: int, canale: Any,
                regole: Optional[motore.Regole] = None,
                adesso: Callable[[], datetime] = lambda: datetime.now().astimezone(),
                dormi: Callable[[float], None] = time.sleep,
                casuale: Callable[[int, int], int] = random.randint,
                max_messaggi: Optional[int] = None) -> EsitoInvio:
    """Manda i messaggi di una lista APPROVATA, uno alla volta, con le pause. Rilanciata,
    riprende dalle righe senza esito. Non solleva per i singoli messaggi: ritorna l'esito.
    Un solo invio alla volta (`lucchetto_invio`)."""
    with lucchetto_invio(store):
        return _invia_lista(store, lista_id, canale, regole=regole, adesso=adesso, dormi=dormi,
                            casuale=casuale, max_messaggi=max_messaggi)


def _invia_lista(store: CRMStore, lista_id: int, canale: Any,
                 regole: Optional[motore.Regole],
                 adesso: Callable[[], datetime],
                 dormi: Callable[[float], None],
                 casuale: Callable[[int, int], int],
                 max_messaggi: Optional[int]) -> EsitoInvio:
    """Corpo di `invia_lista`, da chiamare col lucchetto già preso."""
    esito = EsitoInvio()
    reg = regole or motore.Regole.da_env()
    l = store.lista(int(lista_id))
    if l is None:
        raise ErroreCRM("lista inesistente")
    if l["stato"] != "approvata":
        raise ErroreCRM(f"la lista #{lista_id} è «{l['stato']}»: si manda solo una lista approvata")
    if lista_scaduta(l, adesso()):
        try:
            store.annulla_lista(int(lista_id), autore="sistema",   # R-1092CRM-1: niente vicoli ciechi
                                motivo=f"ok di più di {LISTA_VALIDITA_ORE} ore fa")
        except ErroreCRM as e:
            log.warning("CRM: lista %s scaduta non annullata: %s", lista_id, e)
        raise ErroreCRM(f"l'ok sulla lista #{lista_id} è di più di {LISTA_VALIDITA_ORE} ore fa: "
                        "l'ho annullata, rifai la lista (lista-prepara) e riapprovala")
    if not interruttore_acceso():
        raise ErroreCRM("invio automatico spento: GAS_CRM_WHATSAPP_AUTO=1 va messo solo dopo "
                        "l'accettazione scritta del rischio di blocco del numero (decisione 40)")
    try:
        canale.controlla()
        canale.controlla_permesso()   # prima di segnare qualsiasi proposta (V-4, #554)
    except ErroreInvio as e:
        raise ErroreCRM(str(e)) from None
    da_fare = [r for r in store.righe_lista(int(lista_id)) if r.get("esito") is None]
    ore = ore_invio()
    pmin, pmax = pause_invio()
    mandati = 0
    for i, r in enumerate(da_fare):
        pid = int(r["proposta_id"])
        adesso_lista = store.lista(int(lista_id))
        if adesso_lista is None or adesso_lista["stato"] != "approvata":
            stato = adesso_lista["stato"] if adesso_lista else "sparita"
            esito.errore = f"la lista è diventata «{stato}» durante l'invio: fermo"
            return esito
        if stop_acceso(store):
            esito.errore = "stop di emergenza acceso (comando invio-riprendi per toglierlo)"
            return esito
        ora = adesso()
        if not ore[0] <= ora.hour < ore[1]:
            esito.errore = f"fuori dall'orario degli invii ({ore[0]}-{ore[1]})"
            esito.attesa = True
            return esito
        if max_messaggi is not None and mandati >= max_messaggi:
            esito.errore = f"fatti i {max_messaggi} messaggi chiesti per questo giro"
            return esito
        p = store.proposta(pid)
        if p is not None and p["stato"] == "inviata" and p.get("canale") == canale.nome:
            # un giro interrotto (Ctrl-C, Mac spento) dopo aver segnato l'invio: non si sa se il
            # messaggio è partito (V-5 della verifica esterna #554)
            nota = "esito sconosciuto: l'invio si era interrotto, controlla in WhatsApp"
            store.segna_riga_lista(int(lista_id), pid, "errore", nota)
            esito.saltate[pid] = nota
            continue
        motivo = None
        if p is None or p["stato"] != "da_approvare":
            motivo = "la proposta non è più da approvare"
        elif impronta(str(p["messaggio"])) != r["impronta"]:
            motivo = "il testo è cambiato dopo l'ok: si riapprova nella scheda"
        elif p.get("modello") not in MODELLI_APPROVATI:
            motivo = "testo non più da modello approvato"
        elif testo_scaduto(store, p):
            motivo = "testo di un mese passato: la prossima scansione lo rifà se il cliente ha ancora i requisiti"
        else:
            cli = store.cliente(int(p["cliente_id"])) or {}
            if not numero_valido(cli.get("telefono")):
                motivo = "numero di telefono mancante o non valido"
        if motivo:
            store.segna_riga_lista(int(lista_id), pid, "saltata", motivo)
            esito.saltate[pid] = motivo
            continue
        try:
            bloccato = canale.schermo_bloccato()
        except ErroreInvio as e:
            esito.errore = str(e)
            return esito
        if bloccato:   # passa quando l'operatore lo sblocca: con --attendi si riprova
            esito.errore = "schermo del Mac bloccato"
            esito.attesa = True
            return esito
        try:
            # STOP, consenso, numero, tetto anti-blocco: dentro la transazione dello store
            nuova = store.transiziona_proposta(pid, "inviata", autore="sistema", canale=canale.nome,
                                               tetto_invii=(reg.invii_per_lotto, reg.lotto_minuti),
                                               impronta_attesa=str(r["impronta"]))
        except ErroreCRM as e:
            if "pausa anti-blocco" in str(e):
                esito.errore = str(e)
                esito.attesa = True
                return esito
            store.segna_riga_lista(int(lista_id), pid, "saltata", str(e))
            esito.saltate[pid] = str(e)
            continue
        cliente = store.cliente(int(nuova["cliente_id"])) or {}
        try:
            canale.invia(str(cliente.get("telefono") or ""), str(nuova["messaggio"]))
        except ErroreInvio as e:
            sicuro = bool(getattr(e, "non_partito", False))
            nota = str(e)
            if not sicuro:
                nota += "; non si sa se è partito: controlla in WhatsApp (la proposta resta «inviata»)"
            elif "torna da approvare" not in nota:
                nota += "; la proposta torna da approvare"
            # Riga e ripristino nella stessa transazione (R-1095CRM-1, R-1094CRM-4): o la riga
            # dice «torna da approvare» e la proposta ci torna, o nessuna delle due cose.
            ripristinata = False
            if sicuro:
                try:
                    store.ripristina_non_inviata(pid, canale.nome, nota, riga_lista=int(lista_id))
                    ripristinata = True
                except ErroreCRM as e2:
                    log.warning("CRM: proposta %s non ripristinata: %s", pid, e2)
                    nota = _nota_non_ripristinata(store, pid, e, e2)
            if not ripristinata:
                try:
                    store.segna_riga_lista(int(lista_id), pid, "errore", nota)
                except ErroreCRM as e2:
                    log.warning("CRM: riga della proposta %s non segnata: %s", pid, e2)
                    esito.errore = f"proposta #{pid}: {nota}; riga della lista non segnata ({e2})"
                    return esito
            log.warning("CRM: invio della proposta %s non riuscito: %s", pid, nota)
            esito.errore = f"proposta #{pid}: {nota}"
            # Tutte le righe hanno un esito (per esempio l'errore era sull'ultima): la lista si
            # chiude, così la proposta tornata da approvare entra subito in una lista nuova
            # (V-2 della terza verifica esterna #554).
            righe_ora = store.righe_lista(int(lista_id))
            if righe_ora and all(x.get("esito") for x in righe_ora):
                try:
                    store.chiudi_lista(int(lista_id))
                    esito.finita = True   # il riassunto dice che la lista è chiusa (V-2 del bot)
                    esito.errore += f" — lista #{lista_id} chiusa"
                except ErroreCRM as e3:
                    log.warning("CRM: lista %s non chiusa: %s", lista_id, e3)
                    esito.errore += f" — lista #{lista_id} non chiusa: {e3}"
            else:
                esito.errore += (f" — la lista #{lista_id} resta aperta: rilancia lista-invia "
                                 f"{lista_id} per gli altri, oppure lista-annulla {lista_id}")
            return esito
        esito.inviate.append(pid)
        try:
            store.segna_riga_lista(int(lista_id), pid, "inviata")
        except ErroreCRM as e:   # il messaggio è partito: lo si dice e ci si ferma, senza crash
            log.warning("CRM: proposta %s mandata ma riga non segnata: %s", pid, e)
            esito.errore = f"proposta #{pid} mandata, ma la riga della lista non è segnata: {e}"
            return esito
        mandati += 1
        if i < len(da_fare) - 1:
            dormi(casuale(pmin, pmax))
    righe = store.righe_lista(int(lista_id))
    if not righe:   # lettura fallita: mai chiudere una lista senza averne visto le righe (V-3)
        esito.errore = "righe della lista non leggibili: la lista resta approvata"
        return esito
    if all(r.get("esito") for r in righe):
        try:
            store.chiudi_lista(int(lista_id))
            esito.finita = True
        except ErroreCRM as e:   # annullata proprio adesso: il riassunto del giro resta
            esito.errore = f"lista non chiusa: {e}"
    return esito


ATTESA_GIRO_SECONDI = 600          # con --attendi si riprova ogni 10 minuti…
ATTESA_MAX_SECONDI = 3 * 24 * 3600  # …per al massimo 3 giorni


def invia_lista_fino_in_fondo(store: CRMStore, lista_id: int, canale: Any,
                              dormi: Callable[[float], None] = time.sleep,
                              avvisa: Callable[[str], None] = print,
                              regole: Optional[motore.Regole] = None,
                              adesso: Callable[[], datetime] = lambda: datetime.now().astimezone(),
                              casuale: Callable[[int, int], int] = random.randint,
                              max_messaggi: Optional[int] = None) -> EsitoInvio:
    """Come `invia_lista`, ma quando si ferma per l'orario o per il tetto anti-blocco aspetta
    e riprende da sé (il «li manda lui man mano» dell'operatore, decisione 38). Si ferma
    davvero su tutto il resto: stop di emergenza, errore del canale, lista annullata. Tiene
    il lucchetto per tutta la durata, attese comprese."""
    totale = EsitoInvio()
    try:
        with lucchetto_invio(store):
            return _fino_in_fondo(store, lista_id, canale, totale, dormi, avvisa, regole, adesso,
                                  casuale, max_messaggi)
    except ErroreCRM as err:
        totale.errore, totale.attesa = str(err), False
        return totale


def _fino_in_fondo(store: CRMStore, lista_id: int, canale: Any, totale: EsitoInvio,
                   dormi: Callable[[float], None], avvisa: Callable[[str], None],
                   regole: Optional[motore.Regole], adesso: Callable[[], datetime],
                   casuale: Callable[[int, int], int],
                   max_messaggi: Optional[int]) -> EsitoInvio:
    atteso = 0
    while True:
        rimasti = None if max_messaggi is None else max_messaggi - len(totale.inviate)
        if rimasti is not None and rimasti <= 0:   # --max vale per tutto il giro (V-2, #554)
            totale.errore = f"fatti i {max_messaggi} messaggi chiesti"
            totale.attesa = False
            return totale
        e = _invia_lista(store, lista_id, canale, regole=regole, adesso=adesso, dormi=dormi,
                         casuale=casuale, max_messaggi=rimasti)
        totale.inviate += e.inviate
        totale.saltate.update(e.saltate)
        totale.errore, totale.finita, totale.attesa = e.errore, e.finita, e.attesa
        if max_messaggi is not None and len(totale.inviate) >= max_messaggi and not e.finita:
            totale.errore = f"fatti i {max_messaggi} messaggi chiesti"
            totale.attesa = False
            return totale
        if not e.attesa or atteso >= ATTESA_MAX_SECONDI:
            return totale
        avvisa(f"{e.riassunto()} Riprovo tra {ATTESA_GIRO_SECONDI // 60} minuti.")
        dormi(ATTESA_GIRO_SECONDI)
        atteso += ATTESA_GIRO_SECONDI


def _nota_non_ripristinata(store: Any, pid: int, e: Exception, e2: Exception) -> str:
    """Nota della riga quando Invio di sicuro non è partito ma il ripristino non riesce: dice
    cosa fare secondo lo stato VERO della proposta (R-1098CRM-1)."""
    # il motivo senza l'avviso sulla bozza, che qui direbbe il contrario (R-1099CRM-1)
    motivo = str(e)
    for avviso in (BOZZA_DA_CANCELLARE, BOZZA_FORSE):
        motivo = motivo.replace(" " + avviso, "").replace(avviso, "")
    try:
        stato: Optional[str] = str((store.proposta(pid) or {}).get("stato") or "")
    except Exception:   # noqa: BLE001 — la nota non deve mai far cadere il giro
        stato = None
    if stato == "inviata":
        return (f"Invio NON premuto, ma la proposta non è tornata da approvare ({e2}): il CRM la "
                "conta già come mandata, quindi qui fa eccezione: se la chat di WhatsApp si è "
                "aperta col testo, premi Invio tu se vuoi mandarlo, altrimenti cancellalo. "
                f"Motivo: {motivo}")
    if stato is None:
        return (f"Invio NON premuto e la proposta non è tornata da approvare ({e2}); il suo "
                "stato non si legge: guarda la scheda prima di fare qualsiasi cosa, e intanto "
                "cancella il testo se la chat di WhatsApp si è aperta. Motivo: " + motivo)
    return (f"Invio NON premuto; la proposta non è più «inviata» (ora «{stato or '?'}»), per "
            "esempio per uno STOP: se la chat di WhatsApp si è aperta col testo, cancellalo e "
            f"non mandarlo. Motivo: {motivo}")


def numero_prova() -> Optional[str]:
    """Il numero dell'operatore per le prove con l'invio acceso (`GAS_CRM_NUMERO_PROVA`)."""
    from modules.crm.store import normalizza_telefono
    grezzo = os.environ.get("GAS_CRM_NUMERO_PROVA", "").strip()
    try:
        return normalizza_telefono(grezzo) or None
    except ErroreCRM:
        raise ErroreCRM("GAS_CRM_NUMERO_PROVA nel .env non è un numero valido "
                        "(formato +39…)") from None


def prova(canale: Any, telefono: str, stop: bool = False) -> str:
    """Prova del canale. Interruttore spento o stop di emergenza acceso: apre solo la chat col
    testo di prova, senza Invio (nessun rischio, qualsiasi numero: anche il finto +39000…).
    Acceso: preme anche Invio, ma SOLO verso il numero di `GAS_CRM_NUMERO_PROVA` (quello
    dell'operatore): è l'unico invio che non passa da una lista approvata (V-1 del bot su
    eccfbe8f)."""
    if not (stop or not interruttore_acceso()) and telefono != numero_prova():
        raise ErroreCRM("con l'invio acceso la prova manda davvero, quindi va solo al tuo numero: "
                        "mettilo in GAS_CRM_NUMERO_PROVA nel .env (formato +39…)")
    try:
        if stop or not interruttore_acceso():
            canale.apri(telefono, TESTO_PROVA)
            perche = ("lo stop di emergenza è acceso (invio-riprendi)" if stop
                      else "l'invio automatico è spento (GAS_CRM_WHATSAPP_AUTO)")
            try:
                canale.controlla_permesso()
                permesso = "Permesso «Accessibilità»: OK."
            except ErroreInvio as e:
                permesso = f"Permesso: NO, {e}."
            return f"Chat aperta col testo di prova. Invio NON premuto: {perche}. {permesso}"
        canale.invia(telefono, TESTO_PROVA)
        return "Messaggio di prova mandato: controlla WhatsApp."
    except ErroreInvio as e:   # nella prova non c'è nessuna proposta (V-4, terza verifica #554)
        raise ErroreCRM(f"prova non riuscita: {e}") from None

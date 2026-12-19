"""R8 fetta 4 (reports/proposta_voce_sicura.md, B1 lato client): i client del server voce usano
il token di SESSIONE invece del token lungo.

Il client tiene il token lungo (GAS_VOICE_TOKEN) e lo manda SOLO a POST /voce/sessione per
aprire una sessione; tutte le altre richieste portano il token di sessione. La sessione si
rinnova da sola prima della scadenza; se il server risponde 401 a una richiesta col token di
sessione (server riavviato, sessione chiusa o scaduta) il client la scarta, ne apre una nuova e
ripete la richiesta UNA volta. Il token lungo si usa per le richieste normali solo se il
server è vecchio (POST /voce/sessione → 404), e per VECCHIO_S: poi si riprova ad aprire. In
ogni altro errore di apertura (rete, 401, 429) la richiesta parte con un Bearer vuoto: il
server risponde 401 e, senza token, il tentativo non conta per il blocco dell'IP; la
riapertura si riprova dopo RIPROVA_S, o subito se l'apertura era fallita per la rete e il
server ora risponde (vedi da_riprovare).

Limiti (riserve della #499): un reset della connessione dopo l'avvio del turno scarta
comunque una sessione valida (R-1010S-1); ogni riapertura consuma una delle 20 aperture
all'ora del server, condivise tra ascolto e pagina, quindi un server voce in crash a
ripetizione può tenere la voce ferma fino a un'ora (R-1011SM-1); il lock resta preso
durante un'apertura (al più APRI_TOTALE_S), gli altri thread aspettano, anche
chiudi all'uscita (R-1013S-1: al più CHIUSURA_S, poi la chiusura si salta); un filo
ancora vivo dopo chiudi può riaprire una sessione che resta aperta (R-1013S-2); il segno
«lungo appena rifiutato» si spegne alla prima token() dopo da_riprovare: se è quella di un
altro filo (la conferma) e non della ripetizione, la ripetizione col server vecchio parte
col lungo (un tentativo in più che conta per il blocco dell'IP). L'apertura ha una scadenza
TOTALE di APRI_TOTALE_S (bot #506 V-1: il timeout delle connessioni vale per ogni singola
operazione del socket): oltre, la richiesta parte col Bearer vuoto e la prossima apertura
aspetta RIPROVA_S (bot #507 V-1: a differenza della rete giù, il 401 non la fa ripartire
subito); se il server risponde dopo, quella sessione resta aperta sul server fino alla
scadenza (una sola per RIPROVA_S: occupa un posto e una delle aperture dell'ora). Con un
server che apre sempre oltre APRI_TOTALE_S la voce non va (Bearer vuoto, 401). Lo stesso
vale (bot #507 V-1 MEDIA, seconda passata) quando i client si collegano ma il server non
risponde entro il loro timeout per operazione: apri dà CODICE_SCADUTA, non 0 (rete giù);
0 resta al collegamento non riuscito, che al ritorno del server riapre subito.
All'uscita la sessione si chiude (chiudi, registrata con atexit dai client). Il SIGTERM con
cui launchd ferma i client, e il SIGHUP della finestra del Terminale chiusa, diventano un
Ctrl-C (segnali_uscita_come_ctrl_c), quindi passano da atexit; un secondo segnale, o un
kill -9, invece no, e la sessione resta viva fino alla scadenza. Nel thread principale il
segnale che arriva dentro token(), da_riprovare() o scartata() (lock già preso) aspetta la
fine del metodo (token salvato), così atexit trova la sessione e la chiude: al più
APRI_TOTALE_S: l'attesa del lock (un altro filo che apre, anch'esso al più
APRI_TOTALE_S) non rimanda il segnale, che parte appena il lock si libera, o subito dove
l'attesa di un lock si interrompe coi segnali (Linux).
Durante chiudi() SIGTERM e SIGHUP aspettano la fine della chiusura (al più CHIUSURA_S) e poi
fanno quello che avrebbero fatto. Il Ctrl-C vero (SIGINT) resta quello di Python e non
aspetta.

Solo libreria standard; nessun token nei log. Thread-safe (l'ascolto scarica la conferma in
un filo a parte)."""
from __future__ import annotations

import json
import logging
import re
import signal
import sys
import threading
import time
from typing import Any, Callable, Dict, Optional, Tuple

log = logging.getLogger(__name__)

PERCORSO_SESSIONE = "/voce/sessione"
PERCORSO_CHIUDI = "/voce/sessione/chiudi"
MARGINE_S = 600.0  # si rinnova quando mancano meno di 10 minuti (o metà durata, se più corta)
RIPROVA_S = 60.0  # dopo un'apertura fallita non si riprova prima di un minuto
VECCHIO_S = 600.0  # con un server vecchio (404) si riprova ad aprire ogni 10 minuti
# bot #506 V-1: scadenza TOTALE di un'apertura (non per operazione). Bot #507 V-1 (seconda
# verifica): più larga del timeout per operazione dei client (10 s), così un server
# irraggiungibile senza rifiuto fa scadere prima il connect (codice 0, rete giù: si riapre
# subito quando torna) e non questo tetto; sotto i 20 s con cui launchd aspetta un client
APRI_TOTALE_S = 15.0
CODICE_SCADUTA = -1  # bot #507 V-1: apertura oltre APRI_TOTALE_S, o collegati senza risposta
CHIUSURA_S = 5.0  # M1 #506: la chiusura all'uscita (lock + POST) dura al più tanto
_TOKEN_RE = re.compile(r"[0-9a-f]{64}")

# apri(token_lungo) -> (codice HTTP, corpo JSON decodificato o None); 0 = errore di rete
Apri = Callable[[str], Tuple[int, Optional[Dict[str, Any]]]]


class SessioneVoce:
    def __init__(self, token_lungo: str, apri: Apri,
                 adesso: Callable[[], float] = time.time) -> None:
        self._lungo = token_lungo
        self._apri = apri
        self._adesso = adesso
        self._lock = threading.Lock()
        self._tok: Optional[str] = None
        self._scade = 0.0
        self._durata = 0.0
        self._riprova_da = 0.0
        self._ultimo_codice = 0
        self._vecchio_fino = 0.0
        # M1 #506: quando token() ha dato il lungo l'ultima volta (None = mai, o già usato per
        # una ripetizione): un 401 al lungo si ripete solo entro VECCHIO_S da allora
        self._lungo_dato: Optional[float] = None
        self._lungo_rifiutato = False  # R-1012S-2: un solo giro «lungo rifiutato → riapri»

    @property
    def server_vecchio(self) -> bool:
        return self._adesso() < self._vecchio_fino

    def e_di_sessione(self, token: str) -> bool:
        """True se `token` è un token di sessione (va scartato su 401), non il lungo."""
        return bool(token) and token != self._lungo

    def _valido(self, adesso: float) -> bool:
        return self._tok is not None and adesso < self._scade

    def token(self) -> str:
        """Il Bearer da usare adesso: token di sessione (aperto o rinnovato se serve), il token
        lungo solo con un server vecchio, altrimenti "" (vedi il docstring del modulo)."""
        # bot #506 V-1: prima il lock, poi la sezione che rimanda il segnale: mentre si aspetta
        # il lock (un altro filo sta aprendo) il segnale non aspetta
        with self._lock, _SegnaleRimandato():
            adesso = self._adesso()
            # R-1014S-1 e bot #501 V-2: il segno «lungo appena rifiutato» vale solo per QUESTA
            # chiamata (la ripetizione dopo da_riprovare): si spegne qualunque strada prenda
            # (sessione in cache, apertura rifiutata, rete, 429, risposta non valida), e conta
            # solo se l'apertura risponde ancora 404
            rifiutato, self._lungo_rifiutato = self._lungo_rifiutato, False
            if adesso < self._vecchio_fino:
                self._lungo_dato = adesso
                return self._lungo
            margine = min(MARGINE_S, self._durata / 2)
            if self._tok is not None and adesso < self._scade - margine:
                return self._tok
            if adesso < self._riprova_da:
                return self._tok if self._valido(adesso) else ""
            try:
                # bot #506 V-1: al più APRI_TOTALE_S in tutto (TimeoutError oltre)
                codice, dati = _entro(self._apri, self._lungo, APRI_TOTALE_S)
            except Exception as e:  # §9: mai un'eccezione verso il client
                log.warning("sessione voce: apertura non riuscita (%s)", type(e).__name__)
                # bot #507 V-1: un'apertura scaduta (TimeoutError del tetto) NON vale come la rete giù
                # (codice 0): il server risponde ma apre lento, quindi da_riprovare("") non
                # riapre subito e si aspetta RIPROVA_S (prima: fino a due sessioni orfane e due
                # aperture dell'ora consumate a ogni turno, voce ferma dopo una decina di turni)
                codice = CODICE_SCADUTA if isinstance(e, TimeoutError) else 0
                dati = None
            if codice == 200 and isinstance(dati, dict):
                tok, durata = dati.get("token"), dati.get("scade_tra_s")
                if (isinstance(tok, str) and _TOKEN_RE.fullmatch(tok)
                        and isinstance(durata, int) and not isinstance(durata, bool)
                        and durata > 0):
                    self._tok, self._durata = tok, float(durata)
                    self._scade = adesso + durata
                    log.info("sessione voce aperta (scade tra %d s)", durata)
                    return tok
                log.warning("sessione voce: risposta di apertura non valida")
            elif codice == 404:
                # secondo passaggio di M1 sulla #499: non per sempre, si riprova tra VECCHIO_S
                # (un client partito col server vecchio passa alle sessioni da solo, R-1008S-3)
                self._vecchio_fino = adesso + VECCHIO_S
                log.warning("sessione voce: il server non ha %s (server vecchio): uso il token "
                            "lungo per %d s", PERCORSO_SESSIONE, int(VECCHIO_S))
                # R-1012S-2: il server vecchio ha appena rifiutato il lungo (token sbagliato):
                # la ripetizione parte col Bearer vuoto, che non conta per il blocco dell'IP.
                # R-1013S-3: il segno vale solo per questa ripetizione, poi si spegne (se
                # restasse acceso, ogni 10 minuti una richiesta col lungo buono partirebbe vuota)
                if rifiutato:
                    return ""
                self._lungo_dato = adesso
                return self._lungo
            elif codice == CODICE_SCADUTA:  # R-1028S-1: messaggio dedicato, non «HTTP -1»
                log.warning("sessione voce: apertura scaduta (il server non risponde): riprovo "
                            "tra %d s", int(RIPROVA_S))
            else:
                log.warning("sessione voce: apertura rifiutata (HTTP %s): riprovo tra %d s",
                            codice, int(RIPROVA_S))
            self._riprova_da = adesso + RIPROVA_S
            self._ultimo_codice = codice
            return self._tok if self._valido(adesso) else ""

    def da_riprovare(self, usato: str) -> bool:
        """Una richiesta col Bearer `usato` ha avuto 401: True se conviene ripeterla UNA volta
        con un Bearer nuovo.
        - token di sessione: la sessione non vale più (riavvio, chiusa, scaduta) → si scarta;
        - token lungo da «server vecchio»: il server ora rifiuta il lungo, quindi è stato
          aggiornato (GAS_VOICE_SOLO_SESSIONE=1) → si riprova subito ad aprire una sessione;
        - Bearer vuoto dopo un'apertura fallita per la RETE (server giù): il server risponde
          di nuovo → si riprova subito ad aprire (bot #499 V-1: niente 60 s di 401). Dopo un
          rifiuto dell'apertura (401 token lungo sbagliato, 429) o un'apertura scaduta oltre
          APRI_TOTALE_S (bot #507 V-1) no: si aspetta RIPROVA_S."""
        with self._lock, _SegnaleRimandato():
            if usato and usato == self._tok:
                self._tok, self._scade, self._riprova_da = None, 0.0, 0.0
                return True
            # bot #501 V-2 (bot #504 su e717655b): anche col modo «server vecchio» appena
            # scaduto si ripete, così il turno non si perde. M1 #506: solo se token() ha dato
            # il lungo entro VECCHIO_S (la richiesta è partita da poco: il 401 arriva prima di
            # leggere il corpo); dopo un'apertura riuscita token() non lo dà più, e passati
            # VECCHIO_S un 401 al lungo non si ripete. Il permesso si consuma qui (un altro
            # 401 al lungo prima del prossimo lungo dato da token() non si ripete; R-1025S-2:
            # per questo il vecchio controllo «and not self._lungo_rifiutato» non serve più).
            # La ripetizione passa da un'apertura: un 404 col segno acceso dà il Bearer vuoto
            # (non conta per il blocco), quindi resta UN solo tentativo che conta a richiesta;
            # il segno si spegne in testa a ogni token()
            dato = self._lungo_dato
            if (usato and usato == self._lungo and dato is not None
                    and self._adesso() - dato <= VECCHIO_S):
                self._vecchio_fino, self._lungo_rifiutato = 0.0, True
                self._lungo_dato = None
                return True
            if not usato and self._riprova_da and self._ultimo_codice == 0:
                self._riprova_da = 0.0
                return True
            return False

    def chiudi(self, chiudi_fn: Callable[[str], Any]) -> None:
        """Bot #499 V-2: all'uscita del client la sessione si chiude (POST /voce/sessione/chiudi
        col token di sessione), così non occupa per 12 ore un posto e un'apertura condivisi.
        Best-effort: ogni errore si ignora, l'uscita non si blocca. M1 #506: un SIGTERM o un
        SIGHUP che arriva durante la chiusura (anche col gestore di serie, in atexit) aspetta
        la fine della POST e poi fa quello che avrebbe fatto (_SegnaliTrattenuti); il tutto
        (attesa del lock compresa) dura al più CHIUSURA_S."""
        with _SegnaliTrattenuti():
            fine = time.monotonic() + CHIUSURA_S
            if not self._lock.acquire(timeout=CHIUSURA_S):
                log.warning("sessione voce: chiusura saltata (un altro filo tiene la sessione)")
                return
            try:
                tok, self._tok, self._scade = self._tok, None, 0.0
            finally:
                self._lock.release()
            if tok is None:
                return
            try:
                _entro(chiudi_fn, tok, max(0.1, fine - time.monotonic()))
            except Exception as e:  # §9
                log.warning("sessione voce: chiusura non riuscita (%s)", type(e).__name__)

    def interrotta(self, token: str, errore: BaseException) -> bool:
        """R-1008S-1: il server manda il 401 PRIMA di leggere il corpo e chiude; con un corpo
        grande (audio lungo) il client riceve una connessione interrotta invece del 401. Se la
        richiesta portava il token di sessione, la sessione si scarta come per un 401 (la
        prossima richiesta ne apre una nuova); la richiesta NON si ripete (nessuna prova che il
        turno non sia partito). True se l'ha scartata."""
        if connessione_interrotta(errore) and self.e_di_sessione(token):
            self.scartata(token)
            return True
        return False

    def scartata(self, token: str) -> None:
        """La richiesta col token di sessione `token` ha avuto 401: la sessione non vale più
        (server riavviato, chiusa, scaduta). La prossima token() ne apre una nuova subito."""
        with self._lock, _SegnaleRimandato():
            if token and token == self._tok:
                self._tok, self._scade, self._riprova_da = None, 0.0, 0.0


# segnali che fermano un client e devono passare da atexit: SIGTERM (launchd, kill) e SIGHUP
# (finestra del Terminale chiusa, quando la pagina o l'ascolto si lanciano a mano)
SEGNALI_USCITA = tuple(getattr(signal, n) for n in ("SIGTERM", "SIGHUP") if hasattr(signal, n))


def _entro(fn: Callable[[str], Any], arg: str, tetto: float) -> Any:
    """fn(arg) in un filo a parte, aspettato al più `tetto` secondi IN TUTTO (bot #506 V-1: il
    timeout di urllib e http.client vale per ogni singola operazione del socket). Ritorna il
    risultato o rilancia l'eccezione di fn; TimeoutError se non ha finito in tempo (il filo,
    daemon, finisce da solo e il suo risultato si perde). Se il filo non parte (interprete
    in chiusura) fn gira qui, senza tetto."""
    esito: list = []

    def _lavora() -> None:
        try:
            esito.append((True, fn(arg)))
        except Exception as e:  # noqa: BLE001 lo rilancia chi aspetta
            esito.append((False, e))

    filo = threading.Thread(target=_lavora, name="gas-sessione-voce", daemon=True)
    try:
        filo.start()
    except RuntimeError:  # §9: niente fili nuovi all'uscita dell'interprete
        _lavora()
    else:
        filo.join(tetto)
    if not esito:
        raise TimeoutError(f"oltre {tetto:.0f} s")
    riuscito, valore = esito[0]
    if not riuscito:
        raise valore
    return valore


# bot #504 su 6314090b V-1: un segnale che arriva mentre il thread principale è dentro un
# metodo di SessioneVoce (lock preso, token non ancora salvato) aspetta la fine del metodo.
# Verifica esterna #506 V-1: niente contatore (un Ctrl-C vero dentro __enter__ lo lasciava a
# 1 e il SIGTERM dopo si perdeva): ogni sezione segna il telaio (frame) del suo metodo, e
# conta solo se quel telaio è ancora sulla pila del thread principale; un segno rimasto da un
# __enter__ interrotto si toglie da solo appena il suo metodo non è più sulla pila. Solo il
# thread principale tocca questo stato (i gestori girano lì).
_rimando: Dict[str, Any] = {"sezioni": [], "in_attesa": False}


def _sezione_viva(telaio: Any) -> bool:
    """True se una sezione _SegnaleRimandato è aperta sulla pila che parte da `telaio`. Toglie
    (sul posto) i segni dei metodi già usciti."""
    pila = set()
    while telaio is not None:
        pila.add(id(telaio))
        telaio = telaio.f_back
    sezioni = _rimando["sezioni"]
    vive = [t for t in sezioni if id(t) in pila]
    if len(vive) != len(sezioni):
        sezioni[:] = vive
    return bool(vive)


class _SegnaleRimandato:
    """Sezione in cui il gestore di segnali_uscita_come_ctrl_c non alza KeyboardInterrupt:
    segna il segnale e lo alza all'uscita dalla sezione (il lock lo rilascia poi il `with`
    che lo contiene). Negli altri thread non fa niente.

    M1 #506, se un'eccezione è già in volo all'uscita: un KeyboardInterrupt (Ctrl-C vero) o un
    SystemExit passano così come sono, perché l'uscita è già in corso e passa da atexit; un
    errore normale (non dovrebbe succedere: i metodi lo intercettano, §9) diventa la causa del
    KeyboardInterrupt (`raise ... from`), che vince: i gestori sono già di serie, quindi
    un'«occasione dopo» potrebbe non arrivare mai (la pagina resta in serve_forever) e i
    client intercettano gli errori normali per andare avanti, cioè il segnale andrebbe perso;
    l'errore resta visibile nella catena."""

    def __enter__(self) -> None:
        self._telaio = None
        if threading.current_thread() is threading.main_thread():
            self._telaio = sys._getframe(1)
            _rimando["sezioni"].append(self._telaio)

    def __exit__(self, tipo: Any, valore: Any, tb: Any) -> None:
        telaio, self._telaio = self._telaio, None
        if telaio is None:
            return
        try:
            _rimando["sezioni"].remove(telaio)
        except ValueError:
            pass
        if not _rimando["in_attesa"] or _sezione_viva(sys._getframe(1)):
            return
        _rimando["in_attesa"] = False
        if tipo is not None and not issubclass(tipo, Exception):
            return                      # Ctrl-C vero o SystemExit: l'uscita è già in corso
        if valore is not None:
            raise KeyboardInterrupt from valore
        raise KeyboardInterrupt


class _SegnaliTrattenuti:
    """M1 #506: durante la chiusura della sessione (in atexit i gestori sono già di serie)
    SIGTERM e SIGHUP non interrompono la POST: si segnano e, finita la chiusura, si consegnano
    al gestore di prima (quello di serie chiude il processo, quello di
    segnali_uscita_come_ctrl_c alza il Ctrl-C). Solo nel thread principale; un segnale
    ignorato resta ignorato. Chi lo usa deve finire entro un tetto (chiudi: CHIUSURA_S)."""

    def __enter__(self) -> None:
        self._prima: Dict[int, Any] = {}
        self._arrivati: list = []
        if threading.current_thread() is not threading.main_thread():
            return

        def _tieni(signum: int, frame: Any) -> None:  # noqa: ARG001
            self._arrivati.append(signum)

        try:
            for s in SEGNALI_USCITA:
                vecchio = signal.getsignal(s)
                if vecchio is None or vecchio is signal.SIG_IGN:
                    continue
                self._prima[s] = signal.signal(s, _tieni)
        except BaseException as e:  # noqa: BLE001 mai lasciare _tieni installato
            self._rimetti()
            if not isinstance(e, Exception):
                raise
            log.warning("segnali di uscita non trattenuti durante la chiusura (%s)",
                        type(e).__name__)

    def _rimetti(self) -> None:
        prima, self._prima = self._prima, {}
        for s, vecchio in prima.items():
            try:
                signal.signal(s, vecchio)
            except Exception as e:  # noqa: BLE001 §9
                log.warning("gestore dei segnali di uscita non rimesso (%s)", type(e).__name__)

    def __exit__(self, *errore: Any) -> None:
        self._rimetti()
        for s in dict.fromkeys(self._arrivati):
            try:
                signal.raise_signal(s)  # ora al gestore di prima
            except Exception as e:  # noqa: BLE001 §9 (il Ctrl-C, BaseException, passa)
                log.warning("segnale di uscita non riconsegnato (%s)", type(e).__name__)


def segnali_uscita_come_ctrl_c() -> Optional[Tuple[Any, Any]]:
    """launchd ferma i client col SIGTERM, e la finestra del Terminale chiusa manda il SIGHUP:
    di serie nessuno dei due passa da atexit (la sessione resterebbe aperta 12 ore). Qui
    diventano un Ctrl-C (KeyboardInterrupt): il client esce dalla stessa strada del Ctrl-C e
    atexit chiude la sessione. Dal primo segnale tutti tornano al gestore di serie (SIG_DFL):
    un secondo SIGTERM chiude subito, senza atexit (scelta esplicita di chi lo manda, e niente
    «ignora» ereditato dai processi lanciati dopo, come afplay; durante la POST di chiusura
    aspetta al più CHIUSURA_S, vedi chiudi). Se il primo arriva dentro un metodo di
    SessioneVoce aspetta la fine del metodo (_SegnaleRimandato). Solo nel thread principale e
    solo per i segnali col gestore di serie (un SIGHUP ignorato da nohup resta ignorato).
    Ritorna ({segnale: gestore di prima}, gestore nuovo) per rimetti_segnali_uscita, o None
    se non ha installato niente."""
    try:
        if threading.current_thread() is not threading.main_thread():
            return None
        segnali = [s for s in SEGNALI_USCITA if signal.getsignal(s) is signal.SIG_DFL]
        if not segnali:
            return None

        def _esci(signum: int, frame: Any) -> None:  # noqa: ARG001
            for s in segnali:
                try:
                    signal.signal(s, signal.SIG_DFL)
                except Exception:  # noqa: BLE001 §9: l'uscita va avanti lo stesso
                    pass
            if _sezione_viva(frame if frame is not None else sys._getframe(1)):
                _rimando["in_attesa"] = True   # lo alza _SegnaleRimandato all'uscita
                return
            raise KeyboardInterrupt

        prima: Dict[int, Any] = {}
        try:
            for s in segnali:
                prima[s] = signal.signal(s, _esci)
        except Exception:
            rimetti_segnali_uscita((prima, _esci))
            raise
        return prima, _esci
    except Exception as e:  # §9: senza gestore il segnale ferma il client come prima
        log.warning("gestore dei segnali di uscita non installato (%s)", type(e).__name__)
        return None


def rimetti_segnali_uscita(installato: Optional[Tuple[Any, Any]]) -> None:
    """Rimette i gestori di prima, ma solo dove c'è ancora il nostro: dopo il primo segnale
    restano quelli di serie fino alla fine dell'uscita (atexit compreso)."""
    if installato is None:
        return
    prima, nostro = installato
    for s, vecchio in prima.items():
        try:
            if signal.getsignal(s) is nostro:
                signal.signal(s, vecchio)
        except Exception as e:  # §9
            log.warning("gestore dei segnali di uscita non rimesso (%s)", type(e).__name__)


# nomi di prima (coprivano solo il SIGTERM): restano per chi li importa ancora
sigterm_come_ctrl_c = segnali_uscita_come_ctrl_c
rimetti_sigterm = rimetti_segnali_uscita


def connessione_interrotta(errore: BaseException) -> bool:
    """True per una connessione chiusa dall'altra parte mentre si mandava la richiesta
    (anche dentro un URLError di urllib)."""
    causa = getattr(errore, "reason", errore)
    return isinstance(causa, (ConnectionResetError, BrokenPipeError, ConnectionAbortedError))


def corpo_json(grezzo: bytes) -> Optional[Dict[str, Any]]:
    try:
        dati = json.loads(grezzo or b"null")
    except (ValueError, UnicodeDecodeError):
        return None
    return dati if isinstance(dati, dict) else None

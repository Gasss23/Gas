"""R8 fetta 4 (reports/proposta_voce_sicura.md, B1 lato client): i client del server voce usano
il token di SESSIONE invece del token lungo.

Il client tiene il token lungo (GAS_VOICE_TOKEN) e lo manda SOLO a POST /voce/sessione per
aprire una sessione; tutte le altre richieste portano il token di sessione. La sessione si
rinnova da sola prima della scadenza; se il server risponde 401 a una richiesta col token di
sessione (server riavviato, sessione chiusa o scaduta) il client la scarta, ne apre una nuova e
ripete la richiesta UNA volta. Il token lungo si usa per le richieste normali solo se il
server è vecchio (POST /voce/sessione → 404). In ogni altro errore di apertura (rete, 401,
429) la richiesta parte con un Bearer vuoto: il server risponde 401 e, senza token, il
tentativo non conta per il blocco dell'IP; la riapertura si riprova dopo RIPROVA_S.

Solo libreria standard; nessun token nei log. Thread-safe (l'ascolto scarica la conferma in
un filo a parte)."""
from __future__ import annotations

import json
import logging
import re
import threading
import time
from typing import Any, Callable, Dict, Optional, Tuple

log = logging.getLogger(__name__)

PERCORSO_SESSIONE = "/voce/sessione"
MARGINE_S = 600.0  # si rinnova quando mancano meno di 10 minuti (o metà durata, se più corta)
RIPROVA_S = 60.0  # dopo un'apertura fallita non si riprova prima di un minuto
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
        self._vecchio = False

    @property
    def server_vecchio(self) -> bool:
        return self._vecchio

    def e_di_sessione(self, token: str) -> bool:
        """True se `token` è un token di sessione (va scartato su 401), non il lungo."""
        return bool(token) and token != self._lungo

    def _valido(self, adesso: float) -> bool:
        return self._tok is not None and adesso < self._scade

    def token(self) -> str:
        """Il Bearer da usare adesso: token di sessione (aperto o rinnovato se serve), il token
        lungo solo con un server vecchio, altrimenti "" (vedi il docstring del modulo)."""
        with self._lock:
            adesso = self._adesso()
            if self._vecchio:
                return self._lungo
            margine = min(MARGINE_S, self._durata / 2)
            if self._tok is not None and adesso < self._scade - margine:
                return self._tok
            if adesso < self._riprova_da:
                return self._tok if self._valido(adesso) else ""
            try:
                codice, dati = self._apri(self._lungo)
            except Exception as e:  # §9: mai un'eccezione verso il client
                log.warning("sessione voce: apertura non riuscita (%s)", type(e).__name__)
                codice, dati = 0, None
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
                self._vecchio = True
                log.warning("sessione voce: il server non ha %s (server vecchio): uso il token "
                            "lungo", PERCORSO_SESSIONE)
                return self._lungo
            else:
                log.warning("sessione voce: apertura rifiutata (HTTP %s): riprovo tra %d s",
                            codice, int(RIPROVA_S))
            self._riprova_da = adesso + RIPROVA_S
            return self._tok if self._valido(adesso) else ""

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
        with self._lock:
            if token and token == self._tok:
                self._tok, self._scade, self._riprova_da = None, 0.0, 0.0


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

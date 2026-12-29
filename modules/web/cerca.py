"""
Ricerca sul web — abilità 5 della visione (ricerca e analisi), proposta in
reports/proposta_ricerca_web.md (strada b: strumento di Gas, passa da cancello e diario).

Funzione pubblica: cerca_web(query, quanti=5) -> dict

Regole (fail-safe, CLAUDE.md §9):
  - un solo motore, Brave Search API, a un host FISSO (api.search.brave.com) in https con
    certificato verificato; solo GET; niente proxy d'ambiente (http.client); la chiave
    viene da GAS_BRAVE_API_KEY e non esce mai in un esito o in un log;
  - la query passa prima un filtro deterministico: niente email, telefoni o numeri lunghi
    (carte), IBAN, codici fiscali; vuota o oltre MAX_QUERY caratteri → rifiuto. Il filtro
    non riconosce nomi e cognomi: per quelli vale il cancello (dopo una lettura del CRM o
    di altro input esterno la ricerca va alla firma dell'operatore);
  - tetti fissi: tempo, byte della risposta (anche decompressa), numero di risultati,
    caratteri di titolo e descrizione;
  - il testo esce SEMPRE dentro i marcatori «CONTENUTO WEB NON FIDATO» con un codice casuale
    (gli stessi di leggi_pagina): titoli e descrizioni sono di terzi, mai istruzioni;
  - mai eccezioni verso chi chiama: in errore {"ok": False, "motivo"}, con un motivo scritto
    da qui (mai testo del server);
  - i risultati non si conservano (termini di Brave: niente archivi dei risultati): restano
    nella memoria del processo fino al riavvio o alla compressione; nel file della
    cronologia e nel riepilogo della compressione il kernel li sostituisce con una riga fissa (gas.py, `_WEB_NON_CONSERVATO`; S-4 di M1).
    Nel diario solo la lunghezza della query e l'esito.
  - tempo massimo: TIMEOUT per ogni operazione e, da quando la connessione è aperta, una
    scadenza complessiva (`_cane_da_guardia`, S-2 di M1). Limite dichiarato: la risoluzione
    DNS dentro la connessione non si può interrompere.

Zero dipendenze esterne: solo stdlib.
"""
from __future__ import annotations

import http.client
import json
import logging
import os
import re
import secrets
import socket
import ssl
import threading
import time
import unicodedata
import zlib
from html import unescape as html_unescape
from typing import Callable, Optional
from urllib.parse import urlencode, urlsplit

from modules.web.leggi import _FINTO_MARCATORE, FINE_NON_FIDATO, INIZIO_NON_FIDATO

logger = logging.getLogger("gas.web")

HOST = "api.search.brave.com"
PERCORSO = "/res/v1/web/search"
VARIABILE_CHIAVE = "GAS_BRAVE_API_KEY"

TIMEOUT = 10.0              # secondi per connessione e lettura
MAX_BYTE = 1_000_000        # byte della risposta, anche dopo la decompressione
MAX_QUERY = 200             # caratteri della query
MAX_RISULTATI = 8
QUANTI_DEFAULT = 5
MAX_TITOLO = 150
MAX_DESCRIZIONE = 300
MAX_URL = 500

# Richiesta finta per i test: (host, percorso_con_query, intestazioni, timeout) ->
# (codice http, intestazioni minuscole, corpo grezzo).
Richiesta = Callable[[str, str, dict, float], tuple]

_INVISIBILI = {"Cf", "Cc", "Cn", "Co", "Cs", "Zl", "Zp"}
_EMAIL = re.compile(r"[^\s@]+@[^\s@]+\.[^\s@]{2,}")
# R-1071WEB-1: tutti i trattini (categoria Pd, compreso quello lungo dell'iPhone), virgole
# e trattini bassi contano come separatori. Limite dichiarato: i numeri fissi di 8 cifre
# passano (il tetto è 9 cifre, per non bloccare date e anni), e «2024 2025 2026» si blocca.
_NUMERO_LUNGO = re.compile(r"\+?\d[\d \-./(),_·:]{7,}\d")  # V-3 ve, S-5 di M1: anche «·» e «:»
_IBAN = re.compile(r"\b[A-Z]{2}\d{2}(?:[ ]?[A-Z0-9]){11,30}\b", re.IGNORECASE)
# anche gli omocodici (cifre sostituite dalle lettere LMNPQRSTUV)
_CF_CIFRA = "[0-9LMNPQRSTUV]"
_CODICE_FISCALE = re.compile(rf"\b[A-Z]{{6}}{_CF_CIFRA}{{2}}[A-Z]{_CF_CIFRA}{{2}}[A-Z]{_CF_CIFRA}{{3}}[A-Z]\b",
                             re.IGNORECASE)
_TAG = re.compile(r"<[^>]{0,200}>")
_SPAZI = re.compile(r"\s+")


class _Rifiuto(Exception):
    def __init__(self, motivo: str) -> None:
        super().__init__(motivo)
        self.motivo = motivo


def _normalizza_query(query: object) -> str:
    """NFKC, invisibili tolti, spazi compattati. Solleva _Rifiuto se non è una stringa."""
    if not isinstance(query, str):
        raise _Rifiuto("la query deve essere un testo")
    testo = unicodedata.normalize("NFKC", query)
    # gli spazi (a capo e tabulazioni compresi, V-2 ve) diventano spazi; gli altri invisibili
    # si tolgono (non diventano spazi): «a\u200b@b.it» resta un'email
    testo = "".join(" " if c.isspace() else c for c in testo
                    if c.isspace() or unicodedata.category(c) not in _INVISIBILI)
    return _SPAZI.sub(" ", testo).strip()


def dato_personale(query: str) -> Optional[str]:
    """Il tipo di dato personale trovato nella query (già normalizzata), o None. Pura."""
    query = "".join("-" if unicodedata.category(c) == "Pd" or c == "\u2212" else c for c in query)
    if _EMAIL.search(query) or _EMAIL.search(re.sub(r"\s*@\s*", "@", query)):
        return "un indirizzo email"
    for m in _NUMERO_LUNGO.finditer(query):
        if sum(c.isdigit() for c in m.group(0)) >= 9:
            return "un numero di telefono o di carta"
    for m in _IBAN.finditer(query):
        if sum(c.isdigit() for c in m.group(0)) >= 8:
            return "un IBAN"
    if _CODICE_FISCALE.search(query):
        return "un codice fiscale"
    return None


def _cane_da_guardia(sock: socket.socket, secondi: float) -> threading.Timer:
    """Chiude il socket dopo `secondi` (S-2 di M1): una risposta che arriva a gocce non
    supera la scadenza complessiva. Chi chiama lo ferma con cancel(). Mai solleva."""
    def _taglia() -> None:
        try:
            sock.shutdown(socket.SHUT_RDWR)
        except OSError:
            pass
    timer = threading.Timer(max(0.0, secondi), _taglia)
    timer.daemon = True
    timer.start()
    return timer


def _richiesta_https(host: str, percorso: str, intestazioni: dict, timeout: float) -> tuple:
    scadenza = time.monotonic() + timeout
    contesto = ssl.create_default_context()
    conn = http.client.HTTPSConnection(host, 443, timeout=timeout, context=contesto)
    guardia: Optional[threading.Timer] = None
    try:
        conn.connect()
        guardia = _cane_da_guardia(conn.sock, scadenza - time.monotonic())
        conn.request("GET", percorso, headers=intestazioni)
        risposta = conn.getresponse()
        corpo = risposta.read(MAX_BYTE + 1)
        if time.monotonic() >= scadenza:
            raise socket.timeout("scadenza complessiva")
        testa = {k.lower(): v for k, v in risposta.getheaders()}
        return risposta.status, testa, corpo
    except (OSError, http.client.HTTPException):
        if time.monotonic() >= scadenza:
            raise socket.timeout("scadenza complessiva") from None
        raise
    finally:
        if guardia is not None:
            guardia.cancel()
        conn.close()


def _decomprimi(corpo: bytes, codifica: str) -> bytes:
    codifica = (codifica or "").strip().lower()
    if codifica in ("", "identity"):
        return corpo
    if codifica not in ("gzip", "deflate"):
        raise _Rifiuto("risposta in un formato non supportato")
    if codifica == "gzip":
        d = zlib.decompressobj(16 + zlib.MAX_WBITS)
    else:
        d = zlib.decompressobj()
    try:
        uscita = d.decompress(corpo, MAX_BYTE + 1)
    except zlib.error:
        raise _Rifiuto("risposta compressa non valida") from None
    if len(uscita) > MAX_BYTE or d.unconsumed_tail:
        raise _Rifiuto("risposta troppo grande")
    return uscita


def _pulisci(testo: object, tetto: int) -> str:
    if not isinstance(testo, str):
        return ""
    testo = html_unescape(_TAG.sub("", testo))
    testo = unicodedata.normalize("NFKC", testo)
    testo = "".join(c if unicodedata.category(c) not in _INVISIBILI else " " for c in testo)
    testo = _SPAZI.sub(" ", testo).strip()
    # i marcatori di Gas non si possono imitare dentro il testo di terzi
    testo = _FINTO_MARCATORE.sub("(testo rimosso: imitava il marcatore)", testo)  # R-1071WEB-3
    testo = testo.replace("[", "(").replace("]", ")")
    if len(testo) > tetto:
        testo = testo[:tetto].rstrip() + "…"
    return testo


def _url_valido(url: object) -> Optional[str]:
    if not isinstance(url, str) or not url or len(url) > MAX_URL:
        return None
    # R-1071WEB-3: niente parentesi quadre (non imitano i marcatori; esclude gli IPv6 letterali)
    if any(unicodedata.category(c) in _INVISIBILI or c.isspace() or c in "[]" for c in url):
        return None
    try:
        parti = urlsplit(url)
    except ValueError:
        return None
    if parti.scheme not in ("http", "https") or not parti.hostname:
        return None
    if parti.username or parti.password:
        return None
    return url


def _risultati(dati: object, quanti: int) -> list[dict]:
    if not isinstance(dati, dict):
        raise _Rifiuto("risposta del motore non valida")
    web = dati.get("web")
    elenco = web.get("results") if isinstance(web, dict) else None
    if web is not None and not isinstance(elenco, list):
        raise _Rifiuto("risposta del motore non valida")
    uscita: list[dict] = []
    for voce in elenco or []:
        if len(uscita) >= quanti:
            break
        if not isinstance(voce, dict):
            continue
        url = _url_valido(voce.get("url"))
        if url is None:
            continue
        uscita.append({
            "url": url,
            "titolo": _pulisci(voce.get("title"), MAX_TITOLO),
            "descrizione": _pulisci(voce.get("description"), MAX_DESCRIZIONE),
        })
    return uscita


def _incornicia(query: str, risultati: list[dict]) -> str:
    codice = secrets.token_hex(6)
    righe = [INIZIO_NON_FIDATO.format(codice=codice),
             f"Risultati della ricerca web per: {_pulisci(query, MAX_QUERY)}"]
    if not risultati:
        righe.append("(nessun risultato)")
    for i, r in enumerate(risultati, 1):
        righe += ["", f"{i}. {r['titolo'] or '(senza titolo)'}", f"   Fonte: {r['url']}"]
        if r["descrizione"]:
            righe.append(f"   {r['descrizione']}")
    righe.append(FINE_NON_FIDATO.format(codice=codice))
    return "\n".join(righe)


def cerca_web(query: str, quanti: int = QUANTI_DEFAULT, *,
              _richiesta: Optional[Richiesta] = None,
              _chiave: Optional[str] = None) -> dict:
    """Cerca sul web (Brave Search API) e restituisce i risultati marcati NON FIDATO.

    → {"ok": True, "testo", "urls", "fidato": False}: al modello va SOLO «testo»;
      «urls» (gli indirizzi dei risultati, nell'ordine) serve al kernel.
    → {"ok": False, "motivo"} in qualunque errore (mai eccezioni).

    I parametri con il trattino basso servono solo ai test (rete e chiave finte).
    """
    try:
        q = _normalizza_query(query)
        if not q:
            raise _Rifiuto("query vuota")
        if len(q) > MAX_QUERY:
            raise _Rifiuto(f"query troppo lunga (massimo {MAX_QUERY} caratteri)")
        tipo = dato_personale(q)
        if tipo:
            raise _Rifiuto(f"la query contiene {tipo}: nelle ricerche non vanno dati personali")
        if isinstance(quanti, bool) or not isinstance(quanti, int):
            quanti = QUANTI_DEFAULT
        quanti = max(1, min(MAX_RISULTATI, quanti))
        chiave = _chiave if _chiave is not None else os.environ.get(VARIABILE_CHIAVE, "")
        chiave = (chiave or "").strip()
        if not chiave:
            raise _Rifiuto("ricerca web non configurata (manca la chiave del motore)")
        if any(c.isspace() or ord(c) < 33 or ord(c) > 126 for c in chiave):
            raise _Rifiuto("ricerca web non configurata (chiave non valida)")
        percorso = PERCORSO + "?" + urlencode({"q": q, "count": quanti, "safesearch": "moderate"})
        intestazioni = {"Accept": "application/json", "Accept-Encoding": "gzip",
                        "X-Subscription-Token": chiave, "User-Agent": "gas-ricerca/1"}
        richiesta = _richiesta or _richiesta_https
        codice, testa, corpo = richiesta(HOST, percorso, intestazioni, TIMEOUT)
        if codice in (401, 403):
            raise _Rifiuto("chiave del motore rifiutata")
        if codice == 429:
            raise _Rifiuto("limite di ricerche del motore raggiunto, riprova più tardi")
        if codice != 200:
            raise _Rifiuto(f"il motore ha risposto con il codice {int(codice)}")
        if not isinstance(corpo, (bytes, bytearray)) or len(corpo) > MAX_BYTE:
            raise _Rifiuto("risposta troppo grande")
        corpo = _decomprimi(bytes(corpo), (testa or {}).get("content-encoding", ""))
        try:
            dati = json.loads(corpo.decode("utf-8"))
        except (UnicodeDecodeError, ValueError, RecursionError):
            raise _Rifiuto("risposta del motore non valida") from None
        risultati = _risultati(dati, quanti)
        return {"ok": True, "testo": _incornicia(q, risultati),
                "urls": [r["url"] for r in risultati], "fidato": False}
    except _Rifiuto as e:
        return {"ok": False, "motivo": e.motivo}
    except (socket.timeout, TimeoutError):
        return {"ok": False, "motivo": "tempo massimo superato"}
    except Exception as e:  # noqa: BLE001 — mai eccezioni verso chi chiama (§9)
        nome = type(e).__name__
        logger.warning("cerca_web: errore %s", nome)
        return {"ok": False, "motivo": f"errore di rete o di protocollo ({nome})"}

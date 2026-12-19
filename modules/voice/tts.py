"""
TTS (Text-to-Speech) via ElevenLabs Flash — FASE 3, Fetta 3.

Funzione pubblica: synthesize_speech()
Zero dipendenze esterne: usa esclusivamente stdlib (http.client, json).
"""
from __future__ import annotations

import http.client
import json
import logging
import os
import select
import ssl
import threading
import time
from typing import Callable, Optional

_ELEVENLABS_HOST = "api.elevenlabs.io"
_ELEVENLABS_PATH_TMPL = "/v1/text-to-speech/{voice_id}"
_ELEVENLABS_MODEL = "eleven_flash_v2_5"
DEFAULT_VOICE_ID = "JBFqnCBsd6RMkjVDRZzb"  # George — premade ElevenLabs, sempre disponibile
_TIMEOUT = 30

_DEFAULT_TTS_MAX_CHARS = 2000
_SENTENCE_ENDS = frozenset(".!?")


def _cap_text(text: str) -> str:
    """Tronca il testo al limite GAS_TTS_MAX_CHARS prima di inviarlo a ElevenLabs.

    Priorità di troncamento: ultimo confine di frase (., !, ?) ≤ limite;
    poi ultimo spazio ≤ limite; poi hard-cut al limite.
    Garantisce che ElevenLabs non riceva mai più di max_chars caratteri.
    """
    try:
        max_chars = int(os.environ.get("GAS_TTS_MAX_CHARS", _DEFAULT_TTS_MAX_CHARS))
    except ValueError:
        logging.warning("GAS_TTS_MAX_CHARS non numerica, uso default %d", _DEFAULT_TTS_MAX_CHARS)
        max_chars = _DEFAULT_TTS_MAX_CHARS
    if len(text) <= max_chars:
        return text

    original_len = len(text)
    window = text[:max_chars]

    # Cerca l'ultimo confine di frase nel window
    cut = -1
    for i in range(max_chars - 1, -1, -1):
        if window[i] in _SENTENCE_ENDS:
            cut = i + 1
            break

    if cut == -1:
        # Fallback: ultimo spazio
        cut = window.rfind(" ")

    if cut <= 0:
        # Hard-cut: nessun confine trovato
        cut = max_chars

    truncated = text[:cut]
    if len(truncated) > max_chars:
        truncated = truncated[:max_chars]
    logging.warning(
        "TTS text cap: testo originale %d char, troncato a %d char (limite GAS_TTS_MAX_CHARS=%d)",
        original_len,
        len(truncated),
        max_chars,
    )
    return truncated


# Velocità (11 nov, operatore via M1: «più veloce»): la risposta a voce si sintetizza frase
# per frase e ogni frase apriva una connessione HTTPS nuova (DNS + TCP + TLS verso gli USA,
# qualche centinaio di ms). La connessione si tiene aperta e si riusa, una per thread
# (il bot Telegram sintetizza da un thread suo). GAS_TTS_KEEPALIVE=0 la spegne.
_conn_locale = threading.local()
# Errori che, su una connessione RIUSATA, vogliono dire «il server l'ha chiusa nel frattempo»
# (timeout di inattività di ElevenLabs): si riprova UNA volta con una connessione nuova.
_CONN_CHIUSA = (http.client.RemoteDisconnected, http.client.CannotSendRequest,
                http.client.ResponseNotReady, BrokenPipeError, ConnectionResetError,
                ConnectionAbortedError,
                # V-1 bot #511: una connessione TLS riusata chiusa dal server durante l'invio
                # dà questi (non sono ConnectionError); la richiesta non è arrivata intera
                ssl.SSLEOFError, ssl.SSLZeroReturnError)


# R-765-2-M2: una connessione ferma da più di così (il bot Telegram sintetizza a minuti di
# distanza; il Mac si sospende, cambia Wi-Fi) si butta: altrimenti una connessione persa in
# silenzio farebbe aspettare tutto il timeout. Il guadagno resta fra le frasi di una risposta.
_KEEPALIVE_INATTIVA_MAX_S = 20.0


def _keepalive_acceso() -> bool:
    return os.environ.get("GAS_TTS_KEEPALIVE", "").strip().lower() not in (
        "0", "false", "no", "off")


def _chiudi_conn_locale() -> None:
    conn = getattr(_conn_locale, "conn", None)
    _conn_locale.conn = None
    if conn is not None:
        try:
            conn.close()
        except Exception:  # §9: chiudere non deve mai rompere la sintesi
            pass


def _conn_caduta(conn: http.client.HTTPSConnection) -> bool:
    """True se la connessione ferma risulta chiusa dal server: a riposo il socket non deve
    avere niente da leggere; se è leggibile (EOF, reset o dati inattesi) non va riusata.
    Ogni errore del controllo conta come «caduta» (fail-safe: si apre una nuova). Senza
    socket non c'è niente da controllare: la richiesta stessa aprirà la connessione."""
    sock = conn.sock
    if sock is None:
        return False
    try:
        leggibili, _, _ = select.select([sock], [], [], 0)
    except (OSError, ValueError, TypeError):
        return True
    return bool(leggibili)


def _post_riusando(path: str, body: bytes, headers: dict, timeout: float) -> "tuple[int, bytes]":
    """POST su una connessione HTTPS tenuta aperta (una per thread). Si riprova UNA volta,
    con una connessione nuova, solo se quella riusata risulta chiusa mentre si INVIA la
    richiesta (V-1 bot #372, R-765-1-M2: dopo l'invio un errore non si ripete, ElevenLabs
    potrebbe aver già elaborato e fatto pagare la frase). R-770-1-M2: prima di riusarla si
    guarda se il server l'ha già chiusa (socket leggibile a riposo, come `is_connection_dropped`
    di urllib3) e in quel caso se ne apre una nuova. Rischio residuo dichiarato: una chiusura
    che arriva proprio durante l'invio dà un errore invece di un tentativo. Ogni errore chiude
    la connessione e risale come OSError (o HTTPException → OSError)."""
    for tentativo in (1, 2):
        conn = getattr(_conn_locale, "conn", None)
        if conn is not None and (time.monotonic() - getattr(_conn_locale, "usata", 0.0)
                                 > _KEEPALIVE_INATTIVA_MAX_S):
            _chiudi_conn_locale()  # R-765-2-M2: ferma da troppo, meglio una nuova
            conn = None
        if conn is not None and _conn_caduta(conn):
            _chiudi_conn_locale()  # R-770-1-M2: chiusa dal server mentre era ferma
            conn = None
        riusata = conn is not None
        if conn is None:
            conn = http.client.HTTPSConnection(_ELEVENLABS_HOST, timeout=timeout)
            _conn_locale.conn = conn
        conn.timeout = timeout
        if conn.sock is not None:
            conn.sock.settimeout(timeout)
        try:
            conn.request("POST", path, body=body, headers=headers)
        except _CONN_CHIUSA as exc:
            # V-1 bot #372: si riprova SOLO se la richiesta non è partita (fase di invio);
            # dopo l'invio ElevenLabs potrebbe averla già elaborata e fatta pagare
            _chiudi_conn_locale()
            if riusata and tentativo == 1:
                continue
            raise OSError(f"risposta rotta ({type(exc).__name__})") from exc
        except http.client.HTTPException as exc:
            _chiudi_conn_locale()
            raise OSError(f"risposta rotta ({type(exc).__name__})") from exc
        except BaseException:
            _chiudi_conn_locale()
            raise
        try:
            resp = conn.getresponse()
        except (http.client.HTTPException, OSError) as exc:
            _chiudi_conn_locale()  # richiesta già inviata: niente nuovo tentativo
            raise OSError(f"risposta rotta ({type(exc).__name__})") from exc
        except BaseException:
            _chiudi_conn_locale()
            raise
        try:
            dati = resp.read()  # R-765-1-M2: da qui in poi niente nuovo tentativo
        except (http.client.HTTPException, OSError) as exc:
            _chiudi_conn_locale()
            raise OSError(f"risposta rotta ({type(exc).__name__})") from exc
        except BaseException:
            _chiudi_conn_locale()
            raise
        if resp.will_close:
            _chiudi_conn_locale()
        else:
            _conn_locale.usata = time.monotonic()
        return resp.status, dati
    raise OSError("connessione verso ElevenLabs non disponibile")  # non raggiunto


class ElevenLabsTTSError(Exception):
    """Errore dall'API ElevenLabs (rete o risposta non 200)."""

    def __init__(self, status: int, message: str) -> None:
        super().__init__(message)
        self.status = status
        self.message = message


def synthesize_speech(
    text: str,
    api_key: str,
    voice_id: str,
    *,
    timeout: float = _TIMEOUT,
    _conn_factory: Optional[Callable[[], http.client.HTTPSConnection]] = None,
) -> bytes:
    """Sintetizza testo in audio MP3 via ElevenLabs Flash. Ritorna i byte MP3 grezzi.
    `timeout` (secondi): V15, la conferma «Sì, signore?» ne usa uno corto.

    Raises:
        ElevenLabsTTSError: se ElevenLabs risponde con status != 200, o (status 429, senza
                            chiamata) col tetto giornaliero della voce raggiunto (R8)
        OSError:            in caso di errore di rete/timeout
    Non logga la chiave API né i byte audio.
    """
    text = _cap_text(text)
    from modules.voice import tetto  # R8: tetto giornaliero dei caratteri, spento di default
    if not tetto.consuma(tetto.TTS, len(text)):
        raise ElevenLabsTTSError(429, tetto.MOTIVO_TTS)
    path = _ELEVENLABS_PATH_TMPL.format(voice_id=voice_id)
    body = json.dumps(
        {
            "text": text,
            "model_id": _ELEVENLABS_MODEL,
            "voice_settings": {"stability": 0.5, "similarity_boost": 0.75},
        }
    ).encode("utf-8")

    if _conn_factory is None and _keepalive_acceso():
        stato, resp_bytes = _post_riusando(path, body, {
            "xi-api-key": api_key,
            "Content-Type": "application/json",
            "Content-Length": str(len(body)),
        }, timeout)
        if stato == 200:
            return resp_bytes
        msg = resp_bytes.decode(errors="replace")[:300]
        raise ElevenLabsTTSError(stato, f"ElevenLabs {stato}: {msg}")

    conn = (
        _conn_factory()
        if _conn_factory is not None
        else http.client.HTTPSConnection(_ELEVENLABS_HOST, timeout=timeout)
    )
    try:
        conn.request(
            "POST",
            path,
            body=body,
            headers={
                "xi-api-key": api_key,
                "Content-Type": "application/json",
                "Content-Length": str(len(body)),
            },
        )
        try:
            resp = conn.getresponse()
            resp_bytes = resp.read()
        except http.client.HTTPException as exc:  # audit 10 nov (B3): come un errore di rete
            raise OSError(f"risposta rotta ({type(exc).__name__})") from exc
        if resp.status == 200:
            return resp_bytes
        msg = resp_bytes.decode(errors="replace")[:300]
        raise ElevenLabsTTSError(resp.status, f"ElevenLabs {resp.status}: {msg}")
    finally:
        conn.close()


# ── V8 (chat M2): elenco delle voci dell'account, per la pagina «prova voci» ──

_ELEVENLABS_VOICES_PATH = "/v1/voices"


def list_voices(
    api_key: str,
    *,
    _conn_factory: Optional[Callable[[], http.client.HTTPSConnection]] = None,
) -> list:
    """Voci disponibili sull'account ElevenLabs (GET /v1/voices), ridotte ai campi utili:
    [{"id", "nome", "categoria", "genere", "accento", "eta", "descrizione"}].

    Raises:
        ElevenLabsTTSError: risposta non 200 o non leggibile
        OSError:            errore di rete/timeout
    Non logga la chiave API."""
    conn = (
        _conn_factory()
        if _conn_factory is not None
        else http.client.HTTPSConnection(_ELEVENLABS_HOST, timeout=_TIMEOUT)
    )
    try:
        conn.request("GET", _ELEVENLABS_VOICES_PATH, headers={"xi-api-key": api_key})
        try:
            resp = conn.getresponse()
            corpo = resp.read()
        except http.client.HTTPException as exc:  # R-752-2: come un errore di rete
            raise OSError(f"risposta rotta ({type(exc).__name__})") from exc
        if resp.status != 200:
            raise ElevenLabsTTSError(resp.status, f"ElevenLabs {resp.status}: "
                                                  f"{corpo.decode(errors='replace')[:300]}")
        try:
            voci = json.loads(corpo).get("voices") or []
        except (ValueError, AttributeError):
            raise ElevenLabsTTSError(resp.status, "elenco voci ElevenLabs non leggibile")
        if not isinstance(voci, list):  # R-624-2-M2: forma inattesa → errore dichiarato
            raise ElevenLabsTTSError(resp.status, "elenco voci ElevenLabs non leggibile")
    finally:
        conn.close()
    out = []
    for v in voci:
        if not isinstance(v, dict) or not isinstance(v.get("voice_id"), str):
            continue
        etichette = v.get("labels") if isinstance(v.get("labels"), dict) else {}
        out.append({
            "id": v["voice_id"],
            "nome": str(v.get("name") or "")[:80],
            "categoria": str(v.get("category") or "")[:40],
            "genere": str(etichette.get("gender") or "")[:40],
            "accento": str(etichette.get("accent") or "")[:40],
            "eta": str(etichette.get("age") or "")[:40],
            "descrizione": str(etichette.get("description") or v.get("description") or "")[:200],
        })
    return out


# ── V8b (chat M2): libreria condivisa di ElevenLabs (voci di altri, da aggiungere) ──
# ATTENZIONE: percorsi, filtri e campi scritti senza poter leggere la documentazione
# ufficiale (rete del cloud bloccata il 2026-11-02): DA VERIFICARE sul Mac. Qualunque
# risposta diversa diventa un errore dichiarato, mai un crash.

_SHARED_VOICES_PATH = "/v1/shared-voices"
_ADD_SHARED_PATH = "/v1/voices/add/{owner}/{voice_id}"


def list_shared_voices(
    api_key: str,
    filtri: Optional[dict] = None,
    *,
    _conn_factory: Optional[Callable[[], http.client.HTTPSConnection]] = None,
) -> list:
    """Voci della libreria condivisa (GET /v1/shared-voices con i filtri dati), ridotte a
    [{"id", "proprietario", "nome", "categoria", "genere", "accento", "eta",
      "descrizione", "anteprima"}]. Raises ElevenLabsTTSError / OSError."""
    import urllib.parse
    query = urllib.parse.urlencode({k: v for k, v in (filtri or {}).items() if v})
    conn = (
        _conn_factory()
        if _conn_factory is not None
        else http.client.HTTPSConnection(_ELEVENLABS_HOST, timeout=_TIMEOUT)
    )
    try:
        conn.request("GET", _SHARED_VOICES_PATH + (f"?{query}" if query else ""),
                     headers={"xi-api-key": api_key})
        try:
            resp = conn.getresponse()
            corpo = resp.read()
        except http.client.HTTPException as exc:  # R-752-2: come un errore di rete
            raise OSError(f"risposta rotta ({type(exc).__name__})") from exc
        if resp.status != 200:
            raise ElevenLabsTTSError(resp.status, f"ElevenLabs {resp.status}: "
                                                  f"{corpo.decode(errors='replace')[:300]}")
        try:
            voci = json.loads(corpo).get("voices")
        except (ValueError, AttributeError):
            raise ElevenLabsTTSError(resp.status, "libreria ElevenLabs non leggibile")
        if not isinstance(voci, list):
            raise ElevenLabsTTSError(resp.status, "libreria ElevenLabs non leggibile")
    finally:
        conn.close()
    out = []
    for v in voci:
        if not isinstance(v, dict) or not isinstance(v.get("voice_id"), str) \
                or not isinstance(v.get("public_owner_id"), str):
            continue
        anteprima = v.get("preview_url")
        out.append({
            "id": v["voice_id"],
            "proprietario": v["public_owner_id"],
            "nome": str(v.get("name") or "")[:80],
            "categoria": str(v.get("category") or "")[:40],
            "genere": str(v.get("gender") or "")[:40],
            "accento": str(v.get("accent") or "")[:40],
            "eta": str(v.get("age") or "")[:40],
            "descrizione": str(v.get("descriptive") or v.get("description") or "")[:200],
            "anteprima": anteprima if isinstance(anteprima, str) and anteprima.startswith("https://") else "",
        })
    return out


def add_shared_voice(
    api_key: str,
    owner: str,
    voice_id: str,
    new_name: str,
    *,
    _conn_factory: Optional[Callable[[], http.client.HTTPSConnection]] = None,
) -> str:
    """Aggiunge una voce della libreria all'account (POST /v1/voices/add/{owner}/{id}).
    Ritorna l'id della voce nell'account. Raises ElevenLabsTTSError / OSError.
    I parametri vanno validati dal chiamante (finiscono nel percorso)."""
    body = json.dumps({"new_name": new_name[:80]}).encode("utf-8")
    conn = (
        _conn_factory()
        if _conn_factory is not None
        else http.client.HTTPSConnection(_ELEVENLABS_HOST, timeout=_TIMEOUT)
    )
    try:
        conn.request("POST", _ADD_SHARED_PATH.format(owner=owner, voice_id=voice_id), body=body,
                     headers={"xi-api-key": api_key, "Content-Type": "application/json",
                              "Content-Length": str(len(body))})
        try:
            resp = conn.getresponse()
            corpo = resp.read()
        except http.client.HTTPException as exc:  # R-752-2: come un errore di rete
            raise OSError(f"risposta rotta ({type(exc).__name__})") from exc
        if resp.status != 200:
            raise ElevenLabsTTSError(resp.status, f"ElevenLabs {resp.status}: "
                                                  f"{corpo.decode(errors='replace')[:300]}")
        try:
            nuovo = json.loads(corpo).get("voice_id")
        except (ValueError, AttributeError):
            nuovo = None
        if not isinstance(nuovo, str):
            raise ElevenLabsTTSError(resp.status, "risposta all'aggiunta della voce non leggibile")
        return nuovo
    finally:
        conn.close()

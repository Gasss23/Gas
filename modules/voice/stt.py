"""
STT (Speech-to-Text) via Groq Whisper — FASE 3, Fetta 2.

Funzione pubblica: transcribe_audio()
Zero dipendenze esterne: usa esclusivamente stdlib (http.client, json, os, re).

Velocità (R8, 18 dic): la connessione HTTPS verso Groq resta aperta tra un turno e l'altro
e si riusa, una per thread, con lo stesso schema del TTS (modules/voice/tts.py).
GAS_STT_KEEPALIVE=0 la spegne (ogni trascrizione torna ad aprire una connessione nuova).
"""
from __future__ import annotations

import http.client
import json
import math
import os
import re
import select
import ssl
import threading
import time
from typing import Any, Callable, List, Optional, Tuple

_GROQ_HOST = "api.groq.com"
_GROQ_PATH = "/openai/v1/audio/transcriptions"
_GROQ_MODEL = "whisper-large-v3"
_TIMEOUT = 30

# V6 (chat M2, «capire meglio»): Whisper sa che si parla italiano e conosce le parole di Gas
# (il prompt è un aiuto al vocabolario, non un'istruzione), temperatura 0 = niente varianti
# creative. verbose_json dà per ogni segmento la probabilità di silenzio e la confidenza.
_LINGUA = "it"
_PROMPT_GAS = ("Conversazione in italiano con Gas, l'assistente dell'operatore. Parole "
               "frequenti: Gas, forte, lead, bozza, firma, contatto, rubrica, diario, memoria, "
               "funnel, marketing, Telegram, Claude, Groq, ElevenLabs, VPS, report, PR, merge.")
# Soglie della trascrizione incerta (sovrascrivibili via env per tararle sul Mac):
# confidenza media (avg_logprob pesato per durata) sotto il minimo, oppure probabilità
# di silenzio media sopra il massimo → «non ho capito, ripeti?» invece di rispondere a caso.
# R-611-1-M2: come in Whisper, il «silenzio» vale solo se ANCHE la confidenza è bassa
# (sotto _LOGPROB_SILENZIO): su large-v3 no_speech_prob è alto anche su un «sì» breve e
# chiaro, che deve passare.
_LOGPROB_MIN_DEFAULT = -1.0
_NO_SPEECH_MAX_DEFAULT = 0.8
_LOGPROB_SILENZIO = -0.5
# R-611-2-M2 / R-612-1-M2: sul silenzio Whisper può ripetere il prompt: una trascrizione
# che è un PEZZO CONTIGUO del prompt (almeno 4 parole, nello stesso ordine) non è
# l'operatore che parla. Le parole del prompt in un ordine diverso («Gas, forte, firma
# la bozza») sono un comando vero e passano.
_PROMPT_ECO_MIN_PAROLE = 4
# V-1 bot #318: un'eco CORTA del prompt (2-3 parole contigue, es. «Gas, forte, lead.») può
# essere anche un comando vero: si scarta solo se i segmenti dicono «quasi certo silenzio».
# R-614-1-M2: soglia sopra quella di un «Sì.» chiaro su large-v3 (no_speech ~0,85),
# tarabile con GAS_VOICE_STT_ECO_NO_SPEECH.
_PROMPT_ECO_CORTA_MIN_PAROLE = 2
_ECO_CORTA_NO_SPEECH_DEFAULT = 0.9
# Frasi che Whisper inventa sul silenzio o sul rumore (sottotitoli dei video su cui è
# stato addestrato): se la trascrizione le contiene, non è l'operatore che parla.
_ALLUCINAZIONI_PARTI = ("amara.org", "qtss", "sottotitoli creati", "sottotitoli a cura",
                        "sottotitoli e revisione")
_ALLUCINAZIONI_INTERE = ("grazie per la visione", "grazie per l'ascolto",
                         "iscriviti al canale", "grazie a tutti per la visione",
                         # Allucinazioni 10 nov (operatore via M1): su audio corto o debole
                         # (caso reale: 1,1 s → «Grazie.» → Gas: «Di niente, quando vuoi sono
                         # qui») Whisper scrive un ringraziamento da solo: non è una richiesta
                         "grazie", "grazie mille", "grazie a tutti", "grazie a voi",
                         "grazie per aver guardato", "grazie per l'attenzione",
                         "sottotitoli", "ciao a tutti", "ciao ciao a tutti",
                         # R-764-1-M2: le chiusure con «prossima» o «video» solo intere
                         "alla prossima", "grazie e alla prossima", "grazie a tutti e alla prossima",
                         "grazie per aver guardato il video", "grazie per la visione e alla prossima",
                         "grazie mille e alla prossima", "grazie mille a tutti e alla prossima")
# V-1 bot #369 su 8b11ba8: le parti note («sottotitoli a cura», «qtss»…) scartano solo una
# trascrizione CORTA; dentro una richiesta lunga («Gas, cerca chi ha fatto i sottotitoli a
# cura di Rai…») decidono le soglie di _motivo_incerta, che chiedono di ripetere
_PARTI_MAX_PAROLE = 8
# Filtro 2 (11 nov, operatore via M1: «zero risposte non richieste»; V-1 bot #369): le
# VARIANTI dei saluti di chiusura che Whisper inventa («Grazie, grazie.», «Grazie mille a
# tutti.», «Grazie a tutti e alla prossima.»). Una frase fatta SOLO di queste parole, con
# almeno un «grazie», è un'allucinazione. Basta una parola fuori elenco («Grazie Gas»,
# «Grazie, ora segna…») perché passi al cervello. «Ciao» da solo non è un'allucinazione
# tipica: resta una richiesta (solo «ciao a tutti» è nell'elenco delle frasi intere).
_SALUTI_ALLUCINATI = frozenset(("grazie",))
# R-764-1-M2: niente «prossimo/prossima», «ancora», «il», «video»: «Grazie, il prossimo.»
# e «Grazie, ancora.» nel seguito sono richieste vere di andare avanti
_PAROLE_DEI_SALUTI = _SALUTI_ALLUCINATI | frozenset((
    "ciao", "arrivederci", "buonanotte", "mille", "tante", "tutti", "tutte", "a", "voi", "e",
    "buona", "buon", "serata", "giornata", "notte", "per", "la", "l", "aver", "avete",
    "guardato", "seguito", "visione", "ascolto", "attenzione", "di", "cuore"))


# Velocità (R8, 18 dic, roadmap «risposta più rapida»): ogni turno apriva una connessione
# HTTPS nuova verso Groq (DNS + TCP + TLS, qualche centinaio di ms). Come nel TTS la
# connessione si tiene aperta e si riusa, una per thread (il server voce lavora in un solo
# thread, il bot Telegram in un thread suo). GAS_STT_KEEPALIVE=0 la spegne.
_conn_locale = threading.local()
# Errori che, su una connessione RIUSATA, vogliono dire «il server l'ha chiusa nel frattempo»:
# si riprova UNA volta con una connessione nuova, solo se l'errore arriva mentre si INVIA.
_CONN_CHIUSA = (http.client.RemoteDisconnected, http.client.CannotSendRequest,
                http.client.ResponseNotReady, BrokenPipeError, ConnectionResetError,
                ConnectionAbortedError,
                # V-1 bot #511: una connessione TLS riusata chiusa dal server durante l'invio
                # dà questi (non sono ConnectionError); la richiesta non è arrivata intera
                ssl.SSLEOFError, ssl.SSLZeroReturnError)
# Come nel TTS (R-765-2-M2): una connessione ferma da più di così si butta, perché una
# connessione persa in silenzio (Mac sospeso, Wi-Fi cambiato) farebbe aspettare tutto il
# timeout. Si guadagna quindi solo tra turni a meno di 20 s l'uno dall'altro.
_KEEPALIVE_INATTIVA_MAX_S = 20.0


def _keepalive_acceso() -> bool:
    return os.environ.get("GAS_STT_KEEPALIVE", "").strip().lower() not in (
        "0", "false", "no", "off")


def _chiudi_conn_locale() -> None:
    conn = getattr(_conn_locale, "conn", None)
    _conn_locale.conn = None
    if conn is not None:
        try:
            conn.close()
        except Exception:  # §9: chiudere non deve mai rompere la trascrizione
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


def _post_riusando(body: bytes, headers: dict) -> Tuple[int, bytes]:
    """POST verso Groq su una connessione tenuta aperta (una per thread). Stessa regola di
    sicurezza del TTS: si riprova UNA volta, con una connessione nuova, solo se quella
    RIUSATA risulta chiusa mentre si INVIA la richiesta; dopo l'invio un errore non si
    ripete mai (Groq potrebbe aver già trascritto e contato l'audio). Prima di riusarla si
    guarda se il server l'ha già chiusa (socket leggibile a riposo). Rischio residuo
    dichiarato: una chiusura che arriva proprio durante l'invio dà un errore invece di un
    tentativo. Ogni errore chiude la connessione. Gli errori risalgono come oggi senza
    riuso: quelli dell'invio così come sono, un HTTPException in risposta o lettura come
    OSError «risposta rotta (...)», gli OSError (timeout, rete) così come sono."""
    for tentativo in (1, 2):
        conn = getattr(_conn_locale, "conn", None)
        if conn is not None and (time.monotonic() - getattr(_conn_locale, "usata", 0.0)
                                 > _KEEPALIVE_INATTIVA_MAX_S):
            _chiudi_conn_locale()  # ferma da troppo, meglio una nuova
            conn = None
        if conn is not None and _conn_caduta(conn):
            _chiudi_conn_locale()  # chiusa dal server mentre era ferma
            conn = None
        riusata = conn is not None
        if conn is None:
            conn = http.client.HTTPSConnection(_GROQ_HOST, timeout=_TIMEOUT)
            _conn_locale.conn = conn
        try:
            conn.request("POST", _GROQ_PATH, body=body, headers=headers)
        except _CONN_CHIUSA:
            _chiudi_conn_locale()
            if riusata and tentativo == 1:
                continue  # la richiesta non è partita: un solo nuovo tentativo
            raise
        except BaseException:
            _chiudi_conn_locale()
            raise
        try:
            resp = conn.getresponse()
            dati = resp.read()  # da qui in poi niente nuovo tentativo
        except http.client.HTTPException as exc:  # audit 10 nov (B3), come senza riuso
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
    raise OSError("connessione verso Groq non disponibile")  # non raggiunto


class GroqSTTError(Exception):
    """Errore dall'API Groq Whisper (rete o risposta non 200)."""

    def __init__(self, status: int, message: str) -> None:
        super().__init__(message)
        self.status = status
        self.message = message


_PAROLA = re.compile(r"[a-zàèéìòù0-9]+")
_PAROLE_PROMPT = tuple(_PAROLA.findall(_PROMPT_GAS.lower()))


def _pezzo_del_prompt(parole: List[str]) -> bool:
    """True se `parole` compare tale e quale, contigua, dentro le parole del prompt."""
    n = len(parole)
    return any(list(_PAROLE_PROMPT[i:i + n]) == parole
               for i in range(len(_PAROLE_PROMPT) - n + 1))


class TrascrizioneIncerta(Exception):
    """V6: Groq ha risposto, ma la trascrizione è probabilmente sbagliata (bassa
    confidenza, silenzio, frase inventata da Whisper). `testo` è quello che ha sentito."""

    def __init__(self, testo: str, motivo: str) -> None:
        super().__init__(motivo)
        self.testo = testo
        self.motivo = motivo


class TrascrizioneAllucinata(TrascrizioneIncerta):
    """Allucinazioni 10 nov: la trascrizione è una frase che Whisper inventa sul silenzio
    o sul rumore («Grazie.», «Sottotitoli a cura di…», solo punteggiatura). Il server voce
    la scarta in SILENZIO (nessuna risposta, nessun turno), non chiede di ripetere.
    Sottoclasse di TrascrizioneIncerta: chi prende già quella (bot Telegram) la riceve come
    prima, ma con più casi (un vocale «Grazie» ora è «non ho capito», R-761-1-M2)."""


# V-1 bot #373: anche virgola, punto e virgola e due punti separano i pezzi da provare
# («Sottotitoli a cura di QTSS, grazie per la visione.»)
_FINE_FRASE_STT = re.compile(r"(?<=[.!?…,;:])\s+")
# V-1 bot #373: le chiusure lunghe (≥ 3 parole) che Whisper attacca ai crediti senza
# punteggiatura («Sottotitoli creati dalla comunità Amara.org grazie per la visione»)
_CHIUSURE_LUNGHE = tuple(" " + f for f in _ALLUCINAZIONI_INTERE if len(f.split()) >= 3)


def _frase_allucinata(norm: str) -> bool:
    """Una sola frase (già normalizzata) è un'allucinazione nota?"""
    if not _PAROLA.search(norm):
        return True  # «…», «.», solo punteggiatura o simboli: nessuna parola detta
    parole = _PAROLA.findall(norm)
    if any(p in norm for p in _ALLUCINAZIONI_PARTI):
        if len(parole) <= _PARTI_MAX_PAROLE:
            return True
        # V-1 bot #373: crediti seguiti da una chiusura lunga, anche senza punteggiatura
        if (" " + " ".join(parole)).endswith(_CHIUSURE_LUNGHE):  # R-774-2-M2: parola intera
            return True
    if norm.strip(" .!?…,;:-–—«»\"'\u201c\u201d\u2018") in _ALLUCINAZIONI_INTERE:
        return True
    # R-766-1-M2: frase intera anche con la punteggiatura interna («Grazie, e alla prossima!»)
    if " ".join(parole) in _ALLUCINAZIONI_INTERE:
        return True
    # filtro 2: le varianti dei saluti di chiusura
    return (any(p in _SALUTI_ALLUCINATI for p in parole)
            and all(p in _PAROLE_DEI_SALUTI for p in parole))


def allucinazione(testo: str) -> bool:
    """True se il testo trascritto è un'allucinazione nota di Whisper o non ha parole.
    R-767-1-M2: si guarda frase per frase; è un'allucinazione solo se lo è OGNI frase
    («Sottotitoli a cura di QTSS. Grazie a tutti per la visione.» sì; una richiesta vera
    con dentro una parte nota no)."""
    # R-761-3-M2: apostrofo tipografico come quello semplice
    norm = " ".join(testo.lower().replace("\u2019", "'").split())
    if _frase_allucinata(norm):
        return True
    frasi = [f for f in _FINE_FRASE_STT.split(norm) if f.strip()]
    return len(frasi) > 1 and all(_frase_allucinata(f) for f in frasi)


def _soglia_env(nome: str, default: float) -> float:
    try:
        v = float(os.environ.get(nome, "").strip() or default)
    except ValueError:
        return default
    return v if math.isfinite(v) else default  # R-611: «nan»/«inf» non spengono il controllo


def _motivo_incerta(testo: str, segmenti: Any) -> Optional[str]:
    """Perché la trascrizione è da scartare, o None se va bene. Senza segmenti (risposta
    senza dettagli) decide solo l'elenco delle frasi inventate."""
    norm = " ".join(testo.lower().split())
    if allucinazione(testo):
        return "frase tipica di Whisper sul silenzio"
    parole = _PAROLA.findall(norm)
    if len(parole) >= _PROMPT_ECO_MIN_PAROLE and _pezzo_del_prompt(parole):
        return "ripete il prompt di Whisper (silenzio)"
    if not isinstance(segmenti, list) or not segmenti:
        return None
    peso = logprob = no_speech = 0.0
    for seg in segmenti:
        if not isinstance(seg, dict):
            continue  # V-1 ve #318 (2ª verifica): segmento malformato saltato, contano gli altri
        try:
            durata = max(float(seg.get("end", 0)) - float(seg.get("start", 0)), 0.01)
            lp = float(seg["avg_logprob"])
            ns = float(seg["no_speech_prob"])
        except (KeyError, TypeError, ValueError):
            continue  # segmento senza i campi attesi: saltato (nessun segmento valido → None)
        if not all(math.isfinite(x) for x in (durata, lp, ns)):
            continue  # V-1 ve #318 / R-614-2-M2: segmento NaN/inf inutile, contano gli altri
        peso += durata
        logprob += lp * durata
        no_speech += ns * durata
    if peso <= 0:
        return None  # nessun segmento con dati validi: non si scarta a caso
    logprob /= peso
    no_speech /= peso
    if (_PROMPT_ECO_CORTA_MIN_PAROLE <= len(parole) < _PROMPT_ECO_MIN_PAROLE
            and _pezzo_del_prompt(parole)
            and no_speech > _soglia_env("GAS_VOICE_STT_ECO_NO_SPEECH", _ECO_CORTA_NO_SPEECH_DEFAULT)):
        return f"eco corta del prompt di Whisper (no_speech={no_speech:.2f})"
    if (no_speech > _soglia_env("GAS_VOICE_STT_NO_SPEECH_MAX", _NO_SPEECH_MAX_DEFAULT)
            and logprob < _LOGPROB_SILENZIO):
        return f"probabilmente silenzio o rumore (no_speech={no_speech:.2f})"
    if logprob < _soglia_env("GAS_VOICE_STT_LOGPROB_MIN", _LOGPROB_MIN_DEFAULT):
        return f"trascrizione poco sicura (avg_logprob={logprob:.2f})"
    return None


def _build_multipart(audio_bytes: bytes, filename: str) -> Tuple[bytes, str]:
    """Costruisce body multipart/form-data per l'endpoint Groq Whisper."""
    boundary = "GasSTTBoundary" + os.urandom(8).hex()

    def _text_field(name: str, value: str) -> bytes:
        return (
            f"--{boundary}\r\n"
            f'Content-Disposition: form-data; name="{name}"\r\n\r\n'
            f"{value}\r\n"
        ).encode()

    body = (
        f"--{boundary}\r\n"
        f'Content-Disposition: form-data; name="file"; filename="{filename}"\r\n'
        f"Content-Type: application/octet-stream\r\n\r\n"
    ).encode() + audio_bytes + b"\r\n"

    body += _text_field("model", _GROQ_MODEL)
    body += _text_field("response_format", "verbose_json")
    body += _text_field("language", _LINGUA)
    body += _text_field("temperature", "0")
    body += _text_field("prompt", _PROMPT_GAS)
    body += f"--{boundary}--\r\n".encode()

    return body, f"multipart/form-data; boundary={boundary}"


def _parse_multipart_file(raw: bytes, content_type: str) -> Tuple[bytes, str]:
    """Estrae (audio_bytes, filename) dal campo 'file' di un body multipart."""
    boundary = None
    for param in content_type.split(";"):
        param = param.strip()
        if param.lower().startswith("boundary="):
            boundary = param[len("boundary="):].strip().strip('"')
            break
    if not boundary:
        raise ValueError("boundary non trovato nel Content-Type multipart")

    sep = b"--" + boundary.encode()
    parts = raw.split(sep)

    for part in parts[1:]:
        stripped = part.strip()
        if stripped in (b"--", b""):
            continue
        if b"\r\n\r\n" not in part:
            continue
        headers_raw, body = part.split(b"\r\n\r\n", 1)
        if body.endswith(b"\r\n"):
            body = body[:-2]
        headers_str = headers_raw.decode(errors="replace")

        if 'name="file"' not in headers_str and "name=file" not in headers_str:
            continue

        filename = "audio.wav"
        m = re.search(r'filename="?([^";\r\n]+)"?', headers_str, re.IGNORECASE)
        if m:
            filename = m.group(1).strip()

        if not body:
            raise ValueError("campo 'file' nel multipart è vuoto")
        return body, filename

    raise ValueError("campo 'file' non trovato nel multipart")


def parse_audio_body(raw: bytes, content_type: str) -> Tuple[bytes, str]:
    """Estrae (audio_bytes, filename) dal body HTTP in ingresso.

    Supporta:
      - Content-Type: audio/*       → body = raw audio bytes
      - Content-Type: multipart/form-data → estrae il campo 'file'
    Solleva ValueError se il body è vuoto o malformato.
    """
    ct = content_type.split(";")[0].strip().lower()

    if ct.startswith("audio/"):
        if not raw:
            raise ValueError("body audio vuoto")
        ext = ct[len("audio/"):] or "wav"
        return raw, f"audio.{ext}"

    if ct == "multipart/form-data":
        if not raw:
            raise ValueError("body multipart vuoto")
        return _parse_multipart_file(raw, content_type)

    raise ValueError(f"Content-Type non supportato per STT: {content_type!r}")


def transcribe_audio(
    audio_bytes: bytes,
    filename: str,
    api_key: str,
    *,
    _conn_factory: Optional[Callable[[], http.client.HTTPSConnection]] = None,
) -> str:
    """Trascrive audio via Groq Whisper. Ritorna il testo trascritto.

    Raises:
        GroqSTTError:        se Groq risponde con status != 200, o (status 429, senza
                             chiamata) col tetto giornaliero delle trascrizioni raggiunto (R8)
        TrascrizioneIncerta: V6, testo probabilmente sbagliato (vedi _motivo_incerta)
        OSError:             in caso di errore di rete/timeout
    Non logga i byte audio né la chiave API.
    """
    from modules.voice import tetto  # R8: tetto giornaliero delle trascrizioni, spento di default
    if not tetto.consuma(tetto.STT, 1):
        raise GroqSTTError(429, tetto.MOTIVO_STT)
    body, multipart_ct = _build_multipart(audio_bytes, filename)
    headers = {
        "Authorization": f"Bearer {api_key}",
        "Content-Type": multipart_ct,
        "Content-Length": str(len(body)),
    }

    if _conn_factory is None and _keepalive_acceso():
        stato, resp_body = _post_riusando(body, headers)
        return _esito_groq(stato, resp_body)

    conn = _conn_factory() if _conn_factory is not None else http.client.HTTPSConnection(_GROQ_HOST, timeout=_TIMEOUT)
    try:
        conn.request("POST", _GROQ_PATH, body=body, headers=headers)
        try:
            resp = conn.getresponse()
            resp_body = resp.read()
        except http.client.HTTPException as exc:  # audit 10 nov (B3): IncompleteRead,
            # BadStatusLine… come un errore di rete, così il chiamante risponde al client
            raise OSError(f"risposta rotta ({type(exc).__name__})") from exc
        return _esito_groq(resp.status, resp_body)
    finally:
        conn.close()


def _esito_groq(status: int, resp_body: bytes) -> str:
    """Dalla risposta di Groq al testo trascritto, o all'errore (uguale con e senza riuso)."""
    if status == 200:
        try:
            data = json.loads(resp_body)
        except json.JSONDecodeError:
            raise GroqSTTError(status, f"risposta Groq non JSON: {resp_body[:100].decode(errors='replace')}")
        if not isinstance(data, dict):
            raise GroqSTTError(status, "risposta Groq non è un oggetto JSON")
        testo = (data.get("text") or "").strip()
        if testo and allucinazione(testo):
            raise TrascrizioneAllucinata(testo, "frase tipica di Whisper sul silenzio")
        motivo = _motivo_incerta(testo, data.get("segments")) if testo else None
        if motivo:
            raise TrascrizioneIncerta(testo, motivo)
        return testo
    msg = resp_body.decode(errors="replace")[:300]
    raise GroqSTTError(status, f"Groq {status}: {msg}")

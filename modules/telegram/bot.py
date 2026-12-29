"""
Bridge bot Telegram per GAS — Item 2 roadmap.

Uso:  gas telegram

Configurazione (env):
  TELEGRAM_BOT_TOKEN   — obbligatorio: token del bot (da @BotFather)
  TELEGRAM_ALLOWED_IDS — obbligatorio: chat_id autorizzati, separati da virgola
                         (es. "123456789,987654321"). Senza questa lista nessun
                         messaggio viene elaborato (fail-closed by design).
  GAS_TELEGRAM_VOCALI_ORA — vocali trascritti al massimo in un'ora (default 30)
  GAS_TELEGRAM_VOCE    — 0/false/off/no: dopo un vocale la risposta resta solo in
                         testo (default: anche a voce, con ELEVENLABS_API_KEY)

Sicurezza:
  - Whitelist esplicita: messaggi da ID non in lista vengono silenziosamente
    ignorati (nessuna risposta = nessun fingerprint del bot).
  - Zero apertura di rete IN INGRESSO: solo long-polling outbound (getUpdates).
  - Un GasKernel condiviso per tutti gli ID autorizzati (storia condivisa):
    adatto all'uso personale single-user. Multi-user isolation richiede estensione.

Dipendenze: zero nuove — usa solo urllib.request (stdlib Python).
Fail-safe §9: nessun crash nel loop, errori → log + continuazione.
"""
from __future__ import annotations

import json
import logging
from concurrent.futures import ThreadPoolExecutor
import os
import re
import signal
import subprocess
import sys
import threading
import time
import unicodedata
import urllib.error
import urllib.request
from pathlib import Path
from typing import Any, Dict, List, Optional, Set, Tuple

log = logging.getLogger(__name__)

_TELEGRAM_API = "https://api.telegram.org/bot"
# Limite Telegram del testo di sendMessage, contato in unità UTF-16
# (un'emoji fuori dal BMP vale 2). Read-back oltre il limite → niente invio.
TELEGRAM_MAX_CHARS: int = 4096
# C4b-2: callback_data dei bottoni di firma = "ok:<uuid>" / "no:<uuid>" (39 byte,
# limite Telegram 64). Solo UUID canonico minuscolo, come lo genera la coda.
# Da usare SOLO con fullmatch (R-c4b2-4: `$` accetterebbe un "\n" finale).
_CALLBACK_RE = re.compile(
    r"(ok|no):([0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12})")
# Quanta parte dell'output di un'azione approvata torna all'operatore (UTF-16).
ESITO_OUTPUT_MAX: int = 1500
# Voce via Telegram, fetta 1 (R8, opzione B dell'operatore, 7 nov 2026): un messaggio
# vocale della chat autorizzata si trascrive (Groq Whisper, come la voce di casa) e va a
# Gas come testo; la risposta è in testo, con la trascrizione in cima. Tetti PRIMA del
# download: niente costi né audio a Groq per vocali troppo lunghi o grandi.
VOCALE_MAX_S: int = 60
VOCALE_MAX_BYTES: int = 2_000_000
VOCALE_TIMEOUT_S: int = 30
# V-1 ve #355: tempi più corti per sintesi e invio della voce (gira nel thread della voce,
# _consegna_voce): una voce lenta non trattiene a lungo quelle dopo.
VOCE_TIMEOUT_S: int = 15
# R-711-3: tetto ai vocali trascritti in un'ora (come GAS_VOICE_MAX_TURNI_ORA della voce di
# casa): oltre, niente download né Groq. GAS_TELEGRAM_VOCALI_ORA, default 30.
VOCALI_ORA_PREDEFINITO: int = 30
# Fetta 2 (decisione dell'operatore del 9 nov 2026): la risposta anche a voce, SOLO quando
# l'operatore ha mandato un vocale. GAS_TELEGRAM_VOCE=0 la spegne (resta il testo).
_SPENTO = ("0", "false", "off", "no")
_vocali_recenti: List[float] = []


# ─────────────────────────────────────────── infra HTTP ──

# Roadmap §5.5 «avvisi di rete del bot a riposo»: con la rete giù il giro di getUpdates
# riprova ogni pochi secondi e ogni tentativo scriveva un WARNING. Un filtro sul registro
# del bot (né `_tg_post` né il thread della voce cambiano) tace le ripetizioni degli avvisi
# di rete e dei guasti del server (HTTP 5xx) di getUpdates: lo stesso avviso si scrive una
# volta, poi al massimo una ogni AVVISO_RETE_INTERVALLO_S col numero di quelli taciuti.
# Quando getUpdates risponde di nuovo, il giro scrive una riga (WARNING: il registro di Gas
# scrive da WARNING in su). Gli HTTP 4xx (token sbagliato, 409 con un altro bot acceso) e
# gli altri metodi restano scritti ogni volta. Scelta voluta (verifica esterna #474 V-4):
# anche i timeout di getUpdates si tacciono, perché il long-poll chiede 60 s a Telegram e
# aspetta 70 s, quindi un timeout è rete che non risponde, come gli altri avvisi.
AVVISO_RETE_INTERVALLO_S = 600
AVVISI_RETE_MAX = 50  # tetto degli avvisi ricordati, se il testo dell'errore cambia sempre
_avvisi_rete: Dict[str, List[float]] = {}  # avviso → [ora dell'ultimo scritto, taciuti]
# tentativi degli avvisi tolti al tetto, per il totale di `_rete_tornata`. Una lista di un
# elemento e non un intero: niente «global» nel modulo del bot (T78p, R-730-2).
_avvisi_rete_persi: List[int] = [0]
_avvisi_rete_lock = threading.Lock()
# Verifica esterna #478 V-2: se il filtro sbaglia lo si scrive UNA volta, su un registro
# figlio (i filtri di `log` non valgono per i record dei figli: niente giro su se stesso).
_log_filtro_rete = logging.getLogger(__name__ + ".filtro_rete")
_filtro_rete_rotto_detto: List[bool] = [False]


def _ora_rete() -> float:
    return time.monotonic()


def _avviso_di_rete_a_riposo(record: logging.LogRecord) -> bool:
    """Vero per gli avvisi di `_tg_post` su getUpdates per rete giù o server in guasto."""
    args = record.args if isinstance(record.args, tuple) else ()
    if not args or args[0] != "getUpdates":
        return False
    if record.msg in ("Telegram %s URLError: %s", "Telegram %s errore: %s"):
        return True
    return (record.msg == "Telegram %s HTTP %d: %s" and len(args) > 1
            and isinstance(args[1], int) and args[1] >= 500)


class _FiltroRete(logging.Filter):
    def filter(self, record: logging.LogRecord) -> bool:
        try:  # §9 (cosmetica #967): se il filtro sbaglia, l'avviso passa com'è
            return self._filtra(record)
        except Exception as e:
            try:
                if not _filtro_rete_rotto_detto[0]:
                    _filtro_rete_rotto_detto[0] = True
                    _log_filtro_rete.warning("Filtro degli avvisi di rete in errore (%s: %s): "
                                             "questo avviso passa senza filtro, gli altri errori del filtro "
                                             "non si scrivono più",
                                             type(e).__name__, e)
            except Exception:
                pass
            return True

    def _filtra(self, record: logging.LogRecord) -> bool:
        if not _avviso_di_rete_a_riposo(record):
            return True
        testo = record.getMessage()
        with _avvisi_rete_lock:
            adesso = _ora_rete()
            voce = _avvisi_rete.get(testo)
            if voce is not None and adesso - voce[0] < AVVISO_RETE_INTERVALLO_S:
                voce[1] += 1
                return False
            taciuti = int(voce[1]) if voce else 0
            if voce is not None:
                # Bot su eb3d8bb2 (#479) V-1: la voce scaduta riparte da zero e i suoi
                # tentativi di prima (lo scritto più i taciuti) vanno nel totale di `_rete_tornata`.
                _avvisi_rete_persi[0] += 1 + taciuti
            elif len(_avvisi_rete) >= AVVISI_RETE_MAX:
                # Verifica esterna #474 V-2, bot su 28c7129e (#478) V-2 e verifica esterna
                # #479 V-1 (su 703db7fe): si toglie UN avviso.
                # Prima uno con l'intervallo scaduto e senza taciuti: non tace più niente e
                # non ha conteggi. Se non c'è, quello scritto da più tempo, e i suoi tentativi
                # passano nel totale di `_rete_tornata`: si perde solo il suo «(altre N
                # volte)», mai il conteggio complessivo. Così gli avvisi nuovi non si danno il
                # cambio sull'ultimo posto (due errori alternati si scrivono una volta sola).
                scaduti = [k for k, v in _avvisi_rete.items()
                           if not v[1] and adesso - v[0] >= AVVISO_RETE_INTERVALLO_S]
                via = min(scaduti or _avvisi_rete, key=lambda k: _avvisi_rete[k][0])
                _avvisi_rete_persi[0] += 1 + int(_avvisi_rete.pop(via)[1])
            _avvisi_rete[testo] = [adesso, 0]
        if taciuti:
            record.msg = record.msg + " (lo stesso avviso altre %d volte, taciute)"
            record.args = tuple(record.args) + (taciuti,)
        return True


log.addFilter(_FiltroRete())


def _rete_tornata() -> None:
    """getUpdates ha risposto: se c'erano avvisi di rete aperti, una riga e via."""
    with _avvisi_rete_lock:
        tentativi = sum(1 + int(v[1]) for v in _avvisi_rete.values()) + _avvisi_rete_persi[0]
        _avvisi_rete.clear()
        _avvisi_rete_persi[0] = 0
    if tentativi:
        log.warning("Telegram getUpdates di nuovo raggiungibile (tentativi falliti prima: "
                    "almeno %d)", tentativi)


def _tg_post(base_url: str, method: str, payload: Optional[Dict[str, Any]] = None,
             timeout: int = 70) -> Optional[Dict[str, Any]]:
    """HTTP POST minimalista all'API Telegram via urllib (stdlib). Fail-safe §9:
    errori di rete o HTTP → None, mai eccezione propagata."""
    url = f"{base_url}/{method}"
    body = json.dumps(payload or {}).encode("utf-8")
    req = urllib.request.Request(
        url, data=body, headers={"Content-Type": "application/json"})
    try:
        with urllib.request.urlopen(req, timeout=timeout) as r:
            return json.load(r)
    except urllib.error.HTTPError as e:
        log.warning("Telegram %s HTTP %d: %s", method, e.code, e.reason)
        return None
    except urllib.error.URLError as e:
        log.warning("Telegram %s URLError: %s", method, e.reason)
        return None
    except Exception as e:
        log.warning("Telegram %s errore: %s", method, e)
        return None


def _send_text(base_url: str, chat_id: int, text: str) -> None:
    """Invia un messaggio testuale. Tronca a 4096 char (limite Telegram)."""
    if len(text) > 4096:
        text = text[:4090] + "\n…[troncato]"
    _tg_post(base_url, "sendMessage", {"chat_id": chat_id, "text": text})


def _send_typing(base_url: str, chat_id: int) -> None:
    """Mostra l'indicatore 'sta scrivendo…' in Telegram (nessun messaggio)."""
    _tg_post(base_url, "sendChatAction", {"chat_id": chat_id, "action": "typing"})


def _scarica_vocale(base_url: str, file_id: str) -> Optional[bytes]:
    """getFile + download del file del vocale, al massimo VOCALE_MAX_BYTES. None su
    qualunque errore o file troppo grande (fail-safe §9). Il token sta nell'URL di
    Telegram: non si scrive mai nel log."""
    info = _tg_post(base_url, "getFile", {"file_id": file_id}, timeout=VOCALE_TIMEOUT_S)
    risultato = (info or {}).get("result") if isinstance(info, dict) else None
    percorso = (risultato or {}).get("file_path") if isinstance(risultato, dict) else None
    if not isinstance(percorso, str) or not percorso or ".." in percorso:
        log.warning("vocale: getFile senza percorso valido")
        return None
    dimensione = risultato.get("file_size")
    if isinstance(dimensione, int) and dimensione > VOCALE_MAX_BYTES:
        log.warning("vocale: file troppo grande (%d byte)", dimensione)
        return None
    url = base_url.replace("/bot", "/file/bot", 1) + "/" + percorso
    try:
        with urllib.request.urlopen(url, timeout=VOCALE_TIMEOUT_S) as r:
            dati = r.read(VOCALE_MAX_BYTES + 1)
    except Exception as e:
        log.warning("vocale: download non riuscito (%s)", type(e).__name__)
        return None
    if len(dati) > VOCALE_MAX_BYTES:
        log.warning("vocale: file oltre %d byte", VOCALE_MAX_BYTES)
        return None
    return dati or None


def _vocali_ora() -> int:
    try:
        n = int(os.environ.get("GAS_TELEGRAM_VOCALI_ORA") or VOCALI_ORA_PREDEFINITO)
    except ValueError:
        log.warning("GAS_TELEGRAM_VOCALI_ORA non numerica: uso %d", VOCALI_ORA_PREDEFINITO)
        return VOCALI_ORA_PREDEFINITO
    return n if n > 0 else VOCALI_ORA_PREDEFINITO


def _posto_per_un_vocale() -> bool:
    """R-711-3: al massimo GAS_TELEGRAM_VOCALI_ORA vocali trascritti nell'ultima ora (il
    bot gira in un solo thread). True = c'è posto, e il vocale si conta subito."""
    adesso = time.monotonic()
    _vocali_recenti[:] = [t for t in _vocali_recenti if adesso - t < 3600]
    tetto = _vocali_ora()
    if len(_vocali_recenti) >= tetto:
        log.warning("vocale: tetto di %d vocali all'ora raggiunto", tetto)
        return False
    _vocali_recenti.append(adesso)
    return True


def testo_da_vocale(base_url: str, vocale: Any) -> Tuple[Optional[str], str]:
    """(testo trascritto, "") oppure (None, messaggio da mandare all'operatore). Tetti
    di durata e dimensione letti dal messaggio PRIMA del download. Mai eccezioni (§9)."""
    try:
        from modules.voice.stt import GroqSTTError, TrascrizioneIncerta, transcribe_audio
    except Exception as e:  # V-1 bot #353: l'operatore lo sa invece di non ricevere nulla
        log.warning("vocale: trascrizione non caricata (%s)", type(e).__name__)
        return None, "✗ Errore interno: non posso trascrivere i vocali."
    if not isinstance(vocale, dict) or not isinstance(vocale.get("file_id"), str):
        return None, "✗ Vocale non leggibile."
    durata = vocale.get("duration")
    if not isinstance(durata, int) or isinstance(durata, bool):
        return None, "✗ Vocale senza durata: non lo trascrivo."  # R-711-2
    if durata > VOCALE_MAX_S:
        return None, f"✗ Vocale troppo lungo: al massimo {VOCALE_MAX_S} secondi."
    dimensione = vocale.get("file_size")
    if isinstance(dimensione, int) and dimensione > VOCALE_MAX_BYTES:
        return None, "✗ Vocale troppo grande."
    chiave = os.environ.get("GROQ_API_KEY", "").strip()
    if not chiave:
        return None, "✗ Trascrizione non disponibile: manca GROQ_API_KEY."
    if not _posto_per_un_vocale():
        return None, "✗ Troppi vocali nell'ultima ora: riprova più tardi o scrivi."
    audio = _scarica_vocale(base_url, vocale["file_id"])
    if audio is None:
        return None, "✗ Non riesco a scaricare il vocale da Telegram."
    try:
        testo = transcribe_audio(audio, "vocale.ogg", chiave)
    except TrascrizioneIncerta as e:
        log.info("vocale: trascrizione scartata (%s)", e.motivo)  # mai il parlato nel log
        return None, "Non ho capito bene il vocale: puoi ripeterlo o scriverlo?"
    except GroqSTTError as e:
        log.warning("vocale: Groq ha risposto %s", e.status)
        return None, "✗ Trascrizione non riuscita (Groq)."
    except Exception as e:
        log.warning("vocale: trascrizione non riuscita (%s)", type(e).__name__)
        return None, "✗ Trascrizione non riuscita."
    if not testo.strip():
        return None, "Nel vocale non ho sentito parole."
    return testo.strip(), ""


def parse_allowed_ids(raw: str) -> Tuple[Set[int], List[str]]:
    """TELEGRAM_ALLOWED_IDS → (ID interi validi, chunk scartati perché non interi)."""
    allowed: Set[int] = set()
    scartati: List[str] = []
    for chunk in (raw or "").split(","):
        chunk = chunk.strip()
        if not chunk:
            continue
        try:
            allowed.add(int(chunk))
        except ValueError:
            scartati.append(chunk)
    return allowed, scartati


# ─────────────────────────────────── read-back approvazioni (C4b-1/2) ──
# Testo semplice SENZA parse_mode: Markdown/HTML nel testo di terzi potrebbe
# nascondere contenuto. Bottoni Approva/Rifiuta dal C4b-2.

def lunghezza_telegram(text: str) -> int:
    """Lunghezza come la conta Telegram (unità UTF-16)."""
    return len(text.encode("utf-16-le")) // 2


def componi_read_back(approval: Dict[str, Any]) -> str:
    """Testo del read-back di una richiesta 'pending' (riga di approvals).
    `tool_args_json` INTEGRALE, mai troncato (§4c). Audit 2026-11-10 B3: passa da
    `rendi_visibili` (solo la vista: hash e argomenti eseguiti non cambiano), così
    U+2028 o controlli bidi crudi nel JSON del modello non fingono righe del messaggio."""
    scad = time.strftime("%Y-%m-%d %H:%M:%S %Z", time.localtime(approval["ts_expiry"]))
    return (
        "GAS chiede la tua firma\n\n"
        f"Azione: {approval['azione_leggibile']}\n"
        f"Tool: {approval['tool_name']}\n\n"
        "ARGOMENTI (testo grezzo, può contenere testo di terzi):\n"
        f"{rendi_visibili(approval['tool_args_json'])}\n\n"
        f"ID approvazione: {approval['id']}\n"
        f"Scadenza: {scad}\n\n"
        "Nessuna azione verrà eseguita senza la tua firma: "
        "usa i bottoni Approva / Rifiuta qui sotto."
    )


# R-263-1: riempitivi Hangul (categoria Lo) che si vedono come spazio vuoto.
_INVISIBILI_EXTRA = frozenset({0x115F, 0x1160, 0x3164, 0xFFA0,
                                0x034F, 0x2800,  # R-264-2: CGJ, braille vuoto
                                0x17B4, 0x17B5, 0x0338, 0xFFFC})  # V-2 verifica esterna #180


def rendi_visibili(testo: str, a_capo: bool = True) -> str:
    """Caratteri invisibili o di controllo (\\r, BOM, larghezza zero, bidi, separatori
    di riga Unicode, C0/C1) resi come <U+XXXX>; \\n e \\t restano (review #262:
    righe diverse non devono sembrare uguali, un nome non deve falsare il messaggio).
    a_capo=False (V-6 verifica esterna #180, per i NOMI di file): anche \\n e \\t
    diventano <U+000A>/<U+0009>, così un nome non può aggiungere righe al messaggio."""
    out = []
    for ch in testo:
        if ch in "\n\t" and a_capo:
            out.append(ch)
        elif (unicodedata.category(ch) in ("Cc", "Cf", "Zl", "Zp", "Co", "Cs", "Cn")
              or (unicodedata.category(ch) == "Zs" and ch != " ")  # R-263-1: NBSP & c.
              or ord(ch) in _INVISIBILI_EXTRA
              or 0xFE00 <= ord(ch) <= 0xFE0F or 0xE0100 <= ord(ch) <= 0xE01EF):
            out.append(f"<U+{ord(ch):04X}>")
        else:
            out.append(ch)
    return "".join(out)


def tronca_visibile(testo: Any, n: int) -> str:
    """rendi_visibili su una riga e taglio a `n` caratteri con «…», senza spezzare
    una sequenza «<U+XXXX>» (al massimo 10 caratteri): il «<» si cerca SOLO in coda
    (R-383-1: un «<» letterale prima non deve cancellare il resto del valore)."""
    t = rendi_visibili(str(testo), a_capo=False)
    if len(t) <= n:
        return t
    t = t[:n]
    k = t.rfind("<", max(0, len(t) - 10))
    if k != -1 and ">" not in t[k:]:
        t = t[:k]
    return t + "…"


def tronca_visibile_coda(testo: Any, n: int) -> str:
    """Come tronca_visibile ma tiene la CODA (V-1 bot #230: in un percorso lungo deve
    restare visibile il nome del file): «…» + ultimi n caratteri, senza iniziare a
    metà di una sequenza «<U+XXXX>» (cercata solo nei primi 10 caratteri)."""
    t = rendi_visibili(str(testo), a_capo=False)
    if len(t) <= n:
        return t
    if n <= 0:  # R-388-2: t[-0:] prenderebbe tutto
        return "…"
    t = t[-n:]
    k = t.find(">", 0, 10)
    if k != -1 and "<" not in t[:k]:
        t = t[k + 1:]
    return "…" + t


def _blocco_modello(testo: str) -> str:
    """Testo del modello rientrato con "│ " su ogni riga: non può imitare le
    intestazioni del messaggio (review #262), invisibili resi visibili."""
    return "\n".join("│ " + r for r in rendi_visibili(testo).split("\n"))


def componi_read_back_codice(approval: Dict[str, Any], diff: str) -> str:
    """Read-back di un write_file di LIVELLO 2 (schema 1A: file delicato). Al posto
    del contenuto integrale mostra il DIFF REALE generato dal kernel rispetto al file
    attuale, la cui impronta (base) e il percorso RISOLTO sono negli argomenti firmati:
    se il file cambia prima dell'esecuzione la scrittura viene rifiutata, quindi il
    diff è esattamente ciò che verrà applicato. Ordine (review #262): prima il file
    vero e il diff, poi pro e contro (testo del modello, rientrato, non verificato).
    Tutti gli argomenti ammessi sono mostrati (il kernel rifiuta chiavi extra)."""
    args = json.loads(approval["tool_args_json"])
    scad = time.strftime("%Y-%m-%d %H:%M:%S %Z", time.localtime(approval["ts_expiry"]))
    base = str(args.get("_base_sha256", ""))
    stato_base = ("file NUOVO (oggi non esiste)" if base == "assente"
                  else f"modifica del file attuale (impronta {base[:12]}…)")
    nome = rendi_visibili(str(args["relative_path"]), a_capo=False)
    reale = rendi_visibili(str(args.get("_file_reale", "")), a_capo=False)
    via = f" (chiesto come «{nome}»)" if nome != reale else ""
    return (
        "GAS chiede la tua firma — FILE DELICATO (codice/configurazione)\n\n"
        f"File: {reale}{via}\n"
        f"Tipo: {stato_base}. Se il file cambia prima della firma, la modifica NON "
        "viene applicata.\n\n"
        "DIFF REALE (calcolato da Gas sul file, righe - tolte, + aggiunte):\n"
        f"{diff}\n"
        "PRO (scritti dal modello, non verificati):\n"
        f"{_blocco_modello(str(args['pro']))}\n\n"
        "CONTRO (scritti dal modello, non verificati):\n"
        f"{_blocco_modello(str(args['contro']))}\n\n"
        f"ID approvazione: {approval['id']}\n"
        f"Scadenza: {scad}\n\n"
        "Nessuna modifica verrà applicata senza la tua firma: "
        "usa i bottoni Approva / Rifiuta qui sotto."
    )


def bottoni_firma(approval_id: str) -> Dict[str, Any]:
    """Tastiera inline [✅ Approva] [❌ Rifiuta] per una richiesta (§4b passo 3)."""
    return {"inline_keyboard": [[
        {"text": "✅ Approva", "callback_data": f"ok:{approval_id}"},
        {"text": "❌ Rifiuta", "callback_data": f"no:{approval_id}"},
    ]]}


# R-c4b1-3: invio a tutti i destinatari IN PARALLELO, così il turno che chiede una
# firma resta fermo al massimo ~15 s in tutto (non 15 s per destinatario).
INVIO_TIMEOUT_SECS = 15
_INVIO_MAX_THREAD = 8


def _invia_a_tutti(base_url: str, ids: Set[int], payload: Dict[str, Any],
                   etichetta: str) -> int:
    """sendMessage di `payload` (+ chat_id) a ogni ID, in parallelo. Ritorna quanti
    l'hanno ricevuto (risposta ok=True). Un destinatario che fallisce o solleva
    conta come non consegnato; il dettaglio va solo nel log (niente token)."""
    def _uno(chat_id: int) -> bool:
        try:
            resp = _tg_post(base_url, "sendMessage", {"chat_id": chat_id, **payload},
                            timeout=INVIO_TIMEOUT_SECS)
            return isinstance(resp, dict) and resp.get("ok") is True
        except Exception as e:
            log.warning("%s: errore di invio a chat_id %d: %s", etichetta, chat_id,
                        type(e).__name__)
            return False

    ordinati = sorted(ids)
    with ThreadPoolExecutor(max_workers=max(1, min(len(ordinati), _INVIO_MAX_THREAD))) as ex:
        esiti = list(ex.map(_uno, ordinati))
    for chat_id, ok in zip(ordinati, esiti):
        if not ok:
            log.warning("%s: invio a chat_id %d fallito", etichetta, chat_id)
    return sum(esiti)


def invia_read_back(text: str, approval_id: Optional[str] = None) -> Tuple[bool, str]:
    """Invia `text` (senza parse_mode, senza anteprima link) con i bottoni di firma
    di `approval_id` a ogni ID in TELEGRAM_ALLOWED_IDS. Senza un ID valido niente
    invio: una richiesta senza bottoni non sarebbe firmabile (fail-closed).
    (True, '') se ALMENO un destinatario l'ha ricevuto (risposta ok=True);
    altrimenti (False, motivo). Mai troncamento: testo oltre TELEGRAM_MAX_CHARS
    → (False, ...) senza invio. Fail-safe §9: nessuna eccezione propagata."""
    try:
        token = os.environ.get("TELEGRAM_BOT_TOKEN", "").strip()
        if not token:
            return False, "TELEGRAM_BOT_TOKEN mancante"
        allowed, _ = parse_allowed_ids(os.environ.get("TELEGRAM_ALLOWED_IDS", ""))
        if not allowed:
            return False, "TELEGRAM_ALLOWED_IDS mancante o senza ID validi"
        if lunghezza_telegram(text) > TELEGRAM_MAX_CHARS:
            return False, "testo oltre il limite Telegram"
        if not isinstance(approval_id, str) or not _CALLBACK_RE.fullmatch(f"ok:{approval_id}"):
            return False, "ID approvazione non valido"
        base_url = f"{_TELEGRAM_API}{token}"
        consegnati = _invia_a_tutti(base_url, allowed,
                                    {"text": text,
                                     # R-c4b1-2: niente anteprima: un URL di terzi negli
                                     # args non deve diventare una card nel messaggio.
                                     "link_preview_options": {"is_disabled": True},
                                     "reply_markup": bottoni_firma(approval_id)},
                                    "read-back")
        if consegnati == 0:
            return False, "invio fallito verso tutti i destinatari"
        return True, ""
    except Exception as e:
        # Il dettaglio resta nella scatola nera: non torna al chiamante (può
        # contenere l'URL dell'API, cioè il token).
        log.warning("read-back: errore di invio: %s", e)
        return False, "errore di invio"


def invia_notifica(text: str, solo: Optional[int] = None, codice_da: Optional[int] = None) -> Tuple[bool, str]:
    """Messaggio solo informativo (niente bottoni, niente parse_mode, niente
    anteprima dei link) a ogni ID in TELEGRAM_ALLOWED_IDS, oppure soltanto a
    `solo`, che deve essere uno di quelli. Dal carattere `codice_da` in poi il testo si vede come
    codice: è testo di altri, e lì i nomi di siti non diventano link. Usato dal giro
    notturno per il riepilogo del mattino (FASE 4.5 fetta 2). Stesse regole di
    invia_read_back: (True, '') se almeno un destinatario l'ha ricevuto,
    altrimenti (False, motivo); oltre TELEGRAM_MAX_CHARS niente invio.
    Fail-safe §9: nessuna eccezione propagata."""
    try:
        token = os.environ.get("TELEGRAM_BOT_TOKEN", "").strip()
        if not token:
            return False, "TELEGRAM_BOT_TOKEN mancante"
        allowed, _ = parse_allowed_ids(os.environ.get("TELEGRAM_ALLOWED_IDS", ""))
        if not allowed:
            return False, "TELEGRAM_ALLOWED_IDS mancante o senza ID validi"
        if solo is not None and solo not in allowed:
            return False, "destinatario non ammesso"
        if lunghezza_telegram(text) > TELEGRAM_MAX_CHARS:
            return False, "testo oltre il limite Telegram"
        base_url = f"{_TELEGRAM_API}{token}"
        corpo: Dict[str, Any] = {"text": text, "link_preview_options": {"is_disabled": True}}
        if codice_da is not None:
            corpo["entities"] = [{"type": "pre", "offset": lunghezza_telegram(text[:codice_da]),
                                  "length": lunghezza_telegram(text[codice_da:])}]
        consegnati = _invia_a_tutti(base_url, allowed if solo is None else {solo}, corpo, "notifica")
        if consegnati == 0:
            return False, "invio fallito verso tutti i destinatari"
        return True, ""
    except Exception as e:
        # Come in invia_read_back: il dettaglio può contenere l'URL con il token.
        log.warning("notifica: errore di invio: %s", e)
        return False, "errore di invio"


MAX_SCADUTE_ELENCATE = 10


def componi_avviso_scadute(righe: List[Dict[str, Any]]) -> str:
    """C5: testo dell'avviso «richieste di firma scadute» (solo informativo). Le
    azioni sono rese visibili su una riga e troncate; al massimo
    MAX_SCADUTE_ELENCATE voci, le altre contate."""
    testo = [f"⌛ {len(righe)} richiesta/e di firma scaduta/e senza risposta: "
             "NON eseguite. Se servono, Gas deve richiederle."]
    for r in righe[:MAX_SCADUTE_ELENCATE]:
        azione = tronca_visibile(r.get("azione_leggibile") or "", 120)
        tool = tronca_visibile(r.get("tool_name") or "", 60)
        testo.append(f"- {azione} ({tool}) — ID {str(r.get('id') or '')[:8]}")
    if len(righe) > MAX_SCADUTE_ELENCATE:
        testo.append(f"… e altre {len(righe) - MAX_SCADUTE_ELENCATE}.")
    return "\n".join(testo)


def avvisa_firme_scadute(memory: Any) -> int:
    """C5: chiude le richieste di firma scadute (memory.scadi_approvazioni) e ne avvisa
    l'operatore su Telegram una volta sola. Ritorna quante ne ha chiuse. Fail-safe §9:
    nessuna eccezione propagata; invio fallito → warning (le righe restano chiuse:
    l'avviso non si ripete, il conteggio resta in gas doctor e nel diario delle firme)."""
    try:
        if memory is None:
            return 0
        righe = memory.scadi_approvazioni()
        if not righe:
            return 0
        inviato, motivo = invia_notifica(componi_avviso_scadute(righe))
        if not inviato:
            log.warning("firme scadute: avviso non inviato (%s)", motivo)
        return len(righe)
    except Exception as e:
        log.warning("firme scadute: controllo fallito: %s", e)
        return 0


MAX_PROMEMORIA_GIRO = 10


def componi_promemoria(r: Dict[str, Any], nome_cliente: Optional[str]) -> str:
    """Testo del promemoria del CRM (solo informativo). Il testo è dell'operatore, ma
    passa da rendi_visibili come ogni testo salvato; R-840-6: tagliato, così il messaggio
    sta SEMPRE nel limite di Telegram (un promemoria troppo lungo bloccherebbe la coda)."""
    testo = rendi_visibili(str(r.get("testo") or ""))  # gli a capo del promemoria restano
    if len(testo) > 1500:
        testo = testo[:1500]
        k = testo.rfind("<", max(0, len(testo) - 10))  # niente «<U+XX» spezzati
        if k != -1 and ">" not in testo[k:]:
            testo = testo[:k]
        testo += "…"
    righe = [f"⏰ Promemoria #{r.get('id')} (per il {tronca_visibile(r.get('quando') or '', 20)})",
             testo]
    if nome_cliente:
        righe.append(f"Cliente: {tronca_visibile(nome_cliente, 120)} (#{r.get('cliente_id')})")
    return "\n".join(righe)


def invia_promemoria_crm(kernel: Any) -> int:
    """Promemoria del CRM arrivati all'ora (decisione 18 del 23-11): ognuno è segnato come
    mandato PRIMA dell'invio (mai due volte) e, se l'invio fallisce, rimesso in coda per
    il giro dopo. Ritorna quanti ne ha mandati. Fail-safe §9: mai eccezioni."""
    try:
        apri = getattr(kernel, "crm_store", None)
        st = apri() if callable(apri) else None
        if st is None:
            return 0
        inviati = 0
        for r in st.promemoria_scaduti()[:MAX_PROMEMORIA_GIRO]:
            if not st.reclama_promemoria(r["id"]):
                continue
            cli = st.cliente(int(r["cliente_id"])) if r.get("cliente_id") is not None else None
            ok, motivo = invia_notifica(componi_promemoria(r, cli["nome"] if cli else None))
            if not ok:
                st.rilascia_promemoria(r["id"])
                log.warning("promemoria #%s non inviato (%s): riprovo al prossimo giro",
                            r["id"], motivo)
                break
            inviati += 1
        return inviati
    except Exception as e:
        log.warning("promemoria del CRM: controllo fallito (%s)", type(e).__name__)
        return 0


# ─────────────────────────────────────────── entry point ──

# Servizio launchd (scripts/telegram/): un solo bot alla volta per cartella di Gas. Due bot
# con la stessa chiave si rubano gli aggiornamenti (HTTP 409 su getUpdates, 15-12).
LUCCHETTO_BOT = ".gas_telegram.lock"
USCITA_GIA_ACCESO = 3  # codice d'uscita del secondo bot (1 = configurazione mancante)

# Bot #503 V-2 (anche R-1018TG-4): il servizio riparte ogni 30 s se getMe fallisce o se un
# bot a mano tiene il lucchetto, e ogni volta è un processo nuovo. Per non riempire il log
# (gas-telegram.log non ruota) lo stesso avviso si scrive la prima volta, poi al massimo una
# volta ogni AVVISO_RIPETUTO_INTERVALLO_S col numero di quelli taciuti. Il conto sta in un
# file piccolo accanto al lucchetto. Lanciato a mano (terminale) il bot scrive sempre tutto.
AVVISI_BOT = ".gas_telegram.avvisi.json"
AVVISO_RIPETUTO_INTERVALLO_S = 3600
AVVISO_GIA_ACCESO = "gia_acceso"
AVVISO_GETME = "getMe"

# Bot #503 V-1: tetto (secondi) della getUpdates che all'uscita conferma a Telegram gli update
# già presi. urllib lo applica alla connessione e a ogni lettura: al peggio circa il doppio.
CONFERMA_OFFSET_TIMEOUT_S = 5


def _su_terminale() -> bool:
    try:
        return sys.stdout.isatty()
    except Exception:
        return False


def _leggi_avvisi(percorso: Path) -> Dict[str, List[float]]:
    try:
        dati = json.loads(percorso.read_text(encoding="utf-8"))
    except FileNotFoundError:
        return {}
    except Exception:  # file rovinato: si riparte da zero
        return {}
    if not isinstance(dati, dict):
        return {}
    return {k: v for k, v in dati.items() if isinstance(k, str) and isinstance(v, list)
            and len(v) == 2 and all(isinstance(x, (int, float)) for x in v)}


def _scrivi_avvisi(percorso: Path, dati: Dict[str, List[float]]) -> None:
    provvisorio = percorso.with_name(percorso.name + ".tmp")
    provvisorio.write_text(json.dumps(dati), encoding="utf-8")
    os.replace(provvisorio, percorso)


def _avviso_tacito(percorso: Optional[Path], chiave: str) -> bool:
    """Vero se lo stesso avviso è già stato scritto meno di un intervallo fa (servizio)."""
    if percorso is None or _su_terminale():
        return False
    try:
        voce = _leggi_avvisi(percorso).get(chiave)
        return voce is not None and 0 <= time.time() - voce[0] < AVVISO_RIPETUTO_INTERVALLO_S
    except Exception:  # §9: nel dubbio si scrive
        return False


def _avviso_da_scrivere(percorso: Optional[Path], chiave: str) -> Optional[int]:
    """Conta un'altra volta l'avviso `chiave`. None = da tacere (già scritto da poco);
    altrimenti quante volte è stato taciuto dall'ultima riga scritta (0 = prima volta).
    Fail-safe §9: senza file (o a terminale) si scrive sempre, come prima."""
    if percorso is None or _su_terminale():
        return 0
    try:
        dati = _leggi_avvisi(percorso)
        voce = dati.get(chiave)
        adesso = time.time()
        # orologio tornato indietro (differenza negativa): l'intervallo si considera finito
        if voce is not None and 0 <= adesso - voce[0] < AVVISO_RIPETUTO_INTERVALLO_S:
            voce[1] += 1
            _scrivi_avvisi(percorso, dati)
            return None
        taciuti = int(voce[1]) if voce is not None else 0
        dati[chiave] = [adesso, 0]
        _scrivi_avvisi(percorso, dati)
        return taciuti
    except Exception as e:
        log.warning("bot Telegram: conto degli avvisi ripetuti non disponibile (%s)",
                    type(e).__name__)
        return 0


def _avviso_finito(percorso: Optional[Path], chiave: str) -> int:
    """Il problema è passato: toglie il conto e ritorna quante volte era successo (0 se mai)."""
    if percorso is None:
        return 0
    try:
        dati = _leggi_avvisi(percorso)
        voce = dati.pop(chiave, None)
        if voce is None:
            return 0
        _scrivi_avvisi(percorso, dati)
        return 1 + int(voce[1])
    except Exception:  # §9
        return 0


def _e_4xx(codice: Any) -> bool:
    return isinstance(codice, int) and not isinstance(codice, bool) and 400 <= codice < 500


class _TaciGetMe(logging.Filter):
    """Tace l'avviso di _tg_post su getMe quando la stessa caduta è già scritta da poco
    (`taci`). Bot #529 V-1 (decisione di M1): un HTTP 4xx (chiave revocata, 401/404) non si
    tace MAI, perché non è la stessa caduta di rete: passa sempre e si segna in `visto_4xx`."""

    def __init__(self, taci: bool) -> None:
        super().__init__()
        self.taci = taci
        self.visto_4xx = False

    def filter(self, record: logging.LogRecord) -> bool:
        args = record.args if isinstance(record.args, tuple) else ()
        if not (args and args[0] == "getMe"):
            return True
        if (isinstance(record.msg, str) and record.msg.startswith("Telegram %s HTTP")
                and len(args) > 1 and _e_4xx(args[1])):
            self.visto_4xx = True
            return True
        return not self.taci


def _prendi_lucchetto_bot(root: Path) -> Any:
    """Lucchetto esclusivo (flock, senza attesa) su <root>/.gas_telegram.lock: lo libera il
    sistema anche se il processo muore. Ritorna il descrittore (da tenere aperto), False se
    un altro bot lo tiene, None se il lucchetto non si può usare (niente fcntl, file system
    senza flock, permessi): in quel caso il bot parte lo stesso (§9) con un avviso."""
    try:
        import fcntl
    except ImportError:
        return None
    try:
        fd = os.open(str(root / LUCCHETTO_BOT), os.O_RDWR | os.O_CREAT, 0o600)
    except OSError as e:
        log.warning("bot Telegram: lucchetto non apribile (%s), parto senza", type(e).__name__)
        return None
    try:
        fcntl.flock(fd, fcntl.LOCK_EX | fcntl.LOCK_NB)
    except BlockingIOError:
        try:
            altro = os.read(fd, 32).decode("ascii", "replace").strip()
        except OSError:
            altro = ""
        os.close(fd)
        taciuti = _avviso_da_scrivere(root / AVVISI_BOT, AVVISO_GIA_ACCESO)
        if taciuti is None:  # bot #503 V-2: già scritto da poco, si esce in silenzio
            return False
        pid = f" (processo {altro})" if altro.isdigit() else ""
        print(f"✗ gas telegram: un altro bot di Gas è già acceso in questa cartella{pid}.")
        print("  Due bot con la stessa chiave si rubano i messaggi: spegni l'altro prima.")
        print("  Servizio: bash scripts/telegram/spegni.sh; a mano: Ctrl-C nella sua finestra.")
        if taciuti:
            print(f"  (stesso avviso altre {taciuti} volte, taciute; il prossimo tra un'ora)")
        return False
    except OSError as e:
        os.close(fd)
        log.warning("bot Telegram: lucchetto non disponibile (%s), parto senza", type(e).__name__)
        return None
    try:  # il numero del processo, per il messaggio del secondo bot
        os.ftruncate(fd, 0)
        os.write(fd, str(os.getpid()).encode("ascii"))
    except OSError:
        pass
    return fd


def _sigterm_come_ctrl_c() -> Optional[Tuple[Any]]:
    """launchd (e systemd) fermano il bot col SIGTERM: diventa un Ctrl-C, così si esce dalle
    stesse strade (coda della voce chiusa, messaggio, codice 0). Dal primo SIGTERM gli altri
    si ignorano, per non interrompere l'uscita. Solo nel thread principale e solo sopra il
    gestore di serie. Ritorna il gestore di prima (da rimettere) o None."""
    try:
        if (threading.current_thread() is not threading.main_thread()
                or signal.getsignal(signal.SIGTERM) is not signal.SIG_DFL):
            return None

        def _esci(signum: int, frame: Any) -> None:  # noqa: ARG001
            signal.signal(signal.SIGTERM, signal.SIG_IGN)
            raise KeyboardInterrupt

        return (signal.signal(signal.SIGTERM, _esci),)
    except Exception as e:  # §9: senza gestore il SIGTERM ferma il bot come prima
        log.warning("bot Telegram: gestore del SIGTERM non installato (%s)", type(e).__name__)
        return None


def run_bot(root_dir: Optional[str] = None) -> int:
    """Bridge bot: un solo bot per cartella (lucchetto), SIGTERM come Ctrl-C, poi il giro.
    Exit code: 0 = uscita pulita, 1 = configurazione mancante, 3 = un altro bot già acceso."""
    root = Path(root_dir or os.getcwd()).resolve()
    # verifica esterna #503 V-1: senza cartella data, il lucchetto sta nella cartella di Gas
    # (quella di gas.py, dove sta anche il .env), non in quella da cui si lancia il comando:
    # così un bot lanciato a mano da un'altra cartella trova lo stesso lucchetto del servizio
    radice_lucchetto = root if root_dir else Path(__file__).resolve().parents[2]
    avvisi = radice_lucchetto / AVVISI_BOT
    lucchetto = _prendi_lucchetto_bot(radice_lucchetto)  # il conto sta accanto: AVVISI_BOT
    if lucchetto is False:
        return USCITA_GIA_ACCESO
    rifiutati = _avviso_finito(avvisi, AVVISO_GIA_ACCESO)
    if rifiutati:
        print(f"✓ gas telegram: lucchetto di nuovo libero (avvii rifiutati dall'ultimo avviso: "
              f"{rifiutati}).")
    prima = _sigterm_come_ctrl_c()
    try:
        return _giro_del_bot(str(root), avvisi)
    except KeyboardInterrupt:  # Ctrl-C o SIGTERM prima del giro (getMe, avvio del kernel)
        print("\n✓ gas telegram: interruzione ricevuta, uscita.")
        return 0
    finally:
        if prima is not None:
            try:
                signal.signal(signal.SIGTERM, prima[0])
            except Exception:
                pass
        if isinstance(lucchetto, int):
            try:
                os.close(lucchetto)  # chiudere il descrittore libera il flock
            except OSError:
                pass


def _conferma_offset(base_url: str, offset: int, confermato: int,
                     in_corso: Optional[int]) -> None:
    """Bot #503 V-1: all'uscita in ordine conferma a Telegram gli update già presi in carico.
    Telegram li toglie solo con la getUpdates successiva che porta un offset più alto: senza
    questa, alla ripartenza riconsegnerebbe l'update interrotto a metà (risposta doppia,
    azione ripetuta). Scelta di sicurezza: un update interrotto NON si ripete; si scrive nel
    log il suo numero (mai il testo). Chiamata breve (timeout 0, limit 1, tetto
    CONFERMA_OFFSET_TIMEOUT_S); fail-safe §9: un errore si scrive e l'uscita prosegue."""
    try:
        if in_corso is not None:
            log.warning("bot Telegram: update %d interrotto a metà dall'uscita: non si ripete "
                        "alla ripartenza (azione da controllare)", in_corso)
        if offset <= confermato:  # niente preso dopo l'ultima getUpdates riuscita
            return
        resp = _tg_post(base_url, "getUpdates", {"offset": offset, "timeout": 0, "limit": 1},
                        timeout=CONFERMA_OFFSET_TIMEOUT_S)
        if not resp or not resp.get("ok"):
            log.warning("bot Telegram: conferma degli update all'uscita non riuscita: alla "
                        "ripartenza può tornare l'update %d", offset - 1)
    except (Exception, KeyboardInterrupt) as e:  # anche un secondo Ctrl-C: si esce comunque
        log.warning("bot Telegram: conferma degli update all'uscita interrotta (%s)",
                    type(e).__name__)


def _esci_in_ordine(base_url: str, offset: int, confermato: int,
                    in_corso: Optional[int]) -> int:
    """Uscita del giro per Ctrl-C o SIGTERM: coda della voce scartata, update confermati."""
    _chiudi_voce()
    _conferma_offset(base_url, offset, confermato, in_corso)
    print("\n✓ gas telegram: interruzione ricevuta, uscita.")
    return 0


def _giro_del_bot(root_dir: Optional[str] = None, avvisi: Optional[Path] = None) -> int:
    """Loop principale del bridge bot. Blocca fino a KeyboardInterrupt (Ctrl-C o SIGTERM).
    Exit code: 0 = uscita pulita, 1 = configurazione mancante.
    `avvisi`: file del conto degli avvisi ripetuti (run_bot); None = si scrive sempre tutto."""
    global _BOT_USERNAME  # R-403-3

    # ── Configurazione ──────────────────────────────────────
    token = os.environ.get("TELEGRAM_BOT_TOKEN", "").strip()
    if not token:
        print("✗ gas telegram: TELEGRAM_BOT_TOKEN non configurato.")
        print("  1. Crea un bot su @BotFather in Telegram.")
        print("  2. Copia il token e imposta: export TELEGRAM_BOT_TOKEN=<token>")
        return 1

    raw_ids = os.environ.get("TELEGRAM_ALLOWED_IDS", "").strip()
    if not raw_ids:
        print("✗ gas telegram: TELEGRAM_ALLOWED_IDS non configurato (fail-closed).")
        print("  Imposta i chat_id autorizzati: export TELEGRAM_ALLOWED_IDS=123456789")
        print("  (per trovare il tuo chat_id manda /start a @userinfobot)")
        return 1

    allowed, scartati = parse_allowed_ids(raw_ids)
    for chunk in scartati:
        print(f"  WARN: '{chunk}' in TELEGRAM_ALLOWED_IDS non è un intero — ignorato")
    if not allowed:
        print("✗ gas telegram: nessun ID autorizzato valido in TELEGRAM_ALLOWED_IDS.")
        return 1

    base_url = f"{_TELEGRAM_API}{token}"

    # ── Verifica connessione ────────────────────────────────
    # bot #503 V-2: se la stessa caduta è già scritta da poco, anche l'avviso di _tg_post tace
    # bot #529 V-1: il filtro c'è sempre (per vedere un 4xx), tace solo con `taci` acceso
    filtro = _TaciGetMe(_avviso_tacito(avvisi, AVVISO_GETME))
    log.addFilter(filtro)
    try:
        me = _tg_post(base_url, "getMe")
    finally:
        log.removeFilter(filtro)
    if not me or not me.get("ok"):
        # un 4xx (anche come JSON ok=false con error_code) si scrive sempre e non entra nel conto
        codice = me.get("error_code") if isinstance(me, dict) else None
        if filtro.visto_4xx or _e_4xx(codice):
            print("✗ gas telegram: l'API Telegram rifiuta il bot (HTTP 4xx).")
            print("  Verifica TELEGRAM_BOT_TOKEN: la chiave potrebbe essere sbagliata o revocata.")
            return 1
        taciuti = _avviso_da_scrivere(avvisi, AVVISO_GETME)
        if taciuti is None:
            return 1
        print("✗ gas telegram: impossibile connettersi all'API Telegram.")
        print("  Verifica TELEGRAM_BOT_TOKEN e la connessione di rete.")
        if taciuti:
            print(f"  (stesso errore altre {taciuti} volte, taciute; il prossimo tra un'ora)")
        return 1
    falliti = _avviso_finito(avvisi, AVVISO_GETME)
    if falliti:
        log.warning("Telegram getMe di nuovo raggiungibile (avvii falliti dall'ultimo avviso "
                    "scritto: %d)", falliti)
    username = (me.get("result") or {}).get("username")
    # R-403-2: senza username (None) i comandi con «@…» si accettano come prima.
    _BOT_USERNAME = username if isinstance(username, str) and username else None
    print(f"✓ gas telegram: connesso come @{_BOT_USERNAME or 'bot'}")
    print(f"  Chat autorizzate: {sorted(allowed)}")
    print("  In ascolto… (Ctrl-C per uscire)\n")

    # ── Kernel GAS condiviso ────────────────────────────────
    root = Path(root_dir or os.getcwd()).resolve()
    # Import pigro per non richiedere gas.py al semplice import del modulo.
    # Aggiunge root se gas.py è lì; altrimenti root.parent (guard per invocazione
    # diretta — in produzione via `gas telegram`, gas è già in sys.modules).
    import sys as _sys
    _sys.path.insert(0, str(root if (root / "gas.py").exists() else root.parent))
    from gas import GasKernel
    kernel = GasKernel(root_dir=str(root))

    # ── Long-polling loop ───────────────────────────────────
    offset = 0
    # bot #503 V-1: offset dell'ultima getUpdates riuscita (Telegram ha tolto gli update
    # prima di quello) e update in gestione in questo momento, per l'uscita in ordine
    confermato = 0
    in_corso: Optional[int] = None
    ultimo_controllo_scadute = float("-inf")  # R-381-2: primo controllo subito
    while True:
        try:
            # C5: al massimo una volta al minuto chiude le firme scadute e avvisa.
            if time.monotonic() - ultimo_controllo_scadute >= 60:
                ultimo_controllo_scadute = time.monotonic()
                avvisa_firme_scadute(getattr(kernel, "memory", None))
                invia_promemoria_crm(kernel)  # CRM (23-11): promemoria arrivati all'ora
                _raccogli_giri()
                _controlla_esiti_richieste(root)  # mani alla voce F3: in un thread a parte
            # allowed_updates esplicito: Telegram ricorda l'ultimo valore usato,
            # senza callback_query i bottoni di firma resterebbero muti.
            resp = _tg_post(base_url, "getUpdates",
                            {"offset": offset, "timeout": 60,
                             "allowed_updates": ["message", "edited_message",
                                                 "callback_query"]}, timeout=70)
            if resp is None or not resp.get("ok"):
                time.sleep(5)
                continue
            confermato = offset
            _rete_tornata()

            updates: List[Dict[str, Any]] = resp.get("result", [])
            for upd in updates:
                # l'update conta come preso in carico PRIMA di gestirlo: l'offset avanza qui
                uid = int(upd.get("update_id", 0))
                offset = max(offset, uid + 1)
                in_corso = uid
                _handle_update(base_url, upd, allowed, kernel)
                in_corso = None

        except KeyboardInterrupt:
            return _esci_in_ordine(base_url, offset, confermato, in_corso)
        except Exception as e:
            in_corso = None  # l'update finito in errore non si ripete (come prima)
            log.warning("Errore nel loop di polling: %s — riprendo tra 5s", e)
            try:
                time.sleep(5)
            except KeyboardInterrupt:  # R-725-2: anche qui la coda della voce si scarta
                return _esci_in_ordine(base_url, offset, confermato, in_corso)


# ─────────────────────── richieste di sviluppo (mani alla voce F3) ──

def _controlla_esiti_richieste(root: Path) -> None:
    """Mani alla voce F3: lancia (al massimo ogni GAS_RICHIESTE_CONTROLLO_MIN minuti, uno alla
    volta) il controllo degli esiti delle richieste di sviluppo. Il thread e il cronometro
    stanno in modules/sviluppo/cassetta.py: qui nessun thread né global (guardia T78p, «un
    click alla volta»); quel thread non vede update, firme né kernel. Fail-safe §9."""
    try:
        from modules.sviluppo import cassetta
        cassetta.controllo_in_sottofondo(Path(root))
    except Exception as e:
        log.warning("esiti delle richieste: controllo non avviato: %s", e)


# ─────────────────────────────── giro notturno da Telegram (R1) ──

# R1: `/notte` lancia un giro completo, `/compito <nome>` un solo compito del catalogo.
# Il giro parte in un processo a parte (`gas.py notte [nome]`): il bot resta in
# ascolto, il lock del giro impedisce i doppioni e il riepilogo arriva su Telegram a
# fine giro, come dal timer. Il nome passa come argomento (niente shell) e solo se
# rispetta il formato del catalogo.
# V-3 verifica esterna #233: separatore solo spazio o tab (non spazi Unicode).
# V-1 verifica esterna #233: il nome non inizia con «-» (mai un'opzione per gas.py).
_COMANDO_GIRO_RE = re.compile(r"/(notte|compito)(?:@(\w+))?(?:[ \t]+(.*))?", re.I | re.S)
_NOME_COMPITO_RE = re.compile(r"[a-z0-9][a-z0-9_-]{0,39}")
_giri_lanciati: List[Any] = []
# V-3 bot #233: «/notte@AltroBot» non è per Gas. Impostato da run_bot (getMe).
_BOT_USERNAME: Optional[str] = None


def comando_giro(text: Any) -> Optional[Tuple[str, Optional[str]]]:
    """None se il testo non è un comando del giro; altrimenti ('notte', None),
    ('compito', nome) o ('errore', messaggio per l'operatore). Mai eccezioni."""
    try:
        m = _COMANDO_GIRO_RE.fullmatch(text.strip()) if isinstance(text, str) else None
        if not m:
            return None
        destinatario = m.group(2)
        if (destinatario and _BOT_USERNAME
                and destinatario.casefold() != _BOT_USERNAME.casefold()):
            return None  # comando per un altro bot del gruppo
        cmd, arg = m.group(1).lower(), (m.group(3) or "").strip()
        if cmd == "notte":
            if arg:
                return ("errore", "/notte non vuole argomenti. Per un solo compito: /compito <nome>")
            return ("notte", None)
        if not arg:
            return ("errore", "Uso: /compito <nome> (il nome come nel catalogo dei compiti)")
        if not _NOME_COMPITO_RE.fullmatch(arg):
            return ("errore", "Nome del compito non valido: solo a-z 0-9 _ -, max 40.")
        return ("compito", arg)
    except Exception:
        return None


# Coda dei compiti in sottofondo (sotto-chat di M1, 18-12): «/coda» mostra il compito in corso e
# quelli in fila, «/ferma» ferma quello in corso e svuota la fila. Solo il comando nudo (con
# @bot e punteggiatura facoltativi), solo dall'operatore, messaggio nuovo. Testo in più: con
# «/coda» turno normale, con «/ferma» si dice che non si è fermato niente (`comando_gabbia`).
_COMANDO_CODA_RE = re.compile(r"/(coda|ferma)(?:@(\w+))?[\s.,;:!?…]*", re.I)


def comando_coda(text: Any) -> Optional[str]:
    """None se il testo non è /coda o /ferma; altrimenti "coda" o "ferma". Mai eccezioni."""
    try:
        m = _COMANDO_CODA_RE.fullmatch(text.strip()) if isinstance(text, str) else None
        if not m:
            return None
        destinatario = m.group(2)
        if (destinatario and _BOT_USERNAME
                and destinatario.casefold() != _BOT_USERNAME.casefold()):
            return None  # comando per un altro bot del gruppo
        return m.group(1).lower()
    except Exception:
        return None


# Decisione 15 di M1 (18-12): «/togli <numero>» toglie un solo compito in attesa, col numero di
# /coda. Solo dall'operatore, messaggio nuovo; «/togli» senza numero o con un numero storto
# risponde con l'uso.
_COMANDO_TOGLI_RE = re.compile(r"/togli(?:@(\w+))?(?:[ \t]+(.*))?", re.I | re.S)


def comando_togli(text: Any) -> Optional[Tuple[str, Optional[int]]]:
    """None se il testo non è /togli; altrimenti ("togli", numero) oppure ("togli", None) se il
    numero manca o non è un solo intero da 1 a 99 (R-1044-5: «/togli 2 3» risponde con l'uso,
    non va al modello, che non ha uno strumento per togliere compiti). Mai eccezioni."""
    try:
        m = _COMANDO_TOGLI_RE.fullmatch(text.strip()) if isinstance(text, str) else None
        if not m:
            return None
        destinatario = m.group(1)
        if (destinatario and _BOT_USERNAME
                and destinatario.casefold() != _BOT_USERNAME.casefold()):
            return None  # comando per un altro bot del gruppo
        arg = (m.group(2) or "").strip()
        return ("togli", int(arg)) if re.fullmatch(r"[1-9][0-9]?", arg) else ("togli", None)
    except Exception:
        return None


# Comandi sul Mac, fetta 3 (decisioni 5 e 9 dell'operatore del 20-12): «/lavora <compito>» lancia un
# lavoro di sviluppo in una copia di Gas, dentro la gabbia; «/blocca» e «/sblocca» sono la chiave di
# arresto. Solo dall'operatore, messaggio nuovo; il modello non ha questi comandi.
_COMANDO_GABBIA_RE = re.compile(r"/(lavora|blocca|sblocca|ferma)\b(?:@(\w+))?(.*)", re.I | re.S)
_USO_LAVORA = "Uso: /lavora <cosa devo costruire o correggere in Gas>"
# Fetta 5: «/proponi_<id>_<impronta>» (si tocca, arriva dopo il file con le modifiche) apre la PR di quel
# lavoro, solo se le modifiche sono ancora quelle.
_COMANDO_PROPONI_RE = re.compile(r"/proponi(?:_([0-9a-f]{16})_([0-9a-f]{16}))?(?:@(\w+))?", re.I)
_QUASI_PROPONI_RE = re.compile(r"/proponi()()(?:_\w*)?(?:@(\w+))?(?!\S)", re.I)    # scritto a mano: si spiega l'uso


def comando_gabbia(text: Any) -> Optional[Tuple[str, str]]:
    """None se il testo non è uno dei comandi; altrimenti (comando, resto del testo). «/blocca» vale
    anche con del testo o della punteggiatura attaccati: fermare non deve dipendere da come è scritto
    (V-1 della verifica esterna #562). «/sblocca» no. «/ferma» arriva qui solo con altro testo.
    Mai eccezioni."""
    try:
        m = _COMANDO_GABBIA_RE.fullmatch(text.strip()) if isinstance(text, str) else None
        if not m:
            return None
        destinatario = m.group(2)
        if (destinatario and _BOT_USERNAME
                and destinatario.casefold() != _BOT_USERNAME.casefold()):
            return None  # comando per un altro bot del gruppo
        comando, resto = m.group(1).lower(), m.group(3)
        if comando == "lavora" and resto[:1].strip():
            return None  # «/lavora.py non parte»: un lavoro costa, qui serve lo spazio (V-3 verifica esterna #564)
        return comando, resto.strip()
    except Exception:
        return None


def comando_proponi(text: Any) -> Optional[Tuple[str, str]]:
    """None se il testo non è «/proponi»; altrimenti (id del lavoro, impronta), vuoti se mancano o c'è altro.
    Mai eccezioni."""
    try:
        testo = text.strip() if isinstance(text, str) else ""
        m = _COMANDO_PROPONI_RE.fullmatch(testo) or _QUASI_PROPONI_RE.match(testo)
        if not m or (m.group(3) and _BOT_USERNAME and m.group(3).casefold() != _BOT_USERNAME.casefold()):
            return None
        return (f"g-{m.group(1).lower()}", m.group(2).lower()) if m.group(1) else ("", "")
    except Exception:
        return None


# R-1017-1 (decisione di M1 del 18-12): «/fida» elenca i lead «non fidati», «/fida <chiave>»
# manda la scheda di quel lead da firmare coi bottoni. Solo dall'operatore, messaggio nuovo.
_COMANDO_FIDA_RE = re.compile(r"/fida(?:@(\w+))?(?:[ \t]+(.*))?", re.I | re.S)


def comando_fida(text: Any) -> Optional[Tuple[str, Optional[str]]]:
    """None se il testo non è /fida; altrimenti ('elenco', None) o ('chiave', chiave).
    Mai eccezioni."""
    try:
        m = _COMANDO_FIDA_RE.fullmatch(text.strip()) if isinstance(text, str) else None
        if not m:
            return None
        destinatario = m.group(1)
        if (destinatario and _BOT_USERNAME
                and destinatario.casefold() != _BOT_USERNAME.casefold()):
            return None  # comando per un altro bot del gruppo
        chiave = (m.group(2) or "").strip()
        return ("chiave", chiave) if chiave else ("elenco", None)
    except Exception:
        return None


_GAS_PY: Path = Path(__file__).resolve().parents[2] / "gas.py"
# R-392-2: l'uscita del giro lanciato dal bot va qui (come launchd.log per il timer).
LOG_GIRO_TELEGRAM = "telegram_giro.log"


# R-393-1: testo fisso (nessun dato del processo) per un giro morto prima di partire.
TESTO_GIRO_NON_PARTITO = ("✗ Il giro lanciato da Telegram si è fermato prima di partire. "
                          "Dettagli in .gas_notte/" + LOG_GIRO_TELEGRAM)


def _giro_partito(voce: Dict[str, Any]) -> bool:
    """True se il giro ha scritto il marcatore di avvio dopo il lancio, cioè è
    arrivato a `esegui_notte`, che da lì avvisa da sé in ogni caso (riepilogo,
    «INTERROTTO», «NON avviato»: R-394-1). Nel dubbio True: meglio un avviso in
    meno che uno doppio."""
    try:
        from modules.notte.notte import AVVIO, NOTTE_DIR
        marcatore = Path(voce["root"]) / NOTTE_DIR / AVVIO
        return marcatore.stat().st_mtime >= voce["t0"] - 1
    except FileNotFoundError:
        return False
    except Exception:
        return True


def _raccogli_giri() -> int:
    """Toglie dalla lista i giri finiti (niente processi zombie). Ritorna quanti
    sono ancora in corso. R-392-2/R-393-1/R-394-1: un giro morto prima di
    `esegui_notte` (nessun marcatore di avvio scritto dopo il lancio) finisce in
    gas_debug.log e su Telegram. Codice 2 escluso: lock occupato, già notificato."""
    for voce in list(_giri_lanciati):
        try:
            rc = voce["p"].poll()
            if rc is None:
                continue
            if rc != 2 and not _giro_partito(voce):
                log.warning("giro lanciato da Telegram uscito con codice %s senza "
                            "riepilogo (vedi .gas_notte/%s)", rc, LOG_GIRO_TELEGRAM)
                if os.environ.get("GAS_NOTTE_TELEGRAM", "").strip() != "0":
                    invia_notifica(TESTO_GIRO_NON_PARTITO)
        except Exception as e:
            log.warning("raccolta del giro lanciato da Telegram fallita: %s", e)
        _giri_lanciati.remove(voce)
    return len(_giri_lanciati)


def lancia_giro(root: Path, nome: Optional[str] = None) -> str:
    """Avvia `gas.py notte [nome]` in un processo a parte e ritorna la risposta per
    l'operatore. Un solo giro lanciato da qui alla volta. Mai eccezioni."""
    try:
        if _raccogli_giri():
            return "Un giro lanciato da qui è ancora in corso: aspetta il suo riepilogo."
        if nome is not None and not _NOME_COMPITO_RE.fullmatch(nome):
            return "Nome del compito non valido."
        # R-392-1: gas.py è quello accanto a questo modulo, non quello della cartella
        # da cui è partito il bot.
        if not _GAS_PY.is_file():
            log.warning("lancia_giro: gas.py non trovato in %s", _GAS_PY)  # R-393-2
            return "✗ Giro NON avviato: gas.py non trovato (dettagli in gas_debug.log)."
        cmd = [sys.executable, str(_GAS_PY), "notte"] + ([nome] if nome else [])
        cartella = root / ".gas_notte"
        cartella.mkdir(parents=True, exist_ok=True)
        t0 = time.time()
        with open(cartella / LOG_GIRO_TELEGRAM, "ab") as out:
            p = subprocess.Popen(cmd, cwd=str(root), stdin=subprocess.DEVNULL,
                                 stdout=out, stderr=subprocess.STDOUT,
                                 start_new_session=True, close_fds=True)
        _giri_lanciati.append({"p": p, "t0": t0, "root": root})
        cosa = f"Compito «{nome}» avviato" if nome else "Giro notturno avviato"
        if os.environ.get("GAS_NOTTE_TELEGRAM", "").strip() == "0":  # V-2 bot #233
            return (f"{cosa}. Riepilogo su Telegram spento (GAS_NOTTE_TELEGRAM=0): "
                    "a fine giro leggilo in .gas_notte/ultimo_giro.md")
        return f"{cosa}: il riepilogo arriva qui a fine giro."
    except Exception as e:
        log.warning("lancia_giro fallita: %s", e)
        return "✗ Giro NON avviato: errore nel lancio (dettagli in gas_debug.log)."


# ──────────────────────────────────────── /clear da Telegram ──

# Coda notte, voce 3: stesso effetto del `clear` del terminale (_clear_con_riflessione
# in gas.py): riflessione sul task appena chiuso (spegnibile con GAS_RIFLESSIONE_AUTO=0),
# poi cronologia svuotata anche se la riflessione fallisce. Solo dalle chat autorizzate:
# il controllo è in _handle_update, prima di ogni comando.
# V-1 verifica esterna #263: anche un a capo separa gli argomenti («/clear\nfoo» → errore,
# non testo per il modello); gli spazi Unicode no, come per /notte (V-3 ve #233).
_COMANDO_CLEAR_RE = re.compile(r"/clear(?:@(\w+))?(?:[ \t\r\n]+(.*))?", re.I | re.S)
# R-502-1: il recap va INTERO all'operatore, come nel terminale (R-200-3/R-201-2: vede
# sempre cosa verrà dato come contesto), in messaggi a parte sotto il limite di Telegram.
_CLEAR_PEZZO_MAX = 4000
_CLEAR_LEZIONE_MAX = 300
_CLEAR_SCARTATE_MAX = 5  # R-502-3


# Bot #269: nei gruppi Telegram scrive «/forte@NomeBot richiesta».
_FORTE_DESTINATARIO_RE = re.compile(r"/forte@(\w+)(?=\s|$)", re.I)


def togli_destinatario_forte(text: Any) -> Optional[str]:
    """«/forte@NomeBot …» → «/forte …» se il destinatario è Gas; None se è per un altro
    bot del gruppo; il testo invariato in tutti gli altri casi, compreso il nome di Gas
    non noto (V-1 bot #297: a differenza di /notte e /clear, un turno del forte costa,
    quindi senza nome il testo resta com'è e prefisso_forte risponde «Uso»). Mai eccezioni."""
    try:
        if not isinstance(text, str):
            return text
        m = _FORTE_DESTINATARIO_RE.match(text)
        if not m:
            return text
        if not _BOT_USERNAME:
            return text  # nome di Gas ignoto: fail-closed, niente turno a pagamento
        if m.group(1).casefold() != _BOT_USERNAME.casefold():
            return None  # comando per un altro bot del gruppo
        return "/forte" + text[m.end():]
    except Exception:
        return text


def comando_clear(text: Any) -> Optional[Tuple[str, Optional[str]]]:
    """None se il testo non è /clear; altrimenti ('clear', None) o ('errore',
    messaggio per l'operatore). Mai eccezioni."""
    try:
        m = _COMANDO_CLEAR_RE.fullmatch(text.strip()) if isinstance(text, str) else None
        if not m:
            return None
        destinatario = m.group(1)
        if (destinatario and _BOT_USERNAME
                and destinatario.casefold() != _BOT_USERNAME.casefold()):
            return None  # comando per un altro bot del gruppo
        if (m.group(2) or "").strip():
            return ("errore", "/clear non vuole argomenti.")
        return ("clear", None)
    except Exception:
        return None


def _taglio_sicuro(t: str, n: int) -> int:
    """Punto di taglio <= n che non spezza una sequenza «<U+XXXX>» (max 10 caratteri)."""
    k = t.rfind("<", max(0, n - 10), n)
    return k if k > 0 and ">" not in t[k:n] else n


def messaggi_recap(recap: str) -> List[str]:
    """Recap del modello INTERO, reso visibile e rientrato con «│ » (non può imitare
    le righe del messaggio), diviso in messaggi da al massimo _CLEAR_PEZZO_MAX
    caratteri; una riga troppo lunga si spezza senza rompere «<U+XXXX>»."""
    if not recap.strip():  # V-2 bot #263: niente messaggio quasi vuoto
        return ["│ (recap vuoto)"]
    righe: List[str] = []
    for r in rendi_visibili(recap).split("\n"):
        r = "│ " + r
        while len(r) > _CLEAR_PEZZO_MAX:
            k = _taglio_sicuro(r, _CLEAR_PEZZO_MAX)
            righe.append(r[:k])
            r = "│ " + r[k:]
        righe.append(r)
    pezzi: List[str] = []
    cur: List[str] = []
    for r in righe:
        if cur and len("\n".join(cur + [r])) > _CLEAR_PEZZO_MAX:
            pezzi.append("\n".join(cur))
            cur = []
        cur.append(r)
    if cur:
        pezzi.append("\n".join(cur))
    return pezzi


def righe_riflessione(esito: Dict[str, Any]) -> List[str]:
    """Esito di GasKernel.rifletti() per Telegram, come _stampa_riflessione nel
    terminale, senza il testo del recap (va in messaggi a parte: messaggi_recap).
    Il testo del modello è reso visibile e non può imitare le righe del messaggio."""
    if not esito.get("ok"):
        return [f"✗ Riflessione non eseguita: {tronca_visibile(esito.get('errore'), 200)}"]
    provider = tronca_visibile(esito.get("provider"), 60)
    righe = [f"✓ Riflessione fatta (provider: {provider})."]
    if esito.get("provider") != esito.get("provider_atteso"):
        # §8 Model Awareness: dichiarare il passaggio a un rung di riserva.
        righe.append(f"⚠ Ha risposto un provider di riserva ({provider}) invece di "
                     f"{tronca_visibile(esito.get('provider_atteso'), 60)}: qualità del "
                     "recap possibilmente più bassa.")
    if esito.get("recap_tipo") == "recap":
        righe.append(f"Recap salvato nel diario (#{esito.get('recap_id')}): verrà dato "
                     "come contesto ai prossimi turni. Testo intero qui sotto.")
    else:
        righe.append(f"⚠ Recap salvato nel diario (#{esito.get('recap_id')}) come NON "
                     "fidato: il task conteneva output di tool non garantiti, quindi NON "
                     "verrà iniettato automaticamente. Resta consultabile con «ricorda». "
                     "Testo intero qui sotto.")
    if esito.get("lezioni"):
        righe.append("Lezioni proposte (in quarantena, entrano nel prompt solo se le approvi):")
        for lz in esito["lezioni"]:
            righe.append(f"#{lz.get('id')} │ {tronca_visibile(lz.get('testo'), _CLEAR_LEZIONE_MAX)}")
        righe.append("Per decidere, nel terminale: gas lezioni approva <id> | gas lezioni rifiuta <id>")
    else:
        righe.append("Nessun nuovo apprendimento permanente.")
    scartate = list(esito.get("scartate") or [])
    for testo, motivo in scartate[:_CLEAR_SCARTATE_MAX]:
        righe.append(f"(scartata: {tronca_visibile(motivo, 80)} — {tronca_visibile(testo, 80)})")
    if len(scartate) > _CLEAR_SCARTATE_MAX:
        righe.append(f"(… e altre {len(scartate) - _CLEAR_SCARTATE_MAX} scartate)")
    return righe


def esegui_clear(kernel: Any) -> List[str]:
    """/clear: riflessione (se c'è storia e GAS_RIFLESSIONE_AUTO non è 0), poi
    cronologia pulita in ogni caso. Ritorna i messaggi per l'operatore: il primo con
    l'esito della pulizia in testa, poi il recap intero. Mai eccezioni (§9)."""
    riflessione: List[str] = []
    recap: List[str] = []
    try:
        from modules.notte.notte import riflessione_auto_attiva
        if getattr(kernel, "history", None) and riflessione_auto_attiva():
            esito = kernel.rifletti()
            riflessione = righe_riflessione(esito)
            if esito.get("ok"):
                recap = messaggi_recap(str(esito.get("recap") or ""))
    except Exception as e:  # rifletti non solleva; cintura per import e composizione
        log.warning("/clear: riflessione automatica fallita: %s", e)
        riflessione, recap = ["✗ Riflessione non eseguita (dettagli in gas_debug.log)."], []
    try:
        kernel.clear_history()
        pulizia = "✓ Cronologia pulita."
    except Exception as e:
        log.warning("/clear: pulizia della cronologia fallita: %s", e)
        pulizia = "✗ Cronologia NON pulita (dettagli in gas_debug.log)."
    return ["\n".join([pulizia] + riflessione)] + recap


# ─────────────────────────────────────────── gestione update ──

def _handle_update(base_url: str, upd: Dict[str, Any],
                   allowed: Set[int], kernel: Any) -> None:
    """Processa un singolo update Telegram. Fail-safe §9: qualunque eccezione
    viene catturata e loggata — il loop esterno NON deve mai crashare."""
    try:
        cq = upd.get("callback_query")
        if cq:
            gestisci_callback(base_url, cq, allowed, kernel)
            return
        msg = upd.get("message") or upd.get("edited_message")
        if not msg:
            return

        chat_id: Optional[int] = (msg.get("chat") or {}).get("id")
        text = (msg.get("text") or "").strip()
        # Voce via Telegram, fetta 1: solo i vocali nuovi (non quelli «modificati»).
        vocale = msg.get("voice") if upd.get("message") else None
        if not chat_id or not (text or vocale):
            # R-995-1: anche foto, sticker, documenti o un vocale modificato del mittente che
            # ha aperto la firma a voce la chiudono (non inoltrati: secondo passaggio di M1
            # sulla #495); i bottoni restano validi
            if chat_id in allowed and _comandi_dal_mittente(msg, allowed):
                FIRME_VOCE.togli_di(f"tg:{chat_id}", (msg.get("from") or {}).get("id"))
            if chat_id in allowed and upd.get("message"):
                _togli_conferma(f"tg:{chat_id}")  # riserve della #497: la domanda «sì» cade
            return

        if chat_id not in allowed:
            # prima di scaricare o trascrivere: nessun costo, nessun audio a Groq
            log.warning("Messaggio da chat_id %d non autorizzato — ignorato", chat_id)
            return

        if not text:
            _send_typing(base_url, chat_id)
            trascritto, errore = testo_da_vocale(base_url, vocale)
            if trascritto is None:
                # R-995-1: un vocale non capito chiude la firma (se è di chi l'ha aperta e
                # non è inoltrato)
                if _comandi_dal_mittente(msg, allowed):
                    FIRME_VOCE.togli_di(f"tg:{chat_id}", (msg.get("from") or {}).get("id"))
                _togli_conferma(f"tg:{chat_id}")  # riserve della #497: anche questo è un turno
                _send_text(base_url, chat_id, errore)
                return
            _gestisci_parlato(base_url, chat_id, trascritto, kernel,
                              comandi_ok=_comandi_dal_mittente(msg, allowed),
                              mittente=(msg.get("from") or {}).get("id"))
            return
        # R-1006R7M-2 (M1, 18-12): come i comandi, in_sottofondo parte senza firma solo da un
        # messaggio dell'operatore (mittente ammesso, non inoltrato)
        # (review #1010: e solo da un messaggio nuovo, come /notte e /compito)
        dal_operatore = bool(upd.get("message")) and _comandi_dal_mittente(msg, allowed)
        # M1 (18-12): un messaggio MODIFICATO dall'operatore stesso contamina solo la finestra
        modificato_dall_operatore = (not upd.get("message")) and _comandi_dal_mittente(msg, allowed)

        # Firme a voce (R8): anche un messaggio scritto (o modificato) del mittente che ha
        # aperto la firma a voce la chiude, non quello di un altro membro né un inoltro; i
        # bottoni restano validi.
        if _comandi_dal_mittente(msg, allowed):
            FIRME_VOCE.togli_di(f"tg:{chat_id}", (msg.get("from") or {}).get("id"))

        giro = comando_giro(text)
        if giro is not None:
            tipo, valore = giro
            if not upd.get("message"):
                # audit 2026-11-10 B4, come /clear (V-1 bot #263): un giro costa, vale
                # solo da un messaggio nuovo, mai da un vecchio messaggio modificato
                _send_text(base_url, chat_id, "/notte e /compito non valgono da un messaggio "
                           "modificato: mandalo come messaggio nuovo.")
            elif tipo == "errore":
                _send_text(base_url, chat_id, valore or "")
            else:
                root = getattr(kernel, "root", None) or Path(os.getcwd()).resolve()
                _send_text(base_url, chat_id, lancia_giro(Path(root), valore))
            return

        pulizia = comando_clear(text)
        if pulizia is not None:
            tipo, valore = pulizia
            if not upd.get("message"):
                # V-1 bot #263: modificare un vecchio messaggio in «/clear» non deve
                # cancellare la cronologia: un comando distruttivo vale solo se nuovo.
                _send_text(base_url, chat_id, "/clear non vale da un messaggio "
                           "modificato: mandalo come messaggio nuovo.")
            elif tipo == "errore":
                _send_text(base_url, chat_id, valore or "")
            else:
                _send_typing(base_url, chat_id)  # la riflessione può durare minuti
                for messaggio in esegui_clear(kernel):
                    _send_text(base_url, chat_id, messaggio)
            return

        coda = comando_coda(text)
        if coda is not None:
            if not upd.get("message") or not _comandi_dal_mittente(msg, allowed):
                # come /fida: solo un messaggio nuovo dell'operatore
                _send_text(base_url, chat_id, _COMANDO_SOLO_TUO)
            else:
                from modules import sottofondo
                radice = Path(getattr(kernel, "root", None) or os.getcwd()).resolve()
                if coda == "coda":
                    # Secondo passaggio di M1 sulla #513: in un gruppo i titoli dei compiti
                    # li vedrebbero tutti i membri: lì solo i numeri
                    # bot #514 V-3: titoli solo con «private» detto da Telegram (lato prudente)
                    privata = (msg.get("chat") or {}).get("type") == "private"
                    risposta = sottofondo.elenco_coda(radice, titoli=privata)
                else:
                    # R-1030-5: la risposta qui basta, niente secondo avviso nella stessa chat
                    risposta = sottofondo.ferma(radice, lambda testo, root: None)[1]
                    from modules.gabbia import lavoro
                    gabbia_ferma = lavoro.ferma(lavoro.RADICE)[1]  # §4 della proposta
                    risposta += f"\n{gabbia_ferma}" if gabbia_ferma else ""
                _send_text(base_url, chat_id, risposta)
            return

        gabbia = comando_gabbia(text)
        if gabbia is not None:
            if not upd.get("message") or not _comandi_dal_mittente(msg, allowed):
                # come /coda e /ferma: solo un messaggio nuovo dell'operatore
                _send_text(base_url, chat_id, _COMANDO_SOLO_TUO)
            else:
                from modules.gabbia import lavoro
                radice = lavoro.RADICE
                if gabbia[0] == "blocca":
                    risposta = lavoro.blocca(radice)[1]
                elif gabbia[0] == "ferma":
                    risposta = "Non ho fermato niente. Per fermare scrivi solo /ferma; /blocca chiude subito la gabbia."
                elif gabbia[0] == "sblocca" and gabbia[1]:   # «/sblocca non ancora» non deve riaprire
                    risposta = "Non ho riaperto la gabbia. Per farlo scrivi solo /sblocca."
                elif gabbia[0] == "sblocca":
                    risposta = lavoro.sblocca(radice)[1]
                elif not re.search(r"\w", gabbia[1]):   # «/lavora ?» non è un compito, e un lavoro costa
                    risposta = _USO_LAVORA
                elif len(gabbia[1]) > lavoro.COMPITO_MAX:
                    risposta = f"Compito troppo lungo: al più {lavoro.COMPITO_MAX} caratteri."
                else:
                    risposta = lavoro.avvia(radice, gabbia[1], msg["from"]["id"])   # in privato, non nel gruppo
                _send_text(base_url, chat_id, risposta)
            return

        proponi = comando_proponi(text)
        if proponi is not None:
            if not upd.get("message") or not _comandi_dal_mittente(msg, allowed):
                # come /lavora: solo un messaggio nuovo dell'operatore
                _send_text(base_url, chat_id, _COMANDO_SOLO_TUO)
            else:
                from modules.gabbia import lavoro, proposta
                _send_text(base_url, chat_id, proposta.avvia(lavoro.RADICE, *proponi, msg["from"]["id"]))
            return

        togli = comando_togli(text)
        if togli is not None:
            if not upd.get("message") or not _comandi_dal_mittente(msg, allowed):
                # come /coda e /ferma: solo un messaggio nuovo dell'operatore
                _send_text(base_url, chat_id, _COMANDO_SOLO_TUO)
            else:
                from modules import sottofondo
                radice = Path(getattr(kernel, "root", None) or os.getcwd()).resolve()
                privata = (msg.get("chat") or {}).get("type") == "private"  # come /coda
                _send_text(base_url, chat_id, sottofondo.togli(radice, togli[1], titoli=privata))
            return

        fida = comando_fida(text)
        if fida is not None:
            if not upd.get("message") or not _comandi_dal_mittente(msg, allowed):
                # come annulla e merge: solo un messaggio nuovo dell'operatore, mai un inoltro,
                # un altro membro della chat o un vecchio messaggio modificato
                _send_text(base_url, chat_id, _COMANDO_SOLO_TUO)
            elif fida[0] == "elenco":
                _send_text(base_url, chat_id, kernel.elenco_non_fidati())
            else:
                _send_text(base_url, chat_id, kernel.richiedi_fiducia_contatto(fida[1]))
            return

        # Mani alla voce F3: «annulla richiesta N» (al posto della firma a voce, decisione
        # dell'operatore del 26/11). Prima del modello, come /clear: vale solo da un
        # messaggio nuovo; risponde il codice, nessun turno.
        # F4: «mergia N» / «no N» con lo stesso schema (solo da messaggio nuovo, prima del modello).
        # Bot #414 V-1: anche a testo «annulla richiesta dodici» ha la risposta fissa.
        from modules.sviluppo import cassetta
        root = getattr(kernel, "root", None) or Path(os.getcwd()).resolve()
        # decisione del 29/11: dopo un annullo chiesto a voce, il turno successivo (anche
        # scritto) consuma la domanda; vale solo un «sì» nuovo del mittente ammesso
        canale = f"tg:{chat_id}"
        if cassetta.CONFERME.in_attesa(canale):
            if upd.get("message") and _comandi_dal_mittente(msg, allowed):
                confermato = cassetta.conferma_annullo(text, Path(root), canale,
                                                       mittente=(msg.get("from") or {}).get("id"))
                if confermato is not None:
                    _send_text(base_url, chat_id, confermato)
                    return
            else:
                cassetta.CONFERME.togli(canale)
        if cassetta.comando_annulla(text) is not None or cassetta.e_comando_merge(text, Path(root)):
            if not upd.get("message"):
                _send_text(base_url, chat_id, "Questo comando non vale da un messaggio "
                           "modificato: mandalo come messaggio nuovo.")
                return
            if not _comandi_dal_mittente(msg, allowed):
                _send_text(base_url, chat_id, _COMANDO_SOLO_TUO)
                return
        risposta_fissa = (cassetta.annulla_parlato(text, Path(root))
                          or cassetta.rispondi_merge(text, Path(root)))
        if risposta_fissa is not None:
            _send_text(base_url, chat_id, risposta_fissa)
            return

        # R-ve269-2: «/forte <richiesta>» anche da Telegram, mai ai gratuiti
        from brains.router import prefisso_forte
        text = togli_destinatario_forte(text)
        if text is None:
            return  # «/forte@AltroBot»: non è per Gas
        cervello, text = prefisso_forte(text)
        if cervello == "uso":
            _send_text(base_url, chat_id, "Uso: /forte <richiesta>")
            return

        _send_typing(base_url, chat_id)
        _send_text(base_url, chat_id, _risposta_del_turno(
            kernel, chat_id, text, cervello, mittente_operatore=dal_operatore,
            messaggio_modificato=modificato_dall_operatore))

    except Exception as e:
        log.warning("_handle_update fallita: %s", e)


def _risposta_del_turno(kernel: Any, chat_id: int, text: str,
                        cervello: Optional[str], mittente_operatore: bool = False,
                        messaggio_modificato: bool = False) -> str:
    """Un turno di Gas e la risposta in testo (fail-safe §9). `mittente_operatore`: il
    messaggio è dell'operatore (R-1006R7M-2); per prudenza False se non detto. False vuol dire
    anche «messaggio di un altro»: il kernel lo segna nella storia e la sessione resta
    contaminata fino a /clear (riserva 1 di M1 sulla #494 e sulla #505).
    `messaggio_modificato` (M1, 18-12): il messaggio è dell'operatore ma modificato; il segno
    contamina solo finché resta nella finestra."""
    extra: Dict[str, Any] = {"mittente_operatore": mittente_operatore is True}
    if messaggio_modificato is True and mittente_operatore is not True:
        extra["messaggio_modificato"] = True  # M1 (18-12): contamina solo la finestra
    return _turno_con_finale(kernel, chat_id, text, cervello, **extra)[0]


def _turno_con_finale(kernel: Any, chat_id: int, text: str,
                      cervello: Optional[str], firme: Optional[List[Tuple[str, str]]] = None,
                      **extra: Any) -> Tuple[str, str]:
    """(risposta in testo, sola risposta finale di Gas). La seconda è quella che si può
    dire a voce: senza i risultati degli strumenti e vuota se il turno è andato in errore.
    `firme` (firme a voce, R8): se data, riceve (strumento, esito) di ogni azione che il
    CANCELLO del kernel ha messo in attesa di firma nel turno (segnale «cancello», mai il
    testo dell'output da solo)."""
    parts: List[str] = []
    finali: List[str] = []
    errore = False
    try:
        kw: Dict[str, Any] = dict(extra)
        # R-1006R7M-2: dal bot il turno dice sempre se il messaggio è dell'operatore
        # (prudente: False se il chiamante non lo dice; False segna anche il messaggio come
        # di un altro e contamina la sessione fino a /clear, riserve 1 di M1 su #494 e #505;
        # con messaggio_modificato solo la finestra, M1 18-12)
        kw["mittente_operatore"] = kw.get("mittente_operatore") is True
        if cervello == "forte":
            kw["cervello"] = "forte"
        turno = kernel.run_turn(text, **kw)
        for event in turno:
            etype = event.get("type")
            if etype == "final":
                parts.append(event.get("content", ""))
                finali.append(event.get("content", "") or "")
                # §8 (audit B4, bot #366 V-1): riserva o versione leggera → riga nel testo, mai a voce
                if event.get("avviso_ripiego"):
                    parts.append(str(event["avviso_ripiego"]))
                # M1 (18-12): la sessione è appena diventata contaminata (solo testo, mai a voce)
                if event.get("avviso_sessione"):
                    parts.append(str(event["avviso_sessione"]))
            elif etype == "tool_res":
                out = (event.get("output") or "").strip()
                if firme is not None and event.get("cancello") == "in_attesa":
                    firme.append((str(event.get("nome") or ""), out))
                if out:
                    # Tool result compatti: massimo 200 char per non spammare
                    short = out[:200].replace("\n", " ")
                    parts.append(f"[…] {short}")
            elif etype == "error":
                parts.append(f"✗ {event.get('content', 'errore sconosciuto')}")
                errore = True
                # R-1021-1: l'avviso della sessione contaminata anche se il turno è in errore
                if event.get("avviso_sessione"):
                    parts.append(str(event["avviso_sessione"]))
    except Exception as e:
        log.warning("run_turn fallita per chat %d: %s", chat_id, e)
        parts.append(f"✗ Errore interno: {str(e)[:120]}")
        errore = True
    testo = "\n\n".join(p for p in parts if p) or "(nessuna risposta)"
    finale = "" if errore else "\n\n".join(f for f in finali if f.strip()).strip()
    return testo, finale


def _togli_conferma(canale: str) -> None:
    """Riserve della #497: ogni messaggio nuovo nel canale (anche foto, sticker, un vocale non
    capito o inoltrato) fa cadere la domanda «sì» dell'annullo o del merge a voce, come un
    messaggio scritto (decisione del 29/11: vale solo il «sì» nel turno subito dopo). §9."""
    try:
        from modules.sviluppo import cassetta
        cassetta.CONFERME.togli(canale)
    except Exception as e:
        log.warning("domanda di conferma non tolta (%s)", type(e).__name__)


_COMANDO_SOLO_TUO = ("Questo comando vale solo da un messaggio tuo, scritto o detto da te: "
                     "non da un messaggio inoltrato né da un altro membro della chat.")


def _comandi_dal_mittente(msg: Dict[str, Any], allowed: set) -> bool:
    """Bot #415 V-1: annullo e merge valgono solo se il MITTENTE (from.id, come per la firma)
    è ammesso e il messaggio non è inoltrato. Il solo chat_id non basta (chat di gruppo).
    Fail-closed: un dato strano dà False."""
    try:
        uid = (msg.get("from") or {}).get("id")
        if not _id_intero(uid) or uid not in allowed:
            return False
        inoltro = ("forward_origin", "forward_from", "forward_from_chat", "forward_date",
                   "forward_sender_name", "is_automatic_forward")
        return not any(k in msg for k in inoltro)  # la sola presenza basta (anche vuoto)
    except Exception:
        return False


# ─────────────────────────────────── firme a voce (R8) ──
# Roadmap «Firme a voce» (19-10), design_cancello.md §4g. Dopo un turno nato da un vocale
# che ha messo in attesa di firma UNA sola azione della lista bianca del cancello
# (gate.firmabile_a_voce), Gas rilegge l'azione esatta (testo e voce, scritti dal codice dai
# dati SALVATI nella coda, mai dal modello; la voce solo se la rilettura si dice per intero)
# e accetta come firma un vocale nuovo dello stesso mittente che dice solo «Procedi»
# (approva) o «Annulla» (rifiuta), entro FIRMA_VOCE_S. Qualunque altro messaggio NON inoltrato
# dello stesso mittente chiude la firma a voce (quelli di un altro membro della chat e gli
# inoltri, anche dell'operatore, no); i bottoni restano validi. Tutto il resto (sicurezza, codice madre, azioni irreversibili, più
# richieste nello stesso turno, testo non adatto alla lettura) si firma solo coi bottoni.
# Lo stato sta solo in memoria: un riavvio del bot la chiude (fail-closed).
FIRMA_VOCE_S: int = 120
FIRMA_VOCE_MAX_CHAR: int = 200
_PAROLA_FIRMA_RE = re.compile(r"\s*(procedi|annulla)\s*[.!…]*\s*", re.IGNORECASE)
_ATTESA_RE = re.compile(r"Azione in attesa di approvazione umana \(ID: ([0-9a-f-]{36})\)\.")
# Verifica esterna #489 V-1/V-2: anche domini nudi («esempio.it/x»), email e lettere di altri
# alfabeti (una «а» cirillica) restano ai bottoni: la voce li direbbe diversi dallo scritto.
# R-998-2: anche i domini con lettere accentate («caffè.it»): classe Unicode prima del punto.
# Secondo passaggio di M1 sulla #495: anche «esempio_.it» (trattino basso prima del punto) e gli
# indirizzi IP nudi (per esempio «127.0.0.1»).
# Riserve della #497 (bot e verifica esterna): anche «host:porta» («localhost:8080»), IPv6
# («::1», gruppi esadecimali con due punti), IP con spazi attorno ai punti e IP a tre numeri
# (quindi anche «1.000.000»: ai bottoni, lato sicuro). Limiti dichiarati: «127.1», un IP
# scritto come un solo numero, «esempio. it» ed «esempio .it» (spazio attorno al punto) e
# «localhost : 8080» (spazi attorno ai due punti) passano, ma la voce li dice come sono scritti.
_INDIRIZZO_RE = re.compile(r"https?:|www\.|://|@|\w\.[^\W\d_]{2,}"
                           r"|\d{1,3}(?:\s*\.\s*\d{1,3}){2}"
                           r"|[^\W\d_]:\d|::|[0-9a-f]{1,4}:[0-9a-f]{1,4}:",
                           re.IGNORECASE)
_SEGNI_AMMESSI = frozenset("«»‘’“”…–—€°")
# Bot e verifica esterna #495: fuori da ASCII solo le lettere accentate dell'italiano e delle
# lingue occidentali vicine; niente ×, ÷, Ð, ð, Þ, þ, Ø, ß e simili.
_ACCENTATE_AMMESSE = frozenset("àáâäèéêëìíîïòóôöùúûüçñÀÁÂÄÈÉÊËÌÍÎÏÒÓÔÖÙÚÛÜÇÑ")


class _FirmeVoce:
    """Per canale («tg:<chat_id>») al più UNA firma a voce in attesa:
    (id della richiesta, impronta degli argomenti, mittente, scadenza monotona)."""

    def __init__(self) -> None:
        self._lock = threading.Lock()
        self._attese: Dict[str, Tuple[str, str, int, float]] = {}

    def metti(self, canale: str, approval_id: str, impronta: str, mittente: int) -> None:
        with self._lock:
            self._attese[canale] = (approval_id, impronta, mittente,
                                    time.monotonic() + FIRMA_VOCE_S)

    def prendi(self, canale: str) -> Optional[Tuple[str, str, int, float]]:
        """Toglie e restituisce la firma a voce in attesa (una sola lettura)."""
        with self._lock:
            return self._attese.pop(canale, None)

    def togli(self, canale: str) -> None:
        self.prendi(canale)

    def prendi_di(self, canale: str,
                  mittente: Any) -> Tuple[Optional[Tuple[str, str, int, float]], bool]:
        """Secondo passaggio di M1 sulla #489: la firma a voce la chiude solo un messaggio del
        mittente che l'ha aperta, mai un altro membro della chat. (firma, False) se era sua e
        ora è tolta; (None, True) se è di un altro e resta; (None, False) se non c'era."""
        with self._lock:
            voce = self._attese.get(canale)
            if voce is None:
                return None, False
            if voce[2] != mittente:
                return None, True
            return self._attese.pop(canale), False

    def togli_di(self, canale: str, mittente: Any) -> None:
        self.prendi_di(canale, mittente)

    def aperta(self, canale: str) -> Optional[int]:
        """Il mittente della firma a voce aperta (non scaduta) nel canale, senza toglierla."""
        with self._lock:
            voce = self._attese.get(canale)
        return voce[2] if voce is not None and voce[3] >= time.monotonic() else None


FIRME_VOCE = _FirmeVoce()


def parola_di_firma(trascritto: Any) -> Optional[str]:
    """«ok» se il vocale dice SOLO «Procedi», «no» se dice solo «Annulla» (maiuscole, spazi e
    punto finale ammessi), altrimenti None: «procedi pure» o «annulla tutto» non firmano."""
    if not isinstance(trascritto, str):
        return None
    m = _PAROLA_FIRMA_RE.fullmatch(trascritto)
    if not m:
        return None
    return "ok" if m.group(1).casefold() == "procedi" else "no"


def testo_avviso_dicibile(args_json: Any) -> Optional[str]:
    """Il testo di un avvisa_operatore SALVATO nella coda, se si può rileggere a voce per
    intero: solo la chiave «testo», al più FIRMA_VOCE_MAX_CHAR caratteri, niente indirizzi
    web, domini, indirizzi IP o email (si sentirebbero diversi), solo ASCII, lettere accentate
    dell'italiano e lingue vicine e pochi segni tipografici, niente a capo né caratteri
    invisibili o di controllo.
    None in ogni altro caso (solo bottoni)."""
    try:
        args = json.loads(args_json) if isinstance(args_json, str) else None
        if not isinstance(args, dict) or set(args) != {"testo"}:
            return None
        testo = args["testo"]
        if (not isinstance(testo, str) or not testo.strip() or len(testo) > FIRMA_VOCE_MAX_CHAR
                or _INDIRIZZO_RE.search(testo)
                or rendi_visibili(testo, a_capo=False) != testo
                # R-998-2: solo ASCII, lettere accentate ammesse e pochi segni; «ı», «ɑ»,
                # lettere a tutta larghezza e segni combinanti restano ai bottoni
                # (R-999-1: niente controllo NFKC, che toglieva «…» dai segni ammessi)
                or not all(c.isascii() or c in _ACCENTATE_AMMESSE or c in _SEGNI_AMMESSI
                           for c in testo)):
            return None
        return testo
    except Exception:
        return None


def _richieste_in_attesa(kernel: Any) -> Optional[Set[str]]:
    """Id delle richieste di firma in attesa adesso; None se non si possono leggere."""
    try:
        memory = getattr(kernel, "memory", None)
        if memory is None:
            return None
        return {r["id"] for r in memory.get_pending_approvals()}
    except Exception as e:  # §9
        log.warning("firma a voce: richieste in attesa non lette (%s)", type(e).__name__)
        return None


_SOLO_BOTTONI = "🔘 Questa firma si dà solo coi bottoni Approva / Rifiuta"
# Una sola frase prima del testo dell'avviso (niente punti): così con un avviso di al più
# FIRMA_VOCE_MAX_CHAR caratteri la rilettura sta nelle frasi che la voce dice per intero.
_RILETTURA_FRASE = ("Firma a voce: Gas vuole mandarti un avviso su Telegram, se va bene "
                    "rispondi entro due minuti con un vocale che dice solo Procedi, se no "
                    "Annulla; il testo dell'avviso è: ")


def _offri_firma_a_voce(base_url: str, chat_id: int, kernel: Any, prima: Optional[Set[str]],
                        firme: List[Tuple[str, str]], mittente: Any, voce: bool) -> None:
    """Dopo il turno di un vocale con almeno un'azione al cancello: se è UNA sola, nuova
    (non in attesa prima del turno), della lista bianca e rileggibile, manda la rilettura
    (testo e, con la voce accesa, vocale con tutta la rilettura) e apre la firma a voce;
    altrimenti una riga: solo bottoni. Fail-closed §9: un errore lascia solo i bottoni."""
    try:
        motivo = "più azioni in attesa di firma in questo turno"
        if len(firme) == 1:
            nome, out = firme[0]
            m = _ATTESA_RE.fullmatch(out)
            dopo = _richieste_in_attesa(kernel)
            nuove = (dopo - prima) if (prima is not None and dopo is not None) else set()
            row = None
            altro = FIRME_VOCE.aperta(f"tg:{chat_id}")
            if altro is not None and _id_intero(mittente) and altro != mittente:
                # Bot #495 su 8161a4cd V-2: mai sovrascrivere in silenzio la firma a voce
                # aperta da un altro membro della chat
                _send_text(base_url, chat_id, f"{_SOLO_BOTTONI} (c'è già una firma a voce "
                                              "aperta di un altro membro della chat).")
                return
            if m and nuove == {m.group(1)} and _id_intero(mittente):
                row = kernel.memory.get_approval(m.group(1))
            from modules.gate.gate import firmabile_a_voce
            testo = None
            if (row is not None and row.get("stato") == "pending" and row.get("hash_ok")
                    and row.get("tool_name") == nome
                    and firmabile_a_voce(row["tool_name"], row["tool_args_json"])):
                testo = testo_avviso_dicibile(row["tool_args_json"])
                motivo = "testo dell'avviso non adatto alla lettura a voce"
            elif row is not None:
                motivo = "azione delicata"
            else:
                motivo = "richiesta non verificabile"
            parlato = None
            if row is not None and testo is not None:
                # La voce passa da testo_da_dire (le prime frasi, senza formattazione): si
                # firma a voce solo se la rilettura detta è TUTTA, uguale a quella scritta qui.
                parlato = (_RILETTURA_FRASE + testo)
                if testo_da_dire(parlato) != " ".join(parlato.split()):
                    parlato = None
            if row is not None and parlato is not None:
                aid = row["id"]
                scritto = (
                    f"🎙 Firma a voce per la richiesta {aid}\n"
                    "Azione: mandarti un avviso su Telegram (avvisa_operatore).\n"
                    f"Entro {FIRMA_VOCE_S // 60} minuti da questo messaggio rispondi con un "
                    "vocale che dice solo "
                    "«Procedi» (lo mando) o «Annulla» (non lo mando). Qualunque altro tuo "
                    "messaggio (non inoltrato) chiude la firma a voce; i bottoni della "
                    "richiesta restano validi.\n\n"
                    "Testo dell'avviso (testo grezzo, può contenere testo di terzi):\n"
                    f"{testo}")
                esito = _tg_post(base_url, "sendMessage", {
                    "chat_id": chat_id, "text": scritto,
                    "link_preview_options": {"is_disabled": True}})
                if not (isinstance(esito, dict) and esito.get("ok")):
                    log.warning("firma a voce: rilettura id=%s non inviata — solo bottoni", aid)
                    return
                FIRME_VOCE.metti(f"tg:{chat_id}", aid, row["tool_args_hash"], mittente)
                log.warning("firma a voce: aperta per id=%s (user_id %d)", aid, mittente)
                if voce:
                    _consegna_voce(base_url, chat_id, parlato)
                return
        _send_text(base_url, chat_id, f"{_SOLO_BOTTONI} ({motivo}).")
    except Exception as e:  # §9
        log.warning("firma a voce: offerta non riuscita (%s) — solo bottoni", type(e).__name__)


def _firma_a_voce(base_url: str, chat_id: int, trascritto: str, kernel: Any,
                  comandi_ok: bool, mittente: Any, eco: str) -> bool:
    """Un vocale nuovo NON inoltrato del mittente che ha aperto la firma a voce la chiude sempre
    (quello di un altro membro della chat no: secondo passaggio di M1 sulla #489; un inoltro,
    anche dell'operatore, no: secondo passaggio di M1 sulla #495). Se dice solo
    «Procedi»/«Annulla» e c'era una firma a voce aperta per lo STESSO mittente ammesso, non
    scaduta, e la richiesta salvata è ancora quella riletta (stessa impronta, lista bianca),
    la registra come il click sul bottone (resolve_approval + applica_firma). True se il
    vocale è stato gestito qui (niente turno). Fail-closed §9: nel dubbio nessuna firma."""
    canale = f"tg:{chat_id}"
    try:
        if comandi_ok:
            attesa, di_altri = FIRME_VOCE.prendi_di(canale, mittente)
        else:
            # secondo passaggio di M1 sulla #495: un vocale inoltrato (anche dell'operatore) o
            # di un mittente non ammesso non chiude la firma a voce: la guarda soltanto
            attesa, di_altri = None, FIRME_VOCE.aperta(canale) is not None
        parola = parola_di_firma(trascritto)
        if parola is None:
            return False
        memory = getattr(kernel, "memory", None)
        if attesa is None and not di_altri and not _richieste_in_attesa(kernel):
            # «Procedi» senza firma a voce aperta né richieste in attesa: frase normale, e la
            # domanda «sì» dell'annullo/merge la consuma conferma_annullo come sempre (secondo
            # passaggio di M1 sulla #489: qui non si tocca)
            return False
        # V-1 bot #489: un «Procedi»/«Annulla» gestito qui non arriva a conferma_annullo, quindi
        # la domanda «sì» dell'annullo o del merge a voce cade QUI, come per ogni messaggio nuovo
        try:
            from modules.sviluppo import cassetta
            cassetta.CONFERME.togli(canale)
        except Exception as e:  # §9
            log.warning("firma a voce: domanda di conferma non tolta (%s)", type(e).__name__)
        if di_altri:
            # la firma resta aperta per chi l'ha chiesta; la domanda «sì» invece cade, come
            # per ogni messaggio nuovo nel canale (stessa regola di conferma_annullo)
            risposta = _COMANDO_SOLO_TUO
        elif attesa is None:
            # «Procedi» senza firma a voce aperta, con richieste in attesa: non va al modello
            # (che non può firmare)
            risposta = ("Nessuna firma a voce aperta (vale 2 minuti, solo per l'ultima "
                        "rilettura): usa i bottoni Approva / Rifiuta della richiesta.")
        else:
            aid, impronta, chi, scadenza = attesa
            from modules.gate.gate import firmabile_a_voce
            row = memory.get_approval(aid) if memory is not None else None
            # (comandi_ok è vero qui: senza, attesa resta None — bot #497 V-3, ramo morto tolto)
            if not _id_intero(mittente) or mittente != chi:
                risposta = _COMANDO_SOLO_TUO
            elif time.monotonic() > scadenza:
                risposta = (f"Firma a voce scaduta (vale {FIRMA_VOCE_S // 60} minuti): "
                            "usa i bottoni della richiesta.")
            elif (row is None or not row.get("hash_ok") or row.get("tool_args_hash") != impronta
                  or not firmabile_a_voce(row.get("tool_name"), row.get("tool_args_json"))):
                risposta = (f"Nessuna modifica per la richiesta {aid}: non è più quella "
                            "riletta. Usa i bottoni.")
            else:
                stato = "approved" if parola == "ok" else "rejected"
                try:
                    risolta, motivo = memory.resolve_approval(
                        aid, stato, telegram_user_id=mittente, risolto_da="telegram_user")
                except Exception as e:
                    log.warning("firma a voce: resolve_approval id=%s eccezione: %s", aid, e)
                    risolta, motivo = False, "errore interno"
                res = None
                try:
                    if risolta:
                        log.warning("firma a voce: id=%s %s da user_id %d", aid, stato, mittente)
                        res = kernel.applica_firma(aid)
                    risposta = componi_esito_firma(parola, aid, risolta, motivo, res)
                except Exception as e:  # V-1 bot #489 (d87f285c): firma già registrata, mai al modello
                    log.warning("firma a voce: esito id=%s non letto (%s)", aid, type(e).__name__)
                    risposta = (f"⚠️ Firma a voce {'registrata' if risolta else 'NON registrata'} "
                                f"per la richiesta {aid}, ma l'esito non si legge: controlla "
                                "prima di ripetere l'azione.")
        _send_text(base_url, chat_id, f"{eco}\n\n{risposta}")
        return True
    except Exception as e:  # §9: nessuna firma, il vocale va al turno normale
        log.warning("firma a voce: vocale non controllato (%s)", type(e).__name__)
        return False


def _gestisci_parlato(base_url: str, chat_id: int, trascritto: str, kernel: Any,
                      comandi_ok: bool = False, mittente: Any = None) -> None:
    """Il testo di un vocale va a Gas come il parlato della voce di casa: «forte …» detto
    all'inizio vale «/forte» (stessa regola del server voce, cervello_voce); i comandi
    (/clear, /notte) non valgono a voce. In cima alla risposta la trascrizione, così
    l'operatore vede subito se Whisper ha sentito male. Le firme si danno coi bottoni; a
    voce («Procedi»/«Annulla») solo per la lista bianca del cancello (firme a voce, R8)."""
    eco = f"Ho capito: «{trascritto}»"
    # Firme a voce (R8): ogni vocale del mittente che ha aperto la firma a voce la chiude;
    # «Procedi»/«Annulla» la risolvono (solo dallo stesso mittente, entro FIRMA_VOCE_S)
    # senza turno.
    if _firma_a_voce(base_url, chat_id, trascritto, kernel, comandi_ok, mittente, eco):
        return
    try:
        from modules.voice.server import _USO_FORTE_PARLATO, cervello_voce
    except Exception as e:  # R-711-4: §9, l'operatore lo sa invece di non ricevere nulla
        log.warning("vocale: regole della voce non caricate (%s)", type(e).__name__)
        _send_text(base_url, chat_id, f"{eco}\n\n✗ Errore interno: non posso gestire i vocali.")
        return
    # Mani alla voce F3b (ve #412 V-2): «annulla richiesta N» anche da un vocale, senza turno.
    # Bot #414 V-2: PRIMA di cervello_voce, come sul Mac («forte annulla …» non annulla).
    try:
        from modules.sviluppo import cassetta
        root = getattr(kernel, "root", None) or Path(os.getcwd()).resolve()
        canale = f"tg:{chat_id}"
        if not comandi_ok:
            cassetta.CONFERME.togli(canale)  # un messaggio non fidato fa cadere la domanda
            if (cassetta.comando_annulla(trascritto) is not None
                    or cassetta.e_comando_merge(trascritto, Path(root))):
                annullo = _COMANDO_SOLO_TUO  # bot #415 V-1: vocale inoltrato o di un altro membro
            else:
                annullo = None
        else:
            # decisione del 29/11: a voce l'annullo chiede conferma («sì» nel turno dopo)
            annullo = (cassetta.conferma_annullo(trascritto, Path(root), canale, mittente=mittente)
                       or cassetta.annulla_a_voce(trascritto, Path(root), canale, mittente=mittente)
                       # revisione di sicurezza #435 V-7: a voce anche il merge chiede «sì»
                       or cassetta.merge_a_voce(trascritto, Path(root), canale,
                                                mittente=mittente))
    except Exception as e:  # §9: il vocale va al turno normale
        log.warning("vocale: annullo non controllato (%s)", type(e).__name__)
        annullo = None
    if annullo is not None:
        _send_text(base_url, chat_id, f"{eco}\n\n{annullo}")
        return
    cervello, richiesta = cervello_voce(trascritto, parlato=True)
    if cervello == "uso":
        _send_text(base_url, chat_id, f"{eco}\n\n{_USO_FORTE_PARLATO}")
        return
    voce = _voce_accesa()
    # R-1006R7M-2: un vocale inoltrato o di un altro membro non avvia compiti senza firma
    extra: Dict[str, Any] = {"mittente_operatore": comandi_ok is True}
    if voce:
        # V-1 bot #355: come la voce di casa (turno parlato con schermo): prima una o due
        # frasi da dire, i dettagli dopo una riga vuota (restano solo nel testo).
        try:
            from modules.voice.server import istruzione_turno_voce
            extra["istruzione_turno"] = istruzione_turno_voce(True)
        except Exception as e:  # §9: senza istruzione il turno parte lo stesso
            log.warning("vocale: istruzione del turno parlato non caricata (%s)",
                        type(e).__name__)
    prima = _richieste_in_attesa(kernel)
    firme: List[Tuple[str, str]] = []
    risposta, finale = _turno_con_finale(kernel, chat_id, richiesta, cervello, firme=firme,
                                         **extra)
    _send_text(base_url, chat_id, f"{eco}\n\n{risposta}")
    if finale and voce:
        _consegna_voce(base_url, chat_id, finale)
    if firme:
        _offri_firma_a_voce(base_url, chat_id, kernel, prima, firme,
                            mittente if comandi_ok else None, voce)


# Opzione (b), scelta dall'operatore il 9 nov 2026 (R-717-4): sintesi e invio della voce in
# UN thread dedicato, una consegna alla volta e in ordine, così il polling (messaggi nuovi e
# bottoni delle firme) non resta fermo. Il thread fa SOLO _invia_risposta_vocale: mai update,
# firme o turni (la guardia T78p lo controlla). Fail-safe §9: un errore finisce nel log.
_voce_in_coda: Optional[ThreadPoolExecutor] = None


def _consegna_voce(base_url: str, chat_id: int, finale: str) -> None:
    global _voce_in_coda
    try:
        if _voce_in_coda is None:
            _voce_in_coda = ThreadPoolExecutor(max_workers=1, thread_name_prefix="gas-voce-tg")
        _voce_in_coda.submit(_invia_risposta_vocale, base_url, chat_id, finale)
    except Exception as e:  # per esempio a spegnimento in corso: resta il testo
        log.warning("vocale: coda della voce non disponibile (%s)", type(e).__name__)


def _chiudi_voce() -> None:
    """All'uscita (Ctrl-C): le voci in coda si scartano, quella in corso finisce; così l'uscita
    non aspetta tutta la coda. La voce in corso può trattenere l'uscita fino a circa
    2×VOCE_TIMEOUT_S per sintesi e invio, più i 70 s di _send_text se deve mandare un avviso
    (V-4 ve #359). Anche il SIGTERM (launchd, systemd) passa di qui: run_bot lo fa diventare un Ctrl-C."""
    global _voce_in_coda
    coda, _voce_in_coda = _voce_in_coda, None
    if coda is not None:
        try:
            coda.shutdown(wait=False, cancel_futures=True)
        except Exception as e:  # §9
            log.warning("vocale: chiusura della coda non riuscita (%s)", type(e).__name__)


_MARKDOWN = re.compile(r"(\*\*|__|`+|^[ \t]*#{1,6}[ \t]+|^[ \t]*(?:[-*•]|\d+[.)])[ \t]+)",
                       re.MULTILINE)
_URL = re.compile(r"https?://\S+")


def testo_da_dire(finale: str) -> str:
    """V-1 bot #355: niente formattazione a voce. Toglie grassetti, codice, titoli e segni
    degli elenchi e dice «link» al posto degli indirizzi web; poi parte_parlata della voce
    di casa sceglie le frasi da dire (i dettagli dopo la riga vuota restano nel testo)."""
    from modules.voice.server import parte_parlata
    # V-3 ve #357 e R-723-1: ogni tipo di a capo («\r\n», «\r», \u2028, \f…) diventa «\n» e
    # una riga di soli spazi (anche non separabili) diventa vuota: la riga vuota che separa il
    # detto dai dettagli si riconosce sempre e i dettagli non vanno a ElevenLabs.
    finale = "\n".join("" if not riga.strip() else riga for riga in finale.splitlines())
    pulito = _URL.sub("link", _MARKDOWN.sub("", finale))
    return parte_parlata(pulito)


DOCUMENTO_TIMEOUT_S = 60


def _voce_accesa() -> bool:
    return os.environ.get("GAS_TELEGRAM_VOCE", "").strip().lower() not in _SPENTO


def _tg_post_file(base_url: str, method: str, campi: Dict[str, str], nome: str,
                  nome_file: str, dati: bytes, mime: str,
                  timeout: int = VOCALE_TIMEOUT_S) -> Optional[Dict[str, Any]]:
    """POST multipart/form-data all'API Telegram (stdlib). Fail-safe §9: None su errore.
    Mai l'URL nel log (contiene il token)."""
    confine = "GasTg" + os.urandom(8).hex()
    corpo = b""
    for k, v in campi.items():
        corpo += (f"--{confine}\r\nContent-Disposition: form-data; name=\"{k}\"\r\n\r\n"
                  f"{v}\r\n").encode("utf-8")
    corpo += (f"--{confine}\r\nContent-Disposition: form-data; name=\"{nome}\"; "
              f"filename=\"{nome_file}\"\r\nContent-Type: {mime}\r\n\r\n").encode("utf-8")
    corpo += dati + f"\r\n--{confine}--\r\n".encode("utf-8")
    req = urllib.request.Request(
        f"{base_url}/{method}", data=corpo,
        headers={"Content-Type": f"multipart/form-data; boundary={confine}"})
    try:
        with urllib.request.urlopen(req, timeout=timeout) as r:
            return json.load(r)
    except Exception as e:
        log.warning("Telegram %s non riuscito (%s)", method, type(e).__name__)
        return None


def invia_documento(dati: bytes, nome_file: str, chi: int) -> Tuple[bool, str]:
    """Un file a una sola persona, che deve essere fra gli ID ammessi (fetta 4 dei comandi sul Mac: le
    modifiche fatte da Gas nella gabbia vanno solo a chi ha chiesto il lavoro, V-2 della verifica
    esterna #562). (True, '') se l'ha ricevuto. `nome_file` va nell'intestazione, quindi solo lettere,
    cifre, «.», «_» e «-». Mai eccezioni (§9)."""
    try:
        if not re.fullmatch(r"[A-Za-z0-9._-]{1,64}", nome_file):
            return False, "nome del file non valido"
        token = os.environ.get("TELEGRAM_BOT_TOKEN", "").strip()
        allowed, _ = parse_allowed_ids(os.environ.get("TELEGRAM_ALLOWED_IDS", ""))
        if not token or not allowed:
            return False, "TELEGRAM_BOT_TOKEN o TELEGRAM_ALLOWED_IDS mancante"
        if chi not in allowed:
            return False, "destinatario non ammesso"
        esito = _tg_post_file(f"{_TELEGRAM_API}{token}", "sendDocument", {"chat_id": str(chi)}, "document",
                              nome_file, dati, "text/plain", timeout=DOCUMENTO_TIMEOUT_S)
        return (True, "") if isinstance(esito, dict) and esito.get("ok") is True else (False, "invio fallito")
    except Exception as e:
        log.warning("documento: errore di invio (%s)", type(e).__name__)   # il dettaglio può avere il token
        return False, "errore di invio"


def _invia_risposta_vocale(base_url: str, chat_id: int, finale: str) -> None:
    """Fetta 2: la parte da dire della risposta (le prime frasi, come la voce di casa:
    parte_parlata) sintetizzata con ElevenLabs e mandata come vocale (sendVoice accetta
    l'MP3). Il testo è già arrivato: un errore qui dà solo un avviso breve, mai un crash."""
    chiave = os.environ.get("ELEVENLABS_API_KEY", "").strip()
    if not chiave:
        _send_text(base_url, chat_id, "✗ Risposta vocale non disponibile: manca ELEVENLABS_API_KEY.")
        return
    try:
        from modules.voice.tts import DEFAULT_VOICE_ID, synthesize_speech
        voce = (os.environ.get("ELEVENLABS_VOICE_ID") or DEFAULT_VOICE_ID).strip() or DEFAULT_VOICE_ID
        audio = synthesize_speech(testo_da_dire(finale), chiave, voce, timeout=VOCE_TIMEOUT_S)
    except Exception as e:
        log.warning("vocale: sintesi della risposta non riuscita (%s)", type(e).__name__)
        _send_text(base_url, chat_id, "✗ Risposta vocale non riuscita: la risposta è nel testo sopra.")
        return
    esito = _tg_post_file(base_url, "sendVoice", {"chat_id": str(chat_id)}, "voice",
                          "risposta.mp3", audio, "audio/mpeg", timeout=VOCE_TIMEOUT_S)
    if not (isinstance(esito, dict) and esito.get("ok")):
        _send_text(base_url, chat_id, "✗ Risposta vocale non inviata: la risposta è nel testo sopra.")


# ─────────────────────────────────── firma via bottoni (C4b-2) ──

def _tronca_utf16(text: str, max_units: int) -> str:
    """Tronca `text` a `max_units` unità UTF-16 senza spezzare una coppia surrogata."""
    if lunghezza_telegram(text) <= max_units:
        return text
    out, n = [], 0
    for ch in text:
        w = 2 if ord(ch) > 0xFFFF else 1
        if n + w > max_units:
            break
        out.append(ch)
        n += w
    return "".join(out)


def _id_intero(v: Any) -> bool:
    return isinstance(v, int) and not isinstance(v, bool)


def componi_esito_firma(azione: str, approval_id: str, risolta: bool, motivo: str,
                        res: Optional[Dict[str, Any]]) -> str:
    """Messaggio all'operatore dopo un click. Testo semplice; l'output di
    un'azione eseguita è testo grezzo (può contenere testo di terzi), troncato."""
    if not risolta:
        return f"Nessuna modifica per la richiesta {approval_id}: {motivo}"
    res = res or {}
    if azione == "no":
        return f"❌ Rifiutata: azione {res.get('tool') or ''} NON eseguita.\nID: {approval_id}"
    if res.get("eseguita"):
        testo = (f"✅ Approvata ed eseguita: {res.get('tool')}\nID: {approval_id}\n"
                 f"Esito: {res.get('esito')}")
    elif res.get("stato") == "incerta":  # R-c4b3-5: partita ma senza esito
        testo = (f"⚠️ Approvata, ma esito INCERTO: {res.get('tool') or ''} può essere "
                 f"partita e aver fatto solo una parte del lavoro. Controlla prima di "
                 f"ripetere.\nID: {approval_id}\nEsito: {res.get('esito') or 'ignoto'}")
    else:
        testo = (f"⚠️ Firma registrata ma azione {res.get('tool') or ''} NON eseguita: "
                 f"{res.get('esito') or 'motivo ignoto'}\nID: {approval_id}")
    out = (res.get("output") or "").strip()
    if out:
        corto = _tronca_utf16(out, ESITO_OUTPUT_MAX)
        nota = "" if corto == out else " — troncato"
        testo += f"\n\nOUTPUT (testo grezzo, può contenere testo di terzi{nota}):\n{corto}"
    return _tronca_utf16(testo, TELEGRAM_MAX_CHARS)


def _riprova_orfana(memory: Any, kernel: Any, aid: str,
                    motivo: str) -> Tuple[Optional[Dict[str, Any]], str]:
    """R-c4b2-2: richiesta 'approved' ma MAI reclamata (crash tra firma ed
    esecuzione). Nuovo click su Approva entro la scadenza → applica_firma (il
    reclamo impedisce comunque una seconda esecuzione); oltre la scadenza →
    nessuna esecuzione e messaggio esplicito. R-c4b3-3: già reclamata ma con
    l'esito mai entrato in storia → recupera_esito_firma (non esegue nulla).
    Altri casi → motivo invariato."""
    try:
        row = memory.get_approval(aid)
        if row is None or row.get("stato") != "approved":
            return None, motivo
        if memory.get_esecuzione(aid):
            recupera = getattr(kernel, "recupera_esito_firma", None)
            if not callable(recupera):  # V-1 verifica esterna #241: niente recupero muto
                log.warning("callback: id=%s già reclamata ma il kernel non sa "
                            "recuperarne l'esito", aid)
                return None, motivo
            return recupera(aid), motivo
        if time.time() < row["ts_expiry"]:
            log.warning("callback: id=%s approvata ma mai eseguita — nuovo tentativo", aid)
            return kernel.applica_firma(aid), motivo
        return None, "approvata ma MAI eseguita, e ormai scaduta: non verrà eseguita."
    except Exception as e:
        log.warning("callback: verifica orfana id=%s eccezione: %s", aid, e)
        return None, motivo


def gestisci_callback(base_url: str, cq: Dict[str, Any], allowed: Set[int],
                      kernel: Any) -> None:
    """Click su [✅ Approva] / [❌ Rifiuta] (§4b passi 5-9, §4e).
    - mittente (from.id) e chat del messaggio devono essere in TELEGRAM_ALLOWED_IDS,
      altrimenti rifiuto SILENZIOSO (nessuna risposta);
    - callback_data rigida "ok|no:<uuid>";
    - la firma la registra QUESTO bridge (resolve_approval: una sola volta, mai
      dopo la scadenza, hash verificato); poi il kernel applica lo stato deciso
      (applica_firma: esegue gli args salvati al massimo una volta).
    Fail-safe §9: nessuna eccezione propagata; errore → nessuna esecuzione."""
    try:
        uid = (cq.get("from") or {}).get("id")
        if not _id_intero(uid) or uid not in allowed:
            log.warning("callback da user_id %r non autorizzato — ignorata", uid)
            return
        msg = cq.get("message") or {}
        chat_id = (msg.get("chat") or {}).get("id")
        if chat_id is not None and (not _id_intero(chat_id) or chat_id not in allowed):
            log.warning("callback da chat %r non autorizzata — ignorata", chat_id)
            return
        cq_id = cq.get("id")
        m = _CALLBACK_RE.fullmatch(cq["data"]) if isinstance(cq.get("data"), str) else None
        if not m:
            _tg_post(base_url, "answerCallbackQuery",
                     {"callback_query_id": cq_id, "text": "Richiesta non valida."}, timeout=15)
            return
        azione, aid = m.group(1), m.group(2)
        stato = "approved" if azione == "ok" else "rejected"
        # R-c4b2-5: risposta al click e via i bottoni PRIMA dell'esecuzione (che può
        # durare fino a 60 s). Il vero blocco contro il doppio click resta il DB.
        _tg_post(base_url, "answerCallbackQuery",
                 {"callback_query_id": cq_id, "text": "Firma ricevuta."}, timeout=15)
        if chat_id is not None and msg.get("message_id") is not None:
            _tg_post(base_url, "editMessageReplyMarkup",
                     {"chat_id": chat_id, "message_id": msg.get("message_id"),
                      "reply_markup": {"inline_keyboard": []}}, timeout=15)

        res: Optional[Dict[str, Any]] = None
        memory = getattr(kernel, "memory", None)
        if memory is None:
            risolta, motivo = False, "memoria non disponibile"
        else:
            try:
                risolta, motivo = memory.resolve_approval(aid, stato, telegram_user_id=uid,
                                                          risolto_da="telegram_user")
            except Exception as e:
                log.warning("callback: resolve_approval id=%s eccezione: %s", aid, e)
                risolta, motivo = False, "errore interno"
        # R-445-2: click gestiti UNO ALLA VOLTA (niente thread qui). recupera_esito_firma
        # in _riprova_orfana conta su questo: un reclamo senza esito non ha
        # un'esecuzione in corso. Un handler concorrente richiede di rivederlo.
        if risolta:
            log.warning("callback: id=%s %s da user_id %d", aid, stato, uid)
            res = kernel.applica_firma(aid)
        elif azione == "ok" and memory is not None:
            res, motivo = _riprova_orfana(memory, kernel, aid, motivo)

        testo = componi_esito_firma(azione, aid, risolta or res is not None, motivo, res)
        dest = chat_id if chat_id is not None else uid
        _tg_post(base_url, "sendMessage",
                 {"chat_id": dest, "text": testo,
                  "link_preview_options": {"is_disabled": True}}, timeout=15)
    except Exception as e:
        log.warning("gestisci_callback fallita: %s", e)

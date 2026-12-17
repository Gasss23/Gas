"""Livello di persistenza della memoria di GAS — SQLite, FILE SINGOLO.

Perché file singolo (vincolo NON negoziabile): la memoria è il dato più
prezioso e meno rimpiazzabile del sistema (mesi di relazioni coi lead, non
ricostruibili come il codice). Tenerla in UN solo file rende il backup una
banale copia del file. Per questo NON si usa il journal WAL (creerebbe file
collaterali `-wal`/`-shm`): si resta sul journal di rollback di default, così
che il `.db` sia davvero autoconsistente per la copia.

INVARIANTE DI DESIGN (incisa qui e nel report):
  * DIARIO = IMMUTABILE. La storia non si riscrive: solo INSERT. UPDATE e
    DELETE sono vietati a livello di DB da due trigger che fanno RAISE(ABORT)
    — barriera che vale anche da SQL grezzo. CAVEAT (riserva R1 review #12):
    con i default SQLite (`recursive_triggers` OFF) un `INSERT OR REPLACE`
    diretto sulla PK aggira i trigger (il DELETE implicito non li attiva); il
    codice applicativo fa solo INSERT puro, quindi il buco si apre solo a chi
    ha già accesso diretto al file .db. Da blindare alla passata di hardening.
  * CONTATTI = MUTABILI per natura. Lo stato di un lead cambia nel tempo
    (nuovo -> contattato -> ... -> rifiutato/chiuso) e i fatti vecchi vengono
    INVALIDATI: quando un lead passa a "rifiutato"/"chiuso" GAS non deve più
    inseguirlo. È questa regola "aggiorna/invalida" che impedisce alla memoria
    di mentire. Per non confondere i due ruoli, l'identità/dati del contatto si
    aggiornano con upsert_contatto, mentre la TRANSIZIONE di stato passa SOLO
    da update_stato_contatto.

Fail-safe (§9 CLAUDE.md): un DB mancante viene creato; un DB corrotto NON deve
mai far crashare GAS — ogni errore SQLite/IO è loggato come warning nella
scatola nera e l'operazione degrada (scritture -> None/False, letture -> []).

Estensibilità: lo schema è una lista di DDL applicate in modo idempotente
(CREATE ... IF NOT EXISTS). Aggiungere in futuro altri registri (lista lavori,
regole fisse, metriche) significa solo aggiungere DDL a _SCHEMA, senza rifare
le fondamenta.
"""
from __future__ import annotations

import hashlib
import json
import logging
import os
import re
import sqlite3
import time
import unicodedata
import uuid
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Dict, List, Optional, Tuple, Union

log = logging.getLogger(__name__)

# Stati ammessi per un contatto. L'ordine riflette il funnel tipico, ma le
# transizioni NON sono vincolate a esso (un lead può tornare indietro).
STATI_CONTATTO: Tuple[str, ...] = (
    "nuovo", "contattato", "risposto", "interessato", "rifiutato", "chiuso",
)
STATO_DEFAULT: str = "nuovo"
# Stati "invalidanti": il lead è fuori dal gioco, GAS non deve più inseguirlo.
STATI_CHIUSI: frozenset = frozenset({"rifiutato", "chiuso"})
# Valori ammessi per il campo `fonte` del diario (Fetta C auto-apprendimento).
# Valore non ammesso → WARN + NULL (fail-safe §9, il turno NON crasha).
FONTI_AMMESSE: frozenset = frozenset({"kernel", "utente", "modello"})

# --- Lezioni (Fetta 3a auto-apprendimento) ---
# Stati del ciclo di vita di una lezione. La revoca porta a 'ritirata' (no DELETE).
STATI_LEZIONE: Tuple[str, ...] = ("proposta", "approvata", "rifiutata", "ritirata")
AUTORI_LEZIONE: Tuple[str, ...] = ("umano", "llm")
# Transizioni ammesse: {stato_corrente: frozenset(stati_raggiungibili)}
TRANSIZIONI_LEZIONE: Dict[str, frozenset] = {
    "proposta":  frozenset({"approvata", "rifiutata"}),
    "approvata": frozenset({"ritirata"}),
    "rifiutata": frozenset(),
    "ritirata":  frozenset(),
}
LEZIONE_TESTO_MAX: int = 300
# Categorie Unicode vietate nel testo di una lezione: a-capo e paragrafi Unicode (Zl, Zp),
# controlli (Cc, anche tab e NEL), formato (Cf: bidi, larghezza zero), surrogati (Cs) e
# codici non assegnati (Cn, come U+2065: bot su bef86f04, #472, V-1).
CATEGORIE_VIETATE_LEZIONE = frozenset({"Zl", "Zp", "Cc", "Cf", "Cs", "Cn"})
# Bot su bef86f04 V-1 e su 26084e2e V-2 (#472): caratteri che a schermo non si vedono o
# sembrano vuoti ma non sono spazi, di categorie che sopra non ci sono. Sono gli intervalli
# Default_Ignorable_Code_Point di Unicode (riempitivi Hangul U+115F, U+1160, U+3164, U+FFA0;
# U+034F; selettori di variante U+180B-U+180F, U+FE00-U+FE0F, U+E0100-U+E01EF dentro
# U+E0000-U+E0FFF; Khmer U+17B4-U+17B5; ...) più il braille vuoto U+2800. Eccezione
# (verifica esterna #483 V-1): UN selettore di presentazione U+FE0E/U+FE0F subito dopo un
# simbolo (categoria So), come in «⚠️», si accetta (`selettore_emoji_ammesso`). Limiti
# dichiarati: le emoji con ZWJ restano rifiutate, e così i keycap («1️⃣») e i selettori dopo
# punteggiatura o simboli matematici («‼️», «↔️»). Restano accettati, perché si vedono come spazi: NBSP e
# gli altri spazi Zs (U+3000).
INTERVALLI_VUOTI_LEZIONE: Tuple[Tuple[int, int], ...] = (
    (0x00AD, 0x00AD), (0x034F, 0x034F), (0x061C, 0x061C), (0x115F, 0x1160),
    (0x17B4, 0x17B5), (0x180B, 0x180F), (0x200B, 0x200F), (0x202A, 0x202E),
    (0x2060, 0x206F), (0x2800, 0x2800), (0x3164, 0x3164), (0xFE00, 0xFE0F),
    (0xFEFF, 0xFEFF), (0xFFA0, 0xFFA0), (0xFFF0, 0xFFF8), (0x1BCA0, 0x1BCA3),
    (0x1D173, 0x1D17A), (0xE0000, 0xE0FFF),
)


def carattere_vuoto_lezione(c: str) -> bool:
    """Vero per i caratteri di INTERVALLI_VUOTI_LEZIONE (invisibili o vuoti, non spazi)."""
    o = ord(c)
    return any(a <= o <= b for a, b in INTERVALLI_VUOTI_LEZIONE)


SELETTORI_EMOJI_LEZIONE = frozenset({"\ufe0e", "\ufe0f"})


def selettore_emoji_ammesso(c: str, prima: str) -> bool:
    """Verifica esterna #483 V-1: U+FE0E/U+FE0F subito dopo un simbolo visibile (categoria So,
    non vietato) è la presentazione di un'emoji («⚠️», «❤️»): si accetta. Solo dopo un simbolo
    (R-991LEZ-1): dopo una lettera ogni carattere potrebbe portare un bit nascosto all'operatore.
    In testa, dopo uno spazio o una lettera, dopo un carattere vietato o ripetuto resta vietato."""
    return (c in SELETTORI_EMOJI_LEZIONE and bool(prima)
            and unicodedata.category(prima) == "So" and not carattere_vietato_lezione(prima))


def carattere_vietato_lezione(c: str, prima: str = "") -> bool:
    """Vero se il carattere non può stare in una lezione: categoria vietata o carattere vuoto,
    salvo un selettore di emoji ammesso dopo `prima` (il carattere che lo precede)."""
    return ((unicodedata.category(c) in CATEGORIE_VIETATE_LEZIONE or carattere_vuoto_lezione(c))
            and not selettore_emoji_ammesso(c, prima))

# --- Coda approvazioni (cancello, Fetta C3 — design_cancello.md §4a/§C3) ---
# Stati di una richiesta di approvazione. Si esce da 'pending' UNA sola volta:
# dopo la prima risoluzione lo stato è immutabile (trigger DB + WHERE stato='pending').
STATI_APPROVAL: Tuple[str, ...] = ("pending", "approved", "rejected", "expired")
RISOLTO_DA_APPROVAL: Tuple[str, ...] = ("telegram_user", "timeout", "kernel_revoca")
# Timeout di default (§4d / §8c, DECISO 2026-09-29): 30 minuti. Override via env.
DEFAULT_APPROVAL_TIMEOUT_SECS: int = 1800
# Decisione operatore 2026-10-19 (roadmap R1): le richieste nate nel giro notturno
# scadono dopo 24 ore, così la firma arriva al risveglio. Override via env.
DEFAULT_APPROVAL_TIMEOUT_NOTTE_SECS: int = 86400
# Tetto delle richieste 'pending' NON scadute (C4b-1): oltre, il kernel nega
# invece di accodare (anti-spam Telegram, §4f). Override via env.
DEFAULT_APPROVAL_MAX_PENDING: int = 5

DEFAULT_DB_FILENAME: str = ".gas_memory.db"
# Quante copie .bak tenere di default (rotazione anti-accumulo, come la retention
# degli snapshot). Il backup locale protegge dall'AUTO-CORRUZIONE; quello
# off-machine è da FASE 5 (deploy VPS). Override via env nel kernel.
DEFAULT_BACKUP_KEEP: int = 10

# Schema idempotente. NB: niente WAL (vedi docstring di modulo) per restare a
# file singolo. I due trigger sul diario sono la barriera di immutabilità.
_STATI_SQL = ", ".join(f"'{s}'" for s in STATI_CONTATTO)
_SCHEMA: Tuple[str, ...] = (
    # --- DIARIO: log append-only di tutto ciò che GAS fa ---
    """
    CREATE TABLE IF NOT EXISTS diario (
        id          INTEGER PRIMARY KEY AUTOINCREMENT,
        ts          TEXT    NOT NULL,
        tipo        TEXT    NOT NULL,
        descrizione TEXT    NOT NULL,
        contatto_id INTEGER REFERENCES contatti(id)
    )
    """,
    "CREATE INDEX IF NOT EXISTS idx_diario_ts ON diario(ts)",
    "CREATE INDEX IF NOT EXISTS idx_diario_contatto ON diario(contatto_id)",
    # Immutabilità del diario imposta dal DB: la storia non si riscrive.
    """
    CREATE TRIGGER IF NOT EXISTS diario_no_update
    BEFORE UPDATE ON diario
    BEGIN
        SELECT RAISE(ABORT, 'diario immutabile: UPDATE vietato');
    END
    """,
    """
    CREATE TRIGGER IF NOT EXISTS diario_no_delete
    BEFORE DELETE ON diario
    BEGIN
        SELECT RAISE(ABORT, 'diario immutabile: DELETE vietato');
    END
    """,
    # --- CONTATTI: una riga per lead, mutabile/upsert-abile ---
    f"""
    CREATE TABLE IF NOT EXISTS contatti (
        id              INTEGER PRIMARY KEY AUTOINCREMENT,
        -- chiave = valore AS-ENTERED (grafia originale, leggibile). NON è più
        -- l'identità: l'unicità sta su chiave_norm (indice UNIQUE in _ensure_columns).
        chiave          TEXT    NOT NULL,
        -- chiave_norm = forma canonica derivata da `chiave` (normalizza_chiave).
        -- È l'IDENTITÀ del lead: due grafie della stessa chiave logica condividono
        -- chiave_norm → un solo record (anti-doppioni R-crm-1). L'indice UNIQUE si
        -- crea in _ensure_columns DOPO il backfill (e solo se zero collisioni).
        chiave_norm     TEXT    NOT NULL,
        nome            TEXT,
        contatto        TEXT,
        stato           TEXT    NOT NULL DEFAULT '{STATO_DEFAULT}'
                                CHECK (stato IN ({_STATI_SQL})),
        ultimo_contatto TEXT,
        prossima_azione TEXT,
        note            TEXT,
        creato_il       TEXT    NOT NULL,
        aggiornato_il   TEXT    NOT NULL,
        -- merged_into: se valorizzato, questa scheda è una LAPIDE che punta al
        -- lead canonico (stesso lead salvato con un'altra chiave; vedi R-crm-1b).
        -- NULL = lead vivo. Le letture seguono il puntatore; il diario resta
        -- IMMUTABILE (nessun UPDATE/DELETE: gli eventi della lapide confluiscono
        -- nella storia del canonico via diario_di_contatto).
        merged_into     INTEGER REFERENCES contatti(id)
    )
    """,
    "CREATE INDEX IF NOT EXISTS idx_contatti_stato ON contatti(stato)",
    # NB: l'indice su merged_into NON sta qui ma in _ensure_columns, DOPO che la
    # migrazione ha garantito la colonna: su un DB legacy (tabella contatti senza
    # merged_into) crearlo qui solleverebbe "no such column" e manderebbe l'init in
    # degrado proprio sui DB che la migrazione deve salvare.
    # --- LEZIONI: catalogo delle lezioni approvate da Gas (Fetta 3a) ---
    # Immutabilità PARZIALE: le transizioni di stato sono permesse (non si cancella
    # mai — la revoca porta a 'ritirata'); il testo è immutabile una volta inserito.
    # CHECK a livello DB per stato, autore e lunghezza testo.
    """
    CREATE TABLE IF NOT EXISTS lezioni (
        id             INTEGER PRIMARY KEY AUTOINCREMENT,
        testo          TEXT    NOT NULL CHECK(length(testo) > 0 AND length(testo) <= 300),
        stato          TEXT    NOT NULL DEFAULT 'proposta'
                               CHECK(stato IN ('proposta', 'approvata', 'rifiutata', 'ritirata')),
        turni_sorgente TEXT    NOT NULL DEFAULT '[]',
        autore         TEXT    NOT NULL DEFAULT 'umano'
                               CHECK(autore IN ('umano', 'llm')),
        creata_il      TEXT    NOT NULL,
        decisa_il      TEXT
    )
    """,
    "CREATE INDEX IF NOT EXISTS idx_lezioni_stato ON lezioni(stato)",
    "CREATE INDEX IF NOT EXISTS idx_lezioni_decisa ON lezioni(decisa_il)",
    # --- APPROVALS: coda delle azioni in attesa di firma umana (cancello §4a) ---
    # id = UUID4 casuale monouso (NON autoincrement: non enumerabile).
    # tool_args_json verbatim + tool_args_hash = SHA-256 → vincolo d'esecuzione.
    # Nessuna DELETE (audit, §4d); payload immutabile; stato immutabile fuori da
    # 'pending'. I trigger valgono anche da SQL grezzo (recursive_triggers ON in
    # _connect chiude anche l'aggiramento via INSERT OR REPLACE).
    """
    CREATE TABLE IF NOT EXISTS approvals (
        id               TEXT    PRIMARY KEY NOT NULL CHECK(length(id) = 36),
        turno_id         TEXT,
        tool_name        TEXT    NOT NULL CHECK(length(tool_name) > 0),
        tool_args_json   TEXT    NOT NULL,
        tool_args_hash   TEXT    NOT NULL CHECK(length(tool_args_hash) = 64),
        azione_leggibile TEXT    NOT NULL,
        stato            TEXT    NOT NULL DEFAULT 'pending'
                                 CHECK(stato IN ('pending', 'approved', 'rejected', 'expired')),
        ts_created       REAL    NOT NULL,
        ts_expiry        REAL    NOT NULL,
        ts_resolved      REAL,
        risolto_da       TEXT    CHECK(risolto_da IS NULL OR
                                       risolto_da IN ('telegram_user', 'timeout', 'kernel_revoca')),
        telegram_user_id INTEGER
    )
    """,
    "CREATE INDEX IF NOT EXISTS idx_approvals_stato ON approvals(stato)",
    """
    CREATE TRIGGER IF NOT EXISTS approvals_solo_pending_insert
    BEFORE INSERT ON approvals
    WHEN NEW.stato != 'pending'
    BEGIN
        SELECT RAISE(ABORT, 'approvals: una richiesta nasce solo pending');
    END
    """,
    """
    CREATE TRIGGER IF NOT EXISTS approvals_no_delete
    BEFORE DELETE ON approvals
    BEGIN
        SELECT RAISE(ABORT, 'approvals: DELETE vietato (audit)');
    END
    """,
    """
    CREATE TRIGGER IF NOT EXISTS approvals_stato_immutabile
    BEFORE UPDATE ON approvals
    WHEN OLD.stato != 'pending'
    BEGIN
        SELECT RAISE(ABORT, 'approvals: stato immutabile dopo la risoluzione');
    END
    """,
    """
    CREATE TRIGGER IF NOT EXISTS approvals_payload_immutabile
    BEFORE UPDATE ON approvals
    WHEN NEW.id IS NOT OLD.id
      OR NEW.turno_id IS NOT OLD.turno_id
      OR NEW.tool_name IS NOT OLD.tool_name
      OR NEW.tool_args_json IS NOT OLD.tool_args_json
      OR NEW.tool_args_hash IS NOT OLD.tool_args_hash
      OR NEW.azione_leggibile IS NOT OLD.azione_leggibile
      OR NEW.ts_created IS NOT OLD.ts_created
      OR NEW.ts_expiry IS NOT OLD.ts_expiry
    BEGIN
        SELECT RAISE(ABORT, 'approvals: payload firmato immutabile');
    END
    """,
    # --- Esecuzioni post-approvazione (cancello C4b-2): al massimo UNA esecuzione
    # per approvazione. La PRIMARY KEY è il reclamo: la riga si inserisce PRIMA di
    # eseguire, quindi un secondo click o un secondo processo trovano il posto
    # occupato. Solo approvazioni 'approved'; esito scritto una volta (NULL →
    # valore); nessuna DELETE (audit). Esito NULL = esecuzione iniziata e mai
    # chiusa (crash): resta visibile e non si riesegue.
    """
    CREATE TABLE IF NOT EXISTS approval_esecuzioni (
        approval_id TEXT PRIMARY KEY NOT NULL REFERENCES approvals(id),
        ts_inizio   REAL NOT NULL,
        ts_fine     REAL,
        esito       TEXT
    )
    """,
    """
    CREATE TRIGGER IF NOT EXISTS approval_esecuzioni_solo_approved
    BEFORE INSERT ON approval_esecuzioni
    WHEN (SELECT stato FROM approvals WHERE id = NEW.approval_id) IS NOT 'approved'
    BEGIN
        SELECT RAISE(ABORT, 'approval_esecuzioni: solo approvazioni approved');
    END
    """,
    """
    CREATE TRIGGER IF NOT EXISTS approval_esecuzioni_no_delete
    BEFORE DELETE ON approval_esecuzioni
    BEGIN
        SELECT RAISE(ABORT, 'approval_esecuzioni: DELETE vietato (audit)');
    END
    """,
    """
    CREATE TRIGGER IF NOT EXISTS approval_esecuzioni_esito_immutabile
    BEFORE UPDATE ON approval_esecuzioni
    WHEN OLD.esito IS NOT NULL
      OR NEW.approval_id IS NOT OLD.approval_id
      OR NEW.ts_inizio IS NOT OLD.ts_inizio
    BEGIN
        SELECT RAISE(ABORT, 'approval_esecuzioni: esito immutabile');
    END
    """,
    # --- Esiti delle firme già scritti nella storia (V-1 bot #241, R-445-3; coda
    # notte voce 6): il segno sta nel DB, non solo nella cronologia, che `clear`
    # svuota. Tabella nuova e solo-inserimento (approvals ha lo stato immutabile e
    # non si può marcare): migrazione additiva, CREATE IF NOT EXISTS anche sui DB
    # esistenti. Una riga per approvazione, mai UPDATE né DELETE.
    """
    CREATE TABLE IF NOT EXISTS approval_esiti_in_storia (
        approval_id TEXT PRIMARY KEY NOT NULL REFERENCES approvals(id),
        ts          REAL NOT NULL
    )
    """,
    """
    CREATE TRIGGER IF NOT EXISTS approval_esiti_in_storia_no_update
    BEFORE UPDATE ON approval_esiti_in_storia
    BEGIN
        SELECT RAISE(ABORT, 'approval_esiti_in_storia: solo inserimenti');
    END
    """,
    """
    CREATE TRIGGER IF NOT EXISTS approval_esiti_in_storia_no_delete
    BEFORE DELETE ON approval_esiti_in_storia
    BEGIN
        SELECT RAISE(ABORT, 'approval_esiti_in_storia: DELETE vietato (audit)');
    END
    """,
    # Coda notte voce 9: ogni `clear` VOLUTO della cronologia lascia qui una riga (ts). Serve a
    # distinguere «cronologia azzerata dall'operatore» da «cronologia persa o ripristinata».
    """
    CREATE TABLE IF NOT EXISTS storia_azzerata (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        ts REAL NOT NULL
    )
    """,
    """
    CREATE TRIGGER IF NOT EXISTS storia_azzerata_no_update
    BEFORE UPDATE ON storia_azzerata
    BEGIN
        SELECT RAISE(ABORT, 'storia_azzerata: solo inserimenti');
    END
    """,
    """
    CREATE TRIGGER IF NOT EXISTS storia_azzerata_no_delete
    BEFORE DELETE ON storia_azzerata
    BEGIN
        SELECT RAISE(ABORT, 'storia_azzerata: DELETE vietato (audit)');
    END
    """,
    # Coda notte voce 9 (V-1 bot #423): gli esiti già segnati quando c'è stato un `clear` VOLUTO.
    # Si scrive insieme alla riga di storia_azzerata, copiando i segni presenti in quel momento:
    # «coperto» non dipende dall'orologio (un clear fatto con l'orologio avanti non copre i segni
    # che vengono dopo).
    """
    CREATE TABLE IF NOT EXISTS esiti_coperti_da_clear (
        approval_id TEXT PRIMARY KEY NOT NULL REFERENCES approvals(id),
        ts REAL NOT NULL
    )
    """,
    """
    CREATE TRIGGER IF NOT EXISTS esiti_coperti_da_clear_no_update
    BEFORE UPDATE ON esiti_coperti_da_clear
    BEGIN
        SELECT RAISE(ABORT, 'esiti_coperti_da_clear: solo inserimenti');
    END
    """,
    """
    CREATE TRIGGER IF NOT EXISTS esiti_coperti_da_clear_no_delete
    BEFORE DELETE ON esiti_coperti_da_clear
    BEGIN
        SELECT RAISE(ABORT, 'esiti_coperti_da_clear: DELETE vietato (audit)');
    END
    """,
)


def hash_args(tool_args_json: str) -> str:
    """SHA-256 esadecimale di `tool_args_json` (UTF-8): il vincolo d'esecuzione
    di un'approvazione (§4a/§4e)."""
    return hashlib.sha256(tool_args_json.encode("utf-8")).hexdigest()


def _approval_timeout_secs() -> int:
    """Timeout da env GAS_APPROVAL_TIMEOUT_SECS (default 1800). Valore non
    numerico o <= 0 → WARN + default (fail-safe §9, mai crash)."""
    raw = os.environ.get("GAS_APPROVAL_TIMEOUT_SECS")
    if raw is None:
        return DEFAULT_APPROVAL_TIMEOUT_SECS
    try:
        val = int(raw)
        if val > 0:
            return val
    except ValueError:
        pass
    log.warning("GAS_APPROVAL_TIMEOUT_SECS non valido (%r) — uso default %d",
                raw, DEFAULT_APPROVAL_TIMEOUT_SECS)
    return DEFAULT_APPROVAL_TIMEOUT_SECS


def approval_timeout_notte_secs() -> int:
    """Timeout delle firme del giro notturno da env GAS_APPROVAL_TIMEOUT_NOTTE_SECS
    (default 86400). Valore non numerico o <= 0 → WARN + default (fail-safe §9)."""
    raw = os.environ.get("GAS_APPROVAL_TIMEOUT_NOTTE_SECS")
    if raw is None:
        return DEFAULT_APPROVAL_TIMEOUT_NOTTE_SECS
    try:
        val = int(raw)
        if val > 0:
            return val
    except ValueError:
        pass
    log.warning("GAS_APPROVAL_TIMEOUT_NOTTE_SECS non valido (%r) — uso default %d",
                raw, DEFAULT_APPROVAL_TIMEOUT_NOTTE_SECS)
    return DEFAULT_APPROVAL_TIMEOUT_NOTTE_SECS


def _approval_max_pending() -> int:
    """Tetto da env GAS_APPROVAL_MAX_PENDING (default 5). Valore non numerico
    o <= 0 → WARN + default (fail-safe §9, mai crash)."""
    raw = os.environ.get("GAS_APPROVAL_MAX_PENDING")
    if raw is None:
        return DEFAULT_APPROVAL_MAX_PENDING
    try:
        val = int(raw)
        if val > 0:
            return val
    except ValueError:
        pass
    log.warning("GAS_APPROVAL_MAX_PENDING non valido (%r) — uso default %d",
                raw, DEFAULT_APPROVAL_MAX_PENDING)
    return DEFAULT_APPROVAL_MAX_PENDING


def _serializza_args(tool_args: Union[str, Dict[str, Any]]) -> Optional[str]:
    """Testo verbatim degli argomenti da accodare: stringa → così com'è (deve
    essere un oggetto JSON); dict → serializzato una volta sola. None se non
    serializzabile o non oggetto JSON (fail-closed: niente accodamento)."""
    try:
        if isinstance(tool_args, str):
            args_json = tool_args
            parsed = json.loads(args_json)
        else:
            args_json = json.dumps(tool_args, ensure_ascii=False, sort_keys=True)
            parsed = tool_args
    except (TypeError, ValueError) as e:
        log.warning("approvals: argomenti non serializzabili (%s)", e)
        return None
    if not isinstance(parsed, dict):
        log.warning("approvals: argomenti non sono un oggetto JSON")
        return None
    return args_json


def _uuid_valido(approval_id: Any) -> bool:
    """True solo per un UUID in forma canonica (36 char, minuscolo, con trattini),
    cioè esattamente come lo genera enqueue_approval."""
    if not isinstance(approval_id, str):
        return False
    try:
        return str(uuid.UUID(approval_id)) == approval_id
    except ValueError:
        return False


def _num(v: Any) -> bool:
    return isinstance(v, (int, float)) and not isinstance(v, bool)


def _approval_row_valida(d: Dict[str, Any]) -> bool:
    """True solo se ogni colonna di una riga `approvals` ha il tipo atteso.
    SQLite non impone i tipi (affinità): una riga scritta da SQL grezzo può avere
    tool_args_json BLOB o ts_expiry TEXT. Riga non conforme → la lettura NEGA
    (fail-closed §9, R-c3-1), mai eccezione."""
    return (
        isinstance(d.get("id"), str)
        and isinstance(d.get("tool_name"), str)
        and isinstance(d.get("tool_args_json"), str)
        and isinstance(d.get("tool_args_hash"), str)
        and isinstance(d.get("azione_leggibile"), str)
        and isinstance(d.get("stato"), str)
        and _num(d.get("ts_created"))
        and _num(d.get("ts_expiry"))
        and (d.get("turno_id") is None or isinstance(d.get("turno_id"), str))
        and (d.get("ts_resolved") is None or _num(d.get("ts_resolved")))
        and (d.get("risolto_da") is None or isinstance(d.get("risolto_da"), str))
        and (d.get("telegram_user_id") is None
             or (isinstance(d.get("telegram_user_id"), int)
                 and not isinstance(d.get("telegram_user_id"), bool)))
    )


def default_db_path(root: Union[str, Path]) -> Path:
    """Path di default del DB di memoria: <root>/.gas_memory.db (fuori da git)."""
    return Path(root) / DEFAULT_DB_FILENAME


def _now_iso_da(momento: datetime) -> str:
    """ISO8601 UTC a larghezza fissa: i microsecondi ci sono SEMPRE, anche quando
    valgono 0 (isoformat() li ometterebbe), così il confronto come stringhe dei ts
    (es. la scadenza dei recap, FASE 2.6 fetta 3) segue l'ordine cronologico
    (V-3 bot #213)."""
    return momento.astimezone(timezone.utc).isoformat(timespec="microseconds")


# Nome pubblico per chi usa il formato del diario da fuori (V-2 bot #215).
now_iso_da = _now_iso_da


def _now_iso() -> str:
    """Timestamp ISO8601 in UTC (ordinabile lessicograficamente)."""
    return _now_iso_da(datetime.now(timezone.utc))


class ChiaveNormCollisione(Exception):
    """Sollevata dalla migrazione R-crm-1 quando due (o più) contatti storici
    collassano sulla STESSA ``chiave_norm``: sono duplicati da fondere a mano.
    La migrazione NON fonde nulla in automatico (il merge dei lead è decisione
    UMANA) — blocca l'init e riporta i gruppi in conflitto. Vedi MemoryStore."""


def normalizza_chiave(chiave: Optional[str]) -> str:
    """Canonicalizzazione DETERMINISTICA e PURA della chiave di un contatto, così
    che la STESSA chiave logica risolva SEMPRE allo stesso record ('Anna ' e
    'anna' = lo stesso lead). È la difesa contro i doppioni silenziosi del CRM
    autopilot (la rubrica deduplica sulla colonna derivata ``chiave_norm`` UNIQUE).

    SOLO trasformazioni prevedibili, NIENTE fuzzy / euristica / merge:
      * coercizione a str (robustezza ai tipi non-stringa);
      * normalizzazione Unicode NFKC: unifica le forme di compatibilità (larghezza
        piena 'Ａ'→'A', legature 'ﬁ'→'fi', spazi esotici) così che varianti
        tipograficamente diverse della stessa stringa convergano;
      * collasso di ogni sequenza di whitespace — anche tab/newline — in un
        singolo spazio + trim esterno (tramite ``str.split()``);
      * lower-case, coerente col confronto substring case-insensitive di lettura.

    v1: NESSUNA logica speciale per telefono/email (es. strip del '+' iniziale o
    del dominio): è solo canonicalizzazione LESSICALE. La normalizzazione per-tipo
    è una fetta dedicata futura (lasciata come nota, non implementata).

    Funzione PURA e IDEMPOTENTE: ``normalizza(normalizza(x)) == normalizza(x)``.
    Fail-safe (§9 CLAUDE.md): ``None`` o valore non convertibile → ``""`` (mai
    un'eccezione). La chiave vuota viene poi rifiutata a monte (salva_contatto),
    quindi un input malformato degrada in modo sicuro senza creare un record
    spurio. NB: si applica al CONFRONTO esatto (scrittura + lookup per chiave),
    NON trasforma il substring di lettura in altro (l'asimmetria resta intatta)."""
    if chiave is None:
        return ""
    try:
        testo = str(chiave)
    except Exception:  # pragma: no cover — coercizione difensiva, mai un crash
        return ""
    # NFKC PRIMA del collasso/lower: espande i caratteri di compatibilità (alcuni
    # dei quali sono spazi), così che il successivo split()/lower() produca un
    # punto fisso (idempotenza preservata su input tipografici).
    try:
        testo = unicodedata.normalize("NFKC", testo)
    except (TypeError, ValueError):  # pragma: no cover — input esotico, mai crash
        pass
    return " ".join(testo.split()).lower()


def normalizza_telefono(telefono: Optional[str]) -> str:
    r"""Normalizzazione AGGRESSIVA di un numero di telefono con gate di plausibilità.

    Permette di confrontare due valori testuali (chiave/contatto di un lead) e
    riconoscere che rappresentano lo stesso numero fisico (dedup CRM). NON trasforma
    nomi, email o ID numerici corti/lunghi: il gate di plausibilità li esclude.

    Passi (in ordine):
    - None o "" → "".
    - Normalizzazione Unicode NFKC (stessa tecnica di normalizza_chiave).
    - Il '+' è mantenuto SOLO se è il primo carattere non-spazio; tutte le cifre
      dell'intera stringa vengono estratte, il resto scartato.
    - Se le cifre iniziano con "00" (e non c'era '+') → sostituisce "00" con "+".
    - Gate di plausibilità:
        * Con '+': deve matchare ^\+\d{8,15}$ → restituisce così; altrimenti "".
        * Senza '+' (cifre nude): assume IT (+39) SOLO se:
            - mobile ^3\d{8,9}$ (9-10 cifre) → "+39" + cifre
            - fisso  ^0\d{7,10}$ (8-11 cifre) → "+39" + cifre (lo 0 NON si rimuove)
          Qualsiasi altra sequenza (nomi, email, ID numerici fuori pattern) → "".

    Funzione PURA e FAIL-SAFE: mai solleva. "" = gate non superato (non è un telefono).
    """
    if not telefono:
        return ""
    try:
        testo = str(telefono)
    except Exception:  # pragma: no cover
        return ""
    try:
        testo = unicodedata.normalize("NFKC", testo)
    except (TypeError, ValueError):  # pragma: no cover
        pass
    has_plus = testo.lstrip().startswith("+")
    digits = re.sub(r"[^\d]", "", testo)
    if not has_plus and digits.startswith("00"):
        digits = digits[2:]
        has_plus = True
    if has_plus:
        candidate = "+" + digits
        return candidate if re.match(r"^\+\d{8,15}$", candidate) else ""
    if re.match(r"^3\d{8,9}$", digits):
        return "+39" + digits
    if re.match(r"^0\d{7,10}$", digits):
        return "+39" + digits
    return ""



# R-fts-1: tetto alle parole di una ricerca (il testo arriva dal modello: una query
# enorme non deve costare una MATCH enorme). Parole doppie tolte, ognuna accorciata.
FTS_MAX_TOKEN = 12
FTS_MAX_TOKEN_CHARS = 40
# R-412-1: parole vuote italiane (articoli, preposizioni, congiunzioni, ausiliari). Non
# entrano nella ricerca e non consumano il tetto: nel diario le parole sono in AND, e
# «di»* o «il»* restringevano i risultati invece di aiutarli. Confronto esatto, in minuscolo.
FTS_PAROLE_VUOTE: frozenset = frozenset({
    "a", "ad", "al", "alla", "alle", "agli", "ai", "allo", "che", "chi", "ci", "col", "con",
    "da", "dal", "dalla", "dalle", "dagli", "dai", "dallo", "del", "della", "delle", "degli",
    "dei", "dello", "di", "e", "ed", "è", "gli", "ha", "hai", "ho", "i", "il", "in", "la",
    "le", "lo", "ma", "mi", "ne", "nel", "nella", "nelle", "negli", "nei", "nello", "non",
    "o", "per", "si", "sono", "su", "sul", "sulla", "sulle", "sugli", "sui", "sullo", "ti",
    "tra", "fra", "un", "una", "uno", "vi", "se",
    # R-940-2: elisioni, che \w+ separa dalla parola dopo («dell'avvocato» → dell, avvocato)
    "dell", "nell", "all", "sull", "dall", "l", "c",
})


def _token_fts(token: List[str]) -> List[str]:
    """Prime FTS_MAX_TOKEN parole distinte, ognuna di al massimo FTS_MAX_TOKEN_CHARS, in
    minuscolo. Le parole vuote (FTS_PAROLE_VUOTE) si saltano e non contano nel tetto
    (R-412-1), tranne le sigle: almeno 2 caratteri tutti maiuscoli («AI», «SUI», R-940-1),
    in una ricerca che non è tutta in maiuscolo (R-941-1: «È», «L'», «E» a inizio frase o
    «DI» in un testo urlato restano parole vuote). Se la ricerca è fatta solo di parole
    vuote si tengono quelle, così non resta a vuoto. `token` arriva come scritto
    dall'utente (maiuscole comprese)."""
    urlato = bool(token) and all(t.isupper() for t in token)
    piene = [t for t in token
             if (len(t) >= 2 and t.isupper() and not urlato)
             or t.lower() not in FTS_PAROLE_VUOTE]
    visti: List[str] = []
    for t in (piene or token):
        t = t.lower()[:FTS_MAX_TOKEN_CHARS]
        if t not in visti:
            visti.append(t)
            if len(visti) >= FTS_MAX_TOKEN:
                break
    return visti


class MemoryStore:
    """Accesso al DB di memoria. Connessioni a vita breve (una per operazione):
    semplice, niente stato condiviso fra thread, e ogni metodo è blindato in
    try/except per non far mai crashare GAS (§9)."""

    def __init__(self, db_path: Union[str, Path]) -> None:
        self.db_path: Path = Path(db_path)
        # available = il DB è apribile e lo schema è a posto. Diagnostico: i
        # metodi degradano comunque da soli, ma `gas doctor` potrà leggerlo.
        self.available: bool = False
        # fts_available = l'indice di ricerca testuale FTS5 (Strato A del Vector
        # DB) è attivo. OPZIONALE: alcuni build di SQLite non hanno FTS5; in tal
        # caso resta False e cerca_diario degrada a [] (ricorda ricade su substring).
        self.fts_available: bool = False
        # Se la migrazione R-crm-1 trova duplicati storici sulla stessa chiave_norm
        # NON fonde nulla: blocca l'init e registra qui il dettaglio dei gruppi in
        # conflitto, perché il merge dei lead è una decisione UMANA (diagnostico
        # leggibile da gas doctor / dall'operatore). None = nessuna collisione.
        self.collisione_chiave_norm: Optional[str] = None
        try:
            self.db_path.parent.mkdir(parents=True, exist_ok=True)
            with self._connect() as con:
                self._init_schema(con)
            self.available = True
        except ChiaveNormCollisione as e:
            # available resta False: la memoria NON opera su dati ambigui finché un
            # umano non fonde i duplicati (fail-closed sul merge — §9, mai crash).
            self.collisione_chiave_norm = str(e)
            log.error("MemoryStore: %s — memoria NON operativa finché un umano non "
                      "fonde i duplicati storici", e)
        except (sqlite3.Error, OSError) as e:
            log.warning("MemoryStore: init fallita su %s (%s) — degrado",
                        self.db_path, e)

    # ------------------------------------------------------------------ infra
    def _connect(self) -> sqlite3.Connection:
        """Connessione configurata: foreign key attive, righe come dict-like.
        Timeout per non bloccarsi su un eventuale lock concorrente."""
        con = sqlite3.connect(str(self.db_path), timeout=10)
        con.row_factory = sqlite3.Row
        con.execute("PRAGMA foreign_keys = ON")
        con.execute("PRAGMA recursive_triggers = ON")
        return con

    def _init_schema(self, con: sqlite3.Connection) -> None:
        for ddl in _SCHEMA:
            con.execute(ddl)
        self._ensure_columns(con)
        con.commit()
        # FTS è OPZIONALE e separato: un suo fallimento NON deve mandare in
        # degrado l'intera memoria (la ricerca substring resta come pavimento).
        self._init_fts(con)

    def _init_fts(self, con: sqlite3.Connection) -> None:
        """Indice di ricerca testuale FTS5 sul diario — STRATO A del Vector DB di
        FASE 2: ricerca per parole/radici con ranking BM25, DENTRO lo stesso file
        .db (invariante file singolo: il backup resta una copia del file). È un
        indice DERIVATO external-content (referenzia il diario per rowid, non
        duplica il testo) tenuto in sync da un trigger AFTER INSERT — e basta:
        il diario è append-only, niente UPDATE/DELETE, quindi l'immutabilità resta
        intatta. OPZIONALE e fail-safe: se il build SQLite non espone FTS5,
        fts_available resta False e cerca_diario ritorna [] (ricorda ricade su
        substring). NON solleva: l'errore è confinato qui, l'init principale è già
        committato e self.available NON viene toccato."""
        try:
            con.execute(
                "CREATE VIRTUAL TABLE IF NOT EXISTS diario_fts USING fts5("
                "descrizione, tipo, content='diario', content_rowid='id')"
            )
            con.execute(
                "CREATE TRIGGER IF NOT EXISTS diario_fts_ai AFTER INSERT ON diario "
                "BEGIN INSERT INTO diario_fts(rowid, descrizione, tipo) "
                "VALUES (new.id, new.descrizione, new.tipo); END"
            )
            # Backfill idempotente: indicizza il diario PREESISTENTE (DB legacy o
            # righe scritte prima che l'indice esistesse). 'rebuild' ricostruisce
            # l'indice external-content dalla tabella sorgente.
            con.execute("INSERT INTO diario_fts(diario_fts) VALUES('rebuild')")
            con.commit()
            self.fts_available = True
        except sqlite3.Error as e:
            log.warning("FTS5 non disponibile su %s (%s) — ricerca substring "
                        "come fallback", self.db_path, e)
            self.fts_available = False

    @staticmethod
    def _ensure_columns(con: sqlite3.Connection) -> None:
        """Migrazione idempotente per DB già esistenti (i DB freschi hanno già le
        colonne dal CREATE TABLE). ALTER ADD COLUMN con default NULL: NON
        distruttivo e compatibile con i foreign key (la colonna nasce NULL).
        Sul DB di sviluppo (vuoto) è un no-op; serve per il futuro su VPS.

        R-crm-1 (identità su chiave_norm): garantisce la colonna ``chiave_norm``,
        la BACKFILLA per le righe storiche (deriva da ``chiave``, non tocca altro)
        e crea l'indice UNIQUE — ma SOLO se non ci sono COLLISIONI. Se due righe
        diverse collassano sulla stessa chiave_norm sono duplicati storici: NON si
        fonde nulla e NON si crea l'indice → ChiaveNormCollisione coi gruppi in
        conflitto, perché il merge dei lead è una decisione UMANA (mai automatica).
        ADDITIVA e SICURA: il backfill scrive SOLO la nuova colonna; `chiave` e i
        dati anagrafici restano intatti anche se la migrazione si ferma."""
        cols = {r["name"] for r in con.execute("PRAGMA table_info(contatti)")}
        if "merged_into" not in cols:
            con.execute(
                "ALTER TABLE contatti ADD COLUMN merged_into "
                "INTEGER REFERENCES contatti(id)"
            )
        # V-1 bot #222: non_fidato = 1 se il contatto è stato scritto in un turno che
        # aveva letto testo di terzi. Il pin che lo mostra rende il turno contaminato
        # (la contaminazione non si «ricicla» attraverso la rubrica). Additiva, DEFAULT 0.
        if "non_fidato" not in cols:
            con.execute(
                "ALTER TABLE contatti ADD COLUMN non_fidato INTEGER NOT NULL DEFAULT 0"
            )
        # L'indice si crea QUI, dopo che la colonna esiste di sicuro (sia su DB
        # fresco sia migrato): non può precedere l'ALTER. IF NOT EXISTS → idempotente.
        con.execute(
            "CREATE INDEX IF NOT EXISTS idx_contatti_merged ON contatti(merged_into)"
        )
        # --- R-crm-1: colonna chiave_norm (identità canonica) ---
        if "chiave_norm" not in cols:
            # nullable nell'ALTER (un DB con righe non ammette NOT NULL senza
            # default); il backfill qui sotto la popola subito. I DB freschi ce
            # l'hanno già NOT NULL dal CREATE TABLE: per loro questo ramo non scatta.
            con.execute("ALTER TABLE contatti ADD COLUMN chiave_norm TEXT")
        # Backfill: deriva chiave_norm da `chiave` SOLO per le righe che ne sono
        # prive (NULL). NON tocca nessun altro campo → niente fusione, niente perdita.
        for r in con.execute(
            "SELECT id, chiave FROM contatti WHERE chiave_norm IS NULL"
        ).fetchall():
            con.execute(
                "UPDATE contatti SET chiave_norm = ? WHERE id = ?",
                (normalizza_chiave(r["chiave"]), r["id"]),
            )
        # Rilevamento COLLISIONI prima dell'indice UNIQUE: più righe sulla stessa
        # chiave_norm = duplicati storici da fondere a mano. STOP GATE R-crm-1:
        # non fondere, non creare l'indice, riportare i gruppi e fermarsi.
        collisioni = con.execute(
            "SELECT chiave_norm AS k, COUNT(*) AS c, GROUP_CONCAT(id) AS ids "
            "FROM contatti WHERE chiave_norm IS NOT NULL "
            "GROUP BY chiave_norm HAVING c > 1 ORDER BY k"
        ).fetchall()
        if collisioni:
            dettaglio = "; ".join(
                f"{row['k']!r} → righe {row['ids']}" for row in collisioni
            )
            raise ChiaveNormCollisione(
                "migrazione chiave_norm bloccata: duplicati storici sulla stessa "
                f"chiave normalizzata, da fondere MANUALMENTE ({dettaglio})"
            )
        # Zero collisioni → l'unicità dell'identità è imponibile. IF NOT EXISTS →
        # idempotente (DB fresco e DB migrato pulito passano entrambi di qui).
        con.execute(
            "CREATE UNIQUE INDEX IF NOT EXISTS idx_contatti_chiave_norm "
            "ON contatti(chiave_norm)"
        )
        # Fetta 1 auto-apprendimento: colonne fonte e turno_id nel diario.
        # ADDITIVO/NULLABLE: le righe vecchie restano NULL (nessun backfill —
        # non si inventa una fonte per eventi passati). Trigger immutabilità
        # intatti: ALTER ADD COLUMN non tocca trigger esistenti.
        diario_cols = {r["name"] for r in con.execute("PRAGMA table_info(diario)")}
        if "fonte" not in diario_cols:
            con.execute("ALTER TABLE diario ADD COLUMN fonte TEXT")
        if "turno_id" not in diario_cols:
            con.execute("ALTER TABLE diario ADD COLUMN turno_id TEXT")

    @staticmethod
    def _rows(cur: sqlite3.Cursor) -> List[Dict[str, Any]]:
        return [dict(r) for r in cur.fetchall()]

    # --------------------------------------------------------------- scritture
    def append_diario(self, tipo: str, descrizione: str,
                      contatto_id: Optional[int] = None,
                      fonte: Optional[str] = None,
                      turno_id: Optional[str] = None) -> Optional[int]:
        """Aggiunge un evento al diario (append-only). Ritorna l'id della riga,
        o None in caso di degrado. MAI UPDATE/DELETE: questo è l'unico ingresso.
        fonte: chi ha prodotto l'evento ('kernel'|'utente'|'modello'), None=sconosciuto.
        turno_id: uuid4 del turno corrente, None per eventi fuori turno."""
        # Fetta C: guard su fonte — valore non ammesso → WARN + NULL (fail-safe §9)
        if fonte is not None and fonte not in FONTI_AMMESSE:
            log.warning("append_diario: fonte non ammessa %r (salvato NULL)", fonte)
            fonte = None
        try:
            with self._connect() as con:
                cur = con.execute(
                    "INSERT INTO diario (ts, tipo, descrizione, contatto_id, fonte, turno_id) "
                    "VALUES (?, ?, ?, ?, ?, ?)",
                    (_now_iso(), tipo, descrizione, contatto_id, fonte, turno_id),
                )
                con.commit()
                return int(cur.lastrowid)
        except (sqlite3.Error, OSError) as e:
            log.warning("append_diario fallita (%s): %s", self.db_path, e)
            return None

    def upsert_contatto(self, chiave: str, nome: Optional[str] = None,
                        contatto: Optional[str] = None,
                        stato: Optional[str] = None,
                        prossima_azione: Optional[str] = None,
                        note: Optional[str] = None,
                        non_fidato: bool = False) -> Optional[int]:
        """Inserisce o aggiorna un lead, identificato dalla `chiave` (es. handle
        social / email / telefono normalizzato). In INSERT lo stato è quello
        passato o STATO_DEFAULT. In conflitto si aggiornano SOLO i campi
        anagrafici passati (non-None); lo stato NON si tocca qui: la transizione
        passa SOLO da update_stato_contatto (separazione identità vs. ciclo di
        vita). Con `non_fidato=True` (scrittura da un turno che ha letto testo di
        terzi) il segno «non fidato» va sul lead canonico NELLA STESSA transazione
        dell'upsert (secondo passaggio di M1 sulla #463): o tutti e due, o nessuno.
        Il segno non si toglie mai qui. Ritorna l'id del contatto, o None in degrado."""
        if stato is not None and stato not in STATI_CONTATTO:
            raise ValueError(f"stato non valido: {stato!r} (ammessi: {STATI_CONTATTO})")
        # `chiave` resta AS-ENTERED (grafia originale conservata); l'identità è la
        # forma canonica chiave_norm: 'Anna ' e 'anna' condividono chiave_norm →
        # un solo record (anti-doppioni CRM), ma la grafia digitata resta leggibile.
        chiave_in = "" if chiave is None else str(chiave)
        chiave_norm = normalizza_chiave(chiave)
        now = _now_iso()
        try:
            with self._connect() as con:
                # ON CONFLICT(chiave_norm): il conflitto è sull'IDENTITÀ canonica.
                # In update NON si tocca `chiave` → si preserva la PRIMA grafia vista.
                con.execute(
                    "INSERT INTO contatti "
                    "(chiave, chiave_norm, nome, contatto, stato, prossima_azione, "
                    " note, creato_il, aggiornato_il) "
                    "VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?) "
                    "ON CONFLICT(chiave_norm) DO UPDATE SET "
                    "  nome = COALESCE(excluded.nome, contatti.nome), "
                    "  contatto = COALESCE(excluded.contatto, contatti.contatto), "
                    "  prossima_azione = COALESCE(excluded.prossima_azione, contatti.prossima_azione), "
                    "  note = COALESCE(excluded.note, contatti.note), "
                    "  aggiornato_il = excluded.aggiornato_il",
                    (chiave_in, chiave_norm, nome, contatto, stato or STATO_DEFAULT,
                     prossima_azione, note, now, now),
                )
                if non_fidato:
                    # il segno va sul canonico E sulla riga scritta: se la chiave è di una
                    # lapide, il dato finisce lì (secondo passaggio di M1 sulla #467, 3)
                    c = self._risolvi_canonico(con, chiave_norm)
                    if c is not None:
                        con.execute("UPDATE contatti SET non_fidato = 1 "
                                    "WHERE id = ? OR chiave_norm = ?",
                                    (int(c["id"]), chiave_norm))
                con.commit()
                row = con.execute(
                    "SELECT id FROM contatti WHERE chiave_norm = ?", (chiave_norm,)
                ).fetchone()
                return int(row["id"]) if row else None
        except (sqlite3.Error, OSError) as e:
            log.warning("upsert_contatto fallita (%s): %s", self.db_path, e)
            return None

    def update_stato_contatto(self, contatto_id: int, nuovo_stato: str,
                             prossima_azione: Optional[str] = None,
                             non_fidato: bool = False) -> bool:
        """Transizione di stato di un lead (regola aggiorna/invalida). Aggiorna
        anche ultimo_contatto e aggiornato_il (un cambio di stato è un'interazione).
        Con `non_fidato=True` il segno «non fidato» va sulla stessa riga nello stesso
        UPDATE (secondo passaggio di M1 sulla #463); il segno non si toglie mai qui.
        Ritorna True se una riga è stata aggiornata, False altrimenti/in degrado."""
        if nuovo_stato not in STATI_CONTATTO:
            raise ValueError(f"stato non valido: {nuovo_stato!r} (ammessi: {STATI_CONTATTO})")
        now = _now_iso()
        try:
            with self._connect() as con:
                cur = con.execute(
                    "UPDATE contatti SET "
                    "  stato = ?, ultimo_contatto = ?, aggiornato_il = ?, "
                    "  prossima_azione = COALESCE(?, prossima_azione), "
                    "  non_fidato = CASE WHEN ? THEN 1 ELSE non_fidato END "
                    "WHERE id = ?",
                    (nuovo_stato, now, now, prossima_azione, 1 if non_fidato else 0,
                     contatto_id),
                )
                con.commit()
                return cur.rowcount > 0
        except (sqlite3.Error, OSError) as e:
            log.warning("update_stato_contatto fallita (%s): %s", self.db_path, e)
            return False

    def unisci_contatti(self, chiave_da: str, chiave_verso: str) -> Optional[int]:
        """Fonde due schede dello STESSO lead salvato con chiavi DIVERSE (R-crm-1b:
        es. 'anna@ex.com' e 'Anna', che normalizza_chiave non unisce e non deve).
        MERGE A LAPIDE, non distruttivo e COMPATIBILE con l'immutabilità del diario:

          1. l'anagrafica MANCANTE del canonico ('verso') viene completata con i
             dati del doppione ('da') — solo i campi NULL, via COALESCE;
          2. eventuali lapidi che puntavano a 'da' vengono ri-puntate al canonico
             (invariante: ogni lapide punta SEMPRE a un canonico vivo, catena
             profonda al più 1);
          3. 'da' viene marcato come lapide (merged_into = id del canonico).

        NESSUN UPDATE/DELETE sul diario: gli eventi di 'da' restano e confluiscono
        nella storia del canonico via diario_di_contatto. Lo STATO del funnel NON
        si tocca (resta quello del canonico): la transizione passa SOLO da
        update_stato_contatto. Idempotente: fondere ciò che è già fuso, o un lead
        in se stesso, è un no-op. Ritorna l'id del lead canonico, o None se una
        delle due chiavi non esiste / in degrado (§9)."""
        try:
            with self._connect() as con:
                verso = self._risolvi_canonico(con, normalizza_chiave(chiave_verso))
                da = self._risolvi_canonico(con, normalizza_chiave(chiave_da))
                if verso is None or da is None:
                    return None
                canonico_id, da_id = int(verso["id"]), int(da["id"])
                if da_id == canonico_id:
                    return canonico_id  # già lo stesso lead: no-op idempotente
                now = _now_iso()
                # V-1 bot #222: un doppione non fidato rende non fidato il canonico.
                if da.get("non_fidato"):
                    con.execute("UPDATE contatti SET non_fidato = 1 WHERE id = ?",
                                (canonico_id,))
                # 1) completa l'anagrafica del canonico dai campi del doppione
                con.execute(
                    "UPDATE contatti SET "
                    "  nome = COALESCE(nome, ?), "
                    "  contatto = COALESCE(contatto, ?), "
                    "  prossima_azione = COALESCE(prossima_azione, ?), "
                    "  note = COALESCE(note, ?), "
                    "  aggiornato_il = ? "
                    "WHERE id = ?",
                    (da.get("nome"), da.get("contatto"), da.get("prossima_azione"),
                     da.get("note"), now, canonico_id),
                )
                # 2) ri-punta al canonico le lapidi che puntavano al doppione
                con.execute(
                    "UPDATE contatti SET merged_into = ? WHERE merged_into = ?",
                    (canonico_id, da_id),
                )
                # 3) marca il doppione come lapide del canonico
                con.execute(
                    "UPDATE contatti SET merged_into = ?, aggiornato_il = ? "
                    "WHERE id = ?",
                    (canonico_id, now, da_id),
                )
                con.commit()
                return canonico_id
        except (sqlite3.Error, OSError) as e:
            log.warning("unisci_contatti fallita (%s): %s", self.db_path, e)
            return None

    def unisci_contatti_con_snapshot(
        self, chiave_da: str, chiave_verso: str
    ) -> Optional[Dict[str, Any]]:
        """Merge atomico con rete di sicurezza (R-crm-1b Fetta 1, comando umano CLI).

        Identico a unisci_contatti (lapide, COALESCE, ri-punta lapidi esistenti) ma
        aggiunge due INSERT nel diario COME PRIMA COSA della stessa transazione:
          - 'merge_snapshot': snapshot integrale JSON del record 'da' (pre-merge);
          - 'merge_evento': riepilogo campi riempiti e conflitti.

        FAIL-SAFE (invariante non opzionale): se i write sul diario falliscono,
        l'intera transazione fa ROLLBACK automatico → rubrica invariata. Garantito
        dal fatto che tutti gli INSERT/UPDATE sono nello stesso 'with con:' SQLite.

        Ritorna un dict {canonico_id, campi_riempiti, conflitti, no_op} oppure None
        in caso di chiave mancante o degrado (§9). 'no_op=True' = lead già identici.
        """
        try:
            with self._connect() as con:
                verso = self._risolvi_canonico(con, normalizza_chiave(chiave_verso))
                da = self._risolvi_canonico(con, normalizza_chiave(chiave_da))
                if verso is None or da is None:
                    return None
                canonico_id, da_id = int(verso["id"]), int(da["id"])
                if da_id == canonico_id:
                    return {"canonico_id": canonico_id, "campi_riempiti": [],
                            "conflitti": [], "no_op": True}

                # Calcola preview (campi da riempire e conflitti)
                campi_testo = ("nome", "contatto", "prossima_azione", "note")
                campi_riempiti: List[Tuple[str, str]] = []
                conflitti: List[Tuple[str, str, str]] = []
                for campo in campi_testo:
                    v_val = verso.get(campo) or ""
                    d_val = da.get(campo) or ""
                    if not v_val and d_val:
                        campi_riempiti.append((campo, d_val))
                    elif v_val and d_val and v_val != d_val:
                        conflitti.append((campo, v_val, d_val))

                now = _now_iso()

                # RETE DI SICUREZZA: snapshot di 'da' NEL DIARIO prima di ogni UPDATE
                snapshot_desc = (
                    f"MERGE SNAPSHOT — lead '{chiave_da}' (id={da_id}) fuso in "
                    f"'{chiave_verso}' (id={canonico_id}). "
                    f"Snapshot: {json.dumps(dict(da), ensure_ascii=False, default=str)}"
                )
                con.execute(
                    "INSERT INTO diario (ts, tipo, descrizione, contatto_id) "
                    "VALUES (?, ?, ?, ?)",
                    (now, "merge_snapshot", snapshot_desc, da_id),
                )
                evento_desc = (
                    f"Merge: '{chiave_da}' → lapide di '{chiave_verso}' "
                    f"(id={canonico_id}). Riempiti: {[c for c, _ in campi_riempiti]}. "
                    f"Conflitti (verso vince): {[(c, v) for c, v, _ in conflitti]}."
                )
                con.execute(
                    "INSERT INTO diario (ts, tipo, descrizione, contatto_id) "
                    "VALUES (?, ?, ?, ?)",
                    (now, "merge_evento", evento_desc, canonico_id),
                )

                # 1) completa anagrafica del canonico dai campi del doppione
                con.execute(
                    "UPDATE contatti SET "
                    "  nome = COALESCE(nome, ?), "
                    "  contatto = COALESCE(contatto, ?), "
                    "  prossima_azione = COALESCE(prossima_azione, ?), "
                    "  note = COALESCE(note, ?), "
                    "  aggiornato_il = ? "
                    "WHERE id = ?",
                    (da.get("nome"), da.get("contatto"), da.get("prossima_azione"),
                     da.get("note"), now, canonico_id),
                )
                # 2) ri-punta al canonico le lapidi che puntavano al doppione
                con.execute(
                    "UPDATE contatti SET merged_into = ? WHERE merged_into = ?",
                    (canonico_id, da_id),
                )
                # 3) marca il doppione come lapide del canonico
                con.execute(
                    "UPDATE contatti SET merged_into = ?, aggiornato_il = ? "
                    "WHERE id = ?",
                    (canonico_id, now, da_id),
                )
                con.commit()
                return {
                    "canonico_id": canonico_id,
                    "campi_riempiti": campi_riempiti,
                    "conflitti": conflitti,
                    "no_op": False,
                }
        except (sqlite3.Error, OSError) as e:
            log.warning("unisci_contatti_con_snapshot fallita (%s): %s",
                        self.db_path, e)
            return None

    # ---------------------------------------------------------------- letture
    @staticmethod
    def _risolvi_canonico(con: sqlite3.Connection, chiave: str
                          ) -> Optional[Dict[str, Any]]:
        """Risolve una chiave GIÀ normalizzata (confronto su chiave_norm) al record
        CANONICO, seguendo la catena merged_into fino al lead vivo. Bounded da un
        set di id visti (anti-ciclo difensivo, anche se l'invariante tiene la catena
        a 1). Ritorna None se la chiave non esiste."""
        row = con.execute(
            "SELECT * FROM contatti WHERE chiave_norm = ?", (chiave,)
        ).fetchone()
        if row is None:
            return None
        visti = set()
        while row["merged_into"] is not None and int(row["id"]) not in visti:
            visti.add(int(row["id"]))
            nxt = con.execute(
                "SELECT * FROM contatti WHERE id = ?", (row["merged_into"],)
            ).fetchone()
            if nxt is None:
                break
            row = nxt
        return dict(row)

    def diario_recente(self, n: int = 20) -> List[Dict[str, Any]]:
        """Ultimi n eventi del diario, dal più recente. [] in degrado."""
        try:
            with self._connect() as con:
                cur = con.execute(
                    "SELECT * FROM diario ORDER BY id DESC LIMIT ?", (n,)
                )
                return self._rows(cur)
        except (sqlite3.Error, OSError) as e:
            log.warning("diario_recente fallita (%s): %s", self.db_path, e)
            return []

    def ultimo_diario_per_tipo(self, tipo: str,
                               fonte: Optional[str] = None) -> Optional[Dict[str, Any]]:
        """L'evento PIÙ RECENTE del diario con quel `tipo` esatto (es. 'recap' della
        riflessione di fine task, FASE 2.6) e, se data, con quella `fonte` esatta.
        None se assente o in degrado."""
        try:
            with self._connect() as con:
                if fonte is None:
                    row = con.execute(
                        "SELECT * FROM diario WHERE tipo = ? ORDER BY id DESC LIMIT 1",
                        (tipo,),
                    ).fetchone()
                else:
                    row = con.execute(
                        "SELECT * FROM diario WHERE tipo = ? AND fonte = ? "
                        "ORDER BY id DESC LIMIT 1",
                        (tipo, fonte),
                    ).fetchone()
                return dict(row) if row is not None else None
        except (sqlite3.Error, OSError) as e:
            log.warning("ultimo_diario_per_tipo fallita (%s): %s", self.db_path, e)
            return None

    def diario_per_tipo_dal(self, tipo: str, fonte: str, dal_ts: str,
                            n: int = 30) -> List[Dict[str, Any]]:
        """Gli ultimi `n` eventi con quel `tipo` e quella `fonte` esatti e ts >= `dal_ts`
        (ISO UTC, ordinabile come stringa), dal più recente. Serve a scegliere il
        recap pertinente non scaduto (FASE 2.6 fetta 3). SOLA LETTURA; [] in degrado."""
        try:
            with self._connect() as con:
                cur = con.execute(
                    "SELECT * FROM diario WHERE tipo = ? AND fonte = ? AND ts >= ? "
                    "ORDER BY id DESC LIMIT ?",
                    (tipo, fonte, str(dal_ts), int(n)),
                )
                return self._rows(cur)
        except (sqlite3.Error, OSError, TypeError, ValueError) as e:
            log.warning("diario_per_tipo_dal fallita (%s): %s", self.db_path, e)
            return []

    def diario_tutto(self) -> List[Dict[str, Any]]:
        """TUTTE le voci del diario in ordine cronologico (id crescente), in SOLA
        LETTURA. Serve alla RICOSTRUZIONE dell'indice vettoriale (cache derivata,
        modulo vectors.py): legge l'intero diario senza modificarlo, quindi
        l'immutabilità append-only resta INTATTA (nessun UPDATE/DELETE, nessun nuovo
        path di scrittura). [] in degrado. NB: a differenza di diario_recente è
        SENZA LIMIT — pensato per il rebuild batch, non per l'iniezione nel contesto."""
        try:
            with self._connect() as con:
                cur = con.execute("SELECT * FROM diario ORDER BY id ASC")
                return self._rows(cur)
        except (sqlite3.Error, OSError) as e:
            log.warning("diario_tutto fallita (%s): %s", self.db_path, e)
            return []

    def diario_dopo(self, after_id: int, limit: int = 64) -> List[Dict[str, Any]]:
        """Voci del diario con id > after_id, in ordine crescente, fino a `limit`,
        in SOLA LETTURA. È il lettore INCREMENTALE del catch-up indexing vettoriale:
        indicizza solo le righe NUOVE oltre un watermark, senza rileggere tutto il
        diario ad ogni turno. Immutabilità intatta (nessuna scrittura). [] in degrado."""
        try:
            with self._connect() as con:
                cur = con.execute(
                    "SELECT * FROM diario WHERE id > ? ORDER BY id ASC LIMIT ?",
                    (int(after_id), int(limit)),
                )
                return self._rows(cur)
        except (sqlite3.Error, OSError, TypeError, ValueError) as e:
            log.warning("diario_dopo fallita (%s): %s", self.db_path, e)
            return []

    def get_diario(self, diario_id: int) -> Optional[Dict[str, Any]]:
        """Una riga del diario per id (con contatto_id), o None se assente/in degrado.
        SOLA LETTURA. Serve ad arricchire uno snippet di retrieval con lo stato
        CORRENTE del lead collegato (la riga di diario porta il contatto_id)."""
        try:
            with self._connect() as con:
                row = con.execute(
                    "SELECT * FROM diario WHERE id = ?", (int(diario_id),)
                ).fetchone()
                return dict(row) if row else None
        except (sqlite3.Error, OSError, TypeError, ValueError) as e:
            log.warning("get_diario fallita (%s): %s", self.db_path, e)
            return None

    @staticmethod
    def _fts_match(testo: str) -> str:
        """Costruisce una query MATCH FTS5 SICURA da testo libero: estrae i soli
        token alfanumerici (Unicode-aware) e li mette ciascuno tra virgolette con
        suffisso '*' (prefix match: 'ann' trova 'Anna'), in AND implicito. Le
        virgolette neutralizzano i caratteri speciali della sintassi FTS5
        (operatori AND/OR/NOT, parentesi, ecc.) → nessun errore di sintassi su
        input arbitrario dell'utente. '' se non c'è alcun token (→ nessuna ricerca)."""
        token = _token_fts(re.findall(r"\w+", str(testo or ""), flags=re.UNICODE))
        if not token:
            return ""
        return " ".join(f'"{t}"*' for t in token)

    def cerca_diario(self, testo: str, n: int = 10) -> List[Dict[str, Any]]:
        """Ricerca testuale sul diario via FTS5 (Strato A del Vector DB): per
        parole/radici, ordinata per pertinenza (BM25, più pertinente prima).
        Ritorna le righe complete del diario. [] se FTS è assente, la query è
        vuota di token, o in degrado (§9): in tutti questi casi chi chiama
        (ricorda) ricade sulla ricerca substring storica."""
        if not self.fts_available:
            return []
        match = self._fts_match(testo)
        if not match:
            return []
        try:
            with self._connect() as con:
                cur = con.execute(
                    "SELECT d.* FROM diario_fts f JOIN diario d ON d.id = f.rowid "
                    "WHERE diario_fts MATCH ? ORDER BY bm25(diario_fts) LIMIT ?",
                    (match, n),
                )
                return self._rows(cur)
        except (sqlite3.Error, OSError) as e:
            log.warning("cerca_diario fallita (%s): %s", self.db_path, e)
            return []

    def diario_di_contatto(self, contatto_id: int) -> List[Dict[str, Any]]:
        """Tutti gli eventi del diario legati a un contatto, dal più recente."""
        try:
            with self._connect() as con:
                # Include anche gli eventi delle LAPIDI fuse in questo contatto
                # (merge a lapide R-crm-1b): la storia del canonico abbraccia il
                # passato dei doppioni assorbiti, senza toccare il diario immutabile.
                cur = con.execute(
                    "SELECT * FROM diario WHERE contatto_id = ? "
                    "OR contatto_id IN (SELECT id FROM contatti WHERE merged_into = ?) "
                    "ORDER BY id DESC",
                    (contatto_id, contatto_id),
                )
                return self._rows(cur)
        except (sqlite3.Error, OSError) as e:
            log.warning("diario_di_contatto fallita (%s): %s", self.db_path, e)
            return []

    def get_contatto(self, contatto_id: int) -> Optional[Dict[str, Any]]:
        """Un contatto per id, o None se assente/in degrado."""
        try:
            with self._connect() as con:
                row = con.execute(
                    "SELECT * FROM contatti WHERE id = ?", (contatto_id,)
                ).fetchone()
                return dict(row) if row else None
        except (sqlite3.Error, OSError) as e:
            log.warning("get_contatto fallita (%s): %s", self.db_path, e)
            return None

    def get_contatto_per_chiave(self, chiave: str) -> Optional[Dict[str, Any]]:
        """Un contatto per la sua chiave logica (es. email/handle), o None se
        assente/in degrado. Lookup esatto sull'indice UNIQUE `chiave_norm`: è la
        via canonica per risolvere chiave -> contatto. La chiave in input viene
        canonicalizzata (stesso normalizza_chiave dell'upsert) così che il lookup
        risolva alla stessa identità logica con cui è stata scritta, a prescindere
        da maiuscole/spazi/forma Unicode. Se la chiave appartiene a una LAPIDE
        (lead fuso, R-crm-1b), segue il puntatore e ritorna il lead CANONICO: una
        vecchia chiave continua a risolvere al lead vivo dopo un merge."""
        try:
            chiave = normalizza_chiave(chiave)
            with self._connect() as con:
                return self._risolvi_canonico(con, chiave)
        except (sqlite3.Error, OSError) as e:
            log.warning("get_contatto_per_chiave fallita (%s): %s", self.db_path, e)
            return None

    def marca_contatto_non_fidato(self, chiave: str) -> bool:
        """V-1 bot #222: segna il lead (canonico) come scritto da un turno che aveva
        letto testo di terzi. Il segno non si toglie da sé. True se segnato; False se
        il contatto non esiste o in degrado (§9)."""
        try:
            with self._connect() as con:
                c = self._risolvi_canonico(con, normalizza_chiave(chiave))
                if c is None:
                    return False
                con.execute("UPDATE contatti SET non_fidato = 1 WHERE id = ?", (int(c["id"]),))
                con.commit()
                return True
        except (sqlite3.Error, OSError, TypeError, ValueError) as e:
            log.warning("marca_contatto_non_fidato fallita (%s): %s", self.db_path, e)
            return False

    def togli_segno_non_fidato(self, chiave: str,
                               atteso: Optional[Dict[str, Any]] = None) -> Optional[str]:
        """R-bot222-1: l'operatore (solo comando umano, MAI tool dell'agente) dichiara
        fidato un lead segnato «non fidato». Nella STESSA transazione scrive una riga
        di diario 'contatto_fidato' (traccia di chi e quando). Con `atteso` (la scheda
        mostrata all'operatore) il segno si toglie SOLO se il lead è ancora identico
        (V-1 bot #224: un turno contaminato può riscriverlo tra scheda e conferma).
        Ritorna la chiave canonica, oppure None se il contatto non esiste, è cambiato
        o in degrado (§9)."""
        try:
            with self._connect() as con:
                # BEGIN IMMEDIATE: confronto con la scheda e scritture nello stesso lock
                con.execute("BEGIN IMMEDIATE")
                c = self._risolvi_canonico(con, normalizza_chiave(chiave))
                if c is None:
                    con.rollback()
                    return None
                if atteso is not None and dict(c) != dict(atteso):
                    con.rollback()
                    return None
                cid = int(c["id"])
                con.execute(
                    "INSERT INTO diario (ts, tipo, descrizione, contatto_id) "
                    "VALUES (?, ?, ?, ?)",
                    (_now_iso(), "contatto_fidato",
                     f"Operatore: tolto il segno «non fidato» dal lead id={cid}", cid),
                )
                con.execute("UPDATE contatti SET non_fidato = 0 WHERE id = ?", (cid,))
                con.commit()
                return str(c["chiave"])
        except (sqlite3.Error, OSError, TypeError, ValueError) as e:
            log.warning("togli_segno_non_fidato fallita (%s): %s", self.db_path, e)
            return None

    def lista_contatti(self, filtro_stato: Optional[str] = None
                      ) -> List[Dict[str, Any]]:
        """Elenco contatti VIVI, opzionalmente filtrato per stato (es. solo gli
        attivi). [] in degrado. Ordinati per ultimo aggiornamento decrescente. Le
        LAPIDI (lead fusi, merged_into valorizzato) sono ESCLUSE: l'elenco, il pin
        always-on e la ricerca substring vedono solo i lead canonici, mai i
        doppioni assorbiti. Per CONTARE i lead usare leggi_contatti (R-454-1)."""
        contatti = self.leggi_contatti(filtro_stato)
        return [] if contatti is None else contatti

    def leggi_contatti(self, filtro_stato: Optional[str] = None,
                       includi_lapidi: bool = False
                       ) -> Optional[List[Dict[str, Any]]]:
        """Come lista_contatti, ma None se la lettura fallisce (R-454-1 / V-2 bot
        #241: DB bloccato fra due letture). [] vuol dire davvero «nessun contatto»:
        chi conta i lead (resoconto del mattino, `ricorda fermi`) non deve scambiare
        un errore per «0 lead». Con includi_lapidi=True tornano anche i lead fusi
        (merged_into valorizzato): servono al kernel per riconoscere i dati dei
        clienti da non dare ai cervelli non forti. Frammenti SQL costanti, il valore
        dello stato resta parametrizzato. SOLA LETTURA, mai solleva."""
        try:
            with self._connect() as con:
                vivi = "" if includi_lapidi else "merged_into IS NULL"
                if filtro_stato is not None:
                    dove = "stato = ?" + (f" AND {vivi}" if vivi else "")
                    cur = con.execute(
                        f"SELECT * FROM contatti WHERE {dove} "
                        "ORDER BY aggiornato_il DESC", (filtro_stato,),
                    )
                else:
                    dove = f"WHERE {vivi} " if vivi else ""
                    cur = con.execute(
                        f"SELECT * FROM contatti {dove}ORDER BY aggiornato_il DESC"
                    )
                return self._rows(cur)
        except (sqlite3.Error, OSError) as e:
            log.warning("lettura dei contatti fallita (%s): %s", self.db_path, e)
            return None

    # -------------------------------------------------- rilevamento duplicati
    @staticmethod
    def _is_email(valore: Optional[str]) -> bool:
        """Pattern email minimale: almeno un carattere prima di '@', dominio con
        almeno un punto e parte finale non vuota. PURO e FAIL-SAFE: mai solleva."""
        if not valore:
            return False
        s = str(valore).strip()
        at = s.rfind("@")
        if at <= 0:
            return False
        domain = s[at + 1:]
        dot = domain.rfind(".")
        return dot > 0 and bool(domain[dot + 1:].strip())

    def rileva_duplicati_email(self) -> List[Dict[str, Any]]:
        """SOLA LETTURA sui contatti: trova coppie di schede VIVE che condividono
        la stessa email (confrontando `chiave_norm` e il campo `contatto` di ciascuna,
        normalizzati con normalizza_chiave). Match SOLO su email (pattern '@'+dominio);
        nomi e testo generico non generano segnali. Per ogni coppia trovata scrive
        al più UNA riga nel diario (tipo 'sospetto_duplicato_email', idempotente:
        token stabile '[k=<email>|<id_lo>-<id_hi>]' nella descrizione; pre-check
        SELECT prima di ogni append; FAIL-OPEN §9 se il pre-check degrada). Ritorna
        la lista COMPLETA delle coppie correnti (mai soppressa dal pre-check).
        [] in degrado (§9)."""
        if not self.available:
            return []
        try:
            with self._connect() as con:
                righe = self._rows(con.execute(
                    "SELECT id, chiave, chiave_norm, contatto "
                    "FROM contatti WHERE merged_into IS NULL"
                ))
        except (sqlite3.Error, OSError) as e:
            log.warning("rileva_duplicati_email: lettura contatti fallita (%s): %s",
                        self.db_path, e)
            return []
        # Indice email_norm → {id: {id, chiave}} (dedup per id, ignora sorgente)
        email_idx: Dict[str, Dict[int, Dict[str, Any]]] = {}
        for r in righe:
            for raw in (r.get("chiave_norm"), r.get("contatto")):
                norm = normalizza_chiave(raw)
                if self._is_email(norm):
                    email_idx.setdefault(norm, {})[int(r["id"])] = {
                        "id": int(r["id"]), "chiave": r["chiave"]
                    }
        # Coppie: email con ≥2 contatti distinti
        coppie: List[Dict[str, Any]] = []
        for email, per_id in email_idx.items():
            schede = list(per_id.values())
            if len(schede) < 2:
                continue
            for i in range(len(schede)):
                for j in range(i + 1, len(schede)):
                    a, b = schede[i], schede[j]
                    id_lo, id_hi = min(a["id"], b["id"]), max(a["id"], b["id"])
                    idem_token = f"[k={email}|{id_lo}-{id_hi}]"
                    descr = (
                        f"sospetto duplicato: {a['chiave']!r} ~ {b['chiave']!r}"
                        f" (email {email}) {idem_token}"
                    )
                    coppie.append({
                        "chiave_a": a["chiave"], "id_a": a["id"],
                        "chiave_b": b["chiave"], "id_b": b["id"],
                        "email": email,
                    })
                    # Idempotency pre-check: skip append if this pair already logged.
                    _do_append = True
                    try:
                        _pat = (
                            "%" + idem_token.replace("%", r"\%").replace("_", r"\_") + "%"
                        )
                        with self._connect() as _con:
                            _row = _con.execute(
                                "SELECT 1 FROM diario WHERE tipo=?"
                                " AND descrizione LIKE ? ESCAPE '\\' LIMIT 1",
                                ("sospetto_duplicato_email", _pat),
                            ).fetchone()
                        if _row is not None:
                            _do_append = False
                    except (sqlite3.Error, OSError) as _e:
                        log.warning(
                            "rileva_duplicati_email: pre-check idempotenza fallito"
                            " (%s): %s", self.db_path, _e,
                        )
                        # FAIL-OPEN §9: append comunque
                    if _do_append:
                        self.append_diario("sospetto_duplicato_email", descr)
        return coppie

    def rileva_duplicati_telefono(self) -> List[Dict[str, Any]]:
        """SOLA LETTURA sui contatti: trova coppie di schede VIVE che condividono
        lo stesso numero di telefono normalizzato (confrontando `chiave_norm` e il
        campo `contatto` di ciascuna con normalizza_telefono). Match SOLO su valori
        plausibilmente un telefono; nomi, email e ID numerici non generano segnali.
        Per ogni coppia trovata scrive al più UNA riga nel diario (tipo
        'sospetto_duplicato_telefono', idempotente: token stabile
        '[k=<telefono>|<id_lo>-<id_hi>]' nella descrizione; pre-check SELECT prima
        di ogni append; FAIL-OPEN §9 se il pre-check degrada). Ritorna la lista
        COMPLETA delle coppie correnti (mai soppressa dal pre-check).
        [] in degrado (§9)."""
        if not self.available:
            return []
        try:
            with self._connect() as con:
                righe = self._rows(con.execute(
                    "SELECT id, chiave, chiave_norm, contatto "
                    "FROM contatti WHERE merged_into IS NULL"
                ))
        except (sqlite3.Error, OSError) as e:
            log.warning("rileva_duplicati_telefono: lettura contatti fallita (%s): %s",
                        self.db_path, e)
            return []
        # Indice telefono_norm → {id: {id, chiave}} (dedup per id, ignora sorgente)
        tel_idx: Dict[str, Dict[int, Dict[str, Any]]] = {}
        for r in righe:
            for raw in (r.get("chiave_norm"), r.get("contatto")):
                norm = normalizza_telefono(raw)
                if norm:
                    tel_idx.setdefault(norm, {})[int(r["id"])] = {
                        "id": int(r["id"]), "chiave": r["chiave"]
                    }
        # Coppie: telefono con ≥2 schede distinte
        coppie: List[Dict[str, Any]] = []
        for telefono, per_id in tel_idx.items():
            schede = list(per_id.values())
            if len(schede) < 2:
                continue
            for i in range(len(schede)):
                for j in range(i + 1, len(schede)):
                    a, b = schede[i], schede[j]
                    id_lo, id_hi = min(a["id"], b["id"]), max(a["id"], b["id"])
                    idem_token = f"[k={telefono}|{id_lo}-{id_hi}]"
                    descr = (
                        f"sospetto duplicato: {a['chiave']!r} ~ {b['chiave']!r}"
                        f" (telefono {telefono}) {idem_token}"
                    )
                    coppie.append({
                        "chiave_a": a["chiave"], "id_a": a["id"],
                        "chiave_b": b["chiave"], "id_b": b["id"],
                        "telefono": telefono,
                    })
                    # Idempotency pre-check: skip append se questa coppia è già loggata.
                    _do_append = True
                    try:
                        _pat = (
                            "%" + idem_token.replace("%", r"\%").replace("_", r"\_") + "%"
                        )
                        with self._connect() as _con:
                            _row = _con.execute(
                                "SELECT 1 FROM diario WHERE tipo=?"
                                " AND descrizione LIKE ? ESCAPE '\\' LIMIT 1",
                                ("sospetto_duplicato_telefono", _pat),
                            ).fetchone()
                        if _row is not None:
                            _do_append = False
                    except (sqlite3.Error, OSError) as _e:
                        log.warning(
                            "rileva_duplicati_telefono: pre-check idempotenza fallito"
                            " (%s): %s", self.db_path, _e,
                        )
                        # FAIL-OPEN §9: append comunque
                    if _do_append:
                        self.append_diario("sospetto_duplicato_telefono", descr)
        return coppie

    # ------------------------------------------------------------- integrità
    def integrity_check(self) -> Tuple[bool, str]:
        """Verifica l'integrità del DB via `PRAGMA quick_check` (più rapido di
        integrity_check, individua le corruzioni strutturali). Ritorna
        (True, 'ok') se sano, (False, dettaglio) se corrotto o in degrado.
        Mai solleva (§9): è una diagnosi, non deve poter abbattere chi la chiama
        (gas doctor, backup_auto)."""
        try:
            with self._connect() as con:
                row = con.execute("PRAGMA quick_check").fetchone()
            esito = (row[0] if row else "nessun risultato")
            return (esito == "ok", esito)
        except (sqlite3.Error, OSError) as e:
            log.warning("integrity_check fallita (%s): %s", self.db_path, e)
            return (False, f"errore: {e}")

    # ----------------------------------------------------------------- backup
    def _backup_files(self, base: Path) -> List[Path]:
        """Backup esistenti per questo DB, ORDINATI cronologicamente (il timestamp
        nel nome è lessicograficamente ordinabile)."""
        return sorted(base.glob(f"{self.db_path.stem}.*.bak"))

    @staticmethod
    def _backup_retention(files: List[Path], keep: int
                          ) -> Tuple[List[Path], List[Path]]:
        """Politica di rotazione PURA e testabile: dato l'elenco ordinato
        (cronologico) dei backup, ritorna (tieni, scarta) tenendo gli ultimi
        `keep`. keep<=0 → non scarta nulla (rotazione disattivata)."""
        if keep <= 0 or len(files) <= keep:
            return files, []
        return files[-keep:], files[:-keep]

    def ultimo_backup(self, dest_dir: Optional[Union[str, Path]] = None
                      ) -> Optional[Path]:
        """Il backup .bak più recente (per età/diagnosi), o None se non ce ne
        sono / in degrado."""
        try:
            base = Path(dest_dir) if dest_dir is not None else self.db_path.parent
            files = self._backup_files(base)
            return files[-1] if files else None
        except OSError as e:
            log.warning("ultimo_backup fallita (%s): %s", self.db_path, e)
            return None

    def backup(self, dest_dir: Optional[Union[str, Path]] = None,
               keep: Optional[int] = None) -> Optional[Path]:
        """Copia il DB in un file timestampato (banale perché è un file singolo).
        Usa l'API di backup nativa di SQLite per una copia COERENTE anche con
        scritture in volo. Dopo la copia applica la ROTAZIONE (tiene gli ultimi
        `keep`, default DEFAULT_BACKUP_KEEP) per non accumulare .bak all'infinito.
        Ritorna il path della copia, o None in degrado. La copia ha estensione
        .bak (già gitignorata)."""
        try:
            base = Path(dest_dir) if dest_dir is not None else self.db_path.parent
            base.mkdir(parents=True, exist_ok=True)
            # microsecondi nel nome: copie multiple nello stesso secondo non si
            # sovrascrivono (serve per la rotazione e per i backup ravvicinati).
            ts = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%S_%fZ")
            dest = base / f"{self.db_path.stem}.{ts}.bak"
            with self._connect() as src, sqlite3.connect(str(dest)) as dst:
                src.backup(dst)
        except (sqlite3.Error, OSError) as e:
            log.warning("backup fallita (%s): %s", self.db_path, e)
            return None
        # Rotazione best-effort: un suo fallimento NON deve invalidare il backup
        # appena creato (che è il dato che ci interessa salvare).
        try:
            k = DEFAULT_BACKUP_KEEP if keep is None else keep
            _, drop = self._backup_retention(self._backup_files(base), k)
            for f in drop:
                f.unlink(missing_ok=True)
        except OSError as e:
            log.warning("rotazione backup fallita (%s): %s", base, e)
        return dest

    def backup_auto(self, min_interval_sec: int,
                    dest_dir: Optional[Union[str, Path]] = None,
                    keep: Optional[int] = None) -> Optional[Path]:
        """Backup THROTTLED (anti auto-corruzione, §10 FASE 2): crea un backup solo
        se l'ultimo è più vecchio di `min_interval_sec` (o non esiste). PRIMA di
        copiare verifica l'integrità: un DB corrotto NON viene mai copiato sopra i
        backup buoni (così la rotazione non evince le copie sane). Ritorna il path
        del nuovo backup, oppure None se non era ora / DB corrotto / degrado.
        Fail-safe §9: non solleva mai."""
        try:
            last = self.ultimo_backup(dest_dir)
            if last is not None:
                eta = time.time() - last.stat().st_mtime
                if eta < max(0, min_interval_sec):
                    return None  # non ancora ora
            ok, det = self.integrity_check()
            if not ok:
                log.warning("backup_auto saltato: integrità KO su %s (%s)",
                            self.db_path, det)
                return None
            return self.backup(dest_dir, keep=keep)
        except (sqlite3.Error, OSError) as e:
            log.warning("backup_auto fallita (%s): %s", self.db_path, e)
            return None

    def backup_offsite_auto(self, offsite_dir: Union[str, Path],
                            min_interval_sec: int,
                            keep: Optional[int] = None) -> Optional[Path]:
        """Backup THROTTLED off-site (anti-disastro-disco): copia il DB su una
        destinazione ESTERNA configurabile (volume montato / dir sincronizzata).
        Throttle SEPARATO da backup_auto: la dir esterna può essere lenta o remota
        senza interferire con il backup locale. CINTURA D'INTEGRITÀ: verifica la
        SORGENTE prima di copiare (un DB corrotto NON deve avvelenare l'unico
        recupero disponibile sul volume esterno). Riusa backup() (API sqlite nativa,
        mai shutil) e integrity_check() senza reimplementarli. Ritorna il path della
        copia, o None se non era ora / sorgente corrotta / dir non accessibile /
        degrado. Fail-safe §9: non solleva mai."""
        try:
            odir = Path(offsite_dir)
            # Throttle: ricava l'ultimo backup off-site dai file nella dir esterna.
            last = self.ultimo_backup(odir)
            if last is not None:
                eta = time.time() - last.stat().st_mtime
                if eta < max(0, min_interval_sec):
                    return None  # non ancora ora
            # Integrità: mai copiare un DB corrotto sul volume di recupero.
            ok, det = self.integrity_check()
            if not ok:
                log.warning("backup_offsite saltato: integrità KO su %s (%s)",
                            self.db_path, det)
                return None
            return self.backup(odir, keep=keep)
        except (sqlite3.Error, OSError) as e:
            log.warning("backup_offsite_auto fallita (%s -> %s): %s",
                        self.db_path, offsite_dir, e)
            return None

    # ------------------------------------------------------------ lezioni (Fetta 3a)

    def aggiungi_lezione(
        self,
        testo: str,
        turni_sorgente: Optional[List[str]] = None,
        autore: str = "umano",
    ) -> Tuple[Optional[int], str]:
        """Inserisce una nuova lezione in stato 'proposta'. Solo INSERT (mai OR REPLACE).
        Ritorna (id, '') in caso di successo, (None, msg_errore) altrimenti.
        Testo: non vuoto, max LEZIONE_TESTO_MAX caratteri — nessun troncamento silenzioso."""
        grezzo = testo or ""
        if "\n" in grezzo or "\r" in grezzo:
            return None, "Il testo della lezione non può contenere a-capo (\\n, \\r): una lezione = una riga."
        # Roadmap §5.4: a-capo Unicode (U+2028, U+2029, NEL), altri controlli (tab, VT, FF…)
        # e caratteri di formato (bidi come U+202E, spazi a larghezza zero) farebbero una
        # riga finta nel prompt o nasconderebbero all'operatore quello che approva.
        # Bot su 26084e2e V-3 (#472): il controllo si fa PRIMA dello strip(), così anche in
        # testa o in coda si rifiutano invece di sparire in silenzio, e i codici del messaggio
        # sono in ordine di valore (U+2028 prima di U+E0100), non di stringa.
        invisibili = sorted({ord(c) for i, c in enumerate(grezzo)
                             if carattere_vietato_lezione(c, grezzo[i - 1] if i else "")})
        if invisibili:
            codici = ", ".join(f"U+{o:04X}" for o in invisibili)
            return None, ("Il testo della lezione contiene caratteri invisibili o di controllo "
                          f"({codici}): una lezione = una riga di testo visibile.")
        testo = grezzo.strip()
        if not testo:
            return None, "Il testo della lezione non può essere vuoto."
        if len(testo) > LEZIONE_TESTO_MAX:
            return None, (f"Il testo supera il limite di {LEZIONE_TESTO_MAX} caratteri "
                          f"({len(testo)} forniti). Non si tronca: accorcia il testo.")
        if autore not in AUTORI_LEZIONE:
            return None, f"Autore non valido: {autore!r} (ammessi: {AUTORI_LEZIONE})"
        turni_json = json.dumps(turni_sorgente or [])
        try:
            with self._connect() as con:
                cur = con.execute(
                    "INSERT INTO lezioni (testo, stato, turni_sorgente, autore, creata_il) "
                    "VALUES (?, 'proposta', ?, ?, ?)",
                    (testo, turni_json, autore, _now_iso()),
                )
                con.commit()
                return int(cur.lastrowid), ""
        except (sqlite3.Error, OSError) as e:
            log.warning("aggiungi_lezione fallita (%s): %s", self.db_path, e)
            return None, f"Errore DB: {e}"

    def _transiziona_lezione(
        self, lezione_id: int, nuovo_stato: str
    ) -> Tuple[bool, str]:
        """Transizione di stato per una lezione. Controlla che la transizione sia
        ammessa da TRANSIZIONI_LEZIONE; imposta decisa_il sui passaggi terminali.
        Nessuna scrittura in caso di errore. Ritorna (True, '') o (False, msg)."""
        try:
            with self._connect() as con:
                row = con.execute(
                    "SELECT stato FROM lezioni WHERE id = ?", (lezione_id,)
                ).fetchone()
                if row is None:
                    return False, f"Lezione {lezione_id} non trovata."
                stato_corrente = row["stato"]
                ammessi = TRANSIZIONI_LEZIONE.get(stato_corrente, frozenset())
                if nuovo_stato not in ammessi:
                    if not ammessi:
                        return False, (f"La lezione è in stato '{stato_corrente}' "
                                       f"(stato terminale, nessuna transizione ammessa).")
                    return False, (f"Transizione non ammessa: '{stato_corrente}' → "
                                   f"'{nuovo_stato}'. Ammesse da '{stato_corrente}': "
                                   f"{sorted(ammessi)}.")
                now = _now_iso()
                con.execute(
                    "UPDATE lezioni SET stato = ?, decisa_il = ? WHERE id = ?",
                    (nuovo_stato, now, lezione_id),
                )
                con.commit()
                return True, ""
        except (sqlite3.Error, OSError) as e:
            log.warning("_transiziona_lezione fallita (%s): %s", self.db_path, e)
            return False, f"Errore DB: {e}"

    def approva_lezione(self, lezione_id: int) -> Tuple[bool, str]:
        """Transizione proposta → approvata."""
        return self._transiziona_lezione(lezione_id, "approvata")

    def rifiuta_lezione(self, lezione_id: int) -> Tuple[bool, str]:
        """Transizione proposta → rifiutata."""
        return self._transiziona_lezione(lezione_id, "rifiutata")

    def ritira_lezione(self, lezione_id: int) -> Tuple[bool, str]:
        """Transizione approvata → ritirata. (Le revoche portano a 'ritirata', no DELETE.)"""
        return self._transiziona_lezione(lezione_id, "ritirata")

    def lista_lezioni(
        self, stato: Optional[str] = None
    ) -> List[Dict[str, Any]]:
        """Ritorna le lezioni, filtrate per stato se specificato, ordinate per creata_il DESC.
        Fail-safe §9: errore → []."""
        try:
            with self._connect() as con:
                if stato is not None:
                    rows = con.execute(
                        "SELECT * FROM lezioni WHERE stato = ? ORDER BY creata_il DESC",
                        (stato,),
                    ).fetchall()
                else:
                    rows = con.execute(
                        "SELECT * FROM lezioni ORDER BY creata_il DESC"
                    ).fetchall()
                return [dict(r) for r in rows]
        except (sqlite3.Error, OSError) as e:
            log.warning("lista_lezioni fallita (%s): %s", self.db_path, e)
            return []

    def get_lezioni_approvate(self, limit: int = 10) -> List[Dict[str, Any]]:
        """Ritorna le lezioni in stato 'approvata', ordinate per decisa_il DESC (più recenti
        prima), al massimo `limit`. Usato per l'iniezione nel prompt (Fetta 3a).
        Fail-safe §9: errore → []."""
        try:
            with self._connect() as con:
                rows = con.execute(
                    "SELECT * FROM lezioni WHERE stato = 'approvata' "
                    "ORDER BY decisa_il DESC LIMIT ?",
                    (limit,),
                ).fetchall()
                return [dict(r) for r in rows]
        except (sqlite3.Error, OSError) as e:
            log.warning("get_lezioni_approvate fallita (%s): %s", self.db_path, e)
            return []

    # ----------------------------------------- coda approvazioni (cancello C3)
    # Fail-closed (§9 + design_cancello §4d): ogni errore → l'azione NON è
    # approvabile/eseguibile (None / False / []), mai eccezione verso il turno.
    # Nessuno di questi metodi è un tool del modello: l'approvazione arriva solo
    # da fuori dal loop (bridge Telegram, Fetta C4).

    def enqueue_approval(
        self,
        tool_name: str,
        tool_args: Union[str, Dict[str, Any]],
        turno_id: Optional[str] = None,
        azione_leggibile: Optional[str] = None,
        timeout_secs: Optional[int] = None,
    ) -> Optional[str]:
        """Parcheggia un'azione in stato 'pending'. Ritorna l'UUID monouso, oppure
        None se la coda non è disponibile o gli argomenti non sono un oggetto JSON
        (fail-closed: senza UUID l'azione non può partire).
        `tool_args` stringa → salvata VERBATIM (base di read-back ed esecuzione);
        dict → serializzato una volta sola qui. L'hash è calcolato sul testo salvato."""
        if not self.available:
            log.warning("enqueue_approval: memoria non disponibile — azione NON accodata")
            return None
        if not isinstance(tool_name, str) or not tool_name:
            log.warning("enqueue_approval: tool_name non valido (%r)", tool_name)
            return None
        args_json = _serializza_args(tool_args)
        if args_json is None:
            return None
        if timeout_secs is None:
            timeout_secs = _approval_timeout_secs()
        approval_id = str(uuid.uuid4())
        now = time.time()
        try:
            with self._connect() as con:
                con.execute(
                    "INSERT INTO approvals (id, turno_id, tool_name, tool_args_json, "
                    "tool_args_hash, azione_leggibile, stato, ts_created, ts_expiry) "
                    "VALUES (?, ?, ?, ?, ?, ?, 'pending', ?, ?)",
                    (approval_id, turno_id, tool_name, args_json, hash_args(args_json),
                     azione_leggibile or f"Esegui {tool_name}", now, now + timeout_secs),
                )
                con.commit()
            return approval_id
        except (sqlite3.Error, OSError) as e:
            log.warning("enqueue_approval fallita (%s): %s — azione NON accodata",
                        self.db_path, e)
            return None

    def accoda_approvazione(
        self,
        tool_name: str,
        tool_args: Union[str, Dict[str, Any]],
        turno_id: Optional[str] = None,
        azione_leggibile: Optional[str] = None,
        max_pending: Optional[int] = None,
        timeout_secs: Optional[int] = None,
    ) -> Tuple[str, Optional[str]]:
        """Accodamento usato dal loop (C4b-1): anti-doppioni + tetto, ATOMICO
        (BEGIN IMMEDIATE: controlli e INSERT nella stessa transazione).
        Ritorna (esito, id):
        - ("doppione", id_esistente): c'è già una 'pending' NON scaduta con stesso
          tool_name e stesso tool_args_hash → nessuna nuova riga;
        - ("tetto", None): le 'pending' non scadute sono già >= max_pending
          (default env GAS_APPROVAL_MAX_PENDING, 5) → nessuna riga;
        - ("nuova", uuid): riga 'pending' creata;
        - ("errore", None): store/argomenti non validi o errore DB → fail-closed.
        Il doppione si controlla PRIMA del tetto: ripetere un'azione già in coda
        non è una richiesta nuova. `enqueue_approval` resta la primitiva C3
        senza dedup (firma per-azione, §8d).
        `timeout_secs` (giro notturno: 24 ore) sostituisce il default di env; un
        valore non intero o <= 0 ricade sul default (fail-safe)."""
        if not self.available:
            log.warning("accoda_approvazione: memoria non disponibile — azione NON accodata")
            return "errore", None
        if not isinstance(tool_name, str) or not tool_name:
            log.warning("accoda_approvazione: tool_name non valido (%r)", tool_name)
            return "errore", None
        args_json = _serializza_args(tool_args)
        if args_json is None:
            return "errore", None
        if max_pending is None:
            max_pending = _approval_max_pending()
        if (not isinstance(timeout_secs, int) or isinstance(timeout_secs, bool)
                or timeout_secs <= 0):
            timeout_secs = _approval_timeout_secs()
        args_hash = hash_args(args_json)
        try:
            with self._connect() as con:
                con.execute("BEGIN IMMEDIATE")
                now = time.time()
                dup = con.execute(
                    "SELECT id FROM approvals WHERE stato = 'pending' AND ts_expiry > ? "
                    "AND tool_name = ? AND tool_args_hash = ? "
                    "ORDER BY ts_created ASC LIMIT 1",
                    (now, tool_name, args_hash),
                ).fetchone()
                if dup is not None and _uuid_valido(dup["id"]):
                    con.rollback()
                    return "doppione", dup["id"]
                n_pending = con.execute(
                    "SELECT COUNT(*) FROM approvals WHERE stato = 'pending' AND ts_expiry > ?",
                    (now,),
                ).fetchone()[0]
                if n_pending >= max_pending:
                    con.rollback()
                    log.warning("accoda_approvazione: tetto pending raggiunto (%d >= %d) — "
                                "%s NON accodata", n_pending, max_pending, tool_name)
                    return "tetto", None
                approval_id = str(uuid.uuid4())
                con.execute(
                    "INSERT INTO approvals (id, turno_id, tool_name, tool_args_json, "
                    "tool_args_hash, azione_leggibile, stato, ts_created, ts_expiry) "
                    "VALUES (?, ?, ?, ?, ?, ?, 'pending', ?, ?)",
                    (approval_id, turno_id, tool_name, args_json, args_hash,
                     azione_leggibile or f"Esegui {tool_name}", now,
                     now + timeout_secs),
                )
                con.commit()
                return "nuova", approval_id
        except (sqlite3.Error, OSError, TypeError, ValueError, IndexError) as e:
            log.warning("accoda_approvazione fallita (%s): %s — azione NON accodata",
                        self.db_path, e)
            return "errore", None

    def get_approval(self, approval_id: str) -> Optional[Dict[str, Any]]:
        """Read-back integrale di una richiesta (args verbatim, nessun troncamento)
        con `hash_ok` = SHA-256(tool_args_json) == tool_args_hash.
        UUID malformato / inesistente / errore → None."""
        if not _uuid_valido(approval_id):
            return None
        try:
            with self._connect() as con:
                row = con.execute(
                    "SELECT * FROM approvals WHERE id = ?", (approval_id,)
                ).fetchone()
            if row is None:
                return None
            d = dict(row)
            if not _approval_row_valida(d):
                log.warning("get_approval: riga %s con tipi non validi — negata", approval_id)
                return None
            d["hash_ok"] = hash_args(d["tool_args_json"]) == d["tool_args_hash"]
            return d
        except (sqlite3.Error, OSError, TypeError, ValueError, AttributeError) as e:
            log.warning("get_approval fallita (%s): %s", self.db_path, e)
            return None

    def resolve_approval(
        self,
        approval_id: str,
        stato: str,
        telegram_user_id: Optional[int] = None,
        risolto_da: str = "telegram_user",
    ) -> Tuple[bool, str]:
        """Porta una richiesta da 'pending' a 'approved' o 'rejected', UNA sola volta.
        - doppia risoluzione → no-op (False): lo stato è immutabile;
        - scaduta (now >= ts_expiry) → marcata 'expired', mai approvata (§4d);
        - 'approved' richiede risolto_da='telegram_user' (R-c3-3), telegram_user_id
          intero e hash integro: args manomessi → la richiesta viene revocata
          ('rejected', kernel_revoca);
        - 'rejected' richiede telegram_user_id intero o None (R-c3-4).
        Parametri non validi → (False, msg) SENZA scritture.
        Ritorna (True, '') solo se QUESTA chiamata ha risolto la richiesta."""
        if stato not in ("approved", "rejected"):
            return False, f"Stato non ammesso: {stato!r} (ammessi: approved, rejected)."
        if risolto_da not in RISOLTO_DA_APPROVAL or risolto_da == "timeout":
            return False, f"risolto_da non ammesso: {risolto_da!r}."
        if not _uuid_valido(approval_id):
            return False, "ID approvazione non valido."
        _uid_int = isinstance(telegram_user_id, int) and not isinstance(telegram_user_id, bool)
        if stato == "approved" and risolto_da != "telegram_user":
            # R-c3-3: approva solo un utente Telegram, mai il kernel.
            return False, f"Approvazione con risolto_da={risolto_da!r}: negata."
        if stato == "approved" and not _uid_int:
            return False, "Approvazione senza telegram_user_id: negata."
        if stato == "rejected" and telegram_user_id is not None and not _uid_int:
            # R-c3-4: rifiuto con telegram_user_id intero, o None (revoca del kernel).
            return False, "Rifiuto con telegram_user_id non intero: negato."
        try:
            with self._connect() as con:
                con.execute("BEGIN IMMEDIATE")
                row = con.execute(
                    "SELECT * FROM approvals WHERE id = ?", (approval_id,)
                ).fetchone()
                if row is None:
                    con.rollback()
                    return False, "Approvazione non trovata."
                if not _approval_row_valida(dict(row)):
                    con.rollback()
                    log.warning("resolve_approval: riga %s con tipi non validi — negata",
                                approval_id)
                    return False, "Richiesta corrotta (tipi non validi): negata."
                if row["stato"] != "pending":
                    con.rollback()
                    return False, f"Già risolta (stato '{row['stato']}'): nessuna modifica."
                now = time.time()
                if now >= row["ts_expiry"]:
                    con.execute(
                        "UPDATE approvals SET stato = 'expired', ts_resolved = ?, "
                        "risolto_da = 'timeout' WHERE id = ? AND stato = 'pending'",
                        (now, approval_id),
                    )
                    con.commit()
                    return False, "Approvazione scaduta: azione non eseguita."
                if stato == "approved" and hash_args(row["tool_args_json"]) != row["tool_args_hash"]:
                    con.execute(
                        "UPDATE approvals SET stato = 'rejected', ts_resolved = ?, "
                        "risolto_da = 'kernel_revoca' WHERE id = ? AND stato = 'pending'",
                        (now, approval_id),
                    )
                    con.commit()
                    log.warning("resolve_approval: hash args NON integro per %s — revocata",
                                approval_id)
                    return False, "Integrità argomenti violata: approvazione revocata."
                cur = con.execute(
                    "UPDATE approvals SET stato = ?, ts_resolved = ?, risolto_da = ?, "
                    "telegram_user_id = ? WHERE id = ? AND stato = 'pending'",
                    (stato, now, risolto_da, telegram_user_id, approval_id),
                )
                con.commit()
                if cur.rowcount != 1:
                    return False, "Approvazione non più pending: nessuna modifica."
                return True, ""
        except (sqlite3.Error, OSError, TypeError, ValueError, AttributeError) as e:
            log.warning("resolve_approval fallita (%s): %s — nessuna approvazione",
                        self.db_path, e)
            return False, f"Errore DB: {e}"

    def revoca_approval(self, approval_id: str) -> Tuple[bool, str]:
        """Revoca del kernel (C4b-1): 'pending' → 'rejected', risolto_da='kernel_revoca',
        telegram_user_id NULL. È l'UNICA risoluzione che il kernel può chiedere:
        non esiste un percorso del loop verso 'approved' (T73f)."""
        return self.resolve_approval(approval_id, "rejected", telegram_user_id=None,
                                     risolto_da="kernel_revoca")

    def reclama_esecuzione(self, approval_id: str) -> bool:
        """C4b-2: prenota l'UNICA esecuzione di un'approvazione 'approved' da un
        utente Telegram. True solo per la chiamata che inserisce la riga in
        approval_esecuzioni; già reclamata / non approvata / errore → False
        (fail-closed: senza reclamo il kernel non esegue)."""
        if not self.available or not _uuid_valido(approval_id):
            return False
        try:
            with self._connect() as con:
                con.execute("BEGIN IMMEDIATE")
                row = con.execute(
                    "SELECT stato, risolto_da FROM approvals WHERE id = ?", (approval_id,)
                ).fetchone()
                if (row is None or row["stato"] != "approved"
                        or row["risolto_da"] != "telegram_user"):
                    con.rollback()
                    return False
                con.execute(
                    "INSERT INTO approval_esecuzioni (approval_id, ts_inizio) VALUES (?, ?)",
                    (approval_id, time.time()),
                )
                con.commit()
                return True
        except sqlite3.IntegrityError:
            log.warning("reclama_esecuzione: %s già reclamata — nessuna nuova esecuzione",
                        approval_id)
            return False
        except (sqlite3.Error, OSError, TypeError, ValueError) as e:
            log.warning("reclama_esecuzione fallita (%s): %s — nessuna esecuzione",
                        self.db_path, e)
            return False

    def registra_esito_esecuzione(self, approval_id: str, esito: str) -> bool:
        """Chiude il reclamo con l'esito (una sola volta). Errore → False, loggato."""
        if not self.available or not _uuid_valido(approval_id) or not isinstance(esito, str):
            return False
        try:
            with self._connect() as con:
                cur = con.execute(
                    "UPDATE approval_esecuzioni SET ts_fine = ?, esito = ? "
                    "WHERE approval_id = ? AND esito IS NULL",
                    (time.time(), esito, approval_id),
                )
                con.commit()
                return cur.rowcount == 1
        except (sqlite3.Error, OSError) as e:
            log.warning("registra_esito_esecuzione fallita (%s): %s", self.db_path, e)
            return False

    def get_esecuzione(self, approval_id: str) -> Optional[Dict[str, Any]]:
        """Riga di approval_esecuzioni (reclamo + esito) o None se assente/errore."""
        if not self.available or not _uuid_valido(approval_id):
            return None
        try:
            with self._connect() as con:
                row = con.execute(
                    "SELECT * FROM approval_esecuzioni WHERE approval_id = ?", (approval_id,)
                ).fetchone()
            return dict(row) if row is not None else None
        except (sqlite3.Error, OSError) as e:
            log.warning("get_esecuzione fallita (%s): %s", self.db_path, e)
            return None

    def segna_esito_in_storia(self, approval_id: str) -> bool:
        """Segna che l'esito della firma è entrato nella storia (una sola volta;
        un secondo segno non cambia nulla). True se il segno c'è; errore, UUID non
        valido o approvazione inesistente → False, loggato, mai eccezioni."""
        if not self.available or not _uuid_valido(approval_id):
            return False
        try:
            with self._connect() as con:
                con.execute(
                    "INSERT OR IGNORE INTO approval_esiti_in_storia (approval_id, ts) "
                    "VALUES (?, ?)", (approval_id, time.time()))
                con.commit()
                return True
        except (sqlite3.Error, OSError) as e:
            log.warning("segna_esito_in_storia fallita (%s): %s", self.db_path, e)
            return False

    def esito_in_storia(self, approval_id: str) -> Optional[bool]:
        """True se l'esito della firma è già stato scritto nella storia, False se
        no, None se non si può leggere (errore o memoria degradata). UUID non
        valido → False (nessuna firma vera ha quell'ID)."""
        if not self.available:
            return None
        if not _uuid_valido(approval_id):
            return False
        try:
            with self._connect() as con:
                row = con.execute(
                    "SELECT 1 FROM approval_esiti_in_storia WHERE approval_id = ?",
                    (approval_id,)).fetchone()
            return row is not None
        except (sqlite3.Error, OSError) as e:
            log.warning("esito_in_storia fallita (%s): %s", self.db_path, e)
            return None

    def registra_azzeramento_storia(self) -> bool:
        """Un `clear` voluto della cronologia: una riga in storia_azzerata e, NELLA STESSA
        transazione, gli esiti segnati in quel momento in esiti_coperti_da_clear. Mai
        cancellati. True se scritto; errore → False, loggato (tutto o niente)."""
        if not self.available:
            return False
        try:
            with self._connect() as con:
                adesso = time.time()
                con.execute("INSERT INTO storia_azzerata (ts) VALUES (?)", (adesso,))
                con.execute(
                    "INSERT OR IGNORE INTO esiti_coperti_da_clear (approval_id, ts) "
                    "SELECT approval_id, ? FROM approval_esiti_in_storia", (adesso,))
                con.commit()
                return True
        except (sqlite3.Error, OSError) as e:
            log.warning("registra_azzeramento_storia fallita (%s): %s", self.db_path, e)
            return False

    def esito_coperto_da_clear(self, approval_id: str) -> Optional[bool]:
        """True se l'esito era già segnato quando c'è stato un `clear` voluto (la cronologia è
        stata azzerata apposta dopo la notifica). False se no, None se non si legge (errore o
        memoria degradata). UUID non valido → False. Non dipende dall'orologio."""
        if not self.available:
            return None
        if not _uuid_valido(approval_id):
            return False
        try:
            with self._connect() as con:
                row = con.execute(
                    "SELECT 1 FROM esiti_coperti_da_clear WHERE approval_id = ?",
                    (approval_id,)).fetchone()
            return row is not None
        except (sqlite3.Error, OSError) as e:
            log.warning("esito_coperto_da_clear fallita (%s): %s", self.db_path, e)
            return None

    def get_pending_approvals(self) -> List[Dict[str, Any]]:
        """Richieste ancora 'pending' e NON scadute, dalla più vecchia.
        Fail-safe §9: errore → []."""
        try:
            with self._connect() as con:
                rows = con.execute(
                    "SELECT * FROM approvals WHERE stato = 'pending' AND ts_expiry > ? "
                    "ORDER BY ts_created ASC",
                    (time.time(),),
                ).fetchall()
            valide = []
            for r in rows:
                d = dict(r)
                if _approval_row_valida(d):
                    valide.append(d)
                else:
                    log.warning("get_pending_approvals: riga %r con tipi non validi — esclusa",
                                d.get("id"))
            return valide
        except (sqlite3.Error, OSError, TypeError, ValueError, AttributeError) as e:
            log.warning("get_pending_approvals fallita (%s): %s", self.db_path, e)
            return []

    def scadi_approvazioni(self) -> List[Dict[str, Any]]:
        """C5: marca 'expired' (risolto_da='timeout') ogni 'pending' oltre ts_expiry e
        ritorna le righe scadute DA QUESTA chiamata (id, tool_name, azione_leggibile,
        ts_created, ts_expiry), dalla più vecchia, per avvisare l'operatore una volta
        sola. Le righe restano per audit (§4d). Lettura e UPDATE sotto lo stesso lock
        (BEGIN IMMEDIATE): due chiamanti non avvisano due volte la stessa richiesta.
        R-c3-1b: scade anche le righe con ts_expiry non numerico (TEXT/BLOB) — in
        SQLite TEXT > REAL, quindi `ts_expiry <= now` non le matcherebbe mai.
        Errore → [] (le pending scadute restano comunque non approvabili:
        resolve_approval e get_pending_approvals ricontrollano ts_expiry).
        R-381-1: in degrado (store non disponibile) → [] senza toccare il DB."""
        if not self.available:
            return []
        try:
            now = time.time()
            with self._connect() as con:
                con.execute("BEGIN IMMEDIATE")
                righe = self._rows(con.execute(
                    "SELECT id, tool_name, azione_leggibile, ts_created, ts_expiry "
                    "FROM approvals WHERE stato = 'pending' AND "
                    "(typeof(ts_expiry) NOT IN ('real', 'integer') OR ts_expiry <= ?) "
                    "ORDER BY ts_created, id", (now,)))
                n_bad = sum(1 for r in righe
                            if not isinstance(r["ts_expiry"], (int, float)))
                if n_bad:
                    log.warning(
                        "scadi_approvazioni: %d pending con ts_expiry non numerico — scadute",
                        n_bad,
                    )
                con.executemany(
                    "UPDATE approvals SET stato = 'expired', ts_resolved = ?, "
                    "risolto_da = 'timeout' WHERE id = ? AND stato = 'pending'",
                    [(now, r["id"]) for r in righe])
                con.commit()
                return righe
        except (sqlite3.Error, OSError) as e:
            log.warning("scadi_approvazioni fallita (%s): %s", self.db_path, e)
            return []

    def expire_stale_approvals(self) -> int:
        """Come scadi_approvazioni, ma ritorna solo quante ne ha scadute (0 su errore)."""
        return len(self.scadi_approvazioni())

    def conta_approvazioni(self) -> Optional[Dict[str, int]]:
        """C5 (gas doctor): {'in_attesa': pending non scadute, 'scadute_aperte':
        pending oltre ts_expiry non ancora marcate}. SOLA LETTURA; None in degrado."""
        try:
            now = time.time()
            with self._connect() as con:
                row = con.execute(
                    "SELECT "
                    "SUM(CASE WHEN typeof(ts_expiry) IN ('real', 'integer') "
                    "         AND ts_expiry > ? THEN 1 ELSE 0 END), "
                    "SUM(CASE WHEN typeof(ts_expiry) NOT IN ('real', 'integer') "
                    "         OR ts_expiry <= ? THEN 1 ELSE 0 END) "
                    "FROM approvals WHERE stato = 'pending'", (now, now)).fetchone()
                return {"in_attesa": int(row[0] or 0), "scadute_aperte": int(row[1] or 0)}
        except (sqlite3.Error, OSError) as e:
            log.warning("conta_approvazioni fallita (%s): %s", self.db_path, e)
            return None

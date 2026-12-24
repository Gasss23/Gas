"""Persistenza del CRM clienti — tabelle `crm_*` in SQLite.

Dove stanno i dati: in un file DEDICATO, `.gas_memory_crm.db` accanto a Gas (decisione
dell'operatore 2026-11-17: dati dei clienti separati dalla memoria). Il prefisso
`.gas_memory` lo rende illeggibile agli strumenti del modello (cancello). Copie di
sicurezza con `CRMStore.backup` in `.gas_memory_crm_backup/`.

Invarianti (incise anche nei test):
  * SOLDI IN CENTESIMI INTERI. Mai float: «1.234,56 €» diventa 123456. Le percentuali
    sono in punti base (1 bp = 0,01 %), sempre interi.
  * REGISTRO MOVIMENTI IMMUTABILE. UPDATE e DELETE su `crm_movimenti` li vieta il DB
    (trigger). Un errore si corregge con uno STORNO: una riga nuova che annulla quella
    sbagliata (`storno_di`); i conti escludono la coppia. La storia non si riscrive.
  * DIARIO DEL CRM IMMUTABILE. `crm_eventi` è solo-inserimento, come il diario di Gas.
  * UNA SOLA PROPOSTA APERTA PER CHIAVE (indice unico parziale): il motore può girare
    mille volte senza creare doppioni.
  * I SOLDI LI SCRIVE L'OPERATORE (o un import/integrazione), MAI un modello: un numero
    inventato farebbe mentire il CRM.

Fail-safe (§9 CLAUDE.md): i metodi di LETTURA non sollevano mai (errore → log + vuoto/None).
I metodi di SCRITTURA sollevano `ErroreCRM` con un messaggio leggibile se l'input è
sbagliato (la dashboard lo mostra all'operatore) e loggano gli errori del DB.
"""
from __future__ import annotations

import hashlib
import logging
import os
import re
import sqlite3
import unicodedata
from datetime import date, datetime, timedelta
from decimal import Decimal, InvalidOperation
from pathlib import Path
from typing import Any, Callable, Dict, Iterable, List, Optional, Set, Tuple, Union

log = logging.getLogger(__name__)

# File DEDICATO del CRM (decisione dell'operatore 2026-11-17: dati dei clienti separati
# dalla memoria di Gas). Il prefisso «.gas_memory» non è un caso: il cancello rende
# illeggibili agli strumenti del modello tutti i file che iniziano così.
DEFAULT_DB_FILENAME = ".gas_memory_crm.db"
BACKUP_DIRNAME = ".gas_memory_crm_backup"
BACKUP_KEEP = 30         # giorni di copie locali tenute (la più recente di ogni giorno)
BACKUP_ULTIME = 10       # in più si tengono sempre le ultime 10 copie, anche dello stesso giorno
_NOME_COPIA = re.compile(r"crm-[0-9]{8}-[0-9]{6}\.db")  # copie fatte da backup()

MODELLI_COMMISSIONE: Tuple[str, ...] = (
    "percentuale_profitto",       # commissione_bp sul profitto netto del mese
    "percentuale_capitale_annua",  # commissione_bp all'anno sul capitale (1/12 al mese)
    "fisso_mensile",              # commissione_fissa_cents al mese
)
STATI_CLIENTE: Tuple[str, ...] = ("attivo", "in_pausa", "perso")
STATI_POSIZIONE: Tuple[str, ...] = ("attiva", "in_pausa", "chiusa")
TIPI_MOVIMENTO: Tuple[str, ...] = ("deposito", "prelievo", "profitto", "perdita", "commissione")
FONTI_MOVIMENTO: Tuple[str, ...] = ("operatore", "import", "api", "demo")
AUTORI: Tuple[str, ...] = ("operatore", "motore", "sistema", "import", "api", "demo")
TIPI_PROPOSTA: Tuple[str, ...] = ("cross_sell", "aumento_capitale", "referral")
# Deal coi broker (decisioni 24, 26, 27 del 6 e 10 dicembre): accordi dell'operatore per
# broker. Rebate: importo per lotto (o percentuale); performance fee: percentuale sul
# profitto; CPA: importo per cliente portato, con le sue condizioni.
TIPI_DEAL: Tuple[str, ...] = ("rebate", "performance_fee", "cpa")
VALUTE_DEAL: Tuple[str, ...] = ("EUR", "USD")
LOTTI_MAX_X100 = 10_000_000  # 100.000 lotti, in centesimi di lotto
STATI_PROPOSTA: Tuple[str, ...] = (
    "da_approvare", "inviata", "accettata", "rifiutata", "senza_risposta",
    "scartata", "superata",
)
STATI_PROPOSTA_APERTI: frozenset = frozenset({"da_approvare", "inviata"})
# Lista dei messaggi da mandare con un solo ok dell'operatore (decisioni 29, 32, 38 e 40 del
# 19-24/12, `reports/crm/decisioni.md`): una lista «da_approvare» alla volta; «Va bene» la
# approva, «Non va bene» la annulla, «Modifica» toglie delle persone. Ogni riga tiene
# l'impronta del testo approvato: se il testo cambia dopo l'ok, quella riga non parte.
STATI_LISTA: Tuple[str, ...] = ("da_approvare", "approvata", "chiusa", "annullata")
ESITI_RIGA: Tuple[str, ...] = ("inviata", "saltata", "errore")
LISTA_MAX = 200
# Transizioni ammesse. Terminali: accettata, rifiutata, scartata, superata.
TRANSIZIONI_PROPOSTA: Dict[str, frozenset] = {
    "da_approvare": frozenset({"inviata", "scartata", "superata"}),
    "inviata": frozenset({"accettata", "rifiutata", "senza_risposta", "superata"}),
    "senza_risposta": frozenset({"accettata", "rifiutata"}),
    "accettata": frozenset(),
    "rifiutata": frozenset(),
    "scartata": frozenset(),
    "superata": frozenset(),
}

# Tetti di sanità sui valori (anti-errore di battitura, non limiti di business).
IMPORTO_MAX_CENTS = 10_000_000_000  # 100 milioni di euro
BP_MAX = 100_000                    # 1000 %
PERFORMANCE_FEE_MAX_BP = 10_000     # 100 %: una performance fee è una parte del profitto
TESTO_MAX = 2000
NOME_MAX = 120

# solo cifre ASCII: \d accetterebbe anche cifre di altri alfabeti (V-3 #193, R-803-6)
_RE_DATA = re.compile(r"^[0-9]{4}-[0-9]{2}-[0-9]{2}$")
_RE_CODICE = re.compile(r"^[a-z0-9][a-z0-9_-]{0,39}$")
_RE_EMAIL = re.compile(r"^[^@\s]{1,64}@[^@\s]{1,255}\.[^@\s]{2,}$")
_RE_QUANDO = re.compile(r"^[0-9]{4}-[0-9]{2}-[0-9]{2} [0-9]{2}:[0-9]{2}$")
_RE_MODELLO = re.compile(r"^[a-z_]{1,30}:[a-z0-9]{1,10}:[a-z0-9]{1,10}$")
PROMEMORIA_TESTO_MAX = 500
PROMEMORIA_ANNI_MAX = 2  # un promemoria oltre 2 anni è quasi sempre un anno sbagliato


class ErroreCRM(ValueError):
    """Input non valido o operazione non ammessa: il messaggio è per l'operatore."""


def _sql_in(valori: Iterable[str]) -> str:
    return ", ".join(f"'{v}'" for v in valori)


_SCHEMA: Tuple[str, ...] = (
    f"""
    CREATE TABLE IF NOT EXISTS crm_servizi (
        id                      INTEGER PRIMARY KEY AUTOINCREMENT,
        codice                  TEXT    NOT NULL UNIQUE,
        nome                    TEXT    NOT NULL,
        descrizione             TEXT,
        modello_commissione     TEXT    NOT NULL
                                CHECK (modello_commissione IN ({_sql_in(MODELLI_COMMISSIONE)})),
        commissione_bp          INTEGER NOT NULL DEFAULT 0
                                CHECK (commissione_bp BETWEEN 0 AND {BP_MAX}),
        commissione_fissa_cents INTEGER NOT NULL DEFAULT 0
                                CHECK (commissione_fissa_cents BETWEEN 0 AND {IMPORTO_MAX_CENTS}),
        capitale_minimo_cents   INTEGER NOT NULL DEFAULT 0
                                CHECK (capitale_minimo_cents BETWEEN 0 AND {IMPORTO_MAX_CENTS}),
        -- stima INTERNA del rendimento mensile, usata solo finché non ci sono dati veri
        -- (mai mostrata al cliente, mai una promessa)
        rendimento_stimato_bp   INTEGER NOT NULL DEFAULT 0
                                CHECK (rendimento_stimato_bp BETWEEN 0 AND {BP_MAX}),
        priorita                INTEGER NOT NULL DEFAULT 100,
        attivo                  INTEGER NOT NULL DEFAULT 1 CHECK (attivo IN (0, 1)),
        creato_il               TEXT    NOT NULL,
        aggiornato_il           TEXT    NOT NULL
    )
    """,
    f"""
    CREATE TABLE IF NOT EXISTS crm_clienti (
        id                  INTEGER PRIMARY KEY AUTOINCREMENT,
        nome                TEXT    NOT NULL,
        telefono            TEXT,
        email               TEXT,
        stato               TEXT    NOT NULL DEFAULT 'attivo'
                            CHECK (stato IN ({_sql_in(STATI_CLIENTE)})),
        consenso_marketing  INTEGER NOT NULL DEFAULT 0 CHECK (consenso_marketing IN (0, 1)),
        consenso_il         TEXT,
        opt_out             INTEGER NOT NULL DEFAULT 0 CHECK (opt_out IN (0, 1)),
        opt_out_il          TEXT,
        presentato_da       INTEGER REFERENCES crm_clienti(id),
        -- id della scheda nella rubrica lead di Gas (tabella contatti), se viene da lì.
        -- Niente FOREIGN KEY: il CRM deve funzionare anche in un file senza la memoria.
        contatto_id         INTEGER,
        note                TEXT,
        creato_il           TEXT    NOT NULL,
        aggiornato_il       TEXT    NOT NULL
    )
    """,
    "CREATE UNIQUE INDEX IF NOT EXISTS idx_crm_clienti_tel ON crm_clienti(telefono) "
    "WHERE telefono IS NOT NULL",
    # R-803-5: un lead della rubrica diventa cliente una volta sola (anche in concorrenza)
    "CREATE UNIQUE INDEX IF NOT EXISTS idx_crm_clienti_lead ON crm_clienti(contatto_id) "
    "WHERE contatto_id IS NOT NULL",
    f"""
    CREATE TABLE IF NOT EXISTS crm_posizioni (
        id              INTEGER PRIMARY KEY AUTOINCREMENT,
        cliente_id      INTEGER NOT NULL REFERENCES crm_clienti(id),
        servizio_id     INTEGER NOT NULL REFERENCES crm_servizi(id),
        stato           TEXT    NOT NULL DEFAULT 'attiva'
                        CHECK (stato IN ({_sql_in(STATI_POSIZIONE)})),
        aperta_il       TEXT    NOT NULL,
        chiusa_il       TEXT,
        creato_il       TEXT    NOT NULL,
        aggiornato_il   TEXT    NOT NULL,
        UNIQUE (cliente_id, servizio_id)
    )
    """,
    f"""
    CREATE TABLE IF NOT EXISTS crm_movimenti (
        id              INTEGER PRIMARY KEY AUTOINCREMENT,
        posizione_id    INTEGER NOT NULL REFERENCES crm_posizioni(id),
        tipo            TEXT    NOT NULL CHECK (tipo IN ({_sql_in(TIPI_MOVIMENTO)})),
        importo_cents   INTEGER NOT NULL
                        CHECK (importo_cents > 0 AND importo_cents <= {IMPORTO_MAX_CENTS}),
        data            TEXT    NOT NULL,
        fonte           TEXT    NOT NULL CHECK (fonte IN ({_sql_in(FONTI_MOVIMENTO)})),
        nota            TEXT,
        storno_di       INTEGER REFERENCES crm_movimenti(id),
        registrato_il   TEXT    NOT NULL
    )
    """,
    "CREATE INDEX IF NOT EXISTS idx_crm_mov_pos ON crm_movimenti(posizione_id)",
    "CREATE INDEX IF NOT EXISTS idx_crm_mov_data ON crm_movimenti(data)",
    # un movimento si storna una volta sola
    "CREATE UNIQUE INDEX IF NOT EXISTS idx_crm_mov_storno ON crm_movimenti(storno_di) "
    "WHERE storno_di IS NOT NULL",
    """
    CREATE TRIGGER IF NOT EXISTS crm_movimenti_no_update
    BEFORE UPDATE ON crm_movimenti
    BEGIN
        SELECT RAISE(ABORT, 'registro movimenti immutabile: UPDATE vietato (usa uno storno)');
    END
    """,
    """
    CREATE TRIGGER IF NOT EXISTS crm_movimenti_no_delete
    BEFORE DELETE ON crm_movimenti
    BEGIN
        SELECT RAISE(ABORT, 'registro movimenti immutabile: DELETE vietato (usa uno storno)');
    END
    """,
    f"""
    CREATE TABLE IF NOT EXISTS crm_proposte (
        id                      INTEGER PRIMARY KEY AUTOINCREMENT,
        cliente_id              INTEGER NOT NULL REFERENCES crm_clienti(id),
        tipo                    TEXT    NOT NULL CHECK (tipo IN ({_sql_in(TIPI_PROPOSTA)})),
        servizio_id             INTEGER REFERENCES crm_servizi(id),
        posizione_id            INTEGER REFERENCES crm_posizioni(id),
        stato                   TEXT    NOT NULL DEFAULT 'da_approvare'
                                CHECK (stato IN ({_sql_in(STATI_PROPOSTA)})),
        livello                 INTEGER NOT NULL DEFAULT 1 CHECK (livello BETWEEN 1 AND 3),
        motivo                  TEXT    NOT NULL,
        messaggio               TEXT    NOT NULL,
        valore_stimato_cents    INTEGER NOT NULL DEFAULT 0 CHECK (valore_stimato_cents >= 0),
        chiave                  TEXT    NOT NULL,
        canale                  TEXT,
        creata_il               TEXT    NOT NULL,
        aggiornata_il           TEXT    NOT NULL,
        inviata_il              TEXT,
        esito_il                TEXT
    )
    """,
    "CREATE INDEX IF NOT EXISTS idx_crm_prop_cliente ON crm_proposte(cliente_id)",
    # anti-doppione: al massimo una proposta APERTA per chiave (tipo:cliente:obiettivo)
    "CREATE UNIQUE INDEX IF NOT EXISTS idx_crm_prop_aperta ON crm_proposte(chiave) "
    "WHERE stato IN ('da_approvare', 'inviata')",
    f"""
    CREATE TABLE IF NOT EXISTS crm_eventi (
        id          INTEGER PRIMARY KEY AUTOINCREMENT,
        ts          TEXT    NOT NULL,
        cliente_id  INTEGER REFERENCES crm_clienti(id),
        tipo        TEXT    NOT NULL,
        descrizione TEXT    NOT NULL,
        autore      TEXT    NOT NULL CHECK (autore IN ({_sql_in(AUTORI)}))
    )
    """,
    "CREATE INDEX IF NOT EXISTS idx_crm_eventi_cliente ON crm_eventi(cliente_id)",
    # promemoria dell'operatore (decisione 18 del 23-11): Gas li manda su Telegram all'ora
    # scelta. `quando` è ora locale «AAAA-MM-GG HH:MM»; avvisato/annullato non si cancellano
    """
    CREATE TABLE IF NOT EXISTS crm_promemoria (
        id          INTEGER PRIMARY KEY AUTOINCREMENT,
        cliente_id  INTEGER REFERENCES crm_clienti(id),
        testo       TEXT    NOT NULL,
        quando      TEXT    NOT NULL,
        creato_il   TEXT    NOT NULL,
        avvisato_il TEXT,
        annullato_il TEXT
    )
    """,
    "CREATE INDEX IF NOT EXISTS idx_crm_promemoria_quando ON crm_promemoria(quando)",
    """
    CREATE TRIGGER IF NOT EXISTS crm_eventi_no_update
    BEFORE UPDATE ON crm_eventi
    BEGIN
        SELECT RAISE(ABORT, 'diario CRM immutabile: UPDATE vietato');
    END
    """,
    """
    CREATE TRIGGER IF NOT EXISTS crm_eventi_no_delete
    BEFORE DELETE ON crm_eventi
    BEGIN
        SELECT RAISE(ABORT, 'diario CRM immutabile: DELETE vietato');
    END
    """,
    # ---- broker e deal (decisioni 24, 26, 27). Le cifre stanno SOLO qui, nel DB del Mac:
    # mai nel repo, che è pubblico, e mai nei testi che vanno ai clienti (scrittore.contesto)
    """
    CREATE TABLE IF NOT EXISTS crm_broker (
        id              INTEGER PRIMARY KEY AUTOINCREMENT,
        nome            TEXT    NOT NULL UNIQUE COLLATE NOCASE,
        note            TEXT,
        attivo          INTEGER NOT NULL DEFAULT 1 CHECK (attivo IN (0, 1)),
        creato_il       TEXT    NOT NULL,
        aggiornato_il   TEXT    NOT NULL
    )
    """,
    f"""
    CREATE TABLE IF NOT EXISTS crm_deal (
        id                      INTEGER PRIMARY KEY AUTOINCREMENT,
        broker_id               INTEGER NOT NULL REFERENCES crm_broker(id),
        codice                  TEXT    NOT NULL,
        tipo                    TEXT    NOT NULL CHECK (tipo IN ({_sql_in(TIPI_DEAL)})),
        nome                    TEXT    NOT NULL,
        valuta                  TEXT    NOT NULL DEFAULT 'EUR'
                                CHECK (valuta IN ({_sql_in(VALUTE_DEAL)})),
        -- rebate: per lotto; CPA: per cliente portato
        importo_cents           INTEGER NOT NULL DEFAULT 0
                                CHECK (importo_cents BETWEEN 0 AND {IMPORTO_MAX_CENTS}),
        -- performance fee: sul profitto; rebate: in alternativa all'importo per lotto
        percentuale_bp          INTEGER NOT NULL DEFAULT 0
                                CHECK (percentuale_bp BETWEEN 0 AND {BP_MAX}),
        -- condizioni (di solito delle CPA)
        deposito_minimo_cents   INTEGER NOT NULL DEFAULT 0
                                CHECK (deposito_minimo_cents BETWEEN 0 AND {IMPORTO_MAX_CENTS}),
        lotti_minimi_x100       INTEGER NOT NULL DEFAULT 0
                                CHECK (lotti_minimi_x100 BETWEEN 0 AND {LOTTI_MAX_X100}),
        solo_clienti_nuovi      INTEGER NOT NULL DEFAULT 0 CHECK (solo_clienti_nuovi IN (0, 1)),
        note                    TEXT,
        attivo                  INTEGER NOT NULL DEFAULT 1 CHECK (attivo IN (0, 1)),
        creato_il               TEXT    NOT NULL,
        aggiornato_il           TEXT    NOT NULL,
        UNIQUE (broker_id, codice),
        -- un deal senza la sua cifra non serve a niente
        CHECK ((tipo = 'cpa' AND importo_cents > 0)
               OR (tipo = 'performance_fee' AND percentuale_bp > 0)
               OR (tipo = 'rebate' AND (importo_cents > 0 OR percentuale_bp > 0)))
    )
    """,
    "CREATE INDEX IF NOT EXISTS idx_crm_deal_broker ON crm_deal(broker_id)",
    # broker del cliente: attuale (al IS NULL) più storico con le date (decisione 26)
    """
    CREATE TABLE IF NOT EXISTS crm_clienti_broker (
        id          INTEGER PRIMARY KEY AUTOINCREMENT,
        cliente_id  INTEGER NOT NULL REFERENCES crm_clienti(id),
        broker_id   INTEGER NOT NULL REFERENCES crm_broker(id),
        deal_id     INTEGER REFERENCES crm_deal(id),
        dal         TEXT    NOT NULL,
        al          TEXT,
        note        TEXT,
        creato_il   TEXT    NOT NULL,
        CHECK (al IS NULL OR al >= dal)
    )
    """,
    "CREATE INDEX IF NOT EXISTS idx_crm_cb_cliente ON crm_clienti_broker(cliente_id)",
    # un solo broker ATTUALE per cliente, anche con due scritture insieme
    "CREATE UNIQUE INDEX IF NOT EXISTS idx_crm_cb_attuale ON crm_clienti_broker(cliente_id) "
    "WHERE al IS NULL",
    f"""
    CREATE TABLE IF NOT EXISTS crm_liste (
        id            INTEGER PRIMARY KEY AUTOINCREMENT,
        stato         TEXT    NOT NULL DEFAULT 'da_approvare'
                      CHECK (stato IN ({_sql_in(STATI_LISTA)})),
        creata_il     TEXT    NOT NULL,
        approvata_il  TEXT,
        chiusa_il     TEXT
    )
    """,
    # al massimo UNA lista da approvare alla volta (una nuova annulla la vecchia)
    "CREATE UNIQUE INDEX IF NOT EXISTS idx_crm_lista_aperta ON crm_liste(stato) "
    "WHERE stato = 'da_approvare'",
    f"""
    CREATE TABLE IF NOT EXISTS crm_liste_righe (
        lista_id     INTEGER NOT NULL REFERENCES crm_liste(id),
        proposta_id  INTEGER NOT NULL REFERENCES crm_proposte(id),
        ordine       INTEGER NOT NULL,
        impronta     TEXT    NOT NULL,
        esito        TEXT    CHECK (esito IS NULL OR esito IN ({_sql_in(ESITI_RIGA)})),
        nota         TEXT,
        esito_il     TEXT,
        PRIMARY KEY (lista_id, proposta_id)
    )
    """,
)


# ---------------------------------------------------------------------- utilità pure
def adesso_iso() -> str:
    return datetime.now().astimezone().isoformat(timespec="seconds")


def oggi_iso() -> str:
    return date.today().isoformat()


def valida_data(valore: Any, campo: str = "data") -> str:
    """Data «AAAA-MM-GG» reale (niente 31 febbraio). Solleva ErroreCRM."""
    if not isinstance(valore, str) or not _RE_DATA.match(valore.strip()):
        raise ErroreCRM(f"{campo}: serve una data nel formato AAAA-MM-GG")
    v = valore.strip()
    try:
        date.fromisoformat(v)
    except ValueError:
        raise ErroreCRM(f"{campo}: data inesistente ({v})") from None
    return v


def valida_quando(valore: Any, campo: str = "quando") -> str:
    """Data e ora «AAAA-MM-GG HH:MM» reali (ora locale del Mac). Solleva ErroreCRM."""
    if not isinstance(valore, str) or not _RE_QUANDO.match(valore.strip()):
        raise ErroreCRM(f"{campo}: serve data e ora nel formato AAAA-MM-GG HH:MM")
    v = valore.strip()
    try:
        datetime.strptime(v, "%Y-%m-%d %H:%M")
    except ValueError:
        raise ErroreCRM(f"{campo}: data o ora inesistente ({v})") from None
    return v


def parse_importo(valore: Any) -> int:
    """Importo in euro scritto da una persona → centesimi interi, senza float.

    Accetta «1234», «1234,5», «1.234,56», «1234.56», «1,234.56», «€ 1.234», interi
    Python (euro interi). Regola dei separatori: se compaiono sia «.» sia «,», l'ultimo
    è quello dei decimali; con la sola virgola è decimale; col solo punto è separatore
    delle migliaia se il numero ha la forma «1.234» / «1.234.567», altrimenti decimale.
    Al massimo 2 decimali; niente negativi (il segno lo dà il tipo di movimento); niente
    zero. Solleva ErroreCRM."""
    if isinstance(valore, bool):
        raise ErroreCRM("importo non valido")
    if isinstance(valore, int):
        testo = str(valore)
    elif isinstance(valore, str):
        testo = valore
    else:
        raise ErroreCRM("importo: scrivilo come testo, es. 1.234,56")
    t = testo.strip().replace("€", "").replace(" ", "").replace(" ", "").replace("'", "")
    if not t:
        raise ErroreCRM("importo mancante")
    if len(t) > 24:  # verifica esterna #466 (14a42075) V-2: prima diceva «mancante»
        raise ErroreCRM("importo troppo grande: controlla le cifre")
    if t.startswith(("-", "+")):
        raise ErroreCRM("importo: niente segno, il verso lo dice il tipo di movimento")
    if not re.fullmatch(r"[0-9.,]+", t):
        raise ErroreCRM(f"importo non valido: {testo!r}")
    if "." in t and "," in t:
        dec = "." if t.rfind(".") > t.rfind(",") else ","
        mig = "," if dec == "." else "."
        intero, _, frazione = t.rpartition(dec)
        # R-803-7: le migliaia non iniziano con 0 («0.500,25» è un errore, non 500 €)
        if dec in intero or not re.fullmatch(r"[1-9][0-9]{0,2}(" + re.escape(mig) + r"[0-9]{3})+", intero):
            raise ErroreCRM(f"importo non valido: {testo!r}")
        intero = intero.replace(mig, "")
    elif "," in t:
        if t.count(",") > 1:
            raise ErroreCRM(f"importo non valido: {testo!r}")
        intero, _, frazione = t.partition(",")
    elif "." in t:
        # R-803-7: «0.500» non è cinquecento euro; col primo gruppo 0 resta un decimale
        if re.fullmatch(r"[1-9][0-9]{0,2}(\.[0-9]{3})+", t):
            intero, frazione = t.replace(".", ""), ""
        elif t.count(".") == 1:
            intero, _, frazione = t.partition(".")
        else:
            raise ErroreCRM(f"importo non valido: {testo!r}")
    else:
        intero, frazione = t, ""
    if not intero:
        intero = "0"
    if not re.fullmatch(r"[0-9]+", intero) or (frazione and not re.fullmatch(r"[0-9]+", frazione)):
        raise ErroreCRM(f"importo non valido: {testo!r}")
    if len(frazione) > 2:
        raise ErroreCRM("importo: al massimo 2 decimali (centesimi)")
    try:
        cents = int(Decimal(intero) * 100 + Decimal(frazione.ljust(2, "0") or "0"))
    except InvalidOperation:
        raise ErroreCRM(f"importo non valido: {testo!r}") from None
    if cents <= 0:
        raise ErroreCRM("importo: deve essere maggiore di zero")
    if cents > IMPORTO_MAX_CENTS:
        raise ErroreCRM("importo troppo grande: controlla le cifre")
    return cents


def parse_percentuale_bp(valore: Any) -> int:
    """«20», «20%», «2,5», «0.75» → punti base interi (20 % = 2000 bp). Solleva ErroreCRM."""
    if isinstance(valore, bool):
        raise ErroreCRM("percentuale non valida")
    if isinstance(valore, int):
        t = str(valore)
    elif isinstance(valore, str):
        t = valore.strip().replace("%", "").replace(" ", "").replace(",", ".")
    else:
        raise ErroreCRM("percentuale: scrivila come testo, es. 20 o 2,5")
    if t == "":
        return 0
    if not re.fullmatch(r"[0-9]{1,4}(\.[0-9]{1,2})?", t):
        raise ErroreCRM(f"percentuale non valida: {valore!r} (al massimo 2 decimali)")
    bp = int(Decimal(t) * 100)
    if bp > BP_MAX:
        raise ErroreCRM("percentuale troppo grande")
    return bp


def parse_lotti_x100(valore: Any) -> int:
    """Lotti scritti da una persona → centesimi di lotto interi: «1» → 100, «0,5» → 50,
    «2.25» → 225. Vuoto → 0. Niente separatori delle migliaia (un lotto non ne ha bisogno).
    Solleva ErroreCRM."""
    if isinstance(valore, bool):
        raise ErroreCRM("lotti: numero non valido")
    if isinstance(valore, int):
        t = str(valore)
    elif isinstance(valore, str):
        t = valore.strip().replace(" ", "").replace(",", ".")
    else:
        raise ErroreCRM("lotti: scrivili come testo, es. 1 o 0,5")
    if t == "":
        return 0
    if not re.fullmatch(r"[0-9]{1,6}(\.[0-9]{1,2})?", t):
        raise ErroreCRM(f"lotti non validi: {valore!r} (al massimo 2 decimali)")
    x100 = int(Decimal(t) * 100)
    if x100 > LOTTI_MAX_X100:
        raise ErroreCRM("lotti: numero troppo grande")
    return x100


def nome_broker(valore: Any) -> str:
    """Nome di un broker pulito: forma Unicode NFKC (una «È» scomposta o un nome a larghezza
    piena non fanno un broker nuovo) e spazi ripetuti ridotti a uno («Alfa  Markets» =
    «Alfa Markets»)."""
    nom = _testo(valore, "nome del broker", NOME_MAX, obbligatorio=True)
    assert nom is not None
    pulito = " ".join(unicodedata.normalize("NFKC", nom).split())
    if len(pulito) > NOME_MAX:  # R-964CRM-2: NFKC può allungare il testo (U+FDFA → 18 caratteri)
        raise ErroreCRM(f"nome del broker troppo lungo (max {NOME_MAX} caratteri)")
    return pulito


def codice_deal(valore: Any) -> str:
    """Codice di un deal, unico per broker: minuscolo, «cpa-base», «rebate_std»…"""
    cod = _testo(valore, "codice del deal", 40, obbligatorio=True)
    assert cod is not None
    cod = cod.lower()
    if not _RE_CODICE.match(cod):
        raise ErroreCRM("codice del deal: solo lettere minuscole, cifre, - e _ (es. cpa-base)")
    return cod


def formatta_importo_valuta(cents: int, valuta: str) -> str:
    """Importo con la valuta del deal: «300,00 €» o «300,00 $»."""
    testo = formatta_euro(cents)
    return testo[:-1] + "$" if valuta == "USD" else testo


def formatta_euro(cents: int, segno: bool = False) -> str:
    """123456 → «1.234,56 €» (stile italiano). Con segno=True: «+1.234,56 €»."""
    neg = cents < 0
    a = abs(int(cents))
    intero, dec = divmod(a, 100)
    gruppi = f"{intero:,}".replace(",", ".")
    s = f"{gruppi},{dec:02d} €"
    if neg:
        return "−" + s
    return ("+" + s) if (segno and a > 0) else s


def formatta_euro_tondo(cents: int) -> str:
    """Euro senza decimali, arrotondati a metà verso l'alto: 123456 → «1.235 €»."""
    neg = cents < 0
    a = (abs(int(cents)) + 50) // 100
    s = f"{a:,}".replace(",", ".") + " €"
    return ("−" + s) if neg and a else s


def normalizza_telefono(valore: Optional[str], prefisso_default: str = "+39") -> Optional[str]:
    """Numero in formato internazionale «+393331234567», o None se vuoto.

    Toglie spazi, trattini, punti, parentesi; «0039…» diventa «+39…»; un numero senza
    prefisso prende `prefisso_default` (Italia). Da 8 a 15 cifre (E.164). Solleva
    ErroreCRM se non è un numero."""
    if valore is None:
        return None
    t = str(valore).strip()
    if not t:
        return None
    t = re.sub(r"[\s\-./()]", "", t)
    if t.startswith("00"):
        t = "+" + t[2:]
    if not t.startswith("+"):
        if not re.fullmatch(r"[0-9]+", t):
            raise ErroreCRM("telefono non valido")
        t = prefisso_default + t
    cifre = t[1:]
    # solo cifre ASCII (R-803-6): «³³³» o cifre arabe sfuggirebbero all'indice unico
    if not re.fullmatch(r"[0-9]{8,15}", cifre):
        raise ErroreCRM("telefono non valido: servono da 8 a 15 cifre col prefisso")
    if cifre[0] == "0":
        raise ErroreCRM("telefono non valido: il prefisso internazionale non inizia con 0")
    return "+" + cifre


def _testo(valore: Any, campo: str, massimo: int = TESTO_MAX,
           obbligatorio: bool = False) -> Optional[str]:
    if valore is None:
        if obbligatorio:
            raise ErroreCRM(f"{campo}: obbligatorio")
        return None
    if not isinstance(valore, str):
        raise ErroreCRM(f"{campo}: deve essere testo")
    v = valore.strip()
    if not v:
        if obbligatorio:
            raise ErroreCRM(f"{campo}: obbligatorio")
        return None
    if len(v) > massimo:
        raise ErroreCRM(f"{campo}: troppo lungo (max {massimo} caratteri)")
    # niente caratteri di controllo (tranne a capo e tab) nei testi salvati
    if re.search(r"[\x00-\x08\x0b\x0c\x0e-\x1f\x7f]", v):
        raise ErroreCRM(f"{campo}: contiene caratteri non ammessi")
    return v


def normalizza_anagrafica(campo: str, valore: Any) -> Optional[str]:
    """Controlli e forma pulita di nome, telefono, email e note di un cliente: gli stessi
    per chi scrive (aggiungi/aggiorna_cliente) e per chi controlla prima di scrivere
    (la firma dei comandi di Gas, `modules/crm/agente.py`). Solleva ErroreCRM."""
    if campo == "nome":
        return _testo(valore, "nome", NOME_MAX, obbligatorio=True)
    if campo == "telefono":
        return normalizza_telefono(valore)
    if campo == "email":
        mail = _testo(valore, "email", 320)
        if mail is not None and not _RE_EMAIL.match(mail):
            raise ErroreCRM("email non valida")
        return mail
    if campo == "note":
        return _testo(valore, "note")
    raise ErroreCRM(f"campo dell'anagrafica sconosciuto: {campo}")


def _bool01(valore: Any, campo: str) -> int:
    if isinstance(valore, bool):
        return int(valore)
    if valore in (0, 1):
        return int(valore)
    raise ErroreCRM(f"{campo}: deve essere vero o falso")


def _intero(valore: Any, campo: str, minimo: int = 0, massimo: int = IMPORTO_MAX_CENTS) -> int:
    if isinstance(valore, bool) or not isinstance(valore, int):
        raise ErroreCRM(f"{campo}: deve essere un numero intero")
    if not minimo <= valore <= massimo:
        raise ErroreCRM(f"{campo}: fuori dai limiti ({minimo}…{massimo})")
    return valore


# ---------------------------------------------------------------------- store
class CRMStore:
    """Accesso al CRM. Una connessione per operazione (thread-safe per costruzione:
    il server della dashboard serve più richieste insieme)."""

    def __init__(self, db_path: Union[str, Path],
                 orologio: Optional[Callable[[], datetime]] = None) -> None:
        self.db_path = Path(db_path)
        # orologio iniettabile: i test fissano «adesso» e provano pause e scadenze
        self._orologio: Callable[[], datetime] = orologio or (lambda: datetime.now().astimezone())
        self.available = False
        try:
            self.db_path.parent.mkdir(parents=True, exist_ok=True)
            with self._connect() as con:
                for ddl in _SCHEMA:
                    con.execute(ddl)
                self._migra(con)
                con.commit()
            self.available = True
        except (sqlite3.Error, OSError) as e:
            log.warning("CRM: init fallita su %s (%s) — degrado", self.db_path, e)
            return
        # analisi del 19-12: il database con i dati dei clienti e le cifre dei deal leggibile solo
        # dal proprietario, come le copie (V-4 #386); il giornale di SQLite prende gli stessi
        # permessi del file
        try:
            os.chmod(self.db_path, 0o600)
        except OSError as e:
            log.warning("CRM: permessi 600 non messi su %s: %s", self.db_path, e)

    @staticmethod
    def _migra(con: sqlite3.Connection) -> None:
        """Colonne aggiunte dopo la prima bozza (decisioni del 17-11, `reports/crm/decisioni.md`):
        ALTER TABLE solo se mancano, così un DB già creato si aggiorna da sé."""
        aggiunte = (
            # follow-up mensile togliibile cliente per cliente (punto 2)
            ("crm_clienti", "followup_attivo",
             "INTEGER NOT NULL DEFAULT 1 CHECK (followup_attivo IN (0, 1))"),
            # servizi da consigliare nei follow-up (sala segnali, copyflip…)
            ("crm_servizi", "consigliato",
             "INTEGER NOT NULL DEFAULT 0 CHECK (consigliato IN (0, 1))"),
            # modello del testo (`messaggi.modello_di`): in lista vanno solo i testi nati da un
            # modello approvato (decisione 33); NULL = testo riscritto, corretto o di prima
            ("crm_proposte", "modello", "TEXT"),
        )
        for tabella, colonna, definizione in aggiunte:
            presenti = {r[1] for r in con.execute(f"PRAGMA table_info({tabella})")}
            if colonna not in presenti:
                con.execute(f"ALTER TABLE {tabella} ADD COLUMN {colonna} {definizione}")

    def _connect(self) -> sqlite3.Connection:
        con = sqlite3.connect(str(self.db_path), timeout=10)
        con.row_factory = sqlite3.Row
        con.execute("PRAGMA foreign_keys = ON")
        return con

    @staticmethod
    def _rows(cur: sqlite3.Cursor) -> List[Dict[str, Any]]:
        return [dict(r) for r in cur.fetchall()]

    def _leggi(self, sql: str, args: Tuple[Any, ...] = ()) -> List[Dict[str, Any]]:
        """Lettura che non solleva mai: errore → log + []."""
        try:
            with self._connect() as con:
                return self._rows(con.execute(sql, args))
        except (sqlite3.Error, OSError) as e:
            log.warning("CRM: lettura fallita (%s): %s", self.db_path, e)
            return []

    def _ts(self) -> str:
        return self._orologio().isoformat(timespec="seconds")

    def _oggi(self) -> str:
        return self._orologio().date().isoformat()

    def oggi(self) -> date:
        """Il giorno di oggi secondo l'orologio dello store (quello vero, o quello dei test)."""
        return self._orologio().date()

    def adesso(self) -> datetime:
        """L'ora di adesso secondo l'orologio dello store (quello vero, o quello dei test)."""
        return self._orologio()

    def _evento(self, con: sqlite3.Connection, cliente_id: Optional[int], tipo: str,
                descrizione: str, autore: str) -> None:
        if autore not in AUTORI:
            raise ErroreCRM(f"autore non valido: {autore!r}")
        con.execute(
            "INSERT INTO crm_eventi (ts, cliente_id, tipo, descrizione, autore) "
            "VALUES (?, ?, ?, ?, ?)",
            (self._ts(), cliente_id, tipo, descrizione[:TESTO_MAX], autore),
        )

    def _scrivi(self, fn: Any) -> Any:
        """Esegue `fn(con)` in una transazione; traduce gli errori del DB in ErroreCRM.

        R-806-1: la transazione si apre SUBITO con `BEGIN IMMEDIATE` (lucchetto di
        scrittura preso prima dei controlli). Il sqlite3 di Python, da solo, la aprirebbe
        solo alla prima INSERT/UPDATE: i controlli fatti prima (capitale, STOP, consenso)
        girerebbero fuori e una scrittura concorrente potrebbe infilarsi in mezzo. Chi
        scrive nello stesso momento aspetta (timeout della connessione) e poi vede i dati
        aggiornati."""
        try:
            with self._connect() as con:
                con.execute("BEGIN IMMEDIATE")
                out = fn(con)
                con.commit()
                return out
        except ErroreCRM:
            raise
        except sqlite3.IntegrityError as e:
            log.warning("CRM: vincolo violato (%s): %s", self.db_path, e)
            raise ErroreCRM(_spiega_integrity(str(e))) from None
        except (sqlite3.Error, OSError) as e:
            log.warning("CRM: scrittura fallita (%s): %s", self.db_path, e)
            raise ErroreCRM("database non disponibile: riprova tra poco") from None

    # ------------------------------------------------------------------ servizi
    def aggiungi_servizio(self, codice: str, nome: str, modello_commissione: str,
                          commissione_bp: int = 0, commissione_fissa_cents: int = 0,
                          capitale_minimo_cents: int = 0, rendimento_stimato_bp: int = 0,
                          priorita: int = 100, descrizione: Optional[str] = None,
                          autore: str = "operatore", consigliato: bool = False) -> int:
        cod = _testo(codice, "codice", 40, obbligatorio=True)
        assert cod is not None
        cod = cod.lower()
        if not _RE_CODICE.match(cod):
            raise ErroreCRM("codice: solo lettere minuscole, cifre, - e _ (es. copy-oro)")
        nom = _testo(nome, "nome", NOME_MAX, obbligatorio=True)
        if modello_commissione not in MODELLI_COMMISSIONE:
            raise ErroreCRM(f"modello di commissione non valido (ammessi: {', '.join(MODELLI_COMMISSIONE)})")
        valori = (
            _intero(commissione_bp, "commissione_bp", 0, BP_MAX),
            _intero(commissione_fissa_cents, "commissione_fissa_cents"),
            _intero(capitale_minimo_cents, "capitale_minimo_cents"),
            _intero(rendimento_stimato_bp, "rendimento_stimato_bp", 0, BP_MAX),
            _intero(priorita, "priorita", 0, 10_000),
        )
        desc = _testo(descrizione, "descrizione")
        cons = _bool01(consigliato, "consigliato")
        ora = self._ts()

        def _fn(con: sqlite3.Connection) -> int:
            cur = con.execute(
                "INSERT INTO crm_servizi (codice, nome, descrizione, modello_commissione, "
                "commissione_bp, commissione_fissa_cents, capitale_minimo_cents, "
                "rendimento_stimato_bp, priorita, attivo, creato_il, aggiornato_il, consigliato) "
                "VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, 1, ?, ?, ?)",
                (cod, nom, desc, modello_commissione, *valori, ora, ora, cons),
            )
            self._evento(con, None, "servizio", f"Nuovo servizio: {nom}", autore)
            return _nuovo_id(cur)
        return self._scrivi(_fn)

    _CAMPI_SERVIZIO = ("nome", "descrizione", "modello_commissione", "commissione_bp",
                       "commissione_fissa_cents", "capitale_minimo_cents",
                       "rendimento_stimato_bp", "priorita", "attivo", "consigliato")

    def aggiorna_servizio(self, servizio_id: int, autore: str = "operatore",
                          **campi: Any) -> None:
        sid = _intero(servizio_id, "servizio_id", 1, 2**62)
        sets: List[str] = []
        args: List[Any] = []
        for k, v in campi.items():
            if k not in self._CAMPI_SERVIZIO:
                raise ErroreCRM(f"campo non modificabile: {k}")
            if k == "nome":
                v = _testo(v, "nome", NOME_MAX, obbligatorio=True)
            elif k == "descrizione":
                v = _testo(v, "descrizione")
            elif k == "modello_commissione":
                if v not in MODELLI_COMMISSIONE:
                    raise ErroreCRM("modello di commissione non valido")
            elif k in ("attivo", "consigliato"):
                v = _bool01(v, k)
            elif k in ("commissione_bp", "rendimento_stimato_bp"):
                v = _intero(v, k, 0, BP_MAX)
            elif k == "priorita":
                v = _intero(v, k, 0, 10_000)
            else:
                v = _intero(v, k)
            sets.append(f"{k} = ?")
            args.append(v)
        if not sets:
            return

        def _fn(con: sqlite3.Connection) -> None:
            cur = con.execute(
                f"UPDATE crm_servizi SET {', '.join(sets)}, aggiornato_il = ? WHERE id = ?",
                (*args, self._ts(), sid),
            )
            if cur.rowcount != 1:
                raise ErroreCRM("servizio inesistente")
            self._evento(con, None, "servizio",
                         f"Servizio #{sid} aggiornato ({', '.join(campi)})", autore)
        self._scrivi(_fn)

    def servizi(self, solo_attivi: bool = False) -> List[Dict[str, Any]]:
        dove = "WHERE attivo = 1 " if solo_attivi else ""
        return self._leggi(f"SELECT * FROM crm_servizi {dove}ORDER BY priorita, id")

    # ------------------------------------------------------------------ clienti
    def aggiungi_cliente(self, nome: str, telefono: Optional[str] = None,
                         email: Optional[str] = None, consenso_marketing: bool = False,
                         presentato_da: Optional[int] = None,
                         contatto_id: Optional[int] = None, note: Optional[str] = None,
                         autore: str = "operatore") -> int:
        nom = normalizza_anagrafica("nome", nome)
        tel = normalizza_anagrafica("telefono", telefono)
        mail = normalizza_anagrafica("email", email)
        cons = _bool01(consenso_marketing, "consenso_marketing")
        nota = normalizza_anagrafica("note", note)
        pres = None if presentato_da is None else _intero(presentato_da, "presentato_da", 1, 2**62)
        cid = None if contatto_id is None else _intero(contatto_id, "contatto_id", 1, 2**62)
        ora = self._ts()

        def _fn(con: sqlite3.Connection) -> int:
            cur = con.execute(
                "INSERT INTO crm_clienti (nome, telefono, email, stato, consenso_marketing, "
                "consenso_il, opt_out, presentato_da, contatto_id, note, creato_il, aggiornato_il) "
                "VALUES (?, ?, ?, 'attivo', ?, ?, 0, ?, ?, ?, ?, ?)",
                (nom, tel, mail, cons, ora if cons else None, pres, cid, nota, ora, ora),
            )
            nuovo = _nuovo_id(cur)
            # R-803-9: il diario del CRM è immutabile, quindi niente nomi né recapiti nel
            # testo: basta l'id (la dashboard mostra il nome leggendo l'anagrafica, che si
            # può anonimizzare su richiesta dell'interessato)
            self._evento(con, nuovo, "cliente", f"Nuovo cliente #{nuovo}", autore)
            if pres is not None:
                self._evento(con, pres, "referral",
                             f"Ha presentato il nuovo cliente #{nuovo}", autore)
            return nuovo
        return self._scrivi(_fn)

    def aggiorna_cliente(self, cliente_id: int, autore: str = "operatore",
                         **campi: Any) -> None:
        """Aggiorna anagrafica e permessi. Consenso e «STOP» hanno la loro data e finiscono
        nel diario del CRM: sono la prova di cosa si poteva fare e quando."""
        cid = _intero(cliente_id, "cliente_id", 1, 2**62)
        sets: List[str] = []
        args: List[Any] = []
        note_diario: List[str] = []
        ora = self._ts()
        for k, v in campi.items():
            if k in ("nome", "telefono", "email", "note"):
                v = normalizza_anagrafica(k, v)
            elif k == "stato":
                if v not in STATI_CLIENTE:
                    raise ErroreCRM(f"stato non valido (ammessi: {', '.join(STATI_CLIENTE)})")
                note_diario.append(f"stato → {v}")
            elif k == "consenso_marketing":
                v = _bool01(v, k)
                sets.append("consenso_il = ?")
                args.append(ora if v else None)
                note_diario.append("consenso marketing " + ("DATO" if v else "TOLTO"))
            elif k == "opt_out":
                v = _bool01(v, k)
                sets.append("opt_out_il = ?")
                args.append(ora if v else None)
                note_diario.append("STOP ai messaggi" if v else "STOP revocato dal cliente")
            elif k == "followup_attivo":
                v = _bool01(v, k)
                note_diario.append("follow-up mensile " + ("ACCESO" if v else "SPENTO"))
            elif k == "presentato_da":
                v = None if v is None else _intero(v, k, 1, 2**62)
                if v == cid:
                    raise ErroreCRM("un cliente non può presentare se stesso")
            else:
                raise ErroreCRM(f"campo non modificabile: {k}")
            sets.append(f"{k} = ?")
            args.append(v)
        if not sets:
            return

        def _fn(con: sqlite3.Connection) -> None:
            cur = con.execute(
                f"UPDATE crm_clienti SET {', '.join(sets)}, aggiornato_il = ? WHERE id = ?",
                (*args, ora, cid),
            )
            if cur.rowcount != 1:
                raise ErroreCRM("cliente inesistente")
            desc = "; ".join(note_diario) or f"anagrafica aggiornata ({', '.join(campi)})"
            self._evento(con, cid, "cliente", desc, autore)
        self._scrivi(_fn)

    def cliente(self, cliente_id: int) -> Optional[Dict[str, Any]]:
        righe = self._leggi("SELECT * FROM crm_clienti WHERE id = ?", (cliente_id,))
        return righe[0] if righe else None

    def clienti(self) -> List[Dict[str, Any]]:
        return self._leggi("SELECT * FROM crm_clienti ORDER BY nome COLLATE NOCASE, id")

    # ------------------------------------------------------------------ posizioni
    def apri_posizione(self, cliente_id: int, servizio_id: int, data: Optional[str] = None,
                       autore: str = "operatore",
                       capitale_iniziale_cents: Optional[int] = None) -> int:
        """Mette il cliente in un servizio (o lo riattiva se c'era già stato). Con
        `capitale_iniziale_cents` registra anche il deposito, nella STESSA transazione (V-3
        bot #381: prima un capitale scritto male lasciava la posizione aperta senza soldi)."""
        cid = _intero(cliente_id, "cliente_id", 1, 2**62)
        sid = _intero(servizio_id, "servizio_id", 1, 2**62)
        giorno = valida_data(data or self._oggi(), "data di apertura")
        if giorno > self._oggi():
            raise ErroreCRM("data di apertura nel futuro")
        deposito = None
        if capitale_iniziale_cents is not None:
            deposito = _intero(capitale_iniziale_cents, "capitale iniziale", 1, IMPORTO_MAX_CENTS)
        ora = self._ts()

        def _fn(con: sqlite3.Connection) -> int:
            srv = con.execute("SELECT nome FROM crm_servizi WHERE id = ?", (sid,)).fetchone()
            cli = con.execute("SELECT id FROM crm_clienti WHERE id = ?", (cid,)).fetchone()
            if srv is None or cli is None:
                raise ErroreCRM("cliente o servizio inesistente")
            esiste = con.execute(
                "SELECT id, stato FROM crm_posizioni WHERE cliente_id = ? AND servizio_id = ?",
                (cid, sid),
            ).fetchone()
            if esiste is not None:
                if esiste["stato"] == "attiva":
                    raise ErroreCRM("il cliente è già in questo servizio")
                con.execute(
                    "UPDATE crm_posizioni SET stato = 'attiva', chiusa_il = NULL, "
                    "aggiornato_il = ? WHERE id = ?", (ora, esiste["id"]),
                )
                self._evento(con, cid, "servizio", f"Riattivato nel servizio {srv['nome']}", autore)
                if deposito is not None:
                    fonte = autore if autore in FONTI_MOVIMENTO else "operatore"
                    self._inserisci_movimento(con, (int(esiste["id"]), "deposito", deposito, giorno,
                                                    fonte, "capitale iniziale"))
                return int(esiste["id"])
            cur = con.execute(
                "INSERT INTO crm_posizioni (cliente_id, servizio_id, stato, aperta_il, "
                "creato_il, aggiornato_il) VALUES (?, ?, 'attiva', ?, ?, ?)",
                (cid, sid, giorno, ora, ora),
            )
            self._evento(con, cid, "servizio", f"Entrato nel servizio {srv['nome']}", autore)
            nuova = _nuovo_id(cur)
            if deposito is not None:
                fonte = autore if autore in FONTI_MOVIMENTO else "operatore"
                self._inserisci_movimento(con, (nuova, "deposito", deposito, giorno, fonte,
                                                "capitale iniziale"))
            return nuova
        return self._scrivi(_fn)

    def cambia_stato_posizione(self, posizione_id: int, stato: str,
                               data: Optional[str] = None, autore: str = "operatore") -> None:
        pid = _intero(posizione_id, "posizione_id", 1, 2**62)
        if stato not in STATI_POSIZIONE:
            raise ErroreCRM(f"stato non valido (ammessi: {', '.join(STATI_POSIZIONE)})")
        giorno = valida_data(data or self._oggi())
        ora = self._ts()

        def _fn(con: sqlite3.Connection) -> None:
            r = con.execute(
                "SELECT p.cliente_id, s.nome FROM crm_posizioni p "
                "JOIN crm_servizi s ON s.id = p.servizio_id WHERE p.id = ?", (pid,),
            ).fetchone()
            if r is None:
                raise ErroreCRM("posizione inesistente")
            con.execute(
                "UPDATE crm_posizioni SET stato = ?, chiusa_il = ?, aggiornato_il = ? WHERE id = ?",
                (stato, giorno if stato == "chiusa" else None, ora, pid),
            )
            self._evento(con, r["cliente_id"], "servizio", f"{r['nome']}: posizione {stato}", autore)
        self._scrivi(_fn)

    def anticipa_apertura(self, posizione_id: int, data: str, autore: str = "operatore") -> None:
        """Sposta INDIETRO la data di apertura di una posizione (R-806-2): serve quando il
        servizio è stato aperto con la data sbagliata e lo storico, più vecchio, verrebbe
        rifiutato. Solo indietro: i movimenti già registrati restano tutti dopo l'apertura."""
        pid = _intero(posizione_id, "posizione_id", 1, 2**62)
        giorno = valida_data(data, "data di apertura")
        if giorno > self._oggi():
            raise ErroreCRM("data di apertura nel futuro")

        def _fn(con: sqlite3.Connection) -> None:
            r = con.execute(
                "SELECT p.cliente_id, p.aperta_il, s.nome FROM crm_posizioni p "
                "JOIN crm_servizi s ON s.id = p.servizio_id WHERE p.id = ?", (pid,),
            ).fetchone()
            if r is None:
                raise ErroreCRM("posizione inesistente")
            if giorno > str(r["aperta_il"]):
                raise ErroreCRM("la data di apertura si sposta solo indietro "
                                f"(oggi è {r['aperta_il']})")
            con.execute("UPDATE crm_posizioni SET aperta_il = ?, aggiornato_il = ? WHERE id = ?",
                        (giorno, self._ts(), pid))
            self._evento(con, r["cliente_id"], "servizio",
                         f"{r['nome']}: apertura anticipata dal {r['aperta_il']} al {giorno}", autore)
        self._scrivi(_fn)

    def posizioni(self, cliente_id: Optional[int] = None) -> List[Dict[str, Any]]:
        if cliente_id is None:
            return self._leggi("SELECT * FROM crm_posizioni ORDER BY id")
        return self._leggi("SELECT * FROM crm_posizioni WHERE cliente_id = ? ORDER BY id",
                           (cliente_id,))

    # ------------------------------------------------------------------ movimenti
    def valida_movimento(self, posizione_id: int, tipo: str, importo_cents: int,
                         data: Optional[str] = None, fonte: str = "operatore",
                         nota: Optional[str] = None
                         ) -> Tuple[int, str, int, str, str, Optional[str]]:
        """Controlli di un movimento SENZA scrivere (li usa anche l'import, R-803-3).
        Ritorna i valori normalizzati; solleva ErroreCRM."""
        pid = _intero(posizione_id, "posizione_id", 1, 2**62)
        if tipo not in TIPI_MOVIMENTO:
            raise ErroreCRM(f"tipo di movimento non valido (ammessi: {', '.join(TIPI_MOVIMENTO)})")
        imp = _intero(importo_cents, "importo", 1, IMPORTO_MAX_CENTS)
        if fonte not in FONTI_MOVIMENTO:
            raise ErroreCRM("fonte non valida")
        giorno = valida_data(data or self._oggi())
        if giorno > self._oggi():
            raise ErroreCRM("data nel futuro: i movimenti si registrano a cose fatte")
        return pid, tipo, imp, giorno, fonte, _testo(nota, "nota", 500)

    def _inserisci_movimento(self, con: sqlite3.Connection,
                             valori: Tuple[int, str, int, str, str, Optional[str]]) -> int:
        pid, tipo, imp, giorno, fonte, testo_nota = valori
        r = con.execute(
            "SELECT p.cliente_id, p.aperta_il, s.nome FROM crm_posizioni p "
            "JOIN crm_servizi s ON s.id = p.servizio_id WHERE p.id = ?", (pid,),
        ).fetchone()
        if r is None:
            raise ErroreCRM("posizione inesistente")
        # V-2 verifica esterna #381: il registro non si corregge, quindi niente movimenti
        # incoerenti (prima dell'apertura del servizio, o prelievi oltre il capitale)
        if giorno < str(r["aperta_il"]):
            raise ErroreCRM(f"data {giorno} prima dell'apertura del servizio ({r['aperta_il']})")
        if tipo == "prelievo":
            # V-1 bot #381 (2° giro): il capitale che conta è quello ALLA DATA del prelievo
            # e a ogni data successiva, non solo il totale di oggi
            capitale = self._saldo_minimo_da(con, pid, giorno)
            if imp > capitale:
                raise ErroreCRM(f"prelievo di {formatta_euro(imp)} maggiore del capitale "
                                f"disponibile dal {giorno} ({formatta_euro(capitale)})")
        cur = con.execute(
            "INSERT INTO crm_movimenti (posizione_id, tipo, importo_cents, data, fonte, "
            "nota, storno_di, registrato_il) VALUES (?, ?, ?, ?, ?, ?, NULL, ?)",
            (pid, tipo, imp, giorno, fonte, testo_nota, self._ts()),
        )
        autore = fonte if fonte in AUTORI else "operatore"
        self._evento(con, r["cliente_id"], "movimento",
                     f"{r['nome']}: {tipo} {formatta_euro(imp)} ({giorno})", autore)
        return _nuovo_id(cur)

    @staticmethod
    def _capitale(con: sqlite3.Connection, posizione_id: int) -> int:
        """Capitale di una posizione: depositi − prelievi validi. Chiamato dentro `_scrivi`,
        cioè col lucchetto di scrittura già preso (R-806-1)."""
        r = con.execute(
            "SELECT COALESCE(SUM(CASE m.tipo WHEN 'deposito' THEN m.importo_cents "
            "WHEN 'prelievo' THEN -m.importo_cents ELSE 0 END), 0) FROM crm_movimenti m "
            "WHERE m.posizione_id = ? AND m.storno_di IS NULL "
            "AND NOT EXISTS (SELECT 1 FROM crm_movimenti s WHERE s.storno_di = m.id)",
            (posizione_id,),
        ).fetchone()
        return int(r[0])

    @staticmethod
    def _saldo_minimo_da(con: sqlite3.Connection, posizione_id: int, giorno: str) -> int:
        """Il capitale più basso della posizione da `giorno` in poi (depositi − prelievi
        validi, giorno per giorno). Un prelievo datato `giorno` è possibile solo se non
        supera questo valore: altrimenti in qualche data il capitale andrebbe sotto zero."""
        righe = con.execute(
            "SELECT m.data, SUM(CASE m.tipo WHEN 'deposito' THEN m.importo_cents "
            "ELSE -m.importo_cents END) FROM crm_movimenti m "
            "WHERE m.posizione_id = ? AND m.tipo IN ('deposito', 'prelievo') "
            "AND m.storno_di IS NULL "
            "AND NOT EXISTS (SELECT 1 FROM crm_movimenti s WHERE s.storno_di = m.id) "
            "GROUP BY m.data ORDER BY m.data", (posizione_id,),
        ).fetchall()
        # saldo a fine `giorno` (tutto ciò che è datato fino a quel giorno compreso), poi il
        # minimo dei saldi alle date successive
        saldo = sum(int(delta) for data, delta in righe if str(data) <= giorno)
        minimo = saldo
        for data, delta in righe:
            if str(data) > giorno:
                saldo += int(delta)
                minimo = min(minimo, saldo)
        return minimo

    def capitale_minimo_dal(self, posizione_id: int, giorno: str) -> Optional[int]:
        """Il capitale più basso della posizione da `giorno` in poi, in SOLA LETTURA: quanto
        si può prelevare in quella data (stesso conto del controllo nella scrittura; lo usa
        la firma dei comandi di Gas per dirlo PRIMA, R-839-3). None se il DB non risponde."""
        try:
            with self._connect() as con:
                return self._saldo_minimo_da(con, int(posizione_id), valida_data(giorno))
        except (sqlite3.Error, OSError) as e:
            log.warning("CRM: capitale non leggibile (%s): %s", self.db_path, e)
            return None

    def registra_movimento(self, posizione_id: int, tipo: str, importo_cents: int,
                           data: Optional[str] = None, fonte: str = "operatore",
                           nota: Optional[str] = None) -> int:
        valori = self.valida_movimento(posizione_id, tipo, importo_cents, data, fonte, nota)
        return self._scrivi(lambda con: self._inserisci_movimento(con, valori))

    def registra_movimenti(self, righe: List[Tuple[int, str, int, Optional[str], Optional[str]]],
                           fonte: str = "import") -> List[int]:
        """Più movimenti TUTTI O NESSUNO (R-803-3): prima si controllano tutte le righe,
        poi si scrivono in una sola transazione. Righe: (posizione_id, tipo, importo_cents,
        data, nota). Solleva ErroreCRM con l'elenco delle righe sbagliate («riga N: …»)."""
        if not righe:
            return []
        valide = []
        errori: List[str] = []
        for i, (pid, tipo, cents, data, nota) in enumerate(righe, start=1):
            try:
                valide.append(self.valida_movimento(pid, tipo, cents, data, fonte, nota))
            except ErroreCRM as e:
                errori.append(f"riga {i}: {e}")
        if errori:
            raise ErroreCRM("; ".join(errori[:20]) + (" …" if len(errori) > 20 else ""))

        def _fn(con: sqlite3.Connection) -> List[int]:
            ids = []
            for i, v in enumerate(valide, start=1):
                try:
                    ids.append(self._inserisci_movimento(con, v))
                except ErroreCRM as e:  # rollback di tutto il lotto (context manager)
                    raise ErroreCRM(f"riga {i}: {e}") from None
            return ids
        return self._scrivi(_fn)

    def storna_movimento(self, movimento_id: int, fonte: str = "operatore",
                         nota: Optional[str] = None) -> int:
        """Annulla un movimento sbagliato aggiungendo il suo storno (il registro non si
        riscrive). Uno storno non si storna: si registra di nuovo il movimento giusto."""
        mid = _intero(movimento_id, "movimento_id", 1, 2**62)
        if fonte not in FONTI_MOVIMENTO:
            raise ErroreCRM("fonte non valida")
        testo_nota = _testo(nota, "nota", 500)

        def _fn(con: sqlite3.Connection) -> int:
            m = con.execute(
                "SELECT m.*, p.cliente_id FROM crm_movimenti m "
                "JOIN crm_posizioni p ON p.id = m.posizione_id WHERE m.id = ?", (mid,),
            ).fetchone()
            if m is None:
                raise ErroreCRM("movimento inesistente")
            if m["storno_di"] is not None:
                raise ErroreCRM("questo è già uno storno: registra di nuovo il movimento giusto")
            if (m["tipo"] == "deposito" and
                    self._saldo_minimo_da(con, m["posizione_id"], m["data"]) < m["importo_cents"]):
                raise ErroreCRM("lo storno lascerebbe il capitale negativo: storna prima i prelievi")
            cur = con.execute(
                "INSERT INTO crm_movimenti (posizione_id, tipo, importo_cents, data, fonte, "
                "nota, storno_di, registrato_il) VALUES (?, ?, ?, ?, ?, ?, ?, ?)",
                (m["posizione_id"], m["tipo"], m["importo_cents"], m["data"], fonte,
                 testo_nota or f"storno del movimento #{mid}", mid, self._ts()),
            )
            autore = fonte if fonte in AUTORI else "operatore"
            self._evento(con, m["cliente_id"], "movimento",
                         f"Stornato il movimento #{mid} ({m['tipo']} "
                         f"{formatta_euro(m['importo_cents'])})", autore)
            return _nuovo_id(cur)
        return self._scrivi(_fn)

    def movimenti(self, cliente_id: Optional[int] = None) -> List[Dict[str, Any]]:
        """Tutti i movimenti (storni compresi), con `stornato` = 1 se annullato."""
        base = (
            "SELECT m.*, p.cliente_id, p.servizio_id, "
            "EXISTS (SELECT 1 FROM crm_movimenti s WHERE s.storno_di = m.id) AS stornato "
            "FROM crm_movimenti m JOIN crm_posizioni p ON p.id = m.posizione_id "
        )
        if cliente_id is None:
            return self._leggi(base + "ORDER BY m.data, m.id")
        return self._leggi(base + "WHERE p.cliente_id = ? ORDER BY m.data, m.id", (cliente_id,))

    # ------------------------------------------------------------------ proposte
    def crea_proposta(self, cliente_id: int, tipo: str, chiave: str, motivo: str,
                      messaggio: str, valore_stimato_cents: int = 0, livello: int = 1,
                      servizio_id: Optional[int] = None,
                      posizione_id: Optional[int] = None,
                      autore: str = "motore", modello: Optional[str] = None) -> Optional[int]:
        """Nuova proposta «da approvare». None se ce n'è già una aperta con la stessa
        chiave (il motore è idempotente). `modello` = il modello del testo (`messaggi.
        modello_di`), solo se il testo è proprio quello del modello. Solleva ErroreCRM sugli
        input sbagliati."""
        if tipo not in TIPI_PROPOSTA:
            raise ErroreCRM("tipo di proposta non valido")
        mot = _testo(motivo, "motivo", 500, obbligatorio=True)
        msg = _testo(messaggio, "messaggio", TESTO_MAX, obbligatorio=True)
        val = _intero(valore_stimato_cents, "valore_stimato_cents")
        liv = _intero(livello, "livello", 1, 3)
        if modello is not None and (not isinstance(modello, str)
                                    or not _RE_MODELLO.fullmatch(modello)):
            raise ErroreCRM("modello del testo non valido")
        ora = self._ts()
        try:
            with self._connect() as con:
                cur = con.execute(
                    "INSERT INTO crm_proposte (cliente_id, tipo, servizio_id, posizione_id, "
                    "stato, livello, motivo, messaggio, valore_stimato_cents, chiave, "
                    "creata_il, aggiornata_il, modello) "
                    "VALUES (?, ?, ?, ?, 'da_approvare', ?, ?, ?, ?, ?, ?, ?, ?)",
                    (cliente_id, tipo, servizio_id, posizione_id, liv, mot, msg, val,
                     chiave, ora, ora, modello),
                )
                self._evento(con, cliente_id, "proposta",
                             f"Nuova opportunità ({tipo}, livello {liv}): {mot}", autore)
                con.commit()
                return _nuovo_id(cur)
        except sqlite3.IntegrityError as e:
            if "crm_proposte.chiave" in str(e) or "idx_crm_prop_aperta" in str(e):
                return None
            log.warning("CRM: proposta rifiutata dal DB: %s", e)
            raise ErroreCRM(_spiega_integrity(str(e))) from None
        except (sqlite3.Error, OSError) as e:
            log.warning("CRM: crea_proposta fallita (%s): %s", self.db_path, e)
            raise ErroreCRM("database non disponibile: riprova tra poco") from None

    def invii_recenti(self, minuti: int, con: Optional[sqlite3.Connection] = None) -> List[datetime]:
        """Momenti degli invii degli ultimi `minuti` (per il tetto anti-blocco di WhatsApp).
        Confronto fra datetime veri, non fra stringhe: regge il cambio dell'ora legale."""
        soglia = self._orologio() - timedelta(minutes=max(1, int(minuti)))
        sql = "SELECT inviata_il FROM crm_proposte WHERE inviata_il IS NOT NULL"
        righe = (con.execute(sql).fetchall() if con is not None
                 else [(r["inviata_il"],) for r in self._leggi(sql)])
        out = []
        for (ts,) in righe:
            try:
                quando = datetime.fromisoformat(str(ts))
            except ValueError:
                continue
            if quando.tzinfo is None:
                quando = quando.astimezone()
            if quando >= soglia:
                out.append(quando)
        return sorted(out)

    def transiziona_proposta(self, proposta_id: int, nuovo_stato: str,
                             autore: str = "operatore", messaggio: Optional[str] = None,
                             canale: Optional[str] = None,
                             tetto_invii: Optional[Tuple[int, int]] = None,
                             impronta_attesa: Optional[str] = None) -> Dict[str, Any]:
        """Cambia lo stato di una proposta secondo TRANSIZIONI_PROPOSTA. `messaggio`
        (solo da «da_approvare») salva il testo corretto dall'operatore prima dell'invio;
        nota sul rischio e riga STOP si rimettono sempre in fondo (V-2 bot #381, 2° giro).
        `tetto_invii=(n, minuti)`: al massimo n invii in quei minuti (scaglioni, per non farsi
        bloccare da WhatsApp), controllato dentro la transazione. `impronta_attesa`: SHA-256
        del testo approvato nella lista; se il testo salvato è diverso, niente transizione (il
        controllo sta nella stessa transazione, R-1087CRM-3). Ritorna la proposta aggiornata;
        solleva ErroreCRM se la transizione non è ammessa."""
        pid = _intero(proposta_id, "proposta_id", 1, 2**62)
        if nuovo_stato not in STATI_PROPOSTA:
            raise ErroreCRM("stato non valido")
        grezzo: Optional[str] = None
        if messaggio is not None:
            if not isinstance(messaggio, str):
                raise ErroreCRM("messaggio: deve essere testo")
            from modules.crm.messaggi import completa_testo  # import tardivo: messaggi importa store
            grezzo = messaggio.strip()
            messaggio = completa_testo(messaggio)
            if len(messaggio) > TESTO_MAX:
                raise ErroreCRM(f"messaggio troppo lungo: con la nota e la riga STOP supera "
                                f"{TESTO_MAX} caratteri, accorcialo di {len(messaggio) - TESTO_MAX}")
        msg = _testo(messaggio, "messaggio", TESTO_MAX)
        can = _testo(canale, "canale", 40)
        ora = self._ts()

        def _fn(con: sqlite3.Connection) -> Dict[str, Any]:
            p = con.execute("SELECT * FROM crm_proposte WHERE id = ?", (pid,)).fetchone()
            if p is None:
                raise ErroreCRM("proposta inesistente")
            if impronta_attesa is not None and hashlib.sha256(
                    str(p["messaggio"] or "").encode("utf-8")).hexdigest() != impronta_attesa:
                raise ErroreCRM("il testo è cambiato dopo l'ok: si riapprova nella scheda")
            attuale = p["stato"]
            if nuovo_stato not in TRANSIZIONI_PROPOSTA[attuale]:
                raise ErroreCRM(f"passaggio non ammesso: {attuale} → {nuovo_stato}")
            if msg is not None and attuale != "da_approvare":
                raise ErroreCRM("il testo si cambia solo prima dell'invio")
            # R-808-7: il testo rimandato IDENTICO a quello salvato (la pagina lo manda
            # sempre) resta com'è: un testo neutro, nato di proposito senza la nota sul
            # rischio, non se la vede aggiungere all'invio. Un testo cambiato dall'operatore
            # riceve nota e riga STOP come sempre (V-1/V-2 bot #381).
            testo_nuovo = msg if grezzo is None or grezzo != str(p["messaggio"] or "").strip() else None
            if nuovo_stato == "inviata":
                # V-2 bot #381: STOP e consenso si ricontrollano DENTRO la transazione che
                # segna l'invio (uno STOP arrivato un attimo prima, da un'altra scheda o dalla
                # riga di comando, deve bloccarlo)
                c = con.execute("SELECT stato, opt_out, consenso_marketing, telefono "
                                "FROM crm_clienti WHERE id = ?", (p["cliente_id"],)).fetchone()
                if c is None or c["stato"] != "attivo":
                    raise ErroreCRM("non si può inviare: cliente non attivo")
                if c["opt_out"]:
                    raise ErroreCRM("non si può inviare: il cliente ha chiesto STOP")
                if not c["consenso_marketing"]:
                    raise ErroreCRM("non si può inviare: manca il consenso ai messaggi promozionali")
                if not c["telefono"]:
                    raise ErroreCRM("non si può inviare: manca il numero WhatsApp")
                if tetto_invii is not None:
                    n_max, minuti = tetto_invii
                    recenti = self.invii_recenti(minuti, con)
                    if len(recenti) >= max(1, n_max):
                        libero = recenti[-max(1, n_max)] + timedelta(minutes=minuti)
                        attesa = max(1, int((libero - self._orologio()).total_seconds() // 60) + 1)
                        raise ErroreCRM(f"pausa anti-blocco di WhatsApp: già {len(recenti)} invii "
                                        f"negli ultimi {minuti} minuti, riprova tra {attesa} min")
            sets = ["stato = ?", "aggiornata_il = ?"]
            args: List[Any] = [nuovo_stato, ora]
            if testo_nuovo is not None:
                sets += ["messaggio = ?", "modello = NULL"]
                args.append(testo_nuovo)
            if nuovo_stato == "inviata":
                sets += ["inviata_il = ?", "canale = ?"]
                args += [ora, can or "whatsapp"]
            if nuovo_stato in ("accettata", "rifiutata", "senza_risposta", "scartata", "superata"):
                sets.append("esito_il = ?")
                args.append(ora)
            # condizione sullo stato letto: due click concorrenti non passano entrambi
            cur = con.execute(
                f"UPDATE crm_proposte SET {', '.join(sets)} WHERE id = ? AND stato = ?",
                (*args, pid, attuale),
            )
            if cur.rowcount != 1:
                raise ErroreCRM("la proposta è cambiata nel frattempo: ricarica")
            self._evento(con, p["cliente_id"], "proposta",
                         f"Proposta #{pid} ({p['tipo']}): {attuale} → {nuovo_stato}", autore)
            nuova = con.execute("SELECT * FROM crm_proposte WHERE id = ?", (pid,)).fetchone()
            return dict(nuova)
        return self._scrivi(_fn)

    def ripristina_non_inviata(self, proposta_id: int, canale: str, nota: str,
                               autore: str = "sistema",
                               riga_lista: Optional[int] = None) -> Dict[str, Any]:
        """Riporta a «da_approvare» una proposta che l'invio automatico aveva segnato «inviata»
        ma che di sicuro NON è partita (Invio non premuto: tastiera usata, schermo bloccato,
        WhatsApp non davanti, chat non aperta, errore dello script prima del tasto). Solo per
        il canale che l'ha segnata e solo se è ancora «inviata»; toglie data e canale dell'invio (tetto e statistiche tornano
        giusti). Verifica esterna #554, V-1. Con `riga_lista` segna anche, NELLA STESSA
        transazione, la riga di quella lista come «errore» con la nota: o tutte e due le
        cose o nessuna (R-1095CRM-1). Solleva ErroreCRM."""
        pid = _intero(proposta_id, "proposta_id", 1, 2**62)
        can = _testo(canale, "canale", 40, obbligatorio=True)
        perche = _testo(str(nota or "")[:300], "nota", 300, obbligatorio=True)
        lid = None if riga_lista is None else _intero(riga_lista, "lista_id", 1, 2**62)
        ora = self._ts()

        def _fn(con: sqlite3.Connection) -> Dict[str, Any]:
            p = con.execute("SELECT * FROM crm_proposte WHERE id = ?", (pid,)).fetchone()
            if p is None:
                raise ErroreCRM("proposta inesistente")
            if p["stato"] != "inviata" or p["canale"] != can:
                raise ErroreCRM(f"la proposta #{pid} non è «inviata» da {can}: non si ripristina")
            cur = con.execute(
                "UPDATE crm_proposte SET stato = 'da_approvare', inviata_il = NULL, canale = NULL, "
                "aggiornata_il = ? WHERE id = ? AND stato = 'inviata' AND canale = ?",
                (ora, pid, can))
            if cur.rowcount != 1:
                raise ErroreCRM("la proposta è cambiata nel frattempo: ricarica")
            if lid is not None:
                cur = con.execute(
                    "UPDATE crm_liste_righe SET esito = 'errore', nota = ?, esito_il = ? "
                    "WHERE lista_id = ? AND proposta_id = ? AND esito IS NULL",
                    (perche, ora, lid, pid))
                if cur.rowcount != 1:   # la transazione si annulla: la proposta resta «inviata»
                    raise ErroreCRM(f"riga #{pid} della lista #{lid} inesistente o già segnata")
            self._evento(con, p["cliente_id"], "proposta",
                         f"Proposta #{pid} ({p['tipo']}): inviata → da_approvare "
                         f"(non partita: {perche})", autore)
            return dict(con.execute("SELECT * FROM crm_proposte WHERE id = ?", (pid,)).fetchone())
        return self._scrivi(_fn)

    def aggiorna_messaggio(self, proposta_id: int, testo: str, autore: str = "motore",
                           nota: str = "testo riscritto") -> Dict[str, Any]:
        """Sostituisce il testo di una proposta ANCORA da approvare (es. riscritto da Claude
        Opus). Nota sul rischio e riga STOP rimesse in fondo. Solleva ErroreCRM."""
        pid = _intero(proposta_id, "proposta_id", 1, 2**62)
        if not isinstance(testo, str) or not testo.strip():
            raise ErroreCRM("testo vuoto")
        from modules.crm.messaggi import completa_testo  # import tardivo: messaggi importa store
        completo = completa_testo(testo)
        msg = _testo(completo, "messaggio", TESTO_MAX, obbligatorio=True)

        def _fn(con: sqlite3.Connection) -> Dict[str, Any]:
            cur = con.execute(
                "UPDATE crm_proposte SET messaggio = ?, aggiornata_il = ?, modello = NULL "
                "WHERE id = ? AND stato = 'da_approvare'", (msg, self._ts(), pid))
            if cur.rowcount != 1:
                raise ErroreCRM("si può riscrivere solo una proposta ancora da approvare")
            p = con.execute("SELECT * FROM crm_proposte WHERE id = ?", (pid,)).fetchone()
            self._evento(con, p["cliente_id"], "proposta", f"Proposta #{pid}: {nota[:80]}", autore)
            return dict(p)
        return self._scrivi(_fn)

    def conta_eventi_del_giorno(self, tipo: str, contiene: str) -> Optional[int]:
        """Quanti eventi di oggi (orologio dello store) del `tipo` dato contengono `contiene`.
        Il diario del CRM è immutabile, quindi il conto non si può abbassare. None se il DB
        non risponde (chi chiama chiude: niente riscritture senza conto)."""
        try:
            with self._connect() as con:
                r = con.execute(
                    "SELECT COUNT(*) FROM crm_eventi WHERE tipo = ? AND substr(ts, 1, 10) = ? "
                    "AND instr(descrizione, ?) > 0", (tipo, self._oggi(), contiene)).fetchone()
                return int(r[0])
        except (sqlite3.Error, OSError) as e:
            log.warning("CRM: conto degli eventi fallito (%s): %s", self.db_path, e)
            return None

    def segna_evento_entro_tetto(self, tipo: str, descrizione: str, tetto: int,
                                 cliente_id: Optional[int] = None,
                                 motivo: str = "tetto di oggi raggiunto") -> int:
        """Segna sul diario un evento di oggi del `tipo` dato SOLO se quelli già segnati
        oggi sono meno di `tetto`; controllo e scrittura nella stessa transazione con
        lucchetto (R-808-2: due riscritture in parallelo non superano il tetto). Ritorna
        quanti sono con questo. Solleva ErroreCRM(`motivo`) a tetto raggiunto."""
        def fn(con: sqlite3.Connection) -> int:
            n = int(con.execute(
                "SELECT COUNT(*) FROM crm_eventi WHERE tipo = ? AND substr(ts, 1, 10) = ?",
                (tipo, self._oggi())).fetchone()[0])
            if n >= tetto:
                raise ErroreCRM(motivo)
            self._evento(con, cliente_id, tipo, descrizione, "motore")
            return n + 1
        return int(self._scrivi(fn))

    def proposte(self, cliente_id: Optional[int] = None) -> List[Dict[str, Any]]:
        if cliente_id is None:
            return self._leggi("SELECT * FROM crm_proposte ORDER BY id")
        return self._leggi("SELECT * FROM crm_proposte WHERE cliente_id = ? ORDER BY id",
                           (cliente_id,))

    def proposta(self, proposta_id: int) -> Optional[Dict[str, Any]]:
        r = self._leggi("SELECT * FROM crm_proposte WHERE id = ?", (proposta_id,))
        return r[0] if r else None

    # ------------------------------------------------------------------ liste da approvare
    def crea_lista(self, righe: List[Tuple[int, str]]) -> int:
        """Nuova lista «da_approvare» con le proposte date, nell'ordine: (proposta_id,
        impronta del testo). Una lista da approvare già aperta viene annullata (ne resta una
        sola). Solo proposte ancora da approvare. Solleva ErroreCRM."""
        if not isinstance(righe, list) or not righe:
            raise ErroreCRM("lista vuota: nessun messaggio pronto da approvare")
        if len(righe) > LISTA_MAX:
            raise ErroreCRM(f"lista troppo lunga: al massimo {LISTA_MAX} messaggi")
        visti = set()
        pulite: List[Tuple[int, str]] = []
        for x in righe:
            if not isinstance(x, tuple) or len(x) != 2:
                raise ErroreCRM("riga della lista non valida")
            pid = _intero(x[0], "proposta_id", 1, 2**62)
            if pid in visti or not isinstance(x[1], str) or not re.fullmatch(r"[0-9a-f]{64}", x[1]):
                raise ErroreCRM("riga della lista non valida")
            visti.add(pid)
            pulite.append((pid, x[1]))
        ora = self._ts()

        def _fn(con: sqlite3.Connection) -> int:
            for pid, _imp in pulite:
                p = con.execute("SELECT stato FROM crm_proposte WHERE id = ?", (pid,)).fetchone()
                if p is None or p["stato"] != "da_approvare":
                    raise ErroreCRM(f"la proposta #{pid} non è più da approvare")
            vecchie = con.execute("SELECT id FROM crm_liste WHERE stato = 'da_approvare'").fetchall()
            for v in vecchie:
                con.execute("UPDATE crm_liste SET stato = 'annullata', chiusa_il = ? WHERE id = ?",
                            (ora, v["id"]))
                self._evento(con, None, "lista", f"Lista #{v['id']} annullata: ne è pronta una nuova",
                             "sistema")
            cur = con.execute("INSERT INTO crm_liste (stato, creata_il) VALUES ('da_approvare', ?)",
                              (ora,))
            lid = _nuovo_id(cur)
            for i, (pid, imp) in enumerate(pulite, 1):
                con.execute("INSERT INTO crm_liste_righe (lista_id, proposta_id, ordine, impronta) "
                            "VALUES (?, ?, ?, ?)", (lid, pid, i, imp))
            self._evento(con, None, "lista", f"Lista #{lid} pronta: {len(pulite)} messaggi da approvare",
                         "sistema")
            return lid
        return int(self._scrivi(_fn))

    def lista(self, lista_id: int) -> Optional[Dict[str, Any]]:
        r = self._leggi("SELECT * FROM crm_liste WHERE id = ?", (lista_id,))
        return r[0] if r else None

    def ultima_lista(self) -> Optional[Dict[str, Any]]:
        """La lista più recente ancora da approvare o approvata e non chiusa; None se non c'è."""
        r = self._leggi("SELECT * FROM crm_liste WHERE stato IN ('da_approvare', 'approvata') "
                        "ORDER BY id DESC LIMIT 1")
        return r[0] if r else None

    def proposte_in_liste_approvate(self) -> Set[int]:
        """Proposte che stanno in una lista approvata non ancora chiusa né annullata."""
        return {int(r["proposta_id"]) for r in self._leggi(
            "SELECT r.proposta_id FROM crm_liste_righe r JOIN crm_liste l ON l.id = r.lista_id "
            "WHERE l.stato = 'approvata'")}

    def liste_approvate(self) -> List[Dict[str, Any]]:
        """Righe {"lista_id"} delle liste approvate non ancora chiuse né annullate."""
        return self._leggi("SELECT id AS lista_id FROM crm_liste WHERE stato = 'approvata' "
                           "ORDER BY id")

    def righe_lista(self, lista_id: int) -> List[Dict[str, Any]]:
        return self._leggi("SELECT * FROM crm_liste_righe WHERE lista_id = ? ORDER BY ordine",
                           (lista_id,))

    def _cambia_lista(self, lista_id: int, da: Tuple[str, ...], a: str, descrizione: str,
                      autore: str) -> Dict[str, Any]:
        lid = _intero(lista_id, "lista_id", 1, 2**62)
        if a not in STATI_LISTA:
            raise ErroreCRM("stato della lista non valido")
        ora = self._ts()

        def _fn(con: sqlite3.Connection) -> Dict[str, Any]:
            r = con.execute("SELECT * FROM crm_liste WHERE id = ?", (lid,)).fetchone()
            if r is None:
                raise ErroreCRM("lista inesistente")
            if r["stato"] not in da:
                raise ErroreCRM(f"la lista #{lid} è «{r['stato']}»: passaggio a «{a}» non ammesso")
            campo = "approvata_il" if a == "approvata" else "chiusa_il"
            con.execute(f"UPDATE crm_liste SET stato = ?, {campo} = ? WHERE id = ? AND stato = ?",
                        (a, ora, lid, r["stato"]))
            self._evento(con, None, "lista", f"Lista #{lid}: {descrizione}", autore)
            return dict(con.execute("SELECT * FROM crm_liste WHERE id = ?", (lid,)).fetchone())
        return self._scrivi(_fn)

    def approva_lista(self, lista_id: int, autore: str = "operatore") -> Dict[str, Any]:
        """«Va bene» dell'operatore (decisioni 29 e 32): la lista diventa «approvata»."""
        lid = _intero(lista_id, "lista_id", 1, 2**62)
        if not self.righe_lista(lid):
            raise ErroreCRM("lista vuota o inesistente: niente da approvare")
        return self._cambia_lista(lid, ("da_approvare",), "approvata",
                                  "approvata dall'operatore", autore)

    def annulla_lista(self, lista_id: int, autore: str = "operatore",
                      motivo: Optional[str] = None) -> Dict[str, Any]:
        """«Non va bene»: la lista non parte. I messaggi non ancora mandati restano proposte."""
        perche = _testo(motivo, "motivo", 200)
        return self._cambia_lista(lista_id, ("da_approvare", "approvata"), "annullata",
                                  f"annullata ({perche})" if perche else "annullata", autore)

    def chiudi_lista(self, lista_id: int) -> Dict[str, Any]:
        """Tutte le righe hanno un esito: la lista approvata si chiude."""
        return self._cambia_lista(lista_id, ("approvata",), "chiusa", "chiusa: invio finito",
                                  "sistema")

    def togli_da_lista(self, lista_id: int, proposta_id: int,
                       autore: str = "operatore") -> None:
        """«Modifica» (decisione 32): toglie una persona da una lista ancora da approvare."""
        lid = _intero(lista_id, "lista_id", 1, 2**62)
        pid = _intero(proposta_id, "proposta_id", 1, 2**62)

        def _fn(con: sqlite3.Connection) -> None:
            r = con.execute("SELECT stato FROM crm_liste WHERE id = ?", (lid,)).fetchone()
            if r is None or r["stato"] != "da_approvare":
                raise ErroreCRM("si toglie qualcuno solo da una lista ancora da approvare")
            cur = con.execute("DELETE FROM crm_liste_righe WHERE lista_id = ? AND proposta_id = ?",
                              (lid, pid))
            if cur.rowcount != 1:
                raise ErroreCRM(f"la proposta #{pid} non è nella lista #{lid}")
            self._evento(con, None, "lista", f"Lista #{lid}: tolta la proposta #{pid}", autore)
        self._scrivi(_fn)

    def segna_riga_lista(self, lista_id: int, proposta_id: int, esito: str,
                         nota: str = "") -> None:
        """Esito di una riga di una lista approvata (inviata / saltata / errore), una volta sola."""
        if esito not in ESITI_RIGA:
            raise ErroreCRM("esito non valido")
        lid = _intero(lista_id, "lista_id", 1, 2**62)
        pid = _intero(proposta_id, "proposta_id", 1, 2**62)
        nt = (str(nota or "")[:300]) or None
        ora = self._ts()

        def _fn(con: sqlite3.Connection) -> None:
            cur = con.execute(
                "UPDATE crm_liste_righe SET esito = ?, nota = ?, esito_il = ? "
                "WHERE lista_id = ? AND proposta_id = ? AND esito IS NULL",
                (esito, nt, ora, lid, pid))
            if cur.rowcount != 1:
                raise ErroreCRM(f"riga #{pid} della lista #{lid} inesistente o già segnata")
        self._scrivi(_fn)

    # ------------------------------------------------------------------ promemoria
    def adesso_minuto(self) -> str:
        """Ora locale dello store al minuto, «AAAA-MM-GG HH:MM» (come `quando`)."""
        return self._orologio().strftime("%Y-%m-%d %H:%M")

    def valida_promemoria(self, testo: Any, quando: Any,
                          nel_passato: bool = False) -> Tuple[str, str]:
        """Controlli di un promemoria SENZA scrivere (li usa anche la firma dei comandi di
        Gas prima di chiedere il «sì»). Ritorna (testo, quando) puliti; solleva ErroreCRM."""
        txt = _testo(testo, "testo del promemoria", PROMEMORIA_TESTO_MAX, obbligatorio=True)
        assert txt is not None
        ora_q = valida_quando(quando)
        adesso = self.adesso_minuto()
        if ora_q <= adesso and not nel_passato:
            raise ErroreCRM(f"l'ora del promemoria ({ora_q}) è già passata (ora sono le {adesso})")
        limite = self._orologio().replace(tzinfo=None) + timedelta(days=366 * PROMEMORIA_ANNI_MAX)
        if ora_q > limite.strftime("%Y-%m-%d %H:%M"):
            raise ErroreCRM(f"promemoria troppo lontano (oltre {PROMEMORIA_ANNI_MAX} anni): "
                            "controlla l'anno")
        return txt, ora_q

    def aggiungi_promemoria(self, testo: str, quando: str, cliente_id: Optional[int] = None,
                            autore: str = "operatore", nel_passato: bool = False) -> int:
        """Promemoria per l'operatore all'ora locale `quando` («AAAA-MM-GG HH:MM»).
        Nel passato si rifiuta, salvo `nel_passato=True`: serve quando la firma arriva dopo
        l'ora scelta, e allora il promemoria parte subito. Nel diario del CRM va solo l'id,
        mai il testo (può contenere nomi: il diario non si anonimizza)."""
        txt, ora_q = self.valida_promemoria(testo, quando, nel_passato)
        cid = None if cliente_id is None else _intero(cliente_id, "cliente_id", 1, 2**62)

        def _fn(con: sqlite3.Connection) -> int:
            if cid is not None and con.execute(
                    "SELECT 1 FROM crm_clienti WHERE id = ?", (cid,)).fetchone() is None:
                raise ErroreCRM("cliente inesistente")
            cur = con.execute(
                "INSERT INTO crm_promemoria (cliente_id, testo, quando, creato_il) "
                "VALUES (?, ?, ?, ?)", (cid, txt, ora_q, self._ts()))
            nuovo = _nuovo_id(cur)
            self._evento(con, cid, "promemoria", f"Promemoria #{nuovo} per il {ora_q}", autore)
            return nuovo
        return self._scrivi(_fn)

    def annulla_promemoria(self, promemoria_id: int, autore: str = "operatore") -> None:
        """Annulla un promemoria non ancora mandato (resta nel DB, segnato annullato)."""
        pid = _intero(promemoria_id, "promemoria_id", 1, 2**62)

        def _fn(con: sqlite3.Connection) -> None:
            r = con.execute("SELECT cliente_id, avvisato_il, annullato_il FROM crm_promemoria "
                            "WHERE id = ?", (pid,)).fetchone()
            if r is None:
                raise ErroreCRM("promemoria inesistente")
            if r["annullato_il"] is not None:
                raise ErroreCRM("promemoria già annullato")
            if r["avvisato_il"] is not None:
                raise ErroreCRM("promemoria già mandato: non c'è più niente da annullare")
            con.execute("UPDATE crm_promemoria SET annullato_il = ? WHERE id = ?",
                        (self._ts(), pid))
            self._evento(con, r["cliente_id"], "promemoria", f"Promemoria #{pid} annullato", autore)
        self._scrivi(_fn)

    def promemoria(self, solo_in_attesa: bool = True) -> List[Dict[str, Any]]:
        """Promemoria in ordine di ora; di default solo quelli ancora da mandare."""
        if solo_in_attesa:
            return self._leggi("SELECT * FROM crm_promemoria WHERE avvisato_il IS NULL "
                               "AND annullato_il IS NULL ORDER BY quando, id")
        return self._leggi("SELECT * FROM crm_promemoria ORDER BY quando, id")

    def promemoria_scaduti(self) -> List[Dict[str, Any]]:
        """Promemoria arrivati all'ora e non ancora mandati né annullati."""
        return self._leggi("SELECT * FROM crm_promemoria WHERE avvisato_il IS NULL "
                           "AND annullato_il IS NULL AND quando <= ? ORDER BY quando, id",
                           (self.adesso_minuto(),))

    def reclama_promemoria(self, promemoria_id: int) -> bool:
        """Segna il promemoria come mandato PRIMA dell'invio, solo se nessuno l'ha già
        fatto (UPDATE condizionato: due giri insieme non lo mandano due volte). Se l'invio
        poi fallisce, `rilascia_promemoria` lo rimette in coda. Mai solleva: errore → False.

        R-839-5, garanzia dichiarata: di norma UNA volta. Due casi limite: un crash del
        processo fra reclamo e invio perde il promemoria (resta segnato come mandato); un
        invio dato per fallito (tempo scaduto) ma arrivato lo stesso si ripete al giro dopo."""
        if isinstance(promemoria_id, bool) or not isinstance(promemoria_id, int):
            return False
        try:
            with self._connect() as con:
                cur = con.execute(
                    "UPDATE crm_promemoria SET avvisato_il = ? WHERE id = ? "
                    "AND avvisato_il IS NULL AND annullato_il IS NULL",
                    (self._ts(), int(promemoria_id)))
                con.commit()
                return cur.rowcount == 1
        except (sqlite3.Error, OSError, ValueError, TypeError) as e:
            log.warning("CRM: promemoria %s non reclamabile (%s)", promemoria_id, e)
            return False

    def rilascia_promemoria(self, promemoria_id: int) -> None:
        """Rimette in coda un promemoria reclamato ma non mandato. Mai solleva."""
        if isinstance(promemoria_id, bool) or not isinstance(promemoria_id, int):
            return
        try:
            with self._connect() as con:
                con.execute("UPDATE crm_promemoria SET avvisato_il = NULL WHERE id = ? "
                            "AND annullato_il IS NULL", (int(promemoria_id),))
                con.commit()
        except (sqlite3.Error, OSError, ValueError, TypeError) as e:
            log.warning("CRM: promemoria %s non rilasciato (%s)", promemoria_id, e)

    # ------------------------------------------------------------------ diario
    def annota(self, cliente_id: Optional[int], descrizione: str,
               autore: str = "operatore", tipo: str = "nota") -> None:
        desc = _testo(descrizione, "nota", 1000, obbligatorio=True)
        assert desc is not None
        if tipo not in ("nota", "sistema", "scansione"):
            raise ErroreCRM("tipo di nota non valido")
        self._scrivi(lambda con: self._evento(con, cliente_id, tipo, desc, autore))

    def eventi(self, cliente_id: Optional[int] = None, n: int = 50) -> List[Dict[str, Any]]:
        n = max(1, min(int(n), 500))
        if cliente_id is None:
            return self._leggi("SELECT * FROM crm_eventi ORDER BY id DESC LIMIT ?", (n,))
        return self._leggi("SELECT * FROM crm_eventi WHERE cliente_id = ? ORDER BY id DESC LIMIT ?",
                           (cliente_id, n))

    # ------------------------------------------------------------------ broker e deal
    # Decisioni 24, 26, 27 (`reports/crm/decisioni.md`): per ogni broker gli accordi
    # dell'operatore (rebate, performance fee, CPA, anche più d'uno per broker) e per ogni
    # cliente il broker attuale più lo storico con le date. Le cifre le scrive l'operatore
    # (o l'agente su sua indicazione, con `deal-importa`): mai un modello da solo.
    def aggiungi_broker(self, nome: str, note: Optional[str] = None,
                        autore: str = "operatore") -> int:
        nom = nome_broker(nome)
        nota = _testo(note, "note")
        return self._scrivi(lambda con: self._inserisci_broker(con, nom, nota, 1, autore))

    @staticmethod
    def _broker_per_nome(con: sqlite3.Connection, nome: str,
                         escluso: Optional[int] = None) -> Optional[sqlite3.Row]:
        """Broker con lo stesso nome senza badare a maiuscole (anche accentate: casefold, non
        solo il NOCASE di SQLite che vale per l'ASCII), alla forma Unicode né agli spazi ripetuti."""
        def _chiave(t: str) -> str:
            return " ".join(unicodedata.normalize("NFKC", t).split()).casefold()
        chiave = _chiave(nome)
        for r in con.execute("SELECT * FROM crm_broker ORDER BY id"):
            if int(r["id"]) != escluso and _chiave(str(r["nome"])) == chiave:
                return r
        return None

    def _inserisci_broker(self, con: sqlite3.Connection, nome: str, note: Optional[str],
                          attivo: int, autore: str) -> int:
        if self._broker_per_nome(con, nome) is not None:
            raise ErroreCRM("esiste già un broker con questo nome")
        ora = self._ts()
        cur = con.execute(
            "INSERT INTO crm_broker (nome, note, attivo, creato_il, aggiornato_il) "
            "VALUES (?, ?, ?, ?, ?)", (nome, note, attivo, ora, ora))
        nuovo = _nuovo_id(cur)
        self._evento(con, None, "broker", f"Nuovo broker #{nuovo}", autore)
        return nuovo

    def aggiorna_broker(self, broker_id: int, autore: str = "operatore", **campi: Any) -> None:
        bid = _intero(broker_id, "broker_id", 1, 2**62)
        sets: List[str] = []
        args: List[Any] = []
        for k, v in campi.items():
            if k == "nome":
                v = nome_broker(v)
            elif k == "note":
                v = _testo(v, "note")
            elif k == "attivo":
                v = _bool01(v, k)
            else:
                raise ErroreCRM(f"campo non modificabile: {k}")
            sets.append(f"{k} = ?")
            args.append(v)
        if not sets:
            return

        def _fn(con: sqlite3.Connection) -> None:
            if "nome" in campi and self._broker_per_nome(con, args[sets.index("nome = ?")], bid):
                raise ErroreCRM("esiste già un broker con questo nome")
            cur = con.execute(
                f"UPDATE crm_broker SET {', '.join(sets)}, aggiornato_il = ? WHERE id = ?",
                (*args, self._ts(), bid))
            if cur.rowcount != 1:
                raise ErroreCRM("broker inesistente")
            self._evento(con, None, "broker", f"Broker #{bid} aggiornato ({', '.join(campi)})", autore)
        self._scrivi(_fn)

    def elenco_broker(self) -> List[Dict[str, Any]]:
        return self._leggi("SELECT * FROM crm_broker ORDER BY nome COLLATE NOCASE, id")

    @staticmethod
    def valida_deal(campi: Dict[str, Any], tipo: str) -> Dict[str, Any]:
        """Controlla i campi di un deal (già in centesimi, punti base e centesimi di lotto) e
        la coerenza col tipo: una CPA vuole l'importo, una performance fee la percentuale,
        un rebate l'uno o l'altra. Ritorna i valori puliti. Solleva ErroreCRM."""
        if tipo not in TIPI_DEAL:
            raise ErroreCRM(f"tipo di deal non valido (ammessi: {', '.join(TIPI_DEAL)})")
        out: Dict[str, Any] = {}
        for k, v in campi.items():
            if k == "nome":
                v = _testo(v, "nome del deal", NOME_MAX, obbligatorio=True)
            elif k == "note":
                v = _testo(v, "note")
            elif k == "valuta":
                if v not in VALUTE_DEAL:
                    raise ErroreCRM(f"valuta non valida (ammesse: {', '.join(VALUTE_DEAL)})")
            elif k in ("importo_cents", "deposito_minimo_cents"):
                v = _intero(v, k)
            elif k == "percentuale_bp":
                v = _intero(v, k, 0, BP_MAX)
            elif k == "lotti_minimi_x100":
                v = _intero(v, k, 0, LOTTI_MAX_X100)
            elif k in ("solo_clienti_nuovi", "attivo"):
                v = _bool01(v, k)
            else:
                raise ErroreCRM(f"campo del deal sconosciuto: {k}")
            out[k] = v
        return out

    @staticmethod
    def _deal_coerente(tipo: str, importo_cents: int, percentuale_bp: int) -> None:
        if tipo == "cpa" and importo_cents <= 0:
            raise ErroreCRM("CPA: serve l'importo per cliente")
        if tipo == "performance_fee" and percentuale_bp <= 0:
            raise ErroreCRM("performance fee: serve la percentuale")
        if tipo == "performance_fee" and percentuale_bp > PERFORMANCE_FEE_MAX_BP:
            # verifica esterna #466 (14a42075) V-1: sopra il 100% è quasi sempre un refuso
            raise ErroreCRM("performance fee: al massimo 100%")
        if tipo == "rebate" and importo_cents <= 0 and percentuale_bp <= 0:
            raise ErroreCRM("rebate: serve l'importo per lotto o la percentuale")

    def aggiungi_deal(self, broker_id: int, codice: str, tipo: str, nome: str,
                      valuta: str = "EUR", importo_cents: int = 0, percentuale_bp: int = 0,
                      deposito_minimo_cents: int = 0, lotti_minimi_x100: int = 0,
                      solo_clienti_nuovi: Optional[bool] = None, note: Optional[str] = None,
                      autore: str = "operatore") -> int:
        bid = _intero(broker_id, "broker_id", 1, 2**62)
        cod = codice_deal(codice)
        v = self.valida_deal({
            "nome": nome, "valuta": valuta, "importo_cents": importo_cents,
            "percentuale_bp": percentuale_bp, "deposito_minimo_cents": deposito_minimo_cents,
            "lotti_minimi_x100": lotti_minimi_x100, "note": note,
            **({} if solo_clienti_nuovi is None else {"solo_clienti_nuovi": solo_clienti_nuovi})},
            tipo)

        def _fn(con: sqlite3.Connection) -> int:
            if not con.execute("SELECT 1 FROM crm_broker WHERE id = ?", (bid,)).fetchone():
                raise ErroreCRM("broker inesistente")
            return self._inserisci_deal(con, bid, cod, tipo, v, autore)
        return self._scrivi(_fn)

    def _inserisci_deal(self, con: sqlite3.Connection, broker_id: int, codice: str, tipo: str,
                        v: Dict[str, Any], autore: str) -> int:
        """`v`: valori già passati da `valida_deal`. Mancanti → default (CPA: solo clienti
        nuovi, come di solito)."""
        if v.get("nome") is None:
            raise ErroreCRM(f"deal {codice}: serve il nome")
        r = {"valuta": "EUR", "importo_cents": 0, "percentuale_bp": 0,
             "deposito_minimo_cents": 0, "lotti_minimi_x100": 0,
             "solo_clienti_nuovi": int(tipo == "cpa"), "note": None, "attivo": 1}
        r.update(v)
        self._deal_coerente(tipo, int(r["importo_cents"]), int(r["percentuale_bp"]))
        ora = self._ts()
        cur = con.execute(
            "INSERT INTO crm_deal (broker_id, codice, tipo, nome, valuta, importo_cents, "
            "percentuale_bp, deposito_minimo_cents, lotti_minimi_x100, solo_clienti_nuovi, "
            "note, attivo, creato_il, aggiornato_il) "
            "VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)",
            (broker_id, codice, tipo, r["nome"], r["valuta"], r["importo_cents"], r["percentuale_bp"],
             r["deposito_minimo_cents"], r["lotti_minimi_x100"], r["solo_clienti_nuovi"],
             r["note"], r["attivo"], ora, ora))
        nuovo = _nuovo_id(cur)
        # niente cifre nel diario: bastano gli id (le cifre stanno nella riga del deal)
        self._evento(con, None, "deal", f"Nuovo deal #{nuovo} ({tipo}) sul broker #{broker_id}", autore)
        return nuovo

    def importa_broker_deal(self, voci: List[Dict[str, Any]],
                            autore: str = "operatore") -> Dict[str, int]:
        """Broker e deal in blocco, TUTTO O NIENTE in una sola transazione (`deal-importa`,
        decisione 27: le cifre le dà l'operatore all'agente, che prepara il comando).
        Voce: {"nome": broker, "note"?, "attivo"?, "deal": [{"codice", "tipo", campi di
        `_CAMPI_DEAL` già in centesimi/punti base}]}. Il broker si riconosce dal nome (senza
        badare a maiuscole), il deal da broker + codice: rilanciare lo stesso import non
        crea doppioni e aggiorna solo ciò che è cambiato. I deal che non compaiono restano
        come sono (per spegnerne uno: "attivo": false)."""
        if not isinstance(voci, list) or not voci:
            raise ErroreCRM("nessun broker da importare")
        pronti: List[Tuple[str, Dict[str, Any], List[Tuple[str, str, Dict[str, Any]]]]] = []
        visti: set = set()
        for voce in voci:
            if not isinstance(voce, dict):
                raise ErroreCRM("ogni broker è un oggetto con nome e deal")
            nome = nome_broker(voce.get("nome"))
            if nome.casefold() in visti:
                raise ErroreCRM(f"broker {nome!r} ripetuto")
            visti.add(nome.casefold())
            campi_b: Dict[str, Any] = {}
            if "note" in voce:
                campi_b["note"] = _testo(voce["note"], "note")
            if "attivo" in voce:
                campi_b["attivo"] = _bool01(voce["attivo"], "attivo")
            deal_grezzi = voce.get("deal", [])
            if not isinstance(deal_grezzi, list):
                raise ErroreCRM(f"broker {nome!r}: «deal» deve essere un elenco")
            deal: List[Tuple[str, str, Dict[str, Any]]] = []
            codici: set = set()
            for x in deal_grezzi:
                if not isinstance(x, dict):
                    raise ErroreCRM(f"broker {nome!r}: ogni deal è un oggetto")
                try:
                    cod = codice_deal(x.get("codice"))
                    if cod in codici:
                        raise ErroreCRM("codice ripetuto")
                    codici.add(cod)
                    tipo = x.get("tipo")
                    extra = set(x) - {"codice", "tipo"} - set(self._CAMPI_DEAL)
                    if extra:
                        raise ErroreCRM(f"campi sconosciuti: {', '.join(sorted(map(str, extra)))}")
                    v = self.valida_deal({k: x[k] for k in self._CAMPI_DEAL if k in x}, str(tipo))
                except ErroreCRM as e:
                    raise ErroreCRM(f"broker {nome!r}, deal {x.get('codice')!r}: {e}") from None
                deal.append((cod, str(tipo), v))
            pronti.append((nome, campi_b, deal))
        conti = {"broker_nuovi": 0, "broker_aggiornati": 0, "deal_nuovi": 0,
                 "deal_aggiornati": 0, "deal_invariati": 0}

        def _fn(con: sqlite3.Connection) -> Dict[str, int]:
            for nome, campi_b, deal in pronti:
                b = self._broker_per_nome(con, nome)
                if b is None:
                    bid = self._inserisci_broker(con, nome, campi_b.get("note"),
                                                 int(campi_b.get("attivo", 1)), autore)
                    conti["broker_nuovi"] += 1
                else:
                    bid = int(b["id"])
                    cambiati = {k: v for k, v in campi_b.items() if b[k] != v}
                    if cambiati:
                        con.execute(f"UPDATE crm_broker SET {', '.join(f'{k} = ?' for k in cambiati)}, "
                                    "aggiornato_il = ? WHERE id = ?", (*cambiati.values(), self._ts(), bid))
                        self._evento(con, None, "broker",
                                     f"Broker #{bid} aggiornato ({', '.join(cambiati)})", autore)
                        conti["broker_aggiornati"] += 1
                for cod, tipo, v in deal:
                    try:
                        x = con.execute("SELECT * FROM crm_deal WHERE broker_id = ? AND codice = ?",
                                        (bid, cod)).fetchone()
                        if x is None:
                            self._inserisci_deal(con, bid, cod, tipo, v, autore)
                            conti["deal_nuovi"] += 1
                            continue
                        if str(x["tipo"]) != tipo:
                            raise ErroreCRM(f"il tipo di un deal non cambia (è {x['tipo']}): "
                                            "per un accordo diverso usa un codice nuovo")
                        cambiati = {k: val for k, val in v.items() if x[k] != val}
                        finale = dict(x)
                        finale.update(cambiati)
                        self._deal_coerente(tipo, int(finale["importo_cents"]), int(finale["percentuale_bp"]))
                    except ErroreCRM as e:
                        raise ErroreCRM(f"broker {nome!r}, deal {cod!r}: {e}") from None
                    if not cambiati:
                        conti["deal_invariati"] += 1
                        continue
                    con.execute(f"UPDATE crm_deal SET {', '.join(f'{k} = ?' for k in cambiati)}, "
                                "aggiornato_il = ? WHERE id = ?", (*cambiati.values(), self._ts(), int(x["id"])))
                    self._evento(con, None, "deal",
                                 f"Deal #{x['id']} aggiornato ({', '.join(cambiati)})", autore)
                    conti["deal_aggiornati"] += 1
            return conti
        return self._scrivi(_fn)

    _CAMPI_DEAL = ("nome", "valuta", "importo_cents", "percentuale_bp", "deposito_minimo_cents",
                   "lotti_minimi_x100", "solo_clienti_nuovi", "note", "attivo")

    def aggiorna_deal(self, deal_id: int, autore: str = "operatore", **campi: Any) -> None:
        """Il tipo e il codice di un deal non cambiano (per un accordo diverso se ne fa uno
        nuovo); il resto sì. La coerenza col tipo si ricontrolla sui valori finali."""
        did = _intero(deal_id, "deal_id", 1, 2**62)
        for k in campi:
            if k not in self._CAMPI_DEAL:
                raise ErroreCRM(f"campo non modificabile: {k}")
        if not campi:
            return

        def _fn(con: sqlite3.Connection) -> None:
            riga = con.execute("SELECT * FROM crm_deal WHERE id = ?", (did,)).fetchone()
            if riga is None:
                raise ErroreCRM("deal inesistente")
            v = self.valida_deal(dict(campi), str(riga["tipo"]))
            finale = dict(riga)
            finale.update(v)
            self._deal_coerente(str(riga["tipo"]), int(finale["importo_cents"]),
                                int(finale["percentuale_bp"]))
            con.execute(
                f"UPDATE crm_deal SET {', '.join(f'{k} = ?' for k in v)}, aggiornato_il = ? "
                "WHERE id = ?", (*v.values(), self._ts(), did))
            self._evento(con, None, "deal", f"Deal #{did} aggiornato ({', '.join(campi)})", autore)
        self._scrivi(_fn)

    def elenco_deal(self, broker_id: Optional[int] = None) -> List[Dict[str, Any]]:
        if broker_id is None:
            return self._leggi("SELECT * FROM crm_deal ORDER BY broker_id, tipo, id")
        return self._leggi("SELECT * FROM crm_deal WHERE broker_id = ? ORDER BY tipo, id",
                           (broker_id,))

    def _controlla_periodo(self, con: sqlite3.Connection, cliente_id: int, broker_id: int,
                           deal_id: Optional[int], dal: str, al: Optional[str],
                           escluso: Optional[int] = None) -> None:
        """Cliente e broker esistono, il deal è di quel broker, le date non sono nel futuro
        e il periodo non si accavalla con un altro dello stesso cliente."""
        if not con.execute("SELECT 1 FROM crm_clienti WHERE id = ?", (cliente_id,)).fetchone():
            raise ErroreCRM("cliente inesistente")
        if not con.execute("SELECT 1 FROM crm_broker WHERE id = ?", (broker_id,)).fetchone():
            raise ErroreCRM("broker inesistente")
        if deal_id is not None:
            riga = con.execute("SELECT broker_id FROM crm_deal WHERE id = ?", (deal_id,)).fetchone()
            if riga is None:
                raise ErroreCRM("deal inesistente")
            if int(riga["broker_id"]) != broker_id:
                raise ErroreCRM("il deal scelto è di un altro broker")
        oggi = self._oggi()
        if dal > oggi or (al is not None and al > oggi):
            raise ErroreCRM("date del broker: niente date nel futuro")
        if al is not None and al < dal:
            raise ErroreCRM("date del broker: la fine viene prima dell'inizio")
        if al is not None and al == dal:
            # bot #466 V-1: un periodo di zero giorni non si accavalla con niente e farebbe
            # risultare il cliente «già stato» sul broker (CPA «solo clienti nuovi» esclusa)
            raise ErroreCRM("date del broker: un periodo deve durare almeno un giorno "
                            "(se è un errore, togli il periodo)")
        fine = al or "9999-12-31"
        for r in con.execute("SELECT id, dal, al FROM crm_clienti_broker WHERE cliente_id = ?",
                             (cliente_id,)):
            if escluso is not None and int(r["id"]) == escluso:
                continue
            # i periodi si toccano (uno finisce il giorno in cui inizia l'altro) ma non si
            # accavallano
            if dal < (r["al"] or "9999-12-31") and str(r["dal"]) < fine:
                raise ErroreCRM(f"date del broker: si accavallano col periodo dal {r['dal']}"
                                + (f" al {r['al']}" if r["al"] else " (attuale)"))

    def cambia_broker(self, cliente_id: int, broker_id: int, dal: Optional[str] = None,
                      deal_id: Optional[int] = None, note: Optional[str] = None,
                      autore: str = "operatore") -> int:
        """Il cliente adesso è su `broker_id` (dal giorno `dal`, default oggi). Il broker
        attuale di prima, se c'è, si chiude in quella data e passa nello storico. Con la stessa
        data d'arrivo del broker attuale è una correzione; se il broker scelto è quello del
        periodo che finiva proprio quel giorno, quel periodo si riapre (cambio annullato)."""
        cid = _intero(cliente_id, "cliente_id", 1, 2**62)
        bid = _intero(broker_id, "broker_id", 1, 2**62)
        did = None if deal_id is None else _intero(deal_id, "deal_id", 1, 2**62)
        giorno = valida_data(dal, "dal") if dal is not None else self._oggi()
        nota = _testo(note, "note")
        ora = self._ts()

        def _riapri(con: sqlite3.Connection, tolto: Optional[sqlite3.Row]) -> Optional[int]:
            """Bot #466 su 14a42075, V-1: un periodo chiuso sullo stesso broker e deal che
            finisce proprio il giorno `giorno` è lo stesso soggiorno, quindi si riapre invece di
            spezzarlo in due (annullare lo stesso giorno un cambio sbagliato, oppure segnare di
            nuovo il broker di prima dopo aver tolto il periodo sbagliato)."""
            prec = con.execute(
                "SELECT * FROM crm_clienti_broker WHERE cliente_id = ? AND al = ? AND broker_id = ? "
                "AND deal_id IS ? ORDER BY id DESC LIMIT 1", (cid, giorno, bid, did)).fetchone()
            if prec is None:
                return None
            if tolto is not None:
                con.execute("DELETE FROM crm_clienti_broker WHERE id = ?", (int(tolto["id"]),))
            self._controlla_periodo(con, cid, bid, did, str(prec["dal"]), None, escluso=int(prec["id"]))
            con.execute("UPDATE crm_clienti_broker SET al = NULL, note = COALESCE(?, note) WHERE id = ?",
                        (nota, int(prec["id"])))
            desc = f"Broker: di nuovo sul broker #{bid} dal {prec['dal']} (periodo riaperto il {giorno}"
            desc += f", tolto il broker #{tolto['broker_id']})" if tolto is not None else ")"
            self._evento(con, cid, "broker", desc, autore)
            return int(prec["id"])

        def _fn(con: sqlite3.Connection) -> int:
            att = con.execute("SELECT * FROM crm_clienti_broker WHERE cliente_id = ? AND al IS NULL",
                              (cid,)).fetchone()
            if att is not None:
                if int(att["broker_id"]) == bid and att["deal_id"] == did:
                    raise ErroreCRM("il cliente è già su questo broker (con questo deal)")
                if giorno < str(att["dal"]):
                    raise ErroreCRM(f"la data del cambio viene prima dell'arrivo sul broker "
                                    f"attuale ({att['dal']})")
                if giorno == str(att["dal"]):
                    riaperto = _riapri(con, att)
                    if riaperto is not None:
                        return riaperto
                    # bot #466 V-1: cambio nello stesso giorno dell'arrivo = correzione del
                    # broker attuale, non un periodo di zero giorni sul broker sbagliato
                    self._controlla_periodo(con, cid, bid, did, giorno, None, escluso=int(att["id"]))
                    con.execute("UPDATE crm_clienti_broker SET broker_id = ?, deal_id = ?, "
                                "note = COALESCE(?, note) WHERE id = ?",
                                (bid, did, nota, int(att["id"])))
                    self._evento(con, cid, "broker",
                                 f"Broker: corretto il broker attuale dal {giorno}: ora #{bid} "
                                 f"(era #{att['broker_id']})", autore)
                    return int(att["id"])
                con.execute("UPDATE crm_clienti_broker SET al = ? WHERE id = ?", (giorno, int(att["id"])))
            else:
                riaperto = _riapri(con, None)
                if riaperto is not None:
                    return riaperto
            self._controlla_periodo(con, cid, bid, did, giorno, None)
            cur = con.execute(
                "INSERT INTO crm_clienti_broker (cliente_id, broker_id, deal_id, dal, al, note, creato_il) "
                "VALUES (?, ?, ?, ?, NULL, ?, ?)", (cid, bid, did, giorno, nota, ora))
            desc = f"Broker: ora sul broker #{bid} dal {giorno}"
            if att is not None:
                desc += f" (prima sul broker #{att['broker_id']})"
            self._evento(con, cid, "broker", desc, autore)
            return _nuovo_id(cur)
        return self._scrivi(_fn)

    def lascia_broker(self, cliente_id: int, al: Optional[str] = None,
                      autore: str = "operatore") -> None:
        """Il cliente non è più su nessun broker (conto chiuso): l'attuale passa nello storico."""
        cid = _intero(cliente_id, "cliente_id", 1, 2**62)
        giorno = valida_data(al, "al") if al is not None else self._oggi()

        def _fn(con: sqlite3.Connection) -> None:
            att = con.execute("SELECT * FROM crm_clienti_broker WHERE cliente_id = ? AND al IS NULL",
                              (cid,)).fetchone()
            if att is None:
                raise ErroreCRM("il cliente non ha un broker attuale")
            if giorno < str(att["dal"]) or giorno > self._oggi():
                raise ErroreCRM(f"data non valida: tra l'arrivo sul broker ({att['dal']}) e oggi")
            if giorno == str(att["dal"]):
                raise ErroreCRM(f"il cliente è arrivato su questo broker lo stesso giorno "
                                f"({att['dal']}): se era un errore, togli il periodo")
            con.execute("UPDATE crm_clienti_broker SET al = ? WHERE id = ?", (giorno, int(att["id"])))
            self._evento(con, cid, "broker", f"Broker: lasciato il broker #{att['broker_id']} il {giorno}",
                         autore)
        self._scrivi(_fn)

    def aggiungi_periodo_broker(self, cliente_id: int, broker_id: int, dal: str, al: str,
                                deal_id: Optional[int] = None, note: Optional[str] = None,
                                autore: str = "operatore") -> int:
        """Un periodo PASSATO su un broker (per caricare lo storico: serve a sapere se una
        CPA «solo clienti nuovi» è ancora possibile)."""
        cid = _intero(cliente_id, "cliente_id", 1, 2**62)
        bid = _intero(broker_id, "broker_id", 1, 2**62)
        did = None if deal_id is None else _intero(deal_id, "deal_id", 1, 2**62)
        g_dal = valida_data(dal, "dal")
        g_al = valida_data(al, "al")
        nota = _testo(note, "note")
        ora = self._ts()

        def _fn(con: sqlite3.Connection) -> int:
            self._controlla_periodo(con, cid, bid, did, g_dal, g_al)
            cur = con.execute(
                "INSERT INTO crm_clienti_broker (cliente_id, broker_id, deal_id, dal, al, note, creato_il) "
                "VALUES (?, ?, ?, ?, ?, ?, ?)", (cid, bid, did, g_dal, g_al, nota, ora))
            self._evento(con, cid, "broker", f"Broker: storico, sul broker #{bid} dal {g_dal} al {g_al}",
                         autore)
            return _nuovo_id(cur)
        return self._scrivi(_fn)

    def cancella_periodo_broker(self, periodo_id: int, autore: str = "operatore") -> None:
        """Toglie un periodo scritto per errore. Il diario del CRM (immutabile) ne tiene
        traccia con broker e date, quindi niente si perde davvero."""
        pid = _intero(periodo_id, "periodo_id", 1, 2**62)

        def _fn(con: sqlite3.Connection) -> None:
            r = con.execute("SELECT * FROM crm_clienti_broker WHERE id = ?", (pid,)).fetchone()
            if r is None:
                raise ErroreCRM("periodo inesistente")
            con.execute("DELETE FROM crm_clienti_broker WHERE id = ?", (pid,))
            self._evento(con, int(r["cliente_id"]), "broker",
                         f"Broker: tolto il periodo sul broker #{r['broker_id']} dal {r['dal']}"
                         + (f" al {r['al']}" if r["al"] else " (era l'attuale)"), autore)
        self._scrivi(_fn)

    def periodi_broker(self, cliente_id: Optional[int] = None) -> List[Dict[str, Any]]:
        if cliente_id is None:
            return self._leggi("SELECT * FROM crm_clienti_broker ORDER BY cliente_id, dal, id")
        return self._leggi("SELECT * FROM crm_clienti_broker WHERE cliente_id = ? ORDER BY dal, id",
                           (cliente_id,))

    # ------------------------------------------------------------------ backup
    def backup(self, dest_dir: Optional[Union[str, Path]] = None,
               keep: int = BACKUP_KEEP, ultime: int = BACKUP_ULTIME) -> Optional[Path]:
        """Copia coerente del DB (API di backup di SQLite, anche mentre il server scrive) in
        `dest_dir` (default: `.gas_memory_crm_backup/` accanto al DB, nome protetto dal
        cancello). Tiene la copia più recente di ognuno degli ultimi `keep` GIORNI più le ultime
        `ultime` copie (R-853-2: con «le ultime 30 copie» un CRM che si riavvia a
        ripetizione, una copia per avvio, cancellava in pochi minuti i giorni prima).
        Contano solo i nomi `crm-AAAAMMGG-HHMMSS.db` fino a domani: la copia appena fatta, le
        copie fatte a mano e quelle con una data nel futuro non si cancellano mai.
        None se fallisce (§9: mai solleva)."""
        try:
            cartella = Path(dest_dir) if dest_dir else self.db_path.parent / BACKUP_DIRNAME
            cartella.mkdir(parents=True, exist_ok=True)
            adesso = self._orologio()
            nome = f"crm-{adesso.strftime('%Y%m%d-%H%M%S')}.db"
            dest = cartella / nome
            with self._connect() as src:
                dst = sqlite3.connect(str(dest))
                try:
                    src.backup(dst)
                finally:
                    dst.close()
            os.chmod(dest, 0o600)  # V-4 verifica esterna #386: dati dei clienti, solo il proprietario
            # nome crm-AAAAMMGG-HHMMSS: ordine di tempo. V-1 bot #404: solo i nomi in questo
            # formato; una copia fatta a mano (crm-prima-import.db) non prende il posto di un
            # giorno e non viene mai toccata
            tutte = sorted(c for c in cartella.glob("crm-*.db") if _NOME_COPIA.fullmatch(c.name))
            # V-3 bot / V-1 verifica esterna #404 (2° giro): copie con data oltre domani (orologio
            # del Mac andato avanti e poi corretto) non occupano giorni né «ultime» e non si
            # cancellano: lo si scrive nel registro; tornano normali quando l'orologio le raggiunge
            limite = f"crm-{(adesso + timedelta(days=1)).strftime('%Y%m%d-%H%M%S')}.db"
            futuro = [c for c in tutte if c.name > limite]
            if futuro:
                log.warning("CRM: %d copie locali con una data nel futuro (orologio del Mac "
                            "sbagliato?) in %s: non contano e non si cancellano", len(futuro), cartella)
            copie = [c for c in tutte if c.name <= limite]
            per_giorno: Dict[str, Path] = {}
            for c in copie:
                per_giorno[c.name[4:12]] = c  # resta la più recente del giorno
            tenere = set(copie[-max(1, ultime):])
            tenere.update(per_giorno[g] for g in sorted(per_giorno)[-max(1, keep):])
            # V-1 verifica esterna #404: con l'orologio tornato indietro la copia appena fatta
            # ha un nome «più vecchio» delle altre; non va mai cancellata (e il server non deve
            # dire «copia OK» su un file che non c'è)
            tenere.add(dest)
            for vecchia in copie:
                if vecchia not in tenere:
                    vecchia.unlink(missing_ok=True)
            return dest
        except (sqlite3.Error, OSError) as e:
            log.warning("CRM: backup fallito (%s): %s", self.db_path, e)
            return None

    # ------------------------------------------------------------------ fotografia
    def fotografia(self) -> Optional[Dict[str, List[Dict[str, Any]]]]:
        """Tutte le tabelle lette in UNA transazione (vista coerente anche se Gas o la CLI
        scrivono nel frattempo). None se il DB non risponde: chi conta non deve scambiare
        un errore per «zero clienti»."""
        try:
            with self._connect() as con:
                con.execute("BEGIN")
                out = {
                    "servizi": self._rows(con.execute("SELECT * FROM crm_servizi ORDER BY priorita, id")),
                    "clienti": self._rows(con.execute("SELECT * FROM crm_clienti ORDER BY id")),
                    "posizioni": self._rows(con.execute("SELECT * FROM crm_posizioni ORDER BY id")),
                    "movimenti": self._rows(con.execute(
                        "SELECT m.*, EXISTS (SELECT 1 FROM crm_movimenti s WHERE s.storno_di = m.id) "
                        "AS stornato FROM crm_movimenti m ORDER BY m.data, m.id")),
                    "proposte": self._rows(con.execute("SELECT * FROM crm_proposte ORDER BY id")),
                    "broker": self._rows(con.execute(
                        "SELECT * FROM crm_broker ORDER BY nome COLLATE NOCASE, id")),
                    "deal": self._rows(con.execute("SELECT * FROM crm_deal ORDER BY broker_id, tipo, id")),
                    "clienti_broker": self._rows(con.execute(
                        "SELECT * FROM crm_clienti_broker ORDER BY cliente_id, dal, id")),
                }
                con.execute("COMMIT")
                return out
        except (sqlite3.Error, OSError) as e:
            log.warning("CRM: fotografia fallita (%s): %s", self.db_path, e)
            return None


def _nuovo_id(cur: sqlite3.Cursor) -> int:
    """Id della riga appena inserita (sempre presente dopo un INSERT riuscito)."""
    if cur.lastrowid is None:
        raise ErroreCRM("inserimento non riuscito")
    return int(cur.lastrowid)


def _spiega_integrity(msg: str) -> str:
    if "idx_crm_clienti_lead" in msg or "crm_clienti.contatto_id" in msg:
        return "questo lead è già un cliente"
    if "idx_crm_clienti_tel" in msg or "crm_clienti.telefono" in msg:
        return "esiste già un cliente con questo numero di telefono"
    if "crm_servizi.codice" in msg:
        return "esiste già un servizio con questo codice"
    if "idx_crm_mov_storno" in msg or "crm_movimenti.storno_di" in msg:
        return "questo movimento è già stato stornato"
    if "crm_broker.nome" in msg:
        return "esiste già un broker con questo nome"
    if "crm_deal.broker_id, crm_deal.codice" in msg:
        return "questo broker ha già un deal con questo codice"
    if "idx_crm_cb_attuale" in msg or "crm_clienti_broker.cliente_id" in msg:
        return "il cliente ha già un broker attuale: usa il cambio di broker"
    if "CHECK constraint failed" in msg and "tipo = 'cpa'" in msg:
        return ("deal senza cifra: una CPA vuole l'importo, una performance fee la "
                "percentuale, un rebate l'importo per lotto o la percentuale")
    if "FOREIGN KEY" in msg:
        return "riferimento inesistente (cliente, servizio o posizione)"
    if "crm_posizioni.cliente_id, crm_posizioni.servizio_id" in msg:
        return "il cliente è già in questo servizio"
    return "dato non valido per il database"


def default_db_path(root: Union[str, Path]) -> Path:
    return Path(root) / DEFAULT_DB_FILENAME


def percorso_db(root: Union[str, Path]) -> Path:
    """Il file dei dati veri: `GAS_CRM_DB` se impostata, altrimenti quello di default
    accanto a Gas. Unica fonte del percorso per la riga di comando E per il kernel (che
    deve riconoscere i clienti per la regola dei modelli)."""
    env = os.environ.get("GAS_CRM_DB", "").strip()
    return Path(env) if env else default_db_path(root)


def identita_clienti(db_path: Union[str, Path]) -> Optional[List[Dict[str, Any]]]:
    """Nome, telefono ed email di TUTTI i clienti del CRM, in SOLA LETTURA, nella forma dei
    contatti della rubrica: servono al kernel per riconoscere i dati dei clienti e mandare
    quei turni solo al cervello forte (regola dei modelli, R-803-4). `merged_into="crm"`
    li fa trattare come le lapidi: usati solo per gli identificativi, mai elencati nel
    blocco di memoria. File assente o senza tabella → [] (nessun cliente). Lettura fallita
    → None: chi chiama chiude (fail-closed, tutto al forte). Mai solleva.

    R-808-3: dopo un crash del CRM a metà scrittura resta un journal «caldo» e la sola
    lettura (`mode=ro`) fallisce («readonly database»). Allora si riapre il file con una
    connessione normale, usata SOLO per leggere: è SQLite stesso che annulla la scrittura
    a metà (come farebbe il CRM alla prima apertura). Se fallisce anche così → None."""
    p = Path(db_path)

    def leggi(con: sqlite3.Connection) -> Optional[List[Any]]:
        try:
            c = con.execute("SELECT name FROM sqlite_master WHERE type = 'table' "
                            "AND name = 'crm_clienti'").fetchone()
            if c is None:
                return None
            return con.execute("SELECT nome, telefono, email FROM crm_clienti").fetchall()
        finally:
            con.close()

    try:
        if not p.exists():
            return []
        try:
            righe = leggi(sqlite3.connect(p.resolve().as_uri() + "?mode=ro", uri=True, timeout=5))
        except sqlite3.OperationalError as e:
            # R-809-1: solo il caso del journal rimasto («readonly database»); un file
            # bloccato dal CRM («database is locked») non si riapre: niente doppia attesa
            if not p.is_file() or "readonly" not in str(e).lower():
                raise
            log.warning("CRM: lettura in sola lettura fallita (%s): riapro per ripristinare "
                        "una scrittura interrotta", e)
            righe = leggi(sqlite3.connect(str(p), timeout=5))
    except (sqlite3.Error, OSError, ValueError) as e:
        log.warning("CRM: identità dei clienti illeggibili (%s): %s", p, e)
        return None
    if righe is None:
        return []
    return [{"nome": r[0] or "", "chiave": r[2] or "", "contatto": r[1] or "",
             "merged_into": "crm", "stato": "chiuso"} for r in righe]

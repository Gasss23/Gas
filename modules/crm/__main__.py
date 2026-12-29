"""Riga di comando del CRM: `python -m modules.crm <comando>`.

Comandi:
  serve [--demo] [--porta N]     dashboard in tempo reale (token in GAS_CRM_TOKEN)
  scan [--demo]                  una scansione del motore delle opportunità
  riepilogo [--demo]             numeri principali in testo
  spiega ID [--demo]             perché il motore propone (o no) qualcosa a un cliente
  demo                           crea il DB dimostrativo (.gas_memory_crm_demo.db)
  backup                         copia di sicurezza del DB in .gas_memory_crm_backup/ e,
                                 con GAS_CRM_BACKUP_PASSWORD, copia CIFRATA su iCloud Drive
  ripristina FILE.gascrm [--dest] rimette il DB da una copia cifrata (mai sovrascrive)
  servizio --codice C --nome N --modello M [--commissione 25] [--fissa 99] [--minimo 1000]
           [--rendimento 3] [--priorita 10]
  cliente --nome N [--telefono T] [--email E] [--consenso]
  posizione --cliente ID --servizio CODICE [--capitale 10.000] [--data AAAA-MM-GG]
  movimento --cliente ID --servizio CODICE --tipo T --importo 1.234,56 [--data …] [--nota …]
  import FILE.csv                movimenti da CSV: telefono;servizio;tipo;importo;data;nota
  deal-importa [FILE.json]       broker e deal in blocco (JSON, da file o dallo standard input;
                                 tutto o niente; rilanciato non crea doppioni)
  deal-elenco                    broker, deal e quanti clienti ci sono sopra
  lista-prepara                  lista dei messaggi da approvare (solo nomi e proposte)
  lista-mostra [ID]              la lista (l'ultima aperta se manca l'ID) con gli esiti
  lista-togli ID PROPOSTA        «Modifica»: toglie una persona dalla lista da approvare
  lista-approva ID               «Va bene» dell'operatore
  lista-annulla ID               «Non va bene»: la lista non parte
  lista-invia ID [--max N] [--attendi]
                                 manda la lista approvata da WhatsApp sul Mac (canale C, solo
                                 con GAS_CRM_WHATSAPP_AUTO=1, dopo l'accettazione del rischio);
                                 --attendi: fuori orario o al tetto aspetta e riprende da solo
  invio-stop / invio-riprendi    stop di emergenza dell'invio (e come toglierlo)
  invio-prova --telefono +39…    prova del canale sul numero dell'operatore
  testi-resa                     come rispondono i clienti a ciascun testo (solo conteggi;
                                 i testi vanno a gruppi diversi: non dice quale è migliore)

Il DB vero è `.gas_memory_crm.db` nella cartella di Gas: un file SOLO del CRM, separato
dalla memoria (decisione dell'operatore 2026-11-17), col prefisso che il cancello rende
illeggibile agli strumenti di Gas; `GAS_CRM_DB` lo cambia. `--demo` usa
`.gas_memory_crm_demo.db`. Il server fa una copia di sicurezza all'avvio e una al giorno
(cifrata anche fuori dal Mac, `modules/crm/copia_cifrata.py`).
"""
from __future__ import annotations

import argparse
import csv
import json
import logging
import os
import re
import secrets
import sys
from pathlib import Path
from typing import List, Optional, Tuple

from modules.crm import analisi, motore
from modules.crm.store import (CRMStore, ErroreCRM, formatta_euro, formatta_importo_valuta,
                               normalizza_telefono, parse_importo, parse_lotti_x100,
                               parse_percentuale_bp, percorso_db)

ROOT = Path(__file__).resolve().parents[2]
# giro automatico del motore: 2 al giorno (operatore 2026-11-19: «anche 1-2 al giorno va bene»);
# a ogni cambio dei dati e col pulsante «Scansiona» il giro parte comunque subito
SCAN_MINUTI_DEFAULT = 720


def _env_int(nome: str, default: int, minimo: int, massimo: int) -> int:
    """Intero da variabile d'ambiente; vuoto, non numerico o fuori limiti → default con un
    avviso nel log, mai un crash (§9, R-803-8)."""
    grezzo = os.environ.get(nome, "").strip()
    if not grezzo:
        return default
    try:
        v = int(grezzo)
    except ValueError:
        logging.warning("CRM: %s=%r non è un intero: uso %d", nome, grezzo[:20], default)
        return default
    if not minimo <= v <= massimo:
        logging.warning("CRM: %s=%d fuori dai limiti: uso %d", nome, v, default)
        return default
    return v


def _db(demo: bool) -> Path:
    if demo:
        from modules.crm.demo import percorso_demo
        return percorso_demo(ROOT)
    percorso = percorso_db(ROOT)
    if not percorso.name.startswith(".gas_memory"):
        # R-803-10: i file .gas_memory* sono illeggibili dagli strumenti di Gas (cancello);
        # un nome diverso perde quella protezione e i dati dei clienti diventano leggibili
        print(f"ATTENZIONE: GAS_CRM_DB={percorso} non si chiama .gas_memory*: gli strumenti "
              "di Gas potrebbero leggerlo. Usa un nome che inizia con .gas_memory.", file=sys.stderr)
    return percorso


def _store(demo: bool) -> CRMStore:
    st = CRMStore(_db(demo))
    if not st.available:
        print(f"ERRORE: database non apribile: {st.db_path}")
        sys.exit(1)
    return st


def _servizio_da_codice(st: CRMStore, codice: str) -> int:
    for s in st.servizi():
        if s["codice"] == codice.strip().lower():
            return int(s["id"])
    raise ErroreCRM(f"servizio sconosciuto: {codice}")


def _posizione(st: CRMStore, cliente_id: int, codice: str) -> int:
    sid = _servizio_da_codice(st, codice)
    for p in st.posizioni(cliente_id):
        if int(p["servizio_id"]) == sid:
            return int(p["id"])
    raise ErroreCRM("il cliente non è in quel servizio: aprilo prima con `posizione`")


def cmd_serve(a: argparse.Namespace) -> int:
    from modules.crm import server
    st = _store(a.demo)
    token = server.token_da_env()
    nuovo = False
    if token is None:
        if not a.demo:
            print(f"STOP: manca GAS_CRM_TOKEN (almeno {server.TOKEN_MIN} caratteri) nel file delle chiavi. "
                  "Il CRM con dati veri non parte senza token.")
            return 1
        token, nuovo = secrets.token_urlsafe(24), True
    if a.demo and not st.clienti():
        from modules.crm.demo import popola
        popola(st)
    host = os.environ.get("GAS_CRM_BIND", "127.0.0.1").strip() or "127.0.0.1"
    avvisa = None
    if os.environ.get("GAS_CRM_AVVISI_TELEGRAM", "").strip().lower() in ("1", "true", "on", "si", "sì"):
        from modules.telegram.bot import invia_notifica
        avvisa = invia_notifica
    stato = server.Stato(st, token, demo=a.demo,
                         scan_minuti=_env_int("GAS_CRM_SCAN_MINUTI", SCAN_MINUTI_DEFAULT, 1, 1440),
                         avvisa=avvisa, memoria_db=None if a.demo else ROOT / ".gas_memory.db",
                         nome_tailscale=server.nome_tailscale_da_env())

    def pronto(url: str) -> None:
        print(f"CRM Gas {'(DEMO) ' if a.demo else ''}in ascolto su {url}")
        if stato.nome_tailscale:
            # decisione 21: dal telefono, solo nella rete privata Tailscale
            print(f"Dal telefono (rete privata Tailscale): https://{stato.nome_tailscale}/")
        if nuovo:
            # solo in demo (dati inventati): link di accesso con il token nel frammento,
            # che il browser non manda al server
            print(f"Accesso demo: {url}#t={token}")
        if not a.demo:
            from modules.crm import copia_cifrata
            # V-1 bot #386: prova VERA di scrittura; R-820-1: con un tempo massimo
            print("Copia cifrata giornaliera fuori dal Mac: " + copia_cifrata.esito_all_avvio())
            from modules.crm import scheda
            spenta = scheda.motivo_spenta()  # decisione 22
            print("Scheda clienti da leggere offline (nella cartella delle copie cifrate): "
                  + (f"SPENTA ({spenta})" if spenta else
                     "accesa, si rifà quando cambiano i dati (se non riesce, avviso in gas_debug.log)"))
        print("Ctrl+C per fermare.")
    try:
        server.avvia(stato, host=host, porta=a.porta, pronto=pronto)
    except ValueError as e:
        print(f"STOP: {e}")
        return 1
    except OSError as e:
        print(f"STOP: porta {a.porta} non disponibile ({e})")
        return 1
    return 0


def cmd_scan(a: argparse.Namespace) -> int:
    esito = motore.scansiona(_store(a.demo))
    if esito.errore:
        print(f"ERRORE: {esito.errore}")
        return 1
    print(f"Nuove proposte: {len(esito.create)} (valore stimato "
          f"{formatta_euro(esito.valore_nuovo_cents)}/mese) · senza risposta: "
          f"{len(esito.senza_risposta)} · superate: {len(esito.superate)}")
    return 0


def cmd_riepilogo(a: argparse.Namespace) -> int:
    st = _store(a.demo)
    foto = st.fotografia()
    if foto is None:
        print("ERRORE: database non disponibile")
        return 1
    p = analisi.panoramica(analisi.costruisci(foto))
    k = p["kpi"]
    print(f"CRM — {p['mese_label']}")
    print(f"  clienti attivi {k['clienti_attivi']} (paganti {k['clienti_paganti']}, "
          f"con 2+ servizi {k['clienti_multi_servizio']})")
    print(f"  capitale gestito {formatta_euro(k['capitale_totale_cents'])}")
    print(f"  profitto clienti nel mese {formatta_euro(k['profitto_clienti_mese_cents'], segno=True)}")
    print(f"  commissioni nel mese {formatta_euro(k['commissioni_mese_cents'])} "
          f"(mese prima {formatta_euro(k['commissioni_mese_prec_cents'])})")
    print(f"  opportunità aperte {k['opportunita_aperte']} "
          f"(~{formatta_euro(k['valore_opportunita_cents'])}/mese)")
    for s in p["servizi"]:
        print(f"  · {s['nome']}: {s['clienti_attivi']} clienti, capitale "
              f"{formatta_euro(s['capitale_cents'])}, commissioni del mese "
              f"{formatta_euro(s['commissioni_mese_cents'])}")
    return 0


def cmd_spiega(a: argparse.Namespace) -> int:
    print(motore.spiega(_store(a.demo), a.id))
    return 0


def cmd_backup(a: argparse.Namespace) -> int:
    from modules.crm import copia_cifrata
    dest = _store(a.demo).backup()
    if dest is None:
        print("ERRORE: backup non riuscito (vedi gas_debug.log)")
        return 1
    print(f"Backup fatto: {dest}")
    if a.demo:
        return 0
    fuori, motivo = copia_cifrata.copia_fuori(dest)
    if fuori is not None:
        print(f"Copia cifrata fuori dal Mac: {fuori}")
    else:
        print(f"Copia cifrata fuori dal Mac NON fatta: {motivo}")
    return 0


def cmd_scheda(a: argparse.Namespace) -> int:
    """Decisione 22: riscrive la scheda clienti offline (PDF con password su iCloud Drive)."""
    from modules.crm import scheda
    esito, dest = scheda.aggiorna(_store(False), forza=a.forza)
    print(f"Scheda clienti: {esito}" + (f" ({dest})" if dest else ""))
    return 1 if esito.startswith("non riuscita") else 0


def cmd_ripristina(a: argparse.Namespace) -> int:
    """Rimette il database del CRM da una copia cifrata (.gascrm), senza sovrascrivere."""
    import getpass
    from modules.crm import copia_cifrata
    pw = copia_cifrata.password() or getpass.getpass("Password delle copie cifrate: ").strip()
    dest = Path(a.dest).expanduser() if a.dest else percorso_db(ROOT)
    try:
        try:
            fatto = copia_cifrata.ripristina(Path(a.file).expanduser(), dest, pw)
        except ErroreCRM as e:
            # V-2 bot #386: copia fatta con una password di prima → si può scrivere l'altra
            if "password sbagliata" not in str(e) or not sys.stdin.isatty():
                raise
            altra = getpass.getpass("Password sbagliata. Se la copia è di prima di un cambio "
                                    "di password, scrivi quella vecchia: ").strip()
            fatto = copia_cifrata.ripristina(Path(a.file).expanduser(), dest, altra)
    except (ErroreCRM, OSError) as e:
        print(f"STOP: {e}")
        return 1
    except ImportError:
        print("STOP: manca la libreria «cryptography»: pip install -r requirements.txt")
        return 1
    print(f"Database ripristinato in {fatto}")
    return 0


def cmd_demo(_a: argparse.Namespace) -> int:
    from modules.crm.demo import popola
    st = _store(True)
    try:
        n = popola(st)
    except RuntimeError as e:
        print(f"STOP: {e} ({st.db_path})")
        return 1
    esito = motore.scansiona(st)
    print(f"Demo pronta in {st.db_path}: {n['servizi']} servizi, {n['clienti']} clienti, "
          f"{len(esito.create)} opportunità trovate dal motore.")
    return 0


def cmd_servizio(a: argparse.Namespace) -> int:
    st = _store(a.demo)
    sid = st.aggiungi_servizio(
        a.codice, a.nome, a.modello,
        commissione_bp=parse_percentuale_bp(a.commissione or "0"),
        commissione_fissa_cents=parse_importo(a.fissa) if a.fissa else 0,
        capitale_minimo_cents=parse_importo(a.minimo) if a.minimo else 0,
        rendimento_stimato_bp=parse_percentuale_bp(a.rendimento or "0"),
        priorita=a.priorita, descrizione=a.descrizione)
    print(f"Servizio #{sid} creato.")
    return 0


def cmd_cliente(a: argparse.Namespace) -> int:
    cid = _store(a.demo).aggiungi_cliente(a.nome, telefono=a.telefono, email=a.email,
                                          consenso_marketing=a.consenso)
    print(f"Cliente #{cid} creato.")
    return 0


def cmd_posizione(a: argparse.Namespace) -> int:
    st = _store(a.demo)
    # analisi del 19-12: importo letto PRIMA e deposito nella stessa transazione dell'apertura
    # (come la dashboard, V-3 bot #381): un capitale scritto male non lascia più la posizione
    # aperta senza soldi
    cents = parse_importo(a.capitale) if a.capitale else None
    pid = st.apri_posizione(a.cliente, _servizio_da_codice(st, a.servizio), data=a.data,
                            capitale_iniziale_cents=cents)
    print(f"Posizione #{pid} aperta.")
    return 0


def cmd_apertura(a: argparse.Namespace) -> int:
    st = _store(a.demo)
    st.anticipa_apertura(_posizione(st, a.cliente, a.servizio), a.data)
    print("Data di apertura aggiornata.")
    return 0


def cmd_movimento(a: argparse.Namespace) -> int:
    st = _store(a.demo)
    mid = st.registra_movimento(_posizione(st, a.cliente, a.servizio), a.tipo,
                                parse_importo(a.importo), data=a.data, nota=a.nota)
    print(f"Movimento #{mid} registrato.")
    return 0


def cmd_import(a: argparse.Namespace) -> int:
    """CSV con intestazione: telefono;servizio;tipo;importo;data;nota (separatore ; o ,).
    TUTTO O NIENTE (R-803-3): ogni riga si controlla con gli stessi controlli dello store
    (tipo, importo, data non futura, nota); se anche una sola è sbagliata non si scrive
    nulla, altrimenti si scrive tutto in una sola transazione."""
    st = _store(a.demo)
    try:
        testo = Path(a.file).read_text(encoding="utf-8-sig")
        righe_testo = testo.splitlines()
        if not righe_testo:
            print("Import FERMATO: file vuoto.")
            return 1
        dialetto = csv.Sniffer().sniff(righe_testo[0], delimiters=";,")
        righe = list(csv.DictReader(righe_testo, dialect=dialetto))
    except (OSError, UnicodeDecodeError, csv.Error) as e:
        print(f"Import FERMATO: file non leggibile ({type(e).__name__}).")
        return 1
    clienti_tel = {c["telefono"]: int(c["id"]) for c in st.clienti() if c["telefono"]}
    # R-804-3: un estratto caricato due volte raddoppierebbe i movimenti in un registro che
    # non si corregge. Righe IDENTICHE a movimenti già registrati (e non stornati) fermano
    # l'import, salvo --forza.
    gia = {(int(m["posizione_id"]), m["tipo"], int(m["importo_cents"]), m["data"])
           for m in st.movimenti() if not m["stornato"] and m["storno_di"] is None}
    pronti: List[Tuple[int, str, int, Optional[str], Optional[str]]] = []
    errori: List[str] = []
    for n, r in enumerate(righe, start=2):
        try:
            tel = normalizza_telefono(r.get("telefono"))
            if tel not in clienti_tel:
                raise ErroreCRM(f"nessun cliente col telefono {tel}")
            pid = _posizione(st, clienti_tel[tel], str(r.get("servizio") or ""))
            riga = (pid, str(r.get("tipo") or "").strip(), parse_importo(r.get("importo")),
                    (r.get("data") or "").strip() or None, (r.get("nota") or "").strip() or None)
            valori = st.valida_movimento(*riga[:4], fonte="import", nota=riga[4])
            chiave = (valori[0], valori[1], valori[2], valori[3])
            if not a.forza and chiave in gia:
                raise ErroreCRM("movimento identico già registrato (stesso servizio, tipo, importo "
                                "e data): file già importato? Usa --forza se è voluto")
            if not a.forza and chiave in {(p[0], p[1], p[2], p[3] or st.oggi().isoformat())
                                          for p in pronti}:
                raise ErroreCRM("riga ripetuta nel file (usa --forza se è voluto)")
            pronti.append(riga)
        except ErroreCRM as e:
            errori.append(f"riga {n}: {e}")
    if errori:
        print("Import FERMATO, nessuna riga scritta:")
        for riga_errore in errori[:50]:
            print("  " + riga_errore)
        return 1
    st.registra_movimenti(pronti, fonte="import")
    print(f"Importati {len(pronti)} movimenti.")
    return 0


_CAMPI_DEAL_JSON = ("codice", "tipo", "nome", "valuta", "importo", "percentuale",
                    "deposito_minimo", "lotti_minimi", "solo_clienti_nuovi", "note", "attivo")
_VALUTE_JSON = {"EUR": "EUR", "€": "EUR", "EURO": "EUR", "USD": "USD", "$": "USD", "DOLLARI": "USD"}


_RE_ZERO = re.compile(r"\s*(?:€\s*)?0+(?:[.,]0{1,2})?\s*")


def _importo_o_zero(v: object) -> int:
    """Importo facoltativo: vuoto o zero («0», «0,00», «0.00») → 0 (bot #466 V-3)."""
    if v is None or v == 0 or (isinstance(v, str) and (v.strip() == "" or _RE_ZERO.fullmatch(v))):
        return 0
    return parse_importo(v)


def voci_da_json(testo: str) -> List[dict]:
    """JSON scritto per `deal-importa` → voci di `CRMStore.importa_broker_deal`.

    Forma: {"broker": [{"nome": "…", "note": "…", "deal": [{"codice": "cpa-base",
    "tipo": "cpa", "nome": "CPA base", "valuta": "USD", "importo": "300",
    "deposito_minimo": "500", "lotti_minimi": "1", "solo_clienti_nuovi": true}]}]}.
    Importi e lotti come TESTO in stile italiano («1.500,50», «0,5»): niente numeri con la
    virgola mobile. Un campo sconosciuto ferma tutto (meglio di un refuso ignorato).
    Solleva ErroreCRM."""
    try:
        dati = json.loads(testo)
    except ValueError as e:
        raise ErroreCRM(f"JSON non valido (riga {getattr(e, 'lineno', '?')})") from None
    if not isinstance(dati, dict) or set(dati) != {"broker"} or not isinstance(dati["broker"], list):
        raise ErroreCRM('serve un oggetto {"broker": [ … ]}')
    voci: List[dict] = []
    for b in dati["broker"]:
        if not isinstance(b, dict):
            raise ErroreCRM("ogni broker è un oggetto con nome e deal")
        extra = set(b) - {"nome", "note", "attivo", "deal"}
        if extra:
            raise ErroreCRM(f"broker {b.get('nome')!r}: campi sconosciuti: {', '.join(sorted(extra))}")
        voce = {k: b[k] for k in ("nome", "note", "attivo") if k in b}
        deal = b.get("deal", [])
        if not isinstance(deal, list):
            raise ErroreCRM(f"broker {b.get('nome')!r}: «deal» deve essere un elenco")
        voce["deal"] = []
        for x in deal:
            if not isinstance(x, dict):
                raise ErroreCRM(f"broker {b.get('nome')!r}: ogni deal è un oggetto")
            try:
                extra = set(x) - set(_CAMPI_DEAL_JSON)
                if extra:
                    raise ErroreCRM(f"campi sconosciuti: {', '.join(sorted(extra))}")
                out = {k: x[k] for k in ("codice", "tipo", "nome", "note", "solo_clienti_nuovi", "attivo")
                       if k in x}
                if "valuta" in x:
                    val = _VALUTE_JSON.get(str(x["valuta"]).strip().upper())
                    if val is None:
                        raise ErroreCRM("valuta: EUR o USD")
                    out["valuta"] = val
                if "importo" in x:
                    out["importo_cents"] = _importo_o_zero(x["importo"])
                if "percentuale" in x:
                    out["percentuale_bp"] = parse_percentuale_bp(x["percentuale"])
                if "deposito_minimo" in x:
                    out["deposito_minimo_cents"] = _importo_o_zero(x["deposito_minimo"])
                if "lotti_minimi" in x:
                    out["lotti_minimi_x100"] = parse_lotti_x100(x["lotti_minimi"])
            except ErroreCRM as e:
                raise ErroreCRM(f"broker {b.get('nome')!r}, deal {x.get('codice')!r}: {e}") from None
            voce["deal"].append(out)
        voci.append(voce)
    return voci


def cmd_deal_importa(a: argparse.Namespace) -> int:
    """Broker e deal da JSON (decisione 27: l'operatore dà le cifre all'agente, l'agente
    prepara questo comando e l'operatore lo incolla nel Terminale del Mac). Tutto o niente.
    R-961CRM-2: un file con le cifre dentro la cartella di Gas finirebbe nel repo pubblico al
    primo `git add -A`: si rifiuta, meglio lo standard input (il comando con «<<'FINE'»)."""
    if a.file not in (None, "-"):
        try:
            # bot #466 V-2: confronto senza maiuscole, perché il disco del Mac di solito non
            # le distingue (~/gas/deal.json è dentro ~/Gas); RuntimeError: loop di symlink (3.11)
            pezzi = [x.casefold() for x in Path(a.file).resolve().parts]
            radice = [x.casefold() for x in ROOT.resolve().parts]
            dentro = pezzi[:len(radice)] == radice
        except (OSError, RuntimeError):
            dentro = False
        if dentro:
            print("Import FERMATO: il file con le cifre sta nella cartella di Gas (finirebbe nel "
                  "repo pubblico). Usa lo standard input o un file fuori da questa cartella.")
            return 1
    try:
        testo = sys.stdin.read() if a.file in (None, "-") else Path(a.file).read_text(encoding="utf-8-sig")
    except (OSError, UnicodeDecodeError) as e:
        print(f"Import FERMATO: file non leggibile ({type(e).__name__}).")
        return 1
    try:
        conti = _store(a.demo).importa_broker_deal(voci_da_json(testo))
    except ErroreCRM as e:
        print(f"Import FERMATO, nessun dato scritto: {e}")
        return 1
    print(f"Fatto. Broker: {conti['broker_nuovi']} nuovi, {conti['broker_aggiornati']} aggiornati. "
          f"Deal: {conti['deal_nuovi']} nuovi, {conti['deal_aggiornati']} aggiornati, "
          f"{conti['deal_invariati']} già uguali.")
    return 0


def descrivi_deal(x: dict) -> str:
    """Una riga leggibile per un deal (stessa forma in Terminale e dashboard)."""
    valuta = str(x["valuta"])
    if x["tipo"] == "cpa":
        testo = f"CPA {formatta_importo_valuta(int(x['importo_cents']), valuta)} per cliente"
    elif x["tipo"] == "performance_fee":
        testo = f"performance fee {analisi.formatta_bp(int(x['percentuale_bp']))} sul profitto"
    else:
        parti = []
        if int(x["importo_cents"]):
            parti.append(f"{formatta_importo_valuta(int(x['importo_cents']), valuta)} per lotto")
        if int(x["percentuale_bp"]):
            parti.append(analisi.formatta_bp(int(x["percentuale_bp"])))
        testo = "rebate " + " + ".join(parti)
    cond = []
    if int(x["deposito_minimo_cents"]):
        cond.append(f"deposito minimo {formatta_importo_valuta(int(x['deposito_minimo_cents']), valuta)}")
    if int(x["lotti_minimi_x100"]):
        cond.append(f"almeno {analisi.formatta_lotti(int(x['lotti_minimi_x100']))} lotti")
    if x["solo_clienti_nuovi"]:
        cond.append("solo clienti nuovi sul broker")
    return testo + (f" ({'; '.join(cond)})" if cond else "")


def cmd_deal_elenco(a: argparse.Namespace) -> int:
    st = _store(a.demo)
    foto = st.fotografia()
    if foto is None:
        print("Database non disponibile.")
        return 1
    vista = analisi.vista_broker(analisi.costruisci(foto, st.oggi()))
    if not vista["broker"]:
        print("Nessun broker. Si aggiungono con deal-importa o dalla scheda Broker della dashboard.")
    for b in vista["broker"]:
        print(f"{b['nome']}{'' if b['attivo'] else ' (spento)'} — clienti adesso: {len(b['clienti'])}")
        for x in b["deal"]:
            print(f"  [{x['codice']}] {x['nome']}: {descrivi_deal(x)}"
                  + ("" if x["attivo"] else " — SPENTO"))
        if not b["deal"]:
            print("  nessun deal")
    if vista["senza_broker"]:
        print(f"Clienti senza broker attuale: {len(vista['senza_broker'])}")
    return 0


def _intero_almeno_uno(testo: str) -> int:
    """Tipo di argparse per --max: un intero ≥ 1 (V-2 del bot su fbb1a862)."""
    try:
        n = int(testo)
    except ValueError:
        raise argparse.ArgumentTypeError("serve un numero intero") from None
    if n < 1:
        raise argparse.ArgumentTypeError("serve un numero da 1 in su")
    return n


def cmd_lista_prepara(a: argparse.Namespace) -> int:
    from modules.crm import invio
    st = _store(a.demo)
    esito = invio.prepara_lista(st)
    for lid in esito.get("annullate") or []:
        print(f"Lista #{lid} annullata: il suo ok era di più di {invio.LISTA_VALIDITA_ORE} ore fa.")
    print(invio.testo_lista(st, esito["id"]))
    if esito.get("rimaste"):
        print(f"Restano fuori {esito['rimaste']} proposte pronte (al più {invio.LISTA_MAX} per "
              "lista): finita questa, rifai lista-prepara.")
    if esito["escluse"]:
        print(f"Escluse: {len(esito['escluse'])} proposte (motivo nella scheda del CRM).")
    print(f"Per approvarla: lista-approva {esito['id']}. Per togliere qualcuno: "
          f"lista-togli {esito['id']} NUMERO_PROPOSTA.")
    return 0


def cmd_lista_mostra(a: argparse.Namespace) -> int:
    from modules.crm import invio
    st = _store(a.demo)
    lid = a.id
    if lid is None:
        ultima = st.ultima_lista()
        if ultima is None:
            print("Nessuna lista aperta.")
            return 0
        lid = int(ultima["id"])
    print(invio.testo_lista(st, lid))
    return 0


def cmd_lista_togli(a: argparse.Namespace) -> int:
    from modules.crm import invio
    st = _store(a.demo)
    st.togli_da_lista(a.id, a.proposta)
    print(invio.testo_lista(st, a.id))
    return 0


def cmd_lista_approva(a: argparse.Namespace) -> int:
    st = _store(a.demo)
    st.approva_lista(a.id)
    print(f"Lista #{a.id} approvata. Si manda con: lista-invia {a.id}")
    return 0


def cmd_lista_annulla(a: argparse.Namespace) -> int:
    st = _store(a.demo)
    st.annulla_lista(a.id)
    print(f"Lista #{a.id} annullata: non parte nessun altro messaggio (un invio in corso si "
          "ferma prima del prossimo).")
    return 0


def cmd_lista_invia(a: argparse.Namespace) -> int:
    from modules.crm import invio
    st = _store(a.demo)
    canale = invio.CanaleWhatsAppMac()
    invio.tieni_sveglio()   # schermo acceso finché l'invio gira (R-1091CRM-2)
    if a.attendi:
        esito = invio.invia_lista_fino_in_fondo(st, a.id, canale, max_messaggi=a.max)
    else:
        esito = invio.invia_lista(st, a.id, canale, max_messaggi=a.max)
    print(esito.riassunto())
    print(invio.testo_lista(st, a.id))
    return 1 if esito.errore else 0


def cmd_invio_stop(a: argparse.Namespace) -> int:
    from modules.crm import invio
    invio.accendi_stop(_store(a.demo))
    print("Stop di emergenza ACCESO: l'invio si ferma prima del prossimo messaggio. "
          "Per toglierlo: invio-riprendi")
    return 0


def cmd_invio_riprendi(a: argparse.Namespace) -> int:
    from modules.crm import invio
    tolto = invio.spegni_stop(_store(a.demo))
    print("Stop di emergenza tolto." if tolto else "Lo stop di emergenza non era acceso.")
    return 0


def cmd_testi_resa(a: argparse.Namespace) -> int:
    from modules.crm import resa
    print(resa.testo_resa(_store(a.demo)))
    return 0


def cmd_invio_prova(a: argparse.Namespace) -> int:
    from modules.crm import invio
    tel = normalizza_telefono(a.telefono)
    if not tel:
        raise ErroreCRM("numero non valido")
    st = _store(a.demo)
    with invio.lucchetto_invio(st):   # mai insieme a un lista-invia (verifica del bot, #554)
        print(invio.prova(invio.CanaleWhatsAppMac(), tel, stop=invio.stop_acceso(st)))
    return 0


def parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(prog="python -m modules.crm", description="CRM clienti di Gas")
    sub = p.add_subparsers(dest="comando", required=True)

    def nuovo(nome: str, fn, aiuto: str) -> argparse.ArgumentParser:
        sp = sub.add_parser(nome, help=aiuto)
        sp.add_argument("--demo", action="store_true", help="usa il DB dimostrativo")
        sp.set_defaults(fn=fn)
        return sp

    sp = nuovo("serve", cmd_serve, "dashboard in tempo reale")
    sp.add_argument("--porta", type=int, default=_env_int("GAS_CRM_PORT", 8770, 1024, 65535))
    nuovo("scan", cmd_scan, "una scansione del motore")
    nuovo("riepilogo", cmd_riepilogo, "numeri principali")
    sp = nuovo("spiega", cmd_spiega, "spiega le scelte del motore su un cliente")
    sp.add_argument("id", type=int)
    sub.add_parser("demo", help="crea il DB dimostrativo").set_defaults(fn=cmd_demo)
    nuovo("backup", cmd_backup, "copia di sicurezza del DB (e copia cifrata fuori dal Mac)")
    sp = sub.add_parser("scheda", help="scheda clienti offline (PDF con password su iCloud Drive)")
    sp.add_argument("--forza", action="store_true", help="riscrivila anche se i dati non sono cambiati")
    sp.set_defaults(fn=cmd_scheda)
    sp = nuovo("ripristina", cmd_ripristina, "rimette il DB da una copia cifrata .gascrm")
    sp.add_argument("file", help="la copia cifrata (.gascrm), per esempio da iCloud Drive")
    sp.add_argument("--dest", help="dove scrivere il DB (default: il DB del CRM, se non esiste)")
    sp = nuovo("servizio", cmd_servizio, "aggiungi un servizio")
    sp.add_argument("--codice", required=True)
    sp.add_argument("--nome", required=True)
    sp.add_argument("--modello", required=True,
                    choices=("percentuale_profitto", "percentuale_capitale_annua", "fisso_mensile"))
    sp.add_argument("--commissione", help="percentuale, es. 25 o 2,5")
    sp.add_argument("--fissa", help="euro al mese, es. 99")
    sp.add_argument("--minimo", help="capitale minimo in euro")
    sp.add_argument("--rendimento", help="stima INTERNA del rendimento mensile in %%")
    sp.add_argument("--priorita", type=int, default=100)
    sp.add_argument("--descrizione")
    sp = nuovo("cliente", cmd_cliente, "aggiungi un cliente")
    sp.add_argument("--nome", required=True)
    sp.add_argument("--telefono")
    sp.add_argument("--email")
    sp.add_argument("--consenso", action="store_true", help="ha dato il consenso ai messaggi")
    sp = nuovo("posizione", cmd_posizione, "metti un cliente in un servizio")
    sp.add_argument("--cliente", type=int, required=True)
    sp.add_argument("--servizio", required=True, help="codice del servizio")
    sp.add_argument("--capitale")
    sp.add_argument("--data")
    sp = nuovo("movimento", cmd_movimento, "registra un movimento")
    sp.add_argument("--cliente", type=int, required=True)
    sp.add_argument("--servizio", required=True)
    sp.add_argument("--tipo", required=True,
                    choices=("deposito", "prelievo", "profitto", "perdita", "commissione"))
    sp.add_argument("--importo", required=True)
    sp.add_argument("--data")
    sp.add_argument("--nota")
    sp = nuovo("apertura", cmd_apertura, "anticipa la data di apertura di un servizio (per lo storico)")
    sp.add_argument("--cliente", type=int, required=True)
    sp.add_argument("--servizio", required=True)
    sp.add_argument("--data", required=True)
    sp = nuovo("deal-importa", cmd_deal_importa, "broker e deal in blocco da JSON (tutto o niente)")
    sp.add_argument("file", nargs="?", help="file JSON; senza, o con -, legge lo standard input")
    nuovo("deal-elenco", cmd_deal_elenco, "broker, deal e clienti sopra")
    nuovo("lista-prepara", cmd_lista_prepara, "lista dei messaggi da approvare")
    sp = nuovo("lista-mostra", cmd_lista_mostra, "mostra una lista e i suoi esiti")
    sp.add_argument("id", type=int, nargs="?")
    sp = nuovo("lista-togli", cmd_lista_togli, "toglie una persona dalla lista da approvare")
    sp.add_argument("id", type=int)
    sp.add_argument("proposta", type=int)
    sp = nuovo("lista-approva", cmd_lista_approva, "approva la lista («Va bene»)")
    sp.add_argument("id", type=int)
    sp = nuovo("lista-annulla", cmd_lista_annulla, "annulla la lista («Non va bene»)")
    sp.add_argument("id", type=int)
    sp = nuovo("lista-invia", cmd_lista_invia, "manda la lista approvata (canale C)")
    sp.add_argument("id", type=int)
    sp.add_argument("--max", type=_intero_almeno_uno, default=None,
                    help="al massimo N messaggi in questo giro (N ≥ 1)")
    sp.add_argument("--attendi", action="store_true",
                    help="fuori orario o al tetto anti-blocco aspetta e riprende da solo")
    nuovo("invio-stop", cmd_invio_stop, "stop di emergenza dell'invio")
    nuovo("invio-riprendi", cmd_invio_riprendi, "toglie lo stop di emergenza")
    sp = nuovo("invio-prova", cmd_invio_prova, "prova del canale sul numero dell'operatore")
    sp.add_argument("--telefono", required=True)
    nuovo("testi-resa", cmd_testi_resa, "come rispondono i clienti a ciascun testo (solo conteggi)")
    sp = nuovo("import", cmd_import, "importa movimenti da CSV")
    sp.add_argument("file")
    sp.add_argument("--forza", action="store_true",
                    help="importa anche le righe identiche a movimenti già registrati")
    return p


def _carica_chiavi() -> None:
    """Legge il `.env` di Gas con le STESSE regole del kernel (`gas._carica_dotenv`: non
    sovrascrive l'ambiente, mai valori nel log, `GAS_NO_DOTENV=1` lo spegne). Se il kernel
    non si importa (dipendenze mancanti) si prosegue con l'ambiente così com'è."""
    try:
        from gas import _carica_dotenv
        _carica_dotenv(ROOT / ".env")
    except Exception as e:  # §9: il CRM parte comunque, con le variabili già esportate
        logging.warning("CRM: .env non letto (%s): uso solo le variabili esportate", type(e).__name__)


def main(argv: Optional[List[str]] = None) -> int:
    logging.basicConfig(filename=str(ROOT / "gas_debug.log"), level=logging.WARNING,
                        format="%(asctime)s %(levelname)s %(name)s: %(message)s")
    _carica_chiavi()  # R-804-1: PRIMA del parser, che legge GAS_CRM_PORT per il default
    a = parser().parse_args(argv)
    if a.comando == "demo":
        a.demo = True
    try:
        return int(a.fn(a))
    except ErroreCRM as e:
        print(f"ERRORE: {e}")
        return 1


if __name__ == "__main__":
    sys.exit(main())

"""Test del CRM clienti (modules/crm): soldi esatti, registro immutabile, motore delle
opportunità, testi WhatsApp, server della dashboard. Zero rete esterna, zero token:
il server gira su 127.0.0.1 con porta scelta dal sistema, l'orologio è finto."""
from __future__ import annotations

import http.client
import json
import os
import plistlib
import shutil
import signal
import subprocess
import sys
import sqlite3
import threading
import time
from datetime import date, datetime, timedelta, timezone
from pathlib import Path
from typing import Any, Dict, List, Optional, Tuple

import pytest

from modules.crm import analisi, messaggi, motore, server
from modules.crm.store import (CRMStore, ErroreCRM, formatta_euro, formatta_euro_tondo,
                               normalizza_telefono, parse_importo, parse_percentuale_bp)

# ---------------------------------------------------------------------- appoggi


class Orologio:
    """Orologio finto che si può spostare in avanti."""

    def __init__(self, inizio: datetime) -> None:
        self.ora = inizio

    def __call__(self) -> datetime:
        return self.ora

    def avanti(self, giorni: int) -> None:
        self.ora = self.ora + timedelta(days=giorni)


INIZIO = datetime(2026, 6, 20, 10, 0, tzinfo=timezone.utc)
# Ritmo SETTIMANALE esplicito per i test di insistenza e di pausa (scritti col ritmo della
# prima bozza); i default MENSILI decisi dall'operatore il 17-11 hanno i loro test sotto.
REGOLE = motore.Regole(pausa_giorni=7, max_messaggi_30g=4)


@pytest.fixture
def orologio() -> Orologio:
    return Orologio(INIZIO)


@pytest.fixture
def st(tmp_path: Path, orologio: Orologio) -> CRMStore:
    s = CRMStore(tmp_path / "crm.db", orologio=orologio)
    assert s.available
    return s


def servizi_base(st: CRMStore) -> Dict[str, int]:
    return {
        "oro": st.aggiungi_servizio("oro", "Copy Oro", "percentuale_profitto", commissione_bp=2500,
                                    capitale_minimo_cents=100_000, rendimento_stimato_bp=300, priorita=10),
        "gestito": st.aggiungi_servizio("gestito", "Conto Gestito", "percentuale_profitto",
                                        commissione_bp=3000, capitale_minimo_cents=500_000,
                                        rendimento_stimato_bp=250, priorita=20),
        "segnali": st.aggiungi_servizio("segnali", "Segnali VIP", "fisso_mensile",
                                        commissione_fissa_cents=9_900, priorita=30),
    }


def cliente_contento(st: CRMStore, srv: Dict[str, int], nome: str = "Mario Rossi",
                     telefono: str = "+390000000001", profitto_maggio: int = 150_000,
                     consenso: bool = True) -> Tuple[int, int]:
    """Cliente in Copy Oro dal 1° aprile: 20.000 € di capitale, una commissione pagata,
    `profitto_maggio` di profitto nel mese chiuso precedente (maggio 2026)."""
    cid = st.aggiungi_cliente(nome, telefono=telefono, consenso_marketing=consenso)
    pid = st.apri_posizione(cid, srv["oro"], data="2026-04-01")
    st.registra_movimento(pid, "deposito", 2_000_000, data="2026-04-01")
    st.registra_movimento(pid, "profitto", 80_000, data="2026-04-28")
    st.registra_movimento(pid, "commissione", 20_000, data="2026-04-30")
    st.registra_movimento(pid, "profitto", profitto_maggio, data="2026-05-28")
    return cid, pid


def dati(st: CRMStore, giorno: Optional[date] = None) -> analisi.Dati:
    foto = st.fotografia()
    assert foto is not None
    return analisi.costruisci(foto, giorno or st.oggi())


# ---------------------------------------------------------------------- importi e formati


@pytest.mark.parametrize("testo,cents", [
    ("1234", 123_400), ("1234,5", 123_450), ("1.234,56", 123_456), ("1234.56", 123_456),
    ("1,234.56", 123_456), ("€ 1.234", 123_400), ("1.234.567", 123_456_700), ("0,01", 1),
    ("12.5", 1_250), (" 99 ", 9_900), ("1 234,00", 123_400), (1500, 150_000), ("10.000", 1_000_000),
])
def test_parse_importo_valido(testo: Any, cents: int) -> None:
    assert parse_importo(testo) == cents


@pytest.mark.parametrize("testo", ["", "-5", "+5", "1,2,3", "1.2.3", "1,234", "abc", "0", "0,00",
                                   "1,234,567.8.9", "1e5", "1.234,567", True, 1.5, None,
                                   "999999999999"])
def test_parse_importo_rifiuta(testo: Any) -> None:
    # «1,234» è ambiguo (virgola decimale con 3 cifre): rifiutato invece di indovinare
    with pytest.raises(ErroreCRM):
        parse_importo(testo)


def test_parse_percentuale() -> None:
    assert parse_percentuale_bp("25") == 2500
    assert parse_percentuale_bp("2,5%") == 250
    assert parse_percentuale_bp("0.75") == 75
    assert parse_percentuale_bp("") == 0
    for male in ("abc", "1,234", "-3", "100000"):
        with pytest.raises(ErroreCRM):
            parse_percentuale_bp(male)


def test_formati_euro() -> None:
    assert formatta_euro(123_456) == "1.234,56 €"
    assert formatta_euro(-5) == "−0,05 €"
    assert formatta_euro(100, segno=True) == "+1,00 €"
    assert formatta_euro_tondo(123_450) == "1.235 €"
    assert formatta_euro_tondo(99) == "1 €"
    assert analisi.formatta_bp(235) == "2,35%"
    assert analisi.formatta_bp(-50) == "−0,50%"


@pytest.mark.parametrize("ingresso,uscita", [
    ("333 123 4567", "+393331234567"), ("+39 333-123.4567", "+393331234567"),
    ("0039 3331234567", "+393331234567"), ("+44 20 7946 0000", "+442079460000"), ("", None),
])
def test_normalizza_telefono(ingresso: str, uscita: Optional[str]) -> None:
    assert normalizza_telefono(ingresso) == uscita


@pytest.mark.parametrize("male", ["abc", "+12", "+1234567890123456", "33x", "000 000 0001"])
def test_normalizza_telefono_rifiuta(male: str) -> None:
    with pytest.raises(ErroreCRM):
        normalizza_telefono(male)


def test_div_tonda_mezzo_in_su() -> None:
    assert analisi.div_tonda(5, 10) == 1
    assert analisi.div_tonda(4, 10) == 0
    assert analisi.div_tonda(-5, 10) == -1
    with pytest.raises(ValueError):
        analisi.div_tonda(1, 0)


# ---------------------------------------------------------------------- store


def test_registro_movimenti_immutabile_a_livello_db(st: CRMStore) -> None:
    srv = servizi_base(st)
    _, pid = cliente_contento(st, srv)
    con = sqlite3.connect(st.db_path)
    with pytest.raises(sqlite3.DatabaseError, match="immutabile"):
        con.execute("UPDATE crm_movimenti SET importo_cents = 1")
    with pytest.raises(sqlite3.DatabaseError, match="immutabile"):
        con.execute("DELETE FROM crm_movimenti")
    with pytest.raises(sqlite3.DatabaseError, match="immutabile"):
        con.execute("DELETE FROM crm_eventi")
    with pytest.raises(sqlite3.DatabaseError, match="immutabile"):
        con.execute("UPDATE crm_eventi SET descrizione = 'x'")
    con.close()


def test_storno_annulla_e_non_si_ripete(st: CRMStore) -> None:
    srv = servizi_base(st)
    cid, pid = cliente_contento(st, srv)
    sbagliato = st.registra_movimento(pid, "profitto", 999_999, data="2026-05-29")
    assert analisi.metriche_cliente(dati(st), cid).profitto_totale_cents == 80_000 + 150_000 + 999_999
    storno = st.storna_movimento(sbagliato)
    assert analisi.metriche_cliente(dati(st), cid).profitto_totale_cents == 230_000
    with pytest.raises(ErroreCRM, match="già stato stornato"):
        st.storna_movimento(sbagliato)
    with pytest.raises(ErroreCRM, match="già uno storno"):
        st.storna_movimento(storno)
    righe = {m["id"]: m for m in st.movimenti(cid)}
    assert righe[sbagliato]["stornato"] == 1 and righe[storno]["storno_di"] == sbagliato


def test_movimenti_validati(st: CRMStore) -> None:
    srv = servizi_base(st)
    _, pid = cliente_contento(st, srv)
    with pytest.raises(ErroreCRM, match="futuro"):
        st.registra_movimento(pid, "profitto", 100, data="2026-06-21")
    with pytest.raises(ErroreCRM):
        st.registra_movimento(pid, "regalo", 100)
    with pytest.raises(ErroreCRM):
        st.registra_movimento(pid, "profitto", 0)
    with pytest.raises(ErroreCRM, match="inesistente"):
        st.registra_movimento(9999, "profitto", 100)
    with pytest.raises(ErroreCRM, match="inesistente"):
        st.registra_movimento(pid, "profitto", 100, data="2026-02-30")


def test_clienti_unicita_e_validazioni(st: CRMStore) -> None:
    st.aggiungi_cliente("Anna", telefono="333 000 0001")
    with pytest.raises(ErroreCRM, match="stesso numero|già un cliente"):
        st.aggiungi_cliente("Anna bis", telefono="+393330000001")
    with pytest.raises(ErroreCRM):
        st.aggiungi_cliente("  ")
    with pytest.raises(ErroreCRM, match="email"):
        st.aggiungi_cliente("Bea", email="non-una-mail")
    with pytest.raises(ErroreCRM, match="caratteri non ammessi"):
        st.aggiungi_cliente("Ca\x00rlo")


def test_consenso_e_stop_tracciati(st: CRMStore) -> None:
    cid = st.aggiungi_cliente("Anna", telefono="+390000000002")
    st.aggiorna_cliente(cid, consenso_marketing=True)
    c = st.cliente(cid)
    assert c is not None and c["consenso_marketing"] == 1 and c["consenso_il"]
    st.aggiorna_cliente(cid, opt_out=True)
    c = st.cliente(cid)
    assert c is not None and c["opt_out"] == 1 and c["opt_out_il"]
    testi = [e["descrizione"] for e in st.eventi(cid)]
    assert any("STOP" in t for t in testi) and any("consenso marketing DATO" in t for t in testi)
    with pytest.raises(ErroreCRM, match="non modificabile"):
        st.aggiorna_cliente(cid, contatto_id=5)
    with pytest.raises(ErroreCRM, match="se stesso"):
        st.aggiorna_cliente(cid, presentato_da=cid)


def test_posizione_unica_e_riapribile(st: CRMStore) -> None:
    srv = servizi_base(st)
    cid = st.aggiungi_cliente("Anna")
    pid = st.apri_posizione(cid, srv["oro"], data="2026-01-01")
    with pytest.raises(ErroreCRM, match="già in questo servizio"):
        st.apri_posizione(cid, srv["oro"])
    st.cambia_stato_posizione(pid, "chiusa")
    assert st.apri_posizione(cid, srv["oro"]) == pid
    assert st.posizioni(cid)[0]["stato"] == "attiva"


def test_servizio_validazioni(st: CRMStore) -> None:
    servizi_base(st)
    with pytest.raises(ErroreCRM, match="già un servizio"):
        st.aggiungi_servizio("oro", "Altro", "fisso_mensile")
    with pytest.raises(ErroreCRM, match="codice"):
        st.aggiungi_servizio("Con Spazi", "X", "fisso_mensile")
    with pytest.raises(ErroreCRM, match="modello"):
        st.aggiungi_servizio("x", "X", "a_caso")
    sid = st.servizi()[0]["id"]
    st.aggiorna_servizio(sid, attivo=False, commissione_bp=1000)
    assert [s for s in st.servizi() if s["id"] == sid][0]["commissione_bp"] == 1000
    assert sid not in [s["id"] for s in st.servizi(solo_attivi=True)]
    with pytest.raises(ErroreCRM, match="non modificabile"):
        st.aggiorna_servizio(sid, codice="nuovo")


def test_proposte_transizioni_e_doppioni(st: CRMStore) -> None:
    # col consenso: l'invio lo ricontrolla dentro la transazione (V-2 bot #381)
    cid = st.aggiungi_cliente("Anna", telefono="+390000000003", consenso_marketing=True)
    pid = st.crea_proposta(cid, "referral", "cliente:1", "motivo", "messaggio")
    assert pid is not None
    assert st.crea_proposta(cid, "referral", "cliente:1", "motivo", "altro") is None
    with pytest.raises(ErroreCRM, match="non ammesso"):
        st.transiziona_proposta(pid, "accettata")
    p = st.transiziona_proposta(pid, "inviata", messaggio="testo corretto")
    # anche dallo store (non solo dal server) il testo corretto riceve la riga STOP (V-2 bot #381)
    assert p["messaggio"].startswith("testo corretto") and p["messaggio"].endswith(messaggi.RIGA_STOP)
    assert p["inviata_il"] and p["canale"] == "whatsapp"
    with pytest.raises(ErroreCRM, match="prima dell'invio"):
        st.transiziona_proposta(pid, "rifiutata", messaggio="no")
    st.transiziona_proposta(pid, "rifiutata")
    with pytest.raises(ErroreCRM, match="non ammesso"):
        st.transiziona_proposta(pid, "accettata")
    # chiusa la prima, la stessa chiave si può riaprire
    assert st.crea_proposta(cid, "referral", "cliente:1", "motivo", "messaggio") is not None


def test_letture_non_sollevano_su_db_rotto(tmp_path: Path) -> None:
    cartella = tmp_path / "non_un_file.db"
    cartella.mkdir()
    s = CRMStore(cartella)
    assert not s.available
    assert s.fotografia() is None
    assert s.clienti() == [] and s.servizi() == [] and s.eventi() == []
    esito = motore.scansiona(s, regole=REGOLE)
    assert esito.errore == "database non disponibile"
    with pytest.raises(ErroreCRM, match="database non disponibile"):
        s.aggiungi_cliente("Anna")


# ---------------------------------------------------------------------- analisi


def test_conti_esatti_e_movimenti_esclusi(st: CRMStore, orologio: Orologio) -> None:
    srv = servizi_base(st)
    cid, pid = cliente_contento(st, srv)
    st.registra_movimento(pid, "prelievo", 500_000, data="2026-06-01")
    st.registra_movimento(pid, "perdita", 30_000, data="2026-06-10")
    st.registra_movimento(pid, "commissione", 37_500, data="2026-06-01")
    d = dati(st)
    m = analisi.metriche_cliente(d, cid)
    assert m.capitale_cents == 1_500_000
    assert m.profitto_mese_cents == -30_000
    assert m.profitto_mese_prec_cents == 150_000
    assert m.profitto_totale_cents == 200_000
    assert m.commissioni_totali_cents == 57_500 and m.pagamenti == 2
    # un movimento successivo al giorno di analisi non conta
    vecchio = analisi.costruisci(st.fotografia() or {}, date(2026, 5, 1))
    assert analisi.metriche_cliente(vecchio, cid).profitto_totale_cents == 80_000


def test_roi_e_commissioni_stimate(st: CRMStore) -> None:
    srv = servizi_base(st)
    cid, pid = cliente_contento(st, srv)
    d = dati(st)
    pos = d.posizioni[pid]
    # mesi chiusi: mar (niente), apr 800 €, mag 1500 € → 2300 € / (20.000 € × 3) = 383 bp
    assert analisi.roi_posizione_bp(pos, "2026-06") == 383
    assert analisi.roi_servizio_bp(d, srv["oro"]) == 383
    assert analisi.roi_atteso_bp(d, srv["gestito"]) == (250, "stimato")
    s = d.servizi
    assert analisi.commissione_stimata_cents(s[srv["oro"]], 1_000_000, 300) == 7_500
    assert analisi.commissione_stimata_cents(s[srv["oro"]], 1_000_000, -300) == 0
    assert analisi.commissione_stimata_cents(s[srv["segnali"]], 0, 0) == 9_900
    annua = {"modello_commissione": "percentuale_capitale_annua", "commissione_bp": 200,
             "commissione_fissa_cents": 0}
    assert analisi.commissione_stimata_cents(annua, 1_200_000, 0) == 2_000


def test_affinita_tra_servizi(st: CRMStore) -> None:
    srv = servizi_base(st)
    for i in range(4):
        cid = st.aggiungi_cliente(f"C{i}")
        st.apri_posizione(cid, srv["oro"])
        if i < 3:
            st.apri_posizione(cid, srv["segnali"])
    aff = analisi.affinita_bp(dati(st))
    assert aff[(srv["oro"], srv["segnali"])] == 7_500
    assert aff[(srv["segnali"], srv["oro"])] == 10_000


def test_panoramica_numeri(st: CRMStore) -> None:
    srv = servizi_base(st)
    cid, _ = cliente_contento(st, srv)
    altro = st.aggiungi_cliente("Luca", telefono="+390000000009")
    st.apri_posizione(altro, srv["segnali"])
    st.aggiorna_cliente(altro, stato="perso")
    p = analisi.panoramica(dati(st))
    k = p["kpi"]
    assert k["clienti_attivi"] == 1 and k["clienti_totali"] == 2
    assert k["capitale_totale_cents"] == 2_000_000
    assert k["commissioni_totali_cents"] == 20_000
    assert p["serie"]["mesi"][-1] == "2026-06" and len(p["serie"]["mesi"]) == 12
    assert p["serie"]["commissioni_cents"][-3] == 20_000  # aprile
    riga = [c for c in p["clienti"] if c["id"] == cid][0]
    assert riga["celle"][str(srv["oro"])]["capitale_cents"] == 2_000_000
    json.dumps(p)  # serializzabile


# ---------------------------------------------------------------------- motore


def test_motore_propone_nuovo_servizio(st: CRMStore) -> None:
    srv = servizi_base(st)
    cid, _ = cliente_contento(st, srv)
    esito = motore.scansiona(st, regole=REGOLE)
    assert len(esito.create) == 1
    p = st.proposta(esito.create[0])
    assert p is not None and p["tipo"] == "cross_sell" and p["stato"] == "da_approvare"
    assert p["livello"] == 1 and p["chiave"] == f"cliente:{cid}"
    # Conto Gestito: 10.000 € (metà del suo capitale) × 2,5% stimato × 30% = 75 € < 99 € fissi
    assert p["servizio_id"] == srv["segnali"] and p["valore_stimato_cents"] == 9_900
    msg = p["messaggio"]
    # testo 3 dell'operatore, il principale (decisione 39): nessun servizio nominato
    assert msg.startswith("Ciao Mario, come stai? Ho visto che a maggio hai chiuso a +1.500 €")
    assert "Copy Oro" not in msg and "Segnali VIP" not in msg
    assert messaggi.RIGA_STOP in msg and messaggi.NOTA_RISCHIO_DEFAULT in msg
    assert p["modello"] == "cross_sell:1:d39" and p["modello"] in messaggi.MODELLI_APPROVATI
    # idempotente: la seconda scansione non crea doppioni
    assert motore.scansiona(st, regole=REGOLE).create == []
    assert len(st.proposte()) == 1


@pytest.mark.parametrize("modifica,motivo", [
    ({"opt_out": True}, "STOP"), ({"consenso_marketing": False}, "consenso"),
    ({"telefono": None}, "numero"), ({"stato": "in_pausa"}, "non attivo"),
])
def test_motore_rispetta_i_divieti(st: CRMStore, modifica: Dict[str, Any], motivo: str) -> None:
    srv = servizi_base(st)
    cid, _ = cliente_contento(st, srv)
    st.aggiorna_cliente(cid, **modifica)
    esito = motore.scansiona(st, regole=REGOLE)
    assert esito.create == [] and motivo in esito.esclusi[cid]


def test_motore_aspetta_il_primo_pagamento_e_la_soglia(st: CRMStore) -> None:
    srv = servizi_base(st)
    nuovo = st.aggiungi_cliente("Nuovo", telefono="+390000000004", consenso_marketing=True)
    pid = st.apri_posizione(nuovo, srv["oro"], data="2026-05-01")
    st.registra_movimento(pid, "deposito", 1_000_000, data="2026-05-01")
    st.registra_movimento(pid, "profitto", 500_000, data="2026-05-28")
    sotto, _ = cliente_contento(st, srv, nome="Sotto", telefono="+390000000005", profitto_maggio=99_999)
    giusto, _ = cliente_contento(st, srv, nome="Giusto", telefono="+390000000006", profitto_maggio=100_000)
    esito = motore.scansiona(st, regole=REGOLE)
    assert "prima commissione" in esito.esclusi[nuovo]
    assert "sotto la soglia" in esito.esclusi[sotto]
    assert len(esito.create) == 1 and st.proposta(esito.create[0])["cliente_id"] == giusto  # type: ignore[index]


def test_dopo_un_no_al_servizio_propone_aumento_di_capitale(st: CRMStore, orologio: Orologio) -> None:
    srv = servizi_base(st)
    cid, pid = cliente_contento(st, srv)
    prima = motore.scansiona(st, regole=REGOLE).create[0]
    st.transiziona_proposta(prima, "inviata")
    orologio.avanti(2)
    st.transiziona_proposta(prima, "rifiutata")
    orologio.avanti(6)  # 8 giorni dall'invio: pausa di 7 superata, sempre giugno
    esito = motore.scansiona(st, regole=REGOLE)
    p = st.proposta(esito.create[0])
    assert p is not None and p["tipo"] == "aumento_capitale" and p["posizione_id"] == pid
    assert p["livello"] == 2  # un no negli ultimi 90 giorni → più diretto
    assert "10.000 €" in p["messaggio"] and "Copy Oro" in p["messaggio"]
    assert "+1.500 €" in p["messaggio"]  # R-1068CRM-2: il profitto del servizio, non il testo neutro
    # 50% di 20.000 € = 10.000 € × 3,83% × 25% = 95,75 €
    assert p["valore_stimato_cents"] == 9_575
    assert "ha detto no" in p["motivo"]


def test_pausa_e_tetto_dei_messaggi(st: CRMStore, orologio: Orologio) -> None:
    srv = servizi_base(st)
    cid, _ = cliente_contento(st, srv)
    p1 = motore.scansiona(st, regole=REGOLE).create[0]
    st.transiziona_proposta(p1, "inviata")
    st.transiziona_proposta(p1, "accettata")
    orologio.avanti(3)
    esito = motore.scansiona(st, regole=REGOLE)
    assert esito.create == [] and "pausa minima" in esito.esclusi[cid]
    stretto = motore.Regole(pausa_giorni=1, max_messaggi_30g=1)
    esito = motore.scansiona(st, regole=stretto)
    assert esito.create == [] and "messaggi negli ultimi 30 giorni" in esito.esclusi[cid]


def test_accettato_da_poco_chiede_una_presentazione(st: CRMStore, orologio: Orologio) -> None:
    srv = servizi_base(st)
    cid, _ = cliente_contento(st, srv)
    p1 = motore.scansiona(st, regole=REGOLE).create[0]
    st.transiziona_proposta(p1, "inviata")
    st.transiziona_proposta(p1, "accettata")
    st.apri_posizione(cid, srv["segnali"])
    st.registra_movimento(st.posizioni(cid)[-1]["id"], "commissione", 9_900, data="2026-06-20")
    orologio.avanti(8)
    p = st.proposta(motore.scansiona(st, regole=REGOLE).create[0])
    assert p is not None and p["tipo"] == "referral" and "presenti" in p["messaggio"]


def test_senza_risposta_e_superata(st: CRMStore, orologio: Orologio) -> None:
    srv = servizi_base(st)
    a, _ = cliente_contento(st, srv)
    b, _ = cliente_contento(st, srv, nome="Bea", telefono="+390000000007")
    pa, pb = motore.scansiona(st, regole=REGOLE).create
    st.transiziona_proposta(pa, "inviata")
    st.aggiorna_cliente(b, opt_out=True)
    orologio.avanti(5)
    esito = motore.scansiona(st, regole=REGOLE)
    assert esito.senza_risposta == [pa] and esito.superate == [pb]
    assert st.proposta(pa)["stato"] == "senza_risposta"  # type: ignore[index]
    orologio.avanti(3)
    nuova = st.proposta(motore.scansiona(st, regole=REGOLE).create[0])
    assert nuova is not None and nuova["cliente_id"] == a and nuova["livello"] == 2


def test_una_sola_proposta_aperta_per_cliente_anche_in_concorrenza(st: CRMStore) -> None:
    srv = servizi_base(st)
    cid, _ = cliente_contento(st, srv)
    risultati: List[Optional[int]] = []

    def scan() -> None:
        risultati.extend(motore.scansiona(CRMStore(st.db_path, orologio=st._orologio),
                                          regole=REGOLE).create)
    fili = [threading.Thread(target=scan) for _ in range(4)]
    for f in fili:
        f.start()
    for f in fili:
        f.join()
    aperte = [p for p in st.proposte(cid) if p["stato"] == "da_approvare"]
    assert len(aperte) == 1 and len(risultati) == 1


def test_spiega_a_parole(st: CRMStore) -> None:
    srv = servizi_base(st)
    cid, _ = cliente_contento(st, srv)
    assert motore.spiega(st, cid, regole=REGOLE).startswith("Proposta pronta (cross_sell")
    assert motore.spiega(st, 999, regole=REGOLE) == "cliente inesistente"


def test_regole_da_env(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setenv("GAS_CRM_SOGLIA_EURO", "2500")
    monkeypatch.setenv("GAS_CRM_PAUSA_GIORNI", "zero")
    monkeypatch.setenv("GAS_CRM_MAX_MESSAGGI_30G", "999")
    r = motore.Regole.da_env()
    # valori sbagliati → i default (mensili, decisione dell'operatore 2026-11-17)
    assert r.soglia_cents == 250_000 and r.pausa_giorni == 30 and r.max_messaggi_30g == 1


# ---------------------------------------------------------------------- messaggi


def test_messaggi_tutti_i_tipi_e_livelli(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.delenv("GAS_CRM_NOTA_RISCHIO", raising=False)
    for tipo in ("cross_sell", "aumento_capitale", "referral"):
        for liv in (0, 1, 2, 3, 9):
            t = messaggi.componi(tipo, liv, "Anna Verdi", "ottobre 2026", 123_456,
                                 servizio_nuovo="B", servizio_attuale="A", aumento_cents=500_000)
            assert "{" not in t and "Anna" in t and t.endswith(messaggi.RIGA_STOP)
            minuscolo = t.lower()
            for vietata in ("garantit", "sicuro al 100", "ultimi posti", "solo oggi"):
                if vietata == "garantit":
                    minuscolo = minuscolo.replace(messaggi.NOTA_RISCHIO_DEFAULT.lower(), "")
                assert vietata not in minuscolo
    assert "sei già a +1.235 €" in messaggi.componi("cross_sell", 1, "A", "giugno 2026", 123_456,
                                                    mese_in_corso=True)
    assert "questo mese" in messaggi.componi("referral", 1, "A", "giugno 2026", 1, mese_in_corso=True)
    assert messaggi.periodo("aprile 2026", False) == "ad aprile"
    assert messaggi.periodo("maggio 2026", False) == "a maggio"
    monkeypatch.setenv("GAS_CRM_NOTA_RISCHIO", "")
    assert messaggi.NOTA_RISCHIO_DEFAULT not in messaggi.componi("referral", 1, "A", "maggio", 1)
    with pytest.raises(KeyError):
        messaggi.componi("spam", 1, "A", "maggio", 1)


def test_link_whatsapp() -> None:
    link = messaggi.link_whatsapp("+390000000001", "Ciao & benvenuto\nSTOP?")
    assert link == "https://wa.me/390000000001?text=Ciao%20%26%20benvenuto%0ASTOP%3F"
    assert messaggi.link_whatsapp(None, "x") is None
    assert messaggi.link_whatsapp("3331234567", "x") is None
    assert messaggi.link_whatsapp("+39abc", "x") is None


# ---------------------------------------------------------------------- server

TOKEN = "token-di-prova-lungo-123456"


class Client:
    def __init__(self, porta: int) -> None:
        self.porta = porta
        self.cookie = ""

    def richiesta(self, metodo: str, percorso: str, corpo: Optional[Any] = None,
                  intestazioni: Optional[Dict[str, str]] = None,
                  grezzo: Optional[bytes] = None) -> Tuple[int, Dict[str, str], Any]:
        con = http.client.HTTPConnection("127.0.0.1", self.porta, timeout=10)
        h = {"Host": f"127.0.0.1:{self.porta}"}
        if self.cookie:
            h["Cookie"] = self.cookie
        dati = grezzo
        if corpo is not None:
            dati = json.dumps(corpo).encode()
            h["Content-Type"] = "application/json"
            h["X-Gas-CRM"] = "1"
        h.update(intestazioni or {})
        con.request(metodo, percorso, body=dati, headers=h)
        r = con.getresponse()
        testo = r.read()
        head = {k.lower(): v for k, v in r.getheaders()}
        con.close()
        if "set-cookie" in head:
            self.cookie = head["set-cookie"].split(";", 1)[0]
        try:
            return r.status, head, json.loads(testo.decode())
        except (ValueError, UnicodeDecodeError):
            return r.status, head, testo

    def post(self, percorso: str, corpo: Any, **kw: Any) -> Tuple[int, Dict[str, str], Any]:
        return self.richiesta("POST", percorso, corpo, **kw)

    def get(self, percorso: str, **kw: Any) -> Tuple[int, Dict[str, str], Any]:
        return self.richiesta("GET", percorso, **kw)


@pytest.fixture
def avviato(st: CRMStore):
    inviati: List[str] = []
    stato = server.Stato(st, TOKEN, regole=REGOLE, avvisa=lambda t: (inviati.append(t) or (True, "")))
    srv = server.crea_server(stato, "127.0.0.1", 0)
    filo = threading.Thread(target=srv.serve_forever, kwargs={"poll_interval": 0.05}, daemon=True)
    filo.start()
    yield stato, Client(srv.server_address[1]), inviati
    stato.stop.set()
    with stato.cambio:
        stato.cambio.notify_all()
    srv.shutdown()
    srv.server_close()


def test_bind_solo_locale(st: CRMStore) -> None:
    stato = server.Stato(st, TOKEN, regole=REGOLE)
    for host in ("0.0.0.0", "192.168.1.10", "example.com", "::1", "127.0.0.1.nip.io"):  # gasmerge-ip-ok
        with pytest.raises(ValueError):
            server.crea_server(stato, host, 0)
    assert server.bind_locale("localhost") and server.bind_locale("127.0.0.1")


def test_token_da_env(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setenv("GAS_CRM_TOKEN", "corto")
    assert server.token_da_env() is None
    # decisione 23 dell'operatore (3 dic): almeno 12 caratteri (prima 16)
    monkeypatch.setenv("GAS_CRM_TOKEN", "a" * 11)
    assert server.token_da_env() is None
    monkeypatch.setenv("GAS_CRM_TOKEN", "a" * 12)
    assert server.token_da_env() == "a" * 12
    monkeypatch.setenv("GAS_CRM_TOKEN", " " + TOKEN + " ")
    assert server.token_da_env() == TOKEN
    assert not server.token_ok("", "") and not server.token_ok("a", "b") and server.token_ok("a", "a")


def test_server_pagine_e_intestazioni(avviato) -> None:
    _, c, _ = avviato
    for percorso in ("/", "/app.js", "/app.css", "/favicon.svg"):
        codice, h, _ = c.get(percorso)
        assert codice == 200
        assert "script-src 'self'" in h["content-security-policy"]
        assert "unsafe-inline" not in h["content-security-policy"]
        assert h["x-content-type-options"] == "nosniff"
    assert c.get("/../store.py")[0] == 404
    assert c.get("/api/stato")[0] == 401
    assert c.get("/api/sessione")[2] == {"autenticato": False, "demo": False}


def _png_lato(dati: bytes) -> Tuple[int, int]:
    """Larghezza e altezza di un PNG (intestazione IHDR), senza librerie esterne."""
    assert dati[:8] == b"\x89PNG\r\n\x1a\n" and dati[12:16] == b"IHDR"
    return int.from_bytes(dati[16:20], "big"), int.from_bytes(dati[20:24], "big")


def test_server_icona_del_telefono(avviato) -> None:
    """Richiesta dell'operatore (2 dic): «Aggiungi alla schermata Home» dell'iPhone mostra l'icona
    del CRM. iOS non usa le icone SVG: serve un PNG, dichiarato nella pagina e servito senza login."""
    _, c, _ = avviato
    codice, h, corpo = c.get("/apple-touch-icon.png")
    assert codice == 200 and h["content-type"] == "image/png" and _png_lato(corpo) == (180, 180)
    _, _, pagina = c.get("/")
    assert b'rel="apple-touch-icon" href="/apple-touch-icon.png"' in pagina


def test_icona_crm_per_la_scrivania() -> None:
    """L'immagine che installa.sh mette sull'icona della Scrivania: un PNG quadrato grande."""
    assert _png_lato((CRM_SCRIPT_DIR / "icona_crm.png").read_bytes()) == (1024, 1024)


def test_server_accesso_e_blocco(avviato) -> None:
    stato, c, _ = avviato
    assert c.post("/api/login", {"token": "sbagliato"})[0] == 401
    assert c.post("/api/login", {"token": TOKEN}, intestazioni={"X-Gas-CRM": "0"})[0] == 403
    codice, h, _ = c.post("/api/login", {"token": TOKEN})
    assert codice == 200 and "HttpOnly" in h["set-cookie"] and "SameSite=Strict" in h["set-cookie"]
    assert c.get("/api/stato")[0] == 200
    assert c.get("/api/sessione")[2]["autenticato"] is True
    # bearer per le integrazioni
    b = Client(c.porta)
    assert b.get("/api/stato", intestazioni={"Authorization": f"Bearer {TOKEN}"})[0] == 200
    # dieci tentativi sbagliati: l'IP viene bloccato, anche col token giusto
    x = Client(c.porta)
    for _ in range(server.MAX_FALLITI):
        x.post("/api/login", {"token": "no"})
    assert x.post("/api/login", {"token": TOKEN})[0] == 429
    stato.bloccati.clear()
    assert c.post("/api/logout", {})[0] == 200
    assert c.get("/api/stato")[0] == 401


def test_server_difese_csrf_host_corpo(avviato) -> None:
    _, c, _ = avviato
    c.post("/api/login", {"token": TOKEN})
    assert c.post("/api/clienti", {"nome": "X"}, intestazioni={"Origin": "http://evil.example"})[0] == 403
    assert c.post("/api/clienti", {"nome": "X"}, intestazioni={"Content-Type": "text/plain"})[0] == 403
    assert c.get("/api/stato", intestazioni={"Host": "evil.example:8770"})[0] == 403
    assert c.post("/api/clienti", None, grezzo=b"{rotto", intestazioni={
        "Content-Type": "application/json", "X-Gas-CRM": "1"})[0] == 400
    assert c.post("/api/clienti", None, grezzo=b"[1]", intestazioni={
        "Content-Type": "application/json", "X-Gas-CRM": "1"})[0] == 400
    grande = json.dumps({"nome": "x" * (server.CORPO_MAX + 10)}).encode()
    assert c.post("/api/clienti", None, grezzo=grande, intestazioni={
        "Content-Type": "application/json", "X-Gas-CRM": "1"})[0] == 413
    assert c.post("/api/inesistente", {})[0] == 404


def test_server_flusso_completo(avviato) -> None:
    stato, c, inviati = avviato
    c.post("/api/login", {"token": TOKEN})
    codice, _, r = c.post("/api/servizi", {"codice": "oro", "nome": "Copy Oro",
                                           "modello_commissione": "percentuale_profitto",
                                           "commissione_pct": "25", "capitale_minimo": "1.000"})
    assert codice == 200
    sid = r["risultato"]["id"]
    c.post("/api/servizi", {"codice": "segnali", "nome": "Segnali", "modello_commissione": "fisso_mensile",
                            "commissione_fissa": "99"})
    cid = c.post("/api/clienti", {"nome": "Mario Rossi", "telefono": "+39 000 000 0001",
                                  "consenso_marketing": True})[2]["risultato"]["id"]
    pid = c.post("/api/posizioni", {"cliente_id": cid, "servizio_id": sid,
                                    "capitale_iniziale": "20.000", "data": "2026-04-01"})[2]["risultato"]["id"]
    for tipo, imp, giorno in (("profitto", "800", "2026-04-28"), ("commissione", "200", "2026-04-30"),
                              ("profitto", "1.500,00", "2026-05-28")):
        assert c.post("/api/movimenti", {"posizione_id": pid, "tipo": tipo, "importo": imp,
                                         "data": giorno})[0] == 200
    codice, _, err = c.post("/api/movimenti", {"posizione_id": pid, "tipo": "profitto", "importo": "1,234"})
    assert codice == 400 and "importo" in err["errore"]
    stato_dati = c.get("/api/stato")[2]
    assert stato_dati["kpi"]["capitale_totale_cents"] == 2_000_000
    assert stato_dati["kpi"]["commissioni_totali_cents"] == 20_000
    # scansione a mano → proposta con link wa.me
    esito = c.post("/api/scansiona", {})[2]["risultato"]
    assert len(esito["create"]) == 1
    assert inviati and "1 nuove opportunità" in inviati[0] and "Mario" not in inviati[0]
    prop = c.get("/api/stato")[2]["proposte_aperte"][0]
    assert "link_whatsapp" not in prop  # il link nasce solo da «invia», dopo i controlli
    codice, _, r = c.post("/api/proposte/azione", {"id": prop["id"], "azione": "invia",
                                                  "messaggio": "Ciao Mario, testo mio"})
    assert codice == 200
    link = r["risultato"]["link_whatsapp"]
    assert link.startswith("https://wa.me/390000000001?text=Ciao%20Mario%2C%20testo%20mio")
    from urllib.parse import quote
    assert link.endswith(quote(messaggi.RIGA_STOP, safe=""))  # STOP rimessa (V-1 bot #381)
    assert c.post("/api/proposte/azione", {"id": prop["id"], "azione": "stop"})[0] == 200
    cli = c.get(f"/api/cliente?id={cid}")[2]
    assert cli["cliente"]["opt_out"] == 1
    assert cli["proposte"][0]["stato"] == "rifiutata"
    assert "STOP" in cli["spiegazione"]
    assert c.get("/api/cliente?id=999")[0] == 404
    assert c.get("/api/cliente?id=abc")[0] == 400
    # dopo lo STOP non si può più «inviare» niente a quel cliente
    st = stato.store
    altra = st.crea_proposta(cid, "referral", "manuale:1", "m", "testo")
    codice, _, err = c.post("/api/proposte/azione", {"id": altra, "azione": "invia"})
    assert codice == 400 and "STOP" in err["errore"]
    # storno via API
    mov = [m for m in cli["movimenti"] if m["tipo"] == "profitto"][0]
    assert c.post("/api/movimenti/storno", {"id": mov["id"]})[0] == 200
    assert c.post("/api/movimenti/storno", {"id": mov["id"]})[0] == 400
    assert c.post("/api/note", {"cliente_id": cid, "testo": "chiamato"})[0] == 200
    assert c.post("/api/lead/converti", {"contatto_id": 1})[0] == 400  # senza memoria collegata


def test_server_avviso_telegram_limitato(st: CRMStore) -> None:
    inviati: List[str] = []
    stato = server.Stato(st, TOKEN, regole=REGOLE, avvisa=lambda t: (inviati.append(t) or (True, "")))
    stato._avvisa_operatore(2, 12_345)
    stato._avvisa_operatore(3, 1)
    assert inviati == ["🎯 CRM Gas: 2 nuove opportunità da approvare (valore stimato ~123 €/mese "
                       "di commissioni). Aprile dalla dashboard."]
    demo = server.Stato(st, TOKEN, demo=True, avvisa=lambda t: (inviati.append(t) or (True, "")))
    demo._avvisa_operatore(1, 1)
    assert len(inviati) == 1


def test_server_tempo_reale_sse(avviato) -> None:
    stato, c, _ = avviato
    c.post("/api/login", {"token": TOKEN})
    con = http.client.HTTPConnection("127.0.0.1", c.porta, timeout=10)
    con.request("GET", "/api/stream", headers={"Host": f"127.0.0.1:{c.porta}", "Cookie": c.cookie})
    r = con.getresponse()
    assert r.status == 200 and r.getheader("Content-Type").startswith("text/event-stream")
    assert r.fp.readline().startswith(b"event: pronto")
    r.fp.readline()
    r.fp.readline()
    threading.Timer(0.2, stato.segnala_cambio).start()
    assert r.fp.readline().startswith(b"event: cambio")
    con.close()


def test_guardiano_vede_i_cambi_di_altri_processi(st: CRMStore) -> None:
    stato = server.Stato(st, TOKEN, regole=REGOLE, scan_minuti=60)
    filo = threading.Thread(target=server._guardiano, args=(stato,), daemon=True)
    filo.start()
    try:
        time.sleep(1.3)
        v0 = stato.versione
        CRMStore(st.db_path).aggiungi_cliente("Da un altro processo")
        limite = time.monotonic() + 5
        while stato.versione == v0 and time.monotonic() < limite:
            time.sleep(0.1)
        assert stato.versione > v0
        assert stato.ultima_scansione is not None
    finally:
        stato.stop.set()
        filo.join(timeout=5)


def test_demo_si_popola_e_non_sovrascrive(tmp_path: Path) -> None:
    from modules.crm.demo import popola
    s = CRMStore(tmp_path / "demo.db")
    n = popola(s, oggi=date.today())
    assert n == {"servizi": 5, "clienti": 26}
    assert all(c["telefono"].startswith("+39000000") for c in s.clienti())
    with pytest.raises(RuntimeError):
        popola(s)
    assert motore.scansiona(s, regole=REGOLE).errore is None


# ---------------------------------------------------------------------- review #803 (regressioni)


def _avvia_server(stato: "server.Stato"):
    srv = server.crea_server(stato, "127.0.0.1", 0)
    filo = threading.Thread(target=srv.serve_forever, kwargs={"poll_interval": 0.05}, daemon=True)
    filo.start()
    return srv


def _ferma(stato: "server.Stato", srv) -> None:
    stato.stop.set()
    with stato.cambio:
        stato.cambio.notify_all()
    srv.shutdown()
    srv.server_close()


def test_r803_1_dati_veri_la_dashboard_non_scrive_nel_file(tmp_path: Path) -> None:
    """Con la memoria di Gas collegata, leggere la dashboard non deve scrivere nel file
    (prima ogni GET /api/stato apriva un MemoryStore nuovo → rebuild FTS → scrittura →
    «cambio» → nuovo GET: un ciclo continuo)."""
    from modules.memory.store import MemoryStore
    db = tmp_path / ".gas_memory.db"
    mem = MemoryStore(db)
    lid = mem.upsert_contatto("lead-luigi", nome="Luigi", contatto="+390000000077")
    assert lid is not None and mem.update_stato_contatto(lid, "interessato")
    s = CRMStore(db)
    stato = server.Stato(s, TOKEN, regole=REGOLE, scan_minuti=60, memoria_db=db)
    srv = _avvia_server(stato)
    try:
        c = Client(srv.server_address[1])
        c.post("/api/login", {"token": TOKEN})
        sentinella = sqlite3.connect(db)
        v0 = sentinella.execute("PRAGMA data_version").fetchone()[0]
        for _ in range(3):
            codice, _, corpo = c.get("/api/stato")
            assert codice == 200 and [x["nome"] for x in corpo["lead_pronti"]] == ["Luigi"]
        assert sentinella.execute("PRAGMA data_version").fetchone()[0] == v0
        sentinella.close()
    finally:
        _ferma(stato, srv)


def test_r803_1_conversione_lead_tracciata_e_unica(tmp_path: Path) -> None:
    from modules.memory.store import MemoryStore
    db = tmp_path / ".gas_memory.db"
    mem = MemoryStore(db)
    lid = mem.upsert_contatto("lead-luigi", nome="Luigi", contatto="+39 000 000 0077")
    assert lid is not None and mem.update_stato_contatto(lid, "interessato")
    s = CRMStore(db)
    stato = server.Stato(s, TOKEN, regole=REGOLE, memoria_db=db)
    cid = stato.converti_lead(lid)
    cliente = s.cliente(cid)
    assert cliente is not None and cliente["telefono"] == "+390000000077"
    assert cliente["consenso_marketing"] == 0 and cliente["contatto_id"] == lid
    lead = mem.get_contatto(lid)
    assert lead is not None and lead["stato"] == "chiuso"
    assert any("cliente CRM" in e["descrizione"] for e in mem.diario_di_contatto(lid))
    with pytest.raises(ErroreCRM, match="già un cliente"):
        stato.converti_lead(lid)
    # vincolo nel DB, non solo il controllo prima dell'inserimento (R-803-5)
    with pytest.raises(ErroreCRM, match="già un cliente"):
        s.aggiungi_cliente("Doppione", contatto_id=lid)
    assert stato.lead_pronti() == []


def _codici(risposta: bytes) -> List[bytes]:
    """Codici di stato di tutte le risposte arrivate (anche attaccate al corpo precedente)."""
    import re
    return re.findall(rb"HTTP/1\.[01] (\d{3}) ", risposta)


def _risposte_su_un_socket(porta: int, dati: bytes) -> bytes:
    import socket
    s = socket.create_connection(("127.0.0.1", porta))
    s.sendall(dati)
    s.settimeout(1.5)
    letto = b""
    try:
        while True:
            pezzo = s.recv(65536)
            if not pezzo:
                break
            letto += pezzo
    except OSError:
        pass
    s.close()
    return letto


@pytest.mark.parametrize("caso", ["403_senza_header", "401_senza_accesso", "413_troppo_grande"])
def test_r803_2_corpo_non_letto_non_diventa_una_richiesta(avviato, caso: str) -> None:
    """Una risposta d'errore data SENZA leggere il corpo deve chiudere la connessione:
    altrimenti il corpo (scelto da una pagina estranea) viene eseguito come richiesta."""
    stato, c, _ = avviato
    nascosta = (f"POST /api/login HTTP/1.1\r\nHost: 127.0.0.1:{c.porta}\r\nX-Gas-CRM: 1\r\n"
                "Content-Type: application/json\r\nContent-Length: 15\r\n\r\n"
                '{"token":"bad"}').encode()
    righe = [f"POST /api/clienti HTTP/1.1", f"Host: 127.0.0.1:{c.porta}"]
    lunghezza = len(nascosta)
    if caso == "403_senza_header":
        righe += ["Origin: http://evil.example", "Content-Type: text/plain"]
    else:
        righe += ["Content-Type: application/json", "X-Gas-CRM: 1"]
    if caso == "413_troppo_grande":
        righe.append(f"Authorization: Bearer {TOKEN}")
        lunghezza = server.CORPO_MAX + 1
    righe.append(f"Content-Length: {lunghezza}")
    risposta = _risposte_su_un_socket(c.porta, ("\r\n".join(righe) + "\r\n\r\n").encode() + nascosta)
    stati = _codici(risposta)
    atteso = {"403_senza_header": b"403", "401_senza_accesso": b"401", "413_troppo_grande": b"413"}[caso]
    assert stati == [atteso]
    assert b"Connection: close" in risposta
    assert stato.falliti == {} and not stato.ip_bloccato("127.0.0.1")


def test_r803_2_la_connessione_resta_viva_quando_il_corpo_e_letto(avviato) -> None:
    _, c, _ = avviato
    corpo = b'{"token":"' + TOKEN.encode() + b'"}'
    una = (f"POST /api/login HTTP/1.1\r\nHost: 127.0.0.1:{c.porta}\r\nX-Gas-CRM: 1\r\n"
           f"Content-Type: application/json\r\nContent-Length: {len(corpo)}\r\n\r\n").encode() + corpo
    due = f"GET /api/sessione HTTP/1.1\r\nHost: 127.0.0.1:{c.porta}\r\nConnection: close\r\n\r\n".encode()
    risposta = _risposte_su_un_socket(c.porta, una + due)
    assert _codici(risposta) == [b"200", b"200"]


def test_r803_3_import_csv_tutto_o_niente(tmp_path: Path, monkeypatch: pytest.MonkeyPatch,
                                          capsys: pytest.CaptureFixture) -> None:
    from modules.crm import __main__ as cli
    db = tmp_path / ".gas_memory.db"
    s = CRMStore(db)
    srv = servizi_base(s)
    cid = s.aggiungi_cliente("Anna", telefono="+390000000011")
    s.apri_posizione(cid, srv["oro"], data="2026-01-01")
    monkeypatch.setenv("GAS_CRM_DB", str(db))
    csv_male = tmp_path / "m.csv"
    csv_male.write_text("telefono;servizio;tipo;importo;data;nota\n"
                        "+390000000011;oro;deposito;1.000;2026-01-02;ok\n"
                        "+390000000011;oro;deposit;5;2026-01-03;tipo sbagliato\n"
                        "+390000000011;oro;profitto;5;2099-01-01;nel futuro\n", encoding="utf-8")
    assert cli.main(["import", str(csv_male)]) == 1
    uscita = capsys.readouterr().out
    assert "nessuna riga scritta" in uscita and "riga 3" in uscita and "riga 4" in uscita
    assert s.movimenti(cid) == []
    csv_buono = tmp_path / "b.csv"
    csv_buono.write_text("telefono;servizio;tipo;importo;data;nota\n"
                         "+390000000011;oro;deposito;1.000;2026-01-02;ok\n", encoding="utf-8")
    assert cli.main(["import", str(csv_buono)]) == 0
    assert [m["importo_cents"] for m in s.movimenti(cid)] == [100_000]
    rotto = tmp_path / "rotto.csv"
    rotto.write_bytes(b"\xff\xfe\x00rotto")
    assert cli.main(["import", str(rotto)]) == 1
    assert cli.main(["import", str(tmp_path / "manca.csv")]) == 1


def test_r803_3_lotto_di_movimenti_atomico(st: CRMStore) -> None:
    srv = servizi_base(st)
    cid, pid = cliente_contento(st, srv)
    prima = len(st.movimenti(cid))
    with pytest.raises(ErroreCRM) as err:
        st.registra_movimenti([(pid, "profitto", 100, "2026-06-01", None),
                               (pid, "profitto", 100, "2026-06-30", None)], fonte="import")
    assert "riga 2" in str(err.value)
    assert len(st.movimenti(cid)) == prima
    assert len(st.registra_movimenti([(pid, "profitto", 100, "2026-06-01", "a"),
                                      (pid, "perdita", 50, None, "b")], fonte="import")) == 2
    assert len(st.movimenti(cid)) == prima + 2


def test_r803_6_7_cifre_e_importi_ambigui() -> None:
    for male in ("³³³1234567", "+39٣٣٣1234567", "+3933312345６７"):
        with pytest.raises(ErroreCRM):
            normalizza_telefono(male)
    assert messaggi.link_whatsapp("+39³³³1234567", "x") is None
    for male in ("0.500", "0.050", "000.001", "0,500.25", "٣", "1.²³⁴"):
        with pytest.raises(ErroreCRM):
            parse_importo(male)
    assert parse_importo("0.50") == 50
    assert parse_importo("0,5") == 50
    with pytest.raises(ErroreCRM):
        parse_percentuale_bp("٣")


def test_r803_8_variabili_sbagliate_non_fanno_crashare(monkeypatch: pytest.MonkeyPatch) -> None:
    from modules.crm import __main__ as cli
    monkeypatch.setenv("GAS_CRM_PORT", "abc")
    monkeypatch.setenv("GAS_CRM_SCAN_MINUTI", "dieci")
    a = cli.parser().parse_args(["serve"])
    assert a.porta == 8770
    assert cli._env_int("GAS_CRM_SCAN_MINUTI", 10, 1, 1440) == 10


def test_serve_senza_token_dice_il_minimo_vero(monkeypatch: pytest.MonkeyPatch,
                                               capsys: pytest.CaptureFixture[str]) -> None:
    # V-2 bot #437: il messaggio prende il minimo da server.TOKEN_MIN, non un numero scritto a mano
    from modules.crm import __main__ as cli
    monkeypatch.setattr(cli, "_store", lambda demo: object())
    monkeypatch.setattr(server, "TOKEN_MIN", 7)
    monkeypatch.setenv("GAS_CRM_TOKEN", "corto")
    assert cli.cmd_serve(cli.parser().parse_args(["serve"])) == 1
    assert "almeno 7 caratteri" in capsys.readouterr().out


def test_r803_8_get_con_errore_imprevisto_risponde_500(avviato, monkeypatch: pytest.MonkeyPatch) -> None:
    _, c, _ = avviato
    c.post("/api/login", {"token": TOKEN})

    def rotta(*_a: Any, **_k: Any) -> Any:
        raise RuntimeError("boom")
    monkeypatch.setattr(analisi, "panoramica", rotta)
    codice, _, corpo = c.get("/api/stato")
    assert codice == 500 and "boom" not in json.dumps(corpo)


def test_r803_9_il_diario_del_crm_non_contiene_nomi(st: CRMStore) -> None:
    a = st.aggiungi_cliente("Mario Rossi", telefono="+390000000021")
    st.aggiungi_cliente("Luca Bianchi", telefono="+390000000022", presentato_da=a)
    testi = " ".join(e["descrizione"] for e in st.eventi(n=50))
    assert "Mario" not in testi and "Luca" not in testi and "0000000021" not in testi


def test_r803_11_niente_link_prima_dell_invio_e_stream_chiuso_al_logout(avviato) -> None:
    stato, c, _ = avviato
    st = stato.store
    srv = servizi_base(st)
    cliente_contento(st, srv)
    motore.scansiona(st, regole=REGOLE)
    c.post("/api/login", {"token": TOKEN})
    assert all("link_whatsapp" not in p for p in c.get("/api/stato")[2]["proposte_aperte"])
    con = http.client.HTTPConnection("127.0.0.1", c.porta, timeout=10)
    con.request("GET", "/api/stream", headers={"Host": f"127.0.0.1:{c.porta}", "Cookie": c.cookie})
    r = con.getresponse()
    assert r.fp.readline().startswith(b"event: pronto")
    r.fp.readline()
    r.fp.readline()
    c.post("/api/logout", {})
    resto = r.fp.read()  # il server chiude lo stream: read() torna invece di restare appeso
    assert b"event: cambio" not in resto
    con.close()


# ---------------------------------------------------------------------- verifica esterna PR #381


def test_v1_381_proposta_scartata_non_ricompare(st: CRMStore, orologio: Orologio) -> None:
    """Scartare una proposta deve fermare il motore su quel cliente per la pausa, e sullo
    stesso obiettivo per la pausa dopo un no (prima veniva ricreata alla scansione dopo)."""
    srv = servizi_base(st)
    cid, _ = cliente_contento(st, srv)
    p1 = motore.scansiona(st, regole=REGOLE).create[0]
    assert st.proposta(p1)["servizio_id"] == srv["segnali"]  # type: ignore[index]
    st.transiziona_proposta(p1, "scartata")
    esito = motore.scansiona(st, regole=REGOLE)
    assert esito.create == [] and "scartat" in esito.esclusi[cid]
    orologio.avanti(REGOLE.pausa_giorni + 1)  # sempre giugno: soglia ancora valida
    p2 = st.proposta(motore.scansiona(st, regole=REGOLE).create[0])
    assert p2 is not None and p2["cliente_id"] == cid
    assert p2["servizio_id"] != srv["segnali"]  # l'obiettivo scartato resta in pausa


def test_v2_381_movimenti_incoerenti_rifiutati(st: CRMStore) -> None:
    srv = servizi_base(st)
    cid, pid = cliente_contento(st, srv)  # posizione aperta il 2026-04-01, capitale 20.000 €
    with pytest.raises(ErroreCRM, match="capitale"):
        st.registra_movimento(pid, "prelievo", 2_000_001, data="2026-06-01")
    with pytest.raises(ErroreCRM, match="prima dell'apertura"):
        st.registra_movimento(pid, "deposito", 100, data="2026-03-31")
    with pytest.raises(ErroreCRM, match="prima dell'apertura"):
        st.registra_movimenti([(pid, "profitto", 100, "2026-05-01", None),
                               (pid, "profitto", 100, "0001-01-01", None)])
    st.registra_movimento(pid, "prelievo", 2_000_000, data="2026-06-01")  # tutto il capitale: ok
    primo_deposito = [m for m in st.movimenti(cid) if m["tipo"] == "deposito"][0]["id"]
    with pytest.raises(ErroreCRM, match="capitale"):
        st.storna_movimento(primo_deposito)  # lascerebbe il capitale negativo
    # nel lotto i prelievi vedono i depositi delle righe prima
    st.registra_movimenti([(pid, "deposito", 500, "2026-06-02", None),
                           (pid, "prelievo", 500, "2026-06-02", None)])
    with pytest.raises(ErroreCRM, match="capitale"):
        st.registra_movimenti([(pid, "deposito", 500, "2026-06-02", None),
                               (pid, "prelievo", 501, "2026-06-02", None)])
    assert analisi.metriche_cliente(dati(st), cid).capitale_cents == 0


def test_v1_bot_381_testo_corretto_tiene_stop_e_nota(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.delenv("GAS_CRM_NOTA_RISCHIO", raising=False)
    t = messaggi.completa_testo("  Ciao Anna, ti chiamo domani  ")
    assert t == ("Ciao Anna, ti chiamo domani\n\n" + messaggi.NOTA_RISCHIO_DEFAULT
                 + "\n\n" + messaggi.RIGA_STOP)
    assert messaggi.completa_testo(t) == t  # idempotente: niente doppioni
    monkeypatch.setenv("GAS_CRM_NOTA_RISCHIO", "")
    assert messaggi.completa_testo("Ciao") == "Ciao\n\n" + messaggi.RIGA_STOP


def test_v2_bot_381_stop_ricontrollato_nella_transazione_di_invio(st: CRMStore) -> None:
    srv = servizi_base(st)
    cid, _ = cliente_contento(st, srv)
    pid = motore.scansiona(st, regole=REGOLE).create[0]
    # lo STOP arriva DOPO il controllo del server ma prima della transizione: scrittura
    # diretta, come un'altra scheda o la riga di comando
    con = sqlite3.connect(st.db_path)
    con.execute("UPDATE crm_clienti SET opt_out = 1 WHERE id = ?", (cid,))
    con.commit()
    con.close()
    with pytest.raises(ErroreCRM, match="STOP"):
        st.transiziona_proposta(pid, "inviata")
    assert st.proposta(pid)["stato"] == "da_approvare"  # type: ignore[index]


# ---------------------------------------------------------------------- review #806 (riserve)


def _store_con_spia(st: CRMStore, prima_di: str, azione) -> CRMStore:
    """Store le cui connessioni eseguono `azione()` una volta, subito prima del primo
    comando SQL che inizia con `prima_di` (per forzare un intreccio concorrente)."""
    stato = {"fatto": False}

    class Spia(sqlite3.Connection):
        def execute(self, sql, *a):  # type: ignore[override]
            if not stato["fatto"] and sql.lstrip().startswith(prima_di):
                stato["fatto"] = True
                azione()
            return super().execute(sql, *a)

    spiato = CRMStore(st.db_path, orologio=st._orologio)

    def connetti() -> sqlite3.Connection:
        con = sqlite3.connect(str(spiato.db_path), timeout=10, factory=Spia)
        con.row_factory = sqlite3.Row
        con.execute("PRAGMA foreign_keys = ON")
        return con
    spiato._connect = connetti  # type: ignore[method-assign]
    return spiato


def test_r806_1_stop_concorrente_non_passa_tra_controllo_e_invio(st: CRMStore) -> None:
    srv = servizi_base(st)
    cid, _ = cliente_contento(st, srv)
    pid = motore.scansiona(st, regole=REGOLE).create[0]
    esito: Dict[str, Any] = {}

    def stop_da_un_altra_scheda() -> None:
        con = sqlite3.connect(st.db_path, timeout=0.3)
        try:
            con.execute("UPDATE crm_clienti SET opt_out = 1 WHERE id = ?", (cid,))
            con.commit()
            esito["stop"] = "scritto"
        except sqlite3.OperationalError:
            esito["stop"] = "in attesa del lucchetto"
        finally:
            con.close()
    spiato = _store_con_spia(st, "UPDATE crm_proposte", stop_da_un_altra_scheda)
    spiato.transiziona_proposta(pid, "inviata")
    # il controllo e l'invio sono UNA transazione: lo STOP arriva dopo, non in mezzo
    assert esito["stop"] == "in attesa del lucchetto"


def test_r806_1_prelievi_concorrenti_non_superano_il_capitale(st: CRMStore) -> None:
    srv = servizi_base(st)
    cid = st.aggiungi_cliente("Anna", telefono="+390000000031")
    pos = st.apri_posizione(cid, srv["oro"], data="2026-06-01")
    st.registra_movimento(pos, "deposito", 100_000, data="2026-06-01")
    errori: List[str] = []

    def secondo_prelievo() -> None:
        def corri() -> None:
            try:
                CRMStore(st.db_path, orologio=st._orologio).registra_movimento(
                    pos, "prelievo", 100_000, data="2026-06-02")
            except ErroreCRM as e:
                errori.append(str(e))
        filo = threading.Thread(target=corri)
        filo.start()
        secondo_prelievo.filo = filo  # type: ignore[attr-defined]
        time.sleep(0.3)  # il secondo fa in tempo a controllare il capitale, se può
    spiato = _store_con_spia(st, "INSERT INTO crm_movimenti", secondo_prelievo)
    spiato.registra_movimento(pos, "prelievo", 100_000, data="2026-06-02")
    secondo_prelievo.filo.join(timeout=15)  # type: ignore[attr-defined]
    assert errori and "capitale" in errori[0]
    assert analisi.metriche_cliente(dati(st), cid).capitale_cents == 0


def test_r806_2_apertura_anticipabile_per_caricare_lo_storico(st: CRMStore, avviato) -> None:
    srv = servizi_base(st)
    cid = st.aggiungi_cliente("Anna", telefono="+390000000032")
    pos = st.apri_posizione(cid, srv["oro"])  # aperta «oggi» per errore
    with pytest.raises(ErroreCRM, match="prima dell'apertura"):
        st.registra_movimento(pos, "deposito", 100, data="2026-01-02")
    st.anticipa_apertura(pos, "2026-01-01")
    st.registra_movimento(pos, "deposito", 100, data="2026-01-02")
    with pytest.raises(ErroreCRM, match="indietro"):
        st.anticipa_apertura(pos, "2026-02-01")  # in avanti escluderebbe lo storico
    with pytest.raises(ErroreCRM, match="futuro"):
        st.anticipa_apertura(pos, "2099-01-01")
    _, c, _ = avviato
    c.post("/api/login", {"token": TOKEN})
    assert c.post("/api/posizioni/apertura", {"id": pos, "data": "2025-12-01"})[0] == 200
    assert st.posizioni(cid)[0]["aperta_il"] == "2025-12-01"


def test_r806_3_testo_lungo_errore_chiaro(st: CRMStore, avviato) -> None:
    from modules.crm.store import TESTO_MAX
    srv = servizi_base(st)
    cliente_contento(st, srv)
    pid = motore.scansiona(st, regole=REGOLE).create[0]
    _, c, _ = avviato
    c.post("/api/login", {"token": TOKEN})
    codice, _, err = c.post("/api/proposte/azione",
                            {"id": pid, "azione": "invia", "messaggio": "x" * (TESTO_MAX - 20)})
    assert codice == 400 and "accorcialo" in err["errore"]


# ---------------------------------------------------------------------- decisioni del 17-11 (2° giro)


def test_default_mensili_e_follow_up_spegnibile(st: CRMStore, orologio: Orologio) -> None:
    mensili = motore.Regole()  # i default decisi dall'operatore: un messaggio al mese
    assert mensili.pausa_giorni == 30 and mensili.max_messaggi_30g == 1
    srv = servizi_base(st)
    cid, _ = cliente_contento(st, srv)
    p1 = motore.scansiona(st, regole=mensili).create[0]
    st.transiziona_proposta(p1, "inviata")
    st.transiziona_proposta(p1, "accettata")
    orologio.avanti(8)
    esito = motore.scansiona(st, regole=mensili)
    assert esito.create == [] and "pausa minima 30" in esito.esclusi[cid]
    st.aggiorna_cliente(cid, followup_attivo=False)
    orologio.avanti(25)
    esito = motore.scansiona(st, regole=mensili)
    assert esito.create == [] and "follow-up mensile spento" in esito.esclusi[cid]
    # a mano (spunta dell'operatore) si può ancora, perché le regole dure sono rispettate
    assert len(motore.prepara_selezionati(st, [cid], regole=mensili).create) == 1


def test_mai_a_chi_e_appena_entrato_ne_dopo_una_perdita(st: CRMStore) -> None:
    srv = servizi_base(st)
    nuovo = st.aggiungi_cliente("Nuovo", telefono="+390000000041", consenso_marketing=True)
    pid = st.apri_posizione(nuovo, srv["oro"], data="2026-06-05", capitale_iniziale_cents=1_000_000)
    st.registra_movimento(pid, "profitto", 150_000, data="2026-06-15")
    st.registra_movimento(pid, "commissione", 30_000, data="2026-06-16")
    in_perdita, pos = cliente_contento(st, srv, nome="Pina", telefono="+390000000042")
    st.registra_movimento(pos, "perdita", 10_000, data="2026-06-10")
    esito = motore.scansiona(st, regole=REGOLE)
    assert "cliente da 15 giorni" in esito.esclusi[nuovo]
    assert "in perdita" in esito.esclusi[in_perdita]
    assert esito.create == []


def test_servizi_da_consigliare_hanno_la_precedenza(st: CRMStore) -> None:
    srv = servizi_base(st)
    st.aggiorna_servizio(srv["gestito"], consigliato=True)
    cliente_contento(st, srv)
    p = st.proposta(motore.scansiona(st, regole=REGOLE).create[0])
    # senza il segno avrebbe proposto Segnali VIP (99 € fissi): ora solo il servizio consigliato
    assert p is not None and p["servizio_id"] == srv["gestito"]


def test_selezione_manuale_regole_dure_e_testo_neutro(st: CRMStore) -> None:
    srv = servizi_base(st)
    a, _ = cliente_contento(st, srv)
    senza_profitto = st.aggiungi_cliente("Ugo Neri", telefono="+390000000043", consenso_marketing=True)
    st.apri_posizione(senza_profitto, srv["oro"], data="2026-06-01", capitale_iniziale_cents=500_000)
    stop = st.aggiungi_cliente("Lia", telefono="+390000000044", consenso_marketing=True)
    st.aggiorna_cliente(stop, opt_out=True)
    senza_consenso = st.aggiungi_cliente("Teo", telefono="+390000000045")
    esito = motore.prepara_selezionati(st, [a, senza_profitto, stop, senza_consenso, 999, a, True],
                                       regole=REGOLE)
    assert len(esito.create) == 2
    assert "STOP" in esito.esclusi[stop] and "consenso" in esito.esclusi[senza_consenso]
    assert esito.esclusi[999] == "cliente inesistente"
    neutro = [st.proposta(x) for x in esito.create if st.proposta(x)["cliente_id"] == senza_profitto][0]  # type: ignore[index]
    assert neutro is not None and "€" not in neutro["messaggio"]
    assert messaggi.NOTA_RISCHIO_DEFAULT not in neutro["messaggio"]
    assert neutro["messaggio"].endswith(messaggi.RIGA_STOP) and neutro["messaggio"].startswith("Ciao Ugo!")
    # una proposta aperta alla volta anche a mano
    assert motore.prepara_selezionati(st, [a], regole=REGOLE).esclusi[a] == "ha già una proposta aperta"


def test_testo_neutro_inviato_com_e(st: CRMStore, monkeypatch: pytest.MonkeyPatch) -> None:
    """R-808-7: il testo neutro rimandato identico parte com'è (senza la nota sul rischio);
    cambiato dall'operatore, riceve nota e riga STOP (V-1 bot #381)."""
    monkeypatch.delenv("GAS_CRM_NOTA_RISCHIO", raising=False)
    srv = servizi_base(st)
    ids = []
    for i in range(2):
        c = st.aggiungi_cliente(f"Ugo{i} Neri", telefono=f"+39000000005{i}", consenso_marketing=True)
        st.apri_posizione(c, srv["oro"], data="2026-06-01", capitale_iniziale_cents=500_000)
        ids.append(c)
    esito = motore.prepara_selezionati(st, ids, regole=REGOLE)
    p1, p2 = esito.create
    testo1 = st.proposta(p1)["messaggio"]  # type: ignore[index]
    assert messaggi.NOTA_RISCHIO_DEFAULT not in testo1
    inviata = st.transiziona_proposta(p1, "inviata", messaggio="  " + testo1 + "\n")
    assert inviata["messaggio"] == testo1
    cambiato = st.transiziona_proposta(p2, "inviata", messaggio="Ciao Ugo, ti chiamo domani")
    assert cambiato["messaggio"] == ("Ciao Ugo, ti chiamo domani\n\n" + messaggi.NOTA_RISCHIO_DEFAULT
                                     + "\n\n" + messaggi.RIGA_STOP)


def test_identita_dopo_crash_a_meta_scrittura(tmp_path: Path) -> None:
    """R-808-3: journal rimasto dopo un crash del CRM: il kernel legge lo stesso (SQLite
    annulla la scrittura a metà), invece di mandare tutto al forte per sempre."""
    import subprocess
    import sys
    from modules.crm.store import identita_clienti
    db = tmp_path / ".gas_memory_crm.db"
    CRMStore(db).aggiungi_cliente("Marco Bianchi", telefono="+393331234567")
    codice = ("import sqlite3, os; con = sqlite3.connect(%r); con.execute('PRAGMA cache_size=1'); "
              "con.execute('BEGIN IMMEDIATE'); "
              "con.execute(\"UPDATE crm_clienti SET nome = 'X' || hex(randomblob(20000))\"); "
              "con.execute(\"INSERT INTO crm_eventi (ts, tipo, descrizione, autore) SELECT ts, tipo, "
              "descrizione || hex(randomblob(9000)), autore FROM crm_eventi\"); os._exit(0)") % str(db)
    subprocess.run([sys.executable, "-c", codice], check=True)
    assert (tmp_path / ".gas_memory_crm.db-journal").exists()
    letti = identita_clienti(db)
    assert letti is not None and [c["nome"] for c in letti] == ["Marco Bianchi"]


def test_v1_ve381_parole_vietate_non_si_aggirano() -> None:
    """V-1 verifica esterna #381 (3° giro): spazi a larghezza zero, spazi doppi e lettere
    staccate non aggirano più il filtro; le frasi normali passano."""
    from modules.crm import scrittore
    for furbo in ("rendimento garan\u200btito", "zero  rischi", "g a r a n t i t o",
                  "SICURO AL 100 %", "nessun draw-down", "Solo   oggi!",
                  # V-3 verifica esterna #381 (4° giro): altre forme della stessa promessa
                  "ti garantisco un bel mese", "garanzia di rendimento", "capitale protetto",
                  "rendimento sicuro", "profitto assicurato", "soldi facili", "investi ora",
                  "solo per oggi",
                  # V-1 verifica esterna #381 (5° giro) e bot su f537d231: altre forme
                  "Ti garantirò risultati", "Possiamo garantirti un ottimo servizio",
                  "100% sicuro", "senza alcun rischio", "rischio nullo",
                  "Il capitale è al sicuro", "ti assicuro", "non perderai nulla",
                  "ultima occasione", "posti limitati", "affare sicuro"):
        with pytest.raises(ErroreCRM, match="testo scartato"):
            scrittore.pulisci(furbo)
    for buono in ("Ciao Mario, ottimo mese! Ti va di provare Segnali VIP? Ne parliamo?",
                  "Sei sicuro alla fine? Ne parliamo con calma."):
        assert scrittore.pulisci(buono) == buono


def test_v2_ve381_avviso_scelta_manuale_di_chi_e_appena_entrato(st: CRMStore) -> None:
    """V-2 verifica esterna #381 (3° giro): a mano non si blocca, ma il motivo della
    proposta avverte l'operatore (decisione 9: attenzione a chi è appena entrato)."""
    srv = servizi_base(st)
    nuovo = st.aggiungi_cliente("Ada Neri", telefono="+390000000061", consenso_marketing=True)
    st.apri_posizione(nuovo, srv["oro"], data="2026-06-10", capitale_iniziale_cents=500_000)
    st.aggiorna_cliente(nuovo, followup_attivo=False)
    vecchio, _ = cliente_contento(st, srv, nome="Ugo Blu", telefono="+390000000062")
    esito = motore.prepara_selezionati(st, [nuovo, vecchio], regole=REGOLE)
    motivi = {st.proposta(x)["cliente_id"]: st.proposta(x)["motivo"] for x in esito.create}  # type: ignore[index]
    assert motivi[nuovo].startswith("⚠ ATTENZIONE: cliente da soli 10 giorni")
    assert "non ha ancora pagato" in motivi[nuovo] and "follow-up spento" in motivi[nuovo]
    assert "ATTENZIONE" not in motivi[vecchio]


def test_r809_1_file_bloccato_non_riaperto(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    """R-809-1: «database is locked» chiude subito (None), senza una seconda apertura che
    raddoppierebbe l'attesa; si riapre solo per il journal rimasto («readonly»)."""
    from modules.crm import store as modulo
    db = tmp_path / ".gas_memory_crm.db"
    CRMStore(db).aggiungi_cliente("Marco Bianchi", telefono="+393331234567")
    aperture: List[str] = []
    vero = modulo.sqlite3.connect

    def finto(dove: Any, *a: Any, **kw: Any) -> Any:
        aperture.append(str(dove))
        if str(dove).endswith("mode=ro"):
            raise sqlite3.OperationalError("database is locked")
        return vero(dove, *a, **kw)

    monkeypatch.setattr(modulo.sqlite3, "connect", finto)
    assert modulo.identita_clienti(db) is None and len(aperture) == 1


def test_v4_ve381_modello_opus_dalla_fonte_unica() -> None:
    from brains import model_ids
    from modules.crm import scrittore
    assert scrittore.MODELLO_DEFAULT == model_ids.MODEL_CLAUDE_OPUS
    assert model_ids.e_modello_opus(model_ids.MODEL_CLAUDE_OPUS)
    assert not model_ids.e_modello_opus("claude-sonnet-5-5")


def test_nota_tolta_senza_doppi_spazi() -> None:
    """Nota minore #813: togliere la nota sul rischio in mezzo al testo non lascia spazi doppi."""
    from modules.crm import scrittore
    assert scrittore.pulisci("Ciao Mario! " + messaggi.NOTA_RISCHIO_DEFAULT + " Ne parliamo?") == \
        "Ciao Mario! Ne parliamo?"


def test_copia_cifrata_fuori_dal_mac(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    """Decisione dell'operatore 2026-11-19: copia giornaliera anche su iCloud Drive, SOLO
    cifrata; senza password nessuna copia esce; ripristino senza mai sovrascrivere."""
    from modules.crm import copia_cifrata
    from modules.crm import __main__ as cli
    import argparse
    db = tmp_path / ".gas_memory_crm.db"
    s = CRMStore(db)
    s.aggiungi_cliente("Marco Bianchi", telefono="+393331234567", email="marco@esempio.it")
    icloud = tmp_path / "icloud"
    monkeypatch.setenv("GAS_CRM_DB", str(db))
    monkeypatch.setenv("GAS_CRM_BACKUP_CIFRATO_DIR", str(icloud))
    # senza password: spenta, niente esce
    assert "GAS_CRM_BACKUP_PASSWORD" in (copia_cifrata.motivo_spenta() or "")
    assert cli.cmd_backup(argparse.Namespace(demo=False)) == 0
    assert not icloud.exists()
    monkeypatch.setenv("GAS_CRM_BACKUP_PASSWORD", "corta")
    assert copia_cifrata.motivo_spenta() is not None  # troppo corta: spenta
    monkeypatch.setenv("GAS_CRM_BACKUP_PASSWORD", "una-password-lunga-1")
    assert copia_cifrata.motivo_spenta() is None
    assert cli.cmd_backup(argparse.Namespace(demo=False)) == 0
    copie = sorted(icloud.glob("crm-*.gascrm"))
    assert len(copie) == 1
    grezzo = copie[0].read_bytes()
    assert grezzo.startswith(copia_cifrata.MAGIA)
    for in_chiaro in (b"Marco", b"Bianchi", b"3331234567", b"marco@esempio", b"SQLite format"):
        assert in_chiaro not in grezzo
    # ripristino: in un posto nuovo sì, sopra un DB esistente mai
    nuovo = tmp_path / "ripristinato.db"
    assert copia_cifrata.ripristina(copie[0], nuovo, "una-password-lunga-1") == nuovo
    assert CRMStore(nuovo).clienti()[0]["nome"] == "Marco Bianchi"
    with pytest.raises(ErroreCRM, match="esiste già"):
        copia_cifrata.ripristina(copie[0], db, "una-password-lunga-1")
    with pytest.raises(ErroreCRM, match="password sbagliata"):
        copia_cifrata.ripristina(copie[0], tmp_path / "altro.db", "password-sbagliata-123")
    assert not (tmp_path / "altro.db").exists()
    falso = tmp_path / "falso.gascrm"
    falso.write_bytes(b"non sono una copia")
    with pytest.raises(ErroreCRM, match="non è una copia cifrata"):
        copia_cifrata.ripristina(falso, tmp_path / "x.db", "una-password-lunga-1")
    # dalla riga di comando
    assert cli.cmd_ripristina(argparse.Namespace(file=str(copie[0]),
                                                 dest=str(tmp_path / "da_cli.db"))) == 0
    assert cli.cmd_ripristina(argparse.Namespace(file=str(copie[0]), dest=None)) == 1  # DB c'è già
    # tiene le ultime N copie
    for i in range(4):
        finta = tmp_path / f"crm-2026010{i}-000000.db"
        finta.write_bytes(db.read_bytes())
        copia_cifrata.copia_fuori(finta, keep=2)
    # le finte di gennaio ruotano tra loro; la copia di oggi fatta sopra è «nel futuro» per
    # loro e non si tocca (R-858-1)
    assert sorted(p.name for p in icloud.glob("crm-202601*.gascrm")) == [
        "crm-20260102.gascrm", "crm-20260103.gascrm"]


def test_r858_copie_cifrate_orologio_sbagliato(tmp_path: Path, monkeypatch: pytest.MonkeyPatch,
                                              caplog: pytest.LogCaptureFixture) -> None:
    """R-858-1: la copia cifrata appena fatta veniva cancellata se c'erano copie con una data
    più avanti (orologio del Mac andato nel futuro e poi corretto), e la dashboard diceva
    «copia OK» senza nessuna copia di oggi fuori dal Mac."""
    from modules.crm import copia_cifrata
    icloud = tmp_path / "icloud"
    icloud.mkdir()
    monkeypatch.setenv("GAS_CRM_BACKUP_CIFRATO_DIR", str(icloud))
    monkeypatch.setenv("GAS_CRM_BACKUP_PASSWORD", "una-password-lunga-1")
    db = tmp_path / "crm.db"
    CRMStore(db).aggiungi_cliente("Mario Rossi")
    for g in range(1, 31):  # 30 copie fatte con l'orologio nel 2030
        (icloud / f"crm-203001{g:02d}.gascrm").write_bytes(b"x")
    a_mano = icloud / "crm-prima-import.gascrm"
    a_mano.write_bytes(b"copia a mano")
    oggi = tmp_path / "crm-20261124-090000.db"
    oggi.write_bytes(db.read_bytes())
    with caplog.at_level("WARNING"):
        fuori, motivo = copia_cifrata.copia_fuori(oggi, keep=30)
    assert motivo is None and fuori is not None and fuori.exists()
    assert len(list(icloud.glob("crm-2030*.gascrm"))) == 30  # non si toccano
    assert a_mano.read_bytes() == b"copia a mano"
    assert "data nel futuro" in caplog.text
    # orologio tornato indietro di poco: la copia di oggi resta anche se non è l'ultima
    (icloud / "crm-20261125.gascrm").write_bytes(b"x")
    ieri = tmp_path / "crm-20261123-090000.db"
    ieri.write_bytes(db.read_bytes())
    fuori, motivo = copia_cifrata.copia_fuori(ieri, keep=1)
    assert motivo is None and fuori is not None and fuori.exists()


def test_r815_ripristino_sicuro_dopo_un_crash(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    """R-815-1: un DB va in crash a metà scrittura, l'operatore lo sposta ma il suo journal
    resta lì: il ripristino rifiuta invece di consegnare un DB rovinato. R-815-2: un DB che
    compare durante il ripristino non viene sovrascritto."""
    import subprocess
    import sys
    from modules.crm import copia_cifrata
    pw = "una-password-lunga-1"
    buono = tmp_path / "buono.db"
    CRMStore(buono).aggiungi_cliente("Anna Verdi", telefono="+393330000001")
    copia = tmp_path / "crm-20260101-000000.gascrm"
    copia.write_bytes(copia_cifrata.cifra(buono.read_bytes(), pw))
    # il DB di lavoro, con altri clienti, va in crash a metà scrittura
    db = tmp_path / ".gas_memory_crm.db"
    st = CRMStore(db)
    for i in range(50):
        st.aggiungi_cliente(f"Cliente {i}", telefono=f"+3933300{i:05d}")
    codice = ("import sqlite3, os; con = sqlite3.connect(%r); con.execute('PRAGMA cache_size=1'); "
              "con.execute('BEGIN IMMEDIATE'); "
              "con.execute(\"UPDATE crm_clienti SET nome = 'X' || hex(randomblob(4000))\"); "
              "os._exit(0)") % str(db)
    subprocess.run([sys.executable, "-c", codice], check=True)
    journal = tmp_path / ".gas_memory_crm.db-journal"
    assert journal.exists()
    db.rename(tmp_path / "rotto.db")  # l'operatore sposta il DB rovinato; il journal resta
    with pytest.raises(ErroreCRM, match="file di lavoro"):
        copia_cifrata.ripristina(copia, db, pw)
    assert not db.exists()
    journal.rename(tmp_path / "rotto.db-journal")  # spostato anche lui: ora si può
    copia_cifrata.ripristina(copia, db, pw)
    assert [c["nome"] for c in CRMStore(db).clienti()] == ["Anna Verdi"]
    # R-815-2: il DB nasce mentre si decifra (es. `serve` avviato nello stesso momento)
    dest = tmp_path / "nuovo.db"
    vero = copia_cifrata.decifra

    def decifra_e_intanto_nasce(blob: bytes, password: str) -> bytes:
        dest.write_bytes(b"DB creato nel frattempo")
        return vero(blob, password)

    monkeypatch.setattr(copia_cifrata, "decifra", decifra_e_intanto_nasce)
    with pytest.raises(ErroreCRM, match="comparso durante il ripristino"):
        copia_cifrata.ripristina(copia, dest, pw)
    assert dest.read_bytes() == b"DB creato nel frattempo"
    assert not list(tmp_path.glob("*.ripristino.tmp"))


def test_ve386_copie_cifrate_rifinite(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    """Note di bot e verifica esterna #386: password in forme Unicode diverse, una copia al
    giorno, niente .tmp lasciati, file leggibili solo dal proprietario, ripristino che toglie
    il file se il ricontrollo finale fallisce, ripiego senza collegamenti fisici."""
    import stat
    import time as _t
    import unicodedata
    from modules.crm import copia_cifrata
    # V-1 verifica: «Città» scritta in NFC (dal .env) o NFD (digitata altrove) è la stessa password
    nfc = unicodedata.normalize("NFC", "Città-della-pace-2026")
    nfd = unicodedata.normalize("NFD", nfc)
    assert nfc != nfd
    assert copia_cifrata.decifra(copia_cifrata.cifra(b"dati", nfc), nfd) == b"dati"
    db = tmp_path / ".gas_memory_crm.db"
    st = CRMStore(db)
    st.aggiungi_cliente("Anna Verdi", telefono="+393330000001")
    icloud = tmp_path / "icloud"
    monkeypatch.setenv("GAS_CRM_BACKUP_CIFRATO_DIR", str(icloud))
    monkeypatch.setenv("GAS_CRM_BACKUP_PASSWORD", "  una-password-lunga-1  ")
    # V-1 bot: due copie dello stesso giorno → UNA copia esterna (quella del giorno si rinnova)
    for ora in ("080000", "200000"):
        locale = tmp_path / f"crm-20261120-{ora}.db"
        locale.write_bytes(db.read_bytes())
        fuori, motivo = copia_cifrata.copia_fuori(locale)
        assert motivo is None and fuori is not None and fuori.name == "crm-20261120.gascrm"
    assert [f.name for f in icloud.glob("*.gascrm")] == ["crm-20261120.gascrm"]
    # V-4 verifica: solo il proprietario legge (copia esterna e copia locale)
    assert stat.S_IMODE(fuori.stat().st_mode) == 0o600
    locale_vera = st.backup(tmp_path / "locali")
    assert locale_vera is not None and stat.S_IMODE(locale_vera.stat().st_mode) == 0o600
    # V-3: una copia che fallisce non lascia .tmp; i .tmp vecchi di copie interrotte spariscono
    vecchio = icloud / "crm-20261101.gascrm.tmp"
    vecchio.write_bytes(b"resto cifrato")
    os.utime(vecchio, (_t.time() - 7200, _t.time() - 7200))
    vero_replace = os.replace

    def replace_rotto(a: Any, b: Any) -> None:
        raise OSError("disco pieno")

    monkeypatch.setattr(copia_cifrata.os, "replace", replace_rotto)
    fuori2, motivo2 = copia_cifrata.copia_fuori(tmp_path / "crm-20261120-080000.db")
    monkeypatch.setattr(copia_cifrata.os, "replace", vero_replace)
    assert fuori2 is None and "errore durante la copia cifrata" in (motivo2 or "")
    assert not list(icloud.glob("*.tmp"))
    # ripristino: file 0600; senza collegamenti fisici il ripiego crea il file in modo esclusivo
    pw = "una-password-lunga-1"
    rip = copia_cifrata.ripristina(fuori, tmp_path / "ripristinato.db", pw)
    assert stat.S_IMODE(rip.stat().st_mode) == 0o600
    vero_link = os.link

    def link_assente(a: Any, b: Any) -> None:
        raise OSError(1, "collegamenti fisici non supportati")

    monkeypatch.setattr(copia_cifrata.os, "link", link_assente)
    rip2 = copia_cifrata.ripristina(fuori, tmp_path / "senza_link.db", pw)
    assert stat.S_IMODE(rip2.stat().st_mode) == 0o600
    assert CRMStore(rip2).clienti()[0]["nome"] == "Anna Verdi"
    monkeypatch.setattr(copia_cifrata.os, "link", vero_link)
    # V-2 verifica: se il ricontrollo finale fallisce, il file creato da questo ripristino sparisce
    esiti = iter([True, False])
    monkeypatch.setattr(copia_cifrata, "_integro", lambda _p: next(esiti))
    with pytest.raises(ErroreCRM, match="l'ho tolto"):
        copia_cifrata.ripristina(fuori, tmp_path / "rovinato.db", pw)
    assert not (tmp_path / "rovinato.db").exists()
    assert not list(tmp_path.glob("*.ripristino.tmp"))


def test_r817_1_due_copie_dello_stesso_giorno_in_parallelo(tmp_path: Path,
                                                         monkeypatch: pytest.MonkeyPatch) -> None:
    """R-817-1: guardiano e `backup` a mano nello stesso istante, stesso giorno: ognuno scrive
    il SUO temporaneo, e la copia del giorno resta decifrabile."""
    import threading
    from modules.crm import copia_cifrata
    db = tmp_path / ".gas_memory_crm.db"
    CRMStore(db).aggiungi_cliente("Anna Verdi", telefono="+393330000001")
    icloud = tmp_path / "icloud"
    monkeypatch.setenv("GAS_CRM_BACKUP_CIFRATO_DIR", str(icloud))
    monkeypatch.setenv("GAS_CRM_BACKUP_PASSWORD", "una-password-lunga-1")
    copie = []
    for ora in ("080000", "080001"):
        c = tmp_path / f"crm-20261120-{ora}.db"
        c.write_bytes(db.read_bytes())
        copie.append(c)
    tutti_e_due = threading.Barrier(2, timeout=10)
    usati: List[Path] = []
    vero = copia_cifrata._scrivi_privato

    def scrivi_insieme(percorso: Path, dati: bytes, esclusivo: bool = False) -> None:
        if percorso.name.endswith("tmp") and percorso.parent == icloud:
            usati.append(percorso)
            tutti_e_due.wait()  # le due copie scrivono nello stesso momento
        vero(percorso, dati, esclusivo)

    monkeypatch.setattr(copia_cifrata, "_scrivi_privato", scrivi_insieme)
    esiti: List[Any] = []
    fili = [threading.Thread(target=lambda c=c: esiti.append(copia_cifrata.copia_fuori(c)))
            for c in copie]
    for f in fili:
        f.start()
    for f in fili:
        f.join()
    assert len(usati) == 2 and usati[0] != usati[1]
    assert all(fuori is not None for fuori, _ in esiti)
    giorno = icloud / "crm-20261120.gascrm"
    assert copia_cifrata.decifra(giorno.read_bytes(), "una-password-lunga-1").startswith(b"SQLite format")
    assert not list(icloud.glob("*tmp"))


def test_ve386b_ripristino_con_disco_pieno_non_lascia_dati_in_chiaro(
        tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    """V-1 verifica esterna #386 (2° giro): disco pieno mentre si scrive il temporaneo in
    chiaro → nessun file con dati parziali dei clienti resta; V-2: un collegamento pendente
    al posto di dest dà «esiste già»."""
    import errno
    from modules.crm import copia_cifrata
    pw = "una-password-lunga-1"
    db = tmp_path / "buono.db"
    CRMStore(db).aggiungi_cliente("Anna Verdi", telefono="+393330000001")
    copia = tmp_path / "crm-20261120.gascrm"
    copia.write_bytes(copia_cifrata.cifra(db.read_bytes(), pw))
    vero = copia_cifrata._scrivi_privato

    def disco_pieno(percorso: Path, dati: bytes, esclusivo: bool = False) -> None:
        vero(percorso, dati[: len(dati) // 2], esclusivo)  # metà scritta, poi pieno
        raise OSError(errno.ENOSPC, "No space left on device")

    monkeypatch.setattr(copia_cifrata, "_scrivi_privato", disco_pieno)
    with pytest.raises(OSError):
        copia_cifrata.ripristina(copia, tmp_path / "nuovo.db", pw)
    assert not list(tmp_path.glob("*.ripristino.tmp")) and not (tmp_path / "nuovo.db").exists()
    monkeypatch.setattr(copia_cifrata, "_scrivi_privato", vero)
    pendente = tmp_path / "pendente.db"
    pendente.symlink_to(tmp_path / "non_esiste")
    with pytest.raises(ErroreCRM, match="esiste già"):
        copia_cifrata.ripristina(copia, pendente, pw)


def test_v1_bot386_copia_esterna_visibile(st: CRMStore, tmp_path: Path,
                                         monkeypatch: pytest.MonkeyPatch) -> None:
    """V-1 bot #386 (MEDIA): una copia esterna che fallisce non resta nascosta nel log. Prova
    vera di scrittura all'avvio, esito dell'ultima copia in /api/stato, avviso all'operatore
    (Telegram, senza dati dei clienti); V-2: ripristino con la password vecchia; V-4: segnaposto
    «.icloud» spiegato."""
    from modules.crm import copia_cifrata
    pw = "una-password-lunga-1"
    buona = tmp_path / "icloud"
    monkeypatch.setenv("GAS_CRM_BACKUP_PASSWORD", pw)
    monkeypatch.setenv("GAS_CRM_BACKUP_CIFRATO_DIR", str(buona))
    assert copia_cifrata.prova_scrittura() is None
    assert buona.is_dir() and not list(buona.iterdir())  # la prova non lascia file
    finta = tmp_path / "non_una_cartella"
    finta.write_bytes(b"sono un file")
    monkeypatch.setenv("GAS_CRM_BACKUP_CIFRATO_DIR", str(finta))
    assert "non si può scrivere" in (copia_cifrata.prova_scrittura() or "")
    # esito nel server: fallita → ok False, motivo, avviso senza nomi; riuscita → ok True
    st.aggiungi_cliente("Marco Bianchi", telefono="+393331234567")
    avvisi: List[str] = []
    stato = server.Stato(st, TOKEN, regole=REGOLE, avvisa=lambda t: (avvisi.append(t) or (True, "")))
    assert stato.copia_esterna["spenta"] is False and stato.copia_esterna["ok"] is None
    copia = st.backup(tmp_path / "locali")
    assert copia is not None
    server._copia_esterna(stato, copia)
    assert stato.copia_esterna["ok"] is False and stato.copia_esterna["motivo"]
    assert len(avvisi) == 1 and "NON è riuscita" in avvisi[0] and "Marco" not in avvisi[0]
    monkeypatch.setenv("GAS_CRM_BACKUP_CIFRATO_DIR", str(buona))
    server._copia_esterna(stato, copia)
    assert stato.copia_esterna["ok"] is True and stato.copia_esterna["quando"]
    assert len(avvisi) == 1  # nessun avviso quando riesce
    # spenta (senza password): niente avviso, segnata come spenta
    monkeypatch.delenv("GAS_CRM_BACKUP_PASSWORD")
    server._copia_esterna(stato, copia)
    assert stato.copia_esterna["spenta"] is True and stato.copia_esterna["ok"] is None
    assert len(avvisi) == 1
    # V-4: segnaposto di iCloud non scaricato
    segnaposto = tmp_path / ".crm-20261120.gascrm.icloud"
    segnaposto.write_bytes(b"bplist00")
    with pytest.raises(ErroreCRM, match="ancora solo su iCloud"):
        copia_cifrata.ripristina(segnaposto, tmp_path / "x.db", pw)


def test_v1_bot386_esito_in_api_stato(avviato) -> None:
    stato, c, _ = avviato
    assert c.post("/api/login", {"token": TOKEN})[0] == 200
    corpo = c.get("/api/stato")[2]
    assert corpo["server"]["copia_esterna"] == stato.copia_esterna


def test_v2_bot386_ripristino_con_la_password_di_prima(tmp_path: Path,
                                                    monkeypatch: pytest.MonkeyPatch) -> None:
    import argparse
    import getpass
    from modules.crm import copia_cifrata
    from modules.crm import __main__ as cli
    db = tmp_path / "vecchio.db"
    CRMStore(db).aggiungi_cliente("Anna Verdi", telefono="+393330000001")
    copia = tmp_path / "crm-20261101.gascrm"
    copia.write_bytes(copia_cifrata.cifra(db.read_bytes(), "password-di-prima-1"))
    monkeypatch.setenv("GAS_CRM_BACKUP_PASSWORD", "password-di-adesso-2")
    monkeypatch.setattr(sys.stdin, "isatty", lambda: True)
    monkeypatch.setattr(getpass, "getpass", lambda _p="": "password-di-prima-1")
    assert cli.cmd_ripristina(argparse.Namespace(file=str(copia), dest=str(tmp_path / "r.db"))) == 0
    assert CRMStore(tmp_path / "r.db").clienti()[0]["nome"] == "Anna Verdi"


def test_ve386c_note_del_terzo_giro(st: CRMStore, tmp_path: Path,
                                   monkeypatch: pytest.MonkeyPatch) -> None:
    """Note di bot e verifica esterna su #386 (3° giro): disco non collegato, copia locale
    rovinata, temporaneo del ripristino unico ed esclusivo, file di lavoro come collegamento
    pendente, prove interrotte ripulite, indicatore se fallisce la copia locale, prova
    all'avvio con un tempo massimo (R-820-1)."""
    import threading
    import time as _t
    from modules.crm import copia_cifrata
    pw = "una-password-lunga-1"
    monkeypatch.setenv("GAS_CRM_BACKUP_PASSWORD", pw)
    # disco esterno non collegato: niente cartella creata sul Mac, nessuna copia «riuscita»
    smontato = tmp_path / "Volumes" / "Disco" / "copie"
    monkeypatch.setenv("GAS_CRM_BACKUP_CIFRATO_DIR", str(smontato))
    assert "non c'è: creala, o collega il disco" in (copia_cifrata.prova_scrittura() or "")
    st.aggiungi_cliente("Anna Verdi", telefono="+393330000001")
    buona = st.backup(tmp_path / "locali")
    assert buona is not None
    fuori, motivo = copia_cifrata.copia_fuori(buona)
    assert fuori is None and "non c'è: creala, o collega il disco" in (motivo or "")
    assert not smontato.exists()
    assert copia_cifrata.esito_all_avvio().startswith("NON FUNZIONA")
    # copia locale rovinata: la copia buona del giorno resta
    icloud = tmp_path / "icloud"
    monkeypatch.setenv("GAS_CRM_BACKUP_CIFRATO_DIR", str(icloud))
    giorno, _ = copia_cifrata.copia_fuori(buona)
    assert giorno is not None
    prima = giorno.read_bytes()
    rotta = tmp_path / (buona.stem[:12] + "-235959.db")
    rotta.write_bytes(b"non sono un database")
    fuori, motivo = copia_cifrata.copia_fuori(rotta)
    assert fuori is None and "non è integra" in (motivo or "") and giorno.read_bytes() == prima
    # prove di scrittura interrotte (processo ucciso) ripulite alla copia dopo
    vecchia_prova = icloud / ".prova-1-2.tmp"
    vecchia_prova.write_bytes(b"x")
    os.utime(vecchia_prova, (_t.time() - 7200, _t.time() - 7200))
    copia_cifrata.copia_fuori(buona)
    assert not vecchia_prova.exists()
    assert copia_cifrata.esito_all_avvio().startswith("ATTIVA")
    # ripristino: un collegamento simbolico al posto del temporaneo non viene seguito
    vittima = tmp_path / "vittima.txt"
    vittima.write_text("intatto")
    dest = tmp_path / "nuovo.db"
    previsto = dest.with_name(f"{dest.name}.{os.getpid()}-{threading.get_ident()}.ripristino.tmp")
    previsto.symlink_to(vittima)
    with pytest.raises(ErroreCRM, match="file .* accanto alla destinazione"):
        copia_cifrata.ripristina(giorno, dest, pw)
    assert vittima.read_text() == "intatto" and previsto.is_symlink() and not dest.exists()
    previsto.unlink()
    # file di lavoro come collegamento pendente: rifiutato
    pendente = tmp_path / "altro.db-journal"
    pendente.symlink_to(tmp_path / "manca")
    with pytest.raises(ErroreCRM, match="file di lavoro"):
        copia_cifrata.ripristina(giorno, tmp_path / "altro.db", pw)
    # R-820-1: una cartella che non risponde non blocca l'avvio
    monkeypatch.setattr(copia_cifrata, "prova_scrittura", lambda: _t.sleep(2) or None)
    inizio = _t.monotonic()
    assert copia_cifrata.esito_all_avvio(attesa_s=0.2).startswith("NON VERIFICATA")
    assert _t.monotonic() - inizio < 1.5


def test_v2_bot386c_copia_locale_fallita_si_vede(st: CRMStore, monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setenv("GAS_CRM_BACKUP_PASSWORD", "una-password-lunga-1")
    monkeypatch.setenv("GAS_CRM_BACKUP_CIFRATO_DIR", "/tmp")
    avvisi: List[str] = []
    stato = server.Stato(st, TOKEN, regole=REGOLE, avvisa=lambda t: (avvisi.append(t) or (True, "")))
    stato.copia_esterna = {"spenta": False, "motivo": None, "ok": True, "quando": "ieri"}
    monkeypatch.setattr(st, "backup", lambda *a, **kw: None)
    server._copia_giornaliera(stato)
    assert stato.copia_esterna["ok"] is False and "sul Mac non è riuscita" in stato.copia_esterna["motivo"]
    assert len(avvisi) == 1


def test_r821_1_copia_locale_fallita_in_rosso_anche_a_copia_spenta(
        st: CRMStore, monkeypatch: pytest.MonkeyPatch) -> None:
    """R-821-1: con la copia esterna spenta (senza password) una copia LOCALE fallita è
    comunque rossa e avvisa l'operatore."""
    monkeypatch.delenv("GAS_CRM_BACKUP_PASSWORD", raising=False)
    avvisi: List[str] = []
    stato = server.Stato(st, TOKEN, regole=REGOLE, avvisa=lambda t: (avvisi.append(t) or (True, "")))
    assert stato.copia_esterna["spenta"] is True
    monkeypatch.setattr(st, "backup", lambda *a, **kw: None)
    server._copia_giornaliera(stato)
    assert stato.copia_esterna["ok"] is False and stato.copia_esterna["spenta"] is False
    assert "sul Mac non è riuscita" in stato.copia_esterna["motivo"] and len(avvisi) == 1


def test_r821_disco_esterno_staccato_con_punto_di_mount_vuoto(
        tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    """Rischio del revisore #821: /Volumes/Disco resta come cartella vuota a disco staccato:
    la copia non deve finire sul disco del Mac."""
    from modules.crm import copia_cifrata
    volumi = tmp_path / "Volumes"
    (volumi / "Disco").mkdir(parents=True)  # cartella rimasta, ma non è un mount
    monkeypatch.setattr(copia_cifrata, "VOLUMI", volumi)
    monkeypatch.setenv("GAS_CRM_BACKUP_PASSWORD", "una-password-lunga-1")
    monkeypatch.setenv("GAS_CRM_BACKUP_CIFRATO_DIR", str(volumi / "Disco" / "copie"))
    assert "non è collegato" in (copia_cifrata.prova_scrittura() or "")
    assert not (volumi / "Disco" / "copie").exists()
    monkeypatch.setattr(copia_cifrata.os.path, "ismount", lambda p: True)  # disco collegato
    assert copia_cifrata.prova_scrittura() is None


def test_v1_bot387_permesso_negato_non_rompe_la_copia(st: CRMStore, tmp_path: Path,
                                                     monkeypatch: pytest.MonkeyPatch) -> None:
    """V-1 bot #387 (MEDIA): un permesso negato sulla cartella che contiene le copie non fa
    sollevare `copia_fuori` (il thread non muore, l'indicatore diventa rosso) e all'avvio non
    dice «ATTIVA». V-2: `_integro` non crea file. Nota #822: collegamento simbolico verso un
    disco staccato riconosciuto."""
    from modules.crm import copia_cifrata
    monkeypatch.setenv("GAS_CRM_BACKUP_PASSWORD", "una-password-lunga-1")
    chiusa = tmp_path / "chiusa"
    monkeypatch.setenv("GAS_CRM_BACKUP_CIFRATO_DIR", str(chiusa / "copie"))
    vero_is_dir = Path.is_dir

    def is_dir_negato(self: Path) -> bool:
        if self == chiusa:
            raise PermissionError(13, "Permission denied")
        return vero_is_dir(self)

    monkeypatch.setattr(Path, "is_dir", is_dir_negato)
    st.aggiungi_cliente("Anna Verdi", telefono="+393330000001")
    copia = st.backup(tmp_path / "locali")
    assert copia is not None
    fuori, motivo = copia_cifrata.copia_fuori(copia)  # non solleva
    assert fuori is None and "non è accessibile" in (motivo or "")
    assert copia_cifrata.esito_all_avvio().startswith("NON FUNZIONA")
    stato = server.Stato(st, TOKEN, regole=REGOLE)
    server._copia_esterna(stato, copia)
    assert stato.copia_esterna["ok"] is False
    monkeypatch.setattr(Path, "is_dir", vero_is_dir)
    # una prova che solleva per un motivo qualsiasi non diventa «ATTIVA»
    def prova_rotta() -> None:
        raise RuntimeError("imprevisto")

    monkeypatch.setattr(copia_cifrata, "prova_scrittura", prova_rotta)
    assert copia_cifrata.esito_all_avvio().startswith("NON FUNZIONA")
    # V-2: il controllo di integrità non crea un file vuoto
    assente = tmp_path / "non_esiste.db"
    assert copia_cifrata._integro(assente) is False and not assente.exists()
    # nota #822: un collegamento simbolico che porta su un disco staccato
    monkeypatch.undo()
    volumi = tmp_path / "Volumes"
    (volumi / "Disco").mkdir(parents=True)
    scorciatoia = tmp_path / "Backup"
    scorciatoia.symlink_to(volumi / "Disco")
    monkeypatch.setattr(copia_cifrata, "VOLUMI", volumi)
    monkeypatch.setenv("GAS_CRM_BACKUP_PASSWORD", "una-password-lunga-1")
    monkeypatch.setenv("GAS_CRM_BACKUP_CIFRATO_DIR", str(scorciatoia / "copie"))
    assert "non è collegato" in (copia_cifrata.prova_scrittura() or "")


def test_v1_bot387b_ripristino_interrotto_non_resta_in_chiaro(
        st: CRMStore, tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    """V-1 bot #387 (d809f5f1): il temporaneo IN CHIARO di un ripristino ucciso a metà viene
    tolto al ripristino successivo; mai quello di un processo vivo né un collegamento
    simbolico. V-2: motivo giusto anche a copia esterna spenta (verifica esterna #387)."""
    from modules.crm import copia_cifrata
    monkeypatch.setenv("GAS_CRM_BACKUP_PASSWORD", "una-password-lunga-1")
    monkeypatch.setenv("GAS_CRM_BACKUP_CIFRATO_DIR", str(tmp_path / "copie"))
    st.aggiungi_cliente("Anna Verdi", telefono="+393330000001")
    fuori, _ = copia_cifrata.copia_fuori(st.backup(tmp_path / "locali"))
    assert fuori is not None
    dest = tmp_path / "ripristinato.db"
    morto = dest.with_name(f"{dest.name}.999999999-1.ripristino.tmp")
    morto.write_bytes(b"dati in chiaro di un ripristino interrotto")
    vivo = dest.with_name(f"{dest.name}.{os.getppid()}-1.ripristino.tmp")
    vivo.write_bytes(b"ripristino in corso in un altro processo")
    vittima = tmp_path / "vittima.txt"
    vittima.write_text("da non toccare")
    link = dest.with_name(f"{dest.name}.999999998-1.ripristino.tmp")
    link.symlink_to(vittima)
    altro = tmp_path / "altro.db.999999997-1.ripristino.tmp"  # di un'altra destinazione
    altro.write_bytes(b"x")
    # R-824-1/2: PID fuori misura o con cifre non ASCII: non solleva e il file non si tocca
    enorme = dest.with_name(f"{dest.name}.99999999999-1.ripristino.tmp")
    enorme.write_bytes(b"x")
    # R-825-1: nove «٩» = PID 999999999, morto: senza il filtro ASCII verrebbe tolto
    arabo = dest.with_name(f"{dest.name}.{chr(0x669) * 9}-1.ripristino.tmp")
    arabo.write_bytes(b"x")
    assert copia_cifrata.ripristina(fuori, dest, "una-password-lunga-1") == dest
    assert not morto.exists()
    assert vivo.exists() and link.is_symlink() and vittima.read_text() == "da non toccare"
    assert altro.exists() and enorme.exists() and arabo.exists()
    # V-1 bot #388 (7cd7a2f0): dopo un riavvio il PID può essere di un processo vivo (anche
    # di questo): un resto più vecchio di un'ora si toglie lo stesso; uno recente no
    vecchio_vivo = dest.with_name(f"{dest.name}.{os.getppid()}-2.ripristino.tmp")
    vecchio_mio = dest.with_name(f"{dest.name}.{os.getpid()}-2.ripristino.tmp")
    for f in (vecchio_vivo, vecchio_mio):
        f.write_bytes(b"dati in chiaro di prima del riavvio")
        os.utime(f, (time.time() - 2 * copia_cifrata.TMP_VECCHIO_S,) * 2)
    os.unlink(dest)
    assert copia_cifrata.ripristina(fuori, dest, "una-password-lunga-1") == dest
    assert not vecchio_vivo.exists() and not vecchio_mio.exists() and vivo.exists()
    # V-2 bot #388: ripristino ucciso fra os.link e la cancellazione del temporaneo: `dest`
    # esiste, il nuovo ripristino si ferma su «esiste già» ma il temporaneo in chiaro sparisce
    resto_link = dest.with_name(f"{dest.name}.999999996-1.ripristino.tmp")
    os.link(dest, resto_link)
    with pytest.raises(ErroreCRM, match="esiste già"):
        copia_cifrata.ripristina(fuori, dest, "una-password-lunga-1")
    assert not resto_link.exists() and dest.exists()
    assert copia_cifrata._processo_vivo(2 ** 40) is True  # OverflowError: nel dubbio vivo
    # V-2 verifica esterna #387: a copia esterna spenta il motivo non parla di «fuori dal Mac»
    monkeypatch.delenv("GAS_CRM_BACKUP_PASSWORD")
    stato = server.Stato(st, TOKEN, regole=REGOLE)
    monkeypatch.setattr(st, "backup", lambda *a, **kw: None)
    avvisi: List[str] = []
    stato.avvisa = lambda t: (avvisi.append(t) or (True, ""))
    server._copia_giornaliera(stato)
    assert "è spenta" in stato.copia_esterna["motivo"]
    assert "nemmeno" not in stato.copia_esterna["motivo"]
    assert len(avvisi) == 1 and "iCloud" not in avvisi[0]
    assert avvisi[0].lower().count("non è riuscita") == 1


def test_r825_2_cartella_non_valida_o_icloud_negato_il_crm_parte(
        st: CRMStore, tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    """R-825-2: «~utente» inesistente in GAS_CRM_BACKUP_CIFRATO_DIR, o iCloud Drive che
    macOS non lascia leggere: il CRM parte e la copia si vede in rosso (non «spenta»)."""
    from modules.crm import copia_cifrata
    monkeypatch.setenv("GAS_CRM_BACKUP_PASSWORD", "una-password-lunga-1")
    monkeypatch.setenv("GAS_CRM_BACKUP_CIFRATO_DIR", "~utente_che_non_esiste_r825/copie")
    stato = server.Stato(st, TOKEN, regole=REGOLE)  # prima: RuntimeError
    assert stato.copia_esterna["spenta"] is False
    assert copia_cifrata.esito_all_avvio().startswith("NON FUNZIONA")
    # R-826-1: a un solo componente (manca la «/») o relativo: mai dentro la cartella di lavoro
    lavoro = tmp_path / "lavoro"
    lavoro.mkdir()
    monkeypatch.chdir(lavoro)
    for valore in ("~x_inesistente_r826", "copie"):
        monkeypatch.setenv("GAS_CRM_BACKUP_CIFRATO_DIR", valore)
        esito = copia_cifrata.esito_all_avvio()
        assert esito.startswith("NON FUNZIONA") and "percorso completo" in esito
        fuori, motivo = copia_cifrata.copia_fuori(st.backup(tmp_path / "locali"))
        assert fuori is None and "percorso completo" in (motivo or "")
    assert list(lavoro.iterdir()) == []
    # R-826-2: copia esterna ATTIVA e copia sul Mac fallita: avviso senza «iCloud» fisso né
    # «non è riuscita» ripetuto
    monkeypatch.setenv("GAS_CRM_BACKUP_CIFRATO_DIR", str(tmp_path / "copie"))
    avvisi: List[str] = []
    stato = server.Stato(st, TOKEN, regole=REGOLE, avvisa=lambda t: (avvisi.append(t) or (True, "")))
    with monkeypatch.context() as m:
        m.setattr(st, "backup", lambda *a, **kw: None)
        server._copia_giornaliera(stato)
    assert len(avvisi) == 1 and "iCloud" not in avvisi[0]
    assert avvisi[0].lower().count("non è riuscita") == 1 and "nemmeno" in avvisi[0]
    monkeypatch.delenv("GAS_CRM_BACKUP_CIFRATO_DIR")
    vero_is_dir = Path.is_dir

    def is_dir_negato(self: Path) -> bool:
        if self == copia_cifrata.ICLOUD_DRIVE:
            raise PermissionError(1, "Operation not permitted")
        return vero_is_dir(self)

    monkeypatch.setattr(Path, "is_dir", is_dir_negato)
    assert copia_cifrata.cartella() == copia_cifrata.ICLOUD_DRIVE / copia_cifrata.NOME_CARTELLA
    assert copia_cifrata.motivo_spenta() is None
    esito = copia_cifrata.esito_all_avvio()
    # V-1 bot #388: il motivo dice che è iCloud Drive a non essere leggibile e cosa fare
    assert esito.startswith("NON FUNZIONA") and "iCloud Drive non è leggibile" in esito
    assert "GAS_CRM_BACKUP_CIFRATO_DIR" in esito
    monkeypatch.setattr(Path, "is_dir", vero_is_dir)
    # R-828-1: macOS lascia leggere iCloud Drive ma ne nega la scrittura: stesso consiglio,
    # all'avvio e nella copia. R-828-2: non suggerisce la variabile se è già impostata
    finto_icloud = tmp_path / "icloud"
    finto_icloud.mkdir()
    monkeypatch.setattr(copia_cifrata, "ICLOUD_DRIVE", finto_icloud)
    vero_mkdir = Path.mkdir

    def mkdir_negato(self: Path, *a: Any, **kw: Any) -> None:
        if finto_icloud in self.parents:
            raise PermissionError(1, "Operation not permitted")
        vero_mkdir(self, *a, **kw)

    monkeypatch.setattr(Path, "mkdir", mkdir_negato)
    esito = copia_cifrata.esito_all_avvio()
    assert esito.startswith("NON FUNZIONA") and "iCloud Drive non è leggibile" in esito
    assert "oppure imposta GAS_CRM_BACKUP_CIFRATO_DIR" in esito
    fuori, motivo = copia_cifrata.copia_fuori(st.backup(tmp_path / "locali_icloud"))
    assert fuori is None and "iCloud Drive non è leggibile" in (motivo or "")
    monkeypatch.setenv("GAS_CRM_BACKUP_CIFRATO_DIR", str(finto_icloud / "copie"))
    motivo = copia_cifrata.prova_scrittura() or ""
    assert "iCloud Drive non è leggibile" in motivo and "oppure imposta" not in motivo
    # V-3 bot #388 (R-829-1): un errore diverso dal permesso negato (disco pieno) non dà il
    # consiglio sui permessi, né nella copia né da solo
    import errno

    def mkdir_pieno(self: Path, *a: Any, **kw: Any) -> None:
        if finto_icloud in self.parents:
            raise OSError(errno.ENOSPC, "No space left on device")
        vero_mkdir(self, *a, **kw)

    monkeypatch.setattr(Path, "mkdir", mkdir_pieno)
    fuori, motivo = copia_cifrata.copia_fuori(st.backup(tmp_path / "locali_pieno"))
    assert fuori is None and "iCloud Drive non è leggibile" not in (motivo or "")
    assert "errore durante la copia cifrata" in (motivo or "")
    assert copia_cifrata._consiglio_icloud(finto_icloud / "x", OSError(errno.ENOSPC, "x")) is None
    # V-2 bot #388: collegamento simbolico verso iCloud Drive e maiuscole diverse riconosciuti
    scorciatoia = tmp_path / "scorciatoia"
    scorciatoia.symlink_to(finto_icloud)
    negato = PermissionError(1, "Operation not permitted")
    assert copia_cifrata._consiglio_icloud(scorciatoia / "copie", negato)
    assert copia_cifrata._consiglio_icloud(Path(str(finto_icloud).upper()) / "copie", negato)
    assert copia_cifrata._consiglio_icloud(tmp_path / "altrove", negato) is None
    monkeypatch.setattr(Path, "mkdir", vero_mkdir)
    monkeypatch.delenv("GAS_CRM_BACKUP_CIFRATO_DIR")
    monkeypatch.setattr(Path, "is_dir", is_dir_negato)
    stato = server.Stato(st, TOKEN, regole=REGOLE)
    copia = st.backup()
    assert copia is not None
    server._copia_esterna(stato, copia)
    assert stato.copia_esterna["ok"] is False and stato.copia_esterna["spenta"] is False


def test_note_minori_388(st: CRMStore, tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    """Note minori su #388 (71137d27): R-830-1 (resto di prima dell'ultimo avvio tolto anche
    se il PID è di nuovo vivo), V-2 verifica esterna (sorgente che non c'è: messaggio che dice
    cosa controllare), V-3 bot (avviso senza «non riuscita» doppio)."""
    from modules.crm import copia_cifrata
    avvio_vero = copia_cifrata._avvio_sistema
    monkeypatch.setenv("GAS_CRM_BACKUP_PASSWORD", "una-password-lunga-1")
    monkeypatch.setenv("GAS_CRM_BACKUP_CIFRATO_DIR", str(tmp_path / "copie"))
    st.aggiungi_cliente("Anna Verdi", telefono="+393330000001")
    fuori, _ = copia_cifrata.copia_fuori(st.backup(tmp_path / "locali"))
    assert fuori is not None
    dest = tmp_path / "ripristinato.db"
    # R-830-1: PID vivo (il padre), file di 10 minuti fa, sistema avviato 5 minuti fa
    prima = dest.with_name(f"{dest.name}.{os.getppid()}-3.ripristino.tmp")
    prima.write_bytes(b"dati in chiaro di prima del riavvio")
    os.utime(prima, (time.time() - 600,) * 2)
    dopo = dest.with_name(f"{dest.name}.{os.getppid()}-4.ripristino.tmp")
    dopo.write_bytes(b"ripristino in corso dopo l'avvio")
    # R-834-2b: dentro il margine di 60 s prima dell'avvio il resto resta
    margine = dest.with_name(f"{dest.name}.{os.getppid()}-6.ripristino.tmp")
    margine.write_bytes(b"x")
    avvio_finto = time.time() - 300
    os.utime(margine, (avvio_finto - 30,) * 2)
    monkeypatch.setattr(copia_cifrata, "_avvio_sistema", lambda: avvio_finto)
    assert copia_cifrata.ripristina(fuori, dest, "una-password-lunga-1") == dest
    assert not prima.exists() and dopo.exists() and margine.exists()
    # ora di avvio sconosciuta: si decide come prima (PID vivo e file recente → resta)
    os.unlink(dest)
    ignoto = dest.with_name(f"{dest.name}.{os.getppid()}-5.ripristino.tmp")
    ignoto.write_bytes(b"x")
    os.utime(ignoto, (time.time() - 600,) * 2)
    monkeypatch.setattr(copia_cifrata, "_avvio_sistema", lambda: None)
    assert copia_cifrata.ripristina(fuori, dest, "una-password-lunga-1") == dest
    assert ignoto.exists()
    # lettura dell'ora di avvio di macOS e di questo sistema
    assert copia_cifrata._leggi_boottime(
        "{ sec = 1732000000, usec = 123456 } Wed Nov 20 10:00:00 2026") == 1732000000.0
    assert copia_cifrata._leggi_boottime("{ usec = 5, sec = 7 }") is None
    assert copia_cifrata._leggi_boottime("") is None
    monkeypatch.setattr(copia_cifrata, "_avvio_sistema", avvio_vero)
    # R-834-1: la lettura vera dell'ora di avvio. Su Linux /proc/stat c'è sempre
    avvio = copia_cifrata._avvio_sistema()
    if Path("/proc/stat").exists():
        assert avvio is not None and 0 < avvio <= time.time()
    # ramo di macOS: /proc/stat che non si apre e un sysctl finto (percorso completo)
    def proc_assente(*a: Any, **kw: Any) -> Any:
        raise FileNotFoundError(2, "No such file or directory")

    chiamate: List[List[str]] = []

    def sysctl_finto(argomenti: List[str], **kw: Any) -> Any:
        # R-835-1: anche gli argomenti con nome (uscita catturata come testo, tempo massimo)
        assert kw.get("capture_output") and kw.get("text") and kw.get("timeout") == 2
        chiamate.append(argomenti)
        return copia_cifrata.subprocess.CompletedProcess(
            argomenti, 0, stdout="{ sec = 1732000000, usec = 5 } Wed Nov 20 10:00:00 2026\n")

    with monkeypatch.context() as m:
        m.setattr(copia_cifrata, "open", proc_assente, raising=False)
        m.setattr(copia_cifrata.subprocess, "run", sysctl_finto)
        assert copia_cifrata._avvio_sistema() == 1732000000.0
        assert chiamate == [["/usr/sbin/sysctl", "-n", "kern.boottime"]]

        # nota #834: un'ora di avvio nel futuro non vale
        def sysctl_futuro(argomenti: List[str], **kw: Any) -> Any:
            return copia_cifrata.subprocess.CompletedProcess(
                argomenti, 0, stdout=f"{{ sec = {int(time.time()) + 3600}, usec = 0 }}")

        m.setattr(copia_cifrata.subprocess, "run", sysctl_futuro)
        assert copia_cifrata._avvio_sistema() is None
    # V-2 verifica esterna: sorgente che non c'è
    with pytest.raises(ErroreCRM, match="non riesco a leggere"):
        copia_cifrata.ripristina(tmp_path / "non_esiste.gascrm", tmp_path / "x.db",
                                 "una-password-lunga-1")
    # V-3 bot: copia esterna fallita per un errore qualsiasi, «riuscita» una volta sola
    avvisi: List[str] = []
    stato = server.Stato(st, TOKEN, regole=REGOLE,
                         avvisa=lambda t: (avvisi.append(t) or (True, "")))

    def scrittura_rotta(*a: Any, **kw: Any) -> None:
        raise OSError(5, "Input/output error")

    monkeypatch.setattr(copia_cifrata, "_scrivi_privato", scrittura_rotta)
    server._copia_esterna(stato, st.backup(tmp_path / "locali2"))
    assert stato.copia_esterna["ok"] is False and len(avvisi) == 1
    assert avvisi[0].lower().count("riuscita") == 1


def test_copia_cifrata_mai_in_chiaro_senza_libreria(tmp_path: Path,
                                                   monkeypatch: pytest.MonkeyPatch) -> None:
    import builtins
    from modules.crm import copia_cifrata
    monkeypatch.setenv("GAS_CRM_BACKUP_CIFRATO_DIR", str(tmp_path / "icloud"))
    monkeypatch.setenv("GAS_CRM_BACKUP_PASSWORD", "una-password-lunga-1")
    vero = builtins.__import__

    def senza(nome: str, *a: Any, **kw: Any) -> Any:
        if nome.startswith("cryptography"):
            raise ImportError(nome)
        return vero(nome, *a, **kw)

    monkeypatch.setattr(builtins, "__import__", senza)
    copia = tmp_path / "crm-20260101-000000.db"
    copia.write_bytes(b"dati")
    fuori, motivo = copia_cifrata.copia_fuori(copia)
    assert fuori is None and "cryptography" in (motivo or "")
    assert not (tmp_path / "icloud").exists()


def test_giro_automatico_due_volte_al_giorno() -> None:
    from modules.crm import __main__ as cli
    assert cli.SCAN_MINUTI_DEFAULT == 720


def test_invio_a_scaglioni(st: CRMStore, orologio: Orologio) -> None:
    srv = servizi_base(st)
    ids = [cliente_contento(st, srv, nome=f"C{i}", telefono=f"+3900000001{i:02d}")[0] for i in range(3)]
    proposte = motore.scansiona(st, regole=REGOLE).create
    assert len(proposte) == 3
    st.transiziona_proposta(proposte[0], "inviata", tetto_invii=(2, 60))
    st.transiziona_proposta(proposte[1], "inviata", tetto_invii=(2, 60))
    with pytest.raises(ErroreCRM, match="pausa anti-blocco"):
        st.transiziona_proposta(proposte[2], "inviata", tetto_invii=(2, 60))
    assert st.proposta(proposte[2])["stato"] == "da_approvare"  # type: ignore[index]
    orologio.ora = orologio.ora + timedelta(minutes=61)
    st.transiziona_proposta(proposte[2], "inviata", tetto_invii=(2, 60))
    assert len(st.invii_recenti(60)) == 1 and len(ids) == 3


def test_prelievo_controllato_alla_sua_data(st: CRMStore) -> None:
    srv = servizi_base(st)
    cid = st.aggiungi_cliente("Anna", telefono="+390000000046")
    pos = st.apri_posizione(cid, srv["oro"], data="2026-05-01", capitale_iniziale_cents=100_000)
    st.registra_movimento(pos, "deposito", 50_000, data="2026-05-20")
    with pytest.raises(ErroreCRM, match="capitale"):  # il 10 maggio c'erano solo 1.000 €
        st.registra_movimento(pos, "prelievo", 150_000, data="2026-05-10")
    st.registra_movimento(pos, "prelievo", 100_000, data="2026-05-10")
    st.registra_movimento(pos, "prelievo", 50_000, data="2026-05-25")
    assert analisi.metriche_cliente(dati(st), cid).capitale_cents == 0
    with pytest.raises(ErroreCRM, match="futuro"):
        st.apri_posizione(cid, srv["segnali"], data="2026-07-01")


def test_migrazione_di_un_db_della_prima_bozza(tmp_path: Path) -> None:
    db = tmp_path / ".gas_memory_crm.db"
    con = sqlite3.connect(db)
    con.execute("CREATE TABLE crm_clienti (id INTEGER PRIMARY KEY AUTOINCREMENT, nome TEXT NOT NULL, "
                "telefono TEXT, email TEXT, stato TEXT NOT NULL DEFAULT 'attivo', "
                "consenso_marketing INTEGER NOT NULL DEFAULT 0, consenso_il TEXT, "
                "opt_out INTEGER NOT NULL DEFAULT 0, opt_out_il TEXT, presentato_da INTEGER, "
                "contatto_id INTEGER, note TEXT, creato_il TEXT NOT NULL, aggiornato_il TEXT NOT NULL)")
    con.execute("INSERT INTO crm_clienti (nome, creato_il, aggiornato_il) VALUES ('Vecchio', 'x', 'x')")
    con.commit()
    con.close()
    s = CRMStore(db)
    assert s.available and s.clienti()[0]["followup_attivo"] == 1
    assert "consigliato" in {r[1] for r in sqlite3.connect(db).execute("PRAGMA table_info(crm_servizi)")}


def test_identita_clienti_e_backup(st: CRMStore, tmp_path: Path) -> None:
    from modules.crm.store import identita_clienti
    st.aggiungi_cliente("Marco Bianchi", telefono="+393331234567", email="m@esempio.it")
    ident = identita_clienti(st.db_path)
    assert ident == [{"nome": "Marco Bianchi", "chiave": "m@esempio.it", "contatto": "+393331234567",
                      "merged_into": "crm", "stato": "chiuso"}]
    assert identita_clienti(tmp_path / "manca.db") == []
    cartella = tmp_path / "cartella.db"
    cartella.mkdir()
    assert identita_clienti(cartella) is None
    copie = tmp_path / "copie"
    # R-853-2: `keep` conta i giorni; `ultime` le copie più recenti dello stesso giorno
    primo = st.backup(copie, keep=2, ultime=2)
    assert primo is not None and CRMStore(primo).clienti()[0]["nome"] == "Marco Bianchi"
    st._orologio = lambda: INIZIO + timedelta(seconds=1)  # type: ignore[assignment]
    st.backup(copie, keep=2, ultime=2)
    st._orologio = lambda: INIZIO + timedelta(seconds=2)  # type: ignore[assignment]
    st.backup(copie, keep=2, ultime=2)
    assert len(list(copie.glob("crm-*.db"))) == 2


class _ClaudeFinto:
    def __init__(self, risposta: str, costo: float = 0.01) -> None:
        self.risposta, self.costo, self.visti = risposta, costo, []

    def __call__(self, modello: str, messaggi_: List[Dict[str, str]]) -> Tuple[str, float]:
        self.visti.append((modello, messaggi_))
        return self.risposta, self.costo


class _ClaudeCheFallisce:
    def __call__(self, modello: str, messaggi_: List[Dict[str, str]]) -> Tuple[str, float]:
        e = RuntimeError("tempo scaduto")
        e.costo_equivalente_usd = 0.2  # type: ignore[attr-defined]
        raise e


def _uso_forte(cartella: Path) -> float:
    return float(json.loads((cartella / ".gas_claude_cli_uso.json").read_text())["usd"])


def test_scrittore_opus(st: CRMStore, tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    from modules.crm import scrittore
    monkeypatch.setattr(scrittore, "_senza_conto", False)
    srv = servizi_base(st)
    cliente_contento(st, srv)
    pid = motore.scansiona(st, regole=REGOLE).create[0]
    conto = tmp_path / "conto"
    conto.mkdir()
    finto = _ClaudeFinto("«Ciao Mario, ottimo mese! Ti va di provare Segnali VIP? Ne parliamo?»")
    p = scrittore.riscrivi(st, pid, chiedi=finto, root=conto)
    assert p["messaggio"].startswith("Ciao Mario, ottimo mese!") and p["messaggio"].endswith(messaggi.RIGA_STOP)
    modello, inviati = finto.visti[0]
    tutto = json.dumps(inviati, ensure_ascii=False)
    # minimizzazione: niente telefono, cognome, email
    assert "0000000001" not in tutto and "Rossi" not in tutto and "@" not in tutto and "Mario" in tutto
    assert st.conta_eventi_del_giorno("proposta", scrittore.NOTA_EVENTO) == 1
    # R-808-2: il costo entra nel conto del cervello forte del kernel
    assert _uso_forte(conto) == pytest.approx(0.01)
    with pytest.raises(ErroreCRM, match="contiene «garant»"):
        scrittore.riscrivi(st, pid, chiedi=_ClaudeFinto("Guadagno garantito, fidati!"), root=conto)
    assert st.proposta(pid)["messaggio"] == p["messaggio"]  # type: ignore[index]
    assert _uso_forte(conto) == pytest.approx(0.02)  # anche il testo scartato è consumo
    with pytest.raises(ErroreCRM, match="non ha risposto"):
        scrittore.riscrivi(st, pid, chiedi=_ClaudeCheFallisce(), root=conto)
    assert _uso_forte(conto) == pytest.approx(0.22)  # e la chiamata fallita dopo il consumo
    # R-808-2: il tetto conta i TENTATIVI (riuscito + scartato + fallito = 3)
    assert st.conta_eventi_del_giorno(scrittore.TIPO_TENTATIVO, scrittore.NOTA_TENTATIVO) == 3
    monkeypatch.setenv("GAS_CRM_OPUS_GIORNO", "3")
    with pytest.raises(ErroreCRM, match="tetto di oggi"):
        scrittore.riscrivi(st, pid, chiedi=finto, root=conto)
    assert len(finto.visti) == 1  # Claude non è stato chiamato
    monkeypatch.setenv("GAS_CRM_OPUS_GIORNO", "60")
    # tetto del forte raggiunto o conto illeggibile: niente chiamata
    monkeypatch.setenv("GAS_CLAUDE_CLI_TETTO_USD", "0.2")
    with pytest.raises(ErroreCRM, match="tetto giornaliero del cervello forte"):
        scrittore.riscrivi(st, pid, chiedi=finto, root=conto)
    monkeypatch.delenv("GAS_CLAUDE_CLI_TETTO_USD")
    (conto / ".gas_claude_cli_uso.json").write_text("rovinato")
    with pytest.raises(ErroreCRM, match="illeggibile"):
        scrittore.riscrivi(st, pid, chiedi=finto, root=conto)
    assert len(finto.visti) == 1
    # consumo non registrabile (cartella del conto inesistente): riscritture ferme
    with pytest.raises(ErroreCRM, match="non ha risposto"):
        scrittore.riscrivi(st, pid, chiedi=_ClaudeCheFallisce(), root=tmp_path / "manca")
    assert scrittore._senza_conto is True
    with pytest.raises(ErroreCRM, match="non si è potuto registrare"):
        scrittore.riscrivi(st, pid, chiedi=finto, root=tmp_path / "manca")
    monkeypatch.setattr(scrittore, "_senza_conto", False)
    monkeypatch.delenv("GAS_CLAUDE_CLI", raising=False)
    assert "spento" in (scrittore.disponibile() or "")
    with pytest.raises(ErroreCRM, match="spento"):
        scrittore.riscrivi(st, pid)  # senza Claude acceso: mai un altro modello
    monkeypatch.setenv("GAS_CLAUDE_CLI", "1")
    monkeypatch.setenv("GAS_CRM_MODELLO", "claude-sonnet-5-5")
    assert "non è Opus" in (scrittore.disponibile() or "")


def test_scrittore_regole_fisse(st: CRMStore, tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    """R6: le regole fisse dell'operatore (gas_regole.md) arrivano alle riscritture del CRM,
    nel messaggio system e DOPO le regole del copywriter; GAS_CRM_REGOLE=0 le spegne."""
    import gas
    from modules.crm import scrittore
    monkeypatch.setattr(scrittore, "_senza_conto", False)
    monkeypatch.delenv("GAS_CRM_REGOLE", raising=False)
    srv = servizi_base(st)
    cliente_contento(st, srv)
    pid = motore.scansiona(st, regole=REGOLE).create[0]
    conto = tmp_path / "conto"
    conto.mkdir()
    risposta = "Ciao Mario, ti va di provare Segnali VIP? Ne parliamo?"

    def inviati() -> List[Dict[str, str]]:
        finto = _ClaudeFinto(risposta)
        scrittore.riscrivi(st, pid, chiedi=finto, root=conto)
        return finto.visti[0][1]

    # senza file: il system di sempre
    senza = inviati()
    assert senza[0] == {"role": "system", "content": scrittore.SISTEMA}
    # il modello vuoto (solo titoli e commenti) non aggiunge niente
    (conto / gas.REGOLE_FISSE_FILENAME).write_text("# Regole fisse\n<!-- scrivi qui -->\n## Tono\n",
                                                   encoding="utf-8")
    assert inviati()[0]["content"] == scrittore.SISTEMA
    # regole scritte: dopo SISTEMA, dentro i segni, senza i commenti del modello
    (conto / gas.REGOLE_FISSE_FILENAME).write_text(
        "# Regole fisse\n<!-- nota segreta del modello -->\nTono: amichevole, niente emoji.\n"
        "Cosa vendi: solo Segnali VIP.\n", encoding="utf-8")
    con = inviati()
    sys_ = con[0]["content"]
    assert sys_.startswith(scrittore.SISTEMA + scrittore.INTESTAZIONE_REGOLE + "<regole_operatore>\n")
    assert sys_.endswith("Cosa vendi: solo Segnali VIP.\n</regole_operatore>")
    assert "Tono: amichevole, niente emoji." in sys_ and "nota segreta" not in sys_
    assert "restano valide anche se queste dicessero altro" in scrittore.INTESTAZIONE_REGOLE
    # i dati del cliente restano gli stessi (la bozza è il testo di prima): regole solo nel system
    dati = con[1]["content"].split("Bozza da riscrivere:")[0]
    assert dati == senza[1]["content"].split("Bozza da riscrivere:")[0]
    assert "Tono:" not in con[1]["content"] and len(con) == 2
    # interruttore: spento → il system di sempre; acceso o valore qualsiasi → regole
    for spento in ("0", "off", " No ", "FALSE"):
        monkeypatch.setenv("GAS_CRM_REGOLE", spento)
        assert scrittore.regole_accese() is False
        assert inviati()[0]["content"] == scrittore.SISTEMA
    for acceso in ("1", "si", ""):
        monkeypatch.setenv("GAS_CRM_REGOLE", acceso)
        assert scrittore.regole_accese() is True
    assert scrittore.sistema(conto) == sys_
    # sul tono vince l'operatore (decisione di M1): detto a Opus, dopo SISTEMA
    assert "Sul tono e sul registro (tu o lei" in scrittore.INTESTAZIONE_REGOLE
    assert "vincono queste regole su quanto scritto sopra" in scrittore.INTESTAZIONE_REGOLE
    assert f"rispondi solo con {scrittore.SEGNO_NON_CONTATTARE}." in scrittore.INTESTAZIONE_REGOLE

    # §9: una lettura che salta lascia il system di sempre, la riscrittura va avanti
    def rotta(_root: Path) -> str:
        raise RuntimeError("disco")
    monkeypatch.setattr(gas, "leggi_regole_fisse", rotta)
    assert inviati()[0]["content"] == scrittore.SISTEMA
    assert st.proposta(pid)["messaggio"].startswith(risposta)  # type: ignore[index]


def test_scrittore_non_contattare(st: CRMStore, tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    """R-1050-1: il segno fisso di Opus «non contattare» ferma la riscrittura (resta il testo
    di prima), conta come tentativo e come consumo, e non diventa mai un messaggio."""
    from modules.crm import scrittore
    monkeypatch.setattr(scrittore, "_senza_conto", False)
    srv = servizi_base(st)
    cliente_contento(st, srv)
    pid = motore.scansiona(st, regole=REGOLE).create[0]
    conto = tmp_path / "conto"
    conto.mkdir()
    prima = st.proposta(pid)["messaggio"]  # type: ignore[index]
    assert scrittore.SEGNO_NON_CONTATTARE == "NON_CONTATTARE"
    risposte = ("NON_CONTATTARE", "«NON_CONTATTARE»", "  non_contattare.\n",
                "NON_CONTATTARE: Mario è nella lista di chi non contattare.",
                # bot #523 V-1 e R-1051-1: spezzato, travestito o ricomposto dalla pulizia
                "NON_\u200bCONTATTARE", "NON_\x07CONTATTARE", "ＮＯＮ＿ＣＯＮＴＡＴＴＡＲＥ",
                "NON CONTATTARE", "NON\u2011CONTATTARE", "N\u00adON_CONTATTARE",
                # ricomposto solo dopo pulisci (la riga STOP tolta dal mezzo): lo vede il
                # secondo controllo
                "NON_" + messaggi.RIGA_STOP + "CONTATTARE")
    for n, risposta in enumerate(risposte, start=1):
        with pytest.raises(ErroreCRM, match="regole fisse dicono di non scrivere a questo cliente"):
            scrittore.riscrivi(st, pid, chiedi=_ClaudeFinto(risposta, costo=0.01), root=conto)
        assert st.proposta(pid)["messaggio"] == prima  # type: ignore[index]
        assert st.conta_eventi_del_giorno(scrittore.TIPO_TENTATIVO, scrittore.NOTA_TENTATIVO) == n
        assert _uso_forte(conto) == pytest.approx(0.01 * n)
    assert st.conta_eventi_del_giorno("proposta", scrittore.NOTA_EVENTO) == 0
    # un messaggio normale passa ancora
    p = scrittore.riscrivi(st, pid, chiedi=_ClaudeFinto("Ciao Mario, ti va di sentirci? Ne parliamo?"),
                           root=conto)
    assert p["messaggio"].startswith("Ciao Mario, ti va di sentirci?")


def test_segno_non_contattare_forma_a_sole_lettere() -> None:
    """La forma a sole lettere vede il segno travestito e lascia passare i testi normali;
    il controllo dopo `pulisci` vede il segno che la pulizia ricompone."""
    from modules.crm import scrittore
    vede = scrittore.ha_segno_non_contattare
    for testo in ("NON_CONTATTARE", "non contattare", "NON_\u200bCONTATTARE", "NON_\x07CONTATTARE",
                  "ＮＯＮ＿ＣＯＮＴＡＴＴＡＲＥ", "nòn contattàre", "N-O-N C-O-N-T-A-T-T-A-R-E"):
        assert vede(testo), testo
    for testo in ("Ciao Mario, ti va di sentirci? Ne parliamo?", "Non ti contatto più, promesso",
                  "Contattare? Non serve.", "non contattarmi", ""):
        assert not vede(testo), testo
    # ricomposto: il grezzo col carattere di controllo, dopo la pulizia è il segno nudo
    assert scrittore.pulisci("NON_\x07CONTATTARE") == "NON_CONTATTARE"
    assert vede(scrittore.pulisci("NON_\x07CONTATTARE"))


def test_tetto_degli_eventi_atomico(st: CRMStore) -> None:
    import threading
    esiti: List[str] = []

    def prova() -> None:
        try:
            st.segna_evento_entro_tetto("opus", "tentativo", 3, motivo="tetto di oggi")
            esiti.append("ok")
        except ErroreCRM:
            esiti.append("no")

    fili = [threading.Thread(target=prova) for _ in range(8)]
    for f in fili:
        f.start()
    for f in fili:
        f.join()
    assert esiti.count("ok") == 3 and esiti.count("no") == 5
    assert st.conta_eventi_del_giorno("opus", "tentativo") == 3


def test_import_csv_doppio_bloccato(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    from modules.crm import __main__ as cli
    db = tmp_path / ".gas_memory_crm.db"
    s = CRMStore(db)
    srv = servizi_base(s)
    cid = s.aggiungi_cliente("Anna", telefono="+390000000051")
    s.apri_posizione(cid, srv["oro"], data="2026-01-01")
    monkeypatch.setenv("GAS_CRM_DB", str(db))
    f = tmp_path / "estratto.csv"
    f.write_text("telefono;servizio;tipo;importo;data;nota\n"
                 "+390000000051;oro;deposito;1.000;2026-01-02;\n", encoding="utf-8")
    assert cli.main(["import", str(f)]) == 0
    assert cli.main(["import", str(f)]) == 1  # stesso file due volte: fermato
    assert len(s.movimenti(cid)) == 1
    assert cli.main(["import", "--forza", str(f)]) == 0
    assert len(s.movimenti(cid)) == 2


def test_porta_dal_file_delle_chiavi(monkeypatch: pytest.MonkeyPatch) -> None:
    from modules.crm import __main__ as cli
    visto: Dict[str, int] = {}
    monkeypatch.delenv("GAS_CRM_PORT", raising=False)
    monkeypatch.setattr(cli, "_carica_chiavi", lambda: os.environ.__setitem__("GAS_CRM_PORT", "9123"))
    monkeypatch.setattr(cli, "cmd_serve", lambda a: visto.setdefault("porta", a.porta) and 0)
    cli.main(["serve"])
    os.environ.pop("GAS_CRM_PORT", None)
    assert visto["porta"] == 9123  # R-804-1: il .env si legge PRIMA del parser


def test_server_selezione_scaglioni_e_difese_nuove(avviato, monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.delenv("GAS_CLAUDE_CLI", raising=False)
    stato, c, _ = avviato
    st = stato.store
    srv = servizi_base(st)
    a, _ = cliente_contento(st, srv)
    c.post("/api/login", {"token": TOKEN})
    codice, _, r = c.post("/api/proposte/selezionati", {"clienti": [a]})
    assert codice == 200 and len(r["risultato"]["create"]) == 1
    assert c.post("/api/proposte/selezionati", {"clienti": []})[0] == 400
    stato_d = c.get("/api/stato")[2]["server"]
    assert stato_d["invii"]["max"] == stato.regole.invii_per_lotto and "opus" in stato_d
    assert c.get("/api/stato", intestazioni={"Host": ""})[0] == 403
    assert c.post("/api/clienti", {"nome": "X", "consenso_marketing": "false"})[0] == 400
    cid = c.post("/api/clienti", {"nome": "Y", "telefono": "+390000000052"})[2]["risultato"]["id"]
    assert c.post("/api/posizioni", {"cliente_id": cid, "servizio_id": srv["oro"],
                                     "capitale_iniziale": "1,234"})[0] == 400
    assert st.posizioni(cid) == []  # importo sbagliato: nessuna posizione a metà
    assert c.post("/api/clienti/aggiorna", {"id": cid, "followup_attivo": False})[0] == 200
    assert st.cliente(cid)["followup_attivo"] == 0  # type: ignore[index]
    codice, _, err = c.post("/api/proposte/riscrivi", {"id": r["risultato"]["create"][0]})
    assert codice == 400 and "spento" in err["errore"]  # Claude spento: mai un altro modello


def test_scrittore_supera_il_salvavita_avvisa(st: CRMStore, tmp_path: Path,
                                             monkeypatch: pytest.MonkeyPatch) -> None:
    """R2 salvavita (decisione dell'operatore del 2026-12-06): anche il consumo del CRM che
    supera il tetto di oggi del cervello forte fa partire subito l'avviso su Telegram, una
    volta sola; poi le riscritture si fermano. Data bloccata: il test non dipende dall'ora."""
    import gas
    import modules.telegram.bot as tg
    from modules.crm import scrittore

    class Ora(datetime):
        @classmethod
        def now(cls, tz=None):  # type: ignore[override]
            base = datetime(2026, 3, 10, 12, 0, 0)
            return base if tz is None else base.replace(tzinfo=timezone.utc).astimezone(tz)
    monkeypatch.setattr(gas, "datetime", Ora)
    avvisi: List[str] = []
    monkeypatch.setattr(tg, "invia_notifica", lambda testo: (avvisi.append(testo), (True, ""))[1])
    monkeypatch.setattr(scrittore, "_senza_conto", False)
    monkeypatch.setenv("GAS_CLAUDE_CLI_TETTO_USD", "0.5")
    srv = servizi_base(st)
    cliente_contento(st, srv)
    pid = motore.scansiona(st, regole=REGOLE).create[0]
    conto = tmp_path / "conto"
    conto.mkdir()
    (conto / ".gas_claude_cli_uso.json").write_text(json.dumps({"giorno": "2026-03-10", "usd": 0.4}))
    finto = _ClaudeFinto("Ciao Mario, ti va di provare Segnali VIP? Ne parliamo?", costo=0.2)
    scrittore.riscrivi(st, pid, chiedi=finto, root=conto)
    assert len(avvisi) == 1 and "$0.60" in avvisi[0] and "$0.50" in avvisi[0]
    with pytest.raises(ErroreCRM, match="tetto giornaliero del cervello forte"):
        scrittore.riscrivi(st, pid, chiedi=finto, root=conto)
    assert len(finto.visti) == 1 and len(avvisi) == 1


# ---------------------------------------------------------------------- Gas usa il CRM
# Decisione 18 del 23-11 (`reports/crm/decisioni.md`): Gas legge il CRM; scrive solo con
# la firma dell'operatore; gli importi solo se l'operatore li ha detti; niente
# cancellazioni; promemoria su Telegram.
from modules.crm import agente  # noqa: E402


def _conta(st: CRMStore, tabella: str) -> int:
    with sqlite3.connect(st.db_path) as con:
        return int(con.execute(f"SELECT COUNT(*) FROM {tabella}").fetchone()[0])


def test_agente_importi_nel_testo() -> None:
    t = "ha versato 1.500 euro, poi 250,50 e 3 mila; il 23/11 anche 2k. Mille no."
    trovati = agente.importi_nel_testo(t)
    for cents in (150_000, 25_050, 300_000, 200_000):
        assert cents in trovati
    assert 100_000 not in trovati  # «Mille» a parole non conta: il modello chiede la cifra
    # R-839-4: date, ore e #numeri non sono importi
    assert 2_300 not in trovati and 1_100 not in trovati
    assert agente.importi_nel_testo("oggi 20/06 alle 15:30, il #12, il 2026-06-20, "
                                    "il 20-06-2026, alle 9.45") == set()
    assert agente.importi_nel_testo(None) == set()  # type: ignore[arg-type]
    assert agente.importi_nel_testo("nessuna cifra") == set()


def test_agente_movimento_solo_con_importo_detto_e_firma(st: CRMStore) -> None:
    srv = servizi_base(st)
    cid, pid = cliente_contento(st, srv)
    prima = (_conta(st, "crm_movimenti"), _conta(st, "crm_eventi"))
    args = {"azione": "movimento", "cliente": "mario", "tipo": "deposito", "importo": "1.500"}
    with pytest.raises(ErroreCRM, match="non compare nei messaggi"):
        agente.prepara(st, args, "metti un deposito per Mario")
    with pytest.raises(ErroreCRM, match="non compare nei messaggi"):
        agente.prepara(st, args, None)
    can, desc = agente.prepara(st, args, "Mario ha versato 1500 euro")
    # la preparazione NON scrive: si scrive solo dopo la firma
    assert (_conta(st, "crm_movimenti"), _conta(st, "crm_eventi")) == prima
    assert can == {"v": 1, "azione": "movimento", "cliente_id": cid, "posizione_id": pid,
                   "tipo": "deposito", "importo_cents": 150_000, "data": "2026-06-20"}
    assert "«Mario Rossi» (cliente #" in desc and "DEPOSITO" in desc and "1.500,00 €" in desc
    assert agente.applica(st, json.loads(json.dumps(can))).startswith("Movimento registrato")
    assert _conta(st, "crm_movimenti") == prima[0] + 1


def test_agente_il_modello_non_salta_i_controlli(st: CRMStore) -> None:
    srv = servizi_base(st)
    cid, pid = cliente_contento(st, srv)
    # la forma canonica (id, centesimi) la scrive solo `prepara`: il modello non può darla
    with pytest.raises(ErroreCRM, match="non previsti"):
        agente.prepara(st, {"azione": "movimento", "cliente_id": cid, "posizione_id": pid,
                            "tipo": "deposito", "importo_cents": 999}, "999")
    # e `applica` accetta SOLO la forma canonica
    for finto in ({"azione": "movimento", "cliente": "Mario", "tipo": "deposito",
                   "importo": "10"},
                  {"v": 2, "azione": "stato_cliente", "cliente_id": cid, "stato": "perso"},
                  {"v": 1, "azione": "cancella_cliente", "cliente_id": cid},
                  "non un dizionario"):
        with pytest.raises(ErroreCRM):
            agente.applica(st, finto)
    # posizione di un altro cliente: rifiutata anche se la forma è canonica
    altro = st.aggiungi_cliente("Luca Verdi", telefono="+390000000077")
    with pytest.raises(ErroreCRM, match="non è di questo cliente"):
        agente.applica(st, {"v": 1, "azione": "movimento", "cliente_id": altro,
                            "posizione_id": pid, "tipo": "deposito",
                            "importo_cents": 100, "data": "2026-06-20"})
    with pytest.raises(ErroreCRM, match="azione non valida"):
        agente.prepara(st, {"azione": "cancella_cliente", "cliente": "Mario"}, "")


def test_agente_togliere_un_cliente_vuol_dire_archiviarlo(st: CRMStore) -> None:
    srv = servizi_base(st)
    cid, _ = cliente_contento(st, srv)
    assert "cancella" not in " ".join(agente.AZIONI)
    can, desc = agente.prepara(st, {"azione": "stato_cliente", "cliente": f"#{cid}",
                                    "stato": "perso"}, "")
    assert "non si cancella nulla" in desc
    agente.applica(st, can)
    c = st.cliente(cid)
    assert c is not None and c["stato"] == "perso" and _conta(st, "crm_clienti") == 1
    assert _conta(st, "crm_movimenti") > 0  # lo storico resta
    with pytest.raises(ErroreCRM, match="già nello stato"):
        agente.prepara(st, {"azione": "stato_cliente", "cliente": f"#{cid}", "stato": "perso"}, "")


def test_agente_nomi_ambigui_e_servizio_da_scegliere(st: CRMStore) -> None:
    srv = servizi_base(st)
    a, _ = cliente_contento(st, srv, nome="Mario Rossi")
    b, _ = cliente_contento(st, srv, nome="Mario Bianchi", telefono="+390000000002")
    with pytest.raises(ErroreCRM, match="più clienti") as e:
        agente.prepara(st, {"azione": "stato_cliente", "cliente": "mario", "stato": "in_pausa"}, "")
    assert f"#{a}" in str(e.value) and f"#{b}" in str(e.value)
    with pytest.raises(ErroreCRM, match="nessun cliente"):
        agente.prepara(st, {"azione": "stato_cliente", "cliente": "Giulia", "stato": "in_pausa"}, "")
    # il nome uguale vince sul pezzo di nome
    can, _ = agente.prepara(st, {"azione": "stato_cliente", "cliente": " mario  ROSSI ",
                                 "stato": "in_pausa"}, "")
    assert can["cliente_id"] == a
    st.apri_posizione(a, srv["segnali"], data="2026-05-01")
    args = {"azione": "movimento", "cliente": f"#{a}", "tipo": "commissione", "importo": "99"}
    with pytest.raises(ErroreCRM, match="più servizi"):
        agente.prepara(st, args, "99 euro")
    can, desc = agente.prepara(st, dict(args, servizio="segnali"), "99 euro")
    assert "Segnali VIP" in desc and can["importo_cents"] == 9_900
    with pytest.raises(ErroreCRM, match="non è nel servizio"):
        agente.prepara(st, dict(args, cliente=f"#{b}", servizio="segnali"), "99 euro")


def test_agente_errori_detti_prima_della_firma(st: CRMStore) -> None:
    srv = servizi_base(st)
    cid, _ = cliente_contento(st, srv)
    casi = [
        ({"azione": "nuovo_cliente", "nome": "Anna", "telefono": "+390000000001"}, "già del cliente"),
        ({"azione": "nuovo_cliente", "nome": "Anna", "email": "non-una-mail"}, "email non valida"),
        ({"azione": "nuovo_cliente", "nome": "  "}, "nome"),
        ({"azione": "movimento", "cliente": f"#{cid}", "tipo": "deposito", "importo": "10",
          "data": "2026-07-01"}, "futuro"),
        ({"azione": "movimento", "cliente": f"#{cid}", "tipo": "deposito", "importo": "10",
          "data": "2026-03-01"}, "prima dell'apertura"),
        ({"azione": "movimento", "cliente": f"#{cid}", "tipo": "regalo", "importo": "10"}, "tipo"),
        ({"azione": "apri_servizio", "cliente": f"#{cid}", "servizio": "oro"}, "già nel servizio"),
        ({"azione": "apri_servizio", "cliente": f"#{cid}", "servizio": "gestito",
          "data": "2026-12-01"}, "futuro"),
        ({"azione": "promemoria", "testo": "x", "quando": "2026-06-20 09:00"}, "già passata"),
        ({"azione": "promemoria", "testo": "x", "quando": "2029-01-01 09:00"}, "troppo lontano"),
        ({"azione": "promemoria", "testo": "x", "quando": "domani alle 9"}, "AAAA-MM-GG HH:MM"),
        ({"azione": "aggiorna_cliente", "cliente": f"#{cid}"}, "niente da cambiare"),
        ({"azione": "aggiorna_cliente", "cliente": f"#{cid}", "opt_out": "sì"}, "true o false"),
        ({"azione": "annulla_promemoria", "promemoria": "#99"}, "nessun promemoria"),
    ]
    prima = _conta(st, "crm_eventi")
    for args, attesa in casi:
        with pytest.raises(ErroreCRM, match=attesa):
            agente.prepara(st, args, "10")
    assert _conta(st, "crm_eventi") == prima


def test_agente_aggiorna_cliente_e_permessi(st: CRMStore) -> None:
    srv = servizi_base(st)
    cid, _ = cliente_contento(st, srv)
    ref = st.aggiungi_cliente("Luca Verdi", telefono="+390000000077")
    can, desc = agente.prepara(st, {"azione": "aggiorna_cliente", "cliente": "Mario Rossi",
                                    "opt_out": True, "telefono": "333 000 1111",
                                    "presentato_da": "luca"}, "")
    assert can["campi"] == {"telefono": "+393330001111", "opt_out": True, "presentato_da": ref}
    assert "STOP ai messaggi" in desc and "«Luca Verdi»" in desc
    assert "telefono: «+393330001111» (prima: «+390000000001»)" in desc  # R-839-7
    agente.applica(st, can)
    c = st.cliente(cid)
    assert c is not None and c["opt_out"] == 1 and c["telefono"] == "+393330001111"
    assert c["presentato_da"] == ref
    with pytest.raises(ErroreCRM, match="se stesso"):
        agente.applica(st, {"v": 1, "azione": "aggiorna_cliente", "cliente_id": cid,
                            "campi": {"presentato_da": cid}})


def test_promemoria_store_reclamo_unico_e_diario_senza_testo(st: CRMStore,
                                                             orologio: Orologio) -> None:
    cid = st.aggiungi_cliente("Mario Rossi")
    can, desc = agente.prepara(st, {"azione": "promemoria", "testo": "chiamare Mario per il bonifico",
                                    "quando": "2026-06-22 09:30", "cliente": "Mario"}, "")
    assert "lunedì 22-06-2026 alle 09:30" in desc and "«Mario Rossi»" in desc
    assert _conta(st, "crm_promemoria") == 0  # niente scritto prima della firma
    agente.applica(st, can)
    [p] = st.promemoria()
    assert p["cliente_id"] == cid and st.promemoria_scaduti() == []
    # il testo (può contenere nomi) non va nel diario del CRM, che non si anonimizza
    assert all("bonifico" not in e["descrizione"] for e in st.eventi())
    assert "Promemoria in attesa: 1" in agente.consulta(st, "promemoria")
    assert "chiamare Mario" in agente.consulta(st, "cliente", "Mario")
    orologio.avanti(2)  # 22-06 alle 10:00
    [scaduto] = st.promemoria_scaduti()
    assert scaduto["id"] == 1 and st.reclama_promemoria(True) is False  # type: ignore[arg-type]
    assert [r["id"] for r in st.promemoria_scaduti()] == [1]  # True non è l'id 1
    assert st.reclama_promemoria(scaduto["id"]) is True
    assert st.reclama_promemoria(scaduto["id"]) is False  # mai due invii
    assert st.promemoria_scaduti() == []
    st.rilascia_promemoria(scaduto["id"])  # invio fallito: torna in coda
    assert [r["id"] for r in st.promemoria_scaduti()] == [scaduto["id"]]
    assert st.reclama_promemoria(scaduto["id"]) is True
    assert st.promemoria() == [] and len(st.promemoria(solo_in_attesa=False)) == 1
    assert st.reclama_promemoria("x") is False  # type: ignore[arg-type]  # mai solleva


def test_promemoria_firma_in_ritardo_e_annullo(st: CRMStore, orologio: Orologio) -> None:
    can, _ = agente.prepara(st, {"azione": "promemoria", "testo": "fattura",
                                 "quando": "2026-06-20 11:00"}, "")
    orologio.ora = orologio.ora + timedelta(hours=3)  # la firma arriva dopo l'ora scelta
    agente.applica(st, can)  # si salva lo stesso e parte subito
    assert len(st.promemoria_scaduti()) == 1
    pid = st.aggiungi_promemoria("rinnovo", "2026-07-01 09:00")
    can, desc = agente.prepara(st, {"azione": "annulla_promemoria", "promemoria": pid}, "")
    assert "«rinnovo»" in desc
    agente.applica(st, can)
    assert [r["testo"] for r in st.promemoria()] == ["fattura"]
    with pytest.raises(ErroreCRM, match="nessun promemoria"):
        agente.applica(st, can)  # già annullato
    with pytest.raises(ErroreCRM, match="già annullato"):
        st.annulla_promemoria(pid)
    [scaduto] = st.promemoria_scaduti()
    st.reclama_promemoria(scaduto["id"])
    with pytest.raises(ErroreCRM, match="già mandato"):
        st.annulla_promemoria(scaduto["id"])


def test_agente_consulta_mai_solleva_e_resta_corta(st: CRMStore, tmp_path: Path) -> None:
    srv = servizi_base(st)
    cliente_contento(st, srv)
    assert agente.consulta(st, "boh").startswith("Errore: cosa non valida")
    assert agente.consulta(st, "cliente", None).startswith("Errore: cliente")
    assert agente.consulta(st, "cliente", "#999").startswith("Errore:")
    r = agente.consulta(st, "riepilogo")
    assert "Clienti attivi: 1" in r and "Capitale gestito" in r
    assert "#1 Mario Rossi" in agente.consulta(st, "clienti")
    assert "oro" in agente.consulta(st, "servizi")
    assert agente.consulta(st, "proposte").startswith(("Nessuna", "Proposte"))
    for i in range(150):
        st.aggiungi_cliente(f"Cliente {i:03d} " + "x" * 80)
    lungo = agente.consulta(st, "clienti")
    assert len(lungo) <= agente.USCITA_MAX + 60 and "tagliato" in lungo
    rotto = CRMStore(tmp_path / "manca" / "crm.db")
    rotto.db_path = tmp_path  # una cartella al posto del file: ogni lettura fallisce
    assert agente.consulta(rotto, "riepilogo").startswith("Errore:")
    # una lettura fallita non si scambia per «nessun promemoria»
    assert agente.consulta(rotto, "promemoria").startswith("Errore: database")


def test_agente_riserve_839(st: CRMStore) -> None:
    """Riserve della review #839-CRM: ricerca per nome solo a inizio parola (R-839-1),
    controlli prima della firma (R-839-2/3), id enormi (R-839-6), firma che mostra il
    valore sostituito (R-839-7)."""
    srv = servizi_base(st)
    ma, pma = cliente_contento(st, srv, nome="Marianna Verdi", telefono="+390000000011")
    ro, _ = cliente_contento(st, srv, nome="Mario Rossi", telefono="+390000000012")
    ri, _ = cliente_contento(st, srv, nome="Mario Rossini", telefono="+390000000013")
    stato = {"azione": "stato_cliente", "stato": "in_pausa"}
    # R-839-1: «Anna» non trova «Marianna»; il nome uguale vince; la somiglianza si dice
    with pytest.raises(ErroreCRM, match="nessun cliente"):
        agente.prepara(st, dict(stato, cliente="Anna"), "")
    can, desc = agente.prepara(st, dict(stato, cliente="mario rossi"), "")
    assert can["cliente_id"] == ro and "ATTENZIONE" not in desc
    can, desc = agente.prepara(st, dict(stato, cliente="rossin"), "")
    assert can["cliente_id"] == ri and "trovato per somiglianza «Mario Rossini»" in desc
    with pytest.raises(ErroreCRM, match="più clienti"):
        agente.prepara(st, dict(stato, cliente="mario ross"), "")
    can, desc = agente.prepara(st, dict(stato, cliente="MARIANNA"), "")
    assert can["cliente_id"] == ma and "somiglianza" in desc
    # nomi con apostrofo: «amico» trova «D'Amico» (per somiglianza, detto nella firma)
    dam = st.aggiungi_cliente("Gino D'Amico")
    can, desc = agente.prepara(st, dict(stato, cliente="amico"), "")
    assert can["cliente_id"] == dam and "somiglianza" in desc
    can, _ = agente.prepara(st, dict(stato, cliente="d'amico"), "")  # anche la ricerca si divide
    assert can["cliente_id"] == dam
    # omonimi anche con gli accenti
    st.aggiungi_cliente("Nicolò Ferrè")
    _, desc = agente.prepara(st, {"azione": "nuovo_cliente", "nome": "Nicolo Ferre"}, "")
    assert "esiste già un cliente con questo nome" in desc
    # R-839-2: importo detto anche per apri_servizio; telefono già usato in aggiorna
    args = {"azione": "apri_servizio", "cliente": f"#{ro}", "servizio": "gestito",
            "importo": "5.000"}
    with pytest.raises(ErroreCRM, match="non compare"):
        agente.prepara(st, args, "mettilo nel conto gestito")
    assert agente.prepara(st, args, "con 5000 euro")[0]["importo_cents"] == 500_000
    with pytest.raises(ErroreCRM, match="già del cliente"):
        agente.prepara(st, {"azione": "aggiorna_cliente", "cliente": f"#{ro}",
                            "telefono": "+390000000011"}, "")
    can, _ = agente.prepara(st, {"azione": "aggiorna_cliente", "cliente": f"#{ro}",
                                 "telefono": "+390000000012"}, "")  # il suo: va bene
    can, _ = agente.prepara(st, {"azione": "nuovo_cliente", "nome": "Gina Neri",
                                 "consenso_marketing": True}, "")
    nuovo = int(agente.applica(st, can).split("#")[1].rstrip("."))
    assert st.cliente(nuovo)["consenso_marketing"] == 1  # type: ignore[index]
    # R-839-3: prelievo oltre il capitale e riattivazione detti PRIMA della firma
    with pytest.raises(ErroreCRM, match="maggiore del capitale"):
        agente.prepara(st, {"azione": "movimento", "cliente": f"#{ma}", "tipo": "prelievo",
                            "importo": "50.000"}, "preleva 50.000")
    st.cambia_stato_posizione(pma, "chiusa")
    args = {"azione": "apri_servizio", "cliente": f"#{ma}", "servizio": "oro",
            "importo": "200", "data": "2026-03-01"}
    with pytest.raises(ErroreCRM, match="prima dell'apertura"):
        agente.prepara(st, args, "200")
    can, desc = agente.prepara(st, dict(args, data="2026-06-10"), "200")
    assert desc.startswith("Riattiva «Marianna Verdi»") and "aperto dal 2026-04-01" in desc
    agente.applica(st, can)
    # R-839-6: id enormi → ErroreCRM, mai OverflowError
    with pytest.raises(ErroreCRM):
        agente.prepara(st, dict(stato, cliente=2**70), "")
    with pytest.raises(ErroreCRM):
        agente.applica(st, {"v": 1, "azione": "stato_cliente", "cliente_id": 2**70,
                            "stato": "perso"})
    with pytest.raises(ErroreCRM, match="campi"):
        agente.applica(st, {"v": 1, "azione": "aggiorna_cliente", "cliente_id": ro,
                            "campi": "nome"})
    # R-839-7: la firma mostra la nota che viene sostituita
    st.aggiorna_cliente(ro, note="paga sempre puntuale")
    _, desc = agente.prepara(st, {"azione": "aggiorna_cliente", "cliente": f"#{ro}",
                                  "note": "ha chiamato"}, "")
    assert "SOSTITUISCE la nota attuale «paga sempre puntuale» con «ha chiamato»" in desc
    # promemoria annullato: mai reclamato; id non interi rifiutati
    pid = st.aggiungi_promemoria("x", "2020-01-01 09:00", nel_passato=True)
    st.annulla_promemoria(pid)
    assert st.reclama_promemoria(pid) is False and st.reclama_promemoria(True) is False


def test_backup_tiene_i_giorni_anche_con_tanti_riavvii(tmp_path: Path) -> None:
    """R-853-2: un CRM che si riavvia a ripetizione fa una copia per avvio; prima si
    tenevano solo le ultime 30 copie e in pochi minuti sparivano i giorni prima."""
    orologio = Orologio(datetime(2026, 10, 1, 9, 0, tzinfo=timezone.utc))
    st = CRMStore(tmp_path / "crm.db", orologio=orologio)
    st.aggiungi_cliente("Mario Rossi")
    cartella = tmp_path / "copie"
    for _ in range(40):  # una copia al giorno per 40 giorni
        assert st.backup(cartella) is not None
        orologio.avanti(1)
    for i in range(60):  # poi 60 riavvii nello stesso giorno, uno al secondo
        orologio.ora = orologio.ora + timedelta(seconds=1)
        assert st.backup(cartella) is not None
    copie = sorted(p.name for p in cartella.glob("crm-*.db"))
    giorni = sorted({c[4:12] for c in copie})
    assert len(giorni) == 30  # gli ultimi 30 giorni restano tutti
    assert giorni[0] == "20261012" and giorni[-1] == "20261110"  # 41 giorni, restano gli ultimi 30
    oggi = [c for c in copie if c[4:12] == "20261110"]
    assert len(oggi) == 10  # dello stesso giorno solo le ultime 10
    assert len(copie) == 29 + 10


def test_backup_con_orologio_indietro_non_cancella_la_copia_appena_fatta(tmp_path: Path) -> None:
    """V-1 verifica esterna #404: 12 copie nello stesso giorno, poi l'orologio del Mac torna
    indietro di un'ora. La copia nuova ha un nome «più vecchio» delle ultime 10 e veniva
    cancellata subito: backup() restituiva un percorso che non esisteva più."""
    orologio = Orologio(datetime(2026, 11, 24, 9, 0, tzinfo=timezone.utc))
    st = CRMStore(tmp_path / "crm.db", orologio=orologio)
    st.aggiungi_cliente("Mario Rossi")
    cartella = tmp_path / "copie"
    for _ in range(12):
        orologio.ora = orologio.ora + timedelta(seconds=1)
        assert st.backup(cartella) is not None
    orologio.ora = orologio.ora - timedelta(hours=1)
    nuova = st.backup(cartella)
    assert nuova is not None and nuova.exists()
    assert len(list(cartella.glob("crm-*.db"))) == 11  # le ultime 10 più quella appena fatta


def test_backup_copie_nel_futuro_non_accorciano_la_storia(tmp_path: Path,
                                                         caplog: pytest.LogCaptureFixture) -> None:
    """V-3 bot / V-1 verifica esterna #404 (2° giro): con l'orologio andato nel 2030 e poi
    corretto, quelle copie occupavano le «ultime 10» e un giorno dei 30 finché l'orologio non
    le raggiungeva. Ora non contano, non si cancellano e lo si scrive nel registro."""
    orologio = Orologio(datetime(2030, 1, 1, 9, 0, tzinfo=timezone.utc))
    st = CRMStore(tmp_path / "crm.db", orologio=orologio)
    st.aggiungi_cliente("Mario Rossi")
    cartella = tmp_path / "copie"
    for _ in range(12):
        orologio.ora = orologio.ora + timedelta(seconds=1)
        assert st.backup(cartella) is not None
    orologio.ora = datetime(2026, 10, 1, 9, 0, tzinfo=timezone.utc)
    with caplog.at_level("WARNING"):
        for _ in range(40):
            assert st.backup(cartella) is not None
            orologio.avanti(1)
    nomi = sorted(p.name for p in cartella.glob("crm-*.db"))
    # nel 2030 la regola normale ne ha tenute 10; dopo, con l'orologio giusto, non si toccano
    assert len([n for n in nomi if n.startswith("crm-2030")]) == 10
    giorni_veri = sorted({n[4:12] for n in nomi if n.startswith("crm-2026")})
    assert len(giorni_veri) == 30  # i 30 giorni veri restano tutti
    assert "data nel futuro" in caplog.text


def test_backup_margine_del_futuro_e_di_un_giorno(tmp_path: Path,
                                                 caplog: pytest.LogCaptureFixture) -> None:
    """R-858-2: una copia avanti di qualche ora (cambio d'ora, fuso) conta come le altre; una
    avanti di 2 giorni è «nel futuro»: non conta e non si cancella."""
    orologio = Orologio(datetime(2026, 11, 24, 9, 0, tzinfo=timezone.utc))
    st = CRMStore(tmp_path / "crm.db", orologio=orologio)
    st.aggiungi_cliente("Mario Rossi")
    cartella = tmp_path / "copie"
    cartella.mkdir()
    for nome in ("crm-20261123-090000.db", "crm-20261124-200000.db", "crm-20261126-100000.db"):
        (cartella / nome).write_text("copia")
    with caplog.at_level("WARNING"):
        assert st.backup(cartella, keep=1, ultime=1) is not None
    nomi = sorted(p.name for p in cartella.glob("crm-*.db"))
    # quella di stasera conta (è la più recente del giorno) e fa togliere quella di ieri
    assert nomi == ["crm-20261124-090000.db", "crm-20261124-200000.db", "crm-20261126-100000.db"]
    assert "1 copie locali con una data nel futuro" in caplog.text


def test_backup_ignora_le_copie_fatte_a_mano(tmp_path: Path) -> None:
    """V-1 bot #404: «crm-prima-import.db» dava il giorno «prima-im», dopo ogni data: occupava
    per sempre uno dei 30 giorni e ne restavano 29 veri. Ora i nomi fuori formato non contano
    e non si toccano."""
    orologio = Orologio(datetime(2026, 10, 1, 9, 0, tzinfo=timezone.utc))
    st = CRMStore(tmp_path / "crm.db", orologio=orologio)
    st.aggiungi_cliente("Mario Rossi")
    cartella = tmp_path / "copie"
    cartella.mkdir()
    a_mano = cartella / "crm-prima-import.db"
    a_mano.write_text("copia fatta a mano")
    for _ in range(31):
        assert st.backup(cartella) is not None
        orologio.avanti(1)
    giorni = sorted({c.name[4:12] for c in cartella.glob("crm-2*.db")})
    assert len(giorni) == 30 and giorni[0] == "20261002"
    assert a_mano.read_text() == "copia fatta a mano"


# ---------------------------------------------------------------- script del CRM sul Mac
# R-853-3: installa.sh e spegni.sh provati con comandi finti (uname, launchctl, plutil, curl,
# sleep e il python della .venv), come l'installer della voce in test_unit_voce_ascolto.py.

CRM_SCRIPT_DIR = Path(__file__).resolve().parent.parent / "scripts" / "crm"

_FINTI_CRM = {
    "uname": 'echo "${UNAME_FINTO:-Darwin}"',
    "launchctl": ('echo "launchctl $*" >> "$REGISTRO"\n'
                  'case "$1" in\n'
                  '  print) [ -f "$REGISTRO.caricato" ] ;;\n'
                  '  bootout)\n'
                  '    # R-856-1: al bootout il plist deve essere già tolto (si registra com\'è)\n'
                  '    [ -f "$HOME/Library/LaunchAgents/com.gas.crm.plist" ] && echo "bootout-plist si" >> "$REGISTRO" \\\n'
                  '      || echo "bootout-plist no" >> "$REGISTRO"\n'
                  '    # CTRLC2=si: secondo Ctrl+C mentre la pulizia fa il bootout\n'
                  '    if [ "${CTRLC2:-no}" = si ] && [ -f "$REGISTRO.ctrlc" ] && [ ! -f "$REGISTRO.ctrlc2" ]; then\n'
                  '      touch "$REGISTRO.ctrlc2"; kill -INT -- "-$PPID"\n'
                  '    fi\n'
                  '    rm -f "$REGISTRO.caricato" ;;\n'
                  '  bootstrap)\n'
                  '    if [ "${LC_BOOT:-ok}" != ok ]; then echo "Bootstrap failed: 5" >&2; exit 5; fi\n'
                  '    touch "$REGISTRO.caricato"\n'
                  '    [ -n "${RIGA_COPIA:-}" ] && echo "$RIGA_COPIA" >> "$LOG_CRM"\n'
                  '    exit 0 ;;\n'
                  'esac'),
    "plutil": 'echo "plutil $*" >> "$REGISTRO"; [ "${PLUTIL:-ok}" = ok ]',
    # l'immagine sull'icona della Scrivania (OSASCRIPT=ko: macOS non la accetta)
    # un argomento per riga: un percorso con spazi spezzato in due si vedrebbe (R-919CRM-1)
    "osascript": ('printf \'osascript-arg[%s]\\n\' "$@" >> "$REGISTRO"; cat > /dev/null;'
                  ' [ "${OSASCRIPT:-ok}" = ok ]'),
    # RM_KO=si: il plist non si riesce a togliere (cartella non scrivibile); il resto passa a /bin/rm
    "rm": ('if [ "${RM_KO:-no}" = si ]; then\n'
           '  for a in "$@"; do case "$a" in *com.gas.crm.plist) exit 1 ;; esac; done\n'
           'fi\n'
           'exec /bin/rm "$@"'),
    # la dashboard risponde solo col servizio caricato (DASH=ok) o sempre (DASH=occupata)
    "curl": ('case "${DASH:-ok}" in occupata) exit 0 ;; ok) [ -f "$REGISTRO.caricato" ] ;;'
             ' *) exit 7 ;; esac'),
    # CTRLC=si: al primo sleep col servizio caricato, Ctrl+C a tutto il gruppo (come nel Terminale)
    "sleep": ('echo "sleep $*" >> "$REGISTRO"\n'
              'if [ "${CTRLC:-no}" = si ] && [ -f "$REGISTRO.caricato" ] && [ ! -f "$REGISTRO.ctrlc" ]; then\n'
              '  touch "$REGISTRO.ctrlc"; kill -INT -- "-$PPID"\n'
              'fi\n'
              'exit 0'),
}


def _gas_crm_finto(tmp_path: Path, nome: str = "Gas", esito_python: int = 0) -> Tuple[Path, Path, Path]:
    gas = tmp_path / nome
    (gas / "scripts" / "crm").mkdir(parents=True)
    for f in CRM_SCRIPT_DIR.iterdir():
        shutil.copy2(f, gas / "scripts" / "crm" / f.name)
    casa = tmp_path / "casa"
    (casa / "Desktop").mkdir(parents=True)
    # il controllo del .env gira con `env -i HOME=… PATH=…`: il python finto legge l'esito da HOME
    (casa / "python_esito").write_text(str(esito_python))
    (gas / ".venv" / "bin").mkdir(parents=True)
    py = gas / ".venv/bin/python"
    py.write_text('#!/bin/bash\ncat > /dev/null\ne="$(cat "$HOME/python_esito")"\n'
                  '[ "$e" = 0 ] && echo 8770\nexit "$e"\n')
    py.chmod(0o755)
    finti = tmp_path / "finti"
    finti.mkdir()
    for nome_cmd, corpo in _FINTI_CRM.items():
        p = finti / nome_cmd
        p.write_text("#!/bin/bash\n" + corpo + "\n")
        p.chmod(0o755)
    return gas, finti, casa


def _segnali_normali() -> None:
    """R-855-3: se pytest parte con SIGINT ignorato (nohup, & senza job control) bash non
    potrebbe intercettarlo e i test del Ctrl+C darebbero un rosso falso."""
    signal.signal(signal.SIGINT, signal.SIG_DFL)
    signal.signal(signal.SIGTERM, signal.SIG_DFL)


def _esegui_crm(gas: Path, finti: Path, casa: Path, tmp_path: Path, script: str = "installa.sh",
                **extra: str) -> Tuple[subprocess.CompletedProcess, str]:
    registro = tmp_path / "registro.txt"
    env = {"PATH": f"{finti}:/usr/bin:/bin", "HOME": str(casa), "REGISTRO": str(registro),
           "LOG_CRM": str(gas / ".gas_memory_crm_server.log"), **extra}
    r = subprocess.run(["bash", str(gas / "scripts/crm" / script)], capture_output=True,
                       text=True, timeout=60, env=env, start_new_session=True,
                       preexec_fn=_segnali_normali)
    return r, registro.read_text() if registro.exists() else ""


def _plist_crm(casa: Path) -> Path:
    return casa / "Library/LaunchAgents/com.gas.crm.plist"


def _caricato(tmp_path: Path) -> bool:
    return (tmp_path / "registro.txt.caricato").exists()


def _bootout_col_plist_gia_tolto(registro: str) -> bool:
    """R-856-1: nella pulizia il plist si toglie PRIMA del bootout (se la pulizia si
    interrompe, al login launchd non lo ricarica)."""
    righe = registro.splitlines()
    scritto = next(i for i, x in enumerate(righe) if x.startswith("plutil"))
    dopo = [x for x in righe[scritto:] if x.startswith("bootout-plist")]
    return bool(dopo) and all(x == "bootout-plist no" for x in dopo)


def test_installa_crm_arriva_in_fondo(tmp_path: Path) -> None:
    gas, finti, casa = _gas_crm_finto(tmp_path)
    log = gas / ".gas_memory_crm_server.log"
    log.write_text("Copia cifrata giornaliera fuori dal Mac: RIGA VECCHIA\n")
    r, registro = _esegui_crm(gas, finti, casa, tmp_path,
                              RIGA_COPIA="Copia cifrata giornaliera fuori dal Mac: ATTIVA")
    assert r.returncode == 0, r.stdout + r.stderr
    p = plistlib.loads(_plist_crm(casa).read_bytes())
    assert p["Label"] == "com.gas.crm" and str(gas) in str(p) and "CARTELLA_GAS" not in str(p)
    assert _caricato(tmp_path) and f"launchctl bootstrap gui/{os.getuid()}" in registro
    icona = plistlib.loads((casa / "Desktop/CRM Gas.webloc").read_bytes())
    assert icona == {"URL": "http://127.0.0.1:8770/"}  # solo l'indirizzo, niente token
    # l'immagine del CRM va sull'icona della Scrivania (richiesta dell'operatore, 2 dic)
    argomenti = [r[len("osascript-arg["):-1] for r in registro.splitlines() if r.startswith("osascript-arg[")]
    assert argomenti == ["-l", "JavaScript", "-", f"{gas}/scripts/crm/icona_crm.png",
                         f"{casa}/Desktop/CRM Gas.webloc"], argomenti
    assert "resta grigia" not in r.stderr
    assert "Aspetto che la dashboard risponda" in r.stdout
    # si mostra l'esito della copia cifrata di QUESTO avvio, non una riga vecchia del registro
    assert "fuori dal Mac: ATTIVA" in r.stdout and "RIGA VECCHIA" not in r.stdout


def test_installa_crm_immagine_non_accettata_non_ferma(tmp_path: Path) -> None:
    """Se macOS non accetta l'immagine sull'icona, l'icona resta grigia ma il CRM è installato."""
    gas, finti, casa = _gas_crm_finto(tmp_path)
    r, registro = _esegui_crm(gas, finti, casa, tmp_path, OSASCRIPT="ko")
    assert r.returncode == 0, r.stdout + r.stderr
    assert "resta grigia" in r.stderr and "OK: il CRM è acceso" in r.stdout
    assert (casa / "Desktop/CRM Gas.webloc").exists() and _caricato(tmp_path)


@pytest.mark.parametrize("esito, messaggio", [
    (2, "manca GAS_CRM_TOKEN"),
    (3, "GAS_CRM_BIND diverso da 127.0.0.1"),
    (4, "Gas non si avvia con le sue dipendenze"),
    (1, "controllo del CRM non riuscito"),
])
def test_installa_crm_controllo_del_env_si_ferma_prima_del_servizio(
        tmp_path: Path, esito: int, messaggio: str) -> None:
    gas, finti, casa = _gas_crm_finto(tmp_path, esito_python=esito)
    r, registro = _esegui_crm(gas, finti, casa, tmp_path)
    assert r.returncode == 1 and messaggio in r.stderr, r.stdout + r.stderr
    assert not _plist_crm(casa).exists() and "bootstrap" not in registro


def test_installa_crm_solo_sul_mac(tmp_path: Path) -> None:
    gas, finti, casa = _gas_crm_finto(tmp_path)
    r, registro = _esegui_crm(gas, finti, casa, tmp_path, UNAME_FINTO="Linux")
    assert r.returncode == 1 and "per il Mac" in r.stderr and registro == ""


def test_installa_crm_cartella_con_caratteri_non_ammessi(tmp_path: Path) -> None:
    gas, finti, casa = _gas_crm_finto(tmp_path, nome="Gas'x")
    r, registro = _esegui_crm(gas, finti, casa, tmp_path)
    assert r.returncode == 1 and "caratteri non ammessi" in r.stderr and registro == ""


def test_installa_crm_porta_gia_occupata(tmp_path: Path) -> None:
    gas, finti, casa = _gas_crm_finto(tmp_path)
    r, registro = _esegui_crm(gas, finti, casa, tmp_path, DASH="occupata")
    assert r.returncode == 1 and "risponde già qualcosa" in r.stderr
    assert not _plist_crm(casa).exists() and "bootstrap" not in registro


@pytest.mark.parametrize("extra, messaggio", [
    ({"PLUTIL": "ko"}, "plist non valido"),
    ({"LC_BOOT": "ko"}, "3 tentativi"),
    ({"DASH": "muta"}, "la dashboard non risponde"),
])
def test_installa_crm_ogni_stop_dopo_il_plist_toglie_il_servizio(
        tmp_path: Path, extra: Dict[str, str], messaggio: str) -> None:
    """R-853-1: dopo la scrittura del plist ogni STOP lo toglie, se no al login launchd
    ricarica il CRM senza il controllo della dashboard."""
    gas, finti, casa = _gas_crm_finto(tmp_path)
    r, registro = _esegui_crm(gas, finti, casa, tmp_path, **extra)
    assert r.returncode == 1 and messaggio in r.stderr, r.stdout + r.stderr
    assert not _plist_crm(casa).exists() and not _caricato(tmp_path)
    assert not (casa / "Desktop/CRM Gas.webloc").exists()
    assert _bootout_col_plist_gia_tolto(registro)
    if extra.get("LC_BOOT"):
        righe = registro.splitlines()
        assert sum(x.startswith("launchctl bootstrap") for x in righe) == 3
        ultimo = max(i for i, x in enumerate(righe) if x.startswith("launchctl bootstrap"))
        assert any(x.startswith("launchctl bootout") for x in righe[ultimo:])


def test_installa_crm_ctrl_c_mentre_aspetta_toglie_il_servizio(tmp_path: Path) -> None:
    """R-854-1: Ctrl+C durante l'attesa della dashboard lasciava il servizio caricato e il
    plist al suo posto, senza nessun controllo."""
    gas, finti, casa = _gas_crm_finto(tmp_path)
    r, registro = _esegui_crm(gas, finti, casa, tmp_path, DASH="muta", CTRLC="si")
    assert (tmp_path / "registro.txt.ctrlc").exists()
    assert r.returncode == 130 and "interrotto, servizio tolto" in r.stderr, r.stdout + r.stderr
    assert not _plist_crm(casa).exists() and not _caricato(tmp_path)
    assert _bootout_col_plist_gia_tolto(registro)


def test_installa_crm_plist_che_non_si_toglie_lo_dice_e_fa_il_bootout(tmp_path: Path) -> None:
    """R-856-2: con set -e un rm del plist fallito chiudeva la pulizia prima del bootout:
    servizio ancora caricato e nessun messaggio."""
    gas, finti, casa = _gas_crm_finto(tmp_path)
    r, _ = _esegui_crm(gas, finti, casa, tmp_path, DASH="muta", RM_KO="si")
    assert r.returncode == 1, r.stdout + r.stderr
    assert "non riesco a togliere" in r.stderr and "la dashboard non risponde" in r.stderr
    assert not _caricato(tmp_path)


def test_installa_crm_secondo_ctrl_c_non_interrompe_la_pulizia(tmp_path: Path) -> None:
    """R-855-1 / R-856-1: un secondo Ctrl+C mentre la pulizia fa il bootout la interrompeva
    a metà: servizio ancora caricato e «servizio tolto» scritto due volte (falso)."""
    gas, finti, casa = _gas_crm_finto(tmp_path)
    r, _ = _esegui_crm(gas, finti, casa, tmp_path, DASH="muta", CTRLC="si", CTRLC2="si")
    assert (tmp_path / "registro.txt.ctrlc2").exists()
    assert r.returncode == 130, r.stdout + r.stderr
    assert r.stderr.count("servizio tolto") == 1
    assert not _plist_crm(casa).exists() and not _caricato(tmp_path)


def test_installa_crm_ctrl_c_dopo_la_dashboard_lascia_il_servizio(tmp_path: Path) -> None:
    """Con la dashboard che risponde il servizio è provato: un Ctrl+C mentre si aspetta
    l'esito della copia cifrata non lo toglie."""
    gas, finti, casa = _gas_crm_finto(tmp_path)
    r, _ = _esegui_crm(gas, finti, casa, tmp_path, CTRLC="si")
    assert (tmp_path / "registro.txt.ctrlc").exists()
    assert r.returncode in (130, -signal.SIGINT), r.stdout + r.stderr
    assert "servizio tolto" not in r.stderr  # R-855-2: niente messaggio falso
    assert _plist_crm(casa).exists() and _caricato(tmp_path)


def test_installa_crm_seconda_volta_aspetta_lo_spegnimento(tmp_path: Path) -> None:
    gas, finti, casa = _gas_crm_finto(tmp_path)
    (tmp_path / "registro.txt.caricato").touch()  # CRM già acceso da un'installazione prima
    r, registro = _esegui_crm(gas, finti, casa, tmp_path)
    assert r.returncode == 0, r.stdout + r.stderr
    righe = registro.splitlines()
    fuori = righe.index(f"launchctl bootout gui/{os.getuid()}/com.gas.crm")
    dentro = next(i for i, x in enumerate(righe) if x.startswith("launchctl bootstrap"))
    assert fuori < dentro and f"launchctl print gui/{os.getuid()}/com.gas.crm" in righe[fuori:dentro]


def test_spegni_crm_toglie_servizio_e_icona_e_lascia_i_dati(tmp_path: Path) -> None:
    gas, finti, casa = _gas_crm_finto(tmp_path)
    r, _ = _esegui_crm(gas, finti, casa, tmp_path)
    assert r.returncode == 0
    dati = gas / ".gas_memory_crm.db"
    dati.write_text("dati dei clienti")
    r, registro = _esegui_crm(gas, finti, casa, tmp_path, script="spegni.sh")
    assert r.returncode == 0 and "CRM spento" in r.stdout
    assert not _plist_crm(casa).exists() and not _caricato(tmp_path)
    assert not (casa / "Desktop/CRM Gas.webloc").exists() and dati.read_text() == "dati dei clienti"


# ------------------------------------------------- dashboard dal telefono (decisione 21)
# Il CRM resta su 127.0.0.1; `tailscale serve` lo porta nella rete privata col nome del Mac.

NOME_TS = "mac-di-gas.tail1234.ts.net"


def test_nome_tailscale_solo_nomi_ts_net(monkeypatch: pytest.MonkeyPatch) -> None:
    for grezzo, atteso in ((NOME_TS, NOME_TS), ("Mac-Di-Gas.Tail1234.TS.NET.", NOME_TS),
                           ("", None), ("crm.example.com", None), ("ts.net", None),
                           ("mac.ts.net.example.com", None), ("mac..ts.net", None),
                           ("-mac.tail1234.ts.net", None), ("mac tail.ts.net", None)):
        monkeypatch.setenv("GAS_CRM_NOME_TAILSCALE", grezzo)
        assert server.nome_tailscale_da_env() == atteso, grezzo


@pytest.fixture
def avviato_ts(st: CRMStore):
    stato = server.Stato(st, TOKEN, regole=REGOLE, nome_tailscale=NOME_TS)
    srv = _avvia_server(stato)
    yield stato, Client(srv.server_address[1])
    _ferma(stato, srv)


def test_dal_telefono_solo_col_nome_tailscale(avviato_ts, st: CRMStore) -> None:
    _, c = avviato_ts
    assert c.get("/api/sessione", intestazioni={"Host": NOME_TS})[0] == 200
    for estraneo in ("altro.tail1234.ts.net", "evil.example", f"{NOME_TS}.evil.example"):
        assert c.get("/api/sessione", intestazioni={"Host": estraneo})[0] == 403, estraneo
    # login da HTTPS (tailscale serve): Origin uguale all'Host e cookie solo cifrato
    codice, head, _ = c.post("/api/login", {"token": TOKEN}, intestazioni={
        "Host": NOME_TS, "Origin": f"https://{NOME_TS}"})
    assert codice == 200 and "; Secure" in head["set-cookie"]
    assert c.get("/api/stato", intestazioni={"Host": NOME_TS})[0] == 200
    codice, head, _ = c.post("/api/logout", {}, intestazioni={"Host": NOME_TS, "Origin": f"https://{NOME_TS}"})
    assert codice == 200 and "; Secure" in head["set-cookie"]
    # sul Mac resta com'era: niente Secure su http://127.0.0.1
    c2 = Client(c.porta)
    codice, head, _ = c2.post("/api/login", {"token": TOKEN})
    assert codice == 200 and "Secure" not in head["set-cookie"]
    # R-860-1: mai dal funnel (internet), e il nome solo sulla 443 di tailscale serve
    assert c.get("/api/sessione", intestazioni={"Host": NOME_TS, "Tailscale-Funnel-Request": "?1"})[0] == 403
    assert c.get("/api/sessione", intestazioni={"Host": "127.0.0.1", "Tailscale-Funnel-Request": "?1"})[0] == 403
    assert c.post("/api/login", {"token": TOKEN}, intestazioni={
        "Host": NOME_TS, "Origin": f"https://{NOME_TS}", "Tailscale-Funnel-Request": "?1"})[0] == 403
    assert c.get("/api/sessione", intestazioni={"Host": f"{NOME_TS}:8443"})[0] == 403
    assert c.get("/api/sessione", intestazioni={"Host": f"{NOME_TS}:443"})[0] == 200
    # senza il nome dichiarato, il nome Tailscale non entra
    stato_senza = server.Stato(st, TOKEN, regole=REGOLE)
    srv = _avvia_server(stato_senza)
    try:
        assert Client(srv.server_address[1]).get("/api/sessione", intestazioni={"Host": NOME_TS})[0] == 403
    finally:
        _ferma(stato_senza, srv)


# script telefono.sh con comandi finti (tailscale, launchctl, curl, sleep, uname) e un python
# della .venv che finge solo la lettura della porta (il resto lo fa il python vero)
_FINTI_TS = {
    "uname": 'echo Darwin',
    "sleep": 'exit 0',
    "launchctl": ('echo "launchctl $*" >> "$REGISTRO"\n'
                  'case "$1" in\n'
                  '  print) [ "${CRM_INSTALLATO:-si}" = si ] ;;\n'
                  '  kickstart) [ "${CRM_RIPARTE:-si}" = si ] && touch "$REGISTRO.su"; exit 0 ;;\n'
                  'esac'),
    "curl": ('for a in "$@"; do u="$a"; done\n'
             'case "$u" in\n'
             '  http://127.0.0.1:*) [ -f "$REGISTRO.su" ] ;;\n'
             '  https://*/api/sessione) grep -q Proxy "$REGISTRO.serve" 2>/dev/null && echo \'{"autenticato": false}\' ;;\n'
             '  *) exit 7 ;;\n'
             'esac'),
    "tailscale": ('echo "tailscale $*" >> "$REGISTRO"\n'
                  'if [ "$1" = status ]; then\n'
                  '  echo "{\\"BackendState\\": \\"${TS_STATO:-Running}\\", \\"Self\\": {\\"DNSName\\": \\"${TS_NOME:-mac-di-gas.tail1234.ts.net.}\\"}}"; exit 0\n'
                  'fi\n'
                  'if [ "$1 $2" = "serve status" ]; then cat "$REGISTRO.serve" 2>/dev/null || echo null; exit 0; fi\n'
                  'if [ "$1" = serve ]; then\n'
                  '  for a in "$@"; do u="$a"; done\n'
                  '  if [ "$u" = off ]; then\n'
                  '    /usr/bin/python3 -c \'import json,sys\n'
                  'p=sys.argv[1]\n'
                  'try:\n    c=json.load(open(p)) or {}\nexcept Exception:\n    c={}\n'
                  'for k in ("Web","AllowFunnel"):\n'
                  '    if isinstance(c.get(k),dict): c[k]={a:b for a,b in c[k].items() if not a.endswith(":443")}\n'
                  'json.dump(c if any(c.values()) else None, open(p,"w"))\' "$REGISTRO.serve"\n'
                  '    exit 0\n'
                  '  fi\n'
                  '  [ "${TS_SERVE_KO:-no}" = si ] && { echo "Serve is not enabled on your tailnet." >&2; exit 1; }\n'
                  '  [ "${TS_SERVE_NULLA:-no}" = si ] && { echo "To enable, visit: https://login.tailscale.com/f/serve"; exit 0; }\n'
                  '  n="${TS_NOME:-mac-di-gas.tail1234.ts.net.}"; n="${n%.}"\n'
                  '  echo "{\\"Web\\": {\\"$n:443\\": {\\"Handlers\\": {\\"/\\": {\\"Proxy\\": \\"$u\\"}}}}}" > "$REGISTRO.serve"\n'
                  '  exit 0\n'
                  'fi\n'
                  'exit 1'),
}


def _gas_ts_finto(tmp_path: Path, env: str = "GAS_CRM_TOKEN=segreto-di-prova-lungo\n") -> Tuple[Path, Path, Path]:
    gas = tmp_path / "Gas"
    (gas / "scripts" / "crm").mkdir(parents=True)
    for f in CRM_SCRIPT_DIR.iterdir():
        shutil.copy2(f, gas / "scripts" / "crm" / f.name)
    (gas / ".env").write_text(env)
    (gas / ".env").chmod(0o600)
    (gas / ".venv" / "bin").mkdir(parents=True)
    py = gas / ".venv/bin/python"
    py.write_text('#!/bin/bash\n'
                  'for a in "$@"; do if [ "$a" = "-" ]; then\n'
                  '  s="$(cat)"; case "$s" in *"import gas"*) [ -f "$HOME/porta_ko" ] && exit 4; echo 8770; exit 0 ;; esac\n'
                  f'  printf "%s" "$s" | exec {sys.executable} "$@"\n'
                  'fi; done\n'
                  f'exec {sys.executable} "$@"\n')
    py.chmod(0o755)
    finti = tmp_path / "finti"
    finti.mkdir()
    for nome_cmd, corpo in _FINTI_TS.items():
        p = finti / nome_cmd
        p.write_text("#!/bin/bash\n" + corpo + "\n")
        p.chmod(0o755)
    casa = tmp_path / "casa"
    casa.mkdir()
    return gas, finti, casa


def _telefono(gas: Path, finti: Path, casa: Path, tmp_path: Path, *argomenti: str,
              **extra: str) -> Tuple[subprocess.CompletedProcess, str]:
    registro = tmp_path / "registro.txt"
    env = {"PATH": f"{finti}:/usr/bin:/bin", "HOME": str(casa), "REGISTRO": str(registro), **extra}
    r = subprocess.run(["bash", str(gas / "scripts/crm/telefono.sh"), *argomenti],
                       capture_output=True, text=True, timeout=60, env=env)
    return r, registro.read_text() if registro.exists() else ""


def test_telefono_accende_solo_nella_rete_privata(tmp_path: Path) -> None:
    gas, finti, casa = _gas_ts_finto(tmp_path, env="GAS_CRM_TOKEN=segreto-di-prova-lungo\nALTRO=1\n")
    r, registro = _telefono(gas, finti, casa, tmp_path)
    assert r.returncode == 0, r.stdout + r.stderr
    assert f"https://{NOME_TS}/" in r.stdout
    righe = (gas / ".env").read_text().splitlines()
    assert righe == ["GAS_CRM_TOKEN=segreto-di-prova-lungo", "ALTRO=1", f"GAS_CRM_NOME_TAILSCALE={NOME_TS}"]
    assert (gas / ".env").stat().st_mode & 0o777 == 0o600  # il file delle chiavi resta privato
    assert "tailscale serve --bg --yes --https=443 http://127.0.0.1:8770" in registro
    assert "funnel" not in registro  # mai il funnel (internet)
    assert f"launchctl kickstart -k gui/{os.getuid()}/com.gas.crm" in registro
    assert "segreto-di-prova-lungo" not in r.stdout + r.stderr + registro
    # di nuovo: niente doppioni nel .env e serve già a posto non si rifà
    r, registro2 = _telefono(gas, finti, casa, tmp_path)
    assert r.returncode == 0 and (gas / ".env").read_text().count("GAS_CRM_NOME_TAILSCALE") == 1
    assert registro2[len(registro):].count("serve --bg") == 0
    # stato e spegnimento: via il collegamento e la riga, il resto del .env intatto
    r, _ = _telefono(gas, finti, casa, tmp_path, "stato")
    assert r.returncode == 0 and "Acceso" in r.stdout
    r, registro3 = _telefono(gas, finti, casa, tmp_path, "spegni")
    assert r.returncode == 0 and "tailscale serve --yes --https=443 off" in registro3
    assert (gas / ".env").read_text().splitlines() == ["GAS_CRM_TOKEN=segreto-di-prova-lungo", "ALTRO=1"]
    r, _ = _telefono(gas, finti, casa, tmp_path, "stato")
    assert "Spento" in r.stdout


@pytest.mark.parametrize("extra, messaggio", [
    ({"TS_STATO": "NeedsLogin"}, "accedi"),
    ({"TS_NOME": "mac.local."}, "non è un nome *.ts.net"),
    ({"CRM_INSTALLATO": "no"}, "prima lancia bash scripts/crm/installa.sh"),
])
def test_telefono_si_ferma_prima_di_toccare_qualcosa(tmp_path: Path, extra: Dict[str, str],
                                                    messaggio: str) -> None:
    gas, finti, casa = _gas_ts_finto(tmp_path)
    prima = (gas / ".env").read_text()
    r, registro = _telefono(gas, finti, casa, tmp_path, **extra)
    assert r.returncode == 1 and messaggio in r.stderr, r.stdout + r.stderr
    assert (gas / ".env").read_text() == prima and "serve --bg" not in registro


def test_telefono_senza_tailscale(tmp_path: Path) -> None:
    gas, finti, casa = _gas_ts_finto(tmp_path)
    (finti / "tailscale").unlink()
    r, _ = _telefono(gas, finti, casa, tmp_path)
    assert r.returncode == 1 and "Mac App Store" in r.stderr


@pytest.mark.parametrize("configurazione, messaggio", [
    ({"AllowFunnel": {f"{NOME_TS}:443": True}}, "funnel PUBBLICO"),
    ({"Web": {f"{NOME_TS}:443": {"Handlers": {"/": {"Proxy": "http://127.0.0.1:3000"}}}}}, "un altro servizio"),
])
def test_telefono_non_tocca_un_funnel_o_un_altro_servizio(tmp_path: Path, configurazione: Dict[str, Any],
                                                         messaggio: str) -> None:
    gas, finti, casa = _gas_ts_finto(tmp_path)
    (tmp_path / "registro.txt.serve").write_text(json.dumps(configurazione))
    prima = (gas / ".env").read_text()
    r, registro = _telefono(gas, finti, casa, tmp_path)
    assert r.returncode == 1 and messaggio in r.stderr, r.stdout + r.stderr
    assert (gas / ".env").read_text() == prima and "serve --bg" not in registro
    assert json.loads((tmp_path / "registro.txt.serve").read_text()) == configurazione


def test_telefono_serve_fallito_rimette_tutto_com_era(tmp_path: Path) -> None:
    gas, finti, casa = _gas_ts_finto(tmp_path)
    prima = (gas / ".env").read_text()
    r, registro = _telefono(gas, finti, casa, tmp_path, TS_SERVE_KO="si")
    assert r.returncode == 1 and "tailscale serve non riuscito" in r.stderr
    assert (gas / ".env").read_text() == prima
    assert registro.count("launchctl kickstart") == 2  # col nome e di nuovo senza


def test_telefono_env_collegato_resta_collegato(tmp_path: Path) -> None:
    gas, finti, casa = _gas_ts_finto(tmp_path)
    vero = tmp_path / "chiavi.env"
    vero.write_text((gas / ".env").read_text())
    (gas / ".env").unlink()
    (gas / ".env").symlink_to(vero)
    r, _ = _telefono(gas, finti, casa, tmp_path)
    assert r.returncode == 0, r.stdout + r.stderr
    assert (gas / ".env").is_symlink() and f"GAS_CRM_NOME_TAILSCALE={NOME_TS}" in vero.read_text()


def test_telefono_spegni_anche_con_tailscale_spento(tmp_path: Path) -> None:
    """R-860-2 (a): spegni toglie SEMPRE la riga dal .env e riavvia il CRM, anche se
    Tailscale è spento; poi dice di rilanciare per togliere il collegamento salvato."""
    gas, finti, casa = _gas_ts_finto(tmp_path, env=f"GAS_CRM_TOKEN=segreto-di-prova-lungo\n"
                                                    f"GAS_CRM_NOME_TAILSCALE = {NOME_TS}\n"
                                                    f"export GAS_CRM_NOME_TAILSCALE={NOME_TS}\n")
    r, registro = _telefono(gas, finti, casa, tmp_path, "spegni", TS_STATO="Stopped")
    assert r.returncode == 2 and "SOLO IN PARTE" in r.stderr, r.stdout + r.stderr
    assert "rilancia bash scripts/crm/telefono.sh spegni" in r.stderr
    assert (gas / ".env").read_text() == "GAS_CRM_TOKEN=segreto-di-prova-lungo\n"
    assert "launchctl kickstart" in registro and "serve --yes --https=443 off" not in registro


def test_telefono_spegni_toglie_anche_se_c_e_un_funnel(tmp_path: Path) -> None:
    """R-860-2 (b) + #862: con «nostro pubblico» il collegamento si toglie; `off` toglie anche il
    funnel sulla 443, quindi dopo si rilegge e NON c'è il falso allarme: uscita 0."""
    gas, finti, casa = _gas_ts_finto(tmp_path)
    (tmp_path / "registro.txt.serve").write_text(json.dumps({
        "Web": {f"{NOME_TS}:443": {"Handlers": {"/": {"Proxy": "http://127.0.0.1:8770"}}}},
        "AllowFunnel": {f"{NOME_TS}:443": True}}))
    r, registro = _telefono(gas, finti, casa, tmp_path, "spegni")
    assert r.returncode == 0 and "serve --yes --https=443 off" in registro, r.stdout + r.stderr
    assert "funnel PUBBLICO" not in r.stderr


def test_telefono_spegni_con_funnel_rimasto_su_un_altra_porta(tmp_path: Path) -> None:
    """Un funnel acceso su un'altra porta del nome Mac NON lo toglie `off` sulla 443: resta
    pubblico, e lo si dice con uscita 2."""
    gas, finti, casa = _gas_ts_finto(tmp_path)
    (tmp_path / "registro.txt.serve").write_text(json.dumps({
        "Web": {f"{NOME_TS}:443": {"Handlers": {"/": {"Proxy": "http://127.0.0.1:8770"}}}},
        "AllowFunnel": {f"{NOME_TS}:8443": True}}))
    r, registro = _telefono(gas, finti, casa, tmp_path, "spegni")
    assert r.returncode == 2 and "funnel PUBBLICO" in r.stderr, r.stdout + r.stderr


def test_telefono_spegni_senza_env_non_lo_crea(tmp_path: Path) -> None:
    gas, finti, casa = _gas_ts_finto(tmp_path)
    (gas / ".env").unlink()
    r, _ = _telefono(gas, finti, casa, tmp_path, "spegni")
    assert r.returncode == 0, r.stdout + r.stderr
    assert not (gas / ".env").exists()


@pytest.mark.parametrize("contenuto, messaggio", [
    # funnel acceso in primo piano su un'altra porta (R-860-1)
    (json.dumps({"Foreground": {"sessione": {"AllowFunnel": {f"{NOME_TS}:8443": True}}}}), "funnel PUBBLICO"),
    # JSON illeggibile: «errore», non «libero» (R-860-5)
    ("Warning: client version differs\n{}", "non riesco a leggere"),
])
def test_telefono_funnel_ovunque_e_json_illeggibile(tmp_path: Path, contenuto: str, messaggio: str) -> None:
    gas, finti, casa = _gas_ts_finto(tmp_path)
    (tmp_path / "registro.txt.serve").write_text(contenuto)
    prima = (gas / ".env").read_text()
    r, registro = _telefono(gas, finti, casa, tmp_path)
    assert r.returncode == 1 and messaggio in r.stderr, r.stdout + r.stderr
    assert (gas / ".env").read_text() == prima and "serve --bg" not in registro


def test_telefono_https_da_attivare_rimette_tutto_e_lo_dice(tmp_path: Path) -> None:
    """R-860-4: la prima volta Tailscale stampa un link ed esce 0 senza collegare."""
    gas, finti, casa = _gas_ts_finto(tmp_path)
    prima = (gas / ".env").read_text()
    r, registro = _telefono(gas, finti, casa, tmp_path, TS_SERVE_NULLA="si")
    assert r.returncode == 1 and "Enable" in r.stderr and "rilancia" in r.stderr, r.stdout + r.stderr
    assert (gas / ".env").read_text() == prima
    assert registro.count("launchctl kickstart") == 2


def test_spegni_crm_spegne_anche_il_telefono(tmp_path: Path) -> None:
    """R-860-3: spegni.sh toglie anche l'accesso dal telefono."""
    gas, finti, casa = _gas_ts_finto(tmp_path)
    r, _ = _telefono(gas, finti, casa, tmp_path)
    assert r.returncode == 0, r.stdout + r.stderr
    r, registro = _telefono(gas, finti, casa, tmp_path)  # stessa preparazione, poi spegni.sh
    registro_prima = len(registro)
    env = {"PATH": f"{finti}:/usr/bin:/bin", "HOME": str(casa), "REGISTRO": str(tmp_path / "registro.txt")}
    r = subprocess.run(["bash", str(gas / "scripts/crm/spegni.sh")], capture_output=True, text=True,
                       timeout=60, env=env)
    assert r.returncode == 0, r.stdout + r.stderr
    nuovo = (tmp_path / "registro.txt").read_text()[registro_prima:]
    assert "tailscale serve --yes --https=443 off" in nuovo
    assert "GAS_CRM_NOME_TAILSCALE" not in (gas / ".env").read_text()


@pytest.mark.parametrize("gestori, porta_ko", [
    ({"/": {"Text": "ciao"}}, True),  # porta illeggibile e un gestore di testo (R-861-2)
    ({"/": {"Proxy": "http://127.0.0.1:8770"}, "/altro": {"Proxy": "http://127.0.0.1:3000"}}, False),
    ({"/": {"Proxy": "http://127.0.0.1:87700"}}, False),  # la nostra porta come prefisso
])
def test_telefono_spegni_non_tocca_i_collegamenti_di_altri(tmp_path: Path, gestori: Dict[str, Any],
                                                          porta_ko: bool) -> None:
    gas, finti, casa = _gas_ts_finto(tmp_path)
    configurazione = {"Web": {f"{NOME_TS}:443": {"Handlers": gestori}}}
    (tmp_path / "registro.txt.serve").write_text(json.dumps(configurazione))
    if porta_ko:
        (casa / "porta_ko").touch()
    r, registro = _telefono(gas, finti, casa, tmp_path, "spegni")
    assert "serve --yes --https=443 off" not in registro, r.stdout + r.stderr
    assert json.loads((tmp_path / "registro.txt.serve").read_text()) == configurazione
    if porta_ko:  # senza porta: niente «OK», uscita 2, ma il CRM si riavvia senza il nome
        assert r.returncode == 2 and "launchctl kickstart" in registro


def test_telefono_spegni_off_fallito_non_dice_ok(tmp_path: Path) -> None:
    """R-861-1: se il collegamento non si toglie, niente «OK» e uscita diversa da 0."""
    gas, finti, casa = _gas_ts_finto(tmp_path)
    r, _ = _telefono(gas, finti, casa, tmp_path)
    assert r.returncode == 0
    riga_shebang, resto = (finti / "tailscale").read_text().split("\n", 1)
    (finti / "tailscale").write_text(
        riga_shebang + '\n[ "$1" = serve ] && [ "$4" = off ] && { echo "off fallito" >&2; exit 1; }\n' + resto)
    r, _ = _telefono(gas, finti, casa, tmp_path, "spegni")
    assert r.returncode == 2 and "OK:" not in r.stdout and "non riesco a togliere" in r.stderr


# ---------------------------------------- scheda clienti da leggere offline (decisione 22)
PW_SCHEDA = "una-password-lunga-1"


@pytest.fixture
def ambiente_scheda(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> Path:
    icloud = tmp_path / "icloud"
    icloud.mkdir()
    monkeypatch.setenv("GAS_CRM_BACKUP_CIFRATO_DIR", str(icloud))
    monkeypatch.setenv("GAS_CRM_BACKUP_PASSWORD", "password-delle-copie-1")
    monkeypatch.setenv("GAS_CRM_SCHEDA_PASSWORD", PW_SCHEDA)
    return icloud


def _leggi_scheda(percorso: Path, pw: str) -> str:
    import io as _io
    from pypdf import PdfReader
    r = PdfReader(_io.BytesIO(percorso.read_bytes()))
    assert r.is_encrypted
    assert r.decrypt(pw) != 0
    return "\n".join(p.extract_text() for p in r.pages)


def test_scheda_cifrata_solo_quando_cambiano_i_dati(tmp_path: Path, ambiente_scheda: Path) -> None:
    from modules.crm import scheda
    st = CRMStore(tmp_path / "crm.db")
    cid = st.aggiungi_cliente("Mario Rossi", telefono="+393331234567")
    esito, dest = scheda.aggiorna(st)
    assert esito == "aggiornata" and dest == ambiente_scheda / "Scheda clienti.pdf"
    assert dest.stat().st_mode & 0o777 == 0o600
    grezzo = dest.read_bytes()
    assert b"Mario" not in grezzo and b"3331234567" not in grezzo  # senza password non si legge
    testo = _leggi_scheda(dest, PW_SCHEDA)
    assert "Mario Rossi" in testo and "+393331234567" in testo and "solo da leggere" in testo
    with pytest.raises(Exception):
        _leggi_scheda(dest, "password-sbagliata-123")
    # niente cambi → niente riscrittura (zero lavoro inutile)
    assert scheda.aggiorna(st) == ("invariata", dest) and dest.read_bytes() == grezzo
    # un cliente nuovo → si riscrive
    st.aggiungi_cliente("Luisa Verdi")
    assert scheda.aggiorna(st)[0] == "aggiornata" and "Luisa Verdi" in _leggi_scheda(dest, PW_SCHEDA)
    # file tolto da iCloud → si rifà anche se i dati sono uguali
    dest.unlink()
    assert scheda.aggiorna(st)[0] == "aggiornata" and dest.exists()
    assert scheda.aggiorna(st, forza=True)[0] == "aggiornata"
    assert cid > 0


def test_scheda_solo_con_una_password_propria(tmp_path: Path, ambiente_scheda: Path,
                                              monkeypatch: pytest.MonkeyPatch) -> None:
    """R-864-1: il PDF si prova molto più in fretta di una copia .gascrm: la scheda vuole una
    password SUA, lunga, diversa da quella delle copie; altrimenti resta spenta."""
    from modules.crm import scheda
    st = CRMStore(tmp_path / "crm.db")
    st.aggiungi_cliente("Mario Rossi")
    assert scheda.aggiorna(st)[0] == "aggiornata"
    monkeypatch.setenv("GAS_CRM_SCHEDA_PASSWORD", "altra-password-della-scheda")
    esito, dest = scheda.aggiorna(st)
    assert esito == "aggiornata" and dest is not None  # password cambiata → si riscrive
    assert "Mario Rossi" in _leggi_scheda(dest, "altra-password-della-scheda")
    for pw, motivo in (("password-delle-copie-1", "uguale a GAS_CRM_BACKUP_PASSWORD"),
                       (" password-delle-copie-1 ", "uguale a GAS_CRM_BACKUP_PASSWORD"),
                       ("corta-11-ch", "più corta"), ("", "manca GAS_CRM_SCHEDA_PASSWORD")):
        monkeypatch.setenv("GAS_CRM_SCHEDA_PASSWORD", pw)
        esito, dest = scheda.aggiorna(st)
        assert esito.startswith("spenta") and motivo in esito and dest is None, (pw, esito)
    # decisione 23 dell'operatore (3 dic): 12 caratteri bastano (prima ne servivano 16)
    monkeypatch.setenv("GAS_CRM_SCHEDA_PASSWORD", "dodici-12345")
    assert scheda.aggiorna(st)[0] == "aggiornata"


def test_scheda_spenta_senza_password_o_cartella(tmp_path: Path, ambiente_scheda: Path,
                                                monkeypatch: pytest.MonkeyPatch) -> None:
    from modules.crm import scheda
    st = CRMStore(tmp_path / "crm.db")
    st.aggiungi_cliente("Mario Rossi")
    monkeypatch.delenv("GAS_CRM_SCHEDA_PASSWORD")  # resta quella delle copie: non basta
    esito, dest = scheda.aggiorna(st)
    assert esito.startswith("spenta") and dest is None
    assert not list(ambiente_scheda.iterdir())  # mai in chiaro, mai senza password
    monkeypatch.setenv("GAS_CRM_SCHEDA_PASSWORD", PW_SCHEDA)
    monkeypatch.setenv("GAS_CRM_BACKUP_CIFRATO_DIR", str(tmp_path / "disco-staccato" / "copie"))
    esito, dest = scheda.aggiorna(st)
    assert esito.startswith("non riuscita") and dest is None
    assert not (tmp_path / "disco-staccato").exists()


def test_scheda_nomi_strani_e_tante_pagine(tmp_path: Path, ambiente_scheda: Path) -> None:
    from modules.crm import scheda
    st = CRMStore(tmp_path / "crm.db")
    st.aggiungi_cliente("Anna (la zia) \\ D'Amico")
    st.aggiungi_cliente("Сергей Иванов")  # fuori da WinAnsi: diventa «?» ma il PDF resta valido
    for i in range(80):
        st.aggiungi_cliente(f"Cliente {i:02d} Prova")
    esito, dest = scheda.aggiorna(st)
    assert esito == "aggiornata" and dest is not None
    testo = _leggi_scheda(dest, PW_SCHEDA)
    assert "Anna (la zia) \\ D'Amico" in testo and "Cliente 79 Prova" in testo
    from pypdf import PdfReader
    r = PdfReader(str(dest))
    r.decrypt(PW_SCHEDA)
    assert len(r.pages) >= 3


def test_scheda_saldi_movimenti_e_promemoria(tmp_path: Path, ambiente_scheda: Path) -> None:
    from modules.crm import scheda
    orologio = Orologio(datetime(2026, 11, 20, 9, 0, tzinfo=timezone.utc))
    st = CRMStore(tmp_path / "crm.db", orologio=orologio)
    sid = st.aggiungi_servizio("conto", "Conto Gestito", "percentuale_profitto", commissione_bp=2000)
    cid = st.aggiungi_cliente("Mario Rossi")
    pid = st.apri_posizione(cid, sid, data="2026-11-01")
    st.registra_movimento(pid, "deposito", 150000, data="2026-11-02")
    st.registra_movimento(pid, "prelievo", 20000, data="2026-11-10")
    st.aggiungi_promemoria("chiamare Mario", "2026-11-22 10:30", cliente_id=cid)
    esito, dest = scheda.aggiorna(st)
    assert esito == "aggiornata" and dest is not None
    testo = _leggi_scheda(dest, PW_SCHEDA)
    assert "capitale 1.300,00 €" in testo and "Capitale totale: 1.300,00 €" in testo
    assert "10/11/2026 prelievo 200,00 €" in testo
    assert "Promemoria: 22/11/2026 10:30 - chiamare Mario" in testo


def test_scheda_comando_e_server(tmp_path: Path, ambiente_scheda: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    """Il server la rifà da solo dopo l'avvio e dopo un cambio dei dati; la riga di comando
    `scheda` la riscrive a richiesta."""
    import argparse
    from modules.crm import __main__ as cli
    db = tmp_path / ".gas_memory_crm.db"
    monkeypatch.setenv("GAS_CRM_DB", str(db))
    st = CRMStore(db)
    st.aggiungi_cliente("Mario Rossi")
    monkeypatch.setattr(server, "SCHEDA_PRIMA_S", 0.1)
    monkeypatch.setattr(server, "SCHEDA_ATTESA_S", 0.2)
    stato = server.Stato(st, TOKEN, regole=REGOLE)
    srv = _avvia_server(stato)
    guardiano = threading.Thread(target=server._guardiano, args=(stato,), daemon=True)
    guardiano.start()
    dest = ambiente_scheda / "Scheda clienti.pdf"
    try:
        limite = time.monotonic() + 15
        while not dest.exists() and time.monotonic() < limite:
            time.sleep(0.1)
        assert dest.exists() and "Mario Rossi" in _leggi_scheda(dest, PW_SCHEDA)
        CRMStore(db).aggiungi_cliente("Luisa Verdi")  # un'altra connessione, come la CLI
        limite = time.monotonic() + 15
        while time.monotonic() < limite:
            if "Luisa Verdi" in _leggi_scheda(dest, PW_SCHEDA):
                break
            time.sleep(0.2)
        assert "Luisa Verdi" in _leggi_scheda(dest, PW_SCHEDA)
    finally:
        _ferma(stato, srv)
        guardiano.join(timeout=10)
    assert cli.cmd_scheda(argparse.Namespace(forza=True)) == 0


def test_scheda_dati_giusti_stornati_futuri_e_mese(tmp_path: Path, ambiente_scheda: Path) -> None:
    """R-864-4/5: i movimenti come i saldi (niente stornati né datati dopo oggi), solo gli
    ultimi 3, e il mese del profitto scritto."""
    from modules.crm import scheda
    orologio = Orologio(datetime(2026, 11, 20, 9, 0, tzinfo=timezone.utc))
    st = CRMStore(tmp_path / "crm.db", orologio=orologio)
    sid = st.aggiungi_servizio("conto", "Conto Gestito", "percentuale_profitto", commissione_bp=2000)
    cid = st.aggiungi_cliente("Mario Rossi")
    pid = st.apri_posizione(cid, sid, data="2026-11-01")
    st.registra_movimento(pid, "deposito", 100000, data="2026-11-02")
    st.registra_movimento(pid, "deposito", 1000, data="2026-11-03")
    st.registra_movimento(pid, "deposito", 2000, data="2026-11-04")
    st.registra_movimento(pid, "deposito", 3000, data="2026-11-05")
    sbagliato = st.registra_movimento(pid, "deposito", 77700, data="2026-11-06")
    st.storna_movimento(sbagliato)
    orologio.avanti(30)  # registrato «nel futuro» rispetto alla scheda di prima
    st.registra_movimento(pid, "deposito", 50000, data="2026-12-15")
    orologio.ora = datetime(2026, 11, 20, 9, 0, tzinfo=timezone.utc)
    esito, dest = scheda.aggiorna(st)
    assert esito == "aggiornata" and dest is not None
    testo = " ".join(_leggi_scheda(dest, PW_SCHEDA).split())  # senza gli a capo del PDF
    assert "777,00" not in testo and "15/12/2026" not in testo and "500,00 €" not in testo
    assert "05/11/2026 deposito 30,00 €; 04/11/2026 deposito 20,00 €; 03/11/2026 deposito 10,00 €" in testo
    assert "02/11/2026" not in testo  # solo gli ultimi 3
    assert "profitto di" in testo and "2026" in testo and "aperto il 01/11/2026" in testo


def test_scheda_impronta_solo_dopo_una_scrittura_riuscita(tmp_path: Path, ambiente_scheda: Path,
                                                          monkeypatch: pytest.MonkeyPatch) -> None:
    from modules.crm import scheda
    st = CRMStore(tmp_path / "crm.db")
    st.aggiungi_cliente("Mario Rossi")

    def rotto(*_a: Any, **_k: Any) -> None:
        raise OSError("disco pieno")
    monkeypatch.setattr(scheda.os, "replace", rotto)
    esito, dest = scheda.aggiorna(st)
    assert esito.startswith("non riuscita") and dest is None
    assert not (tmp_path / scheda.IMPRONTA_FILE).exists()
    assert not list(ambiente_scheda.glob(".*.tmp"))  # niente temporanei lasciati
    monkeypatch.undo()
    monkeypatch.setenv("GAS_CRM_BACKUP_CIFRATO_DIR", str(ambiente_scheda))
    monkeypatch.setenv("GAS_CRM_SCHEDA_PASSWORD", PW_SCHEDA)
    assert scheda.aggiorna(st)[0] == "aggiornata"


def test_scheda_toglie_i_temporanei_vecchi(tmp_path: Path, ambiente_scheda: Path) -> None:
    """R-864-6: i temporanei lasciati da un'interruzione da più di un'ora si tolgono."""
    from modules.crm import scheda
    st = CRMStore(tmp_path / "crm.db")
    st.aggiungi_cliente("Mario Rossi")
    vecchio = ambiente_scheda / ".Scheda clienti.pdf.123-456.tmp"
    nuovo = ambiente_scheda / ".Scheda clienti.pdf.789-1.tmp"
    for f in (vecchio, nuovo):
        f.write_bytes(b"cifrato")
    passato = time.time() - 2 * 3600
    os.utime(vecchio, (passato, passato))
    assert scheda.aggiorna(st)[0] == "aggiornata"
    assert not vecchio.exists() and nuovo.exists()


def test_scheda_mai_dalla_demo_e_comando_che_fallisce(tmp_path: Path, ambiente_scheda: Path,
                                                    monkeypatch: pytest.MonkeyPatch) -> None:
    """R-864-5: la demo (dati inventati) non scrive mai la scheda vera; il comando dice 1 se
    la scheda non riesce."""
    import argparse
    from modules.crm import __main__ as cli
    st = CRMStore(tmp_path / "demo.db")
    st.aggiungi_cliente("Cliente Finto")
    monkeypatch.setattr(server, "SCHEDA_PRIMA_S", 0.0)
    stato = server.Stato(st, TOKEN, demo=True, regole=REGOLE)
    guardiano = threading.Thread(target=server._guardiano, args=(stato,), daemon=True)
    guardiano.start()
    time.sleep(1.5)
    stato.stop.set()
    guardiano.join(timeout=10)
    assert not (ambiente_scheda / "Scheda clienti.pdf").exists()
    monkeypatch.setenv("GAS_CRM_DB", str(tmp_path / "vero.db"))
    monkeypatch.setenv("GAS_CRM_BACKUP_CIFRATO_DIR", str(tmp_path / "disco-staccato" / "copie"))
    assert cli.cmd_scheda(argparse.Namespace(forza=False)) == 1


def test_scheda_password_cambiata_nel_env_col_crm_acceso(tmp_path: Path, ambiente_scheda: Path,
                                                         monkeypatch: pytest.MonkeyPatch) -> None:
    """R-865-1: il CRM sotto launchd legge il .env solo all'avvio; la scheda rilegge la
    password ogni volta, così una password cambiata vale subito (e una tolta spegne)."""
    import gas
    from modules.crm import scheda
    monkeypatch.delenv("GAS_NO_DOTENV")
    monkeypatch.setattr(scheda, "_RADICE", tmp_path)
    env = tmp_path / ".env"
    env.write_text('export GAS_CRM_SCHEDA_PASSWORD="nuova-password-della-scheda" # cambiata\n'
                   "GAS_CRM_SCHEDA_PASSWORD=riga-ripetuta-che-non-vale\n")
    st = CRMStore(tmp_path / "crm.db")
    st.aggiungi_cliente("Mario Rossi")
    esito, dest = scheda.aggiorna(st)  # nell'ambiente c'è ancora la vecchia (PW_SCHEDA)
    assert esito == "aggiornata" and dest is not None
    assert "Mario Rossi" in _leggi_scheda(dest, "nuova-password-della-scheda")
    # tolta dal .env (era venuta da lì all'avvio): la scheda si spegne
    env.write_text("ALTRO=1\n")
    monkeypatch.setattr(gas, "_DOTENV_CARICATE", {"GAS_CRM_SCHEDA_PASSWORD"})
    assert scheda.aggiorna(st)[0].startswith("spenta")


def test_scheda_password_uguale_toglie_quella_gia_scritta(tmp_path: Path, ambiente_scheda: Path,
                                                         monkeypatch: pytest.MonkeyPatch) -> None:
    """R-865-2: se la password delle copie diventa uguale a quella della scheda, la scheda
    già su iCloud (che si aprirebbe con la password delle copie) si toglie."""
    from modules.crm import scheda
    st = CRMStore(tmp_path / "crm.db")
    st.aggiungi_cliente("Mario Rossi")
    esito, dest = scheda.aggiorna(st)
    assert esito == "aggiornata" and dest is not None and dest.exists()
    monkeypatch.setenv("GAS_CRM_BACKUP_PASSWORD", f"  {PW_SCHEDA}  ")  # anche con spazi ai bordi
    assert "uguale" in scheda.aggiorna(st)[0]
    assert not dest.exists()


def test_scheda_movimento_di_oggi_compare(tmp_path: Path, ambiente_scheda: Path) -> None:
    from modules.crm import scheda
    orologio = Orologio(datetime(2026, 11, 20, 9, 0, tzinfo=timezone.utc))
    st = CRMStore(tmp_path / "crm.db", orologio=orologio)
    sid = st.aggiungi_servizio("conto", "Conto Gestito", "percentuale_profitto", commissione_bp=2000)
    pid = st.apri_posizione(st.aggiungi_cliente("Mario Rossi"), sid, data="2026-11-01")
    st.registra_movimento(pid, "deposito", 12300, data="2026-11-20")
    _, dest = scheda.aggiorna(st)
    assert dest is not None and "20/11/2026 deposito 123,00 €" in " ".join(_leggi_scheda(dest, PW_SCHEDA).split())


def _guardiano_con_scheda_finta(st: CRMStore, monkeypatch: pytest.MonkeyPatch, esiti: List[str],
                                durata: float = 0.0) -> Tuple["server.Stato", threading.Thread, Dict[str, int]]:
    from modules.crm import scheda
    conto = {"chiamate": 0, "insieme": 0, "max_insieme": 0}
    blocco = threading.Lock()

    def finta(_st: CRMStore, forza: bool = False) -> Tuple[str, Optional[Path]]:
        with blocco:
            conto["chiamate"] += 1
            conto["insieme"] += 1
            conto["max_insieme"] = max(conto["max_insieme"], conto["insieme"])
        time.sleep(durata)
        with blocco:
            conto["insieme"] -= 1
        return (esiti[min(conto["chiamate"], len(esiti)) - 1], None)
    monkeypatch.setattr(scheda, "aggiorna", finta)
    monkeypatch.setattr(server, "SCHEDA_PRIMA_S", 0.0)
    monkeypatch.setattr(server, "SCHEDA_ATTESA_S", 0.2)
    monkeypatch.setattr(server, "SCHEDA_RIPROVA_S", 0.3)
    stato = server.Stato(st, TOKEN, regole=REGOLE, scan_minuti=60)
    g = threading.Thread(target=server._guardiano, args=(stato,), daemon=True)
    g.start()
    return stato, g, conto


def test_guardiano_riprova_la_scheda_dopo_un_errore(tmp_path: Path, monkeypatch: pytest.MonkeyPatch,
                                                    caplog: pytest.LogCaptureFixture) -> None:
    """R-865-3/4: dopo «non riuscita» si riprova da soli; l'avviso nel registro solo quando
    l'esito cambia (non a ogni riprova)."""
    st = CRMStore(tmp_path / "crm.db")
    with caplog.at_level("WARNING"):
        stato, g, conto = _guardiano_con_scheda_finta(st, monkeypatch, ["non riuscita: disco staccato"])
        limite = time.monotonic() + 10
        while conto["chiamate"] < 3 and time.monotonic() < limite:
            time.sleep(0.05)
        stato.stop.set()
        g.join(timeout=10)
    assert conto["chiamate"] >= 3
    assert caplog.text.count("scheda clienti offline: non riuscita") == 1


def test_guardiano_scheda_mai_due_insieme_e_cambio_non_perso(tmp_path: Path,
                                                            monkeypatch: pytest.MonkeyPatch) -> None:
    db = tmp_path / "crm.db"
    st = CRMStore(db)
    stato, g, conto = _guardiano_con_scheda_finta(st, monkeypatch, ["aggiornata"], durata=3.0)
    try:
        time.sleep(0.4)  # la prima è in corso (e lo resta oltre il giro del guardiano)
        CRMStore(db).aggiungi_cliente("Luisa Verdi")  # cambio mentre gira
        limite = time.monotonic() + 10
        while conto["chiamate"] < 2 and time.monotonic() < limite:
            time.sleep(0.05)
    finally:
        stato.stop.set()
        g.join(timeout=10)
    assert conto["chiamate"] >= 2 and conto["max_insieme"] == 1


def test_guardiano_ricontrolla_la_scheda_ogni_giorno(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    """R-864-4: anche senza cambi dei dati, una volta al giorno (col giro delle copie)."""
    st = CRMStore(tmp_path / "crm.db")
    monkeypatch.setattr(server, "BACKUP_OGNI_S", 0.5)
    monkeypatch.setattr(server, "_copia_giornaliera", lambda _s: None)
    stato, g, conto = _guardiano_con_scheda_finta(st, monkeypatch, ["invariata"])
    try:
        limite = time.monotonic() + 10
        while conto["chiamate"] < 3 and time.monotonic() < limite:
            time.sleep(0.05)
    finally:
        stato.stop.set()
        g.join(timeout=10)
    assert conto["chiamate"] >= 3


# ------------------------------------------- scheda: rinforzi della notte (review #410 e #864–#866)


def test_scheda_aspetta_il_blocco_di_un_altro_processo(tmp_path: Path, ambiente_scheda: Path) -> None:
    """V-2 bot #410: il lock fra processi. Un altro scrittore (la riga di comando o il server
    in un altro processo) tiene il flock: la scheda aspetta, poi scrive."""
    import fcntl
    from modules.crm import scheda
    st = CRMStore(tmp_path / "crm.db")
    st.aggiungi_cliente("Mario Rossi")
    altro = os.open(str(tmp_path / scheda.LOCK_FILE), os.O_RDWR | os.O_CREAT, 0o600)
    fcntl.flock(altro, fcntl.LOCK_EX)  # un secondo file aperto: il flock lo vede come un altro scrittore
    risultato: List[Tuple[str, Optional[Path]]] = []
    filo = threading.Thread(target=lambda: risultato.append(scheda.aggiorna(st)), daemon=True)
    try:
        filo.start()
        filo.join(0.5)
        assert filo.is_alive() and risultato == []  # aspetta
    finally:
        fcntl.flock(altro, fcntl.LOCK_UN)
        os.close(altro)
    filo.join(15)
    assert risultato and risultato[0][0] == "aggiornata"


def test_scheda_a_capo_con_la_larghezza_vera(tmp_path: Path) -> None:
    """V-3 bot #410: il a capo conta la larghezza dei glifi, non i caratteri. Una riga di W
    (le più larghe) si spezza prima di una riga di i (le più strette)."""
    from modules.crm import scheda
    ws = scheda._a_capo("W" * 200, 9, False)
    ii = scheda._a_capo("i" * 200, 9, False)
    assert len(ws) > len(ii)  # la stessa lunghezza in caratteri occupa più spazio con le W
    for riga in ws + ii:
        assert scheda._larghezza_pt(riga, 9, False) <= scheda._LARGHEZZA_UTILE_PT + 0.01
    for riga in scheda._a_capo("Titolo " * 40, 13, True):
        assert scheda._larghezza_pt(riga, 13, True) <= scheda._LARGHEZZA_UTILE_PT + 0.01
    assert scheda._a_capo("", 9, False) == [""]


def test_scheda_password_uguale_a_quella_delle_copie_dall_ambiente(tmp_path: Path, ambiente_scheda: Path,
                                                                   monkeypatch: pytest.MonkeyPatch) -> None:
    """R-866-1: la password delle copie si legge anche dall'ambiente all'avvio. Se la scheda
    prende la stessa password, si rifiuta, anche se nel .env c'è un'altra password."""
    from modules.crm import scheda
    monkeypatch.delenv("GAS_NO_DOTENV", raising=False)
    monkeypatch.setattr(scheda, "_RADICE", tmp_path)
    (tmp_path / ".env").write_text("GAS_CRM_BACKUP_PASSWORD=altra-password-del-file-1\n"
                                   "GAS_CRM_SCHEDA_PASSWORD=una-frase-lunga-della-scheda\n")
    monkeypatch.setenv("GAS_CRM_BACKUP_PASSWORD", "una-frase-lunga-della-scheda")  # all'avvio
    st = CRMStore(tmp_path / "crm.db")
    st.aggiungi_cliente("Mario Rossi")
    esito, dest = scheda.aggiorna(st)
    assert esito.startswith("spenta") and "uguale" in esito and dest is None


def test_scheda_gas_no_dotenv_spegne_la_lettura_del_file(tmp_path: Path, ambiente_scheda: Path,
                                                         monkeypatch: pytest.MonkeyPatch) -> None:
    """R-866-2 (H): con GAS_NO_DOTENV il .env non si legge: vale l'ambiente, anche se il file
    dice un'altra cosa (la barriera dei test)."""
    from modules.crm import scheda
    monkeypatch.setattr(scheda, "_RADICE", tmp_path)
    (tmp_path / ".env").write_text("GAS_CRM_SCHEDA_PASSWORD=password-dal-file-del-mac-1\n")
    monkeypatch.setenv("GAS_NO_DOTENV", "1")
    monkeypatch.setenv("GAS_CRM_SCHEDA_PASSWORD", "password-dall-ambiente-di-prova")
    assert scheda.password() == "password-dall-ambiente-di-prova"


def test_scheda_radice_e_la_cartella_di_gas(tmp_path: Path) -> None:
    """R-866-2 (I): la radice per il .env è la cartella di Gas (quella di __main__.ROOT), non
    una sottocartella: sbagliarla rileggerebbe un .env inesistente senza un test rosso."""
    from modules.crm import __main__ as cli
    from modules.crm import scheda
    assert scheda._RADICE == cli.ROOT


def test_togli_scheda_vecchia_senza_file_non_avvisa(tmp_path: Path, ambiente_scheda: Path,
                                                    monkeypatch: pytest.MonkeyPatch,
                                                    caplog: pytest.LogCaptureFixture) -> None:
    """Cosmetica bot #410: l'avviso «tolta» solo se c'era davvero una scheda da togliere."""
    from modules.crm import scheda
    with caplog.at_level("WARNING"):
        scheda._togli_scheda_vecchia()
    assert "tolta" not in caplog.text
    (ambiente_scheda / scheda.NOME_FILE).write_bytes(b"cifrato")
    with caplog.at_level("WARNING"):
        scheda._togli_scheda_vecchia()
    assert "tolta" in caplog.text and not (ambiente_scheda / scheda.NOME_FILE).exists()


def test_scheda_riprova_non_scavalca_un_cambio_gia_in_attesa(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    """R-866-2 (K): una riprova armata più tardi non deve rimandare un cambio dei dati già
    in attesa. Il prossimo giro è sempre il più vicino dei due."""
    from modules.crm import server
    st = CRMStore(tmp_path / "crm.db")
    stato = server.Stato(st, TOKEN, regole=REGOLE)
    prossimo = server._prossima_scheda(None, 100.0, 120.0)
    assert prossimo == 220.0
    assert server._prossima_scheda(prossimo, 100.0, 3600.0) == 220.0  # la riprova non sposta indietro
    assert server._prossima_scheda(prossimo, 100.0, 60.0) == 160.0  # una riprova più vicina vince
    assert stato.esito_scheda == ""


def test_telefono_spegni_configurazione_illeggibile_e_parziale(tmp_path: Path) -> None:
    """R-862-1: il ramo «errore» dello spegni (configurazione di Tailscale illeggibile) dice
    che non è spento del tutto e esce 2; il finto legge il JSON con un avviso davanti."""
    gas, finti, casa = _gas_ts_finto(tmp_path)
    (tmp_path / "registro.txt.serve").write_text("Warning: client version differs\n{}")
    r, _ = _telefono(gas, finti, casa, tmp_path, "spegni")
    assert r.returncode == 2 and "non riesco a leggere la configurazione" in r.stderr, r.stdout + r.stderr
    assert "OK: accesso" not in r.stdout
    assert "GAS_CRM_NOME_TAILSCALE" not in (gas / ".env").read_text()  # il .env si pulisce comunque


def test_guardiano_ogni_cambio_rimanda_dall_ultimo(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    """R-868-1: la scheda si rifà 2 minuti dopo l'ULTIMO cambio (debounce), non dal primo.
    Durante una raffica di cambi (uno ogni mezzo secondo) non deve partire nessun rifacimento."""
    from modules.crm import scheda
    db = tmp_path / "crm.db"
    st = CRMStore(db)
    conto = {"chiamate": 0, "durante_raffica": 0}
    raffica = {"attiva": True}

    def finta(_st: CRMStore, forza: bool = False) -> Tuple[str, Optional[Path]]:
        conto["chiamate"] += 1
        if raffica["attiva"]:
            conto["durante_raffica"] += 1
        return ("aggiornata", None)
    monkeypatch.setattr(scheda, "aggiorna", finta)
    monkeypatch.setattr(server, "SCHEDA_PRIMA_S", 60.0)  # niente giro di partenza
    monkeypatch.setattr(server, "SCHEDA_ATTESA_S", 2.0)
    monkeypatch.setattr(server, "BACKUP_OGNI_S", 3600.0)
    monkeypatch.setattr(server, "_copia_giornaliera", lambda _s: None)
    stato = server.Stato(st, TOKEN, regole=REGOLE, scan_minuti=60)
    stato.ultimo_backup = time.time()  # niente copia all'avvio, che farebbe un giro spurio
    g = threading.Thread(target=server._guardiano, args=(stato,), daemon=True)
    g.start()
    try:
        time.sleep(1.2)  # il guardiano è partito
        fine = time.monotonic() + 5.0
        n = 0
        while time.monotonic() < fine:
            n += 1
            CRMStore(db).aggiungi_cliente(f"Cliente raffica {n}")  # un cambio ogni mezzo secondo
            time.sleep(0.5)
        raffica["attiva"] = False
        limite = time.monotonic() + 12
        while conto["chiamate"] == 0 and time.monotonic() < limite:
            time.sleep(0.1)
    finally:
        stato.stop.set()
        g.join(timeout=10)
    assert conto["durante_raffica"] == 0, conto
    assert conto["chiamate"] >= 1, conto


def test_telefono_spegni_rilettura_illeggibile_dopo_off_e_parziale(tmp_path: Path) -> None:
    """R-873-3: dopo `serve off` riuscito, se la configurazione non si rilegge, non si dice «spento»."""
    gas, finti, casa = _gas_ts_finto(tmp_path)
    (tmp_path / "registro.txt.serve").write_text(json.dumps({  # configurazione «nostra» di partenza
        "Web": {f"{NOME_TS}:443": {"Handlers": {"/": {"Proxy": "http://127.0.0.1:8770"}}}}}))
    riga_shebang, resto = (finti / "tailscale").read_text().split("\n", 1)
    (finti / "tailscale").write_text(
        riga_shebang + '\n[ "$1" = serve ] && [ "$4" = off ] && { echo "Warning" > "$REGISTRO.serve"; exit 0; }\n' + resto)
    r, _ = _telefono(gas, finti, casa, tmp_path, "spegni")
    assert r.returncode == 2 and "non riesco a rileggere" in r.stderr, r.stdout + r.stderr
    assert "OK: accesso" not in r.stdout


def test_telefono_spegni_off_riuscito_ma_ancora_nostro_e_parziale(tmp_path: Path) -> None:
    """V-1 bot: `serve off` esce con 0 ma la configurazione resta «nostra»: non si dice «spento»."""
    gas, finti, casa = _gas_ts_finto(tmp_path)
    (tmp_path / "registro.txt.serve").write_text(json.dumps({  # configurazione «nostra» che resta
        "Web": {f"{NOME_TS}:443": {"Handlers": {"/": {"Proxy": "http://127.0.0.1:8770"}}}}}))
    riga_shebang, resto = (finti / "tailscale").read_text().split("\n", 1)
    (finti / "tailscale").write_text(
        riga_shebang + '\n[ "$1" = serve ] && [ "$4" = off ] && exit 0\n' + resto)
    r, _ = _telefono(gas, finti, casa, tmp_path, "spegni")
    assert r.returncode == 2 and "ancora acceso" in r.stderr, r.stdout + r.stderr
    assert "OK: accesso" not in r.stdout


# ---------------------------------------- deal per broker (decisioni 24, 26, 27 del 6 e 10 dicembre)


def _deal_base(st: CRMStore) -> Dict[str, int]:
    """Due broker: Alfa (CPA in dollari solo nuovi + rebate) e Beta (CPA in euro con deposito
    minimo + performance fee). Cifre di prova, non quelle vere."""
    alfa = st.aggiungi_broker("Alfa")
    beta = st.aggiungi_broker("Beta", note="conto ECN")
    return {
        "alfa": alfa, "beta": beta,
        "cpa_alfa": st.aggiungi_deal(alfa, "cpa-base", "cpa", "CPA base", valuta="USD",
                                     importo_cents=30_000, lotti_minimi_x100=150),
        "rebate_alfa": st.aggiungi_deal(alfa, "rebate", "rebate", "Rebate personale", importo_cents=700),
        "cpa_beta": st.aggiungi_deal(beta, "cpa", "cpa", "CPA", importo_cents=25_000,
                                     deposito_minimo_cents=1_000_000),
        "pf_beta": st.aggiungi_deal(beta, "pf", "performance_fee", "Performance fee", percentuale_bp=2000),
    }


def test_broker_e_deal_validazioni(st: CRMStore) -> None:
    ids = _deal_base(st)
    with pytest.raises(ErroreCRM, match="esiste già un broker"):
        st.aggiungi_broker("alfa")  # stesso nome, maiuscole diverse
    with pytest.raises(ErroreCRM, match="obbligatorio"):
        st.aggiungi_broker("  ")
    deal = {int(x["id"]): x for x in st.elenco_deal()}
    # di solito una CPA vale solo per clienti nuovi; il resto no
    assert deal[ids["cpa_alfa"]]["solo_clienti_nuovi"] == 1
    assert deal[ids["rebate_alfa"]]["solo_clienti_nuovi"] == 0
    assert deal[ids["cpa_alfa"]]["valuta"] == "USD" and deal[ids["rebate_alfa"]]["valuta"] == "EUR"
    for kw, msg in (
        ({"codice": "x", "tipo": "cpa"}, "CPA: serve l'importo"),
        ({"codice": "x", "tipo": "performance_fee", "importo_cents": 100}, "serve la percentuale"),
        ({"codice": "x", "tipo": "rebate"}, "rebate: serve"),
        ({"codice": "x", "tipo": "bonus", "importo_cents": 1}, "tipo di deal non valido"),
        ({"codice": "x", "tipo": "cpa", "importo_cents": 1, "valuta": "GBP"}, "valuta non valida"),
        ({"codice": "Con Spazi", "tipo": "cpa", "importo_cents": 1}, "codice del deal"),
        ({"codice": "cpa-base", "tipo": "cpa", "importo_cents": 1}, "già un deal con questo codice"),
        ({"codice": "x", "tipo": "cpa", "importo_cents": -5}, "fuori dai limiti"),
        ({"codice": "x", "tipo": "cpa", "importo_cents": 1.5}, "numero intero"),
    ):
        with pytest.raises(ErroreCRM, match=msg):
            st.aggiungi_deal(ids["alfa"], nome="prova", **kw)
    with pytest.raises(ErroreCRM, match="broker inesistente"):
        st.aggiungi_deal(999, "x", "cpa", "prova", importo_cents=1)
    # lo stesso codice su un altro broker va bene
    st.aggiungi_deal(ids["beta"], "cpa-base", "cpa", "Altra CPA", importo_cents=1)
    # rebate in percentuale invece che per lotto
    st.aggiungi_deal(ids["beta"], "rebate-pct", "rebate", "Rebate %", percentuale_bp=150)
    # modifiche: il tipo non cambia, la cifra non si azzera
    with pytest.raises(ErroreCRM, match="non modificabile"):
        st.aggiorna_deal(ids["cpa_alfa"], tipo="rebate")
    with pytest.raises(ErroreCRM, match="CPA: serve l'importo"):
        st.aggiorna_deal(ids["cpa_alfa"], importo_cents=0)
    st.aggiorna_deal(ids["cpa_alfa"], importo_cents=35_000, attivo=False)
    riga = next(x for x in st.elenco_deal(ids["alfa"]) if int(x["id"]) == ids["cpa_alfa"])
    assert riga["importo_cents"] == 35_000 and riga["attivo"] == 0
    with pytest.raises(ErroreCRM, match="deal inesistente"):
        st.aggiorna_deal(999, nome="x")
    st.aggiorna_broker(ids["beta"], nome="Beta Markets", attivo=False, note=None)
    assert [b["nome"] for b in st.elenco_broker()] == ["Alfa", "Beta Markets"]
    with pytest.raises(ErroreCRM, match="non modificabile"):
        st.aggiorna_broker(ids["beta"], creato_il="ieri")
    # il DB stesso rifiuta un deal senza la sua cifra, anche scritto a mano
    with sqlite3.connect(str(st.db_path)) as con, pytest.raises(sqlite3.IntegrityError):
        con.execute("INSERT INTO crm_deal (broker_id, codice, tipo, nome, creato_il, aggiornato_il) "
                    "VALUES (?, 'zero', 'cpa', 'zero', 'x', 'x')", (ids["alfa"],))
    # nel diario niente cifre, solo id
    testi = " ".join(e["descrizione"] for e in st.eventi(n=50))
    assert "Nuovo deal #" in testi and "300" not in testi and "35000" not in testi


def test_broker_del_cliente_attuale_e_storico(st: CRMStore, orologio: Orologio) -> None:
    ids = _deal_base(st)
    cid = st.aggiungi_cliente("Mario Rossi", telefono="+390000000001")
    assert st.periodi_broker(cid) == []
    # storico prima: era su Beta da gennaio a marzo
    st.aggiungi_periodo_broker(cid, ids["beta"], "2026-01-10", "2026-03-01")
    for args, msg in (
        ((ids["beta"], "2026-02-01", "2026-04-01"), "si accavallano"),
        ((ids["alfa"], "2026-03-02", "2026-03-01"), "la fine viene prima"),
        ((ids["alfa"], "2026-06-01", "2026-07-01"), "futuro"),  # oggi è il 20-06
        ((999, "2025-01-01", "2025-02-01"), "broker inesistente"),
    ):
        with pytest.raises(ErroreCRM, match=msg):
            st.aggiungi_periodo_broker(cid, *args)
    with pytest.raises(ErroreCRM, match="altro broker"):
        st.aggiungi_periodo_broker(cid, ids["alfa"], "2025-01-01", "2025-02-01", deal_id=ids["cpa_beta"])
    # i periodi si toccano ma non si accavallano: dal 1° marzo su Alfa
    pa = st.cambia_broker(cid, ids["alfa"], dal="2026-03-01", deal_id=ids["cpa_alfa"])
    with pytest.raises(ErroreCRM, match="già su questo broker"):
        st.cambia_broker(cid, ids["alfa"], deal_id=ids["cpa_alfa"])
    with pytest.raises(ErroreCRM, match="prima dell'arrivo"):
        st.cambia_broker(cid, ids["beta"], dal="2026-02-01")
    with pytest.raises(ErroreCRM, match="futuro"):
        st.cambia_broker(cid, ids["beta"], dal="2026-06-21")
    with pytest.raises(ErroreCRM, match="cliente inesistente"):
        st.cambia_broker(999, ids["beta"])
    # stesso broker, deal diverso: si apre un periodo nuovo (oggi)
    st.cambia_broker(cid, ids["alfa"], deal_id=ids["rebate_alfa"])
    periodi = st.periodi_broker(cid)
    assert [(p["broker_id"], p["dal"], p["al"]) for p in periodi] == [
        (ids["beta"], "2026-01-10", "2026-03-01"), (ids["alfa"], "2026-03-01", "2026-06-20"),
        (ids["alfa"], "2026-06-20", None)]
    # un solo broker attuale, anche scrivendo a mano nel DB
    with sqlite3.connect(str(st.db_path)) as con, pytest.raises(sqlite3.IntegrityError):
        con.execute("INSERT INTO crm_clienti_broker (cliente_id, broker_id, dal, creato_il) "
                    "VALUES (?, ?, '2026-06-01', 'x')", (cid, ids["beta"]))
    orologio.avanti(10)
    st.lascia_broker(cid)
    assert all(p["al"] is not None for p in st.periodi_broker(cid))
    with pytest.raises(ErroreCRM, match="non ha un broker attuale"):
        st.lascia_broker(cid)
    # un periodo scritto per errore si toglie; resta scritto nella storia
    st.cancella_periodo_broker(pa)
    assert len(st.periodi_broker(cid)) == 2
    with pytest.raises(ErroreCRM, match="periodo inesistente"):
        st.cancella_periodo_broker(pa)
    storia = [e["descrizione"] for e in st.eventi(cid)]
    assert any("tolto il periodo sul broker" in t and "2026-03-01" in t for t in storia)
    assert all("Mario" not in t for t in storia)  # il diario è immutabile: niente nomi


def test_cpa_possibili_e_vista_per_broker(st: CRMStore) -> None:
    srv = servizi_base(st)
    ids = _deal_base(st)
    mario, _ = cliente_contento(st, srv)  # 20.000 € di capitale nel CRM
    anna = st.aggiungi_cliente("Anna Neri", telefono="+390000000002")
    luca = st.aggiungi_cliente("Luca Verdi", telefono="+390000000003")
    st.aggiorna_cliente(luca, stato="perso")
    st.aggiungi_periodo_broker(mario, ids["beta"], "2025-01-01", "2025-06-01")
    st.cambia_broker(mario, ids["alfa"], dal="2025-06-01")
    d = dati(st)
    # Mario: già su Alfa, già stato su Beta (CPA solo nuovi) → nessuna CPA possibile
    cpa = analisi.cpa_possibili(d, mario)
    # tutte e due impossibili: prima l'euro (Beta), poi il dollaro
    assert [(x["broker_nome"], x["possibile"]) for x in cpa] == [("Beta", False), ("Alfa", False)]
    motivi = {x["broker_nome"]: x["motivo"] for x in cpa}
    assert motivi["Alfa"] == "è già su questo broker"
    assert "ci è già stato (dal 01/01/2025 al 01/06/2025)" in motivi["Beta"]
    # Anna: nuova ovunque; la CPA di Beta (euro) chiede 10.000 € e lei ne ha 0 nel CRM
    cpa = analisi.cpa_possibili(d, anna)
    assert [x["possibile"] for x in cpa] == [True, True]
    assert cpa[0]["broker_nome"] == "Alfa"  # prima chi non ha problemi di deposito
    beta = cpa[1]
    assert beta["deposito_ok"] is False and "mancano 10.000,00 €" in beta["condizioni"][0]
    assert cpa[0]["deposito_ok"] is None and "almeno 1,5 lotti" in cpa[0]["condizioni"]
    # se la CPA di Beta non è «solo nuovi», Mario la può fare; col deposito che basta
    st.aggiorna_deal(ids["cpa_beta"], solo_clienti_nuovi=False, deposito_minimo_cents=2_000_000)
    cpa = {x["broker_nome"]: x for x in analisi.cpa_possibili(dati(st), mario)}
    assert cpa["Beta"]["possibile"] and cpa["Beta"]["deposito_ok"] is True
    # deal o broker spenti non si propongono
    st.aggiorna_deal(ids["cpa_alfa"], attivo=False)
    st.aggiorna_broker(ids["beta"], attivo=False)
    assert analisi.cpa_possibili(dati(st), anna) == []
    # vista per broker: clienti di adesso, capitale; senza broker esclusi i persi
    v = analisi.vista_broker(dati(st))
    per_nome = {b["nome"]: b for b in v["broker"]}
    assert [c["nome"] for c in per_nome["Alfa"]["clienti"]] == ["Mario Rossi"]
    assert per_nome["Alfa"]["capitale_cents"] == 2_000_000 and per_nome["Beta"]["clienti"] == []
    assert [x["tipo"] for x in per_nome["Alfa"]["deal"]] == ["cpa", "rebate"]
    assert [c["nome"] for c in v["senza_broker"]] == ["Anna Neri"]
    # la riga del cliente nella panoramica porta il broker attuale
    righe = {r["nome"]: r for r in analisi.panoramica(dati(st))["clienti"]}
    assert righe["Mario Rossi"]["broker"] == {"id": ids["alfa"], "nome": "Alfa", "dal": "2025-06-01"}
    assert righe["Anna Neri"]["broker"] is None


def test_importa_broker_deal_tutto_o_niente_e_senza_doppioni(st: CRMStore) -> None:
    from modules.crm.__main__ import voci_da_json
    testo = json.dumps({"broker": [
        {"nome": "Alfa", "deal": [
            {"codice": "cpa-base", "tipo": "cpa", "nome": "CPA base", "valuta": "$", "importo": "300",
             "deposito_minimo": "500", "lotti_minimi": "1,5"},
            {"codice": "rebate", "tipo": "rebate", "nome": "Rebate", "importo": "7,50"}]},
        {"nome": "Beta", "note": "ECN", "deal": [
            {"codice": "pf", "tipo": "performance_fee", "nome": "PF", "percentuale": "20%"}]}]})
    voci = voci_da_json(testo)
    assert voci[0]["deal"][0] == {"codice": "cpa-base", "tipo": "cpa", "nome": "CPA base", "valuta": "USD",
                                  "importo_cents": 30_000, "deposito_minimo_cents": 50_000,
                                  "lotti_minimi_x100": 150}
    assert st.importa_broker_deal(voci) == {"broker_nuovi": 2, "broker_aggiornati": 0, "deal_nuovi": 3,
                                            "deal_aggiornati": 0, "deal_invariati": 0}
    # rilanciato uguale: niente doppioni
    assert st.importa_broker_deal(voci)["deal_invariati"] == 3
    assert len(st.elenco_broker()) == 2 and len(st.elenco_deal()) == 3
    # aggiornamento: nome del broker riconosciuto senza badare alle maiuscole
    voci2 = voci_da_json(json.dumps({"broker": [{"nome": "ALFA", "deal": [
        {"codice": "rebate", "tipo": "rebate", "importo": "8"},
        {"codice": "cpa-2", "tipo": "cpa", "nome": "CPA nuova", "importo": "400"}]}]}))
    assert st.importa_broker_deal(voci2) == {"broker_nuovi": 0, "broker_aggiornati": 0, "deal_nuovi": 1,
                                             "deal_aggiornati": 1, "deal_invariati": 0}
    # TUTTO O NIENTE: un errore nel secondo broker non lascia scritto il primo
    prima = (st.elenco_broker(), st.elenco_deal())
    male = voci_da_json(json.dumps({"broker": [
        {"nome": "Gamma", "deal": [{"codice": "c", "tipo": "cpa", "nome": "ok", "importo": "100"}]},
        {"nome": "Alfa", "deal": [{"codice": "cpa-base", "tipo": "rebate", "importo": "1"}]}]}))
    with pytest.raises(ErroreCRM, match="Alfa.*cpa-base.*il tipo di un deal non cambia"):
        st.importa_broker_deal(male)
    assert (st.elenco_broker(), st.elenco_deal()) == prima
    for corpo, msg in (
        ('{"broker": [{"nome": "X", "deal": [{"codice": "c", "tipo": "cpa", "nome": "n", "importi": "1"}]}]}',
         "campi sconosciuti: importi"),
        ('{"broker": [{"nome": "X", "deal": [{"codice": "c", "tipo": "cpa", "nome": "n", "importo": 300.5}]}]}',
         "scrivilo come testo"),
        ('{"broker": [{"nome": "X", "deal": [{"codice": "c", "tipo": "cpa", "valuta": "GBP"}]}]}',
         "valuta: EUR o USD"),
        ('{"broker": [{"nome": "X", "colore": "blu"}]}', "campi sconosciuti: colore"),
        ('{"deal": []}', "serve un oggetto"),
        ('{"broker": [', "JSON non valido"),
    ):
        with pytest.raises(ErroreCRM, match=msg):
            voci_da_json(corpo)
    for corpo, msg in (
        ('{"broker": [{"nome": "X"}, {"nome": "x"}]}', "ripetuto"),
        ('{"broker": [{"nome": "X", "deal": [{"codice": "c", "tipo": "cpa", "nome": "n"}]}]}',
         "CPA: serve l'importo"),
        ('{"broker": [{"nome": "X", "deal": [{"codice": "c", "tipo": "cpa", "nome": "n", "importo": "1"},'
         '{"codice": "C", "tipo": "cpa", "nome": "n", "importo": "1"}]}]}', "codice ripetuto"),
        ('{"broker": []}', "nessun broker"),
    ):
        with pytest.raises(ErroreCRM, match=msg):
            st.importa_broker_deal(voci_da_json(corpo))
    assert (st.elenco_broker(), st.elenco_deal()) == prima


def test_cli_deal_importa_ed_elenco(tmp_path: Path, monkeypatch: pytest.MonkeyPatch,
                                    capsys: pytest.CaptureFixture) -> None:
    import io
    from modules.crm import __main__ as cli
    db = tmp_path / ".gas_memory_crm.db"
    monkeypatch.setenv("GAS_CRM_DB", str(db))
    corpo = json.dumps({"broker": [{"nome": "Alfa", "deal": [
        {"codice": "cpa-base", "tipo": "cpa", "nome": "CPA base", "valuta": "USD", "importo": "300",
         "deposito_minimo": "500", "lotti_minimi": "1"}]}]})
    monkeypatch.setattr(sys, "stdin", io.StringIO(corpo))
    assert cli.main(["deal-importa"]) == 0
    assert "Broker: 1 nuovi" in capsys.readouterr().out
    f = tmp_path / "deal.json"
    f.write_text(corpo, encoding="utf-8")
    assert cli.main(["deal-importa", str(f)]) == 0
    assert "1 già uguali" in capsys.readouterr().out
    f.write_text('{"broker": [{"nome": "Beta", "deal": [{"codice": "x", "tipo": "cpa", "nome": "n"}]}]}')
    assert cli.main(["deal-importa", str(f)]) == 1
    assert "nessun dato scritto" in capsys.readouterr().out
    assert cli.main(["deal-importa", str(tmp_path / "manca.json")]) == 1
    assert cli.main(["deal-elenco"]) == 0
    uscita = capsys.readouterr().out
    assert "Alfa — clienti adesso: 0" in uscita
    assert ("CPA 300,00 $ per cliente (deposito minimo 500,00 $; almeno 1 lotti; "
            "solo clienti nuovi sul broker)") in uscita
    assert "Beta" not in uscita


def test_server_broker_e_deal(avviato) -> None:
    stato, c, _ = avviato
    c.post("/api/login", {"token": TOKEN})
    st = stato.store
    ids = _deal_base(st)
    cid = c.post("/api/clienti", {"nome": "Mario Rossi", "telefono": "+39 000 000 0001"})[2]["risultato"]["id"]
    codice, _, r = c.post("/api/broker", {"nome": "Gamma"})
    assert codice == 200 and r["risultato"]["id"] > 0
    assert c.post("/api/broker", {"nome": "gamma"})[0] == 400
    assert c.post("/api/broker", {"nome": {"x": 1}})[0] == 400  # non testo: rifiutato, non convertito
    assert c.post("/api/broker/aggiorna", {"id": ids["beta"], "note": "", "attivo": False})[0] == 200
    assert c.post("/api/broker/aggiorna", {"id": ids["beta"], "attivo": "no"})[0] == 400
    # dalla dashboard non si scrivono le cifre dei deal (decisione 27: le inserisce l'agente)
    assert c.post("/api/deal", {"broker_id": ids["alfa"]})[0] == 404
    assert c.post("/api/clienti/broker/storico", {"cliente_id": cid, "broker_id": ids["beta"],
                                                  "dal": "2025-01-01", "al": "2025-03-01"})[0] == 200
    codice, _, err = c.post("/api/clienti/broker/storico", {"cliente_id": cid, "broker_id": ids["beta"]})
    assert codice == 400 and "data" in err["errore"]
    assert c.post("/api/clienti/broker", {"cliente_id": cid, "broker_id": ids["alfa"],
                                          "deal_id": str(ids["rebate_alfa"]), "dal": "2026-01-01"})[0] == 200
    codice, _, err = c.post("/api/clienti/broker", {"cliente_id": cid, "broker_id": ids["alfa"],
                                                    "deal_id": ids["rebate_alfa"]})
    assert codice == 400 and "già su questo broker" in err["errore"]
    vista = c.get("/api/stato")[2]["broker"]
    alfa = next(b for b in vista["broker"] if b["nome"] == "Alfa")
    assert [x["deal_nome"] for x in alfa["clienti"]] == ["Rebate personale"]
    assert {x["codice"] for x in alfa["deal"]} == {"cpa-base", "rebate"}
    scheda = c.get(f"/api/cliente?id={cid}")[2]["broker"]
    assert [p["broker_nome"] for p in scheda["storico"]] == ["Alfa", "Beta"]
    assert scheda["storico"][0]["al"] is None
    # Beta è spento: resta solo la CPA di Alfa, dove è già
    assert [(x["broker_nome"], x["possibile"]) for x in scheda["cpa"]] == [("Alfa", False)]
    assert c.post("/api/clienti/broker/lascia", {"cliente_id": cid})[0] == 200
    assert c.post("/api/clienti/broker/lascia", {"cliente_id": cid})[0] == 400
    vecchio = scheda["storico"][1]["id"]
    assert c.post("/api/clienti/broker/cancella", {"id": vecchio})[0] == 200
    assert len(c.get(f"/api/cliente?id={cid}")[2]["broker"]["storico"]) == 1


def test_le_cifre_dei_deal_non_vanno_ai_testi_per_i_clienti(st: CRMStore) -> None:
    """Le cifre dei deal restano nella dashboard: né nel contesto che va a Claude per
    scrivere al cliente, né nelle consultazioni di Gas (lì solo il nome del broker)."""
    from modules.crm import agente, scrittore
    srv = servizi_base(st)
    ids = _deal_base(st)
    cid, _ = cliente_contento(st, srv)
    st.cambia_broker(cid, ids["beta"], dal="2026-04-01", deal_id=ids["cpa_beta"])
    pid = st.crea_proposta(cid, "referral", "manuale:1", "motivo", "testo")
    contesto = json.dumps(scrittore.contesto(st, st.proposta(pid)), ensure_ascii=False)
    for vietato in ("Beta", "CPA", "250", "10.000", "deal", "broker"):
        assert vietato not in contesto
    scheda = agente.consulta(st, "cliente", "Mario")
    assert "Broker attuale: Beta (dal 2026-04-01)" in scheda
    assert "250" not in scheda and "CPA" not in scheda


def test_scheda_offline_mostra_il_broker_attuale(tmp_path: Path, ambiente_scheda: Path) -> None:
    from modules.crm import scheda
    orologio = Orologio(datetime(2026, 11, 20, 9, 0, tzinfo=timezone.utc))
    st = CRMStore(tmp_path / "crm.db", orologio=orologio)
    b = st.aggiungi_broker("Alfa")
    st.aggiungi_deal(b, "cpa", "cpa", "CPA", importo_cents=31_700)
    cid = st.aggiungi_cliente("Mario Rossi")
    st.cambia_broker(cid, b, dal="2026-11-02")
    esito, dest = scheda.aggiorna(st)
    assert esito == "aggiornata" and dest is not None
    testo = _leggi_scheda(dest, PW_SCHEDA)
    assert "Broker: Alfa (dal 02/11/2026)" in testo and "317" not in testo


def test_demo_ha_broker_e_deal_inventati(tmp_path: Path) -> None:
    from modules.crm.demo import popola
    s = CRMStore(tmp_path / "demo.db")
    popola(s, oggi=date.today())
    assert [b["nome"] for b in s.elenco_broker()] == ["Broker Demo Alfa", "Broker Demo Beta",
                                                      "Broker Demo Gamma"]
    assert all("(DEMO)" in x["nome"] for x in s.elenco_deal())
    d = analisi.costruisci(s.fotografia(), s.oggi())
    v = analisi.vista_broker(d)
    assert v["senza_broker"] and sum(len(b["clienti"]) for b in v["broker"]) + len(v["senza_broker"]) == 26


def test_riserve_review_961_broker(tmp_path: Path, ambiente_scheda: Path, monkeypatch: pytest.MonkeyPatch,
                                   capsys: pytest.CaptureFixture) -> None:
    """R-961CRM-1: il broker attuale si legge dal periodo aperto, non dall'ordine; R-961CRM-2:
    il file con le cifre non può stare nella cartella di Gas; nomi dei broker senza doppioni
    per spazi o maiuscole accentate."""
    from modules.crm import __main__ as cli
    from modules.crm import scheda
    orologio = Orologio(datetime(2026, 11, 20, 9, 0, tzinfo=timezone.utc))
    st = CRMStore(tmp_path / "crm.db", orologio=orologio)
    alfa = st.aggiungi_broker("Alfa")
    gamma = st.aggiungi_broker("Gamma")
    cid = st.aggiungi_cliente("Mario Rossi")
    st.cambia_broker(cid, alfa, dal="2026-11-02")
    # un periodo di un giorno solo, scritto dopo: oggi il CRM non lo accetta più (bot #466 V-1),
    # quindi entra da SQL come dato vecchio. Con l'ordine vecchio (per (dal, id), dal più
    # recente) Gamma verrebbe prima; il broker attuale è quello col periodo aperto (R-964CRM-1)
    with sqlite3.connect(tmp_path / "crm.db") as con:
        con.execute("INSERT INTO crm_clienti_broker (cliente_id, broker_id, dal, al, creato_il) "
                    "VALUES (?, ?, '2026-11-02', '2026-11-02', '2026-11-20T09:00:00+00:00')", (cid, gamma))
    d = analisi.costruisci(st.fotografia(), st.oggi())
    storico = analisi.storico_broker(d, cid)
    assert [(p["broker_nome"], p["al"]) for p in storico] == [("Alfa", None), ("Gamma", "2026-11-02")]
    esito, dest = scheda.aggiorna(st)
    assert esito == "aggiornata" and dest is not None
    assert "Broker: Alfa (dal 02/11/2026)" in _leggi_scheda(dest, PW_SCHEDA)
    # nomi: spazi ripetuti e maiuscole (anche accentate) non fanno un broker nuovo
    for doppione in ("  alfa ", "ALFA", "Gamma"):
        with pytest.raises(ErroreCRM, match="esiste già un broker"):
            st.aggiungi_broker(doppione)
    eta = st.aggiungi_broker("Èta  Markets")
    assert next(b["nome"] for b in st.elenco_broker() if b["id"] == eta) == "Èta Markets"
    with pytest.raises(ErroreCRM, match="esiste già un broker"):
        st.aggiungi_broker("èta markets")
    with pytest.raises(ErroreCRM, match="esiste già un broker"):
        st.aggiorna_broker(gamma, nome="ÈTA MARKETS")
    st.aggiorna_broker(eta, nome="Èta Markets")  # rinominare se stesso va bene
    conti = st.importa_broker_deal([{"nome": "èta   MARKETS", "note": "ok", "deal": []}])
    assert conti["broker_nuovi"] == 0 and conti["broker_aggiornati"] == 1
    # R-961CRM-2: il JSON con le cifre dentro la cartella di Gas viene rifiutato
    casa = tmp_path / "gas"
    casa.mkdir()
    monkeypatch.setattr(cli, "ROOT", casa)
    monkeypatch.setenv("GAS_CRM_DB", str(tmp_path / ".gas_memory_crm.db"))
    corpo = '{"broker": [{"nome": "Zeta", "deal": [{"codice": "c", "tipo": "cpa", "nome": "n", "importo": "1"}]}]}'
    dentro = casa / "sub" / "deal.json"
    dentro.parent.mkdir()
    dentro.write_text(corpo)
    assert cli.main(["deal-importa", str(dentro)]) == 1
    assert "nella cartella di Gas" in capsys.readouterr().out
    fuori = tmp_path / "deal.json"
    fuori.write_text(corpo)
    assert cli.main(["deal-importa", str(fuori)]) == 0


def test_riserve_bot_466_broker(tmp_path: Path, monkeypatch: pytest.MonkeyPatch,
                                capsys: pytest.CaptureFixture) -> None:
    """Bot #466: V-1 niente periodi di zero giorni (il cambio nel giorno d'arrivo corregge il
    broker attuale e la CPA «solo clienti nuovi» del broker sbagliato resta possibile); V-2 il
    file con le cifre nella cartella di Gas è rifiutato anche con maiuscole diverse; V-3
    «0,00» vale zero; nomi dei broker in forma NFKC."""
    from modules.crm import __main__ as cli
    orologio = Orologio(datetime(2026, 11, 20, 9, 0, tzinfo=timezone.utc))
    st = CRMStore(tmp_path / "crm.db", orologio=orologio)
    ids = _deal_base(st)
    cid = st.aggiungi_cliente("Mario Rossi")
    # segnato per errore su Alfa oggi, corretto su Beta lo stesso giorno
    pid = st.cambia_broker(cid, ids["alfa"])
    assert st.cambia_broker(cid, ids["beta"], deal_id=ids["cpa_beta"]) == pid
    periodi = st.periodi_broker(cid)
    assert [(p["broker_id"], p["deal_id"], p["dal"], p["al"]) for p in periodi] == [
        (ids["beta"], ids["cpa_beta"], "2026-11-20", None)]
    d = analisi.costruisci(st.fotografia(), st.oggi())
    cpa_alfa = next(c for c in analisi.cpa_possibili(d, cid) if c["deal_id"] == ids["cpa_alfa"])
    assert cpa_alfa["possibile"] is True
    assert any("corretto il broker attuale" in e["descrizione"] for e in st.eventi(cid))
    with pytest.raises(ErroreCRM, match="già su questo broker"):
        st.cambia_broker(cid, ids["beta"], deal_id=ids["cpa_beta"])
    with pytest.raises(ErroreCRM, match="altro broker"):
        st.cambia_broker(cid, ids["alfa"], deal_id=ids["cpa_beta"])
    # zero giorni: né lasciando il broker il giorno d'arrivo né come periodo passato
    with pytest.raises(ErroreCRM, match="stesso giorno"):
        st.lascia_broker(cid)
    with pytest.raises(ErroreCRM, match="almeno un giorno"):
        st.aggiungi_periodo_broker(cid, ids["alfa"], "2026-10-01", "2026-10-01")
    st.aggiungi_periodo_broker(cid, ids["alfa"], "2026-10-01", "2026-10-02")
    # un cambio in un giorno successivo chiude il periodo come prima
    orologio.ora = datetime(2026, 11, 22, 9, 0, tzinfo=timezone.utc)
    st.cambia_broker(cid, ids["alfa"], deal_id=ids["rebate_alfa"])
    assert [(p["broker_id"], p["al"]) for p in st.periodi_broker(cid)] == [
        (ids["alfa"], "2026-10-02"), (ids["beta"], "2026-11-22"), (ids["alfa"], None)]
    # V-3: lo zero scritto con i decimali
    for zero in ("0", "0,00", "0.00", " € 0 ", "", 0, None):
        assert cli._importo_o_zero(zero) == 0
    assert cli._importo_o_zero("1.500") == 150_000
    voci = cli.voci_da_json('{"broker": [{"nome": "Zeta", "deal": [{"codice": "c", "tipo": "cpa", '
                            '"nome": "n", "importo": "300", "deposito_minimo": "0,00"}]}]}')
    assert voci[0]["deal"][0]["deposito_minimo_cents"] == 0
    # NFKC: larghezza piena e accento scomposto non fanno un broker nuovo
    with pytest.raises(ErroreCRM, match="esiste già un broker"):
        st.aggiungi_broker("\uff21\uff4c\uff46\uff41")  # «Ａｌｆａ»
    eta = st.aggiungi_broker("E\u0300ta")  # «È» scomposta
    assert next(b["nome"] for b in st.elenco_broker() if b["id"] == eta) == "\u00c8ta"
    with pytest.raises(ErroreCRM, match="esiste già un broker"):
        st.aggiungi_broker("\u00e8ta")
    # R-964CRM-2: la lunghezza si conta dopo la normalizzazione (U+FDFA diventa 18 caratteri)
    with pytest.raises(ErroreCRM, match="troppo lungo"):
        st.aggiungi_broker("\ufdfa" * 120)
    # V-2: la cartella di Gas scritta con maiuscole diverse resta la cartella di Gas
    casa = (tmp_path / "Gas").resolve()
    casa.mkdir()
    monkeypatch.setattr(cli, "ROOT", casa)
    monkeypatch.setenv("GAS_CRM_DB", str(tmp_path / ".gas_memory_crm.db"))
    assert cli.main(["deal-importa", str(casa).swapcase() + "/deal.json"]) == 1
    assert "nella cartella di Gas" in capsys.readouterr().out


def test_annullare_un_cambio_di_broker_riapre_il_periodo(tmp_path: Path) -> None:
    """Bot #466 su 14a42075, V-1: tornare al broker di prima con la data del cambio riapre il
    suo periodo (niente soggiorno spezzato in due), sia annullando subito il cambio sia dopo
    aver tolto con ✕ il periodo sbagliato. Con un deal diverso resta un periodo nuovo."""
    orologio = Orologio(datetime(2026, 11, 20, 9, 0, tzinfo=timezone.utc))
    st = CRMStore(tmp_path / "crm.db", orologio=orologio)
    ids = _deal_base(st)
    a, b = ids["alfa"], ids["beta"]
    # 1) cambio sbagliato annullato lo stesso giorno
    c1 = st.aggiungi_cliente("Mario Rossi")
    zid = st.cambia_broker(c1, a, dal="2026-10-01")
    st.cambia_broker(c1, b)
    assert st.cambia_broker(c1, a) == zid
    assert [(p["broker_id"], p["dal"], p["al"]) for p in st.periodi_broker(c1)] == [(a, "2026-10-01", None)]
    assert any("periodo riaperto" in e["descrizione"] for e in st.eventi(c1))
    d = analisi.costruisci(st.fotografia(), st.oggi())
    assert analisi.broker_attuale(d, c1)["dal"] == "2026-10-01"
    # 2) periodo sbagliato tolto con ✕, poi il broker di prima segnato con la data del cambio
    c2 = st.aggiungi_cliente("Luca Bianchi")
    zid2 = st.cambia_broker(c2, a, dal="2026-10-01")
    sbagliato = st.cambia_broker(c2, b, dal="2026-11-10")
    st.cancella_periodo_broker(sbagliato)
    assert st.cambia_broker(c2, a, dal="2026-11-10") == zid2
    assert [(p["broker_id"], p["dal"], p["al"]) for p in st.periodi_broker(c2)] == [(a, "2026-10-01", None)]
    # 3) stesso broker ma deal diverso: è un cambio vero, il periodo vecchio resta chiuso
    c3 = st.aggiungi_cliente("Anna Verdi")
    st.cambia_broker(c3, a, dal="2026-10-01", deal_id=ids["cpa_alfa"])
    st.cambia_broker(c3, b)
    st.cambia_broker(c3, a, deal_id=ids["rebate_alfa"])
    assert [(p["broker_id"], p["deal_id"], p["dal"], p["al"]) for p in st.periodi_broker(c3)] == [
        (a, ids["cpa_alfa"], "2026-10-01", "2026-11-20"), (a, ids["rebate_alfa"], "2026-11-20", None)]


def test_riserve_verifica_esterna_466_seconda(st: CRMStore) -> None:
    """Verifica esterna #466 su 14a42075: V-1 performance fee al massimo 100%; V-2 un importo
    enorme dice «troppo grande», non «mancante»."""
    alfa = st.aggiungi_broker("Alfa")
    st.aggiungi_deal(alfa, "pf", "performance_fee", "Performance fee", percentuale_bp=10_000)
    with pytest.raises(ErroreCRM, match="al massimo 100%"):
        st.aggiungi_deal(alfa, "pf2", "performance_fee", "Performance fee", percentuale_bp=15_000)
    with pytest.raises(ErroreCRM, match="al massimo 100%"):
        st.importa_broker_deal([{"nome": "Alfa", "deal": [
            {"codice": "pf3", "tipo": "performance_fee", "nome": "PF", "percentuale_bp": 15_000}]}])
    st.aggiungi_deal(alfa, "rb", "rebate", "Rebate", percentuale_bp=15_000)  # il tetto vale solo per la fee
    with pytest.raises(ErroreCRM, match="troppo grande"):
        parse_importo("9" * 30)
    with pytest.raises(ErroreCRM, match="mancante"):
        parse_importo("  ")


# ------------------------------------------- analisi del 19-12: correzioni del CRM


def _due_copy(st: CRMStore) -> Tuple[int, int, int, int, int]:
    """Cliente con Copy A e Copy B (10.000 € ciascuna dal 1° gennaio), commissione pagata su A."""
    a = st.aggiungi_servizio("copy-a", "Copy A", "percentuale_profitto", commissione_bp=2500)
    b = st.aggiungi_servizio("copy-b", "Copy B", "percentuale_profitto", commissione_bp=2500)
    cid = st.aggiungi_cliente("Mario Rossi", telefono="+390000000091", consenso_marketing=True)
    pa = st.apri_posizione(cid, a, data="2026-01-01", capitale_iniziale_cents=1_000_000)
    pb = st.apri_posizione(cid, b, data="2026-01-01", capitale_iniziale_cents=1_000_000)
    return a, b, cid, pa, pb


def test_aumento_non_cita_il_profitto_di_un_altro_servizio(st: CRMStore) -> None:
    """Analisi del 19-12 (MEDIA): A rende nei mesi chiusi, a giugno guadagna solo B. La proposta
    di aumento su A non deve dire «con Copy A questo mese sei già a +1.500 €»."""
    a, _b, _cid, pa, pb = _due_copy(st)
    for giorno in ("2026-03-20", "2026-04-20", "2026-05-20"):
        st.registra_movimento(pa, "profitto", 30_000, data=giorno)
    st.registra_movimento(pa, "commissione", 7_500, data="2026-05-25")
    st.registra_movimento(pb, "profitto", 150_000, data="2026-06-10")
    esito = motore.scansiona(st, regole=REGOLE)
    p = st.proposta(esito.create[0])
    assert p is not None and p["tipo"] == "aumento_capitale" and p["servizio_id"] == a
    assert "1.500" not in p["messaggio"]  # il profitto di B non finisce sotto il nome di A
    assert "Copy A" in p["messaggio"] and "I risultati passati" not in p["messaggio"]  # testo neutro
    assert "1.500 €" in p["motivo"]  # all'operatore il profitto del mese resta detto


def test_cross_sell_non_cita_il_profitto_di_un_servizio_in_pausa(st: CRMStore) -> None:
    """Analisi del 19-12 (MEDIA): il profitto di maggio è di B, poi messa in pausa. Il cross_sell
    non deve dire «a maggio con Copy A hai chiuso a +1.500 €». Con i testi approvati (decisione
    39) il servizio non si nomina più: si cita il risultato del cliente nel mese, che è vero."""
    st.aggiungi_servizio("sala", "Sala Segnali", "fisso_mensile", commissione_fissa_cents=9_900)
    _a, _b, _cid, pa, pb = _due_copy(st)
    st.registra_movimento(pa, "commissione", 7_500, data="2026-05-25")
    st.registra_movimento(pb, "profitto", 150_000, data="2026-05-20")
    st.cambia_stato_posizione(pb, "in_pausa", data="2026-06-01")
    esito = motore.scansiona(st, regole=REGOLE)
    p = st.proposta(esito.create[0])
    assert p is not None and p["tipo"] == "cross_sell"
    assert "Copy A" not in p["messaggio"] and "Copy B" not in p["messaggio"]
    assert "a maggio hai chiuso a +1.500 €" in p["messaggio"]


def test_cross_sell_cita_il_risultato_del_cliente_senza_servizio(st: CRMStore) -> None:
    """Testi approvati (decisione 39): il risultato è quello del cliente, senza nomi di servizi."""
    srv = servizi_base(st)
    cliente_contento(st, srv)
    p = st.proposta(motore.scansiona(st, regole=REGOLE).create[0])
    assert p is not None and p["tipo"] == "cross_sell"
    assert "a maggio hai chiuso a +1.500 €" in p["messaggio"] and "Copy" not in p["messaggio"]


def test_cli_posizione_capitale_sbagliato_non_apre_la_posizione(
        tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    """Analisi del 19-12: un capitale scritto male non lascia la posizione aperta senza soldi."""
    from modules.crm import __main__ as cli
    db = tmp_path / "crm.db"
    s = CRMStore(db)
    srv = servizi_base(s)
    cid = s.aggiungi_cliente("Anna", telefono="+390000000092")
    monkeypatch.setenv("GAS_CRM_DB", str(db))
    assert cli.main(["posizione", "--cliente", str(cid), "--servizio", "oro",
                     "--capitale", "10.000,5x"]) == 1
    assert s.posizioni(cid) == []
    assert cli.main(["posizione", "--cliente", str(cid), "--servizio", "oro",
                     "--capitale", "10.000"]) == 0
    assert [m["importo_cents"] for m in s.movimenti(cid)] == [1_000_000]
    assert [p["servizio_id"] for p in s.posizioni(cid)] == [srv["oro"]]


def test_db_del_crm_leggibile_solo_dal_proprietario(tmp_path: Path) -> None:
    db = tmp_path / "crm.db"
    CRMStore(db)
    assert (db.stat().st_mode & 0o777) == 0o600
    db.chmod(0o644)  # un DB già creato prima della correzione si sistema al primo avvio
    CRMStore(db)
    assert (db.stat().st_mode & 0o777) == 0o600


def test_corpo_chunked_rifiutato_e_connessione_chiusa(avviato) -> None:
    """Analisi del 19-12: un POST «chunked» non lascia il corpo da leggere come richiesta dopo."""
    _, c, _ = avviato
    nascosta = f"GET /api/sessione HTTP/1.1\r\nHost: 127.0.0.1:{c.porta}\r\n\r\n"
    corpo = f"{len(nascosta):x}\r\n{nascosta}\r\n0\r\n\r\n".encode()
    testa = (f"POST /api/login HTTP/1.1\r\nHost: 127.0.0.1:{c.porta}\r\nX-Gas-CRM: 1\r\n"
             "Content-Type: application/json\r\nTransfer-Encoding: chunked\r\n\r\n").encode()
    risposta = _risposte_su_un_socket(c.porta, testa + corpo)
    assert _codici(risposta) == [b"411"]
    assert b"Connection: close" in risposta


@pytest.mark.parametrize("scarto", [-(24 * 3600.0) - 5, 3600.0])
def test_copia_giornaliera_sull_orologio_vero(tmp_path: Path, monkeypatch: pytest.MonkeyPatch,
                                              scarto: float) -> None:
    """Analisi del 19-12: la copia si decide su time.time(), non sul monotonic che si ferma
    quando il Mac dorme. Ultima copia «ieri» sull'orologio vero → copia subito; ultima copia
    «nel futuro» (orologio tornato indietro, R-1068CRM-3) → copia subito anche lei."""
    st = CRMStore(tmp_path / "crm.db")
    copie: List[int] = []
    monkeypatch.setattr(server, "_copia_giornaliera", lambda _s: copie.append(1))
    monkeypatch.setattr(server, "SCHEDA_PRIMA_S", 3600.0)
    stato = server.Stato(st, TOKEN, regole=REGOLE, scan_minuti=60)
    stato.ultimo_backup = time.time() + scarto
    g = threading.Thread(target=server._guardiano, args=(stato,), daemon=True)
    g.start()
    try:
        limite = time.monotonic() + 5
        while not copie and time.monotonic() < limite:
            time.sleep(0.05)
    finally:
        stato.stop.set()
        g.join(timeout=10)
    assert copie and stato.ultimo_backup > time.time() - 60


def test_scelta_a_mano_con_mese_in_perdita_testo_neutro(st: CRMStore) -> None:
    """R-1068CRM-4: scelta a mano, mese del cliente in perdita (A +500, B -600): niente numeri
    nel messaggio, come dice il motivo («nessun profitto recente da citare»)."""
    st.aggiungi_servizio("sala", "Sala Segnali", "fisso_mensile", commissione_fissa_cents=9_900)
    _a, _b, cid, pa, pb = _due_copy(st)
    st.registra_movimento(pa, "profitto", 50_000, data="2026-06-10")
    st.registra_movimento(pb, "perdita", 60_000, data="2026-06-12")
    d = analisi.costruisci(st.fotografia(), st.oggi())  # type: ignore[arg-type]
    dec = motore.valuta_cliente(d, cid, REGOLE, manuale=True)
    assert dec.azione is not None, dec.esclusione
    assert "500" not in dec.azione.messaggio and "Copy A" in dec.azione.messaggio
    assert "mese in corso in perdita" in dec.azione.motivo


# ---------------------------------------------------------------------- lista e invio (canale C)
# Decisioni 29-40 dell'operatore: un solo ok sulla lista, testi approvati (il 3 è il principale),
# invio dal Mac acceso solo con GAS_CRM_WHATSAPP_AUTO=1. WhatsApp qui è sempre finto.


@pytest.fixture(autouse=True)
def _ambiente_invio_pulito(monkeypatch: pytest.MonkeyPatch) -> None:
    """R-1087CRM-4: le impostazioni dell'invio esportate nella shell non cambiano i test."""
    for nome in ("GAS_CRM_WHATSAPP_AUTO", "GAS_CRM_INVIO_ORE", "GAS_CRM_INVIO_PAUSA",
                 "GAS_CRM_INVII_PER_LOTTO", "GAS_CRM_LOTTO_MINUTI", "GAS_CRM_NUMERO_PROVA"):
        monkeypatch.delenv(nome, raising=False)


class CanaleFinto:
    nome = "whatsapp_mac"

    def __init__(self, guasto_al: Optional[int] = None) -> None:
        self.mandati: List[Tuple[str, str]] = []
        self.aperti: List[Tuple[str, str]] = []
        self.guasto_al = guasto_al

    def controlla(self) -> None:
        return None

    def controlla_permesso(self) -> None:
        self.permesso_controllato = True

    bloccato = False

    def schermo_bloccato(self) -> bool:
        return self.bloccato

    def apri(self, telefono: str, testo: str) -> None:
        self.aperti.append((telefono, testo))

    def invia(self, telefono: str, testo: str) -> None:
        from modules.crm.invio import ErroreInvio
        if self.guasto_al is not None and len(self.mandati) + 1 == self.guasto_al:
            raise ErroreInvio("WhatsApp non era in primo piano: Invio NON premuto")
        self.mandati.append((telefono, testo))


def _tre_clienti(st: CRMStore, n: int = 3) -> List[int]:
    srv = servizi_base(st)
    for i in range(n):
        cliente_contento(st, srv, nome=f"Cliente {i}", telefono=f"+39000000010{i}")
    return motore.scansiona(st, regole=REGOLE).create


def _ore10() -> datetime:
    return datetime(2026, 6, 20, 10, 0, tzinfo=timezone.utc)


def test_testi_approvati_livelli_e_maiuscola() -> None:
    t1 = messaggi.componi("cross_sell", 1, "Mario Rossi", "maggio 2026", 150_000)
    t2 = messaggi.componi("cross_sell", 2, "Mario Rossi", "maggio 2026", 150_000)
    t3 = messaggi.componi("cross_sell", 3, "Mario Rossi", "maggio 2026", 150_000)
    assert t1.startswith("Ciao Mario, come stai? Ho visto che a maggio hai chiuso a +1.500 €")
    assert "costi e rischi compresi" in t1
    # V-3 della #551: dopo «!» il periodo comincia con la maiuscola
    assert t2.startswith("Ciao Mario! A maggio hai chiuso a +1.500 €: bel lavoro")
    assert "Ciao Mario, ti faccio una domanda veloce" in t3 and "a maggio hai chiuso" in t3
    for t in (t1, t2, t3):
        assert "Oro" not in t and t.endswith(messaggi.RIGA_STOP)
    assert messaggi.modello_di("cross_sell", 1, 150_000) == "cross_sell:1:d39"
    assert messaggi.modello_di("cross_sell", 7, 150_000) == "cross_sell:3:d39"
    assert messaggi.modello_di("cross_sell", 1, 0) == "cross_sell:neutro:v1"
    assert messaggi.modello_di("referral", 2, 1) == "referral:2:v1"
    assert "referral:2:v1" not in messaggi.MODELLI_APPROVATI
    with pytest.raises(KeyError):
        messaggi.modello_di("spam", 1, 1)


def test_modello_si_perde_quando_il_testo_cambia(st: CRMStore) -> None:
    pids = _tre_clienti(st)
    assert all(st.proposta(p)["modello"] == "cross_sell:1:d39" for p in pids)
    st.aggiorna_messaggio(pids[0], "Ciao, testo scritto a mano", nota="riscritto")
    assert st.proposta(pids[0])["modello"] is None
    with pytest.raises(ErroreCRM):
        st.crea_proposta(st.proposta(pids[1])["cliente_id"], "referral", "altra", "motivo",
                         "testo", modello="non valido!")


def test_migrazione_aggiunge_la_colonna_modello(tmp_path: Path) -> None:
    db = tmp_path / "vecchio.db"
    CRMStore(db)
    con = sqlite3.connect(db)
    con.execute("ALTER TABLE crm_proposte DROP COLUMN modello")
    con.commit()
    con.close()
    s = CRMStore(db)
    assert s.available
    con = sqlite3.connect(db)
    assert "modello" in {r[1] for r in con.execute("PRAGMA table_info(crm_proposte)")}
    con.close()


def test_lista_prepara_solo_testi_approvati_e_contattabili(st: CRMStore) -> None:
    from modules.crm import invio
    pids = _tre_clienti(st)
    st.aggiorna_messaggio(pids[0], "Ciao, testo scritto a mano", nota="riscritto")
    c2 = st.proposta(pids[2])["cliente_id"]
    st.aggiorna_cliente(c2, opt_out=True)
    esito = invio.prepara_lista(st)
    righe = st.righe_lista(esito["id"])
    assert [r["proposta_id"] for r in righe] == [pids[1]]
    assert pids[0] in esito["escluse"] and pids[2] in esito["escluse"]
    testo = invio.testo_lista(st, esito["id"])
    # solo nome e proposta (decisione 33): niente telefono, niente cifre, niente testo
    assert "Cliente 1" in testo and "+39" not in testo and "€" not in testo
    assert "come stai" not in testo
    # una lista nuova annulla quella ancora da approvare
    nuova = invio.prepara_lista(st)
    assert st.lista(esito["id"])["stato"] == "annullata" and nuova["id"] != esito["id"]


def test_lista_togli_approva_annulla(st: CRMStore) -> None:
    from modules.crm import invio
    pids = _tre_clienti(st)
    lid = invio.prepara_lista(st)["id"]
    st.togli_da_lista(lid, pids[0])
    assert [r["proposta_id"] for r in st.righe_lista(lid)] == pids[1:]
    with pytest.raises(ErroreCRM):
        st.togli_da_lista(lid, pids[0])
    st.approva_lista(lid)
    assert st.lista(lid)["stato"] == "approvata"
    with pytest.raises(ErroreCRM):
        st.togli_da_lista(lid, pids[1])     # dopo l'ok non si tocca più
    with pytest.raises(ErroreCRM):
        st.approva_lista(lid)
    st.annulla_lista(lid)
    assert st.lista(lid)["stato"] == "annullata"
    with pytest.raises(ErroreCRM):
        st.annulla_lista(lid)


def test_invio_spento_non_manda_niente(st: CRMStore, monkeypatch: pytest.MonkeyPatch) -> None:
    from modules.crm import invio
    monkeypatch.delenv("GAS_CRM_WHATSAPP_AUTO", raising=False)
    _tre_clienti(st)
    lid = invio.prepara_lista(st)["id"]
    st.approva_lista(lid)
    canale = CanaleFinto()
    with pytest.raises(ErroreCRM, match="spento"):
        invio.invia_lista(st, lid, canale, regole=REGOLE, adesso=_ore10, dormi=lambda s: None)
    assert canale.mandati == []
    assert all(p["stato"] == "da_approvare" for p in st.proposte())


def test_invio_senza_ok_non_parte(st: CRMStore, monkeypatch: pytest.MonkeyPatch) -> None:
    from modules.crm import invio
    monkeypatch.setenv("GAS_CRM_WHATSAPP_AUTO", "1")
    _tre_clienti(st)
    lid = invio.prepara_lista(st)["id"]
    canale = CanaleFinto()
    with pytest.raises(ErroreCRM, match="approvata"):
        invio.invia_lista(st, lid, canale, regole=REGOLE, adesso=_ore10, dormi=lambda s: None)
    assert canale.mandati == []


def test_invio_manda_tutta_la_lista_con_le_pause(st: CRMStore,
                                                 monkeypatch: pytest.MonkeyPatch) -> None:
    from modules.crm import invio
    monkeypatch.setenv("GAS_CRM_WHATSAPP_AUTO", "1")
    monkeypatch.delenv("GAS_CRM_INVIO_PAUSA", raising=False)
    pids = _tre_clienti(st)
    lid = invio.prepara_lista(st)["id"]
    st.approva_lista(lid)
    canale = CanaleFinto()
    pause: List[float] = []
    esito = invio.invia_lista(st, lid, canale, regole=REGOLE, adesso=_ore10, dormi=pause.append,
                              casuale=lambda a, b: a)
    assert esito.inviate == pids and esito.finita and esito.errore is None
    assert [t for t, _ in canale.mandati] == ["+390000000100", "+390000000101", "+390000000102"]
    assert canale.mandati[0][1] == st.proposta(pids[0])["messaggio"]
    assert pause == [45, 45]           # tra un messaggio e l'altro, non dopo l'ultimo
    assert all(st.proposta(p)["stato"] == "inviata" and st.proposta(p)["canale"] == "whatsapp_mac"
               for p in pids)
    assert st.lista(lid)["stato"] == "chiusa"
    assert all(r["esito"] == "inviata" for r in st.righe_lista(lid))


def test_invio_salta_testo_cambiato_e_stop_del_cliente(st: CRMStore,
                                                      monkeypatch: pytest.MonkeyPatch) -> None:
    from modules.crm import invio
    monkeypatch.setenv("GAS_CRM_WHATSAPP_AUTO", "1")
    pids = _tre_clienti(st)
    lid = invio.prepara_lista(st)["id"]
    st.approva_lista(lid)
    # dopo l'ok: un testo riscritto e un cliente che chiede STOP
    st.aggiorna_messaggio(pids[0], "Ciao, testo diverso", nota="riscritto")
    st.aggiorna_cliente(st.proposta(pids[1])["cliente_id"], opt_out=True)
    canale = CanaleFinto()
    esito = invio.invia_lista(st, lid, canale, regole=REGOLE, adesso=_ore10, dormi=lambda s: None)
    assert esito.inviate == [pids[2]] and set(esito.saltate) == {pids[0], pids[1]}
    assert "testo è cambiato" in esito.saltate[pids[0]]
    assert len(canale.mandati) == 1 and esito.finita
    assert st.proposta(pids[0])["stato"] == "da_approvare"


def test_invio_si_ferma_al_primo_errore_e_riprende(st: CRMStore,
                                                   monkeypatch: pytest.MonkeyPatch) -> None:
    from modules.crm import invio
    monkeypatch.setenv("GAS_CRM_WHATSAPP_AUTO", "1")
    pids = _tre_clienti(st)
    lid = invio.prepara_lista(st)["id"]
    st.approva_lista(lid)
    esito = invio.invia_lista(st, lid, CanaleFinto(guasto_al=2), regole=REGOLE, adesso=_ore10,
                              dormi=lambda s: None)
    assert esito.inviate == [pids[0]] and "primo piano" in (esito.errore or "")
    righe = {r["proposta_id"]: r for r in st.righe_lista(lid)}
    assert righe[pids[1]]["esito"] == "errore" and righe[pids[2]]["esito"] is None
    # la riga in errore NON si rimanda da sola (meglio un messaggio perso che uno doppio)
    canale = CanaleFinto()
    esito2 = invio.invia_lista(st, lid, canale, regole=REGOLE, adesso=_ore10, dormi=lambda s: None)
    assert esito2.inviate == [pids[2]] and esito2.finita
    assert [t for t, _ in canale.mandati] == ["+390000000102"]


def test_invio_stop_di_emergenza_orario_e_tetto(st: CRMStore,
                                                monkeypatch: pytest.MonkeyPatch) -> None:
    from modules.crm import invio
    monkeypatch.setenv("GAS_CRM_WHATSAPP_AUTO", "1")
    monkeypatch.setenv("GAS_CRM_INVIO_ORE", "9-20")
    pids = _tre_clienti(st)
    lid = invio.prepara_lista(st)["id"]
    st.approva_lista(lid)
    canale = CanaleFinto()
    invio.accendi_stop(st)
    esito = invio.invia_lista(st, lid, canale, regole=REGOLE, adesso=_ore10, dormi=lambda s: None)
    assert "stop di emergenza" in (esito.errore or "") and canale.mandati == []
    assert invio.spegni_stop(st) and not invio.spegni_stop(st)
    notte = lambda: datetime(2026, 6, 20, 22, 0, tzinfo=timezone.utc)  # noqa: E731
    esito = invio.invia_lista(st, lid, canale, regole=REGOLE, adesso=notte, dormi=lambda s: None)
    assert "orario" in (esito.errore or "") and canale.mandati == []
    stretta = motore.Regole(pausa_giorni=7, max_messaggi_30g=4, invii_per_lotto=2, lotto_minuti=60)
    esito = invio.invia_lista(st, lid, canale, regole=stretta, adesso=_ore10, dormi=lambda s: None)
    assert esito.inviate == pids[:2] and "anti-blocco" in (esito.errore or "")
    assert not esito.finita and st.lista(lid)["stato"] == "approvata"
    esito = invio.invia_lista(st, lid, canale, regole=REGOLE, adesso=_ore10, dormi=lambda s: None,
                              max_messaggi=0)
    assert "messaggi chiesti" in (esito.errore or "")


def test_ore_e_pause_sbagliate_tornano_ai_default(monkeypatch: pytest.MonkeyPatch) -> None:
    from modules.crm import invio
    monkeypatch.setenv("GAS_CRM_INVIO_ORE", "20-9")
    assert invio.ore_invio() == (9, 20)
    monkeypatch.setenv("GAS_CRM_INVIO_ORE", "8-21")
    assert invio.ore_invio() == (8, 21)
    monkeypatch.setenv("GAS_CRM_INVIO_PAUSA", "5-10")
    assert invio.pause_invio() == (45, 120)
    monkeypatch.setenv("GAS_CRM_INVIO_PAUSA", "60-90")
    assert invio.pause_invio() == (60, 90)
    monkeypatch.setenv("GAS_CRM_WHATSAPP_AUTO", "si")
    assert not invio.interruttore_acceso()


FERMO_LUNGO = '| "HIDIdleTime" = 900000000000'   # 900 s senza tastiera né mouse (ioreg)


class _Esito:
    def __init__(self, rc: int, err: str = "", out: str = FERMO_LUNGO) -> None:
        self.returncode, self.stderr, self.stdout = rc, err, out


def test_canale_mac_comandi_e_errori(tmp_path: Path) -> None:
    from modules.crm.invio import CanaleWhatsAppMac, ErroreInvio
    app = tmp_path / "WhatsApp.app"
    app.mkdir()
    comandi: List[List[str]] = []
    risposte = [_Esito(0), _Esito(0), _Esito(0)]

    def esegui(cmd: List[str]) -> _Esito:
        comandi.append(cmd)
        return risposte.pop(0)

    c = CanaleWhatsAppMac(esegui=esegui, dormi=lambda s: None, app=app, piattaforma="darwin")
    c.invia("+390000000001", "Ciao & STOP?\nriga")
    assert comandi[0][:3] == ["open", "-a", str(app)]
    assert comandi[0][3] == "whatsapp://send?phone=390000000001&text=Ciao%20%26%20STOP%3F%0Ariga"
    assert comandi[1] == ["/usr/sbin/ioreg", "-c", "IOHIDSystem"]
    assert comandi[2][:2] == ["osascript", "-e"] and "key code 36" in comandi[2][2]
    assert 'is not "WhatsApp"' in comandi[2][2]
    with pytest.raises(ErroreInvio, match="numero"):
        c.invia("3331234567", "x")
    risposte[:] = [_Esito(0), _Esito(0), _Esito(1, "execution error: WhatsApp non in primo piano (7001)")]
    with pytest.raises(ErroreInvio, match="primo piano"):
        c.invia("+390000000001", "x")
    risposte[:] = [_Esito(0), _Esito(0), _Esito(1, "System Events got an error: osascript is not allowed "
                                                   "assistive access. (-1002)")]
    with pytest.raises(ErroreInvio, match="Accessibilità"):
        c.invia("+390000000001", "x")
    risposte[:] = [_Esito(1)]
    with pytest.raises(ErroreInvio, match="non si è aperto"):
        c.invia("+390000000001", "x")
    with pytest.raises(ErroreInvio, match="solo sul Mac"):
        CanaleWhatsAppMac(esegui=esegui, app=app, piattaforma="linux").controlla()
    with pytest.raises(ErroreInvio, match="non è installato"):
        CanaleWhatsAppMac(esegui=esegui, app=tmp_path / "manca.app", piattaforma="darwin").controlla()


def test_prova_con_interruttore_spento_non_preme_invio(monkeypatch: pytest.MonkeyPatch) -> None:
    from modules.crm import invio
    monkeypatch.delenv("GAS_CRM_WHATSAPP_AUTO", raising=False)
    c = CanaleFinto()
    assert "NON premuto" in invio.prova(c, "+390000000001")
    assert c.aperti and c.mandati == []
    monkeypatch.setenv("GAS_CRM_WHATSAPP_AUTO", "1")
    # R-1087CRM-7: con lo stop di emergenza acceso la prova non preme Invio
    assert "stop di emergenza" in invio.prova(c, "+390000000001", stop=True) and c.mandati == []
    # V-1 del bot su eccfbe8f: con l'invio acceso solo al numero di prova dell'operatore
    with pytest.raises(ErroreCRM, match="GAS_CRM_NUMERO_PROVA"):
        invio.prova(c, "+390000000001")
    monkeypatch.setenv("GAS_CRM_NUMERO_PROVA", "+39 000 000 0002")
    with pytest.raises(ErroreCRM, match="GAS_CRM_NUMERO_PROVA"):
        invio.prova(c, "+390000000001")
    assert c.mandati == []
    assert "mandato" in invio.prova(c, "+390000000002") and len(c.mandati) == 1


def test_cli_lista(tmp_path: Path, monkeypatch: pytest.MonkeyPatch,
                   capsys: pytest.CaptureFixture[str]) -> None:
    from modules.crm import __main__ as cli
    db = tmp_path / ".gas_memory_crm.db"
    s = CRMStore(db, orologio=Orologio(INIZIO))
    pids = _tre_clienti(s)
    # la CLI usa l'orologio vero: le proposte risultano scritte oggi (altrimenti sono testi di
    # un mese passato e restano fuori dalla lista, V-3 della verifica esterna #554)
    con = sqlite3.connect(db)
    con.execute("UPDATE crm_proposte SET creata_il = ?",
                (datetime.now().astimezone().isoformat(timespec="seconds"),))
    con.commit()
    con.close()
    monkeypatch.setenv("GAS_CRM_DB", str(db))
    monkeypatch.delenv("GAS_CRM_WHATSAPP_AUTO", raising=False)
    assert cli.main(["lista-prepara"]) == 0
    out = capsys.readouterr().out
    assert "Lista #1 (da approvare): 3 messaggi" in out and "+39" not in out
    assert cli.main(["lista-togli", "1", str(pids[0])]) == 0
    assert cli.main(["lista-approva", "1"]) == 0
    assert cli.main(["lista-mostra"]) == 0
    assert "(approvata): 2 messaggi" in capsys.readouterr().out
    assert cli.main(["lista-invia", "1"]) == 1         # interruttore spento: niente parte
    assert "spento" in capsys.readouterr().out
    assert cli.main(["invio-stop"]) == 0 and (tmp_path / ".gas_crm_invio_stop").exists()
    assert cli.main(["invio-riprendi"]) == 0 and not (tmp_path / ".gas_crm_invio_stop").exists()
    assert cli.main(["lista-annulla", "1"]) == 0


def test_invio_fino_in_fondo_aspetta_il_tetto_e_riprende(st: CRMStore, orologio: Orologio,
                                                         monkeypatch: pytest.MonkeyPatch) -> None:
    from modules.crm import invio
    monkeypatch.setenv("GAS_CRM_WHATSAPP_AUTO", "1")
    pids = _tre_clienti(st)
    lid = invio.prepara_lista(st)["id"]
    st.approva_lista(lid)
    stretta = motore.Regole(pausa_giorni=7, max_messaggi_30g=4, invii_per_lotto=2, lotto_minuti=60)
    canale = CanaleFinto()
    attese: List[float] = []

    def dormi(s: float) -> None:
        attese.append(s)
        orologio.ora = orologio.ora + timedelta(seconds=s)

    avvisi: List[str] = []
    esito = invio.invia_lista_fino_in_fondo(st, lid, canale, dormi=dormi, avvisa=avvisi.append,
                                            regole=stretta, adesso=_ore10, casuale=lambda a, b: a)
    assert esito.inviate == pids and esito.finita and esito.errore is None
    assert avvisi and "Riprovo tra 10 minuti" in avvisi[0]
    assert attese.count(invio.ATTESA_GIRO_SECONDI) >= 1
    # lista chiusa: errore vero, si ferma subito senza aspettare
    assert st.lista(lid)["stato"] == "chiusa"
    attese.clear()
    esito = invio.invia_lista_fino_in_fondo(st, lid, canale, dormi=dormi, avvisa=avvisi.append)
    assert "approvata" in (esito.errore or "") and not esito.attesa and attese == []


def test_invio_si_ferma_se_la_lista_viene_annullata_durante(st: CRMStore,
                                                           monkeypatch: pytest.MonkeyPatch) -> None:
    """R-1087CRM-1: un «Non va bene» dato mentre l'invio è in corso ferma i messaggi dopo."""
    from modules.crm import invio
    monkeypatch.setenv("GAS_CRM_WHATSAPP_AUTO", "1")
    pids = _tre_clienti(st)
    lid = invio.prepara_lista(st)["id"]
    st.approva_lista(lid)

    class AnnullaDopoIlPrimo(CanaleFinto):
        def invia(self, telefono: str, testo: str) -> None:
            super().invia(telefono, testo)
            st.annulla_lista(lid)

    canale = AnnullaDopoIlPrimo()
    esito = invio.invia_lista(st, lid, canale, regole=REGOLE, adesso=_ore10, dormi=lambda s: None)
    assert esito.inviate == [pids[0]] and len(canale.mandati) == 1
    assert "annullata" in (esito.errore or "") and not esito.finita
    assert st.proposta(pids[1])["stato"] == "da_approvare"


def test_invio_testo_cambiato_nell_attimo_della_transizione(st: CRMStore) -> None:
    """R-1087CRM-3: l'impronta si ricontrolla dentro la transazione che segna l'invio."""
    from modules.crm import invio
    pids = _tre_clienti(st)
    imp = invio.impronta(st.proposta(pids[0])["messaggio"])
    st.aggiorna_messaggio(pids[0], "Ciao, testo cambiato all'ultimo", nota="riscritto")
    with pytest.raises(ErroreCRM, match="testo è cambiato"):
        st.transiziona_proposta(pids[0], "inviata", autore="sistema", canale="whatsapp_mac",
                                impronta_attesa=imp)
    assert st.proposta(pids[0])["stato"] == "da_approvare"
    imp1 = invio.impronta(st.proposta(pids[1])["messaggio"])
    assert st.transiziona_proposta(pids[1], "inviata", autore="sistema", canale="whatsapp_mac",
                                   impronta_attesa=imp1)["stato"] == "inviata"


def test_invio_salta_chi_resta_senza_numero(st: CRMStore, monkeypatch: pytest.MonkeyPatch) -> None:
    """R-1087CRM-5: il numero si controlla prima di segnare l'invio."""
    from modules.crm import invio
    monkeypatch.setenv("GAS_CRM_WHATSAPP_AUTO", "1")
    pids = _tre_clienti(st)
    lid = invio.prepara_lista(st)["id"]
    st.approva_lista(lid)
    st.aggiorna_cliente(st.proposta(pids[0])["cliente_id"], telefono=None)
    esito = invio.invia_lista(st, lid, CanaleFinto(), regole=REGOLE, adesso=_ore10,
                              dormi=lambda s: None)
    assert "numero" in esito.saltate[pids[0]] and esito.inviate == pids[1:]
    assert st.proposta(pids[0])["stato"] == "da_approvare"


def test_canale_mac_comando_bloccato_non_fa_crash(tmp_path: Path) -> None:
    """R-1087CRM-2: osascript fermo sul permesso di macOS (timeout) o comando che non parte
    diventano un errore dell'invio, mai un traceback."""
    from modules.crm.invio import CanaleWhatsAppMac, ErroreInvio
    app = tmp_path / "WhatsApp.app"
    app.mkdir()
    chiamate: List[List[str]] = []

    def bloccato(cmd: List[str]) -> _Esito:
        chiamate.append(cmd)
        if cmd[0] == "osascript":
            raise subprocess.TimeoutExpired(cmd, 60)
        return _Esito(0)

    c = CanaleWhatsAppMac(esegui=bloccato, dormi=lambda s: None, app=app, piattaforma="darwin")
    with pytest.raises(ErroreInvio, match="60 secondi"):
        c.invia("+390000000001", "x")

    def non_parte(cmd: List[str]) -> _Esito:
        raise FileNotFoundError(2, "No such file")

    c = CanaleWhatsAppMac(esegui=non_parte, dormi=lambda s: None, app=app, piattaforma="darwin")
    with pytest.raises(ErroreInvio, match="non partito"):
        c.invia("+390000000001", "x")


def test_invio_timeout_del_canale_segna_errore_e_si_ferma(st: CRMStore, tmp_path: Path,
                                                          monkeypatch: pytest.MonkeyPatch) -> None:
    from modules.crm import invio
    monkeypatch.setenv("GAS_CRM_WHATSAPP_AUTO", "1")
    pids = _tre_clienti(st)
    lid = invio.prepara_lista(st)["id"]
    st.approva_lista(lid)
    app = tmp_path / "WhatsApp.app"
    app.mkdir()

    def esegui(cmd: List[str]) -> _Esito:
        if cmd[0] == "osascript" and len(cmd) == 4:     # lo script che preme Invio
            raise subprocess.TimeoutExpired(cmd, 60)
        return _Esito(0)                                # apertura e controllo del permesso ok

    canale = invio.CanaleWhatsAppMac(esegui=esegui, dormi=lambda s: None, app=app,
                                     piattaforma="darwin")
    esito = invio.invia_lista(st, lid, canale, regole=REGOLE, adesso=_ore10, dormi=lambda s: None)
    assert esito.inviate == [] and "60 secondi" in (esito.errore or "")
    righe = {r["proposta_id"]: r for r in st.righe_lista(lid)}
    assert righe[pids[0]]["esito"] == "errore" and righe[pids[1]]["esito"] is None


def test_stop_non_scrivibile_da_errore_chiaro(st: CRMStore, monkeypatch: pytest.MonkeyPatch) -> None:
    from modules.crm import invio

    def rotto(*_a: Any, **_k: Any) -> None:
        raise PermissionError(13, "Permission denied")

    monkeypatch.setattr(Path, "write_text", rotto)
    with pytest.raises(ErroreCRM, match="stop non acceso"):
        invio.accendi_stop(st)


def test_invio_passa_l_impronta_alla_transizione(st: CRMStore,
                                                 monkeypatch: pytest.MonkeyPatch) -> None:
    """R-1088CRM-1: il testo cambia DENTRO la transizione (dopo i controlli di invia_lista):
    lo store lo rifiuta solo se invia_lista gli passa l'impronta, e il canale non manda nulla."""
    from modules.crm import invio
    monkeypatch.setenv("GAS_CRM_WHATSAPP_AUTO", "1")
    pids = _tre_clienti(st)
    lid = invio.prepara_lista(st)["id"]
    st.approva_lista(lid)
    vera = st.transiziona_proposta

    def transizione_con_cambio(pid: int, *a: Any, **k: Any) -> Dict[str, Any]:
        if pid == pids[0]:
            con = sqlite3.connect(st.db_path)
            con.execute("UPDATE crm_proposte SET messaggio = 'Ciao, testo cambiato' WHERE id = ?",
                        (pid,))
            con.commit()
            con.close()
        return vera(pid, *a, **k)

    monkeypatch.setattr(st, "transiziona_proposta", transizione_con_cambio)
    canale = CanaleFinto()
    esito = invio.invia_lista(st, lid, canale, regole=REGOLE, adesso=_ore10, dormi=lambda s: None)
    assert "testo è cambiato" in esito.saltate[pids[0]]
    assert all("testo cambiato" not in testo for _, testo in canale.mandati)
    assert st.proposta(pids[0])["stato"] == "da_approvare" and esito.inviate == pids[1:]


def test_invio_salta_numero_in_formato_sbagliato(st: CRMStore,
                                                 monkeypatch: pytest.MonkeyPatch) -> None:
    """R-1088CRM-1: un numero non vuoto ma in formato sbagliato (scritto a mano nel database)
    lo prende solo il controllo di invia_lista, prima di segnare l'invio."""
    from modules.crm import invio
    monkeypatch.setenv("GAS_CRM_WHATSAPP_AUTO", "1")
    pids = _tre_clienti(st)
    lid = invio.prepara_lista(st)["id"]
    st.approva_lista(lid)
    con = sqlite3.connect(st.db_path)
    con.execute("UPDATE crm_clienti SET telefono = '3331234567' WHERE id = ?",
                (st.proposta(pids[0])["cliente_id"],))
    con.commit()
    con.close()
    canale = CanaleFinto()
    esito = invio.invia_lista(st, lid, canale, regole=REGOLE, adesso=_ore10, dormi=lambda s: None)
    assert esito.saltate[pids[0]] == "numero di telefono mancante o non valido"
    assert st.proposta(pids[0])["stato"] == "da_approvare"
    assert [t for t, _ in canale.mandati] == ["+390000000101", "+390000000102"]


def test_un_solo_invio_alla_volta(st: CRMStore, monkeypatch: pytest.MonkeyPatch) -> None:
    """Verifica del bot sulla #554, V-1: un secondo lista-invia (o invio-prova) lanciato mentre
    ne gira un altro si ferma subito, senza toccare né lista né WhatsApp."""
    from modules.crm import invio
    monkeypatch.setenv("GAS_CRM_WHATSAPP_AUTO", "1")
    pids = _tre_clienti(st)
    lid = invio.prepara_lista(st)["id"]
    st.approva_lista(lid)
    canale = CanaleFinto()
    with invio.lucchetto_invio(st):          # il primo invio è «in corso»
        with pytest.raises(ErroreCRM, match="già un invio in corso"):
            invio.invia_lista(st, lid, canale, regole=REGOLE, adesso=_ore10, dormi=lambda s: None)
        esito = invio.invia_lista_fino_in_fondo(st, lid, canale, dormi=lambda s: None,
                                                avvisa=lambda s: None, regole=REGOLE,
                                                adesso=_ore10)
        assert "già un invio in corso" in (esito.errore or "") and not esito.attesa
    assert canale.mandati == [] and all(r["esito"] is None for r in st.righe_lista(lid))
    # finito il primo, il lucchetto è libero
    esito = invio.invia_lista(st, lid, canale, regole=REGOLE, adesso=_ore10, dormi=lambda s: None)
    assert esito.inviate == pids and esito.finita


def test_lucchetto_tra_due_processi(st: CRMStore, tmp_path: Path) -> None:
    """Il lucchetto vale anche tra due processi diversi (due Terminali sul Mac)."""
    from modules.crm import invio
    pronto = tmp_path / "pronto"
    codice = (
        "import sys, time, pathlib\n"
        "from modules.crm.store import CRMStore\n"
        "from modules.crm import invio\n"
        "st = CRMStore(sys.argv[1])\n"
        "with invio.lucchetto_invio(st):\n"
        "    pathlib.Path(sys.argv[2]).write_text('ok')\n"
        "    time.sleep(30)\n"
    )
    figlio = subprocess.Popen([sys.executable, "-c", codice, str(st.db_path), str(pronto)],
                              cwd=str(Path(__file__).resolve().parent.parent))
    try:
        for _ in range(200):
            if pronto.exists():
                break
            time.sleep(0.05)
        assert pronto.exists()
        with pytest.raises(ErroreCRM, match="già un invio in corso"):
            with invio.lucchetto_invio(st):
                pass
    finally:
        figlio.kill()
        figlio.wait()
    with invio.lucchetto_invio(st):          # processo morto: il sistema toglie il lucchetto
        pass


def test_riga_non_segnata_dopo_l_invio_non_fa_crash(st: CRMStore,
                                                    monkeypatch: pytest.MonkeyPatch) -> None:
    from modules.crm import invio
    monkeypatch.setenv("GAS_CRM_WHATSAPP_AUTO", "1")
    pids = _tre_clienti(st)
    lid = invio.prepara_lista(st)["id"]
    st.approva_lista(lid)
    vera = st.segna_riga_lista

    def segna(lista_id: int, pid: int, esito: str, nota: str = "") -> None:
        if esito == "inviata":
            raise ErroreCRM("riga già segnata")
        vera(lista_id, pid, esito, nota)

    monkeypatch.setattr(st, "segna_riga_lista", segna)
    canale = CanaleFinto()
    esito = invio.invia_lista(st, lid, canale, regole=REGOLE, adesso=_ore10, dormi=lambda s: None)
    assert esito.inviate == [pids[0]] and len(canale.mandati) == 1
    assert "mandata, ma la riga" in (esito.errore or "")


def test_cli_prova_con_invio_in_corso(tmp_path: Path, monkeypatch: pytest.MonkeyPatch,
                                      capsys: pytest.CaptureFixture[str]) -> None:
    from modules.crm import __main__ as cli
    from modules.crm import invio
    db = tmp_path / ".gas_memory_crm.db"
    s = CRMStore(db)
    monkeypatch.setenv("GAS_CRM_DB", str(db))
    with invio.lucchetto_invio(s):
        assert cli.main(["invio-prova", "--telefono", "+390000000001"]) == 1
    assert "già un invio in corso" in capsys.readouterr().out


def _lista_approvata(st: CRMStore, monkeypatch: pytest.MonkeyPatch) -> Tuple[List[int], int]:
    from modules.crm import invio
    monkeypatch.setenv("GAS_CRM_WHATSAPP_AUTO", "1")
    pids = _tre_clienti(st)
    lid = invio.prepara_lista(st)["id"]
    st.approva_lista(lid)
    return pids, lid


def test_canale_mac_non_preme_invio_se_si_usa_il_mac(tmp_path: Path) -> None:
    """R-1090CRM-1, R-1092CRM-2: la prima lettura dell'inattività la fa Python, col cronometro
    preso subito prima, e deve coprire il tempo dall'apertura; lo script riceve quella lettura e
    le sue due letture non devono scendere sotto (errore 7003)."""
    from modules.crm.invio import CanaleWhatsAppMac, ErroreInvio
    app = tmp_path / "WhatsApp.app"
    app.mkdir()
    comandi: List[List[str]] = []
    risposte: List[_Esito] = []
    tempi: List[float] = []

    def esegui(cmd: List[str]) -> _Esito:
        comandi.append(cmd)
        return risposte.pop(0)

    c = CanaleWhatsAppMac(esegui=esegui, dormi=lambda s: None, app=app, piattaforma="darwin",
                          cronometro=lambda: tempi.pop(0))
    tempi[:] = [100.0, 107.4]
    risposte[:] = [_Esito(0), _Esito(0, out='"HIDIdleTime" = 8000123456'), _Esito(0)]
    c.invia("+390000000001", "Ciao")
    assert comandi[2][3] == "8000"                   # la lettura di Python, in millesimi
    script = comandi[2][2]
    assert "HIDIdleTime" in script and "number 7004" in script
    # R-1092CRM-3: due confronti 7003; il secondo dopo lo schermo e prima di Invio
    assert script.count("number 7003") == 2 and script.count("my fermo_ms()") == 2
    assert script.index("number 7004") < script.rindex("number 7003") < script.index("key code 36")
    assert script.index("number 7003") < script.index('activate')
    # tasto premuto 3 s fa, ma la chat è aperta da 7,4 s: niente osascript
    comandi.clear()
    tempi[:] = [100.0, 107.4]
    risposte[:] = [_Esito(0), _Esito(0, out='"HIDIdleTime" = 3000000000')]
    with pytest.raises(ErroreInvio, match="tastiera o mouse"):
        c.invia("+390000000001", "Ciao")
    assert all(cmd[0] != "osascript" for cmd in comandi)
    # inattività non leggibile: niente osascript
    tempi[:] = [100.0, 107.4]
    risposte[:] = [_Esito(0), _Esito(0, out="niente")]
    with pytest.raises(ErroreInvio, match="non leggibile"):
        c.invia("+390000000001", "Ciao")
    # tasto premuto dopo la lettura di Python: lo vede lo script
    tempi[:] = [100.0, 107.4]
    risposte[:] = [_Esito(0), _Esito(0),
                   _Esito(1, "execution error: tastiera o mouse usati durante l'invio (7003)")]
    with pytest.raises(ErroreInvio, match="tastiera o mouse"):
        c.invia("+390000000001", "Ciao")


def test_canale_mac_controllo_del_permesso(tmp_path: Path) -> None:
    """V-4 della verifica esterna #554: il permesso si prova senza premere niente."""
    from modules.crm.invio import CanaleWhatsAppMac, ErroreInvio
    app = tmp_path / "WhatsApp.app"
    app.mkdir()
    comandi: List[List[str]] = []
    risposte = [_Esito(0)]

    def esegui(cmd: List[str]) -> _Esito:
        comandi.append(cmd)
        return risposte.pop(0)

    c = CanaleWhatsAppMac(esegui=esegui, app=app, piattaforma="darwin")
    c.controlla_permesso()
    assert comandi[0][:2] == ["osascript", "-e"] and "key code" not in comandi[0][2]
    assert "Finder" in comandi[0][2]
    risposte[:] = [_Esito(1, "osascript is not allowed assistive access. (-1719)")]
    with pytest.raises(ErroreInvio, match="Accessibilità"):
        c.controlla_permesso()
    risposte[:] = [_Esito(1, "boh")]
    with pytest.raises(ErroreInvio, match="non riuscito"):
        c.controlla_permesso()


def test_invio_senza_permesso_non_segna_niente(st: CRMStore,
                                              monkeypatch: pytest.MonkeyPatch) -> None:
    from modules.crm import invio
    pids, lid = _lista_approvata(st, monkeypatch)

    class SenzaPermesso(CanaleFinto):
        def controlla_permesso(self) -> None:
            raise invio.ErroreInvio("manca il permesso «Accessibilità»")

    canale = SenzaPermesso()
    with pytest.raises(ErroreCRM, match="Accessibilità"):
        invio.invia_lista(st, lid, canale, regole=REGOLE, adesso=_ore10, dormi=lambda s: None)
    assert canale.mandati == [] and all(st.proposta(p)["stato"] == "da_approvare" for p in pids)


def test_prova_a_invio_spento_dice_del_permesso(monkeypatch: pytest.MonkeyPatch) -> None:
    from modules.crm import invio
    c = CanaleFinto()
    out = invio.prova(c, "+390000000001")
    assert "Permesso «Accessibilità»: OK" in out and c.mandati == []

    class SenzaPermesso(CanaleFinto):
        def controlla_permesso(self) -> None:
            raise invio.ErroreInvio("manca il permesso «Accessibilità»")

    assert "Permesso: NO" in invio.prova(SenzaPermesso(), "+390000000001")


def test_testo_di_un_mese_passato_non_parte(st: CRMStore, orologio: Orologio,
                                           monkeypatch: pytest.MonkeyPatch) -> None:
    """V-3 della verifica esterna #554: «questo mese» detto il mese dopo."""
    from modules.crm import invio
    monkeypatch.setenv("GAS_CRM_WHATSAPP_AUTO", "1")
    pids = _tre_clienti(st)
    lid = invio.prepara_lista(st)["id"]              # lista fatta il 20 giugno…
    orologio.avanti(11)                              # …approvata il 1° luglio
    st.approva_lista(lid)
    luglio = lambda: orologio.ora                    # noqa: E731
    esito = invio.invia_lista(st, lid, CanaleFinto(), regole=REGOLE, adesso=luglio,
                              dormi=lambda s: None)
    assert esito.inviate == [] and all("mese passato" in m for m in esito.saltate.values())
    assert all(st.proposta(p)["stato"] == "da_approvare" for p in pids)
    _dentro, fuori = invio.candidate(st)
    assert all("mese passato" in fuori[p] for p in pids)


def test_scansione_supera_i_testi_di_modello_del_mese_prima(st: CRMStore, orologio: Orologio) -> None:
    pids = _tre_clienti(st)
    st.aggiorna_messaggio(pids[0], "Ciao, scritto a mano", nota="riscritto")
    orologio.avanti(11)
    esito = motore.scansiona(st, regole=REGOLE)
    assert set(esito.superate) == {pids[1], pids[2]}
    assert st.proposta(pids[0])["stato"] == "da_approvare"   # riscritto: resta all'operatore
    assert st.proposta(pids[1])["stato"] == "superata"


def test_ok_della_lista_scade(st: CRMStore, monkeypatch: pytest.MonkeyPatch) -> None:
    from modules.crm import invio
    _pids, lid = _lista_approvata(st, monkeypatch)
    dopo = lambda: _ore10() + timedelta(hours=invio.LISTA_VALIDITA_ORE, minutes=1)  # noqa: E731
    with pytest.raises(ErroreCRM, match="l'ho annullata, rifai la lista"):
        invio.invia_lista(st, lid, CanaleFinto(), regole=REGOLE, adesso=dopo, dormi=lambda s: None)
    # R-1092CRM-1: annullata da sé, le proposte tornano libere per una lista nuova
    assert st.lista(lid)["stato"] == "annullata"
    assert invio.prepara_lista(st)["id"] != lid


def test_max_vale_per_tutto_il_giro_con_attendi(st: CRMStore, orologio: Orologio,
                                                monkeypatch: pytest.MonkeyPatch) -> None:
    """V-2 della verifica esterna #554: con --attendi il --max non riparte a ogni giro."""
    from modules.crm import invio
    pids, lid = _lista_approvata(st, monkeypatch)
    stretta = motore.Regole(pausa_giorni=7, max_messaggi_30g=4, invii_per_lotto=1, lotto_minuti=60)

    def dormi(s: float) -> None:
        orologio.ora = orologio.ora + timedelta(seconds=s)

    canale = CanaleFinto()
    esito = invio.invia_lista_fino_in_fondo(st, lid, canale, dormi=dormi, avvisa=lambda s: None,
                                            regole=stretta, adesso=_ore10, casuale=lambda a, b: a,
                                            max_messaggi=2)
    assert esito.inviate == pids[:2] and len(canale.mandati) == 2
    assert "fatti i 2 messaggi" in (esito.errore or "") and not esito.finita


def test_invio_interrotto_risulta_errore_non_saltato(st: CRMStore,
                                                    monkeypatch: pytest.MonkeyPatch) -> None:
    """V-5 della verifica esterna #554: proposta già segnata «inviata» dal canale ma riga senza
    esito (processo interrotto) → «errore: esito sconosciuto», il giro continua."""
    from modules.crm import invio
    pids, lid = _lista_approvata(st, monkeypatch)
    st.transiziona_proposta(pids[0], "inviata", autore="sistema", canale="whatsapp_mac")
    canale = CanaleFinto()
    esito = invio.invia_lista(st, lid, canale, regole=REGOLE, adesso=_ore10, dormi=lambda s: None)
    righe = {r["proposta_id"]: r for r in st.righe_lista(lid)}
    assert righe[pids[0]]["esito"] == "errore" and "esito sconosciuto" in righe[pids[0]]["nota"]
    assert esito.inviate == pids[1:] and esito.finita


def test_canale_mac_schermo_bloccato(tmp_path: Path) -> None:
    """R-1091CRM-2: schermo bloccato letto con ioreg; nello script è l'errore 7004."""
    from modules.crm.invio import CanaleWhatsAppMac, ErroreInvio
    app = tmp_path / "WhatsApp.app"
    app.mkdir()
    risposte: List[Any] = []

    class Out(_Esito):
        def __init__(self, rc: int, out: str = "", err: str = "") -> None:
            super().__init__(rc, err)
            self.stdout = out

    def esegui(cmd: List[str]) -> Any:
        return risposte.pop(0)

    c = CanaleWhatsAppMac(esegui=esegui, dormi=lambda s: None, app=app, piattaforma="darwin")
    risposte[:] = [Out(0, '| "IOConsoleUsers" = ({"CGSSessionScreenIsLocked"=Yes,"kCGSSessionOnConsoleKey"=Yes})')]
    assert c.schermo_bloccato()
    risposte[:] = [Out(0, '| "IOConsoleUsers" = ({"kCGSSessionOnConsoleKey"=Yes})')]
    assert not c.schermo_bloccato()
    risposte[:] = [Out(1)]
    with pytest.raises(ErroreInvio, match="non leggibile"):
        c.schermo_bloccato()
    risposte[:] = [Out(0), Out(0, FERMO_LUNGO), Out(1, err="execution error: schermo bloccato (7004)")]
    with pytest.raises(ErroreInvio, match="schermo del Mac bloccato"):
        c.invia("+390000000001", "Ciao")


def test_invio_aspetta_lo_schermo_sbloccato(st: CRMStore, monkeypatch: pytest.MonkeyPatch) -> None:
    from modules.crm import invio
    pids, lid = _lista_approvata(st, monkeypatch)
    canale = CanaleFinto()
    canale.bloccato = True
    esito = invio.invia_lista(st, lid, canale, regole=REGOLE, adesso=_ore10, dormi=lambda s: None)
    assert esito.attesa and "bloccato" in (esito.errore or "") and canale.mandati == []
    assert all(st.proposta(p)["stato"] == "da_approvare" for p in pids)

    class SchermoIlleggibile(CanaleFinto):
        def schermo_bloccato(self) -> bool:
            raise invio.ErroreInvio("stato dello schermo del Mac non leggibile")

    esito = invio.invia_lista(st, lid, SchermoIlleggibile(), regole=REGOLE, adesso=_ore10,
                              dormi=lambda s: None)
    assert not esito.attesa and "non leggibile" in (esito.errore or "")
    assert all(st.proposta(p)["stato"] == "da_approvare" for p in pids)


def test_tieni_sveglio_solo_sul_mac() -> None:
    from modules.crm import invio
    lanciati: List[List[str]] = []
    assert not invio.tieni_sveglio("linux", avvia=lambda cmd, **k: lanciati.append(cmd))
    assert invio.tieni_sveglio("darwin", avvia=lambda cmd, **k: lanciati.append(cmd))
    assert lanciati[0][:4] == ["/usr/bin/caffeinate", "-d", "-i", "-w"]

    def rotto(cmd: List[str], **k: Any) -> None:
        raise FileNotFoundError(2, "no")

    assert not invio.tieni_sveglio("darwin", avvia=rotto)


def test_max_sul_totale_con_tetto_due(st: CRMStore, orologio: Orologio,
                                      monkeypatch: pytest.MonkeyPatch) -> None:
    """R-1091CRM-3: tetto 2 e --max 3 su 4 clienti: ne partono 3, non 4."""
    from modules.crm import invio
    monkeypatch.setenv("GAS_CRM_WHATSAPP_AUTO", "1")
    pids = _tre_clienti(st, n=4)
    lid = invio.prepara_lista(st)["id"]
    st.approva_lista(lid)
    stretta = motore.Regole(pausa_giorni=7, max_messaggi_30g=4, invii_per_lotto=2, lotto_minuti=60)

    def dormi(s: float) -> None:
        orologio.ora = orologio.ora + timedelta(seconds=s)

    canale = CanaleFinto()
    esito = invio.invia_lista_fino_in_fondo(st, lid, canale, dormi=dormi, avvisa=lambda s: None,
                                            regole=stretta, adesso=_ore10, casuale=lambda a, b: a,
                                            max_messaggi=3)
    assert esito.inviate == pids[:3] and len(canale.mandati) == 3
    assert "fatti i 3 messaggi" in (esito.errore or "")


def test_ok_della_lista_illeggibile_vale_scaduto(st: CRMStore,
                                                 monkeypatch: pytest.MonkeyPatch) -> None:
    from modules.crm import invio
    _pids, lid = _lista_approvata(st, monkeypatch)
    con = sqlite3.connect(st.db_path)
    con.execute("UPDATE crm_liste SET approvata_il = 'boh' WHERE id = ?", (lid,))
    con.commit()
    con.close()
    canale = CanaleFinto()
    with pytest.raises(ErroreCRM, match="rifai la lista"):
        invio.invia_lista(st, lid, canale, regole=REGOLE, adesso=_ore10, dormi=lambda s: None)
    assert canale.mandati == []


def test_proposta_in_una_sola_lista_approvata(st: CRMStore, monkeypatch: pytest.MonkeyPatch) -> None:
    """R-1091CRM-4: chi sta già in una lista approvata non entra in una lista nuova."""
    from modules.crm import invio
    pids, lid = _lista_approvata(st, monkeypatch)
    assert st.proposte_in_liste_approvate() == set(pids)
    with pytest.raises(ErroreCRM, match="nessun messaggio pronto"):
        invio.prepara_lista(st)
    _dentro, fuori = invio.candidate(st)
    assert all("lista approvata" in fuori[p] for p in pids)
    st.annulla_lista(lid)
    assert st.proposte_in_liste_approvate() == set()
    assert invio.prepara_lista(st)["id"] != lid


def test_lista_scaduta_annullata_da_lista_prepara(st: CRMStore, orologio: Orologio,
                                                  monkeypatch: pytest.MonkeyPatch) -> None:
    """R-1092CRM-1: un ok scaduto non blocca le proposte; lista-prepara annulla la lista
    vecchia e ne fa una nuova; il motivo delle esclusioni si vede."""
    from modules.crm import invio
    pids, lid = _lista_approvata(st, monkeypatch)
    with pytest.raises(ErroreCRM, match="3 già in una lista approvata"):
        invio.prepara_lista(st)
    orologio.ora = orologio.ora + timedelta(hours=invio.LISTA_VALIDITA_ORE, minutes=1)
    nuova = invio.prepara_lista(st)
    assert st.lista(lid)["stato"] == "annullata" and nuova["id"] != lid
    assert len(nuova["righe"]) == 3 and st.liste_approvate() == []
    assert invio.annulla_liste_scadute(st, orologio.ora) == []


class _Interrotto(CanaleFinto):
    """Canale che al primo messaggio dà un errore, sicuro (Invio non premuto) o incerto."""

    def __init__(self, sicuro: bool) -> None:
        super().__init__()
        self.sicuro = sicuro

    def invia(self, telefono: str, testo: str) -> None:
        from modules.crm.invio import ErroreInvio
        raise ErroreInvio("qualcuno ha usato tastiera o mouse: Invio NON premuto",
                          non_partito=self.sicuro)


def test_invio_non_premuto_riporta_la_proposta_da_approvare(st: CRMStore,
                                                           monkeypatch: pytest.MonkeyPatch) -> None:
    """Verifica esterna #554, V-1: Invio di sicuro non premuto → proposta di nuovo da approvare
    (niente data d'invio, niente canale), riga «errore», e la proposta rientra in una lista."""
    from modules.crm import invio
    pids, lid = _lista_approvata(st, monkeypatch)
    esito = invio.invia_lista(st, lid, _Interrotto(sicuro=True), regole=REGOLE, adesso=_ore10,
                              dormi=lambda s: None)
    p = st.proposta(pids[0])
    assert p["stato"] == "da_approvare" and p["inviata_il"] is None and p["canale"] is None
    riga = {r["proposta_id"]: r for r in st.righe_lista(lid)}[pids[0]]
    assert riga["esito"] == "errore" and "torna da approvare" in riga["nota"]
    assert "torna da approvare" in (esito.errore or "") and st.invii_recenti(60) == []
    # R-1094CRM-1: mai «mandalo a mano» quando la proposta torna da approvare (doppio invio)
    assert "o mandalo a mano" not in riga["nota"]
    assert any("non partita" in e["descrizione"] for e in st.eventi(n=20))
    st.annulla_lista(lid)
    assert pids[0] in [r["proposta_id"] for r in st.righe_lista(invio.prepara_lista(st)["id"])]


def test_invio_esito_incerto_resta_inviata(st: CRMStore, monkeypatch: pytest.MonkeyPatch) -> None:
    from modules.crm import invio
    pids, lid = _lista_approvata(st, monkeypatch)
    esito = invio.invia_lista(st, lid, _Interrotto(sicuro=False), regole=REGOLE, adesso=_ore10,
                              dormi=lambda s: None)
    assert st.proposta(pids[0])["stato"] == "inviata"
    assert "controlla in WhatsApp" in (esito.errore or "")


def test_ripristino_solo_per_il_canale_e_solo_se_inviata(st: CRMStore) -> None:
    pids = _tre_clienti(st)
    with pytest.raises(ErroreCRM, match="non si ripristina"):
        st.ripristina_non_inviata(pids[0], "whatsapp_mac", "prova")
    st.transiziona_proposta(pids[0], "inviata", autore="operatore", canale="wa_link")
    with pytest.raises(ErroreCRM, match="non si ripristina"):
        st.ripristina_non_inviata(pids[0], "whatsapp_mac", "prova")
    st.transiziona_proposta(pids[1], "inviata", autore="sistema", canale="whatsapp_mac")
    assert st.ripristina_non_inviata(pids[1], "whatsapp_mac", "prova")["stato"] == "da_approvare"


def test_canale_mac_dice_se_invio_di_sicuro_non_premuto(tmp_path: Path) -> None:
    """Errori prima dello script o dallo script → non_partito; osascript fermo → incerto."""
    from modules.crm.invio import CanaleWhatsAppMac, ErroreInvio
    app = tmp_path / "WhatsApp.app"
    app.mkdir()
    risposte: List[Any] = []

    def esegui(cmd: List[str]) -> Any:
        r = risposte.pop(0)
        if isinstance(r, BaseException):
            raise r
        return r

    c = CanaleWhatsAppMac(esegui=esegui, dormi=lambda s: None, app=app, piattaforma="darwin")
    casi = [
        ([_Esito(1)], True),                                                    # chat non aperta
        ([_Esito(0), _Esito(1, out="")], True),                                 # ioreg rotto
        ([_Esito(0), _Esito(0), _Esito(1, "WhatsApp non in primo piano (7001)")], True),
        ([_Esito(0), _Esito(0), _Esito(1, "boh")], False),                      # errore sconosciuto
        ([_Esito(0), _Esito(0), _Esito(1, "errore sul tasto Invio: -609 (7099)")], False),
        # R-1096CRM-1/2: un errore sul tasto resta incerto qualunque testo contenga
        ([_Esito(0), _Esito(0), _Esito(1, "1002:1058: errore sul tasto Invio: not allowed to "
                                          "send keystrokes (1002) (7099)")], False),
        ([_Esito(0), _Esito(0), _Esito(1, "errore sul tasto Invio: WhatsApp non in primo "
                                          "piano, schermo bloccato (7001) (7099)")], False),
        ([_Esito(0), _Esito(0), _Esito(-9, "errore sul tasto Invio: not allowed (7099)")], False),
        ([_Esito(0), _Esito(0), _Esito(-9, "tastiera o mouse usati (7003)")], False),
        ([_Esito(0), _Esito(0), subprocess.TimeoutExpired(["osascript"], 60)], False),
    ]
    for r, sicuro in casi:
        risposte[:] = r
        with pytest.raises(ErroreInvio) as e:
            c.invia("+390000000001", "x")
        assert e.value.non_partito is sicuro, r


def test_canale_mac_uscita_non_leggibile_non_fa_crash(tmp_path: Path) -> None:
    """Verifica esterna #554, V-2: UnicodeDecodeError dal comando → ErroreInvio."""
    from modules.crm.invio import CanaleWhatsAppMac, ErroreInvio
    app = tmp_path / "WhatsApp.app"
    app.mkdir()

    def esegui(cmd: List[str]) -> Any:
        if cmd[0] == "/usr/sbin/ioreg":
            raise UnicodeDecodeError("utf-8", b"\xff", 0, 1, "invalid start byte")
        return _Esito(0)

    c = CanaleWhatsAppMac(esegui=esegui, dormi=lambda s: None, app=app, piattaforma="darwin")
    with pytest.raises(ErroreInvio, match="non leggibile") as e:
        c.invia("+390000000001", "x")
    assert e.value.non_partito


def test_lista_senza_righe_lette_non_si_chiude(st: CRMStore, monkeypatch: pytest.MonkeyPatch) -> None:
    """Verifica esterna #554, V-3: una lettura fallita delle righe non chiude la lista."""
    from modules.crm import invio
    _pids, lid = _lista_approvata(st, monkeypatch)
    monkeypatch.setattr(st, "righe_lista", lambda lista_id: [])
    esito = invio.invia_lista(st, lid, CanaleFinto(), regole=REGOLE, adesso=_ore10,
                              dormi=lambda s: None)
    assert not esito.finita and "non leggibili" in (esito.errore or "")
    assert st.lista(lid)["stato"] == "approvata"


def test_lista_al_piu_lista_max(st: CRMStore, monkeypatch: pytest.MonkeyPatch) -> None:
    """Verifica esterna #554, V-4 (e V-2 del bot): oltre LISTA_MAX la lista si fa lo stesso,
    e lista-prepara dice quante restano fuori."""
    from modules.crm import invio
    monkeypatch.setattr(invio, "LISTA_MAX", 2)
    pids = _tre_clienti(st)
    esito = invio.prepara_lista(st)
    assert len(esito["righe"]) == 2 and esito["rimaste"] == 1
    assert [r["proposta_id"] for r in st.righe_lista(esito["id"])] == pids[:2]


def test_cli_lista_prepara_dice_lista_scaduta_e_rimaste(tmp_path: Path, monkeypatch: pytest.MonkeyPatch,
                                                         capsys: pytest.CaptureFixture[str]) -> None:
    """R-1093CRM-2: lista-prepara dice quale lista scaduta ha annullato; il diario dice perché."""
    from modules.crm import __main__ as cli
    from modules.crm import invio
    db = tmp_path / ".gas_memory_crm.db"
    s = CRMStore(db, orologio=Orologio(INIZIO))
    _tre_clienti(s)
    adesso_vero = datetime.now().astimezone()
    con = sqlite3.connect(db)
    con.execute("UPDATE crm_proposte SET creata_il = ?", (adesso_vero.isoformat(timespec="seconds"),))
    con.commit()
    con.close()
    s2 = CRMStore(db)
    vecchia = invio.prepara_lista(s2)["id"]
    s2.approva_lista(vecchia)
    con = sqlite3.connect(db)
    scaduta = adesso_vero - timedelta(hours=invio.LISTA_VALIDITA_ORE + 1)
    con.execute("UPDATE crm_liste SET approvata_il = ? WHERE id = ?",
                (scaduta.isoformat(timespec="seconds"), vecchia))
    con.commit()
    con.close()
    monkeypatch.setenv("GAS_CRM_DB", str(db))
    monkeypatch.setattr(invio, "LISTA_MAX", 2)
    assert cli.main(["lista-prepara"]) == 0
    out = capsys.readouterr().out
    assert f"Lista #{vecchia} annullata" in out and "Restano fuori 1 proposte pronte" in out
    assert any("annullata (ok di più di" in e["descrizione"] for e in CRMStore(db).eventi(n=30))


def test_canale_mac_margine_al_confine(tmp_path: Path) -> None:
    """R-1093CRM-1: inattività di un millesimo sotto «passati − margine» → niente osascript;
    uguale → osascript parte. R-1093CRM-3: tetto lato Python; script senza «|| true»."""
    from modules.crm import invio
    from modules.crm.invio import CanaleWhatsAppMac, ErroreInvio
    app = tmp_path / "WhatsApp.app"
    app.mkdir()
    comandi: List[List[str]] = []
    risposte: List[_Esito] = []
    tempi: List[float] = []

    def esegui(cmd: List[str]) -> _Esito:
        comandi.append(cmd)
        return risposte.pop(0)

    c = CanaleWhatsAppMac(esegui=esegui, dormi=lambda s: None, app=app, piattaforma="darwin",
                          cronometro=lambda: tempi.pop(0))
    soglia = 7200   # R-1094CRM-6: il valore, non la costante (7400 ms passati − 200 di margine)
    tempi[:] = [100.0, 107.4]
    risposte[:] = [_Esito(0), _Esito(0, out=f'"HIDIdleTime" = {(soglia - 1) * 1_000_000}')]
    with pytest.raises(ErroreInvio, match="tastiera o mouse"):
        c.invia("+390000000001", "x")
    assert all(cmd[0] != "osascript" for cmd in comandi)
    tempi[:] = [100.0, 107.4]
    risposte[:] = [_Esito(0), _Esito(0, out=f'"HIDIdleTime" = {soglia * 1_000_000}'), _Esito(0)]
    c.invia("+390000000001", "x")
    assert comandi[-1][0] == "osascript" and comandi[-1][3] == str(soglia)
    tempi[:] = [100.0, 107.4]
    risposte[:] = [_Esito(0), _Esito(0, out='"HIDIdleTime" = 999999999999999999'), _Esito(0)]
    c.invia("+390000000001", "x")
    assert comandi[-1][3] == "500000000"
    assert "|| true" not in invio._SCRIPT_INVIO
    risposte[:] = [_Esito(0), _Esito(1)]
    tempi[:] = [100.0, 107.4]
    with pytest.raises(ErroreInvio, match="non leggibile.*resta scritto"):
        c.invia("+390000000001", "x")


def test_messaggi_dei_casi_sicuri_non_dicono_di_mandare_a_mano(tmp_path: Path) -> None:
    """R-1094CRM-1: nei casi in cui la proposta torna da approvare il messaggio dice di
    cancellare la bozza e di NON mandarla a mano (altrimenti partirebbe due volte)."""
    from modules.crm.invio import CanaleWhatsAppMac, ErroreInvio
    app = tmp_path / "WhatsApp.app"
    app.mkdir()
    risposte: List[Any] = []
    tempi: List[float] = []

    def esegui(cmd: List[str]) -> Any:
        return risposte.pop(0)

    c = CanaleWhatsAppMac(esegui=esegui, dormi=lambda s: None, app=app, piattaforma="darwin",
                          cronometro=lambda: tempi.pop(0))
    casi = [
        [_Esito(0), _Esito(0, out='"HIDIdleTime" = 1000000')],                      # pre-controllo
        [_Esito(0), _Esito(1)],                                                     # ioreg rotto
        [_Esito(0), _Esito(0), _Esito(1, "tastiera o mouse usati (7003)")],
        [_Esito(0), _Esito(0), _Esito(1, "schermo bloccato (7004)")],
        [_Esito(0), _Esito(0), _Esito(1, "WhatsApp non in primo piano (7001)")],
    ]
    for r in casi:
        risposte[:] = r
        tempi[:] = [100.0, 107.4]
        with pytest.raises(ErroreInvio) as e:
            c.invia("+390000000001", "x")
        assert e.value.non_partito, r
        assert "non mandarlo a mano" in str(e.value) and "o mandalo a mano" not in str(e.value)


def test_premi_invio_incerto_se_osascript_ucciso_o_illeggibile(tmp_path: Path) -> None:
    """R-1094CRM-2/3: osascript ucciso da un segnale (returncode < 0) o risposta illeggibile
    → incerto; e il messaggio non dice «Invio NON premuto»."""
    from modules.crm.invio import CanaleWhatsAppMac, ErroreInvio
    app = tmp_path / "WhatsApp.app"
    app.mkdir()
    risposte: List[Any] = []

    def esegui(cmd: List[str]) -> Any:
        r = risposte.pop(0)
        if isinstance(r, BaseException):
            raise r
        return r

    c = CanaleWhatsAppMac(esegui=esegui, dormi=lambda s: None, app=app, piattaforma="darwin")
    for ultimo in (_Esito(-9), UnicodeDecodeError("utf-8", b"\xff", 0, 1, "x"),
                   subprocess.TimeoutExpired(["osascript"], 60)):
        risposte[:] = [_Esito(0), _Esito(0), ultimo]
        with pytest.raises(ErroreInvio) as e:
            c.invia("+390000000001", "x")
        assert not e.value.non_partito, ultimo
        assert "Invio NON premuto" not in str(e.value) and "non mandarlo" not in str(e.value)


def test_riga_non_segnata_lascia_la_proposta_inviata(st: CRMStore,
                                                     monkeypatch: pytest.MonkeyPatch) -> None:
    """R-1094CRM-4, R-1095CRM-1: riga e ripristino nella stessa transazione; se non riesce,
    la proposta resta «inviata» e la nota della riga lo dice (mai «torna da approvare»)."""
    from modules.crm import invio
    pids, lid = _lista_approvata(st, monkeypatch)

    def ripristino_rotto(*a: Any, **k: Any) -> None:
        raise ErroreCRM("database occupato")

    monkeypatch.setattr(st, "ripristina_non_inviata", ripristino_rotto)
    esito = invio.invia_lista(st, lid, _Interrotto(sicuro=True), regole=REGOLE, adesso=_ore10,
                              dormi=lambda s: None)
    assert st.proposta(pids[0])["stato"] == "inviata"
    riga = {r["proposta_id"]: r for r in st.righe_lista(lid)}[pids[0]]
    # R-1098CRM-1: la nota segue lo stato vero (ancora «inviata»: premi Invio tu o cancella)
    assert "non è tornata da approvare" in riga["nota"] and "premi Invio tu" in riga["nota"]
    assert "dalla scheda" not in riga["nota"] and "non mandarlo a mano" not in riga["nota"]
    assert "non è tornata da approvare" in (esito.errore or "")

    def rotta(*a: Any, **k: Any) -> None:
        raise ErroreCRM("database occupato")

    pids2 = pids[1]
    monkeypatch.setattr(st, "segna_riga_lista", rotta)
    esito = invio.invia_lista(st, lid, _Interrotto(sicuro=True), regole=REGOLE, adesso=_ore10,
                              dormi=lambda s: None)
    assert st.proposta(pids2)["stato"] == "inviata"
    assert "riga della lista non segnata" in (esito.errore or "")


def test_ripristino_atomico_con_la_riga(st: CRMStore, monkeypatch: pytest.MonkeyPatch) -> None:
    """R-1095CRM-1: se la riga è già segnata il ripristino non avviene (stessa transazione)."""
    from modules.crm import invio
    pids, lid = _lista_approvata(st, monkeypatch)
    st.transiziona_proposta(pids[0], "inviata", autore="sistema", canale="whatsapp_mac")
    st.segna_riga_lista(lid, pids[0], "inviata")
    with pytest.raises(ErroreCRM, match="già segnata"):
        st.ripristina_non_inviata(pids[0], "whatsapp_mac", "prova", riga_lista=lid)
    assert st.proposta(pids[0])["stato"] == "inviata"
    st.transiziona_proposta(pids[1], "inviata", autore="sistema", canale="whatsapp_mac")
    st.ripristina_non_inviata(pids[1], "whatsapp_mac", "Invio non premuto", riga_lista=lid)
    riga = {r["proposta_id"]: r for r in st.righe_lista(lid)}[pids[1]]
    assert riga["esito"] == "errore" and riga["nota"] == "Invio non premuto"
    assert st.proposta(pids[1])["stato"] == "da_approvare"


def test_script_tasto_invio_in_un_try() -> None:
    """V-1 del bot su fbb1a862: un errore proprio sul tasto Invio esce come 7099 (incerto)."""
    from modules.crm import invio
    s = invio._SCRIPT_INVIO
    assert s.index("try") < s.index("key code 36") < s.index("number 7099")
    assert s.count("key code 36") == 1


def test_cli_max_almeno_uno(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    """V-2 del bot su fbb1a862: --max 0 o negativo rifiutato dalla riga di comando."""
    from modules.crm import __main__ as cli
    monkeypatch.setenv("GAS_CRM_DB", str(tmp_path / ".gas_memory_crm.db"))
    for v in ("0", "-1", "x"):
        with pytest.raises(SystemExit) as e:
            cli.main(["lista-invia", "1", "--max", v])
        assert e.value.code == 2


def test_errore_sull_ultima_riga_chiude_la_lista(st: CRMStore, monkeypatch: pytest.MonkeyPatch) -> None:
    """V-2 della terza verifica esterna #554: Invio non premuto sull'ultima riga → la lista si
    chiude e la proposta entra subito in una lista nuova, senza lista-annulla."""
    from modules.crm import invio
    pids, lid = _lista_approvata(st, monkeypatch)

    class UltimaRotta(CanaleFinto):
        def invia(self, telefono: str, testo: str) -> None:
            if len(self.mandati) == 2:
                raise invio.ErroreInvio("schermo bloccato: Invio NON premuto", non_partito=True)
            self.mandati.append((telefono, testo))

    esito = invio.invia_lista(st, lid, UltimaRotta(), regole=REGOLE, adesso=_ore10,
                              dormi=lambda s: None)
    assert esito.inviate == pids[:2] and st.lista(lid)["stato"] == "chiusa"
    assert esito.finita and f"lista #{lid} chiusa" in (esito.errore or "")   # V-2 del bot
    assert st.proposta(pids[2])["stato"] == "da_approvare"
    nuova = invio.prepara_lista(st)
    assert [r["proposta_id"] for r in st.righe_lista(nuova["id"])] == [pids[2]]


def test_errore_a_meta_lista_dice_come_continuare(st: CRMStore, monkeypatch: pytest.MonkeyPatch) -> None:
    from modules.crm import invio
    _pids, lid = _lista_approvata(st, monkeypatch)
    esito = invio.invia_lista(st, lid, _Interrotto(sicuro=True), regole=REGOLE, adesso=_ore10,
                              dormi=lambda s: None)
    assert f"rilancia lista-invia {lid}" in (esito.errore or "") and st.lista(lid)["stato"] == "approvata"


def test_canale_mac_bozza_segnalata_dopo_l_apertura(tmp_path: Path) -> None:
    """V-3 della terza verifica esterna #554: ogni errore a chat aperta (o forse aperta) dice di
    cancellare la bozza; prima di aprire (numero) non ne parla."""
    from modules.crm.invio import CanaleWhatsAppMac, ErroreInvio
    app = tmp_path / "WhatsApp.app"
    app.mkdir()
    risposte: List[Any] = []

    def esegui(cmd: List[str]) -> Any:
        r = risposte.pop(0)
        if isinstance(r, BaseException):
            raise r
        return r

    c = CanaleWhatsAppMac(esegui=esegui, dormi=lambda s: None, app=app, piattaforma="darwin")
    risposte[:] = [_Esito(0), OSError(2, "no ioreg")]               # ioreg non parte
    with pytest.raises(ErroreInvio, match="cancellalo e non mandarlo a mano") as e:
        c.invia("+390000000001", "x")
    assert e.value.non_partito
    risposte[:] = [subprocess.TimeoutExpired(["open"], 60)]          # open fermo
    with pytest.raises(ErroreInvio, match="se la chat di WhatsApp si è aperta") as e:
        c.invia("+390000000001", "x")
    assert e.value.non_partito
    with pytest.raises(ErroreInvio) as e:
        c.invia("3331234567", "x")                                   # numero: niente bozza
    assert e.value.non_partito and "cancellalo" not in str(e.value)


def test_prova_non_riuscita_non_parla_di_proposte(monkeypatch: pytest.MonkeyPatch) -> None:
    """V-4 della terza verifica esterna #554."""
    from modules.crm import invio
    monkeypatch.setenv("GAS_CRM_WHATSAPP_AUTO", "1")
    monkeypatch.setenv("GAS_CRM_NUMERO_PROVA", "+390000000001")
    with pytest.raises(ErroreCRM) as e:
        invio.prova(_Interrotto(sicuro=True), "+390000000001")
    assert str(e.value).startswith("prova non riuscita") and "proposta" not in str(e.value)


def test_errore_in_lista_senza_righe_lette_non_chiude(st: CRMStore,
                                                     monkeypatch: pytest.MonkeyPatch) -> None:
    """R-1096CRM-3: nel ramo d'errore la lista non si chiude se le righe non si leggono."""
    from modules.crm import invio
    _pids, lid = _lista_approvata(st, monkeypatch)
    vere = st.righe_lista
    letture = {"n": 0}

    def a_volte_vuote(lista_id: int) -> List[Dict[str, Any]]:
        letture["n"] += 1
        return vere(lista_id) if letture["n"] == 1 else []

    monkeypatch.setattr(st, "righe_lista", a_volte_vuote)
    invio.invia_lista(st, lid, _Interrotto(sicuro=True), regole=REGOLE, adesso=_ore10,
                      dormi=lambda s: None)
    assert st.lista(lid)["stato"] == "approvata"


def test_script_errori_prima_del_tasto_sicuri(tmp_path: Path) -> None:
    """V-1 della quarta verifica esterna #554: ogni errore prima del tasto è 7098 (sicuro);
    7001/7003/7004 passano col loro numero; il tasto ha il suo try (7099, incerto)."""
    from modules.crm import invio
    from modules.crm.invio import CanaleWhatsAppMac, ErroreInvio
    s = invio._SCRIPT_INVIO
    assert s.index("number 7098") < s.index("key code 36") < s.index("number 7099")
    assert "if numero is in {7001, 7003, 7004}" in s
    app = tmp_path / "WhatsApp.app"
    app.mkdir()
    risposte: List[Any] = []
    c = CanaleWhatsAppMac(esegui=lambda cmd: risposte.pop(0), dormi=lambda s: None, app=app,
                          piattaforma="darwin")
    for err, sicuro in (("errore prima del tasto Invio: Can't make into integer. (-1700) (7098)", True),
                        ("errore prima del tasto Invio: AppleEvent timed out. (-1712) (7098)", True),
                        ("errore sul tasto Invio: errore prima del tasto (7098) (7099)", False)):
        risposte[:] = [_Esito(0), _Esito(0), _Esito(1, err)]
        with pytest.raises(ErroreInvio) as e:
            c.invia("+390000000001", "x")
        assert e.value.non_partito is sicuro, err


def test_canale_mac_controlla_fallito_e_sicuro(tmp_path: Path) -> None:
    """V-2 della quarta verifica esterna #554: WhatsApp mancante → sicuro, nessuna bozza."""
    from modules.crm.invio import CanaleWhatsAppMac, ErroreInvio
    c = CanaleWhatsAppMac(esegui=lambda cmd: _Esito(0), app=tmp_path / "manca.app",
                          piattaforma="darwin")
    with pytest.raises(ErroreInvio, match="non è installato") as e:
        c.invia("+390000000001", "x")
    assert e.value.non_partito and "cancellalo" not in str(e.value)


def test_nota_non_ripristinata_segue_lo_stato(st: CRMStore,
                                             monkeypatch: pytest.MonkeyPatch) -> None:
    """R-1098CRM-1: se la proposta non è più «inviata» (STOP, «Non va bene») la nota dice di
    cancellare la bozza e non mandarla; un errore nella lettura non fa cadere il giro."""
    from modules.crm import invio
    pids, _lid = _lista_approvata(st, monkeypatch)
    monkeypatch.setattr(st, "proposta", lambda pid: {"stato": "rifiutata"})
    nota = invio._nota_non_ripristinata(st, pids[0], RuntimeError("x"), ErroreCRM("y"))
    assert "ora «rifiutata»" in nota and "non mandarlo" in nota and "premi Invio" not in nota

    def rotta(pid: int) -> None:
        raise RuntimeError("database occupato")

    monkeypatch.setattr(st, "proposta", rotta)
    nota = invio._nota_non_ripristinata(st, pids[0], RuntimeError("x"), ErroreCRM("y"))
    assert "non si legge" in nota and "premi Invio" not in nota and "ora «" not in nota
    # R-1099CRM-1: il motivo non si porta dietro l'avviso «non mandarlo a mano»
    monkeypatch.setattr(st, "proposta", lambda pid: {"stato": "inviata"})
    nota = invio._nota_non_ripristinata(
        st, pids[0], RuntimeError("schermo bloccato " + invio.BOZZA_DA_CANCELLARE), ErroreCRM("y"))
    assert "premi Invio tu" in nota and invio.BOZZA_DA_CANCELLARE not in nota


def test_numero_prova_sbagliato_nomina_la_variabile(monkeypatch: pytest.MonkeyPatch) -> None:
    """R-1098CRM-2: un GAS_CRM_NUMERO_PROVA non valido dice quale impostazione correggere."""
    from modules.crm import invio
    monkeypatch.setenv("GAS_CRM_NUMERO_PROVA", "abc")
    with pytest.raises(ErroreCRM, match="GAS_CRM_NUMERO_PROVA"):
        invio.numero_prova()
    monkeypatch.setenv("GAS_CRM_WHATSAPP_AUTO", "1")
    with pytest.raises(ErroreCRM, match="GAS_CRM_NUMERO_PROVA"):
        invio.prova(CanaleFinto(), "+390000000001")


# ---------------------------------------------------------------------- resa dei testi
# Decisione 44: come rispondono i clienti a ciascun testo (i testi vanno a gruppi diversi).


def test_resa_testi_conta_per_modello(st: CRMStore) -> None:
    from modules.crm import resa
    assert "Nessun messaggio inviato" in resa.testo_resa(st)
    pids = _tre_clienti(st)
    st.aggiorna_messaggio(pids[2], "Ciao, scritto a mano", nota="riscritto")
    for pid in pids:
        st.transiziona_proposta(pid, "inviata", canale="whatsapp_mac")
    st.transiziona_proposta(pids[0], "accettata")
    st.transiziona_proposta(pids[1], "rifiutata")
    righe = {r.modello: r for r in resa.resa_testi(st)}
    principale = righe["cross_sell:1:d39"]
    assert (principale.inviate, principale.accettate, principale.rifiutate) == (2, 1, 1)
    assert principale.tasso_si_pct is None             # troppo pochi per giudicare
    assert righe[resa.SCRITTO_A_MANO].in_attesa == 1
    testo = resa.testo_resa(st)
    assert f"{resa.NOMI_TESTI['cross_sell:1:d39']}: 2 inviati, 1 sì, 1 no" in testo
    assert f"{resa.SCRITTO_A_MANO}: 1 inviato," in testo
    assert "troppo pochi" in testo
    assert "+39" not in testo and "Cliente" not in testo    # nessun dato personale


def test_resa_silenzi_e_sì_dopo_il_silenzio(st: CRMStore) -> None:
    """R-1101CRM-1: «senza risposta» si conta, e un sì arrivato dopo il silenzio è un sì."""
    from modules.crm import resa
    pids = _tre_clienti(st)
    for pid in pids:
        st.transiziona_proposta(pid, "inviata", canale="whatsapp_mac")
    st.transiziona_proposta(pids[0], "senza_risposta")
    st.transiziona_proposta(pids[1], "senza_risposta")
    st.transiziona_proposta(pids[1], "accettata")
    st.transiziona_proposta(pids[2], "superata")
    r = {x.modello: x for x in resa.resa_testi(st)}["cross_sell:1:d39"]
    assert (r.inviate, r.accettate, r.senza_risposta, r.superate, r.in_attesa) == (3, 1, 1, 1, 0)
    assert "1 superati" in resa.testo_resa(st)


def test_resa_non_conta_le_proposte_mai_inviate(st: CRMStore) -> None:
    from modules.crm import resa
    pids = _tre_clienti(st)
    st.transiziona_proposta(pids[0], "scartata")
    assert resa.resa_testi(st) == []


def test_resa_percentuale_con_abbastanza_risposte() -> None:
    from modules.crm.resa import Resa
    r = Resa("cross_sell:1:d39", inviate=12, accettate=3, rifiutate=5, senza_risposta=2,
             in_attesa=2)
    assert r.chiuse == 10 and r.tasso_si_pct == 30
    assert Resa("x", inviate=9, accettate=9).tasso_si_pct is None
    assert Resa("x", inviate=11, accettate=2, rifiutate=9).tasso_si_pct == 18   # 18,18 → 18
    assert Resa("x", inviate=12, accettate=2, rifiutate=10).tasso_si_pct == 17  # 16,67 → 17


def test_resa_testo_con_abbastanza_esiti(st: CRMStore) -> None:
    """R-1102CRM-2: con almeno 10 esiti l'uscita dà la percentuale «su risposte e silenzi» e
    avverte che non si confronta col tasso della dashboard; «superati» solo se ce ne sono."""
    from modules.crm import resa
    pids = _tre_clienti(st, 10)
    for pid in pids:
        st.transiziona_proposta(pid, "inviata", canale="whatsapp_mac")
    for pid in pids[:3]:
        st.transiziona_proposta(pid, "accettata")
    for pid in pids[3:]:
        st.transiziona_proposta(pid, "senza_risposta")
    testo = resa.testo_resa(st)
    assert "30% di sì su risposte e silenzi (3 sì su 10)" in testo
    assert "ancora molto incerta" in testo
    assert "non si confrontano" in testo and "superati" not in testo
    # V-1 di bot e verifica esterna sulla #563: i testi vanno a gruppi diversi, l'uscita lo dice
    assert "ogni testo va a un gruppo diverso" in testo and "ultimi 90 giorni" in testo
    assert "segnati come inviati" in testo        # V-2: forse non tutti partiti


def test_resa_avviso_incerto_solo_sotto_30(st: CRMStore,
                                           monkeypatch: pytest.MonkeyPatch) -> None:
    from modules.crm import resa
    monkeypatch.setattr(resa, "resa_testi", lambda _s: [
        resa.Resa("cross_sell:1:d39", inviate=30, accettate=9, rifiutate=11, senza_risposta=10)])
    testo = resa.testo_resa(st, finestra_giorni=45)
    assert "30% di sì su risposte e silenzi (9 sì su 30)" in testo
    assert "molto incerta" not in testo and "ultimi 45 giorni" in testo


def test_resa_denominatore_sono_gli_esiti_non_gli_inviati(st: CRMStore,
                                                         monkeypatch: pytest.MonkeyPatch) -> None:
    """R-1107CRM-2: «N sì su M» conta gli esiti (attese escluse), non tutti gli inviati."""
    from modules.crm import resa
    monkeypatch.setattr(resa, "resa_testi", lambda _s: [
        resa.Resa("cross_sell:1:d39", inviate=14, accettate=3, rifiutate=4, senza_risposta=3,
                  in_attesa=4)])
    testo = resa.testo_resa(st, finestra_giorni=90)
    assert "30% di sì su risposte e silenzi (3 sì su 10)" in testo and "4 in attesa" in testo


def test_resa_nomi_dei_testi() -> None:
    from modules.crm.resa import SCRITTO_A_MANO as SCRITTO, nome_testo
    assert nome_testo("cross_sell:2:d39").startswith("servizio nuovo, testo 1 (a chi ha un «no»")
    assert "il tuo, principale" in nome_testo("cross_sell:1:d39")
    assert nome_testo("cross_sell:neutro:v1") == "servizio nuovo, testo senza numeri"
    assert nome_testo("referral:2:v1") == "presenta un amico, livello 2 (versione v1)"
    assert nome_testo(SCRITTO) == SCRITTO
    assert nome_testo("altro") == "altro"


def test_cli_testi_resa(tmp_path: Path, monkeypatch: pytest.MonkeyPatch,
                        capsys: pytest.CaptureFixture[str]) -> None:
    from modules.crm import __main__ as cli
    db = tmp_path / ".gas_memory_crm.db"
    CRMStore(db)
    monkeypatch.setenv("GAS_CRM_DB", str(db))
    assert cli.main(["testi-resa"]) == 0
    assert "Nessun messaggio inviato" in capsys.readouterr().out

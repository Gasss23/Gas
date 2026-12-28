"""Voce H24 (R8, chat Mani): clients/voice/ascolto.py con microfono, rilevatore e server
finti (nessun audio vero), più i file di scripts/voce/."""
import http.server
import io
import json
import logging
import math
import os
import plistlib
import shutil
import stat
import subprocess
import sys
import threading
import time
import wave
from datetime import date
from pathlib import Path

import pytest

RADICE = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(RADICE))
from clients.voice import ascolto as a  # noqa: E402

TOKEN = "tok-SEGRETO-ascolto-123"
SILENZIO = [10] * a.BLOCCO           # rumore di fondo, sotto la soglia della voce
VOCE = [2000] * a.BLOCCO             # voce
PAROLA = "PAROLA"                    # blocco che il rilevatore finto riconosce


def _blocchi(*pezzi):
    """Sequenza di blocchi: (blocco, quante volte) o un blocco singolo."""
    for p in pezzi:
        b, n = p if isinstance(p, tuple) else (p, 1)
        for _ in range(n):
            yield b


def _sec(s):
    return int(round(s / a.SEC_BLOCCO))


class Finti:
    def __init__(self, esito=(True, b"MP3", "")):
        self.inviati, self.riprodotti, self.bip, self.svuotati, self.azzerati = [], [], [], 0, 0
        self.esito = esito

    def rilevatore(self, b):
        return 1.0 if b == PAROLA else 0.0

    def invia(self, wav):
        self.inviati.append(wav)
        return self.esito

    def riproduci(self, audio):
        self.riprodotti.append(audio)

    def suona(self, tipo):
        self.bip.append(tipo)

    def svuota(self):
        self.svuotati += 1

    def azzera(self):
        self.azzerati += 1

    def ascolto(self, blocchi, **k):
        return a.Ascolto(iter(blocchi), self.rilevatore, self.invia, self.riproduci, self.suona,
                         svuota=self.svuota, azzera_rilevatore=self.azzera, **k)


def _campioni(wav):
    with wave.open(io.BytesIO(wav)) as w:
        assert (w.getnchannels(), w.getsampwidth(), w.getframerate()) == (1, 2, a.FREQ)
        return w.getnframes()


# ── privacy: prima della parola niente esce ──

def test_senza_parola_niente_invio():
    f = Finti()
    f.ascolto(_blocchi((VOCE, 500), (SILENZIO, 50))).gira()
    assert f.inviati == [] and f.riprodotti == [] and f.bip == []


def test_parola_bip_registrazione_e_risposta():
    f = Finti()
    f.ascolto(_blocchi(PAROLA, (SILENZIO, 3), (VOCE, 20), (SILENZIO, 30)),
              finestra_s=0).gira()
    assert f.bip == ["ok"] and f.riprodotti == [b"MP3"] and len(f.inviati) == 1
    # niente silenzio prima della voce; dopo, il silenzio che chiude la richiesta (0,8 s)
    assert _campioni(f.inviati[0]) == (20 + _sec(0.8)) * a.BLOCCO
    # svuota dopo bip e risposta; azzera prima della risposta (fetta 41: il rilevatore
    # ascolta mentre Gas parla), prima della finestra (R-680-1) e a fine conversazione
    assert f.svuotati >= 2 and f.azzerati == 3


def test_se_non_parli_dopo_la_parola_non_si_invia():
    f = Finti()
    f.ascolto(_blocchi(PAROLA, (SILENZIO, _sec(a.ATTESA_VOCE_S) + 5), (VOCE, 30))).gira()
    assert f.bip == ["ok"] and f.inviati == []


MUTO = [0] * a.BLOCCO                # microfono che dà solo zeri


def test_richiesta_persa_dopo_la_parola_dice_sempre_il_motivo(caplog):
    """Affidabilità (M1, 24-12): se dopo la parola non arriva una richiesta, il log dice
    perché, solo con numeri (secondi, blocchi, volume come multiplo della soglia)."""
    f = Finti()
    with caplog.at_level(logging.INFO, logger="gas.ascolto"):
        f.ascolto(_blocchi(PAROLA, VOCE, VOCE, (SILENZIO, _sec(a.ATTESA_VOCE_S) + 5))).gira()
    assert f.inviati == []
    riga = [r.getMessage() for r in caplog.records if "richiesta persa" in r.getMessage()]
    assert len(riga) == 1 and "nessuna voce entro 5 s" in riga[0]
    assert "2 blocchi sopra la soglia della voce ma mai 3 di fila" in riga[0]
    assert "volume max 10.0× la soglia" in riga[0]


def test_il_microfono_muto_dopo_la_conferma_non_consuma_l_attesa():
    """Caso del 24-12 00:56: zeri dal microfono (per esempio mentre suona la conferma) non
    contano nell'attesa della voce: chi parla appena il microfono torna viene sentito."""
    f = Finti()
    f.ascolto(_blocchi(PAROLA, (MUTO, _sec(4)), (SILENZIO, _sec(3)), (VOCE, 20),
                       (SILENZIO, 30)), finestra_s=0).gira()
    assert len(f.inviati) == 1


def test_microfono_muto_troppo_a_lungo_perde_la_richiesta_col_motivo(caplog):
    f = Finti()
    with caplog.at_level(logging.INFO, logger="gas.ascolto"):
        f.ascolto(_blocchi(PAROLA, (MUTO, _sec(a.MUTO_ATTESA_MAX_S) + 2), (VOCE, 20),
                           (SILENZIO, 30)), finestra_s=0).gira()
    assert f.inviati == []
    assert "richiesta persa dopo la parola: microfono muto" in caplog.text


def test_la_conversazione_chiusa_dice_perche(caplog):
    """Tetto dei turni (GAS_VOICE_MAX_TURNI) e finestra senza voce finiscono nel log."""
    f = Finti()
    with caplog.at_level(logging.INFO, logger="gas.ascolto"):
        f.ascolto(_blocchi(PAROLA, (VOCE, 20), (SILENZIO, 30)), finestra_s=0,
                  max_turni=1).gira()
    assert "tetto dei turni senza ripetere la parola raggiunto (GAS_VOICE_MAX_TURNI=1)" \
        in caplog.text
    caplog.clear()
    f = Finti()
    with caplog.at_level(logging.INFO, logger="gas.ascolto"):
        f.ascolto(_blocchi(PAROLA, (VOCE, 20), (SILENZIO, 30), (SILENZIO, _sec(3))),
                  finestra_s=2, max_turni=3).gira()
    assert "conversazione chiusa: nessuna voce nella finestra di 2 s" in caplog.text


def test_un_clic_dopo_la_parola_non_apre_una_richiesta():
    """R-615-6: dopo la parola la voce comincia con 3 blocchi di fila, come nella
    finestra: un clic (un blocco) non manda niente."""
    f = Finti()
    f.ascolto(_blocchi(PAROLA, (SILENZIO, 3), VOCE, (SILENZIO, 3), VOCE, VOCE,
                       (SILENZIO, _sec(a.ATTESA_VOCE_S) + 5))).gira()
    assert f.inviati == []


def test_l_attesa_dopo_la_parola_conta_anche_i_rumori():
    """R-616-2: rumori brevi (forte-forte-debole) non allungano l'attesa oltre i 5 s:
    dopo ATTESA_VOCE_S la voce vera non apre più una richiesta."""
    f = Finti()
    rumore = [VOCE, VOCE, SILENZIO]
    n = _sec(a.ATTESA_VOCE_S) // 3 + 2
    f.ascolto(_blocchi(PAROLA, *(rumore * n), (VOCE, 10), (SILENZIO, 10))).gira()
    assert f.inviati == []


def test_l_inizio_della_voce_resta_nella_richiesta():
    f = Finti()
    f.ascolto(_blocchi(PAROLA, VOCE, (SILENZIO, 2), (VOCE, 5), (SILENZIO, 10)),
              finestra_s=0).gira()
    assert _campioni(f.inviati[0]) == (5 + 10) * a.BLOCCO


def test_registrazione_al_massimo_30_secondi():
    f = Finti()
    f.ascolto(_blocchi(PAROLA, (VOCE, _sec(60))), finestra_s=0).gira()
    assert _campioni(f.inviati[0]) == _sec(a.REGISTRAZIONE_MAX_S) * a.BLOCCO


VOCE_PIANA = [300] * a.BLOCCO        # voce bassa, come al microfono del MacBook Air


def test_voce_piana_passa_col_default():
    """Prova del 2026-11-05 sul MacBook Air: con soglia 500 la voce dopo il bip non
    passava («torno ad aspettare»). Col default (200) una voce a RMS 300 apre la richiesta."""
    f = Finti()
    f.ascolto(_blocchi(PAROLA, (VOCE_PIANA, 10), (SILENZIO, 10)), finestra_s=0).gira()
    assert len(f.inviati) == 1 and _campioni(f.inviati[0]) == (10 + 10) * a.BLOCCO


def _main_finto(monkeypatch, tmp_path, ambiente, conferma_cls=None, rilevatore=None):
    """Fa girare `main` con microfono, rilevatore, download e Ascolto finti e restituisce
    gli argomenti con cui ha costruito Ascolto. R-671-2: il finto usa k.get e il ciclo di
    riprova di main (§9) fa fallire subito il test invece di restare appeso."""
    monkeypatch.setattr(a, "_GAS_ROOT", tmp_path)
    monkeypatch.setenv("GAS_VOICE_TOKEN", TOKEN)
    for k in ("GAS_ASCOLTO_VOCE_RMS", "GAS_ASCOLTO_CONFERMA", "GAS_ASCOLTO_INTERRUZIONE",
              "GAS_VOICE_FINESTRA", "GAS_VOICE_SEGUITO_MAX",
              "GAS_ASCOLTO_SOGLIA_INTERRUZIONE", "GAS_VOICE_URL", "GAS_VOICE_PORT",
              "GAS_ASCOLTO_SOGLIA", "GAS_ASCOLTO_BLOCCHI_PAROLA", "GAS_VOICE_MAX_TURNI",
              "GAS_ASCOLTO_BLOCCHI_INTERRUZIONE", "GAS_ASCOLTO_VERIFICA",
              "GAS_ASCOLTO_SOGLIA_VERIFICA", "GAS_ASCOLTO_SOGLIA_BASE", "GAS_ASCOLTO_MODELLO",
              "GAS_ASCOLTO_FASI", "GAS_ASCOLTO_SOGLIA_PER"):   # V-3 bot #400
        monkeypatch.delenv(k, raising=False)
    for k, v in ambiente.items():
        monkeypatch.setenv(k, v)
    monkeypatch.setattr(a, "rilevatore_openwakeword",
                        rilevatore or (lambda m, **k: (lambda b: 0.0, lambda: None)))
    monkeypatch.setattr(a, "scarica_conferma", lambda url, token: b"SI")
    monkeypatch.setattr(a, "Conferma", conferma_cls or (lambda scarica: (lambda: scarica())))
    monkeypatch.setattr(a.time, "sleep",
                        lambda s: pytest.fail("main è finito nel ciclo di riprova"))

    class Mic:
        def blocchi(self):
            return iter(())

        def svuota(self):
            pass

        def chiudi(self):
            pass
    visti = []

    class AscoltoFinto:
        def __init__(self, *args, **k):
            visti.append(k)

        def gira(self):
            raise KeyboardInterrupt
    monkeypatch.setattr(a, "Microfono", Mic)
    monkeypatch.setattr(a, "Ascolto", AscoltoFinto)
    assert a.main() == 0 and len(visti) == 1
    return visti[0]


def test_main_normalizza_il_nome_del_modello(monkeypatch, tmp_path, caplog):
    """R-864-1: «Hey Jarvis» nel .env vale hey_jarvis, senza ripiego né avviso."""
    visti = []
    rilevatore = lambda m, **k: (visti.append(m), (lambda b: 0.0, lambda: None))[1]
    with caplog.at_level(logging.INFO, logger="gas.ascolto"):
        _main_finto(monkeypatch, tmp_path, {"GAS_ASCOLTO_MODELLO": " Hey  Jarvis "},
                    rilevatore=rilevatore)
    assert "parola «hey_jarvis»" in caplog.text and "non valido" not in caplog.text
    assert visti == ["hey_jarvis"]   # V-3 bot #407: anche il rilevatore riceve il nome pulito


@pytest.mark.parametrize("valore,atteso", [(None, 200.0), ("350", 350.0), ("abc", 200.0)])
def test_main_passa_la_soglia_della_voce(monkeypatch, tmp_path, valore, atteso):
    """`main` passa ad Ascolto GAS_ASCOLTO_VOCE_RMS, e senza variabile il default 200."""
    k = _main_finto(monkeypatch, tmp_path,
                    {} if valore is None else {"GAS_ASCOLTO_VOCE_RMS": valore})
    assert k.get("voce_rms") == atteso
    assert k.get("finestra_s") == 10.0 and k.get("seguito_max_s") == 15.0
    assert k.get("invia_seguito") is not None
    # sera del 10/11 (zero risposte non richieste): soglia 0,7, niente turni di seguito (1),
    # finestra 10 s, interruzione 0,8; coda dell'eco 0,5 s. Notte 11-12/11: parola su 1 blocco
    # (con 3 di fila la pronuncia italiana non scattava: reports/voce_taratura_2026-11-12.md)
    assert k.get("soglia") == 0.7 and k.get("blocchi_parola") == 1
    # bot #378 V-1: l'interruzione mentre Gas parla resta su 3 blocchi di fila
    assert k.get("blocchi_interruzione") == a.BLOCCHI_INTERRUZIONE_PREDEFINITO == 3
    assert k.get("max_turni") == 1 and k.get("coda_eco_s") == 0.5
    assert a.SOGLIA_INTERRUZIONE_PREDEFINITA == 0.8 > a.SOGLIA_PREDEFINITA
    assert k.get("subito_s") == a.SUBITO_S == 0.6   # prova del 10/11: richiesta d'un fiato
    assert k.get("soglia_interruzione") == a.SOGLIA_INTERRUZIONE_PREDEFINITA


@pytest.mark.parametrize("valore,atteso", [(None, b"SI"), ("1", b"SI"), ("0", None)])
def test_main_passa_la_conferma(monkeypatch, tmp_path, valore, atteso):
    """R-671-1: `main` rispetta GAS_ASCOLTO_CONFERMA (0 = solo il bip)."""
    k = _main_finto(monkeypatch, tmp_path,
                    {} if valore is None else {"GAS_ASCOLTO_CONFERMA": valore})
    conferma = k.get("conferma")
    assert conferma is not None and conferma() == atteso


def test_leggimi_riporta_il_default_della_voce():
    """La tabella di scripts/voce/LEGGIMI.md resta allineata al default del codice."""
    testo = (RADICE / "scripts" / "voce" / "LEGGIMI.md").read_text(encoding="utf-8")
    assert f"| `GAS_ASCOLTO_VOCE_RMS` | {a.VOCE_RMS_PREDEFINITO:g} |" in testo
    assert (f"| `GAS_ASCOLTO_SOGLIA_INTERRUZIONE` | {a.SOGLIA_INTERRUZIONE_PREDEFINITA:g} |"
            in testo)
    assert "| `GAS_ASCOLTO_CONFERMA` | 1 |" in testo
    assert f"| `GAS_ASCOLTO_SOGLIA` | {a.SOGLIA_PREDEFINITA:g} |" in testo
    assert f"| `GAS_ASCOLTO_BLOCCHI_PAROLA` | {a.BLOCCHI_PAROLA_PREDEFINITO} |" in testo
    assert (f"| `GAS_ASCOLTO_BLOCCHI_INTERRUZIONE` | {a.BLOCCHI_INTERRUZIONE_PREDEFINITO} |"
            in testo)
    assert f"| `GAS_VOICE_MAX_TURNI` | {a.MAX_TURNI_PREDEFINITO} |" in testo


# ── fetta 41: interrompere Gas mentre parla, solo con la parola ──

QUASI = "QUASI"                      # blocco con punteggio 0.6: sopra la soglia normale,
                                     # sotto quella dell'interruzione (0.7)


class Suona:
    """Riproduzione finta: dura `blocchi` letture del microfono, poi finisce."""

    def __init__(self, audio, blocchi, log_):
        self.audio, self.resto, self.fermata, self.log = audio, blocchi, False, log_

    def finita(self):
        if self.resto <= 0:
            return True
        self.resto -= 1
        return False

    def ferma(self):
        self.fermata = True
        self.log.append(("ferma", self.audio, self.resto))


class FintiParlano(Finti):
    def __init__(self, risposte, durata=10):
        super().__init__()
        self.risposte, self.durata, self.eventi = list(risposte), durata, []

    def rilevatore(self, b):
        return {PAROLA: 1.0, QUASI: 0.6}.get(b if isinstance(b, str) else None, 0.0)

    def invia(self, wav):
        self.inviati.append(wav)
        return True, self.risposte.pop(0), ""

    def riproduci(self, audio):
        self.riprodotti.append(audio)
        return Suona(audio, self.durata, self.eventi)


def _frasi_chiuse(*frasi):
    chiuse = []

    def gen():
        try:
            for x in frasi:
                yield x
        finally:
            chiuse.append(True)
    return gen(), chiuse


RICHIESTA = ((VOCE, 10), (SILENZIO, 10))


def test_la_parola_interrompe_gas_e_apre_una_nuova_richiesta():
    frasi, chiuse = _frasi_chiuse(b"A", b"B")
    f = FintiParlano([frasi, b"C"])
    f.ascolto(_blocchi(PAROLA, *RICHIESTA, (SILENZIO, 3), PAROLA, *RICHIESTA, (SILENZIO, 20)),
              finestra_s=0).gira()
    # A fermata a metà, B scartata (risposta chiusa), nuova richiesta inviata e C suonata
    assert f.riprodotti == [b"A", b"C"] and chiuse == [True]
    assert f.eventi[0][:2] == ("ferma", b"A") and f.eventi[0][2] > 0
    assert len(f.inviati) == 2 and f.bip == ["ok", "ok"]


def test_richiesta_persa_dopo_l_interruzione_dice_il_motivo(caplog):
    """R-1059S-2: dopo un'interruzione (bip e nuova richiesta) anche una richiesta persa
    dice perché."""
    frasi, chiuse = _frasi_chiuse(b"A", b"B")
    f = FintiParlano([frasi, b"C"])
    with caplog.at_level(logging.INFO, logger="gas.ascolto"):
        f.ascolto(_blocchi(PAROLA, *RICHIESTA, (SILENZIO, 3), PAROLA,
                           (SILENZIO, _sec(a.ATTESA_VOCE_S) + 5)), finestra_s=0).gira()
    assert len(f.inviati) == 1
    assert "richiesta persa dopo l'interruzione: nessuna voce entro 5 s" in caplog.text


def test_la_voce_senza_parola_non_interrompe():
    """Il microfono sente la voce di Gas dalle casse: il volume da solo non interrompe."""
    frasi, chiuse = _frasi_chiuse(b"A", b"B")
    f = FintiParlano([frasi])
    f.ascolto(_blocchi(PAROLA, *RICHIESTA, (VOCE, 40)), finestra_s=0).gira()
    assert f.riprodotti == [b"A", b"B"] and len(f.inviati) == 1 and f.bip == ["ok"]
    assert all(r == 0 for _, _, r in f.eventi)  # finite da sole, non fermate a metà


def test_mentre_gas_parla_serve_la_soglia_piu_alta():
    f = FintiParlano([b"A"])
    f.ascolto(_blocchi(PAROLA, *RICHIESTA, (QUASI, 20)), finestra_s=0).gira()
    assert f.riprodotti == [b"A"] and len(f.inviati) == 1 and f.eventi[0][2] == 0


def test_interruzione_spenta():
    f = FintiParlano([b"A"])
    f.ascolto(_blocchi(PAROLA, *RICHIESTA, PAROLA, (SILENZIO, 20)), finestra_s=0,
              soglia_interruzione=None).gira()
    assert f.riprodotti == [b"A"] and len(f.inviati) == 1 and f.eventi[0][2] == 0


def test_rilevatore_rotto_mentre_gas_parla(caplog):
    """§9: un rilevatore che fallisce durante la risposta non la ferma; una riga sola."""
    f = FintiParlano([b"A"])
    rotto = [False]

    def rilevatore(b):
        if rotto[0]:
            raise RuntimeError("onnx")
        return f.rilevatore(b)
    asc = a.Ascolto(_blocchi(PAROLA, *RICHIESTA, (SILENZIO, 20)), rilevatore, f.invia,
                    lambda audio: (rotto.__setitem__(0, True), f.riproduci(audio))[1],
                    f.suona, finestra_s=0, dorme=lambda s: None)
    with caplog.at_level(logging.WARNING, logger="gas.ascolto"):
        asc.gira()
    assert f.riprodotti == [b"A"] and f.eventi[0][2] == 0
    assert caplog.text.count("rilevatore in errore mentre Gas parla") == 1


def test_frase_fermata_anche_se_il_microfono_finisce():
    f = FintiParlano([b"A"], durata=50)
    f.ascolto(_blocchi(PAROLA, *RICHIESTA, (SILENZIO, 3)), finestra_s=0).gira()
    assert f.eventi and f.eventi[0][0] == "ferma" and f.eventi[0][2] > 0


def test_le_interruzioni_restano_sotto_max_turni():
    """R-668-1: se la voce di Gas facesse scattare la parola, le interruzioni di fila non
    azzerano il tetto: al più max_turni richieste per conversazione."""
    f = FintiParlano([b"A", b"B", b"C", b"D"])
    giro = (*RICHIESTA, (SILENZIO, 2), PAROLA)
    # dopo la seconda interruzione si torna ad aspettare la parola: la voce che segue
    # (senza parola) non apre una terza richiesta
    f.ascolto(_blocchi(PAROLA, *giro, *giro, *RICHIESTA, (SILENZIO, 20)),
              finestra_s=0, max_turni=2).gira()
    assert len(f.inviati) == 2 and f.riprodotti == [b"A", b"B"]


def test_dopo_l_interruzione_il_bip_non_entra_nella_richiesta():
    """R-668-3: dopo il bip dell'interruzione il microfono si svuota (il bip non deve
    finire nella nuova richiesta): uno svuotamento in più di una risposta normale."""
    frasi, _ = _frasi_chiuse(b"A", b"B")
    f = FintiParlano([frasi, b"C"])
    svuotati_al_bip = []
    f.suona = lambda tipo: (f.bip.append(tipo), svuotati_al_bip.append(f.svuotati))
    f.ascolto(_blocchi(PAROLA, *RICHIESTA, (SILENZIO, 3), PAROLA, *RICHIESTA, (SILENZIO, 20)),
              finestra_s=0).gira()
    # bip della parola e bip dell'interruzione: dopo ciascuno uno svuotamento
    assert f.bip == ["ok", "ok"] and len(f.inviati) == 2
    prima_del_secondo = svuotati_al_bip[1]
    assert prima_del_secondo == 2  # bip iniziale + fine del turno interrotto
    assert f.svuotati == prima_del_secondo + 2  # svuota dopo il bip + fine del turno con C


class _Rotta:
    def __init__(self, rompe_finita, rompe_ferma):
        self.rompe_finita, self.rompe_ferma, self.fermata = rompe_finita, rompe_ferma, 0

    def finita(self):
        if self.rompe_finita:
            raise OSError("poll")
        return False

    def ferma(self):
        self.fermata += 1
        if self.rompe_ferma:
            raise OSError("terminate")


@pytest.mark.parametrize("rompe_finita,rompe_ferma", [(True, False), (False, True), (True, True)])
def test_riproduzione_rotta_non_esce_dal_turno(caplog, rompe_finita, rompe_ferma):
    """R-668-2: un errore di finita() o di ferma() resta dentro il turno (§9): la frase si
    ferma, si passa alla successiva e il turno finisce bene."""
    rotte = []

    def riproduci(audio):
        r = _Rotta(rompe_finita, rompe_ferma)
        rotte.append(r)
        return r
    frasi, chiuse = _frasi_chiuse(b"A", b"B")
    f = Finti(esito=(True, frasi, ""))
    asc = a.Ascolto(_blocchi((SILENZIO, 3)) if rompe_finita else iter([]), f.rilevatore,
                    f.invia, riproduci, f.suona, svuota=f.svuota)
    with caplog.at_level(logging.WARNING, logger="gas.ascolto"):
        assert asc.turno([VOCE] * 3) is True
    assert len(rotte) == 2 and all(r.fermata == 1 for r in rotte) and chiuse == [True]
    assert not asc.interrotto
    if rompe_finita:
        assert "riproduzione: stato illeggibile" in caplog.text
    if rompe_ferma:
        assert "arresto della riproduzione fallito" in caplog.text


# ── fetta 42: «Sì, signore?» al posto del bip ──

def test_dopo_la_parola_jarvis_dice_si_signore():
    f = FintiParlano([b"A"], durata=3)
    f.ascolto(_blocchi(PAROLA, (SILENZIO, 5), *RICHIESTA, (SILENZIO, 20)), finestra_s=0,
              conferma=lambda: b"SI-SIGNORE").gira()
    assert f.riprodotti == [b"SI-SIGNORE", b"A"] and f.bip == [] and len(f.inviati) == 1


@pytest.mark.parametrize("conferma", [lambda: None, lambda: b"", lambda: 1 / 0])
def test_senza_conferma_resta_il_bip(conferma):
    """Conferma non pronta, vuota o rotta (§9): il bip di sempre, e si va avanti."""
    f = FintiParlano([b"A"])
    f.ascolto(_blocchi(PAROLA, *RICHIESTA, (SILENZIO, 20)), finestra_s=0,
              conferma=conferma).gira()
    assert f.bip == ["ok"] and f.riprodotti == [b"A"] and len(f.inviati) == 1


def test_conferma_che_non_suona_diventa_bip():
    f = FintiParlano([b"A"])

    def riproduci(audio):
        if audio == b"SI":
            raise OSError("afplay")
        return f.riproduci(audio)
    a.Ascolto(_blocchi(PAROLA, *RICHIESTA, (SILENZIO, 20)), f.rilevatore, f.invia, riproduci,
              f.suona, finestra_s=0, conferma=lambda: b"SI").gira()
    assert f.bip == ["ok"] and f.riprodotti == [b"A"] and len(f.inviati) == 1


def test_la_conferma_non_si_interrompe_e_poi_si_svuota():
    """La parola ripetuta mentre Jarvis dice «Sì, signore?» non apre niente; il microfono
    si svuota dopo la conferma, che quindi non entra nella richiesta."""
    f = FintiParlano([b"A"], durata=5)
    svuotati_al_secondo_audio = []
    riproduci = f.riproduci

    def segna(audio):
        if audio == b"A":
            svuotati_al_secondo_audio.append(f.svuotati)
        return riproduci(audio)
    f.riproduci = segna
    f.ascolto(_blocchi(PAROLA, PAROLA, PAROLA, *RICHIESTA, (SILENZIO, 20)), finestra_s=0,
              conferma=lambda: b"SI").gira()
    assert f.riprodotti == [b"SI", b"A"] and f.eventi[0] == ("ferma", b"SI", 0)
    assert len(f.inviati) == 1 and svuotati_al_secondo_audio == [1]


def test_nella_finestra_e_all_interruzione_niente_conferma():
    """«Sì, signore?» solo alla prima attivazione con la parola: nella finestra
    non serve, e all'interruzione resta il bip (più rapido)."""
    chiamate = []

    def conferma():
        chiamate.append(1)
        return b"SI"
    frasi, _ = _frasi_chiuse(b"A", b"B")
    f = FintiParlano([frasi, b"C", b"D"], durata=3)
    f.ascolto(_blocchi(PAROLA, (SILENZIO, 3), *RICHIESTA, PAROLA, *RICHIESTA, (SILENZIO, 3),
                       *RICHIESTA, (SILENZIO, 20)), finestra_s=12, conferma=conferma).gira()
    assert chiamate == [1] and f.bip == ["ok"] and len(f.inviati) == 3
    assert f.riprodotti[0] == b"SI" and f.riprodotti.count(b"SI") == 1

@pytest.mark.parametrize("acceso,soglia,atteso", [
    (None, None, 0.8), ("1", "0.9", 0.9), ("0", "0.9", None), (None, "abc", 0.8),
    (None, "5", 1.0), (" 0 ", None, None),
])
def test_soglia_interruzione_dall_ambiente(monkeypatch, acceso, soglia, atteso):
    for k, v in (("GAS_ASCOLTO_INTERRUZIONE", acceso), ("GAS_ASCOLTO_SOGLIA_INTERRUZIONE", soglia)):
        if v is None:
            monkeypatch.delenv(k, raising=False)
        else:
            monkeypatch.setenv(k, v)
    assert a.soglia_interruzione() == atteso


# ── fetta 43 parte 2: finestra di 40 s e difese dei turni di seguito ──

class FintiSeguito(Finti):
    """Invio finto che distingue il turno dopo la parola da quello di seguito."""

    def __init__(self, esiti):
        super().__init__()
        self.esiti, self.tipi = list(esiti), []

    def _esito(self, tipo):
        self.tipi.append(tipo)
        return self.esiti.pop(0) if self.esiti else (True, b"MP3", "", "")

    def ascolto(self, blocchi, **k):
        return a.Ascolto(iter(blocchi), self.rilevatore,
                         lambda wav: (self.inviati.append(wav), self._esito("parola"))[1],
                         self.riproduci, self.suona, svuota=self.svuota,
                         azzera_rilevatore=self.azzera,
                         invia_seguito=lambda wav: (self.inviati.append(wav),
                                                    self._esito("seguito"))[1], **k)


SEGUITO = ((VOCE, 10), (SILENZIO, 10))   # una richiesta di seguito da 0,8 s di voce


def test_finestra_15_s_del_costruttore_e_10_s_di_main():
    """Correzione 10/11/2026: finestra di 15 s (default del costruttore, quello dei test;
    main usa FINESTRA_PREDEFINITA_S, 10 s dalla sera del 10/11)."""
    assert a.FINESTRA_PREDEFINITA_S == 10.0 and a.SEGUITO_MAX_PREDEFINITO_S == 15.0
    f = FintiSeguito([])
    asc = f.ascolto(_blocchi(PAROLA, *RICHIESTA, (SILENZIO, _sec(12)), *SEGUITO,
                             (SILENZIO, _sec(20))))
    asc.gira()
    assert asc.finestra_s == 15.0 and f.tipi == ["parola", "seguito"]
    f = FintiSeguito([])
    f.ascolto(_blocchi(PAROLA, *RICHIESTA, (SILENZIO, _sec(16)), *SEGUITO,
                       (SILENZIO, _sec(20)))).gira()
    assert f.tipi == ["parola"]   # dopo 15 s di silenzio la conversazione è chiusa


def test_il_turno_di_seguito_usa_l_invio_di_seguito():
    f = FintiSeguito([])
    f.ascolto(_blocchi(PAROLA, *RICHIESTA, *SEGUITO, *SEGUITO, (SILENZIO, _sec(50)))).gira()
    assert f.tipi == ["parola", "seguito", "seguito"] and f.bip == ["ok"]


def test_comando_fine_chiude_la_conversazione_senza_bip(caplog):
    f = FintiSeguito([(True, b"A", "", ""), (True, None, "", "fine")])
    with caplog.at_level(logging.INFO, logger="gas.ascolto"):
        f.ascolto(_blocchi(PAROLA, *RICHIESTA, *SEGUITO, *SEGUITO,
                           (SILENZIO, _sec(50)))).gira()
    assert f.tipi == ["parola", "seguito"] and f.riprodotti == [b"A"] and f.bip == ["ok"]
    # chiusa per il comando del server, non come un errore
    assert "non rivolto a Gas" in caplog.text and "non riuscito" not in caplog.text


def test_comando_fine_sul_primo_turno_non_parla_di_seguito(caplog):
    """Prova del 25/11: «fine» sul primo turno (trascrizione vuota) non è un seguito."""
    f = FintiSeguito([(True, None, "", "fine")])
    with caplog.at_level(logging.INFO, logger="gas.ascolto"):
        f.ascolto(_blocchi(PAROLA, *RICHIESTA, (SILENZIO, _sec(50)))).gira()
    assert f.tipi == ["parola"] and f.riprodotti == []
    assert "richiesta scartata dal server" in caplog.text
    assert "non rivolto a Gas" not in caplog.text


def test_comando_pausa_suona_va_bene_e_chiude():
    f = FintiSeguito([(True, b"A", "", ""), (True, b"VA-BENE", "", "pausa")])
    f.ascolto(_blocchi(PAROLA, *RICHIESTA, *SEGUITO, *SEGUITO, (SILENZIO, _sec(50)))).gira()
    assert f.tipi == ["parola", "seguito"] and f.riprodotti == [b"A", b"VA-BENE"]
    assert f.bip == ["ok"]


def test_pausa_dopo_la_parola_chiude_anche_senza_audio():
    """«Hey Jarvis, pausa» oltre il tetto orario: 429 col comando, o niente audio: si chiude
    in silenzio, come una pausa riuscita."""
    f = FintiSeguito([(False, None, "HTTP 429", "pausa")])
    f.ascolto(_blocchi(PAROLA, *RICHIESTA, *SEGUITO, (SILENZIO, _sec(50)))).gira()
    assert f.tipi == ["parola"] and f.bip == ["ok"]


@pytest.mark.parametrize("esito", [(False, None, "HTTP 500", ""), (False, None, "HTTP 429"),
                                   (True, iter([]), "", "")])
def test_errore_di_seguito_chiude_senza_bip(esito):
    """R-675-5-M2: col cervello forte spento i turni di seguito ricevono 500. Qualsiasi errore
    (o risposta senza voce) chiude la conversazione, mai bip a ripetizione."""
    f = FintiSeguito([(True, b"A", "", ""), esito])
    f.ascolto(_blocchi(PAROLA, *RICHIESTA, *SEGUITO, *SEGUITO, (SILENZIO, _sec(50)))).gira()
    assert f.tipi == ["parola", "seguito"] and f.bip == ["ok"]


def test_errore_dopo_la_parola_fa_ancora_il_bip():
    f = FintiSeguito([(False, None, "HTTP 500", "")])
    f.ascolto(_blocchi(PAROLA, *RICHIESTA, (SILENZIO, _sec(50)))).gira()
    assert f.bip == ["ok", "errore"]


def test_parlato_lungo_senza_parola_non_si_invia():
    """(a)+(b): una richiesta di seguito che arriva a 15 s è parlato della stanza: non va al
    server e la conversazione si chiude."""
    f = FintiSeguito([])
    f.ascolto(_blocchi(PAROLA, *RICHIESTA, (VOCE, _sec(20)), (SILENZIO, 10), *SEGUITO,
                       (SILENZIO, _sec(50)))).gira()
    assert f.tipi == ["parola"] and len(f.inviati) == 1


def test_il_parlato_lungo_si_smette_di_registrare_a_15_s():
    """La registrazione di seguito si ferma al tetto (non va avanti fino a 30 s): dopo,
    il microfono torna subito al rilevatore della parola."""
    visti = []
    f = FintiSeguito([])

    def rilevatore(b):
        visti.append(b is VOCE)
        return f.rilevatore(b)
    asc = a.Ascolto(_blocchi(PAROLA, *RICHIESTA, (VOCE, _sec(25)), (SILENZIO, 20)), rilevatore,
                    lambda wav: (f.inviati.append(wav), (True, b"MP3", "", ""))[1],
                    f.riproduci, f.suona, svuota=f.svuota)
    asc.gira()
    assert len(f.inviati) == 1
    assert sum(visti) >= _sec(25) - _sec(a.SEGUITO_MAX_PREDEFINITO_S) - 2


def test_parlato_di_seguito_sotto_il_tetto_si_invia():
    f = FintiSeguito([])
    f.ascolto(_blocchi(PAROLA, *RICHIESTA, (VOCE, _sec(14)), (SILENZIO, 10),
                       (SILENZIO, _sec(50)))).gira()
    assert f.tipi == ["parola", "seguito"]


def test_dopo_la_parola_la_richiesta_lunga_va_ancora_fino_a_30_s():
    f = FintiSeguito([])
    f.ascolto(_blocchi(PAROLA, (VOCE, _sec(20)), (SILENZIO, 10), (SILENZIO, _sec(50)))).gira()
    assert f.tipi == ["parola"] and _campioni(f.inviati[0]) == (_sec(20) + 10) * a.BLOCCO


def test_interrotto_un_turno_di_seguito_il_successivo_non_lo_e():
    frasi, _ = _frasi_chiuse(b"B", b"C")
    f = FintiSeguito([(True, b"A", "", ""), (True, frasi, "", "")])
    f.riproduci = lambda audio: (f.riprodotti.append(audio), Suona(audio, 3, []))[1]
    f.ascolto(_blocchi(PAROLA, *RICHIESTA, *SEGUITO, PAROLA, *RICHIESTA,
                       (SILENZIO, _sec(50)))).gira()
    assert f.tipi == ["parola", "seguito", "parola"]


PAROLA_DETTA = [2100] * a.BLOCCO     # «Hey Jarvis» detto: è voce e il rilevatore la sente


def _finti_con_parola_detta(esiti=()):
    f = FintiSeguito(list(esiti))
    f.rilevatore = lambda b: 1.0 if (b is PAROLA_DETTA or b == PAROLA) else 0.0
    return f


def test_parola_nella_finestra_e_una_richiesta_normale():
    """V-1 bot #341: «Hey Jarvis, …» detto nella finestra non è un turno di seguito: va con
    l'invio normale (gli strumenti, niente «ripetimelo»)."""
    f = _finti_con_parola_detta()
    f.ascolto(_blocchi(PAROLA, *RICHIESTA, (SILENZIO, 5), PAROLA_DETTA, *SEGUITO,
                       (SILENZIO, _sec(50)))).gira()
    assert f.tipi == ["parola", "parola"]


def test_parola_a_meta_della_frase_nella_finestra():
    """Il rilevatore resta acceso anche mentre si registra: la parola sentita dopo l'inizio
    della voce rende normale il turno e alza il tetto a 30 s (si invia anche oltre i 15 s)."""
    f = _finti_con_parola_detta()
    f.ascolto(_blocchi(PAROLA, *RICHIESTA, (VOCE, 5), PAROLA_DETTA, (VOCE, _sec(18)),
                       (SILENZIO, 10), (SILENZIO, _sec(50)))).gira()
    assert f.tipi == ["parola", "parola"]
    assert _campioni(f.inviati[1]) > _sec(15) * a.BLOCCO


VOCE_STANZA = [1900] * a.BLOCCO      # parlato della stanza prima della parola


def test_parlato_prima_della_parola_non_parte():
    """V-1 bot su 23d9c1c (R-693-2): la parola a metà di un turno di seguito rende normale la
    richiesta, ma il parlato della stanza di prima non parte: si tiene solo da poco prima
    della parola."""
    f = _finti_con_parola_detta()
    f.ascolto(_blocchi(PAROLA, *RICHIESTA, (VOCE_STANZA, _sec(8)), PAROLA_DETTA, (VOCE, 20),
                       (SILENZIO, 10), (SILENZIO, _sec(50)))).gira()
    assert f.tipi == ["parola", "parola"]
    campioni = _campioni(f.inviati[1])
    tenuti = a.blocchi_per(a.PRIMA_DELLA_PAROLA_S) - 1
    assert campioni == (tenuti + 1 + 20 + 10) * a.BLOCCO   # niente 8 s di stanza


def test_dopo_la_parola_nella_finestra_il_turno_dopo_torna_di_seguito():
    f = _finti_con_parola_detta()
    f.ascolto(_blocchi(PAROLA, *RICHIESTA, PAROLA_DETTA, *SEGUITO, *SEGUITO,
                       (SILENZIO, _sec(50)))).gira()
    assert f.tipi == ["parola", "parola", "seguito"]


def test_rilevatore_azzerato_prima_della_finestra():
    """R-680-1: dopo la risposta (il rilevatore ha sentito la voce di Gas) si azzera prima
    della finestra: un residuo fra 0,5 e 0,7 non deve rendere «normale» il turno di seguito."""
    f = FintiSeguito([])
    residuo = [0.0]

    def rilevatore(b):
        if b == PAROLA:
            return 1.0
        return residuo[0]

    def azzera():
        f.azzerati += 1
        residuo[0] = 0.0

    def riproduci(audio):
        f.riprodotti.append(audio)
        residuo[0] = 0.6   # la voce di Gas lascia un punteggio sotto 0,7 ma sopra 0,5
        return None
    a.Ascolto(_blocchi(PAROLA, *RICHIESTA, *SEGUITO, (SILENZIO, _sec(50))), rilevatore,
              lambda wav: (f.inviati.append(wav), f._esito("parola"))[1], riproduci, f.suona,
              svuota=f.svuota, azzera_rilevatore=azzera,
              invia_seguito=lambda wav: (f.inviati.append(wav), f._esito("seguito"))[1]).gira()
    assert f.tipi == ["parola", "seguito"]


RUMORE_PAROLA = [5] * a.BLOCCO      # rumore che il rilevatore scambia per la parola


def test_parola_lontana_dalla_voce_non_conta():
    """V-1 ve su 562f137 (R-680-2): un falso positivo sentito 20 s prima del parlato della
    stanza non lo rende un turno normale: resta di seguito (e oltre 15 s non parte)."""
    f = FintiSeguito([])
    f.rilevatore = lambda b: 1.0 if (b is RUMORE_PAROLA or b == PAROLA) else 0.0
    f.ascolto(_blocchi(PAROLA, *RICHIESTA, (SILENZIO, 3), RUMORE_PAROLA, (SILENZIO, _sec(10)),
                       *SEGUITO, (SILENZIO, _sec(50)))).gira()
    assert f.tipi == ["parola", "seguito"]


def test_parola_appena_prima_della_voce_conta():
    f = FintiSeguito([])
    f.rilevatore = lambda b: 1.0 if (b is RUMORE_PAROLA or b == PAROLA) else 0.0
    f.ascolto(_blocchi(PAROLA, *RICHIESTA, (SILENZIO, 3), RUMORE_PAROLA, (SILENZIO, 10),
                       *SEGUITO, (SILENZIO, _sec(50)))).gira()
    assert f.tipi == ["parola", "parola"]


def test_senza_parola_la_frase_lunga_resta_scartata():
    f = _finti_con_parola_detta()
    f.ascolto(_blocchi(PAROLA, *RICHIESTA, (VOCE, 5), (VOCE, _sec(18)),
                       (SILENZIO, 10), (SILENZIO, _sec(50)))).gira()
    assert f.tipi == ["parola"]


def test_rilevatore_rotto_nella_finestra_non_ferma_niente():
    f = FintiSeguito([])
    rotto = [False]

    def rilevatore(b):
        if rotto[0]:
            raise RuntimeError("onnx")
        return f.rilevatore(b)
    asc = a.Ascolto(_blocchi(PAROLA, *RICHIESTA, *SEGUITO, (SILENZIO, _sec(50))), rilevatore,
                    lambda wav: (f.inviati.append(wav), f._esito("parola"))[1],
                    lambda audio: (rotto.__setitem__(0, True), f.riproduci(audio))[1],
                    f.suona, svuota=f.svuota, dorme=lambda s: None,
                    invia_seguito=lambda wav: (f.inviati.append(wav), f._esito("seguito"))[1])
    asc.gira()
    assert f.tipi == ["parola", "seguito"]


def test_dopo_l_interruzione_il_turno_non_e_di_seguito():
    frasi, _ = _frasi_chiuse(b"A", b"B")
    f = FintiSeguito([(True, frasi, "", "")])
    f.riproduci = lambda audio: (f.riprodotti.append(audio), Suona(audio, 3, []))[1]
    f.ascolto(_blocchi(PAROLA, *RICHIESTA, PAROLA, *RICHIESTA, *SEGUITO,
                       (SILENZIO, _sec(50)))).gira()
    assert f.tipi == ["parola", "parola", "seguito"]


# ── riserve della fetta 43 parte 2 (review #676, verifica esterna #341) ──

def test_dopo_un_fine_la_conversazione_dopo_ha_ancora_i_turni_di_seguito():
    """R-676-1: `chiudi` si azzera a ogni turno. «fine» nella prima conversazione; nella
    seconda (nuova parola) il turno di seguito c'è ancora."""
    f = FintiSeguito([(True, b"A", "", ""), (True, None, "", "fine"),
                      (True, b"B", "", ""), (True, b"C", "", "")])
    f.ascolto(_blocchi(PAROLA, *RICHIESTA, *SEGUITO, (SILENZIO, _sec(5)),
                       PAROLA, *RICHIESTA, *SEGUITO, (SILENZIO, _sec(50)))).gira()
    assert f.tipi == ["parola", "seguito", "parola", "seguito"]


def test_parola_e_pausa_con_audio_chiude_subito():
    """R-676-1: «Hey Jarvis, pausa» (turno dopo la parola) con «Va bene.» chiude: nessun
    turno di seguito, si torna ad aspettare la parola."""
    f = FintiSeguito([(True, b"VA-BENE", "", "pausa")])
    f.ascolto(_blocchi(PAROLA, *RICHIESTA, *SEGUITO, (SILENZIO, _sec(50)))).gira()
    assert f.tipi == ["parola"] and f.riprodotti == [b"VA-BENE"] and f.bip == ["ok"]


def test_fine_anche_dopo_la_parola_chiude_senza_bip():
    """V-3 ve #341: «fine» chiude anche su un turno non di seguito."""
    f = FintiSeguito([(True, None, "", "fine")])
    f.ascolto(_blocchi(PAROLA, *RICHIESTA, *SEGUITO, (SILENZIO, _sec(50)))).gira()
    assert f.tipi == ["parola"] and f.bip == ["ok"] and f.riprodotti == []


def test_fine_svuota_il_microfono():
    """R-676-2: dopo «fine» il microfono si svuota (una volta per il turno)."""
    f = FintiSeguito([(True, b"A", "", ""), (True, None, "", "fine")])
    f.ascolto(_blocchi(PAROLA, *RICHIESTA, *SEGUITO, (SILENZIO, _sec(50)))).gira()
    g = FintiSeguito([(True, b"A", "", ""), (False, None, "HTTP 500", "")])
    g.ascolto(_blocchi(PAROLA, *RICHIESTA, *SEGUITO, (SILENZIO, _sec(50)))).gira()
    assert f.svuotati == g.svuotati and f.svuotati >= 3


def test_pausa_interrotta_dalla_parola_apre_la_nuova_domanda():
    """V-4 ve #341, comportamento scelto: se durante «Va bene.» dici di nuovo la parola,
    vince la parola (bip e nuova domanda), come per ogni interruzione."""
    f = FintiSeguito([(True, b"VA-BENE", "", "pausa"), (True, b"B", "", "")])
    f.riproduci = lambda audio: (f.riprodotti.append(audio), Suona(audio, 5, []))[1]
    f.ascolto(_blocchi(PAROLA, *RICHIESTA, (SILENZIO, 2), PAROLA, *RICHIESTA,
                       (SILENZIO, _sec(50)))).gira()
    assert f.tipi[:2] == ["parola", "parola"] and f.bip == ["ok", "ok"]


# ── riserva della #336: Gas che dice la parola non si interrompe da solo ──

class _Lettore:
    def __init__(self, righe):
        self.righe, self.chiuso = list(righe), False

    def readline(self, n):
        return self.righe.pop(0) if self.righe else b""

    def close(self):
        self.chiuso = True


def _riga_pezzi(**k):
    return (json.dumps(k) + "\n").encode()


def test_frasi_ndjson_tengono_il_testo():
    r = _Lettore([_riga_pezzi(content="Ciao. Di' Hey Jarvis.", pezzi=2,
                              audio=_b64.b64encode(b"A").decode()),
                  _riga_pezzi(audio=_b64.b64encode(b"B").decode()), _riga_pezzi(fine=True)])
    fr = a._frasi_ndjson(r)
    assert fr.testo == "" and list(fr) == [b"A", b"B"] and fr.testo.startswith("Ciao")
    assert r.chiuso


def test_frasi_ndjson_prima_frase_in_anticipo_senza_testo():
    # notte 11-12/11: il server manda la prima frase prima del testo (riga «anticipo»)
    r = _Lettore([_riga_pezzi(audio=_b64.b64encode(b"A").decode(), anticipo=True),
                  _riga_pezzi(content="Uno. Due.", pezzi=1, audio=_b64.b64encode(b"B").decode()),
                  _riga_pezzi(fine=True)])
    fr = a._frasi_ndjson(r)
    assert list(fr) == [b"A", b"B"] and fr.testo == "Uno. Due." and r.chiuso


def test_turno_fallito_dopo_la_prima_frase_suona_il_bip_d_errore():
    # revisore #799 R2: prima frase anticipata, poi il turno fallisce → bip d'errore
    r = _Lettore([_riga_pezzi(audio=_b64.b64encode(b"A").decode(), anticipo=True),
                  _riga_pezzi(errore_voce="Pipeline esausta", errore_turno=True),
                  _riga_pezzi(fine=True)])
    f = Finti(esito=(True, a._frasi_ndjson(r), ""))
    f.ascolto(_blocchi(PAROLA, (VOCE, 10), (SILENZIO, 30)), finestra_s=0).gira()
    assert f.riprodotti == [b"A"] and "errore" in f.bip
    # un errore della sola voce a metà (TTS) resta senza bip, come prima
    r2 = _Lettore([_riga_pezzi(content="x", audio=_b64.b64encode(b"A").decode()),
                   _riga_pezzi(errore_voce="Errore TTS")])
    g = Finti(esito=(True, a._frasi_ndjson(r2), ""))
    g.ascolto(_blocchi(PAROLA, (VOCE, 10), (SILENZIO, 30)), finestra_s=0).gira()
    assert g.riprodotti == [b"A"] and "errore" not in g.bip


@pytest.mark.parametrize("testo,interrompe", [
    ("Per svegliarmi di' Hey Jarvis.", False), ("JARVIS è il mio nome.", False),
    ("Basta dire ehi Gas.", False), ("Il tempo è bello.", True), ("Jarvisiano no", True),
])
def test_se_gas_dice_la_parola_non_si_interrompe(testo, interrompe):
    """Eco delle casse (riserva #336): se il testo della risposta contiene la parola, la
    parola sentita mentre Gas parla non lo interrompe."""
    class Risp:
        def __init__(self):
            self.testo = testo
            self._it = iter([b"A", b"B"])

        def __iter__(self):
            return self

        def __next__(self):
            return next(self._it)
    f = FintiParlano([Risp()], durata=5)
    f.ascolto(_blocchi(PAROLA, *RICHIESTA, (SILENZIO, 2), PAROLA, (SILENZIO, _sec(20))),
              finestra_s=0).gira()
    assert (f.riprodotti == [b"A"]) is interrompe and (f.bip == ["ok", "ok"]) is interrompe

# ── finestra dopo la risposta ──

def test_finestra_continua_senza_parola():
    f = Finti()
    f.ascolto(_blocchi(PAROLA, (VOCE, 10), (SILENZIO, 10),
                       (SILENZIO, _sec(5)), (VOCE, 10), (SILENZIO, 10),
                       (SILENZIO, _sec(20))), finestra_s=12).gira()
    assert len(f.inviati) == 2 and f.bip == ["ok"]
    assert _campioni(f.inviati[1]) == (10 + 10) * a.BLOCCO


def test_finestra_scaduta_torna_alla_parola():
    f = Finti()
    f.ascolto(_blocchi(PAROLA, (VOCE, 10), (SILENZIO, 10),
                       (SILENZIO, _sec(13)), (VOCE, 10), (SILENZIO, 10)),
              finestra_s=12).gira()
    assert len(f.inviati) == 1  # la voce dopo 13 s senza parola non parte


def test_voce_breve_nella_finestra_non_apre_un_turno():
    """Un colpo di tosse (un blocco) non è una richiesta."""
    f = Finti()
    f.ascolto(_blocchi(PAROLA, (VOCE, 10), (SILENZIO, 10),
                       VOCE, (SILENZIO, _sec(13))), finestra_s=12).gira()
    assert len(f.inviati) == 1


def test_massimo_dei_turni_di_fila():
    f = Finti()
    turno = [(VOCE, 10), (SILENZIO, 10), (SILENZIO, 5)]
    f.ascolto(_blocchi(PAROLA, *(turno * 5)), finestra_s=12, max_turni=2).gira()
    assert len(f.inviati) == 2


def test_dopo_la_finestra_la_parola_riattiva():
    f = Finti()
    f.ascolto(_blocchi(PAROLA, (VOCE, 10), (SILENZIO, 10), (SILENZIO, _sec(13)),
                       PAROLA, (VOCE, 10), (SILENZIO, 10)), finestra_s=12).gira()
    assert len(f.inviati) == 2 and f.bip == ["ok", "ok"]


# ── fail-safe ──

def test_invio_fallito_bip_di_errore_e_niente_finestra():
    f = Finti(esito=(False, None, "HTTP 503"))
    f.ascolto(_blocchi(PAROLA, (VOCE, 10), (SILENZIO, 10), (VOCE, 10), (SILENZIO, 10)),
              finestra_s=12).gira()
    assert f.bip == ["ok", "errore"] and f.riprodotti == [] and len(f.inviati) == 1
    assert f.svuotati == 2  # dopo il bip iniziale e dopo il bip di errore (V-3 bot #323)


def test_eccezioni_delle_parti_non_fermano_l_ascolto():
    class Rotti(Finti):
        def __init__(self):
            super().__init__()
            self.chiamate = 0

        def rilevatore(self, b):
            self.chiamate += 1
            if self.chiamate == 1:
                raise RuntimeError("modello")
            return super().rilevatore(b)

        def invia(self, wav):
            self.inviati.append(wav)
            raise OSError("rete")

        def suona(self, tipo):
            self.bip.append(tipo)
            raise OSError("afplay")

    f = Rotti()
    f.ascolto(_blocchi(SILENZIO, PAROLA, (VOCE, 5), (SILENZIO, 10),
                       PAROLA, (VOCE, 5), (SILENZIO, 10))).gira()
    assert len(f.inviati) == 2 and f.bip == ["ok", "errore", "ok", "errore"]


def test_rilevatore_sempre_in_errore_log_limitato_e_pausa_crescente(caplog):
    """V-1 ve #323: un rilevatore rotto non scrive una riga per blocco e non gira a vuoto:
    log al 1°, 2°, 4°, 8°… errore, pausa crescente fino a 60 s, microfono svuotato."""
    pause = []

    class Rotto(Finti):
        def rilevatore(self, b):
            raise RuntimeError("modello")

    f = Rotto()
    with caplog.at_level(logging.WARNING, logger="gas.ascolto"):
        a.Ascolto(iter(_blocchi((SILENZIO, 1000))), f.rilevatore, f.invia, f.riproduci,
                  f.suona, svuota=f.svuota, dorme=pause.append).gira()
    righe = [r for r in caplog.records if "rilevatore: errore" in r.getMessage()]
    assert len(righe) == 10  # 1, 2, 4, …, 512
    assert pause[:4] == [0.5, 1.0, 2.0, 4.0] and max(pause) == a.PAUSA_ERRORI_MAX_S
    assert len(pause) == 998 and f.svuotati == 998 and f.inviati == []


def test_rilevatore_in_errore_per_giorni_resta_a_60_secondi(caplog):
    """R-624-1: oltre i 1027 errori di fila `2 ** (n - 3)` non entra in un float: la
    pausa deve restare 60 s e il log logaritmico, senza «pausa fallita» a ogni blocco."""
    pause = []

    def rotto(b):
        raise RuntimeError("modello")

    f = Finti()
    with caplog.at_level(logging.WARNING, logger="gas.ascolto"):
        a.Ascolto(iter(_blocchi((SILENZIO, 1200))), rotto, f.invia, f.riproduci, f.suona,
                  svuota=f.svuota, dorme=pause.append).gira()
    testo = [r.getMessage() for r in caplog.records]
    assert not any("pausa del rilevatore fallita" in t for t in testo)
    assert len(pause) == 1198 and pause[-1] == a.PAUSA_ERRORI_MAX_S
    assert sum("rilevatore: errore" in t for t in testo) == 11  # 1, 2, 4, …, 1024


def test_rilevatore_che_torna_azzera_il_conto(caplog):
    class Ballerino(Finti):
        def __init__(self):
            super().__init__()
            self.n = 0

        def rilevatore(self, b):
            self.n += 1
            if self.n <= 5:
                raise RuntimeError("x")
            return super().rilevatore(b)

    f = Ballerino()
    pause = []
    with caplog.at_level(logging.WARNING, logger="gas.ascolto"):
        a.Ascolto(iter(_blocchi((SILENZIO, 5), (SILENZIO, a.BUONI_PER_AZZERARE), PAROLA,
                                (VOCE, 5), (SILENZIO, 10))),
                  f.rilevatore, f.invia, f.riproduci, f.suona, svuota=f.svuota,
                  dorme=pause.append, finestra_s=0).gira()
    righe = [r.getMessage() for r in caplog.records]
    assert sum("di nuovo a posto" in t for t in righe) == 1  # R-624-2: una volta sola
    assert "di nuovo a posto dopo 5 errori" in " ".join(righe) and len(f.inviati) == 1
    assert pause == [0.5, 1.0, 2.0]


def _pause_con(sequenza):
    errori = iter(sequenza)
    pause = []

    def ballerino(b):
        if next(errori, False):
            raise RuntimeError("x")
        return 0.0

    f = Finti()
    a.Ascolto(iter(_blocchi((SILENZIO, len(sequenza) + 5))), ballerino, f.invia, f.riproduci,
              f.suona, svuota=f.svuota, dorme=pause.append).gira()
    return pause


def test_dopo_il_ritorno_le_pause_ripartono_da_mezzo_secondo():
    """R-624-2: il conto si azzera davvero quando il rilevatore torna (per 10 s di fila)."""
    buoni = [False] * a.BUONI_PER_AZZERARE
    assert _pause_con([True] * 4 + buoni + [True] * 4) == [0.5, 1.0, 0.5, 1.0]


def test_pochi_blocchi_buoni_non_azzerano_il_conto():
    """V-1 ve #328: qualche blocco buono in mezzo agli errori non riazzera il conto."""
    pochi = [False] * (a.BUONI_PER_AZZERARE - 1)
    assert _pause_con([True] * 4 + pochi + [True] * 4) == [0.5, 1.0, 2.0, 4.0, 8.0, 16.0]


def test_rilevatore_a_intermittenza_log_limitato(caplog):
    """V-1 ve #328: errore e blocco buono alternati per 2000 blocchi: poche righe di log
    (non una o due per blocco) e le pause arrivano lo stesso."""
    with caplog.at_level(logging.WARNING, logger="gas.ascolto"):
        pause = _pause_con([True, False] * 1000)
    righe = [r.getMessage() for r in caplog.records if r.getMessage().startswith("rilevatore")]
    assert len(righe) == 10  # 1, 2, 4, …, 512 errori; mai «di nuovo a posto»
    assert len(pause) == 998 and max(pause) == a.PAUSA_ERRORI_MAX_S


def test_avviso_se_il_microfono_e_muto(caplog):
    f = Finti()
    with caplog.at_level(logging.WARNING, logger="gas.ascolto"):
        f.ascolto(_blocchi(([0] * a.BLOCCO, _sec(25)))).gira()
    avvisi = [r for r in caplog.records if "silenzio assoluto" in r.getMessage()]
    assert len(avvisi) == 1


def test_log_senza_audio_ne_token(caplog):
    f = Finti(esito=(False, None, "HTTP 401"))
    with caplog.at_level(logging.DEBUG, logger="gas.ascolto"):
        f.ascolto(_blocchi(PAROLA, (VOCE, 5), (SILENZIO, 10))).gira()
    testo = " ".join(r.getMessage() for r in caplog.records)
    assert TOKEN not in testo and "RIFF" not in testo and "2000" not in testo


# ── parti vere: invio, riproduzione, configurazione ──

class _Server(http.server.BaseHTTPRequestHandler):
    risposta = (200, "audio/mpeg", b"ID3-MP3")
    visti = []

    def do_POST(self):
        n = int(self.headers.get("Content-Length", 0))
        type(self).visti.append((self.path, dict(self.headers), self.rfile.read(n)))
        codice, tipo, corpo = type(self).risposta
        self.send_response(codice)
        if codice == 302:
            self.send_header("Location", f"http://{self.headers['Host']}/rubato")
        self.send_header("Content-Type", tipo)
        self.send_header("Content-Length", str(len(corpo)))
        self.end_headers()
        self.wfile.write(corpo)

    def do_GET(self):  # dove porterebbe il redirect: risponde audio, come un server vero
        type(self).visti.append((self.path, dict(self.headers), b""))
        self.send_response(200)
        self.send_header("Content-Type", "audio/mpeg")
        self.send_header("Content-Length", "3")
        self.end_headers()
        self.wfile.write(b"ID3")

    def log_message(self, *x):
        pass


@pytest.fixture
def server():
    _Server.visti = []
    s = http.server.HTTPServer(("127.0.0.1", 0), _Server)
    t = threading.Thread(target=s.serve_forever, daemon=True)
    t.start()
    yield f"http://127.0.0.1:{s.server_address[1]}"
    s.shutdown()
    s.server_close()


def test_invio_al_server_vero(server):
    _Server.risposta = (200, "audio/mpeg", b"ID3-MP3")
    ok, audio, motivo, _ = a.invia_al_server(server, TOKEN, 5)(b"RIFF-WAV")
    assert (ok, audio, motivo) == (True, b"ID3-MP3", "")
    percorso, intestazioni, corpo = _Server.visti[0]
    assert percorso == "/voice" and corpo == b"RIFF-WAV"
    assert intestazioni["Authorization"] == f"Bearer {TOKEN}"
    assert intestazioni["Content-Type"] == "audio/wav" and intestazioni["Accept"] == "audio/mpeg"


@pytest.mark.parametrize("risposta,atteso", [
    ((401, "application/json", b'{"error": "Unauthorized"}'), "HTTP 401"),
    ((429, "application/json", b'{"error": "troppe"}'), "HTTP 429"),
    ((200, "application/json", b'{"content": "testo"}'), "risposta inattesa"),
])
def test_invio_con_risposte_sbagliate(server, risposta, atteso):
    _Server.risposta = risposta
    ok, audio, motivo, _ = a.invia_al_server(server, TOKEN, 5)(b"x")
    assert not ok and audio is None and atteso in motivo and TOKEN not in motivo


def test_redirect_non_seguito(server):
    """R-615-2: un 302 verso un altro host non si segue (il Bearer non esce)."""
    _Server.risposta = (302, "text/plain", b"")
    ok, audio, motivo, _ = a.invia_al_server(server, TOKEN, 5)(b"x")
    assert not ok and "HTTP 302" in motivo and len(_Server.visti) == 1


def test_proxy_di_sistema_ignorato(monkeypatch):
    """R-615-2: su macOS i proxy di sistema valgono anche per 127.0.0.1. L'opener si
    costruisce all'import: lo si ricostruisce con un proxy nell'ambiente e non deve
    esserci nessun gestore di proxy attivo."""
    import importlib
    import urllib.request
    monkeypatch.setenv("http_proxy", "http://127.0.0.1:9")
    monkeypatch.setenv("https_proxy", "http://127.0.0.1:9")
    try:
        importlib.reload(a)
        attivi = [h for h in a._OPENER.handlers
                  if isinstance(h, urllib.request.ProxyHandler) and h.proxies]
    finally:
        monkeypatch.undo()
        importlib.reload(a)
    assert attivi == []


def test_server_giu():
    ok, audio, motivo, _ = a.invia_al_server("http://127.0.0.1:9", TOKEN, 2)(b"x")
    assert not ok and "non raggiungibile" in motivo and TOKEN not in motivo


# ── fetta 39: risposta a pezzi (NDJSON della V7b), la prima frase suona subito ──

import base64 as _b64  # noqa: E402


def _riga(**campi):
    return (json.dumps(campi) + "\n").encode()


def _mp3(n):
    return _b64.b64encode(f"MP3-{n}".encode()).decode()


class _ServerPezzi(http.server.BaseHTTPRequestHandler):
    """Server voce finto a pezzi: manda la prima riga, poi aspetta che il client l'abbia
    SUONATA (evento) prima di mandare le altre. Se il client leggesse tutto prima di
    suonare, resterebbe fermo fino al timeout dell'evento."""
    protocol_version = "HTTP/1.0"
    righe = []
    suonata = threading.Event()
    atteso = []
    visti = []

    def do_POST(self):
        n = int(self.headers.get("Content-Length", 0))
        type(self).visti.append((dict(self.headers), self.rfile.read(n)))
        self.send_response(200)
        self.send_header("Content-Type", "application/x-ndjson; charset=utf-8")
        self.end_headers()
        for i, r in enumerate(type(self).righe):
            try:
                self.wfile.write(r)
                self.wfile.flush()
            except OSError:
                return
            if i == 0:
                type(self).atteso.append(type(self).suonata.wait(5))

    def log_message(self, *x):
        pass


@pytest.fixture
def server_pezzi():
    _ServerPezzi.visti, _ServerPezzi.atteso = [], []
    _ServerPezzi.suonata = threading.Event()
    s = http.server.HTTPServer(("127.0.0.1", 0), _ServerPezzi)
    th = threading.Thread(target=s.serve_forever, daemon=True)
    th.start()
    yield f"http://127.0.0.1:{s.server_address[1]}"
    s.shutdown()
    s.server_close()


def _turno_vero(url, **k):
    suonati, bip = [], []

    def riproduci(audio):
        suonati.append(audio)
        _ServerPezzi.suonata.set()

    asc = a.Ascolto(iter([]), lambda b: 0.0, a.invia_al_server(url, TOKEN, 5, **k), riproduci,
                    bip.append)
    ok = asc.turno([VOCE] * 3)
    return ok, suonati, bip


def test_pezzi_la_prima_frase_suona_prima_delle_altre(server_pezzi):
    _ServerPezzi.righe = [_riga(content="Ciao. Tutto bene. Ecco.", pezzi=3, audio=_mp3(1)),
                          _riga(audio=_mp3(2)), _riga(audio=_mp3(3)), _riga(fine=True)]
    ok, suonati, bip = _turno_vero(server_pezzi)
    assert ok and suonati == [b"MP3-1", b"MP3-2", b"MP3-3"] and bip == []
    assert _ServerPezzi.atteso == [True]  # la prima è stata suonata mentre il server aspettava
    intestazioni, corpo = _ServerPezzi.visti[0]
    assert intestazioni["X-Gas-Formato"] == a.FORMATO_PEZZI
    assert intestazioni["Accept"] == "audio/mpeg" and corpo.startswith(b"RIFF")


def test_pezzi_errore_voce_a_meta(server_pezzi):
    _ServerPezzi.righe = [_riga(content="x", pezzi=3, audio=_mp3(1)),
                          _riga(errore_voce="Errore TTS ElevenLabs: quota"), _riga(audio=_mp3(3))]
    ok, suonati, bip = _turno_vero(server_pezzi)
    assert ok and suonati == [b"MP3-1"] and bip == []


def test_pezzi_senza_voce_nella_prima_riga(server_pezzi):
    _ServerPezzi.righe = [_riga(content="x", pezzi=2, errore_voce="TTS giù")]
    ok, suonati, bip = _turno_vero(server_pezzi)
    assert not ok and suonati == [] and bip == ["errore"]


@pytest.mark.parametrize("rotta", [b"{non json\n", b'["lista"]\n', _riga(audio="%%%non-base64")])
def test_pezzi_riga_rotta_dopo_la_prima(server_pezzi, rotta, caplog):
    _ServerPezzi.righe = [_riga(content="x", pezzi=3, audio=_mp3(1)), rotta, _riga(audio=_mp3(3))]
    with caplog.at_level(logging.WARNING, logger="gas.ascolto"):
        ok, suonati, bip = _turno_vero(server_pezzi)
    assert ok and suonati == [b"MP3-1"] and bip == []
    assert "risposta interrotta" in caplog.text and TOKEN not in caplog.text


def test_pezzi_riga_troppo_lunga(server_pezzi, monkeypatch):
    monkeypatch.setattr(a, "RIGA_MAX", 64)
    _ServerPezzi.righe = [_riga(content="x", pezzi=2, audio=_mp3(1)),
                          _riga(audio=_b64.b64encode(b"Z" * 200).decode())]
    ok, suonati, bip = _turno_vero(server_pezzi)
    assert ok and suonati == [b"MP3-1"]


def test_pezzi_connessione_chiusa_senza_fine(server_pezzi):
    _ServerPezzi.righe = [_riga(content="x", pezzi=3, audio=_mp3(1)), _riga(audio=_mp3(2))]
    ok, suonati, bip = _turno_vero(server_pezzi)
    assert ok and suonati == [b"MP3-1", b"MP3-2"]



class _ServerConferma(http.server.BaseHTTPRequestHandler):
    risposta = (200, "audio/mpeg", b"ID3-SI")   # o "chiudi" / "dormi"
    visti = []

    def do_GET(self):
        type(self).visti.append((self.path, dict(self.headers)))
        r = type(self).risposta
        if r == "chiudi":   # R-669-1 di M2: in certi errori il server chiude e basta
            self.close_connection = True
            self.wfile.flush()
            self.connection.shutdown(2)
            return
        if r == "dormi":
            time.sleep(2)
            return
        codice, tipo, corpo = r
        self.send_response(codice)
        if codice == 302:
            self.send_header("Location", f"http://{self.headers['Host']}/rubato")
        self.send_header("Content-Type", tipo)
        self.send_header("Content-Length", str(len(corpo)))
        self.end_headers()
        self.wfile.write(corpo)

    def log_message(self, *x):
        pass


@pytest.fixture
def server_conferma():
    _ServerConferma.visti = []
    s = http.server.ThreadingHTTPServer(("127.0.0.1", 0), _ServerConferma)
    t = threading.Thread(target=s.serve_forever, daemon=True)
    t.start()
    yield f"http://127.0.0.1:{s.server_address[1]}"
    s.shutdown()
    s.server_close()


def test_conferma_scaricata(server_conferma, caplog):
    _ServerConferma.risposta = (200, "audio/mpeg", b"ID3-SI")
    with caplog.at_level(logging.WARNING, logger="gas.ascolto"):
        assert a.scarica_conferma(server_conferma, TOKEN) == b"ID3-SI"
    percorso, intestazioni = _ServerConferma.visti[0]
    assert percorso == "/voce/conferma" and intestazioni["Authorization"] == f"Bearer {TOKEN}"
    assert TOKEN not in caplog.text


@pytest.mark.parametrize("risposta", [
    (503, "application/json", b'{"error": "TTS non disponibile"}'),
    (502, "application/json", b'{"error": "Errore TTS"}'),
    (401, "application/json", b'{"error": "no"}'),
    (200, "application/json", b'{"audio": "x"}'),
    (200, "audio/mpeg", b""),
    (302, "text/plain", b""),
    "chiudi",
])
def test_conferma_qualsiasi_errore_da_none(server_conferma, risposta, caplog):
    """Su QUALSIASI errore (codici HTTP, tipo sbagliato, vuoto, redirect, connessione
    chiusa dal server) niente eccezioni: None, e l'ascolto userà il bip."""
    _ServerConferma.risposta = risposta
    with caplog.at_level(logging.WARNING, logger="gas.ascolto"):
        assert a.scarica_conferma(server_conferma, TOKEN) is None
    assert [p for p, _ in _ServerConferma.visti] == ["/voce/conferma"]  # niente redirect
    assert TOKEN not in caplog.text



@pytest.fixture
def server_voce_vero(monkeypatch):
    """Il VoiceHandler vero di M2 (GET /voce/conferma, PR #335) con la sintesi finta:
    il contratto si prova dai due lati, non solo col server finto (R-634-3)."""
    from modules.voice.server import VoiceHandler

    class _H(VoiceHandler):
        pass
    _H.kernel = None
    _H.token = TOKEN
    _H.conferma_cache = None
    s = http.server.HTTPServer(("127.0.0.1", 0), _H)
    t = threading.Thread(target=s.serve_forever, daemon=True)
    t.start()
    yield f"http://127.0.0.1:{s.server_address[1]}"
    s.shutdown()
    s.server_close()


def test_conferma_col_server_voce_vero(server_voce_vero, monkeypatch):
    from modules.voice import server as srv
    monkeypatch.setenv("ELEVENLABS_API_KEY", "k")
    monkeypatch.setenv("ELEVENLABS_VOICE_ID", "Brian000000000001")
    # **kw: dalla V15 (chat M2) la conferma passa anche timeout= (autorizzato da M1)
    monkeypatch.setattr(srv, "synthesize_speech", lambda frase, k, voce, **kw: b"ID3-" + frase.encode())
    assert a.scarica_conferma(server_voce_vero, TOKEN) == "ID3-Sì, signore?".encode()
    assert a.scarica_conferma(server_voce_vero, "token-sbagliato") is None   # 401


@pytest.mark.parametrize("caso", ["senza_chiave", "errore_tts", "audio_vuoto"])
def test_conferma_col_server_voce_vero_in_errore(server_voce_vero, monkeypatch, caso):
    from modules.voice import server as srv
    from modules.voice.tts import ElevenLabsTTSError
    monkeypatch.setenv("ELEVENLABS_API_KEY", "" if caso == "senza_chiave" else "k")

    def tts(frase, k, voce, **kw):  # **kw: timeout= della conferma V15 (chat M2)
        if caso == "errore_tts":
            raise ElevenLabsTTSError(429, "quota")
        return b""
    monkeypatch.setattr(srv, "synthesize_speech", tts)
    assert a.scarica_conferma(server_voce_vero, TOKEN) is None

def test_conferma_troppo_grande(server_conferma, monkeypatch):
    monkeypatch.setattr(a, "CONFERMA_MAX_BYTE", 8)
    _ServerConferma.risposta = (200, "audio/mpeg", b"Z" * 20)
    assert a.scarica_conferma(server_conferma, TOKEN) is None


def test_conferma_timeout(server_conferma):
    _ServerConferma.risposta = "dormi"
    assert a.scarica_conferma(server_conferma, TOKEN, timeout=0.3) is None


def test_conferma_server_spento():
    assert a.scarica_conferma("http://127.0.0.1:9", TOKEN, timeout=1) is None


def test_conferma_in_memoria_e_riprova_al_massimo_al_minuto():
    ora = [0.0]
    esiti = [None, b"SI"]
    chiamate = []

    def scarica():
        chiamate.append(ora[0])
        return esiti.pop(0)
    c = a.Conferma(scarica, adesso=lambda: ora[0], in_sottofondo=False)
    assert chiamate == [0.0] and c() is None          # all'avvio fallisce
    ora[0] = 30.0
    assert c() is None and chiamate == [0.0]          # meno di un minuto: non riprova
    ora[0] = a.CONFERMA_RIPROVA_S + 1
    assert c() is None and len(chiamate) == 2         # riprova (in sottofondo nel vero)
    assert c() == b"SI" and c() == b"SI" and len(chiamate) == 2   # poi resta in memoria



def test_conferma_thread_che_non_parte(monkeypatch):
    """R-671-5: se il thread non parte, niente eccezioni e niente blocco: si riprova dopo
    un minuto (la conferma non resta «in corso» per sempre)."""
    ora = [0.0]
    partenze = []

    class ThreadRotto:
        def __init__(self, **k):
            partenze.append(k)

        def start(self):
            raise RuntimeError("can't start new thread")
    monkeypatch.setattr(a.threading, "Thread", ThreadRotto)
    c = a.Conferma(lambda: b"SI", adesso=lambda: ora[0])
    assert c() is None and len(partenze) == 1
    ora[0] = a.CONFERMA_RIPROVA_S + 1
    assert c() is None and len(partenze) == 2


def test_main_con_conferma_che_non_parte(monkeypatch, tmp_path):
    """R-671-5: un errore nel creare la conferma non ferma main: resta il bip."""
    def rotta(scarica):
        raise RuntimeError("x")
    k = _main_finto(monkeypatch, tmp_path, {}, conferma_cls=rotta)
    conferma = k.get("conferma")
    assert conferma is not None and conferma() is None


def test_conferma_tetto_piccolo():
    """R-671-3: «Sì, signore?» non supera qualche secondo di MP3."""
    assert a.CONFERMA_MAX_BYTE <= 200 * 1024

def test_conferma_scarica_che_esplode():
    def esplode():
        raise RuntimeError("x")
    c = a.Conferma(esplode, in_sottofondo=False)
    assert c() is None


def test_conferma_in_sottofondo_non_blocca():
    pronto = threading.Event()

    def lenta():
        pronto.wait(5)
        return b"SI"
    c = a.Conferma(lenta)
    assert c() is None            # l'attivazione non aspetta la rete
    pronto.set()
    for _ in range(100):
        if c():
            break
        time.sleep(0.02)
    assert c() == b"SI"


@pytest.mark.parametrize("valore,atteso", [(None, True), ("1", True), ("0", False), (" 0 ", False)])
def test_conferma_attiva_dall_ambiente(monkeypatch, valore, atteso):
    if valore is None:
        monkeypatch.delenv("GAS_ASCOLTO_CONFERMA", raising=False)
    else:
        monkeypatch.setenv("GAS_ASCOLTO_CONFERMA", valore)
    assert a.conferma_attiva() is atteso


class _ServerComando(http.server.BaseHTTPRequestHandler):
    risposta = (200, "application/json", b'{"content": "", "fine": true}', "fine")
    visti = []

    def do_POST(self):
        n = int(self.headers.get("Content-Length", 0))
        self.rfile.read(n)
        type(self).visti.append(dict(self.headers))
        codice, tipo, corpo, comando = type(self).risposta
        self.send_response(codice)
        self.send_header("Content-Type", tipo)
        self.send_header("Content-Length", str(len(corpo)))
        if comando:
            self.send_header("X-Gas-Comando", comando)
        self.end_headers()
        self.wfile.write(corpo)

    def log_message(self, *x):
        pass


@pytest.fixture
def server_comando():
    _ServerComando.visti = []
    s = http.server.HTTPServer(("127.0.0.1", 0), _ServerComando)
    t = threading.Thread(target=s.serve_forever, daemon=True)
    t.start()
    yield f"http://127.0.0.1:{s.server_address[1]}"
    s.shutdown()
    s.server_close()


@pytest.mark.parametrize("seguito", [False, True])
def test_invio_di_seguito_manda_l_intestazione(server_comando, seguito):
    _ServerComando.risposta = (200, "audio/mpeg", b"ID3", "")
    a.invia_al_server(server_comando, TOKEN, 5, seguito=seguito)(b"x")
    assert (_ServerComando.visti[0].get("X-Gas-Seguito") == "1") is seguito


@pytest.mark.parametrize("risposta,atteso", [
    ((200, "application/json", b'{"content": "", "fine": true}', "fine"),
     (True, None, "", "fine")),
    ((200, "audio/mpeg", b"ID3-VA-BENE", "pausa"), (True, b"ID3-VA-BENE", "", "pausa")),
    ((200, "audio/mpeg", b"ID3", "Pausa "), (True, b"ID3", "", "pausa")),
    ((200, "audio/mpeg", b"ID3", "spegni-tutto"), (True, b"ID3", "", "")),
    ((429, "application/json", b'{"error": "troppe"}', "pausa"),
     (False, None, "HTTP 429", "pausa")),
    ((500, "application/json", b'{"error": "x"}', ""), (False, None, "HTTP 500", "")),
])
def test_comando_del_server(server_comando, risposta, atteso):
    """V15 (PR #339 di M2): X-Gas-Comando «fine» (JSON vuoto) o «pausa», in ogni formato;
    un comando sconosciuto si ignora."""
    _ServerComando.risposta = risposta
    assert a.invia_al_server(server_comando, TOKEN, 5, seguito=True)(b"x") == atteso

def test_json_con_un_solo_audio(server):
    """Il server manda JSON (frase fissa «uso», o niente formato a pezzi): l'audio si suona."""
    _Server.risposta = (200, "application/json", json.dumps(
        {"content": "Non ho capito", "audio": _mp3(9)}).encode())
    ok, audio, motivo, _ = a.invia_al_server(server, TOKEN, 5)(b"x")
    assert (ok, audio, motivo) == (True, b"MP3-9", "")


def test_json_audio_rotto(server):
    _Server.risposta = (200, "application/json", b'{"audio": "%%%"}')
    ok, audio, motivo, _ = a.invia_al_server(server, TOKEN, 5)(b"x")
    assert not ok and audio is None and "risposta inattesa" in motivo


def test_senza_formato_come_prima(server):
    """GAS_ASCOLTO_FORMATO vuoto: niente X-Gas-Formato, e un JSON non vale come risposta."""
    _Server.risposta = (200, "application/json", json.dumps({"audio": _mp3(1)}).encode())
    ok, audio, motivo, _ = a.invia_al_server(server, TOKEN, 5, formato="")(b"x")
    assert not ok and "risposta inattesa" in motivo
    assert "X-Gas-Formato" not in _Server.visti[0][1]


@pytest.mark.parametrize("valore,atteso", [
    (None, a.FORMATO_PEZZI), ("", ""), (" Audio+Testo ", "audio+testo"),
    ("audio+pezzi", "audio+pezzi"), ("audio;rm", a.FORMATO_PEZZI), ("a" * 41, a.FORMATO_PEZZI),
])
def test_formato_dall_ambiente(monkeypatch, valore, atteso):
    if valore is None:
        monkeypatch.delenv("GAS_ASCOLTO_FORMATO", raising=False)
    else:
        monkeypatch.setenv("GAS_ASCOLTO_FORMATO", valore)
    assert a.formato_richiesto() == atteso


def test_turno_chiude_la_risposta_e_svuota(caplog):
    """Le frasi in fila: ognuna suonata, poi la risposta si chiude (il server smette di
    sintetizzare) e il microfono si svuota una volta sola, alla fine."""
    chiuse = []

    def frasi():
        try:
            yield b"A"
            yield b""
            yield b"B"
        finally:
            chiuse.append(True)

    f = Finti(esito=(True, frasi(), ""))
    asc = f.ascolto(iter([]))
    assert asc.turno([VOCE] * 3) is True
    assert f.riprodotti == [b"A", b"B"] and chiuse == [True] and f.svuotati == 1


def test_turno_interrotto_chiude_la_risposta():
    """Ctrl-C (o l'arresto di launchd) durante una frase: la risposta si chiude subito, così
    il server smette di sintetizzare le frasi che nessuno ascolterà."""
    chiuse = []

    def frasi():
        try:
            yield b"A"
            yield b"B"
        finally:
            chiuse.append(True)

    gen = frasi()
    f = Finti(esito=(True, gen, ""))

    def interrotta(audio):
        raise KeyboardInterrupt

    asc = a.Ascolto(iter([]), f.rilevatore, f.invia, interrotta, f.suona, svuota=f.svuota)
    with pytest.raises(KeyboardInterrupt):
        asc.turno([VOCE] * 3)
    assert chiuse == [True] and f.svuotati == 1


def test_turno_riproduzione_rotta_va_avanti():
    f = Finti(esito=(True, iter([b"A", b"B"]), ""))

    def rotta(audio):
        f.riprodotti.append(audio)
        raise OSError("afplay")

    asc = a.Ascolto(iter([]), f.rilevatore, f.invia, rotta, f.suona, svuota=f.svuota)
    assert asc.turno([VOCE] * 3) is True and f.riprodotti == [b"A", b"B"] and f.bip == []


class _Popen:
    """afplay finto: «suona» finché il test non lo fa finire (o non lo si ferma)."""
    ultimi: list = []

    def __init__(self, argv, **k):
        p = Path(argv[1])
        self.visto = (argv[0], p.read_bytes(), stat.S_IMODE(p.stat().st_mode))
        self.codice = None
        self.terminato = False
        _Popen.ultimi.append(self)

    def poll(self):
        return self.codice

    def terminate(self):
        self.terminato = True
        self.codice = -15

    def kill(self):
        self.codice = -9

    def wait(self, timeout=None):
        return self.codice


@pytest.fixture
def popen_finto(monkeypatch, tmp_path):
    monkeypatch.setattr(a.tempfile, "tempdir", str(tmp_path))
    _Popen.ultimi = []
    monkeypatch.setattr(a.subprocess, "Popen", _Popen)
    return tmp_path


def test_riproduzione_da_file_0600_cancellato(popen_finto):
    r = a.riproduci_afplay(b"ID3-MP3")
    p = _Popen.ultimi[0]
    assert p.visto == ("afplay", b"ID3-MP3", 0o600)
    assert not r.finita() and list(popen_finto.iterdir()) != []  # suona: il file c'è
    p.codice = 0
    assert r.finita() and list(popen_finto.iterdir()) == [] and not p.terminato


def test_riproduzione_fermata_cancella_il_file(popen_finto):
    """Fetta 41: `ferma()` spegne afplay e cancella il file; chiamarla due volte va bene."""
    r = a.riproduci_afplay(b"x")
    r.ferma()
    r.ferma()
    assert _Popen.ultimi[0].terminato and list(popen_finto.iterdir()) == []


def test_riproduzione_troppo_lunga_si_ferma(popen_finto):
    ora = [0.0]
    r = a.RiproduzioneAfplay(b"x", adesso=lambda: ora[0])
    assert not r.finita()
    ora[0] = a.RIPRODUZIONE_MAX_S
    assert r.finita() and _Popen.ultimi[0].terminato and list(popen_finto.iterdir()) == []


def test_riproduzione_fallita_cancella_comunque(monkeypatch, tmp_path):
    monkeypatch.setattr(a.tempfile, "tempdir", str(tmp_path))

    def esplode(argv, **k):
        raise OSError("afplay assente")

    monkeypatch.setattr(a.subprocess, "Popen", esplode)
    with pytest.raises(OSError):
        a.riproduci_afplay(b"x")
    assert list(tmp_path.iterdir()) == []


def test_wav_in_memoria():
    wav = a.in_wav([VOCE, SILENZIO])
    assert wav[:4] == b"RIFF" and _campioni(wav) == 2 * a.BLOCCO


@pytest.mark.parametrize("url,ok", [
    ("http://127.0.0.1:8765", True), ("http://localhost:8765", True),
    ("https://gas.example.org", True), ("http://gas.example.org", False),
    ("ftp://127.0.0.1", False), ("127.0.0.1:8765", False), ("http://", False),
])
def test_url_del_server(url, ok):
    assert (a.url_valido(url) is None) is ok


def test_senza_token_non_parte(monkeypatch, tmp_path, caplog):
    monkeypatch.setattr(a, "_GAS_ROOT", tmp_path)
    monkeypatch.delenv("GAS_VOICE_TOKEN", raising=False)
    monkeypatch.setattr(a, "Microfono", lambda: pytest.fail("microfono aperto senza token"))
    assert a.main() == 1


def test_url_in_chiaro_fuori_dal_mac_non_parte(monkeypatch, tmp_path):
    monkeypatch.setattr(a, "_GAS_ROOT", tmp_path)
    monkeypatch.setenv("GAS_VOICE_TOKEN", TOKEN)
    monkeypatch.setenv("GAS_VOICE_URL", "http://gas.example.org:8765")
    monkeypatch.setattr(a, "Microfono", lambda: pytest.fail("microfono aperto"))
    assert a.main() == 1


@pytest.mark.parametrize("url,porta,atteso", [
    (None, None, "http://127.0.0.1:8765"),
    (None, "9001", "http://127.0.0.1:9001"),
    ("https://gas.example.org/", "9001", "https://gas.example.org"),
])
def test_url_del_server_segue_la_porta(monkeypatch, url, porta, atteso):
    """R-616-1: senza GAS_VOICE_URL il client usa la porta del server voce."""
    for k, v in (("GAS_VOICE_URL", url), ("GAS_VOICE_PORT", porta)):
        if v is None:
            monkeypatch.delenv(k, raising=False)
        else:
            monkeypatch.setenv(k, v)
    assert a.url_del_server() == atteso


def test_main_usa_la_porta_del_server(monkeypatch, tmp_path):
    """R-618-1: `main` costruisce l'invio con url_del_server() (porta del server voce)."""
    monkeypatch.setattr(a, "_GAS_ROOT", tmp_path)
    monkeypatch.setenv("GAS_VOICE_TOKEN", TOKEN)
    monkeypatch.delenv("GAS_VOICE_URL", raising=False)
    monkeypatch.setenv("GAS_VOICE_PORT", "9001")
    visti = []
    monkeypatch.setattr(a, "rilevatore_openwakeword", lambda m, **k: (lambda b: 0.0, lambda: None))
    monkeypatch.setattr(a, "invia_al_server",
                        lambda url, token, timeout, seguito=False:
                        (visti.append((url, seguito)), lambda wav: (False, None, ""))[1])

    def fermati():
        raise KeyboardInterrupt
    monkeypatch.setattr(a, "Microfono", fermati)
    # fetta 43 parte 2: un invio normale e uno «di seguito», tutti e due sulla porta giusta
    assert a.main() == 0 and visti == [("http://127.0.0.1:9001", False),
                                       ("http://127.0.0.1:9001", True)]


@pytest.mark.parametrize("ripiego", [False, True])
def test_dotenv_non_sovrascrive(monkeypatch, tmp_path, ripiego):
    (tmp_path / ".env").write_text('GAS_VOICE_TOKEN="dal-file"\nexport GAS_PROVA_ASCOLTO=x\n',
                                   encoding="utf-8")
    monkeypatch.delenv("GAS_NO_DOTENV", raising=False)  # conftest lo accende per la suite
    if ripiego:
        _senza_gas(monkeypatch)
    monkeypatch.setenv("GAS_VOICE_TOKEN", "dall-ambiente")
    monkeypatch.delenv("GAS_PROVA_ASCOLTO", raising=False)
    a._carica_dotenv(tmp_path)
    assert os.environ["GAS_VOICE_TOKEN"] == "dall-ambiente"
    assert os.environ["GAS_PROVA_ASCOLTO"] == "x"


def _senza_gas(monkeypatch):
    """gas.py non importabile: il client usa il ripiego."""
    import builtins
    vero_import = builtins.__import__

    def finto(nome, *args, **kw):
        if nome == "gas":
            raise ImportError("gas assente")
        return vero_import(nome, *args, **kw)
    monkeypatch.setattr(builtins, "__import__", finto)


@pytest.mark.parametrize("ripiego", [False, True])
def test_dotenv_come_il_server(monkeypatch, tmp_path, ripiego):
    """V-1 bot #323: commento in linea, virgolette con commento e BOM letti come li legge
    il server voce (gas._carica_dotenv), così il token del client è lo stesso."""
    (tmp_path / ".env").write_bytes(
        "\ufeffGAS_VOICE_TOKEN=abc # voce\nGAS_VOICE_PORT=\"9001\" # porta\n".encode())
    monkeypatch.delenv("GAS_NO_DOTENV", raising=False)
    monkeypatch.delenv("GAS_VOICE_TOKEN", raising=False)
    monkeypatch.delenv("GAS_VOICE_PORT", raising=False)
    if ripiego:
        _senza_gas(monkeypatch)
    a._carica_dotenv(tmp_path)
    assert os.environ["GAS_VOICE_TOKEN"] == "abc" and os.environ["GAS_VOICE_PORT"] == "9001"


def test_dotenv_usa_il_caricatore_di_gas(monkeypatch, tmp_path):
    """V-1 bot #323: la strada principale è proprio gas._carica_dotenv (lo stesso del
    server voce), con il .env della cartella di Gas."""
    import gas
    visti = []
    monkeypatch.setattr(gas, "_carica_dotenv", lambda path=None: visti.append(path) or [])
    a._carica_dotenv(tmp_path)
    assert visti == [tmp_path / ".env"]


def test_dotenv_spento_dalla_suite(monkeypatch, tmp_path):
    """GAS_NO_DOTENV=1 vale anche per il client (come per server e CLI)."""
    (tmp_path / ".env").write_text("GAS_PROVA_SPENTO=1\n", encoding="utf-8")
    monkeypatch.setenv("GAS_NO_DOTENV", "1")
    monkeypatch.delenv("GAS_PROVA_SPENTO", raising=False)
    a._carica_dotenv(tmp_path)
    a._carica_dotenv_ripiego(tmp_path)
    assert "GAS_PROVA_SPENTO" not in os.environ


@pytest.mark.parametrize("valore,atteso", [("abc", 12.0), ("nan", 12.0), ("inf", 12.0),
                                           ("-5", 0.0), ("999", 120.0), ("7", 7.0)])
def test_numeri_dall_ambiente(monkeypatch, valore, atteso):
    monkeypatch.setenv("GAS_VOICE_FINESTRA", valore)
    assert a._numero("GAS_VOICE_FINESTRA", 12, 0, 120) == atteso


# ── scripts/voce ──

VOCE_DIR = RADICE / "scripts" / "voce"


@pytest.mark.parametrize("nome,comando", [
    ("com.gas.voce.server", "exec python -m modules.voice.server"),
    ("com.gas.ascolto", "exec python clients/voice/ascolto.py"),
])
def test_plist(nome, comando):
    p = plistlib.loads((VOCE_DIR / f"{nome}.plist").read_bytes())
    assert p["Label"] == nome and p["RunAtLoad"] is True and p["KeepAlive"] is True
    assert p["ThrottleInterval"] >= 10
    assert p["ProgramArguments"][:2] == ["/bin/zsh", "-c"]
    assert comando in p["ProgramArguments"][2] and "CARTELLA_GAS" in p["ProgramArguments"][2]
    assert p["StandardOutPath"].startswith("CARTELLA_GAS/.gas_voce/")


@pytest.mark.parametrize("script", ["installa.sh", "spegni.sh", "pausa.sh", "riprendi.sh"])
def test_script_sintassi_e_solo_mac(script):
    percorso = VOCE_DIR / script
    assert subprocess.run(["bash", "-n", str(percorso)]).returncode == 0
    if sys.platform != "darwin":
        r = subprocess.run(["bash", str(percorso)], capture_output=True, text=True, timeout=30)
        assert r.returncode == 1 and "solo per il Mac" in r.stderr


def test_installa_non_stampa_il_token():
    testo = (VOCE_DIR / "installa.sh").read_text(encoding="utf-8")
    assert 'TOKEN_VOCE="$(valore_env GAS_VOICE_TOKEN' in testo  # letto senza stamparlo
    assert "cat .env" not in testo and "echo $GAS_VOICE_TOKEN" not in testo
    assert "$TOKEN_VOCE" not in testo.replace('[ -n "$TOKEN_VOCE" ]', "").replace(
        '[[ "$TOKEN_VOCE" != \\#* ]]', "")


def test_dipendenze_del_mac_fissate():
    righe = [r for r in (RADICE / "clients/voice/requirements-ascolto.txt").read_text()
             .splitlines() if r.strip() and not r.startswith("#")]
    assert righe and all("==" in r for r in righe)
    assert any(r.startswith("openwakeword==") for r in righe)


# ── installa.sh fino in fondo, con i comandi del Mac finti (R-615-1) ──

_FINTI = {
    "uname": 'echo Darwin',
    "plutil": 'exit 0',
    # launchctl con lo stato dei servizi (prova dal vero di M1): «$REGISTRO.su.<servizio>»
    # = caricato. Dopo bootout il servizio resta visibile per BOOTOUT_LENTO letture di
    # print (bootout asincrono) e in quel tempo bootstrap fallisce con l'errore 5 vero;
    # BOOTSTRAP_FALLISCE = quanti bootstrap falliscono comunque prima di riuscire.
    "launchctl": ('echo "launchctl $*" >> "$REGISTRO"\n'
                  'case "$1" in\n'
                  '  print) s="${2##*/}"\n'
                  # ASCOLTO_CADE: caricato ma il processo cade subito (venv rotto)
                  '    if [ -f "$REGISTRO.su.$s" ] && [ -n "$ASCOLTO_CADE" ] \\\n'
                  '       && [ "$s" = com.gas.ascolto ]; then\n'
                  '      echo "	state = spawn scheduled"; echo "	last exit code = 1"; exit 0; fi\n'
                  '    if [ -f "$REGISTRO.su.$s" ]; then echo "	state = running"; exit 0; fi\n'
                  '    n=$(cat "$REGISTRO.giu.$s" 2>/dev/null || echo 0)\n'
                  '    if [ "$n" -gt 0 ]; then echo $((n-1)) > "$REGISTRO.giu.$s"\n'
                  # bootout in corso: ancora caricato, il processo sta uscendo
                  '      echo "	state = exiting"; exit 0; fi\n'
                  '    echo "Could not find service" >&2; exit 113;;\n'
                  '  bootout) s="${2##*/}"; [ -f "$REGISTRO.su.$s" ] || exit 3\n'
                  '    rm -f "$REGISTRO.su.$s"; echo "${BOOTOUT_LENTO:-0}" > "$REGISTRO.giu.$s";;\n'
                  '  bootstrap) s="$(basename "$3" .plist)"\n'
                  '    n=$(cat "$REGISTRO.giu.$s" 2>/dev/null || echo 0)\n'
                  '    f=$(cat "$REGISTRO.bs" 2>/dev/null || echo 0); echo $((f+1)) > "$REGISTRO.bs"\n'
                  '    if [ -f "$REGISTRO.su.$s" ] || [ "$n" -gt 0 ] \\\n'
                  '       || [ "$f" -lt "${BOOTSTRAP_FALLISCE:-0}" ]; then\n'
                  '      echo "Bootstrap failed: 5: Input/output error" >&2; exit 5; fi\n'
                  '    touch "$REGISTRO.su.$s";;\n'
                  'esac\nexit 0'),
    "nc": ('echo "nc $*" >> "$REGISTRO"\n'
           'n=$(cat "$REGISTRO.nc" 2>/dev/null || echo 0); echo $((n+1)) > "$REGISTRO.nc"\n'
           '[ "$((n+1))" -gt "${NC_FALLISCE:-0}" ]'),
    "sleep": 'echo "sleep $*" >> "$REGISTRO"; exit 0',  # R-629-1: le attese si contano
    "python": ('echo "python $*" >> "$REGISTRO"\n'
               'case "$*" in *version_info*) [ -z "$PYTHON_VECCHIO" ];; *) cat > /dev/null;; esac'),
    "python3": 'echo "python3 $*" >> "$REGISTRO"; exit 0',
}


def _gas_finto(tmp_path, nome="Gas", env="GAS_VOICE_TOKEN=segreto-di-prova\n"):
    gas = tmp_path / nome
    (gas / "scripts" / "voce").mkdir(parents=True)
    for f in VOCE_DIR.iterdir():
        (gas / "scripts" / "voce" / f.name).write_bytes(f.read_bytes())
    (gas / "clients" / "voice").mkdir(parents=True)
    (gas / "clients/voice/requirements-ascolto.txt").write_text("")
    (gas / "clients" / "voice" / "modelli").mkdir()
    (gas / "clients/voice/modelli/ehi_jarvis_it.onnx").write_bytes(b"onnx-finto")
    (gas / "requirements.txt").write_text("")
    (gas / "gas.py").write_text("")
    (gas / ".env").write_text(env)
    finti = tmp_path / "finti"
    finti.mkdir(exist_ok=True)
    for nome_cmd, corpo in _FINTI.items():
        p = finti / nome_cmd
        p.write_text("#!/bin/bash\n" + corpo + "\n")
        p.chmod(0o755)
    (gas / ".venv" / "bin").mkdir(parents=True)
    (gas / ".venv/bin/activate").write_text(f'export PATH="{finti}:$PATH"\n')
    casa = tmp_path / "casa"
    casa.mkdir(exist_ok=True)
    return gas, finti, casa


def _installa(gas, finti, casa, tmp_path, *argomenti, **extra):
    registro = tmp_path / "registro.txt"
    env = {"PATH": f"{finti}:/usr/bin:/bin", "HOME": str(casa), "REGISTRO": str(registro),
           **extra}
    r = subprocess.run(["bash", str(gas / "scripts/voce/installa.sh"), *argomenti],
                       capture_output=True,
                       text=True, timeout=60, env=env)
    return r, registro.read_text() if registro.exists() else ""


def test_installa_copia_il_modello_italiano_e_lo_sceglie(tmp_path):
    """Modello ehi_jarvis_it: copiato nella cartella fidata (700, file 600); il .env lo
    sceglie solo se non sceglie già un modello."""
    gas, finti, casa = _gas_finto(tmp_path)
    r, _ = _installa(gas, finti, casa, tmp_path)
    assert r.returncode == 0, r.stdout + r.stderr
    f = gas / ".gas_voce/modelli/ehi_jarvis_it.onnx"
    assert f.read_bytes() == b"onnx-finto"
    assert stat.S_IMODE(f.stat().st_mode) == 0o600
    assert stat.S_IMODE(f.parent.stat().st_mode) == 0o700
    assert (gas / ".env").read_text().count("GAS_ASCOLTO_MODELLO=ehi_jarvis_it") == 1
    # R-405-1 / R-888VI-3: la marca c'è già dopo il primo giro
    assert "\nGAS_ASCOLTO_SOGLIA=0.5\nGAS_ASCOLTO_SOGLIA_PER=ehi_jarvis_it\n" in (
        gas / ".env").read_text()
    r, _ = _installa(gas, finti, casa, tmp_path)   # seconda volta: non si raddoppia
    assert r.returncode == 0, r.stdout + r.stderr
    assert (gas / ".env").read_text().count("GAS_ASCOLTO_MODELLO") == 1
    assert (gas / ".env").read_text().count("GAS_ASCOLTO_SOGLIA=0.5") == 1
    # R-405-1: la soglia 0.5 porta la marca del modello italiano, una volta sola
    assert (gas / ".env").read_text().count("GAS_ASCOLTO_SOGLIA_PER=ehi_jarvis_it") == 1
    # R-888VI-1: una marca tolta a mano non torna al giro dopo
    testo = (gas / ".env").read_text().replace("GAS_ASCOLTO_SOGLIA_PER=ehi_jarvis_it\n", "")
    (gas / ".env").write_text(testo)
    r, _ = _installa(gas, finti, casa, tmp_path)
    assert r.returncode == 0, r.stdout + r.stderr
    assert "GAS_ASCOLTO_SOGLIA_PER" not in (gas / ".env").read_text()


def test_installa_marca_la_soglia_di_un_env_scritto_prima(tmp_path):
    """R-405-1: un .env col blocco scritto da installa.sh prima della marca (25-29/11)
    riceve GAS_ASCOLTO_SOGLIA_PER=ehi_jarvis_it, una volta sola; un blocco cambiato a
    mano no (la soglia è scelta a mano e vale con qualunque modello)."""
    blocco = ("\n# Aggiunto da scripts/voce/installa.sh: parola di attivazione con accento "
              "italiano.\nGAS_ASCOLTO_MODELLO=ehi_jarvis_it\nGAS_ASCOLTO_SOGLIA=0.5")
    gas, finti, casa = _gas_finto(tmp_path, env="GAS_VOICE_TOKEN=x\n" + blocco + "\n")
    for _ in range(2):
        r, _ = _installa(gas, finti, casa, tmp_path)
        assert r.returncode == 0, r.stdout + r.stderr
        testo = (gas / ".env").read_text()
        assert testo.count("GAS_ASCOLTO_SOGLIA_PER=ehi_jarvis_it") == 1
    assert testo.startswith("GAS_VOICE_TOKEN=x\n" + blocco + "\n")   # nient'altro cambia
    # R-889VI-1: .env già migrato, marca tolta a mano: al rilancio non torna
    (gas / ".env").write_text(testo.replace("GAS_ASCOLTO_SOGLIA_PER=ehi_jarvis_it\n", ""))
    r, _ = _installa(gas, finti, casa, tmp_path)
    assert r.returncode == 0, r.stdout + r.stderr
    dopo = (gas / ".env").read_text()
    assert "GAS_ASCOLTO_SOGLIA_PER" not in dopo and dopo.count("vale solo col modello") == 1
    # senza «a capo» in fondo la marca non si attacca all'ultima riga
    gas, finti, casa = _gas_finto(tmp_path, nome="Gas2", env="GAS_VOICE_TOKEN=x\n" + blocco)
    r, _ = _installa(gas, finti, casa, tmp_path)
    assert r.returncode == 0, r.stdout + r.stderr
    assert "\nGAS_ASCOLTO_SOGLIA=0.5\n" in (gas / ".env").read_text()
    for env in (blocco.replace("SOGLIA=0.5", "SOGLIA=0.6"),
                blocco.replace("# Aggiunto", "# scritto a mano"),
                blocco.replace("\nGAS_ASCOLTO_SOGLIA=0.5", "\n\nGAS_ASCOLTO_SOGLIA=0.5"),
                "GAS_ASCOLTO_SOGLIA=0.4\n" + blocco):
        gas, finti, casa = _gas_finto(tmp_path, nome="Gas3", env="GAS_VOICE_TOKEN=x\n" + env)
        r, _ = _installa(gas, finti, casa, tmp_path)
        assert r.returncode == 0, r.stdout + r.stderr
        assert "GAS_ASCOLTO_SOGLIA_PER" not in (gas / ".env").read_text()
        shutil.rmtree(gas)


def test_installa_non_tocca_una_soglia_gia_scelta(tmp_path):
    """V-1 ve #405: la soglia 0.5 si scrive solo se il .env non ne ha già una; senza il
    filtro hey_jarvis nessun avviso sul filtro (lacuna #855)."""
    gas, finti, casa = _gas_finto(
        tmp_path, env="GAS_VOICE_TOKEN=segreto-di-prova\nGAS_ASCOLTO_SOGLIA=0.6\n")
    r, _ = _installa(gas, finti, casa, tmp_path)
    assert r.returncode == 0, r.stdout + r.stderr
    testo = (gas / ".env").read_text()
    assert "GAS_ASCOLTO_SOGLIA=0.6" in testo and "GAS_ASCOLTO_SOGLIA=0.5" not in testo
    assert "GAS_ASCOLTO_MODELLO=ehi_jarvis_it" in testo
    assert "GAS_ASCOLTO_SOGLIA_PER" not in testo   # soglia scelta a mano: senza marca
    assert "filtro della tua voce" not in r.stdout


def test_installa_col_filtro_hey_jarvis_cambia_modello_solo_con_italiano(tmp_path):
    """V-1 bot #405: col filtro della voce per hey_jarvis il modello italiano (che lo
    spegne) si sceglie solo con --italiano, scelta esplicita dell'operatore."""
    gas, finti, casa = _gas_finto(tmp_path)
    (gas / ".gas_voce" / "verifica").mkdir(parents=True)
    (gas / ".gas_voce/verifica/hey_jarvis_verifier.pkl").write_bytes(b"x")
    r, _ = _installa(gas, finti, casa, tmp_path)
    assert r.returncode == 0, r.stdout + r.stderr
    assert "GAS_ASCOLTO" not in (gas / ".env").read_text()
    assert "--italiano" in r.stdout
    assert (gas / ".gas_voce/modelli/ehi_jarvis_it.onnx").exists()
    r, _ = _installa(gas, finti, casa, tmp_path, "--italiano")
    assert r.returncode == 0, r.stdout + r.stderr
    testo = (gas / ".env").read_text()
    assert "GAS_ASCOLTO_MODELLO=ehi_jarvis_it" in testo and "GAS_ASCOLTO_SOGLIA=0.5" in testo
    assert "filtro della tua voce" in r.stdout and "GAS_ASCOLTO_SOGLIA=0.5" in r.stdout


def test_installa_opzione_sconosciuta_si_ferma(tmp_path):
    gas, finti, casa = _gas_finto(tmp_path)
    r, _ = _installa(gas, finti, casa, tmp_path, "--boh")
    assert r.returncode == 1 and "opzione sconosciuta" in r.stderr
    assert "GAS_ASCOLTO" not in (gas / ".env").read_text()


def test_installa_lascia_il_modello_scelto_nel_env(tmp_path):
    gas, finti, casa = _gas_finto(
        tmp_path, env="GAS_VOICE_TOKEN=segreto-di-prova\nGAS_ASCOLTO_MODELLO=hey_jarvis\n")
    r, _ = _installa(gas, finti, casa, tmp_path)
    assert r.returncode == 0, r.stdout + r.stderr
    testo = (gas / ".env").read_text()
    assert "GAS_ASCOLTO_MODELLO=hey_jarvis" in testo and "ehi_jarvis_it" not in testo
    assert (gas / ".gas_voce/modelli/ehi_jarvis_it.onnx").exists()


def test_installa_arriva_in_fondo_senza_porta_nel_env(tmp_path):
    """R-615-1: senza GAS_VOICE_PORT nel .env (il caso normale) lo script non deve
    fermarsi in silenzio dopo il passo 5."""
    gas, finti, casa = _gas_finto(tmp_path)
    r, registro = _installa(gas, finti, casa, tmp_path)
    assert r.returncode == 0, r.stdout + r.stderr
    assert "6/6 tutto acceso" in r.stdout and "nc -z 127.0.0.1 8765" in registro
    assert "segreto-di-prova" not in r.stdout + r.stderr + registro
    for s in ("com.gas.voce.server", "com.gas.ascolto"):
        p = plistlib.loads((casa / "Library/LaunchAgents" / f"{s}.plist").read_bytes())
        assert str(gas) in p["ProgramArguments"][2] and "CARTELLA_GAS" not in str(p)
        assert f"launchctl bootstrap gui/" in registro


def test_installa_usa_la_porta_del_env(tmp_path):
    gas, finti, casa = _gas_finto(tmp_path, env="GAS_VOICE_TOKEN=x\nGAS_VOICE_PORT=9001\n")
    r, registro = _installa(gas, finti, casa, tmp_path)
    assert r.returncode == 0 and "nc -z 127.0.0.1 9001" in registro.splitlines()


def test_installa_porta_ripetuta_vale_la_prima(tmp_path):
    """V-2 bot #323: come server e ascolto, vale la PRIMA GAS_VOICE_PORT del .env."""
    gas, finti, casa = _gas_finto(
        tmp_path, env="GAS_VOICE_TOKEN=x\nGAS_VOICE_PORT=9001\nGAS_VOICE_PORT=9002\n")
    r, registro = _installa(gas, finti, casa, tmp_path)
    assert r.returncode == 0 and "nc -z 127.0.0.1 9001" in registro.splitlines()


def test_installa_avvisa_se_c_e_un_url_remoto(tmp_path):
    gas, finti, casa = _gas_finto(
        tmp_path, env="GAS_VOICE_TOKEN=x\nGAS_VOICE_URL=https://gas.example.org\n")
    r, _ = _installa(gas, finti, casa, tmp_path)
    assert r.returncode == 0 and "AVVISO: nel .env c'è GAS_VOICE_URL" in r.stdout


def test_installa_porta_con_commento_in_linea(tmp_path):
    """R-622-1: le cifre di un commento in linea non finiscono nella porta."""
    gas, finti, casa = _gas_finto(tmp_path, env="GAS_VOICE_TOKEN=x\nGAS_VOICE_PORT=9001 # era 8765\n")
    r, registro = _installa(gas, finti, casa, tmp_path)
    assert r.returncode == 0 and "nc -z 127.0.0.1 9001" in registro.splitlines()


def _gia_caricati(tmp_path):
    for s in ("com.gas.voce.server", "com.gas.ascolto"):
        (tmp_path / f"registro.txt.su.{s}").touch()


def test_installa_seconda_volta_aspetta_che_il_vecchio_sparisca(tmp_path):
    """Prova dal vero di M1: alla seconda esecuzione bootout è asincrono e un bootstrap
    subito dopo dà «Bootstrap failed: 5». Lo script aspetta che print fallisca."""
    gas, finti, casa = _gas_finto(tmp_path)
    _gia_caricati(tmp_path)
    r, registro = _installa(gas, finti, casa, tmp_path, BOOTOUT_LENTO="4")
    assert r.returncode == 0, r.stdout + r.stderr
    assert "Bootstrap failed" not in r.stderr
    righe = registro.splitlines()
    for s in ("com.gas.voce.server", "com.gas.ascolto"):
        fuori = righe.index(f"launchctl bootout gui/{os.getuid()}/{s}")
        dentro = next(i for i, x in enumerate(righe) if x.startswith("launchctl bootstrap")
                      and x.endswith(f"/{s}.plist"))
        letture = [x for x in righe[fuori:dentro] if x == f"launchctl print gui/{os.getuid()}/{s}"]
        assert len(letture) == 5  # 4 ancora visibile + 1 sparito


def test_installa_servizio_che_non_si_spegne_si_ferma(tmp_path):
    gas, finti, casa = _gas_finto(tmp_path)
    _gia_caricati(tmp_path)
    r, registro = _installa(gas, finti, casa, tmp_path, BOOTOUT_LENTO="999")
    assert r.returncode == 1 and "non si spegne" in r.stderr
    assert "launchctl bootstrap" not in registro
    assert registro.count("launchctl print gui/") == 50  # al massimo 5 s (50 × 0,1 s)


def test_installa_bootstrap_riprova(tmp_path):
    gas, finti, casa = _gas_finto(tmp_path)
    r, registro = _installa(gas, finti, casa, tmp_path, BOOTSTRAP_FALLISCE="2")
    assert r.returncode == 0, r.stdout + r.stderr
    assert registro.count("launchctl bootstrap") == 4  # 2 falliti + 2 servizi
    assert r.stdout.count("riprovo tra 1 s") == 2  # R-628-3: si dice che riprova


def test_installa_bootstrap_sempre_rotto_si_ferma(tmp_path):
    gas, finti, casa = _gas_finto(tmp_path)
    r, registro = _installa(gas, finti, casa, tmp_path, BOOTSTRAP_FALLISCE="99")
    assert r.returncode == 1 and "3 tentativi" in r.stderr
    assert registro.count("launchctl bootstrap") == 3 and "nc -z" not in registro
    assert r.stdout.count("riprovo tra 1 s") == 2
    assert registro.splitlines().count("sleep 1") == 2  # R-629-1: niente attesa dopo il terzo


# ── V-1/V-2 bot #328: installa.sh legge il .env come gas._carica_dotenv ──

_CASI_ENV = [
    "K=abc\n",
    "K = abc\n",                         # spazi intorno a «=»
    "K= abc\n",
    "export K=abc\n",
    "  export   K=abc  \n",
    "K=abc # commento\n",
    "K=#abc\n",                          # «#» senza spazio prima: fa parte del valore
    "K=a#b\n",
    'K="abc" # commento\n',
    "K='a b'\n",
    'K="a" # "b"\n',
    'K="abc\nK=dopo\n',                 # virgolette non chiuse: riga ignorata, vale la dopo
    "K=\nK=abc\n",                       # vale la PRIMA, anche vuota
    "K= # solo commento\n",
    "# K=abc\nK=vero\n",
    "\ufeffK=bom\n",
    "K=crlf\r\nALTRA=1\r\n",
    "ALTRA=1\n",                          # chiave assente
    "K=senza-a-capo-finale",
    "KK=no\nK=si\n",
]


def _valore_env_bash(tmp_path, contenuto):
    f = tmp_path / ".env"
    f.write_bytes(contenuto.encode("utf-8"))
    script = (VOCE_DIR / "installa.sh").read_text(encoding="utf-8")
    inizio = script.index("_spazi_via() {")
    fine = script.index("\n}\n", script.index("valore_env() {")) + 3
    r = subprocess.run(["bash", "-c", script[inizio:fine] + '\nvalore_env K "$1"', "x", str(f)],
                       capture_output=True, text=True, timeout=10)
    return r.stdout if r.returncode == 0 else None


@pytest.mark.parametrize("contenuto", _CASI_ENV)
def test_installa_legge_il_env_come_gas(tmp_path, monkeypatch, contenuto):
    import gas
    monkeypatch.delenv("GAS_NO_DOTENV", raising=False)
    monkeypatch.delenv("K", raising=False)
    (tmp_path / "g").mkdir()
    (tmp_path / "g" / ".env").write_bytes(contenuto.encode("utf-8"))
    gas._carica_dotenv(tmp_path / "g" / ".env")
    atteso = os.environ.get("K")
    monkeypatch.delenv("K", raising=False)
    assert _valore_env_bash(tmp_path, contenuto) == atteso


@pytest.mark.parametrize("env", [
    "GAS_VOICE_TOKEN=\nGAS_VOICE_TOKEN=segreto\n",   # la prima è vuota: il server non avrebbe token
    "GAS_VOICE_TOKEN=''\nGAS_VOICE_TOKEN=segreto\n",
])
def test_installa_token_vuoto_nella_prima_riga_si_ferma(tmp_path, env):
    gas, finti, casa = _gas_finto(tmp_path, env=env)
    r, registro = _installa(gas, finti, casa, tmp_path)
    assert r.returncode == 1 and "GAS_VOICE_TOKEN non è nel .env" in r.stderr
    assert "launchctl" not in registro and "segreto" not in r.stdout + r.stderr


@pytest.mark.parametrize("env", ["GAS_VOICE_TOKEN = abc\n", "export GAS_VOICE_TOKEN='a b'\n"])
def test_installa_token_scritto_come_lo_accetta_gas(tmp_path, env):
    gas, finti, casa = _gas_finto(tmp_path, env=env)
    r, _ = _installa(gas, finti, casa, tmp_path)
    assert r.returncode == 0, r.stdout + r.stderr


@pytest.mark.parametrize("env", ["GAS_VOICE_TOKEN=#abc\n", "GAS_VOICE_TOKEN= # da mettere\n"])
def test_installa_token_che_comincia_con_cancelletto_si_ferma(tmp_path, env):
    """Gas prende «# da mettere» come token: lo script si ferma e dice perché."""
    gas, finti, casa = _gas_finto(tmp_path, env=env)
    r, registro = _installa(gas, finti, casa, tmp_path)
    assert r.returncode == 1 and "comincia con #" in r.stderr and registro == ""


def test_installa_claude_vuoto_nella_prima_riga_avvisa(tmp_path):
    gas, finti, casa = _gas_finto(
        tmp_path, env="GAS_VOICE_TOKEN=t\nGAS_CLAUDE_BIN=\nGAS_CLAUDE_BIN=/x/claude\n")
    r, _ = _installa(gas, finti, casa, tmp_path)
    assert r.returncode == 0 and "GAS_CLAUDE_BIN è vuoto" in r.stdout
    assert (gas / ".env").read_text().count("GAS_CLAUDE_BIN") == 2  # niente riga aggiunta


def test_installa_claude_non_assoluto_avvisa(tmp_path):
    gas, finti, casa = _gas_finto(tmp_path, env="GAS_VOICE_TOKEN=t\nGAS_CLAUDE_BIN=claude\n")
    r, _ = _installa(gas, finti, casa, tmp_path)
    assert r.returncode == 0 and "non è un percorso assoluto" in r.stdout


def test_installa_claude_con_spazi_non_si_raddoppia(tmp_path):
    gas, finti, casa = _gas_finto(tmp_path, env="GAS_VOICE_TOKEN=t\nGAS_CLAUDE_BIN = /x/claude\n")
    r, _ = _installa(gas, finti, casa, tmp_path)
    assert r.returncode == 0 and "aggiunto" not in r.stdout and "vuoto" not in r.stdout
    assert (gas / ".env").read_text().count("GAS_CLAUDE_BIN") == 1


def _claude_finto(tmp_path, cartella):
    d = tmp_path / cartella
    d.mkdir(parents=True)
    c = d / "claude"
    c.write_text("#!/bin/bash\nexit 0\n")
    c.chmod(0o755)
    return d


@pytest.mark.parametrize("cartella", ["bin$(touch PWNED)", "bin;x", "bin`id`", "a\\b"])
def test_installa_claude_in_cartella_pericolosa_non_scrive_il_env(tmp_path, cartella):
    """R-625-1: la lista bianca tiene fuori dal .env un percorso con caratteri pericolosi."""
    gas, finti, casa = _gas_finto(tmp_path, env="GAS_VOICE_TOKEN=t\n")
    d = _claude_finto(tmp_path, cartella)
    r, _ = _installa(gas, finti, casa, tmp_path, PATH=f"{finti}:{d}:/usr/bin:/bin")
    assert r.returncode == 0, r.stdout + r.stderr
    assert "caratteri non ammessi" in r.stdout
    assert "GAS_CLAUDE_BIN" not in (gas / ".env").read_text()
    assert not (tmp_path / "PWNED").exists() and not (gas / "PWNED").exists()


def test_installa_claude_in_cartella_buona_scrive_il_env(tmp_path):
    gas, finti, casa = _gas_finto(tmp_path, env="GAS_VOICE_TOKEN=t\n")
    d = _claude_finto(tmp_path, "strumenti buoni/bin")
    r, _ = _installa(gas, finti, casa, tmp_path, PATH=f"{finti}:{d}:/usr/bin:/bin")
    assert r.returncode == 0 and f"GAS_CLAUDE_BIN={d}/claude aggiunto" in r.stdout
    assert f"\nGAS_CLAUDE_BIN={d}/claude\n" in (gas / ".env").read_text()


def test_installa_aspetta_il_server_lento(tmp_path):
    """V-3 ve #323: il server che ci mette qualche secondo non dà un falso STOP."""
    gas, finti, casa = _gas_finto(tmp_path)
    r, registro = _installa(gas, finti, casa, tmp_path, NC_FALLISCE="3")
    assert r.returncode == 0 and registro.count("nc -z") == 4
    assert registro.splitlines().count("sleep 1") == 3  # R-631-1 (= R-623-2): si aspetta davvero


def test_installa_server_che_non_risponde_si_ferma(tmp_path):
    gas, finti, casa = _gas_finto(tmp_path)
    r, registro = _installa(gas, finti, casa, tmp_path, NC_FALLISCE="999")
    assert r.returncode == 1 and "non risponde" in r.stderr and registro.count("nc -z") == 30


def test_installa_python_vecchio_si_ferma_prima_delle_dipendenze(tmp_path):
    """V-3 ve #323: con Python < 3.11 nel .venv lo dice, invece di un pip che fallisce."""
    gas, finti, casa = _gas_finto(tmp_path)
    r, registro = _installa(gas, finti, casa, tmp_path, PYTHON_VECCHIO="1")
    assert r.returncode == 1 and "Python 3.11" in r.stderr and "pip install" not in registro


def test_installa_scrive_gas_claude_bin(tmp_path):
    """V-1 bot #323: con `claude` nel PATH e senza GAS_CLAUDE_BIN nel .env, installa.sh
    lo aggiunge col percorso assoluto (sotto launchd il PATH non lo troverebbe)."""
    gas, finti, casa = _gas_finto(tmp_path)
    (finti / "claude").write_text("#!/bin/bash\nexit 0\n")
    (finti / "claude").chmod(0o755)
    r, _ = _installa(gas, finti, casa, tmp_path)
    env = (gas / ".env").read_text()
    assert r.returncode == 0 and f"GAS_CLAUDE_BIN={finti}/claude" in env.splitlines()
    assert env.startswith("GAS_VOICE_TOKEN=segreto-di-prova\n")


def test_installa_non_tocca_un_gas_claude_bin_esistente(tmp_path):
    # GAS_ASCOLTO_MODELLO già scelto: il .env deve restare identico, byte per byte
    pieno = "GAS_VOICE_TOKEN=x\nGAS_ASCOLTO_MODELLO=hey_jarvis\nGAS_CLAUDE_BIN=/opt/c\n"
    gas, finti, casa = _gas_finto(tmp_path, env=pieno)
    (finti / "claude").write_text("#!/bin/bash\nexit 0\n")
    (finti / "claude").chmod(0o755)
    r, _ = _installa(gas, finti, casa, tmp_path)
    assert r.returncode == 0 and (gas / ".env").read_text() == pieno


@pytest.mark.parametrize("riga", ["GAS_CLAUDE_BIN=", "GAS_CLAUDE_BIN= # da mettere"])
def test_installa_gas_claude_bin_vuoto_avvisa_e_non_raddoppia(tmp_path, riga):
    """R-624-3: una riga vuota non si raddoppia (vale la prima) e si avvisa."""
    pieno = "GAS_VOICE_TOKEN=x\nGAS_ASCOLTO_MODELLO=hey_jarvis\n" + riga + "\n"
    gas, finti, casa = _gas_finto(tmp_path, env=pieno)
    (finti / "claude").write_text("#!/bin/bash\nexit 0\n")
    (finti / "claude").chmod(0o755)
    r, _ = _installa(gas, finti, casa, tmp_path)
    assert r.returncode == 0 and "GAS_CLAUDE_BIN è vuoto" in r.stdout
    assert (gas / ".env").read_text() == pieno


def test_installa_avvisa_se_claude_manca(tmp_path):
    gas, finti, casa = _gas_finto(tmp_path)
    r, _ = _installa(gas, finti, casa, tmp_path)
    assert r.returncode == 0 and "claude` non trovato" in r.stdout
    assert "GAS_CLAUDE_BIN" not in (gas / ".env").read_text()


@pytest.mark.parametrize("riga", ["GAS_VOICE_TOKEN=", "GAS_VOICE_TOKEN= # da mettere",
                                  "GAS_VOICE_TOKEN=\"\"", "GAS_VOICE_TOKEN=   "])
def test_installa_token_vuoto_si_ferma(tmp_path, riga):
    """V-4 bot #323: un token vuoto o col solo commento non passa il controllo."""
    gas, finti, casa = _gas_finto(tmp_path, env=riga + "\n")
    r, registro = _installa(gas, finti, casa, tmp_path)
    assert r.returncode == 1 and "GAS_VOICE_TOKEN" in r.stderr and registro == ""


@pytest.mark.parametrize("riga", ["GAS_VOICE_TOKEN=abc", "export GAS_VOICE_TOKEN=\"abc\"",
                                  "GAS_VOICE_TOKEN='abc' # x"])
def test_installa_token_buono_passa(tmp_path, riga):
    gas, finti, casa = _gas_finto(tmp_path, env=riga + "\n")
    r, _ = _installa(gas, finti, casa, tmp_path)
    assert r.returncode == 0, r.stderr


def test_installa_senza_token_si_ferma_prima_di_tutto(tmp_path):
    gas, finti, casa = _gas_finto(tmp_path, env="ALTRO=1\n")
    r, registro = _installa(gas, finti, casa, tmp_path)
    assert r.returncode == 1 and "GAS_VOICE_TOKEN" in r.stderr
    assert registro == "" and not (casa / "Library").exists()


@pytest.mark.parametrize("nome", ["Gas$(touch PWNED)", "Gas`touch PWNED`", "Ga\\s", "Ga&s",
                                  'Ga"s', "Ga#s", "Ga;s"])
def test_installa_rifiuta_cartelle_con_caratteri_pericolosi(tmp_path, nome):
    """R-615-3: lista bianca dei caratteri della cartella di Gas (finisce nel sed e
    nella shell del plist)."""
    gas, finti, casa = _gas_finto(tmp_path, nome=nome)
    r, registro = _installa(gas, finti, casa, tmp_path)
    assert r.returncode == 1 and "caratteri" in r.stderr
    assert registro == "" and not (tmp_path / "PWNED").exists()


# ── fetta 43: pausa.sh e riprendi.sh (solo l'ascolto, il server resta) ──

def _voce_cmd(tmp_path, script, acceso=True, plist=True, in_uscita=0, **extra):
    gas, finti, casa = _gas_finto(tmp_path)
    registro = tmp_path / "registro.txt"
    if acceso:
        (tmp_path / "registro.txt.su.com.gas.ascolto").touch()
    if in_uscita:   # R-673-3: subito dopo pausa.sh, il servizio sta ancora uscendo
        (tmp_path / "registro.txt.giu.com.gas.ascolto").write_text(str(in_uscita))
    (tmp_path / "registro.txt.su.com.gas.voce.server").touch()
    agenti = casa / "Library" / "LaunchAgents"
    agenti.mkdir(parents=True, exist_ok=True)
    if plist:
        (agenti / "com.gas.ascolto.plist").write_text("<plist/>")
    env = {"PATH": f"{finti}:/usr/bin:/bin", "HOME": str(casa), "REGISTRO": str(registro),
           **extra}
    r = subprocess.run(["bash", str(gas / "scripts/voce" / script)], capture_output=True,
                       text=True, timeout=60, env=env)
    log_ = registro.read_text() if registro.exists() else ""
    return r, log_, tmp_path / "registro.txt.su.com.gas.ascolto", agenti


def test_pausa_ferma_solo_l_ascolto(tmp_path):
    r, log_, su, agenti = _voce_cmd(tmp_path, "pausa.sh")
    assert r.returncode == 0 and "PAUSA" in r.stdout and "riprendi.sh" in r.stdout
    assert not su.exists()                                  # l'ascolto è giù
    assert (tmp_path / "registro.txt.su.com.gas.voce.server").exists()   # il server no
    assert "com.gas.voce.server" not in log_ and "bootstrap" not in log_
    assert (agenti / "com.gas.ascolto.plist").exists()      # il plist resta


def test_pausa_quando_e_gia_in_pausa(tmp_path):
    r, log_, _, _ = _voce_cmd(tmp_path, "pausa.sh", acceso=False)
    assert r.returncode == 0 and "già in pausa" in r.stdout and "bootout" not in log_


def test_pausa_aspetta_il_bootout_lento(tmp_path):
    r, log_, _, _ = _voce_cmd(tmp_path, "pausa.sh", BOOTOUT_LENTO="4")
    assert r.returncode == 0 and "PAUSA" in r.stdout and log_.count("sleep 0.1") == 4


def test_pausa_che_non_si_ferma_lo_dice(tmp_path):
    r, _, _, _ = _voce_cmd(tmp_path, "pausa.sh", BOOTOUT_LENTO="999")
    assert r.returncode == 1 and "non si è fermato" in r.stderr and "PAUSA" not in r.stdout


def test_riprendi_riaccende_l_ascolto(tmp_path):
    r, log_, su, _ = _voce_cmd(tmp_path, "riprendi.sh", acceso=False)
    assert r.returncode == 0 and "RIPRESO" in r.stdout and su.exists()
    assert "com.gas.voce.server" not in log_


def test_riprendi_quando_ascolta_gia(tmp_path):
    r, log_, _, _ = _voce_cmd(tmp_path, "riprendi.sh")
    assert r.returncode == 0 and "già ascoltando" in r.stdout and "bootstrap" not in log_


def test_riprendi_senza_installazione(tmp_path):
    r, log_, _, _ = _voce_cmd(tmp_path, "riprendi.sh", acceso=False, plist=False)
    assert r.returncode == 1 and "installa.sh" in r.stderr and "bootstrap" not in log_


@pytest.mark.parametrize("falliti,ok", [(2, True), (3, False)])
def test_riprendi_riprova_il_bootstrap(tmp_path, falliti, ok):
    r, log_, su, _ = _voce_cmd(tmp_path, "riprendi.sh", acceso=False,
                               BOOTSTRAP_FALLISCE=str(falliti))
    assert log_.count("launchctl bootstrap") == min(falliti + 1, 3)
    # R-673-1: un secondo di attesa fra un tentativo e l'altro (mai dopo l'ultimo)
    assert log_.count("sleep 1\n") == min(falliti, 2)
    assert (r.returncode == 0) is ok and su.exists() is ok
    if not ok:
        # R-673-2: all'ultimo tentativo l'errore di launchctl si vede
        assert "non è ripartito" in r.stderr and "Bootstrap failed: 5" in r.stderr


def test_pausa_e_riprendi_nel_leggimi():
    testo = (VOCE_DIR / "LEGGIMI.md").read_text(encoding="utf-8")
    assert "bash scripts/voce/pausa.sh" in testo and "bash scripts/voce/riprendi.sh" in testo


@pytest.mark.parametrize("valore,atteso", [("20", 20.0), ("1", 3.0), ("99", 30.0), ("x", 15.0)])
def test_main_tetto_di_seguito_dall_ambiente(monkeypatch, tmp_path, valore, atteso):
    k = _main_finto(monkeypatch, tmp_path, {"GAS_VOICE_SEGUITO_MAX": valore})
    assert k.get("seguito_max_s") == atteso


def test_leggimi_finestra_e_seguito():
    testo = (VOCE_DIR / "LEGGIMI.md").read_text(encoding="utf-8")
    assert f"| `GAS_VOICE_FINESTRA` | {a.FINESTRA_PREDEFINITA_S:g} |" in testo
    assert f"| `GAS_VOICE_SEGUITO_MAX` | {a.SEGUITO_MAX_PREDEFINITO_S:g} |" in testo


# ── riserve della fetta 43 (bot e verifica esterna su #338) ──

def test_riprendi_controlla_che_l_ascolto_resti_acceso(tmp_path):
    """Bot V-2 su #338: caricato non vuol dire acceso. Con un venv rotto il processo cade:
    niente «RIPRESO», un errore chiaro col log da guardare."""
    r, log_, su, _ = _voce_cmd(tmp_path, "riprendi.sh", acceso=False, ASCOLTO_CADE="1")
    assert r.returncode == 1 and "RIPRESO" not in r.stdout
    assert "non resta acceso" in r.stderr and ".gas_voce/ascolto.log" in r.stderr
    assert "sleep 3" in log_


def test_riprendi_subito_dopo_la_pausa_aspetta_e_riaccende(tmp_path):
    """R-673-3: il servizio sta ancora uscendo (caricato ma non «running»): riprendi.sh non
    dice «già ascoltando», aspetta che sparisca e lo ricarica."""
    r, log_, su, _ = _voce_cmd(tmp_path, "riprendi.sh", acceso=False, in_uscita=3)
    assert r.returncode == 0 and "RIPRESO" in r.stdout and su.exists()
    assert "già ascoltando" not in r.stdout and log_.count("sleep 0.1") >= 1


def test_pausa_senza_installazione(tmp_path):
    """V-3 bot su #338: mai installato non è «già in pausa»."""
    r, log_, _, _ = _voce_cmd(tmp_path, "pausa.sh", acceso=False, plist=False)
    assert r.returncode == 0 and "non è installato" in r.stdout and "installa.sh" in r.stdout
    assert "già in pausa" not in r.stdout and "bootout" not in log_


def test_riprendi_con_ascolto_che_cade_di_continuo(tmp_path):
    """R-677-2: già caricato ma non acceso (launchd lo rilancia di continuo): niente tre
    bootstrap inutili, rimanda al log."""
    r, log_, _, _ = _voce_cmd(tmp_path, "riprendi.sh", ASCOLTO_CADE="1")
    assert r.returncode == 1 and "non resta acceso" in r.stderr and "bootstrap" not in log_


def test_riprendi_non_usa_grep_in_pipe():
    """R-677-1: niente `launchctl print | grep -q` con pipefail (SIGPIPE → falso «non gira»)."""
    righe = [r for r in (VOCE_DIR / "riprendi.sh").read_text(encoding="utf-8").splitlines()
             if not r.lstrip().startswith("#")]
    assert not any("| grep" in r for r in righe)
    assert any('case "$stato" in *"state = running"*' in r for r in righe)


# ── riserve della PR #341 (bot su a269c12 e su 179d05c) ──

@pytest.mark.parametrize("valore,atteso", [("999", 120.0), ("300", 120.0), ("90", 90.0),
                                           ("-1", 0.0)])
def test_finestra_dentro_i_limiti_del_browser_server(monkeypatch, tmp_path, valore, atteso):
    """V-1 bot su a269c12: GAS_VOICE_FINESTRA vale anche per browser_server (massimo 120):
    l'ascolto non deve accettare valori che lì fanno fallire l'avvio."""
    k = _main_finto(monkeypatch, tmp_path, {"GAS_VOICE_FINESTRA": valore})
    assert k.get("finestra_s") == atteso


def test_parola_ripetuta_nella_finestra_riparte_i_turni():
    """V-2 bot su a269c12: max_turni conta i turni senza ripetere la parola. Con max_turni=2,
    la parola detta nella finestra apre altri turni invece di chiudere la conversazione."""
    f = _finti_con_parola_detta()
    f.ascolto(_blocchi(PAROLA, *RICHIESTA, PAROLA_DETTA, *SEGUITO, *SEGUITO, *SEGUITO,
                       (SILENZIO, _sec(50))), max_turni=2).gira()
    # senza ripartire, dopo il secondo turno (quello con la parola) si chiuderebbe
    assert f.tipi == ["parola", "parola", "seguito"]


def test_senza_ripetere_la_parola_max_turni_chiude():
    f = _finti_con_parola_detta()
    f.ascolto(_blocchi(PAROLA, *RICHIESTA, *SEGUITO, *SEGUITO, *SEGUITO,
                       (SILENZIO, _sec(50))), max_turni=2).gira()
    assert f.tipi == ["parola", "seguito"]


def test_pausa_dopo_la_parola_nella_finestra_non_chiude_la_richiesta():
    """V-1 bot su 179d05c: nella finestra la parola non fa bip. Chi dice «Hey Jarvis», aspetta
    1,5 s e poi parla manda tutta la richiesta, non solo la parola."""
    f = _finti_con_parola_detta()
    f.ascolto(_blocchi(PAROLA, *RICHIESTA, (VOCE, 5), PAROLA_DETTA, (SILENZIO, _sec(1.5)),
                       (VOCE, 20), (SILENZIO, 10), (SILENZIO, _sec(50)))).gira()
    assert f.tipi == ["parola", "parola"]
    prima = 5   # la voce prima della parola: meno dei blocchi tenuti, resta tutta
    assert _campioni(f.inviati[1]) == (prima + 1 + _sec(1.5) + 20 + 10) * a.BLOCCO


def test_dopo_la_parola_la_pausa_finale_torna_normale():
    """Appena dopo la parola c'è voce continua: la pausa finale torna quella solita (non
    ATTESA_VOCE_S), la richiesta si chiude dopo silenzio_s."""
    f = _finti_con_parola_detta()
    f.ascolto(_blocchi(PAROLA, *RICHIESTA, (VOCE, 5), PAROLA_DETTA, (VOCE, 20),
                       (SILENZIO, _sec(3)), (SILENZIO, _sec(50)))).gira()
    prima = 5   # la voce prima della parola: meno dei blocchi tenuti, resta tutta
    assert _campioni(f.inviati[1]) == (prima + 1 + 20 + a.blocchi_per(0.8)) * a.BLOCCO


def test_parola_senza_seguito_si_chiude_dopo_l_attesa():
    """Parola e poi silenzio: la richiesta si chiude dopo ATTESA_VOCE_S (si manda la parola,
    come prima), non resta aperta fino al tetto."""
    f = _finti_con_parola_detta()
    f.ascolto(_blocchi(PAROLA, *RICHIESTA, (VOCE, 5), PAROLA_DETTA,
                       (SILENZIO, _sec(50)))).gira()
    prima = 5   # la voce prima della parola: meno dei blocchi tenuti, resta tutta
    assert _campioni(f.inviati[1]) == (prima + 1 + a.blocchi_per(a.ATTESA_VOCE_S)) * a.BLOCCO


CLIC = [3000] * a.BLOCCO   # un rumore breve e forte (un blocco)


def test_dopo_una_falsa_parola_i_rumori_non_tengono_aperta_la_registrazione():
    """R-702-1: dopo una parola (anche falsa) un rumore breve ogni 4 s non deve tenere aperta
    la registrazione fino a 30 s: la tolleranza finisce dopo ATTESA_VOCE_S dalla parola."""
    f = _finti_con_parola_detta()
    giro = (CLIC, (SILENZIO, _sec(4)))
    f.ascolto(_blocchi(PAROLA, *RICHIESTA, (VOCE, 5), PAROLA_DETTA, (SILENZIO, _sec(4)),
                       *(giro * 8), (SILENZIO, _sec(50)))).gira()
    assert f.tipi == ["parola", "parola"]
    assert _campioni(f.inviati[1]) <= (5 + 1 + a.blocchi_per(a.ATTESA_VOCE_S)
                                       + a.blocchi_per(0.8)) * a.BLOCCO


# ── fetta 45: riserve della #347 e della #341 ──

def test_dopo_un_fine_la_conversazione_successiva_non_resta_chiusa():
    """R-676-1: «fine» chiude la conversazione, ma `chiudi` si azzera a ogni turno: la
    conversazione dopo (nuova parola) continua di seguito come al solito."""
    f = FintiSeguito([(True, b"A", "", ""), (True, None, "", "fine"),
                      (True, b"B", "", ""), (True, b"C", "", "")])
    f.ascolto(_blocchi(PAROLA, *RICHIESTA, *SEGUITO, (SILENZIO, 5),
                       PAROLA, *RICHIESTA, *SEGUITO, (SILENZIO, _sec(50)))).gira()
    assert f.tipi == ["parola", "seguito", "parola", "seguito"]


def test_rilevatore_rotto_nella_finestra_lascia_traccia(caplog):
    """R-681-1: un errore del rilevatore nella finestra vale «no» ma si scrive nel log, una
    volta ogni 100 errori."""
    f = FintiSeguito([])
    stato = {"parola": False, "errori": 0}

    def rilevatore(b):
        if b == PAROLA:
            stato["parola"] = True
            return 1.0
        # rotto solo per 150 blocchi dopo la parola (la finestra), poi torna a funzionare:
        # fuori dalla finestra un rilevatore rotto ha già la sua attesa (R-616-4)
        if stato["parola"] and stato["errori"] < 150:
            stato["errori"] += 1
            raise RuntimeError("rotto")
        return 0.0
    f.rilevatore = rilevatore
    with caplog.at_level(logging.WARNING, logger="gas.ascolto"):
        f.ascolto(_blocchi(PAROLA, *RICHIESTA, *SEGUITO, (SILENZIO, _sec(50)))).gira()
    assert f.tipi == ["parola", "seguito"]
    # V-1 bot #351: il primo errore e poi uno ogni 100 (150 errori → righe 1 e 101)
    assert caplog.text.count("rilevatore in errore nella finestra") == 2


def test_pausa_nel_seguito_non_e_un_errore_nel_log(caplog):
    """R-679-3: la pausa muta nel seguito si scrive come pausa, non come turno non riuscito."""
    f = FintiSeguito([(True, b"A", "", ""), (True, None, "", "pausa")])
    with caplog.at_level(logging.INFO, logger="gas.ascolto"):
        f.ascolto(_blocchi(PAROLA, *RICHIESTA, *SEGUITO, (SILENZIO, _sec(50)))).gira()
    assert caplog.text.count("pausa a voce: chiudo la conversazione") == 1
    assert "non riuscito" not in caplog.text and "senza voce" not in caplog.text
    assert f.bip == ["ok"]


def test_pausa_con_errore_tiene_il_motivo_nel_log(caplog):
    """R-707-3: «pausa» insieme a un errore del server (500) resta un errore nel log, col
    motivo."""
    f = FintiSeguito([(True, b"A", "", ""), (False, None, "HTTP 500", "pausa")])
    with caplog.at_level(logging.WARNING, logger="gas.ascolto"):
        f.ascolto(_blocchi(PAROLA, *RICHIESTA, *SEGUITO, (SILENZIO, _sec(50)))).gira()
    assert "turno di seguito non riuscito: HTTP 500" in caplog.text


@pytest.mark.parametrize("valore,atteso,avviso", [("300", 120.0, True), ("90", 90.0, False),
                                                  ("abc", 10.0, False), ("", 10.0, False),
                                                  # V-2 ve #351 (R-707-4): inf/nan tornano al
                                                  # predefinito senza avviso, e senza crash
                                                  ("inf", 10.0, False), ("nan", 10.0, False),
                                                  ("-5", 0.0, True)])
def test_finestra_fuori_limiti_avvisa(monkeypatch, caplog, valore, atteso, avviso):
    """V-3 bot #347: un valore oltre 120 si corregge con un avviso nel log."""
    monkeypatch.setenv("GAS_VOICE_FINESTRA", valore)
    with caplog.at_level(logging.WARNING, logger="gas.ascolto"):
        assert a._finestra_dall_ambiente() == atteso
    assert ("fuori dai limiti" in caplog.text) is avviso


def test_pausa_senza_audio_suonabile_non_e_un_errore_nel_log(caplog):
    """R-708-1: «pausa» con risposta riuscita ma senza audio suonabile (pezzi vuoti) passa dal
    ramo «niente suonato»: una riga di pausa sola, nessun «senza voce»."""
    f = FintiSeguito([(True, b"A", "", ""), (True, [b""], "", "pausa")])
    with caplog.at_level(logging.INFO, logger="gas.ascolto"):
        f.ascolto(_blocchi(PAROLA, *RICHIESTA, *SEGUITO, (SILENZIO, _sec(50)))).gira()
    assert f.tipi == ["parola", "seguito"]
    assert caplog.text.count("pausa a voce: chiudo la conversazione") == 1
    assert "senza voce" not in caplog.text and f.bip == ["ok"]


# ── velocità: tempo fino alla prima frase nel log (notte del 9 nov) ──

def test_tempo_fino_alla_prima_frase_nel_log(monkeypatch, caplog):
    """Una riga INFO per turno: secondi da fine richiesta alla prima frase suonata (non a
    ogni frase). Serve a misurare dal vero dove si perde tempo."""
    orologio = iter([100.0, 101.75, 999.0, 999.0, 999.0, 999.0])
    monkeypatch.setattr(a.time, "monotonic", lambda: next(orologio, 999.0))
    frasi, _ = _frasi_chiuse(b"A", b"B")
    f = FintiSeguito([(True, frasi, "", "")])
    with caplog.at_level(logging.INFO, logger="gas.ascolto"):
        assert f.ascolto(iter(())).turno([[1] * a.BLOCCO]) is True
    righe = [r for r in caplog.text.splitlines() if "prima frase di Gas" in r]
    assert len(righe) == 1 and "dopo 1.75 s" in righe[0]


# ── correzione del 10/11/2026: Jarvis rispondeva senza essere chiamato (log dell'operatore) ──

def test_parola_valida_solo_con_due_blocchi_di_fila():
    """Un picco isolato del rilevatore (un blocco da 80 ms) non vale come parola: con
    blocchi_parola=2 servono due blocchi di fila sopra soglia."""
    f = Finti()
    f.ascolto(_blocchi(PAROLA, (SILENZIO, 3), PAROLA, (SILENZIO, 3), (VOCE, 30), (SILENZIO, 40)),
              blocchi_parola=2).gira()
    assert f.inviati == [] and f.bip == []
    f = Finti()
    f.ascolto(_blocchi(PAROLA, PAROLA, (VOCE, 30), (SILENZIO, 40)), blocchi_parola=2,
              finestra_s=0).gira()
    assert len(f.inviati) == 1


def test_errore_del_rilevatore_azzera_i_blocchi_di_fila():
    f = Finti()
    sequenza = iter([1.0, RuntimeError("x"), 1.0, 0.0] + [0.0] * 200)

    def rilevatore(b):
        v = next(sequenza)
        if isinstance(v, Exception):
            raise v
        return v
    a.Ascolto(iter(_blocchi((SILENZIO, 4), (VOCE, 30), (SILENZIO, 40))), rilevatore, f.invia,
              f.riproduci, f.suona, svuota=f.svuota, blocchi_parola=2, dorme=lambda s: None).gira()
    assert f.inviati == []


def test_coda_dell_eco_non_apre_un_seguito():
    """Il primo mezzo secondo della finestra (coda dell'eco della voce di Gas) non conta: voce
    solo lì dentro non apre un turno di seguito."""
    f = FintiSeguito([])
    eco = a.blocchi_per(0.5)
    f.ascolto(_blocchi(PAROLA, *RICHIESTA, (VOCE, eco), (SILENZIO, _sec(20))),
              coda_eco_s=0.5).gira()
    assert f.tipi == ["parola"]
    f = FintiSeguito([])
    f.ascolto(_blocchi(PAROLA, *RICHIESTA, (VOCE, eco), (SILENZIO, _sec(20))),
              coda_eco_s=0.0).gira()
    assert f.tipi == ["parola", "seguito"]   # senza la coda la stessa voce apriva un seguito


def test_al_massimo_due_turni_di_seguito_con_3_turni():
    f = FintiSeguito([])
    f.ascolto(_blocchi(PAROLA, *RICHIESTA, *SEGUITO, *SEGUITO, *SEGUITO, *SEGUITO,
                       (SILENZIO, _sec(20))), max_turni=3).gira()
    assert f.tipi == ["parola", "seguito", "seguito"]


def test_col_predefinito_di_main_niente_turni_di_seguito():
    """Sera del 10/11 (zero risposte non richieste): con MAX_TURNI_PREDEFINITO=1 dopo la
    risposta non si ascolta più; il parlato che segue senza «Hey Jarvis» non parte, la
    parola ripetuta sì."""
    assert a.MAX_TURNI_PREDEFINITO == 1
    f = FintiSeguito([])
    f.ascolto(_blocchi(PAROLA, *RICHIESTA, *SEGUITO, *SEGUITO, (SILENZIO, _sec(20))),
              max_turni=a.MAX_TURNI_PREDEFINITO).gira()
    assert f.tipi == ["parola"]
    f = FintiSeguito([])
    f.ascolto(_blocchi(PAROLA, *RICHIESTA, *SEGUITO, PAROLA, *RICHIESTA, (SILENZIO, _sec(20))),
              max_turni=a.MAX_TURNI_PREDEFINITO).gira()
    assert f.tipi == ["parola", "parola"]


def test_nella_finestra_un_picco_isolato_non_vale_come_parola():
    """V-1 ve #361: anche nella finestra (attesa e registrazione) la parola vale solo con
    blocchi_parola blocchi di fila: un picco isolato non rende «normale» il turno né azzera
    il conto dei turni di seguito."""
    f = _finti_con_parola_detta()
    picco = (PAROLA_DETTA, *SEGUITO)
    f.ascolto(_blocchi(PAROLA, PAROLA, *RICHIESTA, *picco, *picco, *picco, *picco,
                       (SILENZIO, _sec(20))), blocchi_parola=2).gira()
    assert f.tipi == ["parola", "seguito", "seguito"]
    # a metà della frase (registrazione) e con due picchi NON di fila: resta di seguito
    f = _finti_con_parola_detta()
    f.ascolto(_blocchi(PAROLA, PAROLA, *RICHIESTA, (VOCE, 5), PAROLA_DETTA, (VOCE, 2),
                       PAROLA_DETTA, (VOCE, 3), (SILENZIO, 10), (SILENZIO, _sec(20))),
              blocchi_parola=2).gira()
    assert f.tipi == ["parola", "seguito"]


def test_nella_finestra_due_blocchi_di_fila_valgono_come_parola():
    f = _finti_con_parola_detta()
    f.ascolto(_blocchi(PAROLA, PAROLA, *RICHIESTA, (PAROLA_DETTA, 2), *SEGUITO,
                       (SILENZIO, _sec(20))), blocchi_parola=2).gira()
    assert f.tipi == ["parola", "parola"]
    f = _finti_con_parola_detta()
    f.ascolto(_blocchi(PAROLA, PAROLA, *RICHIESTA, (VOCE, 5), (PAROLA_DETTA, 2), (VOCE, 3),
                       (SILENZIO, 10), (SILENZIO, _sec(20))), blocchi_parola=2).gira()
    assert f.tipi == ["parola", "parola"]


def test_conto_della_parola_nella_finestra_si_azzera():
    """R-737-1: il conto dei blocchi di fila nella finestra si azzera su errore del
    rilevatore, quando la parola scatta e all'inizio di ogni finestra."""
    valori = iter([1.0, RuntimeError("x"), 1.0, 1.0, 1.0, 1.0])

    def rilevatore(b):
        v = next(valori)
        if isinstance(v, Exception):
            raise v
        return v
    f = Finti()
    asc = a.Ascolto(iter(()), rilevatore, f.invia, f.riproduci, f.suona, blocchi_parola=2)
    esiti = [asc._parola_nel_blocco(VOCE) for _ in range(6)]
    # errore fra due blocchi alti: non sono «di fila»; dopo lo scatto il conto riparte
    assert esiti == [False, False, False, True, False, True]
    # un residuo del giro prima non vale nella finestra nuova
    f = _finti_con_parola_detta()
    asc = f.ascolto(_blocchi(PAROLA_DETTA, (VOCE, 10), (SILENZIO, _sec(20))), blocchi_parola=2)
    asc._sopra_finestra = 1
    assert asc.aspetta_voce() is not None and asc.parola_nella_finestra is False


# ── prova dal vivo del 10/11/2026: «Hey Jarvis, …» d'un fiato finiva sotto «Sì, signore?» ──

def test_richiesta_d_un_fiato_senza_conferma():
    """Voce continua subito dopo la parola: niente «Sì, signore?» (avrebbe coperto la
    richiesta, poi buttata), e quei blocchi aprono la richiesta inviata."""
    f = FintiParlano([b"A"], durata=3)
    f.ascolto(_blocchi(PAROLA, (VOCE, 10), (SILENZIO, 20)), finestra_s=0, subito_s=0.6,
              conferma=lambda: b"SI").gira()
    assert f.riprodotti == [b"A"] and f.bip == [] and len(f.inviati) == 1
    assert _campioni(f.inviati[0]) == (10 + a.blocchi_per(0.8)) * a.BLOCCO   # tutta la voce


def test_pausa_dopo_la_parola_la_conferma_resta():
    """Silenzio dopo la parola (chi aspetta la risposta): la conferma suona come prima."""
    f = FintiParlano([b"A"], durata=3)
    f.ascolto(_blocchi(PAROLA, (SILENZIO, 10), *RICHIESTA, (SILENZIO, 20)), finestra_s=0,
              subito_s=0.6, conferma=lambda: b"SI").gira()
    assert f.riprodotti == [b"SI", b"A"] and len(f.inviati) == 1


def test_coda_breve_della_parola_non_salta_la_conferma():
    """Blocchi forti non di fila (la coda di «Jarvis», un colpo) non sono voce continua:
    la conferma suona."""
    f = FintiParlano([b"A"], durata=3)
    f.ascolto(_blocchi(PAROLA, (VOCE, 2), SILENZIO, VOCE, (SILENZIO, 6), *RICHIESTA,
                       (SILENZIO, 20)),
              finestra_s=0, subito_s=0.6, conferma=lambda: b"SI").gira()
    assert f.riprodotti == [b"SI", b"A"]
    # e con subito_s=0 (default del costruttore) la voce d'un fiato non salta la conferma
    f = FintiParlano([b"A"], durata=3)
    f.ascolto(_blocchi(PAROLA, (VOCE, 10), (SILENZIO, 30)), finestra_s=0,
              conferma=lambda: b"SI").gira()
    assert f.riprodotti[0] == b"SI"


def test_fine_flusso_subito_dopo_la_parola_non_rompe():
    f = FintiParlano([b"A"])
    f.ascolto(_blocchi(PAROLA, (VOCE, 2)), finestra_s=0, subito_s=0.6).gira()
    assert f.inviati == []


def test_log_della_richiesta_con_voce_e_volume(caplog):
    """Solo numeri: durata, secondi di voce, volume massimo (per tarare le soglie)."""
    f = Finti()
    with caplog.at_level(logging.INFO, logger="gas.ascolto"):
        f.ascolto(_blocchi(PAROLA, (VOCE, 10), (SILENZIO, 20)), finestra_s=0).gira()
    righe = [r for r in caplog.text.splitlines() if "richiesta registrata" in r]
    assert len(righe) == 1 and "voce 0.8 s" in righe[0]
    assert "volume medio 10.0× e max 10.0× la soglia" in righe[0]


def test_coda_della_parola_poi_pausa_non_salta_la_conferma():
    """R-753-1-M1: tre blocchi forti (la coda di «…vis») e poi una pausa non sono una
    richiesta d'un fiato: la conferma suona e la richiesta vera arriva dopo, intera."""
    f = FintiParlano([b"A"], durata=3)
    f.ascolto(_blocchi(PAROLA, (VOCE, 3), (SILENZIO, 12), (VOCE, 10), (SILENZIO, 20)),
              finestra_s=0, subito_s=0.6, conferma=lambda: b"SI").gira()
    assert f.riprodotti == [b"SI", b"A"] and len(f.inviati) == 1
    assert _campioni(f.inviati[0]) == (10 + a.blocchi_per(0.8)) * a.BLOCCO


def test_voce_che_parte_allo_scadere_non_finisce_sotto_la_conferma():
    """R-753-2-M1: voce che comincia proprio alla fine della finestra: si legge ancora
    finché non si decide, la conferma non suona sopra la frase e niente va perso."""
    finestra = a.blocchi_per(0.6)
    f = FintiParlano([b"A"], durata=3)
    f.ascolto(_blocchi(PAROLA, (SILENZIO, finestra - 2), (VOCE, 10), (SILENZIO, 20)),
              finestra_s=0, subito_s=0.6, conferma=lambda: b"SI").gira()
    assert f.riprodotti == [b"A"] and len(f.inviati) == 1
    assert _campioni(f.inviati[0]) == (finestra - 2 + 10 + a.blocchi_per(0.8)) * a.BLOCCO


def test_coda_lunga_della_parola_poi_pausa_aspetta_la_richiesta():
    """V-1 verifica esterna #368: coda di «…vis» lunga quanto SUBITO_VOCE_S, poi una
    pausa più lunga del silenzio di fine richiesta: si aspetta (fino ad ATTESA_VOCE_S) e
    la richiesta vera arriva intera, non solo la coda."""
    coda = a.blocchi_per(a.SUBITO_VOCE_S)
    f = FintiParlano([b"A"], durata=3)
    f.ascolto(_blocchi(PAROLA, (VOCE, coda), (SILENZIO, 15), (VOCE, 10), (SILENZIO, 20)),
              finestra_s=0, subito_s=0.6, conferma=lambda: b"SI").gira()
    assert len(f.inviati) == 1
    assert _campioni(f.inviati[0]) == (coda + 15 + 10 + a.blocchi_per(0.8)) * a.BLOCCO


def test_solo_la_coda_della_parola_non_si_invia_e_suona_la_conferma(caplog):
    """V-1 verifica esterna #368 (1° e 2° giro): dopo la parola solo un attimo di voce (la
    coda, o una richiesta brevissima come «pausa») e poi silenzio: niente a Whisper, ma
    suona «Sì, signore?» e si ascolta di nuovo; senza altra voce si torna ad aspettare."""
    f = FintiParlano([b"A"], durata=3)
    with caplog.at_level(logging.INFO, logger="gas.ascolto"):
        f.ascolto(_blocchi(PAROLA, (VOCE, a.blocchi_per(a.SUBITO_VOCE_S) + 1),
                           (SILENZIO, 2 * a.blocchi_per(a.ATTESA_VOCE_S) + 20)),
                  finestra_s=0, subito_s=0.6, conferma=lambda: b"SI").gira()
    assert f.inviati == [] and f.riprodotti == [b"SI"]
    assert "chiedo con la conferma" in caplog.text


def test_richiesta_brevissima_poi_ripetuta_dopo_la_conferma():
    """V-1 ve #368 (2° giro): «Hey Jarvis, pausa» troppo breve: suona la conferma e la
    richiesta ripetuta dopo arriva intera."""
    f = FintiParlano([b"A"], durata=3)
    f.ascolto(_blocchi(PAROLA, (VOCE, 6), (SILENZIO, a.blocchi_per(a.ATTESA_VOCE_S) + 5),
                       (VOCE, 10), (SILENZIO, 20)),
              finestra_s=0, subito_s=0.6, conferma=lambda: b"SI").gira()
    assert f.riprodotti == [b"SI", b"A"] and len(f.inviati) == 1
    assert _campioni(f.inviati[0]) == (10 + a.blocchi_per(0.8)) * a.BLOCCO


def test_voce_verso_la_fine_della_tolleranza_conferma_la_richiesta():
    """V-2 ve #368 (2° giro, R-755-1-M1): coda, quasi 5 s di pausa e poi la richiesta:
    i blocchi forti contano anche oltre la tolleranza, la richiesta si invia."""
    coda = a.blocchi_per(a.SUBITO_VOCE_S)
    pausa = a.blocchi_per(a.ATTESA_VOCE_S) - 2
    f = FintiParlano([b"A"], durata=3)
    f.ascolto(_blocchi(PAROLA, (VOCE, coda), (SILENZIO, pausa), (VOCE, 10), (SILENZIO, 20)),
              finestra_s=0, subito_s=0.6, conferma=lambda: b"SI").gira()
    assert f.riprodotti == [b"A"] and len(f.inviati) == 1
    assert _campioni(f.inviati[0]) == (coda + pausa + 10 + a.blocchi_per(0.8)) * a.BLOCCO


def test_coi_seguiti_spenti_l_interruzione_apre_ancora_la_nuova_domanda():
    """R-757-1-M1: con max_turni=1 (default di main) «Hey Jarvis» mentre Gas parla lo ferma
    e la nuova domanda si registra, come con i seguiti accesi."""
    frasi, chiuse = _frasi_chiuse(b"A", b"B")
    f = FintiParlano([frasi, b"C"])
    f.ascolto(_blocchi(PAROLA, *RICHIESTA, (SILENZIO, 3), PAROLA, *RICHIESTA, (SILENZIO, 20)),
              finestra_s=0, max_turni=a.MAX_TURNI_PREDEFINITO).gira()
    assert f.riprodotti == [b"A", b"C"] and chiuse == [True]
    assert len(f.inviati) == 2 and f.bip == ["ok", "ok"]


def test_coi_seguiti_spenti_la_seconda_interruzione_chiude():
    """R-668-1 resta: con max_turni=1 una sola interruzione apre una domanda; la seconda
    ferma Gas e si torna ad aspettare la parola (difesa contro l'eco che si interrompe)."""
    f = FintiParlano([_frasi_chiuse(b"A", b"B")[0], _frasi_chiuse(b"C", b"D")[0], b"E"])
    f.ascolto(_blocchi(PAROLA, *RICHIESTA, (SILENZIO, 3), PAROLA, *RICHIESTA, (SILENZIO, 3),
                       PAROLA, *RICHIESTA, (SILENZIO, 20)),
              finestra_s=0, max_turni=a.MAX_TURNI_PREDEFINITO).gira()
    assert len(f.inviati) == 2 and b"E" not in f.riprodotti


def test_un_picco_isolato_non_interrompe_gas():
    """V-1 bot #371: mentre Gas parla la parola vale solo con blocchi_parola blocchi di fila
    sopra la soglia dell'interruzione: un picco isolato (o due non di fila) non ferma Gas e
    non apre una richiesta; tre di fila sì."""
    frasi, chiuse = _frasi_chiuse(b"A", b"B")
    f = FintiParlano([frasi], durata=10)
    f.ascolto(_blocchi((PAROLA, 3), *RICHIESTA, (SILENZIO, 2), PAROLA, SILENZIO, PAROLA,
                       PAROLA, (SILENZIO, 40)), finestra_s=0, blocchi_parola=3).gira()
    assert f.riprodotti == [b"A", b"B"] and len(f.inviati) == 1
    assert all(r == 0 for _, _, r in f.eventi)   # finite da sole, mai fermate
    frasi, chiuse = _frasi_chiuse(b"A", b"B")
    f = FintiParlano([frasi, b"C"], durata=10)
    f.ascolto(_blocchi((PAROLA, 3), *RICHIESTA, (SILENZIO, 2), (PAROLA, 3), *RICHIESTA,
                       (SILENZIO, 40)), finestra_s=0, blocchi_parola=3).gira()
    assert f.riprodotti == [b"A", b"C"] and len(f.inviati) == 2 and chiuse == [True]


def test_errore_del_rilevatore_mentre_gas_parla_azzera_il_conto():
    """V-1 bot #371: un errore del rilevatore fra due blocchi alti non li rende «di fila»."""
    valori = iter([1.0, 1.0] + [1.0, RuntimeError("x"), 1.0] + [0.0] * 300)
    # i primi due fanno scattare la parola; gli altri cadono sui primi blocchi di A

    def rilevatore(b):
        v = next(valori)
        if isinstance(v, Exception):
            raise v
        return v
    frasi, _ = _frasi_chiuse(b"A", b"B")
    f = FintiParlano([frasi], durata=10)
    a.Ascolto(iter(_blocchi((SILENZIO, 2), (VOCE, 10), (SILENZIO, 200))), rilevatore,
              f.invia, f.riproduci, f.suona, finestra_s=0, blocchi_parola=2,
              dorme=lambda s: None).gira()
    assert f.riprodotti == [b"A", b"B"] and all(r == 0 for _, _, r in f.eventi)


def test_log_dell_attivazione_con_punteggio_e_picchi_scartati(caplog):
    """Misura per tarare (solo numeri): l'attivazione dice il punteggio massimo della corsa
    che ha attivato e quante salite sopra soglia troppo corte sono state scartate prima."""
    valori = iter([0.9, 0.0, 0.8, RuntimeError("x"), 0.99, 0.0, 0.7, 0.85] + [0.0] * 300)

    def rilevatore(b):
        v = next(valori)
        if isinstance(v, Exception):
            raise v
        return v
    f = Finti()
    asc = a.Ascolto(iter(_blocchi((SILENZIO, 8), (VOCE, 10), (SILENZIO, 40))), rilevatore,
                    f.invia, f.riproduci, f.suona, finestra_s=0, soglia=0.7,
                    blocchi_parola=2, dorme=lambda s: None)
    with caplog.at_level(logging.INFO, logger="gas.ascolto"):
        asc.gira()
    # il picco scartato da 0,99 non conta: vale il massimo della corsa che ha attivato
    assert asc.punteggio_parola == 0.85 and len(f.inviati) == 1
    righe = [r for r in caplog.text.splitlines() if "parola di attivazione (" in r]
    assert righe and "punteggio 0.85" in righe[0]
    assert "picchi corti scartati prima: 3" in righe[0]   # 0,9 · 0,8 (poi errore) · 0,99


# ── diagnosi delle attivazioni (scripts/voce/diagnosi_ascolto.py) ──

def _diagnosi():
    import importlib.util
    spec = importlib.util.spec_from_file_location("diagnosi_ascolto",
                                                  VOCE_DIR / "diagnosi_ascolto.py")
    mod = importlib.util.module_from_spec(spec)
    sys.modules[spec.name] = mod   # le dataclass cercano il modulo per nome
    prima, sys.dont_write_bytecode = sys.dont_write_bytecode, True
    try:   # niente __pycache__ in scripts/voce/ (altri test elencano quella cartella)
        spec.loader.exec_module(mod)
    finally:
        sys.dont_write_bytecode = prima
    return mod


_LOG_ESEMPIO = """\
2026-11-10 23:01:00,100 INFO ascolto pronto: parola «hey_jarvis», server http://x
2026-11-10 23:02:00,000 INFO parola di attivazione (punteggio 0.93, picchi corti scartati prima: 2)
2026-11-10 23:02:03,000 INFO richiesta registrata (2.4 s, voce 1.6 s, volume medio 3.0× e max 9.0× la soglia), invio
2026-11-10 23:02:09,000 INFO torno ad aspettare la parola di attivazione
2026-11-10 23:10:00,000 INFO parola di attivazione (punteggio 0.71, picchi corti scartati prima: 0)
2026-11-10 23:10:07,000 INFO torno ad aspettare la parola di attivazione
riga rotta senza data
2026-11-11 00:05:00,000 INFO parola di attivazione
2026-11-11 00:05:02,000 INFO richiesta registrata (1.1 s), invio
2026-11-11 00:05:02,500 INFO richiesta registrata (1.0 s, voce 0.3 s, volume medio 1.2× e max 2.0× la soglia), invio (di seguito)
2026-11-11 00:05:03,000 INFO interrotto: parola di attivazione mentre Gas parlava
2026-11-11 00:05:09,000 INFO torno ad aspettare la parola di attivazione
"""


def test_diagnosi_raggruppa_le_attivazioni_e_dice_l_esito():
    d = _diagnosi()
    att = d.leggi(_LOG_ESEMPIO.splitlines(True))
    assert [x.esito() for x in att] == ["richiesta inviata", "nessuna richiesta",
                                        "richiesta inviata (1 di seguito, 1 interruzioni)"]
    assert att[0].punteggio == 0.93 and att[0].picchi_scartati == 2 and att[0].voce_s == [1.6]
    assert att[2].punteggio is None   # righe del formato vecchio: niente punteggio
    testo = d.riassunto(att, giorni=2, ultime=10, oggi=date(2026, 11, 11))
    assert ("2026-11-10: 2 attivazioni — 1 con richiesta (di cui 0 sospette), 1 senza "
            "richiesta (probabili false); picchi corti scartati: 2") in testo
    # due punteggi: la mediana è la media dei due
    assert "punteggio della parola: min 0.71, mediana 0.82, max 0.93" in testo
    assert "23:10:00  punteggio 0.71  voce —  → nessuna richiesta" in testo


def test_diagnosi_richiesta_cortissima_e_sospetta():
    d = _diagnosi()
    att = d.leggi(["2026-11-11 01:00:00,0 INFO parola di attivazione (punteggio 0.80, "
                   "picchi corti scartati prima: 0)\n",
                   "2026-11-11 01:00:02,0 INFO richiesta registrata (1.1 s, voce 0.3 s, "
                   "volume medio 1.1× e max 1.5× la soglia), invio\n"])
    assert att[0].esito() == "richiesta sospetta (voce 0.3 s)"


def test_diagnosi_da_riga_di_comando(tmp_path, capsys):
    d = _diagnosi()
    log_ = tmp_path / "ascolto.log"
    log_.write_text(_LOG_ESEMPIO, encoding="utf-8")
    assert d.main(["--log", str(log_), "--giorni", "3650", "--ultime", "1"]) == 0
    out = capsys.readouterr().out
    assert "Ultime 1:" in out and "2026-11-11 00:05:00" in out
    assert "2026-11-10 23:02:00" not in out
    assert d.main(["--log", str(log_), "--giorni", "3650", "--ultime", "0"]) == 0
    out = capsys.readouterr().out   # R-761-1-M1: «--ultime 0» non elenca niente
    assert "Ultime 0:" in out and "punteggio 0.93  voce" not in out
    assert d.main(["--log", str(tmp_path / "manca.log")]) == 1


def test_diagnosi_riconosce_le_righe_scritte_dall_ascolto(caplog):
    """Il formato del log dell'ascolto e quello che legge la diagnosi restano allineati."""
    d = _diagnosi()
    f = Finti()
    with caplog.at_level(logging.INFO, logger="gas.ascolto"):
        f.ascolto(_blocchi(PAROLA, (VOCE, 10), (SILENZIO, 30)), finestra_s=0).gira()
    righe = ["2026-11-11 02:00:00,000 INFO %s\n" % r.getMessage() for r in caplog.records]
    att = d.leggi(righe)
    assert len(att) == 1 and att[0].punteggio == 1.0 and att[0].voce_s == [0.8]
    assert att[0].esito() == "richiesta inviata"



def test_main_scrive_le_regolazioni_in_uso(monkeypatch, tmp_path, caplog):
    """V-1 bot #371: all'avvio il log dice i valori in uso; coi predefiniti nessun avviso."""
    with caplog.at_level(logging.INFO, logger="gas.ascolto"):
        _main_finto(monkeypatch, tmp_path, {})
    assert ("regolazioni in uso: soglia 0.70, blocchi di fila 1, turni 1, finestra 10 s, "
            "interruzione 0.80 su 3 blocchi, voce 200") in caplog.text
    assert "più facile dei predefiniti" not in caplog.text


def test_main_avvisa_se_il_env_rende_la_parola_piu_facile(monkeypatch, tmp_path, caplog):
    """V-1 bot #371: una GAS_ASCOLTO_SOGLIA=0.6 rimasta nel .env del Mac annulla la soglia
    0,7: l'avvio lo dice chiaramente (anche per blocchi e turni)."""
    with caplog.at_level(logging.INFO, logger="gas.ascolto"):
        k = _main_finto(monkeypatch, tmp_path, {"GAS_ASCOLTO_SOGLIA": "0.6",
                                                "GAS_ASCOLTO_BLOCCHI_PAROLA": "2",
                                                "GAS_VOICE_MAX_TURNI": "3",
                                                "GAS_ASCOLTO_BLOCCHI_INTERRUZIONE": "1",
                                                "GAS_ASCOLTO_INTERRUZIONE": "0"})
    assert k.get("soglia") == 0.6 and k.get("max_turni") == 3
    avvisi = [r.getMessage() for r in caplog.records if r.levelno == logging.WARNING
              and "più facile dei predefiniti" in r.getMessage()]
    assert len(avvisi) == 1
    for pezzo in ("GAS_ASCOLTO_SOGLIA=0.6 (predefinito 0.7)",
                  "GAS_VOICE_MAX_TURNI=3 (predefinito 1)",
                  "GAS_ASCOLTO_BLOCCHI_INTERRUZIONE=1 (predefinito 3)"):
        assert pezzo in avvisi[0]
    # 2 blocchi di fila sono PIÙ severi del predefinito (1): niente avviso per i blocchi
    assert "GAS_ASCOLTO_BLOCCHI_PAROLA" not in avvisi[0]
    assert "interruzione spenta" in caplog.text


def test_avviso_blocchi_interruzione_col_filtro_confronta_con_1(monkeypatch, tmp_path, caplog):
    """R-816-1 / V-2 bot #400: col filtro della voce il predefinito dei blocchi
    d'interruzione è 1: =1 nel .env non è «più facile» (nessun avviso), e il confronto non
    torna mai a 3."""
    _verificatore(tmp_path)
    with caplog.at_level(logging.INFO, logger="gas.ascolto"):
        k = _main_finto(monkeypatch, tmp_path, {"GAS_ASCOLTO_BLOCCHI_INTERRUZIONE": "1"},
                        rilevatore=_rilevatore_registrato([]))
    assert "verifica della voce: attiva" in caplog.text
    assert k.get("blocchi_interruzione") == 1
    assert "GAS_ASCOLTO_BLOCCHI_INTERRUZIONE" not in caplog.text

# ── «parola quasi sentita» (sera dell'11/11: chiamate vere scartate senza traccia) ──

def _ascolto_quasi(valori, soglia=0.7, blocchi_parola=3, n_blocchi=None):
    it = iter(list(valori) + [0.0] * 400)
    f = Finti()
    n = n_blocchi or (len(valori) + 20)
    asc = a.Ascolto(iter(_blocchi((SILENZIO, n))), lambda b: next(it), f.invia,
                    f.riproduci, f.suona, finestra_s=0, soglia=soglia,
                    blocchi_parola=blocchi_parola, dorme=lambda s: None)
    return asc, f


def _righe_quasi(caplog):
    return [r for r in caplog.text.splitlines() if "parola quasi sentita" in r]


def test_quasi_sentita_scritta_con_i_numeri_quando_non_attiva(caplog):
    # 0,5 · 0,65 · 0,4 sotto la soglia 0,7, poi una salita sopra soglia di 2 blocchi (servono 3)
    asc, f = _ascolto_quasi([0.0, 0.5, 0.65, 0.4, 0.0, 0.0, 0.9, 0.95, 0.1, 0.0])
    with caplog.at_level(logging.INFO, logger="gas.ascolto"):
        assert asc.aspetta_parola() is False   # fine flusso, nessuna attivazione
    righe = _righe_quasi(caplog)
    assert len(righe) == 1   # la seconda salita cade entro 5 s: taciuta
    assert "punteggio max 0.65, 3 blocchi da 0.30 in su" in righe[0]
    assert "soglia 0.70 per 3 blocchi; altre taciute: 0" in righe[0]
    assert asc._quasi_taciuti == 1 and f.inviati == []
    assert asc._quasi_taciuti_max == 0.95   # il punteggio della salita taciuta non si perde


def test_quasi_sentita_dopo_la_pausa_conta_le_taciute(caplog):
    pausa = a.blocchi_per(a.QUASI_PAUSA_S)
    valori = [0.5, 0.0, 0.6, 0.0] + [0.0] * pausa + [0.55, 0.0]
    asc, _ = _ascolto_quasi(valori)
    with caplog.at_level(logging.INFO, logger="gas.ascolto"):
        asc.aspetta_parola()
    righe = _righe_quasi(caplog)
    assert len(righe) == 2
    assert "punteggio max 0.50" in righe[0] and "altre taciute: 0" in righe[0]
    assert "punteggio max 0.55" in righe[1] and "altre taciute: 1, max 0.60" in righe[1]


def test_quasi_sentita_non_scritta_se_la_salita_attiva(caplog):
    asc, _ = _ascolto_quasi([0.4, 0.8, 0.85, 0.9, 0.0])
    with caplog.at_level(logging.INFO, logger="gas.ascolto"):
        assert asc.aspetta_parola() is True
    assert _righe_quasi(caplog) == [] and asc.punteggio_parola == 0.9


def test_quasi_sentita_spenta_con_soglia_bassa(caplog):
    # soglia della parola sotto SOGLIA_QUASI (test/regolazioni estreme): niente righe
    # salita da 0,30 in su che non attiva (servono 5 blocchi): senza la guardia si scriverebbe
    asc, _ = _ascolto_quasi([0.35, 0.4, 0.0], soglia=0.3, blocchi_parola=5)
    with caplog.at_level(logging.INFO, logger="gas.ascolto"):
        asc.aspetta_parola()
    assert _righe_quasi(caplog) == []


def test_quasi_sentita_azzerata_da_un_errore_del_rilevatore(caplog):
    valori = iter([0.5, RuntimeError("x"), 0.0] + [0.0] * 50)

    def rilevatore(b):
        v = next(valori)
        if isinstance(v, Exception):
            raise v
        return v
    f = Finti()
    asc = a.Ascolto(iter(_blocchi((SILENZIO, 30))), rilevatore, f.invia, f.riproduci,
                    f.suona, finestra_s=0, soglia=0.7, blocchi_parola=3,
                    dorme=lambda s: None)
    with caplog.at_level(logging.INFO, logger="gas.ascolto"):
        asc.aspetta_parola()
    assert _righe_quasi(caplog) == []   # la salita interrotta dall'errore non si scrive


def test_diagnosi_legge_le_quasi_sentite(tmp_path, capsys):
    d = _diagnosi()
    log_ = (_LOG_ESEMPIO
            + "2026-11-11 00:06:00,000 INFO parola quasi sentita (punteggio max 0.62, 2 "
              "blocchi da 0.30 in su, soglia 0.70 per 3 blocchi; altre taciute: 0)\n"
            + "2026-11-11 00:07:00,000 INFO parola quasi sentita (punteggio max 0.81, 2 "
              "blocchi da 0.30 in su, soglia 0.70 per 3 blocchi; altre taciute: 4, max 0.92)\n")
    q = d.leggi_quasi(log_.splitlines(True))
    assert [(x.punteggio, x.blocchi, x.taciute, x.taciute_max) for x in q] == [
        (0.62, 2, 0, None), (0.81, 2, 4, 0.92)]
    # le quasi sentite non diventano attivazioni
    assert len(d.leggi(log_.splitlines(True))) == 3
    f = tmp_path / "ascolto.log"
    f.write_text(log_, encoding="utf-8")
    assert d.main(["--log", str(f), "--giorni", "3650"]) == 0
    out = capsys.readouterr().out
    assert "2026-11-11: 2 (più 4 taciute dal limite del log)" in out
    assert "00:07:00  punteggio max 0.81  2 blocchi  (+4 taciute prima, max 0.92)" in out


def test_quasi_sentita_dice_i_blocchi_di_fila_sopra_soglia(caplog):
    # bot #377 V-1: 2 blocchi sopra soglia ma ne servono 3 → «2 di fila sopra soglia»
    asc, _ = _ascolto_quasi([0.0, 0.8, 0.9, 0.4, 0.0], soglia=0.7, blocchi_parola=3)
    with caplog.at_level(logging.INFO, logger="gas.ascolto"):
        asc.aspetta_parola()
    righe = _righe_quasi(caplog)
    assert len(righe) == 1 and "3 blocchi da 0.30 in su, 2 di fila sopra soglia" in righe[0]
    # salita mai arrivata alla soglia → 0 di fila: è la soglia a fermarla
    asc, _ = _ascolto_quasi([0.0, 0.5, 0.6, 0.0], soglia=0.7, blocchi_parola=1)
    caplog.clear()
    with caplog.at_level(logging.INFO, logger="gas.ascolto"):
        asc.aspetta_parola()
    assert "0 di fila sopra soglia" in _righe_quasi(caplog)[0]


def test_parola_su_un_blocco_scatta_col_picco_corto_della_pronuncia_italiana():
    # misura del 12/11: il picco di «Hey Jarvis» detto all'italiana dura 1-2 blocchi;
    # coi predefiniti (0,7 e 1 blocco) un picco di un solo blocco a 0,91 attiva
    assert a.BLOCCHI_PAROLA_PREDEFINITO == 1 and a.SOGLIA_PREDEFINITA == 0.7
    asc, _ = _ascolto_quasi([0.0, 0.4, 0.91, 0.3, 0.0], soglia=a.SOGLIA_PREDEFINITA,
                            blocchi_parola=a.BLOCCHI_PAROLA_PREDEFINITO)
    assert asc.aspetta_parola() is True and asc.punteggio_parola == 0.91


def test_diagnosi_legge_le_quasi_con_i_blocchi_sopra_soglia():
    d = _diagnosi()
    righe = ["2026-11-12 01:00:00,000 INFO parola quasi sentita (punteggio max 0.90, 3 blocchi "
             "da 0.30 in su, 2 di fila sopra soglia, soglia 0.70 per 3 blocchi; altre "
             "taciute: 1, max 0.95)\n",
             "2026-11-12 01:01:00,000 INFO parola quasi sentita (punteggio max 0.62, 2 blocchi "
             "da 0.30 in su, soglia 0.70 per 3 blocchi; altre taciute: 0)\n"]
    q = d.leggi_quasi(righe)
    assert [(x.punteggio, x.blocchi, x.sopra, x.taciute, x.taciute_max) for x in q] == [
        (0.90, 3, 2, 1, 0.95), (0.62, 2, None, 0, None)]
    testo = d.riassunto_quasi(q, giorni=1, ultime=5, oggi=date(2026, 11, 12))
    assert "01:00:00  punteggio max 0.90  3 blocchi  2 di fila sopra soglia" in testo


# ── taratura della parola (scripts/voce/taratura_parola.py) ──

def _taratura():
    import importlib.util
    spec = importlib.util.spec_from_file_location("taratura_parola",
                                                  VOCE_DIR / "taratura_parola.py")
    mod = importlib.util.module_from_spec(spec)
    sys.modules[spec.name] = mod
    prima, sys.dont_write_bytecode = sys.dont_write_bytecode, True
    try:
        spec.loader.exec_module(mod)
    finally:
        sys.dont_write_bytecode = prima
    return mod


def test_taratura_trova_le_salite_e_i_blocchi_di_fila():
    t = _taratura()
    pausa = [0.0] * t.PAUSA_BLOCCHI
    s = list(t.salite([0.0, 0.4, 0.75, 0.85, 0.55] + pausa + [0.92, 0.2] + pausa + [0.5]))
    assert len(s) == 3
    assert s[0].massimo == 0.85 and s[0].blocchi == 4
    assert s[0].di_fila == {0.5: 3, 0.6: 2, 0.7: 2, 0.8: 1}
    assert s[1].di_fila == {0.5: 1, 0.6: 1, 0.7: 1, 0.8: 1} and s[1].inizio_s == 0.8
    assert s[2].massimo == 0.5 and s[2].di_fila[0.5] == 1   # salita ancora aperta a fine flusso


def test_taratura_unisce_le_salite_della_stessa_parola():
    # prova col modello vero: un «Hey Jarvis» può dare 0,57 e poi 0,93 staccati da 2 blocchi
    t = _taratura()
    s = list(t.salite([0.0, 0.57, 0.1, 0.2, 0.93, 0.0] + [0.0] * t.PAUSA_BLOCCHI))
    assert len(s) == 1 and s[0].massimo == 0.93 and s[0].blocchi == 2
    # le corse di fila non attraversano la pausa
    assert s[0].di_fila[0.5] == 1


def test_taratura_consiglia_la_regolazione_piu_severa_che_le_prende_tutte():
    t = _taratura()
    s = list(t.salite([0.0, 0.9, 0.95] + [0.0] * t.PAUSA_BLOCCHI + [0.85, 0.0]))
    righe = t.consiglio(s, attese=2)
    assert any("GAS_ASCOLTO_SOGLIA=0.8 e GAS_ASCOLTO_BLOCCHI_PAROLA=1" in r for r in righe)
    assert not any("Attenzione" in r for r in righe)
    # chiamate attese 3, salite 2: lo dice
    assert any("2 salite su 3 chiamate attese" in r for r in t.consiglio(s, attese=3))
    # nessuna salita: niente consiglio
    assert "Nessuna salita" in t.consiglio([], attese=3)[0]
    # V-1 bot #422: il consiglio su GAS_ASCOLTO_SOGLIA ricorda la marca del modello; quello
    # per la verifica no (GAS_ASCOLTO_SOGLIA_VERIFICA non ha marca)
    assert any("GAS_ASCOLTO_SOGLIA_PER" in r for r in righe)
    assert not any("GAS_ASCOLTO_SOGLIA_PER" in r for r in t.consiglio(s, attese=2,
                                                                       verifica=True))


def test_taratura_consiglia_0_7_quando_una_chiamata_sta_sopra_per_un_solo_blocco():
    t = _taratura()
    p = [0.0] * t.PAUSA_BLOCCHI
    s = list(t.salite([0.0, 0.95, 0.95] + p + [0.75, 0.0]))   # la seconda: 1 blocco a 0,75
    righe = t.consiglio(s, attese=0)
    assert any("GAS_ASCOLTO_SOGLIA=0.7 e GAS_ASCOLTO_BLOCCHI_PAROLA=1" in r for r in righe)
    s = list(t.salite([0.0, 0.95, 0.4, 0.95] + p + [0.75, 0.0]))   # 1 blocco ciascuna
    assert any("GAS_ASCOLTO_SOGLIA=0.7" in r for r in t.consiglio(s, attese=0))


def test_taratura_salite_deboli_fuori_dal_consiglio_e_avvisi():
    # R-795-1: un rumore a 0,45 non trascina il consiglio; uno a 0,55 sì, ma con l'avviso
    t = _taratura()
    p = [0.0] * t.PAUSA_BLOCCHI
    s = list(t.salite([0.0, 0.45] + p + [0.9, 0.0]))
    righe = t.consiglio(s, attese=0)
    assert any("1 salita sotto 0.5" in r for r in righe)
    assert any("GAS_ASCOLTO_SOGLIA=0.8" in r for r in righe)
    s = list(t.salite([0.0, 0.55] + p + [0.9, 0.0]))
    righe = t.consiglio(s, attese=1)
    assert any("GAS_ASCOLTO_SOGLIA=0.5" in r for r in righe)
    assert any("più permissiva del predefinito 0.7" in r for r in righe)
    assert any("2 salite ma 1 chiamate attese" in r for r in righe)
    # solo salite deboli: nessun consiglio
    s = list(t.salite([0.0, 0.4, 0.0]))
    assert "Nessuna chiamata abbastanza forte" in t.consiglio(s, attese=0)[-1]


def test_taratura_da_riga_di_comando_con_sorgente_finta(capsys):
    t = _taratura()
    chiuso = []

    def sorgente(secondi, modello):
        assert secondi == 5.0 and modello == "hey_jarvis"
        return iter([0.0, 0.9] + [0.0] * 6 + [0.88, 0.0]), lambda: chiuso.append(1)
    assert t.main(["--secondi", "5", "--chiamate", "2"], sorgente=sorgente) == 0
    out = capsys.readouterr().out
    assert " 1) a " in out and " 2) a " in out and "GAS_ASCOLTO_SOGLIA=0.8" in out
    assert chiuso == [1]


def test_taratura_microfono_non_pronto(capsys):
    t = _taratura()

    def rotta(secondi, modello):
        raise OSError("niente microfono")
    assert t.main([], sorgente=rotta) == 1
    assert "microfono o modello non pronti (OSError)" in capsys.readouterr().err


def test_taratura_soglia_predefinita_uguale_all_ascolto_e_avviso_sotto_0_7():
    # R-796-2: la copia nello script resta uguale al predefinito dell'ascolto
    t = _taratura()
    assert t.SOGLIA_PREDEFINITA == a.SOGLIA_PREDEFINITA
    # R-796-1/R-797-1: consiglio sotto 0,7 → avviso esplicito
    p = [0.0] * t.PAUSA_BLOCCHI
    s = list(t.salite([0.0, 0.55] + p + [0.58] + p + [0.65] + p + [0.95, 0.0]))
    righe = t.consiglio(s, attese=0)
    assert any("GAS_ASCOLTO_SOGLIA=0.5" in r and "prende tutte le chiamate" in r for r in righe)
    assert any("più permissiva del predefinito 0.7" in r for r in righe)


def test_interruzione_resta_su_tre_blocchi_anche_con_la_parola_su_uno():
    # bot #378 V-1: un picco isolato della voce di Gas (eco) non lo interrompe
    f = Finti()
    asc = a.Ascolto(iter(()), lambda b: 0.0, f.invia, f.riproduci, f.suona,
                    blocchi_parola=1, blocchi_interruzione=3, soglia_interruzione=0.8)
    assert asc.blocchi_parola == 1 and asc.blocchi_interruzione == 3
    # senza il parametro vale quello della parola (default dei test)
    b = a.Ascolto(iter(()), lambda b: 0.0, f.invia, f.riproduci, f.suona, blocchi_parola=2)
    assert b.blocchi_interruzione == 2



# ── verifica della voce (passo 1 di reports/proposta_verifica_parlante.md, 17/11) ──

def _verificatore(radice, persone=("operatore",), modo=0o600, modello="hey_jarvis"):
    """Un file del verificatore finto (mai caricato davvero: il rilevatore è finto)."""
    d = radice / ".gas_voce" / "verifica"
    d.mkdir(parents=True, exist_ok=True)
    d.chmod(0o700)
    p = d / ("%s_verifier.pkl" % modello)
    p.write_bytes(b"non un vero pickle")
    p.chmod(modo)
    p.with_suffix(".json").write_text(json.dumps({"persone": list(persone)}),
                                      encoding="utf-8")
    return p


def _pulisci_verifica(monkeypatch):
    for k in ("GAS_ASCOLTO_VERIFICA", "GAS_ASCOLTO_SOGLIA_VERIFICA", "GAS_ASCOLTO_SOGLIA_BASE"):
        monkeypatch.delenv(k, raising=False)


def test_verifica_assente_spenta_attiva(monkeypatch, tmp_path):
    _pulisci_verifica(monkeypatch)
    v = a.verifica_della_voce("hey_jarvis", tmp_path)
    assert v.stato == "assente" and not v.attiva and v.descrivi() == "assente"
    p = _verificatore(tmp_path, persone=("operatore", "giulia"))
    v = a.verifica_della_voce("hey_jarvis", tmp_path)
    assert v.attiva and v.percorso == p and v.persone == 2
    assert v.soglia_base == a.SOGLIA_BASE_PREDEFINITA == 0.25
    assert v.descrivi() == "attiva (2 persone, soglia base 0.25)"
    monkeypatch.setenv("GAS_ASCOLTO_SOGLIA_BASE", "0.4")
    assert a.verifica_della_voce("hey_jarvis", tmp_path).soglia_base == 0.4
    monkeypatch.setenv("GAS_ASCOLTO_VERIFICA", "0")
    assert a.verifica_della_voce("hey_jarvis", tmp_path).stato == "spenta"


def test_verifica_solo_dalla_cartella_locale(monkeypatch, tmp_path):
    """Il file si carica con pickle: mai da un percorso preso dall'ambiente (un modello
    con un percorso non ha verifica), mai un file di altri o scrivibile da altri."""
    _pulisci_verifica(monkeypatch)
    _verificatore(tmp_path)
    for modello in ("../hey_jarvis", "/tmp/x.onnx", "Hey Jarvis", ""):
        assert a.percorso_verificatore(modello, tmp_path) is None
        assert a.verifica_della_voce(modello, tmp_path).stato == "assente"
    assert a.percorso_verificatore("hey_jarvis", tmp_path) == (
        tmp_path / ".gas_voce" / "verifica" / "hey_jarvis_verifier.pkl")


def test_avviso_di_ripiego_una_volta_sola(monkeypatch, tmp_path, caplog):
    """R-864-2: due chiamate all'avvio, un avviso solo."""
    monkeypatch.setattr(a, "_modelli_pronti", lambda: {"hey_jarvis"})
    monkeypatch.setattr(a, "_AVVISI_DATI", set())
    with caplog.at_level(logging.WARNING, logger="gas.ascolto"):
        a.modello_della_parola("ehi_jarvis_it", tmp_path)
        a.modello_della_parola("ehi_jarvis_it", tmp_path)
    assert caplog.text.count("ehi_jarvis_it.onnx non c'è") == 1


def test_descrivi_modello_dice_il_modello_in_uso(monkeypatch, tmp_path):
    """R-855-1: il log di avvio dice se il modello viene dal file o è un ripiego."""
    monkeypatch.setattr(a, "_modelli_pronti", lambda: {"hey_jarvis"})
    d_ = lambda m: a.descrivi_modello(m, a.modello_della_parola(m, tmp_path))
    assert d_("hey_jarvis") == "hey_jarvis"
    assert "ripiego" in d_("ehi_jarvis_it")
    d = tmp_path / ".gas_voce" / "modelli"
    d.mkdir(parents=True, mode=0o700)
    os.chmod(tmp_path / ".gas_voce", 0o700)
    f = d / "ehi_jarvis_it.onnx"
    f.write_bytes(b"onnx")
    os.chmod(f, 0o600)
    assert d_("ehi_jarvis_it") == "ehi_jarvis_it (dal file ehi_jarvis_it.onnx)"


def test_modello_della_parola_da_file_locale(monkeypatch, tmp_path):
    """GAS_ASCOLTO_MODELLO=<nome>: il file .gas_voce/modelli/<nome>.onnx se c'è ed è
    fidato, altrimenti il nome (modello pronto); mai un percorso preso dall'ambiente."""
    vero_modelli_pronti = a._modelli_pronti
    assert a.modello_della_parola("hey_jarvis", tmp_path) == "hey_jarvis"
    # V-4 ve #405: nostro modello senza file → hey_jarvis; modello pronto → il suo nome
    monkeypatch.setattr(a, "_modelli_pronti", lambda: {"hey_jarvis", "alexa"})
    assert a.modello_della_parola("ehi_jarvis_it", tmp_path) == "hey_jarvis"
    assert a.modello_della_parola("alexa", tmp_path) == "alexa"
    d = tmp_path / ".gas_voce" / "modelli"
    d.mkdir(parents=True, mode=0o700)
    os.chmod(tmp_path / ".gas_voce", 0o700)
    f = d / "ehi_jarvis_it.onnx"
    f.write_bytes(b"onnx")
    os.chmod(f, 0o600)
    assert a.modello_della_parola("ehi_jarvis_it", tmp_path) == str(f)
    # V-1 bot su 0d433dfc: un nostro file col nome di un modello pronto resta la prima scelta
    g = d / "hey_jarvis.onnx"
    g.write_bytes(b"onnx")
    os.chmod(g, 0o600)
    monkeypatch.setattr(a, "_modelli_pronti", lambda: {"hey_jarvis"})
    assert a.modello_della_parola("hey_jarvis", tmp_path) == str(g)
    g.unlink()
    # V-1 bot #407 / R-866-1: un modello pronto col nome esatto (anche il nome del file con
    # la versione) passa com'è. Nomi e percorsi come quelli veri di openwakeword 0.6.0.
    import types
    finto = types.ModuleType("openwakeword")
    finto.MODELS = {"alexa": {}, "hey_jarvis": {}}
    finto.get_pretrained_model_paths = lambda fw="tflite": [
        "/x/openwakeword/resources/models/alexa_v0.1.onnx",
        "/x/openwakeword/resources/models/hey_jarvis_v0.1.onnx"]
    monkeypatch.setitem(sys.modules, "openwakeword", finto)
    assert vero_modelli_pronti() == {"alexa", "hey_jarvis", "alexa_v0.1", "hey_jarvis_v0.1"}
    monkeypatch.setattr(a, "_modelli_pronti", vero_modelli_pronti)
    assert a.modello_della_parola("alexa_v0.1", tmp_path) == "alexa_v0.1"
    monkeypatch.setattr(a, "_modelli_pronti", lambda: {"hey_jarvis"})
    # V-1 bot #405: un nome non semplice non arriva mai a openWakeWord
    for modello in ("../ehi_jarvis_it", "/tmp/x.onnx", "Ehi Jarvis", ""):
        assert a.modello_della_parola(modello, tmp_path) == "hey_jarvis"
    os.chmod(f, 0o666)   # scrivibile da altri: non si carica, si ripiega su hey_jarvis
    assert a.modello_della_parola("ehi_jarvis_it", tmp_path) == "hey_jarvis"


def _modello_italiano_su_file(radice):
    d = radice / ".gas_voce" / "modelli"
    d.mkdir(parents=True, mode=0o700, exist_ok=True)
    os.chmod(radice / ".gas_voce", 0o700)
    f = d / "ehi_jarvis_it.onnx"
    f.write_bytes(b"onnx")
    os.chmod(f, 0o600)
    return f


def test_descrivi_modello_nome_chiesto_con_controlli(monkeypatch, tmp_path, caplog):
    """R-ve407-3 / V-1 bot su f8f1f66b: nel log «ascolto pronto» il nome chiesto esce con
    %r e al massimo 60 caratteri, come nell'avviso di ripiego: mai controlli grezzi."""
    strano = "ehi\x1b[2j\r" + "x" * 200
    d = a.descrivi_modello(strano, "hey_jarvis")
    assert "\x1b" not in d and "\r" not in d and "ripiego" in d
    assert repr(strano[:60]) in d and "x" * 61 not in d
    monkeypatch.setattr(a, "_modelli_pronti", lambda: {"hey_jarvis"})
    monkeypatch.setattr(a, "_AVVISI_DATI", set())
    with caplog.at_level(logging.INFO, logger="gas.ascolto"):
        _main_finto(monkeypatch, tmp_path, {"GAS_ASCOLTO_MODELLO": strano})
    pronto = [r.getMessage() for r in caplog.records if "ascolto pronto" in r.getMessage()]
    assert len(pronto) == 1 and "\x1b" not in pronto[0] and "x" * 61 not in pronto[0]
    assert "\x1b" not in caplog.text


@pytest.mark.parametrize("modello", ["ehi_jarvis_it", "../ehi_jarvis_it"])
def test_main_ripiego_usa_il_filtro_di_hey_jarvis(monkeypatch, tmp_path, caplog, modello):
    """V-1 bot su f66ab867: col ripiego (file che manca, nome non semplice) la verifica
    della voce è quella di hey_jarvis, se c'è: il filtro dell'operatore resta acceso."""
    p = _verificatore(tmp_path)
    monkeypatch.setattr(a, "_modelli_pronti", lambda: {"hey_jarvis"})
    monkeypatch.setattr(a, "_AVVISI_DATI", set())
    visti = []

    def ril(m, **k):
        visti.append((m, k))
        return (lambda b: 0.0), (lambda: None)
    with caplog.at_level(logging.INFO, logger="gas.ascolto"):
        k = _main_finto(monkeypatch, tmp_path, {"GAS_ASCOLTO_MODELLO": modello},
                        rilevatore=ril)
    assert visti == [("hey_jarvis", {"verificatore": p, "soglia_base": 0.25,
                                     "fasi": a.FASI_PREDEFINITE})]
    assert k.get("soglia") == a.SOGLIA_VERIFICA_PREDEFINITA
    assert "verifica della voce: attiva (1 persona" in caplog.text
    assert "ripiego" in caplog.text


@pytest.mark.parametrize("ambiente,col_file,attesa", [
    # installa.sh: soglia 0.5 con la marca del modello italiano
    ({"GAS_ASCOLTO_MODELLO": "ehi_jarvis_it", "GAS_ASCOLTO_SOGLIA": "0.5",
      "GAS_ASCOLTO_SOGLIA_PER": "ehi_jarvis_it"}, True, 0.5),
    # R-405-1: file che manca → ripiego su hey_jarvis con la sua soglia predefinita
    ({"GAS_ASCOLTO_MODELLO": "ehi_jarvis_it", "GAS_ASCOLTO_SOGLIA": "0.5",
      "GAS_ASCOLTO_SOGLIA_PER": "ehi_jarvis_it"}, False, 0.7),
    # tornato a hey_jarvis a mano, soglia italiana rimasta: vale la predefinita
    ({"GAS_ASCOLTO_MODELLO": "hey_jarvis", "GAS_ASCOLTO_SOGLIA": "0.5",
      "GAS_ASCOLTO_SOGLIA_PER": " Ehi Jarvis IT "}, False, 0.7),
    # R-888VI-3: la marca si pulisce come il nome del modello
    ({"GAS_ASCOLTO_MODELLO": "ehi_jarvis_it", "GAS_ASCOLTO_SOGLIA": "0.5",
      "GAS_ASCOLTO_SOGLIA_PER": " Ehi Jarvis IT "}, True, 0.5),
    # soglia senza marca: scelta a mano, vale anche nel ripiego
    ({"GAS_ASCOLTO_MODELLO": "ehi_jarvis_it", "GAS_ASCOLTO_SOGLIA": "0.6"}, False, 0.6),
    # soglia marcata per hey_jarvis: vale nel ripiego
    ({"GAS_ASCOLTO_MODELLO": "ehi_jarvis_it", "GAS_ASCOLTO_SOGLIA": "0.65",
      "GAS_ASCOLTO_SOGLIA_PER": "hey_jarvis"}, False, 0.65),
    # marca senza soglia: niente da togliere
    ({"GAS_ASCOLTO_MODELLO": "hey_jarvis", "GAS_ASCOLTO_SOGLIA_PER": "ehi_jarvis_it"},
     False, 0.7),
    # V-1 ve #422: marca sbagliata (refuso) → un altro modello, predefinita con avviso
    ({"GAS_ASCOLTO_MODELLO": "ehi_jarvis_it", "GAS_ASCOLTO_SOGLIA": "0.5",
      "GAS_ASCOLTO_SOGLIA_PER": "ehi_jarvis"}, True, 0.7),
])
def test_main_soglia_marcata_per_il_modello(monkeypatch, tmp_path, caplog, ambiente,
                                           col_file, attesa):
    """R-405-1 / V-1 bot su 05df3ae7: GAS_ASCOLTO_SOGLIA con GAS_ASCOLTO_SOGLIA_PER vale
    solo per quel modello; senza marca è scelta a mano e vale sempre."""
    monkeypatch.setattr(a, "_modelli_pronti", lambda: {"hey_jarvis"})
    monkeypatch.setattr(a, "_AVVISI_DATI", set())
    if col_file:
        _modello_italiano_su_file(tmp_path)
    with caplog.at_level(logging.INFO, logger="gas.ascolto"):
        k = _main_finto(monkeypatch, tmp_path, ambiente)
    assert k.get("soglia") == attesa
    ignorata = "uso la soglia predefinita" in caplog.text
    assert ignorata is (attesa == 0.7 and "GAS_ASCOLTO_SOGLIA" in ambiente)
    # V-1 ve #422 / R-891VI-1: il consiglio «scrivi …» solo per un refuso, col modello in
    # uso; mai per un modello che esiste (ripiego, italiano lasciato a mano)
    refuso = ambiente.get("GAS_ASCOLTO_SOGLIA_PER") == "ehi_jarvis"
    assert ("scrivi GAS_ASCOLTO_SOGLIA_PER=ehi_jarvis_it" in caplog.text) is refuso
    assert ("scrivi GAS_ASCOLTO_SOGLIA_PER" in caplog.text) is refuso


@pytest.mark.parametrize("ambiente,pronti,file_nostro,consiglio", [
    # N-892VI-1: ripiego + refuso: niente consiglio (la soglia è del modello chiesto)
    ({"GAS_ASCOLTO_MODELLO": "ehi_jarvis_it", "GAS_ASCOLTO_SOGLIA_PER": "ehi_jarvis"},
     {"hey_jarvis"}, None, None),
    # N-892VI-3: ripiego di un modello che NON sta nel repo, marca giusta: niente consiglio
    ({"GAS_ASCOLTO_MODELLO": "mio_modello", "GAS_ASCOLTO_SOGLIA_PER": "mio_modello"},
     {"hey_jarvis"}, None, None),
    # marca per un modello pronto: è suo, niente consiglio
    ({"GAS_ASCOLTO_MODELLO": "hey_jarvis", "GAS_ASCOLTO_SOGLIA_PER": "alexa"},
     {"hey_jarvis", "alexa"}, None, None),
    # marca per un nostro file in .gas_voce/modelli: è suo, niente consiglio
    ({"GAS_ASCOLTO_MODELLO": "hey_jarvis", "GAS_ASCOLTO_SOGLIA_PER": "mio_modello"},
     {"hey_jarvis"}, "mio_modello", None),
    # la stessa marca senza il file: refuso, consiglio col modello in uso
    ({"GAS_ASCOLTO_MODELLO": "hey_jarvis", "GAS_ASCOLTO_SOGLIA_PER": "mio_modello"},
     {"hey_jarvis"}, None, "hey_jarvis"),
])
def test_main_consiglio_della_marca_solo_per_un_refuso(monkeypatch, tmp_path, caplog,
                                                       ambiente, pronti, file_nostro,
                                                       consiglio):
    """V-1 ve #422, R-891VI-1, N-892VI-1/3: «scrivi GAS_ASCOLTO_SOGLIA_PER=…» solo se la
    marca non nomina nessun modello che esiste e non si è nel ripiego."""
    monkeypatch.setattr(a, "_modelli_pronti", lambda: set(pronti))
    monkeypatch.setattr(a, "_AVVISI_DATI", set())
    if file_nostro:
        d = tmp_path / ".gas_voce" / "modelli"
        d.mkdir(parents=True, mode=0o700)
        (d / ("%s.onnx" % file_nostro)).write_bytes(b"onnx")
    with caplog.at_level(logging.INFO, logger="gas.ascolto"):
        k = _main_finto(monkeypatch, tmp_path, {"GAS_ASCOLTO_SOGLIA": "0.5", **ambiente})
    assert k.get("soglia") == a.SOGLIA_PREDEFINITA and "uso la soglia predefinita" in caplog.text
    if consiglio:
        assert "scrivi GAS_ASCOLTO_SOGLIA_PER=%s" % consiglio in caplog.text
    else:
        assert "scrivi GAS_ASCOLTO_SOGLIA_PER" not in caplog.text


@pytest.mark.parametrize("soglia", ["abc", "nan", "inf"])
def test_main_soglia_non_numerica_con_marca_senza_avviso_fuorviante(monkeypatch, tmp_path,
                                                                    caplog, soglia):
    """V-2 ve #422: GAS_ASCOLTO_SOGLIA non numerica vale la predefinita, senza «è per …»."""
    monkeypatch.setattr(a, "_modelli_pronti", lambda: {"hey_jarvis"})
    monkeypatch.setattr(a, "_AVVISI_DATI", set())
    with caplog.at_level(logging.INFO, logger="gas.ascolto"):
        k = _main_finto(monkeypatch, tmp_path, {"GAS_ASCOLTO_SOGLIA": soglia,
                                                "GAS_ASCOLTO_SOGLIA_PER": "ehi_jarvis_it"})
    assert k.get("soglia") == a.SOGLIA_PREDEFINITA
    assert "GAS_ASCOLTO_SOGLIA_PER)" not in caplog.text


def test_main_ripiega_se_il_modello_non_si_carica(monkeypatch, tmp_path, caplog):
    """R-867-1: un modello che openWakeWord non carica (modello pronto non scaricato, file
    rotto) fa ripiegare su hey_jarvis, col suo filtro, invece di fermare l'ascolto (§9)."""
    p = _verificatore(tmp_path)
    monkeypatch.setattr(a, "_modelli_pronti", lambda: {"hey_jarvis", "alexa"})
    monkeypatch.setattr(a, "_AVVISI_DATI", set())
    visti = []

    def ril(m, **k):
        visti.append((m, k))
        if m != "hey_jarvis":
            raise ValueError("file del modello assente")
        return (lambda b: 0.0), (lambda: None)
    with caplog.at_level(logging.INFO, logger="gas.ascolto"):
        k = _main_finto(monkeypatch, tmp_path, {"GAS_ASCOLTO_MODELLO": "alexa",
                                                "GAS_ASCOLTO_SOGLIA": "0.5",
                                                "GAS_ASCOLTO_SOGLIA_PER": "alexa"},
                        rilevatore=ril)
    assert [m for m, _ in visti] == ["alexa", "hey_jarvis"]
    assert visti[-1][1] == {"verificatore": p, "soglia_base": 0.25,
                            "fasi": a.FASI_PREDEFINITE}
    assert k.get("soglia") == a.SOGLIA_VERIFICA_PREDEFINITA
    assert "'alexa' non si carica (ValueError): uso hey_jarvis" in caplog.text
    assert "parola «hey_jarvis (chiesto 'alexa', non disponibile: ripiego)»" in caplog.text
    # anche il nostro file rotto ripiega; senza filtro, soglia predefinita (marca italiana)
    caplog.clear()
    p.unlink()
    _modello_italiano_su_file(tmp_path)
    visti.clear()
    with caplog.at_level(logging.INFO, logger="gas.ascolto"):
        k = _main_finto(monkeypatch, tmp_path, {"GAS_ASCOLTO_MODELLO": "ehi_jarvis_it",
                                                "GAS_ASCOLTO_SOGLIA": "0.5",
                                                "GAS_ASCOLTO_SOGLIA_PER": "ehi_jarvis_it"},
                        rilevatore=ril)
    assert [m for m, _ in visti] == ["ehi_jarvis_it", "hey_jarvis"]
    assert k.get("soglia") == a.SOGLIA_PREDEFINITA


@pytest.mark.parametrize("errore,modello", [
    (ValueError("hey_jarvis non scaricato"), "hey_jarvis"),
    (ImportError("manca onnxruntime"), "ehi_jarvis_it"),
])
def test_main_senza_ripiego_possibile_non_parte(monkeypatch, tmp_path, caplog, errore,
                                                modello):
    """Se non si carica nemmeno hey_jarvis, o manca openWakeWord stesso, non c'è niente
    su cui ripiegare: errore chiaro ed exit 1, come prima."""
    monkeypatch.setattr(a, "_GAS_ROOT", tmp_path)
    monkeypatch.setenv("GAS_VOICE_TOKEN", TOKEN)
    monkeypatch.setenv("GAS_ASCOLTO_MODELLO", modello)
    monkeypatch.delenv("GAS_ASCOLTO_VERIFICA", raising=False)
    monkeypatch.setattr(a, "_modelli_pronti", lambda: {"hey_jarvis"})
    _modello_italiano_su_file(tmp_path)
    visti = []

    def ril(m, **k):
        visti.append(m)
        raise errore
    monkeypatch.setattr(a, "rilevatore_openwakeword", ril)
    monkeypatch.setattr(a, "Microfono", lambda: pytest.fail("microfono aperto"))
    with caplog.at_level(logging.INFO, logger="gas.ascolto"):
        assert a.main() == 1
    assert visti == [modello]
    assert "openWakeWord non pronto (%s)" % type(errore).__name__ in caplog.text


def test_verifica_file_non_fidato_non_si_carica(monkeypatch, tmp_path, caplog):
    _pulisci_verifica(monkeypatch)
    p = _verificatore(tmp_path, modo=0o666)
    with caplog.at_level(logging.WARNING, logger="gas.ascolto"):
        v = a.verifica_della_voce("hey_jarvis", tmp_path)
    assert v.stato == "non caricata" and "scrivibile da altri" in v.motivo
    assert "ascolto senza verifica" in caplog.text
    # un collegamento al posto del file: no
    p.unlink()
    vero = tmp_path / "altrove.pkl"
    vero.write_bytes(b"x")
    vero.chmod(0o600)
    p.symlink_to(vero)
    assert a.verifica_della_voce("hey_jarvis", tmp_path).stato == "non caricata"
    # json rovinato: la verifica resta attiva, persone «non note»
    p.unlink()
    _verificatore(tmp_path)
    p.with_suffix(".json").write_text("{rotto", encoding="utf-8")
    v = a.verifica_della_voce("hey_jarvis", tmp_path)
    assert v.attiva and v.persone == 0 and "persone non note" in v.descrivi()


def test_verifica_file_di_un_altro_o_cartella_aperta_non_si_carica(monkeypatch, tmp_path):
    # R-804-1: proprietario diverso → no; cartella «verifica» scrivibile da altri → no
    _pulisci_verifica(monkeypatch)
    p = _verificatore(tmp_path)
    assert a.verifica_della_voce("hey_jarvis", tmp_path).attiva
    mio = os.getuid()
    monkeypatch.setattr(a.os, "getuid", lambda: mio + 1)
    v = a.verifica_della_voce("hey_jarvis", tmp_path)
    assert v.stato == "non caricata" and "non è tuo" in v.motivo
    monkeypatch.undo()
    _pulisci_verifica(monkeypatch)
    p.parent.chmod(0o777)
    try:
        v = a.verifica_della_voce("hey_jarvis", tmp_path)
        assert v.stato == "non caricata" and "verifica scrivibile da altri" in v.motivo
    finally:
        p.parent.chmod(0o700)


def test_verifica_cartella_illeggibile_non_ferma_l_ascolto(monkeypatch, tmp_path, caplog):
    # R-804-2: un errore di permessi sul percorso → «non caricata», mai un'eccezione
    _pulisci_verifica(monkeypatch)
    _verificatore(tmp_path)

    def vietato(self, *a_, **k):
        raise PermissionError(13, "negato")
    monkeypatch.setattr(a.Path, "exists", vietato)
    with caplog.at_level(logging.WARNING, logger="gas.ascolto"):
        v = a.verifica_della_voce("hey_jarvis", tmp_path)
    assert v.stato == "non caricata" and v.motivo == "PermissionError"
    assert "cartella illeggibile" in caplog.text


class _ModelFinto:
    """openwakeword.model.Model finto: registra gli argomenti, punteggio fisso."""
    creati = []
    rompi_verifica = False

    def __init__(self, **k):
        if k.get("custom_verifier_models") and _ModelFinto.rompi_verifica:
            raise ValueError("pickle rotto")
        _ModelFinto.creati.append(k)

    def predict(self, x):
        return {"hey_jarvis": 0.42}

    def reset(self):
        pass


def _openwakeword_finto(monkeypatch, rompi=False):
    import types
    _ModelFinto.creati, _ModelFinto.rompi_verifica = [], rompi
    pacchetto = types.ModuleType("openwakeword")
    modulo = types.ModuleType("openwakeword.model")
    modulo.Model = _ModelFinto
    pacchetto.model = modulo
    np_finto = types.ModuleType("numpy")
    np_finto.int16 = "int16"
    np_finto.asarray = lambda b, dtype=None: b
    monkeypatch.setitem(sys.modules, "openwakeword", pacchetto)
    monkeypatch.setitem(sys.modules, "openwakeword.model", modulo)
    monkeypatch.setitem(sys.modules, "numpy", np_finto)


def test_rilevatore_passa_a_openwakeword_il_file_fidato(monkeypatch, tmp_path):
    """V-3 bot #405: col modello da file fidato Model() riceve il percorso del file."""
    _openwakeword_finto(monkeypatch)
    monkeypatch.setattr(a, "_GAS_ROOT", tmp_path)
    d = tmp_path / ".gas_voce" / "modelli"
    d.mkdir(parents=True, mode=0o700)
    os.chmod(tmp_path / ".gas_voce", 0o700)
    f = d / "ehi_jarvis_it.onnx"
    f.write_bytes(b"onnx")
    os.chmod(f, 0o600)
    a.rilevatore_openwakeword("ehi_jarvis_it")
    assert _ModelFinto.creati == [{"wakeword_models": [str(f)],
                                   "inference_framework": "onnx"}]


def test_rilevatore_carica_il_verificatore(monkeypatch, tmp_path):
    _pulisci_verifica(monkeypatch)
    _openwakeword_finto(monkeypatch)
    p = _verificatore(tmp_path)
    v = a.verifica_della_voce("hey_jarvis", tmp_path)
    punteggio, azzera = a.rilevatore_con_verifica("hey_jarvis", v)
    assert punteggio([0] * a.BLOCCO) == 0.42 and v.attiva
    assert _ModelFinto.creati == [{"wakeword_models": ["hey_jarvis"],
                                   "inference_framework": "onnx",
                                   "custom_verifier_models": {"hey_jarvis": str(p)},
                                   "custom_verifier_threshold": 0.25}]
    # senza verifica: come prima, nessun argomento del verificatore
    _ModelFinto.creati = []
    a.rilevatore_con_verifica("hey_jarvis", a.Verifica("assente"))
    assert _ModelFinto.creati == [{"wakeword_models": ["hey_jarvis"],
                                   "inference_framework": "onnx"}]


def test_rilevatore_verificatore_rotto_continua_senza(monkeypatch, tmp_path, caplog):
    """§9: un file del verificatore che non si carica non ferma l'ascolto."""
    _pulisci_verifica(monkeypatch)
    _openwakeword_finto(monkeypatch, rompi=True)
    _verificatore(tmp_path)
    v = a.verifica_della_voce("hey_jarvis", tmp_path)
    with caplog.at_level(logging.WARNING, logger="gas.ascolto"):
        punteggio, _ = a.rilevatore_con_verifica("hey_jarvis", v)
    assert punteggio([0] * a.BLOCCO) == 0.42
    assert v.stato == "non caricata" and v.motivo == "ValueError"
    assert "file non caricato (ValueError): ascolto senza verifica" in caplog.text
    assert _ModelFinto.creati == [{"wakeword_models": ["hey_jarvis"],
                                   "inference_framework": "onnx"}]


def _rilevatore_registrato(visti):
    def ril(modello, **k):
        visti.append(k)
        return (lambda b: 0.0), (lambda: None)
    return ril


def test_main_con_la_verifica_usa_la_sua_soglia(monkeypatch, tmp_path, caplog):
    p = _verificatore(tmp_path)
    visti = []
    with caplog.at_level(logging.INFO, logger="gas.ascolto"):
        k = _main_finto(monkeypatch, tmp_path, {"GAS_ASCOLTO_SOGLIA": "0.4"},
                        rilevatore=_rilevatore_registrato(visti))
    assert visti == [{"verificatore": p, "soglia_base": 0.25, "fasi": a.FASI_PREDEFINITE}]
    assert a.SOGLIA_VERIFICA_PREDEFINITA == 0.6   # V-1 bot #400: 0,6 con le 4 fasi
    assert k.get("soglia") == a.SOGLIA_VERIFICA_PREDEFINITA   # GAS_ASCOLTO_SOGLIA non conta
    # simulazione 23/11: con la verifica 0,8 su 3 blocchi non scattava quasi mai
    assert k.get("soglia_interruzione") == 0.6 and k.get("blocchi_interruzione") == 1
    assert "verifica della voce: attiva (1 persona, soglia base 0.25)" in caplog.text
    assert ("regolazioni in uso: soglia 0.60, blocchi di fila 1, turni 1, finestra 10 s, "
            "interruzione 0.60 su 1 blocchi, voce 200, verifica della voce attiva "
            "(1 persona, soglia base 0.25)") in caplog.text
    assert "GAS_ASCOLTO_SOGLIA non conta con la verifica della voce attiva" in caplog.text
    assert "più facile dei predefiniti" not in caplog.text


def test_main_soglie_della_verifica_mai_sotto_la_base(monkeypatch, tmp_path, caplog):
    """Sotto la soglia base il punteggio NON è verificato: né la parola né l'interruzione
    possono scattare lì."""
    _verificatore(tmp_path)
    with caplog.at_level(logging.INFO, logger="gas.ascolto"):
        k = _main_finto(monkeypatch, tmp_path, {"GAS_ASCOLTO_SOGLIA_VERIFICA": "0.1",
                                                "GAS_ASCOLTO_SOGLIA_INTERRUZIONE": "0.1",
                                                "GAS_ASCOLTO_SOGLIA_BASE": "0.3"},
                        rilevatore=_rilevatore_registrato([]))
    assert k.get("soglia") == 0.3 and k.get("soglia_interruzione") == 0.3
    assert "GAS_ASCOLTO_SOGLIA_VERIFICA=0.3 (predefinito 0.6)" in caplog.text


def test_main_verifica_rotta_spenta_assente(monkeypatch, tmp_path, caplog):
    _verificatore(tmp_path)

    chiamate = []

    def rotto(modello, **k):
        chiamate.append(dict(k))
        if k.get("verificatore"):
            raise ValueError("pickle rotto")
        return (lambda b: 0.0), (lambda: None)
    with caplog.at_level(logging.INFO, logger="gas.ascolto"):
        k = _main_finto(monkeypatch, tmp_path, {}, rilevatore=rotto)
    assert k.get("soglia") == a.SOGLIA_PREDEFINITA
    # R-819-1: il ripiego senza filtro gira a 1 fase (niente «fasi»), non a 4
    assert chiamate[0].get("fasi") == a.FASI_PREDEFINITE and chiamate[-1] == {}
    assert "verifica della voce: non caricata (ValueError): ascolto senza verifica" in caplog.text
    caplog.clear()
    visti = []
    with caplog.at_level(logging.INFO, logger="gas.ascolto"):
        k = _main_finto(monkeypatch, tmp_path, {"GAS_ASCOLTO_VERIFICA": "0"},
                        rilevatore=_rilevatore_registrato(visti))
    # V-2 bot #400: senza verifica attiva una fase sola (niente «fasi»)
    assert visti == [{}] and k.get("soglia") == a.SOGLIA_PREDEFINITA
    assert "verifica della voce: spenta" in caplog.text
    caplog.clear()
    with caplog.at_level(logging.INFO, logger="gas.ascolto"):
        _main_finto(monkeypatch, tmp_path / "vuota", {})
    assert "verifica della voce: assente" in caplog.text
    assert "voce 200, verifica della voce assente" in caplog.text


def test_leggimi_riporta_le_regolazioni_della_verifica():
    testo = (RADICE / "scripts" / "voce" / "LEGGIMI.md").read_text(encoding="utf-8")
    assert "| `GAS_ASCOLTO_VERIFICA` | 1 |" in testo
    assert f"| `GAS_ASCOLTO_SOGLIA_VERIFICA` | {a.SOGLIA_VERIFICA_PREDEFINITA:g} |" in testo
    assert f"| `GAS_ASCOLTO_SOGLIA_BASE` | {a.SOGLIA_BASE_PREDEFINITA:g} |" in testo
    assert ".venv/bin/python scripts/voce/registra_voce.py --solo-addestra" in testo
    assert "python3 scripts/voce/taratura_parola.py" not in testo


def test_le_registrazioni_della_voce_restano_fuori_da_git():
    righe = (RADICE / ".gitignore").read_text(encoding="utf-8").splitlines()
    assert ".gas_voce/" in [r.strip() for r in righe]
    assert str(a.CARTELLA_VERIFICA).startswith(".gas_voce")


# ── registrazione e addestramento (scripts/voce/registra_voce.py) ──

def _registra():
    import importlib.util
    spec = importlib.util.spec_from_file_location("registra_voce",
                                                  VOCE_DIR / "registra_voce.py")
    mod = importlib.util.module_from_spec(spec)
    sys.modules[spec.name] = mod
    prima, sys.dont_write_bytecode = sys.dont_write_bytecode, True
    try:
        spec.loader.exec_module(mod)
    finally:
        sys.dont_write_bytecode = prima
    return mod


class _MicFinto:
    """Microfono finto: dà i blocchi in fila (VOCE o SILENZIO), conta svuota e chiudi."""

    def __init__(self, sequenza):
        self.sequenza = list(sequenza)
        self.svuotati = 0
        self.chiuso = False

    def blocchi(self):
        while True:
            yield self.sequenza.pop(0) if self.sequenza else VOCE

    def svuota(self):
        self.svuotati += 1

    def chiudi(self):
        self.chiuso = True


def test_registra_salva_i_file_nelle_cartelle_giuste(tmp_path, monkeypatch):
    r = _registra()
    n_clip = a.blocchi_per(r.SEC_CLIP)
    # voce, silenzio (non salvato: si rifà), voce, voce
    mic = _MicFinto([VOCE] * n_clip + [SILENZIO] * n_clip + [VOCE] * n_clip)
    bip, uscita = [], []
    reg = r.Registratore(mic, tmp_path, "operatore", chiedi=lambda s: "",
                         dorme=lambda s: None, bip=bip.append, stampa=uscita.append)
    assert reg.positivi(gruppi=(("vicino", 2, 1.0), ("tre metri", 1, 5.0))) == 3
    base = tmp_path / ".gas_voce" / "verifica"
    pos = sorted((base / "operatore" / "positivi").glob("*.wav"))
    assert len(pos) == 3 and any("non ti ho sentito: rifallo" in u for u in uscita)
    with wave.open(str(pos[0])) as w:
        assert (w.getframerate(), w.getnchannels(), w.getsampwidth()) == (16000, 1, 2)
        assert w.getnframes() == n_clip * a.BLOCCO
    # dato biometrico: file 0600, cartelle 0700 (fino a .gas_voce/verifica)
    assert stat.S_IMODE(pos[0].stat().st_mode) == 0o600
    for d in (base, base / "operatore", base / "operatore" / "positivi"):
        assert stat.S_IMODE(d.stat().st_mode) == 0o700
    assert bip == ["ok"] * 4 and mic.svuotati == 4
    # negativi: parlato e, con «s», la TV. L'ora è ferma: se il secondo scattava fra le due chiamate i
    # file diventavano tre (CI rossa, run 52384647514).
    monkeypatch.setattr(r.time, "strftime", lambda _forma: "20261228-120000")
    assert reg.negativi(1.0, tv=True) == 1   # chiedi="" → niente TV
    reg.chiedi = lambda s: "s"
    assert reg.negativi(1.0, tv=True) == 2
    neg = sorted(p.name for p in (base / "operatore" / "negativi").glob("*.wav"))
    assert len(neg) == 2 and neg[0].startswith("parlato_") and neg[1].startswith("tv_")
    assert len(list((base / "operatore" / "negativi").glob("parlato_*"))) == 1  # stesso secondo


def test_registra_tiene_solo_hey_jarvis_riconosciuti(tmp_path):
    """20/11: rumori forti (lavastoviglie, pentole) erano salvati come «Hey Jarvis».
    Con `misura` una clip sotto la soglia della parola non si salva e si rifà; dopo
    TENTATIVI_PAROLA prove si salta."""
    r = _registra()
    n_clip = a.blocchi_per(r.SEC_CLIP)
    mic = _MicFinto([VOCE] * (n_clip * 10))
    punteggi = iter([0.05, 0.6] + [0.0] * r.TENTATIVI_PAROLA)
    uscita = []
    reg = r.Registratore(mic, tmp_path, "operatore", chiedi=lambda s: "",
                         dorme=lambda s: None, bip=lambda s: None, stampa=uscita.append,
                         misura=lambda blocchi: (next(punteggi), 20), soglia_parola=0.25)
    assert reg.positivi(gruppi=(("vicino", 2, 1.0),)) == 1
    pos = list((tmp_path / ".gas_voce" / "verifica" / "operatore" / "positivi").glob("*.wav"))
    assert len(pos) == 1
    assert any("non ho riconosciuto «Hey Jarvis», punteggio 0.05: rifallo" in u for u in uscita)
    assert any("dopo %d prove la salto" % r.TENTATIVI_PAROLA in u for u in uscita)


def test_registra_da_lontano_ascolta_di_piu_e_taglia_sul_picco(tmp_path, monkeypatch):
    """Dall'altra stanza il bip non si sente: finestra di SEC_CLIP_LONTANO secondi, e si
    tiene la clip di SEC_CLIP secondi che finisce SEC_DOPO_PICCO dopo il picco."""
    r = _registra()
    n_lungo = a.blocchi_per(r.SEC_CLIP_LONTANO)
    mic = _MicFinto([[i] * a.BLOCCO for i in range(1, n_lungo + 1)])
    lunghezze, chieste = [], []
    picco = n_lungo - 10

    def misura(blocchi):
        lunghezze.append(len(blocchi))
        return 0.7, picco

    reg = r.Registratore(mic, tmp_path, "operatore", chiedi=chieste.append,
                         dorme=lambda s: None, bip=lambda s: None, stampa=lambda s: None,
                         misura=misura)
    reg._salva = lambda tipo, nome, blocchi: lunghezze.append(blocchi)
    monkeypatch.setattr(a, "rms", lambda b: 10_000.0)
    assert reg.positivi(gruppi=(("altra stanza", 1, r.ATTESA_LONTANO_S),)) == 1
    assert lunghezze[0] == n_lungo
    tenuti = lunghezze[1]
    fine = picco + 1 + a.blocchi_per(r.SEC_DOPO_PICCO)
    assert len(tenuti) == a.blocchi_per(r.SEC_CLIP)
    assert tenuti[-1][0] == fine            # l'ultimo blocco tenuto: poco dopo il picco
    assert "non senti il bip" in chieste[0]


def test_registra_parola_tagliata_all_inizio_si_rifa(tmp_path):
    """R-810M1-1: un picco nei primi SEC_PICCO_MINIMO secondi vuol dire che la parola è
    cominciata prima della finestra: la clip sarebbe cortissima, si rifà."""
    r = _registra()
    mic = _MicFinto([VOCE] * (a.blocchi_per(r.SEC_CLIP) * 4))
    indici = iter([1, a.blocchi_per(r.SEC_PICCO_MINIMO)])
    uscita, salvate = [], []
    reg = r.Registratore(mic, tmp_path, "operatore", chiedi=lambda s: "",
                         dorme=lambda s: None, bip=lambda s: None, stampa=uscita.append,
                         misura=lambda blocchi: (0.8, next(indici)))
    reg._salva = lambda tipo, nome, blocchi: salvate.append(blocchi)
    assert reg.positivi(gruppi=(("vicino", 1, 1.0),)) == 1
    assert any("tagliato all'inizio" in u for u in uscita)
    assert len(salvate) == 1


def test_registra_microfono_muto_si_ferma_subito(tmp_path):
    """V-1 bot #390: un microfono che dà solo silenzio (permesso negato senza errore)
    ferma la registrazione dopo TENTATIVI_PAROLA bip, non dopo 15 × 3."""
    r = _registra()
    mic = _MicFinto([])
    bip = []

    def blocchi():
        while True:
            yield SILENZIO
    mic.blocchi = blocchi
    reg = r.Registratore(mic, tmp_path, "operatore", chiedi=lambda s: "",
                         dorme=lambda s: None, bip=bip.append, stampa=lambda s: None)
    with pytest.raises(r.Errore, match="permesso"):
        reg.positivi()
    assert len(bip) == r.TENTATIVI_PAROLA


def test_registra_silenzio_dopo_un_suono_non_ferma(tmp_path):
    """Una volta sentito un suono il microfono è vivo: le prove mute dopo (es. dall'altra
    stanza) si saltano senza fermare la registrazione."""
    r = _registra()
    n_clip = a.blocchi_per(r.SEC_CLIP)
    mic = _MicFinto([])
    sequenza = iter([VOCE] * n_clip)

    def blocchi():
        while True:
            yield next(sequenza, SILENZIO)
    mic.blocchi = blocchi
    reg = r.Registratore(mic, tmp_path, "operatore", chiedi=lambda s: "",
                         dorme=lambda s: None, bip=lambda s: None, stampa=lambda s: None)
    assert reg.positivi(gruppi=(("vicino", 3, 1.0),)) == 1


def test_registra_messaggio_lontano_con_secondi_interi(tmp_path):
    """V-2 bot #390 e R-810M1-2: «ogni N secondi» intero (niente «7.5») e con il margine
    del ciclo vero."""
    r = _registra()
    chieste = []
    reg = r.Registratore(_MicFinto([VOCE] * 500), tmp_path, "operatore",
                         chiedi=chieste.append, dorme=lambda s: None, bip=lambda s: None,
                         stampa=lambda s: None)
    reg.positivi(gruppi=(("altra stanza", 1, r.ATTESA_LONTANO_S),))
    atteso = math.ceil(r.SEC_CLIP_LONTANO + r.SEC_FRA_CLIP + r.MARGINE_CICLO_S)
    assert "dillo ogni %d secondi circa" % atteso in chieste[0]
    assert "7.5" not in chieste[0]


class _MotoreFinto:
    """Motore di addestramento finto: punteggi per nome del file, caratteristiche = nome."""

    def __init__(self, modello="hey_jarvis"):
        self.addestrato = None

    def blocchi(self, wav, ripetizioni, imbottitura):
        nome = wav.name
        if "rotto" in nome:
            raise _registra_mod.Errore("%s non è un WAV 16 kHz mono 16 bit" % nome)
        if "debole" in nome:
            return [(0.1, nome)] * ripetizioni
        if wav.parent.name == "positivi":
            return [(0.4, nome)] * ripetizioni + [(0.0, "silenzio")]
        if "simile" in nome:      # un'altra voce che dice la parola
            return [(0.9, nome), (0.0, "silenzio")]
        return [(0.0, nome)] * 3 + [(0.3, nome)]

    def addestra(self, positivi, negativi):
        self.addestrato = (list(positivi), list(negativi))
        return {"verificatore": "finto"}

    def probabilita(self, verificatore, caratteristiche):
        return [0.9 if "hey" in str(c) else 0.1 for c in caratteristiche]


_registra_mod = _registra()


def _clip_finte(radice, persona, positivi=(), negativi=(), altre=()):
    base = radice / ".gas_voce" / "verifica"
    for tipo, nomi, chi in (("positivi", positivi, persona), ("negativi", negativi, persona),
                            ("negativi", altre, "_altre_voci")):
        for n in nomi:
            d = base / chi / tipo
            d.mkdir(parents=True, exist_ok=True)
            (d / n).write_bytes(b"RIFF")


def test_addestra_unisce_le_persone_e_scrive_il_filtro(tmp_path):
    r = _registra_mod
    _clip_finte(tmp_path, "operatore", positivi=("hey1.wav", "hey2.wav", "debole.wav",
                                                 "rotto.wav"),
                negativi=("parlato.wav",), altre=("simile1.wav", "simile2.wav"))
    _clip_finte(tmp_path, "giulia", positivi=("hey3.wav",), negativi=("tv.wav",))
    m = _MotoreFinto()
    rie = r.addestra(tmp_path, "hey_jarvis", 0.25, 0.5, m)
    positivi, negativi = m.addestrato
    # i positivi di TUTTE le persone, solo i blocchi da 0,25 in su, 5 ripetizioni
    assert sorted(set(positivi)) == ["hey1.wav", "hey2.wav", "hey3.wav"]
    assert len(positivi) == 3 * r.RIPETIZIONI_POSITIVI
    # i negativi: tutti i blocchi del parlato/TV di tutti, più le altre voci
    assert {"parlato.wav", "tv.wav", "simile1.wav", "simile2.wav"} <= set(negativi)
    assert rie.persone == ["giulia", "operatore"]
    assert [n for n, _ in rie.scartati] == ["operatore/debole.wav"]
    assert any("rotto.wav" in s for s in rie.illeggibili)
    assert rie.negativi == 2 and rie.riconosciuti == 3
    assert rie.altre_voci == 2 and rie.altre_accettate == 0
    assert rie.blocchi_al_filtro == 2 and rie.falsi == 0
    pkl = tmp_path / ".gas_voce" / "verifica" / "hey_jarvis_verifier.pkl"
    assert rie.percorso == pkl and stat.S_IMODE(pkl.stat().st_mode) == 0o600
    import pickle
    assert pickle.loads(pkl.read_bytes()) == {"verificatore": "finto"}
    info = json.loads(pkl.with_suffix(".json").read_text(encoding="utf-8"))
    assert info["persone"] == ["giulia", "operatore"] and info["soglia_base"] == 0.25
    # il file scritto è quello che l'ascolto accetta
    v = a.verifica_della_voce("hey_jarvis", tmp_path)
    assert v.attiva and v.persone == 2
    righe = "\n".join(r.descrivi(rie, tmp_path, 0.25, 0.5))
    assert "2 persone (giulia, operatore)" in righe and "usati: 3 su 4" in righe
    assert "altre voci (Mac) accettate: 0 su 2" in righe


@pytest.mark.parametrize("positivi,negativi,messaggio", [
    ((), ("parlato.wav",), "nessun «Hey Jarvis» registrato"),
    (("hey1.wav", "hey2.wav", "hey3.wav"), (), "manca il parlato senza la parola"),
    (("hey1.wav", "debole1.wav", "debole2.wav"), ("parlato.wav",), "solo 1 «Hey Jarvis»"),
])
def test_addestra_errori_chiari(tmp_path, positivi, negativi, messaggio):
    r = _registra_mod
    _clip_finte(tmp_path, "operatore", positivi=positivi, negativi=negativi)
    with pytest.raises(r.Errore, match=messaggio):
        r.addestra(tmp_path, "hey_jarvis", 0.25, 0.5, _MotoreFinto())
    assert not (tmp_path / ".gas_voce" / "verifica" / "hey_jarvis_verifier.pkl").exists()


def test_registra_main_completo_con_finti(tmp_path, capsys):
    r = _registra_mod
    mic = _MicFinto([])
    altre = []
    codice = r.main(["--senza-tv", "--secondi-negativi", "5"], microfono=lambda: mic,
                    motore=_MotoreFinto, radice=tmp_path, chiedi=lambda s: "",
                    dorme=lambda s: None, bip=lambda t: None,
                    altre_voci=lambda rad: altre.append(rad) or 0)
    out = capsys.readouterr()
    assert codice == 0, out.err
    base = tmp_path / ".gas_voce" / "verifica"
    assert len(list((base / "operatore" / "positivi").glob("*.wav"))) == 15
    assert len(list((base / "operatore" / "negativi").glob("*.wav"))) == 1
    assert (base / "hey_jarvis_verifier.pkl").exists() and mic.chiuso
    assert altre == [tmp_path]          # le altre voci mancavano: generate
    assert "Verifica della voce addestrata: 1 persona (operatore)" in out.out
    assert "comando `say` del Mac non disponibile" in out.out
    # --solo-addestra: nessun microfono, le altre voci ci sono già → non si rigenerano
    _clip_finte(tmp_path, "operatore", altre=("simile.wav",))
    altre.clear()
    codice = r.main(["--solo-addestra"], microfono=lambda: pytest.fail("microfono aperto"),
                    motore=_MotoreFinto, radice=tmp_path, altre_voci=altre.append)
    assert codice == 0 and altre == []


def test_registra_main_errori_senza_traceback(tmp_path, capsys):
    r = _registra_mod

    def senza_modulo(modello):
        raise ModuleNotFoundError("No module named 'openwakeword'", name="openwakeword")
    assert r.main(["--solo-addestra"], motore=senza_modulo, radice=tmp_path) == 1
    err = capsys.readouterr().err
    assert "manca il modulo «openwakeword»" in err
    assert ".venv/bin/python scripts/voce/registra_voce.py" in err and "Traceback" not in err

    def senza_mic():
        raise OSError("PortAudio")
    assert r.main([], motore=_MotoreFinto, microfono=senza_mic, radice=tmp_path) == 1
    assert "microfono non disponibile (OSError)" in capsys.readouterr().err

    def modello_rotto(modello):
        raise ValueError("modello mancante")
    assert r.main(["--solo-addestra"], motore=modello_rotto, radice=tmp_path) == 1
    assert "non pronto (ValueError)" in capsys.readouterr().err
    # niente clip: errore chiaro
    assert r.main(["--solo-addestra"], motore=_MotoreFinto, radice=tmp_path,
                  altre_voci=lambda rad: 0) == 1
    assert "nessun «Hey Jarvis» registrato" in capsys.readouterr().err
    for cattiva in ("../x", "_altre_voci", "A" * 40):
        assert r.main(["--persona", cattiva], radice=tmp_path) == 1
    assert r.main(["--modello", "/tmp/x.onnx"], radice=tmp_path) == 1


def test_voci_del_mac_e_generazione(tmp_path, monkeypatch):
    r = _registra_mod
    elenco = ("Alice               it_IT    # Ciao! Mi chiamo Alice.\n"
              "Bells               en_US    # Time to wake up.\n"
              "Eddy (Italiano (Italia)) it_IT    # Ciao! Mi chiamo Eddy.\n"
              "Kyoko               ja_JP    # こんにちは\n"
              "Samantha            en_US    # Hello, my name is Samantha.\n"
              "riga strana\n")
    assert r.voci_del_mac(elenco) == ["Alice", "Eddy (Italiano (Italia))", "Samantha"]
    chiamate = []

    class Esito:
        def __init__(self, codice, stdout=""):
            self.returncode, self.stdout = codice, stdout

    def esegui(cmd, **k):
        chiamate.append(cmd)
        if cmd[1:] == ["-v", "?"]:
            return Esito(0, elenco)
        if cmd[2] == "Samantha":
            return Esito(1)                  # una voce che non va: si salta
        Path(cmd[cmd.index("-o") + 1]).write_bytes(b"RIFF")
        return Esito(0)
    n = r.genera_altre_voci(tmp_path, esegui=esegui, say="/usr/bin/say")
    attese = 2 * len(r.TESTI_ALTRE_VOCI) * len(r.VELOCITA_ALTRE_VOCI)
    assert n == attese
    d = tmp_path / ".gas_voce" / "verifica" / "_altre_voci" / "negativi"
    assert len(list(d.glob("*.wav"))) == attese
    assert all("--data-format=LEI16@16000" in c for c in chiamate[1:])
    # i file delle altre voci sono negativi, non una persona
    assert r.persone(tmp_path) == [] and len(r.clip(tmp_path, "negativi")) == attese
    assert r.clip(tmp_path, "positivi") == []
    # senza `say` (non è un Mac): niente, nessun errore
    monkeypatch.setattr(r.shutil, "which", lambda nome: None)
    assert r.genera_altre_voci(tmp_path / "x", esegui=esegui) == 0
    assert not (tmp_path / "x").exists()


def test_taratura_messaggio_se_manca_un_modulo(capsys):
    t = _taratura()

    def senza_modulo(secondi, modello):
        raise ModuleNotFoundError("No module named 'numpy'", name="numpy")
    assert t.main([], sorgente=senza_modulo) == 1
    err = capsys.readouterr().err
    assert "manca il modulo «numpy»" in err
    assert ".venv/bin/python scripts/voce/taratura_parola.py" in err
    assert "esegui prima" not in err


def test_taratura_con_la_verifica_consiglia_la_sua_soglia(capsys):
    t = _taratura()
    assert t.SOGLIA_VERIFICA_PREDEFINITA == a.SOGLIA_VERIFICA_PREDEFINITA

    def sorgente(secondi, modello):
        return iter([0.0, 0.9] + [0.0] * 6 + [0.88, 0.0]), lambda: None, True
    assert t.main(["--secondi", "5"], sorgente=sorgente) == 0
    out = capsys.readouterr().out
    assert "GAS_ASCOLTO_SOGLIA_VERIFICA=0.8" in out
    # 0,6 non è più permissiva del predefinito della verifica (0,6): nessun avviso
    p = [0.0] * t.PAUSA_BLOCCHI
    righe = t.consiglio(list(t.salite([0.0, 0.65] + p + [0.95, 0.0])), 0, verifica=True)
    assert any("GAS_ASCOLTO_SOGLIA_VERIFICA=0.6" in r for r in righe)
    assert not any("più permissiva" in r for r in righe)
    # 0,5 sì (V-1 bot #400: col massimo su 4 fasi 0,5 fa scattare di più)
    righe = t.consiglio(list(t.salite([0.0, 0.55] + p + [0.95, 0.0])), 0, verifica=True)
    assert any("più permissiva" in r for r in righe)


def test_fasi_predefinite_solo_con_la_verifica(monkeypatch):
    """V-2 bot #400: 4 fasi solo col filtro della voce attivo (senza, alzano i falsi);
    GAS_ASCOLTO_FASI vince sempre."""
    monkeypatch.delenv("GAS_ASCOLTO_FASI", raising=False)
    assert a.fasi_predefinite(None) == 1
    assert a.fasi_predefinite(a.Verifica("assente")) == 1
    attiva = a.Verifica("attiva")
    assert attiva.attiva and a.fasi_predefinite(attiva) == a.FASI_PREDEFINITE == 4
    monkeypatch.setenv("GAS_ASCOLTO_FASI", "2")
    assert a.fasi_predefinite(None) == 2 and a.fasi_predefinite(attiva) == 2


def test_taratura_usa_il_rilevatore_con_la_verifica(monkeypatch, tmp_path, capsys):
    t = _taratura()
    _pulisci_verifica(monkeypatch)
    _verificatore(tmp_path)
    monkeypatch.setattr(a, "_GAS_ROOT", tmp_path)
    visti = []
    monkeypatch.setattr(a, "rilevatore_openwakeword", _rilevatore_registrato(visti))

    class Mic:
        def blocchi(self):
            while True:
                yield [0] * a.BLOCCO

        def chiudi(self):
            pass
    monkeypatch.setattr(a, "Microfono", Mic)
    punteggi, chiudi, verifica = t._punteggi_dal_microfono(0.4, "hey_jarvis")
    assert verifica is True and len(list(punteggi)) == 5
    assert visti and visti[0]["soglia_base"] == 0.25
    # R-815-1: la taratura misura con le stesse fasi dell'ascolto
    assert visti[0].get("fasi") == a.FASI_PREDEFINITE
    assert "Verifica della voce: attiva" in capsys.readouterr().out


@pytest.mark.parametrize("nome,rilancia", [("openwakeword", True), ("numpy", True),
                                           ("sklearn.linear_model._logistic", False),
                                           ("openwakeword.custom_verifier_model", False)])
def test_verifica_modulo_mancante(monkeypatch, tmp_path, nome, rilancia):
    """Se manca openWakeWord stesso l'errore sale (main dice «installa»); se manca un modulo
    dentro il file del verificatore (scikit-learn di un'altra versione) si continua senza."""
    _pulisci_verifica(monkeypatch)
    _verificatore(tmp_path)
    v = a.verifica_della_voce("hey_jarvis", tmp_path)

    def ril(modello, **k):
        if k:
            raise ModuleNotFoundError("manca", name=nome)
        return (lambda b: 0.0), (lambda: None)
    monkeypatch.setattr(a, "rilevatore_openwakeword", ril)
    if rilancia:
        with pytest.raises(ModuleNotFoundError):
            a.rilevatore_con_verifica("hey_jarvis", v)
    else:
        a.rilevatore_con_verifica("hey_jarvis", v)
        assert v.stato == "non caricata" and v.motivo == "ModuleNotFoundError"


def test_interruzione_con_la_verifica_rispetta_il_env(monkeypatch, tmp_path):
    """Con valori nel .env per l'interruzione valgono quelli (mai sotto la base)."""
    _verificatore(tmp_path)
    k = _main_finto(monkeypatch, tmp_path, {"GAS_ASCOLTO_SOGLIA_INTERRUZIONE": "0.7",
                                            "GAS_ASCOLTO_BLOCCHI_INTERRUZIONE": "2"},
                    rilevatore=_rilevatore_registrato([]))
    assert k.get("soglia_interruzione") == 0.7 and k.get("blocchi_interruzione") == 2


def test_senza_verifica_l_interruzione_resta_0_8_su_3(monkeypatch, tmp_path):
    k = _main_finto(monkeypatch, tmp_path, {}, rilevatore=_rilevatore_registrato([]))
    assert k.get("soglia_interruzione") == 0.8 and k.get("blocchi_interruzione") == 3


def test_rilevatore_a_fasi_sfalsate(monkeypatch):
    """GAS_ASCOLTO_FASI: N modelli, ognuno riceve blocchi da 80 ms sfalsati di BLOCCO/N
    campioni (in ritardo, mai in anticipo); il punteggio è il massimo; azzera li azzera tutti."""
    import sys
    import types
    np = pytest.importorskip("numpy")
    visti = []

    class Finto:
        def __init__(self, **k):
            self.i = len(visti)
            visti.append([])

        def predict(self, x):
            visti[self.i].append(np.array(x))
            return {"hey_jarvis": 0.1 * (self.i + 1)}

        def reset(self):
            visti[self.i].append("reset")
    mod = types.ModuleType("openwakeword.model")
    mod.Model = Finto
    monkeypatch.setitem(sys.modules, "openwakeword", types.ModuleType("openwakeword"))
    monkeypatch.setitem(sys.modules, "openwakeword.model", mod)
    punteggio, azzera = a.rilevatore_openwakeword("hey_jarvis", fasi=4)
    flusso = np.arange(3 * a.BLOCCO, dtype=np.int16)
    for i in range(3):
        assert punteggio(flusso[i * a.BLOCCO:(i + 1) * a.BLOCCO]) == pytest.approx(0.4)
    for f in range(4):
        ultimo = visti[f][-1]
        assert len(ultimo) == a.BLOCCO
        rit = f * a.BLOCCO // 4
        assert list(ultimo) == list(flusso[2 * a.BLOCCO - rit: 3 * a.BLOCCO - rit])
    azzera()
    assert all(v[-1] == "reset" for v in visti)
    # R-815-4: azzera svuota anche la coda: dopo, i modelli in ritardo vedono silenzio
    # davanti al blocco nuovo, non l'audio di prima
    nuovo = np.full(a.BLOCCO, 7, dtype=np.int16)
    punteggio(nuovo)
    for f in range(1, 4):
        rit = f * a.BLOCCO // 4
        assert list(visti[f][-1][:rit]) == [0] * rit


# ── Latenza voce (22 dic): suono locale «ho sentito» a fine richiesta ──

def test_sentito_suona_prima_dell_invio_a_ogni_turno():
    ordine = []
    f = Finti()
    invia_vero = f.invia
    f.invia = lambda wav: (ordine.append("invio"), invia_vero(wav))[1]
    asc = f.ascolto(iter([]), sentito=lambda: ordine.append("sentito"))
    assert asc.turno([VOCE] * 3) is True
    assert asc.turno([VOCE] * 3, seguito=True) is True
    assert ordine == ["sentito", "invio", "sentito", "invio"]


def test_sentito_rotto_non_ferma_la_richiesta(caplog):
    def rotto():
        raise OSError("afplay assente")
    f = Finti()
    asc = f.ascolto(iter([]), sentito=rotto)
    with caplog.at_level(logging.WARNING):
        assert asc.turno([VOCE] * 3) is True
    assert len(f.inviati) == 1 and "ho sentito" in caplog.text and "afplay assente" not in caplog.text


def test_sentito_spento_di_default_nel_costruttore():
    f = Finti()
    assert f.ascolto(iter([])).sentito() is None


@pytest.mark.parametrize("valore", ["0", "no", "OFF", " spento ", "false"])
def test_suono_sentito_spento(valore):
    assert a.suono_sentito(valore) is None


def test_suono_sentito_nome_percorso_e_valori_non_validi(tmp_path, monkeypatch):
    monkeypatch.setattr(a, "_SUONI_SISTEMA", str(tmp_path))
    (tmp_path / "Pop.aiff").write_bytes(b"x")
    (tmp_path / "Morse.aiff").write_bytes(b"x")
    assert a.suono_sentito("") == str(tmp_path / "Pop.aiff")       # predefinito
    assert a.suono_sentito("Morse") == str(tmp_path / "Morse.aiff")
    assert a.suono_sentito("Assente") is None                      # file che non c'è
    assert a.suono_sentito("../Pop") is None                       # niente percorsi relativi
    assert a.suono_sentito("Pop.aiff/../x") is None
    assert a.suono_sentito(str(tmp_path / "Pop.aiff")) == str(tmp_path / "Pop.aiff")
    assert a.suono_sentito(str(tmp_path / "manca.aiff")) is None
    monkeypatch.setenv("GAS_ASCOLTO_SENTITO", "Morse")
    assert a.suono_sentito() == str(tmp_path / "Morse.aiff")


def test_suono_sentito_file_mancante_dice_perche(caplog):
    with caplog.at_level(logging.WARNING):
        assert a.suono_sentito("/non/esiste.aiff") is None
    assert "/non/esiste.aiff" in caplog.text and "non trovato" in caplog.text


def test_suona_senza_aspettare_torna_subito_e_ferma_afplay(tmp_path, monkeypatch):
    """Il suono parte e la funzione torna senza aspettarlo; dopo SENTITO_MAX_S afplay si
    ferma (qui un afplay finto che non finisce mai)."""
    finto = tmp_path / "afplay"
    finto.write_text("#!/bin/sh\necho \"$@\" > \"$(dirname \"$0\")/args\"\nexec sleep 30\n")
    finto.chmod(0o755)
    monkeypatch.setenv("PATH", f"{tmp_path}{os.pathsep}{os.environ['PATH']}")
    monkeypatch.setattr(a, "SENTITO_MAX_S", 0.5)
    t = time.monotonic()
    a.suona_senza_aspettare("/x/Pop.aiff")
    assert time.monotonic() - t < 0.4
    for _ in range(100):
        if (tmp_path / "args").exists():
            break
        time.sleep(0.02)
    assert (tmp_path / "args").read_text().split() == ["-v", a.SENTITO_VOLUME, "/x/Pop.aiff"]
    for _ in range(100):
        vivi = [th for th in threading.enumerate() if th.name == "gas-sentito"]
        if not vivi:
            break
        time.sleep(0.05)
    assert not vivi  # il thread ha fermato afplay ed è finito


def test_sentito_dall_ambiente(monkeypatch, tmp_path):
    monkeypatch.setenv("GAS_ASCOLTO_SENTITO", "0")
    chiamati = []
    monkeypatch.setattr(a, "suona_senza_aspettare", chiamati.append)
    a.sentito_dall_ambiente()()
    assert chiamati == []
    suono = tmp_path / "s.aiff"
    suono.write_bytes(b"x")
    monkeypatch.setenv("GAS_ASCOLTO_SENTITO", str(suono))
    a.sentito_dall_ambiente()()
    assert chiamati == [str(suono)]


@pytest.mark.parametrize("valore", ["1", "on", "si", "sì", "YES", "true", "acceso"])
def test_suono_sentito_acceso_vale_il_pop(valore, tmp_path, monkeypatch):
    """V-2 ve #546: come le altre variabili dell'ascolto, 1/on/si… accendono (Pop)."""
    monkeypatch.setattr(a, "_SUONI_SISTEMA", str(tmp_path))
    (tmp_path / "Pop.aiff").write_bytes(b"x")
    assert a.suono_sentito(valore) == str(tmp_path / "Pop.aiff")


def test_main_passa_il_suono_sentito_ad_ascolto(monkeypatch, tmp_path):
    """V-3 ve/bot #546: main collega davvero GAS_ASCOLTO_SENTITO ad Ascolto."""
    chiamati = []
    monkeypatch.setattr(a, "suona_senza_aspettare", chiamati.append)
    suono = tmp_path / "s.aiff"
    suono.write_bytes(b"x")
    k = _main_finto(monkeypatch, tmp_path, {"GAS_ASCOLTO_SENTITO": str(suono)})
    k["sentito"]()
    assert chiamati == [str(suono)]
    k = _main_finto(monkeypatch, tmp_path, {"GAS_ASCOLTO_SENTITO": "0"})
    assert k["sentito"]() is None



# ── Affidabilità (M1, 24-12), fetta (c): il tasto apre la conversazione senza la parola ──

def _premi_al_primo(tasto, blocchi):
    """Il tasto premuto a microfono già acceso (gira lo azzera quando parte: V-4 ve #555)."""
    primo = True
    for b in blocchi:
        if primo:
            tasto.premi()
            primo = False
        yield b


def test_il_tasto_apre_la_conversazione_senza_la_parola(caplog):
    f = Finti()
    tasto = a.Tasto()
    with caplog.at_level(logging.INFO, logger="gas.ascolto"):
        f.ascolto(_premi_al_primo(tasto, _blocchi(SILENZIO, (SILENZIO, 3), (VOCE, 20), (SILENZIO, 30))),
                  finestra_s=0, tasto=tasto).gira()
    assert f.bip == ["ok"] and len(f.inviati) == 1 and f.riprodotti == [b"MP3"]
    assert "tasto: conversazione senza la parola di attivazione" in caplog.text
    assert tasto.premuto is False


def test_senza_tasto_niente_invio():
    f = Finti()
    f.ascolto(_blocchi((VOCE, 200), (SILENZIO, 30)), tasto=a.Tasto()).gira()
    assert f.inviati == []


def test_il_tasto_premuto_durante_la_conversazione_non_ne_apre_un_altra():
    tasto = a.Tasto()

    class F(Finti):
        def invia(self, wav):
            tasto.premi()   # premuto mentre Gas risponde
            return super().invia(wav)
    f = F()
    f.ascolto(_blocchi(PAROLA, (VOCE, 20), (SILENZIO, 30), (VOCE, 20), (SILENZIO, 30)),
              finestra_s=0, tasto=tasto).gira()
    assert len(f.inviati) == 1


def test_il_tasto_premuto_in_una_conversazione_rotta_non_ne_apre_un_altra():
    """R-1062S-2: anche se la conversazione solleva, il tasto premuto lì dentro si spegne."""
    tasto = a.Tasto()

    chiamate = []

    class F(Finti):
        def invia(self, wav):
            chiamate.append(1)
            tasto.premi()
            raise RuntimeError("rotto")
    f = F()
    f.ascolto(_blocchi(PAROLA, (VOCE, 20), (SILENZIO, 30), (VOCE, 20), (SILENZIO, 30)),
              finestra_s=0, tasto=tasto).gira()
    assert len(chiamate) == 1 and tasto.premuto is False


def test_dopo_il_tasto_la_parola_vera_resta_parola(caplog):
    """R-1062S-4 (b): dopo una conversazione col tasto, la parola vera si registra come parola."""
    tasto = a.Tasto()
    f = Finti()
    with caplog.at_level(logging.INFO, logger="gas.ascolto"):
        f.ascolto(_premi_al_primo(tasto, _blocchi(SILENZIO, (VOCE, 20), (SILENZIO, 30), PAROLA, (VOCE, 20),
                           (SILENZIO, 30))), finestra_s=0, tasto=tasto).gira()
    assert len(f.inviati) == 2
    assert caplog.text.count("tasto: conversazione") == 1
    assert "parola di attivazione (punteggio" in caplog.text


def test_col_tasto_niente_voce_subito_sempre_la_conferma():
    """R-1062S-4 (c): col tasto si salta «voce subito»: c'è sempre la conferma (qui il bip),
    anche se la voce parte subito."""
    tasto = a.Tasto()
    f = Finti()
    f.ascolto(_premi_al_primo(tasto, _blocchi(SILENZIO, (VOCE, 20), (SILENZIO, 30))), finestra_s=0, tasto=tasto,
              subito_s=0.5).gira()
    assert f.bip == ["ok"]


def test_installa_tasto_sigusr1_senza_lock():
    """R-1062S-1: il gestore fa solo un'assegnazione (niente Event né lock)."""
    import os
    import signal
    vecchio = signal.getsignal(signal.SIGUSR1)
    try:
        tasto = a.installa_tasto()
        assert isinstance(tasto, a.Tasto) and tasto.premuto is False
        os.kill(os.getpid(), signal.SIGUSR1)
        assert tasto.premuto is True
    finally:
        signal.signal(signal.SIGUSR1, vecchio)


def test_main_passa_il_tasto_all_ascolto(monkeypatch, tmp_path):
    """R-1062S-4 (a): main installa il tasto e lo passa ad Ascolto."""
    import signal
    vecchio = signal.getsignal(signal.SIGUSR1)
    try:
        k = _main_finto(monkeypatch, tmp_path, {})
        assert isinstance(k.get("tasto"), a.Tasto)
    finally:
        signal.signal(signal.SIGUSR1, vecchio)



def test_tetto_delle_interruzioni_scrive_il_motivo(caplog):
    """Bot #555 V-1: anche la chiusura per il tetto delle interruzioni finisce nel log."""
    tasto_frasi = []
    for _ in range(a.TURNI_CON_INTERRUZIONE + 1):
        frasi, _c = _frasi_chiuse(b"A", b"B")
        tasto_frasi.append(frasi)
    f = FintiParlano(tasto_frasi)
    blocchi = [PAROLA, *RICHIESTA]
    for _ in range(a.TURNI_CON_INTERRUZIONE + 1):
        blocchi += [(SILENZIO, 3), PAROLA, *RICHIESTA]
    with caplog.at_level(logging.INFO, logger="gas.ascolto"):
        f.ascolto(_blocchi(*blocchi, (SILENZIO, 20)), finestra_s=0, max_turni=1).gira()
    assert "conversazione chiusa: tetto delle interruzioni raggiunto" in caplog.text


def test_richiesta_persa_dopo_il_tasto_lo_dice(caplog):
    """Bot #555 V-3: col tasto il log dice «dopo il tasto», non «dopo la parola»."""
    tasto = a.Tasto()
    f = Finti()
    with caplog.at_level(logging.INFO, logger="gas.ascolto"):
        f.ascolto(_premi_al_primo(tasto, _blocchi(SILENZIO, (SILENZIO, _sec(a.ATTESA_VOCE_S) + 5))), tasto=tasto).gira()
    assert "richiesta persa dopo il tasto: nessuna voce entro 5 s" in caplog.text



def test_chiusura_con_finestra_spenta_o_microfono_chiuso_dice_il_motivo_vero(caplog):
    """V-2 verifica esterna #555."""
    f = Finti()
    with caplog.at_level(logging.INFO, logger="gas.ascolto"):
        f.ascolto(_blocchi(PAROLA, (VOCE, 20), (SILENZIO, 30)), finestra_s=0,
                  max_turni=3).gira()
    assert "finestra di seguito spenta" in caplog.text and "finestra di 0 s" not in caplog.text
    caplog.clear()
    f = Finti()
    with caplog.at_level(logging.INFO, logger="gas.ascolto"):
        f.ascolto(_blocchi(PAROLA, (VOCE, 20), (SILENZIO, 30)), finestra_s=10,
                  max_turni=3).gira()
    assert "il microfono si è chiuso nella finestra" in caplog.text


def test_tasto_premuto_senza_microfono_non_apre_registrazioni_al_ritorno():
    """V-4 verifica esterna #555: il tasto premuto prima che l'ascolto riparta si spegne."""
    tasto = a.Tasto()
    tasto.premi()
    f = Finti()
    f.ascolto(_blocchi((SILENZIO, 3), (VOCE, 20), (SILENZIO, 30)), finestra_s=0,
              tasto=tasto).gira()
    assert f.inviati == []


def test_il_motivo_conta_i_secondi_di_silenzio_assoluto(caplog):
    """V-6 verifica esterna #555: il numero che deve confermare l'ipotesi del caso 00:56."""
    f = Finti()
    with caplog.at_level(logging.INFO, logger="gas.ascolto"):
        f.ascolto(_blocchi(PAROLA, (MUTO, _sec(2)), (SILENZIO, _sec(a.ATTESA_VOCE_S) + 5))).gira()
    riga = [r.getMessage() for r in caplog.records if "richiesta persa" in r.getMessage()][0]
    assert "di cui 2.0 s di silenzio assoluto" in riga



def test_tasto_premuto_durante_la_conversazione_lo_dice_il_log(caplog):
    """V-2 verifica esterna #555 su d1b02482: la pressione scartata finisce nel log."""
    tasto = a.Tasto()

    class F(Finti):
        def invia(self, wav):
            tasto.premi()
            return super().invia(wav)
    f = F()
    with caplog.at_level(logging.INFO, logger="gas.ascolto"):
        f.ascolto(_blocchi(PAROLA, (VOCE, 20), (SILENZIO, 30)), finestra_s=0,
                  tasto=tasto).gira()
    assert "tasto premuto durante la conversazione: ignorato" in caplog.text


def test_richiesta_persa_perche_il_microfono_finisce(caplog):
    """V-3 verifica esterna #555 su d1b02482: il motivo «flusso del microfono finito»."""
    f = Finti()
    with caplog.at_level(logging.INFO, logger="gas.ascolto"):
        f.ascolto(_blocchi(PAROLA, (SILENZIO, 3))).gira()
    assert "richiesta persa dopo la parola: flusso del microfono finito" in caplog.text


def test_main_installa_il_tasto_prima_dei_modelli(monkeypatch, tmp_path):
    """R-1067S-1 / V-4 verifica esterna #555: il gestore di SIGUSR1 c'è già mentre si caricano
    i modelli (qui il caricamento fallisce: main esce, ma il tasto era già installato)."""
    import signal
    vecchio = signal.getsignal(signal.SIGUSR1)
    visto = []

    def rilevatore_rotto(m, **k):
        visto.append(signal.getsignal(signal.SIGUSR1))
        raise RuntimeError("modello")
    try:
        signal.signal(signal.SIGUSR1, signal.SIG_DFL)
        try:
            _main_finto(monkeypatch, tmp_path, {}, rilevatore=rilevatore_rotto)
        except Exception:
            pass
        assert visto and getattr(visto[0], "__self__", None).__class__ is a.Tasto
    finally:
        signal.signal(signal.SIGUSR1, vecchio)

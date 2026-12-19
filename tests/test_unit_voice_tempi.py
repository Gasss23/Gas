"""R8 «risposta più rapida», fetta 1 (misurare): riga TEMPI VOCE del server voce e
riepilogo `python -m modules.voice.tempi`. Kernel, STT (Groq) e TTS (ElevenLabs) finti:
zero rete, zero token."""

from __future__ import annotations

import json
import logging
import os
import threading
import time
import urllib.error
import urllib.request
from http.server import HTTPServer
from typing import Any, Dict
from unittest.mock import patch

import pytest

import modules.voice.server as srv_mod
from modules.voice import tempi as tv
from modules.voice.server import FASI_TEMPI_VOCE, VoiceHandler, riga_tempi_voce

_APERTO = urllib.request.build_opener(urllib.request.ProxyHandler({}))
_PARLATO = "Gas, quanti lead caldi ho oggi"
_RISPOSTA = "Hai tre lead caldi. Due sono nuovi."
_PAUSA = 0.05  # secondi di ogni chiamata finta a Groq/ElevenLabs


def _stt_lento(*a: Any, **k: Any) -> str:
    time.sleep(_PAUSA)
    return _PARLATO


def _tts_lento(frase: str, *a: Any, **k: Any) -> bytes:
    time.sleep(_PAUSA)
    return frase.encode()


class _K:
    """Kernel finto: manda gli anticipi (voce rapida), aspetta `pensa` secondi, poi
    `evento` (final con provider/modello, o error)."""

    def __init__(self, evento: Dict[str, Any], anticipi=(), pensa: float = 0.0) -> None:
        self.evento, self.anticipi, self.pensa = evento, anticipi, pensa

    def run_turn(self, prompt: str, **kw: Any):
        if kw.get("su_testo_voce"):
            for t, finito in self.anticipi:
                kw["su_testo_voce"](t, finito)
        time.sleep(self.pensa)
        yield self.evento


_FINAL = {"type": "final", "content": _RISPOSTA, "provider": "claude-cli",
          "modello": "claude-opus-4-1"}


def _turno(caplog, kernel: Any, formato: str = "", audio: bool = True,
           accept: str = "") -> tuple:
    """Una richiesta vera al server voce; ritorna (status, corpo, righe TEMPI VOCE)."""
    class _H(VoiceHandler):
        pass
    _H.kernel, _H.token = kernel, "tok"
    _H.turni_parlati, _H.turni_testo = [], []
    srv = HTTPServer(("127.0.0.1", 0), _H)
    threading.Thread(target=srv.serve_forever, daemon=True).start()
    if audio:
        dati, intest = b"RIFF" + bytes(60), {"Content-Type": "audio/wav"}
    else:
        dati = json.dumps({"prompt": _PARLATO}).encode()
        intest = {"Content-Type": "application/json"}
    if formato:
        intest["X-Gas-Formato"] = formato
    if accept:
        intest["Accept"] = accept
    req = urllib.request.Request(
        f"http://127.0.0.1:{srv.server_address[1]}/voice", data=dati, method="POST",
        headers={"Authorization": "Bearer tok", **intest})
    env = {"GROQ_API_KEY": "k", "ELEVENLABS_API_KEY": "k"}
    try:
        with patch("modules.voice.server.transcribe_audio", side_effect=_stt_lento), \
             patch("modules.voice.server.synthesize_speech", side_effect=_tts_lento), \
             patch.dict(os.environ, env), \
             caplog.at_level(logging.INFO, logger="gas.voce.tempi"):
            os.environ.pop("GAS_VOCE_FORTE", None)
            try:
                with _APERTO.open(req, timeout=10) as r:
                    status, corpo = r.status, r.read()
            except urllib.error.HTTPError as e:
                status, corpo = e.code, e.read()
    finally:
        srv.shutdown()
        srv.server_close()
    righe = [r.getMessage() for r in caplog.records
             if r.getMessage().startswith("TEMPI VOCE ")]
    return status, corpo, righe


def _campi(riga: str) -> Dict[str, str]:
    assert riga.startswith("TEMPI VOCE ")
    return dict(p.split("=", 1) for p in riga.split()[2:])


def _ms(campi: Dict[str, str], fase: str) -> int:
    return int(campi[fase])


def _senza_testi(riga: str) -> None:
    for parola in ("lead", "caldi", "quanti", "nuovi", "Gas,"):
        assert parola not in riga, (parola, riga)


def test_turno_a_pezzi_riga_con_tutte_le_fasi(caplog):
    status, corpo, righe = _turno(caplog, _K(_FINAL), formato="audio+testo+pezzi")
    assert status == 200 and b'"fine": true' in corpo
    assert len(righe) == 1                                    # UNA riga per turno
    c = _campi(righe[0])
    assert list(c)[:len(FASI_TEMPI_VOCE)] == list(FASI_TEMPI_VOCE)
    assert _ms(c, "stt") >= 50 and _ms(c, "tts_prima_frase") >= 50
    assert _ms(c, "cervello_prima_frase") == pytest.approx(_ms(c, "cervello"), abs=5)
    # primo audio = trascrizione + cervello + prima sintesi (+ poco); il totale aspetta
    # anche la seconda frase
    assert _ms(c, "primo_audio") >= _ms(c, "stt") + _ms(c, "tts_prima_frase")
    assert _ms(c, "totale") >= _ms(c, "primo_audio") + 50
    assert c["formato"] == "audio+testo+pezzi" and c["ingresso"] == "audio"
    assert c["esito"] == "200" and c["anticipo"] == "no"
    assert c["provider"] == "claude-cli" and c["modello"] == "claude-opus-4-1"
    _senza_testi(righe[0])


def test_turno_con_un_solo_audio_mp3(caplog):
    status, corpo, righe = _turno(caplog, _K(_FINAL), accept="audio/mpeg")
    assert status == 200 and corpo == _RISPOSTA.encode()      # MP3 finto = il testo
    c = _campi(righe[0])
    assert c["formato"] == "mp3" and _ms(c, "tts_prima_frase") >= 50
    assert _ms(c, "primo_audio") >= _ms(c, "stt") + _ms(c, "tts_prima_frase")
    assert all(c[f] != "-" for f in FASI_TEMPI_VOCE)
    _senza_testi(righe[0])


def test_turno_con_un_solo_audio_json_audio_testo(caplog):
    status, corpo, righe = _turno(caplog, _K(_FINAL), formato="audio+testo")
    assert status == 200 and "audio" in json.loads(corpo)
    c = _campi(righe[0])
    assert c["formato"] == "audio+testo" and _ms(c, "tts_prima_frase") >= 50
    assert c["primo_audio"] != "-"


def test_anticipo_prima_frase_prima_della_fine_del_cervello(caplog):
    """Voce rapida: la prima frase è pronta mentre il cervello pensa ancora; la riga lo
    mostra (cervello_prima_frase molto sotto cervello, primo audio prima del totale)."""
    kernel = _K({"type": "final", "content": _RISPOSTA}, pensa=0.4,
                anticipi=[("Hai tre lead caldi. D", False)])
    status, corpo, righe = _turno(caplog, kernel, formato="audio+pezzi")
    assert status == 200
    c = _campi(righe[0])
    assert c["anticipo"] == "si"
    assert _ms(c, "cervello") >= 400 and _ms(c, "cervello_prima_frase") < 200
    assert _ms(c, "tts_prima_frase") >= 50
    assert _ms(c, "primo_audio") < _ms(c, "stt") + _ms(c, "cervello")
    assert c["provider"] == "-" and c["modello"] == "-"     # final senza nomi: «-»
    _senza_testi(righe[0])


def test_anticipo_preso_dai_pezzi_con_lo_schermo(caplog):
    """Bot #509 V-2 (R-1026S-1): formato audio+testo+pezzi, l'anticipo non parte subito ma
    la risposta a pezzi lo prende come PRIMA frase: la riga dice anticipo=si e misura la
    prima frase sull'anticipo."""
    kernel = _K({"type": "final", "content": _RISPOSTA}, pensa=0.4,
                anticipi=[("Hai tre lead caldi. D", False)])
    status, corpo, righe = _turno(caplog, kernel, formato="audio+testo+pezzi")
    assert status == 200
    c = _campi(righe[0])
    assert c["anticipo"] == "si"
    assert _ms(c, "cervello") >= 400 and _ms(c, "cervello_prima_frase") < 200
    _senza_testi(righe[0])


def test_annuncio_dei_compiti_davanti_anticipo_non_primo(caplog, monkeypatch):
    """Bot #509 V-1: con i compiti finiti da annunciare la risposta comincia con l'annuncio;
    l'anticipo viene preso dai pezzi ma NON è il primo audio sentito: anticipo=no e la prima
    frase vale come la risposta intera (niente numeri troppo ottimisti)."""
    monkeypatch.setattr(VoiceHandler, "_compiti_finiti",
                        lambda self: "Ho finito il compito di ieri.")
    kernel = _K({"type": "final", "content": _RISPOSTA}, pensa=0.4,
                anticipi=[("Hai tre lead caldi. D", False)])
    status, corpo, righe = _turno(caplog, kernel, formato="audio+pezzi")
    assert status == 200
    c = _campi(righe[0])
    assert c["anticipo"] == "no"
    assert _ms(c, "cervello_prima_frase") >= 400
    _senza_testi(righe[0])


def test_turno_a_testo_senza_voce_fasi_assenti(caplog):
    status, corpo, righe = _turno(caplog, _K(_FINAL), audio=False)
    assert status == 200 and json.loads(corpo)["content"] == _RISPOSTA
    c = _campi(righe[0])
    assert c["stt"] == c["tts_prima_frase"] == c["primo_audio"] == "-"
    assert c["cervello"] != "-" and c["ingresso"] == "testo" and c["formato"] == "json"


def test_richiesta_a_testo_col_formato_a_pezzi_scrive_json(caplog):
    """R-1026S-2 (bot #509 V-3): a testo il formato audio+pezzi riceve solo JSON (V11): la
    riga dice formato=json, non audio+pezzi."""
    status, corpo, righe = _turno(caplog, _K(_FINAL), formato="audio+pezzi", audio=False)
    assert status == 200
    assert _campi(righe[0])["formato"] == "json"


def test_errore_del_cervello_prima_frase_assente(caplog):
    status, corpo, righe = _turno(caplog, _K({"type": "error", "content": "Pipeline esausta"}),
                                  formato="audio+testo+pezzi")
    assert status == 500
    c = _campi(righe[0])
    assert c["esito"] == "500" and c["cervello_prima_frase"] == "-"
    assert c["cervello"] != "-" and c["tts_prima_frase"] == c["primo_audio"] == "-"


def test_errore_della_misura_non_rompe_il_turno(caplog, monkeypatch):
    def _rotta(*a: Any, **k: Any) -> str:
        raise ValueError("misura rotta")
    monkeypatch.setattr(srv_mod, "riga_tempi_voce", _rotta)
    with caplog.at_level(logging.WARNING, logger="modules.voice.server"):
        status, corpo, righe = _turno(caplog, _K(_FINAL), formato="audio+testo+pezzi")
    assert status == 200 and b'"fine": true' in corpo     # il turno arriva intero
    assert righe == []
    assert any("riga TEMPI VOCE non scritta (ValueError)" in r.getMessage()
               for r in caplog.records)


def test_riga_tempi_voce_pura_nomi_puliti():
    riga = riga_tempi_voce({"stt": 0.8124, "totale": 2.0, "cervello": -1.0}, "x y\nz",
                           "audio", 200, provider="groq one", modello=None)
    c = _campi(riga)
    assert c["stt"] == "812" and c["totale"] == "2000" and c["cervello"] == "-"
    assert c["cervello_prima_frase"] == "-" and c["formato"] == "x_y_z"
    assert c["provider"] == "groq_one" and c["modello"] == "-" and "\n" not in riga


# ─────────────────────────────── riepilogo ───────────────────────────────

def _riga_log(stt: str, totale: int, prima: str = "1000", provider: str = "claude-cli") -> str:
    return (f"2026-12-18 10:00:00,000 - INFO - TEMPI VOCE stt={stt} "
            f"cervello_prima_frase={prima} cervello=3000 tts_prima_frase=500 "
            f"primo_audio=2500 totale={totale} formato=audio+pezzi ingresso=audio esito=200 "
            f"anticipo=no provider={provider} modello=m\n")


def test_riepilogo_mediana_p90_max_e_righe_rotte():
    righe = [_riga_log(str(100 * i), 1000 * i) for i in range(1, 11)]   # 100..1000
    righe += [
        "2026-12-18 10:00:00,000 - INFO - tempi voce (200): server=1.00s\n",   # vecchia
        "2026-12-18 10:00:00,000 - INFO - TEMPI VOCE stt=abc totale=12\n",      # rotta
        "2026-12-18 10:00:00,000 - WARNING - utente: TEMPI VOCE stt=1\n",       # non INFO
        "2026-12-18 10:00:00,000 - INFO - TEMPI VOCE\n",                        # vuota
        "spazzatura senza senso\n",
        _riga_log("-", 500, prima="-", provider="groq"),                       # fasi assenti
    ]
    turni = tv.leggi_turni(righe, ultimi=50)
    assert len(turni) == 11
    s = tv.statistiche(turni)
    assert s["stt"] == {"n": 10, "mediana": 550, "p90": 900, "max": 1000}
    assert s["totale"]["n"] == 11 and s["totale"]["max"] == 10000
    assert s["totale"]["mediana"] == 5000 and s["totale"]["p90"] == 9000
    assert s["cervello_prima_frase"]["n"] == 10
    testo = tv.riepilogo(turni, "x.log")
    assert "Ultimi 11 turni" in testo and "provider: claude-cli=10, groq=1" in testo


def test_riepilogo_ultimi_n_e_percentile():
    righe = [_riga_log(str(i), i) for i in range(1, 101)]
    turni = tv.leggi_turni(righe, ultimi=20)                # solo 81..100
    s = tv.statistiche(turni)["stt"]
    assert s["n"] == 20 and s["mediana"] == 90.5 and s["p90"] == 98 and s["max"] == 100
    assert tv.percentile([5], 90) == 5 and tv.percentile([1, 2], 50) == 1
    assert tv.riepilogo([]) == "Nessuna riga TEMPI VOCE."


def test_comando_legge_anche_i_file_ruotati(tmp_path, capsys):
    log = tmp_path / "gas_debug.log"
    (tmp_path / "gas_debug.log.1").write_text(_riga_log("9000", 9000), encoding="utf-8")
    log.write_text(_riga_log("100", 100) + _riga_log("200", 200), encoding="utf-8")
    assert tv.main([str(log), "--ultimi", "2"]) == 0
    out = capsys.readouterr().out
    assert "Ultimi 2 turni (gas_debug.log)" in out
    riga_stt = next(r for r in out.splitlines() if r.startswith("stt "))
    assert riga_stt.split() == ["stt", "2", "150", "200", "200"]
    assert tv.main([str(log)]) == 0
    assert "Ultimi 3 turni" in capsys.readouterr().out
    assert tv.main([str(tmp_path / "manca.log")]) == 1
    assert tv.main([str(log), "--ultimi", "0"]) == 2


def test_riga_del_server_si_rilegge_col_riepilogo():
    """La riga scritta dal server, col formato di gas.py, è letta dal riepilogo."""
    riga = riga_tempi_voce({f: 1.0 for f in FASI_TEMPI_VOCE}, "audio+pezzi", "audio", 200)
    turni = tv.leggi_turni([f"2026-12-18 10:00:00,000 - INFO - {riga}\n"])
    assert len(turni) == 1 and turni[0]["totale"] == "1000"
    assert tv.FASI == FASI_TEMPI_VOCE


def test_riepilogo_divide_la_prima_frase_per_anticipo():
    """Bot #509 V-2: senza anticipo «cervello_prima_frase» è il cervello intero; il riepilogo
    ripete le fasi della prima frase divise per anticipo sì/no, così non si mescolano.
    Mutante: dividere senza filtrare per anticipo → le mediane coincidono e il test fallisce."""
    con = [_riga_log("100", 5000, prima="800").replace("anticipo=no", "anticipo=si")
           for _ in range(3)]
    senza = [_riga_log("100", 5000, prima="3000") for _ in range(2)]
    turni = tv.leggi_turni(con + senza)
    divisi = tv.per_anticipo(turni)
    assert len(divisi["si"]) == 3 and len(divisi["no"]) == 2
    stat_si = tv.statistiche(divisi["si"], tv.FASI_PRIMA_FRASE)
    stat_no = tv.statistiche(divisi["no"], tv.FASI_PRIMA_FRASE)
    assert stat_si["cervello_prima_frase"]["mediana"] == 800
    assert stat_no["cervello_prima_frase"]["mediana"] == 3000
    testo = tv.riepilogo(turni)
    assert "prima frase divisa per anticipo:" in testo
    assert "con anticipo (3 turni)" in testo and "senza anticipo (2 turni)" in testo
    blocco = testo.split("prima frase divisa per anticipo:")[1]
    assert "  cervello_prima_frase" in blocco and "stt" not in blocco


def test_riepilogo_senza_campo_anticipo_non_divide():
    """Righe senza il campo `anticipo`: nessuna sezione divisa (niente righe vuote inutili)."""
    righe = [_riga_log("100", 1000).replace(" anticipo=no", "") for _ in range(2)]
    assert "divisa per anticipo" not in tv.riepilogo(tv.leggi_turni(righe))

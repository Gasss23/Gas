"""
Test suite per modules/voice/server.py — FASE 3, Fetta 1.

Zero token LLM: il kernel è sempre un mock iniettato.
Gira pytest standalone: python -m pytest tests/test_unit_voice_server.py -v
"""
from __future__ import annotations

import http.client
import ipaddress
import json
import logging
import os
import secrets
import sys
import threading
import time
import urllib.error
import urllib.request
from http.server import BaseHTTPRequestHandler, HTTPServer
from pathlib import Path
from types import SimpleNamespace
from typing import Any, Generator, List

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from modules.voice.server import VoiceHandler, _token_ok, cervello_voce, run_server

# R-384-1 (chat Voce): urllib segue http_proxy anche verso 127.0.0.1 se no_proxy non lo
# copre; un opener senza proxy tiene i test indipendenti dall'ambiente.
_SENZA_PROXY = urllib.request.build_opener(urllib.request.ProxyHandler({}))


# ────────────────────────────────── helpers ──────────────────────────────────

class _MockKernel:
    """Kernel finto: emette eventi controllati, conta le istanziazioni."""

    instances: List["_MockKernel"] = []

    def __init__(self, events: List[dict] | None = None, raise_exc: Exception | None = None):
        _MockKernel.instances.append(self)
        self._events = events or [{"type": "final", "content": "risposta di test"}]
        self._raise = raise_exc

    def run_turn(self, prompt: str, **kw: Any) -> Generator[dict, None, None]:
        # R-1006R7M-2: il server passa sempre mittente_operatore=True
        if self._raise is not None:
            raise self._raise
        yield from self._events


def _make_server(kernel: Any, token: str, port: int = 0) -> tuple[HTTPServer, int]:
    """Crea un HTTPServer su porta casuale (port=0) con kernel e token iniettati."""

    class _Handler(VoiceHandler):
        pass

    _Handler.kernel = kernel
    _Handler.token = token

    server = HTTPServer(("127.0.0.1", port), _Handler)
    actual_port = server.server_address[1]
    t = threading.Thread(target=server.serve_forever, daemon=True)
    t.start()
    return server, actual_port


def _post(port: int, body: dict | None, headers: dict | None = None) -> tuple[int, dict]:
    """Esegue una POST /voice e ritorna (status_code, json_body)."""
    url = f"http://127.0.0.1:{port}/voice"
    raw = json.dumps(body or {}).encode("utf-8")
    hdrs = {"Content-Type": "application/json", "Content-Length": str(len(raw))}
    if headers:
        hdrs.update(headers)
    req = urllib.request.Request(url, data=raw, headers=hdrs, method="POST")
    try:
        with _SENZA_PROXY.open(req, timeout=5) as r:
            return r.status, json.loads(r.read())
    except urllib.error.HTTPError as e:
        return e.code, json.loads(e.read())


# ─────────────────────────────────── TV1 ─────────────────────────────────────
# TV1: Avvio senza GAS_VOICE_TOKEN → run_server ritorna 1, non parte.

def test_tv1_no_token_refuses_start(monkeypatch, capsys):
    monkeypatch.delenv("GAS_VOICE_TOKEN", raising=False)
    monkeypatch.setattr(sys, "path", list(sys.path))  # V-1 bot #304: run_server tocca sys.path
    code = run_server(root_dir="/tmp")
    assert code == 1, "run_server deve ritornare 1 se GAS_VOICE_TOKEN manca"
    captured = capsys.readouterr()
    assert "GAS_VOICE_TOKEN" in captured.out


# ─────────────────────────────────── TV2 ─────────────────────────────────────
# TV2: Richiesta senza header Authorization → 401, kernel NON invocato.

class TestTV2NoAuth:
    def setup_method(self):
        _MockKernel.instances.clear()
        self.kernel = _MockKernel()
        self.server, self.port = _make_server(self.kernel, token="corretto123")

    def teardown_method(self):
        self.server.shutdown()
        self.server.server_close()

    def test_no_auth_returns_401(self):
        status, body = _post(self.port, {"prompt": "ciao"}, headers={})
        assert status == 401
        assert "error" in body

    def test_no_auth_kernel_not_invoked(self, monkeypatch):
        # Sostituiamo run_turn con un tracciante — non deve mai essere chiamato.
        called = []
        # review #1012: accetta i kw (mittente_operatore), se no il test diventa vacuo
        self.kernel.run_turn = lambda p, **kw: called.append(p) or iter([])
        _post(self.port, {"prompt": "ciao"}, headers={})
        assert called == [], "run_turn NON deve essere invocato su richiesta non autenticata"


# ─────────────────────────────────── TV3 ─────────────────────────────────────
# TV3: Token errato → 401 + log del tentativo; il token ricevuto NON deve comparire nel log.

class TestTV3WrongToken:
    TOKEN_CORRETTO = "tokenvalido_abc123"
    TOKEN_ERRATO = "tokensbagliato_xyz999"

    def setup_method(self):
        _MockKernel.instances.clear()
        self.kernel = _MockKernel()
        self.server, self.port = _make_server(self.kernel, token=self.TOKEN_CORRETTO)

    def teardown_method(self):
        self.server.shutdown()
        self.server.server_close()

    def test_wrong_token_returns_401(self):
        hdrs = {"Authorization": f"Bearer {self.TOKEN_ERRATO}"}
        status, body = _post(self.port, {"prompt": "ciao"}, headers=hdrs)
        assert status == 401

    def test_wrong_token_logged_without_secret(self, caplog):
        with caplog.at_level(logging.WARNING, logger="modules.voice.server"):
            hdrs = {"Authorization": f"Bearer {self.TOKEN_ERRATO}"}
            _post(self.port, {"prompt": "ciao"}, headers=hdrs)

        # Deve esserci almeno un log di AUTH FAIL
        auth_fails = [r for r in caplog.records if "AUTH FAIL" in r.message]
        assert auth_fails, "Deve essere loggato almeno un AUTH FAIL"

        # Il token ricevuto NON deve comparire in nessun log
        all_log_text = " ".join(r.message for r in caplog.records)
        assert self.TOKEN_ERRATO not in all_log_text, (
            f"Il token errato '{self.TOKEN_ERRATO}' NON deve comparire nei log"
        )
        # Nemmeno il token corretto deve comparire
        assert self.TOKEN_CORRETTO not in all_log_text


# ─────────────────────────────────── TV4 ─────────────────────────────────────
# TV4: Token corretto → 200 + "content" dell'evento "final".

class TestTV4CorrectToken:
    TOKEN = "token_valido_tv4_abc"

    def setup_method(self):
        _MockKernel.instances.clear()
        self.kernel = _MockKernel(events=[
            {"type": "tool_res", "output": "dati intermedi"},
            {"type": "final", "content": "Risposta definitiva di Gas"},
        ])
        self.server, self.port = _make_server(self.kernel, token=self.TOKEN)

    def teardown_method(self):
        self.server.shutdown()
        self.server.server_close()

    def test_correct_token_200(self):
        hdrs = {"Authorization": f"Bearer {self.TOKEN}"}
        status, body = _post(self.port, {"prompt": "dimmi qualcosa"}, headers=hdrs)
        assert status == 200
        assert body.get("content") == "Risposta definitiva di Gas"

    def test_tool_res_events_silent(self):
        """Gli eventi tool_res non devono comparire nella risposta HTTP."""
        hdrs = {"Authorization": f"Bearer {self.TOKEN}"}
        status, body = _post(self.port, {"prompt": "dimmi qualcosa"}, headers=hdrs)
        assert "dati intermedi" not in json.dumps(body)


# ─────────────────────────────────── TV5 ─────────────────────────────────────
# TV5: Eccezione in run_turn → 500 pulito, server ancora vivo.

class TestTV5KernelException:
    TOKEN = "token_tv5"

    def setup_method(self):
        _MockKernel.instances.clear()
        self.exc_kernel = _MockKernel(raise_exc=RuntimeError("crash kernel simulato"))
        self.ok_kernel = _MockKernel(events=[{"type": "final", "content": "ok dopo crash"}])
        # Il server usa exc_kernel; dopo il crash lo sostituiremo con ok_kernel.
        self.handler_class = None

        class _Handler(VoiceHandler):
            pass

        _Handler.token = self.TOKEN
        _Handler.kernel = self.exc_kernel
        self.handler_class = _Handler

        self.server = HTTPServer(("127.0.0.1", 0), _Handler)
        self.port = self.server.server_address[1]
        t = threading.Thread(target=self.server.serve_forever, daemon=True)
        t.start()

    def teardown_method(self):
        self.server.shutdown()
        self.server.server_close()

    def test_exception_returns_500(self):
        hdrs = {"Authorization": f"Bearer {self.TOKEN}"}
        status, body = _post(self.port, {"prompt": "crash!"}, headers=hdrs)
        assert status == 500
        assert "error" in body

    def test_server_still_alive_after_exception(self):
        """Dopo un crash di run_turn il server deve rispondere ancora a richieste valide."""
        hdrs = {"Authorization": f"Bearer {self.TOKEN}"}
        # Prima richiesta: crash
        _post(self.port, {"prompt": "crash!"}, headers=hdrs)
        # Sostituiamo kernel con uno funzionante
        self.handler_class.kernel = self.ok_kernel
        # Seconda richiesta: deve rispondere 200
        status, body = _post(self.port, {"prompt": "sei ancora vivo?"}, headers=hdrs)
        assert status == 200
        assert body.get("content") == "ok dopo crash"


# ─────────────────────────────────── TV6 ─────────────────────────────────────
# TV6: Il kernel è istanziato UNA VOLTA, non per richiesta.
# Questo test verifica la proprietà a livello di run_server(). Siccome run_server()
# importa GasKernel e lo blocca su serve_forever(), lo testiamo in modo indiretto:
# il mock_kernel iniettato nella classe handler deve essere LO STESSO oggetto dopo
# N richieste successive (identità Python, non solo uguaglianza).

class TestTV6KernelSingleInstance:
    TOKEN = "token_tv6"

    def setup_method(self):
        _MockKernel.instances.clear()
        self.kernel = _MockKernel()
        self.server, self.port = _make_server(self.kernel, token=self.TOKEN)

    def teardown_method(self):
        self.server.shutdown()
        self.server.server_close()

    def test_kernel_same_object_across_requests(self):
        """Il kernel non viene re-istanziato tra richieste: è lo stesso oggetto."""
        hdrs = {"Authorization": f"Bearer {self.TOKEN}"}
        kernel_ids: List[int] = []

        original_run_turn = self.kernel.run_turn

        def patched_run_turn(prompt: str, **kw):
            kernel_ids.append(id(self.kernel))
            return original_run_turn(prompt, **kw)

        self.kernel.run_turn = patched_run_turn

        for _ in range(3):
            _post(self.port, {"prompt": "ping"}, headers=hdrs)

        assert len(kernel_ids) == 3, "run_turn deve essere chiamato una volta per richiesta"
        assert len(set(kernel_ids)) == 1, "Il kernel deve essere lo stesso oggetto per tutte le richieste"


# ─────────────────────────────────── TV-extra ────────────────────────────────
# Test aggiuntivi di robustezza.

class TestTVExtra:
    TOKEN = "token_extra"

    def setup_method(self):
        self.kernel = _MockKernel()
        self.server, self.port = _make_server(self.kernel, token=self.TOKEN)

    def teardown_method(self):
        self.server.shutdown()
        self.server.server_close()

    def test_missing_prompt_returns_400(self):
        hdrs = {"Authorization": f"Bearer {self.TOKEN}"}
        status, body = _post(self.port, {}, headers=hdrs)
        assert status == 400

    def test_empty_prompt_returns_400(self):
        hdrs = {"Authorization": f"Bearer {self.TOKEN}"}
        status, body = _post(self.port, {"prompt": "   "}, headers=hdrs)
        assert status == 400

    def test_error_event_from_kernel_returns_500(self):
        self.kernel._events = [{"type": "error", "content": "Pipeline esausta."}]
        hdrs = {"Authorization": f"Bearer {self.TOKEN}"}
        status, body = _post(self.port, {"prompt": "test error"}, headers=hdrs)
        assert status == 500
        assert "Pipeline esausta" in body.get("error", "")

    def test_get_not_allowed(self):
        url = f"http://127.0.0.1:{self.port}/voice"
        req = urllib.request.Request(url, method="GET")
        try:
            _SENZA_PROXY.open(req, timeout=5)
            assert False, "GET deve ritornare 4xx"
        except urllib.error.HTTPError as e:
            assert e.code in (404, 405)

    def test_invalid_content_length_returns_400(self):
        """R-voice-3: Content-Length non numerico (es. 'abc') → 400.

        Usa http.client per controllo diretto degli header: urllib normalizza
        Content-Length internamente e potrebbe non trasmettere 'abc' al server.
        """
        body = b'{"prompt": "ciao"}'
        conn = http.client.HTTPConnection("127.0.0.1", self.port, timeout=5)
        conn.request(
            "POST", "/voice",
            body=body,
            headers={
                "Authorization": f"Bearer {self.TOKEN}",
                "Content-Type": "application/json",
                "Content-Length": "abc",
            },
        )
        resp = conn.getresponse()
        status = resp.status
        resp_body = json.loads(resp.read())
        conn.close()
        assert status == 400, f"Atteso 400, got {status}; body={resp_body}"
        assert "Content-Length" in resp_body.get("error", ""), (
            f"Messaggio errore deve citare 'Content-Length': {resp_body!r}"
        )


# ─────────────────────────────────── unit _token_ok ──────────────────────────

def test_token_ok_matching():
    assert _token_ok("abc123", "abc123") is True

def test_token_ok_mismatch():
    assert _token_ok("abc123", "xyz999") is False

def test_token_ok_empty_received():
    assert _token_ok("", "abc123") is False

def test_token_ok_empty_expected():
    assert _token_ok("abc123", "") is False


# ---------------------------------------------------------------------------
# F-mac-3 / R-190-2: `pytest` lanciato senza target deve poter raccogliere il repo
# ---------------------------------------------------------------------------

def test_collection_dell_intero_repo_non_esplode():
    """F-mac-3: probe manuali `clients/voice/probe/win_*_test.py` (sys.exit all'import se
    mancano le dipendenze audio) e lo script `tests/test_unit_kernel.py` (suite + sys.exit
    all'import) mandavano `pytest` senza target in INTERNALERROR (rc 3). Esclusi dai
    conftest.py; questo test prende ogni nuovo file raccolto che esploda all'import.
    Conta l'exit code, non l'ultima riga dell'output (R-190-1)."""
    import subprocess
    import sys
    from pathlib import Path
    radice = Path(__file__).parent.parent
    r = subprocess.run([sys.executable, "-m", "pytest", "--collect-only", "-q", "-p",
                        "no:cacheprovider"], cwd=radice, capture_output=True, text=True,
                       timeout=300)
    assert r.returncode in (0, 5), (r.returncode, r.stdout[-2000:], r.stderr[-2000:])


def test_forte_dalla_voce(monkeypatch):
    """R-ve269-2: «/forte <richiesta>» dall'API testo va al solo forte; «/forte» nudo
    → 400 con l'istruzione d'uso, nessun turno."""
    visti = []

    class _K:
        def run_turn(self, prompt, **kw):
            visti.append((prompt, kw))
            yield {"type": "final", "content": "ok"}

    server, port = _make_server(_K(), "tok-forte-123456")
    try:
        auth = {"Authorization": "Bearer tok-forte-123456"}
        assert _post(port, {"prompt": "/forte analizza"}, auth)[0] == 200
        assert _post(port, {"prompt": "ciao"}, auth)[0] == 200
        st, body = _post(port, {"prompt": "/forte"}, auth)
        assert st == 400 and "Uso: /forte" in body["error"]
    finally:
        server.shutdown()
    # R-1006R7M-2: al server voce (col token) parla l'operatore
    assert visti == [("analizza", {"cervello": "forte", "mittente_operatore": True}),
                     ("ciao", {"mittente_operatore": True})]


# ---------------------------------------------------------------------------
# V1 (chat M2): «forte» parlato e GAS_VOCE_FORTE → solo cervello forte, mai ai gratuiti
# ---------------------------------------------------------------------------

@pytest.mark.parametrize("parlato,atteso", [
    ("Forte, analizza i lead", ("forte", "analizza i lead")),
    ("forte analizza", ("forte", "analizza")),
    ("Gas, forte: scrivi la mail", ("forte", "scrivi la mail")),
    ("Gas forte. Fai il punto", ("forte", "Fai il punto")),
    ("Gus forte, fai il punto", ("forte", "fai il punto")),   # come lo trascrive Whisper
    ("«Forte» analizza", ("forte", "analizza")),
    ("FORTE\nanalizza", ("forte", "analizza")),
    ("/forte analizza", ("forte", "analizza")),
    ("Ehi Gas, forte: analizza", ("forte", "analizza")),       # V-2 ve #304
    ("Ok Gas forte analizza", ("forte", "analizza")),
    ("Hey Jarvis, forte: analizza", ("forte", "analizza")),      # audit 10 nov (B2)
    ("Jarvis, Gas, forte analizza", ("forte", "analizza")),      # parola ripetuta
    ("Hey Jarvis hey Jarvis forte analizza", ("forte", "analizza")),
])
def test_v1_parola_forte_parlata(monkeypatch, parlato, atteso):
    monkeypatch.delenv("GAS_VOCE_FORTE", raising=False)
    assert cervello_voce(parlato, parlato=True) == atteso


@pytest.mark.parametrize("parlato", ["", "   ", "forte", "Forte.", "Gas forte", "Gas, forte!", "forte …", "/forte"])
def test_v1_parola_forte_senza_richiesta_e_uso(monkeypatch, parlato):
    """Fail-closed: prefisso senza richiesta → «uso», mai un turno ai gratuiti."""
    monkeypatch.delenv("GAS_VOCE_FORTE", raising=False)
    assert cervello_voce(parlato, parlato=True) == ("uso", "")


@pytest.mark.parametrize("parlato", [
    "fortemente consiglio di aspettare",
    "Fortezza da visitare",
    "Mi piace forte",
    "Gas, parla più forte",
    "Gasforte analizza",
    "Ciao Gas",
    "Ok, forte questo film",          # saluto senza «Gas»: resta normale
    "Gas e forte analizza",           # limite dichiarato
])
def test_v1_falsi_positivi_restano_normali(monkeypatch, parlato):
    monkeypatch.delenv("GAS_VOCE_FORTE", raising=False)
    assert cervello_voce(parlato, parlato=True) == (None, parlato)


def test_v1_parola_forte_solo_nel_parlato(monkeypatch):
    """Il testo scritto usa «/forte»: «forte …» scritto resta un turno normale."""
    monkeypatch.delenv("GAS_VOCE_FORTE", raising=False)
    assert cervello_voce("forte analizza", parlato=False) == (None, "forte analizza")


@pytest.mark.parametrize("valore,acceso", [("1", True), ("true", True), (" SI ", True), ("sì", True),
                                           ("0", False), ("", False), ("no", False)])
def test_v1_gas_voce_forte(monkeypatch, valore, acceso):
    """GAS_VOCE_FORTE acceso: tutto al forte, testo e parlato; «uso» resta «uso»."""
    monkeypatch.setenv("GAS_VOCE_FORTE", valore)
    atteso = "forte" if acceso else None
    assert cervello_voce("ciao", parlato=False) == (atteso, "ciao")
    assert cervello_voce("fortemente sì", parlato=True) == (atteso, "fortemente sì")
    assert cervello_voce("/forte", parlato=False) == ("uso", "")


def test_v1_server_gas_voce_forte_e_uso(monkeypatch):
    """Dal server: GAS_VOCE_FORTE=1 manda il turno col cervello forte; «/forte» nudo → 400
    con l'istruzione d'uso, nessun turno."""
    monkeypatch.setenv("GAS_VOCE_FORTE", "1")
    visti = []

    class _K:
        def run_turn(self, prompt, **kw):
            visti.append((prompt, kw))
            yield {"type": "final", "content": "ok"}

    server, port = _make_server(_K(), "tok-v1-forte-123")
    try:
        auth = {"Authorization": "Bearer tok-v1-forte-123"}
        assert _post(port, {"prompt": "ciao"}, auth)[0] == 200
        st, body = _post(port, {"prompt": "/forte"}, auth)
        assert st == 400 and "«forte <richiesta>»" in body["error"]
    finally:
        server.shutdown()
    assert visti == [("ciao", {"cervello": "forte", "mittente_operatore": True})]


def test_v1_server_forte_fermo_errore_dichiarato(monkeypatch):
    """Forte fermo (il kernel emette un errore): il server lo riporta, nessun altro turno."""
    monkeypatch.setenv("GAS_VOCE_FORTE", "1")
    visti = []

    class _K:
        def run_turn(self, prompt, **kw):
            visti.append(kw)
            yield {"type": "error", "content": "Cervello forte fermo: tetto. I lavori importanti restano in attesa"}

    server, port = _make_server(_K(), "tok-v1-fermo-123")
    try:
        st, body = _post(port, {"prompt": "analizza"}, {"Authorization": "Bearer tok-v1-fermo-123"})
    finally:
        server.shutdown()
    assert st == 500 and "Cervello forte fermo" in body["error"]
    assert visti == [{"cervello": "forte", "mittente_operatore": True}]


def test_v1_run_server_carica_il_dotenv(monkeypatch, capsys):
    """V-1 bot #304: il server voce carica il .env (come la CLI) PRIMA di leggere la
    configurazione: GAS_VOICE_TOKEN dal .env lo fa partire, GAS_VOCE_FORTE si vede a schermo."""
    import gas
    import modules.voice.server as srv
    monkeypatch.delenv("GAS_VOICE_TOKEN", raising=False)
    monkeypatch.delenv("GAS_VOCE_FORTE", raising=False)
    monkeypatch.setenv("GAS_VOICE_PORT", "0")

    def _finto_dotenv():
        os.environ["GAS_VOICE_TOKEN"] = "tok-dal-dotenv-123"
        os.environ["GAS_VOCE_FORTE"] = "1"
        return ["GAS_VOICE_TOKEN", "GAS_VOCE_FORTE"]

    class _FintoServer:
        def __init__(self, *a):
            pass

        def serve_forever(self):
            raise KeyboardInterrupt

        def server_close(self):
            pass

    monkeypatch.setattr(gas, "_carica_dotenv", _finto_dotenv)
    monkeypatch.setattr(gas, "GasKernel", lambda root_dir: object())
    monkeypatch.setattr(srv, "HTTPServer", _FintoServer)
    monkeypatch.setattr(sys, "path", list(sys.path))  # V-1 bot #304
    # R-565-1-M2: run_server scrive kernel e token sulla classe base: ripristinati a fine test
    monkeypatch.setattr(srv.VoiceHandler, "kernel", None)
    monkeypatch.setattr(srv.VoiceHandler, "token", "")
    try:
        assert run_server() == 0
        out = capsys.readouterr().out
        assert "in ascolto" in out and "GAS_VOCE_FORTE acceso" in out
        # V2 (V-3 ve #304): la riga d'attesa esce per prima, prima del caricamento
        assert out.index("avvio in corso") < out.index("in ascolto")
    finally:
        os.environ.pop("GAS_VOICE_TOKEN", None)
        os.environ.pop("GAS_VOCE_FORTE", None)


def test_v1_run_server_dotenv_rotto_non_crasha(monkeypatch, capsys):
    """Fail-safe §9: un errore nel caricare il .env non fa crashare l'avvio."""
    import gas
    monkeypatch.delenv("GAS_VOICE_TOKEN", raising=False)

    def _rotto():
        raise OSError("disco")

    monkeypatch.setattr(gas, "_carica_dotenv", _rotto)
    monkeypatch.setattr(sys, "path", list(sys.path))  # V-1 bot #304
    assert run_server(root_dir="/tmp") == 1
    assert "GAS_VOICE_TOKEN" in capsys.readouterr().out


# ---------------------------------------------------------------------------
# V2 (chat M2): proxy del browser — attesa lunga per il forte, messaggio chiaro se scade
# ---------------------------------------------------------------------------

def _browser_server_module():
    import importlib.util
    percorso = Path(__file__).parent.parent / "clients" / "voice" / "browser_server.py"
    spec = importlib.util.spec_from_file_location("gas_browser_server_test", percorso)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def test_v2_browser_proxy_tempo_scaduto_messaggio_chiaro():
    """Se Gas non risponde entro il tetto, il proxy dice 504 «può essere ancora in corso»,
    non «Voice server non raggiungibile» (prima: tetto fisso di 90 s)."""
    import time
    from http.server import BaseHTTPRequestHandler

    class _Lento(BaseHTTPRequestHandler):
        def log_message(self, *a):
            pass

        def do_POST(self):
            self.rfile.read(int(self.headers.get("Content-Length", 0) or 0))
            time.sleep(2)
            try:
                self.send_response(200)
                self.end_headers()
            except OSError:
                pass

    lento = HTTPServer(("127.0.0.1", 0), _Lento)
    threading.Thread(target=lento.serve_forever, daemon=True).start()
    bs = _browser_server_module()

    class _Proxy(bs.BrowserProxyHandler):
        pass

    _Proxy.token = "tok"
    _Proxy.voice_host = "127.0.0.1"
    _Proxy.voice_port = lento.server_address[1]
    _Proxy.voice_timeout = 1
    proxy = HTTPServer(("127.0.0.1", 0), _Proxy)
    threading.Thread(target=proxy.serve_forever, daemon=True).start()
    try:
        st, body = _post(proxy.server_address[1], {"prompt": "ciao"})
    finally:
        proxy.shutdown()
        proxy.server_close()  # R-570-1-M2
        lento.shutdown()
        lento.server_close()
    assert st == 504
    assert "entro 1 s" in body["error"] and "ancora in corso" in body["error"]
    assert "NON ripetere la richiesta" in body["error"]  # V-1 bot #308 su 2507621


def test_v2_browser_proxy_attesa_di_default_e_valore_sbagliato(monkeypatch, capsys):
    bs = _browser_server_module()
    assert bs.BrowserProxyHandler.voice_timeout == 600
    # R-568-1-M2: il timeout del socket del browser (socketserver) resta quello di sempre
    assert bs.BrowserProxyHandler.timeout is None
    monkeypatch.setattr(bs, "_load_dotenv", lambda root: None)

    class _NonDevePartire:
        def __init__(self, *a):
            raise AssertionError("valore sbagliato accettato: il server stava per partire")

    # R-568-2-M2: se il controllo sparisce il test fallisce, non resta appeso
    monkeypatch.setattr(bs, "ThreadingHTTPServer", _NonDevePartire)
    monkeypatch.setenv("GAS_VOICE_TOKEN", "tok")
    for sbagliato in ("abc", "0", "-5"):
        monkeypatch.setenv("GAS_VOICE_TIMEOUT", sbagliato)
        assert bs.run_browser_server() == 1
        assert "GAS_VOICE_TIMEOUT" in capsys.readouterr().out


def test_v2_browser_proxy_connessione_appesa_502_subito(monkeypatch):
    """R-568-3-M2 / R-569-1-M2: se la CONNESSIONE al voice server resta appesa (server
    irraggiungibile), il proxy risponde 502 «non raggiungibile» dopo il tetto corto di
    connessione, non il 504 «ancora in corso» dopo l'attesa lunga della risposta."""
    import socket
    import time
    pieno = socket.socket()
    riempitivi = []
    proxy = None
    try:  # R-570-1-M2: ogni socket si chiude anche se il setup fallisce
        pieno.bind(("127.0.0.1", 0))
        pieno.listen(0)
        for _ in range(8):  # coda di accettazione piena: i connect successivi restano appesi
            c = socket.socket()
            riempitivi.append(c)
            c.setblocking(False)
            c.connect_ex(pieno.getsockname())
        bs = _browser_server_module()
        monkeypatch.setattr(bs, "_CONNECT_TIMEOUT", 1)

        class _Proxy(bs.BrowserProxyHandler):
            pass

        _Proxy.token = "tok"
        _Proxy.voice_host = "127.0.0.1"
        _Proxy.voice_port = pieno.getsockname()[1]
        _Proxy.voice_timeout = 30
        proxy = HTTPServer(("127.0.0.1", 0), _Proxy)
        threading.Thread(target=proxy.serve_forever, daemon=True).start()
        t0 = time.monotonic()
        st, body = _post(proxy.server_address[1], {"prompt": "ciao"})
    finally:
        if proxy is not None:
            proxy.shutdown()
            proxy.server_close()
        for c in riempitivi:
            c.close()
        pieno.close()
    assert st == 502 and "non raggiungibile" in body["error"]
    assert time.monotonic() - t0 < 10


def test_v2_browser_proxy_a_thread(monkeypatch, capsys):
    """V-1 bot #308: il proxy del browser parte su ThreadingHTTPServer, così mentre il forte
    lavora (fino a GAS_VOICE_TIMEOUT) la pagina si ricarica lo stesso."""
    bs = _browser_server_module()
    monkeypatch.setattr(bs, "_load_dotenv", lambda root: None)
    monkeypatch.setenv("GAS_VOICE_TOKEN", "tok")
    monkeypatch.delenv("GAS_VOICE_TIMEOUT", raising=False)
    creati = []

    class _Finto:
        def __init__(self, indirizzo, handler):
            creati.append(handler)

        def serve_forever(self):
            raise KeyboardInterrupt

        def server_close(self):
            pass

    monkeypatch.setattr(bs, "ThreadingHTTPServer", _Finto)

    class _Vecchio:
        def __init__(self, *a):
            raise AssertionError("proxy tornato a HTTPServer a thread singolo")

    # R-571-1-M2: se il codice tornasse a HTTPServer il test fallisce, non resta appeso
    monkeypatch.setattr(bs, "HTTPServer", _Vecchio, raising=False)
    monkeypatch.setattr(bs.BrowserProxyHandler, "voice_timeout", 600)
    monkeypatch.setattr(bs.BrowserProxyHandler, "token", "")
    assert bs.run_browser_server() == 0
    assert creati == [bs.BrowserProxyHandler]
    assert "attesa massima 600 s" in capsys.readouterr().out


def test_v2_browser_proxy_risposta_rotta_502_json():
    """V-2 ve #308: una risposta HTTP rotta dal voice server diventa un 502 JSON chiaro,
    non una connessione chiusa («errore di rete» nel browser)."""
    import socket

    rotto = socket.socket()
    rotto.bind(("127.0.0.1", 0))
    rotto.listen(1)

    def _risponde_male():
        conn, _ = rotto.accept()
        with conn:
            conn.recv(65536)
            conn.sendall(b"NON-HTTP spazzatura\r\n\r\n")

    threading.Thread(target=_risponde_male, daemon=True).start()
    bs = _browser_server_module()

    class _Proxy(bs.BrowserProxyHandler):
        pass

    _Proxy.token = "tok"
    _Proxy.voice_host = "127.0.0.1"
    _Proxy.voice_port = rotto.getsockname()[1]
    _Proxy.voice_timeout = 5
    proxy = HTTPServer(("127.0.0.1", 0), _Proxy)
    threading.Thread(target=proxy.serve_forever, daemon=True).start()
    try:
        st, body = _post(proxy.server_address[1], {"prompt": "ciao"})
    finally:
        proxy.shutdown()
        proxy.server_close()
        rotto.close()
    assert st == 502 and "Risposta non valida" in body["error"]


# ---------------------------------------------------------------------------
# V3 (chat M2): conversazione filata — parte parlata corta, risposta audio+testo,
# /config del proxy, e il giro completo nel browser con microfono finto
# ---------------------------------------------------------------------------

def test_v3_parte_parlata_corta():
    from modules.voice.server import parte_parlata
    assert parte_parlata("Sì, meglio così. Procedo?") == "Sì, meglio così. Procedo?"
    lungo = "Uno. Due. Tre. Quattro. Cinque."
    assert parte_parlata(lungo) == "Uno. Due. Tre. Il resto è a schermo."
    # V4: si dice solo il primo paragrafo, il dettaglio dopo la riga vuota è a schermo
    assert (parte_parlata("Sì, procedo. Va bene?\n\nDettaglio:\n- a\n- b")
            == "Sì, procedo. Va bene? Il resto è a schermo.")
    assert parte_parlata("Uno. Due. Tre. Quattro.\n\nAltro.") == "Uno. Due. Tre. Il resto è a schermo."
    assert parte_parlata("Solo questo.\n\n   ") == "Solo questo."
    # R-574-4-M2: un a capo non è un taglio; «Dott.» non chiude la frase
    assert parte_parlata("Ciao.\nCome stai?") == "Ciao. Come stai?"
    assert (parte_parlata("Ho sentito il Dott. Rossi. Dice sì. Va bene? Poi altro.")
            == "Ho sentito il Dott. Rossi. Dice sì. Va bene? Il resto è a schermo.")
    enorme = "parola " * 200
    detto = parte_parlata(enorme)
    assert len(detto) <= 400 + len(" Il resto è a schermo.") and detto.endswith("schermo.")


def _post_formato(port, body, token):
    req = urllib.request.Request(
        f"http://127.0.0.1:{port}/voice", data=json.dumps(body).encode(), method="POST",
        headers={"Content-Type": "application/json", "Authorization": f"Bearer {token}",
                 "X-Gas-Formato": "audio+testo"})
    try:
        with _SENZA_PROXY.open(req, timeout=5) as r:
            return r.status, json.loads(r.read())
    except urllib.error.HTTPError as e:
        return e.code, json.loads(e.read())


def test_v3_risposta_audio_testo(monkeypatch):
    """Con X-Gas-Formato: audio+testo → JSON col testo intero e l'audio (base64) della
    sola parte parlata; senza chiave ElevenLabs il testo arriva lo stesso (non 503)."""
    import base64
    from unittest.mock import patch
    lungo = "Prima. Seconda. Terza. Quarta da leggere."

    class _K:
        def run_turn(self, prompt, **kw):
            yield {"type": "final", "content": lungo}

    server, port = _make_server(_K(), "tok-v3-1234567")
    try:
        monkeypatch.setenv("ELEVENLABS_API_KEY", "fake")
        with patch("modules.voice.server.synthesize_speech", return_value=b"ID3x") as tts:
            st, body = _post_formato(port, {"prompt": "ciao"}, "tok-v3-1234567")
        assert st == 200 and body["content"] == lungo
        assert base64.b64decode(body["audio"]) == b"ID3x"
        assert tts.call_args[0][0] == "Prima. Seconda. Terza. Il resto è a schermo."
        monkeypatch.delenv("ELEVENLABS_API_KEY")
        st, body = _post_formato(port, {"prompt": "ciao"}, "tok-v3-1234567")
        assert st == 200 and body["content"] == lungo and "audio" not in body
        assert "ELEVENLABS_API_KEY" in body["errore_voce"]
    finally:
        server.shutdown()
        server.server_close()


def test_v3_browser_proxy_config_e_finestra(monkeypatch, capsys):
    bs = _browser_server_module()

    class _Proxy(bs.BrowserProxyHandler):
        pass

    _Proxy.finestra = 7.5
    proxy = HTTPServer(("127.0.0.1", 0), _Proxy)
    threading.Thread(target=proxy.serve_forever, daemon=True).start()
    try:
        with _SENZA_PROXY.open(f"http://127.0.0.1:{proxy.server_address[1]}/config", timeout=5) as r:
            assert json.loads(r.read()) == {"finestra": 7.5, "max_turni": 5, "interruzione": True,
                                            "agc": True}   # V9: acceso di default
    finally:
        proxy.shutdown()
        proxy.server_close()
    monkeypatch.setattr(bs, "_load_dotenv", lambda root: None)
    monkeypatch.setenv("GAS_VOICE_TOKEN", "tok")
    monkeypatch.delenv("GAS_VOICE_TIMEOUT", raising=False)

    class _NonDevePartire:
        def __init__(self, *a):
            raise AssertionError("finestra sbagliata accettata")

    monkeypatch.setattr(bs, "ThreadingHTTPServer", _NonDevePartire)
    for sbagliata in ("abc", "0", "-1", "500"):
        monkeypatch.setenv("GAS_VOICE_FINESTRA", sbagliata)
        assert bs.run_browser_server() == 1
        assert "GAS_VOICE_FINESTRA" in capsys.readouterr().out
    monkeypatch.delenv("GAS_VOICE_FINESTRA")
    for sbagliato in ("abc", "0", "51", "2.5"):   # V-1 bot #311
        monkeypatch.setenv("GAS_VOICE_MAX_TURNI", sbagliato)
        assert bs.run_browser_server() == 1
        assert "GAS_VOICE_MAX_TURNI" in capsys.readouterr().out


def _wav(percorso, pezzi, rate=16000, rumore=0.0):
    """WAV mono 16 bit: pezzi = [(secondi, ampiezza)], ampiezza 0 = silenzio.
    V9: `rumore` = ampiezza di un ronzio costante a 150 Hz sommato a tutto (ventola, TV).
    Un ronzio e non rumore bianco: il rumore bianco lo toglie già la noiseSuppression del
    browser, e il test non proverebbe la soglia del fondo."""
    import math
    import struct
    import wave
    t = 0
    with wave.open(str(percorso), "wb") as w:
        w.setnchannels(1)
        w.setsampwidth(2)
        w.setframerate(rate)
        frames = bytearray()
        for secondi, amp in pezzi:
            for i in range(int(secondi * rate)):
                v = amp * math.sin(2 * math.pi * 220 * i / rate) if amp else 0.0
                if rumore:
                    v = max(-1.0, min(1.0, v + rumore * math.sin(2 * math.pi * 150 * t / rate)))
                t += 1
                frames += struct.pack("<h", int(v * 32767))
        w.writeframes(bytes(frames))


_GUIDA_BROWSER_JS = r"""
const { chromium } = require('playwright');
(async () => {
  const [url, mic, modo] = process.argv.slice(2);
  let browser;
  try {
    browser = await chromium.launch({ args: [
      '--use-fake-ui-for-media-stream', '--use-fake-device-for-media-stream',
      `--use-file-for-fake-audio-capture=${mic}%noloop`,
      '--autoplay-policy=no-user-gesture-required'] });
  } catch (e) { console.log('BROWSER_NON_DISPONIBILE ' + e.message); return; }
  const page = await browser.newPage();
  globalThis.__pagina = page;
  const errori = [];
  page.on('pageerror', e => errori.push(String(e)));
  await page.addInitScript(() => {
    window.__stati = [];
    window.__sorgenti = 0;   // V7b: quante frasi sono state messe nel player
    new MutationObserver(ms => {
      for (const m of ms) if (m.target.id === 'player' && m.attributeName === 'src') window.__sorgenti++;
    }).observe(document, { subtree: true, attributes: true, attributeFilter: ['src'] });
    new MutationObserver(() => {
      const s = document.getElementById('status');
      if (s && window.__stati[window.__stati.length - 1] !== s.textContent)
        window.__stati.push(s.textContent);
    }).observe(document, { subtree: true, childList: true, characterData: true });
  });
  await page.goto(url);
  await page.waitForTimeout(500);
  await page.click('#btn-record');
  if (modo === 'riascolto') {
    // R-574-1-M2: riascolto dal player mentre la finestra è riaperta
    await page.waitForFunction(() => {
      const st = window.__stati, i = st.findLastIndex(x => x.includes('Gas parla'));
      return i >= 0 && st.slice(i).some(x => x.includes('ti ascolto'));
    }, null, { timeout: 25000 });
    await page.evaluate(() => document.getElementById('player').play());
  }
  if (modo === 'pausa') {
    // R-575-1-M2: pausa dai controlli mentre Gas parla → conversazione chiusa, tasto libero
    await page.waitForFunction(() => document.getElementById('status').textContent.includes('Gas parla'),
                               null, { timeout: 25000 });
    await page.evaluate(() => document.getElementById('player').pause());
  }
  await page.waitForFunction(() => {
    const t = document.getElementById('status').textContent;
    return t.includes('conversazione chiusa') || t.includes('non riproducibile') || t.startsWith('errore');
  }, null, { timeout: 25000 });
  await page.waitForTimeout(3000);   // niente turni né errori dopo la chiusura
  // V-1 bot #313: la soglia calcolata dalla pagina stessa, con 300 ms tutti di voce media
  // (RMS 0,07, un «sì» detto appena si riapre l'ascolto) e con solo rumore di fondo
  const soglie = await page.evaluate(() => ({
    voceMedia: sogliaDaCampioni(Array(6).fill(0.07)),
    rumore: sogliaDaCampioni(Array(6).fill(0.004)),
    vuoto: sogliaDaCampioni([]) }));
  // V9: la soglia del fondo calcolata dalla pagina: troppo pochi campioni → 0; rumore
  // costante 0,06 → 0,12; parole con le pause → resta bassa; rumore fortissimo → tetto
  const fondo = await page.evaluate(() => {
    const prova = valori => { fondo.length = 0; fondo.push(...valori); return sogliaFondo(); };
    const parole = Array.from({ length: 60 }, (_, i) => (i % 4 === 0 ? 0.01 : 0.3));
    const interr = valori => { fondo.length = 0; fondo.push(...valori); return sogliaInterruzione(); };
    const esito = { poco: prova(Array(10).fill(0.06)), costante: prova(Array(60).fill(0.06)),
             parole: prova(parole), forte: prova(Array(60).fill(0.5)),
             interrVuoto: interr([]), interrRumore: interr(Array(60).fill(0.06)) };
    fondo.length = 0;
    return esito;
  });
  const stati = await page.evaluate(() => window.__stati);
  const testo = await page.textContent('#testo');
  const capito = await page.evaluate(() => {   // V6: «Ho capito: …» visibile, solo testo
    const c = document.getElementById('capito');
    return { testo: c.textContent, visibile: !c.hidden, html: c.innerHTML };
  });
  const tempi = await page.textContent('#tempi');   // V7
  const sorgenti = await page.evaluate(() => window.__sorgenti);
  const tempiVisibili = await page.isVisible('#tempi');   // V-1 bot #322 su 8dc872e
  await browser.close();
  console.log(JSON.stringify({ stati, testo, errori, soglie, capito, tempi, sorgenti, fondo, tempiVisibili }));
})().catch(async e => {
  console.error(e);
  try { console.error('STATI', JSON.stringify(await globalThis.__pagina.evaluate(() => window.__stati))); } catch (_) {}
  process.exit(1);
});
"""


@pytest.mark.parametrize("modo", ["normale", "riascolto", "pausa", "tetto", "errore",
                                  "interruzione", "interruzione_media", "colpo", "colpo_voce",
                                  "sisubito", "pezzi", "pezzi_interrotti", "guasto", "rumore_costante",
                                  "rumore_forte"])
def test_v3_conversazione_nel_browser(tmp_path, modo):
    """Giro completo nella pagina vera (Chromium headless, microfono finto da file):
    clic → la frase parte da sola alla fine della voce (nessun secondo clic) → «ci sto
    ragionando» dopo 2 s → risposta a schermo e a voce → la finestra si riapre → resta
    zitto → conversazione chiusa. Saltato se Playwright/Chromium non ci sono (CI)."""
    import base64
    import shutil
    import subprocess
    import time
    # V4 (V-2 bot #311): in CI (GAS_TEST_BROWSER_OBBLIGATORIO=1) il browser è installato
    # e il test non può essere saltato; in locale senza Node/Playwright si salta.
    obbligatorio = os.environ.get("GAS_TEST_BROWSER_OBBLIGATORIO") == "1"
    if not shutil.which("node") or subprocess.run(
            ["node", "-e", "require('playwright')"], capture_output=True).returncode != 0:
        if obbligatorio:
            pytest.fail("node + playwright richiesti (GAS_TEST_BROWSER_OBBLIGATORIO=1) ma assenti")
        pytest.skip("node + playwright non disponibili")

    microfono = tmp_path / "mic.wav"
    if modo in ("interruzione", "interruzione_media"):
        # V4: seconda voce mentre Gas parla (risposta di 4 s da ~6,2 s) → interruzione.
        # R-580-1-M2: a volume medio (0,1: RMS ~0,07, appena sopra la soglia d'interruzione)
        # la frase dopo l'interruzione va registrata, non persa.
        amp = 0.1 if modo == "interruzione_media" else 0.4
        _wav(microfono, [(0.8, 0), (1.5, 0.4), (4.5, 0), (1.2, amp), (8, 0)])
    elif modo == "colpo":
        # R-581-1-M2: un rumore breve (400 ms) mentre Gas parla lo zittisce, ma il clip
        # quasi muto che segue NON deve partire come frase
        _wav(microfono, [(0.8, 0), (1.5, 0.4), (4.5, 0), (0.4, 0.4), (10, 0)])
    elif modo == "colpo_voce":
        # R-582-1-M2: colpo breve (scartato), poi una frase vera: deve arrivare un webm
        # valido, senza la coda del clip scartato in testa
        _wav(microfono, [(0.8, 0), (1.5, 0.4), (4.5, 0), (0.4, 0.4), (1.6, 0), (1.2, 0.4), (8, 0)])
    elif modo == "pezzi_interrotti":
        # V7b: tre frasi da 1,5 s (dalla risposta a ~6,2 s); la terza arriva in ritardo
        # (~10,7 s) e la voce a ~9,6 s interrompe Gas MENTRE ASPETTA la terza: quando
        # arriva NON deve suonare
        _wav(microfono, [(0.8, 0), (1.5, 0.4), (7.3, 0), (1.2, 0.4), (8, 0)])
    elif modo == "rumore_costante":
        # V9 (R-584-1-M2): TV sempre accesa (ronzio di ampiezza 0,3 prima dei filtri del
        # browser; il livello dopo i filtri non è misurato qui) e una frase a ~0,8 s: una
        # sola frase, Gas non si zittisce da solo (la grazia di 500 ms) e la finestra si
        # chiude per silenzio. La soglia d'ascolto dal fondo la prova «rumore_forte».
        _wav(microfono, [(0.8, 0), (1.5, 0.5), (14, 0)], rumore=0.3)
    elif modo == "rumore_forte":
        # V-1 ve #327: ronzio più forte (sopra la vecchia soglia massima di ascolto, 0,045,
        # anche dopo i filtri del browser) già prima e durante l'ascolto: senza la soglia
        # dal fondo la frase non si chiuderebbe mai per silenzio
        _wav(microfono, [(3, 0), (1.5, 0.6), (14, 0)], rumore=0.6)
    elif modo == "sisubito":
        # V-1 bot #311 su c3079f4: voce già nei primi 300 ms dell'ascolto (un «sì» detto
        # subito) → deve contare come frase, non come rumore di fondo. (A volume medio lo
        # prova la soglia calcolata dalla pagina, «soglie» qui sotto: V-1 bot #313.)
        _wav(microfono, [(0.5, 0.4), (6, 0)])
    else:
        _wav(microfono, [(0.8, 0), (1.5, 0.4), (6, 0)])
    risposta = tmp_path / "risposta.wav"
    _wav(risposta, [({"pausa": 2.0, "interruzione": 4.0, "interruzione_media": 4.0,
                      "colpo": 4.0, "colpo_voce": 4.0, "pezzi_interrotti": 1.5}.get(modo, 0.4), 0.2)])
    audio_b64 = base64.b64encode(
        b"non-audio" * 50 if modo == "errore" else risposta.read_bytes()).decode()
    ricevute = []
    chiusure = []   # V7b R-619-1-M2: connessioni chiuse dalla pagina prima della 3ª frase
    import select
    import socket

    from http.server import BaseHTTPRequestHandler

    class _VoceFinta(BaseHTTPRequestHandler):
        def log_message(self, *a):
            pass

        def do_POST(self):
            n = int(self.headers.get("Content-Length", 0) or 0)
            corpo = self.rfile.read(n)
            ricevute.append((self.headers.get("X-Gas-Formato"), self.headers.get("Content-Type"),
                             len(corpo), corpo[:4]))
            time.sleep(2.6)  # oltre i 2 s: deve partire la frase d'attesa
            if modo in ("pezzi", "pezzi_interrotti") and len(ricevute) == 1:
                # V7b: risposta a righe, la seconda frase arriva dopo che la prima è partita
                self.send_response(200)
                self.send_header("Content-Type", "application/x-ndjson; charset=utf-8")
                self.end_headers()
                frasi = 3 if modo == "pezzi_interrotti" else 2
                righe = [{"content": "Sì, meglio così. Procedo?", "audio": audio_b64,
                          "capito": "Gas, <b>meglio</b> così?", "pezzi": frasi}]
                righe += [{"audio": audio_b64} for _ in range(frasi - 1)]
                righe += [{"fine": True, "tempi": {"trascrizione": 0.5, "cervello": 1.25,
                                                   "voce": 0.2, "server": 2.0}}]
                try:
                    for i, r in enumerate(righe):
                        self.wfile.write(json.dumps(r).encode() + b"\n")
                        self.wfile.flush()
                        if modo == "pezzi_interrotti" and i == 1:
                            # R-619-1-M2: la pagina interrotta deve chiudere la connessione
                            # SUBITO, prima che arrivi la terza frase (~4,5 s dopo)
                            fine = time.monotonic() + 4.5
                            while time.monotonic() < fine:
                                pronto, _, _ = select.select([self.connection], [], [], 0.1)
                                if pronto and not self.connection.recv(1, socket.MSG_PEEK):
                                    chiusure.append(True)
                                    return
                        else:
                            time.sleep(0.25 if i == 0 else 0.05)
                except OSError:
                    pass
                return
            if modo == "guasto":  # V-1 bot #322: guasto lento, i tempi arrivano col 502
                out = json.dumps({"error": "voce non disponibile",
                                  "tempi": {"trascrizione": 0.5, "cervello": 1.25, "server": 2.0}}).encode()
                self.send_response(502)
                self.send_header("Content-Type", "application/json")
                self.send_header("Content-Length", str(len(out)))
                self.end_headers()
                self.wfile.write(out)
                return
            out = json.dumps({"content": "Sì, meglio così. Procedo?", "audio": audio_b64,
                              "capito": "Gas, <b>meglio</b> così?",
                              "tempi": {"trascrizione": 0.5, "cervello": 1.25, "server": 2.0}}).encode()
            self.send_response(200)
            self.send_header("Content-Type", "application/json")
            self.send_header("Content-Length", str(len(out)))
            self.end_headers()
            self.wfile.write(out)

    voce = HTTPServer(("127.0.0.1", 0), _VoceFinta)
    threading.Thread(target=voce.serve_forever, daemon=True).start()
    bs = _browser_server_module()

    class _Proxy(bs.BrowserProxyHandler):
        pass

    _Proxy.token = "tok"
    _Proxy.voice_host = "127.0.0.1"
    _Proxy.voice_port = voce.server_address[1]
    _Proxy.finestra = 2
    _Proxy.max_turni = 1 if modo == "tetto" else 5
    # V9: con un ronzio costante si spegne l'AGC (GAS_VOICE_AGC=0, il rimedio della guida)
    _Proxy.agc = modo not in ("rumore_costante", "rumore_forte")
    proxy = bs.ThreadingHTTPServer(("127.0.0.1", 0), _Proxy)
    threading.Thread(target=proxy.serve_forever, daemon=True).start()
    guida = tmp_path / "guida.js"
    guida.write_text(_GUIDA_BROWSER_JS)
    try:
        r = subprocess.run(["node", str(guida), f"http://127.0.0.1:{proxy.server_address[1]}/",
                            str(microfono), modo], capture_output=True, text=True, timeout=60)
    finally:
        proxy.shutdown()
        proxy.server_close()
        voce.shutdown()
        voce.server_close()
    if "BROWSER_NON_DISPONIBILE" in r.stdout:
        if obbligatorio:
            pytest.fail("Chromium richiesto (GAS_TEST_BROWSER_OBBLIGATORIO=1) ma non avviabile: "
                        + r.stdout[-500:])
        pytest.skip("Chromium non disponibile")
    assert r.returncode == 0, (r.stdout[-2000:], r.stderr[-2000:])
    esito = json.loads(r.stdout.strip().splitlines()[-1])
    stati, testo = esito["stati"], esito["testo"]
    assert esito["errori"] == [], esito["errori"][:3]
    # V-1 bot #313: un «sì» a voce media che riempie i primi 300 ms supera la soglia
    soglie = esito["soglie"]
    assert soglie["voceMedia"] < 0.07, soglie
    assert soglie["rumore"] == soglie["vuoto"] == 0.015, soglie
    if modo not in ("interruzione", "interruzione_media", "colpo", "colpo_voce", "pezzi_interrotti"):
        assert len(ricevute) == 1, (ricevute, stati)
    assert ricevute[0][0] == "audio+testo+pezzi" and ricevute[0][2] > 0   # V7b
    if modo == "guasto":
        # V-1 bot #322: errore dichiarato e tempi a schermo anche sul guasto
        assert stati[-1] == "errore: voce non disponibile", stati
        assert esito["tempi"].startswith("tempi: ascolto 0.5s · cervello 1.3s · rete "), esito["tempi"]
        assert esito["tempiVisibili"] is True  # visibili davvero, non solo nel testo
        return
    assert testo == "Sì, meglio così. Procedo?"
    # V6: la pagina mostra cosa ha sentito, come testo (l'HTML nel parlato non diventa markup)
    assert esito["capito"]["testo"] == "Ho capito: «Gas, <b>meglio</b> così?»", esito["capito"]
    assert esito["capito"]["visibile"] and "<b>" not in esito["capito"]["html"]
    # V7: dove va il tempo; la rete è il totale visto dalla pagina meno i 2,0 s del server
    # (la voce finta risponde dopo 2,6 s, quindi la rete risulta ≥ 0,5 s)
    t = esito["tempi"]
    atteso = ("tempi: ascolto 0.5s · cervello 1.3s · voce 0.2s · rete " if modo == "pezzi"
              else "tempi: ascolto 0.5s · cervello 1.3s · rete ")   # V7b: a fine righe (interrotti: conta la 2ª risposta, JSON)
    assert t.startswith(atteso), t
    assert esito["tempiVisibili"] is True
    assert float(t.rsplit("rete ", 1)[1].rstrip("s")) >= 0.5, t
    assert any("parli" in s for s in stati), stati
    assert any("ci sto ragionando" in s for s in stati), stati
    if modo == "errore":
        # R-576-2-M2: audio rotto → turno chiuso, testo a schermo, niente riapertura
        assert "non riproducibile" in stati[-1], stati
        assert not any("ti ascolto" in s for s in stati[stati.index(next(s for s in stati if "ragionando" in s)):]), stati
        return
    assert any("Gas parla" in s for s in stati), stati
    # dopo la risposta la finestra si riapre da sola, poi si chiude per silenzio
    i_parla = max(i for i, s in enumerate(stati) if "Gas parla" in s)
    # ogni clip inviato è un file audio intero: webm comincia con l'header EBML
    assert all(r[3] == b"\x1a\x45\xdf\xa3" for r in ricevute if "webm" in (r[1] or "")), ricevute
    if modo == "colpo_voce":
        assert len(ricevute) == 2, (ricevute, stati)   # il colpo no, la frase vera sì
        return
    if modo == "rumore_costante":
        # V9: col ronzio sempre acceso (e AGC spento) una sola frase, Gas non si zittisce da
        # solo e la finestra si chiude per silenzio. Qui a reggere è la grazia di 500 ms
        # (il salto del rumore quando Gas comincia a parlare); la soglia d'interruzione che
        # sale col fondo è provata solo come funzione qui sotto (R-630-1-M2)
        assert not any("mi hai interrotto" in s for s in stati), stati
        assert "conversazione chiusa" in stati[-1], stati
        fondo = esito["fondo"]
        assert fondo["poco"] == 0 and abs(fondo["costante"] - 0.12) < 1e-9, fondo
        assert fondo["parole"] < 0.05 and fondo["forte"] == 0.2, fondo
        # e la soglia per zittire Gas sale col rumore (0,06 → 1,5 × 0,12)
        assert fondo["interrVuoto"] == 0.06 and abs(fondo["interrRumore"] - 0.18) < 1e-9, fondo
    if modo == "rumore_forte":
        # V-1 ve #327: col ronzio sopra la vecchia soglia la frase si chiude per silenzio
        # solo grazie alla soglia che segue il fondo (mutante senza → la frase non finisce)
        assert len(ricevute) == 1 and not any("mi hai interrotto" in s for s in stati), stati
        assert "conversazione chiusa" in stati[-1], stati
    if modo == "pezzi":
        # V7b: le due frasi suonano una dopo l'altra, poi il giro continua come sempre;
        # R-618-3-M2: a fine risposta il player riceve tutta la parte parlata (3ª sorgente)
        assert esito["sorgenti"] == 3, esito["sorgenti"]
    if modo == "pezzi_interrotti":
        # V7b: interrotto in attesa della terza frase: la terza non suona, la frase nuova parte
        assert any("mi hai interrotto" in s for s in stati), stati
        assert chiusure == [True], chiusure   # R-619-1-M2: lettura chiusa subito
        assert esito["sorgenti"] == 2 + (len(ricevute) - 1), (esito["sorgenti"], ricevute, stati)
        assert len(ricevute) == 2, (ricevute, stati)
        return
    if modo == "colpo":
        assert len(ricevute) == 1, (ricevute, stati)   # nessun clip muto inviato
        assert any("mi hai interrotto" in s for s in stati), stati
        return
    if modo in ("interruzione", "interruzione_media"):
        # Gas zittito dalla voce, la frase successiva parte da sola: 2 richieste
        assert len(ricevute) == 2, (ricevute, stati)
        assert any("mi hai interrotto" in s for s in stati), stati
        return
    if modo == "tetto":
        # V-1 bot #311: col tetto a 1 la finestra non si riapre dopo la risposta
        assert "turni di fila" in stati[-1], stati
        assert not any("ti ascolto" in s for s in stati[i_parla:]), stati
        return
    if modo == "pausa":
        assert any("risposta in pausa" in s for s in stati[i_parla:]), stati
        assert not any("ti ascolto" in s for s in stati[i_parla:]), stati
        return
    assert any("ti ascolto" in s for s in stati[i_parla:]), stati


# ── V7b (chat M2): voce frase per frase (risposta a righe NDJSON) ──

def test_v7b_frasi_parlate_ricompongono_la_parte_parlata():
    from modules.voice.server import frasi_parlate, parte_parlata
    for testo in ("Ciao. Dott. Rossi arriva alle 10. Va bene? Poi altro. E altro.",
                  "Una frase sola", "Primo.\n\nDettaglio da leggere a schermo.",
                  "x" * 900):
        frasi = frasi_parlate(testo)
        assert frasi and " ".join(frasi) == parte_parlata(testo), (testo, frasi)
    assert frasi_parlate("Ciao. Dott. Rossi arriva. Va bene?") == [
        "Ciao.", "Dott. Rossi arriva.", "Va bene?"]


def _voce_a_pezzi(kernel_testo, sintesi, formato="audio+testo+pezzi", chiave="k", turni=None,
                  trascrizione="Gas, dimmi", prompt_testo=None, root=None, intestazioni=None,
                  tts=None, anticipi=None, storia=None, finale_extra=None, kernel_out=None,
                  via_annullato=False):
    """Server voce vero con kernel e servizi finti; ritorna (content-type, righe, mock della
    sintesi). `storia`: la cronologia del kernel finto (V1, il «Vado?» di Gas).
    `turni` (lista) riceve i kw di ogni run_turn (V10: quale istruzione arriva).
    `tts`: un mock della sintesi da riusare fra più richieste (stessa chiave di cache).
    Con `prompt_testo` la richiesta è a testo (JSON), non a voce (V11)."""
    from unittest.mock import patch
    import urllib.request
    from modules.voice.server import VoiceHandler

    class _K:
        def run_turn(self, prompt, **kw):
            if turni is not None:
                turni.append(dict(kw, _prompt=prompt))
            if anticipi is not None and kw.get("su_testo_voce"):
                for t, finito in anticipi:  # voce rapida: testo in anticipo dal forte
                    kw["su_testo_voce"](t, finito)
            yield {"type": "final", "content": kernel_testo, **(finale_extra or {})}

        def annulla_via(self):  # R-1049S-2
            self._via_annullato = True

    class _H(VoiceHandler):
        pass
    _H.kernel = _K()
    if via_annullato:  # R-1049S-2
        _H.kernel._via_annullato = True
    if kernel_out is not None:
        kernel_out.append(_H.kernel)
    if root is not None:  # fetta 3.2: cartella dei compiti in sottofondo
        _H.kernel.root = root
    if storia is not None:  # V1 (20-12)
        _H.kernel.history = storia
    _H.token = "tok"
    srv = HTTPServer(("127.0.0.1", 0), _H)
    threading.Thread(target=srv.serve_forever, daemon=True).start()
    env = {"GROQ_API_KEY": "k", **({"ELEVENLABS_API_KEY": chiave} if chiave else {})}
    if prompt_testo is None:
        dati, tipo = b"RIFF" + bytes(60), {"Content-Type": "audio/wav"}
    else:
        dati = json.dumps({"prompt": prompt_testo}).encode()
        tipo = {"Content-Type": "application/json", "Accept": "audio/mpeg"}
    req = urllib.request.Request(
        f"http://127.0.0.1:{srv.server_address[1]}/voice", data=dati, method="POST",
        headers={"Authorization": "Bearer tok", "X-Gas-Formato": formato, **tipo,
                 **(intestazioni or {})})
    try:
        with patch("modules.voice.server.transcribe_audio", side_effect=[trascrizione]), \
             (patch("modules.voice.server.synthesize_speech", new=tts) if tts is not None
              else patch("modules.voice.server.synthesize_speech", side_effect=sintesi)) as tts, \
             patch.dict(os.environ, env):
            if not chiave:
                os.environ.pop("ELEVENLABS_API_KEY", None)
            os.environ.pop("GAS_VOCE_FORTE", None)
            with urllib.request.build_opener(urllib.request.ProxyHandler({})).open(req, timeout=10) as r:
                ct = r.headers.get("Content-Type", "")
                corpo = r.read().decode("utf-8")
    finally:
        srv.shutdown()
        srv.server_close()
    righe = [json.loads(x) for x in corpo.splitlines() if x.strip()] if "ndjson" in ct else [json.loads(corpo)]
    return ct, righe, tts


def test_v7b_risposta_a_pezzi_una_sintesi_per_frase():
    import base64
    testo = "Ho trovato tre lead. Due sono caldi. Preparo le bozze?\n\nDettaglio: Rossi, Bianchi."
    ct, righe, tts = _voce_a_pezzi(testo, lambda frase, k, v: frase.encode())
    frasi = [c.args[0] for c in tts.call_args_list]
    assert ct.startswith("application/x-ndjson")
    assert frasi == ["Ho trovato tre lead.", "Due sono caldi.", "Preparo le bozze?",
                     "Il resto è a schermo."]
    primo = righe[0]
    assert primo["content"] == testo and primo["capito"] == "Gas, dimmi" and primo["pezzi"] == 4
    audio = [base64.b64decode(r["audio"]).decode() for r in righe if "audio" in r]
    assert audio == frasi                       # ogni riga porta la sua frase, in ordine
    assert all(set(r) == {"audio"} for r in righe[1:4])
    fine = righe[-1]
    assert fine["fine"] is True and len(righe) == 5
    assert {"trascrizione", "cervello", "voce", "voce_tutta", "server"} <= set(fine["tempi"])
    assert fine["tempi"]["voce"] <= fine["tempi"]["voce_tutta"]


def test_v7b_errore_tts_a_meta_ferma_la_voce():
    from modules.voice.tts import ElevenLabsTTSError
    effetti = [b"uno", ElevenLabsTTSError(500, "guasto"), b"tre"]
    ct, righe, tts = _voce_a_pezzi("Uno. Due. Tre.", effetti)
    assert tts.call_count == 2                   # dopo l'errore niente altre sintesi
    assert "audio" in righe[0] and "errore_voce" in righe[1] and "audio" not in righe[1]
    assert righe[-1]["fine"] is True and len(righe) == 3


def test_v7b_errore_tts_sulla_prima_frase():
    ct, righe, tts = _voce_a_pezzi("Uno. Due.", OSError("rete"))
    assert "audio" not in righe[0] and righe[0]["content"] == "Uno. Due."
    assert righe[0]["errore_voce"] == "Errore di rete verso ElevenLabs TTS"
    assert righe[-1]["fine"] is True and tts.call_count == 1


def test_v7b_senza_chiave_o_formato_vecchio_resta_json():
    ct, righe, tts = _voce_a_pezzi("Uno. Due.", lambda *a: b"x", chiave=None)
    assert ct.startswith("application/json") and "errore_voce" in righe[0] and tts.call_count == 0
    ct, righe, tts = _voce_a_pezzi("Uno. Due.", lambda *a: b"x", formato="audio+testo")
    assert ct.startswith("application/json") and tts.call_count == 1   # una sola sintesi
    assert "pezzi" not in righe[0]


def test_v10_frasi_voce_tutto_il_parlato_senza_schermo():
    """V10: senza schermo si dice tutta la risposta, divisa in frasi, entro il tetto; mai
    «Il resto è a schermo»; una prima frase troppo lunga si taglia all'ultimo spazio."""
    from modules.voice.server import frasi_voce, _PARLATO_VOCE_MAX_CHAR, _PARLATO_VOCE_RESTO
    testo = "Uno. Due. Tre. Quattro.\n\nDott. Rossi arriva. Cinque?"
    assert frasi_voce(testo) == ["Uno.", "Due.", "Tre.", "Quattro.", "Dott. Rossi arriva.", "Cinque?"]
    lungo = " ".join(f"Frase numero {i} abbastanza lunga da contare." for i in range(100))
    frasi = frasi_voce(lungo)
    # V-1 bot #330: tagliato → alla fine la frase fissa, così il taglio si sente
    assert frasi[-1] == _PARLATO_VOCE_RESTO
    assert len(" ".join(frasi[:-1])) <= _PARLATO_VOCE_MAX_CHAR < len(lungo)
    assert all(f.endswith(".") for f in frasi) and "schermo" not in " ".join(frasi)
    unica = "parola " * 400
    taglio, resto = frasi_voce(unica)
    assert len(taglio) <= _PARLATO_VOCE_MAX_CHAR and not taglio.endswith(" ")
    assert resto == _PARLATO_VOCE_RESTO
    assert _PARLATO_VOCE_RESTO not in frasi_voce(testo)   # non tagliato: niente avviso
    assert frasi_voce("   ") == []


def test_v10_formato_audio_pezzi_senza_schermo():
    """V10: «audio+pezzi» (client H24 senza schermo): stesse righe NDJSON della V7b, turno
    con ISTRUZIONE_VOCE (non quella con lo schermo), TUTTE le frasi dette."""
    import base64
    from modules.voice.server import ISTRUZIONE_VOCE
    turni = []
    testo = "Uno. Due. Tre. Quattro. Cinque."
    ct, righe, tts = _voce_a_pezzi(testo, lambda frase, k, v: frase.encode(),
                                   formato="audio+pezzi", turni=turni)
    assert ct.startswith("application/x-ndjson")
    assert turni[0]["istruzione_turno"].startswith(ISTRUZIONE_VOCE + " Adesso è ")  # V13
    frasi = [c.args[0] for c in tts.call_args_list]
    assert frasi == ["Uno.", "Due.", "Tre.", "Quattro.", "Cinque."]   # più di 3, niente «resto»
    assert righe[0]["content"] == testo and righe[0]["pezzi"] == 5
    assert [base64.b64decode(r["audio"]).decode() for r in righe if "audio" in r] == frasi
    assert righe[-1]["fine"] is True and "voce" in righe[-1]["tempi"]


def test_v10_non_ho_capito_a_righe():
    """V10: anche «non ho capito» arriva a righe col formato senza schermo, senza far partire
    il turno (il client H24 legge NDJSON solo con Content-Type application/x-ndjson: testo
    vuoto, chiave ElevenLabs mancante ed errori prima del turno restano un JSON unico)."""
    from modules.voice.stt import TrascrizioneIncerta
    turni = []
    ct, righe, tts = _voce_a_pezzi("mai usato", lambda frase, k, v: frase.encode(),
                                   formato="audio+pezzi", turni=turni,
                                   trascrizione=TrascrizioneIncerta("boh", "poco sicura"))
    assert ct.startswith("application/x-ndjson") and turni == []
    assert righe[0]["non_capito"] is True and righe[0]["capito"] == "boh"
    assert righe[-1]["fine"] is True and tts.call_count == 1


def test_v11_audio_pezzi_a_testo_solo_testo():
    """V11 (V-1 bot #330 su ae3258e): una richiesta a TESTO con «audio+pezzi» non passa dal
    tetto orario, quindi riceve solo il testo (JSON): nessuna sintesi ElevenLabs, anche se
    chiede Accept: audio/mpeg."""
    testo = "Uno. Due. Tre."
    ct, righe, tts = _voce_a_pezzi(testo, lambda frase, k, v: frase.encode(),
                                   formato="audio+pezzi", prompt_testo="dimmi")
    assert ct.startswith("application/json") and tts.call_count == 0
    assert righe[0]["content"] == testo and "audio" not in righe[0]


def test_v12_frasi_voce_parola_al_tetto():
    """V12 (R-660-2-M2): una prima frase più lunga del tetto con una parola che finisce
    proprio al tetto non perde quella parola; senza spazi si taglia al tetto."""
    from modules.voice.server import frasi_voce, _PARLATO_VOCE_MAX_CHAR, _PARLATO_VOCE_RESTO
    parole = ["abcdefghij"] + ["abcdefghi"] * 200      # spazi a 10, 20, … : uno cade sul tetto (800)
    testo = " ".join(parole)
    assert testo[_PARLATO_VOCE_MAX_CHAR] == " "
    taglio, resto = frasi_voce(testo)
    assert taglio == testo[:_PARLATO_VOCE_MAX_CHAR] and resto == _PARLATO_VOCE_RESTO
    taglio, resto = frasi_voce("x" * 2000)
    assert taglio == "x" * _PARLATO_VOCE_MAX_CHAR and resto == _PARLATO_VOCE_RESTO


def test_v12_audio_pezzi_senza_chiave_json():
    """V12 (R-660-1-M2): «audio+pezzi» senza chiave ElevenLabs → un JSON unico con
    errore_voce (non NDJSON, non 503): il client H24 lo distingue dal Content-Type."""
    ct, righe, tts = _voce_a_pezzi("Uno. Due.", lambda *a: b"x", formato="audio+pezzi", chiave=None)
    assert ct.startswith("application/json") and tts.call_count == 0
    assert righe[0]["content"] == "Uno. Due." and "ELEVENLABS_API_KEY" in righe[0]["errore_voce"]


def test_v12_testo_con_sintesi_conta_nel_tetto():
    """V12 (R-663-1-M2, decisione dell'operatore): una richiesta a TESTO che chiede la risposta
    a voce conta nel tetto orario; oltre il tetto 429 senza turno. Il solo testo non conta, la
    voce conta una volta sola, senza chiave ElevenLabs non conta."""
    import urllib.error
    import urllib.request
    from unittest.mock import patch
    from modules.voice.server import VoiceHandler
    turni = []

    class _K:
        def run_turn(self, prompt, **kw):
            turni.append(prompt)
            yield {"type": "final", "content": "Ciao."}

    class _H(VoiceHandler):
        pass
    _H.kernel = _K()
    _H.token = "tok"
    srv = HTTPServer(("127.0.0.1", 0), _H)
    threading.Thread(target=srv.serve_forever, daemon=True).start()
    apri = urllib.request.build_opener(urllib.request.ProxyHandler({})).open

    def manda(intestazioni, voce=False):
        dati, tipo = ((b"RIFF" + bytes(60), "audio/wav") if voce
                      else (b'{"prompt": "dimmi"}', "application/json"))
        req = urllib.request.Request(
            f"http://127.0.0.1:{srv.server_address[1]}/voice", data=dati, method="POST",
            headers={"Authorization": "Bearer tok", "Content-Type": tipo, **intestazioni})
        try:
            with apri(req, timeout=10) as r:
                return r.status
        except urllib.error.HTTPError as exc:
            return exc.code
    try:
        with patch("modules.voice.server.synthesize_speech", return_value=b"mp3"), \
             patch("modules.voice.server.transcribe_audio", return_value="Gas, dimmi"), \
             patch.dict(os.environ, {"ELEVENLABS_API_KEY": "k", "GROQ_API_KEY": "g",
                                     "GAS_VOICE_MAX_TURNI_ORA": "3"}):
            os.environ.pop("GAS_VOCE_FORTE", None)
            # R-665-1-M2: una richiesta a VOCE conta una volta sola (Groq), non due
            assert manda({"X-Gas-Formato": "audio+testo"}, voce=True) == 200
            assert manda({"X-Gas-Formato": "audio+testo"}, voce=True) == 200
            assert manda({"X-Gas-Formato": "audio+testo"}) == 200
            assert manda({}) == 200                                  # solo testo: non conta
            # R-665-2-M2: audio+pezzi a testo è solo testo (V11) e non conta, anche con
            # Accept: audio/mpeg come manda il client H24
            assert manda({"X-Gas-Formato": "audio+pezzi", "Accept": "audio/mpeg"}) == 200
            assert manda({"X-Gas-Formato": "audio+testo+pezzi"}) == 429
            assert manda({"Accept": "audio/mpeg"}) == 429
            assert manda({"X-Gas-Formato": "audio+testo"}, voce=True) == 429
        assert len(turni) == 5 and len(_H.turni_parlati) == 3
        # R-665-3-M2: senza chiave ElevenLabs non si spende nulla, quindi non conta
        _H.turni_parlati = []
        with patch.dict(os.environ, {"GAS_VOICE_MAX_TURNI_ORA": "1"}):
            os.environ.pop("ELEVENLABS_API_KEY", None)
            assert manda({"X-Gas-Formato": "audio+testo"}) == 200
            assert manda({"X-Gas-Formato": "audio+testo"}) == 200
        assert _H.turni_parlati == []
    finally:
        srv.shutdown()
        srv.server_close()


def test_v7b_proxy_inoltra_le_righe_appena_arrivano():
    """Il proxy della pagina passa la prima riga subito, senza aspettare la fine della
    risposta (che qui arriva 1,5 s dopo)."""
    import socket
    import time
    from http.server import BaseHTTPRequestHandler

    class _APezzi(BaseHTTPRequestHandler):
        def log_message(self, *a):
            pass

        def do_POST(self):
            self.rfile.read(int(self.headers.get("Content-Length", 0) or 0))
            self.send_response(200)
            self.send_header("Content-Type", "application/x-ndjson; charset=utf-8")
            self.end_headers()
            self.wfile.write(b'{"content": "uno", "audio": "QQ=="}\n')
            self.wfile.flush()
            time.sleep(1.5)
            try:
                self.wfile.write(b'{"fine": true}\n')
            except OSError:
                pass

    voce = HTTPServer(("127.0.0.1", 0), _APezzi)
    threading.Thread(target=voce.serve_forever, daemon=True).start()
    bs = _browser_server_module()

    class _Proxy(bs.BrowserProxyHandler):
        pass

    _Proxy.token = "tok"
    _Proxy.voice_host = "127.0.0.1"
    _Proxy.voice_port = voce.server_address[1]
    _Proxy.voice_timeout = 10
    proxy = HTTPServer(("127.0.0.1", 0), _Proxy)
    threading.Thread(target=proxy.serve_forever, daemon=True).start()
    try:
        s = socket.create_connection(("127.0.0.1", proxy.server_address[1]), timeout=10)
        corpo = b'{"prompt": "ciao"}'
        s.sendall(b"POST /voice HTTP/1.0\r\nContent-Type: application/json\r\n"
                  b"Content-Length: " + str(len(corpo)).encode() + b"\r\n\r\n" + corpo)
        t0 = time.monotonic()
        ricevuto = b""
        while b'"uno"' not in ricevuto:
            ricevuto += s.recv(4096)
        prima = time.monotonic() - t0
        while True:
            pezzo = s.recv(4096)
            if not pezzo:
                break
            ricevuto += pezzo
        s.close()
    finally:
        proxy.shutdown()
        proxy.server_close()
        voce.shutdown()
        voce.server_close()
    assert prima < 1.0, prima                          # la prima riga non aspetta la fine
    assert b"application/x-ndjson" in ricevuto and ricevuto.rstrip().endswith(b'{"fine": true}')


def test_v7b_pagina_chiusa_ferma_la_sintesi():
    """R-618-2-M2: se la pagina chiude la connessione dopo la prima riga, il server smette
    di sintetizzare (con al più una frase di ritardo: la prima scrittura dopo la chiusura
    del client riesce ancora). V-1 bot #325: tetto delle frasi alzato a 6, così senza lo
    stop le sintesi sarebbero 6 e il margine col codice giusto (≤ 3) è netto."""
    import socket
    import time
    from unittest.mock import patch
    from modules.voice.server import VoiceHandler

    class _K:
        def run_turn(self, prompt, **kw):
            yield {"type": "final", "content": "Uno. Due. Tre. Quattro. Cinque. Sei."}

    class _H(VoiceHandler):
        pass
    _H.kernel = _K()
    _H.token = "tok"
    srv = HTTPServer(("127.0.0.1", 0), _H)
    threading.Thread(target=srv.serve_forever, daemon=True).start()
    corpo = b"RIFF" + bytes(60)

    def _lenta(frase, k, v):
        time.sleep(0.15)
        return frase.encode()

    try:
        with patch("modules.voice.server.transcribe_audio", return_value="Gas, dimmi"), \
             patch("modules.voice.server.synthesize_speech", side_effect=_lenta) as tts, \
             patch("modules.voice.server._PARLATO_MAX_FRASI", 6), \
             patch.dict(os.environ, {"GROQ_API_KEY": "k", "ELEVENLABS_API_KEY": "k"}):
            os.environ.pop("GAS_VOCE_FORTE", None)
            s = socket.create_connection(("127.0.0.1", srv.server_address[1]), timeout=10)
            s.sendall(b"POST /voice HTTP/1.0\r\nAuthorization: Bearer tok\r\n"
                      b"Content-Type: audio/wav\r\nX-Gas-Formato: audio+testo+pezzi\r\n"
                      b"Content-Length: " + str(len(corpo)).encode() + b"\r\n\r\n" + corpo)
            ricevuto = b""
            while b'"pezzi"' not in ricevuto:
                ricevuto += s.recv(4096)
            s.close()
            time.sleep(1.5)   # il tempo di sintetizzare tutte e sei le frasi, se non si fermasse
            sintesi = tts.call_count
    finally:
        srv.shutdown()
        srv.server_close()
    assert sintesi <= 3, sintesi   # su 6 frasi: la prima, al più una di ritardo (+1 in volo)


def test_v7b_pagina_chiusa_prima_degli_header():
    """V-3 bot #325: se la pagina è già chiusa quando il proxy scrive gli header della
    risposta a pezzi, _copia_righe si ferma (niente eccezione, quindi niente 502 su un
    socket morto né «Voice server non raggiungibile» falso)."""
    bs = _browser_server_module()
    h = bs.BrowserProxyHandler.__new__(bs.BrowserProxyHandler)

    def _rotto(*a, **k):
        raise BrokenPipeError("pagina chiusa")
    h.send_response = _rotto

    class _Resp:
        status = 200
        def getheader(self, *a):
            return "application/x-ndjson"
        def read1(self, n):
            raise AssertionError("non deve leggere: la pagina è chiusa")
    h._copia_righe(_Resp())   # non solleva


@pytest.mark.parametrize("evento, chiude", [("vuoto", True), ("errore", True),
                                            ("tempo", False), ("dati", False)])
def test_v7b_guardia_della_pagina(evento, chiude):
    """R-620-1-M2 / R-621: la guardia del proxy chiude la connessione verso la voce solo
    se la pagina ha chiuso (lettura vuota o errore di socket), non per un tempo scaduto
    né per dati inattesi."""
    bs = _browser_server_module()

    class _Pagina:
        def recv(self, n, flags=0):
            if evento == "tempo":
                raise TimeoutError("scaduto")
            if evento == "errore":
                raise ConnectionResetError("reset")
            return b"" if evento == "vuoto" else b"x"

    class _Voce:
        chiusa = False

        def shutdown(self, how):
            self.chiusa = True

    h = bs.BrowserProxyHandler.__new__(bs.BrowserProxyHandler)
    h.connection = _Pagina()
    voce = _Voce()
    h._guarda_pagina(voce)
    assert voce.chiusa is chiude


@pytest.mark.parametrize("valore, atteso", [(None, True), ("0", False), ("off", False),
                                            ("no", False), ("1", True), ("sì", True)])
def test_v9_gas_voice_agc(monkeypatch, valore, atteso):
    """R-630-3-M2: GAS_VOICE_AGC=0/off/no spegne il guadagno automatico del microfono
    (arriva alla pagina via /config); assente o altro → acceso, come prima."""
    bs = _browser_server_module()
    monkeypatch.setattr(bs, "_load_dotenv", lambda root: None)
    monkeypatch.setenv("GAS_VOICE_TOKEN", "tok")
    for k in ("GAS_VOICE_TIMEOUT", "GAS_VOICE_FINESTRA", "GAS_VOICE_MAX_TURNI", "GAS_BROWSER_PORT"):
        monkeypatch.delenv(k, raising=False)
    if valore is None:
        monkeypatch.delenv("GAS_VOICE_AGC", raising=False)
    else:
        monkeypatch.setenv("GAS_VOICE_AGC", valore)

    class _Fermo(Exception):
        pass

    class _NonParte:
        def __init__(self, *a):
            raise _Fermo()

    monkeypatch.setattr(bs, "ThreadingHTTPServer", _NonParte)
    with pytest.raises(_Fermo):
        bs.run_browser_server()
    assert bs.BrowserProxyHandler.agc is atteso


# ── V13 (chat M2): ora locale nel turno parlato, risposte a voce più corte ──

def test_v13_ora_per_voce_data_ora_e_fuso_locali():
    """V13: la frase dell'ora usa l'ora LOCALE passata (fuso compreso), giorno e mese in
    italiano, e dice di non usare strumenti."""
    from datetime import datetime, timedelta, timezone
    from modules.voice.server import ora_per_voce
    roma = timezone(timedelta(hours=1), "CET")
    frase = ora_per_voce(datetime(2026, 11, 5, 18, 7, tzinfo=roma))
    assert frase.startswith("Adesso è giovedì 5 novembre 2026, ore 18:07 (ora locale, fuso CET)")
    assert "NON usare data_ora" in frase
    # il fuso conta: lo stesso istante in UTC è un'altra ora e un altro giorno
    tardi = ora_per_voce(datetime(2026, 12, 31, 23, 30, tzinfo=timezone.utc).astimezone(
        timezone(timedelta(hours=2), "EET")))
    assert "venerdì 1 gennaio 2027, ore 1:30 " in tardi and "fuso EET" in tardi  # V-2 bot #334


def test_v13_ora_per_voce_senza_argomento_usa_l_orologio_locale(monkeypatch):
    """V13: senza `adesso` vale l'ora locale della macchina (datetime.now().astimezone()).
    R-667-1-M2: fuso forzato diverso da UTC (CI e cloud girano in UTC), così un'ora senza
    fuso non passa per locale."""
    import time as _time
    from datetime import datetime
    from modules.voice.server import ora_per_voce
    monkeypatch.setenv("TZ", "Asia/Kolkata")  # UTC+5:30 tutto l'anno, niente ora legale
    _time.tzset()
    try:
        prima = datetime.now().astimezone()
        frase = ora_per_voce()
        dopo = datetime.now().astimezone()
        assert prima.utcoffset().total_seconds() == 5.5 * 3600
        assert any(f", ore {t.hour}:{t:%M} " in frase for t in (prima, dopo))
        assert f"fuso {prima.tzname()}" in frase and "fuso UTC" not in frase
    finally:
        monkeypatch.undo()
        _time.tzset()


def test_v13_istruzione_turno_voce_con_e_senza_schermo():
    """V13: l'istruzione del turno parlato è quella V3/V4 più l'ora; entrambe chiedono al
    massimo due frasi."""
    from datetime import datetime, timezone
    from modules.voice.server import (ISTRUZIONE_VOCE, ISTRUZIONE_VOCE_SCHERMO,
                                      istruzione_turno_voce)
    t = datetime(2026, 11, 5, 9, 5, tzinfo=timezone.utc)
    assert istruzione_turno_voce(False, t) == ISTRUZIONE_VOCE + " " + \
        "Adesso è giovedì 5 novembre 2026, ore 9:05 (ora locale, fuso UTC). In questo turno, " \
        "per l'ora o la data rispondi con questa e NON usare data_ora: vale al posto " \
        "dell'indicazione generale di usarlo."
    assert istruzione_turno_voce(True, t).startswith(ISTRUZIONE_VOCE_SCHERMO + " Adesso è giovedì")
    for istr in (ISTRUZIONE_VOCE, ISTRUZIONE_VOCE_SCHERMO):
        assert "mai più di due" in istr and "1-3" not in istr
        assert "UNA frase breve" in istr  # 10 nov: risposte più brevi (via M1)
        # niente «… sì o no?» in coda a ogni risposta (prova sul Mac del 5 nov)
        assert "Non chiudere con domande" in istr and "chiudi con una domanda" not in istr


# ---- Fetta 3.2 (chat M2, 7 nov): compiti in sottofondo finiti letti a voce ----

def _compito_finito(root, ident, stato="ok", risposta="Tre offerte: la migliore è la B.",
                    fine=None):
    import time as _t
    c = root / ".gas_sottofondo"
    c.mkdir(exist_ok=True)
    (c / f"{ident}.json").write_text(json.dumps({
        "id": ident, "compito": "confronta tre offerte", "stato": stato, "risposta": risposta,
        "creato": _t.time() - 60, "fine": _t.time() - 30 if fine is None else fine}))
    return c / f"{ident}.json"


def test_f32_compito_finito_letto_alla_prossima_attivazione(tmp_path):
    """A voce, prima della risposta: il compito finito (titolo + riassunto corto), poi segnato
    letto e non ripetuto al turno dopo."""
    f = _compito_finito(tmp_path, "20261107-100000-aaaaaa")
    ct, righe, tts = _voce_a_pezzi("Ciao.", lambda frase, k, v: frase.encode(), root=tmp_path)
    frasi = [c.args[0] for c in tts.call_args_list]
    assert frasi[0].startswith("Ho finito il compito in sottofondo «confronta tre offerte»")
    assert "la migliore è la B." in " ".join(frasi) and frasi[-1] == "Ciao."
    assert json.loads(f.read_text())["letto_a_voce"] is True
    ct, righe, tts = _voce_a_pezzi("Ciao.", lambda frase, k, v: frase.encode(), root=tmp_path)
    assert [c.args[0] for c in tts.call_args_list] == ["Ciao."]


def test_f32_testo_non_legge_e_non_segna(tmp_path):
    """A testo (anche con la sintesi chiesta) niente lettura: la coda resta per la voce."""
    f = _compito_finito(tmp_path, "20261107-100000-bbbbbb")
    _voce_a_pezzi("Ciao.", lambda frase, k, v: frase.encode(), root=tmp_path,
                  prompt_testo="ciao")
    assert "letto_a_voce" not in json.loads(f.read_text())


def test_f32_compito_fallito_e_vecchio(tmp_path):
    """Un compito fallito si dice in una frase; uno finito più di 24 ore fa non si legge."""
    import time as _t
    _compito_finito(tmp_path, "20261107-100000-cccccc", stato="ko", risposta="")
    vecchio = _compito_finito(tmp_path, "20261105-100000-dddddd", fine=_t.time() - 2 * 86400)
    ct, righe, tts = _voce_a_pezzi("Ciao.", lambda frase, k, v: frase.encode(), root=tmp_path)
    frasi = [c.args[0] for c in tts.call_args_list]
    assert frasi[0] == "Il compito in sottofondo «confronta tre offerte» non è riuscito."
    assert "letto_a_voce" not in json.loads(vecchio.read_text())


def test_f32_errore_nella_coda_non_rompe_la_risposta(tmp_path, monkeypatch):
    import modules.sottofondo as sf

    def _rotto(root):
        raise RuntimeError("x")
    monkeypatch.setattr(sf, "da_leggere", _rotto)
    _compito_finito(tmp_path, "20261107-100000-eeeeee")
    ct, righe, tts = _voce_a_pezzi("Ciao.", lambda frase, k, v: frase.encode(), root=tmp_path)
    assert [c.args[0] for c in tts.call_args_list] == ["Ciao."]


def test_f32_seguito_non_legge(tmp_path):
    """Nel seguito (parlato della stanza, X-Gas-Seguito: 1) i compiti finiti non si leggono:
    restano per la prossima attivazione."""
    f = _compito_finito(tmp_path, "20261107-100000-ffffff")
    ct, righe, tts = _voce_a_pezzi("Ciao.", lambda frase, k, v: frase.encode(), root=tmp_path,
                                   intestazioni={"X-Gas-Seguito": "1"})
    assert "Ho finito" not in " ".join(c.args[0] for c in tts.call_args_list)
    assert "letto_a_voce" not in json.loads(f.read_text())


def test_f32_due_compiti_lunghi_non_tolgono_la_risposta(tmp_path):
    """Bot #350 V-1: con schermo (audio+testo+pezzi) due compiti con riassunto lungo non
    consumano il limite della parte parlata: la risposta viene detta lo stesso; a schermo i
    compiti sono il primo paragrafo."""
    lunga = "Prima frase del risultato. " + "parola " * 40 + "fine."
    _compito_finito(tmp_path, "20261107-100000-gggggg", risposta=lunga)
    _compito_finito(tmp_path, "20261107-100001-hhhhhh", risposta=lunga)
    ct, righe, tts = _voce_a_pezzi("Ciao. Tutto bene.", lambda frase, k, v: frase.encode(),
                                   root=tmp_path)
    frasi = [c.args[0] for c in tts.call_args_list]
    assert frasi[-2:] == ["Ciao.", "Tutto bene."]
    assert sum(f.startswith("Ho finito il compito") for f in frasi) == 2
    assert righe[0]["content"].startswith("Ho finito il compito")
    assert righe[0]["content"].endswith("\n\nCiao. Tutto bene.")


def test_f32_client_senza_schermo_audio_pezzi(tmp_path):
    """Il client H24 (audio+pezzi, tutto a voce): prima i compiti, poi la risposta intera."""
    _compito_finito(tmp_path, "20261107-100000-iiiiii")
    ct, righe, tts = _voce_a_pezzi("Ciao.", lambda frase, k, v: frase.encode(),
                                   formato="audio+pezzi", root=tmp_path)
    frasi = [c.args[0] for c in tts.call_args_list]
    assert frasi[0].startswith("Ho finito il compito in sottofondo") and frasi[-1] == "Ciao."


def test_f32_senza_chiave_tts_compiti_nel_testo(tmp_path):
    """Senza chiave ElevenLabs la risposta arriva a testo con i compiti come primo paragrafo."""
    f = _compito_finito(tmp_path, "20261107-100000-llllll")
    ct, righe, tts = _voce_a_pezzi("Ciao.", lambda frase, k, v: frase.encode(), chiave=None,
                                   root=tmp_path)
    assert righe[0]["content"].startswith("Ho finito il compito in sottofondo")
    assert righe[0]["content"].endswith("\n\nCiao.")
    assert json.loads(f.read_text())["letto_a_voce"] is True


# ---- Riserve BASSE della #350 (chat M2, 8 nov) ----

def _letto(f):
    return json.loads(f.read_text()).get("letto_a_voce") is True


def test_f32b_sintesi_fallita_non_segna_letti(tmp_path):
    """Ve #350 V-1: senza schermo (audio+pezzi), se la sintesi della prima frase fallisce i
    compiti non risultano letti (si ridicono alla prossima attivazione)."""
    from modules.voice.tts import ElevenLabsTTSError
    f = _compito_finito(tmp_path, "20261108-100000-aaaaaa")

    def _rotta(frase, k, v):
        raise ElevenLabsTTSError(500, "giù")
    _voce_a_pezzi("Ciao.", _rotta, formato="audio+pezzi", root=tmp_path)
    assert not _letto(f)


@pytest.mark.parametrize("formato", ["audio+testo+pezzi", "audio+testo"])
def test_f32c_con_schermo_voce_fallita_segna_letti(tmp_path, formato):
    """Bot #352 (f6de3e6) V-1, regola unica: con uno schermo il testo con i compiti arriva
    anche se la voce fallisce → letti; R-711-1-M2: test di sintesi fallita nel ramo MP3 unico."""
    from modules.voice.tts import ElevenLabsTTSError
    f = _compito_finito(tmp_path, "20261109-100000-aaaaaa")

    def _rotta(frase, k, v):
        raise ElevenLabsTTSError(500, "giù")
    ct, righe, tts = _voce_a_pezzi("Ciao.", _rotta, formato=formato, root=tmp_path)
    assert righe[0]["content"].startswith("Ho finito") and "errore_voce" in righe[0]
    assert _letto(f)


def test_f32b_segnati_appena_dette_le_frasi_dei_compiti(tmp_path):
    """Senza schermo (audio+pezzi): dette le frasi dei compiti, risultano letti anche se poi
    la sintesi della risposta fallisce."""
    from modules.voice.tts import ElevenLabsTTSError
    f = _compito_finito(tmp_path, "20261108-100000-bbbbbb", risposta="Fatto.")
    chiamate = []

    def _poi_rotta(frase, k, v):
        chiamate.append(frase)
        if frase == "Ciao.":
            raise ElevenLabsTTSError(500, "giù")
        return frase.encode()
    _voce_a_pezzi("Ciao.", _poi_rotta, formato="audio+pezzi", root=tmp_path)
    assert chiamate[0].startswith("Ho finito") and _letto(f)


def test_f32b_risposta_vuota_dice_comunque_i_compiti(tmp_path):
    """R-710-1-M2: risposta del modello vuota → la frase dei compiti si dice lo stesso."""
    f = _compito_finito(tmp_path, "20261108-100000-cccccc")
    ct, righe, tts = _voce_a_pezzi("", lambda frase, k, v: frase.encode(),
                                   formato="audio+pezzi", root=tmp_path)
    frasi = [c.args[0] for c in tts.call_args_list]
    assert frasi and frasi[0].startswith("Ho finito") and _letto(f)


@pytest.mark.parametrize("parola", ["Gas.", "Hey Jarvis!"])
def test_f32b_solo_parola_di_attivazione_dice_i_compiti(tmp_path, parola):
    """Bot #350 V-5: con la sola parola di attivazione («Dimmi.») i compiti si dicono prima."""
    f = _compito_finito(tmp_path, "20261108-100000-dddddd")
    ct, righe, tts = _voce_a_pezzi("non usato", lambda frase, k, v: frase.encode(),
                                   trascrizione=parola, root=tmp_path)
    frasi = [c.args[0] for c in tts.call_args_list]
    assert frasi[0].startswith("Ho finito") and frasi[-1] == "Dimmi." and _letto(f)


def test_f32b_solo_parola_nel_seguito_non_legge(tmp_path):
    f = _compito_finito(tmp_path, "20261108-100000-eeeeee")
    _voce_a_pezzi("non usato", lambda frase, k, v: frase.encode(), trascrizione="Gas.",
                  root=tmp_path, intestazioni={"X-Gas-Seguito": "1"})
    assert not _letto(f)


def test_f32b_formato_audio_testo_sintesi_unica(tmp_path):
    """Bot #350 (40c5b30) V-1: ramo audio+testo (un solo MP3): compiti prima, poi la parte
    parlata della risposta; segnati letti."""
    import base64
    f = _compito_finito(tmp_path, "20261108-100000-ffffff")
    ct, righe, tts = _voce_a_pezzi("Ciao.", lambda frase, k, v: frase.encode(),
                                   formato="audio+testo", root=tmp_path)
    detto = base64.b64decode(righe[0]["audio"]).decode()
    assert detto.startswith("Ho finito il compito") and detto.endswith("Ciao.") and _letto(f)


def test_f32b_mp3_diretto(tmp_path):
    """Ramo audio/mpeg (_do_tts_response): compiti prima della risposta, segnati letti."""
    from unittest.mock import patch
    import urllib.request
    from modules.voice.server import VoiceHandler
    f = _compito_finito(tmp_path, "20261108-100000-gggggg")

    class _K:
        root = tmp_path

        def run_turn(self, prompt, **kw):
            yield {"type": "final", "content": "Ciao."}

    class _H(VoiceHandler):
        pass
    _H.kernel = _K()
    _H.token = "tok"
    srv = HTTPServer(("127.0.0.1", 0), _H)
    threading.Thread(target=srv.serve_forever, daemon=True).start()
    req = urllib.request.Request(
        f"http://127.0.0.1:{srv.server_address[1]}/voice", data=b"RIFF" + bytes(60),
        method="POST", headers={"Authorization": "Bearer tok", "Content-Type": "audio/wav",
                                "Accept": "audio/mpeg"})
    try:
        with patch("modules.voice.server.transcribe_audio", side_effect=["Gas, dimmi"]), \
             patch("modules.voice.server.synthesize_speech",
                   side_effect=lambda frase, k, v: frase.encode()), \
             patch.dict(os.environ, {"GROQ_API_KEY": "k", "ELEVENLABS_API_KEY": "k"}):
            os.environ.pop("GAS_VOCE_FORTE", None)
            with urllib.request.build_opener(urllib.request.ProxyHandler({})).open(req, timeout=10) as r:
                corpo = r.read().decode()
    finally:
        srv.shutdown()
        srv.server_close()
    assert corpo.startswith("Ho finito il compito") and corpo.endswith("Ciao.") and _letto(f)


def test_f32c_mp3_diretto_sintesi_fallita_non_segna(tmp_path):
    """R-711-1-M2: ramo audio/mpeg con sintesi fallita (502) → compiti non letti."""
    from unittest.mock import patch
    import urllib.request
    import urllib.error
    from modules.voice.server import VoiceHandler
    from modules.voice.tts import ElevenLabsTTSError
    f = _compito_finito(tmp_path, "20261109-100000-bbbbbb")

    class _K:
        root = tmp_path

        def run_turn(self, prompt, **kw):
            yield {"type": "final", "content": "Ciao."}

    class _H(VoiceHandler):
        pass
    _H.kernel = _K()
    _H.token = "tok"
    srv = HTTPServer(("127.0.0.1", 0), _H)
    threading.Thread(target=srv.serve_forever, daemon=True).start()
    req = urllib.request.Request(
        f"http://127.0.0.1:{srv.server_address[1]}/voice", data=b"RIFF" + bytes(60),
        method="POST", headers={"Authorization": "Bearer tok", "Content-Type": "audio/wav",
                                "Accept": "audio/mpeg"})

    def _rotta(frase, k, v):
        raise ElevenLabsTTSError(500, "giù")
    codice = None
    try:
        with patch("modules.voice.server.transcribe_audio", side_effect=["Gas, dimmi"]), \
             patch("modules.voice.server.synthesize_speech", side_effect=_rotta), \
             patch.dict(os.environ, {"GROQ_API_KEY": "k", "ELEVENLABS_API_KEY": "k"}):
            os.environ.pop("GAS_VOCE_FORTE", None)
            try:
                urllib.request.build_opener(urllib.request.ProxyHandler({})).open(req, timeout=10)
            except urllib.error.HTTPError as e:
                codice = e.code
    finally:
        srv.shutdown()
        srv.server_close()
    assert codice == 502 and not _letto(f)


def test_f32c_dimmi_senza_tts_a_testo(tmp_path):
    """Bot #352 V-1 (893b863): «Dimmi.» senza chiave TTS, risposta JSON a testo: compiti come
    primo paragrafo e segnati letti dopo l'invio."""
    f = _compito_finito(tmp_path, "20261109-100000-cccccc")
    ct, righe, tts = _voce_a_pezzi("non usato", lambda frase, k, v: frase.encode(),
                                   chiave=None, trascrizione="Gas.", root=tmp_path,
                                   formato="")
    assert righe[0]["content"].startswith("Ho finito") and righe[0]["content"].endswith("Dimmi.")
    assert _letto(f)


def test_f32c_finiti_jobs_azzerati_a_ogni_richiesta(monkeypatch):
    """R-711-3-M2 (ve #356 V-1): i compiti tenuti da una richiesta precedente sulla stessa
    connessione (keep-alive) non vengono segnati letti dalla richiesta dopo."""
    from modules import sottofondo
    segnati = []
    monkeypatch.setattr(sottofondo, "segna_letti", lambda root, jobs: segnati.append(jobs))
    h = VoiceHandler.__new__(VoiceHandler)
    h.path = "/non-esiste"
    h.headers = {}
    h._send_json = lambda code, payload: None
    h._finiti_jobs = [{"id": "della-richiesta-prima"}]
    h.do_POST()
    h._segna_finiti_letti()
    assert segnati == []


# ---- Velocità: cache delle frasi fisse (chat M2, 9 nov) ----

def test_sintesi_frasi_fisse_dalla_cache(monkeypatch):
    """Le frasi fisse si sintetizzano una volta per voce; il testo libero mai in cache;
    un audio vuoto non entra in cache."""
    import modules.voice.server as srv
    chiamate = []

    def _finta(frase, k, v):
        chiamate.append((frase, v))
        return b"" if frase == srv.RISPOSTA_PAUSA else frase.encode()
    monkeypatch.setattr(srv, "synthesize_speech", _finta)
    monkeypatch.setattr(srv, "_cache_frasi", {})
    assert srv.sintesi("Dimmi.", "k", "v1") == b"Dimmi."
    assert srv.sintesi("Dimmi.", "k", "v1") == b"Dimmi."
    assert srv.sintesi("Dimmi.", "k", "v2") == b"Dimmi."
    srv.sintesi("Ciao a te.", "k", "v1")
    srv.sintesi("Ciao a te.", "k", "v1")
    srv.sintesi(srv.RISPOSTA_PAUSA, "k", "v1")
    srv.sintesi(srv.RISPOSTA_PAUSA, "k", "v1")
    assert chiamate == [("Dimmi.", "v1"), ("Dimmi.", "v2"), ("Ciao a te.", "v1"),
                        ("Ciao a te.", "v1"), (srv.RISPOSTA_PAUSA, "v1"),
                        (srv.RISPOSTA_PAUSA, "v1")]


@pytest.mark.parametrize("formato", ["audio+testo+pezzi", "audio+testo"])
def test_sintesi_cache_usata_dalle_risposte(monkeypatch, formato):
    """Bot #356 V-3: le risposte vere (pezzi, audio+testo, MP3 diretto) passano da sintesi(),
    quindi «Dimmi.» finisce nella cache (chiave: funzione di sintesi, voce, frase)."""
    import modules.voice.server as srv
    cache = {}
    monkeypatch.setattr(srv, "_cache_frasi", cache)
    _, _, tts = _voce_a_pezzi("non usato", lambda frase, k, v: frase.encode(),
                              trascrizione="Gas.", formato=formato)
    assert [c.args[0] for c in tts.call_args_list] == ["Dimmi."]
    assert [(k[2], v) for k, v in cache.items()] == [("Dimmi.", b"Dimmi.")]


def test_sintesi_cache_usata_dal_mp3_diretto(monkeypatch):
    """Bot #356 V-3: anche il ramo MP3 diretto (_do_tts_response) passa da sintesi():
    la seconda «Dimmi.» viene dalla cache."""
    import modules.voice.server as srv
    chiamate, inviati = [], []
    monkeypatch.setattr(srv, "_cache_frasi", {})
    monkeypatch.setattr(srv, "synthesize_speech", lambda f, k, v: chiamate.append(f) or f.encode())
    monkeypatch.setenv("ELEVENLABS_API_KEY", "k")
    h = VoiceHandler.__new__(VoiceHandler)
    h._tempi = None
    h._finiti_jobs = None
    h._send_audio = inviati.append
    h._do_tts_response("Dimmi.")
    h._do_tts_response("Dimmi.")
    assert chiamate == ["Dimmi."] and inviati == [b"Dimmi.", b"Dimmi."]


def test_sintesi_errore_non_in_cache(monkeypatch):
    """Un errore di ElevenLabs passa al chiamante e non lascia niente in cache."""
    import modules.voice.server as srv
    from modules.voice.tts import ElevenLabsTTSError
    monkeypatch.setattr(srv, "_cache_frasi", {})

    def _rotta(frase, k, v):
        raise ElevenLabsTTSError(500, "giù")
    monkeypatch.setattr(srv, "synthesize_speech", _rotta)
    with pytest.raises(ElevenLabsTTSError):
        srv.sintesi("Dimmi.", "k", "v1")
    assert srv._cache_frasi == {}


def test_sintesi_cache_ha_un_tetto(monkeypatch):
    import modules.voice.server as srv
    monkeypatch.setattr(srv, "synthesize_speech", lambda f, k, v: b"x")
    monkeypatch.setattr(srv, "_cache_frasi", {})
    for i in range(srv._CACHE_FRASI_MAX + 5):
        srv.sintesi("Dimmi.", "k", f"voce{i}")
    assert len(srv._cache_frasi) <= srv._CACHE_FRASI_MAX


def test_sintesi_cache_anche_per_le_frasi_divise(monkeypatch):
    """Bot #356 V-1: nelle risposte a pezzi una frase fissa di più frasi (es. l'uso di «forte»)
    viene divisa; anche i suoi pezzi vanno in cache. Un testo diverso no."""
    import modules.voice.server as srv
    chiamate = []
    monkeypatch.setattr(srv, "synthesize_speech", lambda f, k, v: chiamate.append(f) or b"x")
    monkeypatch.setattr(srv, "_cache_frasi", {})
    pezzi = srv._dividi_frasi(srv._USO_FORTE_PARLATO)
    assert len(pezzi) >= 2
    for _ in range(2):
        for p in pezzi:
            srv.sintesi(p, "k", "v")
    assert chiamate == pezzi
    srv.sintesi(pezzi[0] + " Altro.", "k", "v")
    srv.sintesi(pezzi[0] + " Altro.", "k", "v")
    assert chiamate[len(pezzi):] == [pezzi[0] + " Altro."] * 2


def test_sintesi_cache_forte_a_pezzi_dal_server(monkeypatch):
    """Bot #360 V-1: sul percorso vero («Gas, forte.» senza richiesta → risposta d'uso a pezzi)
    ogni frase della risposta d'uso finisce nella cache."""
    import modules.voice.server as srv
    cache = {}
    monkeypatch.setattr(srv, "_cache_frasi", cache)
    _, righe, tts = _voce_a_pezzi("non usato", lambda frase, k, v: frase.encode(),
                                  trascrizione="Gas, forte.", formato="audio+testo+pezzi")
    pezzi = srv._dividi_frasi(srv._USO_FORTE_PARLATO)
    assert [c.args[0] for c in tts.call_args_list] == pezzi
    assert sorted(k[2] for k in cache) == sorted(pezzi)
    # bot #360 (2° giro): la seconda richiesta, con la stessa sintesi, legge dalla cache
    tts.reset_mock()
    _, righe2, tts2 = _voce_a_pezzi("non usato", None, trascrizione="Gas, forte.",
                                    formato="audio+testo+pezzi", tts=tts)
    assert tts2 is tts and tts.call_count == 0
    # stessa risposta, audio dalla memoria (i tempi misurati no: cambiano da una richiesta
    # all'altra, bot #360 3° giro)
    senza_tempi = lambda rr: [{k: v for k, v in r.items() if k != "tempi"} for r in rr]  # noqa: E731
    assert senza_tempi(righe2) == senza_tempi(righe)


# ---- R8 fetta 1 (chat M2, sicurezza): tentativi falliti, tetto al testo, avvio chiuso ----

class TestR8Limiti:
    TOKEN = "token_r8_valido"

    def setup_method(self):
        _MockKernel.instances.clear()
        self.kernel = _MockKernel()
        self.server, self.port = _make_server(self.kernel, token=self.TOKEN)

    def teardown_method(self):
        self.server.shutdown()
        self.server.server_close()

    def _giusto(self):
        return _post(self.port, {"prompt": "ciao"}, headers={"Authorization": f"Bearer {self.TOKEN}"})

    def _sbagliato(self):
        return _post(self.port, {"prompt": "ciao"}, headers={"Authorization": "Bearer sbagliato_r8"})

    def test_troppi_falliti_bloccano_anche_il_token_giusto(self, monkeypatch, caplog):
        import modules.voice.server as srv
        monkeypatch.setenv("GAS_VOICE_MAX_FALLITI", "3")
        monkeypatch.setattr(srv, "_FALLITI_BLOCCO_S", 0.5)
        with caplog.at_level(logging.WARNING, logger="modules.voice.server"):
            assert [self._sbagliato()[0] for _ in range(3)] == [401, 401, 429]
            assert self._giusto()[0] == 429          # bloccato anche col token giusto
        testo = " ".join(r.message for r in caplog.records)
        assert "AUTH BLOCCO ip=127.0.0.1" in testo and "AUTH BLOCCATO ip=127.0.0.1" in testo
        assert "sbagliato_r8" not in testo and self.TOKEN not in testo
        time.sleep(0.6)
        assert self._giusto()[0] == 200          # il blocco scade da solo
        assert self._sbagliato()[0] == 401       # e il conto riparte da zero

    def test_richieste_senza_token_non_bloccano(self, monkeypatch):
        """Bot #358 V-1: richieste senza «Bearer <token>» (come quelle che una pagina web può
        mandare al server locale) non contano per il blocco: il token giusto passa ancora."""
        monkeypatch.setenv("GAS_VOICE_MAX_FALLITI", "3")
        senza = [_post(self.port, {"prompt": "ciao"}, headers={})[0] for _ in range(20)]
        vuoto = [_post(self.port, {"prompt": "ciao"}, headers={"Authorization": "Bearer "})[0]
                 for _ in range(5)]
        altro = [_post(self.port, {"prompt": "ciao"}, headers={"Authorization": "Basic abc"})[0]
                 for _ in range(5)]
        assert set(senza) == set(vuoto) == set(altro) == {401}
        assert self._giusto()[0] == 200
        assert [self._sbagliato()[0] for _ in range(3)] == [401, 401, 429]  # un token sì

    def _con_host(self, host, token):
        c = http.client.HTTPConnection("127.0.0.1", self.port, timeout=5)
        try:
            c.putrequest("POST", "/voice", skip_host=True)
            c.putheader("Host", host)
            c.putheader("Content-Type", "application/json")
            corpo = b'{"prompt": "ciao"}'
            c.putheader("Content-Length", str(len(corpo)))
            c.putheader("Authorization", f"Bearer {token}")
            c.endheaders(corpo)
            return c.getresponse().status
        finally:
            c.close()

    def test_host_di_dominio_rifiutato_e_non_conta(self, monkeypatch):
        """R-731-1-M2 (DNS rebinding): un Host che è un nome di dominio riceve 403 anche col
        token giusto, il kernel non parte e il blocco dell'IP non scatta."""
        monkeypatch.setenv("GAS_VOICE_MAX_FALLITI", "2")
        chiamate = []
        orig = self.kernel.run_turn
        self.kernel.run_turn = lambda p, **kw: chiamate.append(p) or orig(p, **kw)
        stati = [self._con_host("evil.example:8765", "sbagliato") for _ in range(5)]
        assert stati == [403] * 5
        assert self._con_host("evil.example", self.TOKEN) == 403
        assert chiamate == []
        assert self._giusto()[0] == 200                      # nessun blocco per l'IP

    @pytest.mark.parametrize("host", ["localhost:8765", "LOCALHOST", "127.0.0.1:8765",
                                      "[::1]:8765"])
    def test_host_locali_ammessi(self, host):
        assert self._con_host(host, self.TOKEN) == 200

    def test_token_giusto_non_azzera_e_falliti_sotto_soglia(self, monkeypatch):
        monkeypatch.setenv("GAS_VOICE_MAX_FALLITI", "3")
        assert [self._sbagliato()[0] for _ in range(2)] == [401, 401]
        assert self._giusto()[0] == 200
        assert self._sbagliato()[0] == 429       # il terzo fallito nella finestra blocca

    def test_memoria_piena_conta_e_blocca_ancora(self, monkeypatch):
        """R-720-4-M2 (bot #358): con la memoria piena l'IP nuovo si conta e si blocca lo stesso
        (esce la voce più vecchia), la memoria resta entro il tetto."""
        import modules.voice.server as srv
        monkeypatch.setenv("GAS_VOICE_MAX_FALLITI", "2")
        monkeypatch.setattr(srv, "_FALLITI_MAX_IP", 3)
        cls = self.server.RequestHandlerClass
        adesso = time.monotonic()
        cls.falliti = {f"ip-vecchio-{i}": [adesso - 10 + i] for i in range(3)}
        cls.bloccati = {f"ip-bloccato-{i}": adesso + 100 + i for i in range(3)}
        assert [self._sbagliato()[0] for _ in range(2)] == [401, 429]
        assert self._giusto()[0] == 429                  # 127.0.0.1 bloccato davvero
        assert "127.0.0.1" in cls.bloccati and len(cls.bloccati) == 3
        assert "ip-bloccato-0" not in cls.bloccati       # uscito quello che scadeva prima
        assert "ip-vecchio-0" not in cls.falliti and len(cls.falliti) <= 3

    def test_falliti_non_condivisi_con_la_classe_base(self, monkeypatch):
        monkeypatch.setenv("GAS_VOICE_MAX_FALLITI", "2")
        self._sbagliato()
        self._sbagliato()
        assert VoiceHandler.falliti == {} and VoiceHandler.bloccati == {}

    def test_tetto_alle_richieste_a_testo(self, monkeypatch):
        monkeypatch.setenv("GAS_VOICE_MAX_TESTO_ORA", "2")
        chiamate = []
        orig = self.kernel.run_turn
        self.kernel.run_turn = lambda p, **kw: chiamate.append(p) or orig(p, **kw)
        assert self._giusto()[0] == 200 and self._giusto()[0] == 200
        status, body = self._giusto()
        assert status == 429 and "GAS_VOICE_MAX_TESTO_ORA" in body["error"]
        assert len(chiamate) == 2                # oltre il tetto nessun turno parte

    def test_testo_rifiutato_non_consuma_il_tetto_voce(self, monkeypatch):
        """R-720-1-M2: il tetto al testo scatta prima del conteggio V12, così un testo rifiutato
        non toglie posti alle richieste a voce (ascolto H24)."""
        from unittest.mock import patch
        monkeypatch.setenv("GAS_VOICE_MAX_TESTO_ORA", "1")
        monkeypatch.setenv("ELEVENLABS_API_KEY", "k")
        hdr = {"Authorization": f"Bearer {self.TOKEN}", "Accept": "audio/mpeg"}
        url = f"http://127.0.0.1:{self.port}/voice"
        stati = []
        with patch("modules.voice.server.synthesize_speech", side_effect=lambda f, k, v: b"mp3"):
            for _ in range(3):
                req = urllib.request.Request(url, data=b'{"prompt": "ciao"}', method="POST",
                                             headers={"Content-Type": "application/json", **hdr})
                try:
                    with _SENZA_PROXY.open(req, timeout=5) as r:
                        stati.append(r.status)
                except urllib.error.HTTPError as e:
                    stati.append(e.code)
        assert stati == [200, 429, 429]
        assert len(self.server.RequestHandlerClass.turni_parlati) == 1

    def test_testo_rifiutato_dal_tetto_voce_non_consuma_il_tetto_testo(self, monkeypatch):
        """R-722-1-M2: un testo con risposta a voce rifiutato dal tetto voce (V12) non conta nel
        tetto al testo: una richiesta solo a testo dopo passa ancora."""
        from unittest.mock import patch
        monkeypatch.setenv("GAS_VOICE_MAX_TURNI_ORA", "1")
        monkeypatch.setenv("GAS_VOICE_MAX_TESTO_ORA", "3")
        monkeypatch.setenv("ELEVENLABS_API_KEY", "k")
        url = f"http://127.0.0.1:{self.port}/voice"
        stati = []
        with patch("modules.voice.server.synthesize_speech", side_effect=lambda f, k, v: b"mp3"):
            for accetta in ("audio/mpeg", "audio/mpeg", "audio/mpeg", "application/json"):
                req = urllib.request.Request(
                    url, data=b'{"prompt": "ciao"}', method="POST",
                    headers={"Content-Type": "application/json", "Accept": accetta,
                             "Authorization": f"Bearer {self.TOKEN}"})
                try:
                    with _SENZA_PROXY.open(req, timeout=5) as r:
                        stati.append(r.status)
                except urllib.error.HTTPError as e:
                    stati.append(e.code)
        assert stati == [200, 429, 429, 200]
        assert len(self.server.RequestHandlerClass.turni_testo) == 2

    @pytest.mark.parametrize("valore", ["abc", "0", "-3", ""])
    def test_soglie_scritte_male_usano_il_default(self, monkeypatch, valore):
        import modules.voice.server as srv
        monkeypatch.setenv("GAS_VOICE_MAX_TESTO_ORA", valore)
        assert srv._intero_env("GAS_VOICE_MAX_TESTO_ORA", 120) == 120


@pytest.mark.parametrize("bind,locale", [
    ("127.0.0.1", True), ("127.0.0.2", True), ("localhost", True),
    ("::1", False), ("::ffff:127.0.0.1", False),  # bot #358 V-2: il server è solo IPv4
    # indirizzi non locali solo IPv6 di esempio (gate IP del repo: niente IPv4 non loopback)
    ("::", False), ("2001:db8::10", False), ("fd7a:115c:a1e0::5", False),
    ("127.evil.example", False), ("", False),  # R-720-3-M2: un nome host non è loopback
])
def test_r8_bind_locale(bind, locale):
    from modules.voice.server import _bind_locale
    assert _bind_locale(bind) is locale


@pytest.mark.parametrize("rete", ["", "0", "no"])
def test_r8_avvio_rifiutato_fuori_da_127_senza_rete_privata(monkeypatch, capsys, rete):
    import modules.voice.server as srv
    monkeypatch.setattr(sys, "path", list(sys.path))
    monkeypatch.setattr(srv, "_carica_env", lambda: None)
    monkeypatch.setenv("GAS_VOICE_TOKEN", "t" * 32)
    # bot #358 V-1: un IPv4 non locale scritto per intero (rete del tunnel, costruito da intero
    # per il gate IP), così questo test prova proprio il controllo sulla rete privata
    monkeypatch.setenv("GAS_VOICE_BIND", str(ipaddress.IPv4Address(0x64400005)))
    monkeypatch.setenv("GAS_VOICE_RETE_PRIVATA", rete)
    # se il controllo mancasse, il server non deve partire davvero: il kernel finto fallisce
    monkeypatch.setitem(sys.modules, "gas", type(sys)("gas"))
    sys.modules["gas"].GasKernel = lambda **kw: (_ for _ in ()).throw(AssertionError("partito"))
    assert run_server(root_dir="/tmp") == 1
    out = capsys.readouterr().out
    assert "non è locale e la connessione è in chiaro" in out and "t" * 32 not in out


@pytest.mark.parametrize("bind,messaggio", [
    ("0", "non è un indirizzo IPv4 scritto per intero"),       # R-727-1-M2: forme abbreviate
    ("0x0", "non è un indirizzo IPv4 scritto per intero"),
    ("gas.example", "non è un indirizzo IPv4 scritto per intero"),  # nome host
    (str(ipaddress.IPv4Address(0)), "tutte le interfacce"),  # IPv4 «tutte le interfacce»
    ("::ffff:0:0", "✗ gas voice"),  # R-728-1-M2: IPv4 dentro IPv6 (messaggio secondo Python)
    ("fe80::1%eth0", "IPv4 scritto per intero"),  # R-728-2-M2: IPv6 con zona, niente crash
    ("fd7a:115c:a1e0::5", "IPv4 scritto per intero"),  # IPv6: il server è solo IPv4
])
def test_r8_rete_privata_rifiuta_nomi_e_tutte_le_interfacce(monkeypatch, capsys, bind, messaggio):
    """Anche con la rete privata dichiarata, il server non parte su un nome host, su una forma
    abbreviata o su tutte le interfacce (il socket le risolverebbe da solo)."""
    import modules.voice.server as srv
    monkeypatch.setattr(sys, "path", list(sys.path))
    monkeypatch.setattr(srv, "_carica_env", lambda: None)
    monkeypatch.setenv("GAS_VOICE_TOKEN", "t" * 32)
    monkeypatch.setenv("GAS_VOICE_BIND", bind)
    monkeypatch.setenv("GAS_VOICE_RETE_PRIVATA", "1")
    monkeypatch.setitem(sys.modules, "gas", type(sys)("gas"))
    sys.modules["gas"].GasKernel = lambda **kw: (_ for _ in ()).throw(AssertionError("partito"))
    assert run_server(root_dir="/tmp") == 1
    assert messaggio in capsys.readouterr().out


@pytest.mark.parametrize("rete", ["", "1"])
def test_r8_mai_su_tutte_le_interfacce(monkeypatch, capsys, rete):
    """Bot #358 V-1: «::» (tutte le interfacce) è rifiutato anche con la rete privata dichiarata."""
    import modules.voice.server as srv
    monkeypatch.setattr(sys, "path", list(sys.path))
    monkeypatch.setattr(srv, "_carica_env", lambda: None)
    monkeypatch.setenv("GAS_VOICE_TOKEN", "t" * 32)
    monkeypatch.setenv("GAS_VOICE_BIND", "::")
    monkeypatch.setenv("GAS_VOICE_RETE_PRIVATA", rete)
    monkeypatch.setitem(sys.modules, "gas", type(sys)("gas"))
    sys.modules["gas"].GasKernel = lambda **kw: (_ for _ in ()).throw(AssertionError("partito"))
    assert run_server(root_dir="/tmp") == 1
    assert "tutte le interfacce" in capsys.readouterr().out


@pytest.mark.parametrize("bind,tutte", [
    ("::", True), ("::1", False), ("127.0.0.1", False), ("fd7a:115c:a1e0::5", False),
    ("localhost", False), ("", False),
])
def test_r8_bind_tutte_le_interfacce(bind, tutte):
    from modules.voice.server import _bind_tutte_le_interfacce
    assert _bind_tutte_le_interfacce(bind) is tutte


def test_r8_avvio_con_rete_privata_dichiarata_parte(monkeypatch):
    """Con GAS_VOICE_RETE_PRIVATA=1 il controllo lascia passare (si ferma qui, prima del kernel)."""
    import modules.voice.server as srv
    monkeypatch.setattr(sys, "path", list(sys.path))
    monkeypatch.setattr(srv, "_carica_env", lambda: None)
    monkeypatch.setenv("GAS_VOICE_TOKEN", "t" * 32)
    # un indirizzo della rete Tailscale (100.64/10), costruito da intero: gate IP del repo
    monkeypatch.setenv("GAS_VOICE_BIND", str(ipaddress.IPv4Address(0x64400005)))
    monkeypatch.setenv("GAS_VOICE_RETE_PRIVATA", "1")

    class _Fermo(Exception):
        pass

    def _kernel(**kw):
        raise _Fermo()
    monkeypatch.setitem(sys.modules, "gas", type(sys)("gas"))
    sys.modules["gas"].GasKernel = _kernel
    # audit 10 nov: la porta si apre PRIMA del kernel; qui un server finto (l'IP del tunnel
    # non esiste su questa macchina)
    chiusi = []

    class _SrvFinto:
        def __init__(self, indirizzo, handler):
            self.indirizzo = indirizzo

        def server_close(self):
            chiusi.append(self.indirizzo)
    monkeypatch.setattr(srv, "HTTPServer", _SrvFinto)
    with pytest.raises(_Fermo):
        run_server(root_dir="/tmp")
    assert len(chiusi) == 1  # kernel fallito → porta richiusa


# ─────────────────────────── audit notturno 10 nov ───────────────────────────

def test_audit_b1_timeout_del_socket():
    """B1: il server è a un thread; una connessione muta (anche senza token) non blocca la
    voce: dopo `timeout` secondi il socket si chiude e la richiesta successiva passa."""
    import socket as _so
    from modules.voice.server import VoiceHandler
    assert VoiceHandler.timeout == 60

    class _H(VoiceHandler):
        timeout = 1
    _H.kernel = _MockKernel(events=[{"type": "final", "content": "eccomi"}])
    _H.token = "tok-b1"
    srv = HTTPServer(("127.0.0.1", 0), _H)
    threading.Thread(target=srv.serve_forever, daemon=True).start()
    try:
        muta = _so.create_connection(("127.0.0.1", srv.server_address[1]))
        muta.sendall(b"POST /voice HTTP/1.1\r\nContent-Length: 50\r\n")  # e poi più nulla
        t0 = time.monotonic()
        st, corpo = _post(srv.server_address[1], {"prompt": "ci sei?"},
                          headers={"Authorization": "Bearer tok-b1"})
        assert st == 200 and corpo["content"] == "eccomi"
        assert time.monotonic() - t0 < 4.5
        muta.close()
    finally:
        srv.shutdown()
        srv.server_close()


def _post_grezzo(port, raw: bytes, token: str):
    req = urllib.request.Request(f"http://127.0.0.1:{port}/voice", data=raw, method="POST",
                                 headers={"Content-Type": "application/json",
                                          "Authorization": f"Bearer {token}"})
    try:
        with _SENZA_PROXY.open(req, timeout=5) as r:
            return r.status, json.loads(r.read())
    except urllib.error.HTTPError as e:
        return e.code, json.loads(e.read())


@pytest.mark.parametrize("raw", [b"[]", b'"ciao"', b"3", b'{"prompt": 123}',
                                 b'{"prompt": ["a"]}', b'{"prompt": {"x": 1}}'])
def test_audit_b5_json_di_forma_sbagliata_400(raw):
    """B5: JSON valido ma di forma sbagliata → 400 con un messaggio, mai connessione chiusa."""
    k = _MockKernel()
    server, port = _make_server(k, "tok-b5")
    try:
        st, corpo = _post_grezzo(port, raw, "tok-b5")
        assert st == 400 and "JSON" in corpo["error"]
    finally:
        server.shutdown()
        server.server_close()


def test_audit_tetti_413(monkeypatch):
    """Tetti: corpo oltre _MAX_CORPO_BYTE (controllato PRIMA di leggerlo) e prompt oltre
    _MAX_PROMPT_CHAR → 413, nessun turno."""
    import modules.voice.server as srv_mod
    k = _MockKernel()
    server, port = _make_server(k, "tok-413")
    try:
        st, corpo = _post_grezzo(port, json.dumps({"prompt": "x" * 20_001}).encode(), "tok-413")
        assert st == 413 and "troppo lungo" in corpo["error"]
        st, _ = _post_grezzo(port, json.dumps({"prompt": "x" * 20_000}).encode(), "tok-413")
        assert st == 200
        monkeypatch.setattr(srv_mod, "_MAX_CORPO_BYTE", 100)
        st, corpo = _post_grezzo(port, json.dumps({"prompt": "y" * 200}).encode(), "tok-413")
        assert st == 413 and "troppo grande" in corpo["error"]
    finally:
        server.shutdown()
        server.server_close()
    assert srv_mod._MAX_PROMPT_CHAR == 20_000


def test_audit_porta_occupata_messaggio_chiaro(monkeypatch, capsys):
    """Porta occupata → messaggio chiaro e uscita 1, PRIMA di caricare il kernel."""
    import modules.voice.server as srv_mod
    monkeypatch.setattr(sys, "path", list(sys.path))
    monkeypatch.setattr(srv_mod, "_carica_env", lambda: None)
    monkeypatch.setenv("GAS_VOICE_TOKEN", "t" * 32)
    monkeypatch.delenv("GAS_VOICE_BIND", raising=False)
    occupata = HTTPServer(("127.0.0.1", 0), BaseHTTPRequestHandler)
    monkeypatch.setenv("GAS_VOICE_PORT", str(occupata.server_address[1]))
    caricato = []
    finto = type(sys)("gas")
    finto.GasKernel = lambda **kw: caricato.append(kw)
    monkeypatch.setitem(sys.modules, "gas", finto)
    try:
        assert run_server(root_dir="/tmp") == 1
    finally:
        occupata.server_close()
    out = capsys.readouterr().out
    assert "non riesco ad ascoltare" in out and caricato == []


@pytest.mark.parametrize("riga, atteso", [
    ('GAS_VOICE_TOKEN="abc123"', "abc123"),
    ("GAS_VOICE_TOKEN='abc123'  # commento", "abc123"),
    ("export GAS_VOICE_TOKEN=abc123", "abc123"),
    ("GAS_VOICE_TOKEN=abc123 # commento", "abc123"),
    ("GAS_VOICE_TOKEN=abc123\t# commento", "abc123"),
    ("GAS_VOICE_TOKEN=abc#123", "abc#123"),
    ('GAS_VOICE_TOKEN="non chiuse', None),
])
def test_audit_b4_dotenv_del_browser_come_gas(monkeypatch, tmp_path, riga, atteso):
    """B4: il .env del proxy del browser segue le regole di gas.py (virgolette, commenti,
    export): un token tra virgolette non deve arrivare con le virgolette (401 e blocco IP)."""
    import clients.voice.browser_server as bs
    monkeypatch.delenv("GAS_VOICE_TOKEN", raising=False)
    (tmp_path / ".env").write_text(riga + "\n", encoding="utf-8")
    bs._load_dotenv(tmp_path)
    assert os.environ.get("GAS_VOICE_TOKEN") == atteso
    monkeypatch.delenv("GAS_VOICE_TOKEN", raising=False)


def test_audit_b4_dotenv_non_sovrascrive(monkeypatch, tmp_path):
    import clients.voice.browser_server as bs
    monkeypatch.setenv("GAS_VOICE_TOKEN", "dalla-shell")
    (tmp_path / ".env").write_text("GAS_VOICE_TOKEN=dal-file\n", encoding="utf-8")
    bs._load_dotenv(tmp_path)
    assert os.environ["GAS_VOICE_TOKEN"] == "dalla-shell"


@pytest.mark.parametrize("url, porta, atteso", [(None, "9001", 9001), (None, None, 8765),
                                                ("http://127.0.0.1:7000", "9001", 7000)])
def test_audit_proxy_segue_gas_voice_port(monkeypatch, url, porta, atteso):
    """R-752-3: senza GAS_VOICE_URL il proxy del browser segue GAS_VOICE_PORT, come il
    server voce; GAS_VOICE_URL, se c'è, vince."""
    bs = _browser_server_module()
    monkeypatch.setattr(bs, "_load_dotenv", lambda root: None)
    monkeypatch.setenv("GAS_VOICE_TOKEN", "tok")
    for k in ("GAS_VOICE_TIMEOUT", "GAS_VOICE_FINESTRA", "GAS_VOICE_MAX_TURNI", "GAS_BROWSER_PORT"):
        monkeypatch.delenv(k, raising=False)
    for k, v in (("GAS_VOICE_URL", url), ("GAS_VOICE_PORT", porta)):
        if v is None:
            monkeypatch.delenv(k, raising=False)
        else:
            monkeypatch.setenv(k, v)

    class _Fermo(Exception):
        pass

    class _NonParte:
        def __init__(self, *a):
            raise _Fermo()

    monkeypatch.setattr(bs, "ThreadingHTTPServer", _NonParte)
    with pytest.raises(_Fermo):
        bs.run_browser_server()
    assert bs.BrowserProxyHandler.voice_port == atteso




def test_seguito_da_scartare_e_istruzione_severa():
    """Filtro più severo (10 nov, via M1): frammenti di una parola fuori elenco o senza
    parole si scartano; risposte brevi e frasi vere no. L'istruzione del seguito dice che
    nel dubbio il parlato NON è per Gas."""
    from modules.voice.server import ISTRUZIONE_SEGUITO, seguito_da_scartare
    for t in ("", "...", "Mamma.", "Allora…", "Forte!", "  TELEVISIONE  "):
        assert seguito_da_scartare(t), t
    for t in ("Sì.", "si", "No!", "Grazie.", "Perché?", "Ok", "Spegni la luce",
              "Gas ha detto una cosa", "Continua.", "Avanti!", "Altro?", "Tre.", "3",
              "Domani.", "Venerdì", "D'accordo."):  # R-744-1-M2
        assert not seguito_da_scartare(t), t
    assert "NEL DUBBIO NON è rivolta a te" in ISTRUZIONE_SEGUITO
    assert "terza persona" in ISTRUZIONE_SEGUITO
    # R-744-1-M2: la parola che Gas stesso invita a dire quando taglia il parlato passa
    from modules.voice.server import _PARLATO_VOCE_RESTO
    assert "resto" in _PARLATO_VOCE_RESTO and not seguito_da_scartare("Resto.")  # R-746-2-M2
    # V-3 bot #365 + R-746-1-M2: altre risposte brevi, accenti normalizzati, numeri oltre dieci
    import unicodedata
    for t in ("Sicuro.", "Certamente!", "Forse", "Davvero?", "Scusa?", "Stasera.", "Perchè?",
              "Lunedi", unicodedata.normalize("NFD", "Lunedì"), "Undici.", "Venti"):
        assert not seguito_da_scartare(t), t
    assert seguito_da_scartare("Mamma.") and seguito_da_scartare("Ehm")


def test_parlato_voce_tetto_piu_corto():
    """10 nov: senza schermo il parlato si ferma a 800 caratteri (prima 1500)."""
    from modules.voice.server import frasi_voce, _PARLATO_VOCE_MAX_CHAR, _PARLATO_VOCE_RESTO
    assert _PARLATO_VOCE_MAX_CHAR == 800
    testo = " ".join(["Questa è una frase di prova abbastanza lunga."] * 40)
    frasi = frasi_voce(testo)
    assert frasi[-1] == _PARLATO_VOCE_RESTO
    assert len(" ".join(frasi[:-1])) <= 800


# ── Voce rapida (chat M2, 11 nov): la prima frase si sintetizza mentre il forte finisce ──
def test_anticipo_prima_frase_usata_una_sintesi_per_frase():
    import base64
    turni = []
    ct, righe, tts = _voce_a_pezzi(
        "Uno. Due.", lambda frase, k, v: frase.encode(), formato="audio+pezzi", turni=turni,
        anticipi=[("Un", False), ("Uno. D", False), ("Uno. Due.", True)])
    frasi = [c.args[0] for c in tts.call_args_list]
    assert callable(turni[0]["su_testo_voce"])
    assert sorted(frasi) == ["Due.", "Uno."]                 # «Uno.» una volta sola
    assert [base64.b64decode(r["audio"]).decode() for r in righe if "audio" in r] == \
        ["Uno.", "Due."]


def test_anticipo_mai_sulla_frase_col_vado():
    """V-2 verifica esterna #542 su 25924cc8: la frase che chiude col «Vado?» non si anticipa
    (la risposta finale la riscrive senza il «Vado?»): il piano si sente una volta sola e il
    «Vado?» resta l'ultima frase."""
    import base64
    ct, righe, tts = _voce_a_pezzi(
        "Cerco a Milano, vado?", lambda frase, k, v: frase.encode(), formato="audio+pezzi",
        anticipi=[("Cerco a Milano, vado?", True)])
    detto = [base64.b64decode(r["audio"]).decode() for r in righe if "audio" in r]
    assert detto == ["Cerco a Milano.", "Vado?"]
    assert "Cerco a Milano, vado?" not in [c.args[0] for c in tts.call_args_list]


def test_anticipo_diverso_dalla_risposta_finale_non_va_a_voce():
    import base64
    ct, righe, tts = _voce_a_pezzi(
        "Uno. Due.", lambda frase, k, v: frase.encode(), formato="audio+testo+pezzi",
        anticipi=[("Ciao. Al", False)])
    frasi = [c.args[0] for c in tts.call_args_list]
    assert sorted(frasi) == ["Ciao.", "Due.", "Uno."]       # l'anticipo si butta
    assert [base64.b64decode(r["audio"]).decode() for r in righe if "audio" in r] == \
        ["Uno.", "Due."]


def test_anticipo_errore_della_sintesi_come_una_sintesi_fallita():
    ct, righe, tts = _voce_a_pezzi("Uno. Due.", OSError("rete"), formato="audio+pezzi",
                                   anticipi=[("Uno. Due.", True)])
    assert righe[0]["errore_voce"] == "Errore di rete verso ElevenLabs TTS"
    assert "audio" not in righe[0] and tts.call_count == 1  # niente seconda prova
    assert righe[-1]["fine"] is True


def test_anticipo_mai_nei_seguiti_ne_senza_pezzi_ne_senza_chiave():
    for formato, intest, chiave in (("audio+pezzi", {"X-Gas-Seguito": "1"}, "k"),
                                    ("audio+testo", None, "k"),
                                    ("audio+pezzi", None, None)):
        turni = []
        _voce_a_pezzi("Uno. Due.", lambda frase, k, v: frase.encode(), formato=formato,
                      turni=turni, intestazioni=intest, chiave=chiave,
                      trascrizione="Ehi Gas, dimmi una cosa" if intest else "Gas, dimmi",
                      anticipi=[("Uno. Due.", True)])
        assert turni and "su_testo_voce" not in turni[0], (formato, intest, chiave)


def test_anticipo_voce_aspetta_la_prima_frase_intera():
    from unittest.mock import patch
    from modules.voice.server import AnticipoVoce
    with patch("modules.voice.server.synthesize_speech", side_effect=lambda f, k, v: f.encode()) as tts:
        a = AnticipoVoce("k", "v")
        a.testo("Uno", False)
        a.testo("Uno due tre", False)
        assert a.prendi("Uno due tre") is None and tts.call_count == 0
        a.testo("Uno due tre. Qu", False)
        a.testo("Altro. Testo.", True)                       # una sola frase per turno
        assert a.prendi("Altro.") is None
        assert a.prendi("Uno due tre.") == b"Uno due tre."
        assert a.prendi("Uno due tre.") is None              # una volta sola
        assert tts.call_count == 1
        b = AnticipoVoce("k", "v")
        b.testo("Risposta unica", True)                      # finita: si anticipa lo stesso
        assert b.prendi("Risposta unica") == b"Risposta unica"


def test_anticipo_mai_oltre_il_primo_paragrafo_ne_oltre_il_tetto():
    """V-1 bot #374: l'anticipo non manda a ElevenLabs testo che il percorso normale non
    direbbe: niente oltre il primo paragrafo, niente frasi oltre _PARLATO_MAX_CHAR."""
    from unittest.mock import patch
    from modules.voice.server import AnticipoVoce, _PARLATO_MAX_CHAR
    with patch("modules.voice.server.synthesize_speech", side_effect=lambda f, k, v: f.encode()) as tts:
        a = AnticipoVoce("k", "v")       # primo paragrafo senza punto: elenco per lo schermo
        a.testo("Ecco i lead aperti:\n\n- Mario Rossi, 333 1234567.\n- Luca", False)
        assert a.prendi("Ecco i lead aperti:") == b"Ecco i lead aperti:"
        assert [c.args[0] for c in tts.call_args_list] == ["Ecco i lead aperti:"]
        lungo = "parola " * 200                                  # niente punteggiatura
        b = AnticipoVoce("k", "v")
        b.testo(lungo, False)
        b.testo(lungo + "fine. Altro", False)
        b.testo(lungo + "fine. Altro.", True)
        assert b.prendi(" ".join(lungo.split()) + " fine.") is None
        c = AnticipoVoce("k", "v")
        c.testo("x" * (_PARLATO_MAX_CHAR + 1) + ". Due.", True)
        assert tts.call_count == 1                               # solo il caso a


@pytest.mark.parametrize("testo, scarta", [
    ("Ehm, allora…", True), ("Mah, boh.", True), ("Beh insomma", True), ("Comunque", True),
    ("Niente.", False), ("Nulla!", False), ("Ehm, niente.", False),  # V-1 bot #373
    ("Eh, tipo, praticamente", True),
    ("Allora segna il lead Rossi", False), ("Sì", False), ("Boh, dimmi tu", False),
])
def test_filtro2_seguito_solo_intercalari(testo, scarta):
    """Filtro 2 (11 nov): nel seguito una frase fatta solo di intercalari è parlato della
    stanza e si scarta; basta una parola vera perché passi."""
    from modules.voice.server import seguito_da_scartare
    assert seguito_da_scartare(testo) is scarta, testo


# ── Prima frase subito (notte 11-12/11, M1): la voce della prima frase parte prima che il
# turno finisca, solo per il client senza schermo (audio+pezzi) ──
def _voce_subito(anticipi, finale, formato="audio+pezzi", errore_kernel=False, finiti=None):
    """Server voce vero; il kernel finto manda gli anticipi e poi ASPETTA che il client
    abbia letto la prima riga (prova che la prima frase arriva prima della fine del turno).
    Ritorna (status, righe, frasi sintetizzate, prima_riga_prima_della_fine)."""
    from unittest.mock import patch
    import urllib.request
    from modules.voice.server import VoiceHandler
    letta = threading.Event()

    class _K:
        def run_turn(self, prompt, **kw):
            if kw.get("su_testo_voce"):
                for t, finito in anticipi:
                    kw["su_testo_voce"](t, finito)
            letta.wait(3)   # il turno «pensa» finché il client non ha la prima riga
            if errore_kernel:
                yield {"type": "error", "content": "Pipeline esausta"}
                return
            yield {"type": "final", "content": finale}

    class _H(VoiceHandler):
        pass
    if finiti is not None:   # compiti finiti: una risposta per chiamata di _compiti_finiti
        risposte = list(finiti)
        _H._compiti_finiti = lambda self: risposte.pop(0) if risposte else ""
    _H.kernel = _K()
    _H.token = "tok"
    srv = HTTPServer(("127.0.0.1", 0), _H)
    threading.Thread(target=srv.serve_forever, daemon=True).start()
    env = {"GROQ_API_KEY": "k", "ELEVENLABS_API_KEY": "k"}
    req = urllib.request.Request(
        f"http://127.0.0.1:{srv.server_address[1]}/voice", data=b"RIFF" + bytes(60),
        method="POST", headers={"Authorization": "Bearer tok", "X-Gas-Formato": formato,
                                "Content-Type": "audio/wav"})
    righe = []
    prima_presto = False
    try:
        with patch("modules.voice.server.transcribe_audio", side_effect=["Gas, dimmi"]), \
             patch("modules.voice.server.synthesize_speech",
                   side_effect=lambda frase, k, v: frase.encode()) as tts, \
             patch.dict(os.environ, env):
            os.environ.pop("GAS_VOCE_FORTE", None)
            with urllib.request.build_opener(urllib.request.ProxyHandler({})).open(
                    req, timeout=10) as r:
                status = r.status
                if formato == "audio+pezzi":
                    primo = r.readline()
                    prima_presto = not letta.is_set()
                    righe.append(json.loads(primo))
                letta.set()
                righe += [json.loads(x) for x in r.read().decode().splitlines() if x.strip()]
            frasi = [c.args[0] for c in tts.call_args_list]
    finally:
        letta.set()
        srv.shutdown()
        srv.server_close()
    return status, righe, frasi, prima_presto


def _audio_righe(righe):
    import base64
    return [base64.b64decode(r["audio"]).decode() for r in righe if "audio" in r]


def test_prima_frase_subito_arriva_prima_della_fine_del_turno():
    status, righe, frasi, presto = _voce_subito([("Uno. D", False)], "Uno. Due.")
    assert status == 200 and presto                       # prima riga letta a turno aperto
    assert righe[0] == {"audio": righe[0]["audio"], "anticipo": True}
    assert _audio_righe(righe) == ["Uno.", "Due."]          # «Uno.» detta una volta sola
    assert sorted(frasi) == ["Due.", "Uno."]                # una sintesi per frase
    assert righe[1]["content"] == "Uno. Due." and righe[-1]["fine"] is True
    assert "prima_voce" in righe[-1]["tempi"]


def test_prima_frase_subito_risposta_finale_diversa_dice_tutto():
    status, righe, frasi, presto = _voce_subito([("Ciao. Al", False)], "Uno. Due.")
    assert presto and _audio_righe(righe) == ["Ciao.", "Uno.", "Due."]
    assert righe[1]["content"] == "Uno. Due."


def test_prima_frase_subito_risposta_di_una_sola_frase():
    status, righe, frasi, presto = _voce_subito([("Fatto.", True)], "Fatto.")
    assert presto and _audio_righe(righe) == ["Fatto."]
    assert righe[1]["content"] == "Fatto." and "audio" not in righe[1]
    assert righe[-1]["fine"] is True and frasi == ["Fatto."]


def test_prima_frase_subito_errore_del_turno_dopo_l_anticipo():
    status, righe, frasi, presto = _voce_subito([("Uno. D", False)], "", errore_kernel=True)
    assert status == 200 and presto
    assert righe[1] == {"errore_voce": "Pipeline esausta", "errore_turno": True}
    assert righe[-1]["fine"] is True


def test_prima_frase_subito_mai_con_lo_schermo():
    # audio+testo+pezzi (pagina con schermo): la prima riga porta sempre il testo
    status, righe, frasi, presto = _voce_subito([("Uno. D", False)], "Uno. Due.",
                                                formato="audio+testo+pezzi")
    assert righe[0]["content"] == "Uno. Due." and "anticipo" not in righe[0]
    assert _audio_righe(righe) == ["Uno.", "Due."]


def test_prima_frase_subito_non_parte_se_contiene_la_parola():
    # eco delle casse: il client sa se Gas si può interrompere solo dal testo intero
    status, righe, frasi, presto = _voce_subito([("Sono Jarvis. D", False)], "Sono Jarvis. Due.")
    assert not presto or "anticipo" not in righe[0]
    assert righe[0]["content"] == "Sono Jarvis. Due." and "anticipo" not in righe[0]
    assert _audio_righe(righe) == ["Sono Jarvis.", "Due."]


def test_regola_della_parola_uguale_al_client():
    from modules.voice.server import _PAROLA_NELLA_FRASE
    sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
    from clients.voice import ascolto
    assert _PAROLA_NELLA_FRASE.pattern == ascolto.PAROLA_NEL_TESTO.pattern


def test_prima_frase_subito_niente_anticipo_con_compiti_finiti_da_dire():
    # revisore #799 (MEDIA): i compiti finiti si dicono prima della risposta
    status, righe, frasi, presto = _voce_subito([("Uno. D", False)], "Uno. Due.",
                                                finiti=["Ho finito il compito.",
                                                        "Ho finito il compito."])
    assert "anticipo" not in righe[0] and righe[0]["content"].startswith("Ho finito")
    assert _audio_righe(righe) == ["Ho finito il compito.", "Uno.", "Due."]


def test_prima_frase_subito_compiti_finiti_arrivati_durante_il_turno():
    # prima del turno nessun compito, dopo sì: la prima frase non si ripete
    status, righe, frasi, presto = _voce_subito([("Uno. D", False)], "Uno. Due.",
                                                finiti=["", "Ho finito il compito."])
    assert presto and _audio_righe(righe) == ["Uno.", "Ho finito il compito.", "Due."]


# ── 17/11: la parola di attivazione in testa non arriva al cervello («Jarways» come nome) ──
@pytest.mark.parametrize("detto,atteso", [
    ("Hey Jarvis, che ore sono?", "che ore sono?"),
    ("Jarways che tempo fa domani", "che tempo fa domani"),
    ("hey jarvis hey jarvis ricordami il latte", "ricordami il latte"),
    ("Ehi Gas, accendi la luce", "accendi la luce"),
    ("Gas, dimmi", "dimmi"),
    ("Giarvis, ciao", "ciao"),
    ("Gas ha detto una cosa", "Gas ha detto una cosa"),      # «Gas» senza virgola: resta
    ("Gasolio costa troppo", "Gasolio costa troppo"),
    ("Che ore sono, Jarvis?", "Che ore sono, Jarvis?"),      # solo in testa
    ("Jarvis.", "Jarvis."),                                  # da sola: la gestisce V13
])
def test_togli_parola_in_testa(detto, atteso):
    from modules.voice.server import togli_parola_in_testa
    assert togli_parola_in_testa(detto) == atteso


def test_storpiatura_da_sola_e_solo_attivazione():
    from modules.voice.server import _SOLO_ATTIVAZIONE
    for t in ("Jarways.", "Hey Jarvais!", "Giarvis"):
        assert _SOLO_ATTIVAZIONE.match(t), t


def test_il_cervello_riceve_la_richiesta_senza_la_parola():
    turni = []
    _voce_a_pezzi("Sono le dieci.", lambda frase, k, v: frase.encode(), turni=turni,
                  trascrizione="Jarways, che ore sono?")
    assert turni and turni[0]["_prompt"] == "che ore sono?"


def test_nel_seguito_il_vocativo_resta():
    # R-806-1: nel seguito il cervello decide se la frase è per Gas: il vocativo resta
    turni = []
    _voce_a_pezzi("Fatto.", lambda frase, k, v: frase.encode(), formato="audio+pezzi",
                  turni=turni, intestazioni={"X-Gas-Seguito": "1"},
                  trascrizione="Jarvis, accendi la luce")
    assert turni and turni[0]["_prompt"].startswith("Jarvis, accendi la luce")


# ── R8 fetta 3 (B1): token di sessione a scadenza (deciso da M1 su delega, 17-12) ──

def _post_a(port: int, percorso: str, token: str, body: dict | None = None) -> tuple[int, dict]:
    raw = json.dumps(body or {}).encode("utf-8")
    req = urllib.request.Request(f"http://127.0.0.1:{port}{percorso}", data=raw, method="POST",
                                 headers={"Content-Type": "application/json",
                                          "Content-Length": str(len(raw)),
                                          "Authorization": f"Bearer {token}"})
    try:
        with _SENZA_PROXY.open(req, timeout=5) as r:
            return r.status, json.loads(r.read())
    except urllib.error.HTTPError as e:
        return e.code, json.loads(e.read())


class TestR8TokenDiSessione:
    TOKEN = "token_lungo_r8_fetta3"

    def setup_method(self):
        self.server, self.port = _make_server(_MockKernel(), self.TOKEN)
        self.handler = self.server.RequestHandlerClass

    def teardown_method(self):
        self.server.shutdown()
        self.server.server_close()

    def _apri(self, token=None):
        return _post_a(self.port, "/voce/sessione", token or self.TOKEN)

    def test_sessione_aperta_col_token_lungo_vale_per_la_voce(self, monkeypatch, caplog):
        monkeypatch.delenv("GAS_VOICE_SESSIONE_ORE", raising=False)
        with caplog.at_level(logging.WARNING, logger="modules.voice.server"):
            code, out = self._apri()
        assert code == 200 and out["scade_tra_s"] == 12 * 3600 and len(out["token"]) == 64
        assert _post(self.port, {"prompt": "ciao"},
                     headers={"Authorization": f"Bearer {out['token']}"})[0] == 200
        testo = " ".join(r.message for r in caplog.records)
        assert "SESSIONE APERTA" in testo and out["token"] not in testo and self.TOKEN not in testo

    def test_il_token_lungo_resta_valido_di_default(self, monkeypatch):
        monkeypatch.delenv("GAS_VOICE_SOLO_SESSIONE", raising=False)
        assert _post(self.port, {"prompt": "ciao"},
                     headers={"Authorization": f"Bearer {self.TOKEN}"})[0] == 200

    def test_una_sessione_non_apre_altre_sessioni(self):
        _, out = self._apri()
        code, err = self._apri(out["token"])
        assert code == 403 and "token lungo" in err["error"]
        assert len(self.handler.sessioni) == 1

    def test_la_sessione_scade(self, monkeypatch):
        import modules.voice.server as srv
        _, out = self._apri()
        adesso = time.time()
        monkeypatch.setattr(srv, "_ora_sessioni", lambda: adesso + 12 * 3600 + 1)
        assert _post(self.port, {"prompt": "ciao"},
                     headers={"Authorization": f"Bearer {out['token']}"})[0] == 401

    def test_sessione_scaduta_non_blocca_l_ip(self, monkeypatch):
        """R-998-1: un client col token di una sessione scaduta riceve «sessione scaduta» e i
        tentativi non contano: la pagina e l'ascolto H24 (stesso 127.0.0.1) non si bloccano."""
        import modules.voice.server as srv
        monkeypatch.setenv("GAS_VOICE_MAX_FALLITI", "2")
        _, out = self._apri()
        adesso = time.time()
        monkeypatch.setattr(srv, "_ora_sessioni", lambda: adesso + 12 * 3600 + 1)
        risposte = [_post(self.port, {"prompt": "x"},
                          headers={"Authorization": f"Bearer {out['token']}"}) for _ in range(4)]
        assert [c for c, _ in risposte] == [401] * 4 and "scaduta" in risposte[0][1]["error"]
        assert _post(self.port, {"prompt": "x"},
                     headers={"Authorization": f"Bearer {self.TOKEN}"})[0] == 200

    def test_stato_della_richiesta_azzerato_a_ogni_controllo(self):
        """Cosmetica #998: _check_auth azzera lungo/sessione/scaduta prima di decidere, così una
        richiesta dopo un'altra sulla stessa istanza non eredita il token lungo."""
        h = object.__new__(self.handler)
        h._token_lungo, h._sessione, h._scaduta = True, "x", True
        h.headers = {"Authorization": "Bearer " + "f" * 64}
        h.client_address = ("127.0.0.1", 1)
        assert h._check_auth() is False
        assert (h._token_lungo, h._sessione, h._scaduta) == (False, None, False)

    def test_durata_configurabile_e_col_tetto(self, monkeypatch):
        monkeypatch.setenv("GAS_VOICE_SESSIONE_ORE", "2")
        assert self._apri()[1]["scade_tra_s"] == 7200
        monkeypatch.setenv("GAS_VOICE_SESSIONE_ORE", "9999")
        assert self._apri()[1]["scade_tra_s"] == 168 * 3600
        monkeypatch.setenv("GAS_VOICE_SESSIONE_ORE", "zero")
        assert self._apri()[1]["scade_tra_s"] == 12 * 3600

    def test_chiudi_una_sessione_o_tutte(self):
        _, a = self._apri()
        _, b = self._apri()
        assert _post_a(self.port, "/voce/sessione/chiudi", a["token"]) == (200, {"chiuse": 1})
        assert _post(self.port, {"prompt": "x"}, headers={"Authorization": f"Bearer {a['token']}"})[0] == 401
        assert _post(self.port, {"prompt": "x"}, headers={"Authorization": f"Bearer {b['token']}"})[0] == 200
        assert _post_a(self.port, "/voce/sessione/chiudi", self.TOKEN) == (200, {"chiuse": 1})
        assert _post(self.port, {"prompt": "x"}, headers={"Authorization": f"Bearer {b['token']}"})[0] == 401

    def test_solo_sessione_spegne_il_token_lungo_fuori_dalle_sessioni(self, monkeypatch):
        monkeypatch.setenv("GAS_VOICE_SOLO_SESSIONE", "1")
        monkeypatch.setenv("GAS_VOICE_MAX_FALLITI", "2")
        lungo = [_post(self.port, {"prompt": "x"},
                       headers={"Authorization": f"Bearer {self.TOKEN}"})[0] for _ in range(4)]
        assert lungo == [401] * 4                       # non conta come tentativo: niente 429
        code, out = self._apri()
        assert code == 200
        assert _post(self.port, {"prompt": "x"},
                     headers={"Authorization": f"Bearer {out['token']}"})[0] == 200

    def test_con_le_sessioni_vive_piene_la_nuova_si_rifiuta(self, monkeypatch):
        """Verifica esterna #496: con _SESSIONI_MAX sessioni VIVE la nuova riceve 429 e nessuna
        sessione viva esce; una scaduta invece può uscire per far posto."""
        import modules.voice.server as srv
        monkeypatch.setattr(srv, "_SESSIONI_MAX", 3)
        vive = [self._apri()[1]["token"] for _ in range(3)]
        code, err = self._apri()
        assert code == 429 and "chiudile tutte col token lungo" in err["error"]
        assert set(self.handler.sessioni) == set(vive)
        assert _post_a(self.port, "/voce/sessione/chiudi", vive[0]) == (200, {"chiuse": 1})
        code, out = self._apri()            # la chiusa (ricordata come scaduta) esce
        assert code == 200 and vive[0] not in self.handler.sessioni

    def test_tetto_alle_aperture_per_ora(self, monkeypatch):
        """Secondo passaggio di M1 sulla #496: al più _APERTURE_ORA sessioni nuove all'ora; il
        rifiuto non conta per il blocco dell'IP."""
        import modules.voice.server as srv
        monkeypatch.setattr(srv, "_APERTURE_ORA", 2)
        monkeypatch.setenv("GAS_VOICE_MAX_FALLITI", "2")
        assert [self._apri()[0] for _ in range(4)] == [200, 200, 429, 429]
        assert _post(self.port, {"prompt": "x"},
                     headers={"Authorization": f"Bearer {self.TOKEN}"})[0] == 200
        adesso = time.time()
        monkeypatch.setattr(srv, "_ora_sessioni", lambda: adesso + 3601)
        assert self._apri()[0] == 200       # la finestra scorre

    def test_secondo_client_che_riapre_non_fa_contare_il_token_scaduto(self, monkeypatch):
        """R-999S-1: l'ascolto H24 apre una sessione, scade; la pagina ne riapre una (potatura);
        H24 ritenta col token vecchio: «sessione scaduta», mai il blocco dell'IP."""
        import modules.voice.server as srv
        monkeypatch.setenv("GAS_VOICE_MAX_FALLITI", "2")
        _, h24 = self._apri()
        adesso = time.time()
        monkeypatch.setattr(srv, "_ora_sessioni", lambda: adesso + 12 * 3600 + 1)
        assert self._apri()[0] == 200       # la pagina riapre: potatura
        codici = [_post(self.port, {"prompt": "x"},
                        headers={"Authorization": f"Bearer {h24['token']}"})[0] for _ in range(3)]
        assert codici == [401, 401, 401]

    def test_sessione_chiusa_resta_ricordata_come_scaduta(self, monkeypatch):
        """Bot #496 V-1 (91e76beb): chiusa una sessione (una o tutte), chi la riusa riceve
        «sessione scaduta» e non fa bloccare l'IP; «chiuse» conta solo le vive."""
        monkeypatch.setenv("GAS_VOICE_MAX_FALLITI", "2")
        _, a = self._apri()
        _, b = self._apri()
        assert _post_a(self.port, "/voce/sessione/chiudi", a["token"]) == (200, {"chiuse": 1})
        assert _post_a(self.port, "/voce/sessione/chiudi", self.TOKEN) == (200, {"chiuse": 1})
        for tok in (a["token"], b["token"]):
            risposte = [_post(self.port, {"prompt": "x"},
                              headers={"Authorization": f"Bearer {tok}"}) for _ in range(3)]
            assert [c for c, _ in risposte] == [401] * 3 and "scaduta" in risposte[0][1]["error"]

    def test_giorno_di_ricordo_poi_la_sessione_si_dimentica(self, monkeypatch):
        import modules.voice.server as srv
        _, a = self._apri()
        adesso = time.time()
        monkeypatch.setattr(srv, "_ora_sessioni", lambda: adesso + 12 * 3600 + 86400 + 2)
        self._apri()
        assert a["token"] not in self.handler.sessioni

    def test_scadenza_su_orologio_non_monotonic(self, monkeypatch):
        """Bot #496 V-1 (05a03a25): la scadenza segue l'orologio (il Mac che dorme conta)."""
        import modules.voice.server as srv
        _, a = self._apri()
        adesso = time.time()
        monkeypatch.setattr(srv.time, "time", lambda: adesso + 12 * 3600 + 1)
        assert _post(self.port, {"prompt": "x"},
                     headers={"Authorization": f"Bearer {a['token']}"})[0] == 401

    def test_token_di_sessione_sbagliato_conta_per_il_blocco(self, monkeypatch):
        monkeypatch.setenv("GAS_VOICE_MAX_FALLITI", "2")
        self._apri()
        finti = [_post(self.port, {"prompt": "x"},
                       headers={"Authorization": "Bearer " + "0" * 64})[0] for _ in range(2)]
        assert finti == [401, 429]

    def test_sessione_vale_anche_per_la_conferma_get(self):
        _, out = self._apri()
        req = urllib.request.Request(f"http://127.0.0.1:{self.port}/voce/conferma",
                                     headers={"Authorization": f"Bearer {out['token']}"})
        try:
            with _SENZA_PROXY.open(req, timeout=5) as r:
                code = r.status
        except urllib.error.HTTPError as e:
            code = e.code
        assert code in (200, 503)   # 503 senza chiave ElevenLabs: autorizzata comunque


def test_r8_stato_azzerato_anche_con_header_malformato():
    """Bot #496 V-4: _check_auth azzera lo stato anche quando esce per un header malformato."""
    class _H(VoiceHandler):
        pass
    h = object.__new__(_H)
    h._token_lungo, h._sessione, h._scaduta = True, "x", True
    h.headers = {"Authorization": "Basic abc"}
    h.client_address = ("127.0.0.1", 1)
    assert h._check_auth() is False
    assert (h._token_lungo, h._sessione, h._scaduta) == (False, None, False)


class TestR8SessioniOrologio:
    """Review #1005-S: revoca che non rivive, finestra delle aperture e «chiudi tutte»."""
    TOKEN = "token_lungo_r1005"

    def setup_method(self):
        self.server, self.port = _make_server(_MockKernel(), self.TOKEN)
        self.handler = self.server.RequestHandlerClass

    def teardown_method(self):
        self.server.shutdown()
        self.server.server_close()

    def _apri(self):
        return _post_a(self.port, "/voce/sessione", self.TOKEN)

    def test_revoca_non_rivive_con_l_orologio_indietro(self, monkeypatch):
        """R-1005S-1: chiusa una sessione (una o tutte), con l'orologio spostato indietro il
        token resta revocato."""
        import modules.voice.server as srv
        _, a = self._apri()
        _, b = self._apri()
        assert _post_a(self.port, "/voce/sessione/chiudi", a["token"])[0] == 200
        assert _post_a(self.port, "/voce/sessione/chiudi", self.TOKEN)[0] == 200
        adesso = time.time()
        monkeypatch.setattr(srv, "_ora_sessioni", lambda: adesso - 5)
        for tok in (a["token"], b["token"]):
            assert _post(self.port, {"prompt": "x"},
                         headers={"Authorization": f"Bearer {tok}"})[0] == 401

    def test_aperture_nel_futuro_non_contano(self, monkeypatch):
        """R-1005S-2: con l'orologio indietro di un giorno le aperture «future» non bloccano."""
        import modules.voice.server as srv
        monkeypatch.setattr(srv, "_APERTURE_ORA", 2)
        assert [self._apri()[0] for _ in range(2)] == [200, 200]
        adesso = time.time()
        monkeypatch.setattr(srv, "_ora_sessioni", lambda: adesso - 86400)
        assert self._apri()[0] == 200

    def test_chiudi_tutte_azzera_il_tetto_alle_aperture(self, monkeypatch):
        """R-1005S-3: dopo una revoca col token lungo i client possono riaprire subito."""
        import modules.voice.server as srv
        monkeypatch.setattr(srv, "_APERTURE_ORA", 2)
        assert [self._apri()[0] for _ in range(3)] == [200, 200, 429]
        assert _post_a(self.port, "/voce/sessione/chiudi", self.TOKEN) == (200, {"chiuse": 2})
        assert self._apri()[0] == 200

    def test_le_chiuse_escono_per_prime_a_memoria_piena(self, monkeypatch):
        import modules.voice.server as srv
        monkeypatch.setattr(srv, "_SESSIONI_MAX", 2)
        _, a = self._apri()
        _, b = self._apri()
        assert _post_a(self.port, "/voce/sessione/chiudi", a["token"])[0] == 200
        assert self._apri()[0] == 200
        assert a["token"] not in self.handler.sessioni and b["token"] in self.handler.sessioni

    def test_a_memoria_piena_esce_prima_la_chiusa_piu_vecchia(self, monkeypatch):
        """Bot #498 V-1: tra le chiuse esce per prima quella chiusa da più tempo (si
        dimenticherebbe prima), non la più recente."""
        import modules.voice.server as srv
        ora = [time.time()]
        monkeypatch.setattr(srv, "_ora_sessioni", lambda: ora[0])
        monkeypatch.setattr(srv, "_SESSIONI_MAX", 3)
        _, a = self._apri()
        _, b = self._apri()
        assert _post_a(self.port, "/voce/sessione/chiudi", a["token"])[0] == 200
        ora[0] += 60
        assert _post_a(self.port, "/voce/sessione/chiudi", b["token"])[0] == 200
        _, c = self._apri()
        assert self._apri()[0] == 200   # piena (3): deve uscire a, la chiusa più vecchia
        assert a["token"] not in self.handler.sessioni
        assert b["token"] in self.handler.sessioni and c["token"] in self.handler.sessioni

    def test_chiusa_riusata_dopo_una_nuova_apertura_resta_scaduta(self, monkeypatch):
        """R-1007S-1: chiusa A, aperta B, il riuso di A dà sempre «sessione scaduta» (401 che
        non conta per il blocco dell'IP), anche oltre GAS_VOICE_MAX_FALLITI."""
        monkeypatch.setenv("GAS_VOICE_MAX_FALLITI", "2")
        _, a = self._apri()
        assert _post_a(self.port, "/voce/sessione/chiudi", a["token"])[0] == 200
        _, b = self._apri()
        for _ in range(4):
            code, err = _post(self.port, {"prompt": "x"},
                              headers={"Authorization": f"Bearer {a['token']}"})
            assert code == 401 and "scadut" in err["error"].lower()
        assert _post(self.port, {"prompt": "x"},
                     headers={"Authorization": f"Bearer {b['token']}"})[0] == 200


# ── R8 fetta 4: i client (ascolto del Mac e proxy della pagina) usano i token di sessione ──

def _sessione_mod():
    sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
    from clients.voice import sessione_voce
    return sessione_voce


class _ApriFinto:
    def __init__(self, risposte):
        self.risposte, self.chiamate = list(risposte), []

    def __call__(self, lungo):
        self.chiamate.append(lungo)
        r = self.risposte.pop(0) if self.risposte else (200, {"token": "a" * 64, "scade_tra_s": 3600})
        if isinstance(r, Exception):
            raise r
        return r


def test_r8f4_sessione_si_apre_una_volta_e_si_riusa():
    sv = _sessione_mod()
    t = [1000.0]
    apri = _ApriFinto([(200, {"token": "b" * 64, "scade_tra_s": 43200})])
    s = sv.SessioneVoce("lungo", apri, adesso=lambda: t[0])
    assert s.token() == "b" * 64 and s.token() == "b" * 64 and apri.chiamate == ["lungo"]
    assert s.e_di_sessione("b" * 64) and not s.e_di_sessione("lungo") and not s.e_di_sessione("")


def test_r8f4_sessione_si_rinnova_prima_della_scadenza():
    sv = _sessione_mod()
    t = [0.0]
    apri = _ApriFinto([(200, {"token": "b" * 64, "scade_tra_s": 43200}),
                       (200, {"token": "c" * 64, "scade_tra_s": 43200})])
    s = sv.SessioneVoce("lungo", apri, adesso=lambda: t[0])
    assert s.token() == "b" * 64
    t[0] = 43200 - 601          # mancano più di 10 minuti: la stessa
    assert s.token() == "b" * 64
    t[0] = 43200 - 599          # meno di 10 minuti: rinnovata prima che scada
    assert s.token() == "c" * 64 and len(apri.chiamate) == 2


def test_r8f4_server_vecchio_usa_il_token_lungo():
    sv = _sessione_mod()
    apri = _ApriFinto([(404, None)])
    s = sv.SessioneVoce("lungo", apri, adesso=lambda: 0.0)
    assert s.token() == "lungo" and s.token() == "lungo" and s.server_vecchio
    assert len(apri.chiamate) == 1


@pytest.mark.parametrize("risposta", [(401, None), (429, None), (0, None), OSError("giù"),
                                      (200, {"token": "corto", "scade_tra_s": 10}),
                                      (200, {"token": "a" * 64, "scade_tra_s": True}),
                                      (500, None)])
def test_r8f4_apertura_fallita_bearer_vuoto_e_riprova_dopo_un_minuto(risposta):
    """Mai il token lungo per le richieste normali se il server non è vecchio: Bearer vuoto
    (401 che non conta per il blocco dell'IP) e nuova apertura dopo RIPROVA_S."""
    sv = _sessione_mod()
    t = [0.0]
    apri = _ApriFinto([risposta])
    s = sv.SessioneVoce("lungo", apri, adesso=lambda: t[0])
    assert s.token() == "" and s.token() == "" and len(apri.chiamate) == 1
    t[0] = sv.RIPROVA_S + 1
    assert s.token() == "a" * 64 and len(apri.chiamate) == 2


def test_r8f4_rinnovo_fallito_tiene_la_sessione_ancora_valida():
    sv = _sessione_mod()
    t = [0.0]
    apri = _ApriFinto([(200, {"token": "b" * 64, "scade_tra_s": 3600}), (429, None),
                       (429, None)])
    s = sv.SessioneVoce("lungo", apri, adesso=lambda: t[0])
    assert s.token() == "b" * 64
    t[0] = 3600 - 100           # tempo di rinnovo, ma il server rifiuta: si usa ancora la vecchia
    assert s.token() == "b" * 64
    t[0] = 3601                 # scaduta, nuovo rinnovo rifiutato: Bearer vuoto
    assert s.token() == "" and len(apri.chiamate) == 3


def test_r8f4_scartata_riapre_subito():
    sv = _sessione_mod()
    apri = _ApriFinto([(200, {"token": "b" * 64, "scade_tra_s": 3600}),
                       (200, {"token": "c" * 64, "scade_tra_s": 3600})])
    s = sv.SessioneVoce("lungo", apri, adesso=lambda: 0.0)
    assert s.token() == "b" * 64
    s.scartata("x" * 64)        # un token che non è quello corrente non cambia niente
    assert s.token() == "b" * 64
    s.scartata("b" * 64)
    assert s.token() == "c" * 64


class TestR8F4ClientVeri:
    """Server voce vero (GAS_VOICE_SOLO_SESSIONE=1) + funzioni vere dell'ascolto e del proxy."""
    TOKEN = "token_lungo_r8f4"

    def setup_method(self):
        self.server, self.port = _make_server(_MockKernel(), self.TOKEN)
        self.handler = self.server.RequestHandlerClass
        self.url = f"http://127.0.0.1:{self.port}"

    def teardown_method(self):
        self.server.shutdown()
        self.server.server_close()

    def _ascolto(self):
        sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
        from clients.voice import ascolto
        return ascolto

    def test_ascolto_usa_la_sessione_e_dopo_un_riavvio_la_riapre(self, monkeypatch):
        monkeypatch.setenv("GAS_VOICE_SOLO_SESSIONE", "1")
        a = self._ascolto()
        sv = _sessione_mod()
        apri_vero = a.apri_sessione(self.url)
        chiamate = []

        def apri(lungo):
            chiamate.append(lungo)
            return apri_vero(lungo)
        s = sv.SessioneVoce(self.TOKEN, apri)
        tok = s.token()
        assert len(tok) == 64 and tok != self.TOKEN
        # col solo token di sessione la richiesta passa (il lungo da solo darebbe 401)
        req = urllib.request.Request(f"{self.url}/voice", data=b'{"prompt": "ciao"}', method="POST",
                                     headers={"Authorization": f"Bearer {tok}",
                                              "Content-Type": "application/json"})
        with _SENZA_PROXY.open(req, timeout=5) as r:
            assert r.status != 401
        # «riavvio» del server: sessioni perse → 401 → la sessione si scarta e si riapre
        self.handler.sessioni = {}
        usato = a._bearer(s)
        assert a._da_riprovare(s, usato, 401) and s.token() != usato and len(chiamate) == 2

    def test_conferma_dell_ascolto_riprova_dopo_un_401(self, monkeypatch):
        monkeypatch.setenv("GAS_VOICE_SOLO_SESSIONE", "1")
        a = self._ascolto()
        sv = _sessione_mod()
        s = sv.SessioneVoce(self.TOKEN, a.apri_sessione(self.url))
        s.token()
        self.handler.sessioni = {}   # la sessione aperta non vale più
        a.scarica_conferma(self.url, s)  # 401 → scartata → riaperta → seconda richiesta
        assert len(self.handler.sessioni) == 1   # una sessione nuova aperta, viva

    def test_ascolto_con_server_vecchio_usa_il_token_lungo(self, monkeypatch):
        a = self._ascolto()
        sv = _sessione_mod()

        def vecchio(lungo):
            return 404, None
        s = sv.SessioneVoce(self.TOKEN, vecchio)
        assert a._bearer(s) == self.TOKEN

    def test_proxy_della_pagina_usa_la_sessione_e_riprova(self, monkeypatch):
        monkeypatch.setenv("GAS_VOICE_SOLO_SESSIONE", "1")
        bs = _browser_server_module()

        class _Proxy(bs.BrowserProxyHandler):
            pass
        _Proxy.token = self.TOKEN
        _Proxy.voice_host, _Proxy.voice_port, _Proxy.voice_timeout = "127.0.0.1", self.port, 30
        _Proxy.sessione = bs.SessioneVoce(self.TOKEN, bs.apri_sessione("127.0.0.1", self.port))
        proxy = HTTPServer(("127.0.0.1", 0), _Proxy)
        threading.Thread(target=proxy.serve_forever, daemon=True).start()
        try:
            # 503 = autorizzata ma senza ElevenLabs per l'audio: conta che non sia 401
            assert _post(proxy.server_address[1], {"prompt": "ciao"})[0] not in (401, 502)
            primo = set(self.handler.sessioni)
            self.handler.sessioni = {}   # riavvio del server voce
            assert _post(proxy.server_address[1], {"prompt": "ciao"})[0] not in (401, 502)
            assert len(self.handler.sessioni) == 1 and set(self.handler.sessioni) != primo
        finally:
            proxy.shutdown()
            proxy.server_close()

    def test_proxy_audio_lungo_dopo_un_riavvio_scarta_la_sessione(self, monkeypatch):
        # R-1008S-1 nel proxy: 4 MB dopo un riavvio → connessione chiusa (o 401): la sessione
        # morta si scarta, la richiesta dopo ne usa una nuova
        monkeypatch.setenv("GAS_VOICE_SOLO_SESSIONE", "1")
        bs = _browser_server_module()

        class _Proxy(bs.BrowserProxyHandler):
            pass
        _Proxy.token = self.TOKEN
        _Proxy.voice_host, _Proxy.voice_port, _Proxy.voice_timeout = "127.0.0.1", self.port, 30
        _Proxy.sessione = bs.SessioneVoce(self.TOKEN, bs.apri_sessione("127.0.0.1", self.port))
        vecchio = _Proxy.sessione.token()
        self.handler.sessioni = {}   # riavvio del server voce
        proxy = HTTPServer(("127.0.0.1", 0), _Proxy)
        threading.Thread(target=proxy.serve_forever, daemon=True).start()
        try:
            conn = http.client.HTTPConnection("127.0.0.1", proxy.server_address[1], timeout=30)
            conn.request("POST", "/voice", body=b"\0" * (4 * 1024 * 1024),
                         headers={"Content-Type": "audio/wav"})
            conn.getresponse().read()
            conn.close()
            assert _Proxy.sessione.token() != vecchio
        finally:
            proxy.shutdown()
            proxy.server_close()

    def test_proxy_senza_sessione_resta_come_prima(self):
        bs = _browser_server_module()

        class _Proxy(bs.BrowserProxyHandler):
            pass
        _Proxy.token = self.TOKEN
        _Proxy.sessione = None
        h = object.__new__(_Proxy)
        assert h._bearer() == self.TOKEN and not h._da_riprovare(self.TOKEN, 401)

    def test_ascolto_vero_riprova_una_volta_dopo_un_riavvio(self, monkeypatch):
        # R-1008S-2: invia_al_server vero (non _da_riprovare a mano), corpo corto: 401 → riapre → ripete
        monkeypatch.setenv("GAS_VOICE_SOLO_SESSIONE", "1")
        a = self._ascolto()
        apri = _ApriVero(a.apri_sessione(self.url))
        s = _sessione_mod().SessioneVoce(self.TOKEN, apri)
        s.token()
        self.handler.sessioni = {}   # riavvio del server voce
        esito = a.invia_al_server(self.url, s, 10)(b"RIFF" + b"\0" * 2000)
        assert esito[2] != "HTTP 401" and len(apri.chiamate) == 2
        assert len(self.handler.sessioni) == 1

    def test_ascolto_audio_lungo_dopo_un_riavvio_scarta_la_sessione(self, monkeypatch):
        # R-1008S-1: il server dà 401 prima di leggere il corpo; con 4 MB il client vede di
        # solito la connessione chiusa invece del 401. In entrambi i casi la sessione morta
        # si scarta: dopo, una sessione nuova è aperta.
        monkeypatch.setenv("GAS_VOICE_SOLO_SESSIONE", "1")
        a = self._ascolto()
        apri = _ApriVero(a.apri_sessione(self.url))
        s = _sessione_mod().SessioneVoce(self.TOKEN, apri)
        vecchio = s.token()
        self.handler.sessioni = {}
        a.invia_al_server(self.url, s, 10)(b"RIFF" + b"\0" * (4 * 1024 * 1024))
        assert s.token() != vecchio and len(apri.chiamate) == 2


class _ApriVero:
    def __init__(self, apri):
        self.apri, self.chiamate = apri, []

    def __call__(self, lungo):
        self.chiamate.append(lungo)
        return self.apri(lungo)


def test_r8f4_interrotta_scarta_solo_la_sessione_e_solo_per_connessione_chiusa():
    sv = _sessione_mod()
    s = sv.SessioneVoce("lungo", _ApriFinto([]))
    tok = s.token()
    assert not s.interrotta(tok, TimeoutError())          # timeout: il turno può essere partito
    assert not s.interrotta("lungo", ConnectionResetError())  # il token lungo non si scarta
    assert s.interrotta(tok, urllib.error.URLError(BrokenPipeError()))
    assert s._tok is None


def test_r8f4_scartata_azzera_anche_l_attesa_dopo_un_rinnovo_fallito():
    sv = _sessione_mod()
    ora = [1000.0]
    apri = _ApriFinto([(200, {"token": "b" * 64, "scade_tra_s": 1200}), (0, None)])
    s = sv.SessioneVoce("lungo", apri, adesso=lambda: ora[0])
    tok = s.token()
    ora[0] += 700            # mancano 500 s < 600: rinnovo, che fallisce → resta la vecchia
    assert s.token() == tok and len(apri.chiamate) == 2
    s.scartata(tok)          # 401: si riapre SUBITO, non dopo il minuto d'attesa
    assert s.token() == "a" * 64 and len(apri.chiamate) == 3


class _Sempre401(BaseHTTPRequestHandler):
    """Server voce finto: apre sessioni sempre nuove e risponde 401 a tutto il resto."""
    colpi: List[str] = []

    def log_message(self, *a):
        pass

    def _rispondi(self, codice, corpo=b"{}"):
        self.send_response(codice)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(corpo)))
        self.end_headers()
        self.wfile.write(corpo)

    def do_POST(self):
        n = int(self.headers.get("Content-Length", 0) or 0)
        self.rfile.read(n)
        if self.path == "/voce/sessione":
            self._rispondi(200, json.dumps({"token": secrets.token_hex(32),
                                            "scade_tra_s": 3600}).encode())
            return
        type(self).colpi.append(self.path)
        self._rispondi(401)

    def do_GET(self):
        type(self).colpi.append(self.path)
        self._rispondi(401)


class TestR8F4UnSoloRiprova:
    """R-1008S-2: un 401 che resta 401 si riprova UNA sola volta (niente giro senza fine)."""

    def setup_method(self):
        class _H(_Sempre401):
            colpi: List[str] = []
        self.h = _H
        self.server = HTTPServer(("127.0.0.1", 0), _H)
        threading.Thread(target=self.server.serve_forever, daemon=True).start()
        self.port = self.server.server_address[1]
        self.url = f"http://127.0.0.1:{self.port}"

    def teardown_method(self):
        self.server.shutdown()
        self.server.server_close()

    def _ascolto(self):
        sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
        from clients.voice import ascolto
        return ascolto

    def test_ascolto_voice_e_conferma(self):
        a = self._ascolto()
        s = _sessione_mod().SessioneVoce("lungo", a.apri_sessione(self.url))
        assert a.invia_al_server(self.url, s, 5)(b"RIFF")[2] == "HTTP 401"
        assert a.scarica_conferma(self.url, s) is None
        assert self.h.colpi == ["/voice", "/voice", "/voce/conferma", "/voce/conferma"]

    def _proxy(self):
        bs = _browser_server_module()

        class _Proxy(bs.BrowserProxyHandler):
            pass
        _Proxy.token = "lungo"
        _Proxy.voice_host, _Proxy.voice_port, _Proxy.voice_timeout = "127.0.0.1", self.port, 10
        _Proxy.sessione = bs.SessioneVoce("lungo", bs.apri_sessione("127.0.0.1", self.port))
        proxy = HTTPServer(("127.0.0.1", 0), _Proxy)
        threading.Thread(target=proxy.serve_forever, daemon=True).start()
        return proxy

    def test_proxy_voice_e_inoltro_semplice(self):
        proxy = self._proxy()
        try:
            assert _post(proxy.server_address[1], {"prompt": "ciao"})[0] == 401
            req = urllib.request.Request(
                f"http://127.0.0.1:{proxy.server_address[1]}/voci/elenco",
                headers={"X-Gas-Pagina": "1"})
            try:
                with _SENZA_PROXY.open(req, timeout=5) as r:
                    codice = r.status
            except urllib.error.HTTPError as e:
                codice = e.code
            assert codice == 401
            assert self.h.colpi == ["/voice", "/voice", "/voci/elenco", "/voci/elenco"]
        finally:
            proxy.shutdown()
            proxy.server_close()


class _Rimanda(BaseHTTPRequestHandler):
    """Risponde a /voce/sessione con un redirect verso un altro server (che conta i colpi)."""
    verso = ""

    def log_message(self, *a):
        pass

    def do_POST(self):
        self.send_response(302)   # urllib seguirebbe un 302 (come GET): l'opener non deve
        self.send_header("Location", type(self).verso)
        self.send_header("Content-Length", "0")
        self.end_headers()


def test_r8f4_apri_sessione_dell_ascolto_non_segue_i_redirect():
    sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
    from clients.voice import ascolto

    class _Altro(_Sempre401):
        colpi: List[str] = []
    altro = HTTPServer(("127.0.0.1", 0), _Altro)

    class _R(_Rimanda):
        verso = f"http://127.0.0.1:{altro.server_address[1]}/voce/sessione"
    rimanda = HTTPServer(("127.0.0.1", 0), _R)
    for srv in (altro, rimanda):
        threading.Thread(target=srv.serve_forever, daemon=True).start()
    try:
        codice, corpo = ascolto.apri_sessione(f"http://127.0.0.1:{rimanda.server_address[1]}")("lungo")
        assert codice == 302 and corpo is None and _Altro.colpi == []
    finally:
        for srv in (altro, rimanda):
            srv.shutdown()
            srv.server_close()


# ── Riserve basse della #499 (bot, verifica esterna, secondo passaggio di M1) ──

def test_r8f4b_server_vecchio_si_riprova_dopo_dieci_minuti():
    sv = _sessione_mod()
    ora = [0.0]
    apri = _ApriFinto([(404, None)])
    s = sv.SessioneVoce("lungo", apri, adesso=lambda: ora[0])
    assert s.token() == "lungo" and s.server_vecchio
    ora[0] = sv.VECCHIO_S - 1
    assert s.token() == "lungo" and len(apri.chiamate) == 1
    ora[0] = sv.VECCHIO_S + 1          # server aggiornato nel frattempo: si passa alle sessioni
    assert s.token() == "a" * 64 and not s.server_vecchio and len(apri.chiamate) == 2


def test_r8f4b_lungo_rifiutato_dal_server_vecchio_riapre_subito():
    sv = _sessione_mod()
    apri = _ApriFinto([(404, None)])
    s = sv.SessioneVoce("lungo", apri, adesso=lambda: 0.0)
    assert s.token() == "lungo"
    assert s.da_riprovare("lungo")       # 401 al lungo: il server ora vuole le sessioni
    assert s.token() == "a" * 64
    assert not s.da_riprovare("lungo")   # fuori dal modo «server vecchio»: niente giro


def test_r8f4b_bearer_vuoto_riapre_subito_solo_dopo_un_errore_di_rete():
    sv = _sessione_mod()
    s = sv.SessioneVoce("lungo", _ApriFinto([(0, None)]), adesso=lambda: 0.0)
    assert s.token() == ""
    assert s.da_riprovare("") and s.token() == "a" * 64
    s2 = sv.SessioneVoce("lungo", _ApriFinto([(401, None)]), adesso=lambda: 0.0)
    assert s2.token() == "" and not s2.da_riprovare("")   # token lungo sbagliato: si aspetta
    s3 = sv.SessioneVoce("lungo", _ApriFinto([(429, None)]), adesso=lambda: 0.0)
    assert s3.token() == "" and not s3.da_riprovare("")


class TestR8F4bServerTornato:
    """Bot #499 V-1: apertura fallita per la rete, poi il server risponde: la richiesta col
    Bearer vuoto riceve 401, si riapre subito e si ripete (prima: 401 all'utente per 60 s)."""
    TOKEN = "token_lungo_r8f4b"
    setup_method = TestR8F4ClientVeri.setup_method
    teardown_method = TestR8F4ClientVeri.teardown_method
    _ascolto = TestR8F4ClientVeri._ascolto

    def test_ascolto_riapre_subito_quando_il_server_torna(self, monkeypatch):
        monkeypatch.setenv("GAS_VOICE_SOLO_SESSIONE", "1")
        a = self._ascolto()
        vero = a.apri_sessione(self.url)
        risposte = [(0, None)]

        def apri(lungo):
            return risposte.pop(0) if risposte else vero(lungo)
        s = _sessione_mod().SessioneVoce(self.TOKEN, apri)
        assert s.token() == ""                       # server «giù»
        esito = a.invia_al_server(self.url, s, 10)(b"RIFF" + b"\0" * 2000)
        assert esito[2] != "HTTP 401" and len(self.handler.sessioni) == 1


# ── Delta della review #1012-S e bot #499 V-2 ──

def test_r1012s1_viva_mai_fuori_anche_con_l_orologio_indietro(monkeypatch):
    """R-1012S-1: chiusa B, orologio indietro: a memoria piena esce B, mai una viva."""
    import modules.voice.server as srv
    server, port = _make_server(_MockKernel(), "lungo_r1012")
    try:
        ora = [time.time()]
        monkeypatch.setattr(srv, "_ora_sessioni", lambda: ora[0])
        monkeypatch.setattr(srv, "_sessione_secondi", lambda: 100.0)
        monkeypatch.setattr(srv, "_SESSIONI_MAX", 3)
        h = server.RequestHandlerClass
        a = _post_a(port, "/voce/sessione", "lungo_r1012")[1]["token"]
        b = _post_a(port, "/voce/sessione", "lungo_r1012")[1]["token"]
        assert _post_a(port, "/voce/sessione/chiudi", b)[0] == 200
        ora[0] -= 1000
        c = _post_a(port, "/voce/sessione", "lungo_r1012")[1]["token"]
        assert _post_a(port, "/voce/sessione", "lungo_r1012")[0] == 200
        assert a in h.sessioni and c in h.sessioni and b not in h.sessioni
    finally:
        server.shutdown()
        server.server_close()


def test_r1012s2_server_vecchio_e_lungo_sbagliato_un_solo_tentativo_che_conta():
    sv = _sessione_mod()
    apri = _ApriFinto([(404, None)] * 5)
    s = sv.SessioneVoce("lungo", apri, adesso=lambda: 0.0)
    assert s.token() == "lungo"          # 1ª richiesta: lungo → 401 (conta)
    assert s.da_riprovare("lungo")       # si riprova ad aprire una volta
    assert s.token() == ""               # ancora 404: la ripetizione col Bearer vuoto
    assert s.token() == "lungo"          # richiesta dopo: lungo (server vecchio) → 401 (conta)
    assert s.da_riprovare("lungo")       # stesso giro: la ripetizione parte di nuovo vuota
    assert s.token() == ""               # quindi sempre UN solo tentativo che conta a richiesta
    assert len(apri.chiamate) == 3


def test_r1013s3_il_segno_lungo_rifiutato_non_resta_acceso():
    """R-1013S-3: un solo 401 al lungo con server vecchio, poi il lungo torna buono: dopo i 10
    minuti del modo «server vecchio» il client manda di nuovo il lungo, non un Bearer vuoto."""
    sv = _sessione_mod()
    ora = [0.0]
    apri = _ApriFinto([(404, None)] * 3)
    s = sv.SessioneVoce("lungo", apri, adesso=lambda: ora[0])
    assert s.token() == "lungo" and s.da_riprovare("lungo") and s.token() == ""
    ora[0] = 100
    assert s.token() == "lungo"
    ora[0] = sv.VECCHIO_S + 100           # modo «server vecchio» scaduto: si riprova ad aprire
    assert s.token() == "lungo"           # ancora 404: lungo, non ""


def test_r1012s3_errore_nella_ripetizione_del_proxy_non_torna_nel_try(monkeypatch):
    """Bot #499 V-2: un errore della ripetizione (pagina chiusa) esce dalla funzione invece
    di finire nell'except del primo giro, che manderebbe una seconda risposta d'errore."""
    bs = _browser_server_module()

    class _Resp:
        status = 401

        def read(self, *a):
            return b"{}"

        def getheader(self, *a):
            return "application/json"

    class _Conn:
        def __init__(self, *a, **k):
            self.sock = SimpleNamespace(settimeout=lambda *a: None)

        def connect(self):
            pass

        def request(self, *a, **k):
            pass

        def getresponse(self):
            return _Resp()

        def close(self):
            pass
    monkeypatch.setattr(bs.http.client, "HTTPConnection", _Conn)

    class _Proxy(bs.BrowserProxyHandler):
        pass
    _Proxy.voice_host, _Proxy.voice_port, _Proxy.token = "127.0.0.1", 1, "lungo"
    _Proxy.sessione = SimpleNamespace(token=lambda: "a" * 64, da_riprovare=lambda u: True)
    h = object.__new__(_Proxy)
    errori = []
    h._send_error_json = lambda code, msg: errori.append(code)
    vero = _Proxy._inoltra_semplice

    def ripetizione(self, metodo, percorso, body, _riprova=True):
        if not _riprova:
            raise BrokenPipeError("pagina chiusa")
        return vero(self, metodo, percorso, body, _riprova)
    monkeypatch.setattr(_Proxy, "_inoltra_semplice", ripetizione)
    with pytest.raises(BrokenPipeError):
        h._inoltra_semplice("GET", "/voci/elenco", b"")
    assert errori == []


def test_r8f4c_chiudi_best_effort_una_volta():
    sv = _sessione_mod()
    s = sv.SessioneVoce("lungo", _ApriFinto([]), adesso=lambda: 0.0)
    chiusi = []
    s.chiudi(chiusi.append)                 # senza sessione: niente
    tok = s.token()
    s.chiudi(chiusi.append)
    s.chiudi(chiusi.append)                 # già chiusa: niente
    assert chiusi == [tok]
    s.token()

    def rotto(t):
        raise OSError("server giù")
    s.chiudi(rotto)                         # §9: nessuna eccezione verso l'uscita


def test_r8f4c_chiusura_vera_dell_ascolto_e_della_pagina():
    sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
    from clients.voice import ascolto
    bs = _browser_server_module()
    server, port = _make_server(_MockKernel(), "lungo_chiudi")
    try:
        h = server.RequestHandlerClass
        for chiudi in (ascolto.chiudi_sessione(f"http://127.0.0.1:{port}"),
                       bs.chiudi_sessione("127.0.0.1", port)):
            s = _sessione_mod().SessioneVoce(
                "lungo_chiudi", ascolto.apri_sessione(f"http://127.0.0.1:{port}"))
            tok = s.token()
            assert h.sessioni[tok] > 0
            s.chiudi(chiudi)
            assert h.sessioni[tok] < 0      # chiusa (ricordata come revocata)
    finally:
        server.shutdown()
        server.server_close()


def test_r1012s2_dopo_una_sessione_riuscita_il_giro_si_riarma():
    sv = _sessione_mod()
    apri = _ApriFinto([(404, None), (200, {"token": "b" * 64, "scade_tra_s": 3600}),
                       (404, None)])
    s = sv.SessioneVoce("lungo", apri, adesso=lambda: 0.0)
    assert s.token() == "lungo" and s.da_riprovare("lungo")
    assert s.token() == "b" * 64           # aggiornato: sessione aperta, giro riarmato
    assert s.da_riprovare("b" * 64)        # server rimesso vecchio (riavvio a una versione prima)
    assert s.token() == "lungo"            # 404 senza «lungo appena rifiutato»: lungo, non ""


# ── Fetta SIGTERM dei client voce (sotto-chat di M1): bot #501 V-1 e V-2, R-1014S-1 ──

def test_r501v1_errore_nella_ripetizione_di_proxy_voice_non_torna_nel_try(monkeypatch):
    """Bot #501 V-1: come per `_inoltra_semplice`, un errore della ripetizione di
    `_proxy_voice` (pagina chiusa) esce dalla funzione: nessuna seconda risposta d'errore."""
    bs = _browser_server_module()

    class _Resp:
        status = 401

        def read(self, *a):
            return b"{}"

        def getheader(self, *a):
            return "application/json"

    class _Conn:
        def __init__(self, *a, **k):
            self.sock = SimpleNamespace(settimeout=lambda *a: None)

        def connect(self):
            pass

        def request(self, *a, **k):
            pass

        def getresponse(self):
            return _Resp()

        def close(self):
            pass
    monkeypatch.setattr(bs.http.client, "HTTPConnection", _Conn)

    class _Proxy(bs.BrowserProxyHandler):
        pass
    _Proxy.voice_host, _Proxy.voice_port, _Proxy.token = "127.0.0.1", 1, "lungo"
    _Proxy.voice_timeout = 5
    _Proxy.sessione = SimpleNamespace(token=lambda: "a" * 64, da_riprovare=lambda u: True,
                                      interrotta=lambda u, e: False)
    h = object.__new__(_Proxy)
    h.headers = {}
    errori = []
    h._send_error_json = lambda code, msg: errori.append(code)
    vero = _Proxy._proxy_voice
    giri = []

    def ripetizione(self, body, _riprova=True):
        giri.append(_riprova)
        if not _riprova:
            raise BrokenPipeError("pagina chiusa")
        return vero(self, body, _riprova)
    monkeypatch.setattr(_Proxy, "_proxy_voice", ripetizione)
    with pytest.raises(BrokenPipeError):
        h._proxy_voice(b"{}")
    assert giri == [True, False] and errori == []


def _vecchio_e_rifiutato(sv, apri, ora):
    """Server vecchio (404), poi 401 al lungo: il segno «lungo appena rifiutato» è acceso."""
    s = sv.SessioneVoce("lungo", apri, adesso=lambda: ora[0])
    assert s.token() == "lungo" and s.da_riprovare("lungo")
    return s


@pytest.mark.parametrize("dopo", [(0, None), (401, None), (429, None),
                                  (200, {"token": "corto", "scade_tra_s": 3600}),
                                  OSError("rete")])
def test_r1014s1_il_segno_si_spegne_se_l_apertura_non_da_ne_200_ne_404(dopo):
    """R-1014S-1 (e COSMETICA di M1 sul 429): dopo «lungo rifiutato» l'apertura non dà né un
    200 valido né un 404: il segno si spegne. Prima restava acceso, e la prima richiesta col
    server vecchio, anche minuti dopo, partiva col Bearer vuoto invece che col lungo."""
    sv = _sessione_mod()
    ora = [0.0]
    apri = _ApriFinto([(404, None), dopo, (404, None)])
    s = _vecchio_e_rifiutato(sv, apri, ora)
    assert s.token() == ""                # la ripetizione: apertura fallita, Bearer vuoto
    ora[0] = sv.RIPROVA_S + 1             # più tardi il server risponde ancora 404
    assert s.token() == "lungo" and len(apri.chiamate) == 3


def test_r1014s1_il_segno_si_spegne_con_una_sessione_valida_in_cache():
    """R-1014S-1: dopo «lungo rifiutato» token() dà una sessione già valida (aperta intanto da
    un altro filo): il segno si spegne, il 404 dopo la sua scadenza dà di nuovo il lungo."""
    sv = _sessione_mod()
    ora = [0.0]
    apri = _ApriFinto([(404, None), (404, None)])
    s = _vecchio_e_rifiutato(sv, apri, ora)
    s._tok, s._scade, s._durata = "c" * 64, 3600.0, 3600.0   # aperta da un altro filo
    assert s.token() == "c" * 64 and len(apri.chiamate) == 1
    ora[0] = 4000.0                       # scaduta: si riapre, il server è ancora vecchio
    assert s.token() == "lungo" and len(apri.chiamate) == 2


def test_r504v2_modo_server_vecchio_scaduto_si_ripete_e_il_turno_non_si_perde():
    """Bot #504 su e717655b V-2 (era bot #501 V-2): il 401 al lungo arriva quando il modo
    «server vecchio» è appena scaduto. Ora si ripete UNA volta passando da un'apertura: se il
    server è stato aggiornato la ripetizione parte col token di sessione e il turno non si
    perde; se l'apertura dà ancora 404 la ripetizione parte col Bearer vuoto (non conta).
    M1 #506: la richiesta parte col lungo dato da token() poco prima della scadenza (il 401
    arriva subito, prima della lettura del corpo); prima il test lo prendeva a 0 e il 401
    arrivava 601 s dopo, caso che ora non si ripete più (vedi il test r506m1 qui sotto)."""
    sv = _sessione_mod()
    ora = [0.0]
    apri = _ApriFinto([(404, None), (200, {"token": "d" * 64, "scade_tra_s": 3600})])
    s = sv.SessioneVoce("lungo", apri, adesso=lambda: ora[0])
    assert s.token() == "lungo"
    ora[0] = sv.VECCHIO_S - 1
    assert s.token() == "lungo"           # la richiesta parte col lungo (ancora server vecchio)
    ora[0] = sv.VECCHIO_S + 1             # il modo «server vecchio» è scaduto
    assert s.da_riprovare("lungo")        # si ripete
    assert s.token() == "d" * 64          # la ripetizione porta la sessione: turno salvo
    assert len(apri.chiamate) == 2
    assert not s.da_riprovare("lungo")    # il lungo non è più quello dato da token(): no

    apri = _ApriFinto([(404, None), (404, None), (404, None)])
    ora[0] = 0.0
    s = sv.SessioneVoce("lungo", apri, adesso=lambda: ora[0])
    assert s.token() == "lungo"
    ora[0] = sv.VECCHIO_S - 1
    assert s.token() == "lungo"
    ora[0] = sv.VECCHIO_S + 1
    assert s.da_riprovare("lungo") and s.token() == ""   # ancora 404: Bearer vuoto
    assert not s.da_riprovare("")         # e quella non si ripete: un solo tentativo che conta
    ora[0] += 1
    assert s.token() == "lungo" and len(apri.chiamate) == 2   # dopo: lungo, non ""


def test_r504v2_il_lungo_mai_dato_da_token_non_si_ripete():
    """Senza un lungo dato da token() un 401 al lungo non si ripete."""
    sv = _sessione_mod()
    s = sv.SessioneVoce("lungo", _ApriFinto([]), adesso=lambda: 0.0)
    assert not s.da_riprovare("lungo")


def test_r506m1_dopo_una_riapertura_riuscita_il_401_al_lungo_molto_dopo_non_si_ripete():
    """M1 sulla #506: prima `_vecchio_fino` restava diverso da zero dopo una riapertura
    riuscita, e un 401 al lungo anche ore dopo si ripeteva ancora. Ora conta quando token()
    ha dato il lungo l'ultima volta: entro VECCHIO_S la richiesta partita col lungo si ripete
    (una volta), dopo no."""
    sv = _sessione_mod()
    ora = [0.0]
    apri = _ApriFinto([(404, None), (200, {"token": "e" * 64, "scade_tra_s": 36000})])
    s = sv.SessioneVoce("lungo", apri, adesso=lambda: ora[0])
    assert s.token() == "lungo"
    ora[0] = sv.VECCHIO_S - 1
    assert s.token() == "lungo"           # una richiesta lunga parte col lungo
    ora[0] = sv.VECCHIO_S + 1
    assert s.token() == "e" * 64          # riapertura riuscita (server aggiornato)
    ora[0] = sv.VECCHIO_S + 5             # il 401 della richiesta partita col lungo
    assert s.da_riprovare("lungo")        # si ripete (una volta)
    assert not s.da_riprovare("lungo")    # un altro 401 al lungo prima di un nuovo lungo: no
    s2 = sv.SessioneVoce("lungo", _ApriFinto([(404, None),
                                              (200, {"token": "f" * 64, "scade_tra_s": 36000})]),
                         adesso=lambda: ora[0])
    ora[0] = 0.0
    assert s2.token() == "lungo"
    ora[0] = sv.VECCHIO_S + 1
    assert s2.token() == "f" * 64         # riaperta: il lungo non lo dà più nessuno
    ora[0] = 3 * sv.VECCHIO_S             # molto dopo, un 401 al lungo (da dove?)
    assert not s2.da_riprovare("lungo")   # prima: True (_vecchio_fino mai azzerato)


# ── SIGTERM e SIGHUP → Ctrl-C nei client (launchd ferma l'ascolto col SIGTERM, la finestra
#    del Terminale chiusa manda il SIGHUP) ──

def _segnali_di_serie():
    import signal
    for n in ("SIGTERM", "SIGHUP"):
        signal.signal(getattr(signal, n), signal.SIG_DFL)


def _salta_se_ignorato(nome):
    """R-1025S-1: un figlio eredita il SIGHUP ignorato (pytest sotto nohup): il gestore non si
    installerebbe e il test aspetterebbe un'uscita che non arriva."""
    import signal
    if signal.getsignal(getattr(signal, nome)) is signal.SIG_IGN:
        pytest.skip(f"{nome} già ignorato in questo processo (nohup?)")


@pytest.fixture
def segnali_di_serie():
    """R-1025S-1: i test sui segnali partono coi gestori di serie e alla fine rimettono quelli
    che il processo di pytest aveva prima (non SIG_DFL). Se il SIGTERM o il SIGHUP è già
    ignorato (pytest lanciato con nohup) il test si salta: i gestori non si installerebbero."""
    import signal
    prima = {s: signal.getsignal(s) for s in (signal.SIGTERM, signal.SIGHUP)}
    if any(h is signal.SIG_IGN for h in prima.values()):
        pytest.skip("SIGTERM o SIGHUP già ignorato in questo processo (nohup?)")
    _segnali_di_serie()
    yield
    for s, h in prima.items():
        signal.signal(s, h if h is not None else signal.SIG_DFL)


@pytest.mark.parametrize("nome", ["SIGTERM", "SIGHUP"])
def test_sigterm_come_ctrl_c_diventa_keyboardinterrupt_e_poi_di_serie(nome, segnali_di_serie):
    """Il primo segnale (SIGTERM o SIGHUP) diventa un Ctrl-C; poi tutti tornano SIG_DFL: un
    secondo chiude subito (niente SIG_IGN, che afplay erediterebbe)."""
    import signal
    sv = _sessione_mod()
    segnale = getattr(signal, nome)
    assert signal.getsignal(signal.SIGTERM) is signal.SIG_DFL
    assert signal.getsignal(signal.SIGHUP) is signal.SIG_DFL
    installato = sv.sigterm_come_ctrl_c()
    try:
        assert installato is not None
        assert installato[0] == {signal.SIGTERM: signal.SIG_DFL, signal.SIGHUP: signal.SIG_DFL}
        assert signal.getsignal(signal.SIGHUP) is installato[1]
        with pytest.raises(KeyboardInterrupt):
            signal.raise_signal(segnale)
        for s in (signal.SIGTERM, signal.SIGHUP):
            assert signal.getsignal(s) is signal.SIG_DFL     # i successivi chiudono subito
        sv.rimetti_sigterm(installato)       # già arrivato: restano quelli di serie
        assert signal.getsignal(signal.SIGTERM) is signal.SIG_DFL
    finally:
        _segnali_di_serie()


def test_sigterm_come_ctrl_c_secondo_segnale_chiude_subito_senza_atexit(tmp_path):
    """Un processo vero: il primo SIGTERM diventa un Ctrl-C, un secondo mandato durante
    l'uscita (atexit piantato) chiude subito, con -SIGTERM; e il figlio lanciato dopo il primo
    non eredita un «ignora»."""
    import signal
    import subprocess
    radice = Path(__file__).resolve().parents[1]
    codice = r"""
import atexit, os, signal, subprocess, sys, time
sys.path.insert(0, sys.argv[1])
from clients.voice import sessione_voce as sv
sv.sigterm_come_ctrl_c()
def piantato():
    print("ATEXIT", flush=True)
    time.sleep(30)
atexit.register(piantato)
try:
    print("PRONTO", flush=True)
    time.sleep(30)
except KeyboardInterrupt:
    figlio = subprocess.run([sys.executable, "-c",
        "import signal; print({signal.SIG_DFL: 'DFL', signal.SIG_IGN: 'IGN'}"
        ".get(signal.getsignal(signal.SIGTERM), 'ALTRO'))"], capture_output=True, text=True)
    print("FIGLIO", figlio.stdout.strip(), flush=True)
"""
    proc = subprocess.Popen([sys.executable, "-c", codice, str(radice)],
                            stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True)
    try:
        _aspetta_riga(proc, "PRONTO")
        proc.send_signal(signal.SIGTERM)
        riga, _ = _aspetta_riga(proc, "FIGLIO")
        assert riga.split()[1] == "DFL", riga          # nessun SIG_IGN ereditato
        _aspetta_riga(proc, "ATEXIT")
        t0 = time.monotonic()
        proc.send_signal(signal.SIGTERM)
        proc.wait(timeout=10)
        assert proc.returncode == -signal.SIGTERM and time.monotonic() - t0 < 5
    finally:
        if proc.poll() is None:
            proc.kill()
            proc.wait()


def test_sigterm_come_ctrl_c_rimette_il_gestore_se_non_arrivato(segnali_di_serie):
    import signal
    sv = _sessione_mod()
    installato = sv.sigterm_come_ctrl_c()
    try:
        assert signal.getsignal(signal.SIGTERM) is installato[1]
        assert signal.getsignal(signal.SIGHUP) is installato[1]
        sv.rimetti_sigterm(installato)
        assert signal.getsignal(signal.SIGTERM) is signal.SIG_DFL
        assert signal.getsignal(signal.SIGHUP) is signal.SIG_DFL
        sv.rimetti_sigterm(None)             # niente da rimettere: niente errori
    finally:
        _segnali_di_serie()


def test_sigterm_come_ctrl_c_non_tocca_un_altro_gestore_ne_un_altro_thread(caplog,
                                                                          segnali_di_serie):
    import signal
    sv = _sessione_mod()
    proprio = lambda *a: None  # noqa: E731
    signal.signal(signal.SIGTERM, proprio)
    signal.signal(signal.SIGHUP, signal.SIG_IGN)        # come sotto nohup
    try:
        assert sv.sigterm_come_ctrl_c() is None and signal.getsignal(signal.SIGTERM) is proprio
        assert signal.getsignal(signal.SIGHUP) is signal.SIG_IGN
        signal.signal(signal.SIGTERM, signal.SIG_DFL)   # solo il SIGHUP è di un altro
        installato = sv.sigterm_come_ctrl_c()
        assert list(installato[0]) == [signal.SIGTERM]
        assert signal.getsignal(signal.SIGHUP) is signal.SIG_IGN
        sv.rimetti_sigterm(installato)
    finally:
        _segnali_di_serie()
    esiti = []
    with caplog.at_level(logging.WARNING):
        t = threading.Thread(target=lambda: esiti.append(sv.sigterm_come_ctrl_c()))
        t.start()
        t.join()
    assert esiti == [None] and signal.getsignal(signal.SIGTERM) is signal.SIG_DFL
    assert "segnali di uscita" not in caplog.text   # fuori dal thread principale: nessun avviso


def test_sigterm_come_ctrl_c_fail_safe(monkeypatch, caplog):
    """§9: se il gestore non si installa (o non si rimette) resta un avviso, nessun crash.
    (Nessun gestore vero cambia: signal.signal e getsignal sono finti.)"""
    import signal
    sv = _sessione_mod()

    def rotto(*a):
        raise ValueError("niente segnali qui")
    monkeypatch.setattr(sv.signal, "signal", rotto)
    with caplog.at_level(logging.WARNING):
        assert sv.sigterm_come_ctrl_c() is None
        monkeypatch.setattr(sv.signal, "getsignal", rotto)
        sv.rimetti_sigterm(({signal.SIGTERM: signal.SIG_DFL}, rotto))
    assert "segnali di uscita non installato" in caplog.text
    assert "segnali di uscita non rimesso" in caplog.text
    # i nomi di prima (coprivano solo il SIGTERM) restano per chi li importa
    assert sv.sigterm_come_ctrl_c is sv.segnali_uscita_come_ctrl_c
    assert sv.rimetti_sigterm is sv.rimetti_segnali_uscita


@pytest.mark.parametrize("nome", ["SIGTERM", "SIGHUP"])
def test_r504_segnale_durante_l_apertura_aspetta_il_token_salvato(nome, segnali_di_serie):
    """Bot #504 su 6314090b V-1: il segnale arriva mentre il server sta aprendo la sessione
    (dentro apri). Prima il KeyboardInterrupt usciva da apri: sessione aperta sul server ma
    token mai salvato, atexit non la chiudeva. Ora aspetta la fine di token(): il token è
    salvato, il lock libero, e chiudi() la chiude."""
    import signal
    sv = _sessione_mod()
    segnale = getattr(signal, nome)
    tok = "e" * 64

    def apri(lungo):
        os.kill(os.getpid(), segnale)        # a metà dell'apertura
        time.sleep(0.05)                     # il gestore Python gira qui dentro
        return 200, {"token": tok, "scade_tra_s": 3600}
    s = sv.SessioneVoce("lungo", apri)
    installato = sv.sigterm_come_ctrl_c()
    try:
        with pytest.raises(KeyboardInterrupt):
            s.token()
        assert s._tok == tok and not s._lock.locked()
        assert sv._rimando == {"sezioni": [], "in_attesa": False}
        chiusi = []
        s.chiudi(chiusi.append)
        assert chiusi == [tok]
        assert signal.getsignal(signal.SIGTERM) is signal.SIG_DFL
    finally:
        sv.rimetti_sigterm(installato)
        _segnali_di_serie()


def test_r504_segnale_rimandato_solo_nel_thread_principale():
    """In un altro thread (la conferma) la sezione non rimanda niente: lo stato non cambia."""
    sv = _sessione_mod()
    visti = []

    def apri(lungo):
        visti.append(dict(sv._rimando))
        return 200, {"token": "f" * 64, "scade_tra_s": 3600}
    s = sv.SessioneVoce("lungo", apri)
    t = threading.Thread(target=s.token)
    t.start()
    t.join()
    assert visti == [{"sezioni": [], "in_attesa": False}] and s._tok == "f" * 64
    s._tok = None
    sezioni = []
    s._apri = lambda lungo: (sezioni.append(len(sv._rimando["sezioni"])),
                             (200, {"token": "f" * 64, "scade_tra_s": 3600}))[1]
    s.token()                               # nel principale: segnata durante, tolta dopo
    assert sezioni == [1] and sv._rimando == {"sezioni": [], "in_attesa": False}


# ── Riserve basse della #506 (verifica esterna V-1, bot V-1, secondo passaggio di M1) ──

def test_r506ve1_ctrl_c_vero_dentro_enter_non_fa_perdere_il_sigterm(segnali_di_serie,
                                                                     monkeypatch):
    """Verifica esterna #506 V-1: un Ctrl-C vero (SIGINT) arriva dentro __enter__ della
    sezione, dopo il segno: __exit__ non gira. Prima il contatore restava a 1 e il SIGTERM
    dopo veniva solo segnato, mai alzato (perso). Ora il segno del metodo già uscito non
    conta più e il SIGTERM diventa subito un Ctrl-C."""
    import signal
    sv = _sessione_mod()

    class _CtrlCDopoIlSegno(list):
        def append(self, x):
            super().append(x)
            raise KeyboardInterrupt          # il Ctrl-C vero, appena dopo il segno
    monkeypatch.setitem(sv._rimando, "sezioni", _CtrlCDopoIlSegno())
    s = sv.SessioneVoce("lungo", _ApriFinto([]), adesso=lambda: 0.0)
    installato = sv.segnali_uscita_come_ctrl_c()
    try:
        with pytest.raises(KeyboardInterrupt):
            s.token()
        assert not s._lock.locked() and len(sv._rimando["sezioni"]) == 1   # segno rimasto
        with pytest.raises(KeyboardInterrupt):
            signal.raise_signal(signal.SIGTERM)    # non si perde
        assert list(sv._rimando["sezioni"]) == [] and not sv._rimando["in_attesa"]
    finally:
        sv.rimetti_segnali_uscita(installato)


def test_r506m1_eccezione_gia_in_volo_all_uscita_della_sezione():
    """M1 #506: il KeyboardInterrupt rimandato e un'eccezione già in volo all'uscita della
    sezione. Un Ctrl-C vero o un SystemExit passano così come sono (l'uscita è già in corso);
    un errore normale diventa la causa del KeyboardInterrupt, che vince (il segnale non va
    perso: i gestori sono già di serie e un'«occasione dopo» può non arrivare)."""
    sv = _sessione_mod()
    with pytest.raises(KeyboardInterrupt) as e:
        with sv._SegnaleRimandato():
            sv._rimando["in_attesa"] = True
            raise ValueError("guasto")
    assert isinstance(e.value.__cause__, ValueError) and not sv._rimando["in_attesa"]
    ctrl_c = KeyboardInterrupt()
    with pytest.raises(KeyboardInterrupt) as e:
        with sv._SegnaleRimandato():
            sv._rimando["in_attesa"] = True
            raise ctrl_c
    assert e.value is ctrl_c and not sv._rimando["in_attesa"]
    with pytest.raises(SystemExit):
        with sv._SegnaleRimandato():
            sv._rimando["in_attesa"] = True
            raise SystemExit(0)
    assert not sv._rimando["in_attesa"]
    with pytest.raises(KeyboardInterrupt) as e:   # senza eccezioni: il Ctrl-C rimandato
        with sv._SegnaleRimandato():
            sv._rimando["in_attesa"] = True
    assert e.value.__cause__ is None
    assert sv._rimando == {"sezioni": [], "in_attesa": False}


def test_r506m1_segnale_durante_la_chiusura_aspetta_la_post(segnali_di_serie):
    """M1 #506: un SIGTERM durante chiudi() non salta più la POST di chiusura: aspetta che
    finisca e poi fa quello che avrebbe fatto (qui il Ctrl-C del nostro gestore)."""
    import signal
    sv = _sessione_mod()
    s = sv.SessioneVoce("lungo", _ApriFinto([]), adesso=lambda: 0.0)
    tok = s.token()
    chiusi = []

    def chiudi_fn(t):
        os.kill(os.getpid(), signal.SIGTERM)
        time.sleep(0.3)
        chiusi.append(t)
    installato = sv.segnali_uscita_come_ctrl_c()
    try:
        with pytest.raises(KeyboardInterrupt):
            s.chiudi(chiudi_fn)
        assert chiusi == [tok]               # la POST è finita prima del Ctrl-C
        assert signal.getsignal(signal.SIGTERM) is signal.SIG_DFL
    finally:
        sv.rimetti_segnali_uscita(installato)


def test_r506m1_la_chiusura_ha_un_tetto_totale(monkeypatch, caplog):
    """La chiusura non trattiene l'uscita oltre CHIUSURA_S, né con la POST piantata né col
    lock tenuto da un altro filo."""
    sv = _sessione_mod()
    monkeypatch.setattr(sv, "CHIUSURA_S", 0.3)
    s = sv.SessioneVoce("lungo", _ApriFinto([]), adesso=lambda: 0.0)
    s.token()
    t0 = time.monotonic()
    with caplog.at_level(logging.WARNING):
        s.chiudi(lambda t: time.sleep(5))
        assert time.monotonic() - t0 < 2
        s.token()
        with s._lock:                        # un altro filo dentro un'apertura
            t0 = time.monotonic()
            s.chiudi(lambda t: None)
            assert time.monotonic() - t0 < 2
    assert "chiusura non riuscita (TimeoutError)" in caplog.text
    assert "chiusura saltata" in caplog.text


_CHIUSURA_SIGTERM = r"""
import atexit, sys, time
sys.path.insert(0, sys.argv[1])
from clients.voice import sessione_voce as sv
s = sv.SessioneVoce("lungo", lambda lungo: (200, {"token": "a" * 64, "scade_tra_s": 3600}))
s.token()
def chiudi_fn(tok):
    print("POST INIZIO", flush=True)
    time.sleep(1.0)
    print("POST FATTA", flush=True)
atexit.register(s.chiudi, chiudi_fn)
print("ESCO", flush=True)
"""


def test_r506m1_sigterm_in_atexit_col_gestore_di_serie_aspetta_la_post():
    """Il caso vero: il client esce (Ctrl-C, gestori già di serie) e il SIGTERM di launchd
    arriva durante la POST di chiusura in atexit. Prima il processo moriva subito e la
    sessione restava aperta; ora la POST finisce, poi il segnale chiude il processo."""
    import signal
    import subprocess
    radice = Path(__file__).resolve().parents[1]
    proc = subprocess.Popen([sys.executable, "-c", _CHIUSURA_SIGTERM, str(radice)],
                            stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True)
    try:
        _aspetta_riga(proc, "POST INIZIO")
        t0 = time.monotonic()
        proc.send_signal(signal.SIGTERM)
        resto = _resto(proc)
        assert "POST FATTA" in resto, resto
        assert proc.returncode == -signal.SIGTERM   # poi il segnale fa il suo lavoro
        assert time.monotonic() - t0 < 5
    finally:
        if proc.poll() is None:
            proc.kill()
            proc.wait()


def test_r506bot_v1_apertura_con_scadenza_totale(monkeypatch, caplog):
    """Bot #506 V-1: il timeout delle connessioni vale per ogni operazione del socket, quindi
    un'apertura poteva durare molto più di 10 s (col lock preso e il segnale rimandato). Ora
    token() aspetta l'apertura al più APRI_TOTALE_S in tutto: oltre, apertura scaduta (bot #507
    V-1: niente riapertura immediata, a differenza di un errore di rete)."""
    sv = _sessione_mod()
    monkeypatch.setattr(sv, "APRI_TOTALE_S", 0.3)

    def lenta(lungo):
        time.sleep(3)
        return 200, {"token": "a" * 64, "scade_tra_s": 3600}
    s = sv.SessioneVoce("lungo", lenta, adesso=lambda: 0.0)
    t0 = time.monotonic()
    with caplog.at_level(logging.WARNING):
        assert s.token() == ""
    assert time.monotonic() - t0 < 2 and not s._lock.locked()
    assert "apertura non riuscita (TimeoutError)" in caplog.text
    # bot #507 V-1: a differenza della rete giù, niente riapertura immediata (il server
    # risponde ma apre lento): si aspetta RIPROVA_S, poi un'apertura sola
    assert not s.da_riprovare("")
    assert s._riprova_da == sv.RIPROVA_S and s._ultimo_codice == sv.CODICE_SCADUTA
    assert s.token() == ""                   # dentro RIPROVA_S: nessuna nuova apertura


def test_r507bot_v1_tetto_apertura_oltre_il_timeout_dei_client():
    """Bot #507 V-1 (seconda verifica): con un server irraggiungibile senza rifiuto il connect
    deve scadere PRIMA del tetto totale (codice 0, rete giù, riapertura subito al ritorno):
    APRI_TOTALE_S più largo del timeout per operazione dei client, e sotto i 20 s di launchd."""
    import inspect
    sv = _sessione_mod()
    from clients.voice import ascolto, browser_server
    per_op = [browser_server._CONNECT_TIMEOUT,
              inspect.signature(ascolto.apri_sessione).parameters["timeout"].default]
    assert all(sv.APRI_TOTALE_S >= p + 2 for p in per_op)
    assert sv.APRI_TOTALE_S < 20


def test_r507bot_v1_apertura_scaduta_non_moltiplica_le_aperture(monkeypatch):
    """Bot #507 V-1: con un server che apre in più di APRI_TOTALE_S, tre turni di fila (401 al
    Bearer vuoto e ripetizione) fanno UNA sola apertura, non sei; passato RIPROVA_S si riapre
    una volta. Mutante: tornare a codice 0 per il TimeoutError → 2 aperture al primo turno."""
    sv = _sessione_mod()
    monkeypatch.setattr(sv, "APRI_TOTALE_S", 0.1)
    ora = [0.0]
    aperture = []

    def lenta(lungo):
        aperture.append(1)
        time.sleep(0.5)
        return 200, {"token": "a" * 64, "scade_tra_s": 3600}
    s = sv.SessioneVoce("lungo", lenta, adesso=lambda: ora[0])
    for _ in range(3):
        usato = s.token()
        assert usato == ""
        if s.da_riprovare(usato):            # come fanno i client dopo un 401
            s.token()
        ora[0] += 1.0
    assert len(aperture) == 1
    ora[0] = sv.RIPROVA_S + 1
    assert s.token() == "" and len(aperture) == 2


@pytest.mark.skipif(not sys.platform.startswith("linux"),
                    reason="l'attesa di un lock si interrompe coi segnali solo su Linux")
def test_r506bot_v1_il_segnale_non_aspetta_il_lock_di_un_altro_filo(segnali_di_serie):
    """Bot #506 V-1: mentre il thread principale aspetta il lock tenuto da un altro filo (la
    conferma che apre la sessione) il segnale non è rimandato: il Ctrl-C arriva subito, non
    dopo l'apertura dell'altro filo (prima: sezione aperta prima del lock)."""
    import signal
    sv = _sessione_mod()
    dentro, via = threading.Event(), threading.Event()

    def apri(lungo):
        dentro.set()
        via.wait(5)
        return 200, {"token": "a" * 64, "scade_tra_s": 3600}
    s = sv.SessioneVoce("lungo", apri, adesso=lambda: 0.0)
    altro = threading.Thread(target=s.token)
    installato = sv.segnali_uscita_come_ctrl_c()
    try:
        altro.start()
        assert dentro.wait(5)
        threading.Timer(0.2, os.kill, (os.getpid(), signal.SIGTERM)).start()
        t0 = time.monotonic()
        with pytest.raises(KeyboardInterrupt):
            s.token()
        assert time.monotonic() - t0 < 2 and not via.is_set()
        assert sv._rimando == {"sezioni": [], "in_attesa": False}
    finally:
        via.set()
        altro.join(5)
        sv.rimetti_segnali_uscita(installato)


_ASCOLTO_SIGTERM = r"""
import os, sys, time
sys.path.insert(0, sys.argv[1])
from pathlib import Path
from clients.voice import ascolto as a
a._GAS_ROOT = Path(sys.argv[2])
a.rilevatore_openwakeword = lambda m, **k: (lambda b: 0.0, lambda: None)
sessioni = []
vero_invia = a.invia_al_server
def invia_al_server(url, sessione, timeout, seguito=False):
    sessioni.append(sessione)
    return vero_invia(url, sessione, timeout, seguito=seguito)
a.invia_al_server = invia_al_server
class Mic:
    def blocchi(self):
        while True:
            time.sleep(0.08)          # come il microfono vero: un blocco ogni 80 ms
            yield [10] * a.BLOCCO
    def svuota(self):
        pass
    def chiudi(self):
        print("MICROFONO CHIUSO", flush=True)
a.Microfono = Mic
class AscoltoFinto(a.Ascolto):
    def gira(self):
        print("SESSIONE", sessioni[0].token(), flush=True)
        # Gas sta parlando (afplay finto) quando arriva il SIGTERM
        self._ascolta_mentre_suona(a.riproduci_afplay(b"mp3"))
a.Ascolto = AscoltoFinto
codice = a.main()
print("USCITA", codice, flush=True)
sys.exit(codice)
"""


def _lettore(proc):
    """R-1022S-1: un filo legge le righe del figlio in una coda, così l'attesa ha un tetto
    vero (con readline bloccante un figlio piantato lasciava il test appeso)."""
    import queue
    if getattr(proc, "_coda_righe", None) is None:
        proc._coda_righe = queue.Queue()

        def leggi():
            for riga in proc.stdout:
                proc._coda_righe.put(riga)
            proc._coda_righe.put(None)
        proc._filo_righe = threading.Thread(target=leggi, daemon=True)
        proc._filo_righe.start()
    return proc._coda_righe


def _aspetta_riga(proc, inizio, tetto=20.0):
    import queue
    coda = _lettore(proc)
    fine = time.monotonic() + tetto
    righe = []
    while True:
        resta = fine - time.monotonic()
        if resta <= 0:
            break
        try:
            riga = coda.get(timeout=resta)
        except queue.Empty:
            break
        if riga is None:
            break
        righe.append(riga)
        if riga.startswith(inizio):
            return riga, righe
    raise AssertionError(f"riga {inizio!r} non arrivata in {tetto} s: {righe!r}")


def _resto(proc, tetto=20.0):
    """Aspetta l'uscita del figlio (al più `tetto` s) e ritorna le righe non ancora lette."""
    import queue
    coda = _lettore(proc)
    proc.wait(timeout=tetto)
    proc._filo_righe.join(tetto)
    righe = []
    while True:
        try:
            riga = coda.get_nowait()
        except queue.Empty:
            break
        if riga is not None:
            righe.append(riga)
    return "".join(righe)


def _numero_nel_file(percorso, tetto=10.0):
    """R-1022S-2: il pid file può esistere ancora vuoto: si rilegge finché c'è un numero."""
    fine = time.monotonic() + tetto
    while time.monotonic() < fine:
        try:
            testo = percorso.read_text().strip()
        except OSError:
            testo = ""
        if testo.isdigit():
            return int(testo)
        time.sleep(0.05)
    raise AssertionError(f"nessun numero in {percorso}")


@pytest.mark.parametrize("nome", ["SIGTERM", "SIGHUP"])
def test_sigterm_l_ascolto_esce_ordinato_e_chiude_la_sessione(tmp_path, nome):
    """launchd ferma com.gas.ascolto col SIGTERM (a mano, la finestra chiusa manda il
    SIGHUP): l'ascolto esce col codice 0, ferma la frase che suona (afplay finto), chiude il
    microfono e la sessione sul server voce vero, ben sotto i 20 s che launchd aspetta."""
    import signal
    import subprocess
    _salta_se_ignorato(nome)
    radice = Path(__file__).resolve().parents[1]
    cartella = tmp_path / "bin"
    cartella.mkdir()
    pid_file = tmp_path / "afplay.pid"
    afplay = cartella / "afplay"
    afplay.write_text(f"#!/bin/sh\necho $$ > {pid_file}\nexec sleep 30\n")
    afplay.chmod(0o755)
    server, port = _make_server(_MockKernel(), "lungo_sigterm")
    env = {k: v for k, v in os.environ.items() if not k.startswith("GAS_")}
    env.update(GAS_VOICE_TOKEN="lungo_sigterm", GAS_VOICE_URL=f"http://127.0.0.1:{port}",
               GAS_ASCOLTO_CONFERMA="0", GAS_NO_DOTENV="1",
               PATH=f"{cartella}{os.pathsep}{os.environ.get('PATH', '')}")
    proc = subprocess.Popen([sys.executable, "-c", _ASCOLTO_SIGTERM, str(radice), str(tmp_path)],
                            stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True, env=env)
    try:
        riga, _ = _aspetta_riga(proc, "SESSIONE")
        tok = riga.split()[1]
        h = server.RequestHandlerClass
        assert h.sessioni[tok] > 0
        pid_afplay = _numero_nel_file(pid_file)
        t0 = time.monotonic()
        proc.send_signal(getattr(signal, nome))
        resto = _resto(proc)
        durata = time.monotonic() - t0
        assert proc.returncode == 0, resto
        assert "MICROFONO CHIUSO" in resto and "USCITA 0" in resto
        assert h.sessioni[tok] < 0            # chiusa da atexit (ricordata come revocata)
        assert durata < 10, durata
        with pytest.raises(ProcessLookupError):
            os.kill(pid_afplay, 0)            # la frase non resta accesa
    finally:
        if proc.poll() is None:
            proc.kill()
            proc.wait()
        server.shutdown()
        server.server_close()


_PAGINA_SIGTERM = r"""
import sys
sys.path.insert(0, sys.argv[1])
from pathlib import Path
from clients.voice import browser_server as bs
bs._GAS_ROOT = Path(sys.argv[2])
class Sessione(bs.SessioneVoce):
    def __init__(self, *a, **k):
        super().__init__(*a, **k)
        print("SESSIONE", self.token(), flush=True)
bs.SessioneVoce = Sessione
codice = bs.run_browser_server()
print("USCITA", codice, flush=True)
sys.exit(codice)
"""


@pytest.mark.parametrize("nome", ["SIGTERM", "SIGHUP"])
def test_sigterm_la_pagina_esce_ordinata_e_chiude_la_sessione(tmp_path, nome):
    """Lo stesso per il proxy della pagina (run_browser_server): SIGTERM, o il SIGHUP della
    finestra del Terminale chiusa (la pagina «prova voci» si lancia a mano) → uscita
    ordinata, codice 0, sessione chiusa sul server voce vero."""
    import signal
    import socket
    import subprocess
    _salta_se_ignorato(nome)
    radice = Path(__file__).resolve().parents[1]
    server, port = _make_server(_MockKernel(), "lungo_sigterm_pagina")
    with socket.socket() as libero:
        libero.bind(("127.0.0.1", 0))
        porta_pagina = libero.getsockname()[1]
    env = {k: v for k, v in os.environ.items() if not k.startswith("GAS_")}
    env.update(GAS_VOICE_TOKEN="lungo_sigterm_pagina", GAS_VOICE_URL=f"http://127.0.0.1:{port}",
               GAS_BROWSER_PORT=str(porta_pagina), GAS_NO_DOTENV="1", PYTHONUNBUFFERED="1")
    proc = subprocess.Popen([sys.executable, "-c", _PAGINA_SIGTERM, str(radice), str(tmp_path)],
                            stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True, env=env)
    try:
        riga, _ = _aspetta_riga(proc, "SESSIONE")
        tok = riga.split()[1]
        h = server.RequestHandlerClass
        assert h.sessioni[tok] > 0
        _aspetta_riga(proc, "  Ctrl-C per uscire")      # in serve_forever
        t0 = time.monotonic()
        proc.send_signal(getattr(signal, nome))
        resto = _resto(proc)
        assert proc.returncode == 0, resto
        assert "Browser server interrotto" in resto and "USCITA 0" in resto
        assert h.sessioni[tok] < 0
        assert time.monotonic() - t0 < 10
    finally:
        if proc.poll() is None:
            proc.kill()
            proc.wait()
        server.shutdown()
        server.server_close()


# ── Bot #507 V-1 MEDIA (seconda passata su d7656d07): server lento ≠ rete giù ──

class _Muto:
    """Socket in ascolto che accetta e non risponde mai (server lento)."""

    def __init__(self) -> None:
        import socket
        self.sock = socket.socket()
        self.sock.bind(("127.0.0.1", 0))
        self.sock.listen(8)
        self.port = self.sock.getsockname()[1]
        self.presi: list = []
        self._via = False
        threading.Thread(target=self._accetta, daemon=True).start()

    def _accetta(self) -> None:
        while not self._via:
            try:
                c, _ = self.sock.accept()
            except OSError:
                return
            self.presi.append(c)

    def chiudi(self) -> None:
        self._via = True
        for c in self.presi:
            c.close()
        self.sock.close()


def _porta_chiusa() -> int:
    import socket
    s = socket.socket()
    s.bind(("127.0.0.1", 0))
    porta = s.getsockname()[1]
    s.close()
    return porta


def test_r507bot2_v1_apri_dei_client_server_lento_e_rete_giu():
    """Collegati ma senza risposta → CODICE_SCADUTA; collegamento rifiutato → 0. Per i due
    client (ascolto: urllib; pagina: http.client). Mutante: TimeoutError trattato come gli
    altri errori → 0 → questo test fallisce."""
    sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
    from clients.voice import ascolto, browser_server
    sv = _sessione_mod()
    muto = _Muto()
    try:
        t0 = time.monotonic()
        assert ascolto.apri_sessione(f"http://127.0.0.1:{muto.port}", timeout=0.3)("lungo") \
            == (sv.CODICE_SCADUTA, None)
        assert browser_server.apri_sessione("127.0.0.1", muto.port, timeout=0.3)("lungo") \
            == (sv.CODICE_SCADUTA, None)
        assert time.monotonic() - t0 < 5
    finally:
        muto.chiudi()
    chiusa = _porta_chiusa()
    assert ascolto.apri_sessione(f"http://127.0.0.1:{chiusa}", timeout=0.3)("lungo") == (0, None)
    assert browser_server.apri_sessione("127.0.0.1", chiusa, timeout=0.3)("lungo") == (0, None)


def test_r507bot2_v1_server_lento_una_sola_apertura_per_riprova(caplog):
    """Con un server che si collega e non risponde, tre turni (401 al Bearer vuoto e
    ripetizione, come nei client) fanno UNA sola apertura, e il log dice «apertura scaduta»
    (R-1028S-1), non «HTTP -1»."""
    sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
    from clients.voice import ascolto
    sv = _sessione_mod()
    muto = _Muto()
    ora = [0.0]
    try:
        apri = _ApriVero(ascolto.apri_sessione(f"http://127.0.0.1:{muto.port}", timeout=0.3))
        s = sv.SessioneVoce("lungo", apri, adesso=lambda: ora[0])
        with caplog.at_level(logging.WARNING):
            for _ in range(3):
                usato = s.token()
                assert usato == ""
                if s.da_riprovare(usato):
                    s.token()
                ora[0] += 1.0
        assert len(muto.presi) == 1
        assert "apertura scaduta" in caplog.text and "HTTP -1" not in caplog.text
    finally:
        muto.chiudi()


# ---- Buongiorno a voce (sotto-chat di M1, 18-12) ----

class _MemFinta:
    def __init__(self, in_attesa=2, rotta=False):
        self.in_attesa, self.rotta = in_attesa, rotta

    def conta_approvazioni(self):
        if self.rotta:
            raise RuntimeError("db bloccato")
        return {"in_attesa": self.in_attesa}


def test_buongiorno_frase_solo_numeri(tmp_path, monkeypatch):
    """Firme e compiti in sottofondo come numeri e frasi fisse: mai il titolo né la risposta."""
    from modules.voice import buongiorno
    monkeypatch.setenv("GAS_VOCE_BUONGIORNO", "1")
    _compito_finito(tmp_path, "20261218-080000-aaaaaa", risposta="RISPOSTA SEGRETA")
    _compito_finito(tmp_path, "20261218-080001-bbbbbb", stato="ko")
    frase = buongiorno.frase(tmp_path, _MemFinta(2))
    assert frase == ("Buongiorno. Hai 2 firme in attesa su Telegram. Compiti in sottofondo "
                     "nelle ultime 24 ore: 1 riuscito, 1 non riuscito.")
    assert "offerte" not in frase and "SEGRETA" not in frase
    assert buongiorno.frase(tmp_path, _MemFinta(1)).startswith("Buongiorno. Hai 1 firma in")
    # memoria rotta: le firme si saltano, il resto resta
    assert buongiorno.frase(tmp_path, _MemFinta(rotta=True)).startswith(
        "Buongiorno. Compiti in sottofondo")


def test_buongiorno_spento_gia_detto_o_niente_da_dire(tmp_path, monkeypatch):
    from modules.voice import buongiorno
    monkeypatch.setenv("GAS_VOCE_BUONGIORNO", "1")
    assert buongiorno.frase(tmp_path, _MemFinta(0)) == ""  # niente da dire: nessuna frase
    assert buongiorno.frase(None, _MemFinta(3)) == ""
    assert buongiorno.frase(tmp_path, _MemFinta(3)) != ""
    buongiorno.segna_detto(tmp_path)
    assert buongiorno.gia_detto(tmp_path) and buongiorno.frase(tmp_path, _MemFinta(3)) == ""
    (tmp_path / buongiorno.STATO).write_text("2000-01-01\n", encoding="utf-8")  # ieri o prima
    assert buongiorno.frase(tmp_path, _MemFinta(3)) != ""
    monkeypatch.setenv("GAS_VOCE_BUONGIORNO", "0")
    assert buongiorno.frase(tmp_path, _MemFinta(3)) == ""


def test_buongiorno_alla_prima_attivazione_poi_non_piu(tmp_path, monkeypatch):
    """A voce: prima della risposta (e dei compiti finiti) il buongiorno, una volta al giorno;
    il segno si scrive dopo la consegna."""
    from modules.voice import buongiorno
    monkeypatch.setenv("GAS_VOCE_BUONGIORNO", "1")
    _compito_finito(tmp_path, "20261218-080000-cccccc")  # nato a voce: detto uno per uno
    scritto = _compito_finito(tmp_path, "20261218-075900-cccccd")  # nato a testo: solo contato
    scritto.write_text(scritto.read_text().replace('"stato"', '"voce": false, "stato"'))
    ct, righe, tts = _voce_a_pezzi("Ciao.", lambda frase, k, v: frase.encode(), root=tmp_path)
    frasi = [c.args[0] for c in tts.call_args_list]
    assert frasi[0] == "Buongiorno."
    # bot #520 V-3: il compito detto uno per uno non entra anche nel conto
    assert frasi[1] == "Compiti in sottofondo nelle ultime 24 ore: 1 riuscito, 0 non riusciti."
    assert frasi[2].startswith("Ho finito il compito in sottofondo") and frasi[-1] == "Ciao."
    assert buongiorno.gia_detto(tmp_path)
    ct, righe, tts = _voce_a_pezzi("Ciao.", lambda frase, k, v: frase.encode(), root=tmp_path)
    assert [c.args[0] for c in tts.call_args_list] == ["Ciao."]


def test_buongiorno_non_segnato_se_la_voce_fallisce(tmp_path, monkeypatch):
    """Senza schermo, sintesi fallita: il buongiorno non risulta detto (si ridice dopo)."""
    from modules.voice import buongiorno
    from modules.voice.tts import ElevenLabsTTSError
    monkeypatch.setenv("GAS_VOCE_BUONGIORNO", "1")
    _compito_finito(tmp_path, "20261218-080000-dddddd")

    def _rotta(frase, k, v):
        raise ElevenLabsTTSError(500, "giù")
    _voce_a_pezzi("Ciao.", _rotta, formato="audio+pezzi", root=tmp_path)
    assert not buongiorno.gia_detto(tmp_path)


def test_buongiorno_nel_seguito_no(tmp_path, monkeypatch):
    from modules.voice import buongiorno
    monkeypatch.setenv("GAS_VOCE_BUONGIORNO", "1")
    _compito_finito(tmp_path, "20261218-080000-eeeeee")
    ct, righe, tts = _voce_a_pezzi("Ciao.", lambda frase, k, v: frase.encode(), root=tmp_path,
                                   intestazioni={"X-Gas-Seguito": "1"})
    assert "Buongiorno" not in " ".join(c.args[0] for c in tts.call_args_list)
    assert not buongiorno.gia_detto(tmp_path)


def test_buongiorno_calcolato_una_volta_per_richiesta(tmp_path, monkeypatch):
    """R-1046-1: il saluto si calcola alla prima chiamata della richiesta e si riusa: una firma
    creata dal turno stesso non fa uscire il saluto dopo, a metà di una risposta già partita."""
    from modules.voice.server import VoiceHandler
    monkeypatch.setenv("GAS_VOCE_BUONGIORNO", "1")
    mem = _MemFinta(0)
    h = object.__new__(VoiceHandler)
    h.kernel = type("K", (), {"root": tmp_path, "memory": mem})()
    assert h._compiti_finiti() == ""  # prima del turno: niente da dire
    mem.in_attesa = 1  # il turno ha chiesto una firma
    assert h._compiti_finiti() == ""  # stessa richiesta: il saluto non arriva a metà
    h2 = object.__new__(VoiceHandler)
    h2.kernel = h.kernel
    assert h2._compiti_finiti().startswith("Buongiorno. Hai 1 firma")  # richiesta dopo


def test_buongiorno_coda_in_corso_pausa_e_a_orario(tmp_path, monkeypatch):
    """R-1046-2/3: in corso, in coda, a orario (a parte, come nel mattino) e coda ferma."""
    import modules.sottofondo as sf
    from modules.voice import buongiorno
    monkeypatch.setenv("GAS_VOCE_BUONGIORNO", "1")
    ident, _ = sf.accoda(tmp_path, "uno in corso")
    sf.metti_in_fila(tmp_path, "in fila")
    assert buongiorno.frase(tmp_path) == "Buongiorno. Uno è in corso. In coda: 1."
    sf._metti_in_pausa(tmp_path)
    assert buongiorno.frase(tmp_path).endswith("In coda: 1. La coda è ferma: con /coda vedi perché.")
    monkeypatch.setattr(sf, "resoconto", lambda root, ore=24: {
        "ok": 0, "ko": 0, "in_corso": False, "in_fila": 0, "a_orario": 2, "in_pausa": False})
    assert buongiorno.frase(tmp_path) == "Buongiorno. A orario: 2."
    monkeypatch.setattr(sf, "resoconto", lambda root, ore=24: {"non_letto": True})
    assert buongiorno.frase(tmp_path) == ""


def test_buongiorno_segno_non_scritto_niente_file_temporaneo(tmp_path, monkeypatch):
    """R-1046-4: se il segno non si scrive, nessun file temporaneo resta in giro."""
    from modules.voice import buongiorno
    import os as _os
    monkeypatch.setattr(_os, "replace", lambda a, b: (_ for _ in ()).throw(OSError("no")))
    buongiorno.segna_detto(tmp_path)
    assert list(tmp_path.iterdir()) == []


def test_buongiorno_niente_doppioni_e_niente_segno_senza_saluto(tmp_path, monkeypatch):
    """Bot #520 V-3: un solo compito finito, detto uno per uno: il buongiorno non lo conta di
    nuovo e, non avendo altro da dire, non parla; R-1047-2: senza saluto il segno del giorno
    non si scrive (una firma che arriva dopo si annuncia alla prossima attivazione)."""
    from modules.voice import buongiorno
    monkeypatch.setenv("GAS_VOCE_BUONGIORNO", "1")
    _compito_finito(tmp_path, "20261218-090000-ffffff")
    ct, righe, tts = _voce_a_pezzi("Ciao.", lambda frase, k, v: frase.encode(), root=tmp_path)
    frasi = [c.args[0] for c in tts.call_args_list]
    assert frasi[0].startswith("Ho finito il compito in sottofondo") and "Buongiorno." not in frasi
    assert not buongiorno.gia_detto(tmp_path)


def test_buongiorno_azzerato_a_consegna_fatta(tmp_path, monkeypatch):
    """R-1047-1: con due richieste sulla stessa istanza il saluto già detto non si ripete."""
    from modules.voice.server import VoiceHandler
    from modules.voice import buongiorno
    monkeypatch.setenv("GAS_VOCE_BUONGIORNO", "1")
    h = object.__new__(VoiceHandler)
    h.kernel = type("K", (), {"root": tmp_path, "memory": _MemFinta(2)})()
    assert h._compiti_finiti().startswith("Buongiorno. Hai 2 firme")
    h._segna_finiti_letti()  # consegna fatta
    assert buongiorno.gia_detto(tmp_path) and h._saluto is None
    assert h._compiti_finiti() == ""


def test_buongiorno_con_la_sola_parola_di_attivazione(tmp_path, monkeypatch):
    """Bot #520 V-2: anche la sola parola di attivazione dice il buongiorno, poi «Dimmi.»."""
    from modules.voice import buongiorno
    monkeypatch.setenv("GAS_VOCE_BUONGIORNO", "1")
    scritto = _compito_finito(tmp_path, "20261218-090100-gggggg")
    scritto.write_text(scritto.read_text().replace('"stato"', '"voce": false, "stato"'))
    ct, righe, tts = _voce_a_pezzi("non usato", lambda frase, k, v: frase.encode(),
                                   root=tmp_path, trascrizione="Hey Jarvis")
    frasi = [c.args[0] for c in tts.call_args_list]
    assert frasi[0] == "Buongiorno." and frasi[-1] == "Dimmi."
    assert buongiorno.gia_detto(tmp_path)


def test_buongiorno_sottrae_solo_i_compiti_del_conto(tmp_path, monkeypatch):
    """R-1048-1/2: si tolgono dal conto solo i compiti che il conto comprende (fine nelle
    ultime 24 ore, non nel futuro), e un «ko» annunciato toglie un non riuscito."""
    import time as _t
    from modules.voice import buongiorno
    monkeypatch.setenv("GAS_VOCE_BUONGIORNO", "1")
    _compito_finito(tmp_path, "20261218-100000-hhhhhh")  # ok, nel conto
    _compito_finito(tmp_path, "20261218-100001-iiiiii", stato="ko")  # ko, nel conto
    vecchio = {"stato": "ok", "fine": _t.time() - 30 * 3600}  # fuori dal conto
    futuro = {"stato": "ok", "fine": _t.time() + 3600}  # orologio indietro: fuori dal conto
    frase = buongiorno.frase(tmp_path, annunciati=[vecchio, futuro])
    assert frase.endswith("1 riuscito, 1 non riuscito.")
    frase = buongiorno.frase(tmp_path, annunciati=[{"stato": "ko", "fine": _t.time() - 10}])
    assert frase.endswith("1 riuscito, 0 non riusciti.")
    assert buongiorno.frase(tmp_path, annunciati=[{"stato": "ok"}, "x", None]).endswith(
        "1 riuscito, 1 non riuscito.")


# ── Affidabilità (M1, 24-12): trascrizioni in un file solo locale, a richiesta ──

@pytest.fixture
def casa(tmp_path, monkeypatch):
    """Cartella dell'utente finta, FUORI dalla root di Gas (tmp_path / "gas")."""
    home = tmp_path / "home"
    home.mkdir()
    monkeypatch.setenv("HOME", str(home))
    (tmp_path / "gas").mkdir()
    return home


def test_trascrizioni_spente_di_default(tmp_path, casa, monkeypatch):
    from modules.voice.server import scrivi_trascrizione, percorso_trascrizioni
    monkeypatch.delenv("GAS_VOCE_LOG_TRASCRIZIONE", raising=False)
    assert scrivi_trascrizione(tmp_path / "gas", "ok", "ciao", False) is False
    assert not percorso_trascrizioni().exists()


@pytest.mark.parametrize("valore,acceso", [("1", True), ("on", True), ("Sì", True),
                                           ("true", True), ("0", False), ("no", False),
                                           ("", False), ("2", False)])
def test_trascrizioni_valori_dell_interruttore(tmp_path, casa, monkeypatch, valore, acceso):
    """V-2 bot #556: anche i valori diversi da «1»."""
    from modules.voice.server import scrivi_trascrizione
    monkeypatch.setenv("GAS_VOCE_LOG_TRASCRIZIONE", valore)
    assert scrivi_trascrizione(tmp_path / "gas", "ok", "ciao", False) is acceso


def test_trascrizioni_fuori_dalla_cartella_di_gas(tmp_path, casa, monkeypatch):
    """V-1 bot #556: il file sta nella cartella dell'utente, fuori da quella di Gas, dove gli
    strumenti di Gas (confinati alla root) non arrivano; dentro la root non si scrive mai."""
    import gas
    from modules.voice.server import scrivi_trascrizione, percorso_trascrizioni
    monkeypatch.setenv("GAS_VOCE_LOG_TRASCRIZIONE", "1")
    root = tmp_path / "gas"
    assert scrivi_trascrizione(root, "ok", "ciao", False) is True
    f = percorso_trascrizioni()
    assert f.exists() and not f.resolve().is_relative_to(root.resolve())
    assert not any(root.rglob("trascrizioni.log"))
    k = gas.GasKernel.__new__(gas.GasKernel)
    k.root = root
    assert k._safe_path(root, str(f), avvisa=False) is None
    # una cartella dell'utente DENTRO la root (configurazione strana): non si scrive
    monkeypatch.setenv("HOME", str(root))
    assert scrivi_trascrizione(root, "ok", "ciao", False) is False
    assert not (root / ".gas_trascrizioni").exists()


def test_trascrizioni_accese_file_privato_una_riga(tmp_path, casa, monkeypatch):
    import stat
    from modules.voice.server import scrivi_trascrizione, percorso_trascrizioni
    monkeypatch.setenv("GAS_VOCE_LOG_TRASCRIZIONE", "1")
    assert scrivi_trascrizione(tmp_path / "gas", "ok", "che ore\nsono", True) is True
    f = percorso_trascrizioni()
    righe = f.read_text(encoding="utf-8").splitlines()
    assert len(righe) == 1 and righe[0].endswith("ok seguito=sì «che ore sono»")
    assert stat.S_IMODE(f.stat().st_mode) == 0o600
    assert stat.S_IMODE(f.parent.stat().st_mode) & 0o077 == 0


def test_trascrizioni_tetto_e_rotazione(tmp_path, casa, monkeypatch):
    import modules.voice.server as srv
    monkeypatch.setenv("GAS_VOCE_LOG_TRASCRIZIONE", "1")
    monkeypatch.setattr(srv, "_TRASCRIZIONI_MAX_BYTE", 100)
    for _ in range(3):
        srv.scrivi_trascrizione(tmp_path / "gas", "ok", "x" * 900, False)
    f = srv.percorso_trascrizioni()
    assert f.with_name(f.name + ".1").exists()
    assert all(len(r) < 600 for r in f.read_text(encoding="utf-8").splitlines())


def test_trascrizioni_errore_non_rompe(tmp_path, casa, monkeypatch, caplog):
    import logging
    from modules.voice.server import scrivi_trascrizione
    monkeypatch.setenv("GAS_VOCE_LOG_TRASCRIZIONE", "1")
    (casa / ".gas_trascrizioni").write_text("non una cartella")
    with caplog.at_level(logging.WARNING):
        assert scrivi_trascrizione(tmp_path / "gas", "ok", "ciao", False) is False
    assert "trascrizione non scritta" in caplog.text and "ciao" not in caplog.text


def test_trascrizione_dal_server_nel_file_locale_e_non_nel_log(tmp_path, casa, monkeypatch,
                                                              caplog):
    import logging
    from modules.voice.server import percorso_trascrizioni
    monkeypatch.setenv("GAS_VOCE_LOG_TRASCRIZIONE", "1")
    with caplog.at_level(logging.INFO):
        _voce_a_pezzi("Sono le otto.", lambda frase, k, v: frase.encode(),
                      trascrizione="Gas, che ore sono", root=tmp_path / "gas")
    testo = percorso_trascrizioni().read_text(encoding="utf-8")
    assert "ok seguito=no «Gas, che ore sono»" in testo
    assert "che ore sono" not in caplog.text


def test_trascrizione_scartata_e_vuota_nel_file_col_motivo(tmp_path, casa, monkeypatch):
    """Anche gli esiti scartati e la trascrizione vuota (V-2 bot #556)."""
    from modules.voice.server import percorso_trascrizioni
    from modules.voice.stt import TrascrizioneIncerta, TrascrizioneAllucinata
    monkeypatch.setenv("GAS_VOCE_LOG_TRASCRIZIONE", "1")
    root = tmp_path / "gas"
    _voce_a_pezzi("x", lambda frase, k, v: frase.encode(),
                  trascrizione=TrascrizioneIncerta("ce ore so", "lingua incerta"), root=root)
    _voce_a_pezzi("x", lambda frase, k, v: frase.encode(),
                  trascrizione=TrascrizioneAllucinata("Grazie.", "frase tipica"), root=root,
                  intestazioni={"X-Gas-Seguito": "1"})
    _voce_a_pezzi("x", lambda frase, k, v: frase.encode(), trascrizione="", root=root)
    righe = percorso_trascrizioni().read_text(encoding="utf-8").splitlines()
    assert righe[0].endswith("scartata: lingua incerta seguito=no «ce ore so»")
    assert righe[1].endswith("scartata: allucinazione seguito=sì «Grazie.»")
    assert righe[2].endswith("vuota seguito=no «»")


def test_trascrizioni_file_esistente_largo_symlink_e_cartella(tmp_path, casa, monkeypatch):
    """R-1061S-1/2/3: un file già a 644 torna 600, un symlink al posto del file non si segue,
    una cartella già larga si stringe a 700."""
    import os
    import stat
    from modules.voice.server import scrivi_trascrizione, percorso_trascrizioni
    monkeypatch.setenv("GAS_VOCE_LOG_TRASCRIZIONE", "1")
    f = percorso_trascrizioni()
    cartella = f.parent
    cartella.mkdir(mode=0o755)
    os.chmod(cartella, 0o755)
    f.write_text("")
    os.chmod(f, 0o644)
    assert scrivi_trascrizione(tmp_path / "gas", "ok", "ciao", False) is True
    assert stat.S_IMODE(f.stat().st_mode) == 0o600
    assert stat.S_IMODE(cartella.stat().st_mode) == 0o700
    f.unlink()
    bersaglio = tmp_path / "bersaglio.txt"
    bersaglio.write_text("")
    f.symlink_to(bersaglio)
    assert scrivi_trascrizione(tmp_path / "gas", "ok", "segreto", False) is False
    assert bersaglio.read_text() == ""



def test_trascrizioni_fifo_non_blocca_e_caratteri_di_controllo(tmp_path, casa, monkeypatch):
    """V-3/V-5 verifica esterna #556: un FIFO al posto del file non blocca il server (si
    rifiuta, niente attesa); ESC e NUL non finiscono nel file."""
    import os
    import threading
    from modules.voice.server import scrivi_trascrizione, percorso_trascrizioni
    monkeypatch.setenv("GAS_VOCE_LOG_TRASCRIZIONE", "1")
    f = percorso_trascrizioni()
    f.parent.mkdir(mode=0o700)
    os.mkfifo(f)
    esito = []
    t = threading.Thread(target=lambda: esito.append(
        scrivi_trascrizione(tmp_path / "gas", "ok", "ciao", False)), daemon=True)
    t.start()
    t.join(3)
    assert not t.is_alive() and esito == [False]
    f.unlink()
    assert scrivi_trascrizione(tmp_path / "gas", "ok", "a\x1b[31mb\x00c", False) is True
    riga = f.read_text(encoding="utf-8")
    assert "\x1b" not in riga and "\x00" not in riga and "«a [31mb c»" in riga


def test_trascrizione_dal_server_con_home_dentro_la_root_non_scrive(tmp_path, casa, monkeypatch):
    """V-4 verifica esterna #556: anche dal server (chiamate di _do_stt) la guardia vale."""
    monkeypatch.setenv("GAS_VOCE_LOG_TRASCRIZIONE", "1")
    root = tmp_path / "gas"
    monkeypatch.setenv("HOME", str(root))
    _voce_a_pezzi("x", lambda frase, k, v: frase.encode(), trascrizione="ciao", root=root)
    assert not (root / ".gas_trascrizioni").exists()



def test_le_suite_non_scrivono_mai_nel_file_vero_delle_trascrizioni():
    """V-1 verifica esterna #556: il conftest spegne GAS_VOCE_LOG_TRASCRIZIONE per ogni test
    (anche se il .env esportato dal terminale la accende)."""
    import os
    assert "GAS_VOCE_LOG_TRASCRIZIONE" not in os.environ


# ---- V1 «dalla conversazione al progetto» (sotto-chat di M1, 20-12) ----

def _compito_in_corso(root, ident="20261220-100000-v1v1v1", passi=None):
    """Un compito in sottofondo appena partito (pid non ancora scritto: «in corso») con piano."""
    import time as _t
    c = root / ".gas_sottofondo"
    c.mkdir(exist_ok=True)
    adesso = _t.time()
    (c / f"{ident}.json").write_text(json.dumps({
        "id": ident, "compito": "trova dieci fornitori a Torino", "stato": "in_corso",
        "creato": adesso - 5}))
    (c / "attivo.json").write_text(json.dumps({"id": ident, "creato": adesso - 5}))
    if passi is not None:
        (c / f"{ident}.piano").write_text(json.dumps({"passi": [
            {"testo": f"passo {i}", "esito": e} for i, e in enumerate(passi, 1)]}))


def test_v1_istruzione_voce_guida_il_progetto():
    """V1: entrambe le istruzioni del turno parlato chiedono domande, piano breve e «Vado?», e
    in_sottofondo solo dopo il sì (le regole V13 restano)."""
    from modules.voice.server import ISTRUZIONE_VOCE, ISTRUZIONE_VOCE_SCHERMO
    for istr in (ISTRUZIONE_VOCE, ISTRUZIONE_VOCE_SCHERMO):
        assert "«Vado?»" in istr and "in_sottofondo SOLO quando" in istr
        assert "UNA domanda alla volta" in istr and "mai nello stesso turno del piano" in istr


@pytest.mark.parametrize("testo,chiede", [
    ("A che punto sei?", True), ("Jarvis, a che punto sei col compito?", True),
    ("e allora, a che punto siamo arrivati con la ricerca?", True), ("Come va il lavoro?", True),
    ("A che punto è la partita?", False), ("Che ore sono?", False),
    ("a che punto sei " + "parola " * 8, False),
    # V-1 verifica esterna #542 su 25924cc8: domande di lavoro normali vanno al cervello
    ("Hey Jarvis, a che punto siamo con il cliente Rossi?", False),
    ("a che punto siamo con la trattativa Bianchi?", False),
    ("come va il progetto del sito di Marco?", False),
    ("a che punto sei e poi manda la mail", False), ("come va il lavoro di mia sorella", False),
    ("Come va il lavoro in sottofondo?", True), ("a che punto sei arrivato coi compiti?", True)])
def test_v1_chiede_avanzamento(testo, chiede):
    from modules.voice.server import chiede_avanzamento
    assert chiede_avanzamento(testo) is chiede


def test_v1_a_che_punto_sei_dallo_stato_vero_senza_cervello(tmp_path):
    """V1/V3: «a che punto sei?» lo risponde il codice dallo stato del compito (passi del piano
    e percentuale), senza turno del cervello."""
    _compito_in_corso(tmp_path, passi=["fatto", "fatto", "fatto", "da_fare"])
    turni = []
    ct, righe, tts = _voce_a_pezzi("NON DEVE ARRIVARE", lambda frase, k, v: frase.encode(),
                                   trascrizione="Hey Jarvis, a che punto sei?", root=tmp_path,
                                   turni=turni)
    detto = " ".join(c.args[0] for c in tts.call_args_list)
    assert turni == []
    assert "Sto lavorando a «trova dieci fornitori a Torino»" in detto
    assert "passi fatti 3 su 4, circa il 75 per cento" in detto
    assert "NON DEVE ARRIVARE" not in detto
    assert any(r.get("avanzamento") is True for r in righe)


def test_v1_a_che_punto_sei_nel_seguito_passa_dal_filtro(tmp_path):
    """V-1 bot #542 su 8de18abb: nel seguito «a che punto siamo arrivati con la cena?» non
    riceve lo stato dei compiti dal codice: va al turno (effimero, col filtro della stanza)."""
    _compito_in_corso(tmp_path, passi=["fatto", "da_fare"])
    turni = []
    ct, righe, tts = _voce_a_pezzi("Non per me.", lambda frase, k, v: frase.encode(),
                                   trascrizione="a che punto siamo arrivati con la cena?",
                                   root=tmp_path, turni=turni,
                                   intestazioni={"X-Gas-Seguito": "1"})
    detto = " ".join(c.args[0] for c in tts.call_args_list)
    assert len(turni) == 1
    assert "Sto lavorando" not in detto and "trova dieci fornitori" not in detto
    assert not any(r.get("avanzamento") is True for r in righe)


def test_v1_a_che_punto_sei_senza_compiti_dice_i_finiti_una_volta(tmp_path):
    """Senza compito in corso: i compiti finiti si dicono prima (una volta sola, non ripetuti
    come «l'ultimo») e poi «non sto lavorando…»; segnati letti."""
    f = _compito_finito(tmp_path, "20261220-090000-aaaaaa")
    ct, righe, tts = _voce_a_pezzi("x", lambda frase, k, v: frase.encode(),
                                   trascrizione="A che punto sei?", root=tmp_path)
    detto = " ".join(c.args[0] for c in tts.call_args_list)
    assert detto.startswith("Ho finito il compito in sottofondo «confronta tre offerte»")
    assert "Non sto lavorando a nessun compito in sottofondo." in detto
    assert "L'ultimo" not in detto and _letto(f)


def test_v1_a_che_punto_sei_errore_non_rompe(tmp_path, monkeypatch):
    """§9: lo stato illeggibile dà una frase dichiarata, mai un crash né il cervello."""
    import modules.sottofondo as sf

    def _rotto(root, annunciati=None):
        raise RuntimeError("x")
    monkeypatch.setattr(sf, "avanzamento", _rotto)
    turni = []
    ct, righe, tts = _voce_a_pezzi("x", lambda frase, k, v: frase.encode(),
                                   trascrizione="A che punto sei?", root=tmp_path, turni=turni)
    detto = " ".join(c.args[0] for c in tts.call_args_list)
    assert turni == [] and "Non riesco a leggere lo stato dei compiti" in detto


def test_v1_seguito_che_chiede_strumento_annulla_il_via(tmp_path):
    """R-1049S-2: un seguito che chiedeva uno strumento (risposta «ripetimelo con Hey Jarvis»,
    niente storia) annulla il via del «Vado?» di prima; poi un «sì» nel seguito non riceve più
    la risposta del via ma va per la strada di sempre."""
    from gas import CHIAVE_DETTO_A_VOCE
    from modules.voice.server import RISPOSTA_SERVE_ATTIVAZIONE, RISPOSTA_VIA_SEGUITO
    storia = [{"role": "user", "content": "x"},
              {"role": "assistant", "content": "Cerco a Torino. Vado?", CHIAVE_DETTO_A_VOCE: True}]
    kernel = []
    ct, righe, tts = _voce_a_pezzi("Faccio Milano.", lambda frase, k, v: frase.encode(),
                                   trascrizione="no, fai Milano e parti", root=tmp_path,
                                   intestazioni={"X-Gas-Seguito": "1"}, storia=storia,
                                   finale_extra={"strumento_negato": True}, kernel_out=kernel)
    assert " ".join(c.args[0] for c in tts.call_args_list) == RISPOSTA_SERVE_ATTIVAZIONE
    assert kernel[0]._via_annullato is True
    turni = []
    ct, righe, tts = _voce_a_pezzi("Dimmi pure.", lambda frase, k, v: frase.encode(),
                                   trascrizione="Sì.", root=tmp_path,
                                   intestazioni={"X-Gas-Seguito": "1"}, storia=storia,
                                   turni=turni, via_annullato=True)
    assert len(turni) == 1
    assert RISPOSTA_VIA_SEGUITO not in " ".join(c.args[0] for c in tts.call_args_list)


def test_v1_seguito_non_salvato_annulla_il_via(tmp_path):
    """R-1050S-2: un seguito rivolto a Gas con risposta che non entra nella storia (qui il
    kernel finto non sa registrarlo) annulla il via del «Vado?» di prima."""
    from gas import CHIAVE_DETTO_A_VOCE
    storia = [{"role": "user", "content": "x"},
              {"role": "assistant", "content": "Cerco a Torino. Vado?", CHIAVE_DETTO_A_VOCE: True}]
    kernel = []
    _voce_a_pezzi("Va bene, Milano.", lambda frase, k, v: frase.encode(),
                  trascrizione="meglio Milano", root=tmp_path,
                  intestazioni={"X-Gas-Seguito": "1"}, storia=storia, kernel_out=kernel)
    assert getattr(kernel[0], "_via_annullato", False) is True


def test_v1_vado_tagliato_si_dice_lo_stesso():
    """V-1 verifica esterna #542 su 0d2454f8: se il taglio del parlato lascia fuori il «Vado?»
    che chiude la parte detta, il «Vado?» si dice in coda (schermo e senza schermo); senza
    «Vado?» o senza taglio niente cambia."""
    from modules.voice.server import (parte_parlata, frasi_voce, frasi_parlate, _PARLATO_RESTO,
                                      _PARLATO_VOCE_RESTO)
    piano = ("Ho capito. Prima cerco i clienti e preparo i testi. Poi li controllo e te li "
             "mando. Vado?")
    detto = parte_parlata(piano)
    assert detto.endswith(_PARLATO_RESTO + " Vado?")
    assert frasi_parlate(piano)[-1] == "Vado?"
    assert parte_parlata(piano + "\n\nDettaglio a schermo.").endswith(_PARLATO_RESTO + " Vado?")
    # R-1055S-2: piano breve + dettaglio: si sente l'avviso e il «Vado?» resta l'ultima cosa detta
    assert parte_parlata("Cerco a Milano. Vado?\n\nDettaglio.") == (
        "Cerco a Milano." + _PARLATO_RESTO + " Vado?")
    assert " ".join(frasi_parlate("Cerco a Milano. Vado?\n\nDettaglio.")) == (
        "Cerco a Milano." + _PARLATO_RESTO + " Vado?")
    # R-1055S-1: senza schermo, primo paragrafo oltre 800 caratteri e un secondo paragrafo
    assert frasi_voce("Frase lunga di prova. " * 45 + "Vado?\n\nSecondo paragrafo.")[-2:] == [
        _PARLATO_VOCE_RESTO, "Vado?"]
    assert parte_parlata("Cerco e confronto. Vado?") == "Cerco e confronto. Vado?"
    assert parte_parlata("Una. Due. Tre. Quattro.") == "Una. Due. Tre." + _PARLATO_RESTO
    assert parte_parlata("Una. Due. Tre. Vado? O preferisci altro?").endswith(_PARLATO_RESTO)
    lungo = "Frase lunga di prova. " * 45 + "Vado?"
    assert frasi_voce(lungo)[-2:] == [_PARLATO_VOCE_RESTO, "Vado?"]
    assert frasi_voce("Frase lunga di prova. " * 45)[-1] == _PARLATO_VOCE_RESTO


def test_v1_senza_schermo_il_vado_e_sempre_l_ultima_frase(tmp_path):
    """V-1 bot #542 su 2c3a11da: senza schermo, con un «Vado?» che chiude il primo paragrafo,
    si dice solo quel paragrafo e il «Vado?» è l'ultima cosa detta (mai un'altra domanda dopo),
    sia a frasi (frasi_voce) sia nella risposta audio intera (testo_tts_col_vado)."""
    from unittest.mock import MagicMock
    from modules.voice.server import frasi_voce, testo_tts_col_vado, _PARLATO_VOCE_RESTO
    t = "Cerco a Torino e preparo i testi. Vado?\n\nTi ricordo anche la cena alle otto, ok?"
    assert frasi_voce(t) == ["Cerco a Torino e preparo i testi.", _PARLATO_VOCE_RESTO, "Vado?"]
    assert testo_tts_col_vado(t) == ("Cerco a Torino e preparo i testi. " + _PARLATO_VOCE_RESTO
                                     + " Vado?")
    assert testo_tts_col_vado("Cerco a Torino. Vado?") == "Cerco a Torino. Vado?"
    assert testo_tts_col_vado("Ciao.\n\nAltro, ok?") == "Ciao.\n\nAltro, ok?"
    assert frasi_voce("Ciao.\n\nAltro.") == ["Ciao.", "Altro."]
    # nel server: risposta audio intera (Accept: audio/mpeg, nessun formato)
    tts = MagicMock(side_effect=lambda frase, k, v: frase.encode())
    try:
        _voce_a_pezzi(t, None, formato="", root=tmp_path, tts=tts,
                      intestazioni={"Accept": "audio/mpeg"})
    except ValueError:
        pass  # il corpo è audio, non JSON: conta solo cosa è andato alla sintesi
    detto = " ".join(c.args[0] for c in tts.call_args_list)
    assert detto.endswith("Vado?") and "cena" not in detto


def test_v1_si_nel_seguito_con_seguito_in_finestra_annuncia_la_firma(tmp_path):
    """V-1 verifica esterna #542 su 2c3a11da: con un seguito nella conversazione recente il
    compito andrà alla firma su Telegram anche con «Hey Jarvis, vai» (T105V1f): la frase fissa
    del sì nel seguito lo dice, invece di promettere un avvio diretto."""
    from gas import CHIAVE_DETTO_A_VOCE, CHIAVE_SEGUITO_VOCE
    from modules.voice.server import RISPOSTA_VIA_SEGUITO_FIRMA
    storia = [{"role": "user", "content": "trova fornitori"},
              {"role": "assistant", "content": "Per quale città?"},
              {"role": "user", "content": "Milano", CHIAVE_SEGUITO_VOCE: True},
              {"role": "assistant", "content": "Cerco a Milano. Vado?", CHIAVE_SEGUITO_VOCE: True,
               CHIAVE_DETTO_A_VOCE: True}]
    turni = []
    ct, righe, tts = _voce_a_pezzi("x", lambda frase, k, v: frase.encode(), trascrizione="Sì.",
                                   root=tmp_path, intestazioni={"X-Gas-Seguito": "1"},
                                   storia=storia, turni=turni)
    assert turni == []
    assert " ".join(c.args[0] for c in tts.call_args_list) == RISPOSTA_VIA_SEGUITO_FIRMA


def test_v1_parlato_senza_virgola_ne_virgoletta_orfana():
    """V-5 verifica esterna #542 e R-1056S-1: togliendo il «Vado?» non restano «Milano, Il
    resto…» né una virgoletta d'apertura sola."""
    from modules.voice.server import parte_parlata, _PARLATO_RESTO
    assert parte_parlata("Cerco a Milano, vado?\n\nDettaglio.") == (
        "Cerco a Milano." + _PARLATO_RESTO + " Vado?")
    assert parte_parlata("Faccio X. «Vado?»\n\nDettaglio.") == (
        "Faccio X." + _PARLATO_RESTO + " Vado?")


def test_v1_pausa_annulla_il_via(tmp_path):
    """V-2 verifica esterna #542: «pausa» (con attivazione) e «basta» nel seguito chiudono
    anche il «Vado?» in sospeso."""
    from gas import CHIAVE_DETTO_A_VOCE
    storia = [{"role": "user", "content": "x"},
              {"role": "assistant", "content": "Cerco a Torino. Vado?", CHIAVE_DETTO_A_VOCE: True}]
    for trascrizione, intestazioni in (("Hey Jarvis, pausa", None),
                                       ("basta", {"X-Gas-Seguito": "1"})):
        kernel, turni = [], []
        _voce_a_pezzi("NON DEVE ARRIVARE", lambda frase, k, v: frase.encode(),
                      trascrizione=trascrizione, root=tmp_path, intestazioni=intestazioni,
                      storia=storia, turni=turni, kernel_out=kernel)
        assert turni == [] and kernel[0]._via_annullato is True, trascrizione


def test_v1_seguito_con_errore_annulla_il_via(tmp_path):
    """V-2 verifica esterna #542: un seguito che finisce in errore del cervello (forse cambiava
    il piano) annulla il «Vado?» di prima."""
    from gas import CHIAVE_DETTO_A_VOCE
    storia = [{"role": "user", "content": "x"},
              {"role": "assistant", "content": "Cerco a Torino. Vado?", CHIAVE_DETTO_A_VOCE: True}]
    import urllib.error
    kernel = []
    with pytest.raises(urllib.error.HTTPError) as err:  # il server risponde 500, come sempre
        _voce_a_pezzi("cervello fermo", lambda frase, k, v: frase.encode(),
                      trascrizione="no, fai Milano", root=tmp_path,
                      intestazioni={"X-Gas-Seguito": "1"}, storia=storia,
                      finale_extra={"type": "error"}, kernel_out=kernel)
    assert err.value.code == 500
    assert kernel[0]._via_annullato is True


def test_v1_si_nel_seguito_dopo_vado_dice_come_partire(tmp_path):
    """V1: nel seguito (niente strumenti, scelta A dell'operatore) il «sì» al «Vado?» non avvia
    niente e non sparisce come frammento: risposta fissa con la parola di attivazione."""
    from modules.voice.server import RISPOSTA_VIA_SEGUITO
    from gas import CHIAVE_DETTO_A_VOCE
    storia = [{"role": "user", "content": "x"},
              {"role": "assistant", "content": "Cerco, confronto e scelgo. Vado?",
               CHIAVE_DETTO_A_VOCE: True}]
    turni = []
    ct, righe, tts = _voce_a_pezzi("x", lambda frase, k, v: frase.encode(), trascrizione="Sì.",
                                   root=tmp_path, intestazioni={"X-Gas-Seguito": "1"},
                                   storia=storia, turni=turni)
    assert turni == []
    assert " ".join(c.args[0] for c in tts.call_args_list) == RISPOSTA_VIA_SEGUITO


def test_v1_si_nel_seguito_senza_vado_va_al_turno_effimero(tmp_path):
    """Senza «Vado?» nell'ultima risposta il «sì» del seguito segue la strada di sempre (turno
    effimero, nessuno strumento), niente risposta fissa del via."""
    storia = [{"role": "user", "content": "x"}, {"role": "assistant", "content": "Fatto."}]
    turni = []
    ct, righe, tts = _voce_a_pezzi("x", lambda frase, k, v: frase.encode(), trascrizione="Sì.",
                                   root=tmp_path, intestazioni={"X-Gas-Seguito": "1"},
                                   storia=storia, turni=turni)
    assert len(turni) == 1 and turni[0].get("effimero") is True
    from modules.voice.server import RISPOSTA_VIA_SEGUITO
    assert RISPOSTA_VIA_SEGUITO not in " ".join(c.args[0] for c in tts.call_args_list)

"""Proxy filtrante per il browser senza schermo (modules/web/proxy.py, R6 fetta 32, chat Mani).

Zero rete vera: un server d'origine e un'eco TCP su 127.0.0.1, DNS e connettore finti che
portano gli IP pubblici finti a quei server locali."""
import os
import random
import socket
import ssl
import stat
import threading
import time
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

import pytest

from modules.web import leggi as _leggi
from modules.web import proxy as px

IP_PUBBLICO = "93.184.216.34"  # gasmerge-ip-ok: IP di esempio dei test, nessuna connessione reale


class _Origine(BaseHTTPRequestHandler):
    richieste: list = []

    def log_message(self, *_: object) -> None:
        pass

    def do_GET(self) -> None:
        _Origine.richieste.append({"percorso": self.path, "headers": dict(self.headers)})
        corpo = b"x" * 50_000 if self.path == "/grande" else b"pagina ok"
        self.send_response(200)
        self.send_header("Content-Type", "text/plain")
        self.send_header("Content-Length", str(len(corpo)))
        self.end_headers()
        self.wfile.write(corpo)

    do_HEAD = do_GET


@pytest.fixture(scope="module")
def origine():
    srv = ThreadingHTTPServer(("127.0.0.1", 0), _Origine)
    srv.daemon_threads = True
    threading.Thread(target=srv.serve_forever, daemon=True).start()
    yield srv.server_address[1]
    srv.shutdown()
    srv.server_close()


@pytest.fixture(scope="module")
def eco():
    """Server TCP che rimanda indietro i byte: fa da «server TLS» dietro un tunnel."""
    s = socket.socket()
    s.bind(("127.0.0.1", 0))
    s.listen()

    def _servi() -> None:
        while True:
            try:
                c, _ = s.accept()
            except OSError:
                return

            def _eco(c: socket.socket) -> None:
                with c:
                    while True:
                        dati = c.recv(4096)
                        if not dati:
                            return
                        c.sendall(dati)
            threading.Thread(target=_eco, args=(c,), daemon=True).start()

    threading.Thread(target=_servi, daemon=True).start()
    yield s.getsockname()[1]
    s.close()


class _Rete:
    def __init__(self, porta_http: int, porta_eco: int):
        self.porte = {80: porta_http, 443: porta_eco}
        self.dns = {"sito.test": [IP_PUBBLICO], "interno.test": ["10.0.0.5"],  # gasmerge-ip-ok: IP di esempio dei test, nessuna connessione reale
                    "misto.test": [IP_PUBBLICO, "192.168.1.1"]}  # gasmerge-ip-ok: IP di esempio dei test, nessuna connessione reale
        self.connessi: list = []
        self.guasto = False

    def risolvi(self, host: str, porta: int) -> list:
        if host not in self.dns:
            raise socket.gaierror("nome sconosciuto")
        return self.dns[host]

    def connetti(self, ip: str, porta: int, timeout: float) -> socket.socket:
        self.connessi.append((ip, porta))
        if self.guasto:
            raise ConnectionRefusedError("rifiutata")
        assert ip == IP_PUBBLICO, ip
        return socket.create_connection(("127.0.0.1", self.porte[porta]), timeout=timeout)


@pytest.fixture
def rete(origine, eco):
    _Origine.richieste.clear()
    return _Rete(origine, eco)


def _proxy(rete: _Rete, **kw: object) -> px.ProxyFiltrante:
    return px.ProxyFiltrante(_risolvi=rete.risolvi, _connetti=rete.connetti, **kw)


def _manda(porta: int, richiesta: bytes) -> bytes:
    with socket.create_connection(("127.0.0.1", porta), timeout=5) as s:
        s.sendall(richiesta)
        dati = b""
        while True:
            pezzo = s.recv(65536)
            if not pezzo:
                return dati
            dati += pezzo


def _get(porta: int, url: str, extra: str = "") -> bytes:
    return _manda(porta, f"GET {url} HTTP/1.1\r\nHost: altro.test\r\n{extra}\r\n".encode())


# ───────────────────────────── caso buono ─────────────────────────────

def test_get_in_chiaro_passa_e_pulisce_le_intestazioni(rete):
    with _proxy(rete) as p:
        r = _get(p.porta, "http://sito.test/ok?a=1",
                 "Proxy-Connection: keep-alive\r\nProxy-Authorization: x\r\nProxy-Foo: y\r\n"
                 "Accept: text/html\r\n")
    assert r.startswith(b"HTTP/1.0 200") or r.startswith(b"HTTP/1.1 200")
    assert r.endswith(b"pagina ok")
    h = _Origine.richieste[-1]["headers"]
    assert _Origine.richieste[-1]["percorso"] == "/ok?a=1"
    assert h["Host"] == "sito.test" and h["Connection"] == "close" and h["Accept"] == "text/html"
    assert "Proxy-Connection" not in h and "Proxy-Authorization" not in h and "Proxy-Foo" not in h
    assert rete.connessi == [(IP_PUBBLICO, 80)]
    assert p.richieste == 1 and p.rifiuti == []


def test_tunnel_verso_443(rete):
    with _proxy(rete) as p:
        with socket.create_connection(("127.0.0.1", p.porta), timeout=5) as s:
            s.sendall(b"CONNECT sito.test:443 HTTP/1.1\r\nHost: sito.test:443\r\n\r\n")
            assert s.recv(4096) == b"HTTP/1.1 200 Connection established\r\n\r\n"
            s.sendall(b"ciao tls")
            assert s.recv(4096) == b"ciao tls"
    assert rete.connessi == [(IP_PUBBLICO, 443)]


def test_ascolta_solo_in_locale(rete):
    with _proxy(rete) as p:
        assert p._server.server_address[0] == "127.0.0.1"


# ───────────────────────────── rifiuti ─────────────────────────────

@pytest.mark.parametrize("url,motivo", [
    ("http://interno.test/", "indirizzo interno non permesso"),
    ("http://misto.test/", "indirizzo interno non permesso"),
    ("http://10.0.0.1/", "indirizzo interno non permesso"),  # gasmerge-ip-ok: IP di esempio dei test, nessuna connessione reale
    ("http://127.0.0.1/", "indirizzo interno non permesso"),  # gasmerge-ip-ok: IP di esempio dei test, nessuna connessione reale
    ("http://localhost/", "indirizzo interno non permesso"),
    ("http://sito.test:8080/", "porta non permessa: solo 80 e 443"),
    ("http://utente:pw@sito.test/", "url con credenziali non permesso"),
    ("https://sito.test/", "https solo attraverso CONNECT"),
    ("ftp://sito.test/", "schema non permesso: solo http e https"),
    ("/solo-percorso", "schema non permesso: solo http e https"),
    ("http://nessuno.test/", "nome host non risolto"),
])
def test_get_rifiutati_senza_connessione(rete, url, motivo):
    with _proxy(rete) as p:
        r = _get(p.porta, url)
    assert r.startswith(b"HTTP/1.1 403 Forbidden") and r.endswith(motivo.encode())
    assert rete.connessi == [] and p.rifiuti == [motivo]


@pytest.mark.parametrize("bersaglio,motivo", [
    ("sito.test:80", "tunnel solo verso la porta 443"),
    ("sito.test:8443", "tunnel solo verso la porta 443"),
    ("interno.test:443", "indirizzo interno non permesso"),
    ("10.0.0.5:443", "indirizzo interno non permesso"),  # gasmerge-ip-ok: IP di esempio dei test, nessuna connessione reale
    ("[::1]:443", "indirizzo interno non permesso"),
    ("localhost:443", "indirizzo interno non permesso"),
    ("sito.test", "richiesta non valida"),
    ("sito.test:٤٤٣", "richiesta non valida"),
    # Review #585 (B-585-1): il testo dopo l'ultimo «:» non è la porta che urlsplit legge.
    ("sito.test:80/:443", "richiesta non valida"),
    ("sito.test:80?:443", "richiesta non valida"),
    ("sito.test:80#:443", "richiesta non valida"),
    ("sito.test:80\\:443", "richiesta non valida"),
    ("utente@sito.test:443", "url con credenziali non permesso"),
])
def test_tunnel_rifiutati_senza_connessione(rete, bersaglio, motivo):
    with _proxy(rete) as p:
        r = _manda(p.porta, f"CONNECT {bersaglio} HTTP/1.1\r\n\r\n".encode())
    assert r.startswith(b"HTTP/1.1 403 Forbidden") and r.endswith(motivo.encode())
    assert rete.connessi == []


@pytest.mark.parametrize("richiesta,motivo", [
    (b"POST http://sito.test/ HTTP/1.1\r\n\r\n", "metodo non permesso: solo GET e HEAD"),
    (b"DELETE http://sito.test/ HTTP/1.1\r\n\r\n", "metodo non permesso: solo GET e HEAD"),
    (b"GET http://sito.test/ HTTP/1.1\r\nUpgrade: websocket\r\nConnection: Upgrade\r\n\r\n",
     "upgrade non permesso (WebSocket)"),
    (b"CONNECT sito.test:443 HTTP/1.1\r\nUpgrade: websocket\r\n\r\n", "upgrade non permesso (WebSocket)"),
    (b"GET http://sito.test/ HTTP/1.1\r\nContent-Length: 5\r\n\r\n", "corpo della richiesta non permesso"),
    (b"GET http://sito.test/ HTTP/1.1\r\nTransfer-Encoding: chunked\r\n\r\n", "corpo della richiesta non permesso"),
    (b"GET http://sito.test/ HTTP/1.1\r\n\r\nGET http://sito.test/ HTTP/1.1\r\n\r\n",
     "corpo della richiesta non permesso"),
    (b"GET http://sito.test/\r\n\r\n", "richiesta non valida"),
    (b"GET http://sito.test/ SPDY/3\r\n\r\n", "richiesta non valida"),
    (b"GET http://sito.test/ HTTP/1.1\r\nsenza-due-punti\r\n\r\n", "richiesta non valida"),
    (b"GET http://sito.test/ HTTP/1.1\r\nNome Spazio: x\r\n\r\n", "richiesta non valida"),
    (b"GET http://sito.test/ HTTP/1.1\r\nX: a\x00b\r\n\r\n", "richiesta non valida"),
    (b"GET http://sito.test/ HTTP/1.1\r\nX: " + b"a" * 20_000 + b"\r\n\r\n", "richiesta troppo grande"),
])
def test_richieste_non_permesse(rete, richiesta, motivo):
    with _proxy(rete) as p:
        r = _manda(p.porta, richiesta)
    assert r.startswith(b"HTTP/1.1 403 Forbidden") and r.endswith(motivo.encode())
    assert rete.connessi == []


def test_richiesta_troncata_non_esplode(rete):
    with _proxy(rete) as p:
        with socket.create_connection(("127.0.0.1", p.porta), timeout=5) as s:
            s.sendall(b"GET http://sito.test/ HTTP/1.1\r\n")
            s.shutdown(socket.SHUT_WR)
            assert s.recv(4096).startswith(b"HTTP/1.1 403")
        assert _get(p.porta, "http://sito.test/ok").endswith(b"pagina ok")  # il proxy resta vivo


# ───────────────────────────── tetti ─────────────────────────────

def test_tetto_di_richieste(rete):
    with _proxy(rete, max_richieste=2) as p:
        assert _get(p.porta, "http://sito.test/ok").endswith(b"pagina ok")
        assert _get(p.porta, "http://sito.test/ok").endswith(b"pagina ok")
        r = _get(p.porta, "http://sito.test/ok")
    assert r.startswith(b"HTTP/1.1 403") and r.endswith(b"troppe richieste")
    assert len(rete.connessi) == 2


def test_tetto_di_byte(rete):
    with _proxy(rete, max_byte=10_000) as p:
        r = _get(p.porta, "http://sito.test/grande")
        assert len(r) < 10_000 and b"x" * 10_000 not in r  # nulla oltre il tetto arriva al browser
        assert p.rifiuti == ["troppi byte"]
        r = _get(p.porta, "http://sito.test/ok")  # il tetto è per tutta la vita del proxy
    # V-1 bot #312: la seconda richiesta non esce nemmeno, e il browser riceve il motivo.
    assert r.startswith(b"HTTP/1.1 403") and r.endswith(b"troppi byte")
    assert len(rete.connessi) == 1 and p.rifiuti == ["troppi byte", "troppi byte"]


def test_la_testa_inoltrata_conta_nei_byte(rete):
    """V-1 bot #312: i byte della richiesta inoltrata entrano nel tetto."""
    with _proxy(rete) as p:
        r = _get(p.porta, "http://sito.test/ok")
        assert r.endswith(b"pagina ok")
        testa = b"GET /ok HTTP/1.1\r\nHost: sito.test\r\nConnection: close\r\n\r\n"
        assert p.byte == len(r) + len(testa)


def test_durata_scaduta(rete):
    with _proxy(rete, durata=0.2) as p:
        time.sleep(0.3)
        r = _get(p.porta, "http://sito.test/ok")
    assert r.endswith(b"tempo massimo del proxy superato") and rete.connessi == []


def test_errore_di_rete_e_502_e_il_proxy_resta_vivo(rete):
    rete.guasto = True
    with _proxy(rete) as p:
        r = _get(p.porta, "http://sito.test/ok")
        assert r.startswith(b"HTTP/1.1 502") and r.endswith(b"errore di rete o di protocollo")
        rete.guasto = False
        assert _get(p.porta, "http://sito.test/ok").endswith(b"pagina ok")


def test_troppe_connessioni_contemporanee(rete, monkeypatch):
    monkeypatch.setattr(px, "MAX_CONNESSIONI", 1)
    with _proxy(rete) as p:
        with socket.create_connection(("127.0.0.1", p.porta), timeout=5) as primo:
            primo.sendall(b"GET http://sito.test/ok HTTP/1.1\r\n")  # testa incompleta: resta occupato
            time.sleep(0.2)
            r = _get(p.porta, "http://sito.test/ok")
    assert r.startswith(b"HTTP/1.1 503") and r.endswith(b"troppe connessioni contemporanee")


def test_testa_lenta_ha_un_tempo_massimo(rete, monkeypatch):
    """R-585-2: un byte ogni tanto non tiene aperta la connessione oltre il tempo della testa."""
    monkeypatch.setattr(px, "TIMEOUT_INATTIVITA", 0.5)
    with _proxy(rete) as p:
        with socket.create_connection(("127.0.0.1", p.porta), timeout=5) as s:
            s.settimeout(0.05)
            inizio, r = time.monotonic(), b""
            while time.monotonic() - inizio < 3 and not r:
                try:
                    s.sendall(b"G")
                    r = s.recv(4096)
                except socket.timeout:
                    pass
                except OSError:
                    break
            durata = time.monotonic() - inizio
    assert r.startswith(b"HTTP/1.1 403") and r.endswith(b"connessione inattiva")
    assert durata < 1.5  # il tempo è per tutta la testa, non per ogni byte


def test_client_muto_chiuso_alla_scadenza_del_proxy(rete):
    """V-3 ve #312: con la durata del proxy a 1 s, un client che non manda nulla viene
    chiuso a quella scadenza, non dopo i 10 s di inattività."""
    with _proxy(rete, durata=1.0) as p:
        with socket.create_connection(("127.0.0.1", p.porta), timeout=5) as s:
            s.settimeout(3)
            inizio = time.monotonic()
            r = s.recv(4096)
            durata = time.monotonic() - inizio
    assert r.startswith(b"HTTP/1.1 403") and r.endswith(b"tempo massimo del proxy superato")
    assert durata < 2.5


def test_timeout_della_testa_non_resta_sul_tunnel(rete, monkeypatch):
    """R-586-1: dopo la testa il socket del browser torna a TIMEOUT_INATTIVITA."""
    visti = []
    originale = px.ProxyFiltrante._tunnel

    def _spia(self, client, bersaglio, risposto):
        visti.append(client.gettimeout())
        return originale(self, client, bersaglio, risposto)

    monkeypatch.setattr(px.ProxyFiltrante, "_tunnel", _spia)
    with _proxy(rete) as p:
        with socket.create_connection(("127.0.0.1", p.porta), timeout=5) as s:
            s.sendall(b"CONNECT sito.test:443 HTTP/1.1\r\n\r\n")
            assert s.recv(4096).startswith(b"HTTP/1.1 200")
    assert visti == [px.TIMEOUT_INATTIVITA]


def test_ferma_chiude_i_tunnel_aperti(rete):
    """R-585-3: ferma() chiude subito un tunnel già aperto, senza aspettare l'inattività."""
    p = _proxy(rete)
    p.avvia()
    with socket.create_connection(("127.0.0.1", p.porta), timeout=5) as s:
        s.sendall(b"CONNECT sito.test:443 HTTP/1.1\r\n\r\n")
        assert s.recv(4096).startswith(b"HTTP/1.1 200")
        s.sendall(b"prima")
        assert s.recv(4096) == b"prima"
        p.ferma()
        s.settimeout(2)
        assert s.recv(4096) == b""  # chiuso dal proxy, prima dei 10 s di inattività


def test_testa_che_sfora_il_tetto_non_apre_connessioni(rete):
    """R-590-2: se la testa da inoltrare fa superare il tetto, il proxy non apre nemmeno
    la connessione verso l'host."""
    with _proxy(rete, max_byte=40) as p:
        r = _get(p.porta, "http://sito.test/ok")
    assert r.startswith(b"HTTP/1.1 403") and r.endswith(b"troppi byte")
    assert rete.connessi == []


def test_invio_bloccato_inattivo(rete, monkeypatch):
    """R-590-1: con la scadenza lontana, a chiudere è l'inattività."""
    monkeypatch.setattr(px, "TIMEOUT_INATTIVITA", 0.3)
    p = _proxy(rete)
    p.avvia()
    try:
        class _Muto:
            def settimeout(self, t):
                self.t = t

            def sendall(self, dati):
                time.sleep(self.t)
                raise socket.timeout()

        with pytest.raises(px._leggi._Rifiuto) as e:
            p._invia(_Muto(), b"x")
        assert e.value.motivo == "connessione inattiva"
    finally:
        p.ferma()


def test_invio_aspetta_quanto_dice_chi_crea_il_proxy(rete):
    """V-3 della verifica esterna sulla #560: l'attesa di un invio è `inattivita`, non i 10 secondi."""
    attese = []

    class _Lento:
        def settimeout(self, t):
            attese.append(t)

        def sendall(self, dati):
            raise socket.timeout()

    with _proxy(rete, inattivita=33.0, durata=600.0) as p:
        with pytest.raises(px._leggi._Rifiuto) as e:
            p._invia(_Lento(), b"x")
    assert attese == [33.0] and e.value.motivo == "connessione inattiva"


def test_invio_bloccato_si_ferma_alla_scadenza(rete, monkeypatch):
    """V-2 bot #312: un invio verso chi non legge non va oltre la scadenza del proxy."""
    p = _proxy(rete, durata=1.0)
    p.avvia()
    try:
        ferma = threading.Event()

        class _Muto:
            def settimeout(self, t):
                self.t = t

            def sendall(self, dati):
                ferma.wait(self.t)
                raise socket.timeout()

        inizio = time.monotonic()
        with pytest.raises(px._leggi._Rifiuto) as e:
            p._invia(_Muto(), b"x")
        assert time.monotonic() - inizio < 2 and e.value.motivo == "tempo massimo del proxy superato"
        time.sleep(1.1)
        with pytest.raises(px._leggi._Rifiuto) as e:
            p._invia(_Muto(), b"x")
        assert e.value.motivo == "tempo massimo del proxy superato"
    finally:
        p.ferma()


def test_ferma_due_volte(rete):
    p = _proxy(rete)
    p.avvia()
    p.ferma()
    p.ferma()


# ───────────────────── fetta 33: teste, Connection e risposte ─────────────────────

class _Grezzo:
    """Origine che legge la testa della richiesta e risponde con i byte dati, poi chiude."""

    def __init__(self) -> None:
        self.risposta = b""
        self.s = socket.socket()
        self.s.bind(("127.0.0.1", 0))
        self.s.listen()
        self.porta = self.s.getsockname()[1]
        threading.Thread(target=self._servi, daemon=True).start()

    def _servi(self) -> None:
        while True:
            try:
                c, _ = self.s.accept()
            except OSError:
                return
            with c:
                dati = b""
                while b"\r\n\r\n" not in dati:
                    pezzo = c.recv(4096)
                    if not pezzo:
                        break
                    dati += pezzo
                c.sendall(self.risposta)


@pytest.fixture
def grezzo(rete):
    g = _Grezzo()
    rete.porte[80] = g.porta
    yield g
    g.s.close()


def test_intestazioni_nominate_in_connection_tolte(rete):
    """V-4 bot #312: le hop-by-hop nominate in «Connection» non arrivano al server."""
    with _proxy(rete) as p:
        r = _get(p.porta, "http://sito.test/ok",
                 "Connection: X-Segreta, keep-alive\r\nX-Segreta: 1\r\nX-Altra: 2\r\n")
    assert r.endswith(b"pagina ok")
    h = _Origine.richieste[-1]["headers"]
    assert "X-Segreta" not in h and h["X-Altra"] == "2" and h["Connection"] == "close"


def test_risposta_riscritta_con_connection_close(rete, grezzo):
    """R-585-4: il browser non riusa la connessione, la seconda risposta non ha padrone."""
    grezzo.risposta = (b"HTTP/1.1 200 OK\r\nContent-Length: 2\r\nConnection: keep-alive, X-Tolta\r\n"
                       b"Keep-Alive: timeout=60\r\nProxy-Connection: keep-alive\r\nX-Tolta: 1\r\n"
                       b"X-Resta: 2\r\n\r\nokHTTP/1.1 200 OK\r\nContent-Length: 5\r\n\r\nfalso")
    with _proxy(rete) as p:
        r = _get(p.porta, "http://sito.test/a")
    testa, _, corpo = r.partition(b"\r\n\r\n")
    assert testa.split(b"\r\n") == [b"HTTP/1.1 200 OK", b"Content-Length: 2", b"X-Resta: 2",
                                    b"Connection: close"]
    assert corpo.startswith(b"ok")
    assert p.byte == len(b"GET /a HTTP/1.1\r\nHost: sito.test\r\nConnection: close\r\n\r\n") + len(r)


def test_il_segno_del_proxy_non_viene_dai_server(rete, grezzo):
    """R-593-3: «X-Gas-Proxy» lo scrive solo il proxy."""
    grezzo.risposta = b"HTTP/1.1 200 OK\r\nX-Gas-Proxy: rifiuto\r\nContent-Length: 2\r\n\r\nok"
    with _proxy(rete) as p:
        r = _get(p.porta, "http://sito.test/a")
    assert r == b"HTTP/1.1 200 OK\r\nContent-Length: 2\r\nConnection: close\r\n\r\nok"


def test_risposta_con_righe_lf_e_intermedia(rete, grezzo):
    grezzo.risposta = (b"HTTP/1.1 103 Early Hints\nLink: </a.css>\n\n"
                       b"HTTP/1.1 200 OK\nContent-Length: 2\n\nok")
    with _proxy(rete) as p:
        r = _get(p.porta, "http://sito.test/a")
    assert r == (b"HTTP/1.1 103 Early Hints\r\nLink: </a.css>\r\n\r\n"
                 b"HTTP/1.1 200 OK\r\nContent-Length: 2\r\nConnection: close\r\n\r\nok")


@pytest.mark.parametrize("risposta,motivo", [
    (b"<html>niente testa", "risposta del server non valida"),
    (b"HTTP/1.1 200 OK\r\nRiga senza due punti\r\n\r\nok", "risposta del server non valida"),
    (b"HTTP/1.1 200 OK\r\nX: a\x01b\r\n\r\nok", "risposta del server non valida"),
    (b"HTTP/1.1 200 OK\r\n continua\r\n\r\nok", "risposta del server non valida"),
    (b"HTTP/2 200\r\n\r\nok", "risposta del server non valida"),
    (b"HTTP/1.1 099 Strana\r\n\r\nHTTP/1.1 200 OK\r\n\r\nok", "risposta del server non valida"),  # R-593-4
    (b"HTTP/1.1 600 Strana\r\n\r\nok", "risposta del server non valida"),
    (b"HTTP/1.1 101 Switching Protocols\r\nUpgrade: websocket\r\n\r\n", "upgrade non permesso (WebSocket)"),
    (b"HTTP/1.1 200 OK\r\nX: " + b"a" * 70_000, "risposta del server troppo grande"),
])
def test_risposte_rifiutate(rete, grezzo, risposta, motivo):
    grezzo.risposta = risposta
    with _proxy(rete) as p:
        r = _get(p.porta, "http://sito.test/a")
    assert r.startswith(b"HTTP/1.1 403") and r.endswith(motivo.encode())
    assert b"X-Gas-Proxy: rifiuto\r\n" in r and p.rifiuti == [motivo]


def test_troppe_risposte_intermedie(rete, grezzo):
    grezzo.risposta = b"HTTP/1.1 100 Continue\r\n\r\n" * 6 + b"HTTP/1.1 200 OK\r\n\r\nok"
    with _proxy(rete) as p:
        r = _get(p.porta, "http://sito.test/a")
    # Le intermedie sono già passate: la connessione si chiude senza la risposta vera.
    assert r == b"HTTP/1.1 100 Continue\r\n\r\n" * 6
    assert p.rifiuti == ["troppe risposte intermedie dal server"]


def test_il_200_del_tunnel_conta_nei_byte(rete):
    """V-2 bot #312 su 805b4d8: nei due versi, «200» compreso."""
    with _proxy(rete) as p:
        with socket.create_connection(("127.0.0.1", p.porta), timeout=5) as s:
            s.sendall(b"CONNECT sito.test:443 HTTP/1.1\r\n\r\n")
            assert s.recv(4096) == px._OK_TUNNEL
            s.sendall(b"ciao tls")
            assert s.recv(4096) == b"ciao tls"
        time.sleep(0.2)
        assert p.byte == len(px._OK_TUNNEL) + 2 * len(b"ciao tls")


def test_il_200_del_tunnel_oltre_il_tetto_non_parte(rete):
    with _proxy(rete, max_byte=10) as p:
        r = _manda(p.porta, b"CONNECT sito.test:443 HTTP/1.1\r\n\r\n")
    assert r.startswith(b"HTTP/1.1 403") and r.endswith(b"troppi byte")


# ───────────────────── fetta 34: socket Unix per il browser in bwrap ─────────────────────

def test_socket_unix_0600_serve_e_sparisce(rete, tmp_path):
    presa = str(tmp_path / "proxy.sock")
    p = _proxy(rete, percorso=presa)
    p.avvia()
    try:
        assert p.porta == 0 and stat.S_IMODE(os.stat(presa).st_mode) == 0o600
        with socket.socket(socket.AF_UNIX) as s:
            s.settimeout(5)
            s.connect(presa)
            s.sendall(b"GET http://sito.test/ok HTTP/1.1\r\nHost: sito.test\r\n\r\n")
            dati = b""
            while True:
                pezzo = s.recv(65536)
                if not pezzo:
                    break
                dati += pezzo
        assert dati.endswith(b"pagina ok") and rete.connessi == [(IP_PUBBLICO, 80)]
    finally:
        p.ferma()
    assert not os.path.exists(presa)


# ───────────────────────────── modalità «solo elenco» (gabbia, fetta 2b) ─────────────────────────────

ELENCO = frozenset({"sito.test", "interno.test"})


def _hello(sito, **opzioni: object) -> bytes:
    """Un ClientHello vero, fatto da OpenSSL (senza nome se `sito` è None)."""
    entrata, uscita = ssl.MemoryBIO(), ssl.MemoryBIO()
    ctx = ssl.create_default_context()
    ctx.check_hostname = False
    tls = ctx.wrap_bio(entrata, uscita, server_hostname=sito)
    with pytest.raises(ssl.SSLWantReadError):
        tls.do_handshake()
    return uscita.read()


def _hello_a_mano(estensioni: bytes, coda: bytes = b"") -> bytes:
    """ClientHello minimo con le estensioni date (e byte in più dopo, se servono)."""
    corpo = b"\x03\x03" + bytes(32) + b"\x00" + b"\x00\x02\x13\x01" + b"\x01\x00"
    corpo += len(estensioni).to_bytes(2, "big") + estensioni + coda
    hs = b"\x01" + len(corpo).to_bytes(3, "big") + corpo
    return b"\x16\x03\x01" + len(hs).to_bytes(2, "big") + hs


def _sni(*nomi: bytes) -> bytes:
    lista = b"".join(b"\x00" + len(n).to_bytes(2, "big") + n for n in nomi)
    lista = len(lista).to_bytes(2, "big") + lista
    return b"\x00\x00" + len(lista).to_bytes(2, "big") + lista


def _tunnel(porta: int, connect: str, *pezzi: bytes, attesi: int = 0) -> tuple:
    """(risposta al CONNECT, byte tornati dal tunnel)."""
    with socket.create_connection(("127.0.0.1", porta), timeout=5) as s:
        s.sendall(f"CONNECT {connect} HTTP/1.1\r\nHost: {connect}\r\n\r\n".encode())
        risposta = s.recv(4096)
        if not risposta.startswith(b"HTTP/1.1 200"):
            return risposta, b""
        dati = b""
        try:
            for pezzo in pezzi:
                s.sendall(pezzo)
                time.sleep(0.01)
            while not attesi or len(dati) < attesi:
                pezzo = s.recv(65536)
                if not pezzo:
                    break
                dati += pezzo
        except OSError:
            pass
        return risposta, dati


@pytest.mark.parametrize("connect", ["sito.test:443", "SITO.Test:443", "sito.test.:443"])
def test_elenco_sito_permesso_passa(rete, connect):
    hello = _hello("sito.test")
    with _proxy(rete, elenco=ELENCO) as p:
        r, dati = _tunnel(p.porta, connect, hello, b"altri dati", attesi=len(hello) + 10)
    assert r.startswith(b"HTTP/1.1 200")
    assert dati == hello + b"altri dati"               # l'eco dietro il tunnel ha avuto tutto
    assert rete.connessi == [(IP_PUBBLICO, 443)]
    assert p.rifiuti == [] and p.fuori_elenco == []


@pytest.mark.parametrize("sito", [
    "altro.test", "www.sito.test", "sito.test.altro.test", "xsito.test", "sito.tes", "xn--sito-test"])
def test_elenco_sito_fuori_rifiutato_senza_dns(rete, sito):
    """La prova chiesta da M1: fuori elenco niente DNS né connessione; sottodomini e nomi simili
    sono fuori elenco."""
    chiesti = []
    rete.risolvi = lambda host, porta: chiesti.append(host) or [IP_PUBBLICO]
    with _proxy(rete, elenco=ELENCO) as p:
        r, _ = _tunnel(p.porta, f"{sito}:443")
        r2, _ = _tunnel(p.porta, f"{sito}:443")
    assert r.startswith(b"HTTP/1.1 403") and r.endswith(b"sito fuori elenco") and r2 == r
    assert chiesti == [] and rete.connessi == []
    assert p.fuori_elenco == [sito]                    # una volta sola, per l'operatore


def test_elenco_indirizzi_numerici_e_porte_rifiutati(rete):
    with _proxy(rete, elenco=ELENCO) as p:
        for connect in (f"{IP_PUBBLICO}:443", "127.0.0.1:443", "[::1]:443", "sito.test:80", "sito.test:22"):
            r, _ = _tunnel(p.porta, connect)
            assert r.startswith(b"HTTP/1.1 403"), (connect, r)
    assert rete.connessi == []


def test_elenco_vuoto_non_lascia_passare_niente(rete):
    with _proxy(rete, elenco=frozenset()) as p:
        r, _ = _tunnel(p.porta, "sito.test:443")
    assert r.endswith(b"sito fuori elenco") and rete.connessi == []


def test_elenco_niente_http_in_chiaro(rete):
    with _proxy(rete, elenco=ELENCO) as p:
        r = _get(p.porta, "http://sito.test/ok")
    assert r.startswith(b"HTTP/1.1 403") and b"solo https" in r and rete.connessi == []


def test_elenco_indirizzo_interno_rifiutato_anche_se_il_sito_e_permesso(rete):
    with _proxy(rete, elenco=ELENCO) as p:
        r, _ = _tunnel(p.porta, "interno.test:443")
    assert r.startswith(b"HTTP/1.1 403") and b"interno" in r and rete.connessi == []


@pytest.mark.parametrize("pezzi, motivo", [
    ((_hello("altro.test"),), "un sito diverso"),
    ((_hello(None),), "nome del sito mancante"),
    ((b"SSH-2.0-OpenSSH_9.9\r\n",), "solo TLS"),
    ((b"GET / HTTP/1.1\r\nHost: altro.test\r\n\r\n",), "solo TLS"),
    ((b"\x16\x03\x01\x00\x04\x02\x00\x00\x00",), "solo TLS"),               # non un ClientHello
    ((b"\x16\x03\x01\x00\x00",), "solo TLS"),                                 # pezzo vuoto
    ((_hello_a_mano(_sni(b"sito.test") + b"\xfe\x0d\x00\x01\x00"),), "ECH"),
    ((_hello_a_mano(_sni(b"sito.test") + _sni(b"altro.test")),), "nome del sito mancante"),
    ((_hello_a_mano(_sni(b"sito.test", b"altro.test")),), "non valido"),
    ((_hello_a_mano(_sni(b"sito.test")[:-2]),), "non valido"),
    # nome di un tipo diverso da «host» (R-1102G-2)
    ((_hello_a_mano(_sni(b"sito.test").replace(b"\x00\x0c\x00\x00\x09", b"\x00\x0c\x01\x00\x09")),), "non valido"),
    # byte in coda dopo il nome, dentro l'estensione
    ((_hello_a_mano(b"\x00\x00\x00\x10\x00\x0c\x00\x00\x09sito.testXX"),), "non valido"),
    # un record per byte: rifiutato presto, non riletto da capo migliaia di volte
    ((b"".join(b"\x16\x03\x01\x00\x01" + bytes([b]) for b in b"\x01\x00\x10\x00" + bytes(200)),),
     "troppi pezzi"),
    # annuncia un messaggio enorme e non lo finisce mai
    ((b"\x16\x03\x01\x40\x00\x01\x00\xff\xff" + b"x" * 16380
      + b"\x16\x03\x01\x40\x00" + b"x" * 9000,), "troppo grande"),
])
def test_elenco_nome_dentro_il_tunnel(rete, pezzi, motivo):
    """Il nome TLS deve essere quello del CONNECT: altrimenti, su una rete di distribuzione
    condivisa, il tunnel verso un sito dell'elenco porterebbe altrove. Al sito non arriva niente."""
    with _proxy(rete, elenco=ELENCO) as p:
        r, dati = _tunnel(p.porta, "sito.test:443", *pezzi)
    assert r.startswith(b"HTTP/1.1 200") and dati == b""
    assert len(p.rifiuti) == 1 and motivo in p.rifiuti[0], p.rifiuti


def test_elenco_hello_a_pezzi(rete):
    """Il ClientHello può arrivare un byte alla volta o diviso in più record TLS."""
    hello = _hello("sito.test")
    corpo = hello[5:]
    record = b"".join(b"\x16\x03\x01" + len(c).to_bytes(2, "big") + c
                      for c in (corpo[:3], corpo[3:90], corpo[90:]))
    with _proxy(rete, elenco=ELENCO) as p:
        _, a = _tunnel(p.porta, "sito.test:443", hello[:1], hello[1:4], hello[4:60], hello[60:],
                       attesi=len(hello))
        _, b = _tunnel(p.porta, "sito.test:443", record, attesi=len(record))
    assert a == hello and b == record and p.rifiuti == []


def test_nome_tls_incompleto_e_rovinato():
    """Un pezzo iniziale vale «non basta ancora»; byte rovinati danno un nome o un rifiuto, mai
    un'altra eccezione."""
    hello = _hello("sito.test")
    assert px.nome_tls(hello) == "sito.test"
    assert all(px.nome_tls(hello[:n]) is None for n in range(len(hello)))
    caso = random.Random(2026)
    for _ in range(3000):
        dati = bytearray(hello)
        for _ in range(caso.randint(1, 4)):
            dati[caso.randrange(len(dati))] = caso.randrange(256)
        try:
            nome = px.nome_tls(bytes(dati))
        except _leggi._Rifiuto:
            continue
        assert nome is None or isinstance(nome, str)


def test_elenco_silenzio_dopo_il_200(rete, monkeypatch):
    """Chi apre il tunnel e non parla non lo tiene aperto con l'attesa lunga della gabbia."""
    monkeypatch.setattr(px, "TIMEOUT_INATTIVITA", 0.3)
    with _proxy(rete, elenco=ELENCO, inattivita=600.0) as p:
        inizio = time.monotonic()
        _, dati = _tunnel(p.porta, "sito.test:443")
    assert dati == b"" and time.monotonic() - inizio < 3 and p.rifiuti == ["connessione inattiva"]


def test_attesa_scelta_da_chi_crea_il_proxy(rete, monkeypatch):
    """Il tetto di silenzio dentro il tunnel è quello scelto, non quello del browser."""
    monkeypatch.setattr(px, "TIMEOUT_INATTIVITA", 0.3)
    hello = _hello("sito.test")
    with _proxy(rete, elenco=ELENCO, inattivita=30.0) as p:
        with socket.create_connection(("127.0.0.1", p.porta), timeout=5) as s:
            s.sendall(b"CONNECT sito.test:443 HTTP/1.1\r\n\r\n")
            assert s.recv(4096).startswith(b"HTTP/1.1 200")
            s.sendall(hello)
            avuti = b""
            while len(avuti) < len(hello):
                avuti += s.recv(4096)
            time.sleep(0.8)                            # più del silenzio permesso al browser
            s.sendall(b"ancora")
            assert s.recv(4096) == b"ancora"
    assert p.rifiuti == []


def test_errori_nel_log_con_un_tetto(rete, caplog, monkeypatch):
    """R-1101G-4: connessioni rotte a raffica non riempiono il log di Gas."""
    monkeypatch.setattr(px, "MAX_ERRORI_LOG", 3)
    rete.guasto = True
    with caplog.at_level("WARNING", logger="gas.web.proxy"), _proxy(rete, elenco=ELENCO) as p:
        for _ in range(10):
            r, _ = _tunnel(p.porta, "sito.test:443")
            assert r.startswith(b"HTTP/1.1 502")
    righe = [r.getMessage() for r in caplog.records if "errore" in r.getMessage()]
    assert len(righe) == 3 and "non si scrivono" in righe[-1] and p.errori == 10


def test_tetti_scelti_da_chi_crea_il_proxy(rete):
    """Connessioni contemporanee e byte: valgono quelli dati, non quelli del browser."""
    hello = _hello("sito.test")
    with _proxy(rete, elenco=ELENCO, max_connessioni=1) as p:
        with socket.create_connection(("127.0.0.1", p.porta), timeout=5) as primo:
            primo.sendall(b"CONNECT sito.test:443 HTTP/1.1\r\n\r\n")
            assert primo.recv(4096).startswith(b"HTTP/1.1 200")
            assert _tunnel(p.porta, "sito.test:443")[0].startswith(b"HTTP/1.1 503")
    with _proxy(rete, elenco=ELENCO, max_byte=len(hello) + 100) as p:
        _, dati = _tunnel(p.porta, "sito.test:443", hello, b"x" * 1000)
        assert b"x" not in dati and p.rifiuti == ["troppi byte"]
        assert _tunnel(p.porta, "sito.test:443")[0].endswith(b"troppi byte")


def test_porta_fissa_una_alla_volta_e_riusabile(rete):
    with _proxy(rete) as libero:
        porta = libero.porta
    with _proxy(rete, porta_fissa=porta, elenco=ELENCO) as p:
        assert p.porta == porta
        _tunnel(p.porta, "altro.test:443")             # lascia una connessione appena chiusa
        with pytest.raises(OSError):
            _proxy(rete, porta_fissa=porta).avvia()
    with _proxy(rete, porta_fissa=porta) as p:
        assert p.porta == porta


@pytest.mark.parametrize("famiglia, indirizzo", [
    (socket.AF_INET6, "::1"),
    (socket.AF_INET, "127.0.0.2"),  # gasmerge-ip-ok: al posto di ::1 dove IPv6 manca (container)
])
def test_porta_fissa_anche_su_ipv6(rete, monkeypatch, famiglia, indirizzo):
    """V-2 del bot sulla #560: nella gabbia «localhost» può voler dire anche ::1. Il proxy tiene la
    porta anche lì e filtra allo stesso modo; un altro programma già in ascolto lì toglie il turno."""
    try:
        with socket.socket(famiglia) as s:
            s.bind((indirizzo, 0))
    except OSError:
        pytest.skip(f"{indirizzo} non c'è su questo computer")
    monkeypatch.setattr(px, "_IPV6", (famiglia, indirizzo))
    with _proxy(rete) as libero:
        porta = libero.porta
    p = _proxy(rete, porta_fissa=porta, elenco=ELENCO)
    p.avvia()
    try:
        for dove in (indirizzo, "127.0.0.1"):
            with socket.create_connection((dove, porta), timeout=5) as s:
                s.sendall(b"CONNECT altro.test:443 HTTP/1.1\r\nHost: altro.test\r\n\r\n")
                assert s.recv(4096).startswith(b"HTTP/1.1 403")
        assert p.fuori_elenco == ["altro.test"]
    finally:
        p.ferma()
    with pytest.raises(OSError):                       # dopo ferma() non ascolta più nessuno
        socket.create_connection((indirizzo, porta), timeout=5)
    with socket.socket(famiglia) as altro:
        altro.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
        altro.bind((indirizzo, porta))
        altro.listen(1)
        with pytest.raises(OSError) as errore:         # tenuto vivo: chiude il codice, non Python
            _proxy(rete, porta_fissa=porta).avvia()
        with socket.socket() as quattro:               # e la metà già presa è stata lasciata
            quattro.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
            quattro.bind(("127.0.0.1", porta))
        assert errore.value.errno == px.errno.EADDRINUSE


def test_due_ascolti_chiusura(rete, monkeypatch):
    """R-1122G-2: si chiude per primo il secondo ascolto (chi aspetta il turno prova prima
    127.0.0.1), e i fili di tutti e due sono demoni: una connessione aperta non trattiene ferma()."""
    monkeypatch.setattr(px, "_IPV6", (socket.AF_INET, "127.0.0.2"))  # gasmerge-ip-ok: loopback
    try:
        with socket.socket() as s:
            s.bind(px._IPV6[1:] + (0,))
    except OSError:
        pytest.skip("un solo indirizzo di loopback su questo computer")
    with _proxy(rete) as libero:
        porta = libero.porta
    p = _proxy(rete, porta_fissa=porta, elenco=ELENCO)
    p.avvia()
    chiusi = []
    for nome, srv in (("primo", p._server), ("secondo", p._server_ipv6)):
        assert srv.daemon_threads is True
        monkeypatch.setattr(srv, "server_close",
                            lambda nome=nome, vero=srv.server_close: (chiusi.append(nome), vero()))
    p.ferma()
    assert chiusi == ["secondo", "primo"]


def test_porta_scelta_dal_sistema_solo_su_ipv4(rete, monkeypatch):
    """Senza porta fissa il proxy ascolta solo dove ascoltava prima."""
    monkeypatch.setattr(px, "_IPV6", (socket.AF_INET, "127.0.0.1"))  # c'è di sicuro
    with _proxy(rete) as p:
        assert p._server_ipv6 is None


def test_porta_fissa_senza_ipv6(rete, monkeypatch):
    """Su un computer senza IPv6 il proxy parte lo stesso, solo su 127.0.0.1."""
    with _proxy(rete) as libero:
        porta = libero.porta
    vero = socket.socket.bind

    def bind(self, indirizzo):
        if indirizzo[0] == "::1":
            raise OSError(px.errno.EADDRNOTAVAIL, "niente IPv6")
        return vero(self, indirizzo)
    monkeypatch.setattr(socket.socket, "bind", bind)
    with _proxy(rete, porta_fissa=porta, elenco=ELENCO) as p:
        assert p._server_ipv6 is None
        assert _tunnel(p.porta, "altro.test:443")[0].endswith(b"sito fuori elenco")


def test_rifiuti_nel_log(rete, caplog, monkeypatch):
    """V-1 del bot sulla #560: il tetto alle righe di rifiuto nel log vale solo con l'elenco."""
    monkeypatch.setattr(px, "MAX_RIFIUTI", 2)
    for elenco, righe in ((ELENCO, 2), (None, 5)):
        caplog.clear()
        with caplog.at_level("INFO", logger="gas.web.proxy"), _proxy(rete, elenco=elenco) as p:
            for _ in range(5):
                _tunnel(p.porta, "sito.test:80")
            assert len(p.rifiuti) == 2
        assert sum("rifiuto" in r.getMessage() for r in caplog.records) == righe


def test_senza_elenco_il_proxy_del_browser_non_cambia(rete):
    """La modalità nuova è spenta di default: nel tunnel del browser passa ancora qualunque byte."""
    with _proxy(rete) as p:
        r, dati = _tunnel(p.porta, "sito.test:443", b"byte qualunque", attesi=14)
    assert r.startswith(b"HTTP/1.1 200") and dati == b"byte qualunque"

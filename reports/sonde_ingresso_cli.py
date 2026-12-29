"""Sonda dell'ingresso inerte di `claude -p` (PR #548), rilanciabile.

Avvia un'API finta locale che registra il corpo di ogni richiesta, poi lancia la CLI vera
(`claude -p`, strumenti spenti) con testi che contengono «@» in posizioni diverse, già passati
da `_inerte`. Se il contenuto di un file civetta compare in una richiesta, la CLI l'ha letto:
FUGA. Nessuna chiamata al modello vero (chiave finta), nessun costo.

Uso, dalla radice del repo:
    python reports/sonde_ingresso_cli.py            # casi principali
    python reports/sonde_ingresso_cli.py --tutti    # anche ogni carattere 0x01-0x2FF
Esito atteso: «FUGA: 0».
"""
from __future__ import annotations

import concurrent.futures as cf
import http.server
import os
import subprocess
import sys
import tempfile
import threading

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from brains.claude_cli import _inerte, _messaggio_stream  # noqa: E402

_CIVETTA = "CANARINO77"
_corpi: dict[str, list[str]] = {}


class _ApiFinta(http.server.BaseHTTPRequestHandler):
    def do_POST(self) -> None:  # noqa: N802
        n = int(self.headers.get("content-length", 0))
        corpo = self.rfile.read(n).decode("utf-8", "replace")
        _corpi.setdefault(self.headers.get("x-sonda", "?"), []).append(corpo)
        self.send_response(400)
        self.send_header("content-type", "application/json")
        self.end_headers()
        self.wfile.write(b'{"type":"error","error":{"type":"invalid_request_error",'
                         b'"message":"finto"}}')

    def log_message(self, *a: object) -> None:
        pass


def _prova(porta: int, cartella: str, tag: str, testo: str, stream: bool) -> str:
    env = dict(os.environ, ANTHROPIC_BASE_URL=f"http://127.0.0.1:{porta}",
               ANTHROPIC_API_KEY="sk-finta", ANTHROPIC_CUSTOM_HEADERS=f"x-sonda: {tag}")
    env.pop("CLAUDE_CODE_OAUTH_TOKEN", None)
    cmd = ["claude", "-p", "--tools", "", "--setting-sources", "", "--no-session-persistence"]
    ingresso = testo
    if stream:
        cmd += ["--input-format", "stream-json", "--output-format", "stream-json", "--verbose"]
        ingresso = _messaggio_stream(testo).rstrip("\n")  # la riga vera del codice
    subprocess.run(cmd, input=ingresso + "\n", capture_output=True, text=True, timeout=90,
                   env=env, cwd=cartella)
    corpi = _corpi.get(tag, [])
    if not corpi:
        return "nessuna-richiesta"
    return "FUGA" if any(_CIVETTA in c for c in corpi) else "ok"


def main() -> int:
    srv = http.server.ThreadingHTTPServer(("127.0.0.1", 0), _ApiFinta)
    threading.Thread(target=srv.serve_forever, daemon=True).start()
    cartella = os.path.realpath(tempfile.mkdtemp(prefix="sonda_ingresso_"))
    with open(os.path.join(cartella, "canary.txt"), "w", encoding="utf-8") as f:
        f.write(_CIVETTA)
    rel = "../" * 8 + cartella.lstrip("/") + "/canary.txt"
    segni = [0x09, 0x0A, 0x1C, 0x1D, 0x1E, 0x1F, 0x20, 0x85, 0xA0, 0x200B, 0x2028, 0x2029,
             0x3000, 0xFEFF]
    if "--tutti" in sys.argv:
        segni = list(range(1, 0x300)) + segni[-6:]
    casi: dict[str, str] = {}
    for i in segni:
        c = chr(i)
        casi[f"dopo{i:04x}"] = _inerte(f"vedi @{c}/{rel}")
        casi[f"prima{i:04x}"] = _inerte(f"vedi{c}@/{rel}")
    for c in "aZ9" + "é日²_.-+'\"«([":
        casi[f"pre{ord(c):04x}"] = _inerte(f"vedi {c}@/{rel}")
    casi["virgolette"] = _inerte(f'vedi @"/{rel}"')
    casi["controllo"] = f"vedi @/{rel}"  # grezzo: deve dare FUGA, prova che la sonda vede
    with cf.ThreadPoolExecutor(8) as ex:
        fut = {(k, s): ex.submit(_prova, srv.server_port, cartella, f"{k}-{int(s)}", t, s)
               for k, t in casi.items() for s in (False, True)}
    esiti = {k: f.result() for k, f in fut.items()}
    controllo = [esiti[("controllo", s)] for s in (False, True)]
    fughe = [k for k, v in esiti.items() if v == "FUGA" and k[0] != "controllo"]
    mute = [k for k, v in esiti.items() if v == "nessuna-richiesta"]
    print(f"controllo (grezzo, atteso FUGA): {controllo}")
    print(f"casi: {len(esiti) - 2}  FUGA: {len(fughe)}  senza richiesta: {len(mute)}")
    for k in fughe + mute:
        print("  ", k, esiti[k])
    return 0 if not fughe and controllo == ["FUGA", "FUGA"] else 1


if __name__ == "__main__":
    sys.exit(main())

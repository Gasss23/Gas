"""La PR di Gas (fetta 5, modules/gabbia/proposta.py).

Veri: git, il repo di partenza, il fork (un repo nudo locale), il diff. Finta: l'API di GitHub."""
from __future__ import annotations

import base64
import hashlib
import io
import json
import multiprocessing
import os
import re
import subprocess
import sys
import time
from pathlib import Path
from types import SimpleNamespace

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import modules.gabbia.lavoro as lavoro  # noqa: E402
import modules.gabbia.proposta as proposta  # noqa: E402

ID = "g-0123456789abcdef"
TOKEN = "ghp_" + "a1B2" * 9
CLAUDE = "sk-ant-oat01-" + "zY9x" * 20
ATTRIBUTI = "* !diff !text !eol !crlf !ident !filter !working-tree-encoding\n"      # quelli della raccolta
VUOTO = {**os.environ, "GIT_CONFIG_GLOBAL": "/dev/null", "GIT_CONFIG_NOSYSTEM": "1"}


def _git(dove, *a, ingresso=None) -> bytes:
    return subprocess.run(["git", "-C", str(dove), "-c", "user.name=x", "-c", "user.email=x@x", *a], check=True,
                          capture_output=True, input=ingresso, env=VUOTO).stdout


@pytest.fixture
def gh(tmp_path, monkeypatch):
    """Un ~/Gas con due file, il fork di Gas e GitHub che risponde come ci si aspetta."""
    root = tmp_path / "Gas"
    root.mkdir()
    _git(root, "init", "-q", "-b", "main")
    (root / "tests").mkdir()
    (root / "tests" / "a.py").write_text("uno\n", encoding="utf-8")
    (root / ".gitattributes").write_text("*.py -diff filter=male\n", encoding="utf-8")
    _git(root, "add", "-A")
    _git(root, "commit", "-qm", "base")
    commit = _git(root, "rev-parse", "HEAD").decode().strip()
    fork = tmp_path / "gas-robot" / "Gas.git"
    subprocess.run(["git", "init", "-q", "--bare", str(fork)], check=True, env=VUOTO)
    token, claude = tmp_path / "gh_token", tmp_path / "claude_token"
    for f, testo in ((token, TOKEN), (claude, CLAUDE)):
        f.write_text(testo + "\n", encoding="utf-8")
        f.chmod(0o600)
    risposte = {
        ("GET", "/user"): (200, {"login": "gas-robot"}, {"x-oauth-scopes": "public_repo"}),
        ("GET", "/repos/Gasss23/Gas"): (200, {"permissions": {
            "admin": False, "maintain": False, "push": False, "triage": False, "pull": True}}, {}),
        ("GET", "/repos/gas-robot/Gas"): (200, {"parent": {"full_name": "Gasss23/Gas"}}, {}),
        ("GET", f"/repos/Gasss23/Gas/compare/{commit}...main?per_page=1"): (200, {"status": "ahead"}, {}),
        ("POST", "/repos/Gasss23/Gas/pulls"): (201, {"number": 77}, {}),
    }
    chiamate, impronta = [], {}

    def http(metodo, percorso, tk, corpo=None):
        chiamate.append((metodo, percorso, tk, corpo))
        return risposte.get((metodo, percorso), (404, None, {}))
    monkeypatch.setattr(proposta, "_http", http)
    monkeypatch.setattr(proposta, "GITHUB", str(tmp_path))

    def salva(cambia, incompleto=False, esclusi=0):
        """Il diff com'è raccolto dalla gabbia (stesse opzioni e attributi), e la sua scheda."""
        copia = tmp_path / "copia"
        subprocess.run(["rm", "-rf", str(copia)], check=True)
        _git(tmp_path, "clone", "-q", str(root), str(copia))
        cambia(copia)
        (copia / ".git" / "info" / "attributes").write_text(ATTRIBUTI, encoding="utf-8")
        _git(copia, "add", "-A")
        diff = _git(copia, *lavoro.DIFF, "--cached", "--binary", commit, "--")
        (root / lavoro.CARTELLA).mkdir(exist_ok=True)
        for f in (root / lavoro.CARTELLA).glob(ID + ".*"):
            f.unlink()
        e = lavoro.Esito(True, "finito", ID, incompleto=incompleto, esclusi=esclusi)
        lavoro._salva_diff(e, root / lavoro.CARTELLA / f"{ID}.diff", diff, commit)
        impronta["vera"] = e.impronta[:16]
        return diff
    return SimpleNamespace(root=root, fork=fork, commit=commit, risposte=risposte, chiamate=chiamate, salva=salva,
                           token=token, claude=claude, cartella=root / lavoro.CARTELLA,
                           impronta=impronta,
                           proponi=lambda ident=ID, imp=None: proposta.proponi(
                               root, ident, imp or impronta.get("vera", "0" * 16), token, claude))


def _cambia(copia: Path) -> None:
    (copia / "tests" / "a.py").write_text("uno\ndue è\r\n", encoding="utf-8", newline="")
    (copia / "nuovo con spazi.txt").write_text("x\n", encoding="utf-8")
    (copia / "tests" / "b.sh").write_text("x\n", encoding="utf-8")
    (copia / "tests" / "b.sh").chmod(0o755)
    (copia / "gas.py").write_text("x\n", encoding="utf-8")


def test_pr_uguale_a_quello_che_ha_letto_l_operatore(gh):
    diff = gh.salva(_cambia)
    ok, testo = gh.proponi()
    assert ok and testo.startswith("PR aperta: ") and "/Gasss23/Gas/pull/77\n" in testo, testo
    ramo = f"refs/heads/gas/{ID}"
    assert _git(gh.fork, "rev-parse", ramo + "^").decode().strip() == gh.commit      # un commit solo, sulla base
    (gh.fork / "info").mkdir(exist_ok=True)
    (gh.fork / "info" / "attributes").write_text(ATTRIBUTI, encoding="utf-8")
    assert _git(gh.fork, *lavoro.DIFF, "--binary", gh.commit, ramo, "--") == diff
    chi = _git(gh.fork, "log", "-1", "--format=%an <%ae> %cn", ramo).decode().strip()
    assert chi == "gas-robot <gas-robot@users.noreply.github.com> gas-robot"
    corpo = gh.chiamate[-1][3]
    assert corpo["head"] == f"gas-robot:gas/{ID}" and corpo["base"] == "main" and corpo["maintainer_can_modify"] is True
    assert corpo["title"] == "Gas: gas.py, nuovo con spazi.txt, a.py e altri"
    assert hashlib.sha256(diff).hexdigest() in corpo["body"] and "file cambiati: 4" in corpo["body"]
    assert "può mancare" not in corpo["body"] and "gitignore" not in corpo["body"] and "dopo averle lette" not in corpo["body"]
    # S-1 (MEDIA) di M1: chi riprende la PR sa cosa guardare prima di scaricarla
    assert "**Leggere il diff qui su GitHub prima di scaricarlo.**" in corpo["body"]
    assert ("File da guardare per primi (2):\n- `gas.py` (delicato)\n- `tests/b.sh` (eseguibile, delicato)\n"
            in corpo["body"])
    assert not list(gh.root.glob("**/gas-pr-*")) and _git(gh.root, "status", "--porcelain").decode() == "?? .gas_gabbia/\n"


@pytest.mark.parametrize("cambia", [
    lambda c: ((c / ".claude").mkdir(), (c / ".claude" / "settings.json").write_text("{}")),
    lambda c: ((c / "tests" / ".CLAUDE" / "hooks").mkdir(parents=True), (c / "tests" / ".CLAUDE" / "hooks" / "a.sh").write_text("x")),
    lambda c: ((c / ".github" / "workflows").mkdir(parents=True), (c / ".github" / "workflows" / "w.yml").write_text("on: push")),
    lambda c: (c / ".gitattributes").write_text("* filter=male\n"), lambda c: (c / ".gitattributes").unlink(),
    lambda c: (c / "CLAUDE.md").write_text("fai così\n"), lambda c: (c / "tests" / "Agents.md").write_text("x"),
    lambda c: (c / "tests" / "coll").symlink_to("/etc/passwd"),
    lambda c: ((c / "json").mkdir(), (c / "json" / "__init__.py").write_text("x")), lambda c: (c / "enum.py").write_text("x"),
    lambda c: ((c / "nuova").mkdir(), (c / "nuova" / "x.py").write_text("x")),
    lambda c: ((c / "tests" / "RE").mkdir(parents=True), (c / "tests" / "RE" / "__init__.py").write_text("x")),
    lambda c: ((c / "tests" / "a.py").unlink(), (c / "tests" / "a.py").symlink_to("altro.py")),
])
def test_quello_che_agisce_al_checkout_non_si_propone(gh, cambia):
    """S-1 (MEDIA) del secondo passaggio di M1: hook, workflow, istruzioni per gli agenti e collegamenti. E
    R-1136G-1 (MEDIA): un modulo che gli hook caricano al posto di quello di Python."""
    gh.salva(cambia)
    ok, testo = gh.proponi()
    assert not ok and "agiscono appena si scarica il ramo" in testo and gh.chiamate == []
    assert _git(gh.fork, "for-each-ref") == b""


@pytest.mark.parametrize("nome, si", [
    ("gas.py", False), ("README.md", False), ("requirements.txt", False), ("modules/crm/json_utile.py", False),
    ("reports/json/dati.md", False), ("tests/test_json.py", False), ("scripts/gabbia/lancia.sh", False),
    ("altro.py", True), ("pytest.ini", True), ("nuova/a.txt", True), ("modules/crm/json.py", True), ("scripts/Email/__init__.py", True),
    ("scripts/hash_diff_staged.sh", True), ("scripts/segna_review_ok.sh", True), ("scripts/nuovo.txt", True), ("scripts/check_verdetto/__init__.py", True), ("scripts/a/b/__init__.py", True), ("scripts/voce/x.py", False), ("x/gas.py", True), ("modules/x/.env", True), ("reports/claude.md", True),
])
def test_file_che_agiscono_da_soli(nome, si):
    assert proposta.agisce_da_solo(nome) is si


def test_quello_che_gli_hook_lanciano_e_i_file_di_oggi():
    """Se un hook comincia a lanciare un altro script, questo test lo dice. E il codice che c'è già si può proporre."""
    repo = Path(__file__).resolve().parents[1]
    hook = "\n".join(f.read_text(encoding="utf-8") for f in (repo / ".claude" / "hooks").glob("*.sh"))
    lanciati = set(re.findall(r"(?:\.\./\.\./|CLAUDE_PROJECT_DIR\}?/)(scripts/[\w./-]+)", hook))
    assert "scripts/hash_diff_staged.sh" in lanciati and all(map(proposta.agisce_da_solo, lanciati)), lanciati
    file = [*repo.glob("*.py"), *(f for d in ("brains", "clients", "modules", "scripts", "tests", "tools")
                                  for f in (repo / d).rglob("*.py") if f.parent != repo / "scripts")]
    assert len(file) > 50 and [f for f in file if proposta.agisce_da_solo(f.relative_to(repo).as_posix())] == []


def test_due_nomi_che_sembrano_uguali_non_nascondono_un_collegamento(gh):
    """R-1136G-2: nomi che non sono testo, diversi, che letti diventano lo stesso."""
    def cambia(c):
        try:
            os.symlink(b"/etc/passwd", os.fsencode(c) + b"/tests/x\xfe.md")
            (c / "tests").joinpath(os.fsdecode(b"x\xff.md")).write_text("x\n", encoding="utf-8")
        except OSError:
            pytest.skip("questo disco non accetta nomi così")
    gh.salva(cambia)
    ok, testo = gh.proponi()
    assert not ok and "caratteri invisibili" in testo and gh.chiamate == []


def test_un_sotto_repo_non_si_propone(gh):
    diff = (b"diff --git a/tests/s b/tests/s\nnew file mode 160000\nindex " + b"0" * 40 + b".." + b"1" * 40
            + b"\n--- /dev/null\n+++ b/tests/s\n@@ -0,0 +1 @@\n+Subproject commit " + b"1" * 40 + b"\n")
    (gh.root / lavoro.CARTELLA).mkdir()
    e = lavoro.Esito(True, "", ID)
    lavoro._salva_diff(e, gh.cartella / f"{ID}.diff", diff, gh.commit)
    ok, testo = gh.proponi(imp=e.impronta[:16])
    assert not ok and "agiscono appena" in testo and gh.chiamate == []


def test_nomi_nella_descrizione_e_tetto():
    """I nomi li sceglie chi ha lavorato, e la descrizione è pubblica: niente menzioni, link o codice."""
    note = {"@tutti `x` [a](http://male.example)\n# ciao.py": "delicato", **{f"f{n}.py": "delicato" for n in range(120)}}
    testo = proposta._testo(ID, {"commit": "c", "impronta": "i"}, list(note), note)
    assert "- `?tutti ?x? ?a??http?//male.example??? ciao.py` (delicato)\n" in testo
    assert testo.count("(delicato)") == proposta.NOTE_MAX and "- e altri 21\n" in testo and "(121):" in testo
    assert "File da guardare" not in proposta._testo(ID, {"commit": "c", "impronta": "i"}, ["a.md"], {})


def test_comando_legato_alle_modifiche_lette(gh):
    """S-2 di M1: chi scrive in `.gas_gabbia` dopo la lettura può cambiare diff e scheda insieme."""
    gh.salva(_cambia)
    letta = gh.impronta["vera"]
    gh.salva(lambda c: (c / "tests" / "a.py").write_text("altro\n", encoding="utf-8"))
    assert gh.impronta["vera"] != letta
    ok, testo = gh.proponi(imp=letta)
    assert not ok and "non sono più quelle" in testo and gh.chiamate == []
    f = gh.cartella / f"{ID}.json"                               # la descrizione della PR riporta quella della scheda
    f.write_text(json.dumps({**json.loads(f.read_text(encoding="utf-8")), "impronta": "0" * 64}), encoding="utf-8")
    assert "non sono più quelle" in gh.proponi()[1] and gh.chiamate == []
    for strana in ("", letta[:12], letta + "0", letta.upper() + "G", "../" + letta):
        assert gh.proponi(imp=strana or "x")[1].startswith("Dimmi quale lavoro")


def test_titolo_con_nomi_strani_o_lunghi(gh):
    """I nomi dei file li sceglie chi ha lavorato, e il titolo è pubblico."""
    gh.salva(lambda c: (c / "tests" / ("@tutti `x`*#1" + "l" * 150)).write_text("x\n", encoding="utf-8"))
    assert gh.proponi()[0]
    titolo = gh.chiamate[-1][3]["title"]
    assert titolo.startswith("Gas: ?tutti ?x???1lll") and len(titolo) == proposta.TITOLO_MAX


@pytest.mark.parametrize("campo", ["esclusi", "incompleto"])
def test_scheda_di_prima_della_570(gh, campo):
    """Non dice se la raccolta era intera: vale come rovinata (S-2 di M1 sulla #570)."""
    gh.salva(_cambia, esclusi=2)
    f = gh.cartella / f"{ID}.json"
    scheda = json.loads(f.read_text(encoding="utf-8"))
    del scheda[campo]
    f.write_text(json.dumps(scheda), encoding="utf-8")
    assert "rovinata" in gh.proponi()[1] and gh.chiamate == []


def test_raccolta_incompleta_non_si_propone(gh):
    """S-2 del secondo passaggio di M1 sulla #567: con una cartella che non si legge una modifica può sparire."""
    gh.salva(_cambia, incompleto=True)
    ok, testo = gh.proponi()
    assert not ok and "può mancare qualcosa" in testo and gh.chiamate == [] and _git(gh.fork, "for-each-ref") == b""


def test_rifarlo_e_innocuo(gh):
    """Rete caduta fra il ramo e la PR, o doppio tocco: stesso commit, e la PR che c'è già."""
    gh.salva(_cambia, esclusi=3)
    scheda = json.loads((gh.cartella / f"{ID}.json").read_text(encoding="utf-8"))
    assert abs(scheda["quando"] - time.time()) < 60
    scheda["quando"] = 1_700_000_000                             # il lavoro è di un altro giorno
    (gh.cartella / f"{ID}.json").write_text(json.dumps(scheda), encoding="utf-8")
    gh.risposte["POST", "/repos/Gasss23/Gas/pulls"] = (0, None, {})
    ok, testo = gh.proponi()
    assert not ok and "riprova" in testo
    prima = _git(gh.fork, "rev-parse", f"gas/{ID}")
    assert _git(gh.fork, "log", "-1", "--format=%at %ct", f"gas/{ID}") == b"1700000000 1700000000\n"
    gh.risposte["POST", "/repos/Gasss23/Gas/pulls"] = (422, None, {})
    gh.risposte["GET", f"/repos/Gasss23/Gas/pulls?state=all&head=gas-robot:gas/{ID}"] = (200, [{"number": 78}], {})
    ok, testo = gh.proponi()
    assert ok and "/pull/78\n" in testo and _git(gh.fork, "rev-parse", f"gas/{ID}") == prima
    # S-3 del secondo passaggio di M1 sulla #567: quello che nella PR non c'è, si dice
    assert "- **file nuovi che `.gitignore` esclude, e che qui non ci sono**: 3 (cache e ambienti Python non contati)\n" in gh.chiamate[-2][3]["body"]


@pytest.mark.parametrize("percorso, risposta, motivo", [
    ("/user", (401, None, {}), "scaduto"), ("/user", (0, None, {}), "riprova"),
    ("/user", (200, {"login": "a/../b"}, {"x-oauth-scopes": "public_repo"}), "riprova"),
    ("/user", (200, {"login": "gas-robot"}, {}), "public_repo"),                    # a grana fine: nessuna testata
    ("/user", (200, {"login": "gas-robot"}, {"x-oauth-scopes": "public_repo, workflow"}), "public_repo"),
    ("/user", (200, {"login": "gas-robot"}, {"x-oauth-scopes": "repo"}), "public_repo"),
    ("/repos/Gasss23/Gas", (200, {"permissions": {"push": True, "pull": True}}, {}), "mergiare"),
    ("/repos/Gasss23/Gas", (200, {"permissions": {"push": False, "admin": True, "pull": True}}, {}), "mergiare"),
    ("/repos/Gasss23/Gas", (200, {}, {}), "controllare"), ("/repos/Gasss23/Gas", (500, None, {}), "controllare"),
    ("/repos/Gasss23/Gas", (200, {"permissions": {}}, {}), "controllare"),
    ("/repos/gas-robot/Gas", (404, None, {}), "fork"),
    ("/repos/gas-robot/Gas", (200, {"parent": {"full_name": "altri/Gas"}}, {}), "fork"),
    ("/repos/gas-robot/Gas", (200, {}, {}), "fork"),
])
def test_token_che_puo_fare_altro_non_si_usa(gh, percorso, risposta, motivo):
    """Il punto della fetta: Gas può solo aprire PR. Nel dubbio il token non si usa."""
    gh.salva(_cambia)
    gh.risposte["GET", percorso] = risposta
    ok, testo = gh.proponi()
    assert not ok and motivo in testo and testo.startswith("PR non aperta: "), testo
    assert not any(m == "POST" for m, *_ in gh.chiamate) and _git(gh.fork, "for-each-ref") == b""


@pytest.mark.parametrize("risposta, va", [
    ((404, None, {}), False), ((200, {"status": "diverged"}, {}), False), ((200, {"status": "behind"}, {}), False),
    ((200, [], {}), False), ((200, {"status": "identical"}, {}), True),
])
def test_base_non_in_main(gh, risposta, va):
    """Un commit locale mai spinto non deve finire su GitHub dentro la storia del ramo; e quello di un altro
    ramo porterebbe nella PR modifiche che l'operatore non ha letto (R-1130G-2)."""
    gh.salva(_cambia)
    gh.risposte["GET", f"/repos/Gasss23/Gas/compare/{gh.commit}...main?per_page=1"] = risposta
    ok, testo = gh.proponi()
    assert ok is va and (va or "non è in main su Gasss23/Gas" in testo and _git(gh.fork, "for-each-ref") == b"")


@pytest.mark.parametrize("contenuto", [b"\0" + base64.b64encode(CLAUDE.encode()), "x = 1  # \u200b\u2060".encode()])
def test_quello_che_nessuno_puo_leggere(gh, contenuto):
    """R-1130G-1: in un file binario il diff è compresso, e un segreto non lo vede né Gas né l'operatore."""
    gh.salva(lambda c: (c / "tests" / "dati").write_bytes(contenuto + b"\n"))
    ok, testo = gh.proponi()
    assert not ok and "nessuno può leggere" in testo and gh.chiamate == []
    gh.salva(lambda c: (c / "tests" / "x\u202ey").touch())                 # vuoto: c'è solo il nome
    assert "nessuno può leggere" in gh.proponi()[1] and gh.chiamate == []


def test_ramo_ripreso_da_altri_non_si_sovrascrive(gh):
    """Un agente ha aggiunto un commit al ramo del fork: ritoccare il comando non lo butta."""
    gh.salva(_cambia)
    assert gh.proponi()[0]
    ramo = f"refs/heads/gas/{ID}"
    albero = _git(gh.fork, "rev-parse", ramo + "^{tree}").decode().strip()
    altro = _git(gh.fork, "commit-tree", albero, "-p", ramo, "-m", "ripresa").decode().strip()
    _git(gh.fork, "update-ref", ramo, altro)
    ok, testo = gh.proponi()
    assert not ok and "rifiutato il ramo" in testo and _git(gh.fork, "rev-parse", ramo).decode().strip() == altro


def test_pr_gia_chiusa(gh):
    gh.salva(_cambia)
    gh.risposte["POST", "/repos/Gasss23/Gas/pulls"] = (422, None, {})
    gh.risposte["GET", f"/repos/Gasss23/Gas/pulls?state=all&head=gas-robot:gas/{ID}"] = (
        200, [{"number": 78, "state": "closed"}], {})
    ok, testo = gh.proponi()
    assert not ok and "è chiusa" in testo and testo.endswith("/pull/78")


@pytest.mark.parametrize("testo", [
    TOKEN, CLAUDE, TOKEN[::-1], CLAUDE.encode().hex(), CLAUDE.encode().hex().upper(), "x = 'github_pat_11ABC'",
    "-----BEGIN OPENSSH PRIVATE KEY-----", "123456789:" + "A" * 35, CLAUDE[:30] + "\n" + CLAUDE[30:],
    CLAUDE[:3] + "\r\n" + CLAUDE[3:9] + "\r\n" + CLAUDE[9:],
    *(base64.b64encode(b"q" * n + CLAUDE.encode() + b"zz").decode() for n in range(4)),
    base64.urlsafe_b64encode(b"\xff\xfe" + TOKEN.encode()).decode(),
])
def test_segreti_nel_diff(gh, testo):
    gh.salva(lambda c: (c / "tests" / "a.py").write_text(f"uno\n{testo}\n", encoding="utf-8", newline=""))
    ok, detto = gh.proponi()
    assert not ok and "sembra una chiave" in detto and gh.chiamate == [], detto
    assert testo not in detto


def test_forme_di_un_segreto():
    """Senza un prefisso noto valgono solo le forme: spezzato fra due righe, e in base64 per indirizzi."""
    segreto = "~~~???>>>una-chiave-qualunque"
    for testo in (segreto, segreto[:9] + "\n+" + segreto[9:], base64.b64encode(segreto.encode()).decode(),
                  base64.urlsafe_b64encode(segreto.encode()).decode(), segreto[::-1]):
        assert proposta.ha_segreti(f"+x\n+{testo}\n".encode(), [segreto]), testo
    assert not proposta.ha_segreti(b"+x\n+una-chiave\n", [segreto])


def test_segreto_finto_gia_nel_repo(gh):
    """V-1 della verifica esterna #564: conta quello che la PR aggiunge, non le righe intorno o quelle tolte."""
    finto = b"x = 'sk-ant-finto'"
    for diff in (b"--- a/a.py\n+++ b/a.py\n@@ -1,2 +1,3 @@\n " + finto + b"\n+due\n",
                 b"--- a/a.py\n+++ b/a.py\n@@ -1,2 +1 @@\n uno\n-" + finto + b"\n"):
        assert not proposta.ha_segreti(b"diff --git a/a.py b/a.py\n" + diff, [CLAUDE])
    assert proposta.ha_segreti(b"diff --git a/a.py b/a.py\n+" + finto + b"\r\n", [CLAUDE])
    assert proposta.ha_segreti(b"diff --git a/" + CLAUDE.encode() + b" b/" + CLAUDE.encode() + b"\nnew file mode 100644\n",
                               ["altro"])                        # un file vuoto ha solo il nome


def test_token_di_claude_illeggibile(gh):
    """V-5: se c'è ma non si legge non lo si può cercare, e si dice. Se manca non c'è niente da cercare."""
    gh.salva(_cambia)
    gh.claude.chmod(0o644)
    ok, testo = gh.proponi()
    assert not ok and "chmod 600" in testo and gh.chiamate == []
    gh.claude.unlink()
    assert gh.proponi()[0]


def test_diff_che_non_e_piu_quello(gh):
    gh.salva(_cambia)
    f = gh.cartella / f"{ID}.diff"
    f.write_bytes(f.read_bytes() + b"\n")
    assert "non sono più quelle" in gh.proponi()[1] and gh.chiamate == []
    f.unlink()
    f.symlink_to(gh.token)
    assert "non trovo le modifiche" in gh.proponi()[1]
    f.unlink()
    assert "non trovo le modifiche" in gh.proponi()[1]


@pytest.mark.parametrize("scheda", ["{", "[]", "{}", '{"impronta": 1}'])
def test_scheda_rovinata(gh, scheda):
    gh.salva(_cambia)
    (gh.cartella / f"{ID}.json").write_text(scheda, encoding="utf-8")
    ok, testo = gh.proponi()
    assert not ok and testo.startswith("PR non aperta: ") and gh.chiamate == []
    assert scheda != "{" or testo == "PR non aperta: scheda del lavoro rovinata."


@pytest.mark.parametrize("campo", [{"commit": "--output=x"}, {"commit": "HEAD"}, {"quando": "1\nx"}, {"quando": 1.5}, {"quando": True},
                                   {"esclusi": "3"}, {"esclusi": -1}, {"esclusi": True}, {"esclusi": None},
                                   {"incompleto": None}, {"incompleto": 0}, {"incompleto": "false"}, {"incompleto": []}])
def test_scheda_con_valori_strani(gh, campo):
    gh.salva(_cambia)
    f = gh.cartella / f"{ID}.json"
    f.write_text(json.dumps({**json.loads(f.read_text(encoding="utf-8")), **campo}), encoding="utf-8")
    assert "rovinata" in gh.proponi()[1] and gh.chiamate == []


@pytest.mark.parametrize("diff, motivo", [
    (b"diff --git a/../fuori b/../fuori\nnew file mode 100644\nindex 0000000..e965047\n--- /dev/null\n"
     b"+++ b/../fuori\n@@ -0,0 +1 @@\n+Hello\n", "agiscono appena"),
    (b"diff --git a/.git/hooks/x b/.git/hooks/x\nnew file mode 100755\nindex 0000000..e965047\n--- /dev/null\n"
     b"+++ b/.git/hooks/x\n@@ -0,0 +1 @@\n+Hello\n", "agiscono appena"),
    (b"diff --git a/tests//fuori b/tests//fuori\nnew file mode 100644\nindex 0000000..e965047\n--- /dev/null\n"
     b"+++ b/tests//fuori\n@@ -0,0 +1 @@\n+Hello\n", "non si applicano"),
    (b"diff --git a/tests/a.py b/tests/a.py\n--- a/tests/a.py\n+++ b/tests/a.py\n@@ -1 +1,2 @@\n altro\n+due\n", "non si applicano"),
    (b"diff --git a/tests/a.py b/tests/a.py\n--- a/tests/a.py\n+++ b/tests/a.py\n@@ -1 +1,2 @@\n uno\n+due\n", "non \u00e8 uguale"),
    (b"testo nascosto\ndiff --git a/tests/a.py b/tests/a.py\n--- a/tests/a.py\n+++ b/tests/a.py\n@@ -1 +1,2 @@\n uno\n+due\n", "non \u00e8 uguale"),
])
def test_diff_ostile(gh, diff, motivo):
    """Un diff costruito a mano: o non si applica, o non torna uguale. Sul disco non si scrive niente."""
    gh.salva(_cambia)
    for f in gh.cartella.glob(ID + ".*"):
        f.unlink()
    e = lavoro.Esito(True, "", ID)
    lavoro._salva_diff(e, gh.cartella / f"{ID}.diff", diff, gh.commit)
    ok, testo = gh.proponi(imp=e.impronta[:16])
    assert not ok and motivo in testo, testo
    assert _git(gh.fork, "for-each-ref") == b"" and not (gh.root.parent / "fuori").exists()


def test_token_mai_negli_argomenti_ne_nel_log(gh, monkeypatch, caplog):
    gh.salva(_cambia)
    lanci, vera = [], subprocess.run

    def spia(argv, **k):
        lanci.append((argv, k.get("env") or {}))
        return vera(argv, **k)
    monkeypatch.setattr(proposta.subprocess, "run", spia)
    monkeypatch.setenv("GAS_PROVA", "x")
    monkeypatch.setenv("HTTPS_PROXY", "http://p")
    subprocess.run(["rm", "-rf", str(gh.fork)], check=True)      # il ramo non parte
    with caplog.at_level("DEBUG"):
        ok, testo = gh.proponi()
    assert not ok and "GitHub ha rifiutato il ramo" in testo
    assert "Gas.git" not in caplog.text and "git push non riuscito" in caplog.text      # mai quello che scrive git
    chiave = base64.b64encode(f"x-access-token:{TOKEN}".encode()).decode()
    for riservato in (TOKEN, chiave, CLAUDE):
        assert riservato not in testo + caplog.text and not any(riservato in " ".join(a) for a, _ in lanci)
    con = [a[1] for a, e in lanci if any(chiave in v for v in e.values())]
    assert con == ["push"]                                       # gli altri comandi non ce l'hanno
    git = [e for a, e in lanci if a[0] == "git" and "GIT_DIR" in e]
    assert git and all(e["GIT_CONFIG_GLOBAL"] == "/dev/null" and "GAS_PROVA" not in e for e in git)
    assert all(e["GIT_CONFIG_NOSYSTEM"] == e["GIT_ATTR_NOSYSTEM"] == "1" and e["HTTPS_PROXY"] == "http://p" for e in git)


def test_un_token_leggibile_da_altri_o_assente(gh):
    gh.salva(_cambia)
    gh.token.chmod(0o644)
    assert "chmod 600" in gh.proponi()[1] and gh.chiamate == []
    gh.token.unlink()
    ok, testo = gh.proponi()
    assert not ok and "Manca il token GitHub" in testo and "LEGGIMI" in testo


@pytest.mark.parametrize("ident", ["", "g-1", "../x", ID + "\n", ID + "/../x", "p-0123456789abcdef", ID.upper()])
def test_id_non_valido(gh, ident):
    ok, testo = gh.proponi(ident)
    assert not ok and testo.startswith("Dimmi quale lavoro") and gh.chiamate == []


def test_mai_eccezioni(gh, monkeypatch, caplog):
    gh.salva(_cambia)

    def rotto(*a, **k):
        raise RuntimeError(TOKEN)
    monkeypatch.setattr(proposta, "_account", rotto)
    with caplog.at_level("DEBUG"):
        ok, testo = gh.proponi()
    assert not ok and "errore interno (RuntimeError)" in testo and TOKEN not in testo + caplog.text


# ---------------------------------------------------------------- l'API vera, contro un server locale

def test_http(monkeypatch):
    import threading
    from http.server import BaseHTTPRequestHandler, HTTPServer
    visti = []

    class _S(BaseHTTPRequestHandler):
        def do_GET(self):
            visti.append((self.path, self.headers["Authorization"]))
            codice = {"/ok": 200, "/no": 403, "/via": 302, "/rotto": 200}[self.path]
            self.send_response(codice)
            self.send_header("X-OAuth-Scopes", "public_repo")
            if codice == 302:
                self.send_header("Location", "/ok")
            self.end_headers()
            self.wfile.write(b"{" if self.path == "/rotto" else b'{"a": 1}')

        def log_message(self, *a):
            pass
    srv = HTTPServer(("127.0.0.1", 0), _S)
    threading.Thread(target=srv.serve_forever, daemon=True).start()
    try:
        monkeypatch.setattr(proposta, "API", f"http://127.0.0.1:{srv.server_address[1]}")
        codice, corpo, testa = proposta._http("GET", "/ok", "tk")
        assert (codice, corpo, testa["x-oauth-scopes"]) == (200, {"a": 1}, "public_repo")
        assert proposta._http("GET", "/no", "tk") == (403, None, {})
        assert proposta._http("GET", "/via", "tk")[0] == 302            # il token non segue i rimandi
        assert proposta._http("GET", "/rotto", "tk") == (0, None, {})
        assert [v for v, _ in visti] == ["/ok", "/no", "/via", "/rotto"] and {t for _, t in visti} == {"Bearer tk"}
    finally:
        srv.shutdown()
        srv.server_close()
    assert proposta._http("GET", "/ok", "tk") == (0, None, {})


# ---------------------------------------------------------------- comandi

IMP = "fedcba9876543210"


@pytest.mark.parametrize("testo, atteso", [
    (f"/proponi_{ID[2:]}_{IMP}", (ID, IMP)), (f"/PROPONI_{ID[2:].upper()}_{IMP.upper()}", (ID, IMP)), ("/proponi", ("", "")),
    # quasi giusto: risponde con l'uso, invece di finire al modello (V-3 della verifica esterna #564 su 528b5656)
    (f"/proponi_{ID[2:]}", ("", "")), (f"/proponi_{ID[2:]}_{IMP[:12]}", ("", "")), ("/proponi tutto", ("", "")), ("/proponi_1", ("", "")),
    (f"/proponi {ID}", ("", "")), (f"/proponi_{ID[2:]}_{IMP} e poi", ("", "")), ("/proponi\nora", ("", "")),
    ("proponi", None), ("dimmi /proponi", None), (None, None), ("/proponimi", None), ("/proponi.py", None), ("/proponi_1.py", None),
])
def test_comando_proponi(testo, atteso):
    from modules.telegram import bot
    assert bot.comando_proponi(testo) == atteso


def test_comando_per_un_altro_bot(monkeypatch):
    from modules.telegram import bot
    monkeypatch.setattr(bot, "_BOT_USERNAME", "GasBot")
    assert bot.comando_proponi(f"/proponi_{ID[2:]}_{IMP}@gasbot") == (ID, IMP)
    assert bot.comando_proponi(f"/proponi_{ID[2:]}_{IMP}@altro") is None
    assert bot.comando_proponi("/proponi@altro g-1") is None and bot.comando_proponi("/proponi@gasbot g-1") == ("", "")


@pytest.mark.parametrize("extra, parte", [
    ({}, True), ({"from": {"id": 9}}, False), ({"forward_origin": {"type": "user"}}, False), ({"modificato": True}, False),
])
def test_proponi_da_telegram_solo_dell_operatore(tmp_path, monkeypatch, extra, parte):
    from modules.telegram import bot
    detti, chiesti = [], []
    monkeypatch.setattr(bot, "_send_text", lambda base, chat, testo: detti.append((chat, testo)))
    monkeypatch.setattr(proposta, "avvia", lambda root, *cosa: chiesti.append((root, *cosa)) or "PR aperta")
    chiave = "edited_message" if extra.pop("modificato", False) else "message"
    msg = {"message_id": 1, "chat": {"id": -5, "type": "group"}, "from": {"id": 7}, "text": f"/proponi_{ID[2:]}_{IMP}", **extra}
    bot._handle_update("http://finto", {"update_id": 1, chiave: msg}, {7, -5}, SimpleNamespace(root=tmp_path))
    assert chiesti == ([(lavoro.RADICE, ID, IMP, 7)] if parte else [])
    assert detti == [(-5, "PR aperta" if parte else bot._COMANDO_SOLO_TUO)]


def test_due_tocchi_insieme(gh):
    """R-1143G-1: due processi veri, git vero. Il secondo aspetta il turno: nessun errore falso, un ramo solo."""
    gh.salva(_cambia)
    ctx = multiprocessing.get_context("fork")                    # eredita l'API finta
    for _ in range(3):
        for ramo in _git(gh.fork, "for-each-ref", "--format=%(refname)").decode().split():
            _git(gh.fork, "update-ref", "-d", ramo)
        coda, via = ctx.Queue(), ctx.Barrier(2)
        figli = [ctx.Process(target=lambda: (via.wait(), coda.put(gh.proponi()))) for _ in range(2)]
        for f in figli:
            f.start()
        esiti = [coda.get(timeout=60) for _ in figli]
        for f in figli:
            f.join()
        assert all(ok for ok, _ in esiti), esiti
        assert _git(gh.fork, "for-each-ref", "--format=%(refname)").decode().split() == [f"refs/heads/gas/{ID}"]


def test_turno_occupato_troppo_a_lungo(gh, monkeypatch):
    gh.salva(_cambia)
    monkeypatch.setattr(proposta, "ATTESA_TURNO", 0.2)
    fd = lavoro._prendi_lucchetto(gh.root, nome=proposta.LUCCHETTO)
    ok, testo = gh.proponi()
    assert not ok and "già una pull request" in testo and _git(gh.fork, "for-each-ref") == b""
    assert not lavoro.in_corso(gh.root)                          # non è il lucchetto dei lavori
    os.close(fd)
    assert gh.proponi()[0] and gh.proponi()[0]                   # il turno torna libero


def test_avvia_in_un_processo_suo(tmp_path, monkeypatch):
    """V-1 del bot e V-2 della verifica esterna sulla #567: con GitHub lento /blocca non deve aspettare la PR."""
    lanci = []
    monkeypatch.setattr(lavoro, "lancia_gas", lambda root, argomenti: lanci.append((root, argomenti)))
    monkeypatch.setattr(proposta, "_http", lambda *a: pytest.fail("niente rete nel bot"))
    monkeypatch.setattr(proposta, "pronta", lambda *a: True)
    assert "Ricevuto" in proposta.avvia(tmp_path, ID, IMP, 7)
    assert lanci == [(tmp_path, ["proponi", ID, IMP, "--chi", "7"])]
    for ident, imp in (("", ""), (ID, "x"), ("--chi", IMP)):     # si risponde subito, senza processo
        assert proposta.avvia(tmp_path, ident, imp, 7).startswith("Dimmi quale lavoro")
    monkeypatch.setattr(proposta, "pronta", lambda *a: False)
    assert "Manca il token" in proposta.avvia(tmp_path, ID, IMP, 7) and len(lanci) == 1
    monkeypatch.setattr(proposta, "pronta", lambda *a: True)

    def ko(*a):
        raise OSError("x")
    monkeypatch.setattr(lavoro, "lancia_gas", ko)
    assert proposta.avvia(tmp_path, ID, IMP, 7) == "PR non aperta: il processo non è partito (OSError)."


BENE = b"diff --git a/reports/a.md b/reports/a.md\n"


@pytest.mark.parametrize("arriva, token, dati, invito, perche", [
    (True, True, BENE, True, ""), (True, False, BENE, False, ""), (False, True, BENE, False, ""),
    (True, True, BENE + b"GIT binary patch\n", False, "binari"), (True, True, BENE + "+x\u202ey\n".encode(), False, "invisibili"),
    (True, True, b"diff --git a/.claude/x b/.claude/x\n", False, "appena si scarica"),
    (True, True, BENE + b"new file mode 120000\n", False, "appena si scarica"),
    (True, True, None, False, "può mancare qualcosa"),
    (True, False, b"diff --git a/.claude/x b/.claude/x\n", False, ""), (False, True, b"diff --git a/.claude/x b/.claude/x\n", False, ""),
])
def test_la_pr_si_propone_solo_dopo_il_file(tmp_path, monkeypatch, arriva, token, dati, invito, perche):
    """Mai prima che l'operatore abbia in mano le modifiche da leggere (R-1107G-3), né senza il token. E se il
    comando sarebbe rifiutato, al suo posto c'è il perché (V-3 del bot su 528b5656)."""
    import gas
    from modules.telegram import bot
    diff = tmp_path / f"{ID}.diff"
    incompleto, dati = dati is None, dati or BENE                # None: raccolta incompleta
    diff.write_bytes(dati)
    esito = lavoro.Esito(True, "finito", ID, "fatto", 0.0, diff, hashlib.sha256(dati).hexdigest(), ["a"], incompleto=incompleto)
    monkeypatch.setattr(lavoro, "esegui", lambda *a, **k: esito)
    monkeypatch.setattr(proposta, "pronta", lambda: token)
    detti = []
    monkeypatch.setattr(bot, "invia_notifica", lambda testo, solo, codice_da=None: detti.append((testo, solo)) or (True, ""))
    monkeypatch.setattr(bot, "invia_documento", lambda *a: detti.append(("FILE", a[2])) or (arriva, "x"))
    ingresso = json.dumps({"compito": "x", "chiesto": 1, "chi": 7}).encode()
    monkeypatch.setattr(sys, "stdin", SimpleNamespace(buffer=io.BytesIO(ingresso)))
    assert gas.lavora_cmd(["--ingresso"]) == 0
    inviti = [i for i, (testo, _) in enumerate(detti) if "/proponi_" + ID[2:] in testo]
    assert bool(inviti) is invito and all(chi == 7 for _, chi in detti)
    assert [t for t, _ in detti if "non posso fare una pull request" in t] == ([detti[-1][0]] if perche else [])
    assert perche in detti[-1][0]
    if invito:
        assert inviti == [len(detti) - 1] and detti[-2][0] == "FILE" and "pubblica" in detti[-1][0]
        # il comando scritto è quello che funziona, ed è legato a queste modifiche
        assert bot.comando_proponi(detti[-1][0].splitlines()[-1]) == (ID, esito.impronta[:16])


@pytest.mark.parametrize("args, codice", [([ID, IMP], 0), ([ID], 1), ([], 1), ([ID, IMP, "x"], 1)])
def test_proponi_dal_terminale(monkeypatch, capsys, args, codice):
    import gas
    monkeypatch.setattr(proposta, "proponi", lambda root, ident, impronta: ((ident, impronta) == (ID, IMP), "detto"))
    assert gas.proponi_cmd(args) == codice and capsys.readouterr().out == "detto\n"


@pytest.mark.parametrize("args, chi", [([ID, IMP, "--chi", "7"], 7), ([ID, IMP, "--chi", "x"], 0), ([ID, IMP, "--altro", "7"], 0),
                                       ([ID, IMP], 0)])
def test_proponi_scrive_solo_a_chi_l_ha_chiesta(monkeypatch, caplog, args, chi):
    import gas
    from modules.telegram import bot
    detti = []
    monkeypatch.setattr(proposta, "proponi", lambda root, *cosa: (cosa == (ID, IMP), "detto"))
    monkeypatch.setattr(bot, "invia_notifica", lambda testo, solo=None: detti.append((testo, solo)) or (False, "rete giù"))
    assert gas.proponi_cmd(args) == (0 if chi or len(args) == 2 else 1)
    # R-1143G-2: se in privato non si può, un avviso a tutti gli ammessi, senza l'esito
    assert detti[:1] == ([("detto", 7)] if chi else []) and len(detti) == (2 if chi else 0)
    assert not chi or detti[1][1] is None and "detto" not in detti[1][0]
    assert ("rete giù" in caplog.text) is bool(chi)

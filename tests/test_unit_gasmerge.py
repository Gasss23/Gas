"""Tests per scripts/gasmerge.sh — finding R-gasmerge-failopen.

Stub pattern: fake_bin/ preposta al PATH con gh e git fittizi.
GAS_REPO_DIR: punta a repo temporanei reali (nessun side effect su ~/Gas).
"""
import os
import shutil
import subprocess
from pathlib import Path

import pytest

GASMERGE = Path(os.environ.get("GASMERGE_SCRIPT", str(
    Path(__file__).parent.parent / "scripts" / "gasmerge.sh"
)))


# ---------------------------------------------------------------------------
# Helpers repo git
# ---------------------------------------------------------------------------

def _init_repo(path: Path) -> None:
    """Init un repo git minimale con un commit su main."""
    subprocess.run(["git", "init", str(path)], check=True, capture_output=True)
    subprocess.run(["git", "symbolic-ref", "HEAD", "refs/heads/main"],
                   cwd=path, check=True, capture_output=True)
    subprocess.run(["git", "config", "user.email", "test@test.invalid"],
                   cwd=path, check=True, capture_output=True)
    subprocess.run(["git", "config", "user.name", "Test"],
                   cwd=path, check=True, capture_output=True)
    (path / "README.md").write_text("init\n")
    subprocess.run(["git", "add", "README.md"], cwd=path, check=True, capture_output=True)
    subprocess.run(["git", "commit", "-m", "init"], cwd=path, check=True, capture_output=True)


def _setup_with_origin(tmp_path: Path, branch: str = "feat") -> tuple[Path, Path]:
    """Crea work + bare origin con branch pushato, HEAD su main."""
    bare = tmp_path / "bare"
    bare.mkdir()
    subprocess.run(["git", "init", "--bare", str(bare)], check=True, capture_output=True)

    work = tmp_path / "work"
    _init_repo(work)
    subprocess.run(["git", "remote", "add", "origin", str(bare)],
                   cwd=work, check=True, capture_output=True)
    subprocess.run(["git", "push", "origin", "main"], cwd=work, check=True, capture_output=True)
    subprocess.run(["git", "checkout", "-b", branch], cwd=work, check=True, capture_output=True)
    subprocess.run(["git", "push", "origin", branch], cwd=work, check=True, capture_output=True)
    subprocess.run(["git", "checkout", "main"], cwd=work, check=True, capture_output=True)
    return work, bare


# ---------------------------------------------------------------------------
# Helpers stub binari
# ---------------------------------------------------------------------------

def _make_stub_gh(
    fake_bin: Path,
    state: str = "OPEN",
    ci_rc: int = 0,
    checks_json: str = '[{"name":"unit-suite","bucket":"pass"}]',
    head_ref: str = "feat",
    on_watch: str = "",
) -> None:
    """Stub gh parametrico — risponde ai comandi usati da gasmerge.

    on_watch: comandi shell eseguiti durante l'attesa CI (`--watch`), prima dell'exit.
    """
    stub = fake_bin / "gh"
    stub.write_text(f"""#!/usr/bin/env bash
case "$*" in
  *"headRefName,title,state"*)
    printf '{{"headRefName":"{head_ref}","title":"Test PR","state":"{state}"}}\\n' > "$GASPR_JSON"
    exit 0 ;;
  *"--watch"*)
    {on_watch}
    exit {ci_rc} ;;
  *"name,bucket"*)
    printf '%s\\n' '{checks_json}'
    exit 0 ;;
  *"headRefOid"*)
    git rev-parse "refs/remotes/origin/{head_ref}"
    exit 0 ;;
  *"pr merge"*)
    exit 0 ;;
  *)
    exit 0 ;;
esac
""")
    stub.chmod(0o755)


def _make_stub_jq_broken(fake_bin: Path) -> None:
    """Stub jq: presente in PATH ma fallisce su --version (simula jq rotto)."""
    stub = fake_bin / "jq"
    stub.write_text("#!/usr/bin/env bash\nexit 1\n")
    stub.chmod(0o755)


def _make_stub_git_grep_fail(fake_bin: Path, rc: int = 2) -> None:
    """Stub git: intercetta 'git grep' con exit rc; delega il resto al git reale.

    Il path del git reale viene risolto QUI (in Python, prima che fake_bin venga
    preposta a PATH), così `exec real_git` nel corpo dello stub non può trovare
    lo stub stesso per ricorsione.
    """
    real_git = shutil.which("git") or "/usr/bin/git"
    stub = fake_bin / "git"
    stub.write_text(f"""#!/usr/bin/env bash
if [ "$1" = "grep" ]; then exit {rc}; fi
exec "{real_git}" "$@"
""")
    stub.chmod(0o755)


def _make_stub_git_diff_name_only_fail(fake_bin: Path, rc: int = 5) -> None:
    """Stub git: intercetta 'git diff --name-only' con exit rc; delega il resto.

    Il path del git reale viene risolto QUI (in Python), prima che fake_bin venga
    preposta a PATH — stessa strategia di _make_stub_git_grep_fail.
    """
    real_git = shutil.which("git") or "/usr/bin/git"
    stub = fake_bin / "git"
    stub.write_text(f"""#!/usr/bin/env bash
if printf '%s\\n' "$@" | grep -qx 'diff' && printf '%s\\n' "$@" | grep -q -- '--name-only'; then
  exit {rc}
fi
exec "{real_git}" "$@"
""")
    stub.chmod(0o755)


# ---------------------------------------------------------------------------
# Runner principale
# ---------------------------------------------------------------------------

def _locale_utf8() -> str | None:
    """V-2 #124/#125: un locale UTF-8 disponibile (dove un byte non UTF-8 attaccato a un IP
    lo nasconde a grep/git grep senza LC_ALL=C). None se il sistema non ne ha."""
    try:
        r = subprocess.run(["locale", "-a"], capture_output=True, text=True)
    except OSError:
        return None
    disponibili = {l.strip().lower().replace("utf8", "utf-8") for l in r.stdout.splitlines()}
    for loc in ("C.UTF-8", "en_US.UTF-8"):
        if loc.lower() in disponibili:
            return loc
    return None


def _esigi_locale_utf8() -> str:
    """V-3 verifica esterna #134: dove il locale UTF-8 è garantito (CI,
    GAS_TEST_LOCALE_UTF8_ATTESO=1) un locale mancante è un FAIL, non uno SKIP che
    lascerebbe la CI verde senza aver provato nulla."""
    loc = _locale_utf8()
    if loc is None:
        if os.environ.get("GAS_TEST_LOCALE_UTF8_ATTESO") == "1":
            pytest.fail("locale UTF-8 atteso (GAS_TEST_LOCALE_UTF8_ATTESO=1) ma assente")
        pytest.skip("nessun locale UTF-8 sul sistema")
    return loc


def _esigi_nomi_non_utf8(cartella: Path) -> None:
    """Il filesystem accetta un nome di file con un byte non UTF-8? APFS (macOS) no:
    rifiuta con EILSEQ e il test non potrebbe nemmeno creare il caso → SKIP. Dove il
    caso è garantito (CI Linux, GAS_TEST_LOCALE_UTF8_ATTESO=1) un rifiuto è un FAIL."""
    sonda = cartella / "sonda_nome_\udce9"
    try:
        sonda.write_text("x")
    except (OSError, UnicodeEncodeError) as e:
        if os.environ.get("GAS_TEST_LOCALE_UTF8_ATTESO") == "1":
            pytest.fail(f"nomi di file non UTF-8 attesi ma rifiutati dal filesystem: {e}")
        pytest.skip(f"il filesystem rifiuta nomi di file non UTF-8 (es. APFS): {e}")
    sonda.unlink()


def _run(repo: Path, fake_bin: Path, args: list[str] | None = None) -> subprocess.CompletedProcess:
    env = {
        **os.environ,
        "GAS_REPO_DIR": str(repo),
        "PATH": str(fake_bin) + ":" + os.environ.get("PATH", ""),
    }
    cmd = ["bash", str(GASMERGE)] + (args if args is not None else ["123"])
    # errors="replace": il gate IP stampa le righe bloccate così come sono (anche non UTF-8).
    return subprocess.run(cmd, env=env, capture_output=True, text=True, errors="replace")


def _run_with_stdin(
    repo: Path, fake_bin: Path, args: list[str] | None = None, stdin_data: str = ""
) -> subprocess.CompletedProcess:
    """Come _run, ma inietta stdin_data nel processo (per superare `read -r ANS`)."""
    env = {
        **os.environ,
        "GAS_REPO_DIR": str(repo),
        "PATH": str(fake_bin) + ":" + os.environ.get("PATH", ""),
    }
    cmd = ["bash", str(GASMERGE)] + (args if args is not None else ["123"])
    return subprocess.run(cmd, env=env, capture_output=True, text=True, input=stdin_data)


class TestFileTemporaneo:
    """R-153-2: il JSON della PR va in un file dal nome davvero casuale. Con le X non in
    fondo al template BSD mktemp crea il nome letterale: un file rimasto da un'esecuzione
    interrotta faceva uscire ogni gasmerge successivo con "File exists"."""

    def test_nome_casuale_e_residuo_letterale_non_blocca(self, tmp_path):
        work, _ = _setup_with_origin(tmp_path)
        tmpd = tmp_path / "tmpd"
        tmpd.mkdir()
        (tmpd / "gaspr.XXXXXX.json").write_text("")  # residui col nome letterale
        (tmpd / "gaspr.XXXXXX").write_text("")
        fake_bin = tmp_path / "bin"
        fake_bin.mkdir()
        log = tmp_path / "percorsi.log"
        stub = fake_bin / "gh"
        stub.write_text(f"""#!/usr/bin/env bash
case "$*" in
  *"headRefName,title,state"*)
    printf '%s\\n' "$GASPR_JSON" >> "{log}"
    printf '{{"headRefName":"feat","title":"T","state":"CLOSED"}}\\n' > "$GASPR_JSON"
    exit 0 ;;
  *) exit 0 ;;
esac
""")
        stub.chmod(0o755)
        env = {**os.environ, "GAS_REPO_DIR": str(work), "TMPDIR": str(tmpd),
               "PATH": f"{fake_bin}:{os.environ['PATH']}"}
        for _ in range(2):
            r = subprocess.run(["bash", str(GASMERGE), "123"], env=env,
                               capture_output=True, text=True)
            assert "File exists" not in r.stdout + r.stderr, r.stderr
            assert "BLOCCO: PR #123 è CLOSED" in r.stdout, r.stdout + r.stderr
        percorsi = log.read_text().split()
        assert len(percorsi) == 2 and percorsi[0] != percorsi[1], percorsi
        for p in percorsi:
            assert Path(p).parent == tmpd and "XXXXXX" not in Path(p).name, p
            assert not Path(p).exists(), f"il trap EXIT doveva rimuovere {p}"

    def test_mktemp_fallito_ferma_subito(self, tmp_path):
        """mktemp fallito (TMPDIR inesistente) → errore esplicito, gh mai chiamato."""
        work, _ = _setup_with_origin(tmp_path)
        fake_bin = tmp_path / "bin"
        fake_bin.mkdir()
        chiamate = tmp_path / "gh.log"
        stub = fake_bin / "gh"
        stub.write_text(f'#!/usr/bin/env bash\necho "$*" >> "{chiamate}"\nexit 0\n')
        stub.chmod(0o755)
        env = {**os.environ, "GAS_REPO_DIR": str(work), "TMPDIR": str(tmp_path / "manca"),
               "PATH": f"{fake_bin}:{os.environ['PATH']}"}
        r = subprocess.run(["bash", str(GASMERGE), "123"], env=env,
                           capture_output=True, text=True)
        assert r.returncode != 0, r.stdout
        assert "ERRORE: mktemp fallito" in r.stdout, r.stdout + r.stderr
        assert not chiamate.exists(), chiamate.read_text()


# ---------------------------------------------------------------------------
# Fetta 1c — validazione argomento PR
# ---------------------------------------------------------------------------

class TestArgValidation:
    """T-gasmerge-a/b: argomento assente o non numerico → exit 2."""

    def test_no_arg_exits_2(self, tmp_path):
        """Nessun argomento → exit 2, testo d'uso su stderr, nessun numero di parametro."""
        fake_bin = tmp_path / "bin"
        fake_bin.mkdir()
        result = _run(tmp_path, fake_bin, args=[])
        assert result.returncode == 2, (
            f"Atteso exit 2, got {result.returncode}; stderr={result.stderr!r}"
        )
        assert "uso:" in result.stderr, f"Testo d'uso atteso su stderr: {result.stderr!r}"
        # vecchio script stampava "bash: 1: uso:..." con il numero del parametro
        assert result.stderr.strip().startswith("uso:"), (
            f"stderr deve iniziare con 'uso:', non con junk bash: {result.stderr!r}"
        )

    def test_non_numeric_arg_exits_2(self, tmp_path):
        """Argomento non numerico → exit 2, argomento citato nel messaggio."""
        fake_bin = tmp_path / "bin"
        fake_bin.mkdir()
        result = _run(tmp_path, fake_bin, args=["abc"])
        assert result.returncode == 2, (
            f"Atteso exit 2, got {result.returncode}; stderr={result.stderr!r}"
        )
        assert "uso:" in result.stderr, f"Testo d'uso atteso su stderr: {result.stderr!r}"
        assert "abc" in result.stderr, (
            f"L'argomento errato deve essere citato nel messaggio: {result.stderr!r}"
        )


# ---------------------------------------------------------------------------
# Fetta 1b — jq functional check
# ---------------------------------------------------------------------------

class TestJqCheck:
    """T-gasmerge-c: jq presente ma rotto → exit non-zero con messaggio esplicito."""

    def test_broken_jq_exits_with_message(self, tmp_path):
        """jq assente/rotto → exit != 0, messaggio errore che menziona jq.

        Lo stub jq è presente in PATH (command -v passerebbe) ma fallisce su
        jq --version: distingue presence-check da functional-check (fetta 1b).
        """
        fake_bin = tmp_path / "bin"
        fake_bin.mkdir()
        _make_stub_jq_broken(fake_bin)
        result = _run(tmp_path, fake_bin, args=["42"])
        assert result.returncode != 0, (
            f"Atteso exit non-zero con jq rotto, got 0; stdout={result.stdout!r}"
        )
        assert "jq" in result.stdout.lower(), (
            f"Messaggio errore deve menzionare 'jq': stdout={result.stdout!r}"
        )
        assert "ERRORE" in result.stdout, (
            f"Messaggio deve contenere 'ERRORE': {result.stdout!r}"
        )


# ---------------------------------------------------------------------------
# PR state check (presente anche in vecchio script — test di regressione)
# ---------------------------------------------------------------------------

class TestPRState:
    """T-gasmerge-d: PR non OPEN → BLOCCO (guard già in vecchio script)."""

    def test_pr_not_open_blocks(self, tmp_path):
        """PR MERGED → BLOCCO, exit non-zero."""
        work, _ = _setup_with_origin(tmp_path)
        fake_bin = tmp_path / "bin"
        fake_bin.mkdir()
        _make_stub_gh(fake_bin, state="MERGED")
        result = _run(work, fake_bin)
        assert result.returncode != 0, (
            f"Atteso exit non-zero, got 0; stdout={result.stdout!r}"
        )
        assert "BLOCCO" in result.stdout and "MERGED" in result.stdout, (
            f"Output deve contenere BLOCCO e MERGED: {result.stdout!r}"
        )


# ---------------------------------------------------------------------------
# Fetta 2a — git grep fail-closed
# ---------------------------------------------------------------------------

class TestIPGuard:
    """T-gasmerge-e/f: invariante IP fail-closed su tutto l'albero."""

    def test_git_grep_error_blocks(self, tmp_path):
        """git grep esce rc=2 (errore reale) → BLOCCO, non '0 match OK'.

        Vecchio script: git grep dentro un `if` — rc=2 trattato come nessun match.
        """
        work, _ = _setup_with_origin(tmp_path)
        fake_bin = tmp_path / "bin"
        fake_bin.mkdir()
        _make_stub_gh(fake_bin)
        _make_stub_git_grep_fail(fake_bin, rc=2)
        result = _run(work, fake_bin)
        assert result.returncode != 0, (
            f"Atteso exit non-zero con git grep rc=2, got 0; stdout={result.stdout!r}"
        )
        assert "BLOCCO" in result.stdout, f"Atteso BLOCCO: {result.stdout!r}"
        # R-151-1: si ferma SUBITO al gate IP (non basta rc≠0: lezione #150).
        assert "--- FILE DI MOTORE ---" not in result.stdout, result.stdout
        assert "0 match OK" not in result.stdout, (
            f"'0 match OK' non deve apparire quando git grep fallisce: {result.stdout!r}"
        )

    def test_ip_outside_reports_blocks(self, tmp_path):
        """IP in README.md (fuori da reports/) → BLOCCO con match stampato.

        Vecchio script: git grep limitato a -- reports/ → 0 match → '0 match OK'.
        """
        bare = tmp_path / "bare"
        bare.mkdir()
        subprocess.run(["git", "init", "--bare", str(bare)], check=True, capture_output=True)

        work = tmp_path / "work"
        _init_repo(work)
        subprocess.run(["git", "remote", "add", "origin", str(bare)],
                       cwd=work, check=True, capture_output=True)
        subprocess.run(["git", "push", "origin", "main"], cwd=work, check=True, capture_output=True)
        subprocess.run(["git", "checkout", "-b", "feat"], cwd=work, check=True, capture_output=True)

        # IP in README.md — fuori da reports/
        (work / "README.md").write_text("server: 192.168.1.100\n")  # gasmerge-ip-ok
        subprocess.run(["git", "add", "README.md"], cwd=work, check=True, capture_output=True)
        subprocess.run(["git", "commit", "-m", "add ip"], cwd=work, check=True, capture_output=True)
        subprocess.run(["git", "push", "origin", "feat"], cwd=work, check=True, capture_output=True)
        subprocess.run(["git", "checkout", "main"], cwd=work, check=True, capture_output=True)

        fake_bin = tmp_path / "bin"
        fake_bin.mkdir()
        _make_stub_gh(fake_bin)
        result = _run(work, fake_bin)
        assert result.returncode != 0, (
            f"Atteso exit non-zero con IP nel branch, got 0; stdout={result.stdout!r}"
        )
        assert "BLOCCO" in result.stdout and "IP" in result.stdout, (
            f"Output deve contenere BLOCCO e IP: {result.stdout!r}"
        )
        assert "192.168.1.100" in result.stdout, (  # gasmerge-ip-ok
            f"Match IP deve essere stampato: {result.stdout!r}"
        )
        # V-1 verifica #125: il ramo "IP non allowlistati" deve FERMARE gasmerge,
        # non solo stampare BLOCCO (lezione #150: rc≠0 non basta).
        assert "--- FILE DI MOTORE ---" not in result.stdout, result.stdout


# ---------------------------------------------------------------------------
# Fetta 2c — git diff fail-closed
# ---------------------------------------------------------------------------

class TestDiffGuard:
    """T-gasmerge-g: git diff --name-only fail-closed."""

    def test_git_diff_name_only_error_blocks(self, tmp_path):
        """git diff --name-only esce rc=5 → BLOCCA, non 'nessuno (doc-only)'.

        Vecchio script: '|| true' maschera l'errore di git diff.
        """
        work, _ = _setup_with_origin(tmp_path)
        fake_bin = tmp_path / "bin"
        fake_bin.mkdir()
        _make_stub_gh(fake_bin)
        _make_stub_git_diff_name_only_fail(fake_bin, rc=5)
        result = _run(work, fake_bin)
        assert result.returncode != 0, (
            f"Atteso exit non-zero con git diff rc=5, got 0; stdout={result.stdout!r}"
        )
        assert "BLOCCO" in result.stdout, f"Atteso BLOCCO: {result.stdout!r}"
        assert "nessuno (doc-only)" not in result.stdout, (
            f"'nessuno (doc-only)' non deve apparire quando git diff fallisce: {result.stdout!r}"
        )


# ---------------------------------------------------------------------------
# R-144-1 / V-1 verifica esterna PR #121 — promemoria dal perimetro di review
# ---------------------------------------------------------------------------

class TestPerimetroPromemoria:
    """gasmerge legge .claude/perimetro_review.txt (main ∪ branch), non una regex propria."""

    def _repo(self, tmp_path: Path, perimetro: str | None, files: dict[str, str],
              perimetro_branch: str | None = None) -> Path:
        bare = tmp_path / "bare"
        bare.mkdir()
        subprocess.run(["git", "init", "--bare", str(bare)], check=True, capture_output=True)
        work = tmp_path / "work"
        _init_repo(work)
        if perimetro is not None:
            (work / ".claude").mkdir()
            (work / ".claude" / "perimetro_review.txt").write_text(perimetro)
            subprocess.run(["git", "add", "-A"], cwd=work, check=True, capture_output=True)
            subprocess.run(["git", "commit", "-m", "perimetro"], cwd=work,
                           check=True, capture_output=True)
        subprocess.run(["git", "remote", "add", "origin", str(bare)],
                       cwd=work, check=True, capture_output=True)
        subprocess.run(["git", "push", "origin", "main"], cwd=work, check=True, capture_output=True)
        subprocess.run(["git", "checkout", "-b", "feat"], cwd=work, check=True, capture_output=True)
        for name, content in files.items():
            (work / name).parent.mkdir(parents=True, exist_ok=True)
            (work / name).write_text(content)
        if perimetro_branch is not None:
            (work / ".claude").mkdir(exist_ok=True)
            (work / ".claude" / "perimetro_review.txt").write_text(perimetro_branch)
        subprocess.run(["git", "add", "-A"], cwd=work, check=True, capture_output=True)
        subprocess.run(["git", "commit", "-m", "modifica"], cwd=work, check=True, capture_output=True)
        subprocess.run(["git", "push", "origin", "feat"], cwd=work, check=True, capture_output=True)
        subprocess.run(["git", "checkout", "main"], cwd=work, check=True, capture_output=True)
        return work

    def _sezione(self, tmp_path: Path, work: Path) -> str:
        fake_bin = tmp_path / "bin"
        fake_bin.mkdir()
        _make_stub_gh(fake_bin)
        out = _run_with_stdin(work, fake_bin, stdin_data="\n").stdout
        assert "--- FILE DI MOTORE ---" in out, out
        return out.split("--- FILE DI MOTORE ---", 1)[1].split("--- PROVENIENZA SCRIPT ---", 1)[0]

    def test_voce_esatta_del_perimetro_e_motore(self, tmp_path):
        """gas_identity.md (fuori dalla vecchia regex) è nel perimetro → promemoria."""
        work = self._repo(tmp_path, "gas.py\ngas_identity.md\nclients/\n",
                          {"gas_identity.md": "x\n", "clients/voice/a.py": "y\n"})
        sez = self._sezione(tmp_path, work)
        assert "gas_identity.md" in sez and "clients/voice/a.py" in sez, sez
        assert "PERIMETRO DI REVIEW" in sez and "doc-only" not in sez, sez

    def test_path_non_utf8_non_nasconde_il_motore(self, tmp_path, monkeypatch):
        """R-167-1: in locale UTF-8 un path che finisce con un byte non UTF-8 si mangiava
        il newline in `read` e il file di motore seguente spariva dal promemoria."""
        loc = _esigi_locale_utf8()
        monkeypatch.setenv("LC_ALL", loc)
        _esigi_nomi_non_utf8(tmp_path)
        # "a\udce9" = byte 0xE9 nel nome (surrogateescape del filesystem POSIX).
        work = self._repo(tmp_path, "gas.py\n", {"a\udce9": "x\n", "gas.py": "y\n"})
        sez = self._sezione(tmp_path, work)
        assert "\ngas.py\n" in sez and "doc-only" not in sez, repr(sez)

    def test_fuori_perimetro_e_doc_only(self, tmp_path):
        work = self._repo(tmp_path, "gas.py  # motore\nclients/\n",
                          {"docs/nota.md": "x\n", "clientsX.md": "y\n"})
        sez = self._sezione(tmp_path, work)
        assert "nessuno (doc-only)" in sez, sez

    def test_branch_che_restringe_non_si_declassa(self, tmp_path):
        """Il branch toglie gas_identity.md dal perimetro: conta ancora la versione di main."""
        work = self._repo(tmp_path, "gas_identity.md\n", {"gas_identity.md": "x\n"},
                          perimetro_branch="gas.py\n")
        sez = self._sezione(tmp_path, work)
        assert "gas_identity.md" in sez and "doc-only" not in sez, sez

    def test_rename_fuori_perimetro_resta_motore(self, tmp_path):
        """R-145-1: git mv gas_identity.md → docs/x.md non diventa 'doc-only'."""
        work = self._repo(tmp_path, "gas_identity.md\n", {"docs/altro.md": "z\n"})
        (work / "gas_identity.md").write_text("a\n" * 20)
        subprocess.run(["git", "add", "gas_identity.md"], cwd=work, check=True, capture_output=True)
        subprocess.run(["git", "commit", "-m", "identity"], cwd=work, check=True, capture_output=True)
        subprocess.run(["git", "push", "origin", "main"], cwd=work, check=True, capture_output=True)
        subprocess.run(["git", "checkout", "feat"], cwd=work, check=True, capture_output=True)
        subprocess.run(["git", "merge", "-q", "main"], cwd=work, check=True, capture_output=True)
        subprocess.run(["git", "mv", "gas_identity.md", "docs/x.md"], cwd=work,
                       check=True, capture_output=True)
        subprocess.run(["git", "commit", "-m", "rename"], cwd=work, check=True, capture_output=True)
        subprocess.run(["git", "push", "origin", "feat"], cwd=work, check=True, capture_output=True)
        subprocess.run(["git", "checkout", "main"], cwd=work, check=True, capture_output=True)
        sez = self._sezione(tmp_path, work)
        assert "gas_identity.md" in sez and "doc-only" not in sez, sez

    def test_nome_non_ascii_nel_perimetro(self, tmp_path):
        """R-145-1: clients/caffè.py non viene quotato e resta nel perimetro."""
        work = self._repo(tmp_path, "clients/\n", {"clients/caffè.py": "x\n"})
        sez = self._sezione(tmp_path, work)
        assert "clients/caffè.py" in sez and "doc-only" not in sez, sez

    @pytest.mark.parametrize("nome", ["GAS.py", "Modules/x.py"])
    def test_maiuscole_nel_perimetro(self, tmp_path, nome):
        """Bot #376 V-1: GAS.py o Modules/x.py contano come motore (disco del Mac
        case-insensitive), il promemoria per l'operatore compare."""
        work = self._repo(tmp_path, "gas.py\nmodules/\n", {nome: "x\n"})
        sez = self._sezione(tmp_path, work)
        assert nome in sez and "doc-only" not in sez, sez

    def test_tag_origin_main_non_dirotta_il_promemoria(self, tmp_path):
        """R-144-1 (verifica esterna #122): un tag "origin/main" sul branch non svuota il diff."""
        work = self._repo(tmp_path, "gas_identity.md\n", {"gas_identity.md": "x\n"})
        subprocess.run(["git", "tag", "origin/main", "refs/remotes/origin/feat"], cwd=work,
                       check=True, capture_output=True)
        sez = self._sezione(tmp_path, work)
        assert "gas_identity.md" in sez and "doc-only" not in sez, sez

    def test_nome_con_apice_nel_perimetro(self, tmp_path):
        """V-3 verifica esterna #122 bis: git quota i nomi con apice anche con
        quotePath=false; con -z il nome resta grezzo e il prefisso clients/ combacia."""
        work = self._repo(tmp_path, "clients/\n", {'clients/a"b.py': "x\n"})
        sez = self._sezione(tmp_path, work)
        assert 'clients/a"b.py' in sez and "doc-only" not in sez, sez

    def test_tag_origin_main_non_dirotta_il_perimetro(self, tmp_path):
        """R-147-2: il perimetro "di main" si legge da refs/remotes/origin/main. Un tag
        "origin/main" sul branch (che restringe il perimetro) non lo declassa."""
        work = self._repo(tmp_path, "gas_identity.md\n", {"gas_identity.md": "x\n"},
                          perimetro_branch="gas.py\n")
        subprocess.run(["git", "tag", "origin/main", "refs/remotes/origin/feat"], cwd=work,
                       check=True, capture_output=True)
        sez = self._sezione(tmp_path, work)
        assert "gas_identity.md" in sez and "doc-only" not in sez, sez

    def test_perimetro_assente_ogni_file_e_motore(self, tmp_path):
        work = self._repo(tmp_path, None, {"docs/nota.md": "x\n"})
        sez = self._sezione(tmp_path, work)
        assert "illeggibile" in sez and "docs/nota.md" in sez, sez
        assert "doc-only" not in sez, sez


class TestIPRefCompleto:
    """R-144-1 (verifica esterna #122, V-1): il gate IP scansiona refs/remotes/origin/<branch>."""

    def test_tag_omonimo_del_branch_non_aggira_il_gate_ip(self, tmp_path):
        work, _ = _setup_with_origin(tmp_path)
        subprocess.run(["git", "checkout", "feat"], cwd=work, check=True, capture_output=True)
        (work / "x.py").write_text('HOST = "8.8.8.8"\n')  # gasmerge-ip-ok
        subprocess.run(["git", "add", "x.py"], cwd=work, check=True, capture_output=True)
        subprocess.run(["git", "commit", "-m", "ip"], cwd=work, check=True, capture_output=True)
        subprocess.run(["git", "push", "origin", "feat"], cwd=work, check=True, capture_output=True)
        subprocess.run(["git", "checkout", "main"], cwd=work, check=True, capture_output=True)
        # Tag "origin/feat" sul main pulito: col ref abbreviato vincerebbe su refs/remotes/.
        subprocess.run(["git", "tag", "origin/feat", "main"], cwd=work,
                       check=True, capture_output=True)
        fake_bin = tmp_path / "bin"
        fake_bin.mkdir()
        _make_stub_gh(fake_bin)
        result = _run(work, fake_bin)
        assert result.returncode != 0, result.stdout
        assert "BLOCCO: trovati IP non allowlistati" in result.stdout, result.stdout

    def test_branch_locale_pulito_non_maschera_origin_con_ip(self, tmp_path):
        """V-2 verifica #126: si mergia origin/<branch>, quindi il gate IP legge quel tree
        e non refs/heads/<branch> (qui pulito, mentre origin contiene l'IP)."""
        work, _ = _setup_with_origin(tmp_path)
        subprocess.run(["git", "checkout", "feat"], cwd=work, check=True, capture_output=True)
        (work / "x.py").write_text('HOST = "8.8.8.8"\n')  # gasmerge-ip-ok
        subprocess.run(["git", "add", "x.py"], cwd=work, check=True, capture_output=True)
        subprocess.run(["git", "commit", "-m", "ip"], cwd=work, check=True, capture_output=True)
        subprocess.run(["git", "push", "origin", "feat"], cwd=work, check=True, capture_output=True)
        subprocess.run(["git", "reset", "--hard", "HEAD~1"], cwd=work, check=True,
                       capture_output=True)
        subprocess.run(["git", "checkout", "main"], cwd=work, check=True, capture_output=True)
        fake_bin = tmp_path / "bin"
        fake_bin.mkdir()
        _make_stub_gh(fake_bin)
        result = _run(work, fake_bin)
        assert result.returncode != 0, result.stdout
        assert "BLOCCO: trovati IP non allowlistati" in result.stdout, result.stdout
        assert "--- FILE DI MOTORE ---" not in result.stdout, result.stdout

    def test_push_durante_attesa_ci_visto_dal_gate(self, tmp_path):
        """V-3 verifica #126 + V-3 #127: un push al branch durante l'attesa CI non passa.
        Il secondo `git fetch --prune` lo vede, e il ref non coincide più con la head
        catturata all'inizio (i check verdi erano di un altro commit): BLOCCO prima del
        gate IP."""
        work, bare = _setup_with_origin(tmp_path)
        altro = tmp_path / "altro"
        subprocess.run(["git", "clone", "-q", "-b", "feat", str(bare), str(altro)],
                       check=True, capture_output=True)
        (altro / "x.py").write_text('HOST = "8.8.8.8"\n')  # gasmerge-ip-ok
        subprocess.run(["git", "add", "x.py"], cwd=altro, check=True, capture_output=True)
        subprocess.run(["git", "-c", "user.email=t@t.invalid", "-c", "user.name=T",
                        "commit", "-m", "ip"], cwd=altro, check=True, capture_output=True)
        fake_bin = tmp_path / "bin"
        fake_bin.mkdir()
        _make_stub_gh(fake_bin, on_watch=f'git -C "{altro}" push -q origin feat >/dev/null 2>&1')
        result = _run(work, fake_bin)
        assert result.returncode != 0, result.stdout
        assert "BLOCCO: head cambiata durante l'attesa CI" in result.stdout, result.stdout
        assert "--- FILE DI MOTORE ---" not in result.stdout, result.stdout


class TestIPAllowlistSoloContenuto:
    """R-147-1 (verifica esterna #122 bis, V-1): il marker gasmerge-ip-ok vale solo nel
    CONTENUTO della riga, non nel prefisso `<ref>:<path>:` stampato da git grep."""

    def _branch_con_ip(self, tmp_path: Path, branch: str, filename: str) -> Path:
        work, _ = _setup_with_origin(tmp_path, branch=branch)
        subprocess.run(["git", "checkout", branch], cwd=work, check=True, capture_output=True)
        (work / filename).parent.mkdir(parents=True, exist_ok=True)
        (work / filename).write_text('HOST = "8.8.8.8"\n')  # gasmerge-ip-ok
        subprocess.run(["git", "add", "-A"], cwd=work, check=True, capture_output=True)
        subprocess.run(["git", "commit", "-m", "ip"], cwd=work, check=True, capture_output=True)
        subprocess.run(["git", "push", "origin", branch], cwd=work, check=True, capture_output=True)
        subprocess.run(["git", "checkout", "main"], cwd=work, check=True, capture_output=True)
        return work

    def _assert_blocca(self, tmp_path: Path, work: Path, branch: str) -> None:
        fake_bin = tmp_path / "bin"
        fake_bin.mkdir()
        _make_stub_gh(fake_bin, head_ref=branch)
        result = _run(work, fake_bin)
        assert result.returncode != 0, result.stdout
        assert "BLOCCO: trovati IP non allowlistati" in result.stdout, result.stdout

    def test_branch_avvelenato_non_allowlista(self, tmp_path):
        work = self._branch_con_ip(tmp_path, "fix/gasmerge-ip-ok", "x.py")
        self._assert_blocca(tmp_path, work, "fix/gasmerge-ip-ok")

    def test_path_avvelenato_non_allowlista(self, tmp_path):
        work = self._branch_con_ip(tmp_path, "feat", "docs/gasmerge-ip-ok.py")
        self._assert_blocca(tmp_path, work, "feat")

    def test_errore_della_grep_allowlist_blocca(self, tmp_path):
        """R-148-1: se la seconda git grep (quella con --and --not) fallisce, il gate
        NON deve concludere "tutti allowlistati": BLOCCO fail-closed."""
        work = self._branch_con_ip(tmp_path, "feat", "x.py")
        fake_bin = tmp_path / "bin"
        fake_bin.mkdir()
        _make_stub_gh(fake_bin)
        real_git = shutil.which("git") or "/usr/bin/git"
        stub = fake_bin / "git"
        stub.write_text(f"""#!/usr/bin/env bash
if [ "$1" = "grep" ] && printf '%s\\n' "$@" | grep -qx -- '--and'; then exit 2; fi
exec "{real_git}" "$@"
""")
        stub.chmod(0o755)
        result = _run(work, fake_bin)
        assert result.returncode != 0, result.stdout
        assert "BLOCCO: git grep (allowlist)" in result.stdout, result.stdout
        assert "allowlistati (gasmerge-ip-ok) — OK" not in result.stdout, result.stdout


class TestIPTreeUnico:
    """R-148-2 (verifica esterna #123, V-1): le due git grep leggono lo stesso tree; se il
    ref si sposta fra l'una e l'altra (IP a un'altra riga) il gate resta chiuso."""

    def test_ref_spostato_fra_le_due_grep_blocca(self, tmp_path):
        work, _ = _setup_with_origin(tmp_path)
        subprocess.run(["git", "checkout", "feat"], cwd=work, check=True, capture_output=True)
        (work / "x.py").write_text('HOST = "8.8.8.8"\n')  # gasmerge-ip-ok
        subprocess.run(["git", "add", "x.py"], cwd=work, check=True, capture_output=True)
        subprocess.run(["git", "commit", "-m", "ip"], cwd=work, check=True, capture_output=True)
        subprocess.run(["git", "push", "origin", "feat"], cwd=work, check=True, capture_output=True)
        (work / "x.py").write_text('\n\nHOST = "8.8.8.8"\n')  # gasmerge-ip-ok
        subprocess.run(["git", "commit", "-qam", "sposta"], cwd=work, check=True, capture_output=True)
        spostato = subprocess.run(["git", "rev-parse", "HEAD"], cwd=work, check=True,
                                  capture_output=True, text=True).stdout.strip()
        subprocess.run(["git", "checkout", "main"], cwd=work, check=True, capture_output=True)
        fake_bin = tmp_path / "bin"
        fake_bin.mkdir()
        _make_stub_gh(fake_bin)
        real_git = shutil.which("git") or "/usr/bin/git"
        stub = fake_bin / "git"
        stub.write_text(f"""#!/usr/bin/env bash
if [ "$1" = "grep" ] && ! printf '%s\\n' "$@" | grep -qx -- '--and'; then
  "{real_git}" "$@"; rc=$?
  "{real_git}" update-ref refs/remotes/origin/feat {spostato}
  exit $rc
fi
exec "{real_git}" "$@"
""")
        stub.chmod(0o755)
        result = _run(work, fake_bin)
        assert result.returncode != 0, result.stdout
        assert "BLOCCO: trovati IP non allowlistati" in result.stdout, result.stdout


class TestIPTreeNonRisolvibile:
    """R-148-2 / G9 review #149: rev-parse del tree fallisce → BLOCCO subito."""

    def test_tree_non_risolvibile_blocca_subito(self, tmp_path):
        work, _ = _setup_with_origin(tmp_path)
        fake_bin = tmp_path / "bin"
        fake_bin.mkdir()
        _make_stub_gh(fake_bin)
        real_git = shutil.which("git") or "/usr/bin/git"
        stub = fake_bin / "git"
        stub.write_text(f"""#!/usr/bin/env bash
if [ "$1" = "rev-parse" ] && printf '%s\\n' "$@" | grep -q '\\^{{tree}}'; then exit 1; fi
exec "{real_git}" "$@"
""")
        stub.chmod(0o755)
        result = _run(work, fake_bin)
        assert result.returncode != 0, result.stdout
        assert "non risolvibile" in result.stdout, result.stdout
        assert "git grep uscito con codice" not in result.stdout, result.stdout


class TestIPErroreFiltro:
    """V-1(c) verifica #124: il filtro `grep -Fx` della allowlist fallisce → BLOCCO
    subito, senza arrivare al promemoria né alla conferma."""

    def test_errore_filtro_allowlist_blocca(self, tmp_path):
        work, _ = _setup_with_origin(tmp_path)
        subprocess.run(["git", "checkout", "feat"], cwd=work, check=True, capture_output=True)
        (work / "x.py").write_text('HOST = "8.8.8.8"\n')  # gasmerge-ip-ok
        subprocess.run(["git", "add", "x.py"], cwd=work, check=True, capture_output=True)
        subprocess.run(["git", "commit", "-m", "ip"], cwd=work, check=True, capture_output=True)
        subprocess.run(["git", "push", "origin", "feat"], cwd=work, check=True, capture_output=True)
        subprocess.run(["git", "checkout", "main"], cwd=work, check=True, capture_output=True)
        fake_bin = tmp_path / "bin"
        fake_bin.mkdir()
        _make_stub_gh(fake_bin)
        real_grep = shutil.which("grep") or "/usr/bin/grep"
        stub = fake_bin / "grep"
        stub.write_text(
            "#!/usr/bin/env bash\n"
            "for a in \"$@\"; do [ \"$a\" = -Fx ] && exit 2; done\n"
            f"exec \"{real_grep}\" \"$@\"\n")
        stub.chmod(0o755)
        result = _run(work, fake_bin)
        assert result.returncode != 0, result.stdout
        assert "BLOCCO: errore nel filtro allowlist (rc=2)" in result.stdout, result.stdout
        assert "--- FILE DI MOTORE ---" not in result.stdout, result.stdout


class TestIPFileBinariENonUtf8:
    """R-148-3: il gate IP vede anche file binari (-a) e righe non UTF-8 (LC_ALL=C)."""

    def _branch_con_bytes(self, tmp_path: Path, data: bytes) -> Path:
        work, _ = _setup_with_origin(tmp_path)
        subprocess.run(["git", "checkout", "feat"], cwd=work, check=True, capture_output=True)
        (work / "a.bin").write_bytes(data)
        subprocess.run(["git", "add", "-A"], cwd=work, check=True, capture_output=True)
        subprocess.run(["git", "commit", "-m", "bytes"], cwd=work, check=True, capture_output=True)
        subprocess.run(["git", "push", "origin", "feat"], cwd=work, check=True, capture_output=True)
        subprocess.run(["git", "checkout", "main"], cwd=work, check=True, capture_output=True)
        return work

    def _assert_blocca(self, tmp_path: Path, work: Path) -> None:
        fake_bin = tmp_path / "bin"
        fake_bin.mkdir()
        _make_stub_gh(fake_bin)
        result = _run(work, fake_bin)
        assert result.returncode != 0, result.stdout
        assert "BLOCCO: trovati IP non allowlistati" in result.stdout, result.stdout

    def test_file_binario_con_ip(self, tmp_path):
        work = self._branch_con_bytes(tmp_path, b"\x00\x01host 8.8.8.8\n")  # gasmerge-ip-ok
        self._assert_blocca(tmp_path, work)

    def test_riga_latin1_con_ip(self, tmp_path):
        work = self._branch_con_bytes(tmp_path, b"caf\xe9 8.8.8.8\n")  # gasmerge-ip-ok
        self._assert_blocca(tmp_path, work)

    @pytest.mark.parametrize("data", [
        b"caf\xe98.8.8.8\n",            # gasmerge-ip-ok
        b"8.8.8.8\xe9\n",               # gasmerge-ip-ok
    ])
    def test_byte_latin1_attaccato_all_ip_in_locale_utf8(self, tmp_path, monkeypatch, data):
        """V-2 #125 (discriminazione su glibc): in locale UTF-8 un byte non UTF-8 ATTACCATO
        all'IP non è un separatore per git grep/grep e l'IP sparisce (fail-open). Solo
        LC_ALL=C nel gate lo vede: togliendolo questo test fallisce."""
        loc = _esigi_locale_utf8()
        monkeypatch.setenv("LC_ALL", loc)
        work = self._branch_con_bytes(tmp_path, data)
        fake_bin = tmp_path / "bin"
        fake_bin.mkdir()
        _make_stub_gh(fake_bin)
        result = _run(work, fake_bin)
        assert result.returncode != 0, result.stdout
        assert "BLOCCO: trovati IP non allowlistati" in result.stdout, result.stdout
        # La riga bloccata va mostrata (grep -Fx in UTF-8 stamperebbe "binary file matches").
        assert "8.8.8.8" in result.stdout, result.stdout  # gasmerge-ip-ok


# ---------------------------------------------------------------------------
# Fette F1/F2 — marker IP allowlist + TOCTOU
# ---------------------------------------------------------------------------

class TestIPAllowlist:
    """Invariante IP con marker gasmerge-ip-ok: deny-by-default, allowlist esplicita."""

    def _make_repo_with_ip_file(
        self, tmp_path: Path, file_content: str, filename: str = "README.md"
    ) -> tuple[Path, Path]:
        """Crea bare+work con un file contenente una riga IP sul branch feat."""
        bare = tmp_path / "bare"
        bare.mkdir()
        subprocess.run(["git", "init", "--bare", str(bare)], check=True, capture_output=True)
        work = tmp_path / "work"
        _init_repo(work)
        subprocess.run(["git", "remote", "add", "origin", str(bare)],
                       cwd=work, check=True, capture_output=True)
        subprocess.run(["git", "push", "origin", "main"], cwd=work, check=True, capture_output=True)
        subprocess.run(["git", "checkout", "-b", "feat"], cwd=work, check=True, capture_output=True)
        target = work / filename
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(file_content)
        subprocess.run(["git", "add", str(filename)], cwd=work, check=True, capture_output=True)
        subprocess.run(["git", "commit", "-m", "add file with ip"],
                       cwd=work, check=True, capture_output=True)
        subprocess.run(["git", "push", "origin", "feat"],
                       cwd=work, check=True, capture_output=True)
        subprocess.run(["git", "checkout", "main"], cwd=work, check=True, capture_output=True)
        return work, bare

    def test_ip_with_marker_passes(self, tmp_path):
        """IP + marker gasmerge-ip-ok sulla stessa riga del file → invariante PASSA.

        La riga nel repo ha '1.0.0.0 # gasmerge-ip-ok': il filtro la riconosce
        come vouch umano e la esclude. Il gate produce il messaggio allowlistat*.
        """
        work, _ = self._make_repo_with_ip_file(
            tmp_path,
            "server: 1.0.0.0 # gasmerge-ip-ok\n",  # gasmerge-ip-ok
            "reports/example.md",
        )
        fake_bin = tmp_path / "bin"
        fake_bin.mkdir()
        _make_stub_gh(fake_bin)
        # Script arriverà al prompt di conferma: stdin EOF → ANNULLATO, ma il gate IP
        # ha già stampato il messaggio di allowlist prima di quel punto.
        result = _run(work, fake_bin)
        assert "Tutti gli IP sono allowlistati" in result.stdout, (
            f"IP marcato deve produrre messaggio allowlist: stdout={result.stdout!r}"
        )
        assert "BLOCCO: trovati IP" not in result.stdout, (
            f"IP marcato non deve bloccare: stdout={result.stdout!r}"
        )

    def test_ip_without_marker_blocks(self, tmp_path):
        """IP senza marker → BLOCCO anche se l'indirizzo è di documentazione."""
        work, _ = self._make_repo_with_ip_file(
            tmp_path,
            "gateway: 1.0.0.0\n",  # gasmerge-ip-ok
        )
        fake_bin = tmp_path / "bin"
        fake_bin.mkdir()
        _make_stub_gh(fake_bin)
        result = _run(work, fake_bin)
        assert result.returncode != 0, (
            f"Atteso exit non-zero con IP non marcato, got 0; stdout={result.stdout!r}"
        )
        assert "BLOCCO" in result.stdout, f"Atteso BLOCCO: {result.stdout!r}"
        assert "1.0.0.0" in result.stdout, (  # gasmerge-ip-ok
            f"Match IP non marcato deve essere stampato: {result.stdout!r}"
        )

    def test_public_ip_without_marker_blocks(self, tmp_path):
        """IP pubblico RFC5737 senza marker → BLOCCO."""
        work, _ = self._make_repo_with_ip_file(
            tmp_path,
            "remote: 203.0.113.9\n",  # gasmerge-ip-ok
        )
        fake_bin = tmp_path / "bin"
        fake_bin.mkdir()
        _make_stub_gh(fake_bin)
        result = _run(work, fake_bin)
        assert result.returncode != 0, (
            f"Atteso exit non-zero con IP pubblico, got 0; stdout={result.stdout!r}"
        )
        assert "BLOCCO" in result.stdout, f"Atteso BLOCCO: {result.stdout!r}"
        assert "203.0.113.9" in result.stdout, (  # gasmerge-ip-ok
            f"Match IP pubblico deve essere stampato: {result.stdout!r}"
        )


# ---------------------------------------------------------------------------
# Loopback exemption (fetta loopback-ok)
# ---------------------------------------------------------------------------

class TestLoopbackExemption:
    """Invariante IP: 127.x.x.x sempre esente; righe miste e altri indirizzi bloccano."""

    def _make_repo_with_ip_file(
        self, tmp_path: Path, file_content: str, filename: str = "README.md"
    ) -> tuple[Path, Path]:
        bare = tmp_path / "bare"
        bare.mkdir()
        subprocess.run(["git", "init", "--bare", str(bare)], check=True, capture_output=True)
        work = tmp_path / "work"
        _init_repo(work)
        subprocess.run(["git", "remote", "add", "origin", str(bare)],
                       cwd=work, check=True, capture_output=True)
        subprocess.run(["git", "push", "origin", "main"], cwd=work, check=True, capture_output=True)
        subprocess.run(["git", "checkout", "-b", "feat"], cwd=work, check=True, capture_output=True)
        target = work / filename
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(file_content)
        subprocess.run(["git", "add", str(filename)], cwd=work, check=True, capture_output=True)
        subprocess.run(["git", "commit", "-m", "add file with ip"],
                       cwd=work, check=True, capture_output=True)
        subprocess.run(["git", "push", "origin", "feat"],
                       cwd=work, check=True, capture_output=True)
        subprocess.run(["git", "checkout", "main"], cwd=work, check=True, capture_output=True)
        return work, bare

    def test_loopback_127_0_0_1_passes(self, tmp_path):
        """Test 1: solo un loopback (127.x) nel branch → invariante IP NON blocca."""
        work, _ = self._make_repo_with_ip_file(tmp_path, "host: 127.0.0.1\n")  # gasmerge-ip-ok
        fake_bin = tmp_path / "bin"
        fake_bin.mkdir()
        _make_stub_gh(fake_bin)
        result = _run(work, fake_bin)
        assert "BLOCCO: trovati IP" not in result.stdout, (
            f"IP loopback non deve bloccare: stdout={result.stdout!r}"
        )
        assert "loopback" in result.stdout, (
            f"Atteso messaggio loopback: stdout={result.stdout!r}"
        )

    def test_due_loopback_sulla_stessa_riga_passa(self, tmp_path):
        """V-2 verifica #125: due 127.x sulla stessa riga → esente (sed con flag g)."""
        work, _ = self._make_repo_with_ip_file(tmp_path, "a: 127.0.0.1 b: 127.0.0.2\n")
        fake_bin = tmp_path / "bin"
        fake_bin.mkdir()
        _make_stub_gh(fake_bin)
        result = _run(work, fake_bin)
        assert "BLOCCO: trovati IP" not in result.stdout, result.stdout
        assert "Tutti gli IP sono loopback" in result.stdout, result.stdout

    @pytest.mark.parametrize("riga", [
        "host: 8.8.8.8 \n",          # spazio finale    # gasmerge-ip-ok
        "host: 8.8.8.8\t\n",        # tab finale       # gasmerge-ip-ok
        "  host: 8.8.8.8\n",         # spazio iniziale  # gasmerge-ip-ok
        "path a\\b host 8.8.8.8\n",  # backslash        # gasmerge-ip-ok
    ])
    def test_riga_con_spazi_o_backslash_blocca(self, tmp_path, riga):
        """R-153-1: la riga confrontata con -Fx deve restare identica a quella di git grep
        (`IFS= read -r`): spazi ai bordi o backslash non devono far passare l'IP."""
        work, _ = self._make_repo_with_ip_file(tmp_path, riga)
        fake_bin = tmp_path / "bin"
        fake_bin.mkdir()
        _make_stub_gh(fake_bin)
        result = _run(work, fake_bin)
        assert "BLOCCO: trovati IP non allowlistati" in result.stdout, result.stdout
        assert "--- FILE DI MOTORE ---" not in result.stdout, result.stdout

    @pytest.mark.parametrize("riga", [
        "connect to 8.8.8.8.\n",              # punto di fine frase  # gasmerge-ip-ok
        "url 8.8.8.8.nip.io\n",               # <IP>.dominio         # gasmerge-ip-ok
        "host.8.8.8.8\n",                     # dominio.<IP>         # gasmerge-ip-ok
        ".8.8.8.8\n",                         # punto a inizio riga  # gasmerge-ip-ok
        "a 127.0.0.1 b 8.8.8.8.\n",           # loopback + IP.       # gasmerge-ip-ok
        "a 127.0.0.1 b host.8.8.8.8\n",       # loopback + .IP       # gasmerge-ip-ok
        "8.8.8.8.nip.io\n",                   # inizio riga + .dom   # gasmerge-ip-ok
    ])
    def test_ip_adiacente_a_un_punto_blocca(self, tmp_path, riga):
        """R-155-1 (review #155, verifica esterna #127 V-1): un IP con un punto subito prima
        o subito dopo (non seguito/preceduto da cifra) è un IP e va bloccato."""
        work, _ = self._make_repo_with_ip_file(tmp_path, riga)
        fake_bin = tmp_path / "bin"
        fake_bin.mkdir()
        _make_stub_gh(fake_bin)
        result = _run(work, fake_bin)
        assert "BLOCCO: trovati IP non allowlistati" in result.stdout, result.stdout
        assert "--- FILE DI MOTORE ---" not in result.stdout, result.stdout

    @pytest.mark.parametrize("riga,atteso", [
        ("versione 1.2.3.4.5\n", "0 IP trovati — OK"),
        ("bind 127.0.0.1 v1.2.3.4.5\n", "Tutti gli IP sono loopback"),
        ("bind 127.0.0.1.\n", "Tutti gli IP sono loopback"),
    ])
    def test_cinque_componenti_non_e_un_ip(self, tmp_path, riga, atteso):
        """R-155-1: le ancore restano: "1.2.3.4.5" non è un IP (punto adiacente a una cifra)."""
        work, _ = self._make_repo_with_ip_file(tmp_path, riga)
        fake_bin = tmp_path / "bin"
        fake_bin.mkdir()
        _make_stub_gh(fake_bin)
        result = _run(work, fake_bin)
        assert "BLOCCO: trovati IP" not in result.stdout, result.stdout
        assert atteso in result.stdout, result.stdout

    def test_loopback_127_0_0_53_passes(self, tmp_path):
        """Test 2: solo un loopback non-canonico nel branch → NON blocca."""
        work, _ = self._make_repo_with_ip_file(tmp_path, "dns: 127.0.0.53\n")  # gasmerge-ip-ok
        fake_bin = tmp_path / "bin"
        fake_bin.mkdir()
        _make_stub_gh(fake_bin)
        result = _run(work, fake_bin)
        assert "BLOCCO: trovati IP" not in result.stdout, (
            f"IP loopback non-canonico non deve bloccare: stdout={result.stdout!r}"
        )
        assert "loopback" in result.stdout, (
            f"Atteso messaggio loopback: stdout={result.stdout!r}"
        )

    def test_0_0_0_0_still_blocks(self, tmp_path):
        """Test 3: zero-route (non loopback) → BLOCCA ancora."""
        work, _ = self._make_repo_with_ip_file(tmp_path, "bind: 0.0.0.0\n")  # gasmerge-ip-ok
        fake_bin = tmp_path / "bin"
        fake_bin.mkdir()
        _make_stub_gh(fake_bin)
        result = _run(work, fake_bin)
        assert result.returncode != 0, (
            f"IP zero-route deve bloccare: stdout={result.stdout!r}"
        )
        assert "BLOCCO" in result.stdout, f"Atteso BLOCCO: {result.stdout!r}"

    def test_public_ip_still_blocks(self, tmp_path):
        """Test 4: IP pubblico senza marker → BLOCCA ancora."""
        work, _ = self._make_repo_with_ip_file(tmp_path, "remote: 93.42.17.8\n")  # gasmerge-ip-ok
        fake_bin = tmp_path / "bin"
        fake_bin.mkdir()
        _make_stub_gh(fake_bin)
        result = _run(work, fake_bin)
        assert result.returncode != 0, (
            f"IP pubblico deve bloccare: stdout={result.stdout!r}"
        )
        assert "BLOCCO" in result.stdout, f"Atteso BLOCCO: {result.stdout!r}"

    def test_mixed_loopback_and_public_blocks(self, tmp_path):
        """Test 5 (CRITICO): riga con loopback E IP pubblico → BLOCCA ancora.

        Il loopback non deve mascherare l'IP non-loopback sulla stessa riga.
        """
        work, _ = self._make_repo_with_ip_file(
            tmp_path, "fallback: 127.0.0.1 remote: 93.42.17.8\n"  # gasmerge-ip-ok
        )
        fake_bin = tmp_path / "bin"
        fake_bin.mkdir()
        _make_stub_gh(fake_bin)
        result = _run(work, fake_bin)
        assert result.returncode != 0, (
            f"Riga mista (loopback + IP pubblico) deve bloccare: stdout={result.stdout!r}"
        )
        assert "BLOCCO" in result.stdout, f"Atteso BLOCCO: {result.stdout!r}"

    def test_public_ip_with_marker_still_passes(self, tmp_path):
        """Test 6: IP pubblico + marker gasmerge-ip-ok → NON blocca (marker ancora valido)."""
        work, _ = self._make_repo_with_ip_file(
            tmp_path, "remote: 93.42.17.8 # gasmerge-ip-ok\n"
        )
        fake_bin = tmp_path / "bin"
        fake_bin.mkdir()
        _make_stub_gh(fake_bin)
        result = _run(work, fake_bin)
        assert "BLOCCO: trovati IP" not in result.stdout, (
            f"IP marcato non deve bloccare: stdout={result.stdout!r}"
        )
        assert "allowlistati" in result.stdout, (
            f"Atteso messaggio allowlist: stdout={result.stdout!r}"
        )

    def test_no_ip_regression_passes(self, tmp_path):
        """Test 7: regressione — branch senza IP continua a passare il gate IP."""
        work, _ = _setup_with_origin(tmp_path)
        fake_bin = tmp_path / "bin"
        fake_bin.mkdir()
        _make_stub_gh(fake_bin)
        result = _run(work, fake_bin)
        assert "BLOCCO: trovati IP" not in result.stdout, (
            f"Branch senza IP non deve bloccare: stdout={result.stdout!r}"
        )
        assert "0 IP trovati" in result.stdout, (
            f"Atteso '0 IP trovati': stdout={result.stdout!r}"
        )


def _make_stub_gh_recording_merge(fake_bin: Path, merge_log: Path, sha: str,
                                  rules: str = "[]", runs: str = '{"check_runs":[]}',
                                  rules_rc: int = 0, runs_rc: int = 0,
                                  token_admin: bool = False) -> None:
    """Stub gh: headRefOid sempre identico (head invariata), pr merge registra argomenti.

    Il merge_log viene scritto SOLO quando gh riceve 'pr merge': se il file non esiste
    dopo l'esecuzione, il merge non è stato chiamato. Se esiste, il test può asserire
    che --match-head-commit <sha> compaia come coppia negli argomenti registrati.
    """
    stub = fake_bin / "gh"
    merge_log_path = str(merge_log)
    (fake_bin / "rules.json").write_text(rules)
    (fake_bin / "runs.json").write_text(runs)
    # G-3 fase 2: /keys risponde 200 se il token amministra, 404 se è quello dell'agente
    # (con ruolo admin dell'utente sul repo → OK verificato).
    keys = "exit 0" if token_admin else "echo 'gh: Not Found (HTTP 404)' >&2; exit 1"
    stub.write_text(f"""#!/usr/bin/env bash
case "$*" in
  *"/keys"*)
    {keys} ;;
  *"permissions.admin"*)
    echo true; exit 0 ;;
  *"rules/branches/main"*)
    cat "{fake_bin}/rules.json"; exit {rules_rc} ;;
  *"/check-runs"*)
    printf '%s\\n' "$*" >> "{fake_bin}/runs.log"
    cat "{fake_bin}/runs.json"; exit {runs_rc} ;;
  *"headRefName,title,state"*)
    printf '{{"headRefName":"feat","title":"Test PR","state":"OPEN"}}\\n' > "$GASPR_JSON"
    exit 0 ;;
  *"--watch"*)
    exit 0 ;;
  *"name,bucket"*)
    printf '%s\\n' '[{{"name":"unit-suite","bucket":"pass"}}]'
    exit 0 ;;
  *"headRefOid"*)
    echo "{sha}"
    exit 0 ;;
  *"pr merge"*)
    echo "$@" >> "{merge_log_path}"
    exit 0 ;;
  *)
    exit 0 ;;
esac
""")
    stub.chmod(0o755)


class TestTOCTOU:
    """TOCTOU: HEAD_SHA cambia tra cattura pre-read e ri-verifica post-read → BLOCCO."""

    def test_head_changed_during_confirm_blocks(self, tmp_path):
        """Stub gh stateful: 1ª headRefOid → SHA_A, 2ª → SHA_B → BLOCCO 'head cambiata'.

        La 1ª chiamata avviene alla cattura HEAD_SHA (dopo i controlli, prima del read).
        La 2ª avviene alla ri-verifica post-read. Stdin alimenta '123' al prompt.
        """
        work, _ = _setup_with_origin(tmp_path)
        fake_bin = tmp_path / "bin"
        fake_bin.mkdir()
        counter_file = tmp_path / "oid_counter"
        counter_file.write_text("0")
        counter_path = str(counter_file)
        stub = fake_bin / "gh"
        stub.write_text(f"""#!/usr/bin/env bash
case "$*" in
  *"headRefName,title,state"*)
    printf '{{"headRefName":"feat","title":"Test PR","state":"OPEN"}}\\n' > "$GASPR_JSON"
    exit 0 ;;
  *"--watch"*)
    exit 0 ;;
  *"name,bucket"*)
    printf '%s\\n' '[{{"name":"unit-suite","bucket":"pass"}}]'
    exit 0 ;;
  *"headRefOid"*)
    COUNT=$(cat "{counter_path}" 2>/dev/null || echo 0)
    if [ "$COUNT" = "0" ]; then
      git rev-parse refs/remotes/origin/feat
      echo "1" > "{counter_path}"
    else
      echo "bbb2222222222222222222222222222222222"
    fi
    exit 0 ;;
  *"pr merge"*)
    exit 0 ;;
  *)
    exit 0 ;;
esac
""")
        stub.chmod(0o755)
        # Passa "123" allo stdin così `read -r ANS` ottiene il numero PR e procede
        result = _run_with_stdin(work, fake_bin, stdin_data="123\n")
        assert result.returncode != 0, (
            f"Atteso exit non-zero con head cambiata, got 0; stdout={result.stdout!r}"
        )
        assert "BLOCCO" in result.stdout and "head cambiata" in result.stdout, (
            f"Atteso BLOCCO head cambiata: stdout={result.stdout!r}"
        )

    def test_new_head_empty_blocks_with_explicit_message(self, tmp_path):
        """FIX 1 — NEW_HEAD vuoto → BLOCCO esplicito 'vuoto', NON 'head cambiata'.

        Stub stateful: 1ª headRefOid → SHA valido (cattura pre-prompt), 2ª → stringa
        vuota (ri-lettura post-conferma). Senza il nuovo guard il TOCTOU check
        bloccherebbe comunque ma con il messaggio fuorviante 'head cambiata'; con il
        guard il blocco è esplicito prima del confronto TOCTOU.
        """
        work, _ = _setup_with_origin(tmp_path)
        fake_bin = tmp_path / "bin"
        fake_bin.mkdir()
        counter_file = tmp_path / "oid_counter2"
        counter_file.write_text("0")
        counter_path = str(counter_file)
        stub = fake_bin / "gh"
        stub.write_text(f"""#!/usr/bin/env bash
case "$*" in
  *"headRefName,title,state"*)
    printf '{{"headRefName":"feat","title":"Test PR","state":"OPEN"}}\\n' > "$GASPR_JSON"
    exit 0 ;;
  *"--watch"*)
    exit 0 ;;
  *"name,bucket"*)
    printf '%s\\n' '[{{"name":"unit-suite","bucket":"pass"}}]'
    exit 0 ;;
  *"headRefOid"*)
    COUNT=$(cat "{counter_path}" 2>/dev/null || echo 0)
    if [ "$COUNT" = "0" ]; then
      git rev-parse refs/remotes/origin/feat
      echo "1" > "{counter_path}"
    else
      echo ""
    fi
    exit 0 ;;
  *"pr merge"*)
    exit 0 ;;
  *)
    exit 0 ;;
esac
""")
        stub.chmod(0o755)
        result = _run_with_stdin(work, fake_bin, stdin_data="123\n")
        assert result.returncode != 0, (
            f"Atteso exit non-zero con NEW_HEAD vuoto, got 0; stdout={result.stdout!r}"
        )
        assert "BLOCCO" in result.stdout and "vuoto" in result.stdout, (
            f"Atteso BLOCCO con 'vuoto': stdout={result.stdout!r}"
        )
        assert "head cambiata" not in result.stdout, (
            f"Messaggio 'head cambiata' fuorviante per NEW_HEAD vuoto: {result.stdout!r}"
        )


# ---------------------------------------------------------------------------
# TOCTOU positivo: head invariata → --match-head-commit passato con SHA corretto
# ---------------------------------------------------------------------------

class TestTOCTOUPositive:
    """TOCTOU positivo: HEAD invariata → gh pr merge invocato CON --match-head-commit <SHA>.

    Il difetto che questo test cattura è --match-head-commit assente o SHA sbagliato.
    Un test che asserisce solo 'exit 0' non vale nulla: passerebbe anche se il flag
    sparisse. Il test legge il merge_log scritto dallo stub e verifica la coppia
    '--match-head-commit <SHA_atteso>' negli argomenti reali.
    """

    def test_head_unchanged_merge_uses_match_head_commit(self, tmp_path):
        """HEAD invariata → gh pr merge include --match-head-commit <SHA_atteso>.

        Lo stub restituisce sempre lo stesso SHA per headRefOid (head non cambia).
        Gli argomenti di pr merge vengono scritti su merge_log. Il test asserisce
        che '--match-head-commit <SHA>' compaia come coppia nel log.
        """
        work, _ = _setup_with_origin(tmp_path)
        self._SHA = _sha_feat(work)
        fake_bin = tmp_path / "bin"
        fake_bin.mkdir()
        merge_log = tmp_path / "merge_args.log"
        _make_stub_gh_recording_merge(fake_bin, merge_log, self._SHA)

        result = _run_with_stdin(work, fake_bin, stdin_data="123\n")

        assert result.returncode == 0, (
            f"Atteso exit 0 con head invariata, got {result.returncode}; "
            f"stdout={result.stdout!r}; stderr={result.stderr!r}"
        )
        assert merge_log.exists(), (
            f"Stub non ha scritto merge_log — 'pr merge' non è stato chiamato; "
            f"stdout={result.stdout!r}"
        )
        recorded = merge_log.read_text()
        assert f"--match-head-commit {self._SHA}" in recorded, (
            f"'--match-head-commit {self._SHA}' NON trovato negli argomenti di pr merge. "
            f"Registrato: {recorded!r}"
        )


def _sha_feat(work: Path) -> str:
    return subprocess.run(["git", "rev-parse", "refs/remotes/origin/feat"], cwd=work,
                          check=True, capture_output=True, text=True).stdout.strip()


# ---------------------------------------------------------------------------
# V-3 verifica esterna #127: la head si cattura all'inizio e deve essere il ref controllato
# ---------------------------------------------------------------------------

class TestHeadLegataAlRef:
    def test_head_diversa_dal_ref_blocca_subito(self, tmp_path):
        work, _ = _setup_with_origin(tmp_path)
        fake_bin = tmp_path / "bin"
        fake_bin.mkdir()
        merge_log = tmp_path / "merge.log"
        _make_stub_gh_recording_merge(fake_bin, merge_log, "f" * 40)
        r = _run_with_stdin(work, fake_bin, stdin_data="123\n")
        assert r.returncode != 0
        assert "non coincide con la head della PR" in r.stdout, r.stdout
        assert "--- CHECK CI ---" not in r.stdout and not merge_log.exists()

    def test_head_vuota_blocca_subito(self, tmp_path):
        work, _ = _setup_with_origin(tmp_path)
        fake_bin = tmp_path / "bin"
        fake_bin.mkdir()
        merge_log = tmp_path / "merge.log"
        _make_stub_gh_recording_merge(fake_bin, merge_log, "")
        r = _run_with_stdin(work, fake_bin, stdin_data="123\n")
        assert r.returncode != 0 and "HEAD_SHA vuoto" in r.stdout, r.stdout
        assert "--- CHECK CI ---" not in r.stdout and not merge_log.exists()


# ---------------------------------------------------------------------------
# Fetta B2: gasmerge --auto — merge senza prompt solo col check verifica-bot dell'App
# ---------------------------------------------------------------------------

_APP = 42
_REGOLE_OK = ('[{"type":"pull_request","parameters":{}},{"type":"required_status_checks",'
              '"parameters":{"required_status_checks":[{"context":"unit-suite"},'
              '{"context":"verifica-bot","integration_id":%d}]}}]' % _APP)


# Coda notte voce 7a: il titolo che il bot scrive SOLO per un APPROVATO senza finding o per i
# soli log di sessione (scripts/bot_esito.py, TITOLO_MERGE_AUTONOMO).
_TITOLO_AUTONOMO = "APPROVATA (check verifica-bot: success), merge autonomo consentito"
_TITOLO_RISERVE = "APPROVATA (check verifica-bot: success)"
_SENZA = object()


def _runs(*voci) -> str:
    """voci: (id, app_id, status, conclusion[, titolo]). Senza titolo: un success ha il
    titolo del merge autonomo (il caso pulito), gli altri esiti nessun output."""
    import json
    elenco = []
    for v in voci:
        i, a, st, c = v[:4]
        titolo = v[4] if len(v) > 4 else (_TITOLO_AUTONOMO if c == "success" else _SENZA)
        run = {"id": i, "app": {"id": a}, "status": st, "conclusion": c}
        if titolo is not _SENZA:
            run["output"] = {"title": titolo}
        elenco.append(run)
    return json.dumps({"total_count": len(elenco), "check_runs": elenco})


class TestMergeAutomatico:
    def _auto(self, tmp_path, rules=_REGOLE_OK, runs=None, rules_rc=0, runs_rc=0,
              args=None, stdin=""):
        work, _ = _setup_with_origin(tmp_path)
        sha = _sha_feat(work)
        fake_bin = tmp_path / "bin"
        fake_bin.mkdir()
        merge_log = tmp_path / "merge.log"
        if runs is None:
            runs = _runs((1, _APP, "completed", "success"))
        _make_stub_gh_recording_merge(fake_bin, merge_log, sha, rules, runs, rules_rc, runs_rc)
        r = _run_with_stdin(work, fake_bin, args=args or ["--auto", "123"], stdin_data=stdin)
        return r, merge_log, sha, fake_bin, work

    def test_success_dell_app_mergia_senza_prompt(self, tmp_path):
        r, merge_log, sha, fake_bin, _ = self._auto(tmp_path)
        assert r.returncode == 0, r.stdout + r.stderr
        assert "digita" not in r.stdout and "MERGE AUTOMATICO" in r.stdout
        assert f"--match-head-commit {sha}" in merge_log.read_text()
        # Il check si legge sullo SHA catturato all'inizio (V-3 #127), con lo storico intero.
        assert f"commits/{sha}/check-runs?check_name=verifica-bot&filter=all" in \
            (fake_bin / "runs.log").read_text()

    def test_senza_auto_il_prompt_resta(self, tmp_path):
        r, merge_log, *_ = self._auto(tmp_path, args=["123"], stdin="\n")
        assert r.returncode != 0 and "ANNULLATO" in r.stdout
        assert not merge_log.exists() and "--- VERIFICA-BOT" not in r.stdout

    @pytest.mark.parametrize("rules", [
        "[]",
        '[{"type":"required_status_checks","parameters":{"required_status_checks":'
        '[{"context":"unit-suite"}]}}]',
        # check richiesto ma da qualsiasi fonte: niente integration_id = niente App
        '[{"type":"required_status_checks","parameters":{"required_status_checks":'
        '[{"context":"verifica-bot"}]}}]',
        '[{"type":"required_status_checks","parameters":{"required_status_checks":'
        '[{"context":"verifica-bot","integration_id":"42; rm"}]}}]',
        "non json",
    ])
    def test_ruleset_senza_check_dell_app_blocca(self, tmp_path, rules):
        r, merge_log, *_ = self._auto(tmp_path, rules=rules)
        assert r.returncode != 0 and "setup F" in r.stdout, r.stdout
        assert not merge_log.exists()

    def test_regole_illeggibili_bloccano(self, tmp_path):
        r, merge_log, *_ = self._auto(tmp_path, rules_rc=1)
        assert r.returncode != 0 and "regole di main non leggibili" in r.stdout, r.stdout
        assert not merge_log.exists()

    @pytest.mark.parametrize("runs,atteso", [
        # G-2: un NO dell'App resta NO anche se un rilancio ha detto sì dopo.
        (_runs((1, _APP, "completed", "failure"), (2, _APP, "completed", "success")), "ha detto NO"),
        (_runs((2, _APP, "completed", "success"), (1, _APP, "completed", "failure")), "ha detto NO"),
        (_runs(), "nessun check"),
        # Un success di un'altra App (o di Actions) non conta.
        (_runs((1, 7, "completed", "success")), "nessun check"),
        (_runs((1, _APP, "completed", "neutral")), "neutral"),
        (_runs((1, _APP, "completed", "cancelled")), "cancelled"),
        (_runs((1, _APP, "completed", "success"), (2, _APP, "completed", "cancelled")), "cancelled"),
        (_runs((1, _APP, "in_progress", None)), "in corso"),
        ('{"total_count":101,"check_runs":[{"id":1,"app":{"id":42},"status":"completed",'
         '"conclusion":"success"}]}', "elenco troncato"),
        ("non json", "non leggibili"),
    ])
    def test_senza_success_dell_app_blocca(self, tmp_path, runs, atteso):
        r, merge_log, *_ = self._auto(tmp_path, runs=runs)
        assert r.returncode != 0 and "BLOCCO" in r.stdout and atteso in r.stdout, r.stdout
        assert not merge_log.exists()

    @pytest.mark.parametrize("runs", [
        # APPROVATO CON RISERVE (note BASSE/COSMETICHE): success, ma decide l'operatore
        _runs((1, _APP, "completed", "success", _TITOLO_RISERVE)),
        # check di prima della voce 7a, o senza output: niente merge alla cieca
        _runs((1, _APP, "completed", "success", _SENZA)),
        _runs((1, _APP, "completed", "success", None)),
        _runs((1, _APP, "completed", "success", "")),
        # titolo quasi uguale: vale solo quello esatto
        _runs((1, _APP, "completed", "success", _TITOLO_AUTONOMO + " ")),
        _runs((1, _APP, "completed", "success", _TITOLO_AUTONOMO.upper())),
        # il titolo che conta è quello dell'ULTIMO check dell'App, lo stesso del success
        _runs((1, _APP, "completed", "success", _TITOLO_AUTONOMO),
              (2, _APP, "completed", "success", _TITOLO_RISERVE)),
        # il titolo giusto messo da un'altra App non conta, prima o DOPO quello dell'App
        # (R-922CN-2: solo il secondo caso distingue il filtro sull'App)
        _runs((1, 7, "completed", "success", _TITOLO_AUTONOMO),
              (2, _APP, "completed", "success", _TITOLO_RISERVE)),
        _runs((1, _APP, "completed", "success", _TITOLO_RISERVE),
              (2, 7, "completed", "success", _TITOLO_AUTONOMO)),
    ])
    def test_success_con_riserve_non_mergia_da_solo(self, tmp_path, runs):
        """Coda notte voce 7a — CLAUDE.md §10: il success non basta, serve il verdetto
        APPROVATO senza finding (titolo del check del merge autonomo)."""
        r, merge_log, *_ = self._auto(tmp_path, runs=runs)
        assert r.returncode != 0 and "BLOCCO" in r.stdout and "decide l'operatore" in r.stdout, \
            r.stdout
        assert "CLAUDE.md §10" in r.stdout and not merge_log.exists()

    def test_titolo_autonomo_dopo_uno_con_riserve_mergia(self, tmp_path):
        """Un rilancio sullo stesso SHA con verdetto pulito: conta l'ultimo check dell'App."""
        runs = _runs((1, _APP, "completed", "success", _TITOLO_RISERVE),
                     (2, _APP, "completed", "success", _TITOLO_AUTONOMO))
        r, merge_log, *_ = self._auto(tmp_path, runs=runs)
        assert r.returncode == 0 and "merge autonomo consentito" in r.stdout, r.stdout
        assert merge_log.exists()

    def test_titolo_uguale_a_quello_del_bot(self):
        """Il titolo atteso da gasmerge è la costante del bot, carattere per carattere."""
        import sys
        sys.path.insert(0, str(GASMERGE.parent))
        import bot_esito
        assert bot_esito.TITOLO_MERGE_AUTONOMO == _TITOLO_AUTONOMO
        assert f'TITOLO_MERGE_AUTONOMO="{_TITOLO_AUTONOMO}"' in GASMERGE.read_text()

    def test_ultimo_success_dopo_un_annullato_mergia(self, tmp_path):
        runs = _runs((1, _APP, "completed", "cancelled"), (2, _APP, "completed", "success"))
        r, merge_log, *_ = self._auto(tmp_path, runs=runs)
        assert r.returncode == 0, r.stdout
        assert merge_log.exists()

    def test_check_illeggibili_bloccano(self, tmp_path):
        r, merge_log, *_ = self._auto(tmp_path, runs_rc=1)
        assert r.returncode != 0 and "non leggibili" in r.stdout, r.stdout
        assert not merge_log.exists()

    def test_gasmerge_locale_modificato_blocca(self, tmp_path):
        work, _ = _setup_with_origin(tmp_path)
        (work / "scripts").mkdir()
        (work / "scripts" / "gasmerge.sh").write_text("# modificato, non committato\n")
        fake_bin = tmp_path / "bin"
        fake_bin.mkdir()
        merge_log = tmp_path / "merge.log"
        _make_stub_gh_recording_merge(fake_bin, merge_log, _sha_feat(work), _REGOLE_OK,
                                      _runs((1, _APP, "completed", "success")))
        r = _run_with_stdin(work, fake_bin, args=["--auto", "123"])
        assert r.returncode != 0 and "gasmerge modificato e non committato" in r.stdout, r.stdout
        assert not merge_log.exists()

    @pytest.mark.parametrize("args", [["--auto"], ["--auto", "x"], ["123", "456"],
                                      ["--auto", "123", "x"], ["123", "--auto"]])
    def test_uso_errato(self, tmp_path, args):
        work, _ = _setup_with_origin(tmp_path)
        fake_bin = tmp_path / "bin"
        fake_bin.mkdir()
        r = _run(work, fake_bin, args=args)
        assert r.returncode == 2 and "uso: gasmerge [--auto]" in r.stderr, r.stderr


# ---------------------------------------------------------------------------
# G-3 (agente non admin) — fase "solo avviso": scripts/avviso_token_admin.sh
# ---------------------------------------------------------------------------

AVVISO_G3 = GASMERGE.parent / "avviso_token_admin.sh"


def _run_avviso_g3(tmp_path: Path, gh_body: str | None) -> subprocess.CompletedProcess:
    """gh_body = corpo bash del gh finto (None = gh assente dal PATH)."""
    fake_bin = tmp_path / "bin"
    fake_bin.mkdir()
    for b in ("bash", "grep", "printf", "env"):
        real = shutil.which(b)
        if real:
            (fake_bin / b).symlink_to(real)
    if gh_body is not None:
        (fake_bin / "gh").write_text("#!/usr/bin/env bash\nprintf '%s\\n' \"$*\" >> \"$GH_LOG\"\n"
                                     + gh_body + "\n")
        (fake_bin / "gh").chmod(0o755)
    env = {"PATH": str(fake_bin), "GH_LOG": str(tmp_path / "gh.log"), "HOME": str(tmp_path)}
    return subprocess.run([shutil.which("bash"), str(AVVISO_G3)], env=env,
                          capture_output=True, text=True, cwd=tmp_path)


class TestAvvisoTokenAdmin:
    def test_token_che_amministra_avvisa(self, tmp_path):
        r = _run_avviso_g3(tmp_path, "exit 0")
        assert r.returncode == 0 and "AVVISO G-3" in r.stderr and "AMMINISTRA" in r.stderr, r.stderr
        # La sonda è l'endpoint che richiede Administration, non permissions.admin (ruolo).
        assert "repos/{owner}/{repo}/keys" in (tmp_path / "gh.log").read_text()

    @pytest.mark.parametrize("codice", ["403", "404"])
    def test_token_senza_administration_ok(self, tmp_path, codice):
        # /keys negato, ma il repo è visibile → il token non amministra.
        r = _run_avviso_g3(tmp_path, 'case "$*" in *"/keys"*) '
                           f"echo 'gh: Resource not accessible (HTTP {codice})' >&2; exit 1 ;; "
                           '*) echo true; exit 0 ;; esac')
        assert r.returncode == 0 and "OK" in r.stderr and "AVVISO" not in r.stderr, r.stderr

    def test_repo_visibile_ma_non_dell_operatore_non_e_ok(self, tmp_path):
        """R-188-1: GH_REPO/remote verso un repo altrui pubblico: /keys 404, repo 200 con
        permissions.admin false → niente OK."""
        r = _run_avviso_g3(tmp_path, 'case "$*" in *"/keys"*) '
                           "echo 'gh: Not Found (HTTP 404)' >&2; exit 1 ;; "
                           '*) echo false; exit 0 ;; esac')
        assert r.returncode == 0 and "non verificabili" in r.stderr and "OK" not in r.stderr, r.stderr

    @pytest.mark.parametrize("codice", ["403", "404"])
    def test_repo_non_visibile_non_e_ok(self, tmp_path, codice):
        """V-1 verifica esterna #138: repo sbagliato (fork, GH_REPO) o blocco SSO → anche il
        repo risponde errore: niente falso OK."""
        r = _run_avviso_g3(tmp_path, f"echo 'gh: Not Found (HTTP {codice})' >&2; exit 1")
        assert r.returncode == 0 and "non verificabili" in r.stderr and "OK" not in r.stderr, r.stderr

    @pytest.mark.parametrize("errore", ["error connecting to api.github.com",
                                        "gh: Server Error (HTTP 500)", "",
                                        "gh: API rate limit exceeded for user (HTTP 403)"])
    def test_errore_non_verificabile(self, tmp_path, errore):
        r = _run_avviso_g3(tmp_path, f"echo '{errore}' >&2; exit 1")
        assert r.returncode == 0 and "non verificabili" in r.stderr, r.stderr

    def test_gh_assente(self, tmp_path):
        r = _run_avviso_g3(tmp_path, None)
        assert r.returncode == 0 and "gh assente" in r.stderr, r.stderr

    def test_gasmerge_chiama_l_avviso_senza_bloccare(self, tmp_path):
        """Solo avviso: con un token che amministra, gasmerge prosegue (qui fino al prompt)."""
        work, _ = _setup_with_origin(tmp_path)
        fake_bin = tmp_path / "gbin"
        fake_bin.mkdir()
        _make_stub_gh(fake_bin)          # il ramo di default risponde 0 → "amministra"
        r = _run_with_stdin(work, fake_bin, stdin_data="\n")
        assert "AVVISO G-3" in r.stderr and "AMMINISTRA" in r.stderr, r.stderr
        assert "=== PR #123" in r.stdout, r.stdout   # è andato avanti

    @pytest.mark.parametrize("gh_body,atteso", [
        ("exit 0", 1),                                                   # amministra
        ("echo 'gh: Server Error (HTTP 500)' >&2; exit 1", 1),           # non verificabile
        ('case "$*" in *"/keys"*) echo \'gh: Not Found (HTTP 404)\' >&2; exit 1 ;; '
         '*) echo true; exit 0 ;; esac', 0),                             # OK verificato
    ])
    def test_blocco_esce_1_tranne_ok(self, tmp_path, gh_body, atteso):
        """G-3 fase 2: con --blocco esce 0 SOLO sull'OK verificato."""
        fake_bin = tmp_path / "bin"
        fake_bin.mkdir()
        for b in ("bash", "grep", "printf", "env"):
            real = shutil.which(b)
            if real:
                (fake_bin / b).symlink_to(real)
        (fake_bin / "gh").write_text("#!/usr/bin/env bash\n" + gh_body + "\n")
        (fake_bin / "gh").chmod(0o755)
        r = subprocess.run([shutil.which("bash"), str(AVVISO_G3), "--blocco"],
                           env={"PATH": str(fake_bin), "HOME": str(tmp_path)},
                           capture_output=True, text=True, cwd=tmp_path)
        assert r.returncode == atteso, r.stderr

    def test_blocco_non_si_apre_con_ok_nell_ambiente(self, tmp_path):
        """Bot #207 V-1: OK=1 esportato non deve far passare un token che amministra."""
        fake_bin = tmp_path / "bin"
        fake_bin.mkdir()
        for b in ("bash", "grep", "printf", "env"):
            real = shutil.which(b)
            if real:
                (fake_bin / b).symlink_to(real)
        (fake_bin / "gh").write_text("#!/usr/bin/env bash\nexit 0\n")
        (fake_bin / "gh").chmod(0o755)
        r = subprocess.run([shutil.which("bash"), str(AVVISO_G3), "--blocco"],
                           env={"PATH": str(fake_bin), "HOME": str(tmp_path), "OK": "1"},
                           capture_output=True, text=True, cwd=tmp_path)
        assert r.returncode == 1 and "AMMINISTRA" in r.stderr, r.stderr

    def test_gasmerge_auto_blocca_se_manca_lo_script(self, tmp_path):
        """Bot #207 V-3: --auto senza avviso_token_admin.sh accanto a gasmerge → BLOCCO."""
        work, _ = _setup_with_origin(tmp_path)
        fake_bin = tmp_path / "bin"
        fake_bin.mkdir()
        merge_log = tmp_path / "merge.log"
        _make_stub_gh_recording_merge(fake_bin, merge_log, _sha_feat(work), _REGOLE_OK,
                                      _runs((1, _APP, "completed", "success")))
        solo = tmp_path / "solo"
        solo.mkdir()
        shutil.copy(GASMERGE, solo / "gasmerge.sh")       # senza avviso_token_admin.sh
        env = {**os.environ, "GAS_REPO_DIR": str(work),
               "PATH": str(fake_bin) + ":" + os.environ.get("PATH", "")}
        r = subprocess.run(["bash", str(solo / "gasmerge.sh"), "--auto", "123"], env=env,
                           input="", capture_output=True, text=True, cwd=tmp_path)
        assert r.returncode != 0 and "BLOCCO: G-3" in r.stdout and "assente" in r.stdout, \
            r.stdout + r.stderr
        assert not merge_log.exists()

    @pytest.mark.parametrize("args", [["--Blocco"], ["x", "--blocco"], ["--blocco", "x"]])
    def test_argomento_sconosciuto_esce_2(self, tmp_path, args):
        """Verifica esterna #207 V-2: un refuso nel flag non passa in silenzio."""
        r = subprocess.run([shutil.which("bash"), str(AVVISO_G3), *args],
                           env={"PATH": "/nonexistent", "HOME": str(tmp_path)},
                           capture_output=True, text=True, cwd=tmp_path)
        assert r.returncode == 2 and "uso:" in r.stderr, r.stderr

    def test_blocco_gh_assente_esce_1(self, tmp_path):
        fake_bin = tmp_path / "bin"
        fake_bin.mkdir()
        for b in ("bash", "grep", "printf", "env"):
            real = shutil.which(b)
            if real:
                (fake_bin / b).symlink_to(real)
        r = subprocess.run([shutil.which("bash"), str(AVVISO_G3), "--blocco"],
                           env={"PATH": str(fake_bin), "HOME": str(tmp_path)},
                           capture_output=True, text=True, cwd=tmp_path)
        assert r.returncode == 1 and "gh assente" in r.stderr, r.stderr

    def test_gasmerge_auto_blocca_col_token_admin(self, tmp_path):
        """G-3 fase 2 (decisione operatore 2026-10-14): --auto col token che amministra → BLOCCO,
        nessun merge, anche se il bot è success."""
        work, _ = _setup_with_origin(tmp_path)
        fake_bin = tmp_path / "bin"
        fake_bin.mkdir()
        merge_log = tmp_path / "merge.log"
        _make_stub_gh_recording_merge(fake_bin, merge_log, _sha_feat(work), _REGOLE_OK,
                                      _runs((1, _APP, "completed", "success")), token_admin=True)
        r = _run_with_stdin(work, fake_bin, args=["--auto", "123"])
        assert r.returncode != 0 and "BLOCCO: G-3" in r.stdout, r.stdout + r.stderr
        assert not merge_log.exists()

    def test_gasmerge_via_symlink_trova_l_avviso(self, tmp_path):
        """R-186-1: l'uso reale è il symlink ~/bin/gasmerge; l'avviso va trovato lo stesso."""
        work, _ = _setup_with_origin(tmp_path)
        fake_bin = tmp_path / "gbin"
        fake_bin.mkdir()
        _make_stub_gh(fake_bin)
        link_dir = tmp_path / "home_bin"
        link_dir.mkdir()
        (link_dir / "gasmerge").symlink_to(GASMERGE)
        env = {**os.environ, "GAS_REPO_DIR": str(work),
               "PATH": str(fake_bin) + ":" + os.environ.get("PATH", "")}
        r = subprocess.run(["bash", str(link_dir / "gasmerge"), "123"], env=env, input="\n",
                           capture_output=True, text=True, cwd=tmp_path)
        assert "AMMINISTRA" in r.stderr and "assente" not in r.stderr, r.stderr


class TestTimeoutSulMac:
    """Audit 11 nov B1: `timeout` non esiste su macOS (rc 127): gasmerge deve funzionare anche
    senza, con gtimeout o con perl alarm."""

    @staticmethod
    def _path_senza_timeout(tmp_path: Path) -> Path:
        """Una cartella con tutti gli eseguibili del PATH tranne timeout/gtimeout (come il Mac)."""
        senza = tmp_path / "senza_timeout"
        senza.mkdir()
        for d in os.environ.get("PATH", "").split(":"):
            try:
                voci = list(Path(d).iterdir())
            except OSError:
                continue
            for f in voci:
                if f.name in ("timeout", "gtimeout") or (senza / f.name).exists():
                    continue
                if f.is_file() and os.access(f, os.X_OK):
                    (senza / f.name).symlink_to(f)
        return senza

    def test_senza_timeout_usa_perl_e_prosegue(self, tmp_path):
        work = TestPerimetroPromemoria()._repo(tmp_path, "gas.py\n", {"gas.py": "x = 1\n"})
        fake_bin = tmp_path / "bin"
        fake_bin.mkdir()
        _make_stub_gh(fake_bin, ci_rc=0)
        senza = self._path_senza_timeout(tmp_path)
        assert not (senza / "timeout").exists() and (senza / "perl").exists()
        env = {**os.environ, "GAS_REPO_DIR": str(work), "PATH": f"{fake_bin}:{senza}"}
        r = subprocess.run(["bash", str(GASMERGE), "123"], env=env, capture_output=True,
                           text=True, input="\n")
        out = r.stdout + r.stderr
        assert "codice 127" not in out and "timeout: command not found" not in out, out
        assert "--- FILE DI MOTORE ---" in out, out

    def test_ripiego_perl_ferma_un_figlio_che_ignora_sigalrm(self, tmp_path):
        """Review #766-M1: gh (Go) ignora SIGALRM. Il ripiego perl deve uccidere il figlio
        allo scadere ed uscire 124, passare il codice del figlio e dare 127 se non parte."""
        import re
        import time as _t
        testo = GASMERGE.read_text(encoding="utf-8")
        m = re.search(r"else TMO=\(perl -e '(.*?)' 900\); fi", testo, re.S)
        assert m, "ripiego perl non trovato in gasmerge.sh"
        prog = m.group(1)
        t0 = _t.monotonic()
        r = subprocess.run(["perl", "-e", prog, "1", "perl", "-e",
                            '$SIG{ALRM}="IGNORE"; sleep 8'], capture_output=True)
        assert r.returncode == 124 and _t.monotonic() - t0 < 6, (r.returncode, _t.monotonic() - t0)
        r = subprocess.run(["perl", "-e", prog, "5", "sh", "-c", "exit 8"], capture_output=True)
        assert r.returncode == 8
        r = subprocess.run(["perl", "-e", prog, "5", str(tmp_path / "non_esiste")],
                           capture_output=True)
        assert r.returncode == 127

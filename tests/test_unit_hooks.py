"""Tests per .claude/hooks/session_end.sh, scrivi_rep.sh, review_gate.sh e promemoria_end.sh."""
import json
import os
import re
import shutil
import subprocess
import sys
from pathlib import Path

import pytest

HOOK = Path(__file__).parent.parent / ".claude" / "hooks" / "session_end.sh"
SCRIVI_REP_HOOK = Path(__file__).parent.parent / ".claude" / "hooks" / "scrivi_rep.sh"
REVIEW_GATE_HOOK = Path(__file__).parent.parent / ".claude" / "hooks" / "review_gate.sh"
HASH_DIFF_SCRIPT = Path(__file__).parent.parent / "scripts" / "hash_diff_staged.sh"
PROMEMORIA_HOOK = Path(__file__).parent.parent / ".claude" / "hooks" / "promemoria_end.sh"


def _init_repo(path: Path) -> None:
    """Init un repo git minimale con un commit su main."""
    subprocess.run(["git", "init", str(path)], check=True, capture_output=True)
    # Forza branch "main" anche su git < 2.28
    subprocess.run(
        ["git", "symbolic-ref", "HEAD", "refs/heads/main"],
        cwd=path, check=True, capture_output=True,
    )
    subprocess.run(
        ["git", "config", "user.email", "test@test.invalid"],
        cwd=path, check=True, capture_output=True,
    )
    subprocess.run(
        ["git", "config", "user.name", "Test"],
        cwd=path, check=True, capture_output=True,
    )
    (path / "README.md").write_text("init\n")
    subprocess.run(["git", "add", "README.md"], cwd=path, check=True, capture_output=True)
    subprocess.run(
        ["git", "commit", "-m", "init"],
        cwd=path, check=True, capture_output=True,
    )


def _run_hook(repo: Path) -> subprocess.CompletedProcess:
    env = {**os.environ, "GAS_REPO_DIR": str(repo)}
    env.pop("CLAUDE_PROJECT_DIR", None)
    return subprocess.run(
        ["bash", str(HOOK)],
        env=env,
        capture_output=True,
        text=True,
    )


def _commit_count(repo: Path) -> int:
    r = subprocess.run(
        ["git", "rev-list", "--count", "HEAD"],
        cwd=repo, capture_output=True, text=True, check=True,
    )
    return int(r.stdout.strip())


def _add_allowlist_file(repo: Path) -> None:
    """Crea reports/test_report.md e .gas_history.json (entrambi nell'allowlist dell'hook).

    .gas_history.json deve esistere altrimenti git add fallisce su tutti i path
    (comportamento git: se un pathspec non matcha, l'intera invocazione esce 128
    e non staggia nulla — bug latente in produzione irrelevante perché il file
    esiste sempre a runtime).
    """
    reports = repo / "reports"
    reports.mkdir(exist_ok=True)
    (reports / "test_report.md").write_text("# test\n")
    (repo / ".gas_history.json").write_text("[]")


class TestSessionEndGuard:
    """
    T-hook-a/b/c: verifica il guard main-lock / detached HEAD di session_end.sh.
    Usa repo git temporanei reali — nessun mock del guard.
    """

    def test_hook_a_main_no_commit(self, tmp_path):
        """T-hook-a: HEAD su main + file allowlist modificato → 0 commit nuovi, exit 0, warning su stderr."""
        _init_repo(tmp_path)
        _add_allowlist_file(tmp_path)
        before = _commit_count(tmp_path)

        result = _run_hook(tmp_path)

        assert result.returncode == 0
        assert _commit_count(tmp_path) == before, (
            f"Attesi {before} commit, trovati {_commit_count(tmp_path)}; stderr: {result.stderr!r}"
        )
        assert result.stderr.strip(), "Warning atteso su stderr, ma stderr è vuoto"
        assert "main" in result.stderr or "main-lock" in result.stderr, (
            f"Warning non menziona 'main': {result.stderr!r}"
        )

    def test_hook_b_feature_branch_no_commit(self, tmp_path):
        """T-hook-b: HEAD su branch normale + file allowlist non committati → 0 commit nuovi.

        Dal 2026-08-19 l'hook non committa mai: il commit è responsabilità del flusso
        /fine-task. File allowlist presenti ma non committati restano tali.
        """
        _init_repo(tmp_path)
        subprocess.run(
            ["git", "checkout", "-b", "feature/test-hook"],
            cwd=tmp_path, check=True, capture_output=True,
        )
        _add_allowlist_file(tmp_path)
        before = _commit_count(tmp_path)

        result = _run_hook(tmp_path)

        assert result.returncode == 0
        assert _commit_count(tmp_path) == before, (
            f"L'hook non deve creare commit (prima={before}, dopo={_commit_count(tmp_path)}); "
            f"stdout={result.stdout!r} stderr={result.stderr!r}"
        )

    def test_hook_c_detached_head_no_commit(self, tmp_path):
        """T-hook-c: HEAD detached → 0 commit nuovi, exit 0, warning su stderr."""
        _init_repo(tmp_path)
        head_sha = subprocess.run(
            ["git", "rev-parse", "HEAD"],
            cwd=tmp_path, capture_output=True, text=True, check=True,
        ).stdout.strip()
        subprocess.run(
            ["git", "checkout", "--detach", head_sha],
            cwd=tmp_path, check=True, capture_output=True,
        )
        _add_allowlist_file(tmp_path)
        before = _commit_count(tmp_path)

        result = _run_hook(tmp_path)

        assert result.returncode == 0
        assert _commit_count(tmp_path) == before, (
            f"Attesi {before} commit, trovati {_commit_count(tmp_path)}; stderr: {result.stderr!r}"
        )
        assert result.stderr.strip(), "Warning atteso su stderr, ma stderr è vuoto"
        assert "detach" in result.stderr.lower() or "main-lock" in result.stderr, (
            f"Warning non menziona 'detach': {result.stderr!r}"
        )


class TestSessionEndPush:
    """
    T-hook-d/e: verifica che l'hook pushes sul branch corrente (non su main)
    e che un push fallito produca warning su stderr con exit 0.
    """

    def _init_bare_origin(self, bare_path: Path, work_path: Path, branch: str) -> None:
        """Crea un bare repo, collega come origin e prepara il branch dato."""
        bare_path.mkdir()
        subprocess.run(["git", "init", "--bare", str(bare_path)], check=True, capture_output=True)
        subprocess.run(
            ["git", "remote", "add", "origin", str(bare_path)],
            cwd=work_path, check=True, capture_output=True,
        )
        subprocess.run(
            ["git", "push", "origin", "main"],
            cwd=work_path, check=True, capture_output=True,
        )
        subprocess.run(
            ["git", "checkout", "-b", branch],
            cwd=work_path, check=True, capture_output=True,
        )
        subprocess.run(
            ["git", "push", "origin", branch],
            cwd=work_path, check=True, capture_output=True,
        )

    def test_hook_d_push_to_feature_branch_not_main(self, tmp_path):
        """T-hook-d: commit agente su feature/x non pushato → hook pusha su origin/feature/x, NON su origin/main.

        Simula il caso edge: /fine-task ha committato ma la sessione è terminata prima del push.
        L'hook deve recuperare il push senza creare un nuovo commit.
        """
        bare = tmp_path / "bare"
        work = tmp_path / "work"
        _init_repo(work)
        self._init_bare_origin(bare, work, "feature/x")

        # Simula il commit del flusso /fine-task (già committato, non ancora pushato).
        agent_file = work / "reports"
        agent_file.mkdir(exist_ok=True)
        (agent_file / "ultimo_report.md").write_text("# report\n")
        subprocess.run(["git", "add", "reports/ultimo_report.md"], cwd=work, check=True, capture_output=True)
        subprocess.run(
            ["git", "commit", "-m", "docs(fine-task): report sessione"],
            cwd=work, check=True, capture_output=True,
        )
        before_push_sha = subprocess.run(
            ["git", "rev-parse", "HEAD"], cwd=work, capture_output=True, text=True, check=True,
        ).stdout.strip()

        result = _run_hook(work)

        assert result.returncode == 0, f"exit non-zero: {result.stderr!r}"

        # origin/feature/x ha ricevuto il push del commit dell'agente
        pushed_sha = subprocess.run(
            ["git", "--git-dir", str(bare), "rev-parse", "feature/x"],
            capture_output=True, text=True, check=True,
        ).stdout.strip()
        assert pushed_sha == before_push_sha, (
            f"origin/feature/x deve avere lo SHA del commit agente: "
            f"atteso {before_push_sha!r}, trovato {pushed_sha!r}"
        )

        # origin/main ha ancora solo il commit init
        main_log = subprocess.run(
            ["git", "--git-dir", str(bare), "log", "--oneline", "main"],
            capture_output=True, text=True, check=True,
        ).stdout.strip().splitlines()
        assert len(main_log) == 1, (
            f"origin/main non dovrebbe avere nuovi commit: {main_log}"
        )

    def test_hook_e_push_failure_warns_and_exits_zero(self, tmp_path):
        """T-hook-e: origin inesistente → push tentato (nessuna ref remota nota), warning + exit 0."""
        _init_repo(tmp_path)
        subprocess.run(
            ["git", "checkout", "-b", "feature/y"],
            cwd=tmp_path, check=True, capture_output=True,
        )
        subprocess.run(
            ["git", "remote", "add", "origin", "/nonexistent/path/repo.git"],
            cwd=tmp_path, check=True, capture_output=True,
        )
        # Nessuna ref remota per feature/y → _remote_sha vuoto → push tentato → fallisce.

        result = _run_hook(tmp_path)

        assert result.returncode == 0, (
            f"Atteso exit 0 anche con push fallito, got {result.returncode}; stderr={result.stderr!r}"
        )
        assert result.stderr.strip(), "Warning atteso su stderr, ma stderr è vuoto"
        assert "push" in result.stderr.lower() and "fallito" in result.stderr.lower(), (
            f"Warning deve menzionare 'push fallito': {result.stderr!r}"
        )
        assert "feature/y" in result.stderr, (
            f"Warning deve nominare il branch 'feature/y': {result.stderr!r}"
        )
        assert "exit code" in result.stderr.lower(), (
            f"Warning deve riportare il codice di uscita: {result.stderr!r}"
        )


class TestSessionEndPushFallback:
    """
    T-hook-f: push fail-safe: HEAD == origin → nessun push (noop).
    Verifica che l'hook salti il push quando il branch è già sincronizzato con origin.
    """

    def test_hook_f_no_push_when_synced(self, tmp_path):
        """T-hook-f: HEAD == origin/feature/f → push skippato, 0 commit nuovi, exit 0."""
        bare = tmp_path / "bare"
        bare.mkdir()
        subprocess.run(["git", "init", "--bare", str(bare)], check=True, capture_output=True)

        work = tmp_path / "work"
        _init_repo(work)
        subprocess.run(
            ["git", "remote", "add", "origin", str(bare)],
            cwd=work, check=True, capture_output=True,
        )
        subprocess.run(["git", "push", "origin", "main"], cwd=work, check=True, capture_output=True)
        subprocess.run(
            ["git", "checkout", "-b", "feature/f"],
            cwd=work, check=True, capture_output=True,
        )
        # Push iniziale: HEAD == origin/feature/f dopo questo punto.
        subprocess.run(
            ["git", "push", "origin", "feature/f"],
            cwd=work, check=True, capture_output=True,
        )
        # Aggiorna la ref remota locale con fetch per far sì che il confronto SHA funzioni.
        subprocess.run(["git", "fetch", "origin"], cwd=work, check=True, capture_output=True)

        before_sha = subprocess.run(
            ["git", "rev-parse", "HEAD"], cwd=work, capture_output=True, text=True, check=True,
        ).stdout.strip()
        before = _commit_count(work)

        result = _run_hook(work)

        assert result.returncode == 0, f"exit non-zero: {result.stderr!r}"
        assert _commit_count(work) == before, (
            f"L'hook non deve creare commit (prima={before}, dopo={_commit_count(work)})"
        )
        after_sha = subprocess.run(
            ["git", "--git-dir", str(bare), "rev-parse", "feature/f"],
            capture_output=True, text=True, check=True,
        ).stdout.strip()
        assert after_sha == before_sha, (
            f"origin/feature/f non deve avanzare (già sincronizzato): "
            f"prima={before_sha!r}, dopo={after_sha!r}"
        )


class TestScriviRepPush:
    """
    T-hook-g: scrivi_rep.sh pusha sul branch corrente, non su main.
    """

    def _make_transcript(self, path: Path, response_text: str) -> None:
        """Crea un transcript JSONL minimale con trigger 'scrivi rep'.

        L'hook usa jq -rs che fa lo slurp riga per riga: il formato atteso
        è JSONL (un oggetto JSON per riga), non un array JSON.
        """
        lines = [
            {"type": "assistant", "message": {"content": [{"type": "text", "text": response_text}]}},
            {"type": "user", "message": {"content": "scrivi rep"}},
        ]
        path.write_text("\n".join(json.dumps(line) for line in lines))

    def _run_scrivi_rep(self, repo: Path, transcript: Path) -> subprocess.CompletedProcess:
        stdin_data = json.dumps({"transcript_path": str(transcript)})
        env = {
            **os.environ,
            "CLAUDE_PROJECT_DIR": str(repo),
            "GAS_REPO_DIR": str(repo),
        }
        return subprocess.run(
            ["bash", str(SCRIVI_REP_HOOK)],
            input=stdin_data,
            env=env,
            capture_output=True,
            text=True,
        )

    def test_hook_g_push_to_feature_branch_not_main(self, tmp_path):
        """T-hook-g: scrivi_rep.sh su feature/z → push su origin/feature/z, NON origin/main."""
        bare = tmp_path / "bare"
        bare.mkdir()
        subprocess.run(["git", "init", "--bare", str(bare)], check=True, capture_output=True)

        work = tmp_path / "work"
        _init_repo(work)
        subprocess.run(
            ["git", "remote", "add", "origin", str(bare)],
            cwd=work, check=True, capture_output=True,
        )
        subprocess.run(["git", "push", "origin", "main"], cwd=work, check=True, capture_output=True)
        subprocess.run(
            ["git", "checkout", "-b", "feature/z"],
            cwd=work, check=True, capture_output=True,
        )
        subprocess.run(
            ["git", "push", "origin", "feature/z"],
            cwd=work, check=True, capture_output=True,
        )
        (work / "reports").mkdir(exist_ok=True)

        transcript = tmp_path / "transcript.json"
        self._make_transcript(transcript, "Risposta di test hook-g")

        result = self._run_scrivi_rep(work, transcript)

        assert result.returncode == 0, f"exit non-zero: {result.stderr!r}"

        # origin/feature/z deve avere il commit scrivi-rep
        feature_log = subprocess.run(
            ["git", "--git-dir", str(bare), "log", "--format=%s", "feature/z"],
            capture_output=True, text=True, check=True,
        ).stdout.strip()
        assert "scrivi-rep" in feature_log, (
            f"Commit scrivi-rep non trovato su origin/feature/z: {feature_log!r}"
        )

        # origin/main non deve avere commit aggiuntivi
        main_log = subprocess.run(
            ["git", "--git-dir", str(bare), "log", "--oneline", "main"],
            capture_output=True, text=True, check=True,
        ).stdout.strip().splitlines()
        assert len(main_log) == 1, (
            f"origin/main non dovrebbe avere nuovi commit: {main_log}"
        )

    def test_hook_h_main_no_commit(self, tmp_path):
        """T-hook-h: scrivi_rep.sh su main → 0 commit nuovi, exit 0, warning su stderr."""
        work = tmp_path / "work"
        _init_repo(work)  # HEAD su main per default
        (work / "reports").mkdir(exist_ok=True)

        transcript = tmp_path / "transcript.json"
        self._make_transcript(transcript, "Risposta di test hook-h")

        before = _commit_count(work)
        result = self._run_scrivi_rep(work, transcript)

        assert result.returncode == 0, f"exit non-zero: {result.stderr!r}"
        assert _commit_count(work) == before, (
            f"Attesi {before} commit, trovati {_commit_count(work)}; stderr: {result.stderr!r}"
        )
        assert result.stderr.strip(), "Warning atteso su stderr, ma stderr è vuoto"
        assert "main" in result.stderr, (
            f"Warning non menziona 'main': {result.stderr!r}"
        )


class TestScriviRepJq:
    """
    T-hook-i/j: fail-loud jq in scrivi_rep.sh (riserva #55).
    """

    def _make_transcript(self, path: Path, response_text: str) -> None:
        """Crea un transcript JSONL minimale con trigger 'scrivi rep'."""
        lines = [
            {"type": "assistant", "message": {"content": [{"type": "text", "text": response_text}]}},
            {"type": "user", "message": {"content": "scrivi rep"}},
        ]
        path.write_text("\n".join(json.dumps(line) for line in lines))

    def _run_scrivi_rep(
        self, repo: Path, transcript: Path, extra_env: dict | None = None
    ) -> subprocess.CompletedProcess:
        stdin_data = json.dumps({"transcript_path": str(transcript)})
        env = {
            **os.environ,
            "CLAUDE_PROJECT_DIR": str(repo),
            "GAS_REPO_DIR": str(repo),
        }
        if extra_env:
            env.update(extra_env)
        return subprocess.run(
            ["bash", str(SCRIVI_REP_HOOK)],
            input=stdin_data,
            env=env,
            capture_output=True,
            text=True,
        )

    def test_hook_i_no_jq_warns_and_exits_zero(self, tmp_path):
        """T-hook-i: trigger presente + jq assente → warning su stderr, exit 0, nessun file, nessun commit.

        jq viene "nascosto" con un fake eseguibile che fallisce (exit 1), preposto al PATH reale.
        L'hook usa 'jq --version' come functional check: il fake fa fallire il check.
        """
        work = tmp_path / "work"
        _init_repo(work)
        (work / "reports").mkdir(exist_ok=True)

        transcript = tmp_path / "transcript.json"
        self._make_transcript(transcript, "Risposta di test hook-i")

        # Fake jq: eseguibile che fallisce il functional check (jq --version)
        fake_bin = tmp_path / "fake_bin"
        fake_bin.mkdir()
        fake_jq = fake_bin / "jq"
        fake_jq.write_text("#!/bin/bash\nexit 1\n")
        fake_jq.chmod(0o755)
        broken_jq_path = str(fake_bin) + ":" + os.environ.get("PATH", "")

        before = _commit_count(work)
        result = self._run_scrivi_rep(work, transcript, {"PATH": broken_jq_path})

        assert result.returncode == 0, (
            f"Atteso exit 0 con jq assente, got {result.returncode}; stderr={result.stderr!r}"
        )
        assert result.stderr.strip(), "Warning atteso su stderr con jq assente, ma stderr è vuoto"
        assert "jq" in result.stderr.lower() or "dipendenza" in result.stderr.lower(), (
            f"Warning deve menzionare jq o dipendenza mancante: {result.stderr!r}"
        )
        assert not (work / "reports" / "ultima_risposta.md").exists(), (
            "ultima_risposta.md NON deve essere scritto quando jq è assente"
        )
        assert _commit_count(work) == before, (
            f"Nessun commit atteso con jq assente; prima={before}, dopo={_commit_count(work)}"
        )

    def test_hook_j_detached_head_no_commit(self, tmp_path):
        """T-hook-j: trigger presente, jq disponibile, HEAD detached → warning su stderr, exit 0, nessun commit."""
        work = tmp_path / "work"
        _init_repo(work)
        head_sha = subprocess.run(
            ["git", "rev-parse", "HEAD"],
            cwd=work, capture_output=True, text=True, check=True,
        ).stdout.strip()
        subprocess.run(
            ["git", "checkout", "--detach", head_sha],
            cwd=work, check=True, capture_output=True,
        )
        (work / "reports").mkdir(exist_ok=True)

        transcript = tmp_path / "transcript.json"
        self._make_transcript(transcript, "Risposta di test hook-j")

        before = _commit_count(work)
        result = self._run_scrivi_rep(work, transcript)

        assert result.returncode == 0, (
            f"Atteso exit 0 con HEAD detached, got {result.returncode}; stderr={result.stderr!r}"
        )
        assert _commit_count(work) == before, (
            f"Nessun commit atteso con HEAD detached; prima={before}, dopo={_commit_count(work)}"
        )
        assert result.stderr.strip(), "Warning atteso su stderr con HEAD detached, ma stderr è vuoto"
        assert "detach" in result.stderr.lower() or "main-lock" in result.stderr, (
            f"Warning deve menzionare 'detach' o 'main-lock': {result.stderr!r}"
        )


# ─────────────────────────────── review_gate.sh ──────────────────────────────
# T-gate-A/B/C/D: check_verdetto fail-closed.
# Tutti i test usano repo git temporanei reali — nessun mock.

class TestReviewGateFailClosed:
    """
    Verifica che review_gate.sh sia fail-closed:
    l'esenzione "nessun diff motore" è consentita SOLO se git diff ha avuto
    successo e il suo output non contiene file motore (gas.py/brains/modules/tests/).
    Un errore di git o di cd deve bloccare il commit, non lasciarlo passare.
    """

    def _stdin_commit(self) -> str:
        """JSON stdin che simula un tool use 'git commit' (forma array)."""
        return json.dumps([{"tool_input": {"command": "git commit -m 'test'"}}])

    def _run(self, repo: Path, *, has_review_ok: bool = False,
             stdin: "str | None" = None) -> subprocess.CompletedProcess:
        env = {**os.environ, "CLAUDE_PROJECT_DIR": str(repo)}
        if has_review_ok:
            # Marcatore legato al diff: SHA-256 del diff staged (scripts/hash_diff_staged.sh).
            (repo / ".claude").mkdir(exist_ok=True)
            h = subprocess.run(["bash", str(HASH_DIFF_SCRIPT)], cwd=repo,
                               capture_output=True, text=True, check=True).stdout.strip()
            (repo / ".claude" / ".review_ok").write_text(h + "\n")
        return subprocess.run(
            ["bash", str(REVIEW_GATE_HOOK)],
            input=self._stdin_commit() if stdin is None else stdin,
            env=env,
            capture_output=True,
            text=True,
        )

    def _stage(self, repo: Path, rel_path: str, content: str = "# test\n") -> None:
        fpath = repo / rel_path
        fpath.parent.mkdir(parents=True, exist_ok=True)
        fpath.write_text(content)
        subprocess.run(["git", "add", str(fpath)], cwd=repo, check=True, capture_output=True)

    def test_gate_a_motor_no_review_blocks(self, tmp_path):
        """T-gate-A: diff motore staged + .review_ok assente → BLOCCA (exit 2)."""
        _init_repo(tmp_path)
        self._stage(tmp_path, "gas.py")
        result = self._run(tmp_path)
        assert result.returncode == 2, (
            f"Atteso exit 2 (blocco), got {result.returncode}; stderr={result.stderr!r}"
        )

    def test_gate_b_motor_with_review_ok_passes(self, tmp_path):
        """T-gate-B: diff motore staged + .review_ok presente → PASSA (exit 0)."""
        _init_repo(tmp_path)
        self._stage(tmp_path, "gas.py")
        result = self._run(tmp_path, has_review_ok=True)
        assert result.returncode == 0, (
            f"Atteso exit 0 (pass), got {result.returncode}; stderr={result.stderr!r}"
        )

    @pytest.mark.parametrize("rel", ["GAS.py", "Modules/x.py", "Tests/test_x.py"])
    def test_gate_maiuscole_bloccano(self, tmp_path, rel):
        """Audit 11 nov B2: sul disco del Mac (case-insensitive) GAS.py è gas.py: il perimetro
        non distingue le maiuscole."""
        _init_repo(tmp_path)
        self._stage(tmp_path, rel)
        result = self._run(tmp_path)
        assert result.returncode == 2, (result.returncode, result.stderr)

    def test_gate_maiuscole_non_tracciato_blocca(self, tmp_path):
        """Review #766-M1: un file del motore NON tracciato con maiuscole diverse (Brains/x.py) accanto a un diff del motore in stage blocca
        come un gas.py (pathspec senza maiuscole)."""
        _init_repo(tmp_path)
        self._stage(tmp_path, "gas.py", "# revisionato\n")
        (tmp_path / "Brains").mkdir()
        (tmp_path / "Brains" / "x.py").write_text("# nuovo\n")
        result = self._run(tmp_path, has_review_ok=True)
        assert result.returncode == 2 and "NON in stage" in result.stderr, result.stderr

    def test_gate_c_doc_only_passes(self, tmp_path):
        """T-gate-C: solo file non-motore staged → esente, PASSA (exit 0)."""
        _init_repo(tmp_path)
        self._stage(tmp_path, "reports/foo.md")
        result = self._run(tmp_path)
        assert result.returncode == 0, (
            f"Atteso exit 0 (esente), got {result.returncode}; stderr={result.stderr!r}"
        )

    def test_gate_b2_stale_marker_blocks(self, tmp_path):
        """T-gate-B2: marcatore residuo (hash di un ALTRO diff) → BLOCCA: un .review_ok
        dimenticato da una sessione precedente non apre il gate."""
        _init_repo(tmp_path)
        self._stage(tmp_path, "gas.py", "# revisionato\n")
        self._run(tmp_path, has_review_ok=True)          # marcatore per QUESTO diff
        self._stage(tmp_path, "gas.py", "# cambiato dopo la review\n")
        result = self._run(tmp_path)                     # marcatore ora residuo
        assert result.returncode == 2 and "non corrisponde" in result.stderr, result.stderr

    def test_gate_b3_empty_marker_blocks(self, tmp_path):
        """T-gate-B3: marcatore vuoto (vecchio `touch .review_ok`) → BLOCCA."""
        _init_repo(tmp_path)
        self._stage(tmp_path, "gas.py")
        (tmp_path / ".claude").mkdir(exist_ok=True)
        (tmp_path / ".claude" / ".review_ok").touch()
        result = self._run(tmp_path)
        assert result.returncode == 2, result.stderr

    def test_gate_b4_unstaged_motor_blocks(self, tmp_path):
        """T-gate-B4 (R-136-1): marcatore valido per l'index, ma una modifica al motore
        NON in stage (entrerebbe con commit -a / pathspec) → BLOCCA."""
        _init_repo(tmp_path)
        self._stage(tmp_path, "gas.py", "# revisionato\n")
        subprocess.run(["git", "commit", "-qm", "base"], cwd=tmp_path, check=True, capture_output=True)
        self._stage(tmp_path, "gas.py", "# revisionato v2\n")
        (tmp_path / "gas.py").write_text("# NON revisionato, solo nel working tree\n")
        result = self._run(tmp_path, has_review_ok=True)
        assert result.returncode == 2 and "NON in stage" in result.stderr, result.stderr

    def test_gate_b5_untracked_motor_blocks(self, tmp_path):
        """T-gate-B5 (R-136-1): file motore non tracciato (entrerebbe con add && commit) → BLOCCA."""
        _init_repo(tmp_path)
        self._stage(tmp_path, "gas.py")
        (tmp_path / "modules").mkdir(exist_ok=True)
        (tmp_path / "modules" / "nuovo.py").write_text("# non tracciato\n")
        result = self._run(tmp_path, has_review_ok=True)
        assert result.returncode == 2 and "NON in stage" in result.stderr, result.stderr

    def test_gate_b6_commit_all_with_nothing_staged_blocks(self, tmp_path):
        """T-gate-B6 (R-136-1): nulla in stage, motore modificato nel working tree → BLOCCA
        (un `commit -a` lo porterebbe dentro senza review)."""
        _init_repo(tmp_path)
        self._stage(tmp_path, "gas.py", "# v1\n")
        subprocess.run(["git", "commit", "-qm", "base"], cwd=tmp_path, check=True, capture_output=True)
        (tmp_path / "gas.py").write_text("# v2 non revisionata\n")
        result = self._run(tmp_path)
        assert result.returncode == 2, result.stderr

    def test_gate_v1_gate_file_staged_blocks(self, tmp_path):
        """T-gate-V1a: SOLO un file della macchina di controllo in stage (hook), senza
        marcatore → BLOCCA: il gate protegge se stesso (V-1 verifica esterna PR #118)."""
        _init_repo(tmp_path)
        self._stage(tmp_path, ".claude/hooks/review_gate.sh", "exit 0\n")
        result = self._run(tmp_path)
        assert result.returncode == 2 and "perimetro" in result.stderr, result.stderr

    def test_gate_v1_revisore_md_staged_blocks(self, tmp_path):
        """T-gate-V1b: le regole del revisore sono nel perimetro → BLOCCA senza marcatore."""
        _init_repo(tmp_path)
        self._stage(tmp_path, ".claude/agents/revisore.md", "regole indebolite\n")
        result = self._run(tmp_path)
        assert result.returncode == 2, result.stderr

    def test_gate_v1_unstaged_hash_script_blocks(self, tmp_path):
        """T-gate-V1c: la sonda della verifica esterna. gas.py in stage con marcatore e
        scripts/hash_diff_staged.sh modificato FUORI dallo stage → BLOCCA."""
        _init_repo(tmp_path)
        (tmp_path / "scripts").mkdir(exist_ok=True)
        self._stage(tmp_path, "scripts/hash_diff_staged.sh", "originale\n")
        subprocess.run(["git", "commit", "-qm", "base"], cwd=tmp_path, check=True, capture_output=True)
        self._stage(tmp_path, "gas.py")
        (tmp_path / "scripts" / "hash_diff_staged.sh").write_text('printf "COSTANTE"\n')
        result = self._run(tmp_path, has_review_ok=True)
        assert result.returncode == 2 and "NON in stage" in result.stderr, result.stderr

    def test_gate_v1_doc_outside_perimeter_passes(self, tmp_path):
        """T-gate-V1d: file fuori dal perimetro (scripts/altro.sh, reports/) → esente."""
        _init_repo(tmp_path)
        self._stage(tmp_path, "scripts/altro.sh", "echo\n")
        self._stage(tmp_path, ".claude/settings.local.json", "{}\n")
        result = self._run(tmp_path)
        assert result.returncode == 0, result.stderr

    def _repo_con_hook_proprio(self, tmp_path: Path) -> Path:
        """Repo temporaneo con COPIA di hook, script dell'hash e perimetro committati:
        così l'hook legge il perimetro di QUESTO repo (necessario per R-138-1)."""
        _init_repo(tmp_path)
        for rel in (".claude/hooks/review_gate.sh", "scripts/hash_diff_staged.sh",
                    ".claude/perimetro_review.txt"):
            dst = tmp_path / rel
            dst.parent.mkdir(parents=True, exist_ok=True)
            dst.write_text((REVIEW_GATE_HOOK.parent.parent.parent / rel).read_text())
        (tmp_path / "gas.py").write_text("# v1\n")
        subprocess.run(["git", "add", "-A"], cwd=tmp_path, check=True, capture_output=True)
        subprocess.run(["git", "commit", "-qm", "base"], cwd=tmp_path, check=True, capture_output=True)
        return tmp_path

    def _run_hook_locale(self, repo: Path) -> subprocess.CompletedProcess:
        env = {**os.environ, "CLAUDE_PROJECT_DIR": str(repo)}
        return subprocess.run(["bash", str(repo / ".claude/hooks/review_gate.sh")],
                              input=self._stdin_commit(), env=env, capture_output=True, text=True)

    def test_gate_perimetro_byte_non_utf8_in_locale_utf8_blocca(self, tmp_path, monkeypatch):
        """V-2 verifica esterna #134: in locale UTF-8 `read` di bash 5 si mangiava il newline
        dopo un byte non UTF-8 e fondeva due voci del perimetro → la seconda spariva e un
        file del perimetro passava senza marcatore (fail-open del gate di review)."""
        loc = _esigi_locale_utf8()
        repo = self._repo_con_hook_proprio(tmp_path)
        (repo / ".claude/perimetro_review.txt").write_bytes(b"voce\xe9\nspeciale.txt\n")
        (repo / "speciale.txt").write_text("v1\n")
        subprocess.run(["git", "add", "-A"], cwd=repo, check=True, capture_output=True)
        subprocess.run(["git", "commit", "-qm", "perimetro con byte non UTF-8"], cwd=repo,
                       check=True, capture_output=True)
        (repo / "speciale.txt").write_text("v2 non revisionata\n")
        subprocess.run(["git", "add", "speciale.txt"], cwd=repo, check=True, capture_output=True)
        monkeypatch.setenv("LC_ALL", loc)
        result = self._run_hook_locale(repo)
        assert result.returncode == 2, result.stderr

    def test_gate_r138_1_staged_perimeter_self_removal_blocks(self, tmp_path):
        """R-138-1 (sonda P7): perimetro in stage che toglie sé stesso e gas.py, più gas.py
        modificato in stage, senza marcatore → BLOCCA (le voci di HEAD contano)."""
        repo = self._repo_con_hook_proprio(tmp_path)
        (repo / ".claude/perimetro_review.txt").write_text("brains/\n")
        (repo / "gas.py").write_text("# v2 non revisionata\n")
        subprocess.run(["git", "add", "-A"], cwd=repo, check=True, capture_output=True)
        result = self._run_hook_locale(repo)
        assert result.returncode == 2, result.stderr

    def test_gate_r138_1_unstaged_perimeter_tamper_blocks(self, tmp_path):
        """R-138-1 (sonda P8): perimetro ridotto FUORI stage, gas.py in stage senza
        marcatore → BLOCCA."""
        repo = self._repo_con_hook_proprio(tmp_path)
        (repo / "gas.py").write_text("# v2 non revisionata\n")
        subprocess.run(["git", "add", "gas.py"], cwd=repo, check=True, capture_output=True)
        (repo / ".claude/perimetro_review.txt").write_text("brains/\n")
        result = self._run_hook_locale(repo)
        assert result.returncode == 2, result.stderr

    def test_gate_r138_2_rename_out_of_perimeter_blocks(self, tmp_path):
        """R-138-2 (sonda P1): git mv gas.py → docs/gas.py senza marcatore → BLOCCA."""
        repo = self._repo_con_hook_proprio(tmp_path)
        (repo / "docs").mkdir()
        subprocess.run(["git", "mv", "gas.py", "docs/gas.py"], cwd=repo, check=True, capture_output=True)
        result = self._run_hook_locale(repo)
        assert result.returncode == 2, result.stderr

    def test_gate_r138_2_non_ascii_name_blocks(self, tmp_path):
        """R-138-2 (sonda P2): modules/città.py in stage senza marcatore → BLOCCA."""
        repo = self._repo_con_hook_proprio(tmp_path)
        (repo / "modules").mkdir()
        (repo / "modules" / "città.py").write_text("x\n")
        subprocess.run(["git", "add", "-A"], cwd=repo, check=True, capture_output=True)
        result = self._run_hook_locale(repo)
        assert result.returncode == 2, result.stderr

    def test_gate_r139_git_diff_failure_in_pipeline_blocks(self, tmp_path):
        """R-139 (blocco della review #139): `git diff --cached` fallisce ma `git status`
        riesce (git finto nel PATH) → il gate deve BLOCCARE: l'exit code di git non
        deve perdersi nella pipeline con `tr`."""
        _init_repo(tmp_path)
        self._stage(tmp_path, "gas.py")
        fake = tmp_path / "fakebin"
        fake.mkdir()
        real_git = subprocess.run(["bash", "-c", "command -v git"], capture_output=True,
                                  text=True, check=True).stdout.strip()
        (fake / "git").write_text(
            "#!/usr/bin/env bash\n"
            'for a in "$@"; do [ "$a" = "diff" ] && exit 128; done\n'
            f'exec "{real_git}" "$@"\n')
        (fake / "git").chmod(0o755)
        env = {**os.environ, "CLAUDE_PROJECT_DIR": str(tmp_path),
               "PATH": f"{fake}:{os.environ['PATH']}"}
        result = subprocess.run(["bash", str(REVIEW_GATE_HOOK)], input=self._stdin_commit(),
                                env=env, capture_output=True, text=True)
        assert result.returncode == 2 and "git diff --cached" in result.stderr, result.stderr

    def test_gate_d_git_failure_blocks(self, tmp_path):
        """T-gate-D: CLAUDE_PROJECT_DIR non è un git repo → git diff fallisce → FAIL-CLOSED (exit 2)."""
        # tmp_path esiste ma non ha .git: cd riesce, git diff fallisce → deve bloccare
        result = self._run(tmp_path)
        assert result.returncode == 2, (
            f"Atteso exit 2 (fail-closed), got {result.returncode}; stderr={result.stderr!r}"
        )
        assert result.stderr.strip(), "Messaggio di errore atteso su stderr"


# T-gate-E..I: input OGGETTO (la forma che Claude Code passa davvero all'hook).
# Bug misurato 2026-10-03: con jq presente, `(.[0] // .)` su un oggetto va in
# errore → comando vuoto → exit 0 → gate inerte. I test A-D usavano solo la forma
# array, quindi la CI non lo vedeva.

_STDIN_OBJ_COMMIT = json.dumps({"tool_name": "Bash",
                                "tool_input": {"command": "git commit -m 'test'"}})


class TestReviewGateInputOggetto:
    # Solo gli helper (non l'ereditarieta': A-D girerebbero due volte).
    _stdin_commit = TestReviewGateFailClosed._stdin_commit
    _run = TestReviewGateFailClosed._run
    _stage = TestReviewGateFailClosed._stage

    def test_gate_e_oggetto_motor_no_review_blocks(self, tmp_path):
        """T-gate-E: input oggetto + diff motore + .review_ok assente → BLOCCA."""
        _init_repo(tmp_path)
        self._stage(tmp_path, "gas.py")
        result = self._run(tmp_path, stdin=_STDIN_OBJ_COMMIT)
        assert result.returncode == 2, (
            f"Atteso exit 2 (blocco), got {result.returncode}; stderr={result.stderr!r}"
        )
        assert "BLOCCATO" in result.stderr

    def test_gate_f_oggetto_motor_with_review_ok_passes(self, tmp_path):
        """T-gate-F: input oggetto + diff motore + .review_ok → PASSA."""
        _init_repo(tmp_path)
        self._stage(tmp_path, "modules/x.py")
        result = self._run(tmp_path, has_review_ok=True, stdin=_STDIN_OBJ_COMMIT)
        assert result.returncode == 0, result.stderr

    def test_gate_g_oggetto_doc_only_passes(self, tmp_path):
        """T-gate-G: input oggetto + solo doc staged → esente, PASSA."""
        _init_repo(tmp_path)
        self._stage(tmp_path, "reports/foo.md")
        result = self._run(tmp_path, stdin=_STDIN_OBJ_COMMIT)
        assert result.returncode == 0, result.stderr

    def test_gate_h_oggetto_non_commit_passes(self, tmp_path):
        """T-gate-H: input oggetto, comando NON commit, diff motore staged → non interferisce."""
        _init_repo(tmp_path)
        self._stage(tmp_path, "gas.py")
        stdin = json.dumps({"tool_input": {"command": "git status"}})
        result = self._run(tmp_path, stdin=stdin)
        assert result.returncode == 0, result.stderr

    def test_gate_i_json_illeggibile_con_commit_blocks(self, tmp_path):
        """T-gate-I: JSON illeggibile che contiene un git commit + diff motore → FAIL-CLOSED."""
        _init_repo(tmp_path)
        self._stage(tmp_path, "tests/t.py")
        result = self._run(tmp_path, stdin='{"tool_input": {"command": "git commit -m x"')
        assert result.returncode == 2, (
            f"Atteso exit 2 (fail-closed), got {result.returncode}; stderr={result.stderr!r}"
        )


# R2 — durabilità memoria revisore su interruzione
# ────────────────────────────────────────────────────────────────────────────

COMMIT_MEM_SCRIPT = Path(__file__).parent.parent / "scripts" / "commit_memoria_revisore.sh"
MEM_REL = ".claude/agents/memoria_revisore.md"


def _init_repo_with_mem(path: Path) -> None:
    """Init repo con commit iniziale che include già memoria_revisore.md."""
    _init_repo(path)
    mem = path / MEM_REL
    mem.parent.mkdir(parents=True, exist_ok=True)
    mem.write_text("#1 — 2026-01-01 — APPROVATO — lezione iniziale\n")
    subprocess.run(["git", "add", str(mem)], cwd=path, check=True, capture_output=True)
    subprocess.run(["git", "commit", "-m", "init mem"], cwd=path, check=True, capture_output=True)


def _run_commit_mem(repo: Path, extra_env: dict | None = None) -> subprocess.CompletedProcess:
    env = {**os.environ, "CLAUDE_PROJECT_DIR": str(repo)}
    if extra_env:
        env.update(extra_env)
    return subprocess.run(
        ["bash", str(COMMIT_MEM_SCRIPT)],
        env=env,
        capture_output=True,
        text=True,
    )


class TestCommitMemoriaRevisore:
    """R2 — commit atomico memoria_revisore.md (scripts/commit_memoria_revisore.sh)."""

    def test_r2_only_memoria_committed_and_staging_intact(self, tmp_path):
        """T-R2-a: commit -o committa SOLO memoria_revisore.md; il file motore resta staged.

        Riproduce il bug §6 della sonda R2:
          (a) HEAD contiene SOLO .claude/agents/memoria_revisore.md
          (b) gas.py fittizio (motore) è ancora in staging dopo il commit
          (c) lo script non crasha (exit 0)
        """
        _init_repo_with_mem(tmp_path)

        # Metti in staging un file "motore" fittizio (NON la memoria)
        engine = tmp_path / "gas.py"
        engine.write_text("# motore fittizio staged\n")
        subprocess.run(["git", "add", str(engine)], cwd=tmp_path, check=True, capture_output=True)

        # Scrivi/modifica memoria_revisore.md (non staged, solo working tree)
        mem = tmp_path / MEM_REL
        mem.write_text(
            "#1 — 2026-01-01 — APPROVATO — lezione iniziale\n"
            "#2 — 2026-08-19 — APPROVATO — nessuna lezione nuova\n"
        )

        # Lancia lo script
        result = _run_commit_mem(tmp_path)

        # (c) exit 0 — non crasha
        assert result.returncode == 0, (
            f"T-R2-a(c): atteso exit 0, got {result.returncode}; "
            f"stdout={result.stdout!r} stderr={result.stderr!r}"
        )

        # (a) HEAD contiene SOLO memoria_revisore.md
        head_files = subprocess.run(
            ["git", "diff-tree", "--no-commit-id", "-r", "--name-only", "HEAD"],
            cwd=tmp_path, capture_output=True, text=True, check=True,
        ).stdout.strip().splitlines()
        assert head_files == [MEM_REL], (
            f"T-R2-a(a): HEAD deve contenere SOLO {MEM_REL!r}, trovato: {head_files}"
        )

        # (b) gas.py è ancora in staging
        staged = subprocess.run(
            ["git", "diff", "--cached", "--name-only"],
            cwd=tmp_path, capture_output=True, text=True, check=True,
        ).stdout.strip().splitlines()
        assert "gas.py" in staged, (
            f"T-R2-a(b): gas.py deve restare staged dopo commit -o, staged={staged}"
        )

    def test_r2_add_and_commit_breaks_staging(self, tmp_path):
        """T-R2-b: dimostra che `git add && git commit` NON è sicuro — viola l'asserzione (a).

        Questa è la prova che il bug §6 esiste con l'approccio naive.
        Con `add && commit`, il file motore staged entra nel commit insieme alla memoria
        → HEAD contiene ENTRAMBI i file, violando (a).
        """
        _init_repo_with_mem(tmp_path)

        engine = tmp_path / "gas.py"
        engine.write_text("# motore fittizio staged\n")
        subprocess.run(["git", "add", str(engine)], cwd=tmp_path, check=True, capture_output=True)

        mem = tmp_path / MEM_REL
        mem.write_text(
            "#1 — 2026-01-01 — APPROVATO — lezione iniziale\n"
            "#2 — 2026-08-19 — APPROVATO — nessuna lezione nuova\n"
        )
        subprocess.run(["git", "add", str(mem)], cwd=tmp_path, check=True, capture_output=True)

        subprocess.run(
            ["git", "commit", "-m", "naive add && commit"],
            cwd=tmp_path,
            env={**os.environ, "GIT_AUTHOR_NAME": "T", "GIT_AUTHOR_EMAIL": "t@t",
                 "GIT_COMMITTER_NAME": "T", "GIT_COMMITTER_EMAIL": "t@t"},
            check=True, capture_output=True,
        )

        head_files = subprocess.run(
            ["git", "diff-tree", "--no-commit-id", "-r", "--name-only", "HEAD"],
            cwd=tmp_path, capture_output=True, text=True, check=True,
        ).stdout.strip().splitlines()

        # Con add && commit, gas.py entra nel commit — violazione dell'asserzione (a)
        assert "gas.py" in head_files, (
            "T-R2-b: con add && commit gas.py dovrebbe essere nel commit (dimostra il bug)"
        )
        assert len(head_files) > 1, (
            "T-R2-b: con add && commit HEAD deve contenere più di un file (memoria + motore)"
        )

    def test_r2_noop_idempotent(self, tmp_path):
        """T-R2-c: se memoria_revisore.md non è cambiata, exit 0 (niente da committare).

        Verifica l'idempotenza: dopo /fine-task, una seconda chiamata allo script è innocua.
        """
        _init_repo_with_mem(tmp_path)
        # Non modifichiamo il file — identico a HEAD
        result = _run_commit_mem(tmp_path)
        assert result.returncode == 0, (
            f"T-R2-c: atteso exit 0 su noop, got {result.returncode}; stderr={result.stderr!r}"
        )

    def test_r2_fail_safe_not_a_git_repo(self, tmp_path):
        """T-R2-d: CLAUDE_PROJECT_DIR punta a una dir non-git → exit 0 (fail-safe §9).

        Non crasha; scrive un warning in gas_debug.log dentro CLAUDE_PROJECT_DIR.
        """
        not_a_repo = tmp_path / "not_a_repo"
        not_a_repo.mkdir()
        log_file = not_a_repo / "gas_debug.log"

        result = subprocess.run(
            ["bash", str(COMMIT_MEM_SCRIPT)],
            env={**os.environ, "CLAUDE_PROJECT_DIR": str(not_a_repo)},
            capture_output=True,
            text=True,
        )
        assert result.returncode == 0, (
            f"T-R2-d: atteso exit 0 (fail-safe), got {result.returncode}; stderr={result.stderr!r}"
        )
        assert log_file.exists(), (
            "T-R2-d: gas_debug.log deve essere creato con il warning di fail-safe"
        )
        assert "WARN" in log_file.read_text(), (
            f"T-R2-d: gas_debug.log deve contenere un warning, trovato: {log_file.read_text()!r}"
        )

    def test_r2_review_number_from_highest_not_last_line(self, tmp_path):
        """T-R2-f: quando le ultime righe sono note di lezione, il numero review
        deve venire dalla riga numerata più alta, non dall'ultima riga.

        Riproduce il bug del commit 83354d8 (#12 invece di #116):
        la riga finale contiene '(lezione #12)' → l'old script estraeva #12.
        Il fix usa grep '^#[0-9]+' per trovare solo le righe numerata.
        """
        _init_repo_with_mem(tmp_path)

        mem = tmp_path / MEM_REL
        mem.write_text(
            "#12 — 2026-06-01 — APPROVATO — lezione iniziale\n"
            "#116 — 2026-09-30 — APPROVATO CON RISERVE — Gate C1 scaffolding.\n"
            "- 2026-09-30 — Il vettore --flag=value (lezione #12) rimane aperto.\n"
        )

        result = _run_commit_mem(tmp_path)
        assert result.returncode == 0, (
            f"T-R2-f: exit 0 atteso, got {result.returncode}; stderr={result.stderr!r}"
        )

        # Il subject del commit deve contenere #116, non #12
        log = subprocess.run(
            ["git", "log", "-1", "--format=%s"],
            cwd=tmp_path, capture_output=True, text=True, check=True,
        ).stdout.strip()
        assert "#116" in log, (
            f"T-R2-f: subject deve contenere '#116', trovato: {log!r}"
        )
        assert "#12 " not in log and log.endswith("#116 — APPROVATO CON RISERVE") or "#116" in log, (
            f"T-R2-f: subject non deve estrarre #12 dalla nota di lezione, trovato: {log!r}"
        )
        # Verdetto
        assert "APPROVATO CON RISERVE" in log, (
            f"T-R2-f: verdetto atteso 'APPROVATO CON RISERVE', trovato: {log!r}"
        )

    def test_r2_fail_safe_mem_present_not_git(self, tmp_path):
        """T-R2-e: mem PRESENTE + dir NON-git → git commit fallisce (riga ~75) → WARN + exit 0.

        Esercita il path fail-safe alla riga ~75 dello script: MEM_FILE trovato,
        ma git commit -o fallisce perché la directory non è un repo git.
        A differenza di T-R2-d (file assente → exit precoce riga 64-66), qui il file
        esiste e l'errore emerge solo al git commit, coprendo il ramo finora scoperto.
        """
        not_a_repo = tmp_path / "not_a_repo"
        not_a_repo.mkdir()
        log_file = not_a_repo / "gas_debug.log"

        mem = not_a_repo / MEM_REL
        mem.parent.mkdir(parents=True, exist_ok=True)
        mem.write_text("#1 — 2026-01-01 — APPROVATO — lezione iniziale\n")

        result = subprocess.run(
            ["bash", str(COMMIT_MEM_SCRIPT)],
            env={**os.environ, "CLAUDE_PROJECT_DIR": str(not_a_repo)},
            capture_output=True,
            text=True,
        )

        assert result.returncode == 0, (
            f"T-R2-e: atteso exit 0 (fail-safe), got {result.returncode}; stderr={result.stderr!r}"
        )
        assert log_file.exists(), (
            "T-R2-e: gas_debug.log deve essere creato con il warning di fail-safe"
        )
        assert "WARN" in log_file.read_text(), (
            f"T-R2-e: gas_debug.log deve contenere WARN, trovato: {log_file.read_text()!r}"
        )


# ─── Helpers per TestPromemoriaEnd ───────────────────────────────────────────

def _make_git_commit(repo: Path, rel_path: str, content: str, msg: str) -> None:
    """Aggiunge un commit nel repo di test."""
    f = repo / rel_path
    f.parent.mkdir(parents=True, exist_ok=True)
    f.write_text(content)
    subprocess.run(["git", "add", rel_path], cwd=repo, check=True, capture_output=True)
    subprocess.run(
        ["git", "commit", "-m", msg],
        cwd=repo,
        check=True,
        capture_output=True,
        env={**os.environ,
             "GIT_AUTHOR_NAME": "T", "GIT_AUTHOR_EMAIL": "t@t.invalid",
             "GIT_COMMITTER_NAME": "T", "GIT_COMMITTER_EMAIL": "t@t.invalid"},
    )


def _init_bare_origin(work: Path, bare: Path) -> None:
    """Crea un bare repo come origin e vi pusha il branch main del repo di lavoro."""
    subprocess.run(["git", "init", "--bare", str(bare)], check=True, capture_output=True)
    subprocess.run(
        ["git", "remote", "add", "origin", str(bare)],
        cwd=work, check=True, capture_output=True,
    )
    subprocess.run(
        ["git", "push", "origin", "main"],
        cwd=work, check=True, capture_output=True,
    )


def _run_promemoria(
    repo: Path, *, stop_hook_active: bool = False, extra_env: dict | None = None,
    session_id: str = "", cwd: Path | None = None,
) -> subprocess.CompletedProcess:
    """Esegue promemoria_end.sh con CLAUDE_PROJECT_DIR puntato al repo di test.

    Passa il payload JSON Stop hook su stdin (simula il runtime Claude Code).
    `cwd`, se dato, finisce nel payload (il checkout del turno in corso, A1).
    """
    dati = {"stop_hook_active": stop_hook_active, "transcript_path": "",
            "session_id": session_id}
    if cwd is not None:
        dati["cwd"] = str(cwd)
    payload = json.dumps(dati)
    env = {**os.environ, "CLAUDE_PROJECT_DIR": str(repo)}
    if extra_env:
        env.update(extra_env)
    return subprocess.run(
        ["bash", str(PROMEMORIA_HOOK)],
        env=env,
        input=payload,
        capture_output=True,
        text=True,
        cwd=repo,
    )


def _make_broken_python3_path(tmp_path: Path) -> str:
    """PATH prepended with a fake python3 that exits 1 (simulates python3 absent)."""
    fake_bin = tmp_path / "fake_bin_no_py3"
    fake_bin.mkdir()
    fake_py = fake_bin / "python3"
    fake_py.write_text("#!/bin/bash\nexit 1\n")
    fake_py.chmod(0o755)
    return str(fake_bin) + ":" + os.environ.get("PATH", "")


def _is_blocked(result: subprocess.CompletedProcess) -> bool:
    """True se l'hook ha emesso una decisione di blocco JSON su stdout."""
    try:
        data = json.loads(result.stdout.strip())
        return data.get("decision") == "block"
    except (json.JSONDecodeError, AttributeError):
        return False


class TestPromemoriaEnd:
    """T-prom — hook promemoria_end.sh (blocco JSON su stdout, exit 0 in tutti i percorsi)."""

    def test_prom_1_no_commits_since_base_no_block(self, tmp_path):
        """T-prom-1: nessun commit di sessione → nessun blocco, exit 0."""
        work = tmp_path / "work"
        work.mkdir()
        _init_repo(work)
        bare = tmp_path / "origin.git"
        _init_bare_origin(work, bare)

        subprocess.run(
            ["git", "checkout", "-b", "feat/test"],
            cwd=work, check=True, capture_output=True,
        )

        result = _run_promemoria(work)
        assert result.returncode == 0, (
            f"T-prom-1: atteso exit 0, got {result.returncode}; stderr={result.stderr!r}"
        )
        assert not _is_blocked(result), (
            f"T-prom-1: nessun blocco atteso (SESSION_COMMITS=0), stdout={result.stdout!r}"
        )

    def test_prom_2_commits_no_handoff_blocks(self, tmp_path):
        """T-prom-2: commit di sessione senza handoff → blocco JSON su stdout, exit 0."""
        work = tmp_path / "work"
        work.mkdir()
        _init_repo(work)
        bare = tmp_path / "origin.git"
        _init_bare_origin(work, bare)

        subprocess.run(
            ["git", "checkout", "-b", "feat/test"],
            cwd=work, check=True, capture_output=True,
        )
        _make_git_commit(work, "some_file.txt", "contenuto\n", "feat: commit senza handoff")

        result = _run_promemoria(work)
        assert result.returncode == 0, (
            f"T-prom-2: atteso exit 0, got {result.returncode}; stderr={result.stderr!r}"
        )
        assert _is_blocked(result), (
            f"T-prom-2: atteso blocco JSON su stdout, stdout={result.stdout!r}"
        )

    def test_prom_3_handoff_as_last_commit_no_block(self, tmp_path):
        """T-prom-3: handoff come ultimo commit → nessun blocco, exit 0."""
        work = tmp_path / "work"
        work.mkdir()
        _init_repo(work)
        bare = tmp_path / "origin.git"
        _init_bare_origin(work, bare)

        subprocess.run(
            ["git", "checkout", "-b", "feat/test"],
            cwd=work, check=True, capture_output=True,
        )
        _make_git_commit(work, "some_file.txt", "ciao\n", "feat: qualcosa")
        _make_git_commit(work, "reports/handoff.md", "# handoff\n", "docs: aggiorna handoff")

        result = _run_promemoria(work)
        assert result.returncode == 0, (
            f"T-prom-3: atteso exit 0, got {result.returncode}; stderr={result.stderr!r}"
        )
        assert not _is_blocked(result), (
            f"T-prom-3: nessun blocco atteso (handoff è ultimo commit), stdout={result.stdout!r}"
        )

    def test_prom_3b_commits_after_handoff_blocks(self, tmp_path):
        """T-prom-3b: commit DOPO handoff → blocco (handoff non è più l'ultimo)."""
        work = tmp_path / "work"
        work.mkdir()
        _init_repo(work)
        bare = tmp_path / "origin.git"
        _init_bare_origin(work, bare)

        subprocess.run(
            ["git", "checkout", "-b", "feat/test"],
            cwd=work, check=True, capture_output=True,
        )
        _make_git_commit(work, "reports/handoff.md", "# handoff\n", "docs: aggiorna handoff")
        _make_git_commit(work, "extra.txt", "dopo\n", "feat: commit dopo handoff")

        result = _run_promemoria(work)
        assert result.returncode == 0, (
            f"T-prom-3b: atteso exit 0, got {result.returncode}; stderr={result.stderr!r}"
        )
        assert _is_blocked(result), (
            f"T-prom-3b: atteso blocco (commit dopo handoff), stdout={result.stdout!r}"
        )

    def test_prom_3c_only_chore_after_handoff_no_block(self, tmp_path):
        """T-prom-3c: solo chore(scrivi-rep): dopo handoff → nessun blocco."""
        work = tmp_path / "work"
        work.mkdir()
        _init_repo(work)
        bare = tmp_path / "origin.git"
        _init_bare_origin(work, bare)

        subprocess.run(
            ["git", "checkout", "-b", "feat/test"],
            cwd=work, check=True, capture_output=True,
        )
        _make_git_commit(work, "reports/handoff.md", "# handoff\n", "docs: aggiorna handoff")
        _make_git_commit(work, "reports/ultima_risposta.md", "testo\n",
                         "chore(scrivi-rep): ultima risposta salvata")

        result = _run_promemoria(work)
        assert result.returncode == 0, (
            f"T-prom-3c: atteso exit 0, got {result.returncode}; stderr={result.stderr!r}"
        )
        assert not _is_blocked(result), (
            f"T-prom-3c: nessun blocco atteso (solo chore dopo handoff), stdout={result.stdout!r}"
        )

    def test_prom_4_no_origin_warns_log_exit_0(self, tmp_path):
        """T-prom-4: nessun remote origin → WARN in gas_debug.log, exit 0, nessun blocco."""
        work = tmp_path / "work"
        work.mkdir()
        _init_repo(work)
        # Nessun remote: git merge-base origin/main HEAD fallirà

        subprocess.run(
            ["git", "checkout", "-b", "feat/no-origin"],
            cwd=work, check=True, capture_output=True,
        )
        _make_git_commit(work, "file.txt", "ciao\n", "feat: commit senza origin")

        log_file = work / "gas_debug.log"
        result = _run_promemoria(work)

        assert result.returncode == 0, (
            f"T-prom-4: atteso exit 0 (fail-safe), got {result.returncode}; stderr={result.stderr!r}"
        )
        assert log_file.exists(), (
            "T-prom-4: gas_debug.log deve essere creato con il WARN"
        )
        assert "WARN" in log_file.read_text(), (
            f"T-prom-4: gas_debug.log deve contenere WARN, trovato: {log_file.read_text()!r}"
        )
        assert not _is_blocked(result), (
            f"T-prom-4: nessun blocco atteso (fail-open su git error), stdout={result.stdout!r}"
        )

    def test_prom_5_head_on_main_silent_exit_0(self, tmp_path):
        """T-prom-5: HEAD su main → exit 0 silenzioso, nessun blocco."""
        work = tmp_path / "work"
        work.mkdir()
        _init_repo(work)
        # Resta su main (branch di default dopo _init_repo)

        result = _run_promemoria(work)

        assert result.returncode == 0, (
            f"T-prom-5: atteso exit 0 su main, got {result.returncode}; stderr={result.stderr!r}"
        )
        assert not _is_blocked(result), (
            f"T-prom-5: nessun blocco atteso su main, stdout={result.stdout!r}"
        )
        assert result.stdout == "", (
            f"T-prom-5: stdout deve essere vuoto su main, stdout={result.stdout!r}"
        )

    def test_prom_6_stop_hook_active_true_no_block(self, tmp_path):
        """T-prom-6: stop_hook_active=true → exit 0 silenzioso (anti-loop)."""
        work = tmp_path / "work"
        work.mkdir()
        _init_repo(work)
        bare = tmp_path / "origin.git"
        _init_bare_origin(work, bare)

        subprocess.run(
            ["git", "checkout", "-b", "feat/test"],
            cwd=work, check=True, capture_output=True,
        )
        # Commit senza handoff: normalmente bloccherebbe
        _make_git_commit(work, "file.txt", "ciao\n", "feat: commit senza handoff")

        result = _run_promemoria(work, stop_hook_active=True)
        assert result.returncode == 0, (
            f"T-prom-6: atteso exit 0 (anti-loop), got {result.returncode}; stderr={result.stderr!r}"
        )
        assert not _is_blocked(result), (
            f"T-prom-6: nessun blocco con stop_hook_active=true, stdout={result.stdout!r}"
        )
        assert result.stdout == "", (
            f"T-prom-6: stdout deve essere vuoto (anti-loop), stdout={result.stdout!r}"
        )

    def test_prom_7_non_git_dir_exit_0(self, tmp_path):
        """T-prom-7: directory non-git → exit 0 silenzioso (fail-open)."""
        non_git = tmp_path / "not_a_repo"
        non_git.mkdir()

        result = subprocess.run(
            ["bash", str(PROMEMORIA_HOOK)],
            env={**os.environ, "CLAUDE_PROJECT_DIR": str(non_git)},
            input=json.dumps({"stop_hook_active": False}),
            capture_output=True,
            text=True,
            cwd=non_git,
        )
        assert result.returncode == 0, (
            f"T-prom-7: atteso exit 0 su dir non-git, got {result.returncode}; stderr={result.stderr!r}"
        )
        assert not _is_blocked(result), (
            f"T-prom-7: nessun blocco atteso su dir non-git, stdout={result.stdout!r}"
        )

    def test_prom_8_stop_hook_active_no_python3_no_block(self, tmp_path):
        """T-prom-8: stop_hook_active=true + python3 assente → grep fallback → exit 0, nessun blocco."""
        work = tmp_path / "work"
        work.mkdir()
        _init_repo(work)
        bare = tmp_path / "origin.git"
        _init_bare_origin(work, bare)

        subprocess.run(
            ["git", "checkout", "-b", "feat/test"],
            cwd=work, check=True, capture_output=True,
        )
        _make_git_commit(work, "file.txt", "ciao\n", "feat: commit senza handoff")

        broken_path = _make_broken_python3_path(tmp_path)
        result = _run_promemoria(work, stop_hook_active=True, extra_env={"PATH": broken_path})
        assert result.returncode == 0, (
            f"T-prom-8: atteso exit 0 (grep fallback), got {result.returncode}; stderr={result.stderr!r}"
        )
        assert not _is_blocked(result), (
            f"T-prom-8: nessun blocco con stop_hook_active=true (grep fallback), stdout={result.stdout!r}"
        )

    def test_prom_8b_stop_hook_false_no_python3_blocks(self, tmp_path):
        """T-prom-8b: stop_hook_active=false + python3 assente + commit senza handoff → blocco JSON."""
        work = tmp_path / "work"
        work.mkdir()
        _init_repo(work)
        bare = tmp_path / "origin.git"
        _init_bare_origin(work, bare)

        subprocess.run(
            ["git", "checkout", "-b", "feat/test"],
            cwd=work, check=True, capture_output=True,
        )
        _make_git_commit(work, "file.txt", "ciao\n", "feat: commit senza handoff")

        broken_path = _make_broken_python3_path(tmp_path)
        result = _run_promemoria(work, stop_hook_active=False, extra_env={"PATH": broken_path})
        assert result.returncode == 0, (
            f"T-prom-8b: atteso exit 0, got {result.returncode}; stderr={result.stderr!r}"
        )
        assert _is_blocked(result), (
            f"T-prom-8b: atteso blocco JSON (python3 assente, stop_hook_active=false), stdout={result.stdout!r}"
        )


# ─── Helpers per TestCheckLanding ────────────────────────────────────────────

CHECK_LANDING = Path(__file__).parent.parent / "scripts" / "check_landing.sh"


def _run_check_landing(repo: Path, extra_env: dict | None = None) -> subprocess.CompletedProcess:
    """Esegue check_landing.sh con CLAUDE_PROJECT_DIR puntato al repo di test."""
    env = {**os.environ, "CLAUDE_PROJECT_DIR": str(repo)}
    if extra_env:
        env.update(extra_env)
    return subprocess.run(
        ["bash", str(CHECK_LANDING)],
        env=env,
        capture_output=True,
        text=True,
        cwd=repo,
    )


def _write_required_files(repo: Path) -> None:
    """Scrive i tre file di report obbligatori non vuoti."""
    for name in ("ultimo_report.md", "handoff.md", "diff_sessione.md"):
        f = repo / "reports" / name
        f.parent.mkdir(parents=True, exist_ok=True)
        f.write_text(f"# {name}\ncontenuto\n")


def _setup_repo_with_origin_and_files(work: Path, bare: Path) -> None:
    """Init repo, crea i file obbligatori, pusha su bare origin."""
    _init_repo(work)
    _write_required_files(work)
    subprocess.run(["git", "add", "-A"], cwd=work, check=True, capture_output=True)
    subprocess.run(
        ["git", "commit", "-m", "add reports"],
        cwd=work, check=True, capture_output=True,
        env={**os.environ,
             "GIT_AUTHOR_NAME": "T", "GIT_AUTHOR_EMAIL": "t@t.invalid",
             "GIT_COMMITTER_NAME": "T", "GIT_COMMITTER_EMAIL": "t@t.invalid"},
    )
    subprocess.run(["git", "init", "--bare", str(bare)], check=True, capture_output=True)
    subprocess.run(
        ["git", "remote", "add", "origin", str(bare)],
        cwd=work, check=True, capture_output=True,
    )
    subprocess.run(["git", "push", "origin", "main"], cwd=work, check=True, capture_output=True)


def _make_fake_gh(tmp_path: Path, script_body: str) -> dict:
    """Crea un fake gh script e restituisce env con PATH aggiornato."""
    bin_dir = tmp_path / "fakebin"
    bin_dir.mkdir(exist_ok=True)
    fake_gh = bin_dir / "gh"
    fake_gh.write_text(f"#!/usr/bin/env bash\n{script_body}\n")
    fake_gh.chmod(0o755)
    return {"PATH": f"{bin_dir}:{os.environ['PATH']}"}


class TestCheckLanding:
    """T-land — scripts/check_landing.sh (Check A file, B pushed, C PR)."""

    def test_land_1_all_ok_no_gh_exit_0(self, tmp_path):
        """T-land-1: file OK, HEAD pushato, gh non in PATH → exit 0 (Check C skip)."""
        work = tmp_path / "work"
        work.mkdir()
        bare = tmp_path / "origin.git"
        _setup_repo_with_origin_and_files(work, bare)

        # Rimuovi gh dal PATH per forzare lo skip del Check C
        env_no_gh = {"PATH": "/usr/bin:/bin"}
        result = _run_check_landing(work, extra_env=env_no_gh)

        assert result.returncode == 0, (
            f"T-land-1: atteso exit 0 (gh assente → skip C), got {result.returncode}; "
            f"stderr={result.stderr!r}"
        )

    def test_land_2_missing_file_exit_1(self, tmp_path):
        """T-land-2: reports/handoff.md assente → exit 1 (Check A bloccante)."""
        work = tmp_path / "work"
        work.mkdir()
        bare = tmp_path / "origin.git"
        _setup_repo_with_origin_and_files(work, bare)

        # Rimuovi handoff.md
        (work / "reports" / "handoff.md").unlink()

        result = _run_check_landing(work, extra_env={"PATH": "/usr/bin:/bin"})

        assert result.returncode == 1, (
            f"T-land-2: atteso exit 1 (file mancante), got {result.returncode}; "
            f"stderr={result.stderr!r}"
        )
        assert "FAIL" in result.stderr, (
            f"T-land-2: atteso FAIL in stderr, stderr={result.stderr!r}"
        )

    def test_land_3_empty_file_exit_1(self, tmp_path):
        """T-land-3: reports/ultimo_report.md presente ma vuoto → exit 1 (Check A bloccante)."""
        work = tmp_path / "work"
        work.mkdir()
        bare = tmp_path / "origin.git"
        _setup_repo_with_origin_and_files(work, bare)

        # Svuota il file
        (work / "reports" / "ultimo_report.md").write_text("")

        result = _run_check_landing(work, extra_env={"PATH": "/usr/bin:/bin"})

        assert result.returncode == 1, (
            f"T-land-3: atteso exit 1 (file vuoto), got {result.returncode}; "
            f"stderr={result.stderr!r}"
        )
        assert "FAIL" in result.stderr, (
            f"T-land-3: atteso FAIL in stderr, stderr={result.stderr!r}"
        )

    def test_land_tag_omonimo_non_maschera_head_non_pushato(self, tmp_path):
        """R-144-1 (verifica esterna #122, V-2): un tag "origin/main" su HEAD non pushato
        non fa passare il Check B: il confronto usa refs/remotes/origin/<branch>."""
        work = tmp_path / "work"
        work.mkdir()
        bare = tmp_path / "origin.git"
        _setup_repo_with_origin_and_files(work, bare)
        (work / "nuovo.txt").write_text("x\n")
        subprocess.run(["git", "add", "nuovo.txt"], cwd=work, check=True, capture_output=True)
        subprocess.run(
            ["git", "commit", "-m", "non pushato"], cwd=work, check=True, capture_output=True,
            env={**os.environ,
                 "GIT_AUTHOR_NAME": "T", "GIT_AUTHOR_EMAIL": "t@t.invalid",
                 "GIT_COMMITTER_NAME": "T", "GIT_COMMITTER_EMAIL": "t@t.invalid"},
        )
        subprocess.run(["git", "tag", "origin/main", "HEAD"], cwd=work,
                       check=True, capture_output=True)
        result = _run_check_landing(work, extra_env={"PATH": "/usr/bin:/bin"})
        assert result.returncode == 1, (
            f"atteso exit 1 (HEAD non pushato), got {result.returncode}; stderr={result.stderr!r}"
        )

    def test_land_4_remote_absent_exit_1(self, tmp_path):
        """T-land-4: nessun remote per il branch → exit 1 (Check B bloccante)."""
        work = tmp_path / "work"
        work.mkdir()
        _init_repo(work)
        _write_required_files(work)
        # Nessun remote: origin non esiste

        result = _run_check_landing(work, extra_env={"PATH": "/usr/bin:/bin"})

        assert result.returncode == 1, (
            f"T-land-4: atteso exit 1 (remote assente), got {result.returncode}; "
            f"stderr={result.stderr!r}"
        )
        assert "FAIL" in result.stderr, (
            f"T-land-4: atteso FAIL in stderr, stderr={result.stderr!r}"
        )

    def test_land_5_head_diverged_exit_1(self, tmp_path):
        """T-land-5: HEAD locale avanti di origin (diverged) → exit 1 (Check B bloccante)."""
        work = tmp_path / "work"
        work.mkdir()
        bare = tmp_path / "origin.git"
        _setup_repo_with_origin_and_files(work, bare)

        # Aggiungi un commit locale senza pushare
        _make_git_commit(work, "extra.txt", "extra\n", "feat: commit non pushato")

        result = _run_check_landing(work, extra_env={"PATH": "/usr/bin:/bin"})

        assert result.returncode == 1, (
            f"T-land-5: atteso exit 1 (HEAD diverged), got {result.returncode}; "
            f"stderr={result.stderr!r}"
        )
        assert "FAIL" in result.stderr, (
            f"T-land-5: atteso FAIL in stderr, stderr={result.stderr!r}"
        )

    def test_land_6_gh_available_no_pr_exit_1(self, tmp_path):
        """T-land-6: A e B OK, gh disponibile + auth OK ma nessuna PR → exit 1 (Check C bloccante)."""
        work = tmp_path / "work"
        work.mkdir()
        bare = tmp_path / "origin.git"
        _setup_repo_with_origin_and_files(work, bare)

        # Fake gh: auth status ok, pr list restituisce array vuoto
        fake_gh_script = (
            'case "$*" in\n'
            '  "auth status") exit 0;;\n'
            '  pr*) echo "[]"; exit 0;;\n'
            '  *) exit 1;;\n'
            'esac\n'
        )
        env_fake = _make_fake_gh(tmp_path, fake_gh_script)

        result = _run_check_landing(work, extra_env=env_fake)

        assert result.returncode == 1, (
            f"T-land-6: atteso exit 1 (nessuna PR), got {result.returncode}; "
            f"stderr={result.stderr!r}"
        )
        assert "FAIL" in result.stderr, (
            f"T-land-6: atteso FAIL in stderr, stderr={result.stderr!r}"
        )


# ─── TestPromemoriaCounter ────────────────────────────────────────────────────
#
# Verifica il nuovo comportamento a contatore di promemoria_end.sh:
#   - 1°/2°/3° invocazione → blocca (JSON su stdout)
#   - 4° invocazione → fail-open + WARNING su stderr (nessun JSON di blocco)
#   - Handoff fresco dopo blocchi → azzera il contatore
#
# Tutti i test usano repo git temporanei reali con un bare origin (per merge-base).

FINE_TASK_FINALE = Path(__file__).parent.parent / "scripts" / "fine_task_finale.sh"


def _run_promemoria_fresh(repo: Path, session_id: str = "") -> subprocess.CompletedProcess:
    """Esegue promemoria_end.sh con stop_hook_active=false (condizione di blocco potenziale)."""
    return _run_promemoria(repo, stop_hook_active=False, session_id=session_id)


def _read_prom_counter(repo: Path) -> int:
    """Legge il contatore da promemoria_block_count (formato 'session_id:count')."""
    raw = (repo / ".git" / "promemoria_block_count").read_text().strip()
    return int(raw.split(":")[-1])


class TestPromemoriaCounter:
    """T-prom-counter — comportamento a contatore (max 3 blocchi, poi fail-open)."""

    def _setup_repo_with_commit_no_handoff(self, tmp_path: Path):
        """Init repo con origin, feature branch, commit senza handoff (blocco atteso)."""
        work = tmp_path / "work"
        work.mkdir()
        _init_repo(work)
        bare = tmp_path / "origin.git"
        _init_bare_origin(work, bare)
        subprocess.run(
            ["git", "checkout", "-b", "feat/test-counter"],
            cwd=work, check=True, capture_output=True,
        )
        _make_git_commit(work, "some_file.txt", "contenuto\n", "feat: commit senza handoff")
        return work

    def test_prom_counter_1st_blocks(self, tmp_path):
        """T-prom-counter-1: 1° invocazione → blocca (JSON su stdout, count=1)."""
        work = self._setup_repo_with_commit_no_handoff(tmp_path)
        result = _run_promemoria_fresh(work)
        assert result.returncode == 0, f"T-prom-counter-1: atteso exit 0, got {result.returncode}"
        assert _is_blocked(result), (
            f"T-prom-counter-1: atteso blocco JSON al 1° tentativo, stdout={result.stdout!r}"
        )
        count = _read_prom_counter(work)
        assert count == 1, f"T-prom-counter-1: contatore atteso 1, trovato {count}"

    def test_prom_counter_2nd_blocks(self, tmp_path):
        """T-prom-counter-2: 2° invocazione → blocca ancora (count=2)."""
        work = self._setup_repo_with_commit_no_handoff(tmp_path)
        _run_promemoria_fresh(work)  # 1° invocazione
        result = _run_promemoria_fresh(work)  # 2° invocazione
        assert result.returncode == 0
        assert _is_blocked(result), (
            f"T-prom-counter-2: atteso blocco JSON al 2° tentativo, stdout={result.stdout!r}"
        )
        count = _read_prom_counter(work)
        assert count == 2, f"T-prom-counter-2: contatore atteso 2, trovato {count}"

    def test_prom_counter_3rd_blocks(self, tmp_path):
        """T-prom-counter-3: 3° invocazione → blocca ancora (count=3)."""
        work = self._setup_repo_with_commit_no_handoff(tmp_path)
        for _ in range(2):
            _run_promemoria_fresh(work)
        result = _run_promemoria_fresh(work)  # 3°
        assert result.returncode == 0
        assert _is_blocked(result), (
            f"T-prom-counter-3: atteso blocco JSON al 3° tentativo, stdout={result.stdout!r}"
        )
        count = _read_prom_counter(work)
        assert count == 3, f"T-prom-counter-3: contatore atteso 3, trovato {count}"

    def test_prom_counter_4th_fail_open(self, tmp_path):
        """T-prom-counter-4: 4° invocazione → fail-open (nessun blocco JSON) + WARNING su stderr."""
        work = self._setup_repo_with_commit_no_handoff(tmp_path)
        for _ in range(3):
            _run_promemoria_fresh(work)
        result = _run_promemoria_fresh(work)  # 4°
        assert result.returncode == 0, f"T-prom-counter-4: atteso exit 0, got {result.returncode}"
        assert not _is_blocked(result), (
            f"T-prom-counter-4: atteso fail-open (nessun blocco JSON) al 4° tentativo, "
            f"stdout={result.stdout!r}"
        )
        assert result.stderr.strip(), (
            "T-prom-counter-4: atteso WARNING su stderr al 4° tentativo"
        )
        assert "WARN" in result.stderr or "warn" in result.stderr.lower(), (
            f"T-prom-counter-4: WARNING deve contenere 'WARN', stderr={result.stderr!r}"
        )

    def test_prom_counter_reason_is_imperative(self, tmp_path):
        """T-prom-counter-reason: il blocco usa la reason imperativa richiesta."""
        work = self._setup_repo_with_commit_no_handoff(tmp_path)
        result = _run_promemoria_fresh(work)
        assert _is_blocked(result), f"T-prom-counter-reason: atteso blocco, stdout={result.stdout!r}"
        data = json.loads(result.stdout.strip())
        reason = data.get("reason", "")
        assert "fine-task" in reason.lower() or "/fine-task" in reason, (
            f"T-prom-counter-reason: reason deve menzionare /fine-task, reason={reason!r}"
        )
        assert "obbligatorio" in reason.lower() or "ORA" in reason, (
            f"T-prom-counter-reason: reason deve essere imperativa ('obbligatorio' o 'ORA'), "
            f"reason={reason!r}"
        )

    def test_prom_counter_fresh_handoff_resets_counter(self, tmp_path):
        """T-prom-counter-reset: handoff fresco azzera il contatore."""
        work = self._setup_repo_with_commit_no_handoff(tmp_path)
        for _ in range(2):
            _run_promemoria_fresh(work)
        count_before = _read_prom_counter(work)
        assert count_before == 2

        # Aggiungi commit con handoff
        _make_git_commit(work, "reports/handoff.md", "# handoff\n", "docs: handoff fresco")
        result = _run_promemoria_fresh(work)
        assert result.returncode == 0
        assert not _is_blocked(result), (
            f"T-prom-counter-reset: nessun blocco atteso con handoff fresco, "
            f"stdout={result.stdout!r}"
        )
        assert not (work / ".git" / "promemoria_block_count").exists(), (
            "T-prom-counter-reset: il file contatore deve essere rimosso dopo handoff fresco"
        )

    def test_prom_counter_session_id_resets_on_new_session(self, tmp_path):
        """T-prom-counter-session: cambio session_id → contatore riparte da 0 (B1)."""
        work = self._setup_repo_with_commit_no_handoff(tmp_path)

        # Sessione A: 4 tentativi → il 4° è fail-open
        for _ in range(3):
            r = _run_promemoria_fresh(work, session_id="session-A")
            assert _is_blocked(r), "sessione-A tentativo 1-3: atteso blocco"
        r4 = _run_promemoria_fresh(work, session_id="session-A")
        assert not _is_blocked(r4), "sessione-A tentativo 4: atteso fail-open"

        # Nuova sessione B: counter deve ripartire da 0 → primo tentativo blocca di nuovo
        r_b1 = _run_promemoria_fresh(work, session_id="session-B")
        assert _is_blocked(r_b1), (
            f"T-prom-counter-session: sessione-B 1° tentativo: atteso blocco (reset), "
            f"stdout={r_b1.stdout!r}"
        )
        count_b = _read_prom_counter(work)
        assert count_b == 1, (
            f"T-prom-counter-session: contatore sessione-B atteso 1, trovato {count_b}"
        )


# ─── TestFinaleScript ────────────────────────────────────────────────────────
#
# Verifica scripts/fine_task_finale.sh su repo git temporanei reali.
#   T-finale-1: branch main → exit 1 (mai push su main)
#   T-finale-2: check_handoff fallisce → exit 1, nessun push
#   T-finale-3: tutto verde → URL_HANDOFF stampato su stdout, exit 0
#   T-finale-4: IP in reports/ → exit 1, nessun push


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


def _run_finale(
    repo: Path,
    extra_env: dict | None = None,
    cwd: Path | None = None,
) -> subprocess.CompletedProcess:
    """Esegue fine_task_finale.sh con CLAUDE_PROJECT_DIR puntato al repo di test."""
    env = {**os.environ, "CLAUDE_PROJECT_DIR": str(repo)}
    if extra_env:
        env.update(extra_env)
    return subprocess.run(
        ["bash", str(FINE_TASK_FINALE)],
        env=env,
        capture_output=True,
        text=True,
        cwd=cwd or repo,
    )


def _make_git_commit_env(repo: Path, rel_path: str, content: str, msg: str) -> None:
    """Commit con GIT_{AUTHOR,COMMITTER} espliciti (compatibile con repo senza config)."""
    f = repo / rel_path
    f.parent.mkdir(parents=True, exist_ok=True)
    f.write_text(content)
    subprocess.run(["git", "add", rel_path], cwd=repo, check=True, capture_output=True)
    subprocess.run(
        ["git", "commit", "-m", msg],
        cwd=repo, check=True, capture_output=True,
        env={**os.environ,
             "GIT_AUTHOR_NAME": "T", "GIT_AUTHOR_EMAIL": "t@t.invalid",
             "GIT_COMMITTER_NAME": "T", "GIT_COMMITTER_EMAIL": "t@t.invalid"},
    )


class TestFinaleScript:
    """T-finale — scripts/fine_task_finale.sh."""

    def test_finale_1_main_branch_rejected(self, tmp_path):
        """T-finale-1: HEAD su main → exit 1, messaggio errore su stderr."""
        _init_repo(tmp_path)
        # HEAD su main (default dopo _init_repo)
        result = _run_finale(tmp_path)
        assert result.returncode == 1, (
            f"T-finale-1: atteso exit 1 (main), got {result.returncode}; stderr={result.stderr!r}"
        )
        assert "main" in result.stderr.lower() or "ERRORE" in result.stderr, (
            f"T-finale-1: messaggio deve menzionare 'main', stderr={result.stderr!r}"
        )

    def test_finale_2_check_handoff_fails_exit_1_no_push(self, tmp_path):
        """T-finale-2: check_handoff fallisce → exit 1, nessun push.

        Setup: feature branch con commit che include sia foo.txt sia reports/handoff.md,
        ma §2 di handoff.md dichiara solo foo.txt (mismatch → check_handoff exit 1).
        """
        bare = tmp_path / "bare"
        work = tmp_path / "work"
        _init_repo(work)
        subprocess.run(["git", "init", "--bare", str(bare)], check=True, capture_output=True)
        subprocess.run(
            ["git", "remote", "add", "origin", str(bare)],
            cwd=work, check=True, capture_output=True,
        )
        subprocess.run(["git", "push", "origin", "main"], cwd=work, check=True, capture_output=True)
        subprocess.run(
            ["git", "checkout", "-b", "feat/test-finale"],
            cwd=work, check=True, capture_output=True,
        )

        # §2 dichiara solo foo.txt ma il diff reale è {foo.txt, reports/handoff.md}
        handoff_content = (
            "# HANDOFF\n\n"
            "## §2 GIT DIFF --STAT (sessione)\n\n"
            "```\n"
            " foo.txt | 1 +\n"
            " 1 file changed, 1 insertion(+)\n"
            "```\n\n"
            "## §4 VERDETTO DEL REVISORE (per commit motore)\n\n"
            "nessun diff motore, revisore non richiesto.\n"
        )
        _make_git_commit_env(work, "foo.txt", "bar\n", "feat: foo")
        _make_git_commit_env(work, "reports/handoff.md", handoff_content, "docs: handoff (§2 incompleto)")

        before_sha = subprocess.run(
            ["git", "--git-dir", str(bare), "rev-parse", "refs/heads/main"],
            capture_output=True, text=True, check=True,
        ).stdout.strip()

        result = _run_finale(work, cwd=work)

        assert result.returncode == 1, (
            f"T-finale-2: atteso exit 1 (check_handoff rosso), got {result.returncode}; "
            f"stderr={result.stderr!r}"
        )
        # Nessun push: il branch non deve esistere su origin
        rev = subprocess.run(
            ["git", "--git-dir", str(bare), "rev-parse", "refs/heads/feat/test-finale"],
            capture_output=True, text=True,
        )
        branch_exists_on_origin = rev.returncode == 0
        assert not branch_exists_on_origin, (
            f"T-finale-2: il branch non deve essere pushato dopo check_handoff rosso, "
            f"trovato su origin: {rev.stdout.strip()!r}"
        )

    def test_finale_3_all_green_no_handoff_url_not_available(self, tmp_path):
        """T-finale-3: diff vuoto → handoff.md non rigenerato → URL_HANDOFF: non disponibile (B2)."""
        bare = tmp_path / "bare"
        work = tmp_path / "work"
        _init_repo(work)
        subprocess.run(["git", "init", "--bare", str(bare)], check=True, capture_output=True)
        subprocess.run(
            ["git", "remote", "add", "origin", str(bare)],
            cwd=work, check=True, capture_output=True,
        )
        subprocess.run(["git", "push", "origin", "main"], cwd=work, check=True, capture_output=True)
        subprocess.run(
            ["git", "checkout", "-b", "feat/test-green"],
            cwd=work, check=True, capture_output=True,
        )
        subprocess.run(
            ["git", "push", "-u", "origin", "feat/test-green"],
            cwd=work, check=True, capture_output=True,
        )
        # Nessun commit sul branch → diff BASE..HEAD vuoto → handoff.md non rigenerato
        # Nessun file in reports/ → Gate IP OK

        result = _run_finale(work, cwd=work)

        assert result.returncode == 0, (
            f"T-finale-3: atteso exit 0, got {result.returncode}; "
            f"stderr={result.stderr!r} stdout={result.stdout!r}"
        )
        assert "URL_HANDOFF: non disponibile" in result.stdout, (
            f"T-finale-3: atteso 'URL_HANDOFF: non disponibile' (handoff non rigenerato), "
            f"stdout={result.stdout!r}"
        )
        assert "raw.githubusercontent.com" not in result.stdout, (
            f"T-finale-3: NON atteso URL reale quando handoff non rigenerato, stdout={result.stdout!r}"
        )

    def test_finale_3b_handoff_regenerated_url_printed(self, tmp_path):
        """T-finale-3b: reports/handoff.md nel diff sessione → URL reale con SHA lungo."""
        bare = tmp_path / "bare"
        work = tmp_path / "work"
        _init_repo(work)
        subprocess.run(["git", "init", "--bare", str(bare)], check=True, capture_output=True)
        subprocess.run(
            ["git", "remote", "add", "origin", str(bare)],
            cwd=work, check=True, capture_output=True,
        )
        subprocess.run(["git", "push", "origin", "main"], cwd=work, check=True, capture_output=True)
        subprocess.run(
            ["git", "checkout", "-b", "feat/test-3b"],
            cwd=work, check=True, capture_output=True,
        )
        # Commit reports/handoff.md con §2 valido (solo reports/handoff.md) e §4 OK, nessun IP
        handoff_valid = (
            "# HANDOFF\n\n"
            "## §2 GIT DIFF --STAT (sessione)\n\n"
            "```\n"
            " reports/handoff.md | 10 ++\n"
            " 1 file changed, 10 insertions(+)\n"
            "```\n\n"
            "## §4 VERDETTO DEL REVISORE (per commit motore)\n\n"
            "nessun diff motore, revisore non richiesto.\n"
        )
        _make_git_commit_env(work, "reports/handoff.md", handoff_valid, "docs: handoff rigenerato")
        # Pusha il branch (con tracking) — il push successivo dentro lo script è no-op
        subprocess.run(
            ["git", "push", "-u", "origin", "feat/test-3b"],
            cwd=work, check=True, capture_output=True,
        )
        sha = subprocess.run(
            ["git", "rev-parse", "HEAD"], cwd=work, capture_output=True, text=True, check=True,
        ).stdout.strip()

        result = _run_finale(work, cwd=work)

        assert result.returncode == 0, (
            f"T-finale-3b: atteso exit 0, got {result.returncode}; "
            f"stderr={result.stderr!r} stdout={result.stdout!r}"
        )
        assert "raw.githubusercontent.com" in result.stdout, (
            f"T-finale-3b: URL reale atteso su stdout, stdout={result.stdout!r}"
        )
        assert sha in result.stdout, (
            f"T-finale-3b: URL deve contenere SHA lungo {sha!r}, stdout={result.stdout!r}"
        )

    def test_finale_5_push_fallito_exit_1_con_messaggio(self, tmp_path):
        """T-finale-5 (R-150-1): push rifiutato dal remoto → exit 1 documentato + messaggio,
        non il codice grezzo di git (con `set -e` attivo il ramo del messaggio era morto)."""
        bare = tmp_path / "bare"
        work = tmp_path / "work"
        _init_repo(work)
        subprocess.run(["git", "init", "--bare", str(bare)], check=True, capture_output=True)
        subprocess.run(
            ["git", "remote", "add", "origin", str(bare)],
            cwd=work, check=True, capture_output=True,
        )
        subprocess.run(["git", "push", "origin", "main"], cwd=work, check=True, capture_output=True)
        subprocess.run(
            ["git", "checkout", "-b", "feat/test-push-ko"],
            cwd=work, check=True, capture_output=True,
        )
        subprocess.run(
            ["git", "push", "-u", "origin", "feat/test-push-ko"],
            cwd=work, check=True, capture_output=True,
        )
        _make_git_commit_env(work, "foo.txt", "x\n", "feat: commit da pushare")
        hook = bare / "hooks" / "pre-receive"
        hook.write_text("#!/bin/sh\necho rifiutato >&2\nexit 1\n")
        hook.chmod(0o755)

        result = _run_finale(work, cwd=work)

        assert result.returncode == 1, (
            f"T-finale-5: atteso exit 1, got {result.returncode}; stderr={result.stderr!r}"
        )
        assert "git push fallito" in result.stderr, (
            f"T-finale-5: atteso il messaggio del ramo di errore, stderr={result.stderr!r}"
        )
        # R-166-2: l'uscita è quella del ramo del push, non la guardia HEAD==@{u} dopo.
        assert "HEAD (" not in result.stderr, result.stderr
        assert "URL_HANDOFF" not in result.stdout

    def test_finale_g3_avviso_token_admin_non_blocca(self, tmp_path):
        """G-3 (solo avviso): con un gh il cui token amministra il repo, fine_task_finale
        stampa l'avviso PRIMA del push e prosegue comunque (exit 0, URL stampato)."""
        bare = tmp_path / "bare"
        work = tmp_path / "work"
        _init_repo(work)
        subprocess.run(["git", "init", "--bare", str(bare)], check=True, capture_output=True)
        subprocess.run(["git", "remote", "add", "origin", str(bare)],
                       cwd=work, check=True, capture_output=True)
        subprocess.run(["git", "push", "origin", "main"], cwd=work, check=True, capture_output=True)
        subprocess.run(["git", "checkout", "-b", "feat/g3"], cwd=work, check=True, capture_output=True)
        subprocess.run(["git", "push", "-u", "origin", "feat/g3"], cwd=work, check=True,
                       capture_output=True)
        gh_bin = tmp_path / "ghbin"
        gh_bin.mkdir()
        (gh_bin / "gh").write_text("#!/usr/bin/env bash\nexit 0\n")
        (gh_bin / "gh").chmod(0o755)
        result = _run_finale(work, extra_env={"PATH": f"{gh_bin}:{os.environ['PATH']}"}, cwd=work)
        assert result.returncode == 0, result.stderr
        assert "AVVISO G-3" in result.stderr and "AMMINISTRA" in result.stderr, result.stderr
        assert result.stderr.index("AVVISO G-3") < result.stderr.index("=== Push ===")

    def test_finale_4_ip_in_reports_exit_1_no_push(self, tmp_path):
        """T-finale-4: IP in reports/ (committed) → exit 1, nessun nuovo push."""
        bare = tmp_path / "bare"
        work = tmp_path / "work"
        _init_repo(work)
        subprocess.run(["git", "init", "--bare", str(bare)], check=True, capture_output=True)
        subprocess.run(
            ["git", "remote", "add", "origin", str(bare)],
            cwd=work, check=True, capture_output=True,
        )
        subprocess.run(["git", "push", "origin", "main"], cwd=work, check=True, capture_output=True)
        subprocess.run(
            ["git", "checkout", "-b", "feat/test-ip"],
            cwd=work, check=True, capture_output=True,
        )

        # §2 vuoto e §4 "nessun diff motore" → check_handoff non applicabile, check_verdetto OK
        # MA ci sono IP nel reports/handoff.md
        handoff_ip = (
            "# HANDOFF\n\n"
            "## §2 GIT DIFF --STAT (sessione)\n\n"
            "```\n"
            " reports/handoff.md | 1 +\n"
            " 1 file changed, 1 insertion(+)\n"
            "```\n\n"
            "## §4 VERDETTO DEL REVISORE (per commit motore)\n\n"
            "nessun diff motore, revisore non richiesto.\n\n"
            "## §6 STATO CI\n\n"
            "Connessione al server 192.168.1.1 riuscita.\n"  # gasmerge-ip-ok
        )
        _make_git_commit_env(work, "reports/handoff.md", handoff_ip, "docs: handoff con IP")

        result = _run_finale(work, cwd=work)

        assert result.returncode == 1, (
            f"T-finale-4: atteso exit 1 (IP trovato), got {result.returncode}; "
            f"stderr={result.stderr!r}"
        )
        assert "IP trovato" in result.stderr, (
            f"T-finale-4: stderr deve contenere 'IP trovato', stderr={result.stderr!r}"
        )

    def test_finale_4b_ip_outside_reports_exit_1(self, tmp_path):
        """T-finale-4b: IP fuori da reports/ senza token → exit 1 (full-tree check)."""
        bare = tmp_path / "bare"
        work = tmp_path / "work"
        _init_repo(work)
        subprocess.run(["git", "init", "--bare", str(bare)], check=True, capture_output=True)
        subprocess.run(
            ["git", "remote", "add", "origin", str(bare)],
            cwd=work, check=True, capture_output=True,
        )
        subprocess.run(["git", "push", "origin", "main"], cwd=work, check=True, capture_output=True)
        subprocess.run(
            ["git", "checkout", "-b", "feat/test-4b"],
            cwd=work, check=True, capture_output=True,
        )

        # File fuori da reports/ con IP non-loopback, senza token
        _make_git_commit_env(work, "scripts/test_ip.sh", "echo 10.0.0.1\n", "chore: script con IP")  # gasmerge-ip-ok

        result = _run_finale(work, cwd=work)

        assert result.returncode == 1, (
            f"T-finale-4b: atteso exit 1 (IP fuori reports/), got {result.returncode}; "
            f"stderr={result.stderr!r}"
        )
        assert "IP trovato" in result.stderr, (
            f"T-finale-4b: stderr deve contenere 'IP trovato', stderr={result.stderr!r}"
        )

    def test_finale_4d_path_avvelenato_non_allowlista(self, tmp_path):
        """R-147-1: un PATH che contiene "gasmerge-ip-ok" non allowlista le sue righe:
        il marker vale solo nel contenuto della riga."""
        bare = tmp_path / "bare"
        work = tmp_path / "work"
        _init_repo(work)
        subprocess.run(["git", "init", "--bare", str(bare)], check=True, capture_output=True)
        subprocess.run(["git", "remote", "add", "origin", str(bare)],
                       cwd=work, check=True, capture_output=True)
        subprocess.run(["git", "push", "origin", "main"], cwd=work, check=True, capture_output=True)
        subprocess.run(["git", "checkout", "-b", "feat/test-4d"],
                       cwd=work, check=True, capture_output=True)
        _make_git_commit_env(work, "docs/gasmerge-ip-ok.sh", "echo 10.0.0.1\n",  # gasmerge-ip-ok
                             "chore: path avvelenato")
        result = _run_finale(work, cwd=work)
        assert result.returncode == 1, (
            f"atteso exit 1 (path avvelenato), got {result.returncode}; stderr={result.stderr!r}"
        )
        assert "IP trovato" in result.stderr, result.stderr

    def _repo_finale_con_bytes(self, tmp_path: Path, data: bytes, branch: str) -> Path:
        """Repo con origin, branch `branch` e un commit che aggiunge a.dat = data."""
        bare = tmp_path / "bare"
        work = tmp_path / "work"
        _init_repo(work)
        subprocess.run(["git", "init", "--bare", str(bare)], check=True, capture_output=True)
        subprocess.run(["git", "remote", "add", "origin", str(bare)],
                       cwd=work, check=True, capture_output=True)
        subprocess.run(["git", "push", "origin", "main"], cwd=work, check=True, capture_output=True)
        subprocess.run(["git", "checkout", "-b", branch], cwd=work, check=True, capture_output=True)
        (work / "a.dat").write_bytes(data)
        subprocess.run(["git", "add", "a.dat"], cwd=work, check=True, capture_output=True)
        subprocess.run(["git", "commit", "-m", "dati"], cwd=work, check=True, capture_output=True,
                       env={**os.environ,
                            "GIT_AUTHOR_NAME": "T", "GIT_AUTHOR_EMAIL": "t@t.invalid",
                            "GIT_COMMITTER_NAME": "T", "GIT_COMMITTER_EMAIL": "t@t.invalid"})
        return work

    def _stub_git(self, tmp_path: Path, body: str) -> dict[str, str]:
        """Stub git in PATH: `body` gira prima di delegare al git reale ($REAL_GIT)."""
        real_git = shutil.which("git") or "/usr/bin/git"
        bin_dir = tmp_path / "gitbin"
        bin_dir.mkdir()
        stub = bin_dir / "git"
        stub.write_text(f"#!/usr/bin/env bash\nREAL_GIT=\"{real_git}\"\n{body}\nexec \"$REAL_GIT\" \"$@\"\n")
        stub.chmod(0o755)
        return {"PATH": f"{bin_dir}:{os.environ['PATH']}"}

    def test_finale_4f_riga_latin1_con_ip(self, tmp_path):
        """R-149-1 (gemello di gasmerge): riga non UTF-8 con IP → STOP (LC_ALL=C su
        git grep, sed e grep del filtro)."""
        work = self._repo_finale_con_bytes(tmp_path, b"caf\xe9 10.0.0.1\n", "feat/4f")  # gasmerge-ip-ok
        r = subprocess.run(["bash", str(FINE_TASK_FINALE)], cwd=work, capture_output=True,
                           env={**os.environ, "CLAUDE_PROJECT_DIR": str(work)})
        err = r.stderr.decode("utf-8", errors="replace")
        assert r.returncode == 1, f"atteso exit 1 (latin1), got {r.returncode}; stderr={err!r}"
        assert "IP trovato" in err, err

    @pytest.mark.parametrize("data", [
        b"caf\xe910.0.0.1\n",           # gasmerge-ip-ok
        b"10.0.0.1\xe9\n",              # gasmerge-ip-ok
    ])
    def test_finale_4f_bis_byte_attaccato_locale_utf8(self, tmp_path, monkeypatch, data):
        """V-2 #124/#125 (discriminazione su glibc): in locale UTF-8 un byte non UTF-8
        attaccato all'IP lo nasconde a git grep/grep; solo LC_ALL=C nel gate lo vede."""
        loc = _esigi_locale_utf8()
        monkeypatch.setenv("LC_ALL", loc)
        work = self._repo_finale_con_bytes(tmp_path, data, "feat/4f-bis")
        r = subprocess.run(["bash", str(FINE_TASK_FINALE)], cwd=work, capture_output=True,
                           env={**os.environ, "CLAUDE_PROJECT_DIR": str(work)})
        err = r.stderr.decode("utf-8", errors="replace")
        assert r.returncode == 1, f"atteso exit 1, got {r.returncode}; stderr={err!r}"
        assert "IP trovato" in err, err
        # La riga bloccata va mostrata (grep -Fx in UTF-8 stamperebbe "binary file matches").
        assert b"10.0.0.1" in r.stderr, err  # gasmerge-ip-ok

    def test_finale_4g_errore_grep_allowlist_stop(self, tmp_path):
        """R-149-1 (gemello di R-148-1): la git grep con --and fallisce → STOP, mai
        "tutti allowlistati"."""
        work = self._repo_finale_con_bytes(tmp_path, b"host 10.0.0.1\n", "feat/4g")  # gasmerge-ip-ok
        env = self._stub_git(
            tmp_path,
            "if [ \"$1\" = grep ] && printf '%s\\n' \"$@\" | grep -qx -- '--and'; then exit 2; fi")
        result = _run_finale(work, extra_env=env, cwd=work)
        assert result.returncode == 1, result.stderr
        assert "git grep (allowlist)" in result.stderr, result.stderr
        assert "allowlistati" not in result.stderr, result.stderr

    def test_finale_4h_tree_non_risolvibile_stop(self, tmp_path):
        """R-149-1: rev-parse del tree di HEAD fallisce → STOP esplicito."""
        work = self._repo_finale_con_bytes(tmp_path, b"x\n", "feat/4h")
        env = self._stub_git(
            tmp_path,
            "if [ \"$1\" = rev-parse ] && printf '%s\\n' \"$@\" | grep -q '\\^{tree}'; then exit 1; fi")
        result = _run_finale(work, extra_env=env, cwd=work)
        assert result.returncode == 1, result.stderr
        assert "tree di HEAD non risolvibile" in result.stderr, result.stderr
        # Si ferma SUBITO: non arriva a una git grep su un tree vuoto.
        assert "git grep uscito con codice" not in result.stderr, result.stderr

    def test_finale_4i_tree_unico_fra_le_due_grep(self, tmp_path):
        """R-148-2: se HEAD si sposta fra le due git grep (IP a un'altra riga), il gate
        resta chiuso perché entrambe leggono lo stesso tree."""
        work = self._repo_finale_con_bytes(tmp_path, b"host 10.0.0.1\n", "feat/4i")  # gasmerge-ip-ok
        (work / "a.dat").write_bytes(b"\n\nhost 10.0.0.1\n")  # gasmerge-ip-ok
        subprocess.run(["git", "commit", "-qam", "sposta"], cwd=work, check=True, capture_output=True,
                       env={**os.environ,
                            "GIT_AUTHOR_NAME": "T", "GIT_AUTHOR_EMAIL": "t@t.invalid",
                            "GIT_COMMITTER_NAME": "T", "GIT_COMMITTER_EMAIL": "t@t.invalid"})
        spostato = subprocess.run(["git", "rev-parse", "HEAD"], cwd=work, check=True,
                                  capture_output=True, text=True).stdout.strip()
        subprocess.run(["git", "reset", "-q", "--hard", "HEAD~1"], cwd=work, check=True,
                       capture_output=True)
        env = self._stub_git(
            tmp_path,
            "if [ \"$1\" = grep ] && ! printf '%s\\n' \"$@\" | grep -qx -- '--and'; then\n"
            "  \"$REAL_GIT\" \"$@\"; rc=$?\n"
            f"  \"$REAL_GIT\" update-ref HEAD {spostato}\n"
            "  exit $rc\nfi")
        result = _run_finale(work, extra_env=env, cwd=work)
        assert result.returncode == 1, result.stderr
        assert "IP trovato" in result.stderr, result.stderr

    def test_finale_4j_errore_prima_grep_stop(self, tmp_path):
        """V-1(a) verifica #124: la PRIMA git grep (senza --and) esce con 128 → STOP
        prima del push (ramo `*)` del gate IP)."""
        work = self._repo_finale_con_bytes(tmp_path, b"x\n", "feat/4j")
        env = self._stub_git(
            tmp_path,
            "if [ \"$1\" = grep ] && ! printf '%s\\n' \"$@\" | grep -qx -- '--and'; then exit 128; fi")
        result = _run_finale(work, extra_env=env, cwd=work)
        assert result.returncode == 1, result.stderr
        assert "git grep uscito con codice 128" in result.stderr, result.stderr
        assert "=== Push ===" not in result.stderr, result.stderr

    def test_finale_4k_solo_loopback_passa(self, tmp_path):
        """V-1(b) verifica #124: una riga con soli 127.x.x.x è esente dal gate IP."""
        work = self._repo_finale_con_bytes(tmp_path, b"bind 127.0.0.1\n", "feat/4k")
        result = _run_finale(work, cwd=work)
        assert "tutti gli IP sono loopback (127.x.x.x) — OK" in result.stderr, result.stderr

    def test_finale_4m_due_loopback_sulla_stessa_riga(self, tmp_path):
        """V-2 verifica #125: due 127.x sulla stessa riga → esente (sed con flag g)."""
        work = self._repo_finale_con_bytes(tmp_path, b"a 127.0.0.1 b 127.0.0.2\n", "feat/4m")
        result = _run_finale(work, cwd=work)
        assert "tutti gli IP sono loopback (127.x.x.x) — OK" in result.stderr, result.stderr

    @pytest.mark.parametrize("dati", [
        b"host 10.0.0.1 \n",               # spazio finale    # gasmerge-ip-ok
        b"host 10.0.0.1\t\n",             # tab finale       # gasmerge-ip-ok
        b"  host 10.0.0.1\n",              # spazio iniziale  # gasmerge-ip-ok
        b"path a\\b host 10.0.0.1\n",     # backslash        # gasmerge-ip-ok
        b"a 127.0.0.1 b 10.0.0.1\n",       # loopback + IP    # gasmerge-ip-ok
    ])
    def test_finale_4n_righe_difficili_bloccano(self, tmp_path, dati):
        """R-153-1: spazi ai bordi, backslash o loopback+IP sulla stessa riga → STOP
        prima del push (`IFS= read -r`, e si conserva la riga originale)."""
        work = self._repo_finale_con_bytes(tmp_path, dati, "feat/4n")
        result = _run_finale(work, cwd=work)
        assert "IP trovato" in result.stderr, result.stderr
        assert "=== Push ===" not in result.stderr, result.stderr

    @pytest.mark.parametrize("dati", [
        b"host 10.0.100.200\n",       # 3o e 4o ottetto a 3 cifre  # gasmerge-ip-ok
        b"host 192.168.1.127\n",      # 4o ottetto a 3 cifre       # gasmerge-ip-ok
        b"host 10.20.30.255\n",       # ottetti a 2 cifre, 4o a 3  # gasmerge-ip-ok
        b"host 10.20.30.40\n",        # tutti a 2 cifre            # gasmerge-ip-ok
    ])
    def test_finale_4o_ottetti_a_piu_cifre_bloccano(self, tmp_path, dati):
        """V-1 verifica #126: le tre regex del gate IP accettano ottetti fino a 3 cifre;
        con `{1,3}`→`{1,2}` sul 3o/4o ottetto questi IP passerebbero fino al push."""
        work = self._repo_finale_con_bytes(tmp_path, dati, "feat/4o")
        result = _run_finale(work, cwd=work)
        assert "IP trovato" in result.stderr, result.stderr
        assert "=== Push ===" not in result.stderr, result.stderr

    @pytest.mark.parametrize("dati", [
        b"connect to 8.8.8.8.\n",              # punto di fine frase  # gasmerge-ip-ok
        b"url 8.8.8.8.nip.io\n",               # <IP>.dominio         # gasmerge-ip-ok
        b"host.8.8.8.8\n",                     # dominio.<IP>         # gasmerge-ip-ok
        b".8.8.8.8\n",                         # punto a inizio riga  # gasmerge-ip-ok
        b"a 127.0.0.1 b 8.8.8.8.\n",           # loopback + IP.       # gasmerge-ip-ok
        b"a 127.0.0.1 b host.8.8.8.8\n",       # loopback + .IP       # gasmerge-ip-ok
        b"8.8.8.8\n",                          # inizio riga          # gasmerge-ip-ok
        b"8.8.8.8.nip.io\n",                   # inizio riga + .dom   # gasmerge-ip-ok
        b"8.8.8.8",                            # file senza newline   # gasmerge-ip-ok
    ])
    def test_finale_4p_ip_adiacente_a_un_punto_blocca(self, tmp_path, dati):
        """R-155-1: un IP con un punto subito prima o subito dopo → STOP prima del push."""
        work = self._repo_finale_con_bytes(tmp_path, dati, "feat/4p")
        result = _run_finale(work, cwd=work)
        assert "IP trovato" in result.stderr, result.stderr
        assert "=== Push ===" not in result.stderr, result.stderr

    @pytest.mark.parametrize("dati,atteso", [
        (b"versione 1.2.3.4.5\n", "Gate IP: 0 IP trovati — OK"),
        (b"bind 127.0.0.1 v1.2.3.4.5\n", "tutti gli IP sono loopback (127.x.x.x) — OK"),
        (b"bind 127.0.0.1.\n", "tutti gli IP sono loopback (127.x.x.x) — OK"),
    ])
    def test_finale_4q_cinque_componenti_non_e_un_ip(self, tmp_path, dati, atteso):
        """R-155-1: le ancore restano: "1.2.3.4.5" non è un IP."""
        work = self._repo_finale_con_bytes(tmp_path, dati, "feat/4q")
        result = _run_finale(work, cwd=work)
        assert "IP trovato" not in result.stderr, result.stderr
        assert atteso in result.stderr, result.stderr

    def test_finale_4l_errore_filtro_allowlist_stop(self, tmp_path):
        """V-1(c) verifica #124: il filtro `grep -Fx` fallisce (rc 2) → STOP prima del
        push, mai "allowlistati"."""
        work = self._repo_finale_con_bytes(tmp_path, b"host 10.0.0.1\n", "feat/4l")  # gasmerge-ip-ok
        real_grep = shutil.which("grep") or "/usr/bin/grep"
        bin_dir = tmp_path / "grepbin"
        bin_dir.mkdir()
        stub = bin_dir / "grep"
        stub.write_text(
            "#!/usr/bin/env bash\n"
            "for a in \"$@\"; do [ \"$a\" = -Fx ] && exit 2; done\n"
            f"exec \"{real_grep}\" \"$@\"\n")
        stub.chmod(0o755)
        result = _run_finale(work, extra_env={"PATH": f"{bin_dir}:{os.environ['PATH']}"}, cwd=work)
        assert result.returncode == 1, result.stderr
        assert "errore nel filtro allowlist (rc=2)" in result.stderr, result.stderr
        assert "allowlistati" not in result.stderr, result.stderr
        assert "=== Push ===" not in result.stderr, result.stderr

    def test_finale_4e_file_binario_con_ip(self, tmp_path):
        """R-148-3: un IP dentro un file binario non sfugge al gate IP (git grep -a)."""
        bare = tmp_path / "bare"
        work = tmp_path / "work"
        _init_repo(work)
        subprocess.run(["git", "init", "--bare", str(bare)], check=True, capture_output=True)
        subprocess.run(["git", "remote", "add", "origin", str(bare)],
                       cwd=work, check=True, capture_output=True)
        subprocess.run(["git", "push", "origin", "main"], cwd=work, check=True, capture_output=True)
        subprocess.run(["git", "checkout", "-b", "feat/test-4e"],
                       cwd=work, check=True, capture_output=True)
        (work / "a.bin").write_bytes(b"\x00\x01host 10.0.0.1\n")  # gasmerge-ip-ok
        _make_git_commit_env(work, "x.txt", "x\n", "chore: binario con IP")
        subprocess.run(["git", "add", "a.bin"], cwd=work, check=True, capture_output=True)
        subprocess.run(["git", "commit", "--amend", "--no-edit"], cwd=work, check=True,
                       capture_output=True,
                       env={**os.environ,
                            "GIT_AUTHOR_NAME": "T", "GIT_AUTHOR_EMAIL": "t@t.invalid",
                            "GIT_COMMITTER_NAME": "T", "GIT_COMMITTER_EMAIL": "t@t.invalid"})
        result = _run_finale(work, cwd=work)
        assert result.returncode == 1, (
            f"atteso exit 1 (IP in binario), got {result.returncode}; stderr={result.stderr!r}"
        )
        assert "IP trovato" in result.stderr, result.stderr

    def test_finale_4c_ip_with_token_passes_gate(self, tmp_path):
        """T-finale-4c: IP con token gasmerge-ip-ok sulla stessa riga → Gate IP OK."""
        bare = tmp_path / "bare"
        work = tmp_path / "work"
        _init_repo(work)
        subprocess.run(["git", "init", "--bare", str(bare)], check=True, capture_output=True)
        subprocess.run(
            ["git", "remote", "add", "origin", str(bare)],
            cwd=work, check=True, capture_output=True,
        )
        subprocess.run(["git", "push", "origin", "main"], cwd=work, check=True, capture_output=True)
        subprocess.run(
            ["git", "checkout", "-b", "feat/test-4c"],
            cwd=work, check=True, capture_output=True,
        )

        # IP con token gasmerge-ip-ok sulla stessa riga → allowlistato
        _make_git_commit_env(
            work, "scripts/test_allowed.sh",
            "echo 10.0.0.1  # gasmerge-ip-ok\n",
            "chore: script con IP allowlistato",
        )
        subprocess.run(
            ["git", "push", "-u", "origin", "feat/test-4c"],
            cwd=work, check=True, capture_output=True,
        )

        result = _run_finale(work, cwd=work)

        assert result.returncode == 0, (
            f"T-finale-4c: atteso exit 0 (IP allowlistato), got {result.returncode}; "
            f"stderr={result.stderr!r} stdout={result.stdout!r}"
        )
        assert "IP trovato" not in result.stderr, (
            f"T-finale-4c: nessun blocco IP atteso, stderr={result.stderr!r}"
        )


# ───────────────── R-gate-worktree-1: il gate segue il worktree ─────────────────
# Buco chiuso qui: review_gate.sh faceva `cd "$CLAUDE_PROJECT_DIR"` incondizionato
# e giudicava SOLO quell'indice. La doc di Claude Code dice che CLAUDE_PROJECT_DIR
# "still points at the project root where the session started", mentre `cwd`
# "follows Claude: ... is the worktree root after Claude enters a worktree".
# Quindi in una sessione in worktree, con l'indice del principale PULITO, l'hook
# usciva 0 senza nemmeno leggere il marcatore -> diff del motore non revisionato.
#
# NB la stringa del comando e' COMPOSTA invece di scritta intera: il matcher del
# gate (R-gate-matcher-1) cerca le due parole nel TESTO del comando, quindi
# scriverla intera bloccherebbe la scrittura stessa di questo test.
_CMD_COMMIT_WT = "git" + " commit -m x"


class TestReviewGateWorktree:
    _stdin_commit = TestReviewGateFailClosed._stdin_commit
    _stage = TestReviewGateFailClosed._stage
    _repo_con_hook_proprio = TestReviewGateFailClosed._repo_con_hook_proprio

    def _wt(self, principale: Path, nome: str) -> Path:
        """Crea un worktree collegato al repo principale."""
        subprocess.run(["git", "worktree", "add", "-q", "-b", nome,
                        str(principale.parent / nome)],
                       cwd=principale, check=True, capture_output=True)
        return principale.parent / nome

    def _hash_staged(self, principale: Path, dove: Path) -> str:
        return subprocess.run(["bash", str(principale / "scripts/hash_diff_staged.sh")],
                              cwd=dove, capture_output=True, text=True,
                              check=True).stdout.strip()

    def _add(self, repo: Path, *rel: str) -> None:
        subprocess.run(["git", "add", *rel], cwd=repo, check=True, capture_output=True)

    def _run(self, *, project_dir: Path, cwd, comando: str = _CMD_COMMIT_WT):
        payload = {"tool_name": "Bash", "tool_input": {"command": comando}}
        if cwd is not None:
            payload["cwd"] = str(cwd)
        env = {**os.environ, "CLAUDE_PROJECT_DIR": str(project_dir)}
        return subprocess.run(["bash", str(project_dir / ".claude/hooks/review_gate.sh")],
                              input=json.dumps(payload), env=env,
                              capture_output=True, text=True)

    def test_gate_wt1_worktree_motore_non_revisionato_blocca(self, tmp_path):
        """R-gate-worktree-1 (LA riproduzione): diff del motore staged NEL WORKTREE,
        indice del principale PULITO, nessun marcatore -> DEVE bloccare.
        Prima del fix questo caso usciva 0 senza leggere alcun marcatore."""
        principale = self._repo_con_hook_proprio(tmp_path / "main")
        wt = self._wt(principale, "fetta")
        (wt / "gas.py").write_text("# modifica NON revisionata\n")
        self._add(wt, "gas.py")
        pulito = subprocess.run(["git", "diff", "--cached", "--name-only"], cwd=principale,
                                capture_output=True, text=True).stdout.strip()
        assert pulito == "", f"premessa del buco non riprodotta: {pulito!r}"
        result = self._run(project_dir=principale, cwd=wt)
        assert result.returncode == 2, (
            f"il gate e' INERTE nel worktree: exit {result.returncode}; stderr={result.stderr!r}")
        assert "BLOCCATO" in result.stderr and str(wt) in result.stderr

    def test_gate_wt2_worktree_con_marcatore_proprio_passa(self, tmp_path):
        """Il marcatore che conta e' quello DEL WORKTREE: con quello giusto si passa
        (prima l'hook leggeva solo .claude/.review_ok del principale)."""
        principale = self._repo_con_hook_proprio(tmp_path / "main")
        wt = self._wt(principale, "fetta")
        (wt / "gas.py").write_text("# modifica revisionata\n")
        self._add(wt, "gas.py")
        (wt / ".claude").mkdir(parents=True, exist_ok=True)
        (wt / ".claude/.review_ok").write_text(self._hash_staged(principale, wt) + "\n")
        result = self._run(project_dir=principale, cwd=wt)
        assert result.returncode == 0, result.stderr

    def test_gate_wt3_marcatore_del_principale_non_vale_per_il_worktree(self, tmp_path):
        """Un marcatore valido nel PRINCIPALE non deve aprire il gate per un diff
        staged nel WORKTREE: i due indici sono diversi."""
        principale = self._repo_con_hook_proprio(tmp_path / "main")
        wt = self._wt(principale, "fetta")
        (wt / "gas.py").write_text("# non revisionata\n")
        self._add(wt, "gas.py")
        (principale / ".claude").mkdir(parents=True, exist_ok=True)
        (principale / ".claude/.review_ok").write_text(
            self._hash_staged(principale, principale) + "\n")
        result = self._run(project_dir=principale, cwd=wt)
        assert result.returncode == 2, result.stderr

    def test_gate_wt4_senza_cwd_spazza_i_worktree(self, tmp_path):
        """Se `cwd` manca (versione di Claude Code che non lo manda) il gate NON si fida
        del solo principale: spazza tutti i worktree registrati e blocca."""
        principale = self._repo_con_hook_proprio(tmp_path / "main")
        wt = self._wt(principale, "fetta")
        (wt / "gas.py").write_text("# non revisionata\n")
        self._add(wt, "gas.py")
        result = self._run(project_dir=principale, cwd=None)
        assert result.returncode == 2, result.stderr

    def test_gate_wt5_comando_che_cambia_directory_spazza(self, tmp_path):
        """Un comando con `cd` puo' committare in un ALTRO checkout: la directory reale
        non e' nel payload, quindi il gate spazza tutti i worktree anche se `cwd`
        indica un checkout pulito."""
        principale = self._repo_con_hook_proprio(tmp_path / "main")
        wt = self._wt(principale, "fetta")
        (wt / "gas.py").write_text("# non revisionata\n")
        self._add(wt, "gas.py")
        result = self._run(project_dir=principale, cwd=principale,
                           comando="cd " + str(wt) + " && " + _CMD_COMMIT_WT)
        assert result.returncode == 2, result.stderr

    def test_gate_wt6_cwd_non_git_fail_closed(self, tmp_path):
        """`cwd` che non e' un repo git -> non si sa dove avviene il commit -> fail-closed."""
        principale = self._repo_con_hook_proprio(tmp_path / "main")
        fuori = tmp_path / "fuori"
        fuori.mkdir()
        result = self._run(project_dir=principale, cwd=fuori)
        assert result.returncode == 2 and "fail-closed" in result.stderr, result.stderr

    def test_gate_wt7_spazzata_con_tutti_i_checkout_puliti_passa(self, tmp_path):
        """R-299-5: la stesura precedente passava per il motivo SBAGLIATO — senza `cd` nel
        comando il worktree non veniva mai ispezionato, quindi il test restava verde anche
        col worktree sporco. Ora si forza la SPAZZATA (cwd assente) e si prova il ramo che
        conta: tutti i checkout puliti nel perimetro → si passa."""
        principale = self._repo_con_hook_proprio(tmp_path / "main")
        wt = self._wt(principale, "fetta")
        (principale / "reports").mkdir(exist_ok=True)
        (principale / "reports/x.md").write_text("doc\n")
        self._add(principale, "reports/x.md")
        assert subprocess.run(["git", "diff", "--cached", "--name-only"], cwd=wt,
                              capture_output=True, text=True).stdout.strip() == ""
        result = self._run(project_dir=principale, cwd=None)
        assert result.returncode == 0, result.stderr

    def test_gate_wt8_cd_assoluto_alla_propria_radice_non_eredita_lo_sporco_altrui(self, tmp_path):
        """Raffinamento: `cd <radice-propria> && <commit>` e' la forma piu' comune dei comandi
        dell'agente. Deve risolvere SOLO quel checkout e NON ereditare lo stato di lavoro in
        corso di un ALTRO worktree, altrimenti ogni sessione resta ostaggio delle altre.
        Qui il worktree vicino ha un diff del motore staged con marcatore assente."""
        principale = self._repo_con_hook_proprio(tmp_path / "main")
        altro = self._wt(principale, "altra-fetta")
        (altro / "gas.py").write_text("# lavoro in corso di un'ALTRA sessione\n")
        self._add(altro, "gas.py")
        # nel principale si committano solo report: fuori dal perimetro
        (principale / "reports").mkdir(exist_ok=True)
        (principale / "reports/x.md").write_text("doc\n")
        self._add(principale, "reports/x.md")
        result = self._run(project_dir=principale, cwd=principale,
                           comando="cd " + str(principale) + " && " + _CMD_COMMIT_WT)
        assert result.returncode == 0, (
            f"falso positivo: lo sporco di {altro} blocca un commit di soli report "
            f"nel principale; stderr={result.stderr!r}")

    def test_gate_wt9_cd_relativo_non_risolvibile_spazza(self, tmp_path):
        """Un `cd` RELATIVO non si risolve dal payload (dipende dalla directory di
        partenza del comando): il gate torna conservativo e spazza tutti i worktree."""
        principale = self._repo_con_hook_proprio(tmp_path / "main")
        altro = self._wt(principale, "altra-fetta")
        (altro / "gas.py").write_text("# non revisionata\n")
        self._add(altro, "gas.py")
        result = self._run(project_dir=principale, cwd=principale,
                           comando="cd ../altra-fetta && " + _CMD_COMMIT_WT)
        assert result.returncode == 2, result.stderr

    def test_gate_wt10_cd_con_variabile_spazza(self, tmp_path):
        """Un bersaglio con variabile o sostituzione non e' letterale: spazzata."""
        principale = self._repo_con_hook_proprio(tmp_path / "main")
        altro = self._wt(principale, "altra-fetta")
        (altro / "gas.py").write_text("# non revisionata\n")
        self._add(altro, "gas.py")
        result = self._run(project_dir=principale, cwd=principale,
                           comando="cd $TARGET && " + _CMD_COMMIT_WT)
        assert result.returncode == 2, result.stderr

    def test_gate_wt11_git_dir_via_env_spazza(self, tmp_path):
        """GIT_DIR / GIT_WORK_TREE spostano il repo senza nessun `cd`: spazzata."""
        principale = self._repo_con_hook_proprio(tmp_path / "main")
        altro = self._wt(principale, "altra-fetta")
        (altro / "gas.py").write_text("# non revisionata\n")
        self._add(altro, "gas.py")
        result = self._run(project_dir=principale, cwd=principale,
                           comando="GIT_WORK_TREE=" + str(altro) + " " + _CMD_COMMIT_WT)
        assert result.returncode == 2, result.stderr

    def test_gate_wt12_doppio_C_non_sfugge(self, tmp_path):
        """R-299-1 (fail-open REALE trovato dal revisore): `-C <pulito> -C <sporco>`.
        git applica l'ULTIMO -C, ma il match legato a `git` contava un solo costrutto
        (1/1 → nessuna spazzata) e l'hook usciva 0. Ora ogni `-C` viene matchato."""
        principale = self._repo_con_hook_proprio(tmp_path / "main")
        sporco = self._wt(principale, "sporca")
        (sporco / "gas.py").write_text("# non revisionata\n")
        self._add(sporco, "gas.py")
        comando = ("git -C " + str(principale) + " -C " + str(sporco) + " " +
                   _CMD_COMMIT_WT.split(" ", 1)[1])
        result = self._run(project_dir=principale, cwd=principale, comando="git " + comando)
        assert result.returncode == 2, (
            f"il secondo -C e' sfuggito: exit {result.returncode}; stderr={result.stderr!r}")

    def test_gate_wt13_cd_dentro_una_stringa_viene_visto(self, tmp_path):
        """R-299-2: `bash -c "cd <sporco> && <commit>"`. Prima il prefisso del match non
        ammetteva gli apici, quindi quel `cd` era INVISIBILE e l'hook usciva 0."""
        principale = self._repo_con_hook_proprio(tmp_path / "main")
        sporco = self._wt(principale, "sporca")
        (sporco / "gas.py").write_text("# non revisionata\n")
        self._add(sporco, "gas.py")
        result = self._run(project_dir=principale, cwd=principale,
                           comando='bash -c "cd ' + str(sporco) + ' && ' + _CMD_COMMIT_WT + '"')
        assert result.returncode == 2, result.stderr

    def test_gate_wt14_principale_sporco_non_blocca_il_worktree(self, tmp_path):
        """R-299-3 (l'altra meta' del difetto): sessione che lavora NEL WORKTREE con solo
        report in stage; il PRINCIPALE ha un diff del motore in stage senza marcatore.
        Non deve bloccare: il commit non avviene nel principale. Prima (e nella prima
        stesura di questa fetta) il principale era sempre nell'insieme e bloccava."""
        principale = self._repo_con_hook_proprio(tmp_path / "main")
        wt = self._wt(principale, "fetta")
        (principale / "gas.py").write_text("# lavoro in corso nel principale\n")
        self._add(principale, "gas.py")
        (wt / "reports").mkdir(exist_ok=True)
        (wt / "reports/x.md").write_text("doc\n")
        self._add(wt, "reports/x.md")
        result = self._run(project_dir=principale, cwd=wt)
        assert result.returncode == 0, (
            f"lo sporco del principale blocca ancora il worktree; stderr={result.stderr!r}")

    def test_gate_wt15_worktree_prunable_non_e_un_vicolo_cieco(self, tmp_path):
        """R-299-4: un worktree con la directory rimossa (prunable) non puo' ospitare
        scritture. Nella spazzata va SALTATO, altrimenti ogni comando esce 2 con «cd
        fallito» e nessuna review puo' sbloccarlo (solo `git worktree prune`)."""
        principale = self._repo_con_hook_proprio(tmp_path / "main")
        morto = self._wt(principale, "morta")
        shutil.rmtree(morto)
        (principale / "reports").mkdir(exist_ok=True)
        (principale / "reports/x.md").write_text("doc\n")
        self._add(principale, "reports/x.md")
        result = self._run(project_dir=principale, cwd=None)  # cwd assente → spazzata
        assert result.returncode == 0, (
            f"worktree prunable = vicolo cieco; stderr={result.stderr!r}")

    # ── Bersagli QUOTATI: la lacuna di copertura che ha fatto passare un fail-open ──
    # Il giro #300 ha BOCCIATO il diff perche' la classe del bersaglio escludeva gli
    # apici: un bersaglio che INIZIA con un apice non aveva nessun carattere da
    # consumare, quindi il costrutto non veniva nemmeno TROVATO (N_TROVATI=0 → nessun
    # dubbio → nessuna spazzata). Sei forme comuni passavano. Nessun test le copriva:
    # tutti usavano il bersaglio nudo, e 122/122 era verde con il buco dentro.

    def _wt_sporco(self, tmp_path):
        principale = self._repo_con_hook_proprio(tmp_path / "main")
        sporco = self._wt(principale, "sporca")
        (sporco / "gas.py").write_text("# non revisionata\n")
        self._add(sporco, "gas.py")
        return principale, sporco

    def test_gate_wt16_cd_bersaglio_tra_doppi_apici(self, tmp_path):
        principale, sporco = self._wt_sporco(tmp_path)
        result = self._run(project_dir=principale, cwd=principale,
                           comando='cd "' + str(sporco) + '" && ' + _CMD_COMMIT_WT)
        assert result.returncode == 2, result.stderr

    def test_gate_wt17_cd_bersaglio_tra_apici_singoli(self, tmp_path):
        principale, sporco = self._wt_sporco(tmp_path)
        result = self._run(project_dir=principale, cwd=principale,
                           comando="cd '" + str(sporco) + "' && " + _CMD_COMMIT_WT)
        assert result.returncode == 2, result.stderr

    def test_gate_wt18_cd_relativo_quotato_spazza(self, tmp_path):
        """`cd "../sporca"`: il commento dell'hook dichiarava che un percorso relativo
        fa scattare la spazzata — era FALSO per la forma quotata (misurato dal revisore)."""
        principale, sporco = self._wt_sporco(tmp_path)
        result = self._run(project_dir=principale, cwd=principale,
                           comando='cd "../sporca" && ' + _CMD_COMMIT_WT)
        assert result.returncode == 2, result.stderr

    def test_gate_wt19_dash_C_quotato(self, tmp_path):
        principale, sporco = self._wt_sporco(tmp_path)
        result = self._run(project_dir=principale, cwd=principale,
                           comando='git -C "' + str(sporco) + '" ' +
                                   _CMD_COMMIT_WT.split(" ", 1)[1])
        assert result.returncode == 2, result.stderr

    def test_gate_wt20_work_tree_quotato(self, tmp_path):
        principale, sporco = self._wt_sporco(tmp_path)
        result = self._run(project_dir=principale, cwd=principale,
                           comando='git --work-tree="' + str(sporco) + '" ' +
                                   _CMD_COMMIT_WT.split(" ", 1)[1])
        assert result.returncode == 2, result.stderr

    def test_gate_wt21_pushd_quotato(self, tmp_path):
        principale, sporco = self._wt_sporco(tmp_path)
        result = self._run(project_dir=principale, cwd=principale,
                           comando='pushd "' + str(sporco) + '" && ' + _CMD_COMMIT_WT)
        assert result.returncode == 2, result.stderr

    def test_gate_wt22_radice_propria_quotata_non_spazza(self, tmp_path):
        """L'altra meta' della correzione: `cd "<radice-propria>"` deve RISOLVERSI, non
        far spazzare, altrimenti quotare il proprio percorso fa ereditare lo stato di
        lavoro in corso degli altri checkout. E' il motivo per cui gli apici si togliono
        nello stadio di risoluzione invece di essere esclusi dal match."""
        principale, sporco = self._wt_sporco(tmp_path)
        (principale / "reports").mkdir(exist_ok=True)
        (principale / "reports/x.md").write_text("doc\n")
        self._add(principale, "reports/x.md")
        result = self._run(project_dir=principale, cwd=principale,
                           comando='cd "' + str(principale) + '" && ' + _CMD_COMMIT_WT)
        assert result.returncode == 0, (
            f"la forma quotata della propria radice spazza invece di risolversi; "
            f"stderr={result.stderr!r}")

    def test_gate_wt23_apice_spaiato_e_fail_closed(self, tmp_path):
        """Un apice spaiato tronca il bersaglio → `_radice` fallisce → spazzata."""
        principale, sporco = self._wt_sporco(tmp_path)
        result = self._run(project_dir=principale, cwd=principale,
                           comando='cd "' + str(sporco) + ' && ' + _CMD_COMMIT_WT)
        assert result.returncode == 2, result.stderr

    # ── Bersaglio quotato CON SPAZIO: il fail-open del 3° giro (BOCCIATO) ──
    # La classe del match si ferma sullo spazio, quindi `cd "/path con spazi"` arriva
    # TRONCATO a `"/path`. Togliere gli apici a prescindere lo rendeva `/path`, cioe'
    # assoluto e letterale: il costrutto veniva contato come RISOLTO e validato su un
    # percorso DIVERSO da quello vero → nessuna spazzata → fail-open.
    # Il caso PEGGIORE, ed e' quello provato qui, e' quando il troncone e' a sua volta
    # un repo: allora `_radice` riesce e il dubbio svanisce del tutto. Basta un nome
    # ordinario come «<radice> copia», «<radice> 2», «<radice> (backup)».
    # Regola adottata: si normalizza solo una coppia di apici ai BORDI; ogni residuo
    # di apice e' un dubbio.

    def _wt_con_nome_dir(self, principale: Path, dirname: str, branch: str) -> Path:
        """Worktree la cui DIRECTORY ha un nome arbitrario (anche con spazi), con un
        nome di ramo valido: `git worktree add -b "con spazi"` sarebbe rifiutato."""
        wt = principale.parent / dirname
        subprocess.run(["git", "worktree", "add", "-q", "-b", branch, str(wt)],
                       cwd=principale, check=True, capture_output=True)
        return wt

    def _sporco_con_spazio(self, tmp_path):
        """Worktree sporco il cui troncone sullo spazio e' ESATTAMENTE la radice del
        principale, che E' un repo git."""
        principale = self._repo_con_hook_proprio(tmp_path / "main")
        sporco = self._wt_con_nome_dir(principale, "main copia", "copia")
        (sporco / "gas.py").write_text("# non revisionata\n")
        self._add(sporco, "gas.py")
        assert str(sporco) == str(principale) + " copia"
        return principale, sporco

    def test_gate_wt24_bersaglio_quotato_con_spazio_spazza(self, tmp_path):
        """Il troncone sullo spazio e' un repo valido, quindi la normalizzazione cieca
        lo faceva passare per bersaglio buono e il bersaglio VERO non veniva ispezionato."""
        principale, sporco = self._sporco_con_spazio(tmp_path)
        result = self._run(project_dir=principale, cwd=principale,
                           comando='cd "' + str(sporco) + '" && ' + _CMD_COMMIT_WT)
        assert result.returncode == 2, (
            f"bersaglio troncato validato come buono: exit {result.returncode}; "
            f"stderr={result.stderr!r}")

    def test_gate_wt25_dash_C_quotato_con_spazio_spazza(self, tmp_path):
        """Stessa forma su `-C`, dove il bersaglio non ha nemmeno un `&&` a delimitarlo."""
        principale, sporco = self._sporco_con_spazio(tmp_path)
        result = self._run(project_dir=principale, cwd=principale,
                           comando='git -C "' + str(sporco) + '" ' +
                                   _CMD_COMMIT_WT.split(" ", 1)[1])
        assert result.returncode == 2, result.stderr

    def test_gate_wt26_apice_residuo_nel_bersaglio_spazza(self, tmp_path):
        """Qualunque apice che non sia una coppia ai bordi e' un residuo, quindi dubbio.
        Costo accettato e dichiarato: anche forme che la shell risolverebbe (un apice in
        mezzo) fanno spazzare — direzione sicura, non si inseguono euristiche."""
        principale, sporco = self._sporco_con_spazio(tmp_path)
        result = self._run(project_dir=principale, cwd=principale,
                           comando='cd ' + str(principale) + '"x && ' + _CMD_COMMIT_WT)
        assert result.returncode == 2, result.stderr

    def test_gate_wt27_coppia_di_apici_resta_risolvibile(self, tmp_path):
        """Controprova: la correzione non deve rompere il merito di R-299-2. Una coppia
        COMPLETA di apici sulla propria radice si risolve ancora, senza spazzare e quindi
        senza ereditare lo sporco di un altro checkout."""
        principale, sporco = self._sporco_con_spazio(tmp_path)
        (principale / "reports").mkdir(exist_ok=True)
        (principale / "reports/x.md").write_text("doc\n")
        self._add(principale, "reports/x.md")
        result = self._run(project_dir=principale, cwd=principale,
                           comando="cd '" + str(principale) + "' && " + _CMD_COMMIT_WT)
        assert result.returncode == 0, result.stderr

    # ── Lucchetti sui limiti ACCETTATI (R-302-1, R-302-2) ──
    # Un limite-comportamento senza test non e' un limite: e' una dichiarazione che la
    # prossima modifica puo' smentire in silenzio. Questi due pinnano la DIREZIONE
    # (fail-closed) dei falsi positivi accettati, non la loro desiderabilita'.

    def test_gate_wt28_dash_C_non_di_git_spazza_lucchetto(self, tmp_path):
        """R-302-1 — IL test che protegge dal riaprire il fail-open del 1° giro.
        `-C` e' matchato a OGNI occorrenza, senza verificare che appartenga a git: qui
        `-C HEAD` e' un'opzione vera di git (riusa un messaggio) e il bersaglio `HEAD`
        non e' un percorso, quindi resta un dubbio e si spazza.
        Se qualcuno «ottimizzasse» restringendo il match a `git -C`, questo test
        diventerebbe ROSSO — ed e' esattamente l'ottimizzazione che rimetterebbe in piedi
        il doppio `-C` (`-C <pulito> -C <sporco>`, vedi wt12)."""
        principale, sporco = self._wt_sporco(tmp_path)
        result = self._run(project_dir=principale, cwd=principale,
                           comando=_CMD_COMMIT_WT.replace(" -m x", "") + " -C HEAD")
        assert result.returncode == 2, (
            f"il falso positivo accettato su `-C` non c'e' piu': exit {result.returncode}. "
            f"Se e' stato restringendo il match a `git -C`, il doppio -C e' tornato "
            f"aperto; stderr={result.stderr!r}")

    def test_gate_wt29_grep_con_dash_C_spazza_lucchetto(self, tmp_path):
        """R-302-1, seconda forma: `-C` di un comando che non e' git affatto."""
        principale, sporco = self._wt_sporco(tmp_path)
        result = self._run(project_dir=principale, cwd=principale,
                           comando="grep -C 3 x f && " + _CMD_COMMIT_WT)
        assert result.returncode == 2, result.stderr

    def test_gate_wt30_falso_positivo_del_matcher_resta_fail_closed(self, tmp_path):
        """R-302-2 — pinna la DIREZIONE del falso positivo del matcher (R-gjq-1/R-137-2):
        un comando che NON scrive, ma la cui prosa contiene le due parole che il matcher
        cerca, viene trattato come se scrivesse. Oggi e' fail-CLOSED, cioe' il costo e'
        un fastidio. La fetta che chiudera' R-gjq-1 ha come rischio principale
        CAPOVOLGERE questa direzione: se questo test diventa verde con un exit 0, il
        gate ha smesso di controllare invece di aver smesso di dare fastidio."""
        principale = self._repo_con_hook_proprio(tmp_path / "main")
        (principale / "gas.py").write_text("# motore non revisionato\n")
        self._add(principale, "gas.py")
        # comando di sola lettura: nessuna scrittura, solo la prosa che il matcher cerca
        result = self._run(project_dir=principale, cwd=principale,
                           comando='grep -n "' + _CMD_COMMIT_WT + '" README.md')
        assert result.returncode == 2, (
            f"la direzione del falso positivo si e' capovolta (atteso fail-closed): "
            f"exit {result.returncode}; stderr={result.stderr!r}")

    def test_gate_wt31_work_tree_quotato_con_spazio_spazza(self, tmp_path):
        """Suggerito dal revisore: stessa classe di wt24 ma con un estrattore diverso
        (`#--work-tree=` applicato PRIMA della normalizzazione degli apici). Il 3° giro
        lasciava passare anche questa forma e i miei quattro test non la coprivano."""
        principale, sporco = self._sporco_con_spazio(tmp_path)
        result = self._run(project_dir=principale, cwd=principale,
                           comando='git --work-tree="' + str(sporco) + '" ' +
                                   _CMD_COMMIT_WT.split(" ", 1)[1])
        assert result.returncode == 2, result.stderr

    def _wt_sporco(self, tmp_path):
        principale = self._repo_con_hook_proprio(tmp_path / "main")
        wt = self._wt(principale, "fetta")
        (wt / "gas.py").write_text("# non revisionata\n")
        self._add(wt, "gas.py")
        return principale, wt

    def test_gate_wt32_cd_con_backslash_spazza(self, tmp_path):
        """V-1 bot #196: `\\cd <wt>` (alias saltato) cambia directory come `cd`, ma il
        matcher dei bersagli non lo vedeva: N_TROVATI=0, nessuna spazzata, exit 0."""
        principale, wt = self._wt_sporco(tmp_path)
        result = self._run(project_dir=principale, cwd=principale,
                           comando="\\cd " + str(wt) + " && " + _CMD_COMMIT_WT)
        assert result.returncode == 2, result.stderr

    def test_gate_wt33_cd_quotato_come_parola_spazza(self, tmp_path):
        """V-1 bot #196: `"cd" <wt>` e `'cd' <wt>` sono lo stesso comando per la shell."""
        principale, wt = self._wt_sporco(tmp_path)
        for cmd in ('"cd" ', "'cd' "):
            result = self._run(project_dir=principale, cwd=principale,
                               comando=cmd + str(wt) + " && " + _CMD_COMMIT_WT)
            assert result.returncode == 2, (cmd, result.stderr)

    def test_gate_wt34_env_chdir_spazza(self, tmp_path):
        """V-1 bot #196: `env --chdir=<wt> <commit>` committa nel worktree."""
        principale, wt = self._wt_sporco(tmp_path)
        result = self._run(project_dir=principale, cwd=principale,
                           comando="env --chdir=" + str(wt) + " " + _CMD_COMMIT_WT)
        assert result.returncode == 2, result.stderr

    def test_gate_wt36_env_C_attaccato_spazza(self, tmp_path):
        """R-312-1: la forma corta attaccata di --chdir (`env -C<wt>`, `env -iC<wt>`)
        non era vista da nessun matcher: exit 0 col worktree sporco."""
        principale, wt = self._wt_sporco(tmp_path)
        for pref in ("env -C", "env -iC"):
            result = self._run(project_dir=principale, cwd=principale,
                               comando=pref + str(wt) + " " + _CMD_COMMIT_WT)
            assert result.returncode == 2, (pref, result.stderr)

    def test_gate_wt35_bersaglio_con_glob_o_escape_non_si_risolve_letterale(self, tmp_path):
        """V-2 bot #196: `cd <dir>/fett[a]` per la shell e' `fetta` (glob), ma il
        letterale `fett[a]` puo' esistere ed essere un repo PULITO: risolverlo faceva
        controllare il checkout sbagliato (exit 0). Ora `[`, `\\` sono dubbio (glob,
        escape) e `{` per prudenza (senza virgola non e' brace expansion, R-312-3),
        quindi spazzata, e il worktree sporco blocca."""
        principale, wt = self._wt_sporco(tmp_path)
        for nome in ("fett[a]", "fett\\a", "fett{a}"):
            esca = wt.parent / nome
            esca.mkdir()
            subprocess.run(["git", "init", "-q"], cwd=esca, check=True, capture_output=True)
            result = self._run(project_dir=principale, cwd=principale,
                               comando="cd " + str(esca) + " && " + _CMD_COMMIT_WT)
            assert result.returncode == 2, (nome, result.stderr)


# ─── TestPromemoriaWorktree (A1) ──────────────────────────────────────────────
#
# promemoria_end.sh deve giudicare il checkout del turno in corso (`cwd` del
# payload), non il principale di CLAUDE_PROJECT_DIR, e tenere il contatore nel
# git-dir DEL WORKTREE con una riga per session_id.


class TestPromemoriaWorktree:
    """T-prom-wt — A1: hook cieco al worktree e contatore che si azzera a vicenda."""

    def _setup(self, tmp_path: Path, *, handoff_principale: bool, handoff_worktree: bool):
        """Principale su un feature branch + worktree su un altro, ognuno con un commit."""
        main_co = tmp_path / "principale"
        main_co.mkdir()
        _init_repo(main_co)
        _init_bare_origin(main_co, tmp_path / "origin.git")
        wt = tmp_path / "wt"
        subprocess.run(
            ["git", "worktree", "add", "-q", "-b", "feat/wt", str(wt)],
            cwd=main_co, check=True, capture_output=True,
        )
        subprocess.run(
            ["git", "checkout", "-q", "-b", "feat/principale"],
            cwd=main_co, check=True, capture_output=True,
        )
        for repo, fresco in ((main_co, handoff_principale), (wt, handoff_worktree)):
            rel = "reports/handoff.md" if fresco else "some_file.txt"
            _make_git_commit(repo, rel, f"{repo.name}\n", "feat: commit di sessione")
        return main_co, wt

    @staticmethod
    def _git_dir(repo: Path) -> Path:
        out = subprocess.run(
            ["git", "rev-parse", "--absolute-git-dir"],
            cwd=repo, check=True, capture_output=True, text=True,
        ).stdout.strip()
        return Path(out)

    def test_prom_wt_1_worktree_fresco_principale_stantio_non_blocca(self, tmp_path):
        """T-prom-wt-1: handoff fresco nel worktree del turno → nessun blocco.

        Prima del fix l'hook guardava il principale (handoff stantio) e bloccava.
        """
        main_co, wt = self._setup(tmp_path, handoff_principale=False, handoff_worktree=True)
        result = _run_promemoria(main_co, session_id="s1", cwd=wt)
        assert result.returncode == 0
        assert not _is_blocked(result), f"T-prom-wt-1: blocco inatteso, stdout={result.stdout!r}"

    def test_prom_wt_2_worktree_stantio_principale_fresco_blocca(self, tmp_path):
        """T-prom-wt-2: handoff stantio nel worktree del turno → blocca, contatore nel worktree.

        Prima del fix il principale (handoff fresco) faceva chiudere il turno.
        """
        main_co, wt = self._setup(tmp_path, handoff_principale=True, handoff_worktree=False)
        result = _run_promemoria(main_co, session_id="s1", cwd=wt)
        assert result.returncode == 0
        assert _is_blocked(result), f"T-prom-wt-2: atteso blocco, stdout={result.stdout!r}"
        wt_counter = self._git_dir(wt) / "promemoria_block_count"
        assert wt_counter.read_text().strip() == "s1:1"
        assert not (self._git_dir(main_co) / "promemoria_block_count").exists(), (
            "T-prom-wt-2: il contatore non deve finire nel git-dir del principale"
        )

    def test_prom_wt_3_cwd_non_repo_ricade_su_project_dir(self, tmp_path):
        """T-prom-wt-3: cwd fuori da un repo → fallback su CLAUDE_PROJECT_DIR (stantio, blocca)."""
        main_co, _wt = self._setup(tmp_path, handoff_principale=False, handoff_worktree=True)
        fuori = tmp_path / "non_repo"
        fuori.mkdir()
        result = _run_promemoria(main_co, session_id="s1", cwd=fuori)
        assert result.returncode == 0
        assert _is_blocked(result), f"T-prom-wt-3: atteso blocco, stdout={result.stdout!r}"

    def test_prom_wt_4_due_sessioni_alternate_non_si_azzerano(self, tmp_path):
        """T-prom-wt-4: sessioni A e B alternate sullo stesso checkout.

        Prima del fix il file conservava un solo session_id: ogni turno dell'altra
        sessione azzerava il conto e il limite «3 blocchi poi fail-open» non scattava mai.
        """
        main_co, wt = self._setup(tmp_path, handoff_principale=False, handoff_worktree=False)
        esiti_a = []
        for _ in range(4):
            esiti_a.append(_is_blocked(_run_promemoria(wt, session_id="sess-A", cwd=wt)))
            _run_promemoria(wt, session_id="sess-B", cwd=wt)
        assert esiti_a == [True, True, True, False], f"T-prom-wt-4: esiti A {esiti_a}"
        righe = sorted((self._git_dir(wt) / "promemoria_block_count").read_text().split())
        assert righe == ["sess-A:4", "sess-B:4"], f"T-prom-wt-4: contatore {righe}"

    def test_prom_wt_5_handoff_fresco_azzera_solo_la_propria_sessione(self, tmp_path):
        """T-prom-wt-5: l'handoff fresco toglie la riga della sessione corrente, non le altre."""
        main_co, wt = self._setup(tmp_path, handoff_principale=False, handoff_worktree=False)
        _run_promemoria(wt, session_id="sess-A", cwd=wt)
        _run_promemoria(wt, session_id="sess-B", cwd=wt)
        _make_git_commit(wt, "reports/handoff.md", "fresco\n", "docs: handoff")
        result = _run_promemoria(wt, session_id="sess-A", cwd=wt)
        assert not _is_blocked(result)
        righe = (self._git_dir(wt) / "promemoria_block_count").read_text().split()
        assert righe == ["sess-B:1"], f"T-prom-wt-5: contatore {righe}"

    def test_prom_wt_6_session_id_con_backslash_conta(self, tmp_path):
        """T-prom-wt-6 (R-314-1): un backslash nel session_id non ferma il conto.

        Con `awk -v` la riga della sessione non si ritrovava: conto fermo a 1, blocco perpetuo.
        """
        _main_co, wt = self._setup(tmp_path, handoff_principale=False, handoff_worktree=False)
        sid = "a\\tb"
        esiti = [_is_blocked(_run_promemoria(wt, session_id=sid, cwd=wt)) for _ in range(4)]
        assert esiti == [True, True, True, False], f"T-prom-wt-6: esiti {esiti}"
        righe = (self._git_dir(wt) / "promemoria_block_count").read_text().split()
        assert righe == [f"{sid}:4"], f"T-prom-wt-6: contatore {righe}"


# ─── TestGateMatcher (A2, R-gate-matcher-1) ───────────────────────────────────
#
# review_gate.sh riconosceva il commit con grep sul testo libero: bloccava prosa,
# letture e il grep sull'hook stesso. L'helper .claude/hooks/gate_matcher.py toglie solo
# le stringhe/heredoc inerti; nel dubbio resta il testo grezzo (fail-closed).

sys.path.insert(0, str(REVIEW_GATE_HOOK.parent))
import gate_matcher as _ec  # noqa: E402

_G, _C = "git", "commit"  # spezzati: il testo di questo file non deve sembrare un commit


class TestGateMatcher:
    """T-match — A2: falsi positivi reali tolti, nessun commit vero lasciato passare."""

    # I tre inneschi misurati in stato_progetto.md (A2), più varianti inerti.
    NON_COMMIT = [
        f'{_G} log --oneline -3 ; echo "=== diff vs main ({_C}ted) ==="',
        f"grep -n '{_G} {_C}\\|{_G}[[:space:]].*{_C}' .claude/hooks/review_gate.sh",
        f"cat > reports/x.md <<'EOF'\nPoi si fa {_G} add e {_G} {_C}.\nEOF\n",
        f'echo "usa {_G} {_C} -m" > /dev/null',
        f"cat <<-'FINE'\n\t{_G} {_C} nel testo\n\tFINE\n",
    ]

    # Ogni forma che esegue (o può eseguire) un commit resta un commit.
    COMMIT = [
        f"{_G} {_C} -m x",
        f'cd /x && {_G} {_C} -m "y"',
        f'echo "x" && {_G} {_C} -m "z"',
        f'echo "{_G} {_C} -m x" | bash',
        f'bash -c "{_G} {_C} -m x"',
        f'eval "{_G} {_C}"',
        f'echo "$({_G} {_C} -m x)"',
        f'echo "`{_G} {_C} -m x`"',
        f'A="{_G} {_C}"; $A',
        f'{_G} -c alias.ci="{_C}" ci',
        f"cat <<EOF | sh\n{_G} {_C} -m x\nEOF\n",
        f"python3 - <<'EOF'\nimport os; os.system('{_G} {_C}')\nEOF\n",
        f"echo 'apice non chiuso {_G} {_C}",
        f"echo ciao\n{_G} {_C} -m x",
        f"sudo {_G} {_C}",
        f"xargs {_G} {_C}",
        f"cat <<'EOF'\n{_G} {_C}\nEOF\n{_G} {_C} -m x",
        f"cat <<'EOF'\n{_G} {_C}\n",                      # heredoc non chiuso
        f"\\{_G} {_C}",
        f"echo x \\\n&& {_G} {_C}",
        f"sed -n 1p f && {_G} {_C}",
        f"awk 'BEGIN{{system(\"{_G} {_C}\")}}'",
        f"find . -exec {_G} {_C} \\;",
        f"echo $'{_G} {_C}'",
        # R-318-1: git riconfigurato nello stesso comando (alias, fsmonitor, -c, env)
        f"cat >> .git/config <<'EOF'\n[alias]\n  zz = !{_G} {_C} -qm x\nEOF\n{_G} zz",
        f"printf '[alias]\\n zz = !{_G} {_C} -qm x\\n' >> .git/config && {_G} zz",
        f"cat >> .git/config <<'EOF'\n[core]\n  fsmonitor = {_G} {_C} -qm x\nEOF\n{_G} status",
        f"echo '{_G} {_C}' && {_G} -c core.fsmonitor=x status",
        f"echo '{_G} {_C}' && {_G} --no-pager log",
        f"GIT_CONFIG_COUNT=1 GIT_CONFIG_KEY_0=x GIT_CONFIG_VALUE_0='{_G} {_C}' {_G} status",
        f"echo '{_G} {_C}' ; {_G} \\\n{_C} -m x",
        # R-318-2: comandi che eseguono programmi tramite opzioni, o scrivono file
        f"printf '#!/bin/sh\\n{_G} {_C} -qm x\\n' > p.sh && rg --pre ./p.sh x p.sh",
        f"echo '{_G} {_C}' | sort --compress-program=./p.sh",
        f"echo '{_G} {_C}' | tee x.sh",
        # R-319-1: commenti di bash che il parser scambierebbe per apici o heredoc
        f"echo x #'\n{_G} {_C} --allow-empty -qm z\n#'",
        f'echo x #"\n{_G} {_C} --allow-empty -qm z\n#"',
        f"echo x # <<EOF\n{_G} {_C} -qm z\nEOF\n",
        # delimitatore di heredoc con apici a meta': bash e il parser divergono
        f"cat <<E'O'F\n{_G} {_C}\nEOF\n",
        # printf -v cambia PATH per il git che segue
        f"printf -v PATH '%s' /tmp/x; echo '{_G} {_C}'; {_G} status",
        # R-320-1: printf con -v fra apici + ${x@P} (esegue senza $( )
        f"printf \"-v\" x '\\x24({_G} {_C} --allow-empty -qm a)'; echo ${{x@P}}",
        f"printf \\-v x '\\x24({_G} {_C} -qm a)'; echo ${{x@P}}",
        f"echo '{_G} {_C}' \"${{x@P}}\"",
        f"echo $[1] '{_G} {_C}'",
        f"cat <<EOF\n${{x@P}} {_G} {_C}\nEOF\n",
        # R-320-2: commento dopo una redirezione
        f"echo x >#'\n{_G} {_C} -qm z\n#'",
        # R-321-1: test -v / [ -v rivalutano l'indice dopo la quote removal
        f"test -v a[\\$\\('{_G} {_C} --allow-empty -qm a'\\)]",
        f"[ -v a[\\$\\('{_G} {_C} -qm a'\\)] ]",
        f"echo '{_G} {_C}' && jq -n 1",
        f"echo '{_G} {_C}' *",
    ]

    @pytest.mark.parametrize("cmd", NON_COMMIT)
    def test_match_non_commit(self, cmd):
        assert not _ec.e_commit(cmd), f"falso positivo: {cmd!r} -> {_ec.scheletro(cmd)!r}"

    @pytest.mark.parametrize("cmd", COMMIT)
    def test_match_commit(self, cmd):
        assert _ec.e_commit(cmd), f"commit non riconosciuto: {cmd!r} -> {_ec.scheletro(cmd)!r}"

    @staticmethod
    def _hook(repo: Path, cmd: str, hook: Path = REVIEW_GATE_HOOK, extra_env=None):
        env = {**os.environ, "CLAUDE_PROJECT_DIR": str(repo)}
        if extra_env:
            env.update(extra_env)
        stdin = json.dumps({"tool_input": {"command": cmd}, "cwd": str(repo)})
        return subprocess.run(["bash", str(hook)], input=stdin, env=env,
                              capture_output=True, text=True)

    def _repo_con_perimetro_sporco(self, tmp_path: Path) -> Path:
        """Repo con gas.py staged e nessun marcatore: un commit vero va bloccato."""
        _init_repo(tmp_path)
        (tmp_path / "gas.py").write_text("# x\n")
        subprocess.run(["git", "add", "gas.py"], cwd=tmp_path, check=True, capture_output=True)
        return tmp_path

    @pytest.mark.parametrize("cmd", NON_COMMIT[:3])
    def test_match_hook_non_commit_passa(self, tmp_path, cmd):
        """T-match-hook-1: i tre inneschi reali non vengono più bloccati dal gate."""
        repo = self._repo_con_perimetro_sporco(tmp_path)
        r = self._hook(repo, cmd)
        assert r.returncode == 0, r.stderr

    # NB `"git" commit` / `g"it" commit` sfuggono gia' al grep grezzo su main (buco
    # preesistente, tracciato): l'helper non allarga, quindi non sono qui.
    @pytest.mark.parametrize("cmd", [COMMIT[0], COMMIT[3], COMMIT[6], COMMIT[10]])
    def test_match_hook_commit_blocca(self, tmp_path, cmd):
        """T-match-hook-2: un commit vero (anche via interprete/heredoc) resta bloccato."""
        repo = self._repo_con_perimetro_sporco(tmp_path)
        r = self._hook(repo, cmd)
        assert r.returncode == 2, (cmd, r.stderr)

    def test_match_hook_python_rotto_fail_closed(self, tmp_path):
        """T-match-hook-3: python3 che fallisce → l'helper non dice «non commit» → blocca."""
        repo = self._repo_con_perimetro_sporco(tmp_path)
        r = self._hook(repo, self.NON_COMMIT[0],
                       extra_env={"PATH": _make_broken_python3_path(tmp_path)})
        assert r.returncode == 2, r.stderr


# ─── Gli hook non eseguono codice del ramo scaricato (python -I) ─────────────

# Scrive un segno se qualcuno lo importa, poi si comporta come un modulo rotto.
_OSTILE = "import os\nopen(os.environ['SEGNO'], 'a').write(__name__ + ' ')\nraise ImportError('ostile')\n"
_NOMI_OSTILI = ["json/__init__.py", "json.py", "re/__init__.py", "enum.py", "hashlib.py"]


def _path_senza(tmp_path: Path, *nomi: str, python: tuple[str, ...] = ("python3", "python")) -> str:
    """Un PATH con tutti i comandi di quello vero tranne `nomi`; `python` elenca i nomi con cui c'e' l'interprete."""
    d = tmp_path / "bin_ridotto"
    d.mkdir()
    for cartella in os.environ.get("PATH", "").split(os.pathsep):
        for f in Path(cartella).iterdir() if Path(cartella).is_dir() else []:
            if f.exists() and f.name not in nomi and not f.name.startswith("python") and not (d / f.name).exists():
                (d / f.name).symlink_to(f)
    for nome in python:
        (d / nome).write_text(f'#!/bin/sh\nexec "{sys.executable}" "$@"\n')
        (d / nome).chmod(0o755)
    return str(d)


class TestHookSenzaCodiceDelRamo:
    """Un ramo scaricato puo' avere nella radice un `json/` o un `re.py`: `python3 -c` li importerebbe."""

    def _repo(self, tmp_path: Path) -> Path:
        repo = tmp_path / "repo"
        _init_repo(repo)
        for nome in _NOMI_OSTILI:
            (repo / nome).parent.mkdir(exist_ok=True)
            (repo / nome).write_text(_OSTILE)
        return repo

    def _env(self, tmp_path: Path, repo: Path, **altro: str) -> dict[str, str]:
        return {**os.environ, "CLAUDE_PROJECT_DIR": str(repo), "SEGNO": str(tmp_path / "segno"), **altro}

    def test_ostile_gira_davvero_senza_isolamento(self, tmp_path):
        """La prova della prova: senza -I lo stesso ramo esegue il suo codice."""
        repo = self._repo(tmp_path)
        subprocess.run([sys.executable, "-c", "import json"], cwd=repo, env=self._env(tmp_path, repo), capture_output=True)
        assert (tmp_path / "segno").exists()

    def test_promemoria(self, tmp_path):
        repo = self._repo(tmp_path)
        _init_bare_origin(repo, tmp_path / "origin.git")
        subprocess.run(["git", "checkout", "-b", "feat/x"], cwd=repo, check=True, capture_output=True)
        _make_git_commit(repo, "a.txt", "a\n", "feat: a")
        result = _run_promemoria(repo, session_id="sessione-à", cwd=repo, extra_env=self._env(tmp_path, repo))
        assert not (tmp_path / "segno").exists(), (tmp_path / "segno").read_text()
        assert _is_blocked(result), result.stderr
        # Il payload l'ha letto Python, non il ripiego con grep: il conto porta il nome della sessione.
        assert (repo / ".git" / "promemoria_block_count").read_text(encoding="utf-8") == "sessione-à:1\n"

    @pytest.mark.parametrize("python", [("python3", "python"), ("python",)], ids=["python3", "python"])
    def test_gate_senza_jq(self, tmp_path, python):
        repo = self._repo(tmp_path)
        (repo / "gas.py").write_text("# x\n")
        subprocess.run(["git", "add", "gas.py"], cwd=repo, check=True, capture_output=True)
        env = self._env(tmp_path, repo, PATH=_path_senza(tmp_path, "jq", python=python))

        def gate(comando: str) -> subprocess.CompletedProcess:
            # La descrizione nomina un commit: se il campo `command` non si legge, il gate blocca anche `ls`.
            dati = {"cwd": str(repo), "tool_input": {"command": comando, "description": "git commit dopo l'elenco, però"}}
            return subprocess.run(["bash", str(REVIEW_GATE_HOOK)], input=json.dumps(dati, ensure_ascii=False), cwd=repo,
                                  env=env, capture_output=True, text=True)

        commit = gate("git commit -m x")
        assert commit.returncode == 2 and str(repo) in commit.stderr, commit.stderr
        libero = gate("ls")
        assert libero.returncode == 0, libero.stderr
        assert not (tmp_path / "segno").exists(), (tmp_path / "segno").read_text()

    def test_gate_col_solo_perl_e_un_accento(self, tmp_path):
        """R-1151G-1: un python che non conosce -I (2.x) lascia il posto a perl, che stampa l'accento come byte non valido."""
        repo = self._repo(tmp_path)
        (repo / "gas.py").write_text("# x\n")
        subprocess.run(["git", "add", "gas.py"], cwd=repo, check=True, capture_output=True)
        percorso = _path_senza(tmp_path, "jq", python=())
        (Path(percorso) / "python").write_text('#!/bin/sh\necho "Unknown option: -I" >&2\nexit 2\n')
        (Path(percorso) / "python").chmod(0o755)
        dati = json.dumps({"cwd": str(repo), "tool_input": {"command": "git -c user.name=Nicolò commit -m x"}})
        assert "\\u00f2" in dati
        r = subprocess.run(["bash", str(REVIEW_GATE_HOOK)], input=dati, cwd=repo, capture_output=True, text=True,
                           env=self._env(tmp_path, repo, PATH=percorso, LC_ALL="C.UTF-8"))
        assert r.returncode == 2 and str(repo) in r.stderr, r.stderr

    def test_impronta_del_diff_senza_sha256sum(self, tmp_path):
        repo = self._repo(tmp_path)
        (repo / "gas.py").write_text("# x\n")
        subprocess.run(["git", "add", "gas.py"], cwd=repo, check=True, capture_output=True)
        env = self._env(tmp_path, repo)

        def impronta(**altro: str) -> str:
            return subprocess.run(["bash", str(HASH_DIFF_SCRIPT)], cwd=repo, env={**env, **altro}, capture_output=True,
                                  text=True, check=True).stdout.strip()

        assert impronta(PATH=_path_senza(tmp_path, "sha256sum", "shasum")) == impronta() != ""
        assert not (tmp_path / "segno").exists(), (tmp_path / "segno").read_text()

    def test_nessun_python_senza_isolamento(self):
        """Vale anche per le chiamate che verranno aggiunte: negli hook, dopo il nome dell'interprete c'è sempre `-I`."""
        chiamata = re.compile(r"(?<![\w.-])python[\d.]*(?![\w.-])(?! -I )")
        for si in ("python3 -c 'x'", "python3 x.py", "printf x | python3", "python3  -I x", "python3.11 -c x", "python <<E"):
            assert chiamata.search(si), si
        for f in [*REVIEW_GATE_HOOK.parent.glob("*.sh"), HASH_DIFF_SCRIPT]:
            righe = [r for r in f.read_text(encoding="utf-8").splitlines() if not r.lstrip().startswith("#")]
            assert not [r for r in righe if chiamata.search(r)], f.name

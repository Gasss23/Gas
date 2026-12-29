# Diff di sessione — 2026-12-29 — hook con Python isolato (PR #571)

- `.claude/hooks/promemoria_end.sh`, `.claude/hooks/review_gate.sh`: `-I` in ogni chiamata a Python.
- `scripts/hash_diff_staged.sh`: lo stesso nel ripiego senza `sha256sum` e `shasum`.
- `tests/test_unit_hooks.py`: test con moduli ostili nella radice del repo.
- `reports/stato_progetto.md`, `reports/stato_storico.md`, `reports/roadmap.md`, `reports/bacheca.md`: #570 mergiata, PR nuova.
- `.claude/agents/memoria_revisore.md`: righe delle review.
- `reports/ultimo_report.md`, `reports/handoff.md`, `reports/diff_sessione.md`: report di fine task.

Nota: questo file si riscrive a ogni sessione; la storia completa sta in git.

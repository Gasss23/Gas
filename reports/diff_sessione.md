# Diff di sessione — 2026-12-18 — SIGTERM nei client voce

File toccati (`git diff --stat 90134ecf..HEAD`):

- `clients/voice/sessione_voce.py`: `sigterm_come_ctrl_c`, `rimetti_sigterm`; segno «lungo rifiutato» per una sola `token()`; `da_riprovare` col modo vecchio valido.
- `clients/voice/ascolto.py`: gestore del SIGTERM in `main()`, uscita 0 su KeyboardInterrupt.
- `clients/voice/browser_server.py`: gestore del SIGTERM in `run_browser_server()`.
- `tests/test_unit_voice_server.py`: 17 test (gestore, end-to-end con SIGTERM vero, ripetizione di `_proxy_voice`, rami del segno).
- `.claude/agents/memoria_revisore.md`: riga #1022-S.
- `reports/lavoro_parallelo.md`: permesso di fetta di M1 su `clients/voice/`.
- `reports/stato_progetto.md`: riga del ramo, riserve chiuse e aperte.
- `reports/ultimo_report.md`, `reports/handoff.md`, `reports/diff_sessione.md`: report di fine task.

Nota: questo file si riscrive a ogni sessione; la storia completa sta in git.

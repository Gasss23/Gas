# Diff di sessione — 2026-12-18 — Errori TLS ammessi al nuovo tentativo

File toccati (`git diff --stat da7e0aec..HEAD`):

- `modules/voice/stt.py`, `modules/voice/tts.py`: `ssl.SSLEOFError` e `ssl.SSLZeroReturnError` in `_CONN_CHIUSA` (solo fase di invio).
- `tests/test_unit_voice_stt.py`, `tests/test_unit_voice_tts.py`: un test parametrizzato ciascuno.
- `.claude/agents/memoria_revisore.md`: riga #1033-S.
- `reports/stato_progetto.md`: riga del ramo con le riserve della #511 e della review.
- `reports/ultimo_report.md`, `reports/handoff.md`, `reports/diff_sessione.md`: report di fine task.

Nota: questo file si riscrive a ogni sessione; la storia completa sta in git.

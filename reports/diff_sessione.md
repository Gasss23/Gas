# Diff di sessione — 2026-12-18 — Trascrizione Groq con connessione tenuta aperta

File toccati (`git diff --stat 90523ad1..HEAD`):

- `modules/voice/stt.py`: `_conn_locale`, `_CONN_CHIUSA`, `_KEEPALIVE_INATTIVA_MAX_S`, `_keepalive_acceso` (`GAS_STT_KEEPALIVE`), `_chiudi_conn_locale`, `_conn_caduta`, `_post_riusando`; lettura della risposta in `_esito_groq` condivisa con la strada senza riuso.
- `tests/test_unit_voice_stt.py`: 15 test nuovi.
- `.claude/agents/memoria_revisore.md`: riga #1032-S.
- `reports/stato_progetto.md`: riga del ramo con la riserva e il limite.
- `reports/ultimo_report.md`, `reports/handoff.md`, `reports/diff_sessione.md`: report di fine task.

Nota: questo file si riscrive a ogni sessione; la storia completa sta in git.

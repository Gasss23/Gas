# Diff di sessione — 2026-12-18 — Riserve basse della #504 nei client voce

File toccati (`git diff --stat 1f654e1b..HEAD`):

- `clients/voice/sessione_voce.py`: SIGHUP e SIGTERM (`SEGNALI_USCITA`), gestori di serie dopo il primo segnale, `da_riprovare` a modo vecchio scaduto, `_SegnaleRimandato` attorno al lock.
- `clients/voice/ascolto.py`: gestore installato dentro il try.
- `clients/voice/browser_server.py`: gestore dentro il try, stampa finale protetta da OSError.
- `tests/test_unit_voice_server.py`: test aggiornati e nuovi (segnali, rimando, 401 a modo scaduto), lettore con tetto, pid file riletto.
- `.claude/agents/memoria_revisore.md`: riga #1025-S.
- `reports/stato_progetto.md`: riserve della #504, riga del ramo.
- `reports/ultimo_report.md`, `reports/handoff.md`, `reports/diff_sessione.md`: report di fine task.

Nota: questo file si riscrive a ogni sessione; la storia completa sta in git.

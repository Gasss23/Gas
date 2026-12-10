# Diff della sessione — 2026-12-10 — Backup cifrato, riserve #452 (PR #462)

- `modules/backup/cifrato.py`: pulizia delle cartelle temporanee vecchie, SIGTERM/SIGHUP come `SystemExit`, provvisorio con `O_EXCL|O_NOFOLLOW` 0600, ripristino che toglie solo ciò che ha creato con superiori 0700, rifiuto delle cartelle sincronizzate (seconda verifica #452 e bot #452 V-1).
- `tests/test_unit_backup_cifrato.py`: 22 test nuovi per i tre punti e per i finding del revisore (#951, #952).
- `reports/setup_backup_cifrato.md`: guida aggiornata (rifiuto delle cartelle sincronizzate, pulizia dopo un'interruzione).
- `reports/stato_progetto.md`: PR #462 tra le aperte e riserva R-953R4-1.
- `.claude/agents/memoria_revisore.md`: righe delle review #951, #952, #953 (commit del revisore).
- `reports/ultimo_report.md`, `reports/handoff.md`, `reports/diff_sessione.md`: report di fine task.

Questo file si riscrive a ogni sessione; la storia completa sta in git.

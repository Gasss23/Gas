# Diff della sessione — 2026-12-10 — Backup cifrato, riserve #452 e secondo passaggio (PR #462)

- `modules/backup/cifrato.py`: cartella di lavoro privata `gas-lavoro-<uid>` e pulizia solo dei nomi di mkdtemp; SIGTERM/SIGHUP come `SystemExit` con i successivi ignorati; provvisorio `O_EXCL|O_NOFOLLOW` 0600; ripristino che toglie solo ciò che ha creato, superiori 0700, stacca un punto montato prima di cancellare, rifiuta le cartelle sincronizzate.
- `tests/test_unit_backup_cifrato.py`: da 30 a 59 test, fixture con la cartella di lavoro.
- `reports/setup_backup_cifrato.md`: guida aggiornata (cartelle sincronizzate, pulizia, cartella di lavoro, resti delle versioni vecchie).
- `reports/stato_progetto.md`: dopo il merge di main 5ff8b57e è quello di main con la sola riga «Backup cifrato R4 (#452)» del ramo (riserve dei revisori, del bot, della verifica esterna e del secondo passaggio).
- `.claude/agents/memoria_revisore.md`: review #951-#955 e #962 (commit del revisore) e unione col merge di main.
- `reports/ultimo_report.md`, `reports/handoff.md`, `reports/diff_sessione.md`: report di fine task.

Questo file si riscrive a ogni sessione; la storia completa sta in git.

# Diff della sessione — 2026-12-10 — R4: backup cifrato su iCloud Drive

> Si riscrive a ogni sessione; la storia completa sta in git.

| File | Cosa è cambiato | Perché |
|---|---|---|
| `modules/backup/cifrato.py`, `modules/backup/__init__.py` | Backup cifrato (`hdiutil` AES-256, password dal Portachiavi) e ripristino in una cartella nuova | Roadmap R4, decisione dell'operatore del 19-10 |
| `gas.py` | `backup_cifrato_cmd` e due sottocomandi di `gas backup` (solo da terminale) | Comando per l'operatore |
| `tests/test_unit_backup_cifrato.py` | 24 test offline con `security` e `hdiutil` finti | CLAUDE.md §7 e prove senza Mac |
| `.github/workflows/ci.yml` | Un passo nuovo per la suite del backup | La suite gira in CI |
| `reports/setup_backup_cifrato.md` | Guida per l'operatore | Istruzioni chieste da M1 |
| `reports/roadmap.md`, `reports/stato_progetto.md` | Voce R4 aggiornata, R4 nelle PR aperte, riserve e cose da fare sul Mac | Istituzioni A e roadmap |
| `.claude/agents/memoria_revisore.md` | Review #929, #930, #931 e #932 | Memoria del revisore |
| `reports/ultimo_report.md`, `reports/handoff.md`, `reports/diff_sessione.md` | Report di fine task | `/fine-task` |

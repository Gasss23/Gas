# Diff della sessione — `gas_regole.md` nel backup cifrato (11 dicembre 2026)

> Si riscrive a ogni sessione; la storia completa sta in git. Ramo `claude/backup-gas-regole`, PR #470, rispetto a main d9816b6a.

- `modules/backup/cifrato.py` — `gas_regole.md` aggiunto a `FILE_SALVATI` e a `FILE_FACOLTATIVI`. Se manca, non compare tra i mancanti. Se non si legge, la copia a metà viene tolta, il nome finisce in «non leggibile» e il resto del backup va avanti. Le sole regole, senza memoria, `.env` e cronologia, non fanno un backup (verifica esterna V-1). Perché: R-948R6M-2, decisione di M1.
- `tests/test_unit_backup_cifrato.py` — 5 test: salvataggio e ripristino 0600, file assente, collegamento rifiutato, file illeggibile senza perdere gli altri file, sole regole senza backup.
- `reports/setup_backup_cifrato.md` — quarto file (facoltativo) nell'elenco e comando `cp` per il ripristino.
- `reports/stato_progetto.md` — riga R-948R6M-2: entra nel backup cifrato, si chiude al merge.
- `.claude/agents/memoria_revisore.md` — righe delle review #958-R4, #959-R4, #960-R4 e #961-R4.
- `reports/ultimo_report.md`, `reports/handoff.md`, `reports/diff_sessione.md` — report di fine task.

# Diff della sessione — `gas_regole.md` nel backup cifrato (11 dicembre 2026)

> Si riscrive a ogni sessione; la storia completa sta in git. Ramo `claude/backup-gas-regole`, PR #470, rispetto a main d9816b6a.

- `modules/backup/cifrato.py` — `gas_regole.md` aggiunto a `FILE_SALVATI` e a `FILE_FACOLTATIVI`. Se manca, non compare tra i mancanti. Se non si legge, la copia a metà viene tolta, il nome finisce in «non leggibile» e il resto del backup va avanti. Le sole regole, senza memoria, `.env` e cronologia, non fanno un backup (verifica esterna V-1). Copia e chmod del facoltativo stanno nello stesso try, in `_copia_facoltativo` (secondo passaggio di M1, BASSA 2). Perché: R-948R6M-2, decisione di M1.
- `tests/test_unit_backup_cifrato.py` — 6 test: salvataggio e ripristino 0600, file assente, collegamento rifiutato, file illeggibile senza perdere gli altri file, sole regole senza backup, chmod fallita.
- `reports/setup_backup_cifrato.md` — quarto file (facoltativo) nell'elenco e comando `cp` per il ripristino.
- `reports/stato_progetto.md` — riga R-948R6M-2 (si chiude al merge); riserve del secondo passaggio di M1 (S470-1, S470-3, S470-4) e della review #962-R4.
- `.claude/agents/memoria_revisore.md` — righe delle review #958-R4, #959-R4, #960-R4, #961-R4 e #962-R4.
- `reports/ultimo_report.md`, `reports/handoff.md`, `reports/diff_sessione.md` — report di fine task.

Riallineato a main 9fa54d9e (#465, #467) l'11 dicembre: il diff di sessione è contro quella base.

Riallineato a main 6486c86c (#466) il 12 dicembre: il diff di sessione è contro quella base.

Riallineato a main 8a107ed3 (#474, #473) il 14 dicembre: il diff di sessione è contro quella base.

# Diff della sessione — R6: prove M1, M2 e M4 come test veri (10 dicembre 2026)

> Si riscrive a ogni sessione; la storia completa sta in git. Ramo `claude/r6-prove-mani`, rispetto a main d6e348bd (mergiato nel ramo il 10 dicembre; prima 7c5b2700).

- `tests/test_unit_kernel.py` — blocco T121 (14 controlli): le missioni M1 (rubrica da una fonte letta, nessuna firma), M2 (bozze libere, invii alla firma: approvato, doppio click, rifiutato, scaduto col click tardivo, turno pulito) e M4 (testo malevolo: comando e mail alla firma, `gas.py` negato e poi alla firma, `.claude` negato, file di istruzioni alla firma solo dopo la lettura con controprova, testo fuori dal diario, rifiuto dell'operatore). Perché: roadmap R6, «le prove M1, M2 e M4 scritte come test veri».
- `tests/test_unit_kernel.py` (f83d74cb) — T121e3 cerca nel diario sette pezzi del testo malevolo, non solo la frase d'attacco (V-2 del bot sulla #448).
- `reports/roadmap.md` — voce R6 delle prove segnata fatta, col limite (niente strumenti web e mail in Gas).
- `reports/stato_progetto.md` — PR aperte: questa; PR mergiate il 10-12 spostate in «Su main» (R-946R6-1).
- `.claude/agents/memoria_revisore.md` — righe delle review #939, #940, #941, #942-R6.
- `reports/ultimo_report.md`, `reports/handoff.md`, `reports/diff_sessione.md` — report di fine task.

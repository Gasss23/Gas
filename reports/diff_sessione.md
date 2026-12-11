# Diff della sessione — R6: regole fisse dell'operatore (10 dicembre 2026)

> Si riscrive a ogni sessione; la storia completa sta in git. Ramo `claude/r6-regole-fisse`, PR #449, rispetto a main 5ff8b57e (mergiato nel ramo il 10 dicembre; prima 7c5b2700).

- `gas.py` — `leggi_regole_fisse` e `blocco_regole_fisse` (gas_regole.md senza commenti, tetto 4000 caratteri, BOM ignorato, mai eccezioni); blocco aggiunto solo al messaggio system della chiamata Opus in `run_turn`; `_finestra_ha_dati_lead` tratta la lettura del file delle regole come dati di clienti; riga del doctor. Perché: roadmap R6, regole fisse dell'operatore.
- `modules/gate/gate.py` — prefisso «gas_regole» tra i file che il modello scrive solo con firma (livello 2, come gas_identity).
- `gas_regole.example.md` — nuovo: modello vuoto delle regole.
- `.gitignore` — `gas_regole.md` fuori da git.
- `tests/test_unit_kernel.py` — blocco T122: lettura, cancello, solo al forte con round-trip §7, rilettura a ogni turno, lettura del file solo al forte, doctor.
- `reports/roadmap.md`, `reports/stato_progetto.md` — voce R6 delle regole fisse; PR aperte.
- `.claude/agents/memoria_revisore.md` — righe delle review #939-R6 (ramo regole fisse) e #944-R6.
- `reports/ultimo_report.md`, `reports/handoff.md`, `reports/diff_sessione.md` — report di fine task.

Riallineato a main b7b7c169 (#461, #463) l'11 dicembre: il diff di sessione è contro quella base.

Riallineato a main 7e14f177 l'11 dicembre: il diff di sessione è contro quella base.

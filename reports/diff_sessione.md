# Diff della sessione — R2 budget settimanale (6 dicembre 2026)

> Si riscrive a ogni sessione; la storia completa sta in git. Ramo `claude/r2-budget-settimanale`.

- `gas.py` — conto del forte per giorno degli ultimi 7 giorni (`_leggi_conto_claude_cli`, scrittura in `registra_uso_claude_cli`); tetto della settimana mobile e di oggi al 20% (`_tetto_settimana_claude_cli_usd`, `_quota_giorno_claude_cli`, `_tetto_claude_cli_usd`); `TettoForte` col periodo; data di ripresa (`ripresa_claude_cli`, `quando_riprende_claude_cli`); avviso unico `messaggio_tetto_forte`; riflessione, sottofondo, piano e doctor col tetto della settimana. Perché: roadmap R2, budget al 20% del limite settimanale al giorno sul solo consumo di Gas.
- `modules/crm/scrittore.py` — l'errore dice «tetto settimanale» o «giornaliero»; docstring aggiornata. Perché: il CRM usa lo stesso conto del kernel.
- `tests/test_unit_kernel.py` — blocco T120a–n: tetti e variabili, formato del conto, giorni vecchi, conto rovinato, ripresa, `GAS_SOLO_OPUS` acceso/spento al tetto, round-trip §7, sottofondo, doctor, copia di `TettoForte`, riflessione.
- `tests/test_unit_crm.py` — test del CRM fermo al tetto della settimana.
- `reports/r2_regole_abbonamento.md` — riverifica del 6 dicembre e risposta al dubbio sul limite residuo.
- `reports/r2_budget_settimanale.md` — nuovo: disegno, comportamento al tetto, limiti, decisioni dell'operatore.
- `reports/roadmap.md` — voci ⏳ di R2 chiuse.
- `reports/crm/guida.md`, `reports/stato_progetto.md` — tetti nuovi citati; stato della fetta.
- `.claude/agents/memoria_revisore.md` — righe delle review #921-R2 e seguente.
- `reports/ultimo_report.md`, `reports/handoff.md`, `reports/diff_sessione.md` — report di fine task.

# Diff della sessione — 2026-12-06 — Notte: resoconto dopo l'arresto duro e messaggio del mattino (PR #444)

> Si riscrive a ogni sessione; la storia completa sta in git.

| File | Cosa è cambiato | Perché |
|---|---|---|
| `modules/notte/notte.py` | Resoconto minimo e avviso coi compiti finiti al tetto duro; messaggio del mattino con esito a parole, strumenti, consumo di Claude e riassunto filtrato (`filtra_riassunto`, `_compito_contaminato`, `riassunto_compito`, `_consumo_forte`); docstring coi rischi residui | V-3 bot #408; richiesta dell'operatore via M1 |
| `tests/test_unit_notte.py` | +47 test: round-trip agentico, ordine dell'arresto, flusso vero del riepilogo, testi malevoli, stadi del filtro, consumo del forte | CLAUDE.md §7 e riserve dei revisori |
| `reports/setup_notte.md` | Guida del messaggio del mattino e del tetto duro aggiornata, rischi residui | Allineamento al codice |
| `reports/stato_progetto.md` | Riga della fetta con le riserve aperte; riserve della #436 dall'handoff sostituito | Istituzione A, regola 3 di `lavoro_parallelo.md` |
| `.claude/agents/memoria_revisore.md` | Review #921, #922, #923 (commit del revisore) | Memoria del revisore |
| `reports/ultimo_report.md`, `reports/handoff.md`, `reports/diff_sessione.md` | Report di fine task | `/fine-task` |

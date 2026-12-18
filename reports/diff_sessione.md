# Diff della sessione — 2026-12-18 — Finestra contaminata dai messaggi di un non operatore

> Si riscrive a ogni sessione: la storia completa sta in git. Ramo `claude/finestra-non-operatore`, base main `255c177e` (#494 mergiata).

| File | Cosa è cambiato e perché |
|---|---|
| `gas.py` | `CHIAVE_NON_OPERATORE` e `_ha_non_operatore`; `_finestra_e_contaminata`, `_senza_segni_interni` e la riflessione lo vedono; `run_turn(mittente_operatore: Optional[bool] = None)` segna il messaggio con False esplicito nei turni dell'operatore; note della rubrica senza CR isolato. |
| `modules/telegram/bot.py` | Solo commenti e docstring (False segna anche il messaggio). |
| `tests/test_unit_kernel.py` | T105g5, T105g6, T80v2, T128h. |
| `.claude/agents/memoria_revisore.md` | Review #1017 e #1018. |
| `reports/stato_progetto.md`, `reports/bacheca.md` | #494 tra le mergiate, fetta nuova, R-1017-1, decisione 12 con la fonte, prossime fette chieste da M1. |
| `reports/ultimo_report.md`, `reports/handoff.md`, `reports/diff_sessione.md` | Report di fine fetta. |

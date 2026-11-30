# Diff della sessione — 2026-11-30 — R7: riserve BASSE del sottofondo e note della #426

> Si riscrive a ogni sessione; la storia completa sta in git. Ramo `claude/r7-sottofondo-riserve`, PR #431; contiene la PR #426 (R7 fetta 5).

- `modules/sottofondo/__init__.py` — (#426) piano a passi, `segna_passo_piano`, nota del piano, riga dei passi negli avvisi, tetto dei 1000 caratteri; (#431) durata al più 30 giorni, timer di sicurezza del tetto duro con traccia sullo stderr e in gas_debug.log, attesa del timer nel ramo «già chiuso», titolo degli avvisi nella forma visibile, docstring di `_termina_processo`.
- `gas.py` — solo la parte del sottofondo: (#426) `piano_sottofondo`, schema e offerta di `segna_passo`, ramo in `execute_tool_call`, riga del diario; (#431) margine sul tetto del forte prima del piano, limite del passo dal cancello.
- `modules/gate/gate.py` — `segna_passo` SAFE ad argomenti fissi; `SEGNA_PASSO_MAX`.
- `tests/test_unit_sottofondo.py` — 137 → 215 test (unitari, round-trip §7, finestra della corsa, timer veri).
- `reports/piano_r7_fetta5.md` — disegno, fail-safe e limiti della fetta 5.
- `.claude/agents/memoria_revisore.md` — righe #888-R7 … #898-R7 (pari).
- `reports/stato_progetto.md`, `reports/roadmap.md`, `reports/bacheca.md` — voci R7 fetta 4 e 5, riga R7 della roadmap, notizie sui file condivisi.
- `reports/ultimo_report.md`, `reports/handoff.md`, `reports/diff_sessione.md` — report.

# Diff della sessione — 2026-11-30 — R7: riserve BASSE del sottofondo e note della #426

> Si riscrive a ogni sessione; la storia completa sta in git. Ramo `claude/r7-sottofondo-riserve`, PR #431, riallineato a main il 2-12 dopo il merge della PR #426 (R7 fetta 5): il diff qui sotto è rispetto a main.

- `modules/sottofondo/__init__.py` — durata al più 30 giorni, timer di sicurezza del tetto duro con traccia sullo stderr e in gas_debug.log, attesa del timer nel ramo «già chiuso», titolo degli avvisi nella forma visibile, docstring di `_termina_processo`.
- `gas.py` — solo la parte del sottofondo: margine sul tetto del forte prima del piano, limite del passo dal cancello.
- `modules/gate/gate.py` — `SEGNA_PASSO_MAX` (limite del passo allineato al piano).
- `tests/test_unit_sottofondo.py` — 206 → 215 test (finestra della corsa, timer veri, titolo, margine del forte).
- `reports/piano_r7_fetta5.md` — margine sul tetto del forte (bot #426 V-1).
- `.claude/agents/memoria_revisore.md` — righe #894-R7, #897-R7, #898-R7, #902-MERGE-R7.
- `reports/stato_progetto.md`, `reports/bacheca.md` — voci R7 fetta 4 e 5 (la #426 mergiata, verdetti del bot su #426 e #431), notizia sui file condivisi.
- `reports/ultimo_report.md`, `reports/handoff.md`, `reports/diff_sessione.md` — report.

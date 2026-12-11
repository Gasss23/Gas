# Diff della sessione — 2026-12-11 — R6, riserve basse della #463 (ramo `claude/r6-pin-riserve`, PR #467)

> Si riscrive a ogni sessione: la storia completa sta in git. Ramo da main `b7b7c169` (con la #463).

| File | Cosa è cambiato e perché |
|---|---|
| `modules/memory/store.py` | `upsert_contatto` e `update_stato_contatto` con `non_fidato`: segno nella stessa transazione della scrittura (secondo passaggio di M1). |
| `gas.py` | Flag `_scrittura_lead_non_fidata` intorno a `execute_tool_call`; `_campo_pin` con NFC e senza Mn/Me/Co/Cn/U+2800; `[IN ATTESA]` per i lead parcheggiati; `_trova_contatto_per_id` (lapidi rotte, id e chiave «#N», rubrica letta se `get_contatto` fallisce). |
| `tests/test_unit_kernel.py` | T124i-l nuovi; T124g e T124k aggiornati. |
| `.claude/agents/memoria_revisore.md` | Review #965-CN, #966-CN, #967-CN, #968-CN (merge di main). |
| `reports/stato_progetto.md` | #463 tra le mergiate, ramo nuovo in «PR aperte», riserve R6 aggiornate. |
| `reports/ultimo_report.md`, `reports/handoff.md`, `reports/diff_sessione.md` | Report di fine fetta. |

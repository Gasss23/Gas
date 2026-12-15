# Diff della sessione — 2026-12-15 — R6, riserve minori della memoria (ramo `claude/r6-riserve-minori`, PR #481)

> Si riscrive a ogni sessione: la storia completa sta in git. Ramo da main `79d2d668`, riallineato a main `d1297918` (#478, #477).

| File | Cosa è cambiato e perché |
|---|---|
| `gas.py` | `_tipi_diario_noti` e `tipi_noti` in `_riga_diario_pin`; `_ESITO_PIN` sul separatore del kernel (con [IN ATTESA]) e solo per le righe degli strumenti; `_senza_barre`; `_esito_diario(in_attesa=...)` dal cancello; `_contatto_id_diario` e `contatto_id` in `_diario_log_tool`/`_diario_log`; U+FFFC; nota «non è nella rubrica»; tipi dei moduli riservati; schema di ricorda. |
| `modules/memory/store.py` | `upsert_contatto(non_fidato=True)`: segno sul canonico e sulla riga scritta. |
| `tests/test_unit_kernel.py` | T126a-f nuovi; T70g, T125a con casi nuovi; T21a, T21b2, T22g, T115b2, T124k aggiornati. |
| `.claude/agents/memoria_revisore.md` | Review #985-CN, #986-CN, #987-CN, #988-CN-merge, #989-CN, #990-CN. |
| `reports/stato_progetto.md` | Riserve R6 chiuse e rimaste, ramo nuovo. |
| `reports/ultimo_report.md`, `reports/handoff.md`, `reports/diff_sessione.md` | Report di fine fetta. |

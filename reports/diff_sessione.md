# Diff della sessione — 2026-12-10 — R6 C-pin (ramo `claude/r6-pulizia-diario`, PR #447)

> Si riscrive a ogni sessione: la storia completa sta in git.

| File | Cosa è cambiato e perché |
|---|---|
| `gas.py` | `_riga_diario_pin`, `_ESITO_PIN`, `_TIPO_PIN`: nel pin una riga del diario porta solo tipo ed esito [OK]/[KO] (R6 C-pin, F-diario-args, F-args-pin). |
| `tests/test_unit_kernel.py` | T123 (era T120: rinominato al merge di main, dove T120 è il salvavita R2) nuovi; T21a, T21b2, T21h, T22g, T65a, T114f, T114f2, T114g, T115b2 al formato nuovo; T65b/T65d sui campi dei lead. |
| `.claude/agents/memoria_revisore.md` | Review #930-CN e #931-CN. |
| `reports/roadmap.md`, `reports/stato_progetto.md`, `reports/bacheca.md` | R6 aggiornata, PR aperta, riserve e decisione 9, notizia per le altre chat. |
| `reports/ultimo_report.md`, `reports/handoff.md`, `reports/diff_sessione.md` | Report di fine fetta. |

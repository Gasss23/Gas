# Diff di sessione — 2026-12-18 — regole fisse nelle riscritture del CRM (PR #522)

File toccati (`git diff --stat 0f45bf60..HEAD`, base = main dopo il merge della #521):

- `modules/crm/scrittore.py`: `sistema(radice)` aggiunge le regole fisse dell'operatore al messaggio system della riscrittura con Opus, dopo quelle del copywriter; `regole_accese()` (`GAS_CRM_REGOLE`); docstring sulla minimizzazione.
- `tests/test_unit_crm.py`: `test_scrittore_regole_fisse`.
- `reports/crm/guida.md`: variabile `GAS_CRM_REGOLE` e cosa va a Opus con le regole.
- `reports/roadmap.md`: R6, le regole arrivano anche al CRM.
- `.claude/agents/memoria_revisore.md`: riga #1050.
- `reports/stato_progetto.md`: #521 tra le mergiate con le sue riserve, ramo nuovo tra le aperte, riserve R-1050.
- `reports/ultimo_report.md`, `reports/handoff.md`, `reports/diff_sessione.md`: report di fine task.

Nota: questo file si riscrive a ogni sessione; la storia completa sta in git.

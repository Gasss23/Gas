# Diff di sessione — 2026-12-18 — tono e «non contattare» nel CRM (PR #523)

File toccati (`git diff --stat 7cc4dbf6..HEAD`, base = main dopo il merge della #522):

- `modules/crm/scrittore.py`: `SEGNO_NON_CONTATTARE` e controllo in `riscrivi` prima di `pulisci`; `INTESTAZIONE_REGOLE` dice che sul tono vince l'operatore e chiede il segno; docstring sulla minimizzazione corretta.
- `tests/test_unit_crm.py`: `test_scrittore_non_contattare`, asserzioni su tono e segno, righe vuote.
- `reports/crm/guida.md`: tono e segno spiegati all'operatore.
- `.claude/agents/memoria_revisore.md`: riga #1051.
- `reports/stato_progetto.md`: #522 tra le mergiate con le sue riserve, ramo nuovo tra le aperte, riserve R-1051.
- `reports/ultimo_report.md`, `reports/handoff.md`, `reports/diff_sessione.md`: report di fine task.

Nota: questo file si riscrive a ogni sessione; la storia completa sta in git.

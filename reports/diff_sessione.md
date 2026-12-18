# Diff di sessione — 2026-12-18 — segno «non contattare» a sole lettere (PR #525)

File toccati (`git diff --stat f61d1ff5..HEAD`, base = main dopo il merge della #523):

- `modules/crm/scrittore.py`: `ha_segno_non_contattare` (forma a sole lettere di `_forme_confronto`) chiamata prima e dopo `pulisci` in `riscrivi`; `MOTIVO_NON_CONTATTARE`; docstring col prezzo dichiarato; commento sopra `INTESTAZIONE_REGOLE` allineato alla precedenza sul tono.
- `tests/test_unit_crm.py`: 7 forme nuove del segno in `test_scrittore_non_contattare` (anche il segno ricomposto dalla pulizia), test unitario di `ha_segno_non_contattare`, riga vuota.
- `.claude/agents/memoria_revisore.md`: riga #1054.
- `reports/stato_progetto.md`: ramo nuovo tra le aperte, riserve R-1054.
- `reports/ultimo_report.md`, `reports/handoff.md`, `reports/diff_sessione.md`: report di fine task.

Nota: questo file si riscrive a ogni sessione; la storia completa sta in git.

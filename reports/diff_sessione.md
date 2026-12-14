# Diff della sessione — 2026-12-11 — Lezioni, separatori Unicode (PR #472)

> Si riscrive a ogni sessione; la storia completa sta in git.

| File | Cosa è cambiato | Perché |
|---|---|---|
| `modules/memory/store.py` | `_CATEGORIE_VIETATE_LEZIONE`; `aggiungi_lezione` rifiuta i caratteri invisibili e di controllo | Roadmap §5.4 |
| `gas.py` | `_lezione_una_riga` nel pin e nella riflessione; `_lezione_visibile` in `gas lezioni lista` | Lezioni già nel DB, chi approva |
| `tests/test_unit_kernel.py` | T68t, T68u, T68v | CLAUDE.md §7 |
| `reports/roadmap.md`, `reports/stato_progetto.md` | Voce §5.4 chiusa; PR #472 aperta con le cosmetiche; «PR aperte» allineate a GitHub (richiesta di M1) | Istituzione A |
| `.claude/agents/memoria_revisore.md` | Review #963-LEZ, #964-LEZ, #968-merge e #969-merge (commit del revisore) | Memoria del revisore |
| `reports/ultimo_report.md`, `reports/handoff.md`, `reports/diff_sessione.md` | Report di fine task | `/fine-task` |

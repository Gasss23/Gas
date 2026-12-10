# Diff della sessione — 2026-12-10 — R-412-1: parole vuote nella ricerca

> Si riscrive a ogni sessione; la storia completa sta in git.

| File | Cosa è cambiato | Perché |
|---|---|---|
| `modules/memory/store.py` | `FTS_PAROLE_VUOTE`; `_token_fts` le salta (tranne le sigle maiuscole) e mette in minuscolo; `_fts_match` passa i token come scritti | R-412-1, R-940-1/2 |
| `gas.py` | `_knowledge_fts_match` passa i token come scritti | Stesso filtro per la conoscenza |
| `tests/test_unit_kernel.py` | T95b, T95c | CLAUDE.md §7 |
| `reports/roadmap.md`, `reports/stato_progetto.md` | R-412-1 chiusa, PR aperta; coi merge di main b522727c e 905b1a2f stato con le PR mergiate fuori dalle aperte | Istituzione A, riallineamento chiesto da M1 |
| `.claude/agents/memoria_revisore.md` | Review #940, #941, #942, #957 e #959 (merge) | Memoria del revisore |
| `reports/ultimo_report.md`, `reports/handoff.md`, `reports/diff_sessione.md` | Report di fine task | `/fine-task` |

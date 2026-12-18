# Diff di sessione — 2026-12-18 — fonti web della conoscenza rifinite (PR #527)

File toccati (`git diff --stat 1bec0e71..HEAD`, base = main dopo il merge della #524):

- `tools/ingest_knowledge.py`: etichetta dentro il tetto dei pezzi (con pavimento), finte intestazioni neutralizzate su ogni pezzo dopo il taglio, lettore che solleva gestito, note del lettore solo in fondo e intere, origine ripulita, avviso di troncamento coi due tetti, docstring coi limiti.
- `tests/test_unit_ingest_fonti.py`: 9 test nuovi (tetto, finte intestazioni anche dopo il taglio, lettore che solleva, note, origine, pagina allungata o accorciata, pavimento) e due ritocchi.
- `.claude/agents/memoria_revisore.md`: righe #1060, #1061.
- `reports/stato_progetto.md`: voce del ramo nelle riserve aperte.
- `reports/ultimo_report.md`, `reports/handoff.md`, `reports/diff_sessione.md`: report di fine task.

Nota: questo file si riscrive a ogni sessione; la storia completa sta in git.

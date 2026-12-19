# Diff di sessione — 2026-12-18/19 — falso rosso del bot (prompt), PR #510

File toccati (`git diff --stat 4207fd6c..HEAD`, base = main dopo il merge della #526, entrata nel ramo col merge 809d23a9; prima 70ce3b92):

- `.github/workflows/verifica-bot.yml`: regola nuova nel prompt sulla gravità di altre verifiche o PR (tra «», una parola minuscola, a metà frase, fuori da parentesi).
- `tests/test_unit_verifica_bot.py`: test della regola e delle forme che passano o bloccano.
- `.claude/agents/memoria_revisore.md`: righe #1024-BOT, #1026-BOT, #1029-BOT, #1067-BOT-merge.
- `reports/stato_progetto.md`: riga del ramo con le riserve e le fonti del bot e della verifica esterna; dopo il merge di main: #526 tra le mergiate con le sue riserve e il passo sul Mac, V-2 del bot sull'head mergiato della #519.
- `reports/bacheca.md`: riga sulla regola nuova.
- `reports/ultimo_report.md`, `reports/handoff.md`, `reports/diff_sessione.md`: report di fine task.

- Merge di main (dopo la #526) nel ramo (809d23a9, review #1067-BOT-merge): conflitti solo in report, memoria del revisore e bacheca.

Nota: questo file si riscrive a ogni sessione; la storia completa sta in git.

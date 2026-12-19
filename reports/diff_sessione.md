# Diff di sessione — 2026-12-18/19 — falso rosso del bot (prompt), PR #510

File toccati (`git diff --stat 807090e7..HEAD`, base = main dopo il merge della #528, entrata nel ramo col merge fee991b0; prima 4207fd6c e 70ce3b92):

- `.github/workflows/verifica-bot.yml`: regola nuova nel prompt sulla gravità di altre verifiche o PR (tra «», una parola minuscola, a metà frase, fuori da parentesi).
- `tests/test_unit_verifica_bot.py`: test della regola e delle forme che passano o bloccano.
- `.claude/agents/memoria_revisore.md`: righe #1024-BOT, #1026-BOT, #1029-BOT, #1067-BOT-merge.
- `reports/stato_progetto.md`: riga del ramo con le riserve e le fonti del bot e della verifica esterna; dopo i merge di main: lato main (chat CRM) con la riga #510 aggiornata, #528 tra le mergiate, PR aperte ricontrollate.
- `reports/bacheca.md`: riga sulla regola nuova.
- `reports/ultimo_report.md`, `reports/handoff.md`, `reports/diff_sessione.md`: report di fine task.

- Merge di main (dopo la #526) nel ramo (809d23a9, review #1067-BOT-merge): conflitti solo in report, memoria del revisore e bacheca.
- Merge di main (dopo la #528) nel ramo (fee991b0): solo report, memoria e bacheca, fuori dal perimetro di review.

Nota: questo file si riscrive a ogni sessione; la storia completa sta in git.

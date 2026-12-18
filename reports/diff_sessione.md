# Diff di sessione — 2026-12-18 — falso rosso del bot (prompt)

File toccati (`git diff --stat 70ce3b92..HEAD`):

- `.github/workflows/verifica-bot.yml`: regola nuova nel prompt sulla gravità di altre verifiche o PR (tra «», una parola minuscola, a metà frase, fuori da parentesi).
- `tests/test_unit_verifica_bot.py`: test della regola e delle forme che passano o bloccano.
- `.claude/agents/memoria_revisore.md`: righe #1024-BOT, #1026-BOT, #1029-BOT.
- `reports/stato_progetto.md`: riga del ramo con le riserve, prossimi passi.
- `reports/bacheca.md`: riga sulla regola nuova.
- `reports/ultimo_report.md`, `reports/handoff.md`, `reports/diff_sessione.md`: report di fine task.

Nota: questo file si riscrive a ogni sessione; la storia completa sta in git.

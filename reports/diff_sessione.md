# Diff della sessione — Bot: il proprio check in corso non è una riserva (12 dicembre 2026)

> Si riscrive a ogni sessione; la storia completa sta in git. Ramo `claude/bot-prompt-check-in-corso`, PR #473, rispetto a main 6486c86c.

- `.github/workflows/verifica-bot.yml` — un punto nuovo del PROMPT del bot. Dice:
  - il proprio lavoro in corso, o il proprio check annullato in un giro prima, non è una riserva;
  - i check della CI non conclusi vanno in NON VERIFICATO, quelli conclusi in failure o annullati si giudicano;
  - «CON RISERVE» vuole almeno un finding V-n.

  Perché: falso rosso della #466 su 8b360d64.
- `tests/dati_verifica_bot/verdetto_466_8b360d64.txt` — nuovo: il verdetto vero del bot su 8b360d64.
- `tests/test_unit_verifica_bot.py` — test del verdetto vero (resta NO; con APPROVATO passa) e delle frasi del prompt.
- `reports/bacheca.md` — notizia del rimedio, per le altre chat.
- `reports/stato_progetto.md` — #473 tra le aperte; cosmetiche della review #974-BOT nelle riserve.
- `.claude/agents/memoria_revisore.md` — righe delle review #972-BOT, #973-BOT e #974-BOT.
- `reports/ultimo_report.md`, `reports/handoff.md`, `reports/diff_sessione.md` — report di fine task.

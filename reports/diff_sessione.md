# Diff della sessione — Bot: riserve minori (15 dicembre 2026)

> Si riscrive a ogni sessione; la storia completa sta in git. Ramo `claude/bot-riserve-minori`, PR #480, rispetto a main d1297918.

- `scripts/bot_esito.py`:
  - il prefisso di `_RIGA_NESSUN_GRAVE` accetta NBSP e U+202F in testa, e grassetto o spazi subito dopo il numero d'elenco (R-984BOT-1);
  - il commento sulla linearità ora è esatto (bot #476, V-1).
- `.github/workflows/verifica-bot.yml` — nel PROMPT:
  - «ma prima di scriverlo cerca di più» (verifica esterna #473, V-2);
  - come riconoscere il proprio check (#974-BOT, cosmetica 1).
- `tests/test_unit_verifica_bot.py`:
  - le costanti `_FORME_TOLTE` e `_FORME_BLOCCANTI`;
  - `test_mutanti_della_regex_si_vedono` con 11 mutanti (verifica esterna #476, V-2);
  - forme nuove nel filtro e frasi nuove nel prompt.
- `reports/stato_progetto.md` — #477 tra le mergiate, #479 e #480 tra le aperte, riserve del bot aggiornate.
- `.claude/agents/memoria_revisore.md` — righe delle review #984-BOT e #985-BOT.
- `reports/ultimo_report.md`, `reports/handoff.md`, `reports/diff_sessione.md` — report di fine task.

# Diff della sessione — Bot: riserve minori e falso rosso della #479 (PR #480)

Questo file si riscrive a ogni sessione: la storia completa è in git. Base: origin/main d441e4d4 (riallineato con 5f10e274 e 1b134864).

- `scripts/bot_esito.py`:
  - prefisso di `_RIGA_NESSUN_GRAVE` con grassetto e NBSP (R-984BOT-1);
  - `_CITAZIONE_FINDING_PASSATO`: lista bianca delle citazioni dei finding passati, con la guardia in testa per parole di esito, `\r` e tag HTML;
  - esenzione nel ciclo dei titoli solo senza gravità ALTA o MEDIA;
  - `merge_autonomo` «no» con una citazione.
- `.github/workflows/verifica-bot.yml`: prompt del bot. Contiene «ma prima di scriverlo cerca di più» e come riconoscere il proprio check.
- `tests/test_unit_verifica_bot.py`:
  - costanti `_FORME_TOLTE` e `_FORME_BLOCCANTI`, e i mutanti della regex;
  - test del falso rosso della #479;
  - righe avversarie (#986), gravità bloccanti, coda libera, `\r` e tag HTML.
- `tests/dati_verifica_bot/verdetto_479_032a780e.txt`: il verdetto vero del bot sulla #479, come fixture.
- `.claude/agents/memoria_revisore.md`: righe e lezioni delle review #984-#991-BOT, unite col lato di main.
- `reports/stato_progetto.md`:
  - unito con main (#468);
  - #480 aggiornata in «PR aperte», con #481 e #482;
  - riserve della #480 (R-988BOT-2, R-991BOT-1, R-991BOT-2, cosmetiche, verifica esterna su 09743dde).
- `reports/bacheca.md`: notizia del rimedio al falso rosso della #479.
- `reports/roadmap.md`, `reports/setup_backup_cifrato.md`: arrivano da main (#468) col merge.
- `reports/ultimo_report.md`, `reports/handoff.md`, `reports/diff_sessione.md`: log di sessione della #480.

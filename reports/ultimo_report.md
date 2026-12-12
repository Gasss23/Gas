# Ultimo report — Bot: il proprio check in corso non è una riserva (12 dicembre 2026)

Sotto-chat di M1, ramo `claude/bot-prompt-check-in-corso` da main 6486c86c, PR #473. Compito (M1, 12-12): rimediare nel prompt del bot al falso rosso «APPROVATO CON RISERVE senza finding» della #466 su 8b360d64, con un test.

## DECISIONI UMANE RICHIESTE

1. Merge della PR #473: tocca la macchina del bot (check neutral), lo decide l'operatore.

## Esito per fetta

1. **Prompt del bot** — FATTA (f3dd518a). In `.github/workflows/verifica-bot.yml` un punto nuovo del PROMPT:
   - il lavoro del bot stesso (job «verifica» ed «esito», check `verifica-bot`) in corso non è una riserva; nemmeno un suo `verifica-bot` annullato in un giro prima sullo stesso commit;
   - i check della CI non conclusi vanno in NON VERIFICATO; un check concluso in failure o annullato va giudicato (finding o BOCCIATO);
   - «APPROVATO CON RISERVE» vuole almeno un finding V-n; senza finding il verdetto è «APPROVATO»; un CON RISERVE con `finding` vuoto vale NO.
2. **Controllo in `scripts/bot_esito.py`** — NON toccato, è voluto: «CON RISERVE senza finding» resta incoerente.

## Test

- Fixture `tests/dati_verifica_bot/verdetto_466_8b360d64.txt`: il verdetto vero, identico al summary del check-run (confronto via API dopo il commit).
- Due test nuovi:
  - il verdetto vero resta COMMENT «incoerente»; lo stesso testo con APPROVATO dà APPROVE;
  - le frasi del prompt, sul testo normalizzato.
- verifica_bot + gasmerge: 1003 passed. YAML valido.
- Review:
  - #972-BOT: APPROVATO CON RISERVE (R-972BOT-1, check rosso, chiusa);
  - #973-BOT: APPROVATO CON RISERVE (R-973BOT-1, proprio check annullato, chiusa);
  - #974-BOT: APPROVATO, due cosmetiche nello stato.

## Verifica esterna

- Su 558e1d85: APPROVATO CON RISERVE (https://github.com/Gasss23/Gas/pull/473#issuecomment-7641206310).
  - V-1 BASSA: nel §6 il check del bot risultava annullato. Il job del bot è fallito per l'ambiente: `apt-get update` ha preso un 403 da packages.microsoft.com. Il bot riparte su questo commit.
  - V-2 BASSA: «senza finding il verdetto è APPROVATO» può spingere a tacere finding minori. È tracciata nello stato, con il fix proposto.
  - V-3 COSMETICA: già dichiarata.

## Anomalie

- L'effetto reale del prompt sul modello si vedrà solo al primo giro vero del bot.
- Giro del bot su 558e1d85 non concluso per l'ambiente (403 dal mirror apt di Microsoft nel passo del sandbox): nessun legame con la PR.

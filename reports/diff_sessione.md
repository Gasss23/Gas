# Diff della sessione — Bot: R-991BOT-1 e forma fissa delle citazioni (PR #485)

Questo file si riscrive a ogni sessione: la storia completa è in git. Base: origin/main d441e4d4 (il ramo è nato da ffa92163 ed è stato riallineato con 7b2cc863).

- `scripts/bot_esito.py`:
  - `_A_CAPO_NASCOSTO`: a capo nascosti seguiti da testo, commenti HTML, tag che vanno a capo;
  - in `merge_autonomo` la cerca sul testo grezzo, prima di `_senza_invisibili`, e poi anche sul testo pulito; con un match dice no (R-991BOT-1 e V-1 del bot su 32681e82).
- `.github/workflows/verifica-bot.yml`: prompt del bot. La regola «nessun'altra riga inizia con VERIFICA ESTERNA» vale anche dopo segni e tra virgolette. Le citazioni hanno la forma "V-1 della verifica esterna #N". Niente tag HTML per andare a capo.
- `tests/test_unit_verifica_bot.py`:
  - test del prompt, con il controllo che nessuna sua riga sembri un titolo;
  - `NASCOSTI_991` e un caso per ogni tag;
  - segnaposto, CRLF e `<b>` che lasciano il merge autonomo.
- `.claude/agents/memoria_revisore.md`: righe e lezioni delle review #992-BOT, #993-BOT e #994-BOT.
- `reports/stato_progetto.md`:
  - #468 tra le mergiate;
  - PR aperte ricontrollate (#481-#485);
  - riserve della #485.
- `reports/ultimo_report.md`, `reports/handoff.md`, `reports/diff_sessione.md`: log di sessione della #485.

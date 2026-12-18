# Diff di sessione — 2026-12-18 — firma su tutto il compito in coda

File toccati (`git diff --stat 4dbcacca..HEAD`, base = main dopo il merge della #514):

- `modules/sottofondo/__init__.py`: firma HMAC su id, compito, voce, contaminato, stato e creato rifatta a ogni scrittura (`_scrivi_compito`, sul file letto), compiti non firmati o con id diverso dal file che non partono né si riprendono, registro `eseguiti`, default prudenti senza `pronto`, rifiuto immediato se la coda non può firmare, un avviso per i compiti in coda chiusi; registro `eseguiti` illeggibile = coda ferma in pausa con avviso, `_segna_eseguito` sui byte (punto 2 di M1 sulla #515).
- `gas.py`: controllo unico `motivo_coda_ferma` (kernel e avvio del computer), `.gas_sottofondo` in `_SAFE_PATH_DENY_PREFIXES`.
- `modules/telegram/bot.py`: titoli di /coda solo con chat privata detta da Telegram.
- `tests/test_unit_sottofondo.py`, `tests/test_unit_telegram_voce.py`: test della firma, delle manomissioni, del replay, della ripresa, del registro, del controllo unico; i test che simulano stati scritti dal kernel passano da `_scrivi_compito`.
- `.claude/agents/memoria_revisore.md`: righe #1036, #1037, #1038 (review della correzione del registro).
- `reports/stato_progetto.md`: #514 tra le mergiate, ramo nuovo, riserve, «Da fare sul Mac», prossimi passi.
- `reports/bacheca.md`: riga sulla firma.
- `reports/ultimo_report.md`, `reports/handoff.md`, `reports/diff_sessione.md`: report di fine task.

Nota: questo file si riscrive a ogni sessione; la storia completa sta in git.

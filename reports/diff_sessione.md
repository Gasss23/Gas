# Diff di sessione — 2026-12-19 — Bot Telegram: offset all'uscita e avvisi con tetto

File toccati (`git diff --stat 6022b6da..HEAD`):

- `modules/telegram/bot.py`: `confermato`/`in_corso` in `_giro_del_bot`, `_esci_in_ordine`, `_conferma_offset` (CONFERMA_OFFSET_TIMEOUT_S = 5), file degli avvisi `.gas_telegram.avvisi.json` con tetto orario, filtro `_TaciGetMe` (un 4xx non si tace mai, `_e_4xx`).
- `tests/test_unit_telegram_servizio.py`: 16 test nuovi (con il 4xx di getMe).
- `scripts/telegram/installa.sh` (azzera il file degli avvisi), `scripts/telegram/com.gas.telegram.plist` (commenti), `scripts/telegram/LEGGIMI.md`, `.gitignore`.
- `.claude/agents/memoria_revisore.md`: righe #1040-S, #1041-S-merge, #1042-S, #1043-S-merge, #1044-S-merge e #1046-S-merge (tolta la riga #1065 doppia).
- `reports/stato_progetto.md`: riga del ramo con le riserve, #509 tra le mergiate.
- `reports/ultimo_report.md`, `reports/handoff.md`, `reports/diff_sessione.md`: report di fine task.

Nota: questo file si riscrive a ogni sessione; la storia completa sta in git.

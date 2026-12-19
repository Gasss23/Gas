# Diff di sessione — 2026-12-19 — Bot Telegram: offset all'uscita e avvisi con tetto

File toccati (`git diff --stat daaad1a9..HEAD`):

- `modules/telegram/bot.py`: `confermato`/`in_corso` in `_giro_del_bot`, `_esci_in_ordine`, `_conferma_offset` (CONFERMA_OFFSET_TIMEOUT_S = 5), file degli avvisi `.gas_telegram.avvisi.json` con tetto orario, filtro `_TaciGetMe`.
- `tests/test_unit_telegram_servizio.py`: 14 test nuovi.
- `scripts/telegram/installa.sh` (azzera il file degli avvisi), `scripts/telegram/com.gas.telegram.plist` (commenti), `scripts/telegram/LEGGIMI.md`, `.gitignore`.
- `.claude/agents/memoria_revisore.md`: righe #1040-S e #1041-S-merge.
- `reports/stato_progetto.md`: riga del ramo con le riserve, #509 tra le mergiate.
- `reports/ultimo_report.md`, `reports/handoff.md`, `reports/diff_sessione.md`: report di fine task.

Nota: questo file si riscrive a ogni sessione; la storia completa sta in git.

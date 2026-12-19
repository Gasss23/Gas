# Diff di sessione — 2026-12-18 — Bot Telegram come servizio launchd

File toccati (`git diff --stat 90134ecf..HEAD`):

- `scripts/telegram/com.gas.telegram.plist` (nuovo): servizio launchd del bot, senza segreti.
- `scripts/telegram/installa.sh`, `scripts/telegram/spegni.sh`, `scripts/telegram/LEGGIMI.md` (nuovi): installazione, spegnimento, istruzioni e limiti.
- `modules/telegram/bot.py`: `run_bot` involucro di `_giro_del_bot` con lucchetto e SIGTERM come Ctrl-C.
- `tests/test_unit_telegram_servizio.py` (nuovo): plist, script con launchctl finto, lucchetto con due processi, SIGTERM.
- `.github/workflows/ci.yml`: il file di test nuovo nella suite voce.
- `.claude/perimetro_review.txt`: `scripts/telegram/`.
- `.gitignore`: il lucchetto.
- `.claude/agents/memoria_revisore.md`: righe #1018-TG, #1019-TG, #1020-TG-merge.
- `reports/stato_progetto.md`: riga della PR, «Da fare sul Mac», #502 tra le mergiate.
- `reports/ultimo_report.md`, `reports/handoff.md`, `reports/diff_sessione.md`: report di fine task.

Nota: questo file si riscrive a ogni sessione; la storia completa sta in git.

Aggiornamento 19-12: merge di origin/main e1388d9b (86c07a2c); `.gitignore` con `.gas_telegram.lock` e `.gas_voce_buongiorno*`; stato ripulito (una riga di aggiornamento, elenco vecchio tolto).

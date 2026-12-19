# Diff di sessione — 2026-12-18 — /togli e ritardo massimo dei compiti a orario (PR #519, contiene la #518)

File toccati (`git diff --stat 61c650b3..HEAD`, base = main dopo il merge della #503, entrata nel ramo col merge a4926571 dopo quello della #527, deb23a58; il diff contiene anche i commit della #518):

- `modules/sottofondo/__init__.py`: compiti a orario (#518); ritardo massimo di 6 ore in `_fila_valida` (ko con avviso «saltato», titolo solo nell'avviso), `togli` e `_ordine_coda` (numeri continui di /coda), `TOLTO` escluso dal resoconto e dalla lettura a voce, pulizia che non cancella un compito a orario in attesa prima di 30 giorni dalla sua ora.
- `modules/telegram/bot.py`: comando /togli (`comando_togli`), solo da un messaggio nuovo dell'operatore.
- `gas.py`, `modules/notte/notte.py`, `scripts/sottofondo/com.gas.sottofondo.plist`, `tests/test_unit_kernel.py`, `tests/test_unit_notte.py`: compiti a orario (#518).
- `tests/test_unit_sottofondo.py`, `tests/test_unit_telegram_voce.py`: test dei compiti a orario, del ritardo, di /togli.
- `.claude/agents/memoria_revisore.md`: righe #1041-#1045.
- `reports/stato_progetto.md`: #519 tra le aperte, decisione 15 decisa da M1, riserve (secondo passaggio di M1, bot e verifica esterna sulla #518, review #1044/#1045), passi sul Mac.
- `reports/bacheca.md`: righe sui compiti a orario e su /togli.
- `reports/ultimo_report.md`, `reports/handoff.md`, `reports/diff_sessione.md`: report di fine task.

- Merge di main (#520-#527) nel ramo (deb23a58, review #1062) e poi della #503 (a4926571, review #1063): conflitti solo in report, bacheca e memoria del revisore.

Nota: questo file si riscrive a ogni sessione; la storia completa sta in git.

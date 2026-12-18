# Diff di sessione — 2026-12-18 — Firme a voce: riserve basse della #497

File toccati (`git diff --stat 7a95201d..HEAD`):

- `modules/telegram/bot.py`: `_INDIRIZZO_RE` più largo (host:porta, IPv6, IP con spazi o a tre numeri) e limiti nel commento; `_togli_conferma` per foto/vocale non capito; commenti, offerta e docstring sugli inoltri; ramo morto tolto.
- `tests/test_unit_telegram_voce.py`: test del filtro, della domanda «sì» che cade, del messaggio modificato; righe vuote.
- `reports/design_cancello.md`: §4g con i casi nuovi e i limiti.
- `.claude/agents/memoria_revisore.md`: righe #1015-VOCE e #1016-VOCE.
- `reports/stato_progetto.md`: riga del ramo con review e riserve.
- `reports/ultimo_report.md`, `reports/handoff.md`, `reports/diff_sessione.md`: report di fine task.

Nota: questo file si riscrive a ogni sessione; la storia completa sta in git.

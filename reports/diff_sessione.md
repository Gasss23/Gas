# Diff della sessione — 2026-11-30 — Bot di verifica: la macchina dei merge delle richieste in MACCHINA_BOT

> Si riscrive a ogni sessione; la storia completa sta in git.

- `scripts/bot_esito.py` — `MACCHINA_BOT`: aggiunti `.claude/esecutore_richieste.md`, `modules/sviluppo/` (prefisso), `modules/__init__.py` e quattro file di test. Perché: V-1 MEDIA della verifica esterna #419 (il prompt che comanda i merge prendeva `success` invece di `neutral`).
- `tests/test_unit_verifica_bot.py` — `TestMacchinaBot`: sì per ogni nuovo percorso (anche maiuscole diverse e rename), no per nomi simili e per cancello/flusso delle firme; rename via `smista`; `decidi` → neutral; moduli caricati dal processo che decide tutti in `MACCHINA_BOT`.
- `reports/stato_progetto.md` — riga della fetta e riga delle riserve portate dai report di main al merge (R-912MB-1/2).
- `.claude/agents/memoria_revisore.md` — riga della review di questa PR.
- `reports/ultimo_report.md`, `reports/handoff.md`, `reports/diff_sessione.md` — report.

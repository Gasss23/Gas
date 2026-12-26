# Diff di sessione — 2026-12-26 — comandi sul Mac, fetta 4 (PR #562)

File toccati da questa fetta (il ramo contiene anche #544, #560 e #561, su cui è costruita):

- `modules/gabbia/lavoro.py`: base del confronto mandata da Gas, elenco dei file e avvisi letti dal diff, attributi e `.git` della copia ignorati, motivi veri quando la raccolta fallisce, `ferma` anche per un lavoro rimasto senza chi lo segue.
- `modules/telegram/bot.py`: `invia_documento`; `/ferma` riporta la risposta della gabbia; `/sblocca` solo da solo.
- `gas.py`: allegato con le modifiche, confrontato con l'impronta; Ctrl-C, finestra chiusa e spegnimento come `ferma`.
- `scripts/gabbia/LEGGIMI.md`, `reports/proposta_comandi_mac.md`: uso e stato della fetta.
- `tests/test_unit_gabbia_lavoro.py`, `tests/test_unit_telegram_voce.py`: test.
- `reports/stato_progetto.md`, `reports/roadmap.md`: stato della fetta.
- `.claude/agents/memoria_revisore.md`: righe delle review della fetta.
- `reports/ultimo_report.md`, `reports/handoff.md`, `reports/diff_sessione.md`: report di fine task.

Nota: questo file si riscrive a ogni sessione; la storia completa sta in git.

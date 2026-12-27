# Diff di sessione — 2026-12-27 — comandi sul Mac, fetta 4 (PR #562)

File toccati da questa fetta (il ramo contiene anche #560 e #561, su cui è costruita):

- `modules/gabbia/lavoro.py`: base del confronto mandata da Gas, elenco dei file e avvisi letti dal diff, attributi e `.git` della copia ignorati, raccolta che non butta il lavoro e dice se può mancare qualcosa, `ferma` anche per un lavoro rimasto senza chi lo segue.
- `modules/telegram/bot.py`: `invia_documento` e `invia_notifica` a una persona sola; `/ferma` riporta la risposta della gabbia; `/sblocca` solo da solo.
- `gas.py`: allegato con le modifiche, confrontato con l'impronta; Ctrl-C, finestra chiusa e spegnimento come `ferma`.
- `modules/sottofondo/__init__.py`: `/coda` e «a che punto sei?» nominano un lavoro nella gabbia.
- `modules/web/proxy.py`, `modules/gabbia/rete.py`, `modules/gabbia/__init__.py`: solo testi.
- `scripts/gabbia/LEGGIMI.md`, `reports/proposta_comandi_mac.md`: uso e stato della fetta.
- `tests/test_unit_gabbia_lavoro.py`, `tests/test_unit_gabbia.py`, `tests/test_unit_telegram_voce.py`, `tests/test_unit_sottofondo.py`, `tests/test_unit_web_proxy.py`: test.
- `tests/conftest.py`, `tests/test_unit_kernel.py`: le suite guardano una cartella della gabbia finta.
- `reports/stato_progetto.md`, `reports/roadmap.md`: stato della fetta.
- `.claude/agents/memoria_revisore.md`: righe delle review della fetta.
- `reports/ultimo_report.md`, `reports/handoff.md`, `reports/diff_sessione.md`: report di fine task.

Nota: questo file si riscrive a ogni sessione; la storia completa sta in git.

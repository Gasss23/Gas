# Diff di sessione — 2026-12-20 — V1 fetta 1

File toccati (`git diff --stat a92a932a..HEAD`):

- `gas.py`: `e_si_al_via`, `chiede_il_via` (solo parte detta), `_via_voce` in run_turn, controllo `VIA_VOCE_MANCANTE` in `_in_sottofondo`.
- `modules/voice/server.py`: `_PROGETTO_VOCE` nelle istruzioni del turno parlato, «a che punto sei?» risposto dal codice, risposta fissa al sì nel seguito.
- `modules/sottofondo/__init__.py`: `avanzamento()` (passi fatti, percentuale, coda, ultimo finito), passi in `/coda`.
- `tests/test_unit_kernel.py`: T105V1a–e, T105a adattato.
- `tests/test_unit_voice_server.py`: 7 test V1.
- `.claude/agents/memoria_revisore.md`: righe #1047-S, #1048-S.
- `reports/stato_progetto.md`: riga priorità V1-V5 e riga del ramo; `reports/roadmap.md`: V1 «fetta 1 in corso».
- `reports/ultimo_report.md`, `reports/handoff.md`, `reports/diff_sessione.md`: report di fine task.

Nota: questo file si riscrive a ogni sessione; la storia completa sta in git.

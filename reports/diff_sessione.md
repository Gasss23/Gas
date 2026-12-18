# Diff della sessione — 2026-12-18 — #490 riallineata a main 1ec9cf8e

> Si riscrive a ogni sessione: la storia completa sta in git. Ramo `claude/sottofondo-da-telegram` (PR #490), base main `1ec9cf8e` (#488 e #496 mergiate): il diff qui sotto è quello della sola #490 rispetto a main.

| File | Cosa è cambiato e perché |
|---|---|
| `gas.py` | `_sottofondo_offerto` (turni dell'operatore a voce e a testo, mai effimeri, notte o sottofondo), `_turno_sottofondo` azzerato a fine turno, diniego prima del cancello dove non è offerto, `accoda(..., voce=...)` col canale del turno. |
| `modules/sottofondo/__init__.py` | File `<id>.turni` (continuazioni per il compito anche dopo una ripresa), nota della continuazione con gli strumenti già usati, campo `voce` del compito, `da_leggere` legge a voce solo i compiti nati a voce. |
| `tests/test_unit_sottofondo.py` | 13 test (prova M1 da Telegram, `.turni`, canale del compito, lettura a voce). |
| `tests/test_unit_kernel.py` | T105 riscritti e nuovi (T105b, T105b1, T105b2, T105b2bis, T105b3). |
| `.claude/agents/memoria_revisore.md` | Review #994-R7, #995-R7, #1004-R7-merge, #1006-R7-merge, #1009-R7-merge. |
| `reports/stato_progetto.md`, `reports/roadmap.md`, `reports/bacheca.md` | Fetta della #490, riserve di bot, verifica esterna e revisore, decisione 12 decisa da M1 su delega, PR aperte e mergiate ricontrollate via API, notizia per le altre chat. |
| `reports/ultimo_report.md`, `reports/handoff.md`, `reports/diff_sessione.md` | Report di fine fetta. |

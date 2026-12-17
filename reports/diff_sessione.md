# Diff della sessione — 2026-12-17 — Prova M1 come compito lungo, R7 fetta 6 (ramo `claude/prova-m1-autonomia`)

> Si riscrive a ogni sessione: la storia completa sta in git. Ramo da main `56ea462f` (dopo la #481).

| File | Cosa è cambiato e perché |
|---|---|
| `gas.py` | Attributo `turno_al_tetto_chiamate`: False a inizio `run_turn`, True nei tre punti in cui il turno si ferma per il tetto di chiamate al modello (§8). Serve al compito in sottofondo per sapere che il turno è finito per il tetto, non per un guasto. |
| `modules/sottofondo/__init__.py` | `_esegui` gira i turni in un ciclo: dopo un turno al tetto con il piano avanzato, un turno nuovo dal primo passo da fare (`_da_continuare`, `_nota_continuazione`, `_continuazioni_max`, `GAS_SOTTOFONDO_CONTINUAZIONI`); ogni turno chiuso subito; avviso con «(in N turni)». Docstring del modulo. |
| `tests/test_unit_sottofondo.py` | 18 test nuovi: kernel finto a più turni e round-trip della prova M1 col kernel vero. |
| `tests/test_unit_kernel.py` | T127a/b: segnale True dopo 10 chiamate senza risposta, False al turno dopo. |
| `reports/stato_progetto.md`, `reports/roadmap.md` | Fetta 6 di R7, cosa blocca ancora la prova M1, PR mergiate e aperte del 17-12, V-1 BASSA del bot sulla #481. |
| `reports/ultimo_report.md`, `reports/handoff.md`, `reports/diff_sessione.md` | Report di fine fetta. |

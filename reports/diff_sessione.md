# Diff della sessione — 2026-12-17 — Prova M1 come compito lungo, R7 fetta 6 (ramo `claude/prova-m1-autonomia`, PR #488)

> Si riscrive a ogni sessione: la storia completa sta in git. Ramo da main `56ea462f` (dopo la #481), riallineato a main `5c90f36a` (#480, #485) e a main `57bb9871` (#483, #487, #489).

| File | Cosa è cambiato e perché |
|---|---|
| `gas.py` | Attributo `turno_al_tetto_chiamate`: False a inizio `run_turn`, True nei tre punti in cui il turno si ferma per il tetto di chiamate al modello (§8). Serve al compito in sottofondo per sapere che il turno è finito per il tetto, non per un guasto. |
| `modules/sottofondo/__init__.py` | `_esegui` gira i turni in un ciclo: dopo un turno al tetto con il piano avanzato, un turno nuovo dal primo passo da fare o per la sola risposta finale (`_da_continuare`, `_nota_continuazione` con le azioni già alla firma, `_continuazioni_max`, `GAS_SOTTOFONDO_CONTINUAZIONI`); ogni turno chiuso subito; avviso con «(in N turni)». Docstring del modulo. |
| `tests/test_unit_sottofondo.py` | 24 test nuovi: kernel finto a più turni e due round-trip della prova M1 col kernel vero. |
| `tests/test_unit_kernel.py` | T129a-d (erano T127a-d, rinominati nel riallineamento a main 57bb9871): segnale True dopo 10 chiamate senza risposta e in ciascuno dei due controlli del tetto, False al turno dopo. |
| `.claude/agents/memoria_revisore.md` | Review #991-R7, #992-R7, #993-R7-merge (più le righe arrivate da main col merge). |
| `reports/stato_progetto.md`, `reports/roadmap.md` | Fetta 6 di R7, decisione 11, cosa blocca ancora la prova M1, PR mergiate e aperte del 17-12, V-1 BASSA del bot sulla #481. |
| `reports/ultimo_report.md`, `reports/handoff.md`, `reports/diff_sessione.md` | Report di fine fetta. |
| Dal merge di main (#480, #485) | `scripts/bot_esito.py`, `.github/workflows/verifica-bot.yml`, `tests/test_unit_verifica_bot.py`, `tests/dati_verifica_bot/verdetto_479_032a780e.txt`, `reports/bacheca.md`: invariati rispetto a main. |

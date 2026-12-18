# Diff della sessione — 2026-12-18 — #491 riallineata sulla #490 riallineata a main 83df60eb

> Si riscrive a ogni sessione: la storia completa sta in git. Ramo `claude/prova-m1-robustezza` (PR #491) impilato su `claude/sottofondo-da-telegram` (PR #490), base main `83df60eb` (#488 mergiata): il diff qui sotto contiene la #490 e la #491.

| File | Cosa è cambiato e perché |
|---|---|
| `gas.py` | #490: `in_sottofondo` nei turni dell'operatore a voce e a testo, diniego prima del cancello altrove, canale del compito. #491: comando `prova-m1` (cartella a parte, figlio `gas.py sottofondo <id>` senza Telegram, Ctrl-C e SIGTERM/SIGKILL, consumo nel conto vero, esito stampato). |
| `modules/sottofondo/__init__.py` | #490: `<id>.turni`, nota con gli strumenti già usati, campo `voce`. #491: `NOTA_AUTONOMIA` in ogni turno, turno di sollecito se il modello chiude con una domanda e restano passi, `accoda(voce=False)` di default. |
| `modules/gate/gate.py` | #491: commento di `in_sottofondo` («offerto nei turni dell'operatore»). |
| `tests/test_unit_sottofondo.py` | #490: 13 test. #491: 19 test (sollecito, nota, comando `prova-m1`, varianti cattive). |
| `tests/test_unit_kernel.py` | #490: T105 riscritti e nuovi. #491: T105g2 (a testo con una lettura vera `in_sottofondo` va alla firma). |
| `reports/prova_m1/fonti_esempio.csv` | #491: 12 palestre inventate (domini `.example`) per la prova sul Mac. |
| `.claude/agents/memoria_revisore.md` | Review #994, #995, #998, #999, #1000, #1004-#1007. |
| `reports/stato_progetto.md`, `reports/roadmap.md`, `reports/bacheca.md` | Fette #490 e #491, riserve di bot, verifiche esterne e revisore, decisioni 11 e 12, PR aperte e mergiate, prova sul Mac dopo la #494. |
| `reports/ultimo_report.md`, `reports/handoff.md`, `reports/diff_sessione.md` | Report di fine fetta. |

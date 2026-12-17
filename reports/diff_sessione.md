# Diff della sessione — 2026-12-17 — Prova M1: #488, #490 e #491

> Si riscrive a ogni sessione: la storia completa sta in git. Ramo `claude/prova-m1-robustezza` (PR #491) impilato su `claude/sottofondo-da-telegram` (PR #490), a sua volta su `claude/prova-m1-autonomia` (PR #488); base main `5c90f36a`.

| File | Cosa è cambiato e perché |
|---|---|
| `gas.py` | #488: segnale `turno_al_tetto_chiamate`. #490: `in_sottofondo` nei turni dell'operatore a voce e a testo, negato prima del cancello dove non è offerto, flag azzerato a fine turno. #491: comando `prova-m1` (`prova_m1`, `_esegui_compito_prova`) e dispatch nel main. |
| `modules/sottofondo/__init__.py` | #488: continuazioni oltre il tetto di chiamate. #490: `<id>.turni`, nota con gli strumenti già usati, campo `voce` e lettura a voce solo dei compiti nati a voce. #491: `NOTA_AUTONOMIA`, sollecito (`_da_sollecitare`, `_nota_sollecito`), piano senza passi di conferma, `accoda(voce=False)` di default. |
| `modules/gate/gate.py` | #491: solo il commento di `in_sottofondo`. |
| `tests/test_unit_sottofondo.py` | Test delle tre fette (continuazioni, Telegram, `.turni`, sollecito, comando prova-m1). |
| `tests/test_unit_kernel.py` | T127a-d (#488), T105 riscritti e nuovi (#490), T105g2 (#491). |
| `reports/prova_m1/fonti_esempio.csv` | 12 palestre inventate per la prova M1 (dominio `.example`). |
| `.claude/agents/memoria_revisore.md` | Review #991-R7…#1000-R7. |
| `reports/stato_progetto.md`, `reports/roadmap.md`, `reports/bacheca.md` | Fette, riserve, decisioni, «Da fare sul Mac» con il comando della prova, notizia per le altre chat. |
| `reports/ultimo_report.md`, `reports/handoff.md`, `reports/diff_sessione.md` | Report di fine fetta. |

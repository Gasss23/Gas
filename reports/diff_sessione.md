# Diff della sessione — 2026-11-29 — Mani alla voce: annullo a voce con conferma

> Si riscrive a ogni sessione; la storia completa sta in git. Il ramo contiene anche i commit delle PR #411 (F2-bis), #412 (F3) e #414 (F3b), non ancora su main.

- `modules/sviluppo/cassetta.py` — (F3) avviso, annullo, esiti dalle issue; (F3b) frase corta a voce, esiti da dire, letti a voce in un file a parte, annullo a voce, sospesi scartati tolti.
- `modules/sviluppo/cassetta.py` (F4) — «mergia N» / «no N», file dei comandi, PR della domanda ricordata solo dopo l'avviso.
- `gas.py` (F4) — regola nel prompt: il modello non dice mai di aver annullato o mergiato.
- `modules/voice/server.py` — (F3b) esiti detti al primo turno a voce, segnati dopo la consegna; «annulla richiesta N» dopo la parola di attivazione.
- `modules/telegram/bot.py` — (F3) «annulla richiesta N» e controllo periodico; (F3b) anche dai vocali.
- `modules/sviluppo/esiti.py`, `modules/sviluppo/richieste.py`, `gas.py` — (#411, F3).
- `.gitignore` — file di stato degli esiti e dei letti a voce.
- `.github/workflows/ci.yml` — (F3) passo «Run cassetta suite».
- `tests/test_unit_cassetta.py` (121), `tests/test_unit_esiti.py`, `tests/test_unit_kernel.py` — test.
- `reports/mani_voce_piano.md` — decisioni, F3, F3b.
- `.claude/agents/memoria_revisore.md` — righe #873-MV … #889-MV.
- `reports/stato_progetto.md`, `reports/ultimo_report.md`, `reports/handoff.md`, `reports/diff_sessione.md` — report.

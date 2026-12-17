# Diff della sessione — 2026-12-17 — Prova M1: R7 fetta 6 (#488) e `in_sottofondo` da Telegram (#490)

> Si riscrive a ogni sessione: la storia completa sta in git. Ramo `claude/sottofondo-da-telegram` (PR #490) impilato su `claude/prova-m1-autonomia` (PR #488), base main `57bb9871` dopo il riallineamento (#483, #487, #489 portati attraverso la #488).

| File | Cosa è cambiato e perché |
|---|---|
| `gas.py` | #488: segnale `turno_al_tetto_chiamate` nei tre punti del tetto di chiamate. #490: `_sottofondo_offerto` (turni dell'operatore a voce e a testo, mai effimeri, notte o sottofondo), `_turno_sottofondo` azzerato a fine turno, diniego prima del cancello dove non è offerto, `voce` passato al compito, descrizione dello strumento col limite delle 10 risposte. |
| `modules/sottofondo/__init__.py` | #488: ciclo dei turni con le continuazioni (`_da_continuare`, `_nota_continuazione`, `_continuazioni_max`). #490: file `<id>.turni` (continuazioni per il compito), nota con gli strumenti già usati, campo `voce` del compito e `da_leggere` solo per i compiti nati a voce, prefisso «avviato dall'operatore». |
| `tests/test_unit_sottofondo.py` | #488: 24 test (continuazioni, round-trip della prova M1). #490: 13 test (prova M1 da Telegram, `.turni`, canale del compito, lettura a voce). |
| `tests/test_unit_kernel.py` | #488: T129a-d (erano T127a-d). #490: T105 riscritti e nuovi (T105b, T105b1, T105b2, T105b2bis, T105b3). |
| `.claude/agents/memoria_revisore.md` | Review #991-R7…#995-R7. |
| `reports/stato_progetto.md`, `reports/roadmap.md`, `reports/bacheca.md` | Fette 6 di R7 e #490, riserve di bot, verifica esterna e revisore, decisione 11, PR aperte, notizia per le altre chat. |
| `reports/ultimo_report.md`, `reports/handoff.md`, `reports/diff_sessione.md` | Report di fine fetta. |

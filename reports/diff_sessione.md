# Diff della sessione — 2026-12-18 — Prova M1, catena intera nella #494

> Si riscrive a ogni sessione: la storia completa sta in git. Ramo `claude/rubrica-campi-puliti` (PR #494), che contiene la #490 e la #491; base main `90134ecf`.

| File | Cosa è cambiato e perché |
|---|---|
| `gas.py` | #490: `in_sottofondo` nei turni dell'operatore a voce e a testo. #491: comando `prova-m1`. #494: campi della rubrica con `carattere_vietato_lezione` e tetti, prova che conta i clienti (righe del file), `run_turn(mittente_operatore=...)` e firma per `in_sottofondo` da chi non è l'operatore, costo della prova a mezzanotte, SIGTERM/SIGHUP come Ctrl-C. |
| `modules/sottofondo/__init__.py` | #490: `<id>.turni`, campo `voce`. #491: `NOTA_AUTONOMIA`, sollecito, `accoda(voce=False)`. #494: sollecito con strumenti usati e firme chieste. |
| `modules/telegram/bot.py` | #494: il turno a testo e quello a voce dicono al kernel se il messaggio è dell'operatore (stesso controllo dei comandi). |
| `modules/voice/server.py` | #494: il turno del server voce dice `mittente_operatore=True`. |
| `modules/gate/gate.py` | #491: commento di `in_sottofondo`. |
| `tests/test_unit_kernel.py` | T105 (#490, #491, mittente), T128 (#494). |
| `tests/test_unit_sottofondo.py` | Test di #490, #491, #494 (prova, recapiti, righe, mezzanotte, segnali). |
| `tests/test_unit_telegram_voce.py`, `tests/test_unit_notte.py`, `tests/test_unit_voice_server.py`, `tests/test_unit_voice_stt.py`, `tests/test_unit_voice_tts.py` | Mittente del turno dal bot e dal server voce; kernel finti con `**kw`. |
| `reports/prova_m1/fonti_esempio.csv` | #491: 12 palestre inventate per la prova sul Mac. |
| `.claude/agents/memoria_revisore.md` | Review dalla #994 alla #1016. |
| `reports/stato_progetto.md`, `reports/roadmap.md`, `reports/bacheca.md` | Catena della prova M1, riserve, decisioni 11 e 12, PR aperte e mergiate, «Da fare sul Mac». |
| `reports/ultimo_report.md`, `reports/handoff.md`, `reports/diff_sessione.md` | Report di fine fetta. |

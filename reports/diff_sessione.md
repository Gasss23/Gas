# Diff della sessione — 2026-11-29/30 — R7 fetta 5: piano scritto dal modello

> Si riscrive a ogni sessione; la storia completa sta in git. Ramo `claude/r7-fetta5-piano`, PR #426, riallineato a main il 30-11 (#415–#418) e il 2-12 (#422, #428, #432–#434, #423, #424): il diff qui sotto è rispetto a main dopo l'ultimo merge.

- `modules/sottofondo/__init__.py` — piano a passi: lettura dalla risposta del forte (tetti di passi e caratteri), file `<id>.piano` 0600, `segna_passo_piano`, nota del piano nel prompt (con da dove ripartire), riga dei passi negli avvisi, tetto dei 1000 caratteri misurato come Telegram per ogni avviso, pulizia di `.piano`.
- `gas.py` — solo la parte del sottofondo: `piano_sottofondo` (turno effimero col forte su storia vuota), schema e offerta di `segna_passo` nel processo in sottofondo, ramo in `execute_tool_call`, riga del diario.
- `modules/gate/gate.py` — `segna_passo` SAFE con argomenti fissi, altrimenti DENY.
- `tests/test_unit_sottofondo.py` — unitari della fetta e round-trip §7 col kernel vero e `claude -p` finto.
- `reports/piano_r7_fetta5.md` — disegno, fail-safe e limiti dichiarati.
- `.claude/agents/memoria_revisore.md` — righe #888-R7, #890-R7, #892-R7, #899-MERGE-R7, #901-MERGE-R7.
- `reports/stato_progetto.md`, `reports/roadmap.md`, `reports/bacheca.md` — voce R7 fetta 5, riga R7 della roadmap, notizia sui file condivisi; riportate la ve #414 V-4 e, nei merge di main, le riserve delle #417/#418, della #422 e della #424.
- `reports/ultimo_report.md`, `reports/handoff.md`, `reports/diff_sessione.md` — report.

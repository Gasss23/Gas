# Diff della sessione — R2 salvavita del cervello forte (6 dicembre 2026)

> Si riscrive a ogni sessione; la storia completa sta in git. Ramo `claude/r2-budget-settimanale`, PR #442, rispetto a main 94f01b80 (mergiato nel ramo il 10 dicembre).

- `gas.py` — salvavita: `GAS_CLAUDE_CLI_TETTO_USD` con default 5,75 (`CLAUDE_CLI_STIMA_SETTIMANA_USD` × `CLAUDE_CLI_QUOTA_SALVAVITA`), rispettato anche se alza; `avvisa_tetto_claude_cli` (avviso Telegram una volta al giorno, segno `avvisato` sotto lucchetto prima dell'invio), chiamata da `registra_uso_claude_cli` e dal kernel quando ferma; `_prendi_lucchetto` estratto; `messaggio_tetto_forte` e `_quando_riparte_forte`; doctor col tetto del kernel. Perché: decisione dell'operatore del 6 dicembre (salvavita contro allucinazioni e loop). Il budget settimanale costruito prima (e96f713, 60aec67) è stato tolto (139e6679).
- `tests/test_unit_kernel.py` — T120a–m con la data bloccata: tetto e `.env`, avviso al superamento (segno già scritto e lucchetto libero all'invio), `GAS_SOLO_OPUS` acceso e spento al tetto, round-trip §7, giorno dopo, conto illeggibile, invio fallito, doctor, tetto a zero; T99o/T99q col nuovo default.
- `tests/test_unit_crm.py` — consumo del CRM che supera il tetto → avviso, poi riscritture ferme.
- `reports/r2_regole_abbonamento.md` — riverifica del 6 dicembre e risposta al dubbio sul limite residuo.
- `reports/r2_salvavita_forte.md` — nuovo: disegno, come si è calcolata la stima e come ritararla, limiti.
- `reports/roadmap.md` — voci di R2 aggiornate (budget sostituito dal salvavita).
- `reports/stato_progetto.md` — voce R2; riserve della #435 portate al merge (regola 3).
- `.claude/agents/memoria_revisore.md` — righe delle review #921–#927-R2.
- `reports/ultimo_report.md`, `reports/handoff.md`, `reports/diff_sessione.md` — report di fine task.

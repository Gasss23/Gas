# Diff della sessione — 2026-12-06 — Coda notte voce 9 e merge di main del 10-12 (ramo `claude/coda-notte-voce9`, PR #440)

> Si riscrive a ogni sessione: la storia completa sta in git.

| File | Cosa è cambiato e perché |
|---|---|
| `gas.py` | `_fonte_esito_firma` e `_leggi_segno_esito` nuovi; `_esito_firma_in_storia` delega alla fonte; `recupera_esito_firma` usa la fonte invece di rileggere il segno (V-2 bot #281). |
| `tests/test_unit_kernel.py` | T78ai–T78am: segno nei percorsi di rifiuto, firma non riconosciuta, hash non integro, memoria degradata, fonte e numero di letture (V-1 e V-2 bot #281). |
| `.claude/agents/memoria_revisore.md` | Review #921-CN e una lezione (mutanti che fanno crashare la suite si contano dal codice d'uscita). |
| `reports/coda_notte.md` | Voce 9 tolta da «Da fare», «Fatte» aggiornata con la PR #440. |
| `reports/stato_progetto.md` | Versione snella di main (#439) con la #440 tra le PR aperte e il residuo della voce 9 aggiornato. |
| merge di origin/main 94f01b80 e 7c5b2700 | I file di main entrano nel ramo; conflitti solo nei file condivisi (review #927-CN; il secondo merge tocca solo report). |
| `reports/ultimo_report.md`, `reports/handoff.md`, `reports/diff_sessione.md` | Report di fine fetta. |

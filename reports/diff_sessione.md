# Diff di sessione — 2026-12-19 — analisi interna dei bug e correzioni del CRM (chat CRM, PR #533)

File toccati (`git diff --stat 5b013e6f..HEAD`, base = main dopo il merge della #531):

- `modules/crm/motore.py`: accanto al nome di un servizio si cita solo il profitto di quel servizio nel mese di riferimento; profitto zero, o nessun profitto da citare, → testo neutro (cross_sell e aumento). Prima finiva lì il profitto di un'altra posizione, anche in pausa.
- `modules/crm/__main__.py`: `posizione --capitale` legge l'importo prima e deposita nella stessa transazione dell'apertura.
- `modules/crm/server.py`: copia giornaliera decisa su `time.time()` (orologio indietro → copia subito); `_leggi_json` risponde 411 a un corpo chunked senza segnarlo come letto, così la connessione si chiude.
- `modules/crm/store.py`: chmod 0600 del database dopo l'init.
- `tests/test_unit_crm.py`: 8 test nuovi (profitto per servizio, scelta a mano col mese in perdita, CLI, permessi, chunked, copia giornaliera con orologio avanti e indietro), un'asserzione in più nel test dell'aumento, `ultimo_backup` su `time.time()` in un test esistente.
- `reports/analisi_bug_2026-12-19.md` (nuovo): elenco dei bug per zona con gravità, prova e correzione proposta.
- `reports/bacheca.md`, `reports/stato_progetto.md`: notizia per le altre chat, PR #533 con le riserve e il verdetto della verifica esterna, voce in «Prossimi passi»; merge di main con la #532 di M1 (solo stato).
- `.claude/agents/memoria_revisore.md`: righe delle review #1068-CRM e #1069-CRM.
- `reports/ultimo_report.md`, `reports/handoff.md`, `reports/diff_sessione.md`: report di fine task.

Nota: questo file si riscrive a ogni sessione; la storia completa sta in git.

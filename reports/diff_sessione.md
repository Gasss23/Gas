# Diff della sessione — 2026-12-11 — CRM: deal per broker (chat CRM)

> Si riscrive a ogni sessione; la storia completa sta in git.

| File | Cosa è cambiato | Perché |
|---|---|---|
| `modules/crm/store.py` | Tabelle `crm_broker`, `crm_deal`, `crm_clienti_broker`; metodi per broker, deal, broker attuale e storico; import tutto o niente `importa_broker_deal`; nomi dei broker senza doppioni per spazi o maiuscole | Decisioni 24, 26, 27; riserve della review #961-CRM |
| `modules/crm/analisi.py` | `vista_broker`, `storico_broker` (attuale per primo), `cpa_possibili`; broker attuale nella riga cliente | Viste ordinate per broker e CPA possibili per cliente |
| `modules/crm/server.py` | Broker in `/api/stato` e `/api/cliente`; rotte per broker e periodi; nessuna rotta per le cifre dei deal | Decisione 27: le cifre le inserisce l'agente |
| `modules/crm/__main__.py` | Comandi `deal-importa` (JSON da stdin; file nella cartella di Gas rifiutato) e `deal-elenco` | Decisione 27; R-961CRM-2 |
| `modules/crm/web/app.js` | Scheda «Broker», riquadro Broker nella scheda cliente, etichetta del broker in tabella | Uso dalla dashboard |
| `modules/crm/scheda.py`, `modules/crm/agente.py` | Broker attuale nella scheda offline e nella consultazione di Gas, senza cifre | Decisione 24; R-961CRM-1 |
| `modules/crm/demo.py` | Broker e deal inventati nel DB demo | Vedere la scheda Broker piena |
| `tests/test_unit_crm.py` | 10 test nuovi | Prove della fetta e delle riserve |
| `reports/crm/guida.md`, `reports/crm/decisioni.md`, `reports/roadmap.md` | Guida della scheda Broker e di `deal-importa`, stato della decisione 27, riga del CRM | Documentazione |
| `reports/bacheca.md` | Notizia sulla fetta e sulla regola delle cifre | Vale per tutte le chat |
| `reports/stato_progetto.md` | Fetta del CRM, PR aperta, da fare sul Mac, prossimo passo | Istituzione A |
| `.claude/agents/memoria_revisore.md` | Review #961-CRM | Memoria del revisore |
| `reports/ultimo_report.md`, `reports/handoff.md`, `reports/diff_sessione.md` | Report di fine task | `/fine-task` |

# Diff della sessione — 2026-12-11 — CRM: deal per broker (chat CRM)

> Si riscrive a ogni sessione; la storia completa sta in git.

| File | Cosa è cambiato | Perché |
|---|---|---|
| `modules/crm/store.py` | Tabelle `crm_broker`, `crm_deal`, `crm_clienti_broker`; metodi per broker, deal, broker attuale e storico; import tutto o niente `importa_broker_deal`; nomi dei broker senza doppioni per spazi, maiuscole o forma Unicode; niente periodi di zero giorni (il cambio nel giorno d'arrivo corregge, il ritorno al broker di prima riapre il suo periodo); performance fee al massimo 100%; importo enorme «troppo grande» | Decisioni 24, 26, 27; riserve delle review #961 e #964; bot #466 su a333ee97 e su 14a42075; verifica esterna su 14a42075 |
| `modules/crm/analisi.py` | `vista_broker`, `storico_broker` (attuale per primo), `cpa_possibili`; broker attuale nella riga cliente | Viste ordinate per broker e CPA possibili per cliente |
| `modules/crm/server.py` | Broker in `/api/stato` e `/api/cliente`; rotte per broker e periodi; nessuna rotta per le cifre dei deal | Decisione 27: le cifre le inserisce l'agente |
| `modules/crm/__main__.py` | Comandi `deal-importa` (JSON da stdin; file nella cartella di Gas rifiutato, anche con maiuscole diverse; «0,00» come zero) e `deal-elenco` | Decisione 27; R-961CRM-2; bot #466 V-2/V-3 |
| `modules/crm/web/app.js` | Scheda «Broker», riquadro Broker nella scheda cliente, etichetta del broker in tabella | Uso dalla dashboard |
| `modules/crm/scheda.py`, `modules/crm/agente.py` | Broker attuale nella scheda offline e nella consultazione di Gas, senza cifre | Decisione 24; R-961CRM-1 |
| `modules/crm/demo.py` | Broker e deal inventati nel DB demo | Vedere la scheda Broker piena |
| `tests/test_unit_crm.py` | 13 test nuovi | Prove della fetta e delle riserve |
| `reports/crm/guida.md`, `reports/crm/decisioni.md`, `reports/roadmap.md` | Guida della scheda Broker e di `deal-importa`, stato della decisione 27, riga del CRM | Documentazione |
| `.gitignore` | Regola `deal*.json` | Verifica esterna #466 V-2: le cifre dei deal mai nel repo |
| Merge di main 0dbb9bc1 (f7f1b16f) | Entrano #462 e #461; conflitti solo nei log di sessione | Verifica esterna #466 V-1 (PR in conflitto) |
| Merge di main 927b3abc (e8b95caa) | Entrano #463 e #451; conflitti nei log di sessione, nella memoria e nello stato | PR di nuovo in conflitto |
| Merge di main d9816b6a (6bcf8fab) | Entrano #464 e #449; conflitti in `.gitignore`, memoria, stato e log di sessione | PR di nuovo in conflitto |
| Merge di main 4e741caf | Entra #465 (solo CLAUDE.md e documenti); conflitti nella bacheca e nello stato | PR di nuovo in conflitto |
| Merge di main 9fa54d9e (e033e606, pushato da un'altra sessione) | Entra #467 (`gas.py`, `modules/memory/store.py`, test del kernel); conflitti nella memoria, nello stato e nei log di sessione | PR di nuovo in conflitto; review #970-MERGE-CRM sull'albero uguale |
| `reports/bacheca.md` | Notizia sulla fetta e sulla regola delle cifre | Vale per tutte le chat |
| `reports/stato_progetto.md` | Fetta del CRM, PR aperte, riserve (anche i verdetti del bot su #449, #451, #461, #462, #466, #467; #458 rimessa in «Su main»), da fare sul Mac, prossimo passo | Istituzione A; review #963, #966, #968, #970 |
| `.claude/agents/memoria_revisore.md` | Review #961-#968 e #970 | Memoria del revisore |
| `reports/ultimo_report.md`, `reports/handoff.md`, `reports/diff_sessione.md` | Report di fine task | `/fine-task` |

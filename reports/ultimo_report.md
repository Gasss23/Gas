# Ultimo report — 2026-12-15 — CRM: primi deal rebate nel CRM del Mac (decisione 27)

## DECISIONI UMANE RICHIESTE

1. Merge della PR #484 (solo `reports/`): se il bot dà APPROVATO senza riserve la mergia l'agente; altrimenti decide l'operatore.
2. Domanda aperta: il rebate del forex è uguale sui due tipi di conto? Se no, l'agente divide il deal in due.
3. Quando ci sono: le cifre del deal CPA e di quello misto rebate + CPA, all'agente in chat.

## Esito

1. **Mac aggiornato** (dopo #466, #467 e gli altri merge): FATTA dall'operatore con l'aiuto dell'agente. Il primo `git pull` si era fermato per una modifica locale alla memoria del revisore, messa da parte con `git stash` (due volte, recuperabile); poi pull a d1297918 e riavvio di CRM, voce e bot Telegram. Il bot dava «409 Conflict» perché ne erano accesi due: spenti tutti e riacceso uno solo, ora risponde.
2. **Deal rebate del primo broker**: FATTA. L'agente ha preparato il comando `deal-importa`, provato prima su un database di prova poi cancellato; l'operatore l'ha incollato sul Mac («Broker: 1 nuovi… Deal: 3 nuovi») e `deal-elenco` mostra i 3 deal. Cifre e nome del broker solo nel CRM del Mac, mai nel repo (decisione 27).
3. **Stato del progetto** (PR #484): FATTA. Riga in «Fatti sul Mac» senza cifre; riga del CRM, «Da fare sul Mac» e prossimo passo 6 aggiornati.
4. **Verdetto del bot sulla #484** (su 871cae61): APPROVATO CON RISERVE, nessuna ALTA o MEDIA. V-1 BASSA: in «Fatti sul Mac» mancavano il secondo stash della memoria del revisore e la causa del 409 (le azioni delle 18:13-18:20 erano attribuite a «qualcuno»: era l'operatore, su istruzione di questa chat). V-2 COSMETICA: la decisione 1 diceva «solo stato_progetto». Corrette tutte e due.
5. **Secondo verdetto del bot sulla #484** (su 10c858f9): APPROVATO CON RISERVE, nessuna ALTA o MEDIA. V-1 BASSA: nello stato la #468 risultava ancora aperta (mergiata il 15-12, ffa92163) e mancava la #484 tra le aperte. Corretta: #468 in «Su main», «PR aperte» ricontrollata su GitHub (#479-#484, #413).
6. **Deal CPA e deal misto rebate + CPA**: DEFERITA — sono ancora in trattativa (operatore, 15-12).

## Anomalie

- Il bot Telegram era acceso due volte (HTTP 409): risolto spegnendoli tutti con `pkill -f "gas.py telegram"` e riaccendendone uno.

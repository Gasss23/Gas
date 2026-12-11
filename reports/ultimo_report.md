# Ultimo report — 11 dicembre 2026: CRM, deal per broker (PR #466)

## DECISIONI UMANE RICHIESTE

1. Merge della PR #466 (deal per broker), secondo la regola di CLAUDE.md §10.
2. Dopo il merge, sul Mac: `git pull` e `bash scripts/crm/installa.sh` (riavvio del CRM col codice nuovo).
3. Le cifre vere dei deal, scritte all'agente in chat (decisione 27): per ogni broker, tipo (CPA, rebate, performance fee), cifra e condizioni. L'agente prepara il comando `deal-importa` da incollare.

## Esito

1. **Dati dei deal**: FATTA. Ci sono tre tabelle nuove nel DB del CRM:
   - broker;
   - deal: CPA, rebate o performance fee, più di uno per broker, in EUR o USD. Il DB rifiuta un deal senza la sua cifra;
   - broker di ogni cliente: quello attuale (uno solo) e lo storico con le date, senza periodi accavallati.
   Le tabelle si creano da sole sui DB che esistono già.
2. **Conti**: FATTA.
   - Vista per broker: i deal e i clienti di adesso, col capitale.
   - Clienti senza broker.
   - «CPA che si possono fare» per ogni cliente. Dice no se il cliente è già sul broker, o se ci è già stato e la CPA vale solo per clienti nuovi. Confronta anche il deposito minimo col capitale nel CRM (solo per le CPA in euro).
3. **Dashboard**: FATTA. Scheda «Broker» più un riquadro Broker nella scheda del cliente, per segnare, cambiare, lasciare, aggiungere allo storico e togliere un periodo sbagliato. In tabella ogni cliente ha l'etichetta del suo broker. Provata con Playwright sul demo, nessun errore in console. Le cifre dei deal non si scrivono dalla dashboard (decisione 27).
4. **Comandi**: FATTA.
   - `deal-importa`: JSON dallo standard input, tutto o niente; rilanciato non crea doppioni. Rifiuta un file con le cifre che sta nella cartella di Gas.
   - `deal-elenco`.
5. **Riservatezza**: FATTA.
   - Il broker attuale compare nella scheda offline (PDF) e nella consultazione di Gas, senza cifre.
   - Nei testi per i clienti non entra niente (test).
   - Nel diario del CRM non ci sono cifre né nomi.
6. **Demo e test**: FATTA. La demo ha broker e deal inventati. Ci sono 10 test nuovi.
   - `tests/test_unit_crm.py`: 238 passed;
   - `tests/test_unit_kernel.py`: 1308 PASS, 0 FAIL.
7. **Revisore**:
   - #961-CRM: APPROVATO CON RISERVE. R-961CRM-1 (broker attuale nella scheda offline preso dall'ordine) e R-961CRM-2 (file con le cifre nella cartella di Gas) BASSE, chiuse in 6e9697a7.
   - #962-CRM: APPROVATO. Le sue cosmetiche sono in `reports/stato_progetto.md`.
8. **Ramo**: la PR #459 era chiusa e il suo contenuto è su main con la #460. Il ramo è ripartito da main 28332bce. La storia vecchia del ramo è unita con un merge che non cambia nessun file (2eb20419), così il push non ha riscritto niente.
9. **Cifre vere dei deal**: DEFERITA. Le deve dare l'operatore (decisione 27).
10. **Conti su rebate e performance fee, e proposte del motore legate alle CPA**: DEFERITA. Servono i lotti e i profitti fatti sul broker, che oggi non sono nel CRM.

## Anomalie

- Nessuna.

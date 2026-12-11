# Ultimo report — 11 dicembre 2026: CRM, deal per broker (PR #466)

## DECISIONI UMANE RICHIESTE

1. Merge della PR #466 (deal per broker): l'operatore ha detto «mergia la 466»; lo faccio appena i check sono verdi.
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
6. **Demo e test**: FATTA. La demo ha broker e deal inventati. Ci sono 13 test nuovi (228 → 241; conteggi corretti dopo il bot su e033e606, V-2).
   - `tests/test_unit_crm.py`: 241 passed;
   - `tests/test_unit_kernel.py` sull'albero unito con la #467: 1357 PASS, 0 FAIL.
7. **Revisore**:
   - #961-CRM: APPROVATO CON RISERVE. R-961CRM-1 (broker attuale nella scheda offline preso dall'ordine) e R-961CRM-2 (file con le cifre nella cartella di Gas) BASSE, chiuse in 6e9697a7.
   - #962-CRM: APPROVATO. Le sue cosmetiche sono in `reports/stato_progetto.md`.
8. **Ramo**: la PR #459 era chiusa e il suo contenuto è su main con la #460. Il ramo è ripartito da main 28332bce. La storia vecchia del ramo è unita con un merge che non cambia nessun file (2eb20419), così il push non ha riscritto niente.
9. **Cifre vere dei deal**: DEFERITA. Le deve dare l'operatore (decisione 27).
10. **Conti su rebate e performance fee, e proposte del motore legate alle CPA**: DEFERITA. Servono i lotti e i profitti fatti sul broker, che oggi non sono nel CRM.
11. **Verifica esterna** (https://github.com/Gasss23/Gas/pull/466#issuecomment-7624495312): APPROVATO CON RISERVE.
    - V-1 MEDIA: la PR era in conflitto con main. FATTA: main 0dbb9bc1 (#462, #461) è unito nel merge f7f1b16f, con conflitti solo nei log di sessione (regola 3). Review #963-MERGE-CRM APPROVATO CON RISERVE, che chiede di portare nello stato i verdetti del bot su #461, #462 e #466: fatto.
    - V-2 BASSA: nessuna regola `.gitignore` per il file con le cifre. FATTA: `deal*.json` è ignorato.
12. **Verdetto del bot su a333ee97**: APPROVATO CON RISERVE. FATTA in 4e31d6fe (review #964-CRM APPROVATO CON RISERVE) e in 660bdc08 (review #965-CRM APPROVATO, che chiude le tre BASSE della #964: un test che non prendeva più la regressione R-961CRM-1, la lunghezza del nome contata prima di NFKC, una frase della guida):
    - V-1 BASSA: un cambio di broker lo stesso giorno dell'arrivo lasciava un periodo di zero giorni sul broker sbagliato e ne escludeva la CPA «solo clienti nuovi». Ora la stessa data corregge il broker attuale, e i periodi di zero giorni sono rifiutati.
    - V-2 BASSA: il controllo della cartella di Gas ora ignora le maiuscole, come il disco del Mac.
    - V-3 COSMETICA: «0,00» vale zero.
    - Nomi dei broker in forma NFKC, con la lunghezza controllata dopo.
    - Test: `tests/test_unit_crm.py` 239 passed.
13. **Secondo merge di main** (927b3abc: #463, #451), perché la PR era di nuovo in conflitto: FATTA in e8b95caa. Conflitti nei log di sessione (regola 3), nella memoria (unione) e nello stato. Review #966-MERGE-CRM APPROVATO CON RISERVE: quattro riserve sullo stato (verdetti del bot su #451 e #466 mancanti, un blocco fuori posto, #465 e #467 mancanti fra le PR aperte), sistemate in questo commit di report. Sull'albero unito: CRM, server e backup cifrato 330 passed, 2 skipped; kernel 1337 PASS, 0 FAIL.

14. **Secondo giro di verdetti, su 14a42075**: FATTA in f8ec69f6 (review #967-CRM APPROVATO CON RISERVE).
    - Bot (APPROVATO CON RISERVE): V-1 BASSA, tornare lo stesso giorno al broker di prima lasciava il suo periodo spezzato in due. Ora, con la stessa data e lo stesso deal, il periodo di prima si riapre (anche dopo aver tolto con ✕ il periodo sbagliato). V-2 COSMETICA, descrizione della PR vecchia: aggiornata.
    - Verifica esterna (https://github.com/Gasss23/Gas/pull/466#issuecomment-7625928253, APPROVATO CON RISERVE): V-1 BASSA, performance fee fino a 1000%: ora al massimo 100%. V-2 BASSA, un importo enorme diceva «mancante»: ora «troppo grande». V-3 e V-4 COSMETICHE nello stato.
    - Review #967: R-967CRM-1 BASSA (la guida non diceva «stesso deal») corretta nella guida; R-967CRM-2 BASSA (due casi negativi senza test, codice giusto alle sonde) aperta nello stato.
    - Test: `tests/test_unit_crm.py` 241 passed.
15. **Terzo merge di main** (d9816b6a: #464, #449), perché la PR era di nuovo in conflitto: FATTA in 6bcf8fab. Conflitti in `.gitignore` (unite le due regole), memoria (unione), stato e log di sessione (regola 3). Nello stato anche i verdetti finali del bot su #449 e #464. Review #968-MERGE-CRM APPROVATO CON RISERVE: R-968MC-1 (una riserva della verifica esterna #449 sul commento `<!--` non chiuso nelle regole fisse, rimasta solo nell'handoff di main) e R-968MC-2 (#468 e #469 mancanti fra le PR aperte) portate nello stato. Sull'albero unito: CRM 241 passed; kernel 1343 PASS, 0 FAIL.
16. **Quarto merge di main** (4e741caf: #465, regola nuova di CLAUDE.md sul riepilogo finale unico): solo documenti, conflitti nella bacheca (unione) e nello stato. Nessun codice, quindi niente review.
17. **Terza verifica esterna** (https://github.com/Gasss23/Gas/pull/466#issuecomment-7626899647, su 8b360d64): APPROVATO CON RISERVE, nessuna ALTA o MEDIA. V-1 BASSA: CI non ancora completa quando ha letto. V-2 COSMETICA: riga «n/d» dell'handoff.
18. **Quinto merge di main** (9fa54d9e: #467, memoria e `gas.py`): il merge sul ramo è e033e606, pushato da un'altra sessione mentre facevo lo stesso. Il mio merge, uguale nei file del motore e nella memoria, è passato dalla review #970-MERGE-CRM (APPROVATO CON RISERVE); poi l'ho annullato e sono passato a e033e606 senza riscrivere niente. Riserve della #970: R-970MC-1 BASSA (#458 sparita da «Su main») e R-970MC-2 COSMETICA (rimando «qui sotto» sbagliato), tutte e due chiuse nello stato. Test sull'albero unito: CRM 241 passed, kernel 1357 PASS.
19. **Bot su e033e606**: APPROVATO CON RISERVE, nessuna ALTA o MEDIA. V-1 BASSA: CI non finita quando ha letto. V-2 COSMETICA: conteggi dei test vecchi nella descrizione della PR e al punto 6; corretti tutti e due.

## Anomalie

- Il bot su 8b360d64 ha dato failure con un verdetto senza difetti («APPROVATO CON RISERVE senza finding elencati: verdetto incoerente»): falso rosso del classificatore, scritto in bacheca. Rimedio: un commit di soli documenti per avere uno SHA nuovo.
- Un'altra sessione ha pushato due volte un merge di main sul ramo mentre facevo lo stesso (a73acafe ed e033e606): il primo unito, sul secondo sono passato in avanti; niente force-push.
- L'hook di promemoria non vede l'handoff dentro un commit di merge e chiede il fine-task anche quando è fatto.

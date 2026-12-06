# Ultimo report — 2026-12-04/06 — Mani alla voce: riserve delle cinque revisioni di sicurezza sulla #435 (firma), #438 nel ramo e merge di main 51c9828f

Sotto-chat di M1, ramo `claude/mani-voce-firma` (PR #435). La revisione di sicurezza indipendente sulla #435 (4/12, «SICURA CON RISERVE», commento 7396424848) aveva sette riserve (V-1…V-7), tutte ora chiuse; M1: la #435 non si mergia finché non sono chiuse.

## DECISIONI UMANE RICHIESTE

1. **Prima di accendere F5** (piano §7, passo 0): regola «Restrict updates» su main con bypass solo per un attore dedicato (GitHub App o workflow da main che mergia solo dopo aver verificato il COMANDO firmato). Senza, vale il limite: la firma ferma gli errori di un esecutore che segue il prompt; un esecutore ingannato può mergiare da solo qualunque PR con i check verdi; la barriera è il ruleset. Costo: anche gli altri merge degli agenti passerebbero da lì.
2. Merge della PR #435: 5ª revisione di sicurezza SICURA CON RISERVE (solo basse); M1 la chiede all'operatore.
3. Dopo il merge, sul Mac, una volta: `python gas.py firma-chiavi`, poi PR con la chiave pubblica in `modules/sviluppo/chiave_comandi.pub` (aggiornando il test che oggi la vuole assente). Finché manca, niente richieste prese e niente merge.
4. R-908MV-1 (bassa): bacheca fuori da MACCHINA_BOT: decide l'operatore.

## Esito per fetta

- **V-2 RICHIESTA firmata**: FATTA (1be1c7cc). Gas, subito dopo aver creato la issue, scrive un commento RICHIESTA firmato con repo, numero e sha256 di titolo e corpo; l'esecutore prende solo issue con questa firma valida e corpo non modificato. Senza chiave: «Successo parziale … NON firmata».
- **V-3**: FATTA. `.gas_richieste_esiti`, `.gas_richieste_comandi`, `.gas_richieste_letti_voce` fuori da `_safe_path` e al livello 3 del cancello.
- **V-4**: FATTA. Qualunque NO leggibile dopo l'ultimo ESITO blocca, firmato o no.
- **V-5**: FATTA. Id del commento ESITO nel messaggio firmato, accettato solo se è l'ultimo ESITO; tolto il limite all'indietro sull'ora.
- **V-6**: FATTA. `controlli_pr` vuole il ramo `claude/richiesta-<N>-` di `Gasss23/Gas` e rifiuta `neutral`.
- **V-7**: FATTA. «mergia/no N» in un vocale Telegram chiede «sì» entro un minuto; scritto resta senza conferma.
- **V-1 (documentazione)**: FATTA. Limite riscritto nel piano §7 con le parole del revisore, passo 0 «Restrict updates», docstring e prompt dell'esecutore; descrizione della PR aggiornata al push.
- Revisore #920-MV (APPROVATO CON RISERVE, prove con chiavi vere su 34 casi) → #921-MV (APPROVATO CON RISERVE): R-920MV-2 chiusa nel codice, R-920MV-1 e R-921MV-1 scritte nel piano (7ab7095a).
- **Merge di main 078a32af (#436)**: FATTO (ecdf080c, #922-MV APPROVATO CON RISERVE; R-922MV-1 chiusa nello stato con questo commit).
- **Runner del kernel**: due test (T100a, T100d) rossi dopo la firma della RICHIESTA, corretti in 5a33dfbb con una chiave di prova (#923-MV, due riserve basse sul test). `=== RIEPILOGO: 1225 PASS, 0 FAIL ===`.
- Test: esecutore, cassetta, esiti, verifica_bot, telegram_voce, richieste e gate `2127 passed`.

- **Seconda revisione di sicurezza (N-1…N-4)**: FATTA (d21569ec).
  - N-1: avviso e «Fatto» con la versione (SHA corto); dopo un secondo avviso per la stessa richiesta, anche con ESITO in mezzo, serve «mergia N <sha7>»; un ESITO vecchio recuperato non fa mai la domanda; a voce il «sì» vale solo se la versione non è cambiata e avvisa se ce ne sono più d'una.
  - N-2: `scegli` dà titolo e corpo firmati; il prompt dice di lavorare solo su quelli e ignorare gli altri commenti; `verifica N` prima dell'ESITO.
  - N-3: niente domanda di merge (l'avviso lo dice) e niente merge per issue senza RICHIESTA firmata.
  - N-4: un «no N» dopo un «mergia N» si scrive; i controlli di versione valgono solo per MERGIA (il NO vince).
  - Revisore #924-MV BOCCIATO (aggiramento di N-1 con un ESITO in mezzo) → #925, #926, #927-MV APPROVATO CON RISERVE: aperta solo R-927MV-1 cosmetica (frase a voce).
- Test su d21569ec: cassetta, esecutore ed esiti 405; altre suite 1840; server voce 249; kernel 1225 PASS, 0 FAIL.
- **Terza revisione di sicurezza (F1…F5 e note, commento 7398663617)**: FATTA (32e9d69d).
  - F1: ogni avviso con domanda di merge porta un codice casuale nuovo (5 caratteri, diverso dal precedente); «mergia N <codice>» vale solo con quel codice, sempre. A voce, con domanda cambiata, niente MERGIA: si risponde per scritto col codice.
  - F2: «no N» su tutte le richieste vive della PR; MERGIA ambiguo rifiutato; niente seconda domanda per una PR già proposta, né per richiesta annullata o chiusa.
  - F3: Gas ricontrolla i propri NO a ogni giro; se uno è cancellato o modificato (R-928MV-1) lo riscrive e avvisa l'operatore. Scritto nel LIMITE.
  - F4: il NO non scade; il diniego dice «annulla richiesta N». F5: `cryptography` caricata in cima a `firma.py`; test sui nomi in radice. `verifica N` non valida su richiesta chiusa o annullata.
  - Revisore #928-MV APPROVATO CON RISERVE (R-928MV-1, chiusa) → #929-MV APPROVATO. Restano note basse (vedi handoff §7).
- Test su 32e9d69d: cassetta, esecutore ed esiti 416 passed; kernel 1225 PASS, 0 FAIL.
- **Quarta revisione di sicurezza (G1…G4 e note, commento 7399639339)**: FATTA (6d76be75).
  - G1: un NO ferma sempre e comunque. «no N» va su tutte le richieste con una domanda o un comando per la PR negli ultimi 8 giorni, anche chiuse o annullate; «annulla richiesta N» scrive anche il NO per ogni PR con un MERGIA, anche se la richiesta è già chiusa.
  - G2: avviso «VERSIONE NUOVA della PR #N» quando il commit cambia; con 7 cifre uguali e SHA diverso, allarme e niente domanda; 16 cifre di SHA; a voce niente MERGIA se c'è stato un altro SHA; il codice di un avviso vecchio dice «la PR è cambiata dopo».
  - G3: la riscrittura del NO si salva prima; se fallisce riprova dopo 10 minuti (R-930MV-1). G4: livello 3 nel cancello per `modules/sviluppo/` e per i nomi in radice che ombreggiano la libreria standard o cryptography.
  - Revisore #930-MV APPROVATO CON RISERVE (R-930MV-1/2, chiuse) → #931-MV APPROVATO.
- Verifica esterna su 1d4745cd: APPROVATO CON RISERVE; V-1 bassa (il filtro G4 bloccava anche cartelle come email/ e html/) chiusa in 8746aa74 (#932-MV APPROVATO): bloccati solo i file di codice.
- Test su 6d76be75: 7 suite collegate 2181 passed; kernel 1225 PASS, 0 FAIL.
- **Quinta revisione di sicurezza** (commento 7400445973, SICURA CON RISERVE, solo basse): solo testo sulla #435. H1, H2, H3, H5 nel LIMITE del piano e della PR; H1, H3, H4, H6 requisiti da chiudere prima della chiave pubblica (passo 0bis), in una PR separata.
- **PR separata per H1, H3, H4, H6** (ramo `claude/mani-voce-no-ricontrollo`, base il ramo della #435): FATTA (a468c572). Gas difende il NO più recente di ogni coppia (richiesta, PR) con un MERGIA, anche dopo un MERGIA nuovo; con lo stato non scrivibile riscrive lo stesso (tetto e riscritti in memoria) e avvisa; un avviso all'ora per coppia; SHA ricordati 30 giorni. Revisore #933-MV BOCCIATO (R-933MV-1: un NO seguito da un MERGIA nuovo non era più difeso) → #934-MV APPROVATO CON RISERVE (R-934MV-1, chiusa) → #935-MV APPROVATO. Test 2192 passed; kernel 1225 PASS, 0 FAIL.
- **#438 mergiata nel ramo della #435** (5-12, 19abf235, «mergia 435 e 438» dell'operatore via M1). verifica-bot ripartito il 6-12: su 19abf235 neutral con APPROVATO CON RISERVE (V-1 bassa: conflitto con main dopo la #437).
- **Merge di main 51c9828f (#437)**: FATTO (92e48e40, #936-MV APPROVATO CON RISERVE → R-936MV-1 chiusa → #937-MV APPROVATO). Test crm, cassetta, esecutore e gate 1410 passed. Riserve della #437 e della verifica esterna #438 in stato_progetto; descrizione della PR riallineata.
- verifica-bot in `startup_failure` su tutto il repo dal 4/12 al 6/12 (account o GitHub Actions; in bacheca).
- CI sul push precedente partita in ritardo; verifica-bot `startup_failure` (problema di GitHub).

## Anomalie

- Nessuna.

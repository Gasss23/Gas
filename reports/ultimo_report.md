# Ultimo report — 2026-11-30 — Notte (firme, scheda clienti) e ricontrollo con Opus

## Esito

Il lavoro è pronto per la tua approvazione nella **PR #423** verso `main`: **non mergiata, niente installato**.
Il 30 novembre, su tua richiesta, ho ricontrollato con Opus tutto il lavoro della notte, che in parte era stato fatto su un modello più piccolo. Ho trovato e corretto tre difetti nel codice delle firme e diversi errori nei report.
Dettaglio per il mattino in `reports/report_notte.md`; verdetti integrali in `reports/handoff.md`.

## Cosa ho fatto

1. **Firme, voce 9 della coda.** Il segno «esito già notificato» nel DB vale solo se l'esito è nella cronologia, o se il segno esisteva già quando c'è stato un `clear` voluto. Con la cronologia persa l'esito si riscrive dal DB, mai si riesegue l'azione. Commit `80f38c9c`, review #868–#877.
2. **Compressione della storia.** I tag di esito entrano nel riepilogo solo da una lista filtrata, con un tetto di 50, raccolti dai soli messaggi user; il marcatore del kernel viene neutralizzato nel testo non-user e nei nomi delle chiamate a strumento.
3. **Scheda clienti offline.** Lock anche fra processi, a capo con le larghezze reali, password confrontata con tutte le fonti, debounce dall'ultimo cambio, `installa.sh` che avvisa se il CRM resta spento, `ThrottleInterval` a 60.
4. **`telefono.sh spegni`.** Non dice più «OK» se, dopo `serve off`, lo stato non si rilegge o il collegamento risulta ancora acceso. Commit `94206b1f`, review #889.
5. **Merge di `main` nel ramo** (PR da #409 a #414, mani alla voce). Un solo conflitto, nel file di memoria, risolto tenendo entrambi i lati. Commit `af5e76a2`, review #888-MERGE.
6. **Ricontrollo con Opus.** Commit `1498c471`, review #890 e #891 (APPROVATO CON RISERVE sul diff completo, APPROVATO sul delta che chiude le riserve).
   - Il recupero diceva «interruzione o errore interno» anche quando l'esito era già stato notificato: ora dice la causa vera. Così R-875-2 e la migrazione dei vecchi `clear` danno al più una notifica doppia, ma vera.
   - La copertura di un `clear` non dipende più dall'orologio: si registrano gli esiti segnati al momento del `clear`.
   - Il tetto dei tag vale già alla prima compressione; i test T78ab e T78ac ora mettono il tag dove lo mette davvero il kernel.
   - Ritocchi chiesti dal revisore #890: «azzerata» nel testo, rimozione ripetuta dei tag annidati, due test in più (doppio `clear`, copertura illeggibile).
   - Report corretti: file citati che non erano nel diff, una review attribuita male, la differenza fra 1224 e 1226 test spiegata.
7. **PR #423** con etichetta `verifica`, descrizione aggiornata.
8. **Secondo merge di `main`** (2 dicembre, al tuo «mergia»): `main` era andato avanti (voce, macchina del bot, esecutore delle richieste, piano di Luca) e la PR era in conflitto. Conflitti solo nei report; commit `6d97860f`, review #914-MERGE APPROVATO CON RISERVE (solo report, sistemati). Kernel 1229/0, pytest 4486 passed / 2 skipped.

## Test

- Kernel dopo il ricontrollo: **1229 PASS / 0 FAIL** in locale. La CI ne conta 2 in più: `T13-atteso` gira solo con la variabile che la CI imposta, e `T30e` in locale è saltato perché manca il modello di embedding.
- Prova di mutazione: con il codice di prima e i test nuovi, **1222 PASS / 4 FAIL**; con i quattro difetti segnalati dal revisore reintrodotti, **1225 PASS / 4 FAIL**. In entrambi i casi falliscono esattamente i controlli nuovi.
- Test di `telefono.sh`: 35 passed. Pytest sul set del CI, in locale sul merge: 4340 passed / 2 skipped. In CI su `8c0203b9`: `unit-suite` verde.

## Revisioni e verifiche

- Revisore: #868, #869 (in memoria #873), #874, #875, #876 APPROVATO CON RISERVE; #877, #888-MERGE e #889 APPROVATO; #890 e #891 APPROVATO CON RISERVE sul diff completo, APPROVATO sul delta che chiude le riserve.
- Verifica esterna (agente nuovo) su `d403e5fc`: APPROVATO CON RISERVE, tre finding BASSE, tutti chiusi.
- Bot su `dc7ac79f`, `1207b3ef`, `cf544ad6`, `8c0203b9`: APPROVATO CON RISERVE, nessun finding ALTA o MEDIA. Il check `verifica-bot` è neutral perché la PR tocca la macchina del bot: il merge lo decide l'operatore.

## Cosa devi fare tu

1. **Confermare la regola delle firme** (handoff §0, punto 2): con la cronologia persa l'esito si riscrive dal DB con un testo che lo dice, mai si riesegue; con un backup più vecchio di un `clear`, vince il `clear`.
2. **Decidere sulle riserve ancora aperte** (handoff §7): sono tutte BASSE o cosmetiche e nessuna riesegue un'azione.
3. **Mergiare la PR #423** quando sei d'accordo e la CI è verde sull'ultimo commit.
4. **Sul Mac, dopo il merge**: `cd ~/Gas && git checkout main && git pull`, poi `source .venv/bin/activate` (senza questo `pip` e `python` non si trovano), poi `pip install -r requirements.txt`, poi `bash scripts/crm/installa.sh`, poi `python -m modules.crm scheda --forza`. Controlla che `ThrottleInterval` sia 60 nel plist installato.
5. **Nel `.env`, prima di `installa.sh`**: `GAS_CRM_TOKEN` (almeno 16 caratteri: senza, il CRM non parte) e `GAS_CRM_SCHEDA_PASSWORD` (almeno 16 caratteri, diversa da quella delle copie cifrate). Per generarne una: `python3 -c "import secrets; print(secrets.token_urlsafe(24))"`.

## Cosa NON ho fatto da solo

- Nessun merge, nessuna installazione, nessuna prova su Mac, Tailscale o iPhone (il Mac non è collegato a questa sessione).
- Residuo della voce 9: i test del bot #281 (V-1 e V-2) non sono ancora scritti.
- Voci 7 e 8 della coda (R7 e R2): richiedono decisioni tue o verifiche su pagine ufficiali.

# Ultimo report — 2026-11-30 — Notte: firme (voce 9), scheda clienti, merge di main

## Esito

Il lavoro della notte è pronto per la tua approvazione. **Non è mergiato e non è installato.**
Il dettaglio per il mattino è in `reports/report_notte.md`; i verdetti integrali dei revisori sono in `reports/handoff.md`, §4.

## Cosa ho fatto

1. **Voce 9 della coda: esito di una firma con la cronologia persa.** Il segno nel DB vale solo se l'esito è nella cronologia, o se c'è stato un `clear` voluto dopo il segno. Il recupero riscrive l'esito dal DB, mai riesegue l'azione. Commit `80f38c9c`, test T78v–T78x.
2. **Compressione della storia.** Il tag dell'esito resta intero nel riepilogo; tetto di 50 tag; ultimo `clear` per id; neutralizzazione del marcatore anche nei messaggi non-user e nei nomi delle chiamate a strumento. Commit `80f38c9c`, review #874–#877, test T78y, T78z, T78ab–T78ae.
3. **Scheda clienti offline (decisione 22): rinforzi.** Lock anche fra processi, a capo con le larghezze reali, password confrontata con tutte le fonti, debounce dall'ultimo cambio, precedenza del `.env`, `telefono.sh` e `installa.sh` che dicono la verità, `ThrottleInterval` a 60. Commit `80f38c9c`, review #868 e #869.
4. **Merge di `origin/main` nel ramo** (PR da #409 a #414, mani alla voce). Un solo conflitto, in un file di memoria, risolto tenendo entrambi i lati. Commit `af5e76a2`, review #888-MERGE APPROVATO.
5. **Memoria dei revisori.** Commit `203d0930` (review #869) e `00d7ea19` (review #877).
   Correzione dopo la verifica del bot su `cf544ad6`: `telefono.sh spegni` dava «OK: accesso spento» anche se, dopo `serve off`, il collegamento risultava ancora acceso. Ora avvisa e segnala lo spegnimento parziale (test dedicato, che fallisce sulla versione precedente).
6. **PR #423** dal ramo `claude/nifty-galileo-3k7kbm` verso `main`, con etichetta `verifica`. **Non mergiata.**

## Test sullo stato finale (dopo il merge)

- Kernel: **1226 PASS / 0 FAIL** nel job CI su `d403e5fc` (uscita verde). Nel mio test locale sullo stesso codice: 1224; la differenza di 2 non è spiegata, fa fede la CI.
- Pytest sul set del CI (CRM, hook, voce, web, handoff, gate, esiti, cassetta e altri): **4340 passed / 2 skipped**, uscita 0.

## Review

- #868 (parte CRM): APPROVATO CON RISERVE.
- #869 (intero diff, memoria #873): APPROVATO CON RISERVE.
- #874, #875, #876: APPROVATO CON RISERVE (riserve chiuse una alla volta, poi residui tracciati).
- #877: APPROVATO.
- #888-MERGE (merge di main): APPROVATO.
- Verifica esterna sulla PR #423 (agente nuovo): APPROVATO CON RISERVE. Tre finding BASSE: V-1 e V-3 corretti nel dossier, V-2 riserva da decidere. Commento integrale sulla PR.

## Cosa devi fare tu

1. **Decidere la regola delle firme** (handoff §0, punto 2): con cronologia persa l'esito si riscrive dal DB, mai riesecuzione; con backup più vecchio di un `clear` vince il `clear`. Confermi o cambi?
2. **Decidere sulle riserve R-875-2, R-876-2 e V-2** (handoff §0, punti 3, 4 e 10). V-2 (verifica esterna, BASSA): le firme già notificate prima di questo codice, con un `clear` fatto prima dell'aggiornamento, possono ricevere una notifica falsa «interruzione»; nessuna riesecuzione. Sono BASSE e non rieseguono mai nulla, ma possono far arrivare una notifica falsa: le accetti così, o vuoi un fix prima del merge?
3. **Mergiare la PR** quando sei d'accordo. Il bot di verifica può dare `neutral`: in quel caso il merge lo decidi tu.
4. **Dopo il merge, sul Mac** (handoff §0, punto 8): `git checkout main && git pull`, poi `pip install -r requirements.txt`, poi `bash scripts/crm/installa.sh`, poi `python -m modules.crm scheda --forza`. Controlla che `ThrottleInterval` sia 60 nel plist installato.
5. **Password della scheda** nel `.env`: `GAS_CRM_SCHEDA_PASSWORD`, almeno 16 caratteri, diversa da quella delle copie cifrate.

## Cosa NON ho fatto da solo

- Non ho mergiato e non ho installato nulla sul Mac.
- Non ho provato su Mac, Tailscale o iPhone: da questa sessione il Mac non è collegato.
- Residuo della voce 9: i test del bot #281 (V-1 e V-2) non sono ancora scritti.
- Voci 7 e 8 della coda (R7 e R2): richiedono decisioni tue o verifiche su pagine ufficiali.

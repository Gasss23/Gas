# Report del turno di notte — 2026-11-30 (notte del 29→30 novembre)

Lavoro fatto in autonomia, tutto su un solo ramo (`claude/nifty-galileo-3k7kbm`) e in una sola PR, **non mergiata**: la decisione di mergiare è tua. Il codice è revisionato (review #868, #869, #874, #875, #876, #877 e il merge #888-MERGE), con le suite verdi sullo stato finale. Non ho potuto provarlo sul Mac: da questa sessione il Mac non è collegato.

## Cosa decidi tu (in ordine di importanza)

1. **Regola delle firme (voce 9 della coda).** Il segno «esito già notificato» nel DB vale solo se la cronologia contiene l'esito, oppure se c'è stato un `clear` voluto dopo il segno. Se la cronologia è persa o ripristinata da un backup più vecchio, l'esito viene riscritto dal DB, **senza mai rieseguire l'azione**. Ho applicato la proposta della coda: con un backup più vecchio di un `clear`, vince il `clear`. Se non la vuoi, dimmelo e la cambio prima del merge.
2. **Riserve R-875-2 e R-876-2 (BASSE).** La prima: con più di 50 firme approvate senza clear, le più vecchie perdono il tag, e può arrivare una notifica falsa «interruzione». La seconda: un testo di operatore o di sottofondo con il tag esatto può spegnere la notifica dell'esito. Nessuna delle due riesegue un'azione. Le accetti così?
3. **Merge della PR.** Il bot può dare `neutral` perché la PR tocca la sua macchina: in quel caso il merge lo decidi tu.
4. **Password della scheda**: `GAS_CRM_SCHEDA_PASSWORD` nel `.env`, almeno 16 caratteri, diversa da quella delle copie cifrate. Il CRM la rifiuta altrimenti.

## Voce A — Scheda clienti da leggere offline (decisione 22): rinforzi

**Cosa ho fatto**
- **Lock anche tra processi.** Prima il lock valeva solo dentro un processo: il comando `scheda` e il server potevano scrivere insieme. Ora un file di lock (`.gas_memory_crm_scheda.lock`) impedisce le scritture simultanee.
- **A capo con la larghezza vera delle lettere.** Prima contavo i caratteri; ora uso la larghezza dei glifi di Helvetica, con margine per il grassetto.
- **Password confrontata con tutte le fonti.** La scheda rifiuta una password uguale a quella delle copie, qualunque sia la fonte da cui le copie la leggono.
- **Debounce corretto.** Ogni cambio di dati rimanda il rifacimento a due minuti dall'ultimo cambio. Avevo introdotto un errore (il rimando partiva dal primo cambio): la review #869 l'ha trovato, l'ho corretto, c'è un test che lo distingue.
- **Riprova e controllo giornaliero** non scavalcano un cambio già in attesa.
- **Precedenza del `.env`**: per la scheda vince il `.env`, anche se la shell ha una variabile diversa. Il kernel fa il contrario per le altre impostazioni. È una scelta, scritta nella guida.
- **Telefono e installer**: lo spegnimento non dice più «OK» se qualcosa resta acceso; dopo `serve off` rileggo lo stato; se la reinstallazione fallisce l'installer dice che il CRM è spento.
- **Servizio**: il riavvio dopo un crash è al massimo una volta al minuto (prima ogni 10 secondi).
- **Guida**: precedenza del `.env`, chi può raggiungere il Mac (ACL di Tailscale, Tailnet Lock), rotazione della password.

**Rischi**: il lock fra processi usa `flock`, affidabile su macOS ma non provato lì. Il `ThrottleInterval` a 60 si applica quando rilanci l'installer.

## Voce 9 della coda — Esito di una firma con la cronologia persa

**Cosa ho fatto**
- Tabella `storia_azzerata` nel database della memoria, append-only (nessuna modifica né cancellazione, come la tabella degli esiti). Ogni `clear` voluto della cronologia lascia una riga.
- `clear_history` scrive quella riga dopo aver svuotato la cronologia.
- `_esito_firma_in_storia` decide così: blocco nella cronologia → sì; segno **e** `clear` dopo il segno → sì; segno senza blocco e senza clear dopo → **no**, il recupero riscrive l'esito dal DB.
- Test T78v–T78x (cronologia persa senza riesecuzione; clear voluto dopo il segno; clear prima della firma).

**Residuo**: restano i test del bot #281 V-1 (rifiuto, firma non riconosciuta, hash non integro, DB degradato) e V-2 (lettura doppia del DB). Non li ho scritti.

## Dopo la revisione (correzioni della notte)

- **Compressione della storia** (review #873): il riepilogo teneva i primi 300 caratteri di ogni messaggio, e alla seconda compressione il tag poteva sparire. Ora il tag resta intero, con tetto di 50 (test T78y, T78ac).
- **Ultimo clear per id**, non per orario (test T78z).
- **Raccolta dei tag solo dai messaggi user**, e neutralizzazione del marcatore nel testo non-user e nei nomi delle chiamate a strumento (review #874–#877; test T78ab, T78ad, T78ae).
- **Spegnimento con rilettura illeggibile**: dice che non è spento del tutto (test dedicato).

## Merge di main

`origin/main` era avanti di 34 commit (PR da #409 a #414, mani alla voce). Ho fatto il merge nel ramo (`af5e76a2`): un solo conflitto, nel file di memoria, risolto tenendo entrambi i lati. La review del merge (#888-MERGE) è APPROVATO. Dopo il merge: kernel 1226 PASS / 0 FAIL nella CI (1224 nel mio test locale), pytest sul set del CI 4340 passed / 2 skipped.

## Riserve NON fatte stanotte (e perché)

- **Test V-1 e V-2 del bot #281** per la voce 9: il tempo della notte è finito qui; li faccio in una fetta a parte.
- **Log del server senza rotazione** (R-854-2): ridotto a un riavvio al minuto, ma il file non ruota ancora.
- **Esito della scheda visibile in dashboard** (R-864-7): serve una modifica dell'interfaccia.
- **Prova sul Mac** (bash 3.2, launchd veri): non possibile da questa sessione.
- **Voce della chat Voce** (`modello_della_parola` con nomi di file non semplici, PR #405): è codice di un'altra chat, non l'ho toccato.
- **Voci 7 e 8 della coda** (R7 e R2): richiedono decisioni tue o verifiche su pagine ufficiali.

## Dopo il merge (da fare tu, sul Mac)

1. `cd ~/Gas && git checkout main && git pull && source .venv/bin/activate && pip install -r requirements.txt`
2. `bash scripts/crm/installa.sh` (rimette il servizio con il riavvio a un minuto).
3. `python -m modules.crm scheda --forza` (rifà la scheda con il nuovo lock).
4. Controllo: il `ThrottleInterval` nel plist installato in `~/Library/LaunchAgents` deve essere 60.

## Note di processo

- Il lavoro è sul ramo della sessione `claude/nifty-galileo-3k7kbm`. La coda chiedeva un ramo `notte/…`: ho seguito le istruzioni di sistema.
- La review #869 ha creato da sola il commit di memoria `203d0930`, contro la sua istruzione di non committare: l'ho tenuto, è il protocollo del progetto.
- La regola di merge della coda («mai merge») è rispettata: non ho mergiato.

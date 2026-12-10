# Report del turno di notte — 2026-11-30 (notte del 29→30 novembre, ricontrollo del 30)

Lavoro fatto in autonomia su un solo ramo (`claude/nifty-galileo-3k7kbm`), nella **PR #423, non mergiata**: la decisione è tua. Parte del lavoro della notte l'ha fatta l'agente su un modello più piccolo; il 30 novembre, su tua richiesta, l'ho ricontrollato tutto con Opus (ultima sezione). Il Mac non è collegato a questa sessione: nulla è stato provato lì.

## Cosa decidi tu (in ordine di importanza)

1. **Regola delle firme (voce 9 della coda).** Il segno «esito già notificato» nel DB vale solo se la cronologia contiene l'esito, oppure se il segno esisteva già quando c'è stato un `clear` voluto. Se la cronologia è persa o ripristinata da un backup più vecchio, l'esito viene riscritto dal DB, con un testo che dice che era già stato notificato, **senza mai rieseguire l'azione**. Ho applicato la proposta della coda: con un backup più vecchio di un `clear`, vince il `clear`. Se non la vuoi, la cambio prima del merge.
2. **Riserve ancora aperte** (handoff §7): tutte BASSE o cosmetiche, nessuna riesegue un'azione. Le accetti per il merge?
3. **Merge della PR #423.** Il check del bot è `neutral` perché la PR tocca la sua macchina: il merge lo decidi tu.
4. **Nel `.env`, prima di `installa.sh`**: `GAS_CRM_TOKEN` (almeno 16 caratteri: senza, il CRM non parte) e `GAS_CRM_SCHEDA_PASSWORD` (almeno 16 caratteri, diversa da quella delle copie cifrate). Dal 3 dicembre il minimo di tutti e due è 12 caratteri (decisione 23).

## Voce A — Scheda clienti da leggere offline (decisione 22): rinforzi

- **Lock anche tra processi.** Prima valeva solo dentro un processo: il comando `scheda` e il server potevano scrivere insieme. Ora un file di lock accanto al database (`.gas_memory_crm_scheda.lock`) lo impedisce.
- **A capo con la larghezza vera delle lettere.** Prima contavo i caratteri; ora uso le larghezze di Helvetica, con un margine per il grassetto.
- **Password confrontata con tutte le fonti** da cui le copie cifrate la leggono.
- **Debounce.** Ogni cambio di dati rimanda il rifacimento a due minuti dall'ultimo cambio. Avevo introdotto un errore (il rimando partiva dal primo cambio): l'ha trovato la review #868, l'ho corretto e c'è un test che lo distingue.
- **Riprova e controllo giornaliero** non scavalcano un cambio già in attesa.
- **Precedenza del `.env`**: per la scheda vince il `.env`, anche se la shell ha una variabile diversa. È una scelta, scritta nella guida.
- **Telefono e installer.** `telefono.sh spegni` non dice «OK» se qualcosa resta acceso: rilegge lo stato dopo `serve off` e, se non si legge o il collegamento c'è ancora, dichiara lo spegnimento parziale (la seconda parte è una correzione chiesta dal bot, commit `94206b1f`). Se la reinstallazione fallisce, `installa.sh` dice che il CRM è spento.
- **Servizio**: dopo un crash si riavvia al massimo una volta al minuto (prima ogni 10 secondi).

Rischi: il lock fra processi usa `flock`, affidabile su macOS ma non provato lì. Il `ThrottleInterval` a 60 si applica quando rilanci l'installer.

## Voce 9 della coda — Esito di una firma con la cronologia persa

- **Due tabelle nuove**, solo inserimenti come quella degli esiti: `storia_azzerata`, una riga per ogni `clear` voluto, ed `esiti_coperti_da_clear`, gli esiti già segnati in quel momento. Le scrive `clear_history`, nella stessa transazione.
- **La regola.** Blocco nella cronologia → l'esito c'è. Segno nel DB **e** coperto da un `clear` → c'è (cronologia azzerata apposta). Segno senza blocco e non coperto → **no**: il recupero riscrive l'esito dal DB.
- **Compressione della storia** (review #869, correzioni #874–#877): i tag di esito restano nel riepilogo solo da una lista filtrata, con un tetto di 50 e solo dai messaggi user; un tag citato da un output di tool o nel nome di una chiamata a strumento viene neutralizzato.
- **Residuo**: restano i test del bot #281 V-1 (rifiuto, firma non riconosciuta, hash non integro, DB degradato) e V-2 (lettura doppia del DB).

## Merge di main

`origin/main` era avanti di 34 commit (PR da #409 a #414, mani alla voce). Ho fatto il merge nel ramo (`af5e76a2`): un solo conflitto, nel file di memoria del revisore, risolto tenendo entrambi i lati. Review del merge #888-MERGE: APPROVATO.

## Ricontrollo con Opus (30 novembre)

Ho riletto tutto il diff della PR e i report. Corretto nel codice (commit `1498c471`, review #890 e #891: APPROVATO CON RISERVE sul diff completo, APPROVATO sul delta che chiude le riserve):
- **Testo falso nel recupero.** Con la cronologia persa, il recupero diceva «l'esito non era entrato in storia (interruzione o errore interno)» anche quando era già stato notificato. Ora dice la causa vera. Così i casi segnalati dalle verifiche (oltre 50 firme senza `clear`, `clear` fatti prima di questo codice) danno al più una notifica doppia, ma vera.
- **Orologio.** Prima la copertura di un `clear` si decideva confrontando gli orari: un `clear` scritto con l'orologio avanti copriva anche le firme venute dopo. Ora si registrano gli esiti segnati al momento del `clear`, e l'orologio non conta.
- **Tetto dei tag.** Valeva solo dalla seconda compressione; ora vale già alla prima. I test T78ab e T78ac mettono il tag dove lo mette davvero il kernel.
- **Ritocchi chiesti dal revisore #890**: il testo nomina anche «azzerata» (i `clear` fatti prima di questo codice); i tag annidati si tolgono ripetendo finché il testo non cambia; due test in più (doppio `clear`, copertura illeggibile).
- **Prova**: con il codice di prima, o con i difetti segnalati reintrodotti, falliscono esattamente i controlli nuovi; con il codice nuovo passano tutti (kernel 1229 PASS / 0 FAIL).

Corretto nei report: `diff_sessione.md` citava file che non sono nel diff; il difetto del debounce era attribuito alla review sbagliata; la differenza fra 1224 e 1226 test kernel ora è spiegata (due test che girano solo nella CI).

## Riserve NON fatte (e perché)

- **Testo con il tag esatto** (R-876-2, e V-1 del bot sui riepiloghi scritti prima di questa PR): può spegnere una notifica, mai rieseguire. Esistevano prima; il fix vero richiede un marcatore strutturale nei messaggi.
- **Lock della scheda senza limite di tempo** (V-2 del bot, R-868-3): `scheda --forza` aspetta quanto il server se iCloud è bloccato.
- **Test V-1 e V-2 del bot #281** per la voce 9: da fare in una fetta a parte.
- **Log del server senza rotazione** (R-854-2) ed **esito della scheda in dashboard** (R-864-7).
- **Voci 7 e 8 della coda** (R7 e R2): richiedono decisioni tue o verifiche su pagine ufficiali.

## Dopo il merge (da fare tu, sul Mac)

1. `cd ~/Gas && git checkout main && git pull && source .venv/bin/activate && pip install -r requirements.txt`
2. `bash scripts/crm/installa.sh` (rimette il servizio con il riavvio a un minuto).
3. `python -m modules.crm scheda --forza` (rifà la scheda con il nuovo lock).
4. Controllo: il `ThrottleInterval` nel plist installato in `~/Library/LaunchAgents` deve essere 60.

## Note di processo

- Il lavoro è sul ramo della sessione `claude/nifty-galileo-3k7kbm`; la coda chiedeva un ramo `notte/…`: ho seguito le istruzioni di sistema.
- La review #869 ha creato da sola il commit di memoria `203d0930`, contro la sua istruzione di non committare: l'ho tenuto, è il protocollo del progetto.
- La regola della coda «mai merge» è rispettata.

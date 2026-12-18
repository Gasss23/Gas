# Ultimo report — 2026-12-17 — CRM: deal forex sbagliato tolto dal CRM del Mac; main 57bb9871, 3004caf0, 3cd44faf, 1ec9cf8e e 6fe062ed uniti nella #493

## DECISIONI UMANE RICHIESTE

1. Merge della PR #493 (report, stato e memoria del revisore; nessun codice nuovo rispetto a main): col merge autonomo esteso (#492) la mergia l'agente se il bot resta con sole riserve basse o cosmetiche, CI verde, nessun conflitto e token non admin. Il primo tentativo su 7024151b è stato bloccato dai permessi della sessione (poi concessi dall'operatore) e poi da GitHub (ramo indietro rispetto a main); su 0296d288 di nuovo indietro, per la #495; su c25db95e in conflitto, per la #488, e su dedc796e per la #497 (bot: V-1 MEDIA tutte e due le volte).
2. Sul Mac: `git pull` in `~/Gas` e riavvio di server voce, ascolto e bot Telegram (il Mac è fermo a d1297918; da allora main ha cambiato `gas.py`, memoria, bot Telegram anche con #495 e #497, compito in sottofondo con la #488, server voce con la #496, cancello e backup cifrato). Comandi in «Da fare sul Mac» dello stato.
3. Quando ci sono: le cifre del deal CPA e di quello misto rebate + CPA, all'agente in chat.

## Esito

1. **Deal forex sbagliato tolto**: FATTA e VERIFICATA. Comando una tantum preparato dall'agente (transazione e diario del CRM), provato prima su un database di prova poi cancellato; toglie solo quel deal, solo se spento e mai usato da un cliente. Verificato il 17-12 con `deal-elenco` incollato dall'operatore in chat: restano solo i 2 deal rebate (oro e forex). Chiude la V-1 BASSA del bot sulla #493 (prova mancante).
2. **Merge di main 57bb9871 nel ramo** (la #493 era in conflitto dopo #487 e #489): FATTA, commit f98068e7. Conflitti solo nei log di sessione, tenuti dal ramo (regola 3 di `reports/lavoro_parallelo.md`). Review #1004-MERGE-CRM: APPROVATO CON RISERVE, tre BASSE (R-1004-1/2/3), tutte portate nello stato in questo commit. Test sull'albero unito: telegram_voce + CRM 368 passed, kernel 1396 PASS / 0 FAIL.
2bis. **Merge di main 3004caf0** (#492, solo documenti): FATTA, aceb20cd, senza review (nessun file del perimetro). Il ruleset `main-lock` vuole il ramo aggiornato (`strict=true`): il merge su 7024151b era stato rifiutato. Bot su 7024151b: APPROVATO CON RISERVE, due COSMETICHE: V-1 (sottotitolo delle date) chiusa qui, V-2 (stato oltre le 100 righe) per la prossima pulizia.
2ter. **Merge di main 3cd44faf** (#495, firme a voce): FATTA, 53c8d429, review #1005-MERGE-CRM APPROVATO CON RISERVE, due BASSE: R-1005-1 (riserve del primo giro sulla #495 non nello stato, ora nella riga #489; le lavora la #497) e R-1005-2 (verdetto del bot su 0296d288 nello stato e §0 dell'handoff allineato alla regola estesa). Test voce + CRM sull'albero unito: 388 passed.
2quater. **Merge di main 1ec9cf8e** (#488 compito in sottofondo, #496 token di sessione del server voce): FATTA, 6fa44344, review #1008-MERGE-CRM APPROVATO CON RISERVE, una BASSA (R-1008-1: cosmetiche dei giri prima dell'head finale di #488 e #496 non nello stato, ora riportate). Chiude la V-1 MEDIA (conflitto) e la V-2 BASSA (#488 tra le aperte) del bot su c25db95e. Test sull'albero unito: sottofondo, server voce, voce Telegram e CRM 888 passed; kernel 1400 PASS, 0 FAIL. Un IP d'esempio nella review #1005 sostituito con «<IP-redatto>» per il gate IP.
2quinquies. **Merge di main 6fe062ed** (#497, firme a voce): FATTA, 87c2cb22, review #1010-MERGE-CRM APPROVATO CON RISERVE (R-1010-1/2/4 BASSE, R-1010-3 COSMETICA, tutte nello stato). Chiude la V-1 MEDIA e la V-2 BASSA del bot su dedc796e; la sua V-3 (SHA ee90aa80, che è un albero) è corretta in 6b1d6131. Test voce + CRM 404 passed; il revisore ha rilanciato il kernel: 1400/0.
3. **Stato del progetto**: FATTA. #483, #485, #486, #487 e #489 tra le mergiate, «PR aperte» rifatta dall'API, verdetti finali del bot sulle PR arrivate con main; dalla review #1004: limiti della #483, riserve della #472 chiuse dalla #483, secondo passaggio di M1 e seconda verifica esterna della #489, R-991BOT-1 segnata chiusa dalla #485, pull del Mac tra le cose da fare.
4. **Note del bot sulla #493 (su 667689d2)**: V-1 BASSA chiusa (punto 1); V-2 COSMETICA falsa: la regola «Fatti sul Mac dell'operatore» sta in CLAUDE.md riga 29, dentro il §3, quindi la citazione «CLAUDE.md §3» è giusta (lo conferma il revisore #1004); V-3 COSMETICA chiusa (riga «Ultimo aggiornamento» dello stato).
5. **Comando «togli deal» nel CRM**: SALTATA — scelta dell'operatore («non c'è bisogno»).
6. **Deal CPA e deal misto rebate + CPA**: DEFERITA — in trattativa.

## Anomalie

- Nel container nuovo mancavano le dipendenze dei test (`openai`): installate con `pip install -r requirements.txt -r requirements-dev.txt`, poi tutto verde.
- La #493 e la #495 riscrivono la stessa riga #489 dello stato: chi mergia per secondo avrà un conflitto (avviso del revisore #1004).

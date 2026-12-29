# Ultimo report — 2026-12-26/29 — «resa dei testi» del CRM (#563), prova dell'invio sul Mac, condizioni dell'invio (chat CRM)

## DECISIONI UMANE RICHIESTE

1. **Merge della PR #568** (solo documenti: decisione 46 e stato): la chat CRM la mergia da sola se bot e CI sono verdi con al massimo note BASSE (CLAUDE.md §10).
2. **Permesso Accessibilità** a «Claude» sul Mac: il pannello l'ha aperto la chat CRM il 29-12, l'interruttore lo attiva l'operatore; poi uno sguardo a WhatsApp sul Mac (testo di prova una volta sola).
3. **Accendere l'invio automatico** (`GAS_CRM_WHATSAPP_AUTO=1`) dopo il permesso, con una prova vera solo al numero dell'operatore: le condizioni (1)-(3) ci sono (decisioni 42 e 46).
4. **`--attendi`** sì o no e **idea 2** (lista preparata da sola con avviso su Telegram) sì o no: rispiegate il 29-12 col parere della chat CRM.
5. **Confronto alla pari dei testi** (decisione 45): quali testi (proposta: testo 3 contro testo 1, metà e metà, al primo messaggio).
6. Dati per il CRM e cifre CPA di Equiti e TMGM: l'operatore li manda quando li ha («ok quando ce le ho ti avviso»).

## Esito

- **29-12**: controllo dell'esperto sulla frase del testo 3 e backup di WhatsApp sull'iPhone fatti, detti dall'operatore («gia fatto, segnala come fatto»): decisione 46 e condizioni (2)-(3) dell'invio segnate FATTE nello stato. Pannello Accessibilità aperto sul Mac dalla chat CRM (l'app è «Claude», controllato dalla catena dei processi). #565 di M1 e #566 in «Su main»; bot sulla #566 su 3ee16998: V-1 BASSA corretta, due COSMETICHE sull'handoff come note; «Fatti sul Mac» di nuovo in ordine (V-2 del bot sulla #565): `FATTA`.
- **#558 mergiata** (8d0f7764) col «mergia se verde» dell'operatore (27-12): `unit-suite` e `handoff-check` success, `verifica-bot` neutral (tocca CLAUDE.md), nessun conflitto, token non admin. Prima del merge main era cambiato tre volte (#542 e #555, #544, #556 di altre chat): tre merge di main nel ramo, conflitti solo nei report, review di merge #1104-#1106-CRM: `FATTA`.
- **Resa dei testi** (decisione 44, idea accettata dall'operatore il 26-12: «ci può stare»): nuovo modulo `modules/crm/resa.py` e comando `python -m modules.crm testi-resa`. Per ogni testo: messaggi segnati come inviati (anche quelli aperti dalla scheda o con esito incerto dell'invio automatico), sì, no, silenzi e in attesa; con almeno 10 esiti la percentuale di sì su risposte e silenzi con «N sì su M», «ancora molto incerta» sotto 30. Avviso nell'uscita: i testi vanno a gruppi diversi di clienti, quindi le percentuali non dicono quale testo è migliore. I testi senza modello (riscritti o corretti, o nati prima della colonna) vanno in una riga a parte. Nell'uscita solo nomi dei testi e conteggi, nessun dato di cliente. Sola lettura, zero token: `FATTA`.
- **Note del bot sulla #558 su cbe3b873** (pullrequestreview-6518678143): V-1 BASSA (prossimo passo 8 dello stato diceva «accettazione del rischio non ancora data»): corretta; V-2 COSMETICA (date ferme al 26-12): corretta: `FATTA`.
- **Mac**: nessun pull (la #558 è solo documenti; la resa arriva sul Mac dopo il merge di questa PR). Il Mac è a f02bf36f (pull di un'altra chat il 27-12 alle 00:32 UTC): `FATTA` (solo lettura del reflog).

- **Bot e verifica esterna sulla #563 su 023abe3d** (bot NON approvata, pullrequestreview-6518747980; verifica APPROVATO CON RISERVE, https://github.com/Gasss23/Gas/pull/563#issuecomment-8110122537): V-1 MEDIA di entrambi (i testi vanno a gruppi diversi per costruzione: il livello, e quindi il testo, dipende dai «no» e dai silenzi recenti): avviso nell'uscita, nei nomi dei testi, nella guida e nella decisione 44; V-2 BASSA del bot (percentuale secca a 10 esiti): «N sì su M» e «ancora molto incerta» sotto 30 esiti; V-2 BASSA della verifica (messaggi segnati inviati ma forse non partiti): «segnati come inviati» coi due casi; V-3 COSMETICA (superati sempre zero): detto nella docstring; V-4 COSMETICA (modello NULL): etichetta che nomina anche le proposte nate prima della colonna; V-5 COSMETICA (numero #563 nello stato): messo. Frasi «quale testo fa dire sì più spesso» tolte da guida, aiuto del comando e test (R-1107CRM-1). Review #1107-CRM e #1108-CRM: `FATTA`.

- **Secondo giro su 66fce0ae** (bot APPROVATA con riserve, pullrequestreview-6518853007; verifica esterna APPROVATO CON RISERVE, https://github.com/Gasss23/Gas/pull/563#issuecomment-8110659088; nessuna ALTA o MEDIA): V-1 BASSA («sono partiti» in guida e decisione 44): corretta; COSMETICHE («1 superati», «30 punti» esagerato vicino ai 29 esiti, «7 test», R-1108CRM-1 non citata, mutanti vivi) tracciate nello stato: `FATTA`.

- **Main (db9f6b12, con #560 e #559) unito nel ramo il 28-12**: conflitti solo nei report (regola 3), codice di main invariato; review di merge #1109-CRM APPROVATO CON RISERVE (R-1109CRM-1/2 BASSE e R-1109CRM-3 COSMETICA, solo stato: Mac a db9f6b12 con la gabbia installata da M1, #564 e #565 tra le aperte, #561/#562 non più in bozza, riga #558 superata): corrette nel fine-task: `FATTA`.
- **Prova dell'invio sul Mac** (28-12, «vai manda prova»): `invio-prova` a invio spento due volte sul numero dell'operatore e una su un numero finto: WhatsApp aperto col testo, Invio non premuto, nessun messaggio partito; permesso Accessibilità mancante: `FATTA`.
- **Decisione 45** (confronto alla pari dei testi: sì) scritta in `reports/crm/decisioni.md`: `FATTA`.

- **PR #566** (solo documenti, 28-12): stato, bacheca e questo report dopo il merge della #563. Bot su 40f47b3b (pullrequestreview-6537158340, APPROVATA con riserve): V-1 BASSA (frase superata rimasta nella riga della #563), V-2 BASSA (V-2 del bot sulla #563 attribuita a R-1103CRM-1) e V-3 COSMETICA (voce troppo lunga) corrette, voce completa in `reports/stato_storico.md`. Bot su 324bae8a (pullrequestreview-6537280835, APPROVATA con riserve): V-1 BASSA (citare il giro del bot su 5809714f) e V-2 COSMETICA (la voce archiviata non è identica: titolo e frase superata) corrette; main con la #565 di M1 unito nel ramo senza conflitti: `FATTA`.
- **Dopo il merge della #563** (28-12): pull del Mac a 34125964 e riavvio del CRM (chat CRM, regola 6); `testi-resa` gira sul Mac. Bot su cb6366de: V-1 BASSA (riga dello stato superata) corretta, V-2 BASSA (`_store()` crea un DB vuoto con un percorso sbagliato, come tutti i comandi di lettura) tracciata nello stato: `FATTA`.

## Test

- CRM: 330 passati (321 → 330, 9 sulla resa).
- Kernel e altre suite: nessun file toccato; li rifà la CI.

## Review

- #1101-CRM, #1102-CRM, #1103-CRM APPROVATO CON RISERVE (verdetti integrali nell'handoff). Corrette R-1101CRM-1/2/3 BASSE, R-1102CRM-1 BASSA e gran parte delle COSMETICHE. Resta R-1103CRM-1 COSMETICA: mutanti vivi sull'ordine delle righe e sul nome del testo 2; `NOMI_TESTI` segue da solo una versione nuova dei testi; se la lettura fallisce a DB aperto esce «Nessun messaggio inviato», come negli altri comandi di lettura.
- Il diff della resa portato sulla base nuova è identico byte per byte a quello revisionato in #1103-CRM (stesso sha256 del diff staged): i file toccati non sono cambiati su main.
- #1107-CRM e #1108-CRM sulle correzioni dopo bot e verifica esterna: verdetti integrali nell'handoff. Resta R-1108CRM-1 COSMETICA (mutanti vivi su soglia, gruppi nei nomi e «da decidere»; avvisi estranei di `Regole.da_env()` nel log; caso raro «non partito ma ripristino fallito»).

## Limiti dichiarati

- V-1 BASSA della #557 (prima riga dello script di Invio fuori dal blocco degli errori «sicuri») resta aperta: direzione sicura, da correggere alla prossima fetta sull'invio.

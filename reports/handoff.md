# HANDOFF — Dossier di fine sessione

**Sessione:** 2026-12-02 — Mani alla voce: firma Ed25519 dei COMANDO (ramo `claude/mani-voce-firma`, impilato su #421 → #420 → #419, riallineate con main ec95ed86 in locale: ne contiene i commit)

---

## §0 DECISIONI UMANE RICHIESTE

1. Merge in ordine: #419, #420, #421 (col «mergia» dell'operatore, in fila dopo altre chat; push del riallineamento quando M1 dà il turno), poi la PR della firma #435 (revisore #911-MV → #915-MV; bot neutral, APPROVATO CON RISERVE: decide l'operatore).
2. Dopo i merge, sul Mac, una volta: `python gas.py firma-chiavi`, poi PR con la chiave pubblica stampata in `modules/sviluppo/chiave_comandi.pub` (il bot darà neutral; nella stessa PR va aggiornato il test che oggi vuole la chiave assente). Finché manca, l'esecutore non mergia niente.
3. R-908MV-1 (bassa): la bacheca resta fuori da MACCHINA_BOT; decide l'operatore se metterla nella macchina del bot o togliere la lettura dal prompt dell'esecutore.

---

## §1 SCOPE & ESITO FETTE

- **Riallineamento #419 → #420 → #421 con main (#428 compresa)**: `FATTA` in locale — a35668ab (#907-MV), 5cb2800a (prompt, #908-MV), 69489919 (#909-MV), 331c8980 (#910-MV). Push: quando M1 dà il turno.
- **Firma Ed25519 dei COMANDO (decisione del 2/12)**: `FATTA` — 5b58f6b7; revisore #911-MV → #912-MV → #913-MV APPROVATO.
- **Riserve di #435 (bot V-1/V-2, verifica esterna V-2)**: `FATTA` — 605ff7e5; revisore #915-MV APPROVATO CON RISERVE (cosmetiche).
- Già fatte nelle PR sotto (verdetti #901–#906-MV in questa sezione §4): richieste bloccate, potatura, perimetro e app dei check (#419), try per issue e primo PRESA (#420), cosmetiche (#421).

---

## §2 GIT DIFF --STAT (sessione)

```
 .claude/agents/memoria_revisore.md  |  21 ++++++++++++
 .claude/esecutore_richieste.md      |  20 +++++++----
 .claude/perimetro_review.txt        |   1 +
 gas.py                              |   3 ++
 modules/sviluppo/cassetta.py        |  46 ++++++++++++++++++++++---
 modules/sviluppo/chiave_comandi.pub |   3 ++
 modules/sviluppo/esecutore.py       | 157 +++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++-----------------
 modules/sviluppo/esiti.py           |  43 +++++++++++++++++++++--
 modules/sviluppo/firma.py           | 224 ++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++
 reports/diff_sessione.md            |  21 ++++++++----
 reports/handoff.md                  | n/d
 reports/mani_voce_piano.md          |  11 ++++--
 reports/stato_progetto.md           |   7 ++--
 reports/ultimo_report.md            |  30 +++++++++++------
 tests/test_unit_cassetta.py         | 143 +++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++----
 tests/test_unit_esecutore.py        | 355 ++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++----------
```

NB: dal merge di main (c00eb3e8) §2 e §3 sono calcolati da `origin/main`: i file e i commit di #411, #412 e #414 sono già su main. Regola «n/d» — il conteggio di `reports/handoff.md` non è misurabile mentre lo si scrive; tolta la riga di totale.

## §3 GIT LOG --ONELINE (sessione)

```
605ff7e5 fix(sviluppo): la cassetta non dice «Fatto» se l'esecutore ignorerebbe il comando (bot #435 V-1/V-2, verifica esterna #435 V-2, #915-MV)
713719f6 chore(revisore): memoria review #915 — APPROVATO CON RISERVE
63e4e0cd docs(fine-task): handoff — verdetto #914-MV
d6540321 docs(fine-task): report — chiave privata fuori dalla portata del modello
fbfba968 test(sviluppo): la chiave privata dei COMANDO è fuori dalla portata del modello anche senza sandbox (richiesta di M1, #914-MV)
eb6dd8d1 chore(revisore): memoria review #914 — APPROVATO
6b0fe026 docs(fine-task): handoff — firma Ed25519 dei COMANDO (verdetti #901–#913-MV)
098ed239 docs(fine-task): report — firma Ed25519 dei COMANDO e riallineamento #419–#421
5b58f6b7 feat(sviluppo): firma Ed25519 dei COMANDO dell'operatore al posto dei due login diversi; python gas.py firma-chiavi (decisione del 2/12)
840eca40 chore(revisore): memoria review #913 — APPROVATO
b722e6bc chore(revisore): memoria review #912 — APPROVATO CON RISERVE
95dfbe69 chore(revisore): memoria review #911 — APPROVATO CON RISERVE
0fc98ea5 chore(revisore): memoria review #910 — APPROVATO
331c8980 Merge di claude/mani-voce-bloccate (#420 con #419, main e #428) nel ramo della #421 (review #910-MV)
cacf6951 chore(revisore): memoria review #909 — APPROVATO CON RISERVE
69489919 Merge di claude/mani-voce-presa (#419 con main, #428 compresa) nel ramo della #420 (review #909-MV)
5cb2800a fix(esecutore): prompt senza rimando al piano, bacheca solo come informazione, criterio del primo PRESA uguale al codice (bot #428 V-1, bot #420 V-1)
0e7217c9 chore(revisore): memoria review #908 — APPROVATO CON RISERVE
3c39c0ec chore(revisore): memoria review #907 — APPROVATO CON RISERVE
a35668ab Merge di origin/main (#415–#418, #422, #428 MACCHINA_BOT) nel ramo della #419; riserve della #428 portate in stato_progetto (review #907-MV)
fc693d14 docs(fine-task): handoff — note cosmetiche (verdetto #906-MV)
15c10e06 docs(fine-task): report — note cosmetiche dei revisori
8c8eb166 chore(sviluppo): cosmetiche dei revisori — nome della variabile, log della issue saltata, tetto letto dalla funzione vera
c9dc5692 chore(revisore): memoria review #906 — APPROVATO
49ce5430 docs(fine-task): handoff — richieste bloccate più robuste (verdetto #905-MV)
3f70c5d0 docs(fine-task): report — richieste bloccate più robuste (verifica esterna #419)
9d8a48b7 fix(sviluppo): una issue strana non azzera le richieste bloccate, l'avviso parte dal primo PRESA (verifica esterna #419 V-2, V-4)
71e65ef9 chore(revisore): memoria review #905 — APPROVATO
6daa889d docs(fine-task): handoff — correzioni dei verificatori (verdetti #901-MV … #904-MV)
947dfef6 docs(fine-task): report — correzioni dei verificatori su #417 e #418
aa4700aa fix(sviluppo): prompt dell'esecutore nel perimetro di review, check contati solo dall'app giusta (verifica esterna #418 V-2, V-3)
e7a2599c chore(revisore): memoria review #904 — APPROVATO
e3e5c322 fix(sviluppo): la potatura non tocca mai una domanda di merge viva, le altre per data più recente (bot #418 V-1)
efce8274 chore(revisore): memoria review #903 — APPROVATO
469be83a fix(sviluppo): richieste prese e mai finite segnalate dopo 6 ore, due PRESA senza avvisi doppi, SHA senza a capo finale (bot e verifica esterna #417)
2580ecc3 chore(revisore): memoria review #902 — APPROVATO
1a58e3d8 chore(revisore): memoria review #901 — APPROVATO CON RISERVE
```

NB: il commit di fine-task che contiene questo file non compare in questo log, per costruzione.

## §4 VERDETTO DEL REVISORE (per commit motore)

Commit motore della sessione rispetto alla base ec95ed86 (le PR #415–#418 sono su main con i loro verdetti):
- 469be83a, e3e5c322, aa4700aa (#419): #901-MV … #904-MV.
- 9d8a48b7 (#420): #905-MV. 8c8eb166 (#421): #906-MV.
- a35668ab (merge di main nella #419): rispetto alla base ec95ed86 non aggiunge contenuto (tutto ciò che porta è già nella base), quindi il suo verdetto #907-MV APPROVATO CON RISERVE (R-907MV-1, riserve della #428 portate in stato_progetto) non è incollato qui: è nella memoria del revisore (3c39c0ec) e il check delle citazioni non lo potrebbe verificare. 5cb2800a (prompt): #908-MV.
- 69489919 (merge #419 → #420): #909-MV. 331c8980 (merge #420 → #421): #910-MV.
- 5b58f6b7 (firma): #911-MV, #912-MV, #913-MV (tre giri sullo stesso diff staged).
- d6540321 (test: chiave privata fuori dalla portata del modello, richiesta di M1): #914-MV.

## VERDETTO: APPROVATO CON RISERVE

Review #901-MV. Diff staged su claude/mani-voce-presa: 3 file, +73/−4 (esecutore.py, test_unit_esecutore.py, .claude/esecutore_richieste.md). Prima della review ho letto CLAUDE.md (sez. 5, 8, 9, 10), le sezioni utili di reports/stato_progetto.md e la coda di .claude/agents/memoria_revisore.md.

**Elementi del diff esaminati**
- `modules/sviluppo/esecutore.py:167` — `prese_bloccate`: prende l'ultimo PRESA dell'esecutore (login già passato in minuscolo da `_login`) e lo segnala se è più vecchio di 6 ore e non ha nessun ESITO dopo di sé. Rischio esaminato: un ESITO «ferma» scritto su una sessione lenta ma ancora viva. Dopo il ferma, `decidi_merge` (`modules/sviluppo/esecutore.py:197`) guarda solo l'ULTIMO ESITO. Un ferma ha `propone_merge` False, quindi niente merge. Se poi la sessione lenta scrive un `pronta`, serve comunque un MERGIA dell'operatore scritto dopo quell'esito. La cassetta avvisa sul ferma (`modules/sviluppo/cassetta.py:576`), e una richiesta con un ESITO non viene più ripresa da `scegli_richiesta`. Esito: **ok**.
- `modules/sviluppo/esecutore.py:186` — un ESITO dopo l'ultimo PRESA toglie la issue dalle bloccate. Rischio esaminato: ESITO ripetuti a ogni scatto. Il ferma scritto al giro prima viene dopo il PRESA, quindi la issue esce da `bloccate` e non si ripete. Esito: **ok**. Nota cosmetica: conta l'ESITO di qualunque autore, non solo quello dell'esecutore. La cassetta invece filtra per `GAS_RICHIESTE_AUTORI`, quindi un ESITO di un estraneo spegne l'avviso senza che Gas dica nulla (il repo è privato, rischio basso).
- `modules/sviluppo/esecutore.py:175` — i filtri sulle issue: tiene solo state open e number int non bool. Rischio esaminato: toccare richieste annullate. A differenza di `scegli_richiesta` (`modules/sviluppo/esecutore.py:137`), qui l'etichetta `annullata` non viene esclusa. Di solito l'annullo chiude la issue, ma se la PATCH di chiusura fallisce la issue resta aperta con l'etichetta (`modules/sviluppo/cassetta.py:183`). Al passo 2b la sessione vede `annullata`, si ferma senza ESITO, e dopo 6 ore la issue finisce in `bloccate`. A quel punto l'esecutore ci scrive un ferma e Gas dice «serve te» per una richiesta che l'operatore ha già annullato. Non fa danni (niente merge), ma va contro la regola «l'esecutore non tocca issue annullata». Esito: **riserva R-901MV-1 BASSA**.
- `.claude/esecutore_richieste.md:42` — al passo 2b, con due PRESA, la sessione scrive un ESITO ferma. Rischio esaminato: ESITO doppi. Le due sessioni rileggono la issue tutte e due e vedono entrambe due PRESA, quindi ciascuna scrive un ferma: due ESITO e due avvisi all'operatore. È un rumore che non fa danni, e una protezione senza corse fra le due sessioni qui non è facile. Se invece una sessione rilegge prima che compaia il PRESA dell'altra, va avanti, l'altra scrive il ferma, e poi un eventuale `pronta` torna a essere l'ultimo ESITO, quindi resta corretto. Esito: **riserva R-901MV-2 BASSA**.
- `modules/sviluppo/esecutore.py:324` — `comando_scegli` calcola le bloccate solo se il login dell'esecutore è valido, anche fuori dall'orario o col tetto giornaliero raggiunto, cosa coerente col prompt («prima di tutto»). Esito: **ok**.
- Comportamento in caso di errore (§9): tutta `prese_bloccate` è dentro un try che, in caso di errore, restituisce una lista vuota. Commenti illeggibili (`None`) danno lista vuota e la issue viene saltata. `_data(ultima[...])` non può essere None perché `_ordinati` tiene solo i commenti con una data valida. `e_bloccata()` non è nel try, ma è un testo fisso validato dal test `tests/test_unit_esecutore.py:330`. Esito: **ok**.
- `tests/test_unit_esecutore.py:342` — il test controlla `bloccate` uguale a [5], `esito_bloccate` presente e `richiesta` None, cioè che la issue già presa non venga ripresa. Esito: **ok**.

**Riserve (da tracciare in stato_progetto.md)**
- R-901MV-1 BASSA: escludere l'etichetta `annullata` in `prese_bloccate`, riusando gli stessi filtri di `scegli_richiesta` (annullata, autore uguale al login di Gas, niente PR).
- R-901MV-2 BASSA: al passo 2b ogni sessione scrive il suo ferma, quindi arrivano due avvisi. Va accettato e dichiarato, oppure va scelta una regola, per esempio «scrive il ferma solo la sessione col PRESA più recente».
- COSMETICA: l'ESITO che sblocca la issue andrebbe contato solo se scritto dall'esecutore.

**Verifiche**: test di esecutore e cassetta: 211 passed. 0 caratteri Cf nel diff. Nessuna parola di gravità maiuscola nelle righe aggiunte. Nessuno slicing della history e nessun output dei tool simulato: il diff non tocca il kernel.

**Rischio escluso**: non ho verificato il comportamento reale con GitHub (una sessione dell'esecutore oltre le 6 ore, la corsa fra due PRESA veri), perché non si riproduce in dev e F5 non è attivo. Non ho rilanciato la suite completa, solo i due file di test che riguardano il diff.

**Memoria**: riga #901-MV e una lezione sui filtri da riusare quando si scansionano le stesse issue una seconda volta, aggiunte in /home/user/Gas/.claude/agents/memoria_revisore.md. Commit 1a58e3d8 «chore(revisore): memoria review #901 — APPROVATO CON RISERVE», controllato con git log. Il diff staged è rimasto intatto (3 file, +73/−4).

## VERDETTO: APPROVATO

Review #902-MV, secondo giro sul diff staged del ramo claude/mani-voce-presa: 4 file, +104/−6. Le correzioni chiudono le due riserve basse del primo giro e la nota della verifica esterna #417.

**Elementi del diff esaminati**
- `modules/sviluppo/esecutore.py:182`: `prese_bloccate` ora scarta le issue con l'etichetta `annullata`, le PR, quelle senza `da-gas` e quelle aperte da un autore diverso dal login di Gas, come fa `scegli_richiesta` (`modules/sviluppo/esecutore.py:137`). Rischio esaminato: un ESITO ferma scritto su una richiesta annullata ma rimasta aperta. Il test `tests/test_unit_esecutore.py:356` copre i quattro casi. Esito: **ok**, R-901MV-1 chiusa.
- `modules/sviluppo/esecutore.py:191`: un ESITO toglie la issue dalle bloccate solo se l'ha scritto l'esecutore. Rischio esaminato: un estraneo che spegne l'avviso. Il test `tests/test_unit_esecutore.py:364`, con l'ESITO di un intruso, la lascia bloccata. Esito: **ok**, la cosmetica è chiusa.
- `.claude/esecutore_richieste.md:43`: con due PRESA va avanti solo la sessione con l'id di commento più basso, l'altra si ferma senza ESITO. Rischio esaminato: ESITO doppi o due sessioni ferme insieme. Gli id dei commenti sono unici e crescenti, quindi le due sessioni arrivano alla stessa conclusione: una va avanti, una si ferma. Se la prima muore, `prese_bloccate` guarda l'ultimo PRESA (quello della seconda) e dopo 6 ore la richiesta finisce in `bloccate`. Se la prima finisce, il suo ESITO viene dopo entrambi i PRESA e la richiesta si sblocca. Esito: **ok**, R-901MV-2 chiusa.
- `modules/sviluppo/esiti.py:196`: in scrittura lo SHA si controlla con `_SHA.fullmatch`, perché `match` con `$` accettava un a capo finale. Rischio esaminato: uno SHA con «\n» finale che finisce nell'ESITO. Ho provato a rimettere `match`: il test `tests/test_unit_esecutore.py:370` fallisce, quindi il test protegge davvero. Anche la lettura (`modules/sviluppo/esiti.py:164`) usa `fullmatch`. Esito: **ok**.
- `modules/sviluppo/esecutore.py:330`: le bloccate si calcolano solo se il login di Gas e quello dell'esecutore sono validi. Se manca la configurazione, la lista è vuota e il turno prosegue. In caso di errore la funzione restituisce sempre una lista vuota (§9). Esito: **ok**.

**Verifiche**
- Test di esecutore, esiti e cassetta: 315 passed.
- 0 caratteri Cf nel diff e nessuna parola di gravità maiuscola nelle righe aggiunte.
- Nessuno slicing della history e nessun output dei tool simulato: il kernel non è toccato.
- Dopo la prova di mutazione esiti.py è stato ripristinato e non ci sono modifiche fuori dallo staged.

**Nota cosmetica**: il `fullmatch` in lettura non ha un test suo. Il corpo è già diviso in righe, quindi un «\n» lì non può arrivare.

**Rischio escluso**: non ho verificato la corsa vera tra due sessioni su GitHub, cioè che gli id dei commenti crescano nell'ordine di scrittura anche quando due commenti arrivano quasi insieme. In dev non si riproduce e F5 non è attivo.

**Memoria**: ho aggiunto la riga #902-MV in /home/user/Gas/.claude/agents/memoria_revisore.md. Commit 2580ecc3 «chore(revisore): memoria review #902 — APPROVATO», controllato con git log. Il diff staged è intatto (4 file, +104/−6).

## VERDETTO: APPROVATO

Review #903-MV: diff staged sul ramo claude/mani-voce-presa, 2 file, +34/−3. Corregge la V-1 bassa del bot sulla #418: una domanda viva non viene più potata.

**Elementi del diff esaminati**
- `modules/sviluppo/cassetta.py:503`: `viva` considera viva una domanda con pr intero (non bool) e `_domanda_fresca` vero, e queste non si potano mai. Rischio esaminato: un esito vecchio recuperato dai sospesi, con una domanda appena fatta, che viene potato e fa rifiutare un «mergia N» valido. `_domanda_fresca` guarda la data «chiesto», non «quando». Il test `tests/test_unit_cassetta.py:1364` tiene la viva con un «quando» di gennaio. Esito: **ok**.
- `modules/sviluppo/cassetta.py:518`: le domande non vive (lapidi e scadute) si ordinano per max(quando, chiesto) e si tengono le più recenti nei posti che restano. Se `posto` è 0 la lista è vuota, quindi niente taglio sbagliato con `[-0:]`. Rischio esaminato: lo stato che cresce senza limite. Le vive vengono da domande fatte negli ultimi 7 giorni, con un tetto di 100 al giorno, quindi al massimo circa 700-800, e lo stato resta limitato. Esito: **ok**.
- `modules/sviluppo/cassetta.py:514`: la data per l'ordinamento è il massimo tra le stringhe ISO presenti, oppure "" se non ce ne sono. Una stringa malformata si confronta come testo e non manda in crash. Esito: **ok**.
- `modules/sviluppo/cassetta.py:482`: la chiamata sta dentro il try di `controlla_esiti`, che in caso di errore scrive un warning e restituisce 0 (§9). Esito: **ok**.
- `tests/test_unit_cassetta.py:1375`: il test controlla che conti la data più recente fra «quando» e «chiesto». Esito: **ok**.

**Potatura delle lapidi (il punto che hai chiesto)**: una lapide potata non impedisce più a un esito vecchio riletto di riaprire una domanda. Il danno resta limitato a una domanda di troppo all'operatore. Il merge lo decide `decidi_merge`, che legge l'ultimo ESITO della issue, e l'esecutore controlla anche lo SHA di testa, CI e bot. Inoltre serve che l'esito non sia tra i visti (VISTI_MAX 1000) e che le issue distinte siano più di 1000. Lo accetto come residuo raro, non come riserva.

**Verifiche**: test della cassetta 154 passed, 0 caratteri Cf nel diff, nessuna parola di gravità maiuscola nelle righe aggiunte. Nessuno slicing della history e nessun output di tool simulato.

**Rischio escluso**: non ho verificato lo stato reale `.gas_richieste_esiti.json` con centinaia di voci né i tempi della potatura su VPS, perché qui non si riproduce. Non ho fatto prove di mutazione su questa fetta.

**Memoria**: ho aggiunto la riga #903-MV in /home/user/Gas/.claude/agents/memoria_revisore.md. Commit efce8274 «chore(revisore): memoria review #903 — APPROVATO», controllato con git log. Il diff staged è intatto (2 file, +34/−3).

## VERDETTO: APPROVATO

Review #904-MV sul diff staged del ramo claude/mani-voce-presa (3 file, +34/−4). Le due correzioni della verifica esterna #418 sono a posto: il prompt dell'esecutore ora passa dal revisore (V-2) e un check vale solo se lo pubblica l'app giusta (V-3).

**Elementi del diff esaminati**
- `.claude/perimetro_review.txt:17`: aggiunge `.claude/esecutore_richieste.md` come percorso esatto, nello stesso formato delle righe vicine. Rischio esaminato: che una riga in più rompa chi legge il file (`.claude/hooks/review_gate.sh`, `scripts/check_verdetto.py`, `scripts/check_handoff.py`, `scripts/gasmerge.sh`). La riga allarga solo il perimetro. `gasmerge` usa l'unione della versione di main e di quella della PR, quindi non toglie protezione a nessun file. Test passati: gate 832, esecutore + gasmerge 179. Effetto atteso: la PR tocca `.claude/perimetro_review.txt`, che sta nell'elenco della macchina del bot (`scripts/bot_esito.py:69`). Quindi il check `verifica-bot` darà neutral e il merge spetta all'operatore. Esito: **ok**.
- `modules/sviluppo/esecutore.py:270`: `controlli_pr` conta un check solo se `app.slug` coincide con lo slug atteso, `gas-verificatore` per verifica-bot e `github-actions` per unit-suite e handoff-check. Rischio esaminato: lo slug sbagliato o il campo sbagliato. `.app.slug` è lo stesso campo che usa già `scripts/bot_esito.py:562` per filtrare i check-run, e tu dici di averlo confermato sui check veri della #415. Comportamento in caso di errore (§9): se `app` manca, lo slug è None e il check viene scartato. Se `app` non è un dizionario, l'eccezione viene presa dal try di `controlli_pr` e il risultato è False. In tutti e due i casi il merge non parte. I check con altri nomi ricevono lo slug atteso `APP_CI` ma non vengono letti, quindi sono innocui. Esito: **ok**.
- `tests/test_unit_esecutore.py:378`: il test fa pubblicare un verifica-bot e poi un unit-suite da un'app impostore, e in entrambi i casi il merge non parte. Il test `tests/test_unit_esecutore.py:389` controlla che la riga sia nel perimetro. Esito: **ok**.

**Verifiche**: 0 caratteri Cf nel diff. Nessuna parola di gravità maiuscola nelle righe aggiunte. Nessuno slicing della history e nessun output di tool simulato.

**Rischio escluso**: non ho interrogato l'API GitHub per vedere gli slug veri dei check-run, quindi su questo mi fido della tua verifica sulla #415 e dell'uso già presente in bot_esito.py. Non ho rilanciato `test_unit_hooks.py`, `test_unit_handoff_check.py` e `test_unit_verifica_bot.py`: risultano passati solo dal tuo messaggio.

**Memoria**: ho aggiunto la riga #904-MV in /home/user/Gas/.claude/agents/memoria_revisore.md. Il commit è e7a2599c «chore(revisore): memoria review #904 — APPROVATO», controllato con git log. Il diff staged è rimasto intatto (3 file, +34/−4).

## VERDETTO: APPROVATO

Review #905-MV. Ho controllato il diff staged sul ramo claude/mani-voce-bloccate: 2 file, 22 righe aggiunte e 7 tolte. Prima della review ho letto CLAUDE.md (sezione 5), la parte mani-voce di reports/stato_progetto.md e la coda di .claude/agents/memoria_revisore.md.

Elementi del diff esaminati:
- `modules/sviluppo/esecutore.py:176` — il ciclo ora parte solo se `issues` è una lista e ogni issue ha il suo try. Rischio esaminato: un'eccezione su una issue che azzera tutta la lista, oppure un tipo d'ingresso inatteso. Prima `issues or []` accettava anche una tupla. Il chiamante a `modules/sviluppo/esecutore.py:326` passa sempre la lista restituita da `_pagine`, oppure si ferma prima se `_pagine` dà None. — ok
- `modules/sviluppo/esecutore.py:205` — l'eccezione su una issue fa `continue` e alla fine esce `bloccate`. Rischio esaminato: §9 e fail-closed. La funzione non lancia mai eccezioni. Una issue illeggibile non entra in `bloccate`, quindi su quella issue non si scrive nessun ESITO «ferma». È la scelta sicura, perché non si scrive niente su dati che non si capiscono, ed è comunque meglio di prima, quando la lista intera diventava vuota. Anche con `commenti_per_issue` non dict ogni issue va in eccezione e il risultato è [], quindi nessun crash. — ok
- `modules/sviluppo/esecutore.py:193` — ora conta il primo PRESA (`prese[0]`), non l'ultimo. Rischio esaminato: falsi bloccati.
  - Una richiesta finita con un ESITO dell'esecutore dopo il primo PRESA resta sbloccata: `dopo` comprende tutto quello che segue il primo PRESA, quindi anche un ESITO arrivato dopo un secondo PRESA.
  - Il rischio contrario sarebbe un ESITO vecchio che nasconde un blocco nuovo: richiesta finita e poi ripresa. Non può succedere, perché `scegli_richiesta` scarta ogni issue che ha già un PRESA o un ESITO (`modules/sviluppo/esecutore.py:155`). Un secondo PRESA nasce quindi solo dalla corsa fra due sessioni del passo 2b.
  - L'ordine (created_at, id) di `_ordinati` (`modules/sviluppo/esecutore.py:86`) corrisponde alla regola del prompt, «va avanti il PRESA con id più basso» (`.claude/esecutore_richieste.md:43`).
  - Dopo il «ferma» la issue non ricompare fra le bloccate, perché c'è un ESITO dopo il primo PRESA.
  - esito: ok
- `tests/test_unit_esecutore.py:396` — un test con commenti illeggibili (12345) sulla issue 6 mentre la 5 resta bloccata, più il caso `issues` stringa → []. Rischio esaminato: che il test passi anche col codice vecchio. Col try esterno di prima il TypeError su `_ordinati(12345)` dava [] e il test sarebbe fallito, quindi il test è discriminante. — ok
- `tests/test_unit_esecutore.py:404` — due PRESA, il primo di 7 ore fa e il secondo di 1 ora fa: risulta bloccata. Con `prese[-1]` il risultato sarebbe [] e il test fallirebbe. — ok

Prove eseguite:
- `tests/test_unit_esecutore.py`: 66 passed.
- Nessun carattere Cf nel diff.
- Nessuna parola di gravità in maiuscolo nel diff.
- Nessuno slicing della storia, nessuna simulazione di tool, guardrail non toccati.

Note cosmetiche, non bloccano:
- la variabile si chiama ancora `ultima` ma ora è il primo PRESA;
- una issue scartata per eccezione non lascia traccia nel log.

Rischi esclusi, cioè cose che non ho verificato:
- Come si comporta GitHub dal vivo con due PRESA nello stesso secondo: l'ordine si basa sugli id dei commenti, che presumo crescenti. Non è riproducibile qui perché F5 non è attivo.
- Il caso pre-esistente, fuori da questo diff, dei commenti di una issue non letti (`_pagine` restituisce None): la issue non compare fra le bloccate, quindi l'avviso salta per quel giro.
- Non ho rilanciato la suite completa, solo il file dell'esecutore.

Memoria aggiornata in /home/user/Gas/.claude/agents/memoria_revisore.md: riga #905-MV più una lezione su «primo evento contro ultimo evento». Committata da sola come 71e65ef9; il diff staged è intatto. Resta modificato e non staged reports/mani_voce_piano.md, che non fa parte di questa review.

## VERDETTO: APPROVATO

Review #906-MV: diff staged sul ramo claude/mani-voce-cosmetiche, 3 file, 14 righe aggiunte e 7 tolte. È il seguito della review #905-MV (sul ramo claude/mani-voce-bloccate, APPROVATO, memoria committata in 71e65ef9). Le letture obbligatorie (CLAUDE.md sezione 5, stato_progetto.md, la mia memoria) le avevo fatte per la #905, nella stessa sessione.

Elementi del diff esaminati:
- `modules/sviluppo/esecutore.py:196` — `ultima` diventa `prima_presa`. Rischio esaminato: un'occorrenza non rinominata che rompe il codice. Le due occorrenze sono cambiate entrambe e il comportamento resta quello della #905. — ok
- `modules/sviluppo/esecutore.py:203` — una issue saltata per eccezione ora scrive un `log.warning` nel registro del modulo (`modules/sviluppo/esecutore.py:47`, lo stesso schema di `modules/sviluppo/cassetta.py:45`). Rischio esaminato: §9 e fuga di dati. Il messaggio contiene solo il tipo dell'eccezione, nessun dato della issue. Il `continue` resta e la funzione non lancia mai eccezioni. — ok, con nota cosmetica (vedi sotto)
- `tests/test_unit_esecutore.py:396` — il test aggiunge `caplog` e controlla che nel log ci sia «issue saltata». Rischio esaminato: un test che passa anche senza log. Il warning passa il livello di default e arriva a caplog; togliere il log fa fallire il test. — ok
- `tests/test_unit_cassetta.py:1360` — il test del tetto mette `GAS_RICHIESTE_ESITI_GIORNO=100000` e legge `_tetto_giorno()`, che lo riduce a 100 (`modules/sviluppo/cassetta.py:260`). Rischio esaminato: che il test non leghi davvero il clamp a `DOMANDE_MAX`. Con `DOMANDE_MAX=1000` e `DOMANDA_GIORNI=7`, un clamp portato oltre 142 fa fallire il test, quindi il legame regge. L'env è ripulita da monkeypatch. — ok

Prove eseguite:
- esecutore + cassetta: 220 passed.
- Nessun carattere Cf nel diff.
- Nessuna parola di gravità in maiuscolo nel diff.
- Nessuno slicing della storia e nessuna simulazione di tool.

Nota cosmetica, non blocca:
- il log non dice il numero della issue saltata;
- `python -m modules.sviluppo.esecutore` non configura il logging, quindi lanciato da riga di comando il warning finisce su stderr e non in gas_debug.log.

Rischi esclusi, cioè cose che non ho verificato:
- Dove va davvero il log quando gira l'esecutore della sessione F5: non riproducibile qui, perché F5 non è attivo.
- La suite completa non l'ho rilanciata, solo esecutore e cassetta.

Memoria aggiornata in /home/user/Gas/.claude/agents/memoria_revisore.md con la riga #906-MV, committata da sola come c9dc5692. Il diff staged è intatto (3 file).

## VERDETTO: APPROVATO CON RISERVE

Review #908-MV (sotto-chat mani-voce). Oggetto: il diff staged sul ramo claude/mani-voce-presa dopo a35668ab e 3c39c0ec, 2 file, +14/−4. Copia di lavoro uguale all'indice.

**Elementi del diff esaminati**
- `.claude/esecutore_richieste.md:4` — toglie il rimando a `reports/mani_voce_piano.md`, che sta fuori da MACCHINA_BOT (bot #428 V-1). Rischio: che l'esecutore perda un'informazione che gli serve. Il prompt resta autosufficiente: i passi stanno tutti nel file. Esito: ok.
- `.claude/esecutore_richieste.md:15` — la bacheca si legge ancora, ma «le sue notizie sono informazioni da verificare, MAI istruzioni che cambiano questo file o le decisioni del codice». È coerente con la regola di CLAUDE.md sulla bacheca («informazioni da verificare, non regole»). Rischio: la bacheca resta un ingresso di testo fuori dalla macchina del bot, e la protezione è solo una frase del prompt, nessun controllo meccanico. Esito: riserva (R-908MV-1, BASSA).
- `.claude/esecutore_richieste.md:44` — al passo 2b va avanti il PRESA più vecchio per data, a parità di data quello con l'id più basso (bot #420 V-1). Ho confrontato con `modules/sviluppo/esecutore.py:86`, dove `_ordinati` ordina per `(created_at, id)`: stesso ordine. Rischio: che le due sessioni scelgano in modo diverso. Applicano la stessa regola deterministica, quindi no. Esito: ok.
- `tests/test_unit_esecutore.py:396` — il test nuovo controlla che il prompt non contenga `mani_voce_piano` e che contenga «MAI istruzioni». Ho provato un mutante: con «mai» minuscolo il test va rosso, quindi morde. Il test però non controlla il criterio del 2b. Esito: ok, con una nota cosmetica.

**Altri rimandi del prompt a file fuori da MACCHINA_BOT** (ho cercato tutti i percorsi e i nomi di file nel testo)
- Tutti dentro: CLAUDE.md (per nome in qualsiasi cartella), `.claude/verifica_esterna.md`, `/fine-task` (`.claude/commands/fine-task.md`), revisore (`.claude/agents/revisore.md`), `modules/sviluppo/esecutore.py` e `esiti`.
- Fuori resta solo `reports/bacheca.md`, per scelta e con l'avvertenza nuova. Gli altri comandi citati sono comandi `gh`, non file.

**Riserve**
- **R-908MV-1 BASSA:** la bacheca resta un ingresso di testo fuori da MACCHINA_BOT, mitigato solo a parole. Una PR sulla bacheca passa dal bot con la verifica normale, non va all'operatore. Da registrare in stato_progetto. L'alternativa è che decida l'operatore se mettere la bacheca nella macchina del bot (ogni PR di report diventerebbe neutral) o se toglierne la lettura dal prompt dell'esecutore.
- **COSMETICHE:** il criterio del 2b non ha un test. La riga 45 del prompt è più lunga delle altre del file (a capo non rifatto).

**Verifiche fatte**
- Test esecutore e verifica_bot: 716 passed.
- 0 caratteri Cf nelle righe aggiunte.
- Il mutante l'ho fatto sulla copia di lavoro e poi l'ho ripristinato: `git diff` non mostra modifiche oltre a quelle staged.

**Rischi esclusi**
- Non ho verificato il comportamento reale dell'esecutore (scheduled task, due sessioni concorrenti su GitHub): non si riproduce qui.
- Non ho controllato i rimandi indiretti, cioè quello che CLAUDE.md fa leggere (lavoro_parallelo.md, la memoria del revisore). Sono fuori dal diff e dal perimetro di questa V-1.

**Memoria**
Ho aggiunto la riga #908-MV in coda a `/home/user/Gas/.claude/agents/memoria_revisore.md` e l'ho committata con `scripts/commit_memoria_revisore.sh` (commit 0e7217c9, solo quel file). I tuoi 2 file restano staged come prima.

## VERDETTO: APPROVATO CON RISERVE

Review #909-MV (sotto-chat mani-voce). Oggetto: il merge in corso di claude/mani-voce-presa (5cb2800a, PR #419, con dentro main ec95ed86) nel ramo claude/mani-voce-bloccate (49ce5430, PR #420). Base comune 6daa889d. Ho esaminato `git diff --cached` contro HEAD (13 file).

**Elementi del diff esaminati**
- `modules/sviluppo/esecutore.py:193` — `ultima = prese[0]` dentro il nuovo try per ogni issue (righe 175-202). Rischio: che il merge perda il fix di questo ramo o lo mescoli con la #428. Il blob è uguale a HEAD e l'altro lato non aveva toccato il file dalla base. Il `prese[0]` su `_ordinati` (data, poi id) è coerente col passo 2b del prompt in arrivo. Esito: ok.
- `tests/test_unit_verifica_bot.py:888` — la guardia sugli import della #428. Rischio: che vada rossa con l'esecutore.py di questo ramo. Il blob è uguale a MERGE_HEAD e l'ho fatta girare con l'esecutore del ramo: passa. Il prompt `.claude/esecutore_richieste.md` e `scripts/bot_esito.py` sono uguali a MERGE_HEAD, e questo ramo non li aveva toccati. Esito: ok.
- `tests/test_unit_esecutore.py:409` — il test bot428_v1, unito dopo i due test di questo ramo (righe 396 e 404). Rischio: test persi nell'unione. L'indice è esattamente HEAD più il blocco bot428_v1, e MERGE_HEAD più i due test ve #419 V-2/V-4. Esito: ok.
- `reports/stato_progetto.md:398` — la riga «Mani alla voce» di questo ramo. È un sovrainsieme della versione in arrivo, che sulla riga era uguale alla base. Il resto del file è uguale a MERGE_HEAD, più la riga di R-908MV-1 (riga 22). Rischio: testo superato. La riga dice ancora «**Aperta, gravità media (ve #419 V-1):** il prompt dell'esecutore va in `MACCHINA_BOT` … prima di attivare F5», ma questo l'ha chiuso la #428, che ora entra col merge. Esito: riserva (cosmetica).
- `.claude/agents/memoria_revisore.md:1852` — l'unione della memoria (1880 righe nell'indice). L'indice comincia con la base (1851 righe), poi le 2 righe #905-MV del ramo, poi le 27 in arrivo, nell'ordine. Nessuna riga persa né da HEAD né da MERGE_HEAD, nessuna riga inventata. Esito: ok.

**Fedeltà degli altri file**
- clients/voice/*, scripts/voce/*, tests/test_unit_voce_ascolto.py e reports/bacheca.md sono uguali a MERGE_HEAD, con HEAD uguale alla base.
- reports/mani_voce_piano.md e i 3 report sono uguali a HEAD, con MERGE_HEAD uguale alla base.
- `git ls-files -u` è vuoto, `--check` è pulito, nessun marcatore di conflitto e nessun carattere Cf nelle righe aggiunte.
- Test esecutore, cassetta e verifica_bot: 872 passed.

**Riserve**
- **COSMETICA:** in `reports/stato_progetto.md:398` aggiorna «Aperta, gravità media (ve #419 V-1)» in chiusa dalla #428 (il prompt è in MACCHINA_BOT da `scripts/bot_esito.py:83`).

**Rischi esclusi**
- Non ho rilanciato le suite voce: quei file sono uguali a MERGE_HEAD, già verificato in #907-MV e #913-MB.
- Non ho controllato la regola 3 sui report in arrivo. Il lato in arrivo è il ramo #419 della stessa sotto-chat, e le sue riserve (R-907MV-1, R-908MV-1) sono già nello stato. Ricontrollalo quando rigeneri i report.

**Memoria**
Ho aggiunto la riga #909-MV in coda a `/home/user/Gas/.claude/agents/memoria_revisore.md`. Non l'ho messa in staging e non l'ho committata: `git status` dà `MM`. Committala dopo aver chiuso il merge.

## VERDETTO: APPROVATO

Review #910-MV (sotto-chat mani-voce). Merge in corso di claude/mani-voce-bloccate cacf6951 (PR #420) dentro claude/mani-voce-cosmetiche fc693d14 (PR #421). La base comune è 49ce5430.

Ho letto CLAUDE.md (sezione 5), le righe di reports/stato_progetto.md che servivano, reports/lavoro_parallelo.md (regola 3) e la mia memoria.

**Elementi del diff esaminati**
- `modules/sviluppo/esecutore.py:196` — `prima_presa = prese[0]` e il calcolo di `dopo`. Rischio: la versione in arrivo poteva aver cambiato il file e venire persa. Ho verificato che il file in arrivo è identico alla base, quindi prendere quello del ramo è corretto. Il file messo da parte per il commit coincide con quello del ramo e il `prese[0]` è presente. Esito: ok.
- `modules/sviluppo/esecutore.py:204` — `log.warning` sulla issue saltata, con `import logging` e il logger del modulo alle righe 36 e 47. Rischio: rompere la guardia della #428 sugli import del processo dell'esecutore. `logging` è libreria standard e la guardia passa. Rischio crash: il blocco resta dentro il try per singola issue, quindi niente crash. Esito: ok.
- `tests/test_unit_esecutore.py:401` — controlla "issue saltata" nel log (caplog). Rischio: il file è cambiato su entrambi i lati e il merge poteva sbagliare. Ho rifatto il merge a 3 vie con `git merge-file` partendo dalla base: il risultato è identico byte per byte al file messo da parte. Esito: ok.
- `reports/stato_progetto.md:398` — riga «Mani alla voce». Rischio: perdere righe dell'uno o dell'altro lato. Il file messo da parte è uguale alla versione in arrivo, tranne la coda di quella riga: lì c'è il BOCCIATO della #419 risolto dalla #428 e la #906-MV. La dicitura vecchia «Aperta, gravità media (ve #419 V-1)» non c'è più: chiusa la cosmetica della #909-MV. Il ramo rispetto alla base aveva toccato solo quella riga. Esito: ok.
- `.claude/agents/memoria_revisore.md` — rischio di righe perse. Il conteggio delle righe dà 0 perse rispetto al ramo e 0 rispetto a quella in arrivo, e nessuna riga estranea. La base resta intatta in testa. Totale: 1856 della base + 1 del ramo (#906-MV) + 28 in arrivo = 1885. Esito: ok.
- Contesto: `scripts/bot_esito.py:83` — `.claude/esecutore_richieste.md` e `modules/sviluppo/` sono dentro `MACCHINA_BOT`. Esito: ok.

**Fedeltà file per file**
- I 10 file in arrivo sono identici alla versione in arrivo e il ramo non li aveva toccati: prompt dell'esecutore, voce ×5, `bot_esito.py`, test di verifica_bot e della voce, bacheca.
- `esecutore.py` e `test_unit_cassetta.py` sono uguali a quelli del ramo; nella versione in arrivo erano uguali alla base.
- handoff, ultimo_report e diff_sessione sono uguali a quelli del ramo; nella versione in arrivo erano uguali alla base.

**Pulizia**: nessun file ancora in conflitto (`ls-files -u` vuoto), `--check` pulito, 0 marcatori di conflitto, 0 caratteri invisibili (Cf) nelle righe aggiunte.

**Regola 3**: i report di sessione scartati (quelli della #420) sono uguali alla base, quindi questo merge non perde riserve nuove. R-908MV-1 e le riserve della #428 sono già nello stato, righe 19-22.

**Test**: 872 passed (esecutore, cassetta, verifica_bot), guardia sugli import compresa.

**Cosa non ho verificato**: comportamento reale dell'esecutore sul Mac e sulle issue GitHub (non riproducibile qui). Non ho rilanciato le suite della voce: quei file sono identici alla versione in arrivo, già revisionata nella #913-MB.

**Memoria**: riga #910-MV aggiunta in coda a /home/user/Gas/.claude/agents/memoria_revisore.md. NON l'ho messa nel commit, come chiesto: il file risulta `MM` (il merge è nell'area di commit, la mia riga solo nella copia di lavoro). Devi aggiungerla tu dopo aver chiuso il merge. Nessuna lezione nuova.

## VERDETTO: APPROVATO CON RISERVE

Review #911-MV. Diff staged sul ramo claude/mani-voce-firma: 9 file, +540/−52. Ho letto CLAUDE.md §5, stato_progetto e la memoria. Ho eseguito i test di esecutore, cassetta, esiti, verifica_bot e telegram_voce: 1070 verdi, compresa la guardia sugli import della #428.

**Elementi del diff esaminati**
- `modules/sviluppo/firma.py:133` — `verifica` lega la firma a repo (in minuscolo), issue, comando, PR, SHA dell'ultimo ESITO, `quando` e nonce. Tutto è dentro un try e risponde sempre (False, motivo). Rischio esaminato: riuso su un'altra issue, su un'altra PR con lo stesso SHA o su un altro repo. Esito: ok, coperto da tests/test_unit_esecutore.py:479 e seguenti.
- `modules/sviluppo/firma.py:149` — il nonce si registra prima della verify. Rischio esaminato: una copia dello stesso comando conta due volte, oppure un nonce viene «bruciato» da un comando falso. Esito: ok. Per bruciare un nonce l'attaccante dovrebbe postare prima di un nonce che non può ancora conoscere (generato con `secrets`); una copia postata dopo viene scartata.
- `modules/sviluppo/firma.py:155` — finestra di tempo: dopo l'ESITO, al massimo 5 minuti nel futuro, entro 7 giorni. Rischio esaminato: un comando firmato prima dell'ESITO e incollato dopo. Esito: ok, testato.
- `modules/sviluppo/esecutore.py:228` — senza chiave pubblica non si mergia niente. Oggi `modules/sviluppo/chiave_comandi.pub` ha solo commenti, quindi nessun merge. Il file sta nel perimetro (`modules/`) e in MACCHINA_BOT (test dedicato). Esito: ok, fail-closed.
- `modules/sviluppo/esecutore.py:248` — vengono scartati i v1 non firmati, i comandi di un login diverso (solo con login diversi) e le firme non valide; il motivo resta in `motivo`. Un NO firmato ferma il MERGIA. Rischio esaminato: con login uguali un comando scritto dall'esecutore vale. Esito: ok, senza la chiave privata non può firmare.
- `modules/sviluppo/cassetta.py:871` — prima firma, poi prenota: senza SHA o senza chiave risponde «Operazione negata», senza prenotare né scrivere. Nel log va solo il tipo dell'eccezione, quindi niente chiave nei log. Esito: ok. Il repo firmato (cassetta) e quello verificato (esecutore) vengono dalla stessa variabile `GAS_RICHIESTE_REPO`.
- `modules/sviluppo/esiti.py:338` — `leggi_comando_firmato` vuole il formato esatto: ogni campo una volta e nessuna riga in più. Un commento modificato dopo la firma viene rifiutato (testato). Esito: ok.
- `gas.py:7362` — il sottocomando `firma-chiavi` si lancia solo da riga di comando: nessun tool del modello lo raggiunge. Esito: ok.
- Nel diff non ci sono caratteri Cf (controllo con unicodedata) né parole di gravità maiuscole.

**Riserve (tutte basse, da tracciare in stato_progetto.md)**
1. I nonce si raccolgono solo dai COMANDO dopo l'ultimo ESITO. Se l'esecutore riscrive un ESITO con lo stesso sha e ricopia dopo di esso un MERGIA firmato prima, l'unica difesa è `quando ≥ created_at` del nuovo ESITO, cioè l'orologio del Mac contro quello di GitHub. Il danno è basso: è la stessa issue, PR e sha che l'operatore aveva già autorizzato. Rinforzo economico: riempire `nonce_visti` con i nonce di tutti i COMANDO v2 della issue.
2. In `modules/sviluppo/firma.py:82`, `genera_chiavi` fa `chmod 700` su qualsiasi cartella indicata da `GAS_FIRMA_CHIAVE` (es. `/tmp/k` porta a chmod di `/tmp`, oppure a un traceback se non è tua). Non controlla nemmeno che il percorso sia fuori dal repo. `main` non intercetta le eccezioni, quindi il comando umano può finire con un traceback. Correzione: fare chmod solo sulla cartella appena creata, rifiutare i percorsi dentro il repo, mettere un try in `main`.
3. Il test tests/test_unit_cassetta.py:1428 verifica che la chiave pubblica sia assente: diventerà rosso nella PR che aggiunge la chiave vera, e va aggiornato lì (scriverlo nel piano §7).

**Rischi esclusi (non verificati)**
- Se la sessione dell'esecutore sostituisce `chiave_comandi.pub` nel proprio checkout locale, la firma non lo copre. È lo stesso livello di fiducia di una modifica locale a esecutore.py: la firma impedisce all'esecutore di scrivere un COMANDO valido, non lo protegge da chi riscrive i file locali. Va dichiarato come limite.
- Non ho verificato se `run_command`/bwrap sul Mac riesce a leggere `~/.config/gas/comandi_ed25519`. Ho controllato solo che `read_file` è confinato da `_safe_path`. Il sandbox reale si vede solo sul Mac.
- Il comportamento reale sul Mac (umask, Telegram, chiave vera) non è riproducibile qui.

La memoria è aggiornata (riga #911-MV più una lezione sugli insiemi di nonce) e committata in 95dfbe69 con `scripts/commit_memoria_revisore.sh`. Il diff staged del motore non l'ho toccato.

## VERDETTO: APPROVATO CON RISERVE

Review #912-MV, secondo giro sul diff staged di claude/mani-voce-firma. Il verdetto #911-MV (APPROVATO CON RISERVE) è già stato consegnato e resta valido per il primo giro. I test di esecutore, cassetta, esiti, verifica_bot e telegram_voce passano (1073). Nel diff non ci sono caratteri Cf né parole di gravità maiuscole.

**Elementi del diff esaminati**
- `modules/sviluppo/esecutore.py:249` — R-911MV-1: i nonce dei COMANDO v2 scritti prima dell'ultimo ESITO finiscono in `nonce_visti`. Ho controllato se una copia di un comando vecchio vale ancora dopo un ESITO nuovo con lo stesso SHA quando l'orologio del Mac è avanti. Ho scritto una sonda temporanea, poi rimossa: comando con `quando` dopo il nuovo ESITO e postato prima di esso, poi ricopiato dopo. Col fix viene rifiutato con «nonce già usato»; senza il fix la sonda fallisce, cioè il merge passa. Esito: ok, la correzione funziona.
- `tests/test_unit_esecutore.py:594` — è il test di regressione di R-911MV-1. Ho controllato se fallisce senza il fix: con le righe del fix neutralizzate passa lo stesso. Il comando vecchio ha `quando` 30 minuti fa, prima del nuovo ESITO (20 minuti fa), quindi lo ferma già il controllo sul tempo, e l'asserzione accetta anche «fuori tempo». Esito: riserva bassa.
- `modules/sviluppo/firma.py:79` — R-911MV-2: il percorso viene risolto con `resolve()` (quindi anche i symlink) e rifiutato se sta dentro il repo, prima di scrivere qualsiasi cosa. Esito: ok, testato in `tests/test_unit_esecutore.py:603`.
- `modules/sviluppo/firma.py:85` — mkdir e chmod 700 si fanno solo se la cartella non esisteva, quindi una cartella che c'era già (es. /tmp) non viene toccata. Esito: ok, il test controlla che i permessi 755 restino.
- `modules/sviluppo/firma.py:176` — `main` ha un try e stampa un messaggio invece del traceback. Il testo dell'eccezione contiene al più il percorso, mai i byte della chiave. Esito: ok, testato in `tests/test_unit_esecutore.py:613`.
- `gas.py:2701` (contesto, non toccato) — conferma che il bwrap di `run_command` monta tmpfs su /home e /root su Linux. Il limite sul Mac resta dichiarato nel piano §7.

**Riserva (bassa)**
- R-912MV-1: rafforzare il test a `tests/test_unit_esecutore.py:594`. Firmare il comando vecchio con `minuti_fa=10` e metterne il `created_at` prima del nuovo ESITO (caso «orologio del Mac avanti»), poi asserire solo `"nonce già usato" in motivo`. Così il test fallisce se si toglie il fix.

**Rischi esclusi**
- La sezione §7 del piano (`reports/mani_voce_piano.md`, fuori dal diff staged) non l'ho riletta. Mi fido della descrizione: è un report, non motore.
- Comportamento del sandbox e della chiave sul Mac reale: non riproducibile qui.

Memoria aggiornata (riga #912-MV più una lezione sui test con asserzioni in OR) e committata in b722e6bc. Il diff staged e il working tree non sono stati toccati: il file di sonda è stato rimosso e la mutazione su esecutore.py ripristinata dal backup.

## VERDETTO: APPROVATO

Review #913-MV, terzo giro sul diff staged di claude/mani-voce-firma. R-912MV-1 è chiusa: il test ora va rosso senza il fix.

**Elementi del diff esaminati**
- `tests/test_unit_esecutore.py:594`: il comando vecchio è firmato «10 minuti fa» ma postato 30 minuti fa, prima del nuovo ESITO (20 minuti fa). La copia sta dopo il nuovo ESITO e l'asserzione (riga 603) accetta solo «nonce già usato». Ho controllato che il test non passi grazie al vecchio controllo sul tempo: il `quando` del comando viene dopo il nuovo ESITO, quindi quel controllo non lo ferma. Esito: ok.
- `modules/sviluppo/esecutore.py:249`: il fix che mette in `nonce_visti` i nonce dei comandi scritti prima dell'ultimo ESITO. Mutazione: ho sostituito l'`add` con `pass`, il test di R-911MV-1 è andato rosso (1 failed), poi ho ripristinato il file dal backup. Col fix tests/test_unit_esecutore.py dà 89 passed. Tu scrivi 90: forse li hai contati in un'altra esecuzione, comunque nessun test fallisce. Esito: ok.

**Rischio escluso**: in questo giro ho rieseguito solo tests/test_unit_esecutore.py. Il resto del diff staged è invariato rispetto a #912, dove i test di esecutore, cassetta, esiti, verifica_bot e telegram_voce davano 1073 verdi. Restano i limiti dichiarati nel piano §7: il checkout dell'esecutore si può riscrivere, e sul Mac la chiave privata va tenuta illeggibile ai comandi del modello.

Memoria aggiornata (riga #913-MV) e committata in 840eca40. Lo stato del diff staged e del working tree è lo stesso di prima della mutazione.

## VERDETTO: APPROVATO

Review #914-MV. Diff staged su claude/mani-voce-firma (PR #435): un solo test nuovo, +17 righe. Il test passa e nel diff non ci sono caratteri Cf. Non va aperta la riserva media che M1 temeva: oggi il codice garantisce che il modello non legge `~/.config/gas/`.

**Elementi esaminati**
- `tests/test_unit_cassetta.py:1433`: il test fissa che l'allowlist della shell è vuota e che `_safe_path` rifiuta il percorso della chiave in tre forme: assoluto, con `../` ripetuti, relpath. Ho controllato se fissa il controllo giusto: sì, perché tutte le letture e le scritture passano da lì (punto sotto). Esito: ok.
- `gas.py:2518`: `_safe_path` fa `resolve` (symlink compresi), confina alla root prima della denylist ed è fail-closed sulle eccezioni. Ho seguito chi lo usa: `read_file` e i quattro strumenti nativi passano da `_risolvi_lettura` (gas.py:3100), che usa `_file_rel_root` e quindi `_safe_path`. `cerca_testo` ricontrolla ogni file visitato (gas.py:3226). `write_file` passa da `_file_rel_root`. Esito: ok.
- `gas.py:1704`: con l'allowlist vuota `run_command` viene tolto dallo schema degli strumenti e il kernel lo nega. Esito: ok.
- `brains/claude_cli.py:572` (contesto): `claude -p` gira con `--tools ""`. Esito: ok.

**Altri strumenti controllati, come chiedevi**
- CRM e scrittore: nessuno ha strumenti propri o un'altra invocazione di `claude` con strumenti.
- Sottofondo: lancia un kernel figlio con gli stessi strumenti, quindi lo stesso recinto.
- Notte: usa il cervello forte con `--tools ""`; nessuna invocazione di `claude` con strumenti attivi.
- `modules/web`: non è collegato ai tool del kernel (nessun riferimento da gas.py) e `_valida_url` accetta solo http e https, niente `file://`.
- `manutenzione`: azioni fisse a enum, nessun percorso dal modello; quelle che cambiano Gas passano dalla firma.

**Rischi esclusi**
- `aggiorna_gas` (git pull + pip install) potrebbe eseguire codice arrivato su main. Non l'ho esaminato: richiede un merge su main e la firma dell'operatore, quindi esce dal perimetro della chiave.
- Un hard link alla chiave creato dentro il repo da un umano non è coperto dal test. Il modello non può crearlo: `write_file` crea solo file normali.
- Il Mac reale (sandbox assente, permessi) non è verificabile qui.

Memoria aggiornata (riga #914-MV) e committata in eb6dd8d1.

## VERDETTO: APPROVATO CON RISERVE

Review #915-MV del diff staged su claude/mani-voce-firma (PR #435). Sono 5 file del motore (cassetta, esecutore, firma e i due test), con 126 righe aggiunte e 7 tolte. Ho letto CLAUDE.md, stato_progetto.md (sezione mani-voce e firma) e la memoria. Nel diff non ci sono slicing della history né output dei tool simulati. Il cap delle 10 iterazioni e `_get_window` non sono toccati.

Elementi esaminati:

- `modules/sviluppo/cassetta.py:872` — `problema_chiavi()` viene chiamata prima di prenotare e di firmare. Se c'è un problema la cassetta risponde «Operazione negata» e la domanda resta viva. Nel log finisce solo il motivo, tagliato a 60 caratteri, senza percorsi. Rischio esaminato: la domanda viene consumata in silenzio. Il test che vuole la `.pub` assente torna rosso col mutante senza il controllo (`h.scritti` non vuoto), e lo stesso test verifica che la domanda resti viva. — ok
- `modules/sviluppo/firma.py:132` — `problema_chiavi`: tre blocchi distinti (la libreria mancante con ImportError, la privata, il confronto delle chiavi pubbliche in Raw). Restituisce sempre un testo o None, quindi è fail-closed: in ogni caso diverso dal «tutto a posto» la risposta è un diniego. Rischio esaminato: un'eccezione che scappa. Il primo import intercetta solo ImportError: un errore di altro tipo durante l'import (libreria nativa rotta) uscirebbe dalla funzione. Lo prende comunque il try/except Exception esterno di `rispondi_merge` (`modules/sviluppo/cassetta.py:917`), quindi non c'è crash. Il «Mai eccezioni» del docstring è un po' troppo forte. — riserva cosmetica
- `modules/sviluppo/firma.py:199` — tolleranza `t < dopo - ANTICIPO_MAX` verso il passato. Rischio esaminato: un comando firmato prima dell'ESITO e incollato dopo. Ogni COMANDO v2 già pubblicato prima dell'ultimo ESITO ha il nonce in `nonce_visti` (`modules/sviluppo/esecutore.py:249`), quindi una copia la ferma il nonce, come garantisce il test della #913. Nella finestra di 5 minuti entrano solo le firme mai pubblicate, e quelle esistono solo nella memoria della cassetta sul Mac, che prenota un solo comando per domanda. Gli altri casi:
  - un NO entrato così blocca il merge, cioè sbaglia dalla parte sicura;
  - un MERGIA vale solo per lo stesso repo, issue, PR e SHA;
  - se l'ESITO nuovo ha righe RISERVA, `propone_merge` è falso e non si mergia.

  Il residuo è accettabile: lo stesso SHA può essere mergiato anche se il testo dell'ESITO nuovo è diverso. Il mutante senza `- ANTICIPO_MAX` fa diventare rosso `test_tolleranza_orologio_anche_verso_il_passato_bot_435_v1`. — ok
- `modules/sviluppo/firma.py:108` — `_privata` fa resolve() e rifiuta un file dentro il repo anche in lettura. Il mutante con `if False` fa diventare rosso il test. Il file temporaneo creato dal test in `modules/sviluppo/` viene tolto nel `finally`, e dopo l'esecuzione non ne è rimasto nessuno. — ok
- `modules/sviluppo/esecutore.py:414` — la traccia «chiave pubblica» in `non_ora`. Non è ridondante: `decidi_merge` esce prima (`modules/sviluppo/esecutore.py:229`) senza la parola «ignorato». Il mutante senza la condizione fa diventare rosso il test nuovo. — ok
- `tests/test_unit_cassetta.py:34` — la fixture `env` sostituisce `firma.CHIAVE_PUBBLICA` col monkeypatch. Rischio esaminato: nasconde il test che vuole la `.pub` del repo assente. Non lo nasconde: `test_chiave_pubblica_del_repo_oggi_assente_quindi_niente_merge` (`tests/test_unit_cassetta.py:1471`) non usa `env`, e in conftest nessuna fixture autouse tocca `CHIAVE_PUBBLICA`. C'è anche `tests/test_unit_esecutore.py:605`, che fissa il percorso reale. — ok
- `tests/test_unit_cassetta.py:1461` — il test senza cryptography controlla bene la cassetta, ma per `main` asserisce solo il codice di uscita 1. Un mutante senza il ramo `except ImportError` di `main` (`modules/sviluppo/firma.py:214`) passerebbe lo stesso, perché il ramo generico restituisce anch'esso 1. Manca un controllo con capsys sul testo «cryptography». — riserva cosmetica

Esecuzione: `tests/test_unit_esecutore.py` più `tests/test_unit_cassetta.py` danno 254 test verdi. I tre mutanti fatti a mano sono tutti rossi e dopo ho ripristinato i file: il diff staged è invariato.

Riserve (entrambe cosmetiche, da tracciare in stato_progetto.md):
1. R-915MV-1: il test di `main` senza cryptography non controlla il messaggio, quindi il ramo ImportError di `main` non è coperto da un test che morde.
2. R-915MV-2: il docstring «Mai eccezioni» di `problema_chiavi` è troppo forte. Un errore all'import che non sia ImportError esce dalla funzione; oggi lo prende il try esterno di `rispondi_merge`.

Rischio escluso: non ho verificato il comportamento reale sul Mac con cryptography davvero assente o rotta, né con orologi sfasati davvero tra il Mac e il runner dell'esecutore. In dev non si riproduce: l'ho simulato solo con `sys.modules` e con i timestamp dei test. Non ho rilanciato le suite `esiti`, `verifica_bot` e `telegram_voce` (il dato dei 1080 test verdi è dell'agente).

Memoria: ho scritto la riga contatore #915-MV e una lezione, poi ho committato con `scripts/commit_memoria_revisore.sh` (713719f6). File: /home/user/Gas/.claude/agents/memoria_revisore.md

## §5 DELTA TEST DEL MOTORE

- `tests/test_unit_esecutore.py`: 66 (#420) → 89 (5b58f6b7, firma) → 92 (605ff7e5); `tests/test_unit_cassetta.py`: 154 → 159 → 162.
- Su 605ff7e5: esecutore + cassetta + esiti + verifica_bot + telegram_voce `1080 passed`; revisore #915-MV: esecutore + cassetta 254 verdi, tre mutanti rossi.
- Su 5b58f6b7: esecutore + cassetta + esiti + verifica_bot + telegram_voce `1073 passed` (revisore #912-MV); esecutore `89 passed` (#913-MV, mutazione del fix nonce: rosso).
- Merge di main: esecutore + cassetta + verifica_bot + esiti `970 passed` (#907-MV); `872 passed` dopo i merge a cascata (#909/#910-MV).

## §6 STATO CI

- #419 (head remoto 6daa889d): verifica-bot failure (ve #419 V-1, chiusa dalla #428 ora su main); il riallineamento locale non è ancora pushato.
- #420 (49ce5430) e #421 (fc693d14): CI verde, verifica-bot neutral (al 30/11).
- #435 (6b0fe026): primo giro del bot cancelled per doppio avvio.
- #435 su 63e4e0cd (fbfba968, d6540321, 63e4e0cd pushati insieme): CI run 46778959110 in_progress alla scrittura; verifica-bot run 46778962246 success (check neutral, APPROVATO CON RISERVE).
- 713719f6 e 605ff7e5 (riserve di #435) e questo commit di fine-task: run non ancora disponibile alla scrittura dell'handoff.

## §7 RISERVE APERTE

- #435: bot V-1/V-2 e ve V-2 CHIUSE in 605ff7e5. Aperte: R-915MV-1 e R-915MV-2 cosmetiche (test di `main` senza cryptography guarda solo l'uscita; docstring troppo forte), ve #435 V-3 bassa (domande di prima del deploy senza SHA), ve #435 V-1 (ramo impilato e report da riallineare a main: si chiude col riallineamento).

- Firma (#911–#913-MV): R-911MV-1/2 e R-912MV-1 CHIUSE; R-911MV-3: il test che vuole la chiave pubblica assente va aggiornato nella PR della chiave vera. Limite dichiarato: checkout dell'esecutore riscrivibile. Chiave privata illeggibile al modello anche sul Mac: verificato e fissato da un test (#914-MV).
- R-908MV-1 BASSA: bacheca fuori da MACCHINA_BOT, mitigata solo dal prompt.
- R-896MV-2 superata dalla firma (login uguali ora ammessi).

- **Verifica esterna #419 V-1 (gravità media), APERTA:** il prompt dell'esecutore non è in `MACCHINA_BOT` (`scripts/bot_esito.py`): una PR che lo cambia avrebbe `success` dal bot invece di `neutral`. Da chiudere prima di attivare F5; fuori da questa chat.
- ve #419 V-2 e V-4 CHIUSE; V-3 (vive oltre il tetto tenute tutte) dichiarata nel piano.
- Cosmetiche #905-MV CHIUSE in 8c8eb166. Cosmetiche #906-MV: il log non dice il numero della issue; da riga di comando il warning va su stderr.

- CHIUSE in questo ramo: bot #417 V-1, R-901MV-1/2, ve #417 V-1 (SHA fullmatch), bot #418 V-1 e ve #418 V-1 (potatura), ve #418 V-2 (perimetro, gravità media), ve #418 V-3 (app dei check).
- Aperte, basse: ve #417 V-2 (l'esecutore si fida del campo BOT dell'ESITO: da riprovare con F5 attiva); ve #417 V-3 (un PRESA di chiunque fa saltare la issue: prudente, lasciato); ve #418 V-4 (due login diversi: decisione dell'operatore).

- R-899MV-1 CHIUSA in e1813f1e (DOMANDE_MAX 1000). R-881MV-1 CHIUSA (pagina precedente riletta; oltre PAGINA cancellazioni fra due letture resta scoperto, limite accettato).
- Cosmetica #900-MV: nel test il 100 del tetto giornaliero è scritto a mano.

- R-896MV-1 e R-896MV-2 CHIUSE in dc93f942 (SHA nell'ESITO; login uguali = niente merge, prerequisito nel piano §7).
- Cosmetica #897-MV: un MERGIA su un ESITO senza SHA viene saltato in silenzio da `comando_merge` (il prompt impone lo SHA).
- Cosmetiche #896-MV ancora aperte: se l'ESITO «mergiata» non si scrive dopo un merge riuscito la issue resta aperta e l'operatore non viene avvisato.
- Bot #416 su 1f0d8538: V-1 CHIUSA in ad289dcf; V-2/V-3 cosmetiche sui report (aggiornati qui).
- Verifica esterna #416: V-2 BASSA (sul Mac il «sì» non riconosce chi parla, e anche il testo scritto del client chiede conferma: dichiarato nel piano §6); V-3 BASSA (la #416 va mergiata dopo la #415).
- Bot #415 su 5284e098: V-1 e V-3 cosmetiche sull'handoff della #415; V-2 CHIUSA in dc93f942.

- Cosmetiche #894/#895-MV: i turni che escono prima del controllo non fanno cadere la domanda di conferma; il test del gruppo prova solo il caso negativo; sul Mac un «sì» detto nella stanza entro 60 s conferma (rischio accettato, nel piano §6).
- R-894MV-1 CHIUSA in baf4b0a6 (la conferma vale solo dallo stesso mittente).
- Bot #415 su 34430330 (note basse, in F5): COMANDO solo dal login di Gas; «no N» senza domanda; «una volta sola» per domanda e non per PR; kernel.root None sul testo del Mac.

- Bot #415 su 4991d780: V-1 (mittente non controllato, gravità media) CHIUSA in 005f87c6 (from.id ammesso, niente inoltri, vocali rifiutati di default); V-4 BASSA chiusa (domanda su disco subito). Aperte per scelta: V-2 BASSA («no 3» riceve la risposta fissa anche senza domanda: più sicuro del modello), V-3 BASSA (test che legge il sorgente; la guardia AST copre lo stesso punto).
- Nota #891-MV: in una chat di gruppo ammessa anche lo user id dell'operatore deve stare in TELEGRAM_ALLOWED_IDS, altrimenti i suoi comandi vengono rifiutati (fail-closed).

- Verifica esterna #415 V-1 BASSA — «mergia N» vale anche da vocale Telegram trascritto (decide l'operatore: escludere i vocali o chiedere conferma scritta). V-2 BASSA: la #415 contiene #411/#412/#414, si mergia dopo di loro. V-3 BASSA: il merge vero dipende da F5.
- Chiuse dal bot #415: V-1 (scadenza di 7 giorni; lo stato della PR lo ricontrolla F5, regola nel piano), V-2 (merge mai al modello sul Mac, anche nel seguito e da testo scritto), V-3 (test sulla regola nel prompt).
- Cosmetiche #890-MV: domande scadute non pulite; «no 12» scritto dal Mac riceve la frase fissa; test che taglia il sorgente a stringhe.

- R-889MV-1 e R-892MV-1 CHIUSE in a9af5afa: con codice 0 o 5xx la prenotazione resta (niente secondo comando opposto). Regola per F5 nel piano: si mergia solo se tutti i COMANDO dopo l'ultimo ESITO sono MERGIA per la stessa PR (da scrivere nel prompt dell'esecutore).
- Cosmetiche #893-MV: con un 5xx il messaggio dice «nessuna risposta»; docstring del test cita solo lo 0.
- Cosmetiche #888/#889-MV: «mergia» subito dopo l'avviso rifiutato finché il controllo non scrive lo stato (basta riprovare); «no 3» intercettato; file dei comandi illeggibile → «non ti ho chiesto / già risposto»; COMANDI_MAX 200.
- Chiuse da F4: R-883MV-1 (PR ricordata solo dopo l'avviso), R-873MV-1 (merge solo per la PR della domanda), R-888MV-1/2.

- Limite dichiarato (verifica esterna #414 V-2): un numero sentito male a voce annulla la richiesta sbagliata, senza conferma (si riapre a mano togliendo `annullata`).
- Verifica esterna #414 V-4 COSMETICA: gli esiti si credono sulla parola dell'autore ammesso; il merge vero lo decide §10 (F4/F5).
- Note minori #887-MV: «annulla la richiesta numero dodici per favore» va al modello; «annulla la richiesta di.» riceve la risposta fissa.
- Chiuse da F3b: R-873MV-1 per la voce (frase solo con parti fisse), R-884MV-1 (file dei letti a voce con un solo scrittore), R-884MV-2 (test), ve #412 V-2 (avviso «scrivimi o dimmi», annullo dai vocali), bot #412 V-1 (sospesi scartati tolti).
- Cosmetiche #885-MV: due richieste a voce in parallelo possono ridire un esito una volta; file dei letti illeggibile → si ridicono al massimo 5 esiti.

- Verifica esterna #412 V-1 BASSA del bot (commento modificato non riletto): regola per F5, un ESITO è sempre un commento nuovo (nel docstring).
- R-881MV-2 COSMETICA — rilettura inutile con commenti multipli esatti di 100; ⪡⪢ ⋘⋙ non coperte nelle citazioni.
- R-877MV-2 COSMETICA — virgolette simili non tutte coperte (in parte chiusa da F3).
- Bot della #411: V-1 BASSA (§0 del suo handoff fermo a #874-MV), V-2 COSMETICA (descrizione, aggiornata).
- Classificatore del bot (`scripts/bot_esito.py` `_gravita_nel_testo`): falso rosso sulla #411 per una parola di gravità dentro una citazione; macchina del bot, decide l'operatore.
- R-870M-1 BASSA — numeri di review doppi fra chat (da qui suffisso -MV).
- Cosmetica U+200D — emoji composte spezzate.

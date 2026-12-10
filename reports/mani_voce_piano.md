# Mani alla voce — piano (2026-11-25)

> Richiesta dell'operatore (25/11, via M1): con un comando vocale («Hey Jarvis, …») Gas fa partire
> un compito complesso in autonomia e, a fine lavoro, avvisa l'operatore con cosa ha fatto, il
> risultato e gli esiti dei controlli (revisore, CI, bot, verifica esterna), così che lui decida
> se mergiare. Il merge resta suo, salvo la regola di merge autonomo (CLAUDE.md §10).
> Stato: **F2 fatta** (`modules/sviluppo/esiti.py`, PR #409 mergiata il 26/11); **decisioni dell'operatore
> arrivate il 26/11** (§5): F1 rifiutata, compensazioni in §4bis; prossime F2-bis (riserve basse), F3,
> F4, F5 in quest'ordine. Sotto-chat di M1.

## 1. Cosa esiste (verificato nel codice il 25/11)

| Pezzo | Dove | Cosa fa | Limite |
|---|---|---|---|
| `in_sottofondo(compito)` | `gas.py` `_in_sottofondo`, `modules/sottofondo/` | A voce mette il compito in coda e lo lancia in un processo separato (`gas.py sottofondo <id>`), solo col cervello forte, uno alla volta, ripresa dopo un crash. Alla fine avviso Telegram «Ho finito … » con la risposta (max 700 caratteri); al turno a voce successivo Gas legge i compiti finiti (max 250 caratteri ciascuno). | Solo compiti «dentro Gas» (ricerche, CRM, web). Niente sviluppo di codice. |
| `richiedi_sviluppo(titolo, descrizione)` | `gas.py`, `modules/sviluppo/richieste.py` | Apre una issue con l'etichetta `da-gas` nel repo PRIVATO delle richieste (`GAS_RICHIESTE_REPO`), token dedicato solo Issues, tetto 20/giorno, rifiuta se il repo non è privato. | Nessuno la raccoglie da solo: oggi la legge M1 a mano. Al cancello è `UNCERTAIN` → **parte senza firma, anche a voce**. |
| Voce | `modules/voice/server.py`, `clients/voice/ascolto.py` | «Hey Jarvis» dal Mac (PR #405); lettura dei compiti in sottofondo finiti all'inizio del turno. | — |

**Punto 4 (compiti non di sviluppo) — esito della verifica:** il percorso voce → `in_sottofondo` →
processo separato → avviso Telegram con la risposta → lettura a voce al turno dopo **c'è già ed è
coperto dai test** (`tests/test_unit_sottofondo.py` + `tests/test_unit_richieste.py`: 154 passati
in questo container dopo `pip install -r requirements.txt`). Non ho trovato buchi da chiudere nel
codice, quindi **non ho cambiato niente** (e `modules/sottofondo/` è della sotto-chat R7). Manca solo
la prova vera sul Mac, che posso fare solo con l'operatore (vedi §6, punto 1).

## 2. Cosa manca

1. **Esecutore delle richieste di sviluppo**: chi prende le issue `da-gas` nuove e fa il lavoro come
   una chat di sviluppo (branch, revisore, test, PR con `verifica`, verifica esterna, giri finché è
   verde).
2. **Avviso di fine lavoro** con PR, CI, verdetto del bot (con i finding che bloccano il merge), verifica
   esterna e la domanda «vuoi che mergi?».
3. **Risposta dell'operatore** («mergia #N» / «no») da voce o Telegram, che arriva a chi mergia.
4. **Un via libera umano** fra la voce e il lavoro: oggi chiunque parli vicino al microfono (TV,
   ospite, audio riprodotto) può aprire una richiesta, e con l'esecutore la richiesta diventa lavoro
   vero e spesa vera.

## 3. Disegno proposto (il più semplice e sicuro)

Un'unica «cassetta delle lettere»: **la issue nel repo privato delle richieste**. Tutti i messaggi
fra Gas (sul Mac) e l'esecutore (nel cloud) passano da lì, come commenti. Niente segreti nuovi
nel cloud.

```
voce ──▶ Gas (Mac) ──richiedi_sviluppo──▶ issue `da-gas`
                          └──▶ Telegram SUBITO: «accodata #N; se non è tua: annulla richiesta N»
operatore «annulla richiesta N» ──▶ Gas ──▶ issue chiusa con `annullata`
esecutore (cloud, ogni ora 8-22, max 2/giorno) ──issue `da-gas` aperte, senza `annullata`, vecchie ≥30 min──▶ branch, revisore, PR, CI, bot, verifica esterna
esecutore ──commento «ESITO» (formato fisso)──▶ issue
Gas (Mac) ──legge i commenti nuovi──▶ Telegram + voce: «ho fatto X, PR #N, CI verde, bot: …, vuoi che mergi?»
operatore «mergia 412» (Telegram, o voce + firma) ──▶ Gas ──commento «MERGIA #412»──▶ issue
esecutore (scatto dopo) ──ricontrolla §10 (PR aperta, CI, bot, conflitti)──▶ merge ──▶ commento «MERGIATA» ──▶ avviso
```

**Perché il commento sulla issue e non Telegram diretto dal cloud:**
- il token del bot Telegram resterebbe nell'ambiente cloud (condiviso fra le sessioni): un segreto
  in più, fuori dal Mac, che può scrivere all'operatore a nome di Gas;
- con la issue l'esecutore non ha bisogno di NIENTE di nuovo: Gas ha già il token dedicato che
  legge e scrive le issue; l'avviso parte dal Mac col tetto e i filtri che `avvisa_operatore` già
  ha;
- la issue resta come registro: richiesta, via libera, esito, decisione di merge, tutto in un posto.
- Contro: l'avviso arriva solo quando Gas sul Mac è acceso e controlla (ritardo di qualche minuto).

### Le fette, in ordine

| # | Fetta | Tocca | Rischio | Serve il via? |
|---|---|---|---|---|
| F1 | ~~**Via libera a voce**~~ — **RIFIUTATA dall'operatore il 26/11**: a voce `richiedi_sviluppo` resta senza firma; al suo posto le compensazioni di §4bis. | — | — | — |
| F2 | **Formato fisso dei commenti** (`ESITO`, `MERGIA #N`, `NO #N`; `MERGIATA` si aggiunge in F5) e parser stretto in `modules/sviluppo/` (righe con chiave fissa, numero di PR intero, niente testo libero eseguito). Solo codice + test, nessuna credenziale. | `modules/sviluppo/`, `tests/` | basso | no |
| F2-bis | **Riserve basse di F2** chiuse prima di F3: testi liberi solo tra «» dopo le parti fisse (R-864-3), niente domanda di merge con righe RISERVA (finding che bloccano il merge), invisibili Default_Ignorable e testi senza nulla di visibile, «mergia N» solo ASCII. | `modules/sviluppo/`, `tests/` | basso | no |
| F3 | **Gas avvisa e legge gli esiti** (fatta il 26/11, `modules/sviluppo/cassetta.py`): avviso su Telegram APPENA una richiesta viene accodata, con «annulla richiesta N»; «annulla richiesta N» da Telegram (prima del modello, solo da messaggio nuovo) chiude la issue con `annullata`; ogni `GAS_RICHIESTE_CONTROLLO_MIN` minuti (default 5) il bot legge i commenti nuovi, prende solo gli ESITO validi di autori in `GAS_RICHIESTE_AUTORI` (vuoto = niente) su issue `da-gas`, e manda la frase all'operatore; ricorda la PR per cui la domanda di merge è stata fatta davvero (R-873MV-1, per F4). La lettura **a voce** degli esiti è rimandata a F3b. | `modules/sviluppo/`, `modules/telegram/bot.py`, `gas.py`, `.github/workflows/ci.yml` | medio | sì (dato il 26/11) |
| F3b | **Esiti letti a voce e annullo a voce** (fatta il 26/11): al primo turno a voce dopo l'arrivo Gas dice una frase corta con SOLO parti fisse (numero, stato, PR, controlli: niente testo libero dell'esecutore, R-873MV-1), al massimo 2 per turno, ultime 24 ore, segnate dette solo dopo la consegna; «annulla richiesta N» vale anche detto al microfono del Mac (dopo la parola di attivazione, mai nel seguito) e da un vocale Telegram; l'avviso dice «scrivimi o dimmi». | `modules/voice/server.py`, `modules/telegram/bot.py`, `modules/sviluppo/` | basso | no |
| F4 | **Risposta dell'operatore** (fatta il 26/11): «mergia N» / «no N» su Telegram (scritto o vocale dalla chat dell'operatore), prima del modello e solo da messaggio nuovo; vale SOLO se N è la PR per cui Gas ha chiesto davvero il merge (R-873MV-1) e una volta sola; la PR si ricorda solo dopo che l'avviso è partito (R-883MV-1); Gas scrive sulla issue il commento a formato fisso `MERGIA #N` / `NO #N` e il merge vero lo fa l'esecutore (F5) con §10. Al microfono del Mac il merge NON vale («confermamelo su Telegram»): l'audio della stanza non fa mergiare. Il modello non dice mai di aver annullato o mergiato (regola nel prompt). La domanda scade dopo 7 giorni da quando Gas l'ha fatta (bot #415 V-1). Al client del Mac anche il testo scritto passa dall'annullo e dal rifiuto del merge prima del modello (bot #415 V-2). Comandi ricordati in `.gas_richieste_comandi.json` (un solo scrittore: il bot). | `modules/sviluppo/`, `modules/telegram/bot.py`, `modules/voice/server.py`, `gas.py` | medio | sì (dato il 26/11) |
| F5 | **Esecutore nel cloud** (29/11: costruito in versione fantasma, NON attivo, vedi §7): scheduled task (una sessione nuova a ogni scatto) con un prompt fisso nel repo (`.claude/esecutore_richieste.md`, lo cambia solo l'operatore). Ogni scatto: legge la bacheca, prende UNA issue `da-gas` aperta, senza `annullata` né esito e creata da almeno 30 minuti, controlla l'autore, lavora come una sotto-chat (tutte le regole di CLAUDE.md), scrive `ESITO`; poi gestisce i `MERGIA #N` rispettando §10. Regole fisse per i comandi: si mergia SOLO se tutti i `COMANDO` dopo l'ultimo `ESITO` della issue sono `MERGIA` per la stessa PR; un `NO` qualsiasi o comandi discordanti = niente merge (R-889MV-1, R-892MV-1, bot #415 su 99b50bc9; il Mac tiene comunque la prenotazione quando GitHub non risponde o dà 5xx). Questa regola va scritta anche nel prompt fisso `.claude/esecutore_richieste.md`; prima di mergiare ricontrolla che la PR sia aperta, non già mergiata, con CI verde e verdetto letto (bot #415 V-1: il token delle richieste del Mac non vede le PR). | trigger, ambiente cloud, accesso al repo delle richieste | **alto** (spesa ricorrente, lavoro autonomo) | sì |

Ordine deciso il 26/11: F2-bis, F3, F4, F5 (F1 rifiutata). F5 per ultima: prima si prova il giro a mano
(M1 o io facciamo da esecutore leggendo la issue), poi si automatizza.

## 4. Rischi e difese

**Iniezioni dalla voce.** La descrizione arriva da una trascrizione: chiunque vicino al microfono, o
un audio riprodotto, può dettarla. Difese:
- ~~F1: firma su Telegram~~ (rifiutata il 26/11): al suo posto avviso subito, annullo facile con
  30 minuti di attesa e tetto di 2 al giorno (§4bis);
- l'esecutore tratta la descrizione come richiesta dell'operatore **dentro i vincoli di sempre**:
  CLAUDE.md, perimetro di review, revisore, mai push su main, mai segreti nei file, mai toccare la
  macchina di controllo (hook, gate, bot, CI, `verifica_esterna.md`, `revisore.md`) né le
  credenziali; una richiesta che chiede queste cose → l'esecutore si ferma e scrive `ESITO: ferma` (con il motivo nel
  `RIASSUNTO`) invece di lavorare;
- l'esecutore lavora solo issue aperte con l'etichetta `da-gas`, senza `annullata`, con autore =
  l'account del token di Gas (o l'operatore); ignora le altre.

**Commenti falsi.** `MERGIA #N` vale solo se l'autore è l'account di Gas o l'operatore, e solo per una
PR che l'esecutore stesso ha aperto per quella issue. Il merge lo decide comunque §10: verdetto
testuale del bot sull'head, CI verde, nessun conflitto, PR ancora aperta. `MERGIA` su una PR con
riserve = il «sì» esplicito dell'operatore richiesto da §10 (va registrato nella PR).

**Spesa.** Ogni scatto della scheduled task è una sessione cloud che consuma l'uso dell'abbonamento
dell'operatore, anche quando non c'è niente da fare (lettura della bacheca + una chiamata). Il tetto
minimo di frequenza è di norma un'ora. Proposta: uno scatto all'ora solo nelle ore di lavoro
dell'operatore, e la sessione chiude subito se non c'è una issue col via libera. Un lavoro vero
costa quanto una sotto-chat di sviluppo. Tetto: al massimo N richieste lavorate al giorno.

**Accesso.** Questa sessione vede solo `gasss23/gas`; il repo delle richieste va aggiunto con
`add_repo`. Da verificare prima di F5: che le sessioni nate dalla scheduled task abbiano accesso a
tutti e due i repo e i permessi per aprire PR ed etichettarle `verifica`.

**Avvisi persi.** Se Gas sul Mac è spento, l'esito resta nella issue e arriva alla riaccensione.
Gli avvisi di esito hanno un tetto loro (F3): 5 per controllo e `GAS_RICHIESTE_ESITI_GIORNO` al
giorno (default 20), separato da quello di `avvisa_operatore`. Un ESITO è sempre un commento nuovo
(un commento modificato non si rilegge).

## 4bis. Al posto di F1: compensazioni (decisione dell'operatore del 26/11)

L'operatore ha scelto che a voce `richiedi_sviluppo` NON passi dalla firma su Telegram. Il rischio
resta: chiunque parli al microfono (o un audio riprodotto) può accodare lavoro e spesa. Al posto della
firma, tre difese, nessuna delle quali chiede un passo in più all'operatore quando la richiesta è sua:

1. **Avviso subito (F3).** Appena la issue è creata, Gas manda su Telegram: «Ho accodato la richiesta
   #N «titolo» (arrivata a voce). Se non è tua, rispondi «annulla richiesta N»». Così una richiesta non
   sua l'operatore la vede in pochi secondi, non a lavoro finito.
2. **Annullare è facile (F3) e c'è il tempo per farlo (F5).** «annulla richiesta N» su Telegram →
   Gas chiude la issue con l'etichetta `annullata`. L'esecutore non tocca issue chiuse né `annullata`,
   e non parte su una issue creata da meno di **30 minuti** (finestra per annullare).
3. **Tetto duro (F5).** L'esecutore lavora al massimo **2 richieste al giorno**; le altre restano in
   coda per i giorni dopo. Il tetto lato Gas (`GAS_RICHIESTE_MAX_GIORNO`, oggi 20 issue al giorno)
   resta come limite alle issue create.

Limite dichiarato (verifica esterna #414 V-2): l'annullo a voce dipende dalla trascrizione. Un numero
sentito male (2 al posto di 12) annulla la richiesta sbagliata, senza conferma. Difese: vale solo per
issue aperte `da-gas` nel repo privato, solo con la frase intera e un numero in cifre, e la risposta
ripete il numero («Richiesta #N annullata»); una richiesta annullata per sbaglio si riapre a mano su
GitHub togliendo l'etichetta `annullata`. Un numero detto in lettere riceve «mi serve il numero in
cifre» invece di andare al modello.

Restano valide le difese di §4 sui contenuti: l'esecutore non tocca mai macchina di controllo e
credenziali, e una richiesta che lo chiede finisce con `ESITO: ferma`.

## 5. Decisioni dell'operatore (26/11, via M1: «ok tutto tranne punto 1»)

1. F1: **NO** (compensazioni in §4bis).
2. Canale: **issue + Gas sul Mac** che legge i commenti e li gira su Telegram e voce; niente token
   Telegram nel cloud.
3. F5: **ogni ora dalle 8 alle 22**, **max 2 richieste al giorno** (le altre in coda), **sempre
   cervello forte**.
4. Con `MERGIA #N` **mergia l'esecutore stesso**, rispettando CLAUDE.md §10 (verdetto letto davvero,
   CI verde, nessun conflitto).

### Proposte originali (25/11), per memoria



1. **F1:** a voce, `richiedi_sviluppo` passa dalla firma su Telegram? (proposta: sì).
2. **Canale dell'avviso:** commento sulla issue letto da Gas sul Mac (proposta) oppure Telegram
   diretto dal cloud col token del bot come segreto dell'ambiente.
3. **F5 — scheduled task:** frequenza e ore (proposta: ogni ora, 8–20, giorni feriali), tetto di
   richieste lavorate al giorno (proposta: 2), modello (proposta: quello delle sotto-chat).
4. **Cosa l'esecutore NON può fare mai**, oltre a quanto sopra (proposta: niente macchina di
   controllo, niente credenziali, niente dipendenze nuove senza dirlo nell'esito).
5. **Merge:** con `MERGIA #N` mergia l'esecutore allo scatto successivo (proposta), oppure resta M1.

## 6. Cosa serve dall'operatore (quando si arriva lì)

1. Prova del punto 4 sul Mac: dire «Hey Jarvis, fai in sottofondo una ricerca su …», aspettare
   l'avviso su Telegram e controllare che contenga il risultato.
2. Per F5: aggiungere il repo delle richieste alla sessione/ambiente (lo chiedo io con `add_repo`,
   lui approva) e approvare la scheduled task.

## 6. Decisioni del 29/11 (delegate dall'operatore a M1)

1. **Annullo a voce CON conferma** (fatto, ramo `claude/mani-voce-conferma`): a voce (microfono del Mac, vocale Telegram) «annulla richiesta N» non annulla subito. Gas ripete numero e titolo e chiede «sì». Vale solo un «sì» nel turno successivo (la domanda si consuma a ogni turno del canale), entro 60 secondi, dal mittente ammesso (su Telegram anche scritto). Sul Mac il «sì» vale anche nel seguito, senza parola di attivazione, ma nel seguito non si apre mai un annullo nuovo. Domande in memoria, una per canale: un riavvio le dimentica. Su Telegram scritto l'annullo resta immediato. Limiti dichiarati (revisore #894/#895-MV): i turni che escono prima del controllo (su Telegram `/clear`, `/notte`, `/compito`; sul Mac «pausa», la sola parola di attivazione, la trascrizione fallita, il tetto orario) non fanno cadere la domanda, quindi un «sì» subito dopo, entro 60 secondi, conferma ancora; sul Mac un «sì» detto nella stanza entro 60 secondi da un annullo chiesto conferma (rischio accettato: Gas ha appena ripetuto numero e titolo, e l'annullo si riapre a mano).
2. **«mergia N» dai vocali Telegram: tenuto.** Vale solo per la PR della domanda attiva; la risposta riporta il titolo della richiesta (il titolo della PR non si legge col token delle richieste, che vede solo le issue).
3. **Merge a voce dal microfono del Mac: NO**, resta com'è.
4. **F5 in versione fantasma**: costruito tutto, attivazione domattina dopo l'ok dell'operatore (vedi §7).


## 7. F5 in versione fantasma (29/11): cosa c'è e come si attiva

**Cosa c'è (ramo `claude/mani-voce-f5`, NON attivo):**
- `.claude/esecutore_richieste.md`: il prompt fisso dell'esecutore (lo cambia solo l'operatore). La scheduled task manda solo «Applica .claude/esecutore_richieste.md».
- `modules/sviluppo/esecutore.py`: le regole deterministiche, eseguite dalla sessione con `python -m modules.sviluppo.esecutore merge` e `... scegli`. La sessione segue l'output e non decide da sé:
  - finestra 8-22, ora di Roma;
  - tetto di 2 richieste al giorno, contate dai commenti PRESA;
  - attesa di 30 minuti dalla creazione, il tempo per annullare;
  - solo issue aperte `da-gas`, non `annullata`, create dal login di Gas, senza PRESA né ESITO;
  - solo issue con la RICHIESTA firmata dal Mac valida per il titolo e il corpo di adesso (revisione di sicurezza #435 V-2);
  - merge solo se TUTTI i COMANDO firmati dopo l'ultimo ESITO sono MERGIA per la PR dell'esito e rispondono all'id di quell'ESITO (V-5); QUALUNQUE NO leggibile dopo l'ultimo ESITO, firmato o no, blocca (V-4);
  - poi CLAUDE.md §10 sulla PR viva: aperta, `mergeable_state` clean, ramo `claude/richiesta-<N>-…` di `Gasss23/Gas` (V-6), unit-suite e handoff-check success, verifica-bot SOLO success (V-6: le PR della macchina del bot, che prendono neutral, le mergia l'operatore fuori da questo flusso), nessun commit dopo l'ESITO.
- `ESITO: mergiata` nel formato fisso (`esiti.py`): scritto dopo il merge, non fa mai la domanda di merge. A voce Gas dice «è mergiata».
- `tests/test_unit_esecutore.py` (in CI).

**Firma dei COMANDO (decisione dell'operatore del 2/12, sostituisce i «due login diversi», R-896MV-2).** Ogni `MERGIA #N` / `NO #N` che Gas scrive sulla issue è un COMANDO v2 firmato Ed25519 con la chiave privata che sta SOLO sul Mac (`~/.config/gas/comandi_ed25519`, permessi 600). Il messaggio firmato contiene repo, issue, comando, PR, SHA della PR scritto nell'ESITO, id del commento ESITO a cui si risponde, ora e un nonce casuale. L'esecutore accetta un COMANDO solo se la firma è valida con la chiave pubblica del repo (`modules/sviluppo/chiave_comandi.pub`, dentro il perimetro di review e in MACCHINA_BOT), se SHA, repo, issue e PR sono quelli giusti, se risponde all'ULTIMO ESITO (revisione di sicurezza #435 V-5: niente copie fra cicli, niente limite all'indietro sull'ora), se l'ora non è nel futuro ed è entro 7 giorni, e se il nonce non è già usato. Un NO leggibile blocca sempre, anche senza firma (V-4). Anche la RICHIESTA è firmata: subito dopo la creazione Gas scrive un commento RICHIESTA con la firma su repo, numero e impronta sha256 di titolo e corpo; l'esecutore prende solo issue con questa firma valida e corpo non modificato (V-2). A voce (vocale Telegram) anche «mergia N» / «no N» chiede «sì» entro un minuto, come l'annullo; scritto resta senza conferma (V-7). I file di stato della cassetta (`.gas_richieste_esiti`, `.gas_richieste_comandi`, `.gas_richieste_letti_voce`) sono fuori dalla portata del modello e al livello 3 del cancello (V-3). Tutto il resto si ignora e si scrive nel motivo. Senza chiave pubblica nel repo non si mergia niente. Con un solo account GitHub (login di Gas uguale a quello dell'esecutore) la firma impedisce all'esecutore di scrivere un COMANDO o una RICHIESTA validi; con login diversi il filtro sull'autore resta come difesa in più.

**LIMITE (revisione di sicurezza #435 V-1, parole del revisore):** la firma ferma gli errori di un esecutore che segue il prompt; un esecutore ingannato può mergiare da solo qualunque PR con i check verdi; la barriera è il ruleset. Il controllo della firma sta nel codice che la sessione sceglie di eseguire: chiunque abbia scrittura su `Gasss23/Gas` (l'esecutore cloud, ogni sessione Claude Code dell'operatore, il token `gas-agente`) può mergiare una PR con i tre check verdi via `gh api -X PUT .../merge` senza nessun COMANDO, perché il ruleset `main-lock` ha `bypass_actors` vuoto e 0 approvazioni. Il caso realistico non è un esecutore che riscrive i file del checkout, ma uno INGANNATO da testo che legge (richiesta, codice, log della CI, pagine web): gli basta chiamare l'API. Con un solo account non resta nemmeno l'autore a distinguerlo dall'operatore. Per una barriera vera vedi il passo 0 qui sotto. Anche per le richieste (R-920MV-1): la firma della RICHIESTA prova chi l'ha creata, non che valga ancora; lo stato aperta/chiusa, l'etichetta `annullata` e i commenti PRESA/ESITO non sono firmati. Con un solo account, chi ha il token (anche un esecutore ingannato) può togliere `annullata` e riaprire una richiesta annullata dall'operatore, o cancellare PRESA ed ESITO di una richiesta finita e farla ripartire. Il passo 0 da solo NON basta quando un MERGIA firmato c'era già (4ª revisione di sicurezza G1): chiudere e riaprire la issue, annullarla e poi togliere l'etichetta, o mettere un ESITO «tappo» e poi toglierlo fa tornare valido quel MERGIA; per questo un «no N» e un «annulla» scrivono il NO sulla richiesta comunque (vedi sotto). La ripartenza del lavoro resta possibile a chiunque abbia scrittura sul repo delle richieste, anche con due login diversi (R-921MV-1), e cancellare i PRESA aggira anche il tetto di 2 al giorno, che si conta proprio dai PRESA. La firma della RICHIESTA prova «creata da Gas sul Mac», non «chiesta dall'operatore»: Gas la firma a ogni chiamata del modello a `richiedi_sviluppo` (anche nei compiti in sottofondo), libera a finestra pulita e alla firma dell'operatore se nel turno c'è input esterno; restano il cancello, l'avviso su Telegram e i 30 minuti per annullare (2ª revisione di sicurezza #435). Seconda revisione di sicurezza (4/12), chiusa: il «mergia N» vale solo per la versione che l'operatore ha letto (SHA corto nell'avviso e nel «Fatto»; a voce il «sì» vale solo se la domanda non è cambiata; a testo, dopo un secondo avviso per la stessa PR serve «mergia N <sha7>», N-1; sostituito dalla terza revisione); `scegli` dà titolo e corpo verificati e l'esecutore lavora solo su quelli, con `verifica N` prima dell'ESITO (N-2); niente domanda di merge e niente merge per issue senza RICHIESTA firmata (N-3); un «no N» dopo un «mergia N» si scrive sempre (N-4). Nota: una issue modificata su GitHub dopo la firma (anche un refuso) non parte più, e il motivo resta solo nel `motivo` dell'esecutore. Terza revisione di sicurezza (4/12): ogni avviso con domanda di merge porta un codice casuale nuovo di 5 caratteri, diverso dal precedente, e il «mergia N» si accetta solo con quel codice, sempre (lo SHA corto si falsificava, F1); a voce, se la domanda è cambiata, niente MERGIA: si risponde per scritto col codice. Un «no N» si scrive su TUTTE le richieste vive della PR; un «mergia N» con più richieste per la stessa PR si rifiuta come ambiguo, e una PR già proposta da un'altra richiesta aperta non riceve una seconda domanda, né la riceve una richiesta annullata o chiusa (F2). Il NO non scade con la domanda (F4); il diniego di un NO dice come fermare comunque con «annulla richiesta N». `cryptography` si carica in cima a `firma.py` e un test fallisce se un nome nella radice del repo ombreggia la libreria standard o `cryptography` (F5). `verifica N` dice «non valida» per una richiesta chiusa o annullata. LIMITE (F3): con un solo account chi ha il token può cancellare o modificare un NO già scritto; Gas ricontrolla i propri NO degli ultimi 8 giorni a ogni giro (dalla PR del passo 0bis: per coppia richiesta-PR, fino a 50), e se uno manca o non è più un NO per quella PR lo riscrive e lo dice all'operatore, ma fra la cancellazione (o modifica) e il ricontrollo (un giro della cassetta, 10 minuti dopo una riscrittura fallita) l'esecutore può mergiare se trova un MERGIA valido. Quarta revisione di sicurezza (4/12): un NO ferma sempre e comunque. «no N» si scrive su TUTTE le richieste con una domanda o un comando per la PR N degli ultimi 8 giorni, anche chiuse, annullate o con la domanda sostituita da un altro ESITO, senza controllare lo stato della issue; «annulla richiesta N» scrive anche un NO per ogni PR con un MERGIA dato su quella richiesta, anche se è già chiusa (G1). Gas ricorda gli SHA interi avvisati per ogni PR: un commit diverso da uno avvisato prima apre l'avviso con «VERSIONE NUOVA della PR #N»; stesse prime 7 cifre ma SHA diverso dà un allarme e nessuna domanda; avvisi, «Fatto» e voce mostrano 16 cifre di SHA; a voce niente MERGIA se negli ultimi 7 giorni c'è stato un altro SHA per la PR, anche già risposto; il codice di un avviso vecchio viene rifiutato con «la PR è cambiata dopo» (G2). La riscrittura di un NO si salva prima di scrivere; se fallisce si riprova dopo 10 minuti (G3, R-930MV-1). Se la issue viene bloccata (lock) un NO nuovo non si scrive: Gas lo dice («NON è scritto», «ATTENZIONE») ma non riprova da solo (R-930MV-2). Nel cancello di Gas i file di codice (.py, .pyc, .so, .pyd, .pth) con il nome di un modulo della libreria standard o di `cryptography`, in radice o dentro una cartella con quel nome, e tutto `modules/sviluppo/` sono al livello 3: mai scritti, nemmeno con la firma (G4); i file non di codice in cartelle come `email/` o `html/` restano scrivibili (verifica esterna #435 V-1). LIMITE (4ª revisione): l'ESITO, lo stato aperta/chiusa della issue e l'etichetta `annullata` non sono firmati: chi ha scrittura sul repo delle richieste può riaprire una richiesta o togliere un ESITO «tappo», e un MERGIA già firmato torna valido finché l'operatore non dice «no N» o «annulla richiesta N». LIMITE (5ª revisione di sicurezza, 4/12, tutte riserve basse): H1, il ricontrollo guardava solo gli ultimi 20 NO del registro (chiusa nella PR del passo 0bis: ora per coppia). H2, la finestra fra la cancellazione di un NO e il ricontrollo dura un giro della cassetta solo se Gas sul Mac è acceso: a Mac spento o in stop dura finché Gas non riparte, anche nelle ore in cui l'esecutore lavora. H3, con lo stato della cassetta non scrivibile un NO cancellato non veniva riscritto (chiusa nella PR del passo 0bis: tetto e NO riscritti tenuti anche in memoria del processo, e avviso; dopo un riavvio di Gas con lo stato ancora non scrivibile i NO già riscritti si ricontrollano dal primo id, quindi al più un NO in più per riavvio). H5, al livello 3 del cancello ci sono solo i nomi della libreria standard, di `cryptography` e `modules/sviluppo/`: una scrittura FIRMATA dall'operatore in codice che Gas carica (gas.py, brains/, modules/, o un modulo in radice col nome di una libreria di terze parti come openai.py) consegna la chiave privata a quel codice, perché gira nel processo che firma.

**Comandi dell'operatore dopo la #435 (6/12, bot #435 V-1 e bot #445 V-1/V-3):** «mergia N» accetta dopo il numero solo il codice esatto dell'ultimo avviso (5 caratteri del suo alfabeto); «no N» niente. Una forma più lunga («no 412 aspetta», «mergia 412 subito») per una PR con una domanda o un comando vivo non va mai al modello: il NO si scrive (a voce chiede «sì»), il MERGIA riceve una risposta fissa su come scriverlo. Per una PR senza domanda né comando («no 3 volte») resta una frase normale. LIMITE: un codice scritto male per una PR senza domanda viva va al modello come frase normale (nessun merge senza un comando firmato; R-939MV-2).

**SHA nell'ESITO (R-896MV-1):** un ESITO `pronta` scrive lo SHA del commit di testa della PR. Il merge parte solo se la testa viva è ancora quella, ed è fatto con `sha=` fissato. Un force-push o un commit nuovo dopo l'ESITO fermano il merge finché non arriva un ESITO nuovo.

**Passi per l'attivazione (li esegue M1, SOLO dopo l'ok dell'operatore):**
0. **Decisione dell'operatore, PRIMA di accendere F5 (revisione di sicurezza #435 V-1):** aggiungere al ruleset di main la regola «Restrict updates» con bypass solo per un attore dedicato (una GitHub App, o un workflow che gira da main e mergia solo dopo aver verificato il COMANDO firmato). Così l'esecutore e ogni altra sessione non possono più mergiare da soli. Costo: anche gli altri merge degli agenti (oggi `gasmerge --auto`, il merge di M1 dalla sessione) dovrebbero passare da quell'attore. È macchina di controllo: decide l'operatore; senza questa regola vale il LIMITE scritto sopra. Con il Restrict updates la barriera diventa il MERGIA firmato: per questo N-1 e N-3 della seconda revisione di sicurezza (versione letta, richiesta firmata) sono chiuse prima. N-1 è chiusa nel codice dal codice casuale della terza revisione (F1) insieme all'avviso «VERSIONE NUOVA» e alle 16 cifre di SHA della quarta (G2).
0bis. **Requisiti da chiudere PRIMA di mettere la chiave pubblica e accendere F5 (5ª revisione di sicurezza #435, PR separata):** H1 ricontrollare i NO per coppia (richiesta, PR) con un MERGIA nel registro degli ultimi 8 giorni, tutte, con avviso oltre il tetto; H3 riscrittura dei NO anche con lo stato non scrivibile (limite in memoria) e avviso «i tuoi no non sono controllati»; H4 al massimo un avviso all'ora per coppia (richiesta, PR) quando l'attaccante continua a cancellare; H6 ricordare le prime 16 cifre di ogni SHA avvisato finché la PR è aperta (o 30 giorni) e dare l'allarme anche su 16 cifre uguali. H2 e H5 restano dichiarate nel LIMITE. **Chiusi nella PR del ramo `claude/mani-voce-no-ricontrollo` (base: il ramo della #435):** H1 Gas difende per coppia (richiesta, PR) il NO più recente delle coppie con un MERGIA negli ultimi 8 giorni, anche se dopo il NO è arrivato un MERGIA nuovo (R-933MV-1: chi cancella l'ESITO nuovo e il NO farebbe tornare valido il MERGIA vecchio; riscrivere il NO al più blocca il merge), fino a 50 coppie per giro; oltre, un avviso; H3 con lo stato non scrivibile il NO si riscrive lo stesso, col tetto di 10 minuti tenuto in memoria del processo, e l'operatore riceve «non riesco a salvare lo stato della cassetta»; H4 la riscrittura resta a ogni giro, gli avvisi al massimo uno all'ora per coppia; H6 gli SHA avvisati si ricordano 30 giorni (100 per PR) e l'allarme vale su 7 cifre uguali, che comprendono le 16 mostrate.
1. Le PR #415–#421 sono mergiate (2/12); resta da mergiare la #435 (firma) col via dell'operatore.
1bis. **Chiavi della firma (sul Mac, una volta):** nella cartella di Gas lanciare `python gas.py firma-chiavi`. Scrive la chiave privata in `~/.config/gas/comandi_ed25519` (permessi 600, non va mai copiata altrove) e stampa la chiave pubblica: va messa, una riga sola, in `modules/sviluppo/chiave_comandi.pub` con una PR (revisore; la PR prende neutral dal bot, decide l'operatore). Finché manca, l'esecutore non mergia niente. Nella stessa PR va aggiornato il test `test_chiave_pubblica_del_repo_oggi_assente_quindi_niente_merge` (tests/test_unit_cassetta.py), che oggi controlla che la chiave manchi (R-911MV-3). Limiti dichiarati (#911-MV): la firma impedisce all'esecutore di scrivere un COMANDO valido, ma non lo protegge da chi riscrive i file del proprio checkout (stesso livello di fiducia del codice dell'esecutore); la chiave privata non è leggibile dal modello nemmeno sul Mac, dove non c'è bwrap: `run_command` non è offerto al modello (allowlist vuota dalla FETTA 1 PR B) e tutti gli strumenti di lettura passano da `_safe_path`, che rifiuta ogni percorso fuori dalla cartella di Gas; il cervello `claude -p` gira senza strumenti (`--tools ""`). Lo fissa il test `test_chiave_privata_fuori_dalla_portata_del_modello`. Se un giorno si riapre `run_command` con interpreti, questa garanzia va rifatta.
2. `add_repo` del repo privato delle richieste (owner `Gasss23`, nome come in `GAS_RICHIESTE_REPO` sul Mac, es. `Gas-richieste`), con `access: "push"`: l'esecutore scrive PRESA ed ESITO e chiude le issue.
3. Ambiente cloud per la scheduled task (create_environment, personale), con:
   - le variabili non segrete: `GAS_RICHIESTE_REPO=Gasss23/<repo>`, `GAS_LOGIN=<login di chi crea le issue dal Mac>`, `GAS_LOGIN_ESECUTORE=<login con cui la sessione cloud commenta>` (può essere uguale a `GAS_LOGIN`: decide la firma);
   - nessun segreto: l'accesso GitHub passa dal proxy della sessione.
   Da verificare con una prova prima del trigger: che la sessione nata dalla scheduled task veda tutti e due i repo e possa aprire PR, etichettarle `verifica` e mergiare su `Gasss23/Gas` (G-3: il token dell'agente non è admin, ma il merge non richiede admin).
4. Sul Mac: aggiungere a `GAS_RICHIESTE_AUTORI` nel `.env` il login dell'esecutore (`GAS_LOGIN_ESECUTORE`), così Gas legge i suoi ESITO, poi riavviare il bot Telegram.
5. Una prova a mano: una richiesta finta («aggiungi una riga al README di prova»), attendere 30 minuti, poi `fire_trigger` una volta e controllare PRESA, PR ed ESITO.
6. Creare la scheduled task (create_trigger):
   - `name`: «Esecutore richieste di Gas»;
   - `cron_expression`: `CRON_TZ=Europe/Rome 17 8-21 * * *` (ogni ora dalle 8:17 alle 21:17; minuto spostato da :00 come chiede lo strumento);
   - `create_new_session_on_fire: true` (sessione nuova a ogni scatto);
   - `prompt`: `Applica .claude/esecutore_richieste.md`;
   - `environment_id`: quello del passo 3;
   - `initiation: human_request`;
   - `notifications: {push: true}`.
   Spesa: fino a 14 sessioni al giorno, la maggior parte si chiude subito («nessuna richiesta pronta»); al massimo 2 al giorno lavorano davvero.
7. Per fermarla: `update_trigger` con `enabled: false` (non `delete_trigger`, che cancella anche le sessioni nate dalla scheduled task).

**Limiti dichiarati dopo la verifica esterna #419 (30/11):**
- V-3: se le domande di merge vive (fresche, meno di 7 giorni) superano DOMANDE_MAX, si tengono tutte. La scelta è voluta: una domanda viva potata farebbe rifiutare un «mergia N» valido. Il massimo pratico è 100 al giorno × 8 giorni = 800, sotto il tetto.
- V-4: il secondo PRESA di una corsa fra due sessioni conta nel tetto di 2 al giorno (spreco accettato); l'avviso di richiesta bloccata parte dal PRESA scritto per primo.
- V-1: CHIUSA dalla #428 (mergiata il 30/11): `.claude/esecutore_richieste.md`, tutto `modules/sviluppo/` e `modules/__init__.py` sono in `MACCHINA_BOT` (`scripts/bot_esito.py:83`), quindi una PR che li cambia riceve `neutral` dal bot e il merge resta all'operatore.


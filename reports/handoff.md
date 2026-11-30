# HANDOFF — Dossier di fine sessione

**Sessione:** 2026-11-30 — Voce, modello italiano: riserve BASSE del ripiego (fetta 1) e note BASSE di bot e verifica esterna (sotto-chat Voce italiano di M1), PR #422

---

## §0 DECISIONI UMANE RICHIESTE

0. L'operatore ha già detto «mergia» per #422, #425, #430 (30/11, via M1): il merge lo fa M1. La #422 è riallineata con main dopo le #415–#418 (merge 8fdbb34e).
1. Merge della PR #422 (https://github.com/Gasss23/Gas/pull/422). Numero e URL vengono dall'output di `gh api repos/Gasss23/Gas/pulls -X POST`, perché qui `gh pr` non è disponibile. Il merge lo decide l'operatore: la PR tocca `scripts/voce/` e il bot dà «neutral». Revisore #893-VI APPROVATO CON RISERVE, con sole note cosmetiche.
2. Sul Mac, dopo il merge: `bash scripts/voce/installa.sh`. Aggiunge `GAS_ASCOLTO_SOGLIA_PER=ehi_jarvis_it` se il `.env` ha il blocco del 25-29/11 intatto. awk e grep di macOS non sono provati qui.

---

## §1 SCOPE & ESITO FETTE

- **Fetta 1 — riserve BASSE del ripiego (R-ve407-3, R-405-1, V-1 bot su f66ab867, R-867-1)**: `FATTA` — 351d912b. Revisore #888-VI e #889-VI APPROVATO CON RISERVE (riserve corrette nello stesso diff), #890-VI APPROVATO.
- **Note BASSE di bot (V-1) e verifica esterna (V-1, V-2) sulla #422**: `FATTA` — e134e0d4. Revisore #891-VI, #892-VI, #893-VI APPROVATO CON RISERVE (dal terzo giro solo cosmetiche).
- **Riallineamento con main (PR #415–#418)**: `FATTA` — 8fdbb34e; conflitti solo nei report e nella memoria del revisore; revisore #894-VI APPROVATO CON RISERVE (R-894VI-1 chiusa con una riga in stato_progetto).
- **Fetta 2 — misura dell'interruzione con ehi_jarvis_it (R-854-3)**: `FATTA` in PR #425, fuori da questo ramo.
- **Fetta 3 — sha256 del modello nei risultati (V-3 2ª verifica esterna #405)**: `DEFERITA — PR a parte, dopo questa`.

---

## §2 GIT DIFF --STAT (sessione)

```
 .claude/agents/memoria_revisore.md |  14 +++++++
 clients/voice/ascolto.py           | 128 ++++++++++++++++++++++++++++++++++++++++++++++++++++++--------
 clients/voice/modelli/LEGGIMI.md   |   4 +-
 reports/bacheca.md                 |   1 +
 reports/diff_sessione.md           |  25 ++++++------
 reports/handoff.md | n/d
 reports/stato_progetto.md          |   4 +-
 reports/ultimo_report.md           |  44 ++++++++++++----------
 scripts/voce/LEGGIMI.md            |   5 ++-
 scripts/voce/installa.sh           |  35 ++++++++++++++---
 scripts/voce/taratura_parola.py    |   5 +++
 tests/test_unit_voce_ascolto.py    | 263 ++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++-
```

NB: regola «n/d» — il conteggio di `reports/handoff.md` non è misurabile mentre lo si scrive; tolta la riga di totale.

## §3 GIT LOG --ONELINE (sessione)

```
8fdbb34e Merge di origin/main (PR #415–#418 mergiate) nel ramo della #422: conflitti solo nei report e nella memoria del revisore
33f927d2 docs(fine-task): report e handoff — #422 dopo le note BASSE di bot e verifica esterna
e134e0d4 fix(voce): note BASSE di bot e verifica esterna sulla #422 — marca della soglia nei consigli, avvisi senza consigli sbagliati
c6a86317 chore(revisore): memoria review #893 — APPROVATO CON RISERVE
474c64cc chore(revisore): memoria review #892 — APPROVATO CON RISERVE
57fc2a55 chore(revisore): memoria review #891 — APPROVATO CON RISERVE
5c4b1566 docs(fine-task): report e handoff — voce, modello italiano: riserve BASSE del ripiego (PR #422)
351d912b fix(voce): ripiego dell'ascolto con la soglia e il filtro di hey_jarvis, modello che non si carica, log del nome chiesto (R-405-1, R-867-1, V-1 bot f66ab867, R-ve407-3)
9c0e70e3 chore(revisore): memoria review #890 — APPROVATO
0a2abd38 chore(revisore): memoria review #889 — APPROVATO CON RISERVE
8acadb35 chore(revisore): memoria review #888 — APPROVATO CON RISERVE
```

NB: il commit di fine-task che contiene questo file non compare in questo log, per costruzione.

## §4 VERDETTO DEL REVISORE (per commit motore)

Commit 351d912b (`clients/voice/`, `scripts/voce/`, `tests/`): tre giri sullo stesso diff staged, #888-VI, #889-VI, #890-VI. Commit e134e0d4: tre giri, #891-VI, #892-VI, #893-VI (il terzo rifatto da capo dopo un'interruzione per il limite d'uso, senza effetti sul repo). Merge 8fdbb34e (origin/main nel ramo): review #894-VI. Verdetti integrali qui sotto, in ordine.

## VERDETTO: APPROVATO CON RISERVE

Review #888-VI (chat Voce italiano, 2026-11-29). Ho fatto le tre letture obbligatorie: CLAUDE.md, la voce «Voce, modello italiano» di reports/stato_progetto.md e la memoria del revisore.

**Cosa ho esaminato**
- Diff staged del ramo claude/voce-ripiego-modello: 5 file, +279/−22, sha256 del diff acbbbf24…, rimasto identico dopo la review.
- Test: 408 passed sul file tests/test_unit_voce_ascolto.py, in una copia dell'indice con il venv indicato.
- Mutanti: ne ho provati 14, 11 sono stati uccisi (dettagli sotto).
- Script awk di installa.sh provato con mawk su sei casi: blocco intatto, senza a capo finale, CRLF, «0.50», due righe sole, file vuoto. Tutti i risultati sono corretti.
- Pulizia del diff: 0 caratteri invisibili (C*), `git diff --check` pulito, `bash -n` ok.
- Wall of Shame: nessuno slicing della history (ci sono solo tagli di stringa) e nessun output di tool simulato.
- Il diff non tocca modules/sviluppo/, modules/telegram/, scripts/bot_esito.py né modules/voice/server.py.

**Elementi del diff esaminati**
1. `clients/voice/ascolto.py:1527` — il nome chiesto finisce nel log «ascolto pronto» con %r e al massimo 60 caratteri. Rischio esaminato: caratteri di controllo e valori lunghi presi dal .env. Mutante ucciso. **ok, R-ve407-3 chiusa.**
2. `clients/voice/ascolto.py:1537` — nome_in_uso: col ripiego la verifica della voce, le fasi e la soglia usano hey_jarvis. Rischio esaminato: il pickle del verificatore. Il nome è una costante, la cartella è quella fidata e resta il controllo di _file_fidato, quindi nessun percorso preso dall'ambiente. Test parametrizzato su file che manca e su nome non semplice. **ok, V-1 bot f66ab867 chiusa.**
3. `clients/voice/ascolto.py:1662` — la soglia marcata per un altro modello torna alla predefinita 0,7, con un avviso (%r su soglia e marca). Nel log non finiscono valori grezzi: il modello stampato con %s è sempre un nome semplice o un modello pronto. Rischio esaminato: soglia d'interruzione e verifica attiva, che sono indipendenti e restano così. **ok.**
4. `clients/voice/ascolto.py:1778` — il modello che non si carica ripiega su hey_jarvis. Restano l'ImportError e il caso «già hey_jarvis». Se fallisce anche hey_jarvis si arriva all'except esterno, con log ed exit 1: nessun crash (regola §9 rispettata). Prima la chiamata a verifica_della_voce stava fuori dal try, ora è dentro: un miglioramento. Tutti e tre i mutanti sulla condizione sono uccisi. **ok, R-867-1 chiusa.**
5. `scripts/voce/installa.sh:163` — la migrazione aggiunge la marca solo se: la marca manca, la prima GAS_ASCOLTO_SOGLIA vale «0.5» e le tre righe del vecchio blocco sono di fila e intatte. Rischio esaminato: portabilità su macOS. Il programma awk è POSIX (array, END, exit, -v senza backslash), i costrutti bash vanno bene anche con la 3.2, i fallimenti sotto `set -e` stanno nella condizione dell'if. **riserva, vedi R-888VI-1.**
6. `clients/voice/modelli/LEGGIMI.md:7` — istruzioni «per tornare indietro». **riserva, vedi R-888VI-2.**
7. `tests/test_unit_voce_ascolto.py:1984` — controlla la marca di un'installazione nuova. **riserva, vedi R-888VI-3.**

**Finding**
- **R-888VI-1 BASSA**: il blocco scritto dal nuovo installa.sh (`scripts/voce/installa.sh:176` e `scripts/voce/installa.sh:183`) contiene le stesse tre righe del vecchio blocco. Così, se l'operatore toglie a mano GAS_ASCOLTO_SOGLIA_PER per far valere la 0.5 con ogni modello, al rilancio installa.sh la riscrive (`scripts/voce/installa.sh:170`). L'ho provato: dopo il secondo giro la riga c'è di nuovo. La via d'uscita `GAS_ASCOLTO_SOGLIA_PER=` vuota funziona ma non è documentata. Correzione proposta: un'intestazione diversa per il blocco nuovo, così l'awk riconosce solo i vecchi; in alternativa, documentare la via d'uscita.
- **R-888VI-2 BASSA (doc)**: le istruzioni «per tornare indietro» non dicono più di togliere GAS_ASCOLTO_SOGLIA=0.5. Un .env scritto il 25-29/11 non ha la marca. Se l'operatore cambia GAS_ASCOLTO_MODELLO in hey_jarvis prima di rilanciare installa.sh, il vecchio blocco non è più intatto, la migrazione non scatta e la 0.5 resta su hey_jarvis (R-405-1 resta aperta per quel .env). Lo mitiga l'avviso «il .env rende l'ascolto più facile» all'avvio. Da aggiungere: «se manca GAS_ASCOLTO_SOGLIA_PER, rilancia prima installa.sh o togli la soglia».
- **R-888VI-3 COSMETICA (test)**:
  - Mutante sopravvissuto: se l'installazione nuova non scrive la marca, `tests/test_unit_voce_ascolto.py:1984` passa lo stesso, perché controlla solo dopo il secondo giro e lì la aggiunge la migrazione. Va controllata anche dopo il primo giro.
  - Mutante sopravvissuto: senza nome_pulito sulla marca, il caso « Ehi Jarvis IT » (`tests/test_unit_voce_ascolto.py:3545`) è provato solo con hey_jarvis in uso, dove dà 0,7 comunque. Serve un caso con ehi_jarvis_it in uso che si aspetti 0,5.
  - Il controllo della terza riga nell'awk è una difesa ridondante, non coperta da test.
- **Altre COSMETICHE**:
  - il commento «qui sopra» della migrazione finisce in coda al .env, anche lontano dalla soglia;
  - la testata di installa.sh (righe 11-13) non nomina la marca;
  - la docstring del modulo dice GAS_ASCOLTO_SOGLIA_VERIFICA «(default 0.5)» (`clients/voice/ascolto.py:73`), ma il valore vero è 0,6; il difetto c'era già prima di questo diff;
  - un .gas_voce/modelli/hey_jarvis.onnx rotto non ripiega sul hey_jarvis pronto (caso limite).

**Rischi esclusi (non verificati)**
- BSD awk e bash 3.2 reali di macOS: qui ci sono solo mawk e bash 5. Sono passati i casi limite con mawk e il programma è POSIX, ma va provato sul Mac.
- Il .env reale dell'operatore: il repo non lo vede, quindi non so se la migrazione scatterà lì.
- Comportamento di openWakeWord e onnxruntime veri con un modello pronto non scaricato o un file rotto: i test usano un rilevatore finto.
- Un modello che si carica ma fallisce nella predict finisce nel ciclo «microfono non disponibile, riprovo» (già prima del diff, fuori dallo scopo).

**Memoria**: riga contatore #888-VI e una lezione nuova aggiunte in /home/user/Gas/.claude/agents/memoria_revisore.md. Ho committato solo quel file con scripts/commit_memoria_revisore.sh (commit 8acadb3). L'indice del diff sotto review è rimasto intatto (stesso sha256).

## VERDETTO: APPROVATO CON RISERVE

Review #889-VI, secondo giro su `git diff --cached` del ramo claude/voce-ripiego-modello: 5 file, +299/−25, sha256 del diff b50581be (lo stesso prima e dopo il commit della memoria). Ho isolato il delta rispetto a #888-VI confrontando la copia dell'indice del giro scorso con l'indice attuale. Le differenze sono solo quelle che hai elencato.

**Elementi del diff esaminati**
- `scripts/voce/installa.sh:162`: INTESTAZIONE_VECCHIA. Rischio: che non sia identica a quella che i .env del 25-29/11 contengono davvero. È identica byte per byte alla stringa che scrive origin/main (riga 161 di main). Esito: ok.
- `scripts/voce/installa.sh:163`: intestazione nuova «(dal 29/11)», usata solo dalla `printf` a `scripts/voce/installa.sh:180`. Rischio: che il blocco nuovo ricada ancora nello schema della migrazione. Ora non ci ricade, perché l'awk a `scripts/voce/installa.sh:169` cerca solo l'intestazione vecchia. Mutanti uccisi: M1 (awk sull'intestazione nuova) e M2 (intestazione nuova uguale alla vecchia). Esito: ok, R-888VI-1 chiusa per le installazioni nuove.
- `scripts/voce/installa.sh:174`: la riga della migrazione che aggiunge la marca. Rischio: una marca tolta a mano che ricompare. Su un .env GIÀ migrato ricompare: vedi R-889VI-1. Esito: riserva.
- `scripts/voce/installa.sh:187`: il primo giro scrive soglia e marca insieme. Il controllo a `tests/test_unit_voce_ascolto.py:1979` uccide il mutante «primo giro senza marca» (M3), che a #888 sopravviveva. Esito: ok, R-888VI-3 chiusa.
- `tests/test_unit_voce_ascolto.py:1988`: marca tolta a mano su un'installazione nuova, rilancio, la marca non torna. Esito: ok.
- `tests/test_unit_voce_ascolto.py:2016`: blocco vecchio con una riga vuota tra il modello e la soglia, niente marca. Uccide M5 (awk che non guarda la terza riga). Esito: ok.
- `tests/test_unit_voce_ascolto.py:3556`: marca « Ehi Jarvis IT » con ehi_jarvis_it in uso, attesa 0,5. Uccide M4 (marca non pulita a `clients/voice/ascolto.py:1660`). Esito: ok.
- `clients/voice/ascolto.py:72`: la docstring di GAS_ASCOLTO_SOGLIA_VERIFICA ora dice 0.6, come la costante a `clients/voice/ascolto.py:175`. Esito: ok.
- `clients/voice/modelli/LEGGIMI.md:7`: cosa fare se la marca manca e come far valere la 0.5 con ogni modello. Su «rilancia installa.sh, che la aggiunge» è corretto se il blocco vecchio è intatto. Su «togli la riga della marca» non regge per i .env migrati: vedi R-889VI-1. Esito: R-888VI-2 chiusa, con riserva sulla seconda frase.

**Prove eseguite**
- 409 passed su una copia dell'indice (`tests/test_unit_voce_ascolto.py`, venvtest), come dichiarato.
- Mutanti: 7 su 7 uccisi. Oltre a M1-M5: M6, migrazione senza il controllo «soglia = 0.5»; M7, migrazione senza il controllo «marca già presente».
- `git diff --cached --check` pulito; 0 caratteri invisibili nelle righe aggiunte.
- Sonda sul .env migrato, descritta sotto in R-889VI-1.

**Finding**
- **R-889VI-1 BASSA**: R-888VI-1 resta aperta sul .env già migrato, che è il caso reale dell'installazione del 25-29/11, cioè il Mac.
  - Sonda: blocco vecchio, primo giro (la marca viene aggiunta), tolgo la riga `GAS_ASCOLTO_SOGLIA_PER=ehi_jarvis_it`, rilancio. La marca torna, perché il blocco vecchio intatto fa scattare di nuovo la migrazione a `scripts/voce/installa.sh:169`. Resta anche un commento orfano in più («# Aggiunto da … vale solo col modello italiano.» due volte).
  - Effetto: la scelta «0.5 con ogni modello», che il LEGGIMI insegna, si annulla in silenzio al prossimo aggiornamento. Va verso la soglia più prudente (0,7 nel ripiego), per questo BASSA.
  - Correzione possibile: la migrazione non scatta se nel .env c'è già il suo commento, cioè la riga stampata a `scripts/voce/installa.sh:174` (`grep -qxF`). In alternativa, il LEGGIMI dice di togliere anche l'intestazione vecchia. In entrambi i casi serve un test «migrato, marca tolta, rilancio».
- **COSMETICA**: «rilancia installa.sh, che la aggiunge» vale solo col blocco vecchio intatto. Manca l'alternativa più semplice: aggiungere a mano `GAS_ASCOLTO_SOGLIA_PER=ehi_jarvis_it`.
- **COSMETICA** (caso limite che hai dichiarato, va bene così): con GAS_ASCOLTO_MODELLO=hey_jarvis e un file `.gas_voce/modelli/hey_jarvis.onnx` fidato ma rotto, l'ascolto non parte invece di ripiegare. installa.sh non crea mai quel file.

**Rischi esclusi**
- awk di macOS (BSD) non provato: non c'è in questo ambiente. La logica dell'awk non è cambiata da #888 (provata con mawk) e cambia solo il valore passato con `-v`, ASCII e senza barre rovesciate.
- Il `.env` reale del Mac non l'ho visto: il repo non vede il Mac. Che lì ci sia il blocco vecchio intatto è una deduzione dalla data dell'installazione, non un fatto verificato.

**Contatore**: riga `#889-VI` e una lezione aggiunte in coda a `/home/user/Gas/.claude/agents/memoria_revisore.md`. Commit della sola memoria con `bash scripts/commit_memoria_revisore.sh`: 0a2abd3. Il diff staged è rimasto intatto (sha256 b50581be). Il marcatore della review lo crei tu con `bash scripts/segna_review_ok.sh`.

File utili:
- sonda e copia dell'indice: `/tmp/claude-0/-home-user-Gas/30dfce8c-228c-5392-bc5b-3966586914c4/scratchpad/rev889/`
- script dei mutanti: `/tmp/claude-0/-home-user-Gas/30dfce8c-228c-5392-bc5b-3966586914c4/scratchpad/rev889/muta.py`
- esito della sonda: `/tmp/claude-0/-home-user-Gas/30dfce8c-228c-5392-bc5b-3966586914c4/scratchpad/rev889/sonda.txt`

## VERDETTO: APPROVATO

Review #890-VI, 3° giro sul diff staged del ramo claude/voce-ripiego-modello: 5 file, +309/−25, sha256 del diff 03d0e8dd. Prima della review ho letto CLAUDE.md (sez. 1, 5, 8, 10), reports/stato_progetto.md (la voce del modello italiano, con R-405-1 e R-867-1) e .claude/agents/memoria_revisore.md (ultime lezioni del 29 e 30/11, che riguardano proprio questa migrazione).

**Rispetto a #889-VI è cambiato solo questo**: scripts/voce/installa.sh (+4 righe), un blocco nel test, una frase in clients/voice/modelli/LEGGIMI.md. clients/voice/ascolto.py e scripts/voce/LEGGIMI.md sono identici all'indice revisionato in #889-VI (controllato con diff sulla copia in rev889/idx).

**Elementi esaminati**
1. `scripts/voce/installa.sh:166`: definisce COMMENTO_MARCA, che è la stessa stringa scritta dal printf a `scripts/voce/installa.sh:178`, quindi le due non possono divergere. Rischio esaminato: caratteri non ASCII con il grep BSD del Mac. La stringa è solo ASCII (controllato con grep -P). Esito: ok.
2. `scripts/voce/installa.sh:171`: `! grep -qxF "$COMMENTO_MARCA"` impedisce la migrazione se il commento è già nel .env. Rischi esaminati:
   - con .env illeggibile grep esce con 2, ma l'awk dopo fallisce comunque, quindi non migra;
   - la riga sta dentro la condizione di un `if`, quindi `set -e` non scatta;
   - `-F` evita che il punto e l'uguale siano letti come regex.
   - Esito: ok. R-889VI-1 è chiusa.
3. `tests/test_unit_voce_ascolto.py:2009`: .env già migrato, marca tolta a mano, rilancio. Il test controlla che la marca non torni e che il commento resti uno solo. Ho provato 4 mutanti (modifiche apposta a installa.sh per vedere se il test se ne accorge) e li ha presi tutti:
   - riga del grep tolta;
   - grep invertito;
   - grep sull'intestazione vecchia;
   - commento diverso nel printf.

   Il mutante `-qF` senza `-x` sopravvive, ma è equivalente in pratica. Esito: ok.
4. `clients/voice/modelli/LEGGIMI.md:7`: aggiunge l'opzione di scrivere la marca a mano e dice che il rilancio la aggiunge solo col blocco vecchio intatto. Ora la frase «togli la riga della marca» regge anche sul .env migrato, purché il commento resti. Esito: ok (vedi N-890VI-1).

**Prove eseguite**
- 409 passed con /tmp/claude-0/-home-user-Gas/30dfce8c-228c-5392-bc5b-3966586914c4/scratchpad/venvtest/bin/python, su una copia dell'indice in /tmp/claude-0/-home-user-Gas/30dfce8c-228c-5392-bc5b-3966586914c4/scratchpad/idx3. Il numero conferma quello dichiarato.
- `bash -n` sul file staged: ok.
- Nessuno slicing della history nel diff, nessun output dei tool simulato.
- Sonda con /tmp/claude-0/-home-user-Gas/30dfce8c-228c-5392-bc5b-3966586914c4/scratchpad/sonda3.py su un .env migrato:

| Modifica a mano prima del rilancio | Marca | Commenti | Avviso stampato |
|---|---|---|---|
| tolta solo la marca | 0 | 1 | no (ok) |
| marca commentata con `#` | resta commentata | 1 | no (ok) |
| .env con fine riga CRLF | non migra | 1 | no (ok, come prima) |
| tolti marca e commento | 1 | 1 | sì |
| commento con spazio in fondo | 1 | 2 | sì |

**Finding**
- **N-890VI-1 COSMETICA**: chi toglie la marca e poi anche il commento sopra (che a quel punto dice il falso: «la 0.5 vale solo col modello italiano») si ritrova la marca al rilancio. installa.sh stampa «aggiunto al .env» e si torna al default sicuro (0.7 nel ripiego su hey_jarvis). Lo stesso succede con uno spazio in fondo al commento, che in più resta doppio. Rimedio facoltativo: nel LEGGIMI «togli la riga della marca, lascia il commento sopra», oppure un commento che resti vero anche senza marca.
- Resta com'è, come dichiarato: `.gas_voce/modelli/hey_jarvis.onnx` fidato ma rotto non ripiega. Lo accetto.

**Rischio escluso**: non ho girato installa.sh sul Mac vero (BSD grep e awk di macOS, launchctl reale). Qui c'è solo Linux con comandi finti. Lo considero coperto dal fatto che COMMENTO_MARCA è ASCII e che `-q -x -F` esistono anche nel grep BSD, ma non l'ho eseguito. Non ho rieseguito nemmeno la suite completa fuori da tests/test_unit_voce_ascolto.py, perché il delta tocca solo installa.sh, il suo test e un LEGGIMI.

**Memoria**: riga #890-VI e una lezione (una riga di commento usata come segno «migrazione già fatta» va provata tolta insieme alla marca) aggiunte in /home/user/Gas/.claude/agents/memoria_revisore.md e committate con scripts/commit_memoria_revisore.sh (commit 9c0e70e). L'indice staged è intatto: 5 file, +309/−25.

## VERDETTO: APPROVATO CON RISERVE

Review **#891-VI**, 4° giro di «voce, ripiego del modello» (PR #422). Ramo `claude/voce-ripiego-modello`. Diff staged: 4 file, +42/−5, sha256 76b035ed…, rimasto intatto dopo il commit della memoria.

Letture obbligatorie fatte: CLAUDE.md (sez. 5, 8, 9, 10), le voci voce/ripiego di reports/stato_progetto.md, la coda di .claude/agents/memoria_revisore.md (#888-VI…#890-VI). Ho letto anche i finding originali, tramite le API REST di GitHub: il check verifica-bot su 5c4b1566 (V-1) e il commento della verifica esterna sulla PR #422 (V-1, V-2).

**Prove fatte**
- Test: **411 passed** su una copia esportata dall'indice (`git checkout-index`), con il venv indicato. Il numero dichiarato è confermato.
- Caratteri invisibili (categoria C*) nelle righe aggiunte: 0.
- Nessun lettore esterno del testo dell'avviso: diagnosi_ascolto.py non lo analizza.
- Sonda su 10 casi (script nello scratchpad):
  - ripiego, refuso, «nan», «inf», «   »: si comportano come atteso;
  - «5» fuori dai limiti, «0,5», cifre arabe, «0_5»: comportamento uguale a `_numero`;
  - stesso modello con soglia non numerica: predefinita, come atteso.
- Mutanti: **5 su 7 uccisi**.

**Elementi del diff esaminati**
- clients/voice/ascolto.py:1664 — `math.isfinite(float(scelta))` in try/except ValueError. Rischio: crash o eccezione non presa. Su una stringa `float` alza solo ValueError, e «nan»/«inf» non contano come numero, come in `_numero` (§9 rispettato). Esito: **ok**.
- clients/voice/ascolto.py:1670 — avviso con «Se la soglia è per <modello>, scrivi GAS_ASCOLTO_SOGLIA_PER=<modello>». Segnaposto e argomenti sono 6 e 6. `modello` è un nome semplice, `per` è pulito e capato. Rischio: consiglio sbagliato nel caso di ripiego. Esito: **riserva** (R-891VI-1).
- clients/voice/ascolto.py:1675 — una soglia non numerica dà la predefinita senza l'avviso «è per …». Chiude ve V-2, ed è coerente con `_numero`, che su un valore non numerico è muto. Esito: **ok**.
- scripts/voce/taratura_parola.py:138 — riga sulla marca solo senza verifica. È giusto: GAS_ASCOLTO_SOGLIA_VERIFICA non ha marca. Chiude bot V-1. Esito: **ok**.
- scripts/voce/LEGGIMI.md:238 e scripts/voce/LEGGIMI.md:258 — la tabella spiega il refuso e la sezione «soglia troppo alta» ricorda la marca. Coerenti col codice e con scripts/voce/installa.sh:188, che non sovrascrive una soglia già presente. Esito: **ok**.
- tests/test_unit_voce_ascolto.py:3578 e tests/test_unit_voce_ascolto.py:3599 — caso «marca sbagliata» nella parametrizzazione e test della soglia non numerica. Il mutante «avviso sempre» viene ucciso. Esito: **ok**.
- tests/test_unit_voce_ascolto.py:3596 — controlla solo il prefisso «scrivi GAS_ASCOLTO_SOGLIA_PER=». Esito: **riserva** (R-891VI-2).
- tests/test_unit_voce_ascolto.py:3313 — consiglio della taratura con e senza verifica. I mutanti «riga sempre» e «riga mai» vengono uccisi. Esito: **ok**.

**Finding**
1. **R-891VI-1 BASSA** — Il caso del ripiego è proprio quello per cui esiste la marca: il modello italiano non si carica e Gas usa hey_jarvis. Lì l'avviso dice (provato): «… il modello in uso è hey_jarvis: uso la soglia predefinita 0.70. Se la soglia è per hey_jarvis, scrivi GAS_ASCOLTO_SOGLIA_PER=hey_jarvis». La frase è condizionale e quindi non falsa. Ma chi la segue applica a hey_jarvis la soglia 0,5 del modello italiano, cioè proprio quello che R-405-1 evita (più attivazioni per sbaglio). Correzione possibile: dare il suggerimento solo quando `per` non è un modello noto (cioè un refuso), oppure col ripiego dire di guardare l'avviso del ripiego.
2. **R-891VI-2 BASSA (test)** — tests/test_unit_voce_ascolto.py:3596 non controlla il modello suggerito. Il mutante che suggerisce `per` (il refuso stesso) al posto del modello in uso sopravvive, e quel nome è proprio il contenuto della correzione ve V-1. Basta controllare «scrivi GAS_ASCOLTO_SOGLIA_PER=ehi_jarvis_it» nel caso del refuso.
3. **COSMETICA** — Il mutante senza `isfinite` sopravvive: con «nan» la soglia resta la stessa, ma compare l'avviso.
4. **COSMETICA** — In scripts/voce/taratura_parola.py:138 «mettila» si lega grammaticalmente a GAS_ASCOLTO_SOGLIA, non alla marca.
5. **COSMETICA, fuori diff** — «0,5» scritto con la virgola italiana resta muto ovunque. Era già così in `_numero`.

**Rischio escluso:** non ho verificato il comportamento sul Mac: .env reale, avvisi letti nel log del servizio launchd, taratura col microfono vero. Non è riproducibile qui: gli avvisi li ho provati solo con soglia_della_parola chiamata direttamente e con il main finto dei test.

**Contesto:** il check verifica-bot «neutral» su 5c4b1566 dipende da `scripts/` dentro MACCHINA_BOT di scripts/bot_esito.py: la PR tocca scripts/voce/. Non è un finding. Il merge lo decide l'operatore.

**Memoria:** riga #891-VI più una lezione scritte in /home/user/Gas/.claude/agents/memoria_revisore.md, committate con scripts/commit_memoria_revisore.sh (commit 57fc2a55, solo quel file). L'indice staged è intatto.

File usati per le prove:
- /tmp/claude-0/-home-user-Gas/30dfce8c-228c-5392-bc5b-3966586914c4/scratchpad/sonda_922.py
- /tmp/claude-0/-home-user-Gas/30dfce8c-228c-5392-bc5b-3966586914c4/scratchpad/mutanti922.py
- /tmp/claude-0/-home-user-Gas/30dfce8c-228c-5392-bc5b-3966586914c4/scratchpad/copia922 (copia dell'indice)

## VERDETTO: APPROVATO CON RISERVE

Review #892-VI. È il 5° giro sul diff staged di claude/voce-ripiego-modello (PR #422): 4 file, +67/−5, sha256 del diff 4c7ca7fc. Ho letto CLAUDE.md (sezioni 5, 8, 10), stato_progetto.md e la memoria. Ho confrontato l'indice con la copia922: le uniche differenze sono quelle dichiarate.

**Elementi del diff esaminati**
- clients/voice/ascolto.py:1649 — `_modello_noto` dice se la marca nomina un modello esistente: un modello pronto, hey_jarvis, quello chiesto, un file in .gas_voce o un file nel repo.
  - Rischi esaminati: crash, percorso preso dall'ambiente, caricamento del file.
  - Esito: ok. Il nome passa da `_NOME_MODELLO_SEMPLICE` prima di diventare un percorso, il file si guarda ma non si carica, e c'è `except OSError`. Gli stessi nomi li usa main a clients/voice/ascolto.py:1801.
- clients/voice/ascolto.py:1689 — il consiglio «scrivi …» compare solo se la marca non è un modello noto.
  - Rischio esaminato: il ripiego, cioè il caso di R-891VI-1.
  - Esito: riserva (N-892VI-1). Prove fatte a mano: col ripiego e la marca giusta niente consiglio; con hey_jarvis rimesso a mano e la marca italiana niente consiglio; con un refuso il consiglio dice il modello in uso; con una marca alexa o alexa_v0.1 niente consiglio. Con un percorso o caratteri di controllo nella marca, la marca esce con %r e il consiglio usa il nome in uso, che è sempre semplice o pronto (ok).
- clients/voice/ascolto.py:1681 — con una soglia che non è un numero finito non c'è l'avviso «è per …».
  - Esito: ok. Ho provato «0,5» e «1e400»: nessun avviso, vale la predefinita.
- tests/test_unit_voce_ascolto.py:3598 — il test controlla il modello esatto suggerito e che il consiglio manchi in tutte le altre righe.
  - Esito: ok, R-891VI-2 chiusa (il mutante che suggerisce la marca al posto del modello in uso ora muore).
- tests/test_unit_voce_ascolto.py:3602 — test con «abc», «nan» e «inf».
  - Esito: ok, il mutante senza `isfinite` muore.
- scripts/voce/taratura_parola.py:138 e scripts/voce/LEGGIMI.md:238 — le frasi nuove sono chiare e corrispondono al codice. Esito: ok.

**Prove**
- 413 passed su una copia dell'indice (/tmp/claude-0/-home-user-Gas/30dfce8c-228c-5392-bc5b-3966586914c4/scratchpad/copia923).
- Nelle righe aggiunte: 0 caratteri invisibili e nessuna parola di gravità in maiuscolo.
- Mutanti: 5 uccisi su 9, contando tutta la suite.
- Nessun antipattern del Wall of Shame; il kernel e i guardrail non sono toccati.
- I file vietati non sono toccati.

**Finding**
1. **N-892VI-1 BASSA** — col ripiego insieme a una marca sbagliata (due guasti insieme) l'avviso dice ancora «Se la soglia è per hey_jarvis, scrivi GAS_ASCOLTO_SOGLIA_PER=hey_jarvis». L'ho provato da main con `_main_finto`: GAS_ASCOLTO_MODELLO=ehi_jarvis_it senza il file, marca «ehi_jarvis», soglia 0.5. Chi segue il consiglio applica la 0,5 a hey_jarvis, cioè proprio quello che R-405-1 vuole evitare.
   - Correzione: nel ripiego (modello in uso diverso da quello chiesto) il consiglio non va dato, oppure va suggerito il modello chiesto. Serve anche una riga di test.
2. **N-892VI-2 COSMETICA** — a clients/voice/ascolto.py:1661 i due `exists()` stanno nello stesso try. Se .gas_voce non è attraversabile (il caso reale di R-804-2), il primo solleva PermissionError e salta il controllo del file nel repo. Così, con hey_jarvis rimesso a mano e la marca italiana, torna il consiglio sbagliato (l'ho simulato).
   - Correzione: controllare prima il repo, oppure un try per ciascun controllo.
3. **N-892VI-3 COSMETICA test** — i mutanti senza il ramo «chiesto», senza .gas_voce o senza «pronti» sopravvivono a tutta la suite (togliere il ramo hey_jarvis invece non cambia niente, perché hey_jarvis è già pronto).
   - Il ripiego dei test passa solo perché il file è versionato nel repo, quindi il ramo «chiesto» non è provato: è quello che chiude R-891VI-1 per un modello che non sta nel repo.
   - Anche la riga «tornato a hey_jarvis a mano» (tests/test_unit_voce_ascolto.py:3564) regge solo grazie a clients/voice/modelli/ehi_jarvis_it.onnx (versionato, senza LFS).

**Rischio escluso**
- Comportamento sul Mac reale (.gas_voce/modelli installato, openWakeWord vero con `_modelli_pronti()` non finto): non verificato, qui non ci sono microfono né openWakeWord.
- La PermissionError di `Path.exists()` l'ho simulata e non riprodotta: qui giro come root.
- Non ho rilanciato i test del kernel: il diff non tocca gas.py né modules/.

**Memoria**: aggiunte la riga #892-VI e una lezione in /home/user/Gas/.claude/agents/memoria_revisore.md, committate con scripts/commit_memoria_revisore.sh (474c64cc). Il resto dei file in staging è intatto (4 file).

## VERDETTO: APPROVATO CON RISERVE

Review #893-VI, sesto giro della PR #422 sul ramo claude/voce-ripiego-modello. Ho esaminato il diff staged: 4 file, +109/−5, sha256 del diff `431aa018…`. Prima ho letto CLAUDE.md (§5), stato_progetto.md (voci della PR #422) e la memoria del revisore, applicando la lezione di #892-VI: un mutante per ogni ramo.

**Cosa ho fatto**
- Ho copiato l'indice in /tmp/claude-0/-home-user-Gas/30dfce8c-228c-5392-bc5b-3966586914c4/scratchpad/rev893.
- `tests/test_unit_voce_ascolto.py`: **418 passed**, lo stesso numero dichiarato.
- Nei 4 file del diff ci sono 0 caratteri di controllo (oltre a \n e \t) e `git diff --cached --check` è pulito.
- Ho confrontato l'indice con la copia di #892 (copia923). Cambiano solo `_modello_noto`, la condizione del consiglio e il nuovo test. `scripts/voce/LEGGIMI.md` e `scripts/voce/taratura_parola.py` sono identici al giro precedente.

**Mutanti: 6 uccisi su 10**
- Uccisi: tolto il controllo del ripiego, tolto `_modello_noto`, tolto il ramo dei modelli pronti, tolto `.gas_voce`, tolto il file del repo, consiglio mai dato.
- Sopravvivono 2 equivalenti:
  - senza il ramo `hey_jarvis` decide comunque `_modelli_pronti`;
  - il consiglio scritto col «chiesto» è uguale, perché il consiglio esce solo quando il modello in uso coincide col chiesto.
- Sopravvivono 2 non coperti dai test, vedi N-893VI-2:
  - un solo try con `.gas_voce` controllato per primo;
  - il «chiesto» letto senza `nome_pulito`.

**Sonde** (file di prova solo nella copia, poi cancellato)
1. `.gas_voce` non attraversabile (`exists()` che solleva PermissionError), hey_jarvis scelto a mano, marca `ehi_jarvis_it`: niente consiglio.
2. Ripiego perché il modello non si carica (R-867-1) con un refuso nella marca: niente consiglio.
3. `GAS_ASCOLTO_MODELLO=" Ehi Jarvis IT "` con un refuso nella marca: il consiglio c'è ed è `=ehi_jarvis_it`.
4. Nomi limite: `"   "` e `"../x"` sono ripiego, quindi niente consiglio. `""` e `"Hey Jarvis"` non sono ripiego, quindi il consiglio c'è.
5. Marca `alexa_v0.1` (modello pronto, nome non semplice): niente consiglio.

Tutte verdi sul codice attuale. Sul codice di #892 ne falliscono 4: le sonde 1 e 2 e due casi della 4. Quindi le sonde distinguono davvero il prima e il dopo.

**Elementi del diff esaminati**
- `clients/voice/ascolto.py:1694` — il consiglio non si dà se `modello != chiesto`.
  - Rischio esaminato: che «modello in uso ≠ chiesto» non coincida col ripiego vero.
  - Il chiesto è calcolato a `clients/voice/ascolto.py:1693` con la stessa espressione di `main` a `clients/voice/ascolto.py:1806`. `nome_in_uso` restituisce sempre il chiesto oppure hey_jarvis, e il percorso R-867-1 rimette `modello` a hey_jarvis. Quindi la disuguaglianza vale solo nel ripiego.
  - `soglia_della_parola` ha un solo chiamante (`_regolazioni` da `main`).
  - Esito: ok. **N-892VI-1 chiusa.**
- `clients/voice/ascolto.py:1659` — in `_modello_noto` il file del repo si guarda per primo, con un try per ogni percorso.
  - Rischi esaminati: §9 e path traversal. Il nome passa da `[a-z0-9_]{1,40}`, `_modelli_pronti` intercetta ogni eccezione e il caso `.gas_voce` illeggibile è provato con la sonda 1.
  - Esito: ok. **N-892VI-2 chiusa nel codice**, ma senza test nella suite (N-893VI-2).
- `tests/test_unit_voce_ascolto.py:3619` — test parametrizzato a 5 casi; il caso del ripiego col refuso è a `tests/test_unit_voce_ascolto.py:3603`.
  - Rischio esaminato: casi che passano per caso.
  - Ogni caso uccide il mutante del suo ramo. `_main_finto` sostituisce `_GAS_ROOT` con tmp_path, quindi il caso `.gas_voce` è isolato dalla macchina.
  - Esito: ok. **N-892VI-3 chiusa.**
- `scripts/voce/LEGGIMI.md:238` — descrizione di `GAS_ASCOLTO_SOGLIA_PER`.
  - Rischio esaminato: la documentazione non corrisponde più al codice.
  - Esito: riserva (N-893VI-1).

**Finding**
- **N-893VI-1 — COSMETICA (documentazione).** `scripts/voce/LEGGIMI.md:238` dice che col refuso arriva «un avviso nel log che dice cosa scrivere». Nel ripiego, invece, l'avviso non suggerisce niente. Basta aggiungere «e non nel ripiego».
- **N-893VI-2 — COSMETICA (test).** Mancano due test:
  - `.gas_voce` non attraversabile;
  - `GAS_ASCOLTO_MODELLO` con maiuscole o spazi e un refuso nella marca.

  Due mutanti sopravvivono proprio lì. Il codice è corretto: le sonde 1 e 3 lo provano.
- **Nota, non finding.** Con ripiego e refuso insieme, l'operatore scopre il refuso solo al riavvio dopo aver sistemato il modello. È accettabile: la soglia resta 0,7, che è il lato sicuro.

**Wall of Shame e guardrail.** Nessuno slicing della history: i soli tagli `[:20]` e `[:60]` sono su stringhe dell'ambiente dentro il log. Nessuna simulazione di tool. Il motore (`gas.py`, cap di 10 iterazioni, `_get_window`) non è toccato. Non ci sono file delle aree vietate.

**Cosa NON ho verificato**
- Il comportamento reale sul Mac (Path.exists su macOS con `.gas_voce` senza permessi, openWakeWord vero con `_modelli_pronti` reale): l'ho simulato con monkeypatch, perché qui giro come root, senza macOS e senza i modelli scaricati.
- Non ho lanciato la suite completa del repo: i file toccati sono usati solo da `tests/test_unit_voce_ascolto.py`. Gli script `scripts/voce/registra_voce.py` e `scripts/voce/misura_parola_sintetica.py` importano ascolto ma non usano le funzioni cambiate.

**Memoria.** Ho aggiunto la riga `#893-VI` e una lezione nuova a /home/user/Gas/.claude/agents/memoria_revisore.md. La lezione: quando una funzione ricalcola da sé un valore che il chiamante ha già normalizzato, va provata con un input sporco. Commit c6a86317 con `scripts/commit_memoria_revisore.sh`; l'indice staged del diff è rimasto intatto (4 file, +109/−5).

## VERDETTO: APPROVATO CON RISERVE

Review #894-VI (chat Voce italiano) sul merge in corso di origin/main 1e5aace5 (PR #415–#418) nel ramo claude/voce-ripiego-modello. HEAD è 33f927d2, la base 4c6b6589. Ho controllato che il remoto di main sia ancora 1e5aace5: main non si è mosso.

**Elementi del diff esaminati**
- `clients/voice/ascolto.py:1694` — consiglio sulla marca nell'avviso della soglia (codice della PR #422). Rischio: il merge lo altera. Esito: ok, il blob in stage è identico a HEAD, e lo stesso vale per `scripts/voce/installa.sh:171`, `scripts/voce/LEGGIMI.md`, `scripts/voce/taratura_parola.py`, `clients/voice/modelli/LEGGIMI.md` e `reports/bacheca.md`. Main non li tocca dalla base.
- `tests/test_unit_voce_ascolto.py:3619` — test della PR #422. Il file importa `modules.voice.server` e `gas`, che main ha cambiato. Rischio: rottura semantica tra i due lati. Esito: ok. Ho rilanciato voce_ascolto, esecutore, cassetta, voice_server e telegram_voce sull'albero in stage: 949 passed. Le tue 626 sono un sottoinsieme di queste.
- `.github/workflows/ci.yml:223` (contesto, da main) — passo nuovo «esecutore suite». Rischio: va perso un passo di CI. Esito: ok, identico a MERGE_HEAD, e il passo voce_ascolto (riga 140) c'è ancora.
- Codice di main, citato per nome: modules/sviluppo/cassetta.py, esecutore.py ed esiti.py, modules/telegram/bot.py, modules/voice/server.py, gas.py, .gitignore, .claude/esecutore_richieste.md, reports/mani_voce_piano.md e i due test. Tutti e 12 hanno un blob uguale a origin/main. `git diff --cached origin/main` tocca solo i tuoi file, `git diff --cached HEAD` solo i loro. Il codice è quindi esattamente main più le tue modifiche.
- `.claude/agents/memoria_revisore.md`: rispetto a origin/main nessuna riga tolta. Le 12 righe aggiunte sono byte per byte quelle di 4c6b6589..HEAD (#888-VI…#893-VI con le lezioni), dopo #888-MV…#900-MV. L'ordine a blocchi va bene: i suffissi distinguono le serie.
- `reports/stato_progetto.md`: confronto a tre vie riga per riga, tutti i file hanno 990 righe. La riga 4 è la tua voce del 30/11, poi la loro (F4), poi la coda comune: verificato per concatenazione esatta. La riga 394 («Mani alla voce») è quella di main, la 395 («Voce, modello italiano») quella del tuo ramo. Nessun'altra riga diversa, 0 caratteri invisibili, 0 marcatori di conflitto in tutti i file.
- `reports/handoff.md`: il §2, letto con `_declared_set` di check_handoff, coincide con i file del diff dopo il merge (12 file, nessuna differenza). Le citazioni del §4 restano su file del diff.
- Riserve e decisioni di main riportate in stato_progetto: R-896MV-2 (prerequisito dei due login), i passi di attivazione nel piano §7 e #900-MV ci sono. Il punto 1 (regola della notte) e il punto 2 (ordine dei merge) del loro §0 sono superati dai merge fatti.

**Finding**
1. **R-894VI-1 BASSA (procedura, regola 3 di lavoro_parallelo)**: il punto 5 del §0 dell'handoff di main, che viene scartato, si perde in parte. Il punto dice: «Sul Mac, dopo i merge: `GAS_RICHIESTE_AUTORI` nel `.env` (anche il login dell'esecutore), poi riavvio del bot Telegram e del server voce». In stato_progetto (riga 394) c'è solo «Da fare sul Mac: `GAS_RICHIESTE_AUTORI` nel `.env`». Il piano §7 punto 4 parla del login dell'esecutore e del riavvio del bot solo come passo dell'attivazione di F5. Il riavvio del bot Telegram dopo #415–#418 (bot.py cambiato) non è scritto da nessuna parte che resti dopo il merge della #422. Il server voce invece è coperto: installa.sh, che è nel tuo §0 punto 2, ricarica com.gas.voce.server. Hai controllato solo il loro ultimo_report, mentre questo punto stava solo nel §0 dell'handoff. Correzione: una riga in stato_progetto o nel tuo §0, ad esempio «dopo i merge #415–#418 riavviare il bot Telegram». Conviene farla in un commit di soli report dopo il merge, che non richiede review.

**Rischi esclusi (non verificati)**
- La suite completa della CI: ho lanciato solo le 5 suite toccate dai due lati.
- check_verdetto e check_handoff a HEAD dopo il commit: ho simulato solo l'insieme dei file del §2, perché il commit di merge non esiste ancora.
- Il comportamento sul Mac (awk/grep di macOS in installa.sh, client e server voce dal vivo): non riproducibile qui.

**Memoria del revisore**
Ho aggiunto in coda a `/home/user/Gas/.claude/agents/memoria_revisore.md` la riga #894-VI e una lezione sul §0 dell'handoff scartato. `scripts/commit_memoria_revisore.sh` è uscito con 0, ma il commit non è avvenuto. Il messaggio è «fatal: cannot do a partial commit during a merge», registrato in gas_debug.log. Il file ora risulta modificato e non in stage, con 2 righe in più. Prima di chiudere il merge fai `git add .claude/agents/memoria_revisore.md`, poi `bash scripts/segna_review_ok.sh` sul diff in stage definitivo, perché lo hash cambia. HEAD e l'indice degli altri file sono intatti e il merge è ancora aperto.

## §5 DELTA TEST DEL MOTORE

- `gas.py`, `brains/`, `modules/`: non toccati. Toccato `tests/test_unit_voce_ascolto.py` (client dell'ascolto): 395 → 409 test (351d912b) → 418 test (e134e0d4). `python -m pytest tests/test_unit_voce_ascolto.py -q` (Python 3.11, requirements.txt + requirements-dev.txt) → `418 passed in 32.40s`.
- Dopo il merge di main (8fdbb34e): `python -m pytest tests/test_unit_voce_ascolto.py tests/test_unit_esecutore.py tests/test_unit_cassetta.py -q` → `626 passed in 43.17s`; il revisore #894-VI: 949 passed su 5 suite.
- Prova dal vero con openwakeword 0.6.0 e onnxruntime 1.32.0 (scratchpad, fuori dai test), su 351d912b: `main` con «alexa» non scaricato → `'alexa' non si carica (NoSuchFile): uso hey_jarvis`, exit 0; `.onnx` rotto → `non si carica (InvalidProtobuf)`, soglia 0.7; file buono → `ehi_jarvis_it (dal file ehi_jarvis_it.onnx)`, soglia 0.5; file mancante → ripiego, soglia 0.7.

## §6 STATO CI

- 8acadb35, 0a2abd38, 9c0e70e3: nessuna run su questi SHA (pushati insieme a 351d912b).
- 351d912b: run «CI» del push; sull'head 5c4b1566 dopo il fine-task: unit-suite success, handoff-check success, verifica-bot neutral (la PR tocca `scripts/voce/`, verdetto del bot APPROVATO CON RISERVE, nessun finding ALTA/MEDIA).
- 57fc2a55, 474c64cc, c6a86317, e134e0d4: nessuna run su questi SHA (pushati insieme a 33f927d2).
- 33f927d2: unit-suite success, handoff-check success, verifica-bot neutral (PR su `scripts/voce/`; bot APPROVATO CON RISERVE, una BASSA sulla descrizione della PR, aggiornata).
- 8fdbb34e (merge di main) e il commit di fine-task: run non ancora disponibile alla scrittura dell'handoff (pushati insieme). Letto con `gh api repos/Gasss23/Gas/commits/<sha>/check-runs` (qui `gh run list` non è disponibile).

## §7 RISERVE APERTE

- N-893VI-1 COSMETICA — `scripts/voce/LEGGIMI.md`: dire che nel ripiego il consiglio per il refuso non c'è.
- N-893VI-2 COSMETICA — mancano i test per `.gas_voce` non attraversabile e per GAS_ASCOLTO_MODELLO sporco con un refuso nella marca (codice provato dalle sonde del revisore).
- N-890VI-1 COSMETICA — chi toglie marca e commento sopra ritrova la marca al rilancio di `installa.sh`.
- Caso limite dichiarato — `.gas_voce/modelli/hey_jarvis.onnx` fidato ma rotto: l'ascolto non parte invece di ripiegare.
- COSMETICA preesistente — col modello italiano il log di avvio avvisa «GAS_ASCOLTO_SOGLIA=0.5 più facile del predefinito».
- Non verificato — awk/grep BSD e bash 3.2 di macOS; il `.env` vero del Mac.
- R-894VI-1 BASSA — chiusa: riavvio del bot Telegram e `GAS_RICHIESTE_AUTORI` dopo le #415–#418 scritti in stato_progetto.
- Chiuse: R-ve407-3, R-405-1, V-1 bot su f66ab867, R-867-1, R-888VI-1/2/3, R-889VI-1, V-1 bot #422, V-1 e V-2 verifica esterna #422, R-891VI-1/2, N-892VI-1/2/3.

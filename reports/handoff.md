# HANDOFF — Dossier di fine sessione

**Sessione:** 2026-11-30 — Voce, modello italiano: riserve BASSE del ripiego (fetta 1 della notte, sotto-chat Voce italiano di M1), PR #422

---

## §0 DECISIONI UMANE RICHIESTE

1. Merge della PR #422 (https://github.com/Gasss23/Gas/pull/422). Numero e URL dall'output di `gh api repos/Gasss23/Gas/pulls -X POST` (qui `gh pr` non è disponibile). Regola della notte del 29/11: niente merge, decide l'operatore domattina. Revisore #890-VI APPROVATO.
2. Sul Mac, dopo il merge: `bash scripts/voce/installa.sh`, che aggiunge `GAS_ASCOLTO_SOGLIA_PER=ehi_jarvis_it` se il `.env` ha il blocco del 25-29/11 intatto. awk e grep di macOS non sono provati qui.

---

## §1 SCOPE & ESITO FETTE

- **Fetta 1 — riserve BASSE del ripiego (R-ve407-3, R-405-1, V-1 bot su f66ab867, R-867-1)**: `FATTA` — 351d912b; revisore #888-VI, #889-VI (APPROVATO CON RISERVE, riserve corrette nello stesso diff), #890-VI APPROVATO.
- **Fetta 2 — misura dell'interruzione con ehi_jarvis_it (R-854-3)**: `DEFERITA — misura nello scratchpad, va in una PR a parte`.
- **Fetta 3 — sha256 del modello nei risultati (V-3 2ª verifica esterna #405)**: `DEFERITA — in corso, PR a parte`.

---

## §2 GIT DIFF --STAT (sessione)

```
 .claude/agents/memoria_revisore.md |   6 ++++++
 clients/voice/ascolto.py           |  92 +++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++---------------
 clients/voice/modelli/LEGGIMI.md   |   4 ++--
 reports/bacheca.md                 |   1 +
 reports/diff_sessione.md           |  25 +++++++++++++------------
 reports/handoff.md                 | n/d
 reports/stato_progetto.md          |   4 ++--
 reports/ultimo_report.md           |  40 ++++++++++++++++++++++++++--------------
 scripts/voce/LEGGIMI.md            |   3 ++-
 scripts/voce/installa.sh           |  35 +++++++++++++++++++++++++++++------
 tests/test_unit_voce_ascolto.py    | 200 +++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++-
```

NB: regola «n/d» — il conteggio di `reports/handoff.md` non è misurabile mentre lo si scrive; tolta la riga di totale.

## §3 GIT LOG --ONELINE (sessione)

```
351d912b fix(voce): ripiego dell'ascolto con la soglia e il filtro di hey_jarvis, modello che non si carica, log del nome chiesto (R-405-1, R-867-1, V-1 bot f66ab867, R-ve407-3)
9c0e70e3 chore(revisore): memoria review #890 — APPROVATO
0a2abd38 chore(revisore): memoria review #889 — APPROVATO CON RISERVE
8acadb35 chore(revisore): memoria review #888 — APPROVATO CON RISERVE
```

NB: il commit di fine-task che contiene questo file non compare in questo log, per costruzione.

## §4 VERDETTO DEL REVISORE (per commit motore)

Commit 351d912b (`clients/voice/`, `scripts/voce/`, `tests/`): tre giri sullo stesso diff staged, verdetti integrali qui sotto. Il primo e il secondo hanno riserve, corrette prima del commit; il terzo è sul diff committato.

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

## §5 DELTA TEST DEL MOTORE

- `gas.py`, `brains/`, `modules/`: non toccati. Toccato `tests/test_unit_voce_ascolto.py` (client dell'ascolto): 395 → 409 test. `python -m pytest tests/test_unit_voce_ascolto.py -q` (Python 3.11, requirements.txt + requirements-dev.txt) → `409 passed in 33.54s`.
- Prova dal vero con openwakeword 0.6.0 e onnxruntime 1.32.0 (scratchpad, fuori dai test): `main` con «alexa» non scaricato → `'alexa' non si carica (NoSuchFile): uso hey_jarvis`, exit 0; `.onnx` rotto → `non si carica (InvalidProtobuf)`, soglia 0.7; file buono → `ehi_jarvis_it (dal file ehi_jarvis_it.onnx)`, soglia 0.5; file mancante → ripiego, soglia 0.7.

## §6 STATO CI

- 8acadb35, 0a2abd38, 9c0e70e3: nessuna run su questi SHA (pushati insieme a 351d912b).
- 351d912b: run «CI» in_progress alla scrittura dell'handoff; «verifica-bot» skipped (etichetta `verifica` non ancora messa). Letto con `gh api repos/Gasss23/Gas/actions/runs?branch=claude/voce-ripiego-modello` (qui `gh run list` non è disponibile).
- Commit di fine-task: run non ancora disponibile alla scrittura dell'handoff.

## §7 RISERVE APERTE

- N-890VI-1 COSMETICA — chi toglie marca e commento sopra ritrova la marca al rilancio di `installa.sh` (si torna alla soglia prudente).
- Caso limite dichiarato — `.gas_voce/modelli/hey_jarvis.onnx` fidato ma rotto: l'ascolto non parte invece di ripiegare (installa.sh non crea mai quel file).
- COSMETICA preesistente — col modello italiano il log di avvio avvisa «GAS_ASCOLTO_SOGLIA=0.5 più facile del predefinito».
- Non verificato — awk/grep BSD e bash 3.2 di macOS; il `.env` vero del Mac.
- Chiuse: R-ve407-3, R-405-1 (V-1 bot su 05df3ae7), V-1 bot su f66ab867, R-867-1, R-888VI-1/2/3, R-889VI-1.

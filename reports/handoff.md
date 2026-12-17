# HANDOFF — Dossier di fine sessione

**Sessione:** 2026-12-17 — Prova M1 come compito lungo, R7 fetta 6 (PR #488), riallineata a main 57bb9871

Sotto-chat di M1. Ramo `claude/prova-m1-autonomia` da main `56ea462f`, riallineato a `5c90f36a` (#480, #485) e poi a `57bb9871` (#483, #487, #489). Compito di M1 del 17-12 (priorità dell'operatore «autonomia di lavoro»): far girare in locale la prova M1 della roadmap («trova 10 potenziali clienti di tipo X e salvali in rubrica con la fonte», zero domande), trovare dove Gas si ferma e correggere il primo ostacolo vero. Le fette successive (#490, #491, #494) sono in catena su questa e si riallineano dopo.

## §0 DECISIONI UMANE RICHIESTE

1. Merge della PR #488 (https://github.com/Gasss23/Gas/pull/488) dopo bot e verifica esterna sul nuovo head (regola di CLAUDE.md §10).
2. Decisione 11 di `reports/stato_progetto.md` (fino a 31 chiamate al forte per compito invece di 11): confermata da M1 il 17-12.

## §1 SCOPE & ESITO FETTE

- **Prova M1 in locale col forte finto**: `FATTA`. Col modello che salva un contatto per risposta il compito finiva le 10 chiamate di un turno con 7 contatti su 10 e chiudeva «non riuscito».
- **R7 fetta 6** (il compito continua oltre le 10 chiamate di un turno se il piano avanza): `FATTA`. Review #991-R7 (riserve chiuse nella fetta), #992-R7 APPROVATO.
- **Merge di origin/main `5c90f36a`** (#480, #485): `FATTA`. Review #993-R7-merge.
- **Merge di origin/main `57bb9871`** (#483, #487, #489): `FATTA`. Conflitti nella coda di `tests/test_unit_kernel.py` (main ha il suo T127: il mio blocco è diventato T129), nella memoria del revisore e nei report. Review #1003-R7-merge APPROVATO CON RISERVE (solo stato: riserve di #487 e #483 riportate in «Riserve aperte»).
- **`in_sottofondo` da Telegram, robustezza, rubrica pulita**: `DEFERITA — nelle PR #490, #491, #494, in catena, da riallineare dopo questa`.
- **PR**: `FATTA` — #488, etichetta `verifica`.

## §2 GIT DIFF --STAT (sessione)

```
 .claude/agents/memoria_revisore.md |  11 +++++++++++
 gas.py                             |   7 +++++++
 modules/sottofondo/__init__.py     | 102 +++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++-----------
 reports/diff_sessione.md           |  23 ++++++++++++-----------
 reports/handoff.md                 | n/d
 reports/roadmap.md                 |   3 ++-
 reports/stato_progetto.md          |  34 +++++++++++++++++++++-------------
 reports/ultimo_report.md           |  48 +++++++++++++++++++++++++++++-------------------
 tests/test_unit_kernel.py          |  85 +++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++
 tests/test_unit_sottofondo.py      | 303 +++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++
```

NB: regola «n/d» — il conteggio di `reports/handoff.md` non è misurabile mentre lo si scrive; riga di totale tolta. Base: `57bb9871` (main dopo #483, #487, #489, punto di fork attuale del ramo).

## §3 GIT LOG --ONELINE (sessione)

```
f6d9bc1a chore(revisore): memoria review #1003 — APPROVATO CON RISERVE
a9751ded merge: origin/main 57bb9871 (#483 #487 #489) in claude/prova-m1-autonomia
71e2d7a7 docs(fine-task): R7 fetta 6 — PR #488, handoff con le review #991-R7, #992-R7, #993-R7-merge
d826ca92 chore(revisore): memoria review #993 — APPROVATO CON RISERVE
4804189b merge: origin/main 5c90f36a (#480 #485) in claude/prova-m1-autonomia
2a2cdc16 docs(fine-task): R7 fetta 6 — stato, roadmap e report della prova M1
81c32738 feat(sottofondo): R7 fetta 6 — il compito lungo continua oltre le 10 chiamate di un turno se il piano avanza (prova M1)
86e7231e chore(revisore): memoria review #992 — APPROVATO
98c60cb5 chore(revisore): memoria review #991 — APPROVATO CON RISERVE
```

NB: qui ci sono tutti i commit del ramo dalla base, compresi quelli dei report; manca solo il commit di fine-task che contiene questo file, per costruzione. I merge portano in questo log solo i commit del ramo.

## §4 VERDETTO DEL REVISORE (per commit motore)

### Review #991-R7 (primo giro sul diff del commit 81c32738, prima delle correzioni)

## VERDETTO: APPROVATO CON RISERVE

Review #991-R7. Diff staged su `claude/prova-m1-autonomia`, base 56ea462f: 4 file, +317/−11, sha256 del diff staged d0ff11b6, identico prima e dopo la review. Per i 4 file l'indice coincide con il working tree; `reports/` è modificato ma non staged, fuori dal perimetro.

**Letture obbligatorie fatte**: CLAUDE.md (§5, §7, §8, §9), reports/stato_progetto.md, memoria del revisore (lezioni R7 e sottofondo, tetti, «testo del modello che diventa role user»).

**Elementi del diff esaminati**
- `gas.py:6328` — azzera il segnale a inizio `run_turn`, prima di qualunque yield o return. Rischio esaminato: un segnale rimasto dal turno precedente. Esito **ok**: il mutante «senza azzeramento» muore (T127b e test M1).
- `gas.py:6850` — il segnale nel for-else «10 iterazioni senza risposta finale». Rischio: il ciclo §8 cambiato. Esito **ok**: `for _ in range(10)` e `MAX_CHIAMATE_TURNO` restano intatti. Un for-else completo vuol dire sempre ≥10 chiamate, quindi un segnale True implica nessuna risposta finale.
- `gas.py:6509` e `gas.py:6611` — il segnale nei due controlli del tetto. Esito **ok, con riserva cosmetica sui test**. Il sottofondo usa la cascata «forte», che ha un solo rung (`gas.py:1572`), quindi lì questi due punti non si raggiungono. I mutanti che li tolgono sopravvivono: T127a passa con uno qualsiasi dei due punti, perché nella cascata gratuita il for-else e il controllo esterno del rung dopo si coprono a vicenda.
- `modules/sottofondo/__init__.py:804` — `_da_continuare`. Rischio: un ciclo infinito che aggira §8. Esito **ok**: il numero dei passi da fare deve scendere strettamente (e un passo non torna mai «da fare»), il tetto duro è 5, non solleva mai eccezioni.
- `modules/sottofondo/__init__.py:813` — la clausola `0 < _da_fare(piano)`. Esito **riserva R-991R7-1** (sotto).
- `modules/sottofondo/__init__.py:1259` — il ciclo dei turni. Rischi esaminati:
  - continuazione dopo `.ferma`, dopo il timer o con il compito chiuso da altri: esclusa, i controlli sono alla `modules/sottofondo/__init__.py:1283`;
  - `risposta` ed `errore` portati da un turno all'altro: azzerati a ogni turno;
  - turno non chiuso: ogni turno viene chiuso prima del successivo;
  - eccezioni: finiscono in «ko» (§9).
  
  Esito **ok**.
- `modules/sottofondo/__init__.py:1293` — il prompt della continuazione. Rischio: testo letto da fuori o del modello che entra in un messaggio role user. Esito **ok**: il prompt contiene compito, nota fissa e piano scritto prima del turno; `segna_passo` cambia solo l'esito. Una sonda mostra che al forte arriva solo il proprio prompt (1171 caratteri), quindi il limite che dichiari è giusto. Il canale non è nuovo: è lo stesso della ripresa (fetta 1).
- `tests/test_unit_sottofondo.py:2378` — round-trip §7 col kernel vero e il forte finto. Esito **ok**: 10 contatti con la fonte, nessuna firma, avviso «(in 2 turni)». Uccide il mutante del for-else.
- `tests/test_unit_kernel.py:16241` — T127a/b. Esito **ok**, con la riserva cosmetica già detta per `gas.py:6509` e `gas.py:6611`.

**Esecuzione sull'indice esportato**: sottofondo 233 passed; kernel 1386 PASS 0 FAIL; notte, telegram_voce e voice_server 613 passed.

**Mutanti (18)**
- Uccisi: for-else, azzeramento, avanzamento, `.ferma`, stato, `<=` al posto di `<`, azzeramento nel ciclo, `_nota_piano(…, 0)`, segnale, «(in N turni)».
- Vivi e accettabili: controllo esterno e controllo interno (irraggiungibili nel sottofondo); `not risposta`, `bool(errore)` e `bool(piano)`, equivalenti.
- Vivi ma da coprire: il flag del timer, il `close` dentro il ciclo e la clausola `0 <`.

**Riserve**
- **R-991R7-1 BASSA, da correggere prima del commit.** La clausola `0 < _da_fare(piano)` in `modules/sottofondo/__init__.py:813` esclude un caso: il turno segna l'ultimo passo proprio alla decima chiamata. Sonda col kernel vero: 10 contatti salvati, passi 1 e 2 «riusciti», ma rc 1 e avviso «non è riuscito … 10 iterazioni senza risposta finale». È un falso «non riuscito» proprio sulla prova M1, e il prompt invita a segnare i passi nella stessa risposta degli strumenti.
  - Correzione: `_da_fare(piano) < da_fare_prima`. Basta per la fine: con 0 passi da fare un turno al tetto non avanza, quindi al più un turno in più. `_nota_piano` dice già «scrivi la risposta finale».
  - Aggiungere un test con l'ultimo passo segnato alla decima chiamata.
- **R-991R7-2 BASSA.** La continuazione non riporta le azioni già in attesa di firma (la parte «Non chiederle di nuovo» di `_nota_ripresa`). Il doppione di `gas.py:4391` le copre solo se gli argomenti sono identici: con argomenti diversi parte una seconda richiesta di firma. Proposta: aggiungere alla nota della continuazione l'elenco `in_firma` preso da `passi`.
- **R-991R7-3 COSMETICA (test).** Restano vivi i mutanti:
  - controllo esterno e controllo interno, cioè i due punti `gas.py:6509` e `gas.py:6611` (servono test punto per punto);
  - il flag del timer `chiuso_da_altri`;
  - il `close` dentro il ciclo. Questo NON è equivalente: `close = getattr(turno, "close")` tiene vivo il generatore, quindi il finally del primo turno (storia, turno_fine, avviso lead) slitterebbe dopo il secondo.
- **R-991R7-4 COSMETICA.** «(in N turni)» (`modules/sottofondo/__init__.py:1348`) conta solo i turni del processo attuale; dopo una ripresa i turni di prima non entrano. Viene dal contatore non salvato.

**Sui limiti che vuoi dichiarare**: sono corretti tutti e quattro. Aggiungi R-991R7-1 se non la correggi, e R-991R7-2. Il default di 2 continuazioni porta il costo da 11 a fino a 31 chiamate al forte per compito (1 per il piano più 3 turni da 10): va presentato all'operatore come scelta da confermare. §8 resta rispettato, perché il tetto per turno non cambia.

**Rischi esclusi**
- Comportamento con il `claude -p` vero e sul Mac non verificato: qui si prova solo col forte finto.
- Non ho misurato i tempi reali della durata massima con 3 turni.
- Non ho rifatto la verifica dei 1734 test complessivi con la suite gate e la suite server: ho rifatto kernel, sottofondo, notte, telegram_voce e voice_server.

**Memoria**: riga `#991-R7` e tre lezioni aggiunte in `/home/user/Gas/.claude/agents/memoria_revisore.md`, committate da `scripts/commit_memoria_revisore.sh`. Il commit 98c60cb5 è ora l'HEAD del ramo, quindi la base del tuo commit non è più 56ea462f; il diff staged è intatto (sha256 d0ff11b6). Se correggi R-991R7-1 il diff cambia e serve un nuovo giro del revisore prima di `segna_review_ok.sh`.

### Review #992-R7 (commit 81c32738)

## VERDETTO: APPROVATO

Review #992-R7. È il secondo giro della R7 fetta 6 (prova M1). Il diff staged è su `claude/prova-m1-autonomia`: 4 file, +486/−11. Lo sha256 del diff staged è a0a68425 e non è cambiato tra l'inizio e la fine della review. Sui 4 file l'indice coincide con il working tree. Ho esportato l'indice in una cartella di prova e lì ho lanciato le suite e i mutanti.

Letture fatte prima della review: CLAUDE.md (sezioni 5, 8 e 10), `reports/stato_progetto.md` (sezioni R7, PR aperte, decisione 11, riserve R7) e la memoria del revisore (lezioni del 17-12 comprese).

**Elementi del diff esaminati**

1. `modules/sottofondo/__init__.py:817` — la condizione `_da_fare(piano) < da_fare_prima` ora è senza `0 <` (R-991R7-1).
   - Rischio: che la continuazione non finisca mai, oppure che si perda la risposta finale.
   - Il numero dei passi da fare non può crescere: `segna_passo` accetta solo «fatto» o «fallito» (`modules/sottofondo/__init__.py:753`). Quindi l'avanzamento stretto, insieme al tetto di `_continuazioni_max()` (al più 5), garantisce che il ciclo finisca.
   - Se i passi da fare erano già zero, un altro turno al tetto si ferma.
   - Mutante con `0 <` rimesso: falliscono esattamente i 3 test dichiarati (`tests/test_unit_sottofondo.py:2294`, `tests/test_unit_sottofondo.py:2306`, `tests/test_unit_sottofondo.py:2503`).
   - Mutante con `<=`: falliscono 2 test (quello senza avanzamento e quello «tutti segnati»).
   - Esito: ok.
2. `modules/sottofondo/__init__.py:823` — `_nota_continuazione` elenca le azioni ferme alla firma (R-991R7-2).
   - Rischio: che testo dei tool o di terzi finisca nel prompt.
   - Prende solo i nomi da `passi`. Quei nomi sono validati da `_segna_passo` (`modules/sottofondo/__init__.py:575`): solo strumenti registrati che rispettano `_NOME_STRUMENTO`.
   - Il test `tests/test_unit_sottofondo.py:2325` verifica che «TESTO-DI-TERZI» e il nome di un tool già eseguito non compaiano.
   - Il mutante con la firma tolta viene ucciso.
   - Esito: ok.
3. `modules/sottofondo/__init__.py:1282` — `close()` di ogni turno dentro il ciclo.
   - Rischio: che il finally del turno (storia, fine del turno, avvisi) scatti dopo il turno seguente.
   - Il mutante senza `close()` viene ucciso da `tests/test_unit_sottofondo.py:2316`.
   - Esito: ok.
4. `modules/sottofondo/__init__.py:1292` — il flag `chiuso_da_altri` del timer.
   - Rischio: che parta un altro turno quando la scrittura del «ko» è fallita.
   - Il mutante senza flag viene ucciso da `tests/test_unit_sottofondo.py:2344`.
   - Esito: ok.
5. `gas.py:6509`, `gas.py:6611`, `gas.py:6850` — i tre punti in cui il kernel segnala il tetto di chiamate.
   - Ho tolto il segnale a un punto per volta, sulla suite intera del kernel.
   - Senza segnale al controllo esterno (`gas.py:6509`): 1387 PASS 1 FAIL (T127c, `tests/test_unit_kernel.py:16292`).
   - Senza segnale al controllo interno (`gas.py:6611`): 1387 PASS 1 FAIL (T127d, `tests/test_unit_kernel.py:16299`).
   - Senza segnale al for-else (`gas.py:6850`): la suite del kernel resta verde, 1388 PASS. T127a (`tests/test_unit_kernel.py:16241`) passa lo stesso, perché `run_turn_scriptato` ha due rung gemini e il segnale lo dà il controllo esterno del secondo.
   - Lo stesso mutante del for-else viene però ucciso nella suite del sottofondo: falliscono i due round-trip col kernel vero (`tests/test_unit_sottofondo.py:2450`, `tests/test_unit_sottofondo.py:2503`), dove la cascata «forte» ha un solo rung. Questa suite gira in CI (`.github/workflows/ci.yml:256`).
   - Il ciclo da 10 iterazioni (§8) e `MAX_CHIAMATE_TURNO` non sono toccati.
   - Esito: ok.
6. `modules/sottofondo/__init__.py:1303` — la nota di ripresa con `riprese=1`. Il mutante con 0 viene ucciso da 2 test. Esito: ok.

**Wall of Shame**
- Nel diff non c'è slicing della history. Gli slicing aggiunti stanno solo in stringhe di diagnostica dei test e in una lista di chiamate finte.
- Il codice di produzione non simula l'output di nessun tool. Nei due round-trip §7 col kernel vero gli strumenti `read_file`, `salva_contatto` e `segna_passo` vengono eseguiti davvero.
- §9: `_da_continuare` non solleva mai eccezioni. Il ciclo resta dentro il try/except esterno: in caso di errore il compito finisce «ko», mai in crash.

**Esiti sull'indice esportato**
- Sottofondo: 239 passed (+24, il conto torna).
- Kernel: 1388 PASS 0 FAIL, rc 0.
- Mutanti: 9, tutti uccisi da almeno una delle suite che girano in CI.

**Nota, non è una riserva:** l'etichetta di T127a può far pensare che il test copra il for-else, ma nella suite del kernel non lo copre. Il for-else è coperto solo dalla suite del sottofondo. Ritoccare il commento è facoltativo.

**Riserve ancora aperte dal giro precedente:** R-991R7-4 (COSMETICA). È dichiarata nello stato insieme al conto delle continuazioni non salvato e al costo (fino a 31 chiamate al forte per compito), presentato come decisione 11 da confermare dall'operatore.

**Rischi esclusi, non verificati:**
- Il comportamento col forte vero (`claude -p`) sul Mac: qui non si può riprodurre, i test usano un forte finto.
- La gara tra il controllo del flag e l'avvio del turno seguente quando il timer scatta proprio in quell'istante. L'arresto del processo da parte del timer la copre, ma non l'ho provata.
- Le suite notte, telegram_voce e voice_server non le ho rilanciate: la modifica a `gas.py` è identica a quella del giro #991, dove erano verdi (613 passed).

Memoria aggiornata con la riga `#992-R7` e una lezione (`run_turn_scriptato` ha due rung gemini, quindi non prova il for-else). Commit atomico 86e7231e fatto con `scripts/commit_memoria_revisore.sh`. Il diff staged non è cambiato (sha256 a0a68425).

File rilevanti:
- /home/user/Gas/modules/sottofondo/__init__.py
- /home/user/Gas/gas.py
- /home/user/Gas/tests/test_unit_sottofondo.py
- /home/user/Gas/tests/test_unit_kernel.py
- /home/user/Gas/.claude/agents/memoria_revisore.md
- Copie dei mutanti e output delle suite: /tmp/claude-0/s/503663808920/scratchpad/r992

### Review #993-R7-merge (merge di origin/main 5c90f36a, commit 4804189b)

## VERDETTO: APPROVATO CON RISERVE

Merge in corso di origin/main 5c90f36a (#480, #485) nel ramo `claude/prova-m1-autonomia`. HEAD è **2a2cdc16** e non «5b…» come scritto nella richiesta: correggilo in handoff e report. La base è 56ea462f. Lo sha256 del diff staged è a5e71447…, 8 file, ed è rimasto uguale prima e dopo la review. L'indice coincide con il working tree, tranne la memoria (vedi sotto).

**Il merge non perde nulla**
- Ho confrontato i blob dell'indice con quelli dei due lati, file per file:
  - File cambiati solo da main: l'indice è identico a main. Sono `scripts/bot_esito.py`, `.github/workflows/verifica-bot.yml`, `tests/test_unit_verifica_bot.py`, `tests/dati_verifica_bot/verdetto_479_032a780e.txt`, `reports/bacheca.md` e `reports/handoff.md`.
  - File cambiati solo dal ramo: l'indice è identico a HEAD. Sono `gas.py`, `modules/sottofondo/__init__.py`, `tests/test_unit_kernel.py`, `tests/test_unit_sottofondo.py` e `reports/roadmap.md`.
  - `reports/ultimo_report.md` e `reports/diff_sessione.md` sono quelli di HEAD (regola 3).
- `.claude/agents/memoria_revisore.md` coincide esattamente con l'unione a tre vie (merge-file base + main + ramo, 0 differenze).
- `reports/stato_progetto.md`, rispetto alla merge-file, cambia solo nelle zone in conflitto e nelle due righe che hai indicato.
- Nessun marcatore di conflitto, `git diff --cached --check` pulito, `ls-files -u` vuoto.
- Test sull'indice esportato:
  - `tests/test_unit_verifica_bot.py`, `tests/test_unit_gasmerge.py` e `tests/test_unit_sottofondo.py`: 1406 passed.
  - `tests/test_unit_kernel.py`: 1388 PASS, 0 FAIL, rc 0.

**Elementi del diff esaminati**
- `scripts/bot_esito.py:815` — la doppia guardia `_A_CAPO_NASCOSTO` in `merge_autonomo` (testo grezzo, poi testo pulito). Rischio esaminato: che l'unione perda la correzione della V-1 del bot sulla #485. Il blob è identico a main dad8717a e i controlli sono alle righe 815 e 818. Esito: ok.
- `scripts/bot_esito.py:789` — la regex `_A_CAPO_NASCOSTO` (\r, VT, FF, NEL, U+2028/2029, commenti e tag di blocco). Rischio esaminato: una versione intermedia della #480 rimasta al posto di quella finale della #485. È la versione di 5c90f36a. Esito: ok.
- `tests/test_unit_verifica_bot.py:2219` — `test_titolo_nascosto_toglie_il_merge_autonomo`, con la controprova del merge autonomo True senza la riga. Rischio esaminato: test della #485 persi. Il blob è identico a main e la suite passa. Esito: ok.
- `.github/workflows/verifica-bot.yml:170` — nel prompt del bot, la forma fissa «V-1 della verifica esterna #N» e niente `<br>`/`<p>`. Rischio esaminato: che il prompt del ramo (fermo alla base) sovrascriva quello di main. Il ramo non tocca il file. Esito: ok.
- `reports/stato_progetto.md:167` — la voce delle riserve della #485, passata da «(aperta)» a «(mergiata il 17-12, 5c90f36a)». Ci sono ancora le COSMETICHE (docstring e commento «nel testo GREZZO»), il limite dichiarato e il rischio residuo. Esito: ok.
- `reports/stato_progetto.md:158` — il rinvio della #485 (test sull'uid dell'orfano e 4 BASSE del secondo passaggio di M1). La riga tolta dalle «PR aperte» lo citava. Rischio esaminato: riserva persa. È ancora tracciato in questa voce delle riserve della #482, e `reports/stato_progetto.md:157` ha la V-1 della verifica esterna sull'uid. Le riserve della #480 sono in `reports/stato_progetto.md:159`. Esito: ok, la tua verifica è confermata.
- Contesto: `gas.py:6850` (il segnale nel for-else) e `modules/sottofondo/__init__.py:817` (avanzamento stretto) sono uguali a HEAD 2a2cdc16, quindi il codice approvato al #992-R7 è intatto. Esito: ok.

**Riserve (entrambe COSMETICHE)**
1. R-993R7M-1 — `reports/stato_progetto.md:68` dice «ricontrollato via API … (aperte: la PR della fetta R7-6, #487, #483, #413)». Via API REST sono aperte solo #487, #483 e #413. Dal ramo non esiste nessuna PR, e il ramo non è ancora su origin (`ls-remote` vuoto). Nel fine-task, dopo averla aperta, scrivi il numero della PR.
2. R-993R7M-2 — La riga #481 del ramo, che rimandava alla voce «R6 pin-campi», è stata sostituita da quella di main (`reports/stato_progetto.md:51`), che ha solo un rimando generico. Nessuna perdita: la voce esiste in `reports/stato_progetto.md:181`.

**Note di processo**
- `reports/handoff.md` è ancora quello della #485: riscrivilo prima del push, altrimenti `handoff-check` lo valuta su un dossier che non è di questo ramo.
- Memoria del revisore: ho aggiunto in coda a `/home/user/Gas/.claude/agents/memoria_revisore.md` la riga `#993-R7-merge` e 2 lezioni, **non in staging**.
  - `scripts/commit_memoria_revisore.sh` è fallito in modo sicuro: git rifiuta il commit parziale durante un merge. Ha scritto un warning in `gas_debug.log` ed è uscito con 0. L'indice non è cambiato (sha a5e71447 confermato).
  - Dopo il commit del merge, rilancia lo script per committare la riga. In alternativa la porta il fine-task.
  - Il marcatore `.review_ok` va rigenerato sul diff staged attuale, che è invariato.
- Il hook del gate blocca ogni comando Bash che contiene, nel testo, la parola del commit di git, anche dentro un heredoc. È la causa del mio primo tentativo bloccato, che non ha modificato nulla.

**Rischio escluso**
- Non ho rifatto i mutanti né le sonde sul codice del bot: il codice è identico byte per byte a quello già rivisto in #984–#994-BOT su main.
- Non ho verificato il comportamento del bot vero su GitHub con il prompt nuovo. Per esempio, non so se citerà ancora a inizio riga e darà il falso rosso della #485: non è riproducibile in locale e sta già nel rischio residuo della #485.
- Non ho controllato «Da fare sul Mac»: il merge non cambia codice che gira sul Mac (`gas.py` e `modules/` sono uguali a HEAD).

### Review #1003-R7-merge (merge di origin/main 57bb9871, commit a9751ded)

## VERDETTO: APPROVATO CON RISERVE

Review #1003-R7-merge (chat R7): merge in corso di origin/main 57bb9871 (#483, #487, #489) in `claude/prova-m1-autonomia` (PR #488, HEAD 71e2d7a7, base 5c90f36a). Diff in staging: 11 file, +947/−89, sha256 3c89ab7a. Lo sha è lo stesso prima e dopo la review e l'indice coincide col working tree. Ho fatto le tre letture obbligatorie: CLAUDE.md §5, lo stato del progetto e la memoria del revisore.

**Il merge del codice non perde nulla.**

Elementi del diff che ho esaminato:
- `tests/test_unit_kernel.py:16291` — il blocco T127 di main (firme a voce). Rischio esaminato: che fosse tagliato o mescolato col blocco del ramo. Ho ricostruito il file atteso come «main intero + blocco R7 di HEAD (righe 16231-16315) con 127→129, prima del riepilogo» ed è identico all'indice byte per byte. Il `finally` di main con `_orig127`/`_sv127` dict è intatto (`tests/test_unit_kernel.py:16366`). — ok
- `tests/test_unit_kernel.py:16378` — il blocco T129, cioè il segnale `turno_al_tetto_chiamate` della R7 fetta 6. Rischio esaminato: che la sostituzione cieca 127→129 avesse cambiato qualche numero. Ho controllato le occorrenze: sono tutte nomi o etichette (`_k127`, `_Cli127`, `t127_`, `T127a-d`…), nessun valore numerico. Nel file non c'è nessun T128 o T129 di altri. Il `finally` è a `tests/test_unit_kernel.py:16457`. Il blocco è completo con a-d. — ok
- `gas.py:112` e `gas.py:6341` — `gas.py` è uscito da un'unione automatica. Rischio esaminato: un'interazione tra le due parti. `git merge-file` base+main+ramo è pulito e uguale all'indice. Main tocca solo le lezioni in testa al file (import di `store.py` a `gas.py:32`, Cn a `gas.py:112`, caratteri vuoti a `gas.py:128`). Il ramo tocca solo il segnale (`gas.py:6341`, `gas.py:6522`, `gas.py:6624`, `gas.py:6863`). Non c'è contatto. Non ho trovato slicing della history nelle righe aggiunte. — ok
- File toccati solo da main (gate.py, store.py, bot.py, conftest, test della voce, design_cancello): identici a main. File toccati solo dal ramo (sottofondo e il suo test): identici a HEAD. La roadmap viene da un merge-file pulito uguale all'indice. `ultimo_report`, `diff_sessione` e `handoff` sono uguali a HEAD (regola 3). — ok
- `.claude/agents/memoria_revisore.md:2381` — la memoria contiene esattamente main più le 9 righe del ramo (#991-R7…#993-R7-merge), e i caratteri U+2028 sono 3 prima e 3 dopo. — ok
- `reports/stato_progetto.md:73` — l'elenco «PR aperte» corrisponde all'API REST che ho rieseguito: aperte #494, #493, #492, #491, #490, #488 e #413. La #483 (888fb5b3), la #487 (be051c92) e la #489 (57bb9871) risultano mergiate con questi SHA. La riga della #489 tra le riserve (`reports/stato_progetto.md:107`) contiene anche le decisioni del §0 del suo handoff. — ok

**Esecuzioni sull'indice esportato:**
- Kernel: **1400 PASS, 0 FAIL**, rc 0.
- **Kernel su main 57bb9871: 1396 PASS, 0 FAIL, rc 0** (è il numero che ti serve per l'handoff).
- I nomi dei check coincidono tra le due esecuzioni. L'unica differenza sono T129a-d, quindi tutti i check di main girano anche sull'indice.
- sottofondo + telegram_voce + gate: 1220 passed, come avevi detto tu.
- Tutte le altre suite pytest passano, con due eccezioni dovute all'ambiente:
  - web_browser: 34 falliscono perché qui non c'è `bwrap`. Nessuno dei due lati ha toccato quei file.
  - cassetta: 2 falliscono solo nella copia esportata, che non è un repo git. Nel repo vero passano tutti (227 passed).

**Riserve** (riguardano solo lo stato, non il codice; da sistemare nel fine-task):
- **R-1003R7M-1 BASSA** (regola 3 di `reports/lavoro_parallelo.md`). Sulla #487 c'era una «Bot V-1 BASSA aperta»: la riga R8 «ElevenLabs a pagamento: non scelto» contraddice il codice, ed è ancora a `reports/roadmap.md:252`. Su main questo finding stava solo nella riga «PR aperte» della #487, e nel merge è sparito dallo stato. Anche l'handoff della #489 lo rimandava alla #487, che è stata mergiata senza correggerlo, quindi oggi non lo segue nessuno. Rimedio: aggiungere in «Riserve aperte» una riga «#487 (mergiata il 17-12, be051c92), riserve: …».
- **R-1003R7M-2 BASSA.** La riga della #483 tra le mergiate (`reports/stato_progetto.md:54`) dice «riserve in «Riserve aperte»», ma lì non c'è nessuna voce #483, e non c'era nemmeno su main. La tua frase «le riserve di #483 sono già nello stato di main» vale per la #489, non per la #483. Le BASSE dichiarate nel report della #483 (su 888fb5b3) non sono tracciate da nessuna parte:
  - U+1D159 ancora accettato;
  - Cn che dipende dalla versione Unicode di Python;
  - circa 1,6 bit nascosti per ogni simbolo So nel DB;
  - «ok\t» ora rifiutata.
  Rimedio: aggiungere la riga «#483 (mergiata il 17-12, 888fb5b3), riserve: …».
- **COSMETICHE:**
  - L'introduzione di «PR aperte» (`reports/stato_progetto.md:71`) è ancora ferma a «ricontrollato via API … alle 19:30 UTC (aperte: #487, #483, #413 …)» e contraddice l'elenco subito sotto.
  - L'intestazione dice «22:45 UTC», ma alle 22:43 UTC (dal mio `date`) il file era già in staging.
  - «#490, #491, #494 impilate sulla #488»: in realtà è una catena, #490 sulla #488, #491 sulla #490, #494 sulla #491.

**Rischi esclusi** (non li ho verificati, con il motivo):
- Le suite web_browser non sono verificate qui perché manca `bwrap`. Non sono toccate dal merge e la CI le lancia.
- La CI e il comportamento sul Mac non li ho verificati: non sono riproducibili qui.
- Non ho rivisto la semantica di sicurezza della #489: l'hanno già fatto le review #995-#997, la verifica esterna e il bot. Qui ho controllato solo la sua integrazione col ramo.

**Note per te:**
1. I rami impilati portano ancora il blocco R7 col nome «T127»: #490 a `tests/test_unit_kernel.py:16286` del suo ramo, #491 a 16305, #494 a 16312, e la #494 ha anche un T128 «rubrica pulita». Quando li riallinei avranno lo stesso conflitto col T127 di main: va presa la versione T129 della #488, e il T128 resta.
2. Contatore: ho scritto la riga `#1003-R7-merge` (con una lezione) in coda alla memoria, ma solo nel working tree. Il numero è #1003 perché i rami impilati usano già fino a #1002-R7. Lo script di salvataggio è uscito con rc 0 e ha scritto in `gas_debug.log` il warning «cannot do a partial commit during a merge», come mi aspettavo. L'indice è rimasto intatto (sha 3c89ab7a).
   - Chiudi il merge con questo indice, poi aggiungi la memoria nel salvataggio di fine-task.
   - Se la aggiungi prima, il diff staged cambia e il marcatore della review non vale più.
3. Per errore ho creato il file `/k_main.rc` fuori dal repo: una variabile vuota in un sottoprocesso, contenuto «main rc=1», innocuo. Il controllo di sicurezza mi ha impedito di cancellarlo: se vuoi, toglilo tu.

File rilevanti:
- /home/user/Gas/reports/stato_progetto.md
- /home/user/Gas/tests/test_unit_kernel.py
- /home/user/Gas/.claude/agents/memoria_revisore.md
- log del kernel: /tmp/claude-0/s/503663808920/scratchpad/k_idx.log e /tmp/claude-0/s/503663808920/scratchpad/k_main.log

## §5 DELTA TEST DEL MOTORE

`python tests/test_unit_kernel.py` con `HF_HUB_OFFLINE=1` (nel container il modello di embedding non si scarica: T30e in SKIP):

```
main 57bb9871:        === RIEPILOGO: 1396 PASS, 0 FAIL ===
a9751ded (ramo):      === RIEPILOGO: 1400 PASS, 0 FAIL ===
```

+4 controlli (T129a-d, ex T127a-d). Conteggio di main rifatto dal revisore #1003-R7-merge. `pytest tests/test_unit_sottofondo.py tests/test_unit_telegram_voce.py tests/test_unit_gate.py`: 1220 passed sul merge (sottofondo: main 215, ramo 239). Nessun FAIL.

## §6 STATO CI

- `71e2d7a7` (head prima del riallineamento): CI run 50136177633 success; verifica-bot APPROVATO CON RISERVE; verifica esterna APPROVATO CON RISERVE (issuecomment-7818019986).
- `a9751ded`, `f6d9bc1a`: nessuna run su questi SHA (pushati col commit di fine-task).
- Commit di fine-task: run non ancora disponibile alla scrittura dell'handoff.

## §7 RISERVE APERTE

- #488: bot V-1 BASSA (decisione 11, confermata da M1), V-2 COSMETICA (contatore dopo una ripresa: chiusa nella #490); verifica esterna V-1 BASSA (costo non provato col forte vero), V-2 BASSA (la continuazione può rifare passi con effetti: nota con gli strumenti usati nella #490), V-3 COSMETICA (etichetta del test del segnale), V-4 (= R-991R7-4, chiusa nella #490).
- R-991R7-4 COSMETICA (chiusa nella #490); limiti dichiarati nello stato (voce «R7»).
- #1003-R7-merge: R-1003R7M-1 e R-1003R7M-2 BASSE (riserve di #487 e #483 portate nello stato in questo commit).

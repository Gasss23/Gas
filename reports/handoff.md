# HANDOFF — Dossier di fine sessione

**Sessione:** 2026-12-17 — Prova M1 come compito lungo, R7 fetta 6

Sotto-chat di M1. Ramo `claude/prova-m1-autonomia` da main `56ea462f` (dopo la #481), riallineato a main `5c90f36a` (#480, #485). Compito di M1 del 17-12 (priorità dell'operatore «autonomia di lavoro»): far girare in locale la prova M1 della roadmap («trova 10 potenziali clienti di tipo X e salvali in rubrica con la fonte», zero domande) come compito lungo del direttore v2 (R7), trovare dove Gas si ferma e correggere il primo ostacolo vero.

## §0 DECISIONI UMANE RICHIESTE

1. Merge della PR #488 (https://github.com/Gasss23/Gas/pull/488), dopo bot e verifica esterna (etichetta `verifica` messa).
2. Decisione 11 di `reports/stato_progetto.md`: col default di 2 continuazioni un compito in sottofondo può costare fino a 31 chiamate al forte invece di 11 (sempre dentro il tetto del giorno e la durata massima di un'ora). Applicata, da confermare dall'operatore; `GAS_SOTTOFONDO_CONTINUAZIONI=0` torna a prima.

## §1 SCOPE & ESITO FETTE

- **Prova M1 in locale col forte finto**: `FATTA`. Script nello scratchpad (non nel repo), dati inventati, niente rete: richiesta a voce → `in_sottofondo` → piano → turno → avviso. Chiamate raggruppate: riuscita in 6 chiamate; medie: riuscita in 9; un contatto per risposta: al tetto di 10 chiamate con 7 contatti su 10, compito «non riuscito».
- **Primo ostacolo vero (R7 fetta 6)**: `FATTA`. Il compito in sottofondo era un solo turno (al più 10 chiamate, CLAUDE.md §8). Ora il kernel segnala `turno_al_tetto_chiamate` e il compito continua in un turno nuovo dal primo passo da fare se il piano è avanzato (o per la sola risposta finale), al più `GAS_SOTTOFONDO_CONTINUAZIONI` volte (default 2, tetto 5). Review #991-R7 APPROVATO CON RISERVE, riserve R-991R7-1/2/3 chiuse nella stessa fetta, #992-R7 APPROVATO.
- **`in_sottofondo` anche da Telegram**: `DEFERITA — secondo ostacolo, fetta successiva`.
- **Strumento web per la prova M1**: `DEFERITA — accendere il browser sul server è una decisione dell'operatore (roadmap R6)`.
- **Prova dal vero sul Mac col forte vero**: `DEFERITA — si fa sul Mac dopo il merge`.
- **Merge di origin/main `5c90f36a`** (#480, #485): `FATTA`. Codice unito in automatico; conflitti solo nei report (log di sessione nostri, stato unito a mano). Review #993-R7-merge APPROVATO CON RISERVE (due COSMETICHE nei report: R-993R7M-1 corretta, R-993R7M-2 dichiarata).
- **V-1 BASSA del bot sull'head de3bcdaf della #481**: `FATTA` (registrata nello stato, voce «R6 pin-campi»).
- **PR**: `FATTA` — #488, etichetta `verifica`.

## §2 GIT DIFF --STAT (sessione)

```
 .claude/agents/memoria_revisore.md |   9 +++++++++
 gas.py                             |   7 +++++++
 modules/sottofondo/__init__.py     | 102 +++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++-----------
 reports/diff_sessione.md           |  28 ++++++++++++----------------
 reports/handoff.md                 | n/d
 reports/roadmap.md                 |   3 ++-
 reports/stato_progetto.md          |  22 +++++++++++++---------
 reports/ultimo_report.md           |  67 +++++++++++++++++++++++++------------------------------------------
 tests/test_unit_kernel.py          |  85 +++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++
 tests/test_unit_sottofondo.py      | 303 +++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++
```

NB: regola «n/d» — il conteggio di `reports/handoff.md` non è misurabile mentre lo si scrive; riga di totale tolta. Base: `5c90f36a` (main dopo il merge della #485, punto di fork attuale del ramo; il ramo era nato da `56ea462f`).

## §3 GIT LOG --ONELINE (sessione)

```
d826ca92 chore(revisore): memoria review #993 — APPROVATO CON RISERVE
4804189b merge: origin/main 5c90f36a (#480 #485) in claude/prova-m1-autonomia
2a2cdc16 docs(fine-task): R7 fetta 6 — stato, roadmap e report della prova M1
81c32738 feat(sottofondo): R7 fetta 6 — il compito lungo continua oltre le 10 chiamate di un turno se il piano avanza (prova M1)
86e7231e chore(revisore): memoria review #992 — APPROVATO
98c60cb5 chore(revisore): memoria review #991 — APPROVATO CON RISERVE
```

NB: qui ci sono tutti i commit del ramo dalla base, compresi quelli dei report; manca solo il commit di fine-task che contiene questo file, per costruzione. Il merge porta in questo log solo i commit del ramo.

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

## §5 DELTA TEST DEL MOTORE

`python tests/test_unit_kernel.py` con `HF_HUB_OFFLINE=1` (nel container il modello di embedding non si scarica: T30e in SKIP):

```
main 56ea462f:        === RIEPILOGO: 1384 PASS, 0 FAIL ===
81c32738 (ramo):      === RIEPILOGO: 1388 PASS, 0 FAIL ===
```

+4 controlli (T127a-d). Il merge di main non tocca `gas.py` né `modules/` (kernel 1388 PASS 0 FAIL rifatto dal revisore #993-R7-merge sull'indice del merge). `pytest tests/test_unit_sottofondo.py`: 215 passed su main, 239 sul ramo (+24). Primo giro, con notte, telegram_voce, voice_server, voice_contesto, server e gate: 1734 passed, 2 skipped. Dopo il merge: verifica_bot, gasmerge e sottofondo 1406 passed. Nessun FAIL.

## §6 STATO CI

- `81c32738`, `2a2cdc16`, `98c60cb5`, `86e7231e`, `4804189b`: nessuna run su questi SHA (pushati insieme a `d826ca92`, una sola run sul commit di testa).
- `d826ca92` (push del ramo, PR #488): CI run 50135816839 in corso alla scrittura (`unit-suite` in corso, `handoff-check` failure: l'handoff era ancora quello della #485, arrivato col merge di main; questo commit lo sostituisce); verifica-bot run 50135878210 in corso.
- Commit di fine-task: run non ancora disponibile alla scrittura dell'handoff.

## §7 RISERVE APERTE

- R-991R7-4 COSMETICA: «(in N turni)» conta solo i turni del processo attuale (il conteggio delle continuazioni non è salvato; dopo una ripresa riparte da 0, limitato da riprese e durata).
- Limiti dichiarati nello stato (voce «R7»): costo fino a (1 + continuazioni) × 10 chiamate al forte per compito (decisione 11); la continuazione di solito vede solo il proprio prompt; un avviso «lead non fidati» per turno; provata solo col forte finto.
- R-993R7M-2 COSMETICA: la riga #481 tra le mergiate ha un rimando generico alle riserve (la voce «R6 pin-campi» resta).
- 👤 Decisione 11 (§0).

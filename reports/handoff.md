# HANDOFF — Dossier di fine sessione

**Sessione:** 2026-12-17 — Prova M1: R7 fetta 6 (#488) e `in_sottofondo` da Telegram (#490), riallineate a main 57bb9871

Sotto-chat di M1, priorità dell'operatore del 17-12 «autonomia di lavoro»: far riuscire da sola la prova M1 della roadmap («trova 10 potenziali clienti di tipo X e salvali in rubrica con la fonte», zero domande) come compito lungo del direttore v2 (R7). Due fette: PR #488 (ramo `claude/prova-m1-autonomia`, da main `56ea462f`, riallineato a `5c90f36a`) e PR #490 (ramo `claude/sottofondo-da-telegram`, **impilato sulla #488**: questo dossier copre il diff della #490 rispetto a main, che contiene anche la #488 finché non è mergiata).

## §0 DECISIONI UMANE RICHIESTE

1. Merge della PR #488 (https://github.com/Gasss23/Gas/pull/488), verde e pronta, poi della PR #490 (https://github.com/Gasss23/Gas/pull/490). La #490 ha una MEDIA della sua verifica esterna (V-1, «`in_sottofondo` da testo senza firma»), chiusa nella #491 col test a testo e registrata come decisione 12: il merge lo decide l'operatore.
2. Decisione 11 (fino a 31 chiamate al forte per compito): confermata da M1 il 17-12.
3. Decisione 12 (`in_sottofondo` a testo senza firma a finestra pulita): applicata da M1, da confermare dall'operatore.
4. #488: il primo commento di verifica esterna (issuecomment-7817847220) contiene per errore il testo della verifica della #467; quello valido è issuecomment-7818019986. Decide M1.

## §1 SCOPE & ESITO FETTE

- **Prova M1 in locale col forte finto**: `FATTA`. Script nello scratchpad (non nel repo), dati inventati, niente rete: col modello che salva un contatto per risposta il compito finiva le 10 chiamate di un turno con 7 contatti su 10 e chiudeva «non riuscito».
- **#488, R7 fetta 6** (il compito continua oltre le 10 chiamate di un turno se il piano avanza): `FATTA`. Review #991-R7 (riserve chiuse nella fetta), #992-R7 APPROVATO, merge di main #993-R7-merge. CI verde; bot e verifica esterna APPROVATO CON RISERVE (riserve nello stato, voce «R7»).
- **#490, `in_sottofondo` da Telegram e terminale**: `FATTA`. Offerto in ogni turno dell'operatore (voce, Telegram, terminale), mai nei turni effimeri, nel giro notturno né dentro il compito; negato prima del cancello dove non è offerto; flag azzerato a fine turno; a voce si leggono solo i compiti nati a voce.
- **#490, riserve della #488**: `FATTA`. Continuazioni contate per il compito (`<id>.turni`: bot V-2, R-991R7-4); nota della continuazione con gli strumenti già usati (verifica esterna V-2).
- **Review della #490**: #994-R7 APPROVATO CON RISERVE (MEDIA e BASSE chiuse nella fetta), #995-R7 APPROVATO CON RISERVE (R-995R7-1 BASSA, R-995R7-2 e R-995R7-3 COSMETICHE: nello stato).
- **Strumento web per la prova M1**: `DEFERITA — accendere il browser sul server è una decisione dell'operatore (roadmap R6)`.
- **Prova dal vero sul Mac**: `DEFERITA — dopo il merge di #488 e #490`.
- **Riallineamento a main 57bb9871** (#483, #487, #489, attraverso la #488 riallineata): `FATTA`. Review #1003-R7-merge (nella #488) e #1004-R7-merge (merge della #488 in questo ramo) APPROVATO CON RISERVE, solo stato.
- **PR**: `FATTA` — #488 e #490, etichetta `verifica` su tutte e due.

## §2 GIT DIFF --STAT (sessione)

```
 .claude/agents/memoria_revisore.md |  20 ++++++++++++++++
 gas.py                             |  61 +++++++++++++++++++++++++++++++++++++-----------
 modules/sottofondo/__init__.py     | 162 +++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++---------------
 reports/bacheca.md                 |   1 +
 reports/diff_sessione.md           |  22 +++++++++---------
 reports/handoff.md                 | n/d
 reports/roadmap.md                 |   3 ++-
 reports/stato_progetto.md          |  37 +++++++++++++++++++-----------
 reports/ultimo_report.md           |  49 ++++++++++++++++++++++++---------------
 tests/test_unit_kernel.py          | 176 ++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++---------------
 tests/test_unit_sottofondo.py      | 453 +++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++
```

NB: regola «n/d» — il conteggio di `reports/handoff.md` non è misurabile mentre lo si scrive; riga di totale tolta. Base: `57bb9871` (main dopo #483, #487, #489), punto di fork attuale del ramo; il diff comprende anche la #488, su cui la #490 è impilata.

## §3 GIT LOG --ONELINE (sessione)

```
1592d11a chore(revisore): memoria review #1004 — APPROVATO CON RISERVE
7ec8ec4c merge: claude/prova-m1-autonomia (#488 riallineata a main 57bb9871) in claude/sottofondo-da-telegram
a2f52889 docs(fine-task): #488 riallineata a main 57bb9871 — handoff con #1003-R7-merge, riserve di #483 e #487 nello stato
f6d9bc1a chore(revisore): memoria review #1003 — APPROVATO CON RISERVE
a9751ded merge: origin/main 57bb9871 (#483 #487 #489) in claude/prova-m1-autonomia
4940abc0 docs(fine-task): prova M1 — PR #490 impilata sulla #488, handoff con le review #991-R7…#995-R7, riserve di bot e verifica esterna della #488
a2b41a73 feat(sottofondo): in_sottofondo anche da Telegram e terminale (prova M1), continuazioni contate per il compito
1ee1dee6 chore(revisore): memoria review #995 — APPROVATO CON RISERVE
a00e115f chore(revisore): memoria review #994 — APPROVATO CON RISERVE
71e2d7a7 docs(fine-task): R7 fetta 6 — PR #488, handoff con le review #991-R7, #992-R7, #993-R7-merge
d826ca92 chore(revisore): memoria review #993 — APPROVATO CON RISERVE
4804189b merge: origin/main 5c90f36a (#480 #485) in claude/prova-m1-autonomia
2a2cdc16 docs(fine-task): R7 fetta 6 — stato, roadmap e report della prova M1
81c32738 feat(sottofondo): R7 fetta 6 — il compito lungo continua oltre le 10 chiamate di un turno se il piano avanza (prova M1)
86e7231e chore(revisore): memoria review #992 — APPROVATO
98c60cb5 chore(revisore): memoria review #991 — APPROVATO CON RISERVE
```

NB: qui ci sono tutti i commit dalla base, compresi quelli della #488 e dei report; manca solo il commit di fine-task che contiene questo file, per costruzione. Il merge porta in questo log solo i commit del ramo.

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

### Review #994-R7 (primo giro sul diff del commit a2b41a73, prima delle correzioni)

## VERDETTO: APPROVATO CON RISERVE

Review #994-R7. Diff staged su `claude/sottofondo-da-telegram` sopra 71e2d7a7: 4 file, +221/−33. Lo sha256 del diff staged è 17126c1d, uguale prima e dopo la review; indice e working tree coincidono. Letti CLAUDE.md (sez. 5, 8, 9), `reports/stato_progetto.md` e la memoria. Applicata la lezione #695-M2 («la firma gira in un altro kernel: provare `execute_tool_call(..., firmata=True)` su un kernel nuovo»).

**Esiti sull'indice esportato**
- Suite del sottofondo: 250 passed.
- Suite del kernel: 1389 PASS più T79a. T79a fallisce solo nell'esportazione, perché lì `git ls-files` non trova file tracciati; ho rifatto il controllo a mano: 134 file compilano puliti. Il totale è quindi 1390, come dichiarato.
- Suite notte, telegram_voce, voice_server, voice_contesto, gate e manutenzione: 1520 passed.
- `test_unit_server` (server Netcup) non l'ho lanciata.

**Elementi esaminati**
- `gas.py:5208` — `_sottofondo_offerto`: offre lo strumento se il turno non è effimero, il kernel ha la storia e non siamo nel processo in sottofondo. Rischi esaminati: il giro notturno (i kernel hanno `carica_storia=False`, gas.py:8126 e modules/notte/notte.py:1367) e i turni effimeri. Esito: ok, coperti da T105b2 e T105b3. Riserva COSMETICA: il mutante G2, cioè la clausola `nel_sottofondo` tolta, sopravvive a tutte e due le suite. Nel sottofondo l'offerta la ricostruisce `gas.py:6403`, e `accoda` rifiuta comunque perché il posto è occupato; quindi è quasi equivalente, ma `tests/test_unit_sottofondo.py:2486` non lo prova.
- `gas.py:6008` — diniego senza firma se il flag del turno è falso. Rischio esaminato: il percorso firmato R-695-1-M2. Esito: ok. Con `firmata=True` il controllo si salta e T105d lo avvia su un kernel nuovo.
- `gas.py:6353` — il flag si calcola a inizio `run_turn` e non si azzera mai. Esito: riserva BASSA (domanda a, sotto).
- `gas.py:6396` — l'offerta del turno. Esito: ok. Il round-trip §7 vero a testo è in T105b (`tests/test_unit_kernel.py:13028`) e nella prova da Telegram (`tests/test_unit_sottofondo.py:2537`). Quest'ultima usa il kernel vero, fa 10 contatti con la fonte, nessuna firma e un solo avviso, e chiama la fabbrica vera `per_sottofondo`.
- `modules/sottofondo/__init__.py:277` — `_leggi_continuazioni`. Rischi esaminati: file assente, file alterato, eccezioni. Esito: ok. File assente vale 0; file alterato, negativo, booleano o non JSON vale il tetto; nessuna eccezione esce.
- `modules/sottofondo/__init__.py:1329` — il file `.turni` si scrive dopo l'incremento e prima del turno nuovo, con `_scrivi_privato` (0600, nome temporaneo e `os.replace`, che non segue i collegamenti). Esito: ok.
- `modules/sottofondo/__init__.py:942` — il file `.turni` si pulisce insieme a `.passi`, salvo quello del compito attivo. Esito: ok.
- Mutanti: 12, ne muoiono 11. Il mutante «lettura sempre 0» fa fallire 7 test, come dichiarato. Muoiono anche: salvataggio tolto, salvataggio prima dell'incremento, pulizia senza `.turni`, errore di lettura che dà 0, booleano accettato, negativi accettati, file assente che dà il tetto (23 test), `carica_storia` tolta, `effimero` tolto, `_turno_voce` al posto del flag. Resta vivo solo G2.
- `modules/sottofondo/__init__.py:61` — il prefisso del turno cambia. Rischio esaminato: qualcuno che legge il testo vecchio. Esito: ok, nessun altro lettore nel codice.
- Wall of Shame: nessuno slicing della history. L'unico `[-300:]` del diff taglia una stringa nel messaggio di un test. Nessuna simulazione di output: è finto solo il modello, gli strumenti girano davvero. Il tetto §8 non è toccato.

**Risposte alle domande**
- **(a) Flag rimasto vero dopo il turno: rischio latente, oggi non raggiungibile. R-994R7-2 BASSA.**
  - Sonda sull'indice: dopo un turno a testo, `execute_tool_call("in_sottofondo")` senza firma risponde «Compito avviato».
  - Oggi fuori da `run_turn` lo chiama solo `applica_firma` (`gas.py:4623`, sempre con `firmata=True`), e i turni non si sovrappongono: il server voce usa un `HTTPServer` a un thread solo, Telegram un solo ciclo.
  - Il raggio però si allarga: prima era vero solo nel kernel della voce dopo un turno parlato, ora nel kernel di Telegram e del terminale dopo quasi ogni turno.
  - Fix proposto: azzerare `_turno_sottofondo` nel `finally` di `run_turn`, con un test «dopo il turno, senza firma: negato».
- **(b) Sì, è un difetto. R-994R7-1 MEDIA: correggerlo prima del commit, oppure portarlo all'operatore come decisione.**
  - Il job non registra da quale canale è partito, quindi `modules/sottofondo/__init__.py:1417` (letto da `modules/voice/server.py:1243`, contesto) restituisce anche i compiti scritti su Telegram.
  - Sonda: un job nato da un turno a testo, una volta finito, finisce in `da_leggere`. La frase prodotta è «Ho finito il compito… : Mario Rossi, mario@esempio.it, …».
  - Quindi 80 caratteri del compito e 250 della risposta (per la prova M1: nomi ed email dei contatti) vanno a ElevenLabs e si dicono ad alta voce nella stanza.
  - Va contro CLAUDE.md §2: ciò che l'operatore SCRIVE lo legge solo Opus, e il limite con ElevenLabs è dichiarato solo per la voce. Ed è un doppione dell'avviso già arrivato su Telegram.
  - Fix: `_in_sottofondo` mette `"voce": bool(self._turno_voce)` nel job (nuovo argomento facoltativo di `accoda`). `da_leggere` salta i job con `voce` falso; i job vecchi senza il campo valgono come voce, perché nascevano tutti a voce. Più un test.

**Altre riserve**
- **R-994R7-3 BASSA (preesistente, è la R-696-1-M2 ristretta).** Nel giro notturno e nel processo in sottofondo, un `in_sottofondo` non offerto chiamato a finestra contaminata passa dal cancello (`gas.py:6740`) prima del diniego. Sonda: kernel con `carica_storia=False`, prima `read_file` poi `in_sottofondo` → parcheggiato «in_attesa». Una volta firmato, parte. Fix: negarlo prima del cancello, come la manutenzione (`gas.py:6710`), quando `_turno_sottofondo` è falso. La voce R-696-1-M2 dello storico va aggiornata: su Telegram ora è chiusa.
- **COSMETICHE:**
  - il mutante G2 vivo (detto sopra);
  - «(in N turni)» a `modules/sottofondo/__init__.py:1387` vale 1 + continuazioni: dopo una ripresa conta meno turni di quelli fatti davvero, e il commento di `tests/test_unit_sottofondo.py:2604` dice «i turni del compito»;
  - la docstring di `_in_sottofondo` (`gas.py:6004`) dice ancora «solo nei turni parlati»;
  - 4 righe di test oltre 100 caratteri;
  - nello stato, «Prossimi passi 3(a)» va aggiornato.

**Rischi esclusi**
- Prova dal vero sul Mac (Telegram vero, `claude -p` vero, ElevenLabs): non riproducibile qui, provata solo col forte finto.
- Sopravvivenza del processo figlio quando il terminale esce o riceve Ctrl-C: verificata solo leggendo il codice (`start_new_session=True` in `avvia`), non lanciata.
- Suite `test_unit_server` non lanciata.

**Memoria**: riga #994-R7 e 3 lezioni aggiunte; memoria del revisore salvata con lo script (commit a00e115f, solo quel file). Il diff staged del motore è intatto, sha256 ancora 17126c1d.

File utili:
- /home/user/Gas/gas.py
- /home/user/Gas/modules/sottofondo/__init__.py
- /home/user/Gas/modules/voice/server.py
- /home/user/Gas/.claude/agents/memoria_revisore.md
- Sonde: /tmp/claude-0/s/503663808920/scratchpad/sonda.py e /tmp/claude-0/s/503663808920/scratchpad/sonda2.py

### Review #995-R7 (commit a2b41a73)

## VERDETTO: APPROVATO CON RISERVE

Review #995-R7, secondo giro sul diff STAGED del ramo `claude/sottofondo-da-telegram`, sopra a00e115f. Il diff tocca 4 file (+323/−46). Lo sha256 del diff staged è 5b78dc18, uguale prima e dopo la review, e l'indice coincide col working tree su tutti e 4 i file. Prima della review ho letto CLAUDE.md (§5, §2, §8, §9), lo stato del progetto (sezioni R7 e Prossimi passi 3) e la memoria del revisore (#991-R7…#994-R7).

**Elementi del diff esaminati**
- `gas.py:6028`: `_in_sottofondo` passa `voce=bool(_turno_voce)` ad `accoda`. Rischio esaminato: un compito scritto che viene letto a voce. **ok** per i turni a testo. Il mutante K1 (`voce=True`) viene ucciso da T105b e dal round-trip Telegram. Vedi però R-995R7-1 per il percorso firmato.
- `modules/sottofondo/__init__.py:1040`: `accoda` scrive `"voce": bool(voce)` nel compito. Rischio esaminato: il campo che si perde quando il compito viene riscritto (ripresa, in_corso, ok/ko, annulla, letto_a_voce). **ok**: tutte le riscritture leggono il compito, lo modificano e lo riscrivono intero, quindi il campo resta. Il mutante S4 (campo non scritto) viene ucciso.
- `modules/sottofondo/__init__.py:1445`: `da_leggere` salta i compiti con `voce` diverso da True; quelli vecchi senza il campo valgono come voce. **ok**: i mutanti S1 (clausola tolta) e S2 (default False) vengono uccisi. Riserva di test R-995R7-2.
- `gas.py:6940`: `_turno_sottofondo = False` nel finally di `run_turn` (R-994R7-2). **ok**: il mutante K2 viene ucciso da T105b1. Ho controllato che `run_turn` non venga mai chiamato dentro un turno già aperto: l'unico turno effimero, `piano_sottofondo` (`gas.py:5963`), parte prima del turno del compito.
- `gas.py:6722`: `_sottofondo_fuori` nega in_sottofondo prima del cancello, come già fa la manutenzione (R-994R7-3). **ok**: K3 (DENY tolto) viene ucciso da T105b2bis. K4 (messaggio tolto) viene ucciso da T105b2 e T105b2bis. Il percorso firmato (R-695-1-M2, `gas.py:6009`) resta intatto: T105d passa.
- `gas.py:5208`: `_sottofondo_offerto`, con la clausola `nel_sottofondo` (G2). **ok**: `per_sottofondo` crea il kernel con la storia caricata, quindi l'unica cosa che esclude il sottofondo è quella clausola. Il mutante K5 ora viene ucciso da `tests/test_unit_sottofondo.py:2491`.
- `modules/sottofondo/__init__.py:856`: `_nota_continuazione` elenca gli strumenti già usati (V-2 della verifica esterna #488). Rischio esaminato: testo di terzi che entra nel prompt. **ok**: passano solo i nomi presi da `.passi`, controllati con `_NOME_STRUMENTO` e con gli strumenti registrati, mai argomenti; la lista viene da `passi`, aggiornata a ogni turno. Il mutante S5 viene ucciso.
- Citazione di contesto `modules/telegram/bot.py:1130`: il turno Telegram, vocali compresi, non passa mai `voce`, e `applica_firma` si chiama solo dal bot.

**Esiti sull'indice esportato**
- Sottofondo: 252 passed.
- Kernel: 1392 PASS, 0 FAIL, rc 0.
- voice_server + voice_contesto + notte + telegram_voce: 615 passed.
- cassetta + voce_ascolto + gate + manutenzione: 1550 passed.
- Nessuna riga aggiunta supera i 100 caratteri.
- Wall of Shame pulito: nessuno slicing della storia, `_get_window` e il ciclo da 10 iterazioni non sono toccati, nessun output di strumento simulato. I test del round-trip usano il kernel vero e il forte finto.

**Mutanti: 11, di cui 10 uccisi.** Resta VIVO S3, che sostituisce `is not True` con `is False` in `da_leggere`.

**Riserve**
- **R-995R7-1 BASSA (da dichiarare nello stato e nell'handoff).** Un compito chiesto a voce che passa dalla firma (finestra contaminata, T105g) nasce con `voce` False, perché la firma viene applicata solo nel kernel del bot Telegram. Sonda: `execute_tool_call(..., firmata=True)` su un kernel nuovo, e il compito risulta con voce False. Effetto: alla fine non viene più letto a voce, resta solo l'avviso Telegram. È il lato prudente, ma il cambiamento non è dichiarato. Va accettato come limite (nella firma non c'è l'origine della richiesta) e scritto.
- **R-995R7-2 COSMETICA (test).** `tests/test_unit_sottofondo.py:2660`: con un mutante permissivo i compiti ammessi diventano 3, ma `LETTI_MAX=2` (`modules/sottofondo/__init__.py:1419`). Per questo il caso «alterato» non è davvero provato: S3 resta vivo e l'esito dipende dall'ordine dei file. Correzione provata in copia: `monkeypatch.setattr(sf, "LETTI_MAX", 10)` nel test, e S3 viene ucciso.
- **R-995R7-3 COSMETICA (test).** In T105b2bis (`tests/test_unit_kernel.py:13073`) la lettura di `pagina.txt` è negata («esce dalla root di Gas»), perché `GAS_CWD` della suite non è `_tmp105n`. La finestra risulta contaminata solo per il nome dello strumento `read_file`. Il test uccide K3 lo stesso, ma il commento «testo letto da fuori» non è vero: va corretto il commento oppure va fatta riuscire la lettura.

**Rischio escluso.** Non ho verificato il comportamento vero sul Mac: compito lanciato da Telegram col forte vero, avviso reale, server voce acceso che salta i compiti scritti, costo reale fino a 31 chiamate per compito. In questo ambiente non si riproduce: niente `claude -p`, niente Telegram, niente ElevenLabs. Non ho rilanciato nemmeno la suite completa del repo: solo le 9 suite che usano i nomi toccati, trovate con grep su in_sottofondo, da_leggere, _turno_voce e PREFISSO_TURNO.

**Memoria.** La riga contatore #995-R7 e due lezioni nuove sono in `/home/user/Gas/.claude/agents/memoria_revisore.md`, già committate da `scripts/commit_memoria_revisore.sh` (commit 1ee1dee6). L'indice è intatto: il diff staged ha ancora sha256 5b78dc18. Le prove sono in `/tmp/claude-0/s/503663808920/scratchpad/r995/`.

### Review #1003-R7-merge (merge di origin/main 57bb9871 nella #488, commit a9751ded)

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

### Review #1004-R7-merge (merge della #488 riallineata in questo ramo, commit 7ec8ec4c)

## VERDETTO: APPROVATO CON RISERVE

Review #1004-R7-merge. Riguarda il merge in corso di `claude/prova-m1-autonomia` (PR #488, a2f52889, cioè la #488 riallineata a main 57bb9871) dentro `claude/sottofondo-da-telegram` (PR #490, HEAD 4940abc0). La base comune è 71e2d7a7. Il diff in stage è di 11 file, +952/−92, con sha256 5ef4b5e1. Non restano voci da risolvere e non ci sono modifiche fuori stage nell'indice.

Il codice non perde niente da nessuno dei due lati. Le riserve riguardano solo lo stato: mancano i verdetti di bot e verifica esterna arrivati sulla testa della #490 dopo il suo fine-task.

**Elementi del diff esaminati**

- `gas.py:5221`: `_sottofondo_offerto` della #490. Rischio esaminato: che il merge con le modifiche di main a gas.py (lezioni, `gas.py:112` con Cn) tocchi l'offerta di `in_sottofondo`. Ho rifatto la fusione a tre vie con git merge-file: è pulita e uguale byte per byte all'indice. I due lati non si toccano. Esito **ok**.
- `gas.py:6735`: `_sottofondo_fuori`, cioè il diniego prima del cancello. A questo si aggiungono l'azzeramento del flag a `gas.py:6953` e l'offerta a inizio turno a `gas.py:6369`. Rischio esaminato: che una riga della #490 sia caduta nel merge. Sono tutte presenti. T105b1 e T105b2bis passano. Esito **ok**.
- `tests/test_unit_kernel.py:13111`: T105b1 (con T105b, b2, b2bis, b3 e T105d), cioè il riscritto della #490. Rischio esaminato: la perdita di T105 sotto il blocco di main. L'unione è esatta in tutte e due le direzioni: indice contro MERGE_HEAD dà solo gli hunk di T105, indice contro HEAD dà solo gli hunk di main e della #488. Esito **ok**.
- `tests/test_unit_kernel.py:16346` (T127 di main, firme a voce) e `tests/test_unit_kernel.py:16433` (T129 della #488). Rischio esaminato: un doppio «T127», o un riferimento della #490 al vecchio T127 della #488. Nei test e nel codice non c'è nessun riferimento. T127a-c e T129a-d sono PASS. Esito **ok**. Restano i nomi vecchi nei report, vedi le cosmetiche.
- Interazione tra #489 (main) e #490, contesto: `modules/gate/gate.py:899`. `FIRMABILI_A_VOCE` contiene solo `avvisa_operatore`, quindi `in_sottofondo` alla firma si firma solo coi bottoni. Inoltre `modules/telegram/bot.py:1161` non passa `voce=True` neanche per i vocali, quindi un compito chiesto con un vocale nasce «scritto». Esito **ok**.
- File di un solo lato, controllati con i blob:
  - gate.py, store.py, bot.py, conftest, test_unit_telegram_voce e design_cancello sono uguali a MERGE_HEAD.
  - Sottofondo, il suo test, bacheca, ultimo_report, diff_sessione e handoff sono uguali a HEAD.
  - Memoria: indice meno le 7 righe del ramo è uguale a MERGE_HEAD, e indice meno le 19 righe di main è uguale a HEAD. Il conteggio delle righe è esatto (HEAD + main − base) e U+2028 resta a 3.
  - Stato: ogni #N di base, HEAD e MERGE_HEAD è presente nell'indice. La voce R7 (`reports/stato_progetto.md:152`) è quella della #490 e contiene per intero quella della #488. Le riserve della #490 (R-995R7-1/2/3) ci sono.

**Test sull'indice esportato** (checkout-index in una cartella a parte)
- Kernel: 1404 PASS, 0 FAIL, rc 0.
- Sottofondo + telegram_voce + gate: 1233 passed.
- voice_server + voice_contesto + notte: 530 passed.

Slicing della storia o simulazione degli strumenti: niente nel diff.

**R-1004R7M-1 MEDIA (regola 3; ricaduta nelle lezioni #1940 e #1947)**

I verdetti arrivati sull'head 4940abc0 della #490 dopo il suo handoff non sono nello stato.

- **Bot** (review 6399927432, 20:47Z):
  - V-1 BASSA: `accoda(..., voce=True)` ha il default dal lato non prudente, in `modules/sottofondo/__init__.py:1004`.
  - V-2 COSMETICA: il commento «offerto solo a voce» in `modules/gate/gate.py:73`.
- **Verifica esterna** (https://github.com/Gasss23/Gas/pull/490#issuecomment-7820651717):
  - V-1 MEDIA: «`in_sottofondo` da testo senza firma». Va scritta tra le decisioni dell'operatore.
  - V-2 BASSA: il flag si azzera solo nel finally.
  - V-3 è uguale alla V-1 del bot.

Correzione: aggiungere queste voci in «Riserve aperte» e la V-1 della verifica esterna in «Decisioni che spettano all'operatore», prima del push.

Una nota alla V-1 della verifica esterna: il bot osserva che `in_sottofondo` resta UNCERTAIN, quindi con la finestra contaminata va comunque alla firma anche a testo. Il rischio vale quindi per le finestre pulite o per i buchi nel riconoscimento della contaminazione. La decisione resta comunque da registrare.

**Cosmetiche**
- `reports/stato_progetto.md:74` dice «#490 … Da riallineare dopo la #488», ma questo merge la riallinea.
- Il nome T127 della #488 (ora T129) è rimasto in tre punti:
  - `reports/stato_progetto.md:152`, nella V-3 della verifica esterna della #488;
  - `reports/diff_sessione.md:10`, «#488: T127a-d»;
  - `reports/bacheca.md:23`, «blocco T127 in coda».
- «PR aperte» non ha la #495 e la #496, aperte via API alle 22:48 e alle 23:13.
- `reports/stato_progetto.md:109` non attribuisce il verdetto del bot sull'head finale 56856e21 della #489: la V-3 lì è BASSA ed è la cosmetica #995/#996. È un'eredità della #488.
- I verdetti #994 e #995 incollati nell'handoff citano righe di gas.py che col merge si spostano di +13: il gate B passa, ma puntano ad altro codice.
- Preesistente da main: «Da fare sul Mac» non dice «git pull + riavvio del bot» per #483 e #489.

**Rischio escluso**
Non ho rifatto i mutanti né le sonde sul codice della #490 (già fatti in #994-R7 e #995-R7): con il codice identico byte per byte a HEAD bastava provare che il merge non lo cambi. Non ho verificato con una sonda la lettura della V-1 della verifica esterna sulle finestre contaminate. Non ho verificato il comportamento sul Mac con il forte vero. Non ho lanciato le suite web_browser e cassetta, che il merge non tocca.

**Memoria**
Ho scritto la riga #1004-R7-merge e una lezione nuova in coda a `/home/user/Gas/.claude/agents/memoria_revisore.md`, con lo strumento di modifica. NON ho lanciato commit_memoria_revisore.sh, perché con il merge in corso il commit parziale viene rifiutato. La riga è nel working tree e fuori dallo stage: mettila in stage prima di `segna_review_ok.sh`, altrimenti lo SHA del marcatore non corrisponde. Lo sha256 5ef4b5e1 è quello del diff in stage prima della riga.

Il numero #1004 è libero su tutti i rami remoti: il massimo trovato è #1003-R7-merge.

## §5 DELTA TEST DEL MOTORE

`python tests/test_unit_kernel.py` con `HF_HUB_OFFLINE=1` (nel container il modello di embedding non si scarica: T30e in SKIP):

```
main 57bb9871:        === RIEPILOGO: 1396 PASS, 0 FAIL ===
a2f52889 (#488):      === RIEPILOGO: 1400 PASS, 0 FAIL ===
7ec8ec4c (#490):      === RIEPILOGO: 1404 PASS, 0 FAIL ===
```

+4 controlli nella #488 (T129a-d, erano T127a-d), +4 nella #490 (T105b1, T105b2, T105b2bis, T105b3; T105b riscritto). `pytest tests/test_unit_sottofondo.py`: 215 passed su main, 239 sulla #488, 252 sulla #490. Con notte, telegram_voce, voice_server, voice_contesto, server, gate e manutenzione: 1552 passed, 2 skipped. Il revisore #995-R7 sull'indice: voice_server, voice_contesto, notte e telegram_voce 615 passed; cassetta, voce_ascolto, gate e manutenzione 1550 passed. Nessun FAIL.

## §6 STATO CI

- `a2f52889` (head della #488 riallineata): unit-suite, handoff-check e verifica-bot success (APPROVATO CON RISERVE, solo BASSA/COSMETICA); verifica esterna APPROVATO CON RISERVE (issuecomment-7824689972).
- `4940abc0` (head della #490 prima del riallineamento): CI verde; bot e verifica esterna APPROVATO CON RISERVE (issuecomment-7820651717).
- `7ec8ec4c`, `1592d11a`: nessuna run su questi SHA (pushati col commit di fine-task).
- Commit di fine-task: run non ancora disponibile alla scrittura dell'handoff.

## §7 RISERVE APERTE

- #1004-R7-merge: R-1004R7M-1 MEDIA (verdetti di bot e verifica esterna sull'head 4940abc0 della #490 mancanti nello stato): chiusa in questo commit (stato e decisione 12). Cosmetiche: report e bacheca col nome vecchio T127 (corretti), PR #495 e #496 nell'elenco (aggiunte).
- #490: bot V-1 BASSA e V-2 COSMETICA, verifica esterna V-1 MEDIA (decisione 12; chiusa col test nella #491), V-2 BASSA (limite dichiarato), V-3 = bot V-1.
- R-995R7-1 BASSA: un compito chiesto a voce che passa dalla firma nasce «scritto» (la firma non porta il canale): non si legge a voce, resta l'avviso Telegram (lato prudente).
- R-995R7-2 COSMETICA: nel test di `da_leggere` il caso «alterato» non è provato davvero con `LETTI_MAX=2`.
- R-995R7-3 COSMETICA: in T105b2bis la lettura di `pagina.txt` è negata (fuori da `GAS_CWD`); la finestra è contaminata solo dal nome dello strumento; il commento del test va corretto.
- #488: bot V-1 BASSA (decisione 11, confermata da M1); verifica esterna V-1 BASSA (costo non provato col forte vero), V-2 BASSA (la continuazione può rifare passi con effetti: dichiarata, nota con gli strumenti già usati nella #490), V-3 COSMETICA (etichetta di T127a).
- Limiti dichiarati nello stato (voce «R7»): costo per compito (decisione 11), la continuazione vede di solito solo il proprio prompt, un avviso «lead non fidati» per turno, provato solo col forte finto.

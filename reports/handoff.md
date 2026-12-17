# HANDOFF — Dossier di fine sessione

**Sessione:** 2026-12-17 — Prova M1: #488, #490, #491 e rubrica pulita (#494)

Sotto-chat di M1, priorità dell'operatore del 17-12 «autonomia di lavoro»: far riuscire da sola la prova M1 della roadmap («trova 10 potenziali clienti di tipo X e salvali in rubrica con la fonte», zero domande). Quattro fette impilate: PR #488 (ramo `claude/prova-m1-autonomia`), PR #490 (`claude/sottofondo-da-telegram`), PR #491 (`claude/prova-m1-robustezza`), PR #494 (`claude/rubrica-campi-puliti`). Questo dossier copre il diff della #494 rispetto a main (base 5c90f36a), che contiene anche #488, #490 e #491 finché non sono mergiate. Main nel frattempo è avanzata con la #483 (888fb5b3): la catena va riallineata.

## §0 DECISIONI UMANE RICHIESTE

1. Merge, in quest'ordine, della PR #488 (https://github.com/Gasss23/Gas/pull/488), della PR #490 (https://github.com/Gasss23/Gas/pull/490), della PR #491 (https://github.com/Gasss23/Gas/pull/491) e della PR #494 (https://github.com/Gasss23/Gas/pull/494), dopo il riallineamento con main (#483). Tutte con riserve: il merge lo decide l'operatore.
2. Lettura del web per la prova M1 (domanda passata a M1): dopo una pagina già letta, le letture successive (a) sempre alla firma, (b) libere solo verso una lista di siti scelti dall'operatore (consigliata), (c) sempre libere? Serve un servizio di ricerca web con chiave?
3. #488: il primo commento di verifica esterna (issuecomment-7817847220) contiene per errore il testo della verifica della #467; quello valido è issuecomment-7818019986. Toglierlo o lasciarlo: decide M1.

## §1 SCOPE & ESITO FETTE

- **#488, R7 fetta 6** (continuazione oltre le 10 chiamate se il piano avanza): `FATTA`. CI verde; bot e verifica esterna APPROVATO CON RISERVE.
- **#490, `in_sottofondo` da Telegram e terminale**: `FATTA`. CI verde; bot e verifica esterna APPROVATO CON RISERVE (chiuse nella #491, salvo le dichiarate).
- **#491, varianti cattive della prova M1 col forte finto**: `FATTA`. Crash e ripresa, tetto del giorno, contatti doppi, file enorme reggono. Corretto il primo che rompeva lo «zero domande» (modello che chiude con una domanda): nota «lavori da solo» in ogni turno e turno di sollecito se restano passi prima dell'ultimo.
- **#491, comando `python gas.py prova-m1 <file-fonti> [tipo]`**: `FATTA`. Cartella a parte, processo vero `gas.py sottofondo <id>` senza Telegram, Ctrl-C ferma anche il compito, consumo nel salvavita vero, esito stampato.
- **#491, riserve della #490**: `FATTA` (`accoda(voce=False)`, commento del cancello, T105g2).
- **#494, rubrica pulita** (campi con invisibili o oltre i tetti rifiutati con messaggio al modello): `FATTA`. Review #1001-R7, #1002-R7.
- **#494, verifica esterna e bot della #491** (prova-m1 conta solo i contatti presi dal file; SIGKILL di riserva; sollecito con strumenti e firme): `FATTA`.
- **Strumento web**: `DEFERITA — decisione dell'operatore (§0 punto 2)`.
- **Prova dal vero sul Mac**: `DEFERITA — dopo i merge, col comando prova-m1`.
- **PR**: `FATTA` — #488, #490, #491, #494, etichetta `verifica` su tutte.

## §2 GIT DIFF --STAT (sessione)

```
 .claude/agents/memoria_revisore.md |  30 ++++++++++++
 gas.py                             | 330 ++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++------
 modules/gate/gate.py               |   5 +-
 modules/sottofondo/__init__.py     | 220 +++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++--------
 reports/bacheca.md                 |   1 +
 reports/diff_sessione.md           |  29 +++++------
 reports/handoff.md                 | n/d
 reports/prova_m1/fonti_esempio.csv |  13 +++++
 reports/roadmap.md                 |   3 +-
 reports/stato_progetto.md          |  28 +++++++----
 reports/ultimo_report.md           |  65 +++++++++----------------
 tests/test_unit_kernel.py          | 293 ++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++--------
 tests/test_unit_sottofondo.py      | 950 +++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++--
```

NB: regola «n/d» — il conteggio di `reports/handoff.md` non è misurabile mentre lo si scrive; riga di totale tolta. Base: `5c90f36a` (main), punto di fork del ramo; il diff comprende #488, #490 e #491, su cui la #494 è impilata.

## §3 GIT LOG --ONELINE (sessione)

```
8f7fb368 feat(memoria): rubrica pulita — salva_contatto rifiuta invisibili e campi oltre i tetti; prova-m1 conta solo i contatti presi dal file
66ad1994 chore(revisore): memoria review #1002 — APPROVATO CON RISERVE
d4b3e854 chore(revisore): memoria review #1001 — APPROVATO CON RISERVE
a443e1ca docs(fine-task): prova M1 — PR #491 impilata sulla #490, handoff con le review #991-R7…#1000-R7
a5f947cd feat(sottofondo): prova M1 robusta — nessuna domanda senza risposta, comando prova-m1 per il Mac
ed0fe32e chore(revisore): memoria review #1000 — APPROVATO CON RISERVE
b8e5b32d chore(revisore): memoria review #999 — APPROVATO CON RISERVE
750c58cc chore(revisore): memoria review #998 — APPROVATO CON RISERVE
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

NB: qui ci sono tutti i commit dalla base, compresi quelli di #488, #490, #491 e dei report; manca solo il commit di fine-task che contiene questo file, per costruzione. Il merge porta in questo log solo i commit del ramo.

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

### Review #998-R7 (primo giro sul diff del commit a5f947cd, prima delle correzioni)

## VERDETTO: APPROVATO CON RISERVE

Review #998-R7, 2026-12-17. Diff staged sul ramo `claude/prova-m1-robustezza`, impilato su 4940abc0 (#490). 4 file, +357/−13. Lo sha256 del diff staged è 753d83b9… e resta lo stesso prima e dopo la review; indice e working tree coincidono. Ho usato il numero #998 perché #996 e #997 sono già presi su altri rami remoti.

Letture fatte: CLAUDE.md (sez. 5, 8, 9, 10), `reports/stato_progetto.md`, le lezioni della memoria (sottofondo, tetti, ambiente).

**Prove eseguite**
- Suite del sottofondo: 264 passed.
- Sull'indice esportato:
  - kernel: 1392 PASS, 0 FAIL;
  - telegram_voce, notte e claude_cli: 441 passed;
  - cassetta, gate, manutenzione, server, voce_ascolto e voice_server: 1816 passed, 17 skipped.
- Mutanti: 6 uccisi su 10. Sopravvivono: costo senza sottrazione, conto vero non copiato, `con_fonte`→`contatti`, controllo delle firme tolto.
- Sonde nello scratchpad: `/tmp/claude-0/s/503663808920/scratchpad/r996/sonda_tetto.py` e `/tmp/claude-0/s/503663808920/scratchpad/r996/sonda_risposta.py`.

**Wall of Shame e guardrail: niente da segnalare**
- Nessuno slicing della history: `piano[:-1]` taglia il piano, non la cronologia.
- Nessuna simulazione dei tool: il forte finto esiste solo nei test.
- Tetto di 10 iterazioni, `_get_window` e tetto di 8k non toccati.
- Il §9 è rispettato nelle funzioni nuove.

**Elementi esaminati**
- `modules/sottofondo/__init__.py:859` — `_da_sollecitare`: un sollecito solo se resta da fare un passo prima dell'ultimo, dopo un sollecito serve un avanzamento, il tetto è lo stesso delle continuazioni. Rischi esaminati: giri a vuoto e costo. I mutanti `piano[:-1]`→`piano`, guardia tolta, tetto tolto e `sollecitato` sempre falso sono tutti uccisi. — ok
- `modules/sottofondo/__init__.py:1381` — `sollecitato = sollecito`: si azzera solo dopo una continuazione al tetto, che richiede già un avanzamento, quindi un secondo sollecito senza avanzamento non può esserci. — ok
- `modules/sottofondo/__init__.py:851` — `NOTA_AUTONOMIA` in ogni turno. Rischio esaminato: che spinga il modello ad agire. Il confine resta il cancello nel codice: le azioni verso l'esterno vanno alla firma. Il mutante «nota solo nel primo turno» è ucciso. — ok
- `modules/sottofondo/__init__.py:876` — `_nota_sollecito` (contesto: `modules/sottofondo/__init__.py:1427`, il job salva solo la risposta dell'ultimo turno). — **riserva R-998R7-1 MEDIA**
- `gas.py:6993` — `sf.esegui` eseguito in primo piano (contesto: `modules/sottofondo/__init__.py:1207`, `os._exit` di `_termina_processo`). — **riserva R-998R7-2 BASSA**
- `gas.py:6982` e `gas.py:7002` — token tolto, poi `registra_uso_claude_cli` sul conto vero (contesto: `gas.py:1844`, `avvisa_tetto_claude_cli`). — **riserva R-998R7-3 BASSA**
- `gas.py:7001` — `costo = max(0.0, usato_fine - usato_inizio)`: il codice è giusto, ma `tests/test_unit_sottofondo.py:2805` parte da un conto vero vuoto, quindi il mutante senza sottrazione (doppio conteggio del conto vero) sopravvive. — **riserva R-998R7-4 BASSA**
- `gas.py:7008` — `con_fonte`. — **riserva R-998R7-5 BASSA**
- `tests/test_unit_sottofondo.py:2692` — round-trip §7 col kernel vero: lettura della fonte, domanda, sollecito, 10 contatti, nessuna firma. — ok
- `tests/test_unit_sottofondo.py:2732` — un sollecito senza avanzamento non si ripete. — ok

**Riserve**
1. **R-998R7-1 MEDIA (da chiudere in questa fetta, prima della PR).** Dopo un sollecito, la risposta del primo turno non arriva all'operatore. Il job, l'avviso e la lettura a voce tengono solo l'ultima risposta. Vale per TUTTI i compiti in sottofondo in cui il modello risponde senza segnare un passo intermedio.
   - Sonda: primo turno «RIASSUNTO UTILE: 3 mail importanti…» con il passo 2 non segnato; secondo turno «Ho segnato i passi.». L'avviso finisce con «Ho segnato i passi.» e il riassunto è perso.
   - Correzione minima: in `_nota_sollecito` scrivere che la risposta di prima non arriva all'operatore e che la risposta finale deve contenere tutto il risultato, con un test sulla frase.
2. **R-998R7-2 BASSA.** Se il compito supera la durata massima, il tetto duro ferma tutto il processo della prova: SIGTERM al gruppo in primo piano, poi `os._exit`. I `finally` di `prova_m1` non girano, quindi:
   - nessun esito stampato;
   - il consumo resta solo nel conto della cartella temporanea e non entra nel conto vero.

   Sonda con `setsid` e durata finta di 4 s: «Terminated», uscita 143, conto vero assente, 0.075 $ solo nel conto della prova. Inoltre, con il conto copiato, durante la prova il salvavita non vede il consumo del Gas vero: nel giorno si può arrivare fino a circa 2× il tetto. Correzione proposta: eseguire il compito in un processo figlio (`gas.py sottofondo <id>` con cwd uguale alla cartella) e fare l'unione del conto nel padre in ogni caso. In alternativa, dichiararlo.
3. **R-998R7-3 BASSA.** `registra_uso_claude_cli(root_vero)` chiama `avvisa_tetto_claude_cli`, che scrive «avvisato» nel conto vero PRIMA dell'invio. Senza token l'invio fallisce, quindi l'avviso Telegram del salvavita di quel giorno si perde. Sonda: conto vero con `"avvisato": "2026-12-17"` e nel log «avviso su Telegram non partito (TELEGRAM_BOT_TOKEN mancante)». Correzione: salvare il token quando lo si toglie, rimetterlo nel `finally` prima di registrare sul conto vero, e stampare una riga se il tetto vero è raggiunto.
4. **R-998R7-4 BASSA (test).** Quattro mutanti vivi in `prova_m1`. Servono tre casi:
   - conto vero già non vuoto all'avvio, con la somma finale esatta (uccide «senza sottrazione» e «non copiato»);
   - contatti senza «fonte» nelle note;
   - una firma in attesa.
5. **R-998R7-5 BASSA (misura).** «fonte» cercata come sottostringa nelle note:
   - contatti inventati con «fonte: internet» contano;
   - «fonti/x.csv» non contiene «fonte».

   Proposta: contare solo i contatti la cui chiave o il cui nome compare nel testo del file copiato in `fonti/`.

**Cosmetiche**
- `gas.py:6955`: l'import di `modules.sottofondo` sta fuori dal try.
- `gas.py:7028`: «?» dentro un URL dà un falso «non riuscita» (errore dal lato prudente).
- `GAS_CWD` non viene forzato sulla cartella della prova (oggi non è impostata sul Mac, quindi non succede niente).
- `NOTA_AUTONOMIA` manca nel prompt del piano (`modules/sottofondo/__init__.py:688`): il piano può contenere un passo «chiedi conferma».
- `gas.py:8307`: `python gas.py prova-m1` senza file apre la chat.
- La cartella temporanea della prova resta su disco, con la copia delle fonti e la rubrica: va detto nella guida.
- Se la prova passa la mezzanotte, il costo viene sottostimato.

**Risposte alle domande**
- **(a) Togliere `TELEGRAM_BOT_TOKEN`: sì come meccanismo.**
  - Il `.env` si carica una sola volta, prima dei comandi (`_carica_dotenv` in `main`), e gli invii leggono l'ambiente a ogni chiamata (`modules/telegram/bot.py:470`, `modules/telegram/avviso.py:98`).
  - Condizione: il token va rimesso prima di toccare il conto vero (R-998R7-3).
  - Se in futuro la prova passa a un processo figlio, toglierlo non basta: il figlio lo ricaricherebbe dal `.env`, che salta solo le variabili già presenti. Serve `TELEGRAM_BOT_TOKEN=""`.
- **(b) Costo del sollecito: proporzionato.** Usa lo stesso tetto della decisione 11 (al più 1 + 2 turni da 10 chiamate) e non può girare a vuoto. Però usa quel margine più spesso di quanto l'operatore ha approvato (prima solo al tetto delle chiamate): va scritto accanto alla decisione 11 nello stato. Il prezzo vero è R-998R7-1, non le chiamate.
- **(c) Campi sporchi in rubrica: in un'altra fetta** (modulo `modules/memory/`, area R6), ma da registrare subito nello stato come riserva.
  - I contatti presi da un file sono già marcati `non_fidato` e gli avvisi rendono visibili gli invisibili.
  - Proposta per quella fetta: rifiutare Cf/bidi nel nome, come le lezioni §5.4, e mettere un tetto alle note con un messaggio esplicito al modello, mai un taglio muto.

**Non verificato**
- Comportamento col forte vero (`claude -p`) e con Telegram vero sul Mac, e il costo reale di un sollecito: non riproducibili qui.
- Comandi di escape del terminale dentro il testo del modello stampato dalla prova: non provati. È coerente con la chat da terminale, che stampa già il testo grezzo.

Memoria aggiornata: riga contatore #998-R7 e tre lezioni in `/home/user/Gas/.claude/agents/memoria_revisore.md`, salvate nel commit 750c58cc. L'indice del diff sotto review è rimasto intatto (sha 753d83b9… invariato).

Le riserve R-998R7-1…5 vanno scritte in `reports/stato_progetto.md`. Se chiudi R-998R7-1 nella fetta (consigliato), serve una ri-review del delta prima del commit, perché il marcatore dipende dallo sha del diff.

### Review #999-R7 (secondo giro sul diff del commit a5f947cd)

## VERDETTO: APPROVATO CON RISERVE

Review #999-R7. Secondo giro della prova M1 robustezza. Diff staged sul ramo `claude/prova-m1-robustezza`: 6 file, +540/−21. HEAD era 750c58cc, ora è b8e5b32d dopo la registrazione della memoria. Lo sha256 del diff staged è 0beccb86, uguale prima e dopo la review. Indice = working tree.

Letture obbligatorie fatte: CLAUDE.md (sezioni 1, 5, 8, 9, 10), reports/stato_progetto.md, coda di .claude/agents/memoria_revisore.md.

**Prove sull'indice esportato**
- Suite del sottofondo: 268 passed.
- Suite del kernel: 1393 PASS, 0 FAIL, rc 0; T105g2 passa.
- Suite del gate: 854 passed.
- `python gas.py prova-m1` senza file stampa l'uso e esce con rc 2.

**Elementi del diff esaminati**
- `gas.py:6948` — `_esegui_compito_prova` lancia il figlio vero `gas.py sottofondo <id>`, in sessione propria (`gas.py:6958`) e con cwd = cartella. Rischio: il tetto duro del figlio ferma anche il comando (R-998R7-2). Sonda dal vero con `GAS_SOTTOFONDO_MAX_MIN=1` e un forte finto che resta appeso:
  - il padre resta vivo e stampa «compito non riuscito (oltre la durata massima, fermato)», rc 1;
  - il consumo finto di 0.5 entra nel conto vero (1.0 → 1.5);
  - nessun processo residuo.
  
  Esito: ok, R-998R7-2 chiusa.
- `gas.py:6954` — ambiente del figlio con `TELEGRAM_BOT_TOKEN=""` e `GAS_CWD` = cartella; il padre tiene il suo token. Rischio: il .env potrebbe riempire di nuovo il token. Controllato: `_carica_dotenv` salta le chiavi già presenti con `chiave in os.environ` (`gas.py:1127`), quindi la stringa vuota resta. La somma nel conto vero passa da `registra_uso_claude_cli`, che chiama l'avviso vero (`gas.py:1800`). Esito: ok, R-998R7-3 chiusa.
- `gas.py:6960` — `proc.wait` senza gestione di KeyboardInterrupt. Esito: **riserva R-999R7-1** (sotto).
- `gas.py:7030` e `gas.py:7042` — costo = fine − inizio, e contano solo i contatti presi dal file e con la fonte nelle note. Mutanti uccisi: costo senza sottrazione, conto vero non copiato, `_dal_file` sempre vero, `_con_fonte` sempre vero. Esito: ok, R-998R7-4 e R-998R7-5 chiuse.
- `gas.py:7073` — i «?» dentro gli URL non contano come domanda. Mutante ucciso. Esito: ok.
- `gas.py:8352` — comando `prova-m1` nel main, con l'uso e rc 2 se manca il file. Esito: ok.
- `modules/sottofondo/__init__.py:860` e `modules/sottofondo/__init__.py:870` — `_da_sollecitare`. Rischio: giri a vuoto e costo. Il sollecito parte solo se resta da fare un passo prima dell'ultimo, mai due volte di fila senza avanzamento, e sta dentro il tetto delle continuazioni. Mutanti uccisi: ultimo passo incluso, ripetizione senza avanzamento, oltre il tetto, `sollecitato` mai aggiornato. Esito: ok. Il comportamento vale per TUTTI i compiti in sottofondo, non solo per la prova: va scritto nello stato.
- `modules/sottofondo/__init__.py:877` — `_nota_sollecito` usa solo gli indici dei passi; nessun testo del modello va nel prompt (giusto: niente eco di testo letto in role user). Esito: **riserva R-999R7-2** (sotto).
- `modules/sottofondo/__init__.py:1044` — `accoda(voce=False)` di default (bot #490 V-1). L'unico chiamante del kernel passa `voce` esplicito (`gas.py:6027`). Mutante ucciso da `tests/test_unit_sottofondo.py:2680`. Esito: ok.
- `modules/sottofondo/__init__.py:1345` e `modules/sottofondo/__init__.py:1390` — `NOTA_AUTONOMIA` nel primo turno, nelle continuazioni e nei solleciti. Mutante ucciso. Il gate non cambia: le azioni verso l'esterno vanno comunque alla firma. Esito: ok.
- `modules/gate/gate.py:73` — solo il commento di `in_sottofondo` aggiornato (bot #490 V-2); la classe resta UNCERTAIN. Esito: ok.
- `tests/test_unit_kernel.py:13157` — T105g2 (verifica esterna #490 V-1), con una lettura vera che riesce: «testo letto da fuori» compare nell'output. `in_sottofondo` va alla firma, che viene revocata perché senza Telegram non si può avvisare. Nessun job, nessun processo. Esito: ok.
- `tests/test_unit_sottofondo.py:2694` — round-trip §7 col kernel vero: sollecito con la frase di R-998R7-1, 10 contatti salvati, avviso finale. Esito: ok.
- `tests/test_unit_sottofondo.py:2954` — figlio vero con un binario del forte inesistente: compito «ko», esito stampato. Esito: ok.

**Mutanti:** 19 in tutto, 16 uccisi. Vivi:
- M4: il `finally` di `prova_m1` trasformato in codice in sequenza; nessun test fa fallire `esegui_compito`.
- M10: tolta la riga «ATTENZIONE … tetto» dopo la prova.
- M16: equivalente (con un errore la risposta è già vuota).

**Wall of Shame:** nessuno slicing della history. Nessuna simulazione dell'output dei tool: i test fingono solo il provider, i tool girano davvero. Tetto di 10 iterazioni, `_get_window` e cap di output non toccati.

**Riserve**
- **R-999R7-1 BASSA (consigliata prima del merge): un Ctrl-C durante la prova lascia il figlio orfano.**
  - Cosa succede: Ctrl-C mentre aspetta il compito (`gas.py:6960`) solleva KeyboardInterrupt, che non è preso da `except Exception`. Il padre esce con un traceback.
  - Perché il figlio sopravvive: è in una sessione propria (`gas.py:6958`), quindi il Ctrl-C del terminale non gli arriva. Continua fino al suo tetto duro e consuma il forte.
  - Effetto sul conto: quel consumo va solo nel conto della cartella, mai nel conto vero, perché il `finally` ha già sommato prima.
  - Prima del passaggio al figlio, Ctrl-C fermava tutto.
  - Sonda: padre lanciato con setsid, SIGINT al suo gruppo → traceback; `gas.py sottofondo <id>` e il forte finto ancora vivi. Li ho fermati a mano.
  - Correzione: in `_esegui_compito_prova`, `except BaseException`, poi killpg + wait, poi raise. In `prova_m1`, `except KeyboardInterrupt` dopo la somma → «STOP: prova interrotta», rc 2. Più un test con Popen finto la cui `wait` solleva KeyboardInterrupt.
- **R-999R7-2 BASSA (residuo di R-998R7-1): la correzione sta solo nel prompt.**
  - Se il turno di sollecito risponde solo coi passi segnati, il risultato del primo turno resta perso.
  - La scelta di non rimettere la risposta di prima nel prompt è giusta.
  - Non è discussa l'alternativa: conservarla nel job o nell'avviso, non nel prompt, così non diventa role user. Da dichiarare nello stato come rischio residuo.
- **COSMETICHE**
  - M4 e M10 vivi (mancano i test).
  - `_dal_file` confronta per sottostringa: nomi o chiavi generici («Palestra», «info») contano come presi dal file.
  - «fino a un'ora» è scritto fisso anche con `GAS_SOTTOFONDO_MAX_MIN` diverso.
  - 6 righe aggiunte superano i 100 caratteri (`NOTA_AUTONOMIA` e test).
  - `prova_m1` usa funzioni private di `sf`.

**Rischi esplicitamente esclusi**
- Comportamento del vero `claude -p` sul Mac: se Opus rispetta `NOTA_AUTONOMIA` e il sollecito non si riproduce qui, si vede solo con la prova vera.
- Semantica di start_new_session e killpg su macOS: provata solo su Linux.
- Quale modello usa il forte nel sottofondo con i dati di clienti nelle fonti: codice preesistente, fuori dal diff.
- Prova a cavallo della mezzanotte: già dichiarata dall'agente, non provata.

**Memoria:** riga #999-R7 e una lezione (start_new_session toglie il Ctrl-C al figlio) scritte in `/home/user/Gas/.claude/agents/memoria_revisore.md` e registrate con lo script (b8e5b32d). Il diff staged del motore resta intatto (sha256 0beccb86).

### Review #1000-R7 (commit a5f947cd, delta dopo #999-R7)

## VERDETTO: APPROVATO CON RISERVE

Review #1000-R7, terzo giro della prova M1 sul ramo `claude/prova-m1-robustezza`. Ho controllato solo il delta rispetto al giro #999-R7. Il diff staged poggia su b8e5b32d: 6 file, +622/−21, sha256 08047a32, identico all'inizio e alla fine della review. Per i file del diff l'indice coincide con il working tree. Le uniche modifiche non in staging sono quelle di reports/, che non fanno parte del diff. Ho letto CLAUDE.md (sez. 5, 8, 9), reports/stato_progetto.md e la memoria del revisore.

**Elementi del diff esaminati**
- `gas.py:6959`: `_ferma()` manda SIGTERM al gruppo del figlio e lo aspetta al massimo 10 s, senza mai propagare eccezioni. Rischio esaminato: un figlio che sopravvive o resta orfano. Il figlio non installa gestori di segnali, quindi il SIGTERM lo termina subito. Sul percorso a testo `claude -p` parte con `subprocess.run` nello stesso gruppo (contesto: `brains/claude_cli.py:297`) e muore insieme al figlio. Esito: ok.
- `gas.py:6973`: con `except BaseException` il figlio viene fermato e l'eccezione rilanciata. Rischio esaminato: un secondo Ctrl-C mentre `_ferma` aspetta. In quel caso il KeyboardInterrupt esce dal gestore e lo prende il chiamante, ma il SIGTERM è già partito. Esito: ok.
- `gas.py:7031`: `prova_m1` intercetta KeyboardInterrupt, il `finally` somma il consumo e la funzione stampa «STOP» con rc 2. Ho fatto una sonda dal vero sulla copia dell'indice. Forte finto: al primo turno (il piano) risponde con costo 0.5 $, poi si blocca. Il padre girava con setsid e gli ho mandato SIGINT al gruppo. Risultato: figlio `gas.py sottofondo` e forte finto morti, rc 2, riga STOP stampata, conto vero passato da 1.0 a 1.5. Esito: ok, R-999R7-1 chiusa.
- `gas.py:7045`: la riga «STOP: … consumo aggiunto al conto vero.» viene stampata sempre, anche dopo «ATTENZIONE: consumo della prova illeggibile, non aggiunto…» (`gas.py:7038`). Esito: riserva cosmetica, i messaggi si contraddicono nel caso raro.
- `gas.py:7025`: la riga «Lavoro in corso» mostra i minuti presi da `_durata_max_s()`, che non scende sotto 60 s (`modules/sottofondo/__init__.py:143`). Quindi non può mai comparire «0 minuti». Esito: ok.
- `tests/test_unit_sottofondo.py:2978`: Popen finto la cui prima `wait` alza KeyboardInterrupt; il test controlla il killpg e il rilancio. Esito: ok.
- `tests/test_unit_sottofondo.py:3001`: col Ctrl-C il conto vero viene sommato e l'uscita è rc 2. Esito: ok, con una riserva cosmetica (sotto).
- `tests/test_unit_sottofondo.py:2795`: `TELEGRAM_ALLOWED_IDS` viene tolto dall'ambiente. Senza quella variabile `invia_notifica` rinuncia prima della rete (contesto: `modules/telegram/bot.py:509`), quindi anche il test del tetto a `tests/test_unit_sottofondo.py:3021`, che fa scattare l'avviso, non manda niente. Esito: ok.
- `modules/sottofondo/__init__.py:852`: `NOTA_AUTONOMIA` è stata solo spezzata su più righe, il testo non cambia. Nessuna riga aggiunta supera i 100 caratteri. Esito: ok.

**Esiti**
- Suite del sottofondo: 271 passed.
- Suite del kernel sulla copia esportata: 1392 PASS, più un FAIL su T79a. È un falso: la copia non aveva file tracciati («0 file»). Ho rifatto il controllo dopo `git add` e i 134 file .py compilano senza warning. La suite completa del kernel non l'ho rilanciata con i file tracciati.
- Mutanti sul delta: 8 in tutto. Uno ne è sopravvissuto e quel mutante è equivalente.
  - Uccisi con un fallimento pulito: MA (tolto `except BaseException`), MB (tolto `raise`), ME (tolto `return 2`), MF (il vecchio M10), MG (tolto killpg), MH (`Exception` al posto di `BaseException`).
  - MC (tolto `except KeyboardInterrupt` in `prova_m1`) è ucciso solo perché interrompe tutta la sessione pytest (rc 2, i test successivi non girano).
  - MD (il vecchio M4, `finally` trasformato in sequenza) sul codice attuale sopravvive ed è equivalente. Con l'`except KeyboardInterrupt` il `finally` non serve più al Ctrl-C. Quindi la frase «il test uccide anche M4» è vera solo sul codice di prima.

**Riserve**
- R-1000R7-1 BASSA: SIGHUP (terminale chiuso) o SIGTERM al padre usano l'azione di default. Non c'è eccezione Python e il `finally` non gira. L'ho provato con `kill -HUP` al gruppo del padre:
  - padre uscito con 129;
  - `gas.py sottofondo` e il forte finto ancora vivi;
  - conto vero rimasto a 1.0;
  - nessuna riga di esito stampata.

  Il figlio resta orfano fino al suo tetto (60 minuti di default) e consuma il forte fuori dal conto vero, al massimo un altro tetto nel giorno. Correzione proposta: in `prova_m1`, durante l'attesa, gestori temporanei di SIGHUP e SIGTERM che alzano KeyboardInterrupt (solo nel thread principale, ripristinati dopo), più un test. Consigliata, non blocca il commit. Va tracciata in stato_progetto.md.
- COSMETICA: in `gas.py:7045` il messaggio STOP va reso condizionale (`costo` non None e registrazione riuscita).
- COSMETICA: in `tests/test_unit_sottofondo.py:3012`, se la cattura del Ctrl-C regredisce, pytest si interrompe invece di fallire. Va avvolta la chiamata in `try/except KeyboardInterrupt` → `pytest.fail`.
- COSMETICA: la frase del report «uccide M4» va corretta in «M4 è equivalente sul codice nuovo».
- Su R-999R7-2 e sulle altre cosmetiche: nel working tree di `reports/stato_progetto.md` (riga 148) ci sono, ma reports/ non è in staging.

Nessun antipattern del Wall of Shame: il delta non tocca la history, non affetta la cronologia e non simula output dei tool. Il cap delle 10 iterazioni, `_get_window` e i guardrail non sono toccati. `prova_m1` resta sotto `except Exception` con log in gas_debug.log (§9), e il KeyboardInterrupt è gestito di proposito.

**Rischio escluso**: il comportamento sul Mac non l'ho verificato. Le sonde sono girate solo su Linux; non ho provato su macOS né il SIGINT dal Terminale né killpg con `start_new_session`. Non ho riesaminato R-999R7-2 (dichiarata dal chiamante) né il resto del diff già approvato in #999-R7.

**Memoria**: ho aggiunto la riga contatore #1000-R7 e 2 lezioni (SIGHUP/SIGTERM che rendono orfano il figlio; test con KeyboardInterrupt che interrompe pytest invece di fallire). Commit ed0fe32e fatto con `scripts/commit_memoria_revisore.sh`; il diff staged è rimasto 08047a32. Il numero #1000 non è usato su nessun ramo remoto.

File:
- /home/user/Gas/gas.py
- /home/user/Gas/tests/test_unit_sottofondo.py
- /home/user/Gas/.claude/agents/memoria_revisore.md

### Review #1001-R7 (primo giro sul diff del commit 8f7fb368, prima delle correzioni)

## VERDETTO: APPROVATO CON RISERVE

Review #1001-R7. Ramo `claude/rubrica-campi-puliti`, diff staged sopra a443e1ca: 3 file, +228/−19, sha256 del diff staged 7d72208b…, uguale prima e dopo la review. Prima della review ho letto CLAUDE.md (sez. 5, 8, 9), `reports/stato_progetto.md` (righe del R7 con la fetta 6 e la #491, #472, R6 pin-campi) e `.claude/agents/memoria_revisore.md`.

**Esiti verificati da me sull'indice esportato** (cartella a parte con `checkout-index`, poi `git init` e `git add -A`, ambiente vuoto con `env -i`):
- kernel: 1398 PASS, 0 FAIL (compresi T128a-e e T74b6);
- pytest di sottofondo, gate e notte: 1407 passed.

**Elementi del diff esaminati**

- `gas.py:5828` — `_campo_contatto_rifiutato` rifiuta i campi con caratteri delle categorie Zl, Zp, Cc, Cf e Cs, e quelli oltre il tetto. Ho provato questi casi: U+2029, NEL, U+00AD, tag U+E0041, surrogato isolato, ZWNJ, `\r\n` nelle note, nome e note entrambi cattivi, prossima_azione di 301 caratteri, chiave di 501. Tutti rifiutati con il codice del carattere e nessun testo grezzo nel messaggio. Un valore lista non rompe nulla. Il surrogato isolato prima arrivava fino a sqlite: ora è fermato prima. — **ok**
- `gas.py:5839` — nelle note sono ammessi solo `\n` e `\t`, quindi un `\r` (righe CRLF) viene rifiutato. È prudente e il modello riceve U+000D, sa cosa riscrivere. — ok, cosmetica in R-1001R7-4
- `gas.py:5825` — `_CATEGORIE_VIETATE_CONTATTO` è una copia identica di `CATEGORIE_VIETATE_LEZIONE`, che `gas.py:31` importa già. Rompe la fonte unica delle categorie voluta dalla #475. — **riserva** (R-1001R7-3)
- `gas.py:5869` e `gas.py:5897` — il controllo è chiamato prima della scrittura in `_salva_contatto` (tutti e 5 i campi) e in `_imposta_stato_contatto` (chiave e prossima_azione). Una chiave fatta solo di U+200B supera la `strip` e viene poi rifiutata. — **ok**
- `gas.py:6850` (contesto) — a turno contaminato `_marca_contatto_non_fidato` gira anche quando la scrittura è rifiutata. Così un lead esistente viene segnato «non fidato» senza essere cambiato. È il lato prudente e succedeva già con uno stato non valido. `_avvisa_lead_dopo_lettura` e `_lead_nuovi` reggono, come prova T74b6. — ok, nessuna riserva
- `gas.py:2058` — la descrizione dello strumento riporta limiti e tetti uguali al codice. — **ok**
- `gas.py:7111` e `gas.py:7114` (verifica esterna V-1) — il codice è giusto, ma i test non fissano le due metà della correzione. Ho provato due mutanti:
  - `_dal_file` rimesso al vecchio confronto per sottostringa: **VIVO**, `-k prova_m1` dà 18 passed;
  - `_con_fonte` rimesso a «"fonte" nelle note»: **VIVO**, 18 passed.

  La sonda della verifica, `tests/test_unit_sottofondo.py:3038`, mette insieme chiavi-parola e note senza il nome del file, e ciascuno dei due difetti basta da solo a dare 0. Lo stesso vale per `tests/test_unit_sottofondo.py:2873`. — **riserva** (R-1001R7-1)
- `gas.py:7161` — `_recapiti_del_file` ha funzionato sulla mia sonda, ma solo per file a tabella. Ho trovato quattro limiti:
  - una riga di testo libero («Palestra Due — info@due.it — Torino») diventa una sola cella, quindi quel contatto non conta;
  - il BOM all'inizio della prima cella resta (lettura `utf-8`, non `utf-8-sig`);
  - «+393331234567» non corrisponde a «+39 333 123 4567»;
  - una data come «2026-12-17» conta come recapito (6 o più cifre).

  I primi tre danno una falsa NON RIUSCITA, cioè il lato prudente. Il file d'esempio ha una sola email per riga e non ne è toccato. — **riserva** (R-1001R7-2)
- `gas.py:7010` (V-3) — il ciclo manda prima SIGTERM, poi SIGKILL, con `return` appena il processo è raccolto. I due mutanti «solo SIGTERM» e «senza return» sono uccisi, il secondo dal test del Ctrl-C che vuole `[4343]`. — **ok**
- `tests/test_unit_kernel.py:6387` — T74b6 ora controlla il rifiuto alla fonte. La resa `<U+…>` dei valori già in rubrica resta coperta in parte dal test R-382-2 (taglio). — **ok**
- `tests/test_unit_kernel.py:16442` — in T128c mancano tre cose: un caso di lunghezza per prossima_azione (300) e per la chiave (500), e Zp e Cs. Ho verificato con le sonde che vengono rifiutati, ma un mutante che li toglie sopravvive. — cosmetica (R-1001R7-4)

**Riserve**
- R-1001R7-1 BASSA: la chiusura di V-1 (MEDIA) non è fissata metà per metà. Servono due sonde separate, da aggiungere in questa fetta prima di dichiarare chiusa V-1 nello stato:
  - (a) chiavi-parola come «milano» con le note che contengono `fonti_esempio.csv` → 0;
  - (b) chiavi vere del file con la nota «fonte: elenco inventato per la prova M1» → 0.
- R-1001R7-2 COSMETICA: il conteggio di `prova_m1` funziona solo con file a tabella (i quattro limiti sopra). Proposta:
  - scrivere «file a tabella (CSV/TSV)» nell'uso del comando;
  - leggere con `utf-8-sig`;
  - in più, cercare con una regex email e indirizzi web dentro le celle, e confrontare i telefoni sulle sole cifre.
- R-1001R7-3 COSMETICA: riusare `_CATEGORIE_VIETATE_LEZIONE` (o dargli un nome comune) invece della copia a `gas.py:5825`.
- R-1001R7-4 COSMETICA:
  - mancano i test di lunghezza per prossima_azione e chiave, e i casi Zp e Cs;
  - il messaggio segnala un campo cattivo alla volta: un contatto con nome e note cattivi costa due giri dei 10;
  - `\r` nelle note è rifiutato;
  - il tipo restituito `-> set` a `gas.py:7161` andrebbe scritto `set[str]`.

**ZWJ nel nome**: d'accordo, è accettabile per una rubrica di lead, purché sia scritto nello stato come limite dichiarato, come per le lezioni (#472). Dalle mie sonde, oltre alle emoji composte vengono rifiutati anche lo ZWNJ (persiano, scritture indiane) e il trattino morbido U+00AD, frequente nei testi copiati dal web. Il modello riceve il codice del carattere e può riscrivere: nessun dato si rovina, perché il campo è rifiutato e non tagliato. NBSP, U+3164 e U+2800 passano: sono gli stessi limiti delle lezioni.

**Rischio escluso**: non ho verificato sul Mac col forte vero (`claude -p`) come reagisce un modello reale al rifiuto (riscrive o rinuncia), perché qui non si riproduce. Non ho lanciato le suite voce, web e telegram: secondo grep non chiamano `salva_contatto` né `imposta_stato_contatto`. I mutanti su T128 li ho valutati con le sonde e ragionando, senza rilanciare il kernel per ciascuno.

**Memoria**: aggiunte in `/home/user/Gas/.claude/agents/memoria_revisore.md` la riga #1001-R7 e una lezione (una sonda che combina due difetti non fissa nessuna delle due correzioni). Salvate con `scripts/commit_memoria_revisore.sh` (d4b3e854). L'indice staged non è cambiato: sha256 7d72208b.

### Review #1002-R7 (commit 8f7fb368, delta dopo #1001-R7)

## VERDETTO: APPROVATO CON RISERVE

Secondo giro, solo sul delta rispetto a #1001-R7. Ramo `claude/rubrica-campi-puliti`, base d4b3e854, 4 file, +362/−24. Lo sha256 del diff staged è 268baa03 sia prima sia dopo la review.

Prima della review ho letto CLAUDE.md (sez. 1, 5, 8, 10), `reports/stato_progetto.md` e le lezioni recenti di `.claude/agents/memoria_revisore.md`.

**Esiti, rifatti da me sull'indice esportato:**
- kernel: 1399 PASS, 0 FAIL
- sottofondo: 279 passed
- notte + gate: 1133 passed (sono le uniche altre suite che usano `salva_contatto` o il sottofondo)

**Elementi del diff esaminati:**
- `tests/test_unit_sottofondo.py:3111` — sonda (a): le chiavi sono parole del file e le note contengono il nome del file. Rischio: chiusura di R-1001R7-1 solo a metà. Il mutante «`_dal_file` torna alla sottostringa» muore solo qui → **ok**.
- `tests/test_unit_sottofondo.py:3126` — sonda (b): chiavi vere del file, ma la nota dice «fonte» senza il nome del file. Il mutante «`_con_fonte` accetta "fonte"» muore solo qui. Con `gas.py:7120` ogni metà ora è fissata da un test diverso. R-1001R7-1 **chiusa**.
- `gas.py:7113` — il file si legge in `utf-8-sig`. Il mutante «utf-8» muore su `tests/test_unit_sottofondo.py:3151` (rc 1 invece di 0) → **ok**.
- `gas.py:7173` e `gas.py:7190` — `_recapiti_del_file` cerca anche nel testo libero. I mutanti «niente findall» e «niente rstrip della punteggiatura» muoiono su `tests/test_unit_sottofondo.py:3139` → **ok**.
  - Lo strip delle virgolette è un mutante vivo ma in pratica equivalente: email e siti tra virgolette li prende già la regex, i telefoni il confronto sulle cifre.
  - Sonda sulla regex `gas.py:7158` (`_EMAIL_PROVA`): è quadratica su un token lungo senza separatori. 2k caratteri 0,01 s, 8k 0,11 s, 32k 1,7 s → **riserva R-1002R7-3**.
- `gas.py:7163` e `gas.py:7195` — confronto dei telefoni sulle cifre e controllo delle date. I mutanti «senza tel:cifre» e «senza `_DATA_PROVA`» muoiono → **ok**.
  - Sonda 1, date e orari: la cella «aperta dal 2026-12-17» diventa `tel:20261217` e «09:00-21:00» diventa `tel:09002100`. Le chiavi «20261217», «2026 12 17» e «0900-2100» contano come prese dal file. La docstring dice «mai una data» e il test prova solo la chiave a forma di data → **riserva R-1002R7-2**.
  - Sonda 2, normalizzazioni: file «02 1234 5678» con chiave «+390212345678» dà False. File «https://www.x.example/» con chiave «https://www.x.example» dà False. Lo schema a `gas.py:2058` chiede proprio «telefono normalizzato» → **riserva R-1002R7-1**.
- `gas.py:5843` — usa `_CATEGORIE_VIETATE_LEZIONE` importato a `gas.py:31` (contesto: `modules/memory/store.py:78`, Zl/Zp/Cc/Cf/Cs). Non c'è più nessuna copia. R-1001R7-3 **chiusa**.
- `gas.py:5841` — `\r` ammesso nelle note. Il mutante «`\n\t`» muore su T128d (`tests/test_unit_kernel.py:16460`). Ho verificato che le note di Gas le legge solo il modello (via `ricorda`), non il terminale dell'operatore → **ok**.
- `gas.py:5848` e `gas.py:5858` — tutti i campi sbagliati in un solo messaggio, che non ripete mai il valore (solo codici U+). Il mutante «break al primo campo» muore su T128c2 (`tests/test_unit_kernel.py:16455`). I casi U+D800 e U+2029 sono a `tests/test_unit_kernel.py:16444`, e i tetti 300 e 500 hanno ciascuno il suo caso. R-1001R7-4 **chiusa**.
- `modules/sottofondo/__init__.py:877` — `_nota_sollecito` riporta solo nomi di strumenti già registrati (`_segna_passo` filtra con `noti` e `_NOME_STRUMENTO`), mai testo di terzi. Il chiamante a `modules/sottofondo/__init__.py:1401` passa i `passi` del compito.
  - Mutanti uccisi: «senza firme» (su `tests/test_unit_sottofondo.py:3096`), «senza usati» (sul round-trip col kernel vero a `tests/test_unit_sottofondo.py:2731`), «chiamante passa []» (su tutti e due).
  - Bot #491 V-1 **chiusa**.
- `gas.py:8469` — il messaggio d'uso ora dice «CSV/TSV» → **ok**.

Antipattern: nessuno slicing della storia (`strani[:8]` è una lista di codici, non messaggi) e nessuna simulazione di output dei tool fuori dai test. Il tetto di 10 iterazioni e `_get_window` non sono toccati.

**Riserve (da tracciare in stato_progetto.md):**
- **R-1002R7-1 (BASSA)** — Il controllo della prova confronta i recapiti nella forma esatta del file, ma lo schema di `salva_contatto` chiede al modello «telefono normalizzato».
  - Effetto: se il modello aggiunge o toglie il +39, o scrive il sito con o senza barra finale o schema, la prova dice falsamente «NON RIUSCITA».
  - Il test `tests/test_unit_sottofondo.py:3139` fissa «333-1234567» come comportamento voluto («altro numero»), cioè trasforma il limite in regola.
  - Proposta: telefoni uguali quando una stringa di cifre finisce con l'altra e la più corta ne ha almeno 9 (oppure togliere il prefisso 39/0039); siti confrontati senza schema, senza «www.» e senza «/» finale.
- **R-1002R7-2 (COSMETICA)** — `_cifre_telefono` considera telefono qualsiasi cella con almeno 6 cifre, quindi anche date e orari dentro il testo libero.
  - Proposta: telefono solo se la cella contiene soltanto cifre, spazi e i caratteri `+()-./`. In alternativa, correggere la docstring.
- **R-1002R7-3 (COSMETICA)** — `_EMAIL_PROVA` è quadratica sui token lunghi.
  - Proposta: applicare `findall` solo alle righe che contengono «@», oppure dividere la riga in token e fare `fullmatch` su ciascuno.

**Rischi esclusi (non verificati):**
- Comportamento sul Mac con il file vero dell'operatore: un export UTF-16 di Excel letto in `utf-8-sig` darebbe zero recapiti. Qui non è riproducibile senza il file.
- Suite crm, telegram_voce, voice_server e manutenzione non rilanciate sul delta: nessuna usa le funzioni toccate (verificato con grep).
- Comportamento del modello vero al sollecito: si prova solo con il forte reale.

**Memoria:** riga #1002-R7 e 2 lezioni aggiunte a `/home/user/Gas/.claude/agents/memoria_revisore.md`, salvate nel repo con `scripts/commit_memoria_revisore.sh` (commit 66ad1994, solo quel file). Il diff staged è rimasto intatto (sha 268baa03).

## §5 DELTA TEST DEL MOTORE

`python tests/test_unit_kernel.py` con `HF_HUB_OFFLINE=1` (nel container il modello di embedding non si scarica: T30e in SKIP):

```
main 5c90f36a:        === RIEPILOGO: 1384 PASS, 0 FAIL ===
81c32738 (#488):      === RIEPILOGO: 1388 PASS, 0 FAIL ===
a2b41a73 (#490):      === RIEPILOGO: 1392 PASS, 0 FAIL ===
a5f947cd (#491):      === RIEPILOGO: 1393 PASS, 0 FAIL ===
8f7fb368 (#494):      === RIEPILOGO: 1399 PASS, 0 FAIL ===
```

+4 (#488: T127a-d), +4 (#490: T105b1, T105b2, T105b2bis, T105b3), +1 (#491: T105g2), +6 (#494: T128a-e, T128c2; T74b6 aggiornato). `pytest tests/test_unit_sottofondo.py`: 215 su main, 239 (#488), 252 (#490), 271 (#491), 279 (#494). Crm, notte, telegram_voce, voice_server, gate e manutenzione sul primo giro della #494: 1759 passed. `tests/test_unit_gate.py`: 854 passed. Notte, telegram_voce, voice_server, voice_contesto, server, gate e manutenzione: 1552 passed, 2 skipped (prima delle ultime correzioni del comando prova-m1, che non toccano quelle suite). Nessun FAIL.

## §6 STATO CI

- `71e2d7a7` (head della #488): CI run 50136177633 success; verifica-bot run 50136184364 success (APPROVATO CON RISERVE); verifica esterna APPROVATO CON RISERVE (issuecomment-7818019986).
- `4940abc0` (head della #490): unit-suite, handoff-check e verifica-bot success (APPROVATO CON RISERVE); verifica esterna APPROVATO CON RISERVE (issuecomment-7820651717).
- `a443e1ca` (head della #491): unit-suite, handoff-check e verifica-bot success (APPROVATO CON RISERVE); verifica esterna APPROVATO CON RISERVE (issuecomment-7821960153). `a5f947cd`, `750c58cc`, `b8e5b32d`, `ed0fe32e`: nessuna run su questi SHA (pushati col commit di testa).
- `8f7fb368` (primo push della #494) e i commit intermedi `d4b3e854`, `66ad1994`: pushati insieme, una run sul commit di testa, in corso alla scrittura.
- Commit di fine-task: run non ancora disponibile alla scrittura dell'handoff.

## §7 RISERVE APERTE

- #494: R-1002R7-1 BASSA (la prova confronta i recapiti nella forma del file: telefono col prefisso aggiunto o tolto, sito con o senza schema o barra → falsa «NON RIUSCITA», lato prudente); R-1002R7-2 COSMETICA (date e orari con 6+ cifre nel testo libero contano come telefoni); R-1002R7-3 COSMETICA (regex delle email lenta su token molto lunghi); limite dichiarato: ZWJ, ZWNJ e U+00AD rifiutati nel nome.
- R-1000R7-1 BASSA: terminale chiuso o SIGTERM al comando durante la prova → il compito figlio resta vivo fino al suo tetto e il suo consumo non entra nel conto vero.
- R-999R7-2 BASSA: se il turno di sollecito risponde male, il risultato del primo turno resta perso (non lo si rimette nel prompt: sarebbe testo del modello in role user).
- R-995R7-1 BASSA: un compito chiesto a voce che passa dalla firma nasce «scritto» (non letto a voce).
- #490 verifica esterna V-1: a finestra pulita `in_sottofondo` da testo parte senza firma (scelta della fetta assegnata da M1; a finestra contaminata va alla firma, T105g2); V-2 BASSA flag stale se il generatore non si chiude.
- #488: bot V-1 BASSA (decisione 11, confermata da M1), verifica esterna V-1 BASSA (costo non provato col forte vero), V-2 BASSA (la continuazione può rifare passi con effetti), V-3 COSMETICA.
- Cosmetiche #1000-R7, #999-R7, #995-R7 (nello stato). Campi sporchi in rubrica (R6, altra fetta).

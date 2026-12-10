# HANDOFF — Dossier di fine sessione

**Sessione:** 2026-12-06 e 2026-12-10 — Coda notte voce 9: test del bot #281 (V-1) e fonte dell'esito della firma (V-2); merge di main nel ramo

Sotto-chat di M1 (il turno di notte automatico è fermo da fine ottobre). Ramo `claude/coda-notte-voce9` da origin/main `078a32af`; il 10-12, su richiesta di M1, merge di origin/main `94f01b80` (#443) e poi `7c5b2700` (#439, riallineamento dei documenti) nel ramo (base nuova dei blocchi git: `7c5b2700`). Fetta di sicurezza (firme): nessun cambio di regola, solo test e una lettura del DB in meno.

## §0 DECISIONI UMANE RICHIESTE

1. Merge della PR #440 (https://github.com/Gasss23/Gas/pull/440), a cura di M1 col sì dell'operatore: verdetto del bot e verifica esterna APPROVATO CON RISERVE (solo BASSE e COSMETICHE), quindi niente merge autonomo. Prima: CI e `verifica-bot` verdi sulla nuova testa.
2. Fetta di sicurezza (firme): secondo passaggio indipendente nella chat claude.ai col link della PR (fine-task §4quater).

## §1 SCOPE & ESITO FETTE

- **Fetta 1 — V-1 bot #281, test mancanti**: `FATTA`. T78ai (rifiuto dell'operatore), T78aj (firma non riconosciuta, via click del bridge), T78ak (hash non integro), T78al (memoria degradata, tabella dei segni illeggibile, memoria senza il metodo).
- **Fetta 2 — V-2 bot #281, DB letto più volte**: `FATTA`. `_fonte_esito_firma` restituisce la fonte; `recupera_esito_firma` non rilegge il segno (clear 2 → 1 lettura; riscrittura 3 → 2, la seconda è il controllo anti-doppione di `_storia_esito_firma`). T78am.
- **Fetta 3 — coda notte e stato**: `FATTA`. Voce 9 tolta da «Da fare» di `reports/coda_notte.md`, «Fatte» aggiornata con la PR #440; `reports/stato_progetto.md` aggiornato.
- **Fetta 4 — merge di origin/main 94f01b80 (#443) nel ramo** (10-12, richiesta di M1): `FATTA`. Conflitti solo in memoria del revisore, stato e report (regola 3 di `reports/lavoro_parallelo.md`): report della sessione dal ramo (riserve e decisioni di main già nello stato), memoria e stato con entrambi i lati. Review #927-CN APPROVATO CON RISERVE; R-927CN-1 sistemata nello stato. Kernel sull'albero unito 1241 PASS, 0 FAIL.
- **Fetta 5 — merge di origin/main 7c5b2700 (#439) nel ramo** (10-12): `FATTA`. Main aveva cambiato solo report e documenti (stato snellito sotto le 100 righe, storico in `reports/stato_storico.md`): conflitti solo nei report, nessun file del perimetro, revisore non richiesto. Stato = versione di main con la #440 tra le PR aperte; la R-927CN-1 è superata dalla riscrittura di main («Su main (94f01b80…)»).
- **Verifiche sulla testa 66619af1** (10-12): bot `verifica-bot` success con APPROVATO CON RISERVE (V-1 BASSA CI non conclusa alla lettura, V-2 BASSA test che coprono ma non distinguono, V-3 e V-4 COSMETICHE); verifica esterna APPROVATO CON RISERVE ([commento](https://github.com/Gasss23/Gas/pull/440#issuecomment-7570676525)): V-1 BASSA la data «bot ripartito il 6-12» (sulla #440 il primo success è del 10-12: corretto qui), V-2 BASSA come sopra, V-3/V-4 COSMETICHE. Nessun problema di codice.
- **Nota cosmetica del revisore** (commento in `recupera_esito_firma`): `SALTATA — non è una riserva; cambiarla avrebbe richiesto un nuovo giro di review per un commento`.

## §2 GIT DIFF --STAT (sessione)

```
 .claude/agents/memoria_revisore.md |   4 ++++
 gas.py                             |  49 +++++++++++++++++++++++++++++++++----------------
 reports/coda_notte.md              |   3 +--
 reports/diff_sessione.md           |  23 +++++++++++------------
 reports/handoff.md                 | n/d
 reports/stato_progetto.md          |   3 ++-
 reports/ultimo_report.md           |  34 +++++++++++++++++++---------------
 tests/test_unit_kernel.py          | 170 ++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++
```

NB: regola «n/d» — il conteggio di `reports/handoff.md` non è misurabile mentre lo si scrive; riga di totale tolta. Base dei blocchi: `7c5b2700` (merge-base dopo il secondo merge di main).

## §3 GIT LOG --ONELINE (sessione)

```
e66bccdd Merge di origin/main (7c5b2700, #439 riallineamento) nel ramo della voce 9 (#440)
66619af1 docs(coda-notte): voce 9 — report dopo il merge di main, R-927CN-1 e riserve della verifica esterna #440 nello stato
9858bcd7 Merge di origin/main (94f01b80, #443) nel ramo della voce 9 (#440)
66312fe5 docs(coda-notte): voce 9 — report, stato, coda e dossier con la review #921-CN
45ce3ff2 feat(firme): coda notte voce 9 — test del bot #281 V-1 e fonte dell'esito (V-2)
74b60b54 chore(revisore): memoria review #921 — APPROVATO
```

NB: il commit di fine-task che contiene questo file non compare in questo log, per costruzione.

## §4 VERDETTO DEL REVISORE (per commit motore)

Due verdetti integrali: #921-CN sul commit di codice `45ce3ff2` e #927-CN sul merge di main `9858bcd7`.

### Review #921-CN (commit 45ce3ff2)

Verdetto integrale della review #921-CN sul commit `45ce3ff2` (diff staged sha256 06a16662…, marcatore aca52d5a…):

## VERDETTO: APPROVATO

Review #921-CN (sotto-chat di M1, voce 9 della coda notte). Ho guardato il diff STAGED su `claude/coda-notte-voce9`, base origin/main 078a32a: 2 file, +203/−16, sha256 del diff 06a16662. Dopo la scrittura e il commit della memoria l'indice è ancora identico (stesso sha).

Letture obbligatorie fatte: CLAUDE.md sez. 5, `reports/stato_progetto.md` e `reports/coda_notte.md` (voce 9, residuo V-1/V-2 bot #281, solo le parti che servono), la memoria del revisore (lezioni generali e voci #873–#891 sulle firme).

**Elementi del diff esaminati**

- `gas.py:4036`: `_fonte_esito_firma` restituisce una delle quattro fonti (cronologia, clear, segno, nessuna) e legge il segno nel DB al più una volta. Ho controllato che la regola fosse la stessa di prima: il blocco in cronologia viene guardato per primo (senza leggere il DB); un segno illeggibile (None) vale «nessuna»; il clear vale solo se è letto come vero. Esito: ok.
- `gas.py:4054`: `_esito_firma_in_storia` ora passa dalla fonte e restituisce sempre un bool. L'unico chiamante, il controllo anti-doppione in `gas.py:4104`, è invariato. Ho cercato casi in cui il nuovo dica «in storia» dove il vecchio non lo diceva, o il contrario. Ho fatto un confronto vecchio/nuovo: ho caricato il gas.py di main con importlib sotto un altro nome e ho usato uno store finto che conta letture, salvataggi e segni. Sono 1536 combinazioni: blocco sì/no, segno True/False/None/eccezione, clear True/False/None/eccezione, 6 esiti, riga presente o assente, salvataggio riuscito o fallito, memoria None. Risultato: 0 differenze sul predicato e 0 su `recupera_esito_firma` (valore restituito, cronologia, salvataggi, segni, esiti registrati). Esito: ok.
- `gas.py:4031`: `_leggi_segno_esito` usa getattr + callable, come chiesto dal V-2. Il confronto ha trovato una sola differenza: memoria con un attributo `esito_in_storia` presente ma NON chiamabile, blocco in cronologia. Prima nasceva un TypeError, preso dall'except esterno: niente salvataggio, ritorno None. Ora la storia viene salvata e il segno scritto. È la conseguenza voluta del V-2, va nella direzione giusta (il segno si mette solo con la storia su disco) e non si può verificare con il MemoryStore vero (`modules/memory/store.py:2055` restituisce sempre True/False/None). Esito: ok.
- `gas.py:4281` e `gas.py:4288`: con fonte clear si esce subito con None. Prima si rileggeva il segno, che era vero, e non si faceva niente: stesso effetto. Con fonte cronologia c'è una sola lettura del segno, e il segno si scrive solo se `_save_history()` riesce (R-531-1 intatto: il mutante «senza save» fa cadere T78u). Esito: ok.
- `gas.py:4306`: `gia_notificato = fonte == _FONTE_SEGNO` sostituisce la terza lettura. È equivalente perché lo store restituisce solo True/False/None, quindi «vero» e `is True` coincidono. Il recupero continua a non eseguire mai nulla: nessun reclamo né `execute_tool_call` nel ramo. Esito: ok.
- `tests/test_unit_kernel.py:8607` (T78ai rifiuto), `tests/test_unit_kernel.py:8634` (T78aj firma non riconosciuta, passando dal click del bridge), `tests/test_unit_kernel.py:8652` (T78ak hash non integro): coprono i percorsi del V-1. Per ognuno: segno nel DB, nessuna esecuzione né reclamo, e dopo un clear nessuna riscrittura. Esito: ok.
- `tests/test_unit_kernel.py:8675` (T78al): memoria degradata (`available=False`), tabella dei segni eliminata, memoria senza il metodo. Il rischio guardato era un'eccezione che esce o un'esecuzione ripetuta: entrambi esclusi (`_ex78al == ["run_command"]`, cioè solo l'esecuzione originale). Esito: ok.
- `tests/test_unit_kernel.py:8714` (T78am): fonte giusta nei 4 casi e numero di letture. Ho riprodotto: 1 lettura con fonte cronologia o clear, 2 con fonte segno o nessuna (la seconda è il controllo anti-doppione). Esito: ok.

**Prove rifatte da me**

- Suite del kernel sull'indice (`HF_HUB_OFFLINE=1`): 1241 PASS, 0 FAIL; le 16 verifiche nuove passano tutte.
- `tests/test_unit_manutenzione.py` (l'altro test che chiama le funzioni della firma): 51 passed.
- Mutanti su una copia esportata dell'indice, uccisi 8 su 8:
  - M1 `gia_notificato=False`: falliscono T78v e T78am.
  - M2 clear senza uscita: falliscono T78w, T78z, T78q e T78am.
  - M3 terza lettura reintrodotta: falliscono T78am segno e nessuna (letture=3).
  - M4 None trattato come segno: fallisce T78al per 2 volte.
  - M5 senza callable: la suite si ferma con AttributeError (exit diverso da 0, niente riga di RIEPILOGO).
  - M6 segno contato come «in storia»: 9 FAIL.
  - M7 cronologia senza lettura del segno: fallisce T78am (letture=0).
  - M8 cronologia senza `_save_history`: fallisce T78u.
- CLAUDE.md §5: nessun taglio della cronologia nel diff (i soli `[:150]` sono sul testo di dettaglio dei check) e nessuna simulazione di tool. §9: `recupera_esito_firma` resta tutto dentro try/except con `logging.warning`; l'unico punto che può sollevare (`esito_in_storia`) è chiamato solo dentro i try di `_storia_esito_firma` e `recupera_esito_firma`, come prima. Cap delle 10 iterazioni, cap 8k e `_get_window` non toccati.

**Nota cosmetica (non è una riserva)**

- Il commento a `gas.py:4279` dice «il segno nel DB si legge una volta sola, qui o dentro la fonte». È vero per il codice di `recupera_esito_firma`, ma quando riscrive c'è una seconda lettura nel controllo anti-doppione di `_storia_esito_firma` (`gas.py:4104`), scritta solo nel commento del test. Basta aggiungere mezza riga.

**Rischi esclusi (non verificati)**

- Scritture concorrenti di un altro processo sullo stesso DB fra lettura e scrittura (kernel del bot e kernel della notte): non provate. La tabella accetta solo inserimenti, quindi il segno può solo passare da False a True. Prima la lettura per `gia_notificato` avveniva più tardi, ora una volta sola prima: in una gara il testo potrebbe dire la causa classica invece di «già notificato». Mai una nuova esecuzione.
- Comportamento sul Mac e sulla VPS non verificato: solo container. Non ho lanciato la suite pytest larga (telegram, notte, voce): `modules/telegram/bot.py` non è toccato e le funzioni cambiate non sono chiamate fuori da gas.py.

**Memoria**

- Riga contatore `#921-CN` e una lezione nuova aggiunte in fondo a `/home/user/Gas/.claude/agents/memoria_revisore.md`. La lezione: un mutante che fa crashare la suite non compare come FAIL, quindi i mutanti uccisi vanno contati dal codice d'uscita e dalla riga di RIEPILOGO, non cercando «FAIL».
- Committata con `scripts/commit_memoria_revisore.sh` nel commit 74b60b5 (solo quel file). Il diff staged sotto review è rimasto intatto.

File utili: `/home/user/Gas/gas.py`, `/home/user/Gas/tests/test_unit_kernel.py`, lo script del confronto vecchio/nuovo `/tmp/claude-0/s/503663808920/scratchpad/rev921/script/differenziale.py`, lo script dei mutanti `/tmp/claude-0/s/503663808920/scratchpad/rev921/script/mutanti.py`.

### Review #927-CN (merge di main, commit 9858bcd7)

## VERDETTO: APPROVATO CON RISERVE

Review #927-CN: merge di origin/main 94f01b80 (#443) nel ramo `claude/coda-notte-voce9` (PR #440, HEAD 66312fe5, base comune 078a32af), 30 file in stage. Prima della review ho letto CLAUDE.md (sez. 5), lo stato in reports/stato_progetto.md (le parti che servivano) e la mia memoria.

**Cosa ho esaminato nel diff**
- `gas.py:4040` — `_fonte_esito_firma` (voce 9). Rischio: l'unione automatica rompe le funzioni del ramo. Ho rifatto l'unione con `git merge-file` su base, ramo e main: il risultato è identico al blob in stage. Le righe cambiate dal ramo ci sono tutte, identiche, nel confronto stage/main. Per le righe di main vale lo stesso nel confronto stage/HEAD. — ok
- `gas.py:4284` — `recupera_esito_firma` legge la fonte una volta sola (`gia_notificato` dalla fonte, `gas.py:4310`). Rischio: main tocca queste funzioni o chi le chiama. Ho cercato tutti gli usi di `_fonte_esito_firma`, `_leggi_segno_esito`, `_esito_firma_in_storia`, `recupera_esito_firma` ed `esito_in_storia`: i file di main non li toccano. L'unico chiamante esterno è `modules/telegram/bot.py:1309`, e la modifica di main a bot.py riguarda solo `merge_a_voce` (riga 1117 circa). — ok
- `gas.py:2530` e `gas.py:7561` — le aggiunte di main: i file della cassetta resi illeggibili al modello e il comando `firma-chiavi`. Rischio: perse o spostate dall'unione. Sono presenti e identiche; le righe dopo sono scalate di 17. — ok
- `tests/test_unit_kernel.py:8714` (T78am) e `tests/test_unit_kernel.py:12038` (T100 di main con la chiave di prova) — righe identiche a ciascun lato. Sull'indice esportato la suite del kernel dà `=== RIEPILOGO: 1241 PASS, 0 FAIL ===` con rc 0, 5 SKIP (sandbox OS e T30e). I 17 check di T78ai–T78am e T100a passano. L'output del chiamante (`/tmp/claude-0/s/503663808920/scratchpad/merge440_kernel.txt`) è stato scritto alle 00:20:22, dopo il merge (MERGE_HEAD alle 00:19:13), e dice la stessa cosa. — ok
- Suite di main che importano il kernel, sull'indice esportato: test_unit_cassetta, gate, crm, telegram_voce ed esecutore danno 1483 passed e 2 failed. I 2 falliti usano `git check-ignore`, che dà rc 128 perché la copia esportata non è un repo git. Rilanciati nell'albero vero (uguale all'indice) passano: in tutto 1485 passed. — ok
- Controllo a tre vie per blob:
  - i 26 file toccati solo da main sono identici a main;
  - `reports/coda_notte.md` (toccato solo dal ramo) è identico a HEAD;
  - handoff, ultimo_report e diff_sessione sono quelli del ramo (regola 3);
  - nessun conflitto rimasto aperto, albero di lavoro uguale all'indice.
  — ok
- `reports/stato_progetto.md:10` (contesto) — confronto riga per riga (contando le righe ripetute) fra base, ramo, main e stage: nessuna riga persa. L'unica riga unita a mano, «Notte 29→30», è uguale al testo di main con la sola sostituzione del ramo («NON scritti» → «scritti il 6-12 (PR #440, vedi sopra)»): provato con un replace esatto. La riga della voce 9 è in cima. Controllo della regola 3: nello stato ci sono la domanda 2, la copia cifrata «non ancora confermata ATTIVA», le note della #441 («12» a mano, hook «compact») e la decisione 25. — riserva (sotto)
- `.claude/agents/memoria_revisore.md` (contesto) — unione dei due lati: il confronto stage/main dà solo le 2 righe del ramo, quello stage/HEAD nessuna riga tolta. — ok, una nota cosmetica

**Riserve**
- **R-927CN-1 (BASSA)**: lo stato non dice che la #443 è MERGIATA (8-12, 94f01b80, head d0691502), né riporta il verdetto finale del bot su quell'head (`gh api …/pulls/443/reviews`): APPROVATO CON RISERVE.
  - V-1 BASSA: «CI non conclusa alla lettura». Poi è diventata verde: unit-suite, handoff-check e verifica-bot success su d0691502.
  - V-2 COSMETICA: due giunture ancora nel testo, «; La V-1 è chiusa» e «(R-924CRM-1). sostituisce».
  - La frase «merge #443 già fatto … già nello stato» è vera solo per le decisioni e le riserve, non per il merge.
  - Stesso caso già visto con R-924CRM-1. Si sistema nel commit dei report di fine-task.
- **COSMETICA**: in memoria la #921-CN (6-12) sta dopo la #924-CRM (8-12). Le altre unioni hanno seguito l'ordine di data.

**Cosa non ho verificato**
- Il comportamento sul Mac e sulla VPS: non riproducibile qui.
- Le altre suite del repo (hook, voce, web) e la CI sul commit di merge, che non esiste ancora: i file che non sono del kernel sono identici a main, dove la CI è verde su 94f01b80.
- Non ho ripetuto mutanti né il confronto differenziale della voce 9 (fatti al #921-CN): le righe del ramo sono identiche byte per byte.

**Memoria e hash**
- MERGE_HEAD c'è, quindi NON ho lanciato `scripts/commit_memoria_revisore.sh`. La riga #927-CN e una lezione sono in coda a `/home/user/Gas/.claude/agents/memoria_revisore.md`, e il file è in stage con `git add`.
- sha256 del diff staged:
  - prima della mia modifica: 7ecf28d8e901619b17d008d56059a7d98da524fbeb52216993ea3afbe72de063
  - **dopo (da usare per il marcatore)**: 23d644352be3788e837e61a3e6c492ee4947f51c8414c2dfa172d51d94b80061
- Nota: un tentativo di `git init` + commit nella copia esportata nello scratchpad è stato bloccato dal gate di review: nessun effetto sul repo.

**File utili**
- `/tmp/claude-0/s/503663808920/scratchpad/r927_kernel_idx.txt` (suite del kernel sull'indice esportato)
- `/tmp/claude-0/s/503663808920/scratchpad/r927_idx` (copia esportata dell'indice)

## §5 DELTA TEST DEL MOTORE

`python tests/test_unit_kernel.py` con `HF_HUB_OFFLINE=1` (nel container il download del modello di embedding si blocca nel proxy: T30e in SKIP come previsto), main `078a32af` → ramo:

```
main:  === RIEPILOGO: 1225 PASS, 0 FAIL ===
ramo:  === RIEPILOGO: 1241 PASS, 0 FAIL ===
```

+16 verifiche (T78ai 3, T78aj 2, T78ak 2, T78al 5, T78am 4), nessun FAIL. Dopo il merge di main (10-12), sull'albero unito: `=== RIEPILOGO: 1241 PASS, 0 FAIL ===`. Mutante V-2 (letture del segno in `recupera_esito_firma`, gas.py di main → ramo): clear 2 → 1, riscrittura 3 → 2. Round-trip agentico (§7 CLAUDE.md): coperto dai T78l/T78r esistenti, invariati e verdi.

## §6 STATO CI

Run sulla testa precedente `66619af1`, lette via `gh api repos/Gasss23/Gas/commits/66619af1…/check-runs` alla scrittura: `verifica-bot` success (APPROVATO CON RISERVE senza finding ALTA/MEDIA), `handoff-check` success, `unit-suite` in corso (il passo del kernel finito con success, secondo il bot).

- `74b60b54`: nessuna run (pushato con `45ce3ff2`). `45ce3ff2` e `66312fe5`: CI conclusa (su `66312fe5` success); `verifica-bot` in `startup_failure` (blocco dell'account dal 4-12, chiuso secondo la bacheca il 6-12; sulla #440 il primo success è del 10-12).
- `9858bcd7`: nessuna run (pushato con `66619af1`). `66619af1`: come sopra.
- `e66bccdd` (secondo merge di main) e commit di fine-task: run non ancora disponibile alla scrittura dell'handoff (si pushano insieme).

## §7 RISERVE APERTE

- Nessuna riserva dalla review #921-CN; nota cosmetica non applicata (commento in `recupera_esito_firma`, che non cita la lettura del controllo anti-doppione).
- Review #927-CN: R-927CN-1 superata dalla riscrittura dello stato di main (#439); cosmetica: ordine delle righe nella memoria del revisore.
- Bot e verifiche esterne della #440 (APPROVATO CON RISERVE): V-2 BASSA test di rifiuto che coprono ma non distinguono dal vecchio codice; cosmetiche sul commento e sull'handoff. Riassunte nella riga della #440 in `reports/stato_progetto.md`.

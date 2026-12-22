# HANDOFF — Dossier di fine sessione

**Sessione:** 2026-12-22. Latenza della voce, fetta 1: processo `claude -p` pronto prima della chiamata (sotto-chat di M1, ramo `claude/voce-latenza-pronto`).

---

## §0 DECISIONI UMANE RICHIESTE

1. Nessuna decisione nuova. Il merge segue CLAUDE.md §10: lo fa l'agente col verdetto del bot `APPROVATO`, oppure `APPROVATO CON RISERVE` con sole BASSE (merge autonomo esteso). Con una MEDIA o un'ALTA aperta lo decide l'operatore.
2. Dopo il merge (lo esegue M1 sul Mac, CLAUDE.md §3):
   - `git pull` in `~/Gas`;
   - riavvio del server voce;
   - qualche turno a voce, poi `grep "tempi claude-cli" gas_debug.log | tail` per vedere `pronto=si` e `fuori_cli`.

---

## §1 SCOPE & ESITO FETTE

- **Sonda**: misure con la CLI vera nel cloud.
  - Avvio a freddo: circa 0,7 s sul primo testo.
  - `--json-schema`: costa da 0,1 a 0,4 s sul primo testo.
  - Con stdin di testo la CLI aspetta l'ingresso solo 3 s. Con `--input-format stream-json` aspetta senza limite.
- **Fetta 1 (fatta)**: a voce un processo `claude -p` viene avviato prima della chiamata. Il system prompt di Gas va in testa all'ingresso, nel blocco `<sistema_gas_CODICE>`, perché cambia a ogni turno (pin, ora). Nel cloud il primo testo passa da 1,9–2,2 s a 1,55–1,8 s, e `fuori_cli` da 0,7–0,9 s a 0,2–0,3 s.
- **Fetta 2 (in corso, ramo `claude/voce-sentito`)**: suono locale «ho sentito» nel client dell'ascolto.
- **Sintesi (proposta)**: va fatta dopo il merge della #542, perché tocca `modules/voice/server.py`.

---

## §2 GIT DIFF --STAT (sessione)

`git diff --stat` dalla base su main; per `reports/handoff.md` i conteggi sono «n/d», perché il file cambia nel commit che lo contiene.

```
 .claude/agents/memoria_revisore.md |   8 +
 brains/claude_cli.py               | 343 ++++++++++++++++++++++++++++++---
 reports/bacheca.md                 |   1 +
 reports/diff_sessione.md           |  12 +-
 reports/handoff.md                 | n/d
 reports/sonde_iniezione_voce.md    |  27 +++
 reports/sonde_iniezione_voce.py    |  29 +++
 reports/stato_progetto.md          |   7 +-
 reports/ultimo_report.md           |  46 +++--
 tests/test_unit_claude_cli.py      | 378 +++++++++++++++++++++++++++++++++++++
```

---

## §3 GIT LOG --ONELINE (sessione)

`git log --oneline` dalla base su main (5af76b4d), più il commit che contiene questo handoff.

```
(questo commit) docs(report): settimo giro e merge di main (#545)
fc69f198 Merge origin/main (#546) in claude/voce-latenza-pronto
1bd3b82f docs(report): sesto giro del revisore e riserve della verifica esterna (#545)
2f7af61c test(voce): cartella temporanea propria nel test del pronto; riserve aperte nello stato (V-5 ve #545)
ae6620a7 docs(report): riserve del bot su 46cb485a nello stato (#545)
46cb485a docs(report): quinto giro del revisore, sonde d'iniezione riproducibili, handoff aggiornato (V-2, V-3 bot #545)
ba7a6108 fix(voce): ripiego automatico se la CLI rifiuta --input-format (V-1 bot #545, 2° giro)
7b96a821 docs(report): handoff col quarto giro del revisore e le riserve del bot su #545
90dae9e9 fix(voce): GAS_CLAUDE_PRONTO=0 riporta la voce com'era; commenti (V-1, V-3, V-4 bot #545)
4f7ec7d3 docs(report): latenza voce fetta 1, handoff, stato e memoria del revisore #1073-L
33c7ec6f perf(voce): processo claude -p pronto prima della chiamata (latenza voce)
470e43af chore(revisore): memoria review #1071 — APPROVATO CON RISERVE
```

---

## §4 VERDETTO DEL REVISORE (per commit motore)

Review #1071-L (primo giro):

## VERDETTO: APPROVATO CON RISERVE

Ho esaminato il diff staged di `claude/voce-latenza-pronto` (3 file, +467/−20, sha256 del diff staged `df5806a9…`). `tests/test_unit_claude_cli.py` dà 93 passed. Ho letto CLAUDE.md (sez. 1, 2, 5, 8, 9), le parti di `reports/stato_progetto.md` che riguardano `claude_cli` (nessun finding aperto sul file) e la memoria del revisore.

**Elementi del diff esaminati**

1. `brains/claude_cli.py:816` — `_prendi_pronto` prende il processo pronto scambiandolo con None sotto `_pronto_lock`. Rischio esaminato: lo stesso processo usato due volte, o un codice riusato. Esito: **ok**. Il processo non torna mai nel posto globale: o lo usa una sola chiamata o viene buttato. Il codice di ogni nuovo processo viene da `_nuovo_codice()` (`_prepara_pronto`, `brains/claude_cli.py:833`). Il test `tests/test_unit_claude_cli.py:888` controlla che c1, c2 e il codice di p2 siano tutti diversi e che il pid sia proprio quello del processo pronto.
2. `brains/claude_cli.py:810` — controllo che il processo pronto vada bene per questa chiamata: file di sistema ricostruito col suo codice (quindi stessi strumenti), `cmd` uguale a `self.comando(model, …)` (stesso binario, modello, effort, `--tools ""`, nessuna impostazione o sessione salvata), processo vivo. Qualsiasi eccezione porta all'avvio a freddo. Rischio esaminato: un processo con strumenti o modello vecchi, o un indebolimento della regola GAS_SOLO_OPUS. Esito: **ok**. Il modello sta nel comando confrontato, quindi nessun modello minore può passare.
3. `brains/claude_cli.py:595` — `_butta_se_ancora`, la scadenza: butta il processo solo se è ancora lui quello pronto. Il timer viene annullato nella presa e in `butta()`. Rischio esaminato: la gara tra il timer e una chiamata. Esito: **ok**. Se il timer è già partito, trova `_pronto is not p` e non fa nulla. Quello vecchio sostituito viene buttato fuori dal lock. `atexit` copre l'uscita normale del programma.
4. `brains/claude_cli.py:151` e `brains/claude_cli.py:159` — a voce il system prompt di Gas passa nel blocco `<sistema_gas_CODICE>`, ripulito da `_senza_codice`, e il file di sistema vero gli dà la stessa autorità. Rischio esaminato: autorità più debole e difesa dalle iniezioni. Esito: **ok**. Un contenuto esterno non conosce il codice, che è casuale, monouso e mai negli argomenti (lì c'è solo il percorso del file). Il codice viene tolto anche dalla base, cioè dal pin della memoria, e `tests/test_unit_claude_cli.py:840` copre un blocco falso. Il pin, che può contenere testo di terzi, stava già nel prompt di sistema prima di questa modifica, quindi la superficie di attacco non cresce. Nel testo scritto `_sistema` (`brains/claude_cli.py:801`) resta uguale a prima.
5. `brains/claude_cli.py:740` — **riserva R-1071L-1 BASSA**. Il `finally` di `_chiedi` chiama solo `pronto.pulisci()`, cioè cancella la cartella. Se `_chiedi_con` fallisce prima di `_leggi_flusso` (riga 884, per esempio un errore in `TemporaryDirectory` o in `_trascrizione`), il processo pronto resta vivo e aspetta su stdin senza limite di tempo, per via di stream-json. Lo chiude solo il garbage collector quando chiude la pipe. Correzione: nel `finally`, se il processo non è stato consumato, chiamare `butta()` invece di `pulisci()`.
6. `brains/claude_cli.py:884` — **riserva R-1071L-2 BASSA**. Se il processo pronto fallisce, il turno non viene riprovato a freddo. Può succedere se il processo muore dopo il controllo di vita, se il login scade mentre aspetta, o perché `_ambiente_pulito()` è stato letto fino a 600 s prima. Con GAS_SOLO_OPUS quel turno a voce va perso, mentre il turno dopo parte a freddo e funziona. È fail-safe §9 (eccezione con costo, nessun crash), ma tocca la robustezza. Suggerimento: un solo nuovo tentativo a freddo se il processo pronto non ha dato né la riga `result` né del testo.
7. `brains/claude_cli.py:717` — nel testo scritto il comando non cambia: `--input-format` compare solo con `su_testo`, e `tests/test_unit_claude_cli.py` lo verifica. Esito: **ok**.

**Invarianti in testa al file**: ho controllato che gli strumenti di Claude restino spenti, che si usi lo stesso `_ambiente_pulito` (nessuna variabile API aggiunta, si resta sull'abbonamento) e che il codice dei ruoli resti monouso. Sono rispettate. Non trovo slicing della history né output di tool simulato. Ogni `create` del ciclo `run_turn` (`gas.py:6945`) usa il processo preparato da quello prima: la sequenza chiamata a strumento poi testo finale è coerente con il cap di 10 iterazioni.

**Rischi esclusi esplicitamente**:
- Non ho verificato il comportamento della CLI vera di Claude Code: che legga il file di sistema all'avvio oppure al primo messaggio (in tutti e due i casi la cartella esiste fino alla fine della chiamata), che faccia chiamate di rete mentre aspetta, che resti stabile dopo 10 minuti fermo con il Mac in sospensione. In questo ambiente non è riproducibile: il test usa un `claude` finto.
- Non ho misurato le latenze dichiarate.
- Non ho fatto prove avversarie sul modello per vedere se un'iniezione nel turno utente riesce davvero a scavalcare il blocco col codice. Ho valutato solo la struttura.
- Non ho rilanciato le suite del kernel e della voce: mi fido dei numeri di M1.

La riga contatore #1071-L e la lezione nuova sono committate in `/home/user/Gas/.claude/agents/memoria_revisore.md` (commit 470e43a).

Le due riserve BASSE (R-1071L-1 e R-1071L-2) vanno tracciate in `/home/user/Gas/reports/stato_progetto.md`.

Review #1072-L (secondo giro):

## VERDETTO: APPROVATO CON RISERVE

Secondo giro (#1072-L) sul diff staged aggiornato di `claude/voce-latenza-pronto`: 3 file, +544/−20, sha256 `9896dbf7…`. Le due riserve del primo giro sono chiuse e coperte da test che falliscono se la correzione viene tolta. `tests/test_unit_claude_cli.py` dà 96 passed.

**Elementi del diff esaminati**

1. `brains/claude_cli.py:743` — nel `finally` di `_chiedi` ora c'è `pronto.butta()`: uccide il processo se è vivo, chiude le pipe e cancella la cartella. Rischio esaminato: un processo pronto che resta in attesa su stdin se la chiamata si rompe prima di usarlo, oppure un doppio `butta` su un processo già finito. Esito: **ok**. Su un processo concluso `vivo()` è falso, `wait` torna subito, la chiusura delle pipe e `rmtree` non danno errori, e il timer era già annullato al momento della presa. Ho provato a rimettere `pulisci()` su una copia dell'albero staged: fallisce `tests/test_unit_claude_cli.py:1019`. **R-1071L-1 chiusa.**
2. `brains/claude_cli.py:762` — nuovo tentativo a freddo se il processo pronto non ha dato né la riga `result` né testo anticipato (`self._testo_visto`, impostato a `brains/claude_cli.py:899`). Rischi esaminati:
   - frase detta due volte: esclusa dalla guardia sul testo, coperta da `tests/test_unit_claude_cli.py:1055`;
   - tempo massimo raddoppiato: `TimeoutExpired` esce dall'`except` senza nuovo tentativo;
   - limite o login: con una riga `result` di errore `_e_risultato` è vero, quindi nessun nuovo tentativo; con testo semplice c'è un solo tentativo, poi i controlli di sempre;
   - thread-safety di `_testo_visto`: il client si crea per ogni turno in `gas.py:6945` e non viene condiviso tra thread.

   Esito: **ok**. Ho provato a togliere la guardia: fallisce `tests/test_unit_claude_cli.py:1036`. **R-1071L-2 chiusa.**
3. `brains/claude_cli.py:770` — il tentativo a freddo usa `self.comando(model, file_sistema)`, con il file della chiamata nella cartella vuota sua e lo stesso stdin. Rischio esaminato: invarianti del comando (niente strumenti di Claude, stessa lista di variabili, modello invariato, quindi GAS_SOLO_OPUS intatto). Esito: **riserva** (sotto).

**R-1072L-1 BASSA**
- Il tentativo a freddo riusa il codice già mandato al processo pronto morto. Quindi il codice non è più usato da un solo processo: è usato una volta per turno logico. È lo stesso schema del nuovo tentativo senza `--effort`, che esisteva già. Nessun contenuto esterno vede il codice, perché il processo morto non ha prodotto uscita utile, quindi la difesa resta. L'invariante scritta in testa al file («nuovo e monouso per ogni processo») però ora è imprecisa e va corretta nel commento.
- Se il processo pronto muore a metà di una risposta fatta solo di chiamate a strumento, cioè senza testo, i token si possono spendere due volte. È raro e accettabile, ma va dichiarato.

**Rischi esclusi esplicitamente**
- Non ho verificato con la CLI vera i modi in cui un processo pronto muore (sospensione del Mac, login rinnovato mentre aspetta): non è riproducibile nel cloud.
- Non ho rilanciato le suite del kernel e della voce: il diff di questo giro tocca solo `brains/claude_cli.py` e il suo test.

**Memoria**: la riga #1072-L è in coda a `/home/user/Gas/.claude/agents/memoria_revisore.md`. Su richiesta del coordinatore NON ho lanciato `scripts/commit_memoria_revisore.sh`, a differenza di quanto prevede la procedura: il commit spetta a lui, insieme al resto. La riga #1071-L era già stata committata nel primo giro (470e43a).

La riserva R-1072L-1 va tracciata in `/home/user/Gas/reports/stato_progetto.md`.

Review #1073-L (terzo giro):

## VERDETTO: APPROVATO

Terzo giro (#1073-L) sul diff staged di `claude/voce-latenza-pronto`: 4 file, +549/−20, sha256 `a60fe338…`. Rispetto al secondo giro cambiano solo i commenti di `brains/claude_cli.py` e la riga #1072-L della memoria (+4 righe in tutto). `tests/test_unit_claude_cli.py` dà ancora 96 passed.

**Elementi del diff esaminati**

1. `brains/claude_cli.py:23` — è l'invariante in testa al file (righe 23-28). Ora dice che il codice resta nuovo per ogni turno logico e che lo riusa solo il tentativo a freddo dopo un processo pronto morto senza uscita, come nel nuovo tentativo senza `--effort`. Dichiara anche che i token si possono spendere due volte. Rischio esaminato: che il commento non corrisponda al codice. Esito: **ok**. Il codice riusa il codice solo nel tentativo a freddo di `brains/claude_cli.py:762` e nel nuovo tentativo senza `--effort` che esisteva già. Ogni processo pronto nasce con `_nuovo_codice()`.
2. `brains/claude_cli.py:538` — è il blocco di `_ProcessoPronto` (righe 538-539). Dice che il codice è nuovo per ogni processo pronto, salvo il tentativo a freddo descritto sopra. Rischio esaminato: incoerenza con il commento in testa. Esito: **ok**, i due testi dicono la stessa cosa. Il commento «codice monouso» alla riga 832 resta valido: lì si parla della presa del processo pronto, che è davvero esclusiva.
3. `.claude/agents/memoria_revisore.md` — la riga #1072-L è nell'indice, identica a quella che ho scritto. Esito: **ok**, ma la cito solo come contesto: è la mia memoria e non conta per il gate.

**R-1072L-1 chiusa.** Non restano riserve aperte da questo filone. R-1071L-1 e R-1071L-2 erano già chiuse nel secondo giro.

**Rischi esclusi esplicitamente**
- Non ho rifatto i mutanti: in questo giro il codice eseguibile non è cambiato. Quelli del secondo giro (finally con `pulisci()` al posto di `butta()`, tentativo a freddo senza guardia) restano uccisi.
- Restano non verificati, come nei giri prima, il comportamento della CLI vera di Claude Code sul Mac (sospensione, login rinnovato mentre il processo aspetta) e le suite del kernel e della voce.

La riga #1073-L è in coda a `/home/user/Gas/.claude/agents/memoria_revisore.md`. Come chiesto dal coordinatore non l'ho committata: la deve committare lui insieme al resto.

Review #1076-L (quarto giro, correzioni delle riserve del bot su 4f7ec7d3):

## VERDETTO: APPROVATO

Quarto giro (#1076-L) sul diff staged di `claude/voce-latenza-pronto`: 2 file, +42/−14, sha256 `b6c3bf71…`. Il giro corregge le riserve del bot sulla #545. `tests/test_unit_claude_cli.py` dà 97 passed.

**Elementi del diff esaminati**

1. `brains/claude_cli.py:715` — nuovo `self.ingresso_voce`: è vero solo con `su_testo` e senza `GAS_CLAUDE_PRONTO=0`. `self.pronto` ora vale «pronto richiesto e `ingresso_voce`». Rischio esaminato: un processo pronto che parte senza ingresso stream-json, dove la CLI aspetta solo ~3 s. Esito: **ok**. Il pronto non può più esistere senza `ingresso_voce`. C'è un cambio di comportamento voluto: un `pronto=True` esplicito con `GAS_CLAUDE_PRONTO=0` adesso resta spento, ed è la scelta più prudente.
2. `brains/claude_cli.py:728`, `brains/claude_cli.py:763`, `brains/claude_cli.py:829`, `brains/claude_cli.py:906` — `--input-format`, il blocco `<sistema_gas_>`, il file di sistema e la riga JSON su stdin ora dipendono tutti da `ingresso_voce`. Rischio esaminato: con l'interruttore spento la voce deve essere identica a prima della PR. Esito: **ok**. Spenta, si ha l'uscita stream-json di sempre, stdin di testo semplice e il system prompt nel file. `tests/test_unit_claude_cli.py:1079` lo verifica. Su una copia dell'albero staged ho provato a mandare sempre la riga JSON: quel test fallisce. Il testo scritto (`su_testo` None) non cambia.
3. `brains/claude_cli.py:774` (righe 774-778, V-3) e `brains/claude_cli.py:531` (righe 531-534, V-4) — cambiano solo commenti. Rischio esaminato: commenti che non corrispondono al codice. Esito: **ok**. Il nuovo tentativo a freddo è davvero condizionato a `not _e_risultato(...)`: un errore chiuso con una riga `result` (login, limite) non viene riprovato. Le due misure sono attribuite a due prove distinte.

**V-2 (sonde d'iniezione)**: lo script del coordinatore esiste (`/tmp/claude-0/s/587668410355/scratchpad/sonde_iniezione.py`) e corrisponde alla descrizione: 3 iniezioni dentro un risultato di `read_file`, un blocco finto `</sistema_gas_0000>` con codice sbagliato, disposizione nuova e vecchia. L'esito di 12 su 12 resistite lo riporta il coordinatore: io non l'ho riprodotto.

**Rischi esclusi esplicitamente**
- Non ho rilanciato le sonde sulla CLI vera di Claude Code: costano chiamate all'abbonamento e l'esito è probabilistico. Il risultato di 12 su 12 resta un'affermazione del coordinatore, verificabile con lo script.
- Non ho controllato un caso marginale: un processo pronto lasciato da un client precedente quando un client successivo ha `GAS_CLAUDE_PRONTO=0`. Non viene usato (`_prendi_pronto` esce prima) e si butta alla scadenza o all'uscita del programma. Non è un problema di correttezza.

La riga #1076-L è in coda a `/home/user/Gas/.claude/agents/memoria_revisore.md`. Come chiesto dal coordinatore, non l'ho committata.

Review #1077-L (quinto giro, ripiego se la CLI rifiuta `--input-format`):

## VERDETTO: APPROVATO

Quinto giro (#1077-L) sul diff staged di `claude/voce-latenza-pronto`: 2 file, +116/−5, sha256 `d7f3085e…`. Il giro corregge la V-1 del bot sul secondo head della #545. `tests/test_unit_claude_cli.py` dà 107 passed.

**Elementi del diff esaminati**

1. `brains/claude_cli.py:313` (righe 313-325): `_RIFIUTO_INGRESSO` e `_ingresso_rifiutato`. Il rifiuto si riconosce solo con codice d'uscita diverso da zero e solo dallo stderr della CLI.
   - **Rischio esaminato:** falsi positivi o una regex esponenziale (ReDoS).
   - **Esito: ok.** Le regex sono lineari: classi semplici, `[^\n]{0,80}?` limitato, nessun quantificatore annidato. Lo stderr lo scrive la CLI, non il contenuto del modello, che esce su stdout.
   - **Test:** casi positivi e negativi parametrizzati e una prova di tempo lineare in `tests/test_unit_claude_cli.py:1159` e `tests/test_unit_claude_cli.py:1164`.
2. `brains/claude_cli.py:805` (righe 805-824): un solo ciclo per i ripieghi di `--effort` e di `--input-format`.
   - **Rischio esaminato:** un ciclo che non finisce o che riprova la stessa opzione.
   - **Esito: ok.** Ogni ripiego toglie la sua opzione dal comando seguente: `_effort_non_supportato` per l'effort, `ingresso_voce = False` per l'ingresso. Così la stessa condizione non può ripresentarsi e si fanno al massimo 2 nuovi tentativi.
   - **Ripiego dell'ingresso:** riscrive il file di sistema con il system prompt di Gas (`_sistema` con `ingresso_voce` falso), rimette lo stdin di testo senza il blocco e spegne il pronto, quindi `_prepara_pronto` non avvia nulla.
   - **Mutanti uccisi su una copia dell'albero staged:** con `ingresso_voce` non spento falliscono 2 test; con un solo giro di ripiego fallisce il ripiego doppio.
3. `brains/claude_cli.py:737`: i client nuovi nascono con `ingresso_voce` falso dopo il rifiuto, tramite il flag di classe.
   - **Rischio esaminato:** un flag che sopravvive tra i test o resta acceso per sempre.
   - **Esito: ok.** I test lo rimettono a posto con `monkeypatch.setattr` (`tests/test_unit_claude_cli.py:1117`). In produzione resta acceso fino al riavvio di Gas, come l'effort: dopo un aggiornamento di Claude Code serve riavviare il servizio voce.
   - **Invarianti intatte:** stesso modello, nessuno strumento di Claude, nessun modello minore. Il codice è riusato nel nuovo tentativo come nel ripiego dell'effort, ma il processo rifiutato non ha letto l'ingresso.

**Rischi esclusi esplicitamente**
- Non ho verificato il testo esatto con cui una CLI vecchia rifiuta `--input-format`: non ho in questo ambiente una versione vecchia di Claude Code, quindi le regex sono provate solo su stringhe scritte nei test.
- `stima_minima` resta calcolata sull'ingresso stream-json di prima: riguarda solo la stima, non la correttezza.
- Le sonde d'iniezione in `reports/` sono fuori da questo diff e non le ho riviste.

La riga #1077-L è in coda a `/home/user/Gas/.claude/agents/memoria_revisore.md`. Come chiesto dal coordinatore, non l'ho committata.

Review #1081-L (sesto giro, V-5 della verifica esterna):

## VERDETTO: APPROVATO

Sesto giro (#1081-L). Diff staged: 2 file, +8/−3, sha256 `037c6498…`. `tests/test_unit_claude_cli.py` dà 107 passed.

1. `tests/test_unit_claude_cli.py:976` (righe 976-980): il test ora usa una cartella temporanea sua (`tmp_path/tmp`, impostata con `monkeypatch` su `tempfile.tempdir`) al posto della `/tmp` di sistema. Così un residuo lasciato da un altro processo non lo fa più fallire. Ho controllato che il test controlli ancora qualcosa: `mkdtemp` in `_prepara_pronto` usa quella stessa cartella. Su una copia dell'albero staged ho tolto la pulizia della cartella del processo pronto, e il test fallisce. Esito: **ok**.
2. `tests/test_unit_claude_cli.py:990`: il controllo dei residui guarda solo `temporanea`. Rischio esaminato: un test che passa sempre. Esito: **ok**, per la prova del punto 1. `monkeypatch` rimette a posto `tempfile.tempdir` a fine test.
3. `reports/stato_progetto.md`: cambia solo il testo delle riserve aperte della #545. È fuori dal perimetro di review e non lo cito per il gate.

**Rischio escluso**: non ho confrontato parola per parola le riserve del bot e della verifica esterna copiate in `stato_progetto.md` con i loro commenti sulla PR, perché non ho letto i commenti via API.

La riga #1081-L è in coda a `/home/user/Gas/.claude/agents/memoria_revisore.md`, senza commit come chiesto dal coordinatore.

Review #1084-L (settimo giro, merge di origin/main con la #546):

## VERDETTO: APPROVATO

Settimo giro (#1084-L): il merge staged di origin/main (`5af76b4d`, la #546) in `claude/voce-latenza-pronto` (`1bd3b82f`) è fatto correttamente. Diff: 5 file, +195/−2, sha256 `efe88012…`. La copia di lavoro è uguale all'indice e non ci sono marcatori di conflitto.

1. `clients/voice/ascolto.py:1` — ho confrontato i blob: il file è identico a quello di MERGE_HEAD, quindi il merge non lo ha toccato a mano. Esito: **ok**.
2. `tests/test_unit_voce_ascolto.py:1` — anche questo è identico a MERGE_HEAD. Nel cloud dà 21 failed e 417 passed. Ho lanciato lo stesso test su un archivio pulito di origin/main e ho ottenuto gli stessi 21 fallimenti (`test_dotenv_usa_il_caricatore_di_gas`, `test_installa_legge_il_env_come_gas[…]`, ecc.). Quindi dipendono dall'ambiente cloud, non dal merge. Esito: **ok**.
3. Contesto: `brains/claude_cli.py:1` e `tests/test_unit_claude_cli.py:1` sono identici a HEAD, cioè invariati rispetto al mio #1081-L. `tests/test_unit_claude_cli.py` dà 107 passed.
4. File di testo (memoria, bacheca, stato): tutte le righe aggiunte da tutti e due i lati sono nell'indice. Fanno eccezione le 2 righe «#546 aperta» di `stato_progetto.md`, sostituite a ragione da «mergiata il 22-12, 5af76b4d». Le riserve R-1074L-n e le riserve del bot su 6ba93d32 sono state mantenute, e la voce «Latenza voce» è in «Da fare sul Mac». Esito: **ok**.

**Rischio escluso**: non ho capito perché quei 21 test dell'ascolto falliscono nel cloud. È un problema preesistente, presente anche su main, e qui il file è identico a main. Va verificato sul Mac o in CI.

La riga #1084-L è in coda a `/home/user/Gas/.claude/agents/memoria_revisore.md`, senza commit come chiesto dal coordinatore.

---

## §5 DELTA TEST DEL MOTORE

- `tests/test_unit_claude_cli.py`: da 77 a 107 passed (30 nuovi).
- `python tests/test_unit_kernel.py`: 1445 PASS, 0 FAIL, invariato.
- Suite della voce (server, tts, prova_voci, tempi): 486 passed. Tutte le suite voce più dotenv e claude_cli fanno 802 passed, conteggio della verifica esterna (V-6).

---

## §6 STATO CI

Da leggere sulla PR dopo il push (unit-suite, handoff-check, verifica-bot).

---

## §7 RISERVE APERTE

- Verifica esterna su 4f7ec7d (https://github.com/Gasss23/Gas/pull/545#issuecomment-7951656043, APPROVATO CON RISERVE):
  - V-1 ALTA PREESISTENTE: c'era già su main, non introdotta da questa PR; va corretta in una fetta di sicurezza a parte, dettaglio fuori dal repo. Per CLAUDE.md §10 il merge di questa PR lo decide l'operatore;
  - V-2 e V-3 BASSE: chiuse in 90dae9e e ba7a610;
  - V-4 BASSA: aperta, nello stato;
  - V-5 BASSA: corretta in questo giro (#1081-L);
  - V-6 COSMETICA: corretta al §5.

- Bot su 46cb485a (verifica-bot success, APPROVATO CON RISERVE): V-1 BASSA, V-2 BASSA e V-3 COSMETICA, registrate in `reports/stato_progetto.md` (riga della #545) e non corrette qui, secondo la regola del merge autonomo esteso (CLAUDE.md §10).

- Bot su 7b96a821 (verifica-bot success, APPROVATO CON RISERVE): V-1 BASSA (nessun ripiego se la CLI rifiuta `--input-format`), corretta in ba7a610; V-2 BASSA (sonde non riproducibili), ora in `reports/sonde_iniezione_voce.py` e `.md`; V-3 COSMETICA (descrizione della PR indietro), aggiornata.

- Bot su 4f7ec7d3 (verifica-bot success, APPROVATO CON RISERVE): V-1 BASSA (`GAS_CLAUDE_PRONTO=0` spegneva solo il pre-avvio), V-3 BASSA (commento della riprova), V-4 COSMETICA (misure), tutte corrette in 90dae9e; V-2 BASSA (nessuna prova avversaria): sonde d'iniezione vere sul modello, 12/12 resistite in tutte e due le disposizioni.

- Nessuna riserva del revisore aperta: R-1071L-1, R-1071L-2 e R-1072L-1 sono chiuse nel ramo.
- Limite dichiarato: il comportamento della CLI vera sul Mac (sospensione, login rinnovato mentre il processo aspetta fino a 600 s) è provato solo nel cloud. Rete di sicurezza: un tentativo a freddo e `GAS_CLAUDE_PRONTO=0`.

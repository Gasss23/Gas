# HANDOFF — Dossier di fine sessione

**Sessione:** 2026-11-30 — Bot di verifica: la macchina dei merge delle richieste (esecutore F5) entra in MACCHINA_BOT, PR #428 (V-1 MEDIA della verifica esterna #419; sotto-chat di M1, lavoro «fantasma»: niente merge)

---

## §0 DECISIONI UMANE RICHIESTE

1. Merge della PR #428 (https://github.com/Gasss23/Gas/pull/428): l'operatore ha detto «mergia» (via M1, 30/11); il merge lo fa M1 appena la PR è verde (macchina del bot: check `verifica-bot` neutral). Dentro ci sono i merge di main con le PR #415–#418 e con la #422.
2. Da decidere (operatore): restano fuori da `MACCHINA_BOT` il cancello delle firme `modules/gate/gate.py` (i suoi test sono dentro), `modules/telegram/bot.py` (chi può far scrivere un MERGIA) e `modules/voice/server.py` (rifiuto del merge al microfono del Mac): R-912MB-2.

---

## §1 SCOPE & ESITO FETTE

- **C — macchina dei merge delle richieste in MACCHINA_BOT**: `FATTA` — 952ae04d, 55ee620d; revisore #909-MB BOCCIATO → #910-MB APPROVATO CON RISERVE → #911-MB APPROVATO.
- **Merge di origin/main (#415–#418) nel ramo**: `FATTA` — 55eed3ec; revisore #912-MB APPROVATO CON RISERVE.
- **Secondo merge di origin/main (#422, voce) nel ramo**: `FATTA` — 0af3530c; revisore #913-MB APPROVATO.

---

## §2 GIT DIFF --STAT (sessione)

```
 .claude/agents/memoria_revisore.md |  10 +++++++
 reports/diff_sessione.md           |  20 +++++---------
 reports/handoff.md                 | n/d
 reports/stato_progetto.md          |   2 ++
 reports/ultimo_report.md           |  36 ++++++++----------------
 scripts/bot_esito.py               |  14 ++++++++++
 tests/test_unit_verifica_bot.py    |  59 +++++++++++++++++++++++++++++++++++++++
```

NB: regola «n/d» — il conteggio di `reports/handoff.md` non è misurabile mentre lo si scrive; tolta la riga di totale. La base è ora origin/main 5c7d741c (dopo il secondo merge): il diff mostra solo il lavoro del ramo.

## §3 GIT LOG --ONELINE (sessione)

```
0af3530c Merge di origin/main (PR #422, voce) nella #428
5a07517f docs(fine-task): report e handoff — #428 dopo il merge di main (review #912-MB)
55eed3ec Merge di origin/main (PR #415–#418) nella #428
160510f1 docs(fine-task): report e handoff — macchina dei merge delle richieste in MACCHINA_BOT (PR #428)
55ee620d test(bot): la guardia sugli import della macchina dei merge vede ogni file del repo
982e962e chore(revisore): memoria review #911 — APPROVATO
952ae04d fix(bot): la macchina dei merge delle richieste entra in MACCHINA_BOT (V-1 ve #419)
c71f736b chore(revisore): memoria review #910 — APPROVATO CON RISERVE
e306d59c chore(revisore): memoria review #909 — BOCCIATO
```

NB: il commit di fine-task che contiene questo file non compare in questo log, per costruzione.

## §4 VERDETTO DEL REVISORE (per commit motore)

### Commit 952ae04d — review #909-MB (primo giro sul diff staged precedente, verdetto integrale)

## VERDETTO: BOCCIATO

Review #909-MB del diff staged nel worktree /tmp/claude-0/-home-user-Gas/9f559db5-e5db-51c1-9c6f-7316f8e7adce/scratchpad/wt-macchina (ramo claude/bot-macchina-merge, impronta del diff staged c01762e6b3843e97…, ricalcolata prima e dopo la review e rimasta uguale). Ho letto CLAUDE.md, reports/stato_progetto.md (le parti che servivano) e la mia memoria.

**Motivo bloccante (MEDIA, stessa classe della V-1 della #419, quindi la V-1 non è chiusa)**

Il processo che decide i merge, `python -m modules.sviluppo.esecutore merge`, non carica solo esecutore.py ed esiti.py. Carica anche `modules/__init__.py`, `modules/sviluppo/__init__.py` e `modules/sviluppo/richieste.py`: l'ho verificato leggendo sys.modules dopo l'import, sul codice di origin/claude/mani-voce-presa.

L'ho anche dimostrato con un caso concreto:
- In una copia di quel ramo ho aggiunto in fondo a richieste.py una funzione che sostituisce `print` (codice eseguito all'import).
- Ho lanciato l'esecutore senza nessuna configurazione. Ha stampato `{"da_mergiare": [{"richiesta": 1, "pr": 999, "sha": "fff…"}]}`.
- Senza la modifica, lo stesso comando stampa `da_mergiare: []` con il motivo «GAS_RICHIESTE_REPO non configurato».

Il prompt dell'esecutore dice di mergiare ogni voce di `da_mergiare` (passo 1). Quindi una PR che tocca solo richieste.py prende oggi `success` dal bot e può finire nel merge autonomo: è esattamente lo scenario della V-1.

C'è anche un secondo legame: `rispondi_merge` scrive il COMANDO MERGIA con `_http` e `_token` presi da richieste.py (modules/sviluppo/cassetta.py:43). Il motivo dato per l'esclusione, «crea solo le richieste», è quindi falso, e il diff lo fissa in un test.

**Citazioni**
- `scripts/bot_esito.py:80` — aggiunge il prompt fisso dell'esecutore a MACCHINA_BOT. Rischio esaminato: voce non trovata per maiuscole o rinomina. ok: tocca_macchina_bot confronta con casefold e conta anche il vecchio nome che smista raccoglie da `previous_filename`. Mutante senza questa voce: 3 test rossi.
- `scripts/bot_esito.py:81` — aggiunge esecutore.py, esiti.py e cassetta.py (righe 81-83). Rischio: insieme incompleto rispetto a ciò che gira nel processo che decide. **blocco**: mancano richieste.py, modules/sviluppo/__init__.py e modules/__init__.py (dimostrato sopra).
- `tests/test_unit_verifica_bot.py:877` — mette `modules/sviluppo/richieste.py` e `tests/test_unit_richieste.py` tra i casi «non macchina», con il commento «crea solo le richieste». **blocco**: il test fissa come corretto un buco dimostrato.
- `tests/test_unit_verifica_bot.py:884` — `test_rename_dalla_macchina_dei_merge`. Rischio: il test non prova davvero la rinomina. riserva (BASSA): chiama direttamente tocca_macchina_bot con una lista che contiene già il path, quindi è un doppione dei casi «sì». Va scritto come `test_smista_rename_dalla_macchina_bot` (tests/test_unit_verifica_bot.py:983), con `_gh_finto(tmp_path, SHA, ".claude/altro.md<-.claude/esecutore_richieste.md\n")` e `_run("smista", env)`.
- `tests/test_unit_verifica_bot.py:889` — un APPROVATO su una PR che tocca solo il prompt diventa OPERATORE, cioè neutral. ok. Ho controllato anche gli effetti collaterali:
  - `controlli_pr` dell'esecutore accetta già neutral, quindi i merge F5 col «mergia N» dell'operatore non si rompono.
  - `gasmerge --auto` vuole success, quindi si ferma: è il comportamento voluto.
- Contesto: `modules/sviluppo/__init__.py:3` importa richieste all'import del pacchetto. È il motivo per cui richieste.py gira dentro l'esecutore.

**Correzione richiesta (circa 6 righe)**
1. Aggiungere a MACCHINA_BOT `modules/sviluppo/richieste.py`, `modules/sviluppo/__init__.py`, `modules/__init__.py` (vuoto, quasi mai toccato) e `tests/test_unit_richieste.py`. In alternativa il prefisso `modules/sviluppo/` più `modules/__init__.py`, che copre anche i file futuri importati dall'esecutore: l'effetto pratico è quasi lo stesso, visto che cassetta, esiti ed esecutore ci sono già.
2. Spostare quei casi dalla lista «non macchina» alla lista «macchina» nei test.
3. Facoltativo ma consigliato: un test che importa l'esecutore in un processo separato e pretende che ogni `modules.*` caricato cada in MACCHINA_BOT, saltando se esecutore.py non c'è ancora su main. Così il prossimo file di supporto non resta fuori di nuovo.

**Valutati e condivisi (nessun blocco)**
- gas.py, modules/telegram/bot.py e modules/gate/gate.py restano fuori. Metterli dentro porterebbe all'operatore quasi ogni PR del motore. Limite da dichiarare: il lato che scrive il COMANDO MERGIA dipende comunque da bot.py, che accetta solo TELEGRAM_ALLOWED_IDS, quindi quel confine resta parziale.
- tests/test_unit_gate.py dentro e modules/gate/gate.py fuori è un'incoerenza che c'era già: è una decisione dell'operatore, da registrare.
- `.claude/esecutore_richieste.md` entra nel perimetro di review con la PR di mani-voce-presa (commit aa4700aa), non con questo diff: corretto, perché il file non è ancora su main.
- Nessun'altra copia dell'elenco della macchina del bot negli script, nei workflow o negli hook.

**Prove**
- tests/test_unit_verifica_bot.py: 645 passed sul worktree, con working tree uguale all'indice.
- Mutante (tolta la voce del prompt): 3 test rossi, quindi i test nuovi intercettano la regressione.
- Il cambio vale solo dopo il merge: smista gira con lo script di main (pull_request_target). La PR stessa tocca scripts/, quindi prende già neutral.

**Rischi esclusi (non verificati)**
- Comportamento reale del workflow verifica-bot su GitHub: non riproducibile qui, solo test con gh finto.
- La sessione programmata dell'esecutore parte da main? Ho dato per buono di sì: la configurazione sta fuori dal repo.
- I file in reports/ letti dall'esecutore (bacheca, piano) come canale per manipolarlo non li ho valutati: non sono codice che decide e passano dal bot con la verifica dell'LLM.

**Memoria**
- Riga contatore `#909-MB — 2026-11-30 — BOCCIATO — …` e una lezione nuova: un elenco di file «che decidono» va chiuso su tutto ciò che il processo che decide importa, prova con sys.modules e con il caso modificato.
- Salvate con un commit e306d59c nel worktree, fatto da scripts/commit_memoria_revisore.sh con CLAUDE_PROJECT_DIR puntato al worktree. Solo il file della memoria; l'indice è rimasto intatto (impronta ancora c01762e6…).
- Numero 909 scelto come primo libero su tutti i rami (il più alto era #908-VI); suffisso -MB per non scontrarsi con le altre chat.

**Note per te**
- Il gate dei commit (hook) ha bloccato un mio comando che conteneva solo la parola «commit»: il checkout principale /home/user/Gas ha in staging un altro diff di scripts/bot_esito.py e tests/test_unit_verifica_bot.py (+16/−6), diverso da questo e senza marcatore. Non l'ho toccato: controlla che non sia lavoro rimasto a metà.
- Nel worktree ci sono anche reports/ modificati e non in staging: li ho lasciati come stavano.

File rilevanti:
- /tmp/claude-0/-home-user-Gas/9f559db5-e5db-51c1-9c6f-7316f8e7adce/scratchpad/wt-macchina/scripts/bot_esito.py
- /tmp/claude-0/-home-user-Gas/9f559db5-e5db-51c1-9c6f-7316f8e7adce/scratchpad/wt-macchina/tests/test_unit_verifica_bot.py
- /tmp/claude-0/-home-user-Gas/9f559db5-e5db-51c1-9c6f-7316f8e7adce/scratchpad/wt-macchina/.claude/agents/memoria_revisore.md

### Commit 952ae04d — review #910-MB (secondo giro, sul diff committato; verdetto integrale)

## VERDETTO: APPROVATO CON RISERVE

Seconda review del diff staged nel worktree /tmp/claude-0/-home-user-Gas/9f559db5-e5db-51c1-9c6f-7316f8e7adce/scratchpad/wt-macchina (ramo claude/bot-macchina-merge, sha256 del diff staged a63035bd501085c3e6f75fae031a23e2e27b023f0c98c7370b8055c74c2bb355, verificato prima e dopo la review). Il blocco della #909-MB è chiuso. Restano due note BASSE e una COSMETICA, nessuna bloccante.

Prima della review ho riletto CLAUDE.md, reports/stato_progetto.md e la mia memoria (letture della #909-MB, stessa sessione).

### Il blocco della #909-MB è chiuso
- `python -m modules.sviluppo.esecutore merge` carica cinque file: modules/__init__.py, modules/sviluppo/__init__.py, richieste.py, esiti.py, esecutore.py. Ora sono tutti coperti dalla macchina del bot.
- C'è un test che lo controlla. L'ho provato anche con i file presi da origin/claude/mani-voce-presa: 60 passed sui test della classe.

### Elementi esaminati
- `scripts/bot_esito.py:85` — prefisso `modules/sviluppo/`. Copre esecutore, esiti, cassetta, richieste, `__init__` e i file futuri della cartella.
  - Rischio esaminato: un nome vicino che non dovrebbe contare, come `modules/sviluppo_vecchio/…`.
  - Esito: ok. Il prefisso finisce con «/», il confronto ignora le maiuscole e un caso di test lo blocca. Mutante con i soli tre file al posto del prefisso: 4 test rossi.
- `scripts/bot_esito.py:84` — `modules/__init__.py`, che gira in ogni import di `modules.*`.
  - Esito: ok. Mutante senza questa voce: 2 test rossi.
  - Costo pratico quasi nullo: il file è vuoto e non si tocca mai.
- `tests/test_unit_verifica_bot.py:888` — controlla che ogni modulo `modules*` caricato in un processo a parte (importando esecutore se c'è, cassetta ed esiti) cada nella macchina del bot.
  - Rischi esaminati: test che non intercetta il problema, percorsi relativi, cartella del repo raggiunta da un collegamento simbolico.
  - Esito: riserva (R-910MB-1). Il test funziona anche lanciato da un'altra cartella e dal collegamento simbolico. Però il filtro è il problema stesso in piccolo: vedi R-910MB-1 sotto.
- `tests/test_unit_verifica_bot.py:1006` — la rinomina ora passa da `_gh_finto` e `smista`, cioè dal codice che raccoglie davvero `previous_filename`.
  - Esito: ok. Il doppione è tolto. Mutante senza il prompt dell'esecutore: 4 test rossi, compreso questo.
- `tests/test_unit_verifica_bot.py:882` — casi «no» per gate.py, bot.py e gas.py.
  - Esito: riserva (R-910MB-3, solo sul commento).
- Contesto: `modules/sviluppo/cassetta.py:43` importa `_http` e `_token` da richieste.py. Ora è coperto dal prefisso.

### Riserve
- **R-910MB-1 BASSA** — il test di `tests/test_unit_verifica_bot.py:899` guarda solo i moduli `modules*`. Ho aggiunto `import brains.model_ids` a esecutore.py in una copia: il test resta verde.
  - Da fare: controllare ogni modulo il cui file sta dentro il repo, fuori dal venv e da site-packages. Così una dipendenza nuova fuori da `modules/` forza una decisione invece di passare in silenzio.
  - Oggi nessuno dei tre file importa qualcosa fuori da `modules/`.
- **R-910MB-2 BASSA, limite da dichiarare** — gli import fatti dentro le funzioni non si vedono, per esempio `from modules.telegram import bot` dentro cassetta.
  - Il processo Telegram che esegue `rispondi_merge` dipende comunque da tutto il motore.
  - Va scritto nel report come limite, insieme alla decisione dell'operatore su gate.py e bot.py.
- **R-910MB-3 COSMETICA** — il commento a `tests/test_unit_verifica_bot.py:882` dice «decisione dell'operatore (oggi fuori)», ma la decisione non è ancora stata presa. Scrivere «da decidere dall'operatore».
- Nota minore: `subprocess.run` senza timeout a `tests/test_unit_verifica_bot.py:900`. È coerente con le altre chiamate del file, quindi non è una riserva.

### Coerenza col progetto
- Il diff aggiunge solo voci all'elenco, non toglie niente: nessuna guardia viene indebolita.
- Il cambio vale dopo il merge, perché lo smistamento usa lo script di main. Questa PR tocca `scripts/`, quindi il bot darà neutral e il merge lo decide l'operatore.
- Effetto dichiarato: d'ora in poi ogni PR della chat mani-voce che tocca `modules/sviluppo/` avrà verifica-bot neutral.
  - `controlli_pr` dell'esecutore accetta neutral: i merge chiesti dall'operatore con «mergia N» non si rompono.
  - `gasmerge --auto` vuole success, quindi si ferma: è il comportamento voluto.
- Nessun altro file del repo contiene una copia dell'elenco da tenere allineata: lo usano solo il workflow verifica-bot.yml e il file di test.

### Prove
- `tests/test_unit_verifica_bot.py`: 651 passed nel worktree, con file su disco uguali all'indice.
- Mutanti: 3 eseguiti, 3 bloccati dai test.
- Con i file di mani-voce-presa: 60 passed.

### Cosa NON ho verificato
- Il comportamento reale di verifica-bot su GitHub: qui si prova solo col `gh` finto.
- La suite completa del motore: ho lanciato solo il file dei test del bot, l'unico toccato.
- Che la sessione programmata dell'esecutore parta da main: la sua configurazione sta fuori dal repo.

### Memoria
- Aggiunta in `.claude/agents/memoria_revisore.md` la riga `#910-MB — 2026-11-30 — APPROVATO CON RISERVE — …` e una lezione nuova: una guardia sugli import va provata anche con un import fuori dal filtro che usa per scegliere i moduli.
- Salvata con `scripts/commit_memoria_revisore.sh` (con `CLAUDE_PROJECT_DIR` puntato al worktree) nel commit c71f736b, che contiene solo quel file. L'indice è intatto: l'impronta è ancora a63035bd…
- Ora puoi generare il marcatore con `bash scripts/segna_review_ok.sh` dal worktree e committare. Le riserve vanno scritte in stato_progetto.md.

File rilevanti:
- /tmp/claude-0/-home-user-Gas/9f559db5-e5db-51c1-9c6f-7316f8e7adce/scratchpad/wt-macchina/scripts/bot_esito.py
- /tmp/claude-0/-home-user-Gas/9f559db5-e5db-51c1-9c6f-7316f8e7adce/scratchpad/wt-macchina/tests/test_unit_verifica_bot.py
- /tmp/claude-0/-home-user-Gas/9f559db5-e5db-51c1-9c6f-7316f8e7adce/scratchpad/wt-macchina/.claude/agents/memoria_revisore.md

### Commit 55ee620d — review #911-MB (verdetto integrale)

## VERDETTO: APPROVATO

Terzo giro sul diff staged nel worktree /tmp/claude-0/-home-user-Gas/9f559db5-e5db-51c1-9c6f-7316f8e7adce/scratchpad/wt-macchina (PR #428, dopo il commit 952ae04d). Il diff tocca solo tests/test_unit_verifica_bot.py; sha256 c2e60f9584b1bd44f1c2184172a1ef40b92f89c685b2f424ad5e490997186ff7, identico prima e dopo la review. Le tre riserve della #910-MB sono chiuse e non ne trovo di nuove. Letture obbligatorie (CLAUDE.md, stato_progetto, memoria) fatte in questa stessa sessione, nella #909-MB.

**Elementi esaminati**
- `tests/test_unit_verifica_bot.py:904` — la guardia ora prende ogni file del repo caricato nel processo che decide il merge, non più solo i moduli sotto modules/.
  - Rischio: il test non diventa rosso con un import fuori da modules/.
  - Esito: ok. Ho aggiunto `import brains.model_ids` in due copie:
    - in esiti.py di main: rosso, con `AssertionError: ['brains/__init__.py', 'brains/model_ids.py']`;
    - in esecutore.py di origin/claude/mani-voce-presa: rosso, stesso messaggio.
  - Con i file di mani-voce-presa senza modifiche: 60 passed.
  - Nel processo figlio tutti i file caricati hanno percorso assoluto: 148 moduli, 42 senza file, nessuno relativo.
- `tests/test_unit_verifica_bot.py:910` — esclude venv, .venv, site-packages e dist-packages.
  - Rischio: un falso verde se il filtro è troppo largo.
  - Esito: ok. Se il repo sta dentro una cartella chiamata «venv» il test dà rosso, non verde (provato): gli assert di controllo su esiti.py e modules/__init__.py lo tengono chiuso.
  - Nota facoltativa, non è una riserva: filtrare sulle parti del percorso relativo al repo (`p.relative_to(radice).parts`) eviterebbe quel falso rosso. È un caso improbabile: sul Mac il repo sta in ~/Gas, in CI dentro la cartella di lavoro del runner.
- `tests/test_unit_verifica_bot.py:892` — R-910MB-2 dichiarata nel docstring: gli import dentro le funzioni non si vedono. ok. Va scritta anche nei report, come hai già previsto.
- `tests/test_unit_verifica_bot.py:882` — R-910MB-3: ora il commento dice «da decidere dall'operatore (oggi fuori)». ok.
- Contesto: `scripts/bot_esito.py:85` (il prefisso `modules/sviluppo/`, già a HEAD con 952ae04d) non cambia. Il diff non indebolisce nessuna guardia: tocca solo il test.

**Prove**
- tests/test_unit_verifica_bot.py: 651 passed lanciato dal worktree.
- Il test della guardia: passed anche lanciato da /tmp.
- 3 casi provati: 2 mutanti uccisi, il falso rosso dentro una cartella «venv» confermato.

**Cosa non ho verificato**
- La suite completa del motore: il diff tocca solo questo file di test.
- La CI su GitHub della PR #428: non è ancora girata su questo diff.

**Memoria**
- Aggiunte in `.claude/agents/memoria_revisore.md` la riga `#911-MB — 2026-11-30 — APPROVATO — …` e una lezione (un filtro su `Path.parts` guarda anche le cartelle sopra il repo: va tenuto un assert sui file noti).
- Salvata con scripts/commit_memoria_revisore.sh, con CLAUDE_PROJECT_DIR puntato al worktree: commit 982e962e, solo quel file. L'indice è intatto.
- Puoi rigenerare il marcatore (`bash scripts/segna_review_ok.sh` dal worktree) e committare.

File:
- /tmp/claude-0/-home-user-Gas/9f559db5-e5db-51c1-9c6f-7316f8e7adce/scratchpad/wt-macchina/tests/test_unit_verifica_bot.py
- /tmp/claude-0/-home-user-Gas/9f559db5-e5db-51c1-9c6f-7316f8e7adce/scratchpad/wt-macchina/.claude/agents/memoria_revisore.md

### Commit 55eed3ec (merge di origin/main) — review #912-MB (verdetto integrale)

## VERDETTO: APPROVATO CON RISERVE

Review #912-MB. Riguarda il merge in corso di origin/main 1e5aace5 (PR #415–#418) nel ramo `claude/bot-macchina-merge` (HEAD 160510f1, PR #428). Ho esaminato il diff staged con sha 7fb23010…, che coincide con quello dichiarato.

Letture obbligatorie fatte: CLAUDE.md (sez. 1, 5, 8, 10), `reports/stato_progetto.md` (sezioni toccate) e la memoria del revisore (lezioni sui merge #180–#183, #444/#478, #747, #909–#911).

**Il merge è fedele (controlli meccanici)**
- `git ls-files -u`: vuoto. `git diff --cached --check`: pulito. Nessun marcatore di conflitto in tutti i 19 file che differiscono fra i due lati. Nell'unione di `reports/stato_progetto.md` non ci sono caratteri invisibili (Cf 0).
- Contenuto dei file in staging, confrontato file per file con i due lati:
  - 12 file sono identici a MERGE_HEAD: gas.py, modules/sviluppo/{cassetta,esecutore,esiti}.py, modules/telegram/bot.py, modules/voice/server.py, ci.yml, .gitignore, .claude/esecutore_richieste.md, reports/mani_voce_piano.md, tests/test_unit_{cassetta,esecutore}.py.
  - 5 file sono identici a HEAD: scripts/bot_esito.py b1c7ae3c, tests/test_unit_verifica_bot.py 8004c519 e i 3 report.
  - Il confronto con MERGE_HEAD tocca solo i 7 file del ramo.
- Memoria del revisore: è un'unione vera.
  - Rispetto a HEAD ha +21 righe, rispetto a MERGE_HEAD +6.
  - Nessuna riga di HEAD o di main manca, e la base è un prefisso del file unito.
  - Ci sono 3 righe doppie, già presenti in base, HEAD e main.
- `reports/stato_progetto.md` = MERGE_HEAD più la riga del ramo (riga 19) più la riga delle riserve portate (riga 20).

**Citazioni**
- `scripts/bot_esito.py:85`: il prefisso `modules/sviluppo/` in MACCHINA_BOT. Rischio esaminato: un file arrivato da main resta fuori dall'elenco. Con l'esecutore vero su main, l'import di esecutore, cassetta ed esiti carica esattamente i due `__init__`, cassetta, esecutore, esiti e richieste, e tutti danno `tocca_macchina_bot` True. Ho provato un mutante (prefisso ristretto al solo `esecutore.py`): 6 test rossi, compresa la guardia. Esito: ok.
- `tests/test_unit_verifica_bot.py:888`: la guardia di chiusura degli import. Prima del merge girava sui file di un altro ramo; ora che esecutore.py esiste su main la stessa guardia gira sui file veri ed è verde (651 passed). Esito: ok.
- `scripts/bot_esito.py:79`: il criterio dell'elenco («un'approvazione sbagliata qui darebbe all'esecutore merge senza il sì dell'operatore»). Rischio esaminato: un anello della catena del merge che resta fuori. Il filtro del mittente prima di `rispondi_merge` (`modules/telegram/bot.py:1075`, `_comandi_dal_mittente`) e il rifiuto del merge al microfono del Mac (`modules/voice/server.py:1197`) rispondono a quel criterio ma restano fuori dall'elenco. Il test li fissa come «oggi fuori, decide l'operatore» (`tests/test_unit_verifica_bot.py:883`). Esito: riserva R-912MB-2.
- `reports/stato_progetto.md:20`: le riserve portate dai report di main. Rischio esaminato: riserve perse coi report di main scartati. Quelle portate sono giuste: ve #415 V-1 è ancora aperta (il vocale Telegram di un mittente ammesso arriva a `rispondi_merge`). Così anche ve #416 V-2 e le cosmetiche #896, #897 e #900. Le decisioni sui login e sull'attivazione stanno davvero nella riga 394 di main. Il porto però non è completo. Esito: riserva R-912MB-1.

**Test**
- In questo ambiente: 959 passed e 1 failed (`openai` assente), come dichiarato. Il fallimento è identico su main: gas.py e test_unit_cassetta.py sono gli stessi blob di MERGE_HEAD.
- Con `requirements.txt` installato in un venv di prova: **960 passed** (verifica_bot, esecutore, esiti, cassetta), più 99 passed fra richieste e telegram_voce.

**Riserve**
- **R-912MB-1 BASSA.** Il porto della regola 3 è incompleto. Mancano in stato:
  - Il §0 punto 5 dell'handoff di main: dopo i merge, riavvio del bot Telegram **e del server voce**, con il login dell'esecutore in `GAS_RICHIESTE_AUTORI`. Lo stato dice solo «GAS_RICHIESTE_AUTORI nel .env»; il piano §7 nomina solo il bot.
  - bot #415 V-2 e V-3, aperte per scelta.
  - La nota #891-MV: in un gruppo serve anche lo user id dell'operatore in TELEGRAM_ALLOWED_IDS.
  - Le cosmetiche #885, #887, #888–#890, #893, #894–#895 e ve #414 V-4.
  - Basta mezza riga nella riga 20 dello stato.
- **R-912MB-2 BASSA.** La decisione aperta in stato (riga 19) nomina solo `modules/gate/gate.py`. Ora che il codice è su main, deve nominare anche `modules/telegram/bot.py` (filtro di chi può far scrivere MERGIA) e `modules/voice/server.py` (rifiuto al microfono).
  - Indebolire quel filtro produce un MERGIA senza il sì dell'operatore. L'esecutore non può distinguerlo, perché tutti i COMANDO hanno il login di Gas.
  - Non è bloccante: la decisione era già rinviata all'operatore nelle review #909–#911. Lo sfruttamento richiede insieme un PR che passi il bot con APPROVATO pulito e l'accesso alla chat ammessa.

**Rischi esclusi**
- Non ho eseguito `tests/test_unit_voice_server.py`: in questo ambiente resta appeso alla raccolta (ucciso dopo circa 3 minuti). È lo stesso blob di main, coperto dalla CI di main.
- Comportamento sul Mac e su GitHub reale (riavvii, F5 non attivo): non verificabile da qui.
- Non ho valutato `reports/bacheca.md`, letta dall'esecutore all'avvio, come possibile ingresso: le notizie non sono regole per CLAUDE.md §3.

**Memoria del revisore**
- Ho aggiunto in coda a `/home/user/Gas/.claude/agents/memoria_revisore.md` la riga `#912-MB — 2026-11-30 — APPROVATO CON RISERVE — …` e 2 lezioni (anello autorizzativo fuori dal grafo degli import; porto di §0 e §7 punto per punto).
- La memoria è in staging. **Non** l'ho committata (niente commit parziale durante il merge): entra nel commit di merge.

**Nuovo sha256 del diff staged** (`scripts/hash_diff_staged.sh`): `ffbe9aafefe4d734d8f9af6e2f4a8359e5833dd43404e9183f7cb25fedbf6296`. `--check` resta pulito e `ls-files -u` vuoto.

Prima di committare: le due riserve vanno tracciate in `reports/stato_progetto.md`. Se correggi lo stato, l'hash cambia: va ricalcolato prima di `segna_review_ok.sh`.

NB dell'agente: R-912MB-1 e R-912MB-2 tracciate in `reports/stato_progetto.md` prima del commit del merge; impronta ricalcolata (f7121d3f…) e marcatore rigenerato, come indicato.

### Commit 0af3530c (secondo merge di origin/main) — review #913-MB (verdetto integrale)

## VERDETTO: APPROVATO

Review #913-MB (approvato, nessuna riserva aperta). Riguarda il 2° merge in corso nella PR #428: origin/main 5c7d741c (PR #422, voce) nel ramo `claude/bot-macchina-merge` (HEAD 5a07517f). L'hash del diff staged prima della mia riga era f0ac8694…, come dichiarato.

**Il merge è fedele (controlli meccanici)**
- `git ls-files -u`: vuoto. `git diff --cached --check`: pulito. Nessun marcatore di conflitto e nessun carattere invisibile nello stato unito.
- Contenuto dei file in staging, confrontato file per file con i due lati:
  - Identici a MERGE_HEAD: i 7 file della #422 (clients/voice/ascolto.py, clients/voice/modelli/LEGGIMI.md, scripts/voce/{installa.sh, LEGGIMI.md, taratura_parola.py}, tests/test_unit_voce_ascolto.py) più reports/bacheca.md.
  - Identici a HEAD: scripts/bot_esito.py b1c7ae3c, tests/test_unit_verifica_bot.py 8004c519 e i 3 report.
  - Rispetto a MERGE_HEAD restano diversi solo i 7 file del ramo.
- Memoria del revisore: è un'unione vera. Rispetto all'indice non manca nessuna riga di HEAD né di main, e la base è un prefisso del file unito. Le 3 righe doppie sono già presenti in base, HEAD e main.
- `reports/stato_progetto.md` = MERGE_HEAD più le righe 19-20 del ramo. R-912MB-1 e R-912MB-2 risultano chiuse in 5a07517f. In coda alla riga 20 c'è il rimando alla #422.

**Citazioni**
- `scripts/bot_esito.py:68`: la voce `"scripts/"` di MACCHINA_BOT. Rischio esaminato: i file arrivati dalla #422 sotto `scripts/voce/` restano fuori dalla macchina del bot. Sono coperti, quindi le PR su quei file avranno `verifica-bot` neutral, come è successo alla #422. Esito: ok.
- `scripts/bot_esito.py:85`: il prefisso `modules/sviluppo/`, invariato. Rischio esaminato: la #422 aggiunge codice caricato dal processo dell'esecutore. Non succede: la #422 tocca solo clients/voice e scripts/voce. Esito: ok.
- `tests/test_unit_verifica_bot.py:888`: la guardia di chiusura degli import. Dopo il merge resta verde: l'esecutore non carica nessun file della #422. Esito: ok.
- `reports/stato_progetto.md:397` (contesto, riga «Voce, modello italiano» di main). Rischio esaminato: riserve perse coi report della #422 scartati. Ho controllato voce per voce il §0 e il §7 dell'handoff di main contro questa riga, e ci sono tutte:
  - N-893VI-1, N-893VI-2 e N-890VI-1;
  - il caso `hey_jarvis.onnx` rotto e il log della soglia 0.5;
  - il passo `bash scripts/voce/installa.sh` con la marca `GAS_ASCOLTO_SOGLIA_PER`;
  - «awk/grep di macOS da provare»;
  - R-894VI-1 (riavvio del bot Telegram e del server voce, `GAS_RICHIESTE_AUTORI`).

  Esito: ok.

**Test**
- In un venv di prova con `requirements.txt` installato: 1069 passed su verifica_bot + voce_ascolto. Sono i tuoi 1048 più i 21 che senza `openai` fallivano.

**Nota cosmetica (non è una riserva)**
- L'azione «riavvio del bot Telegram e del server voce dopo i merge» ora compare in due righe dello stato: la 20 (R-912MB-1) e la 397 (R-894VI-1). È ridondante ma coerente.

**Rischi esclusi**
- Non ho ripetuto la review del codice della #422: i blob sono identici a main, già revisionati in #888-VI…#893-VI.
- Non ho eseguito `tests/test_unit_voice_server.py`, che in questo ambiente resta appeso alla raccolta. Il file non è toccato da questo merge.
- Non verificabile da qui il comportamento sul Mac: awk e grep BSD, bash 3.2, il `.env` vero.

**Memoria del revisore**
- Ho aggiunto in coda a `/home/user/Gas/.claude/agents/memoria_revisore.md` la riga `#913-MB — 2026-11-30 — APPROVATO — …` (nessuna lezione nuova). È in staging e **non** l'ho committata: entra nel commit di merge.

**Nuovo sha256 del diff staged** (`scripts/hash_diff_staged.sh`): `8b286523c83be7ff13f8f24a1c76dbf5f9ec459e0d38210b70dab5e8ed641ecf`. `--check` resta pulito e `ls-files -u` vuoto.

## §5 DELTA TEST DEL MOTORE

- `tests/test_unit_verifica_bot.py`: 632 → 651 (952ae04d) → 651 (55ee620d, test riscritto). `python3 -m pytest -q tests/test_unit_verifica_bot.py` → `651 passed`. Nessun test esistente modificato.
- Secondo merge di main (0af3530c): verifica_bot + voce_ascolto 1048 passed e 21 failed in questo ambiente (tutti `openai` mancante, uguali su main); il revisore con `requirements.txt`: 1069 passed.
- Merge di main (55eed3ec): verifica_bot + esecutore + esiti + cassetta 959 passed e 1 failed in questo ambiente (`openai` mancante, fallisce uguale su main); il revisore con `requirements.txt` installato: 960 passed.
- Nessuna modifica a gas.py da questo ramo: suite del kernel non toccata.

## §6 STATO CI

- e306d59c, c71f736b: nessuna run su questi SHA (pushati insieme a 952ae04d).
- 952ae04d: run 46434348098 (CI) in_progress alla scrittura; run 46434385956 (verifica-bot) completed success (il workflow; il check `verifica-bot` dell'App va letto sulla PR) e run 46434385524 cancelled (rilancio sostituito).
- 982e962e, 55ee620d: run non ancora disponibile alla scrittura dell'handoff.
- 160510f1: unit-suite success, handoff-check success, verifica-bot neutral (bot APPROVATO CON RISERVE, V-1 BASSA: bacheca e piano letti dall'esecutore fuori da MACCHINA_BOT). Verifica esterna: APPROVATO CON RISERVE, nessuna ALTA/MEDIA (https://github.com/Gasss23/Gas/pull/428#issuecomment-7280916145).
- 55eed3ec (merge): nessuna run su questo SHA (pushato insieme a 5a07517f).
- 5a07517f: unit-suite success, handoff-check success, verifica-bot neutral (bot APPROVATO CON RISERVE, nessuna ALTA/MEDIA). Poi la #422 entrata su main ha rimesso in conflitto la PR.
- 0af3530c (secondo merge) e il commit di fine-task: run non ancora disponibile alla scrittura dell'handoff (`gh run list` non è disponibile qui; si legge con `gh api`).

## §7 RISERVE APERTE

- R-910MB-2 BASSA (limite dichiarato): il test sugli import non vede gli import dentro le funzioni; il processo Telegram che scrive il COMANDO MERGIA dipende comunque da tutto il motore (confine parziale).
- **R-912MB-2 BASSA** / da decidere (operatore): `modules/gate/gate.py` fuori da `MACCHINA_BOT` mentre `tests/test_unit_gate.py` è dentro; fuori anche `modules/telegram/bot.py` (`_comandi_dal_mittente`) e `modules/voice/server.py` (rifiuto al microfono), anelli che autorizzano il MERGIA.
- R-912MB-1 BASSA CHIUSA prima del commit del merge: riserve e decisioni dei report di main portate in `reports/stato_progetto.md`.
- Bot su 160510f1, V-1 BASSA: `reports/bacheca.md` e `reports/mani_voce_piano.md`, letti dall'esecutore, non sono in MACCHINA_BOT.
- Nota facoltativa #911-MB: il filtro dei percorsi guarda anche le cartelle sopra il repo (falso rosso se il repo sta in una cartella «venv»; nel verso sicuro).
- Effetto voluto dopo il merge: le PR su `modules/sviluppo/` avranno `verifica-bot` neutral (anche #417 e #419 se arrivano dopo).

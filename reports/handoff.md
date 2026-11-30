# HANDOFF — Dossier di fine sessione

**Sessione:** 2026-11-30 — Bot di verifica: la macchina dei merge delle richieste (esecutore F5) entra in MACCHINA_BOT, PR #428 (V-1 MEDIA della verifica esterna #419; sotto-chat di M1, lavoro «fantasma»: niente merge)

---

## §0 DECISIONI UMANE RICHIESTE

1. Merge della PR #428 (https://github.com/Gasss23/Gas/pull/428): tocca `scripts/bot_esito.py`, macchina del bot, quindi check `verifica-bot` neutral e merge all'operatore (CLAUDE.md §10). È indipendente dalle due PR sul classificatore (#429 e #424): righe diverse dello stesso file. Blocca la chiusura della V-1 della #419.
2. Da decidere (operatore): mettere in `MACCHINA_BOT` anche il cancello delle firme `modules/gate/gate.py` (i suoi test `tests/test_unit_gate.py` ci sono già) e il flusso delle firme (`modules/telegram/bot.py`, `gas.py`). Oggi restano fuori: porterebbero all'operatore quasi ogni PR del motore.

---

## §1 SCOPE & ESITO FETTE

- **C — macchina dei merge delle richieste in MACCHINA_BOT**: `FATTA` — 952ae04d, 55ee620d; revisore #909-MB BOCCIATO → #910-MB APPROVATO CON RISERVE → #911-MB APPROVATO.
- **A — via stretta del classificatore**: `DEFERITA — PR #429, altro ramo`.
- **B — alternativa «gravità dall'etichetta»**: `DEFERITA — PR #424, altro ramo`.

---

## §2 GIT DIFF --STAT (sessione)

```
 .claude/agents/memoria_revisore.md |  6 ++++++
 reports/diff_sessione.md           | 19 +++++++------------
 reports/handoff.md                 | n/d
 reports/stato_progetto.md          |  1 +
 reports/ultimo_report.md           | 22 ++++++++--------------
 scripts/bot_esito.py               | 14 ++++++++++++++
 tests/test_unit_verifica_bot.py    | 59 +++++++++++++++++++++++++++++++++++++++++++++++++++++++++++
```

NB: regola «n/d» — il conteggio di `reports/handoff.md` non è misurabile mentre lo si scrive; tolta la riga di totale.

## §3 GIT LOG --ONELINE (sessione)

```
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

## §5 DELTA TEST DEL MOTORE

- `tests/test_unit_verifica_bot.py`: 632 → 651 (952ae04d) → 651 (55ee620d, test riscritto). `python3 -m pytest -q tests/test_unit_verifica_bot.py` → `651 passed`. Nessun test esistente modificato.
- Nessuna modifica a gas.py: suite del kernel non toccata.

## §6 STATO CI

- e306d59c, c71f736b: nessuna run su questi SHA (pushati insieme a 952ae04d).
- 952ae04d: run 46434348098 (CI) in_progress alla scrittura; run 46434385956 (verifica-bot) completed success (il workflow; il check `verifica-bot` dell'App va letto sulla PR) e run 46434385524 cancelled (rilancio sostituito).
- 982e962e, 55ee620d: run non ancora disponibile alla scrittura dell'handoff.
- commit di fine-task: run non ancora disponibile alla scrittura dell'handoff (`gh run list` non è disponibile qui; si legge con `gh api`).

## §7 RISERVE APERTE

- R-910MB-2 BASSA (limite dichiarato): il test sugli import non vede gli import dentro le funzioni; il processo Telegram che scrive il COMANDO MERGIA dipende comunque da tutto il motore (confine parziale).
- Da decidere (operatore): `modules/gate/gate.py` fuori da `MACCHINA_BOT` mentre `tests/test_unit_gate.py` è dentro; flusso delle firme (`modules/telegram/bot.py`, `gas.py`) fuori.
- Nota facoltativa #911-MB: il filtro dei percorsi guarda anche le cartelle sopra il repo (falso rosso se il repo sta in una cartella «venv»; nel verso sicuro).
- Effetto voluto dopo il merge: le PR su `modules/sviluppo/` avranno `verifica-bot` neutral (anche #417 e #419 se arrivano dopo).

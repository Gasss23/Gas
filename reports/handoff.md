# HANDOFF — Dossier di fine sessione

**Sessione:** 2026-12-10 — R9 «piccole»: errori dei provider dal testo o dagli attributi difettosi (sotto-chat di M1). Ramo `claude/r9-piccole`, da main 7c5b2700.

---

## §0 DECISIONI UMANE RICHIESTE

1. Merge della PR #454 (https://github.com/Gasss23/Gas/pull/454). Il verdetto del bot decide se M1 può mergiarla da solo (regola di merge di CLAUDE.md §10).

PR creata con `gh api repos/Gasss23/Gas/pulls -X POST` → `454` e `https://github.com/Gasss23/Gas/pull/454`. In questo ambiente `gh pr` non è disponibile: si usa solo REST.

---

## §1 SCOPE & ESITO FETTE

- **Fetta 1 — R9 «piccole»** (voce della roadmap senza decisioni dell'operatore, chiesta da M1): `FATTA`.
  - Errori dei provider con testo o attributi difettosi: in `rifletti` non fermano più la cascata; in `run_turn` non fanno più crashare la CLI (R-939R9-1, trovata dal revisore e chiusa nello stesso ramo).
  - Scope ridotto su richiesta di M1 (2bb9d386): R-202-2, R-204-1 e la riga «Piccole» della roadmap sono della PR #453 dell'altra sotto-chat. Resta un solo conflitto, sulla rete esterna di `rifletti`: la regola per risolverlo è in bacheca (82c0a0af).

---

## §2 GIT DIFF --STAT (sessione)

```
 .claude/agents/memoria_revisore.md |   6 ++++++
 gas.py                             |  55 +++++++++++++++-------------
 reports/bacheca.md                 |   1 +
 reports/diff_sessione.md           |  23 +++++++++++------------
 reports/handoff.md                 | n/d
 reports/roadmap.md                 |   1 +
 reports/stato_progetto.md          |   4 ++++
 reports/ultimo_report.md           |  41 +++++++++++++++--------------
 tests/test_unit_kernel.py          | 111 +++++++++++++++
```

NB:
- La riga di `reports/handoff.md` porta `n/d` e manca la riga di totale: regola «n/d» del §2, decisione dell'operatore del 2026-10-24.
- Le barre lunghe sono accorciate; i numeri sono quelli reali.

## §3 GIT LOG --ONELINE (sessione)

```
82c0a0af docs(bacheca): conflitto tra #454 e #453 sulla rete esterna di rifletti e come risolverlo
2bb9d386 refactor(r9): la #454 lascia alla #453 messaggio del recap, R-204-1 e riga «Piccole» della roadmap
d3fdd86f chore(revisore): memoria review #942 — APPROVATO CON RISERVE
da8be0fc docs(r9): report di fine task — errori dei provider dal testo o dagli attributi difettosi
9c5c56b7 test(r9): rami di rifletti con status_code e testo dell'errore difettosi (R-940R9-1)
29636e76 chore(revisore): memoria review #941 — APPROVATO CON RISERVE
527471df fix(r9): testo e attributi degli errori dei provider letti senza sollevare anche in run_turn
323cb105 chore(revisore): memoria review #940 — APPROVATO CON RISERVE
4a7eee91 fix(r9): un testo d'errore difettoso non ferma più la cascata della riflessione
d38dec60 chore(revisore): memoria review #939 — APPROVATO CON RISERVE
```

NB: il commit di fine-task che contiene questo file non compare in questo log, per costruzione.

## §4 VERDETTO DEL REVISORE (per commit motore)

I quattro verdetti integrali, nell'ordine:
- il #939-R9 riguarda 4a7eee91;
- il #940-R9 riguarda 527471df;
- il #941-R9 riguarda 9c5c56b7;
- il #942-R9 riguarda 2bb9d386.

Le righe citate si riferiscono al diff di ogni giro.

### Review #939-R9

## VERDETTO: APPROVATO CON RISERVE

Review #939-R9. Diff staged su `claude/r9-piccole`, sopra 7c5b2700: 3 file, +69/−4. Lo sha256 del diff (e4104365…) è uguale prima e dopo la review.

Letture obbligatorie fatte: CLAUDE.md (sezioni 5, 8, 9), stato_progetto.md e le lezioni della memoria. La lezione del 2026-10-08 su `str.__str__` vale anche qui.

**Elementi del diff esaminati**

- `gas.py:1096` — la nuova `_testo_eccezione`. Rischio: str non esatta, oppure un'eccezione che esce comunque. Esito: **ok**. L'ho provato su Python 3.13. `str(e)` restituisce davvero la sottoclasse; `str.__str__` ne fa una copia in str esatta e non chiama i metodi ridefiniti (`__len__`, `__repr__`, `__getitem__`). Con un testo `"429 a\nb"` l'anteprima del log resta su una riga, con l'a-capo scritto come escape. Se `__str__` restituisce un valore che non è una stringa (es. 42) o solleva KeyError, la funzione ripiega sul nome del tipo. Su una str normale restituisce lo stesso oggetto, quindi niente cambia per le eccezioni comuni. I type hints ci sono.
- `gas.py:4943` — l'except del provider in `rifletti` usa `testo_e` sia per il log sia per `_classify_provider_error`. Rischio: la cascata che si ferma in «errore interno». Esito: **ok** per il difetto del testo dell'errore.
- `gas.py:7464` — il nuovo messaggio per il recap non fidato (R-202-2). Esito: **riserva cosmetica**, vedi R-939R9-3.
- `tests/test_unit_kernel.py:9467` (T80R9a/b) e `tests/test_unit_kernel.py:9477` (T80R9c) — Rischio: test che passano anche senza la correzione. Esito: **ok**. Suite riprodotta: 1230 PASS, 0 FAIL. Ho provato quattro mutazioni su copie dell'indice, e ognuna fa diventare rosso almeno un test:
  - torno al vecchio `str(e)`: T80R9a e b FAIL, con «errore interno: str rotto» e «len rotto», come dichiarato;
  - tolgo `str.__str__`: T80R9b e c FAIL;
  - tolgo il try: T80R9a e b FAIL, poi il runner si interrompe a T80R9c;
  - rimetto il vecchio messaggio: T80R9d FAIL.

  T80R9a prova anche che gemini-flash è stato davvero chiamato (`provider_atteso` = gemini-flash, provider = groq).
- `tests/test_unit_kernel.py:9488` (T80R9e) — controlla che `_TOOL_OUTPUT_FIDATO` e `UNTRUSTED_INPUT_TOOLS` siano disgiunti (`modules/gate/gate.py:108`). Esito: **ok**, è proprio l'asserzione che R-204-1 chiedeva.
- `reports/roadmap.md:277` — la voce R9 aggiornata. Esito: ok, ma va aggiunta la voce di R-939R9-1.

**Riserve**

- **R-939R9-1 BASSA: stesso difetto in `run_turn`.** Va tracciato a parte, non allargato qui. Il log a `gas.py:6330` usa `f"{e}"` e la classificazione a `gas.py:6331` usa `str(e)`; anche `_motivo_forte` usa `str(e)`. L'ho provato con una sonda nello scratchpad: se groq solleva un'eccezione il cui `__str__` è rotto, l'eccezione esce da `run_turn`. In CLI il loop principale cattura solo KeyboardInterrupt, quindi la CLI va in crash (§9). Su Telegram si vede «Errore interno», senza provare il provider successivo. Gemini sopravvive solo per caso: il controllo del 400 a `gas.py:6114` solleva a sua volta e sostituisce l'eccezione con una normale.
  - Perché tracciarlo a parte: `run_turn` è il percorso di ogni turno; ha un retry Gemini intrecciato con l'except e chiede un suo test di round-trip (§7). Lo scope era `rifletti`, e il diff non peggiora nulla.
  - Cosa fare: aggiungere una voce ⏳ nella R9 della roadmap e tracciare la riserva in stato_progetto.md. La correzione è pronta: calcolare `testo_e = _testo_eccezione(e)` in testa all'except e usarlo per il controllo del 400, per il log e per la classificazione.
- **R-939R9-2 BASSA: l'except di `rifletti` non è ancora a prova di eccezione.** Il diff ripara solo il testo dell'errore, e la docstring lo dice correttamente. Restano due casi:
  - `getattr(e, "status_code", None)` intercetta solo AttributeError. Con una sonda, uno `status_code` definito come property che solleva dà ancora «errore interno: status rotto» e ferma la cascata.
  - La rete esterna a `gas.py:5008` usa ancora `f"{e}"` nel log e in `esito["errore"]`.

  Proposta per una fetta futura: avvolgere il corpo dell'except in un try con ripiego `_lvl = "KO"`, e usare `_testo_eccezione` anche alla riga 5008.
- **R-939R9-3 COSMETICA: la promessa del messaggio non è sempre vera.** «I prossimi recap tornano fidati» è falso in due casi:
  - c'è un lead attivo `non_fidato`: `_memoria_pin` rende il pin non fidato anche dopo `clear`, quindi il recap resta non fidato;
  - il task successivo rilegge file o lancia comandi.

  Testo proposto: «Con 'clear' la conversazione riparte: i recap possono tornare fidati, se il task dopo non usa file, comandi o contatti non fidati».
- **Nota cosmetica sul test.** T80R9c chiama `_testo_eccezione(_StrRotto80())` fuori da un try. Se la funzione regredisce, il runner si interrompe lì e non arrivano gli altri ~600 test, invece di un FAIL pulito. La CI resta comunque rossa.

**Coerenza col progetto**

- §9: la correzione va nella direzione giusta (fallback sul provider successivo invece dello stop, e il testo dell'errore resta marcato NON FIDATO).
- §5: nessuno slicing della history e nessuna simulazione di tool. Il client finto nei test sostituisce il provider, non l'output dei tool.
- §8: `_get_window`, il cap di 10 iterazioni e il cap degli output non sono toccati.

**Rischio escluso**

Non ho verificato SDK reali (openai, client di claude-cli): non so se qualcuno produca davvero eccezioni con `__str__` rotto. Il difetto resta teorico, come diceva già la verifica esterna #157. Non ho controllato nemmeno:
- un metaclass che ridefinisce `__name__` in modo che sollevi: farebbe uscire anche il ripiego di `_testo_eccezione`, ma è troppo artificiale;
- gli except del doctor (`gas.py:6420`).

**Memoria**

Riga #939-R9 e una lezione aggiunte a `/home/user/Gas/.claude/agents/memoria_revisore.md`, committate da sole col commit d38dec60 (`scripts/commit_memoria_revisore.sh`). L'indice del diff è rimasto intatto.

Le sonde stanno in `/tmp/claude-0/s/018909214455/scratchpad/sonda/sonda_run_turn.py` e `/tmp/claude-0/s/018909214455/scratchpad/sonda/sonda_funzione.py`. Gli output delle mutazioni sono in `/tmp/claude-0/s/018909214455/scratchpad/out_m1.txt` … `/tmp/claude-0/s/018909214455/scratchpad/out_m4.txt`.

### Review #940-R9

## VERDETTO: APPROVATO CON RISERVE

Review #940-R9, secondo giro. Diff staged su `claude/r9-piccole` sopra 4a7eee91: 3 file, +82/−15. Lo sha256 del diff (300f9a22…) è uguale prima e dopo la review. Le letture obbligatorie (CLAUDE.md, stato_progetto.md, memoria) le ho fatte all'inizio di questa sessione, al giro #939.

**Elementi del diff esaminati**

- `gas.py:6334` — l'except di `run_turn` calcola `testo_e` all'inizio, e a `gas.py:6335` calcola `_sc` con `_attributo_sicuro`. Li usa per il controllo del 400, per il log e per `_classify_provider_error`. La riga `_sc = getattr(...)` più in basso è stata tolta, e `_sc` resta definito dove serve (`isinstance(_sc, int)`). Rischio: un'eccezione che esce dal turno, cioè il crash della CLI. Esito: **ok**.
  - Ho rifatto la sonda del primo giro (groq con `__str__` che solleva): ora finisce in «Pipeline esausta» dichiarata, con «groq: KO (StrRotto)», e nessuna eccezione esce.
  - L'except interno a `gas.py:6125` usa anch'esso `_testo_eccezione`, quindi Gemini non si salva più «per caso».
- `gas.py:1108` — la nuova `_attributo_sicuro`: un getattr che intercetta ogni Exception e restituisce il default. Type hints presenti, funzione pura. Esito: **ok**.
- `gas.py:4956` (status_code in `rifletti`) e `gas.py:5019` (rete esterna di `rifletti`). Esito: **ok nel codice**, la sonda «status_code rotto» ora dà ok con provider groq. **Riserva sui test**: vedi R-940R9-1.
- `gas.py:793` — `_motivo_forte` usa `_testo_eccezione`. Con un testo difettoso il ripiego non corrisponde al prefisso atteso e la funzione restituisce None. Esito: **ok**.
- `gas.py:7479` — è il testo che avevo proposto. Esito: **ok**, R-939R9-3 chiusa.
- `tests/test_unit_kernel.py:13707` (T115R9a) e `tests/test_unit_kernel.py:13712` (T115R9b) — Rischio: test che passano anche con il vecchio codice. Esito: **ok**.
  - Suite riprodotta: 1234 PASS, 0 FAIL (1225 di main + 9 test nuovi).
  - Ho fatto io la mutazione «vecchio `run_turn`» che chiedevi, più altre quattro, su copie dell'indice. Tutte e cinque producono il FAIL «T115R9 blocco senza eccezioni»:
    - except di `run_turn` riportato per intero al codice di prima;
    - solo `status_code` tornato a getattr;
    - solo `testo_e` tornato a `str(e)`;
    - `_motivo_forte` con `str(e)`;
    - `_attributo_sicuro` senza try.
  - T115R9a fa davvero il round-trip: 3 chiamate al finto client (groq solleva, poi openrouter chiama `data_ora`, poi risposta finale).
- `tests/test_unit_kernel.py:9478` — T80R9c è ora dentro un try; se la funzione regredisce dà FAIL e non interrompe più la suite. Esito: **ok**, nota del primo giro chiusa.

**Riserve**

- **R-940R9-1 BASSA (test): R-939R9-2 è chiusa nel codice ma senza test.** Due mutanti sopravvivono, entrambi con 1234/0:
  - lo `status_code` di `rifletti` riportato a `getattr` (`gas.py:4956`);
  - la rete esterna di `rifletti` riportata a `f"{e}"` (`gas.py:5019`).

  Anche `costo_equivalente_usd` nei due rami claude-cli (`rifletti` e `run_turn`) non ha test. Correzione proposta, in T80R9:
  - un caso `_setup80({_FLASH80: <eccezione con status_code come property che solleva>, _GROQ80: _RISP_OK80})`, che deve dare ok con provider groq;
  - un caso con `k.memory.append_diario` sostituito da una funzione che solleva `_StrRotto80()`, che deve dare `errore` che inizia con «errore interno: <_StrRotto80», senza eccezione.
- **COSMETICA**: l'intestazione di T116 (`tests/test_unit_kernel.py:13686`) ora sta sopra il blocco T115R9, staccata dal suo `print`. Va spostata dopo il `finally` di T115R9.

**Coerenza col progetto**

- §9: rafforzato, perché un errore del provider con testo o attributi difettosi ora fa sempre partire il fallback e non esce mai dal turno.
- §5: nessuno slicing della history e nessuna simulazione di tool.
- §8: `_get_window`, il cap di 10 iterazioni e il tetto di chiamate per turno non sono toccati.
- §7: c'è il test di round-trip (T115R9a).

**Rischio escluso**

Non ho verificato:
- il ramo claude-cli con un `costo_equivalente_usd` difettoso: non c'è una CLI vera nell'ambiente di sviluppo, e il caso non ha test;
- uno `status_code` che restituisce un oggetto il cui `__eq__` solleva: farebbe uscire l'eccezione da `_classify_provider_error`, ma è troppo artificiale;
- il ramo `except` di `_turno_con_finale` su Telegram (`str(e)` del fallimento di `run_turn`): non è toccato dal diff e oggi non riceve più queste eccezioni;
- il doctor.

**Memoria**

Riga #940-R9 e una lezione aggiunte a `/home/user/Gas/.claude/agents/memoria_revisore.md`, committate da sole col commit 323cb105. L'indice del diff è rimasto intatto.

Gli output delle mutazioni sono in `/tmp/claude-0/s/018909214455/scratchpad/r2_out_nA.txt` … `/tmp/claude-0/s/018909214455/scratchpad/r2_out_nG.txt`; la base è in `/tmp/claude-0/s/018909214455/scratchpad/r2_out_base.txt`.

### Review #941-R9

## VERDETTO: APPROVATO CON RISERVE

Review #941-R9, terzo giro. Diff staged su `claude/r9-piccole` sopra 527471df: tocca solo `tests/test_unit_kernel.py`, +28/−1. Lo sha256 del diff (709459bf…) è uguale prima e dopo la review. Le letture obbligatorie (CLAUDE.md, stato_progetto.md, memoria) sono del giro #939 di questa sessione.

**Elementi del diff esaminati**

- `tests/test_unit_kernel.py:9487` — T80R9f. Il primo provider solleva un'eccezione il cui `status_code` è una property che solleva (`_StatoRotto80`, `tests/test_unit_kernel.py:9477`). Rischio: un test che passa anche col vecchio codice. Esito: **ok**. Ho rifatto il mutante che sopravviveva: con `gas.py:4956` riportato a `getattr` T80R9f va in FAIL con «errore interno: status rotto».
- `tests/test_unit_kernel.py:9499` — T80R9g. `append_diario` è sostituito sull'istanza della memoria (`tests/test_unit_kernel.py:9494`). Rischio: che l'errore arrivi da un'altra strada e non dalla rete esterna. Esito: **ok**.
  - L'unico `append_diario` di `rifletti` è `gas.py:4967`, fuori da ogni try interno, quindi il test passa davvero da `gas.py:5019`.
  - Il prefisso «errore interno: <_StrRotto80» esiste solo lì, ed è il ripiego di `_testo_eccezione`.
  - Mutante: con `gas.py:5019` riportato a `f"{e}"` T80R9g va in FAIL (eccezione `RuntimeError('str rotto')` uscita).
- `tests/test_unit_kernel.py:13759` — l'intestazione di T116 ora sta sopra il suo `print`. Esito: **ok**, la cosmetica è chiusa.
- Suite riprodotta: 1236 PASS, 0 FAIL. Tutte e due le chiamate a `rifletti` stanno dentro un try, quindi un FAIL non interrompe la suite.

**Riserva**

- **R-941R9-1 BASSA, residua di R-940R9-1.** `costo_equivalente_usd` nei due rami claude-cli (`gas.py:4920` in `rifletti`, `gas.py:6120` in `run_turn`) resta senza test. L'ho provato: riportando tutti e due a `getattr`, la suite dà ancora 1236/0. La precondizione è remota, perché quelle eccezioni nascono dal nostro `brains/claude_cli.py`. Si può tracciare a parte. Il test possibile: `forte_finto` di T115 con un'eccezione il cui `costo_equivalente_usd` è una property che solleva; il turno deve finire dichiarato, senza eccezione.

**Coerenza col progetto**

Solo test, nessun cambio al motore. §5, §8 e §9 non sono toccati.

**Rischio escluso**

Non ho rieseguito i mutanti del giro #940 su `run_turn` (T115R9). Questo diff non tocca né `gas.py` né quei test, quindi il loro esito resta quello del #940.

**Memoria**

Riga #941-R9 aggiunta a `/home/user/Gas/.claude/agents/memoria_revisore.md` (nessuna lezione nuova), committata da sola col commit 29636e76. L'indice è rimasto intatto.

Gli output sono in `/tmp/claude-0/s/018909214455/scratchpad/r3_out_base.txt`, `/tmp/claude-0/s/018909214455/scratchpad/r3_out_nF.txt`, `/tmp/claude-0/s/018909214455/scratchpad/r3_out_nG.txt` e `/tmp/claude-0/s/018909214455/scratchpad/r3_out_nH.txt`.

### Review #942-R9 (quarto giro, scope ridotto per la #453)

## VERDETTO: APPROVATO CON RISERVE

Review #942-R9, quarto giro, con lo scope ridotto per la PR #453 (ramo `claude/r9-riserve-piccole`, head 73788572). Diff staged su `claude/r9-piccole` sopra da8be0fc: 3 file, +8/−26. Lo sha256 del diff (eab9ad03…) è uguale prima e dopo la review. Le letture obbligatorie sono del giro #939 di questa sessione.

**Elementi del diff esaminati**

- `gas.py:7478` — il messaggio del recap non fidato è tornato com'era su main. L'ho verificato confrontando tutta `_stampa_riflessione` fra l'indice e 7c5b2700: identica. Rischio: un conflitto con la #453 sulla stessa riga. Esito: **ok**, e nel merge simulato questa riga non va in conflitto.
- `reports/roadmap.md:271` — rispetto a main c'è solo la riga nuova; la riga «Piccole» è identica a main. Esito: **ok**, il merge con la #453 non dà conflitti su questo file.
- `tests/test_unit_kernel.py:9499` — T80R9g ora accetta i due formati. Rischio: un'asserzione troppo larga che non protegge più. Esito: **ok**.
  - Il prefisso «errore interno» compare solo nella rete esterna di `rifletti` (`gas.py:5019`); «_StrRotto80» viene dal ripiego di `_testo_eccezione` o da `type(e).__name__`.
  - Il test resta rosso se un `__str__` rotto fa uscire l'eccezione: vedi il merge simulato qui sotto.
- `tests/test_unit_kernel.py:9447` — tolti T80R9d e T80R9e e aggiornato il commento. Esito: **ok**. Nella #453 li coprono T80af (insiemi disgiunti, più forte: controlla anche che `run_command` sia fra gli input non fidati) e T80ag (messaggio con 'clear').

**Merge simulato**

L'ho fatto con `git merge-file` sulle copie: base 7c5b2700, nostra = l'indice, loro = la #453.
- C'è un solo conflitto: la rete esterna di `rifletti`. `tests/test_unit_kernel.py` e `reports/roadmap.md` si fondono puliti.
- Se lo risolvo come dichiari (versione della #453 con `_anteprima_log(_testo_eccezione(e))`): 1237 PASS, 0 FAIL. T80ah della #453 (esito col solo tipo, log marcato NON FIDATO) e T80R9g sono verdi; l'esito diventa «errore interno (_StrRotto80, dettagli in gas_debug.log)».
- Se lo risolvo prendendo la #453 così com'è (`str(e)`): 1236 PASS, 1 FAIL. T80R9g va in FAIL con `RuntimeError('str rotto')` uscita. Quindi il test fa da guardia contro la risoluzione sbagliata, qualunque PR venga mergiata per seconda.

Suite sull'indice: 1234 PASS, 0 FAIL, come dichiarato.

**Riserve**

- **R-942R9-1 BASSA (processo).** La regola per risolvere il conflitto non è scritta né in `reports/bacheca.md` (su main non c'è nessuna riga su #453 o #454) né nelle due PR. CLAUDE.md §3 chiede di mettere in bacheca i conflitti sui file condivisi. Da aggiungere prima del merge: «chi mergia per secondo tiene la versione della #453 con `_testo_eccezione(e)` al posto di `str(e)`; T80R9g fa da guardia».
- **R-941R9-1 BASSA resta aperta.** `costo_equivalente_usd` nei rami claude-cli è senza test; questo diff non la tocca.

**Nota per l'altra chat, non su questo diff.** Il messaggio della #453, «Per tornare a recap fidati: 'clear'», ha la stessa imprecisione di R-939R9-3: con un lead attivo segnato non fidato il pin resta non fidato anche dopo `clear`. Conviene segnalarlo a M1.

**Coerenza col progetto**

Nessun cambio al comportamento del motore rispetto al giro #941, salvo il messaggio riportato a main. §5, §8 e §9 non sono toccati. La divisione del lavoro con la #453 segue la richiesta di M1.

**Rischio escluso**

Non ho simulato i report di fine task (handoff, stato, ultimo_report) delle due PR, che andranno quasi certamente in conflitto. Non sono codice e non toccano i gate di test. Non ho rifatto i mutanti dei giri #940 e #941 su `run_turn` e `rifletti`: questo diff non tocca quelle righe.

**Memoria**

Riga #942-R9 aggiunta a `/home/user/Gas/.claude/agents/memoria_revisore.md`, committata da sola col commit d3fdd86f. L'indice è rimasto intatto.

Gli output sono in `/tmp/claude-0/s/018909214455/scratchpad/r4_base_out.txt`, `/tmp/claude-0/s/018909214455/scratchpad/r4_merge_out.txt` e `/tmp/claude-0/s/018909214455/scratchpad/r4_bad_out.txt`.

## §5 DELTA TEST DEL MOTORE

Suite del kernel (`HF_HUB_OFFLINE=1 python tests/test_unit_kernel.py`):
- main 7c5b2700, in un worktree: `=== RIEPILOGO: 1225 PASS, 0 FAIL ===`;
- testa del ramo 2bb9d386: `=== RIEPILOGO: 1234 PASS, 0 FAIL ===`.

Delta: +9 test (T80R9a, b, c, f, g e T115R9a-d), nessun FAIL. Prima della riduzione dello scope (9c5c56b7) erano 1236: T80R9d e T80R9e sono passati alla #453.

## §6 STATO CI

Output reale (`gh api repos/Gasss23/Gas/actions/runs?branch=claude/r9-piccole`; `gh run` porcelain non è disponibile qui) alla scrittura dell'handoff:

```
48507354664	CI	push	da8be0fc	in_progress	-
48507357038	verifica-bot	pull_request_target	da8be0fc	completed	success
48507116857	verifica-bot	pull_request_target	9c5c56b7	completed	cancelled
48507101257	verifica-bot	pull_request_target	9c5c56b7	completed	skipped
48507094111	CI	push	9c5c56b7	in_progress	-
48506636361	CI	push	527471df	in_progress	-
```

Mappatura commit → run:
- 82c0a0af, 2bb9d386, d3fdd86f: nessuna run alla scrittura. Si pushano insieme al commit di fine task, quindi run non ancora disponibile alla scrittura dell'handoff.
- da8be0fc: CI 48507354664 (in corso); verifica-bot 48507357038 success.
- 9c5c56b7: CI 48507094111 (in corso); verifica-bot annullata (superata).
- 29636e76: nessuna run su questo SHA.
- 527471df: CI 48506636361 (in corso).
- 323cb105, 4a7eee91, d38dec60: nessuna run su questi SHA.

## §7 RISERVE APERTE

- R-941R9-1 BASSA (test), che è anche V-2 della verifica esterna: `costo_equivalente_usd` difettoso nei rami claude-cli è senza test.
- Verifica esterna #454 (https://github.com/Gasss23/Gas/pull/454#issuecomment-7580411528), fatta su da8be0fc, prima della riduzione dello scope: APPROVATO CON RISERVE, nessuna ALTA o MEDIA.
  - V-1 BASSA: uno `status_code` il cui `__eq__` solleva fa uscire l'eccezione da `_classify_provider_error`. Caso artificiale; correzione possibile: `isinstance(sc, int)`.
  - V-3 COSMETICA: altri `str(e)` fuori scope.
- R-942R9-1 (processo): chiusa con la notizia in bacheca (82c0a0af) e il messaggio a M1.
- Fuori scope: R-202-1, e le voci passate alla #453.

Tutte le riserve aperte sono tracciate in `reports/stato_progetto.md`.

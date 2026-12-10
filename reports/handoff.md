# HANDOFF — Dossier di fine sessione

**Sessione:** 2026-12-06 e 2026-12-10 — Coda notte voce 7a: regola di merge autonomo (CLAUDE.md §10) nel codice e fine-task allineato

Sotto-chat di M1 (il turno di notte automatico è fermo da fine ottobre). Ramo `claude/coda-notte-voce7a` da origin/main `078a32af`; il 10-12, su richiesta di M1, R-926CN-1 chiusa e merge di origin/main `94f01b80` (#443) e poi `7c5b2700` (#439, riallineamento dei documenti) nel ramo (base nuova dei blocchi git: `7c5b2700`). Tocca la macchina di controllo e la macchina del bot: il check `verifica-bot` sarà neutral, il merge lo decide l'operatore. Nessuna regola cambiata (il revisore lo conferma nella #922-CN).

## §0 DECISIONI UMANE RICHIESTE

1. Merge della PR #446 (https://github.com/Gasss23/Gas/pull/446), a cura di M1 col sì dell'operatore (macchina del bot). Main è unito nel ramo fino a `7c5b2700` (10-12).
2. `git add .gas_history.json` nel passo 4 di `fine-task.md` non fa nulla: il file è in `.gitignore` e non è tracciato. Toglierlo, oppure forzarlo con `git add -f` (la cronologia contiene conversazioni), cambia la regola scritta in CLAUDE.md §3 («il set completo di fine-task … `.gas_history.json`»): decide l'operatore, non l'ho toccato.

## §1 SCOPE & ESITO FETTE

- **Fetta 1 — regola di merge nel codice**: `FATTA`. `scripts/bot_esito.py`: `merge_autonomo()` e `TITOLO_MERGE_AUTONOMO` («APPROVATA (check verifica-bot: success), merge autonomo consentito», solo ASCII), titolo del check solo per `APPROVATO` senza finding (campo strutturato vuoto, nessuna etichetta V-/F-/G-/B- anche con trattini Unicode o spazi nella sezione FINDING, nessuna gravità o riserva a parole dopo FINDING, nessuna gravità per `_gravita_nel_testo`) o per i soli log di sessione; riga «Merge autonomo (CLAUDE.md §10)» nella review. `scripts/gasmerge.sh --auto`: vuole quel titolo sull'ultimo check dell'App.
- **Fetta 2 — allineamento di `fine-task.md`**: `FATTA`. La parte «non mergiare» era già allineata dal 20 ottobre (riga «Merge: SOLO secondo la regola di merge di CLAUDE.md §10»); §4 e passo 4 ora rimandano al perimetro di review. Intestazioni e frase di esenzione del gate invariate.
- **Fetta 3 — testi allineati**: `FATTA`. CLAUDE.md §10 (la frase «gasmerge --auto guarda solo il success»), `reports/setup_verifica_bot.md`, docstring del bot, commento di gasmerge.
- **`.gas_history.json` in fine-task.md**: `SALTATA — cambia una regola di CLAUDE.md §3: all'operatore (§0 punto 2)`.
- **R-926CN-1** (due casi di test): `FATTA` il 10-12, review #928-CN APPROVATO.
- **Merge di origin/main 94f01b80 (#443)** (10-12, richiesta di M1): `FATTA`. Unico conflitto la memoria del revisore; CLAUDE.md unito in automatico (§3 punto 5 da main, §10 dal ramo). Review #929-CN APPROVATO.
- **Secondo merge di origin/main 7c5b2700 (#439)** (10-12): `FATTA`. Main aveva cambiato solo report e documenti: conflitti solo nei report, nessun file del perimetro, revisore non richiesto. Stato = versione snella di main con la #446 tra le PR aperte, la decisione sul `.gas_history.json` (punto 8) e le riserve del bot; coda con le righe R7/R2 di main e la 7a in «Fatte».
- **Verifica esterna della #446 su 90a68e25** (10-12): APPROVATO CON RISERVE ([commento](https://github.com/Gasss23/Gas/pull/446#issuecomment-7570741363)). V-1 MEDIA PR non mergiabile (main avanti con la #439): chiusa dal secondo merge. V-2 BASSA residui della lista nera (prosa libera): limite dichiarato, lista bianca da valutare. V-3 BASSA decisione sul `.gas_history.json` aperta all'operatore.
- **Verdetto del bot su ca40e7f3** (commit di codice pushato prima dei report): BOCCIATO per V-1 MEDIA handoff non aggiornato (handoff-check rosso), V-2 BASSA R-926CN-1 non nello stato, V-3 BASSA riga della roadmap: `FATTA` la chiusura in questo fine-task (report, stato, `reports/roadmap.md` R3 e §5.9).

## §2 GIT DIFF --STAT (sessione)

```
 .claude/agents/memoria_revisore.md |  18 +++++++++++++
 .claude/commands/fine-task.md      |   8 +++---
 CLAUDE.md                          |   2 +-
 reports/bacheca.md                 |   1 +
 reports/coda_notte.md              |   2 +-
 reports/diff_sessione.md           |  27 ++++++++++---------
 reports/handoff.md                 | n/d
 reports/roadmap.md                 |   6 ++---
 reports/setup_verifica_bot.md      |   4 ++-
 reports/stato_progetto.md          |   5 +++-
 reports/ultimo_report.md           |  36 +++++++++++++++-----------
 scripts/bot_esito.py               |  96 ++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++---
 scripts/gasmerge.sh                |  22 +++++++++++++---
 tests/test_unit_gasmerge.py        |  63 ++++++++++++++++++++++++++++++++++++++++++--
 tests/test_unit_verifica_bot.py    | 196 +++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++
```

NB: regola «n/d» — il conteggio di `reports/handoff.md` non è misurabile mentre lo si scrive; riga di totale tolta. Base dei blocchi: `7c5b2700` (merge-base dopo il secondo merge di main).

## §3 GIT LOG --ONELINE (sessione)

```
42e59c3f Merge di origin/main (7c5b2700, #439 riallineamento) nel ramo della voce 7a (#446)
90a68e25 docs(coda-notte): voce 7a — report, stato, coda, roadmap e bacheca dopo il merge di main; riserve del bot su ca40e7f3 chiuse
0b6408f0 Merge di origin/main (94f01b80, #443) nel ramo della voce 7a (#446)
66d3ffb7 test(merge): voce 7a — R-926CN-1 chiusa, due casi di test
c1be2a34 chore(revisore): memoria review #928-CN — APPROVATO
ca40e7f3 fix(merge): voce 7a — riserve della review #925-CN chiuse
144f6b1f chore(revisore): memoria review #926 — APPROVATO CON RISERVE
58cd1e74 fix(merge): voce 7a — riserve della review #923-CN chiuse
f539336c chore(revisore): memoria review #925-CN — APPROVATO CON RISERVE
f47b64da chore(revisore): memoria review #924 — APPROVATO CON RISERVE
cd36f02f fix(merge): voce 7a — riserve della review #922-CN chiuse
c8c14c1e chore(revisore): memoria review #923-CN — APPROVATO CON RISERVE
8a61a069 feat(merge): coda notte voce 7a — regola di merge autonomo di CLAUDE.md §10 nel codice
56894504 chore(revisore): memoria review #922-CN — APPROVATO CON RISERVE
```

NB: il commit di fine-task che contiene questo file non compare in questo log, per costruzione.

## §4 VERDETTO DEL REVISORE (per commit motore)

Sette verdetti integrali, in ordine. Mappa: #922-CN → commit `8a61a069`; #923-CN → commit `cd36f02f`; #924-CN → diff staged poi sostituito, mai committato (le sue riserve sono chiuse nel diff della #925-CN); #925-CN → commit `58cd1e74`; #926-CN → commit `ca40e7f3`; #928-CN → commit `66d3ffb7`; #929-CN → merge di main `0b6408f0`. Le righe citate sono quelle del momento di ogni review.

### Review #922-CN (commit 8a61a069)

## VERDETTO: APPROVATO CON RISERVE

Review #922-CN. Diff staged nel worktree `/tmp/claude-0/s/503663808920/scratchpad/w7a`, ramo `claude/coda-notte-voce7a`, base 078a32a: 6 file, +222/−11. Lo sha256 del diff è 00bdb1dc, uguale prima e dopo la review. Ho letto prima CLAUDE.md (sez. 5), reports/stato_progetto.md (solo le parti su bot e gasmerge) e la mia memoria.

**Cosa ho controllato nel diff**
- `scripts/bot_esito.py:860`: il titolo del check è `TITOLO_MERGE_AUTONOMO` solo se `autonomo` è vero, altrimenti una delle etichette fisse. Rischio esaminato: che il testo del modello finisca nel titolo. Il testo del modello va solo nel summary, quindi il titolo non si può falsificare. **ok**
- `scripts/bot_esito.py:857`: `merge_autonomo` si calcola dopo `con_storico`. Un NO precedente (G-2) e la macchina del bot (neutral) non danno mai il titolo autonomo; i test lo coprono per neutral e failure. **ok**
- `scripts/bot_esito.py:726`: legge le etichette nella sezione FINDING del testo, dopo aver tolto i caratteri invisibili. Rischio esaminato: un «sì da solo» dove §10 non lo permette. Con 10 sonde ho trovato dei buchi, vedi R-922CN-1. **riserva**
- `scripts/gasmerge.sh:309`: il titolo si legge dall'ultimo check (per id) della stessa App (`select(.app.id == $id)`), con lo stesso ordinamento usato per il success. Gli errori di jq bloccano (fail-closed). **ok**
- `scripts/gasmerge.sh:324`: confronto esatto col titolo atteso, dopo il `case` del success. Restano intatti il ruleset con integration_id, G-2 (un failure qualsiasi = NO), il controllo del troncato, la head e il controllo TOCTOU successivo. Si aggiunge solo un'uscita in più: nessun controllo indebolito. **ok**
- `tests/test_unit_gasmerge.py:1452`: il caso «titolo giusto messo da un'altra App» mette l'App estranea all'id più basso, quindi non distingue niente, vedi R-922CN-2. **riserva**
- `.claude/commands/fine-task.md:160` e `.claude/commands/fine-task.md:211`: ora rimandano al perimetro di review, che è già quello applicato da `scripts/check_verdetto.py:104` (gate B). La frase di esenzione «nessun diff motore, revisore non richiesto.» è invariata, e `memoria_revisore.md` non sta nel perimetro, quindi il passo 4 non si contraddice. **ok**
- `CLAUDE.md:75`: toglie «gasmerge --auto guarda solo il success» e descrive il codice. Resta «va letto il verdetto», cioè l'obbligo per l'agente di leggerlo. **ok**

**Prove**
- pytest: bot + gasmerge 958 passed, handoff_check 44 passed, hooks 215 passed. Ho controllato che working tree e index coincidono.
- Mutanti, su una copia: 10 su 13 uccisi.
- Sopravvivono 3 mutanti:
  - filtro App tolto dal jq del titolo (R-922CN-2);
  - `verdetto != "APPROVATO"` tolto: equivalente nel flusso reale, perché `decidi` trasforma in COMMENT un «APPROVATO CON RISERVE» senza finding;
  - `TITOLO_RC` tolto: equivalente, il titolo vuoto blocca comunque.

**Cambia una regola?** No. §10 dice già che la regola del merge autonomo prevale sull'eccezione `gasmerge --auto`, e fine-task.md ora dice quello che il gate B fa già. Due conseguenze pratiche da dire all'operatore:
- (a) i check pubblicati prima del merge della voce 7a non hanno il titolo nuovo: `gasmerge --auto` si ferma finché il bot non viene rilanciato;
- (b) per una PR con riserve che l'operatore ha già approvato, `--auto` non va più bene: si usa lo strumento GitHub o `gasmerge` senza `--auto`, come già prevede «Merge da qui».

Questa PR tocca la macchina del bot, quindi il check sarà neutral e il merge lo decide l'operatore.

**Riserve**
- **R-922CN-1 (BASSA, verso pericoloso)**: con `finding == []` e testo APPROVATO, `merge_autonomo` dà il sì anche in questi casi:
  - una nota senza etichetta («- (BASSA) nota») o «Nota minore (COSMETICA)»;
  - etichette con trattini Unicode U+2010, U+2011, «–», oppure «V1» senza trattino;
  - «V-1 (BASSA)» scritto sotto NON VERIFICATO o RACCOMANDAZIONE (es. «RACCOMANDAZIONE: V-1 (BASSA) da aggiustare dopo il merge»);
  - una seconda sezione FINDING dopo la coda: `_sezione_finding` (`scripts/bot_esito.py:698`) non ha la parità R-316-1 che ha `_gravita_nel_testo`.

  Tutti questi casi richiedono un modello che si contraddice tra campo strutturato e testo. Prima della 7a si mergiavano comunque, quindi la modifica restringe e non indebolisce. Correzione provata su una copia: rendere False anche quando `_gravita_nel_testo(testo)` non è vuoto, o quando nella sezione c'è una parola di gravità maiuscola o un'etichetta con qualsiasi trattino (`[VFGB]\s*[-‐-―−]?\s*\d+`). Chiude tutte e 10 le sonde e lascia veri i 3 testi puliti, compreso quello di `test_etichette_fuori_dalla_sezione_finding_non_contano`. Costa poco: consiglio di chiuderla in questa stessa PR.
- **R-922CN-2 (BASSA, test)**: in `tests/test_unit_gasmerge.py:1452` va aggiunto il caso `_runs((1, _APP, "completed", "success", _TITOLO_RISERVE), (2, 7, "completed", "success", _TITOLO_AUTONOMO))`. L'ho provato su una copia: il codice staged blocca (37 passed) e il mutante «filtro App tolto» muore (1 failed).
- **COSMETICHE**:
  - testi diventati falsi: `scripts/bot_esito.py:24` («gasmerge --auto vuole solo success»), `scripts/gasmerge.sh:16` («SOLO se … success sulla head») e `reports/setup_verifica_bot.md:67` («success — mergeabile, anche con gasmerge --auto», non più vero con riserve);
  - un test unitario diretto con `("APPROVATO CON RISERVE", [])` ucciderebbe il mutante su `!= "APPROVATO"`.

**Non verificato**
- Comportamento reale di GitHub: titolo salvato così com'è, id crescenti fra i rilanci. Qui non c'è l'API vera, solo lo stub dei test.
- Giro completo del workflow `pull_request_target`: usa lo script di main, quindi il titolo nuovo comparirà solo dopo il merge.
- `gasmerge.sh` con il bash 3.2 del Mac: non disponibile qui. Il rischio è basso, il diff usa solo `[ != ]` e jq.

**Proposta sul `.gas_history.json`**: sono d'accordo che non va toccato in questa fetta. È ignorato da git, quindi il `git add` è un no-op, ma cambiarlo modifica una regola scritta in CLAUDE.md §3: decide M1 o l'operatore.

**Memoria**: riga #922-CN più 2 lezioni aggiunte a `/tmp/claude-0/s/503663808920/scratchpad/w7a/.claude/agents/memoria_revisore.md` e committate dal worktree con `scripts/commit_memoria_revisore.sh` (commit 56894504, solo quel file). Il diff staged è intatto (sha256 00bdb1dc). Non ho toccato `/home/user/Gas`.

### Review #923-CN (commit cd36f02f)

## VERDETTO: APPROVATO CON RISERVE

Review #923-CN (sotto-chat di M1, coda notte voce 7a). Oggetto: solo il delta che chiude le riserve della #922-CN. Diff staged nel worktree `/tmp/claude-0/s/503663808920/scratchpad/w7a`, ramo `claude/coda-notte-voce7a` sopra 8a61a069: 5 file, +50/−11, sha256 del diff 1b175876…, uguale prima e dopo la review. Ho letto CLAUDE.md (sezioni 5, 8 e 9), lo stato del progetto (letto per parti) e la mia memoria. Wall of Shame: nessuno slicing della history e nessuna simulazione di tool (il delta riguarda la macchina del bot, non il kernel).

**Elementi del diff esaminati**
- `scripts/bot_esito.py:737`: `merge_autonomo` dice False se `_gravita_nel_testo(testo)` non è vuoto. Rischio esaminato: un'eccezione nuova o una chiamata diversa da quella di `decidi`. Con finding=[] `_id_minori` restituisce {}, quindi la chiamata è identica a quella che `decidi` ha già fatto sullo stesso testo: nessuna superficie nuova. Chiude le sonde «V-1 (BASSA)» sotto NON VERIFICATO e RACCOMANDAZIONE. Esito: ok.
- `scripts/bot_esito.py:713`: parità con R-316-1 (se dopo la coda ricompare FINDING, non si taglia). Rischio esaminato: una sezione più corta di prima. Succede il contrario: la sezione nuova contiene sempre quella vecchia. Il mutante che toglie la parità viene ucciso. Esito: ok.
- `scripts/bot_esito.py:697`: `_ETICHETTA_FINDING` con trattino qualsiasi o senza trattino. Ho controllato i code point della classe: ASCII `-`, l'intervallo U+2010–U+2015 e U+2212, come dice il commento. Le regole nuove possono solo restringere: la regex nuova trova tutto quello che trovava la vecchia, la sezione è più grande e le condizioni sono di più. Rischio esaminato: il costo. **Riserva** R-923CN-1, sotto.
- `scripts/bot_esito.py:700`: `_GRAVITA_IN_SEZIONE`, cioè gravità maiuscola nuda oppure gravità tra parentesi in qualsiasi forma. È lineare (1M di «(» e spazi in 0,002 s). **Riserva** R-923CN-2 sul test.
- `tests/test_unit_gasmerge.py:1456`: caso «App estranea con l'id più alto». Il mutante «filtro App tolto» nel jq del titolo (contesto: `scripts/gasmerge.sh:309`) adesso muore. R-922CN-2 chiusa. Esito: ok.
- `tests/test_unit_verifica_bot.py:2033`: gli 11 casi nuovi, contati. Ho ucciso questi mutanti: senza `_gravita_nel_testo`, senza la parità R-316-1, trattino solo ASCII, trattino obbligatorio, parentesi solo maiuscole, senza `_GRAVITA_IN_SEZIONE`, senza gli `\s*` interni. Esito: ok, salvo R-923CN-2.
- `scripts/gasmerge.sh:18`, `reports/setup_verifica_bot.md:67`, docstring in testa a `scripts/bot_esito.py`: le cosmetiche di #922-CN sono chiuse e i testi coincidono col codice (success più titolo esatto `TITOLO_MERGE_AUTONOMO`). Esito: ok.

**Prove**
- 970 passed (bot + gasmerge), rifatto da me.
- Le regole nuove possono solo restringere, provato in due modi:
  - a ragione (sezione più grande, regex più larga, condizioni in più);
  - sui dati: 200.000 testi casuali e 1.240 testi veri (976 review del bot sulle PR 100–440, scaricate con `gh api`, più 396 commenti di verifica esterna), tutti con il titolo forzato ad APPROVATO. Risultato: 0 casi «prima no, ora sì».
- Mutanti: 8 uccisi su 9 (il sopravvissuto è in R-923CN-2).

**Riserve**
- **R-923CN-1 BASSA (costo, introdotta da questo delta)**: in `scripts/bot_esito.py:697` il pezzo `\s*[…]?\s*`, quando il trattino manca, diventa due `\s*` di fila, e il tempo cresce col quadrato. È proprio la forma che il repo vieta già (R-673-2-M2 e R-888-2, con i test di tempo `test_etichetta_minore_tempo_lineare`).
  - Misure con «V» seguita da N spazi e poi «x» nella sezione FINDING: con 20.000 spazi `merge_autonomo` impiega 1,9 s, `decidi` sullo stesso testo 0,05 s; con 40.000 spazi 9 s. Al tetto di 1 MB si va sulle ore.
  - Effetto: il check non viene pubblicato finché il job non scade (timeout di 45 minuti, contesto: `.github/workflows/verifica-bot.yml:86`). Fail-closed, nessun sì indebito.
  - Correzione provata: `\b[VFGB][ \t]{0,3}(?:[-‐-―−][ \t]{0,3})?\d+\b`. Con 1M di spazi impiega 0,007 s e passa tutti i 36 test di `TestMergeAutonomo`. Toglie anche il falso positivo a cavallo di riga «file B\n2.».
  - Consiglio di chiuderla prima del commit (una riga più un test di tempo).
- **R-923CN-2 BASSA (test)**: in `_GRAVITA_IN_SEZIONE` il mutante che toglie l'alternativa «maiuscola nuda» sopravvive a tutte e due le suite (970 passed). Manca un caso tipo `FINDING:\n- nota BASSA da sistemare`, che col mutante dà True.
- **R-923CN-3 BASSA (resto dell'approccio a lista nera)**: dicono ancora «merge autonomo consentito»:
  - «nota minore di gravità bassa» scritta a parole;
  - «riserva minore: …» senza etichetta;
  - V−1 con trattini fuori dalla classe (U+FF0D, U+FE63);
  - «(BASSA)» senza id sotto NON VERIFICATO.

  Nessuna di queste è un'etichetta V-x, quindi la lettera di §10 è rispettata, ma lo spirito («niente Riserve minori») no. Va chiusa oppure dichiarata come limite.
- **R-923CN-4 COSMETICA (decisione dell'operatore)**: sul corpus vero il bot ha solo 2 APPROVATO puliti (finding=[], nessuna «Riserva minore»). Uno dei due (PR #268 su 3f4568f3) passa da «consentito» a «decide l'operatore» per la riga «R-ve261-4 (BASSA, preesistente)», che il classificatore stesso esclude (R-161-1, `_RISERVA_REGISTRATA`). Il verso è prudente, ma l'affermazione «i testi puliti restano True» vale solo per quelli sintetici. Per avere la parità: applicare `_RISERVA_REGISTRATA.sub(r"\1", …)` prima di `_GRAVITA_IN_SEZIONE`.
- **Preesistente, fuori delta**: `^\W*FINDING` con re.M cresce col quadrato su righe fatte di soli segni. Contesto: `scripts/bot_esito.py:448`, dove `decidi` impiega già 16 s con 20.000 righe «-». La copia a `scripts/bot_esito.py:713` aggiunge circa 7 s. Da tracciare come lavoro successivo, non blocca.

**Rischi esplicitamente esclusi**
- Non ho verificato una run vera del workflow verifica-bot su GitHub (pubblicazione del titolo del check sull'head) né `gasmerge --auto` contro l'API vera: c'erano solo i finti dei test.
- Non ho rilanciato la suite degli hook né `handoff_check`: il delta non li tocca.
- bash non provato su macOS.
- Il corpus vero dei verdetti APPROVATO puliti è minuscolo (2 casi), quindi il tasso di «decide l'operatore» sui testi puliti futuri non è stimabile.

**Memoria**: ho aggiunto la riga #923-CN e 2 lezioni a `/tmp/claude-0/s/503663808920/scratchpad/w7a/.claude/agents/memoria_revisore.md`. Commit c8c14c1e nel worktree, fatto con `commit_memoria_revisore.sh` e `CLAUDE_PROJECT_DIR` puntato al worktree. Il diff staged è intatto (sha256 1b175876… prima e dopo). `/home/user/Gas` non toccato. File di lavoro della review (corpus, script dei mutanti): `/tmp/claude-0/s/503663808920/scratchpad/rev923/`.

### Review #924-CN (diff staged sostituito, mai committato)

## VERDETTO: APPROVATO CON RISERVE

Review #924-CN: solo il delta che chiude le riserve della #923-CN. Diff staged nel worktree `/tmp/claude-0/s/503663808920/scratchpad/w7a`, ramo `claude/coda-notte-voce7a`, sopra cd36f02f: 2 file, +66/−13. Lo sha256 del diff è 7598d687 e non è cambiato dopo il commit della memoria. Indice uguale al working tree.

**Elementi del diff esaminati**

- `scripts/bot_esito.py:709`: `_APRE_FINDING` = `^[^\w\n]*FINDING:`.
  - Rischio: che trovi una riga FINDING diversa da `^\W*FINDING:`.
  - Ragionamento: `\W*` si ferma al primo carattere di parola, quindi trova una F solo se quella riga, prima della F, ha solo segni. È la stessa riga che trova `[^\w\n]*`, e la prima trovata è la stessa.
  - Prova: su 300.000 testi casuali, 0 differenze di `m.end()`. `_dopo_finding == _dopo_finding_lineare` su tutti.
  - Esito: ok.
- `scripts/bot_esito.py:728`: `_RIAPRE_FINDING.search(sezione, coda.start())` al posto dello slicing.
  - Rischio: con `pos`, il `^` di re.M vale solo sui veri inizi di riga.
  - Ragionamento: la coda di `_CODA_NON_FINDING` comincia sempre con `^`, quindi `coda.start()` è un inizio di riga e il `^` vale lì in tutte e due le forme. In quel punto nessuna delle due trova niente, perché il primo carattere di parola è N, R o `_`. Dopo, gli inizi di riga sono gli stessi.
  - Prova: fuzz di 300.000 testi, 0 differenze. Risposta alla tua domanda: sì, è equivalente.
  - Esito: ok.
- `scripts/bot_esito.py:757`: `_RISERVA_REGISTRATA.sub` sulla sezione e sulla coda (R-923CN-4).
  - Rischio: un «prima no, ora sì» non voluto.
  - Corpus di 1243 testi veri (review del bot PR 100-440 e commenti di verifica esterna), forzando APPROVATO e finding [] su tutti: solo #268 passa a «sì» (il caso voluto), 0 «prima sì, ora no». #153 e #268 restano «consentito».
  - Effetto collaterale: anche un'etichetta dentro la parentesi di una R- non conta più («R-12-1 (V-2 del bot)»). È la stessa cosa che fa `_gravita_nel_testo`. «R-V-1 (ALTA)» blocca ancora (R-316-3).
  - **Accetto la R-923CN-4**: una riserva registrata di un'altra PR non è un finding V-x di questa PR (CLAUDE.md §10), e la parità con R-161-1 è coerente.
  - Esito: ok.
- `scripts/bot_esito.py:698`: `_ETICHETTA_FINDING` con `[ \t]{0,3}`.
  - Rischio: che non restringa soltanto.
  - Il costo è lineare: «V» + 20.000 spazi, merge_autonomo da 2,0 s a 0,018 s.
  - Ma vedi R-924CN-1.
  - Esito: riserva.
- `scripts/bot_esito.py:705`: `_RISERVA_A_PAROLE`.
  - Costo: «nota»/«gravità» + 20.000 spazi in 0,016 s, lineare. Sul corpus non toglie nessun «sì».
  - Gli altri due rischi (regressioni, mutanti) sono coperti da prove e da R-924CN-2.
  - Esito: ok.
- `tests/test_unit_verifica_bot.py:2053`: i casi di R-923CN-2 e R-923CN-3 uccidono i mutanti «senza maiuscole nude», «senza `_RISERVA_A_PAROLE`», «senza gravità a parole», «senza U+FE63» e «senza U+FF0D».
  - Esito: ok.
- `tests/test_unit_verifica_bot.py:2087`: `test_tempo_lineare`.
  - Esito: riserva (R-924CN-2).

**Prove**

- Pytest su una copia dell'indice (bot + gasmerge): 981 passed. Il tuo conteggio torna.
- Mutanti: 7 uccisi su 15.
  - Uccisi: sub sulla coda tolta, gravità cercata solo nella sezione, `_RISERVA_A_PAROLE` tolta, gravità a parole tolta, U+FE63 tolto, U+FF0D tolto, maiuscole nude tolte.
  - Sopravvivono: elencati in R-924CN-2.

**Riserve**

- **R-924CN-1 BASSA: la nuova `_ETICHETTA_FINDING` non solo restringe.** Errore mio: la forma `[ \t]{0,3}` l'ho proposta io nella #923 senza controllarla.
  - Rispetto a cd36f02f diventano «sì» testi che prima erano «no»:
    - «FINDING:\n- V 1: nota» (spazio non separabile)
    - «V - 1» (spazio sottile)
    - «V\n1»
    - «V -\n1»
    - 4 o più spazi tra lettera e numero
  - Su 200.000 testi casuali sono 226 casi. Il vecchio `\s*` copriva ogni spazio Unicode e l'a capo, `[ \t]` no.
  - Correzione: `\s{0,3}` al posto dei due `[ \t]{0,3}`.
    - Resta lineare: 1M spazi o spazi non separabili in 0,01 s.
    - 981 passed.
    - Corpus identico (solo #268 passa a sì, 0 «prima sì, ora no»).
    - Fuzz: da 226 a 6 casi, tutti con 4 o più spazi.
  - Da aggiungere i test «V 1» e «V\n1».
- **R-924CN-2 BASSA: `test_tempo_lineare` prova in pratica solo l'etichetta.**
  - I mutanti `_APRE_FINDING` e `_RIAPRE_FINDING` riportati a `^\W*` sopravvivono (981 passed).
  - Motivo: il caso 2 mette le righe di segni DOPO il `FINDING:` iniziale. Il commento a `tests/test_unit_verifica_bot.py:2084` dice «prima» ed è sbagliato. Inoltre nessun caso ha una coda NON VERIFICATO.
  - Una regressione dell'etichetta (`\s*` con 1M spazi) non fa fallire il test: lo appende per ore. `ci.yml` non ha `timeout-minutes`, quindi vale il default di 6 ore.
  - Correzione: N fra 30.000 e 50.000 (forma vecchia 6-17 s contro 1-2 ms) e testi messi dove la regex vecchia scandisce davvero:
    - `"VERIFICA…\n" + "-\n"*30_000 + "x"` (senza FINDING:)
    - `"…FINDING:\nnessuno\nNON VERIFICATO:\n" + "-\n"*30_000 + "x"`
    - chiamando solo `_sezione_finding`, non merge_autonomo, dove domina il costo preesistente.
  - Sopravvivono anche tre mutanti più permissivi:
    - `_RISERVA_A_PAROLE.search(sezione)`: manca un caso «NON VERIFICATO: riserva minore …»;
    - U+FE58 tolto;
    - spazi `{0,1}`.
- **R-924CN-3 COSMETICA (costo): `_RISERVA_REGISTRATA` gira due volte in più.** La regex è preesistente (`scripts/bot_esito.py:427`) ed è quadratica su «R-» ripetuto, ma ora gira altre due volte in `scripts/bot_esito.py:757`.
  - Con 20.000 coppie «R-»: merge_autonomo da 8,2 s a 23,7 s; decisione totale (decidi 16,7 s + merge) da 25 s a 40 s.
  - Stesso ordine di decidi, quindi non è un collo di bottiglia nuovo, e resta fail-closed.
  - Correzione: una sola sub sul testo dopo FINDING e poi il taglio, come già fa `_gravita_nel_testo` (`scripts/bot_esito.py:445`). La sub non attraversa mai il taglio, quindi il risultato è lo stesso. Con l'occasione si toglie anche il doppio `_APRE_FINDING`/`_dopo_finding_lineare`.
  - Tutte le regex nuove, da sole, sono lineari (misurate).
- **COSMETICHE**
  - Il nome `_GRAVITA_IN_SEZIONE` è stantio: ora si applica a tutta la coda.
  - «gravità: bassa» (con i due punti) resta «sì». Era «sì» anche prima, quindi non è una regressione. Se si vuole chiudere: `gravit[àa][^\w\n]{0,5}(?:bassa|cosmetica|minore)`, limitata e quindi lineare.
- **Preesistente, da tracciare insieme alla tua**: `^\W*FINDING` in `_gravita_nel_testo` (decidi 17 s su coda + 20.000 righe di segni) e `_RISERVA_REGISTRATA` su «R-»×N (decidi 16,7 s con 20.000 coppie).

**Rischi esclusi (non verificati)**

- Pubblicazione reale del titolo del check nel workflow GitHub e `gasmerge --auto` sulla PR vera: non si possono riprodurre qui, e `scripts/gasmerge.sh` non è nel delta.
- Corpus fermo alle PR 100-440 (quello della #923): verdetti più recenti non riscaricati.
- Comportamento su VPS e Mac: non riproducibile.
- La PR tocca la macchina del bot, quindi uscirà neutral e il merge lo decide comunque l'operatore.

**Memoria**

- Aggiunta la riga #924-CN e due lezioni in `/tmp/claude-0/s/503663808920/scratchpad/w7a/.claude/agents/memoria_revisore.md`.
- Committata con `scripts/commit_memoria_revisore.sh` (f47b64da). Diff staged intatto (sha256 7598d687).

**File di lavoro**

- Sonde e confronti: `/tmp/claude-0/s/503663808920/scratchpad/rev924/s/corpus.py`, `/tmp/claude-0/s/503663808920/scratchpad/rev924/s/sonde.py`, `/tmp/claude-0/s/503663808920/scratchpad/rev924/s/equiv.py`, `/tmp/claude-0/s/503663808920/scratchpad/rev924/s/fuzz.py`
- Tempi: `/tmp/claude-0/s/503663808920/scratchpad/rev924/s/tempi.py`
- Mutanti: `/tmp/claude-0/s/503663808920/scratchpad/rev924/s/muta.py`
- Variante con la correzione: `/tmp/claude-0/s/503663808920/scratchpad/rev924/be_fix.py`

### Review #925-CN (commit 58cd1e74)

## VERDETTO: APPROVATO CON RISERVE

Review #925-CN. Oggetto: il diff staged nel worktree `/tmp/claude-0/s/503663808920/scratchpad/w7a` (ramo `claude/coda-notte-voce7a`, HEAD f47b64da): 2 file, +100/−21, sha256 del diff 07cf1fcf…, identico prima e dopo la review. Ho letto CLAUDE.md (sezioni 5, 8, 9, 10), le parti di `reports/stato_progetto.md` che servivano (con grep) e la memoria del revisore (lezioni su regex, mutanti e corpus, applicate).

**Elementi del diff esaminati**
1. `scripts/bot_esito.py:700`: `_ETICHETTA_FINDING`, cioè `\s*(?:[trattini]\s*)?`. Rischi: linguaggio diverso da cd36f02f, costo quadratico. Esito **ok**.
   - Perché è equivalente: col trattino entrambe sono `\s*D\s*`; senza trattino `\s*\s*` è uguale a `\s*`.
   - Prova esaustiva su 48,4 milioni di stringhe fino a 8 caratteri (V, spazio, NBSP, a capo, -, U+FF0D, 1, x, _): gli span di finditer sono identici alla forma di cd36f02f con la classe estesa.
   - Seconda prova su 813.000 stringhe fino a 5 caratteri, con tab, U+2009, U+2013, U+FE58 ed é: rispetto a cd36f02f cambia solo con FE58/FE63/FF0D, cioè l'allargamento voluto. Su 300.000 testi casuali: 0 differenze.
   - Tempi: 1M spazi 0,051 s; 500k spazi + «-» + 500k spazi 0,029 s; «V »×300k 0,024 s; «B» + 1M a capo 0,029 s; 1M NBSP 0,037 s.
2. `scripts/bot_esito.py:722`: `_taglio_coda`, con `_RIAPRE_FINDING.search(dopo, coda.start())`. Rischio: `^` con pos diverso dallo slicing. Esito **ok**: la coda parte sempre a inizio riga, oppure a 0 di `dopo`. Il mutante «senza parità R-316-1» muore.
3. `scripts/bot_esito.py:764`: una sola passata di `_RISERVA_REGISTRATA`, divisa al taglio. Rischio: una sostituzione a cavallo del taglio. Esito **ok**.
   - Non può succedere: al taglio c'è uno tra `*_#> ` oppure «N», quindi `\s*` non arriva mai a una «(».
   - Fuzz su 300.000 testi, 152.000 dei quali tagliati: `coda == sub(dopo)` sempre.
   - Costo su «R-»×20k: 15,8 s (7,6 s dentro `_gravita_nel_testo`), contro 8,0 s di cd36f02f e 23,7 s della #924. Quindi due passate, non tre. Resta fail-closed: se il tempo scade il check non viene pubblicato e la PR resta ferma.
4. `scripts/bot_esito.py:769`: la sostituzione avviene prima del controllo dell'etichetta. Esito **riserva** (R-925CN-1).
5. `tests/test_unit_verifica_bot.py:2104`: `test_tempo_lineare`. Rischio: un test che non fallisce, o che appende la CI. Esito **ok** per i casi 1, 3 e 4; **riserva** sul caso 2 (R-925CN-3).
   - Con il codice vecchio i casi 1, 3 e 4 durano 7,9 s, 10,7 s e 5,5 s.
   - I mutanti «forma vecchia», «APRE `^\W*`» e «RIAPRE `^\W*`» muoiono in 15, 16 e 11 s. Nessuna CI appesa.
6. `tests/test_unit_verifica_bot.py:2062`: i casi di R-924CN-1. Esito **ok**: uccidono `[ \t]{0,3}`, `\s{0,3}`, la forma senza `\s*` prima o dopo il trattino, quelle senza FE58, FE63 o FF0D, e quella col trattino obbligatorio.
7. `tests/test_unit_verifica_bot.py:2086`: `test_riserva_registrata_non_conta` (caso #268). Esito **ok**: uccide il mutante «sezione senza sub».

**Prove**
- Test: 990 passed, sia nel worktree sia nella copia.
- Mutanti: 26, più un controllo letale che muore. Ne muoiono 20.
- Corpus vero (1243 testi di rev923): rispetto a cd36f02f cambia solo #268, che diventa sì. Nessun caso «prima sì, ora no».
- Fuzz di `merge_autonomo`, cd36f02f contro il diff staged, 300.000 testi con R-id e parentesi:
  - 1923 casi «prima sì, ora no»: sono le restrizioni volute.
  - 856 casi «prima no, ora sì», tutti dovuti alla sostituzione R-161-1: 840 hanno la gravità nella parentesi (è R-923CN-4, già accettata); 16 hanno un'etichetta nella parentesi (è R-925CN-1).
  - 0 casi per altre cause.

**Riserve**
- **R-925CN-1 (BASSA)**, `scripts/bot_esito.py:769`: la sostituzione R-161-1 sulla sezione cancella anche le etichette che stanno dentro la parentesi di una riserva.
  - Testi che su cd36f02f davano no e ora danno sì, cioè merge autonomo: «FINDING:\n- R-12-3 (V-1 MEDIA): bug nuovo», «R-12-3 (vedi V-1)», «R-12-3 (V-1 BASSA)», «nota senza FINDING: R-12-3 (V-1)».
  - Su quei testi `decidi` dà già APPROVE: il problema lì è preesistente.
  - Correzione proposta e provata come sola restrizione: cercare l'etichetta sul testo grezzo (`dopo[:taglio]`, oppure `testo` quando manca la riga FINDING); la sostituzione resta per le gravità e per le parole.
  - Risultati della correzione: su 300.000 testi casuali 0 casi «staged no, correzione sì» (260 il contrario); #268 resta sì; corpus uguale al diff staged; «R-12-3 (V-1 MEDIA)» torna no.
  - Mi era sfuggita nella #924: avevo messo tutti i casi con parentesi in un solo gruppo.
- **R-925CN-2 (BASSA)**: 6 mutanti sopravvivono. Per ognuno ho trovato e provato un testo che lo uccide.
  - Tre lasciano passare di più:
    - (a) `scripts/bot_esito.py:719` «None diventa testo»: il testo viene tagliato alla coda anche senza la riga FINDING. Lo uccide «…APPROVATO\nnota\nNON VERIFICATO: V-1 da vedere», che deve dare False.
    - (b) Senza `not[ae]` in `_RISERVA_A_PAROLE`. Lo uccide «FINDING:\n- nota minore: x», che deve dare False.
    - (c) Senza `re.I` in `_RISERVA_A_PAROLE`. Lo uccide «FINDING:\n- Riserva minore: x», che deve dare False.
  - Tre bloccano di più:
    - (d) RIAPRE senza pos. Lo uccide «FINDING: nessuno\n- FINDING aggiuntivi: nessuno\nNON VERIFICATO: V-3 del bot», che deve dare True.
    - (e) Nessuna sostituzione nel ramo senza FINDING. Lo uccide «Nessun rilievo. R-12-3 (BASSA, preesistente) resta.», che deve dare True.
    - (f) Nessuna sostituzione nella coda. Lo uccide «FINDING: nessuno\nNON VERIFICATO: R-12-3 (BASSA, preesistente)», che deve dare True.
- **R-925CN-3 (COSMETICA)**, `tests/test_unit_verifica_bot.py:2098`:
  - Il caso NBSP 20k+20k, con la forma vecchia, dura 2,05–2,16 s contro un tetto di 2 s: non distingue il vecchio dal nuovo. Con 40k+40k dura 7,97 s.
  - Il commento in `tests/test_unit_verifica_bot.py:2093` dice «da 6 a 17 s», ma ho misurato 7,9 / 2,2 / 10,7 / 5,5 s.
  - `_sezione_finding` (`scripts/bot_esito.py:732`) non ha più chiamanti in produzione. I casi 1 e 2 potrebbero passare da `merge_autonomo` (0,035 s), così il test prova il percorso vero.

**Problemi preesistenti, fuori da questo diff (da tracciare, come dici tu)**
- `decidi` dà APPROVE su «R-12-3 (V-1 MEDIA)» (regola R-161-1).
- `^\W*FINDING` in `_gravita_nel_testo` e `_dopo_finding` è quadratica.
- `_RISERVA_REGISTRATA` è quadratica su «R-» ripetuto.

**Coerenza col progetto**: gas.py non è toccato. Non c'è slicing della cronologia (gli slicing sono su stringhe) né simulazione di tool. A parte R-923CN-4 (accettata) e R-925CN-1, la modifica rende soltanto più stretta la decisione di merge autonomo. Nessuna nuova strada per un'eccezione, e il comportamento resta fail-closed. La PR tocca la macchina del bot, quindi il check sarà neutral e il merge lo decide l'operatore.

**Cosa non ho verificato e perché**
- Tempi sul runner GitHub: ho misurato solo qui, con 4 CPU. Il caso 2 è al limite proprio per questo.
- Corpus non riscaricato: ho usato i testi raccolti per la #923 (PR 100-440 e 396 commenti).
- Caratteri che sembrano lettere latine (Ｖ-1 a larghezza piena, В cirillica): danno sì come su cd36f02f, quindi non è una regressione, ma non li ho approfonditi.
- `scripts/gasmerge.sh` non l'ho riletto, perché questo diff non lo tocca.

**Memoria**: aggiunta la riga #925-CN e 2 lezioni in `/tmp/claude-0/s/503663808920/scratchpad/w7a/.claude/agents/memoria_revisore.md`. Commit f539336c nel worktree, fatto con `scripts/commit_memoria_revisore.sh 925-CN "APPROVATO CON RISERVE"`: contiene solo quel file. Il diff staged è intatto (sha256 07cf1fcf…, identico prima e dopo).

Script e prove sono in `/tmp/claude-0/s/503663808920/scratchpad/rev925/s/`:
- `equiv.py` e `equiv6.py`: equivalenza della regex
- `tempi.py` e `tempi_test.py`: tempi
- `fuzz.py`: fuzz di `merge_autonomo`
- `sonde.py`: sonde a mano
- `prop.py`: prova della correzione proposta per R-925CN-1
- `killers.py`: i testi che uccidono i mutanti vivi
- `taglio.py`: la sostituzione divisa al taglio
- `muta.py`: i mutanti

L'esito dei mutanti è in `/tmp/claude-0/s/503663808920/scratchpad/rev925/muta.out`.

### Review #926-CN (commit ca40e7f3)

## VERDETTO: APPROVATO CON RISERVE

Review #926-CN. Riguarda il delta staged che chiude le riserve della #925-CN. Ramo `claude/coda-notte-voce7a` nel worktree `/tmp/claude-0/s/503663808920/scratchpad/w7a`, base 58cd1e74. Il diff tocca 2 file (+51/−20). Lo sha256 del diff è 7c9eb0e0…, uguale prima e dopo la review. Indice e albero coincidono, `--check` è pulito, nel diff non ci sono caratteri Cf né CR.

**Elementi del diff esaminati**

- `scripts/bot_esito.py:764`: l'etichetta ora si cerca su `dopo[:taglio]` così com'è, e la coda resta la stessa stringa di 58cd1e74.
  - Rischio: il delta allarga la regola invece di restringerla.
  - Esito: ok. A ragione: la sostituzione R-161-1 toglie solo `\s*(…)` dopo un R-id che finisce in cifre, quindi può togliere etichette ma non crearne. Una corrispondenza a cavallo del punto tagliato esiste già nel testo grezzo.
  - Col mio fuzz (300k testi con R-id, parentesi, «(V-1 MEDIA)», trattini Unicode, NBSP, sezioni):
    - 0 casi «nuovo sì, 58cd1e74 no»;
    - 823 casi «58cd1e74 sì, nuovo no», cioè le restrizioni volute.
  - Corpus vero (1243 testi): 0 differenze in entrambi i versi, #268 resta sì.
- `scripts/bot_esito.py:761`: nel ramo senza riga FINDING la sezione è il testo grezzo e la coda il testo con le riserve registrate tolte.
  - Rischio: perdere il caso R-925CN-1 senza FINDING, o perdere la parità R-161-1.
  - Esito: ok. «nota: R-12-3 (V-1)» dà no; «Nessun rilievo. R-12-3 (BASSA, preesistente) resta.» dà sì.
- `scripts/bot_esito.py:767`: decisione finale (etichetta sulla sezione, gravità e parole sulla coda).
  - Rischio: il costo. «R-»×20k impiega 15,6 s con FINDING e 19,0 s senza, contro 15,5 e 19,2 s di 58cd1e74: invariato e preesistente. `_sezione_finding` non ha più riferimenti nei file tracciati (git grep).
  - Esito: ok.
- `tests/test_unit_verifica_bot.py:2075` e `tests/test_unit_verifica_bot.py:2106`: casi di R-925CN-1 e R-925CN-2, e il nuovo test `test_pulito_resta_consentito`.
  - Rischio: i mutanti vivi della #925 restano vivi.
  - Esito: ok. Ho rilanciato i mutanti cancellando `__pycache__` a ogni giro. Muoiono tutti i 6 vivi della #925 (None → testo, senza not[ae], senza re.I, RIAPRE senza pos, niente sub nel ramo senza FINDING, niente sub nella coda). Muoiono anche i 6 nuovi del delta: sezione con sub (la forma di 58cd1e74), ramo None con sub o vuoto, coda senza sub su uno dei due lati, etichetta cercata nella coda.
- `tests/test_unit_verifica_bot.py:2126`: test del tempo dell'etichetta, fatto passare da `merge_autonomo`.
  - Rischio: un test che non distingue la forma lenta da quella veloce (R-925CN-3).
  - Esito: ok. In pytest la forma vecchia `\s*[…]?\s*` fallisce su entrambi i casi (7,5 e 8,4 s). La forma nuova impiega 0,03 e 0,06 s.
- `tests/test_unit_verifica_bot.py:2137`: test del tempo sulle righe di soli segni (`_dopo_finding_lineare` + `_taglio_coda`).
  - Esito: ok. Il mutante APRE `^\W*` arriva a 10,9 s sul caso 1. RIAPRE `^\W*` arriva a 5,2 s sul caso 2 (misure in parallelo). Le forme nuove impiegano 0,001 s.
  - Il commento dice che la parte preesistente resta quadratica: è vero, `merge_autonomo` intero su quei testi impiega 42,8 e 21,4 s.

Prove: 999 passed (verifica_bot + gasmerge) nel venv indicato.

**Riserve**

- **R-926CN-1 (BASSA)**: è un buco di test sul codice della fetta, non di questo delta, e mi era sfuggito dalla #922 alla #925. Restano vivi 2 mutanti che rendono il merge autonomo più permissivo. Con entrambi i testi sotto `decidi` dice APPROVE, il codice staged dice no e il mutante dice sì. Un caso in più ciascuno in `test_con_riserve_o_dubbi_decide_l_operatore` li uccide.
  - (a) Alternativa delle gravità tra parentesi tolta in `scripts/bot_esito.py:705`. Testo che lo uccide: `"VERIFICA ESTERNA #1 — APPROVATO\nFINDING:\n- titolo stantio (cosmetica)"`.
  - (b) `_senza_invisibili` tolto in `scripts/bot_esito.py:751`. Testo che lo uccide: `"VERIFICA ESTERNA #1 — APPROVATO\nFINDING:\n- V​-1: nota"`.
  - Il mutante «senza `_gravita_nel_testo`» sopravvive anche lui, ma nei fatti è equivalente: su 200k testi approvati da `decidi`, 0 differenze.
- **COSMETICA**: lo «0 casi nuovo sì, cd36f02f no» dichiarato vale solo sul generatore dell'agente. Col mio escono 214 casi, tutti dovuti alla riserva registrata con la gravità in parentesi (R-923CN-4, accettata nella #924): con la parentesi tolta anche cd36f02f dice sì. Nel report va scritto così: «0 oltre all'allargamento R-923CN-4 accettato».

**Rischi esclusi (non verificati)**

- Comportamento sul workflow GitHub reale (check pubblicato dalla App del bot, titolo letto da `gasmerge --auto`): non riproducibile qui, e il delta non tocca quella parte.
- Il corpus vero arriva solo fino alla PR 440 e ai commenti di verifica esterna raccolti per la #923: testi più recenti non sono coperti.
- Non ho lanciato la suite completa `tests/`, solo verifica_bot e gasmerge: il delta tocca solo `bot_esito.py` e il suo test.

**In sintesi:** le tre riserve della #925 sono chiuse. Resta solo R-926CN-1 (BASSA): due casi di test da aggiungere, oppure da segnare in `stato_progetto.md` se chiudi la fetta così. Oltre a quella c'è solo la cosmetica sul testo del report.

Memoria aggiornata con la riga #926-CN e 2 lezioni, committata da sola in 144f6b1f. HEAD del worktree ora è 144f6b1f e il diff staged è intatto (stesso sha256). Script delle prove: `/tmp/claude-0/s/503663808920/scratchpad/r926/fuzz.py`, `/tmp/claude-0/s/503663808920/scratchpad/r926/mutanti.py`, `/tmp/claude-0/s/503663808920/scratchpad/r926/vivi.py`.

### Review #928-CN (commit 66d3ffb7)

## VERDETTO: APPROVATO

Review #928-CN. Oggetto: il diff in stage del worktree `/tmp/claude-0/s/503663808920/scratchpad/w7a`, ramo `claude/coda-notte-voce7a`, sopra ca40e7f3. È 1 file, +3/−0. L'impronta sha256 del diff staged è 0d632d4f, uguale prima e dopo la review. Ho letto le tre fonti obbligatorie: CLAUDE.md §5, la riga della voce 7a in reports/stato_progetto.md e la memoria fino alla #926-CN.

**Elementi esaminati:**
- `tests/test_unit_verifica_bot.py:2085` — aggiunge il caso «FINDING:\n- titolo stantio (cosmetica)», che deve dare False.
  - Rischio: che non uccida il mutante «alternativa della gravità tra parentesi tolta» di `scripts/bot_esito.py:705`.
  - Prova su una copia del worktree, con `__pycache__` cancellato e `PYTHONDONTWRITEBYTECODE=1`: il mutante fallisce SOLO su `verdetto42`, cioè questo caso.
  - Coi test di HEAD lo stesso mutante sopravvive: 999 passed.
  - Esito: ok.
- `tests/test_unit_verifica_bot.py:2086` — aggiunge il caso «FINDING:\n- V​-1: nota», che deve dare False.
  - Rischio: che non uccida il mutante «`_senza_invisibili` tolto» in `merge_autonomo`, a `scripts/bot_esito.py:751`.
  - Il mutante fallisce SOLO su `verdetto43`, cioè questo caso. Coi test di HEAD sopravvive: 999 passed.
  - Esito: ok.
- Contesto: in `scripts/bot_esito.py:705` e `scripts/bot_esito.py:751` il codice non è cambiato. Ho controllato che i due casi passino sul codice vero e non vincolino un comportamento diverso da quello già voluto.
  - Bot + gasmerge: 1001 passed, contro 999 prima.
  - Le righe oltre i 100 caratteri non violano nessuna regola: non c'è un linter configurato e il file ne ha già 56.
  - Esito: ok.

R-926CN-1 è chiusa: muoiono entrambi i mutanti che avevo trovato vivi, e ciascuno solo per il suo caso nuovo. Nessuna nuova riserva.

**Cosa NON ho verificato:**
- La CI su GitHub e il check `verifica-bot` della PR #446: qui non ho rete verso GitHub.
- I file in `reports/` modificati e non in stage: sono fuori dall'oggetto, come da incarico. Tra questi c'è `reports/stato_progetto.md`, che dà ancora R-926CN-1 come aperta: va aggiornato nei report di fine fetta.
- Non ho rianalizzato le riserve preesistenti delle review #922–#926 (crescita quadratica di `^\W*FINDING` e di `_RISERVA_REGISTRATA`; lista nera come limite dichiarato): il delta non le tocca.

**Memoria:**
- Ho aggiunto la riga #928-CN in coda a `/tmp/claude-0/s/503663808920/scratchpad/w7a/.claude/agents/memoria_revisore.md`.
- L'ho committata con `scripts/commit_memoria_revisore.sh` lanciato dal worktree, con `CLAUDE_PROJECT_DIR` puntato al worktree. Senza, lo script avrebbe committato in /home/user/Gas.
- Commit c1be2a34 «chore(revisore): memoria review #928-CN — APPROVATO»: contiene solo il file di memoria. Il diff in stage è intatto (stessa impronta 0d632d4f) e i report non in stage sono invariati.
- /home/user/Gas non l'ho toccato: HEAD resta 66312fe5.

Nota sulla numerazione: in questo worktree l'ultima riga prima della mia era #926-CN. Non esiste una #927-CN qui né su origin/main, che ha solo le #926–#929-MV. Ho usato #928-CN come mi hai chiesto.

Ho lasciato una copia di lavoro per i mutanti in `/tmp/claude-0/s/503663808920/scratchpad/mut928`, con `bot_esito.py` già ripristinato, e lo script in `/tmp/claude-0/s/503663808920/scratchpad/mut928_run.sh`. Si possono cancellare.

### Review #929-CN (merge di main, commit 0b6408f0)

## VERDETTO: APPROVATO

Review #929-CN. Ho controllato il merge in corso di origin/main 94f01b80 nel ramo claude/coda-notte-voce7a (PR #446, HEAD 66d3ffb7, punto di partenza comune 078a32af), nel worktree /tmp/claude-0/s/503663808920/scratchpad/w7a. Ci sono 33 file in stage. Il merge è ancora aperto (MERGE_HEAD presente) e non ho fatto nessun commit.

Elementi esaminati:
- `scripts/bot_esito.py:694` — è il titolo del check «merge autonomo consentito», usato a `scripts/bot_esito.py:902`. Rischio: che il merge lo abbia perso o cambiato. Il file l'ha toccato solo il ramo, e nell'indice è uguale a HEAD byte per byte. Esito: ok.
- `scripts/gasmerge.sh:325` — è il blocco di `--auto` quando il titolo non è quello del merge autonomo. Stesso rischio, stessa prova: file solo del ramo, uguale a HEAD. La stringa è identica a quella di bot_esito. Esito: ok.
- `CLAUDE.md:17` e `CLAUDE.md:75` — è l'unico file, oltre alla memoria, toccato da tutti e due i lati. Rischio: che l'auto-merge abbia perso una delle due modifiche. Confrontando l'indice con HEAD resta solo il punto (5) «comandi da copiare» che viene da main. Confrontando l'indice con MERGE_HEAD resta solo la frase della voce 7a nel §10. Entrambe ci sono. Nessun test legge il testo di CLAUDE.md. Esito: ok.
- `.claude/esecutore_richieste.md:36` (contesto, viene da main) — l'esecutore di main mergia con `gh api -X PUT …/merge` e non passa da `gasmerge --auto`. Rischio: che il nuovo controllo sul titolo blocchi i merge che l'operatore ha autorizzato col comando MERGIA firmato. Non succede. `modules/sviluppo/esiti.py:69` cita bot_esito.py solo in un commento, senza importarlo. Esito: ok.

Controllo file per file: i 31 file toccati solo da main sono identici a MERGE_HEAD; quelli toccati solo dal ramo sono identici a HEAD; non c'è nessun file fuori dai due lati; l'indice è uguale alla cartella di lavoro.

Memoria del revisore: il file unito è esattamente la base più le righe nuove di main più le righe nuove del ramo (#922-CN–#926-CN, #928-CN), con 0 marcatori di conflitto e nessuna riga persa. Il numero #927-CN manca perché è la review fatta sul ramo claude/coda-notte-voce9, non è una perdita del merge.

Prove che ho rilanciato sull'albero unito:
- verifica_bot + gasmerge + handoff_check + hooks: 1260 passed, come avevi dichiarato.
- cassetta + esecutore + gate + crm: 1411 passed.

Cosa NON ho verificato:
- I file reports/ in stage sono ancora le versioni di main. La loro riscrittura nel commit di fine-task (righe del ramo sopra quelle di main in stato_progetto, bacheca e coda_notte) non l'ho vista e va controllata in quel commit.
- tests/test_unit_kernel.py (si lancia col suo runner, non con pytest) non l'ho rilanciato: è identico a main e il kernel non importa nessun file del ramo.
- CI e bot sul commit di merge non sono ancora disponibili.

Memoria: in coda a /tmp/claude-0/s/503663808920/scratchpad/w7a/.claude/agents/memoria_revisore.md ho aggiunto la riga `#929-CN — 2026-12-10 — APPROVATO — …` più una lezione: con un merge che porta un altro percorso di merge, controllare che non passi dallo script cambiato. Il file è in stage con `git add` e non è committato, perché c'è MERGE_HEAD.

sha256 del diff staged dopo la mia modifica (`bash scripts/hash_diff_staged.sh`): `3583dcd4382c94d602430791f0f0b5b8fba750b010d5ba6e9d7a3f861787b746`. Prima della mia riga era 88f61218….

Nota: per i confronti ho scritto il file /tmp/claude-0/s/503663808920/scratchpad/main.txt (elenco dei file cambiati da main). Se ne esisteva già uno con quel nome, l'ho sovrascritto. Gli altri file temporanei li ho cancellati.

## §5 DELTA TEST DEL MOTORE

Nessuna modifica a gas.py/tests/ del kernel (`tests/test_unit_kernel.py` non toccato). Suite della macchina del bot e di gasmerge, `python -m pytest -q tests/test_unit_verifica_bot.py tests/test_unit_gasmerge.py`, main `078a32af` → ramo:

```
main:  923 passed
ramo:  1001 passed
```

Altre suite: `tests/test_unit_hooks.py` + `tests/test_unit_handoff_check.py` 259 passed col diff della #922-CN; dopo il merge di main, bot + gasmerge + handoff-check + hook 1260 passed (e il revisore #929-CN: cassetta + esecutore + gate + crm 1411 passed). Mutante: i test nuovi di gasmerge col gasmerge.sh di main → 10 falliti (8 casi «con riserve» mergiavano). Rispetto a cd36f02f nessun allargamento del merge autonomo oltre a quello accettato R-923CN-4 (riserve già registrate, parità con `_gravita_nel_testo`).

## §6 STATO CI

Check sulla testa precedente `90a68e25`, letti via `gh api repos/Gasss23/Gas/commits/90a68e25…/check-runs` alla scrittura:

```
verifica-bot: neutral | sì del bot sulla macchina del bot: decide l'operatore (check verifica-bot: neutral)
handoff-check: success | 
unit-suite: in_progress | 
```

- Da `56894504` a `144f6b1f`: nessuna run (pushati con `ca40e7f3`). `ca40e7f3`: CI failure (handoff-check, l'handoff era quello di main), `verifica-bot` failure (BOCCIATO, chiuso dal fine-task di `90a68e25`).
- `c1be2a34`, `66d3ffb7`, `0b6408f0`: nessuna run (pushati con `90a68e25`). `90a68e25`: come sopra.
- `42e59c3f` (secondo merge di main) e commit di fine-task: run non ancora disponibile alla scrittura dell'handoff (si pushano insieme).

## §7 RISERVE APERTE

- R-926CN-1 chiusa (#928-CN). Riserve del bot su ca40e7f3 (V-1 MEDIA, V-2 e V-3 BASSE) chiuse dal fine-task di `90a68e25`.
- Verifica esterna su 90a68e25: V-1 MEDIA chiusa dal secondo merge di main; V-2 BASSA (lista nera) e V-3 BASSA (`.gas_history.json`) aperte, in `reports/stato_progetto.md`.
- **Preesistente** BASSA: in `scripts/bot_esito.py` `^\W*FINDING` (`_dopo_finding`, `_gravita_nel_testo`) e `_RISERVA_REGISTRATA` crescono col quadrato su testi patologici; `decidi` dà APPROVE su «R-12-3 (V-1 MEDIA)» (R-161-1). Fail-closed. Tracciata in `reports/stato_progetto.md`.
- **Limite dichiarato**: `merge_autonomo` è una lista nera; la prosa libera senza parole chiave passa (il campo strutturato `finding` resta la fonte).
- Cosmetica #926-CN recepita: «0 casi oltre all'allargamento R-923CN-4 accettato» (§5).

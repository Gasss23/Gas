# HANDOFF — Dossier di fine sessione

**Sessione:** 2026-12-06 — Notte: resoconto dopo l'arresto duro e messaggio del mattino che dice cosa è successo (sotto-chat di M1, parte 2). Ramo `claude/r7-r9-resoconto-arresto`, da main 078a32af.

---

## §0 DECISIONI UMANE RICHIESTE

1. Merge della PR #444 (https://github.com/Gasss23/Gas/pull/444). Numero e URL presi dalla risposta JSON di `gh api -X POST repos/Gasss23/Gas/pulls` (GraphQL non disponibile in questa sessione). Il merge lo fa M1, secondo CLAUDE.md §10. `verifica-bot` è in `startup_failure` dal 4-12 (Actions policy da configurare, diagnosi di M1): la PR aspetta il bot.
2. Cambio di un invariante di sicurezza: un riassunto filtrato della risposta del modello entra nel messaggio Telegram del mattino. Regole dell'operatore riferite da M1 il 6-12 (riassunto solo per compiti non contaminati, filtro deterministico, niente etichetta «non verificato»); scritte in docstring di `modules/notte/notte.py` e in `reports/setup_notte.md`. Se l'operatore vuole la regola anche in un'altra fonte (CLAUDE.md, file di decisioni), va aggiunta.
3. Riserve BASSE di #923 (§7): accettarle per il merge o chiedere una fetta che le chiuda.

Riserve della PR #436 (handoff sostituito da questo) riportate in `reports/stato_progetto.md` (regola 3 di `reports/lavoro_parallelo.md`).

---

## §1 SCOPE & ESITO FETTE

- **Fetta 1 — Resoconto dopo l'arresto duro del giro di notte** (R7, V-3 bot #408): `FATTA` (commit `e017d2ea`, review #921-R7). Riserve #921 chiuse in `5743d5f5`.
- **Fetta 2 — Messaggio del mattino che dice cosa è successo** (richiesta dell'operatore, priorità di M1): `FATTA` (commit `5743d5f5`, review #922-R7; filtro rinforzato in `1c41a5e8`, review #923-R7).
- **Voci R7 «lista dei lavori ricorrenti» e «tetti di tempo duri»**: `SALTATA — già su main` (#399, #402, #408, #427).
- **Voci R9 piccole** (R-202-2, R-204-1, ramo d'eccezione di `rifletti`): `DEFERITA — priorità data da M1 al messaggio del mattino`.

---

## §2 GIT DIFF --STAT (sessione)

```
 .claude/agents/memoria_revisore.md |  10 ++++++++
 modules/notte/notte.py             | 366 ++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++-------------------------
 reports/diff_sessione.md           |  18 ++++++++------
 reports/handoff.md                 |  n/d
 reports/setup_notte.md             |  20 +++++++++++++--
 reports/stato_progetto.md          |   4 +++
 reports/ultimo_report.md           |  33 ++++++++++++++-----------
 tests/test_unit_notte.py           | 486 +++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++
```

NB: regola «n/d» — il conteggio di `reports/handoff.md` non è misurabile mentre lo si scrive, quindi la sua riga dice `n/d` e la riga di totale è tolta. Gli altri conteggi vengono da `git -c core.quotePath=false diff --cached --stat=400 078a32affc40873eb200f7a02a9432fed2c6cd1d` coi report in stage.

## §3 GIT LOG --ONELINE (sessione)

```
1c41a5e8 Notte: filtro del riassunto rinforzato (NFKC, domini Unicode, @menzioni, /comandi, lettere non latine, segno […], ingresso limitato) e riserve #922 chiuse; review #923-R7 APPROVATO CON RISERVE (solo BASSE)
6927440f chore(revisore): memoria review #923 — APPROVATO CON RISERVE
5743d5f5 Notte: messaggio del mattino che dice cosa è successo (esito a parole, strumenti, consumo di Claude, riassunto filtrato solo per compiti puliti del forte) e riserve #921; review #922-R7 APPROVATO CON RISERVE
11700b38 chore(revisore): memoria review #922 — APPROVATO CON RISERVE
e017d2ea R7: resoconto dopo l'arresto duro del giro di notte (V-3 bot #408) — ultimo_giro.md minimo coi compiti finiti e avviso INTERROTTO che li elenca; review #921-R7 APPROVATO CON RISERVE
931a2d6c chore(revisore): memoria review #921 — APPROVATO CON RISERVE
```

NB: il commit di fine-task che contiene questo file non compare in questo log, per costruzione.

## §4 VERDETTO DEL REVISORE (per commit motore)

Tre commit del motore, tre verdetti integrali, incollati come li ha restituiti il revisore. Una prima review #922 su una versione superata (con l'etichetta «non verificato») è stata interrotta da me prima del verdetto, perché M1 aveva cambiato la regola: nessun verdetto prodotto, nessuna riga in memoria.

### Commit `e017d2ea` — review #921-R7

## VERDETTO: APPROVATO CON RISERVE

Review #921-R7 (chat R7). Ramo `claude/r7-r9-resoconto-arresto` sopra 078a32af. Diff STAGED: 3 file, +296/−17, sha256 del diff 68dc7e33…, uguale prima e dopo il commit della memoria. Indice uguale al working tree.

Letture obbligatorie fatte: CLAUDE.md (sezioni 1, 5, 8, 9 e 10), `reports/stato_progetto.md` (voci R7 fetta 4 bis e V-3 bot #408) e la memoria del revisore (lezioni R7 da #866 a #896, in particolare #889, #891 e #895).

**Elementi del diff esaminati**

1. `modules/notte/notte.py:1107` — `_riepilogo_arresto` copia `esiti` e `avvisi` con `list()`, che è atomica sotto il GIL. Controlla `riepilogo_scritto` sotto il lock della guardia e scrive su disco fuori dal lock. Ogni errore è intercettato e loggato e la funzione ritorna `(fatti, False)`.
   - Rischi esaminati: corsa col giro, stallo, §9.
   - I dict di `esiti` non cambiano dopo l'append: `ripreso` viene messo prima della riga 1309 e `_aggiorna_lavoro` non li tocca.
   - Il giro tiene il lock solo per assegnazioni banali, mai durante I/O. Non c'è un lock dentro l'altro.
   - Nel thread del timer `stato` resta None, quindi niente SQLite.
   - Esito: **ok**.
2. `modules/notte/notte.py:1152` e `modules/notte/notte.py:1163` — il timer di sicurezza ATTESA_AVVISO_DURO_S viene armato PRIMA della scrittura del resoconto, quindi copre sia il disco sia la rete.
   - Il join della fine giro (ATTESA_AVVISO_DURO_S + 30, alla riga 1374) resta più lungo del timer di sicurezza.
   - Sonda in processo separato con timer veri:
     - scrittura «.arresto» appesa → rc 1 a 33 s dal timer di sicurezza, con la riga sullo stderr;
     - invio Telegram appeso → rc 1 a 33 s, file scritto.
   - Esito: **ok** sul codice, **riserva** sul test (R-921R7-2).
3. `modules/notte/notte.py:693` e `modules/notte/notte.py:739` — `componi_messaggio_interrotto` usa solo nome dal catalogo (validato da `_NOME_RE`, massimo 40 caratteri), OK/KO, numero di tool e durata. Oltre TELEGRAM_MAX_CHARS ripiega sui soli conteggi.
   - Sonda: la «RISPOSTA DEL MODELLO» sta nel file su disco (come nel riepilogo normale) ma non nel messaggio.
   - Mutanti «risposta nel messaggio» ed «errore nel messaggio» uccisi.
   - Esito: **ok**.
4. `modules/notte/notte.py:791` — `_scrivi_atomico` ha un suffisso opzionale. Il default "" lascia invariate le altre scritture (in_corso, stato_lavori). Il timer usa «.arresto», quindi due scritture insieme non si mescolano mai nello stesso file. Esito: **ok**.
5. `modules/notte/notte.py:1337` — il giro mette `riepilogo_scritto = True` dopo aver scritto il riepilogo completo.
   - Codice corretto. Sonda: con il timer fatto scattare da `_lezioni_in_attesa`, cioè dopo la scrittura, il file resta quello COMPLETO.
   - Nessun test però lo protegge: col mutante `pass` passano tutti i 257 test e il riepilogo minimo sovrascrive quello completo.
   - Esito: **riserva** (R-921R7-1).
6. `tests/test_unit_notte.py:3182` — round-trip agentico col kernel vero (§7): due tool call nel primo compito (ruoli user, assistant, tool, assistant, tool, assistant), il secondo compito appeso fa scattare il tetto duro. Controlla file, messaggio, `in_corso.json` e `stato_lavori`. Esito: **ok**.
7. Contesto: i test esistenti che leggono `inviati[0][3]` catturano con `lambda *a, **kw`. L'indice 3 resta TETTO_DURO_NOTTE e i nuovi argomenti sono keyword, quindi sono compatibili (`tests/test_unit_notte.py:2900`). Esito: **ok**.
8. `reports/setup_notte.md:77` — 5 minuti corrispondono a MARGINE_DURO_S = 300 e il testo citato corrisponde a TETTO_DURO_NOTTE. Esito: **ok**.

**Prove eseguite** (sulla copia dell'indice in scratchpad, venv Python 3.13)
- `test_unit_notte`: 257 passed. Gate + manutenzione: 883 passed.
- `git diff --check` pulito, 0 caratteri Cf/Cc nelle righe aggiunte. Nessun chiamante esterno delle funzioni toccate.
- Wall of Shame: nessuno slicing della history, nessuna simulazione di tool nel codice di produzione. Guardrail §8 non toccati.
- Sonde in processo separato, con timer veri e os._exit vero:
  - **normale**: rc 1 a tetto + margine, `ultimo_giro.md` minimo col primo compito e l'avviso dell'arresto, messaggio con «Compito fermato a metà: appeso», «appeso» rimasto in `in_corso.json`;
  - **disco che rifiuta** (`ultimo_giro.md` è una cartella): rc 1, messaggio senza rimando al file, warning `IsADirectoryError`;
  - **scrittura appesa** e **invio appeso**: rc 1 dal timer di sicurezza.
- Mutanti: 13 uccisi su 17.

**Riserve**
- **R-921R7-1 BASSA (test)**: il legame giro → guardia non è coperto da nessun test.
  - Sopravvive il mutante «il giro non segna `riepilogo_scritto`» (`modules/notte/notte.py:1337`): nel caso reale il riepilogo minimo sovrascrive quello completo, perdendo stato del mattino e lavori ricorrenti.
  - Sopravvive anche il mutante `avvisi=[]` nel `guardia.update` (`modules/notte/notte.py:1265`).
  - Il test a `tests/test_unit_notte.py:3293` mette il flag a mano.
  - Correzione: un test nel flusso vero, col timer fatto scattare da `_lezioni_in_attesa`, che verifichi «## Lavori ricorrenti» ancora nel file. Più un controllo, nel round-trip, che un avviso del giro (per esempio quello del budget) sia nel resoconto.
- **R-921R7-2 BASSA (test)**: nessun test fissa l'ordine «armo del timer di sicurezza → resoconto → avviso».
  - Sopravvive il mutante che chiama `_riepilogo_arresto` prima dell'armo. In produzione, con un disco appeso e un compito appeso insieme, il processo resterebbe appeso.
  - `tests/test_unit_notte.py:2997` registra solo armato/avviso/fermo, con una guardia vuota che non scrive niente.
  - È la stessa lezione di #895 («registrare i passi»).

**Note cosmetiche** (non bloccanti)
1. La docstring di `_giro_scaduto` dice ancora «testo fisso «INTERROTTO»» (`modules/notte/notte.py:1140`).
2. Con il disco appeso l'avviso Telegram si perde (sonda: nessun messaggio, rc 1). Il compromesso «disco prima della rete» va bene, ma il limite non è dichiarato.
3. Se `os.replace` fallisce resta in `.gas_notte` il temporaneo `.ultimo_giro.md.tmp.<pid>.arresto`, con dentro il testo del modello (comportamento già esistente di `_scrivi_atomico`). Il test a `tests/test_unit_notte.py:3305` fallisce prima di crearlo.
4. `compito_fermato` viene riletto dopo la scrittura (`modules/notte/notte.py:1165`): in una finestra stretta file e messaggio possono nominare compiti diversi.
5. Il test a `tests/test_unit_notte.py:3324` patcha `os.replace` per tutto il processo. È lo stesso schema che il bot #427 aveva contestato per `os.write`; qui è innocuo.
6. Nessun test fissa che il rimando a `ultimo_giro.md` resti anche nei soli conteggi, cioè proprio quando serve di più.

**Rischi esplicitamente esclusi**
- Comportamento sul Mac sotto launchd e invio Telegram reale: non riproducibili qui. Le sonde usano un `invia_notifica` finto e un kernel finto appeso.
- `claude -p` reale durante l'arresto: limite R-866R7-1 già dichiarato.
- Filesystem di rete o disco lento reale: simulato solo con una scrittura appesa.
- Suite del kernel non rilanciata: `gas.py` non è toccato; ti fidi del tuo 1225 PASS 0 FAIL.

**Memoria**: riga `#921-R7` e una lezione nuova (un flag scritto da un thread e letto da un altro va provato nel flusso vero, non messo a mano nel test) aggiunte in coda a `/home/user/Gas/.claude/agents/memoria_revisore.md` e committate da sole con `scripts/commit_memoria_revisore.sh` (commit 931a2d6c). Il diff staged è rimasto intatto (sha256 68dc7e33 uguale).

File e strumenti delle prove:
- sonde: `/tmp/claude-0/s/783638956785/scratchpad/mut/sonda.py`, `/tmp/claude-0/s/783638956785/scratchpad/mut/sonda_flag.py`
- mutanti: `/tmp/claude-0/s/783638956785/scratchpad/mut/muta.py`
- copia dell'indice: `/tmp/claude-0/s/783638956785/scratchpad/r7idx`

### Commit `5743d5f5` — review #922-R7

## VERDETTO: APPROVATO CON RISERVE

Review #922-R7. Diff staged su `claude/r7-r9-resoconto-arresto` sopra e017d2ea: 3 file, +424/−26, sha256 del diff f1eb7590 (dopo il commit della memoria non è cambiato). Prima della review ho letto CLAUDE.md (§5, §8, §10), `reports/stato_progetto.md` (le voci R7) e la memoria del revisore.

**Elementi del diff esaminati**

1. `modules/notte/notte.py:407` — `riassunto_compito` restituisce un testo solo se il compito è riuscito, la risposta viene da `claude-cli` e `contaminato is False`. Rischio: perimetro più largo di quello deciso dall'operatore. Esito **ok**: il perimetro è più stretto del deciso (solo il cervello forte, coerente con CLAUDE.md §2) ed è dichiarato in docstring e in setup_notte. Il mutante «contaminato assente = pulito» viene ucciso.
2. `modules/notte/notte.py:344` — `_compito_contaminato` usa `_finestra_e_contaminata` sull'intera cronologia, più `_pin_non_fidato` e `_pin_non_fidato_visto`. Rischio: un segno che dice «pulito» quando non lo è. Esito **ok**: segno assente o in errore → contaminato (mutanti uccisi). Il riepilogo di compressione è coperto da R-203-1 a gas.py:2542. `claude -p` gira con `--tools ""` (brains/claude_cli.py:572), quindi niente letture fuori dagli eventi di Gas. Il calcolo avviene prima della riflessione (`modules/notte/notte.py:484`, mutante ucciso).
3. `modules/notte/notte.py:363` — `_RIASS_URL` riconosce domini solo con lettere `[a-z]` ASCII. Rischio: link cliccabili che passano. Esito **riserva**, vedi R-922R7-1.
4. `modules/notte/notte.py:394` — le frasi con una parola-spia vengono scartate senza lasciare traccia. Rischio: riassunto ingannevole. Esito **riserva**, vedi R-922R7-2.
5. `modules/notte/notte.py:925` — oltre il limite di Telegram il messaggio perde prima i riassunti, poi resta coi soli conteggi. Esito **ok**: i mutanti «niente passo intermedio» e «passo intermedio coi riassunti» vengono uccisi.
6. `modules/notte/notte.py:736` — `_consumo_forte` usa le funzioni di gas.py; un conto illeggibile vale None, cioè forte fermo (fail-closed confermato a gas.py:1445). Esito **ok**. Mutante vivo «`usato is None` col forte spento» (cosmetico).
7. Riserve di #921:
   - `tests/test_unit_notte.py:3362` chiude R-921R7-1: il timer parte da `_lezioni_in_attesa` dopo la scrittura vera, e i mutanti «riepilogo_scritto mai messo» e «guardia senza avvisi» ora vengono uccisi.
   - `tests/test_unit_notte.py:3388` chiude R-921R7-2: il mutante «resoconto prima dell'armo del timer di sicurezza» viene ucciso.
   - Cosmetiche 1, 2, 4 e 6 chiuse.
8. `tests/test_unit_notte.py:3434` — round-trip §7 col kernel vero: due chiamate a strumenti, poi la risposta, con la sequenza dei ruoli verificata. Esito **ok**.
9. Wall of Shame: nessuno slicing della cronologia (si passa la storia intera) e nessuna simulazione di strumenti nel codice di produzione. Esito **ok**.

**Test (eseguiti da me su una copia dell'indice)**: notte 274 passed; crm, dotenv, esecutore, gate, manutenzione e sottofondo 1410 passed; kernel 1225 PASS, 0 FAIL. Mutanti: 15 uccisi su 26.

**Riserve**

- **R-922R7-1 MEDIA, da chiudere prima del merge.** Il filtro lascia passare cose che Telegram rende cliccabili, contro la regola «toglie link e URL… comandi». Provato con `filtra_riassunto`:
  - domini con lettere sosia o non latine: «p» + U+0430 (a cirillica) + «ypal.com», un dominio greco «.com», un dominio cirillico «.рф» passano intatti;
  - @menzioni a inizio parola: «Il supporto e @evil_support_bot oggi.» passa (`modules/notte/notte.py:365` vuole un carattere prima della @);
  - comandi del bot: «/clear» e «/notte» passano, e un tocco li manda al bot di Gas (/clear cancella la conversazione);
  - forme a larghezza piena: passano, perché manca la normalizzazione NFKC.

  Rimedio: NFKC per primo; lettere solo latine (o una regex dei domini che accetti anche Unicode); togliere i pezzi `@\w+` e `/\w+` a inizio parola; un test senza parole-spia per ciascun caso.
- **R-922R7-2 MEDIA.** Le frasi tolte in silenzio possono ribaltare il senso: «Il pagamento di Rossi non e arrivato. Tutto il resto e in ordine.» diventa «Tutto il resto e in ordine.». Se il filtro svuota tutto il riassunto, il messaggio non lo dice. In più le parole-spia sono larghissime (pag, invi, esegu, verific, contatt, apri, sistema): frasi normali come «Ad aprile…», «La pagina…» o «Ho eseguito…» spariscono. Rimedio: un segno visibile dove si è tolto qualcosa («[…]») e una riga fissa quando il riassunto viene svuotato.
- **R-922R7-3 BASSA.** I rischi residui NON sono dichiarati, né nella docstring del modulo né in `reports/setup_notte.md`. Vanno scritti:
  - inviti in forma imperativa non coperti, propri di Gas: «Approva la 7.», «Mergia la PR 12», «Annulla la richiesta 5.», «Accetta…»;
  - numeri scritti in lettere o separati da «/» («333-12 / 34-567» passa);
  - URL scritti a parole;
  - il segno usato è quello del cancello (UNTRUSTED_INPUT_TOOLS), non l'allowlist più severa della riflessione (`_TOOL_OUTPUT_FIDATO`, R-200-1);
  - i nomi dei lead presi dal blocco di memoria ora possono arrivare su Telegram, mentre il messaggio del mattino era «solo numeri, mai nomi».
- **R-922R7-4 BASSA, test.** Restano verdi i mutanti che tolgono `_RIASS_URL`, `_RIASS_EMAIL`, `_RIASS_IBAN`, `_RIASS_CODICI`, `_RIASS_BLOCCHI` o il passaggio sulla categoria C: ognuno dei 9 testi malevoli di `tests/test_unit_notte.py:3483` contiene anche una parola-spia, che fa cadere la frase comunque. Resta verde anche `esito["provider"] = "claude-cli"` fisso a `modules/notte/notte.py:463`: la regola «solo il forte» è provata solo sulla funzione pura, mai passando da `_esegui_compito` con una risposta pulita di un modello non forte. Non è provato da solo nemmeno `_pin_non_fidato_visto`.
- **R-922R7-5 BASSA.** Le regex lavorano sull'intera risposta e sono quadratiche: «a.»×16000 (32k caratteri) richiede 10,0 s, «a-»×16000 10,6 s, «1.»×16000 6,6 s. Rimedio: tagliare l'ingresso (2-4k caratteri) prima delle regex, tanto il riassunto è al massimo di 300.
- **COSMETICHE.**
  - `tests/test_unit_notte.py:3516` non contiene nessun riassunto (`ricorda` contamina): prova la riga «Ha letto contenuti esterni», non i riassunti.
  - L'assert `"non verificato)" not in testo` distingue maiuscole e minuscole, e la riga finale contiene «NON verificato)».
  - «Ha letto contenuti esterni» compare anche quando la contaminazione viene dal blocco di memoria o dall'errore fail-closed.
  - La docstring di `componi_messaggio_interrotto` (modules/notte/notte.py:861) dice «come il messaggio del mattino», che ora ha i riassunti.
  - Il mutante «compito riletto» non ha un test.
  - Le cosmetiche 3 e 5 di #921 (temporaneo «.arresto», os.replace patchato) restano aperte.

**Rischi esclusi (cosa NON ho verificato)**
- Come i client Telegram rendono cliccabili domini IDN, @menzioni e /comandi l'ho dedotto dal funzionamento noto di Telegram, non l'ho provato: qui non c'è un client né un bot configurato. Le sonde riguardano solo il testo prodotto dal filtro.
- Non ho controllato se un compito notturno vero sul Mac passa da `claude-cli` con GAS_SOLO_OPUS acceso: non è riproducibile in dev.
- Non ho controllato come si comporta `_pin_non_fidato` con il blocco di memoria vero, cioè con un DB coi contatti.

**Memoria**: riga contatore #922-R7 più 3 lezioni (filtri in OR da provare stadio per stadio; entità cliccabili di Telegram; omissioni che ribaltano il senso). Committata con `scripts/commit_memoria_revisore.sh` (11700b38). L'indice del diff sotto review non è stato toccato.

File:
- /home/user/Gas/modules/notte/notte.py
- /home/user/Gas/tests/test_unit_notte.py
- /home/user/Gas/reports/setup_notte.md
- /home/user/Gas/.claude/agents/memoria_revisore.md
- Sonde e mutanti: /tmp/claude-0/s/783638956785/scratchpad/rev922b/sonda_filtro.py, /tmp/claude-0/s/783638956785/scratchpad/rev922b/sonda_filtro2.py, /tmp/claude-0/s/783638956785/scratchpad/rev922b/sonda_tempi.py, /tmp/claude-0/s/783638956785/scratchpad/rev922b/mutanti.py

### Commit `1c41a5e8` — review #923-R7

## VERDETTO: APPROVATO CON RISERVE

Review #923-R7: diff staged del ramo `claude/r7-r9-resoconto-arresto` sopra 5743d5f5. Tocca 3 file (+158/−35). Impronta sha256 del diff: 4ebd4137.

Letture obbligatorie fatte: CLAUDE.md (sezioni 1, 5, 8, 9 e roadmap), `reports/stato_progetto.md` letto in modo mirato, `.claude/agents/memoria_revisore.md` con le lezioni #921 e #922.

**Cosa ho verificato**
- Test: 295 passed su una copia esatta dell'indice (`git checkout-index`), in `/tmp/claude-0/s/783638956785/scratchpad/r923/copia`.
- Sonde in `/tmp/claude-0/s/783638956785/scratchpad/r923/sonde.py`: circa 40 casi, avversari e legittimi.
- Mutanti in `/tmp/claude-0/s/783638956785/scratchpad/r923/mutanti.py`: 21 provati, 13 uccisi.
- Tempi con caratteri che NFKC espande, in `/tmp/claude-0/s/783638956785/scratchpad/r923/espansioni.py`.

**Elementi del diff esaminati**
1. `modules/notte/notte.py:415`: prende i primi 4000 caratteri, poi applica NFKC.
   - Rischio: tetto dell'ingresso aggirabile.
   - Esito: riserva R-923R7-4.
2. `modules/notte/notte.py:395`: `_solo_latino` scarta le frasi con lettere di altri alfabeti.
   - Rischio: sosia (lettere che sembrano altre) e invisibili.
   - Esito: riserva R-923R7-1 sul meccanismo, R-923R7-3 sui test.
   - Provato: il sosia cirillico è scartato. Con la funzione disattivata, «Сlicca qui.» (С cirillica) passa e tutta la suite resta verde.
3. `modules/notte/notte.py:371`: domini con lettere Unicode.
   - Rischio: domini cliccabili che restano nel testo.
   - Esito: ok su «caffè-sicuro.it», «banca.éu», «t．me/abc» e «xn--…».
   - Ma «banca。it» (U+3002) passa: riserva R-923R7-1.
   - Il mutante «di nuovo ASCII» resta vivo: R-923R7-3.
4. `modules/notte/notte.py:373` e `modules/notte/notte.py:374`: `\S*@\S*` e `(?<!\w)/\S+`.
   - Rischio: @menzioni e /comandi cliccabili su Telegram.
   - Esito: ok. Tolti «@evil_support_bot», «/clear», «(/notte)» e «／clear» (grazie a NFKC). Restano «e/o» e «3/4».
   - Il lookbehind non ha test (cosmetica).
5. `modules/notte/notte.py:381`: parole-spia ristrette.
   - Rischio: falsi negativi.
   - Esito: riserva R-923R7-2.
   - Restano come volevi: «Il pagamento di Rossi non è arrivato.», «aprile», «contatti salvati», «Ho verificato i conti».
6. `modules/notte/notte.py:425`: segno TOLTO, senza doppioni consecutivi, e `""` se resta solo TOLTO.
   - Rischio: senso ribaltato in silenzio.
   - Esito: ok. «Il bonifico di Rossi non è arrivato. Tutto ok.» diventa «[…] Tutto ok.».
   - L'invio usa `invia_notifica` senza parse_mode, quindi «[…]» o «[Rossi](» non possono diventare link.
7. `modules/notte/notte.py:640`: riga «Riassunto tolto tutto dal filtro».
   - Rischio: compare nei casi sbagliati.
   - Esito: ok nel codice. È raggiungibile solo con contaminato False, perché il ramo prima prende tutto il resto.
   - Ma sono vivi i mutanti «senza controllo del provider» e «senza controllo della risposta» (cosmetica).
8. `tests/test_unit_notte.py:3632`: provider non forte che passa da `_esegui_compito`.
   - Esito: ok. È il round-trip agentico richiesto da CLAUDE.md §7.
   - Non controlla però che la riga «tolto tutto» manchi.
9. `reports/setup_notte.md:78`: rischi residui dichiarati.
   - Esito: ok, coerenti con la docstring.
   - Contesto verificato: `gas.py:2552` usa `UNTRUSTED_INPUT_TOOLS` e `gas.py:1051` è `_TOOL_OUTPUT_FIDATO`. L'affermazione «un write_file non contamina» è giusta.

**Wall of Shame e sezione 9**: niente tagli della cronologia (il `[:RIASSUNTO_INGRESSO_MAX]` taglia una stringa). Niente output di tool simulato: `_KGratuito` è un kernel finto solo nei test. `filtra_riassunto` cattura ogni eccezione, scrive un `logging.warning` e ripiega su `""`. Il cap di 10 iterazioni e `_get_window` non sono toccati.

**Stato delle riserve #922**
- R-922R7-1, R-922R7-2, R-922R7-3, R-922R7-5: chiuse nel meccanismo.
- R-922R7-4: chiusa solo in parte (vedi R-923R7-3).
- Cosmetiche #922: chiuse.

**Riserve nuove (tutte BASSE)**

Il rischio è basso perché il testo arriva solo da Opus, in un turno che non ha letto contenuti esterni: il filtro è una difesa in più.

- **R-923R7-1 BASSA**: `_solo_latino` non ferma i sosia latini né i segni combinanti invisibili.
  - Passano «Pɑga ora.» (U+0251) e «ᴄlicca qui.» (U+1D04).
  - Passa anche «Cli᠋cca qui.» con U+180B, un carattere di categoria Mn che `rendi_visibili` non mostra: su Telegram si legge «Clicca qui.».
  - Passa «banca。it» (U+3002, che NFKC lascia com'è); se Telegram lo renda un link non l'ho verificato.
  - Correzione proposta: dopo NFKC scartare ogni carattere di categoria M (gli accenti italiani sono già composti); accettare solo lettere con base NFD in ASCII; trattare U+3002 come punto.
- **R-923R7-2 BASSA**: con le radici ristrette passano le forme col pronome attaccato, che prima venivano prese.
  - Passano: «Pagalo oggi.», «Contattalo domani.», «Aprilo stasera.», «Verificalo», «Eseguilo», «Esegua lo script.».
  - Proposta: aggiungere `(?:l[aio]|gli|ne)?` senza «le» dopo «apri», per non prendere «aprile».
  - Le date con «/» ora spariscono in silenzio: «Prossima scadenza: 15/12/2026.» diventa «Prossima scadenza: .».
  - Con `{0,3}` sparisce anche «12 - 15 - 20».
  - Tolte per eccesso, ma il «[…]» resta visibile: «Fatture pagate», «operazioni eseguite», «persone contattate».
- **R-923R7-3 BASSA**: i test non provano `_solo_latino` né il dominio Unicode da soli.
  - I casi cirillici e greci a `tests/test_unit_notte.py:3591` e `tests/test_unit_notte.py:3593` hanno tutti un dominio che l'URL toglie comunque, quindi i due stadi si coprono a vicenda.
  - Restano vivi i mutanti «senza `_solo_latino`» e «`_RIASS_URL` di nuovo ASCII».
  - Servono due casi: «Сlicca qui.» con С cirillica e senza dominio, e «Il sito caffè-sicuro.it è nuovo.».
- **R-923R7-4 BASSA**: il tetto dei 4000 caratteri sta prima di NFKC, che può allungare il testo.
  - «㏂» (U+33C2) × 4000 diventa «a.m.» × 4000: 2,1 s a compito, contro 0,13 s senza espansione. Con 10 compiti si arriva a circa 21 s.
  - Il test a `tests/test_unit_notte.py:3623` non copre il caso.
  - Correzione: tagliare di nuovo dopo la normalizzazione.

**Cosmetiche**
- Vivi senza test: firm, autorizz, effettu, le radici ristrette verific/esegu, il lookbehind di `_RIASS_COMANDI`, i due controlli della riga «tolto tutto».
- `modules/notte/notte.py:103` è lunga 126 caratteri.
- NFKC cambia «…» in «...» nel testo che resta.
- «Sig.ra» viene tolto come dominio: c'era già prima.

**Rischio escluso**: non ho verificato come Telegram rende davvero «banca。it», U+180B e i sosia latini. Non c'è un client Telegram nell'ambiente e non ho fatto chiamate esterne: la gravità è stimata, non misurata. Non ho rilanciato le suite kernel, gate, manutenzione e sottofondo: il delta non tocca `gas.py` e nessun altro file usa il filtro (controllato con grep).

**Memoria**
- Riga contatore #923-R7 e 3 lezioni aggiunte a `/home/user/Gas/.claude/agents/memoria_revisore.md`.
- Committata con `scripts/commit_memoria_revisore.sh` (commit 6927440f, solo quel file); il diff staged sotto review è rimasto intatto.

## §5 DELTA TEST DEL MOTORE

- `tests/test_unit_notte.py`: 248 passed su main 078a32af → 295 passed su `1c41a5e8` (+47: round-trip agentico col kernel vero per l'arresto e per il messaggio, ordine dell'arresto, flusso vero del riepilogo, 9 testi malevoli, 16 casi stadio per stadio del filtro, consumo del forte, contaminazione fail-closed).
- `tests/test_unit_kernel.py`: `=== RIEPILOGO: 1225 PASS, 0 FAIL ===` (invariato; `gas.py` non toccato).
- `tests/test_unit_gate.py`, `tests/test_unit_manutenzione.py`, `tests/test_unit_sottofondo.py`: 1098 passed.
- Ambiente: venv Python 3.13 in questo container (la CI usa 3.11). Nessun FAIL fuori scope.

## §6 STATO CI

Run del ramo alla scrittura (`gh api repos/Gasss23/Gas/actions/runs?branch=claude/r7-r9-resoconto-arresto`; `gh run list` usa GraphQL, non disponibile qui):

```
47714390452	verifica-bot	completed/success	5743d5f5
47714384793	verifica-bot	completed/skipped	5743d5f5
47714380679	CI	completed/failure	5743d5f5
47711616584	CI	completed/failure	e017d2ea
```

Mappatura commit → run:
- `931a2d6c`, `11700b38`, `6927440f` (memoria del revisore): nessuna run su questi SHA (pushati insieme ad altri commit).
- `e017d2ea`: CI 47711616584 `failure`, solo per `handoff-check` (l'handoff era ancora quello della PR #436, sostituito da questo fine-task); `unit-suite` non riportato qui in dettaglio.
- `5743d5f5`: CI 47714380679 `failure` — `unit-suite` **success**, `handoff-check` failure per lo stesso motivo; `verifica-bot` 47714390452 **success** (il bot è tornato a partire) e 47714384793 `skipped`.
- `1c41a5e8`: nessuna run su questo SHA (pushato insieme al commit di fine-task).
- commit di fine-task (questo file): run non ancora disponibile alla scrittura dell'handoff.

## §7 RISERVE APERTE

- **R-923R7-1 BASSA**: sosia latini (U+0251, U+1D04) e segni combinanti invisibili (U+180B) passano `_solo_latino`; «banca。it» (U+3002) passa.
- **R-923R7-2 BASSA**: forme col pronome attaccato («Pagalo», «Contattalo», «Aprilo», «Verificalo», «Eseguilo», «Esegua») passano; date con «/» tolte in silenzio; alcune frasi normali tolte per eccesso (col «[…]» visibile).
- **R-923R7-3 BASSA**: mancano test che provino da soli `_solo_latino` e il dominio Unicode.
- **R-923R7-4 BASSA**: tetto dei 4000 caratteri prima di NFKC (circa 2 s a compito nel caso peggiore).
- Cosmetiche #923 (radici e controlli senza test, riga 103 di 126 caratteri, NFKC cambia «…» in «...», «Sig.ra» tolto come dominio) e cosmetiche 3 e 5 di #921.
- Rischi residui dichiarati in docstring e `reports/setup_notte.md`: frasi in forme non coperte, numeri e indirizzi in lettere, nomi anche dei lead nel riassunto, segno del cancello meno severo di `_TOOL_OUTPUT_FIDATO`.
- Tutte tracciate in `reports/stato_progetto.md`.

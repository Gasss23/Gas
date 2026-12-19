# HANDOFF — Dossier di fine sessione

**Sessione:** 2026-12-18 — Bot Telegram come servizio launchd sul Mac

---

## §0 DECISIONI UMANE RICHIESTE

1. Merge della PR #503 (https://github.com/Gasss23/Gas/pull/503) secondo CLAUDE.md §10.
2. Dopo il merge, sul Mac: chiudere il bot acceso a mano, `git pull` in `~/Gas`, `bash scripts/telegram/installa.sh`.

---

## §1 SCOPE & ESITO FETTE

- **Fetta 1 — Plist `com.gas.telegram` senza segreti**: `FATTA`
- **Fetta 2 — `installa.sh`, `spegni.sh`, `LEGGIMI.md`**: `FATTA`
- **Fetta 3 — Un solo bot per cartella (lucchetto)**: `FATTA`
- **Fetta 4 — SIGTERM come Ctrl-C, ExitTimeOut 120 s**: `FATTA`
- **Fetta 5 — CI e perimetro di review**: `FATTA`
- **Prova sul Mac con launchctl vero**: `DEFERITA — dopo il merge, sul Mac`

---

## §2 GIT DIFF --STAT (sessione)

BASE = e1388d9b (merge-base con main dopo il merge del 19-12, «Mergia tutte» dell'operatore).

```
 .claude/agents/memoria_revisore.md      |  10 +++++++++
 .claude/perimetro_review.txt            |   1 +
 .github/workflows/ci.yml                |   3 ++-
 .gitignore                              |   2 ++
 modules/telegram/bot.py                 | 100 +++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++--
 reports/diff_sessione.md                |  19 +++++++++++------
 reports/handoff.md                      | n/d
 reports/stato_progetto.md               |  10 ++++-----
 reports/ultimo_report.md                |  39 +++++++++++++++++++++-------------
 scripts/telegram/LEGGIMI.md             |  35 +++++++++++++++++++++++++++++++
 scripts/telegram/com.gas.telegram.plist |  50 ++++++++++++++++++++++++++++++++++++++++++++
 scripts/telegram/installa.sh            | 199 +++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++
 scripts/telegram/spegni.sh              |  14 +++++++++++++
 tests/test_unit_telegram_servizio.py    | 404 ++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++
```

NB: la riga di `reports/handoff.md` porta `n/d` (il suo conteggio non è misurabile mentre si scrive) e la riga di totale è tolta (regola «n/d», decisione dell'operatore del 2026-10-24).

## §3 GIT LOG --ONELINE (sessione)

```
b6ac2f61 docs(telegram): spegnere il bot del Mac prima di quello del server, commento dell'attesa (bot #503 V-1/V-2)
b6ba1699 docs(fine-task): #503 riallineata a main e1388d9b
86c07a2c Merge origin/main e1388d9b in claude/telegram-launchd (#503)
a2c83712 docs(fine-task): handoff della #503 aggiornato davvero dopo il merge di main
396c8951 docs(fine-task): handoff della #503 dopo il merge di main (#494, #505, #504)
58578c87 Merge origin/main (#494, #505, #504) in claude/telegram-launchd
909b49fd docs(fine-task): handoff della #503 dopo il delta su lucchetto e attesa
3931bce3 fix(telegram): lucchetto nella cartella di Gas e attesa di 130 s dopo bootout
9a6d2022 docs(fine-task): report del bot Telegram come servizio launchd, PR #503
ff516ce1 Merge origin/main (#502) in claude/telegram-launchd
b63f1ac2 feat(telegram): bot Telegram come servizio launchd sul Mac
```

NB: il commit di fine-task che contiene questo file non compare in questo log, per costruzione. 396c8951 è partito con l'handoff vecchio (vedi le anomalie di `reports/ultimo_report.md`).

## §4 VERDETTO DEL REVISORE (per commit motore)

Commit b63f1ac2 (`modules/telegram/bot.py`, `scripts/telegram/`, `tests/test_unit_telegram_servizio.py`, `.github/workflows/ci.yml`, `.claude/perimetro_review.txt`): review #1018-TG sul primo diff, #1019-TG sul delta. Commit ff516ce1 (merge di origin/main 90134ecf, la #502; `modules/telegram/bot.py` toccato da entrambi i lati): review #1020-TG-merge.

Review #1018-TG:

## VERDETTO: APPROVATO CON RISERVE

Review #1018-TG, fatta nel worktree /tmp/claude-0/-home-user-Gas/bbb95bff-21f7-5fb1-9612-e74ec6e464ca/scratchpad/wttg (branch claude/telegram-launchd sopra 37ed8587). Diff staged: 10 file, +741/−4. Prima della review ho letto CLAUDE.md, reports/stato_progetto.md (le parti sul bot Telegram) e la coda di .claude/agents/memoria_revisore.md.

**Test eseguiti da me:**
- tests/test_unit_telegram_servizio.py + tests/test_unit_telegram_voce.py: 197 passati.
- tests/test_unit_notte.py: 279 passati.
- tests/test_unit_kernel.py: 1400 PASS, 0 FAIL.

I numeri tornano con quelli dichiarati dall'esecutore.

**Mutanti miei su modules/telegram/bot.py:** 3 su 4 uccisi. Ognuno ripristinato dall'index: nessun mutante residuo (`git diff` del worktree vuoto).
- uccisi: togliere il `return` del codice 3, togliere il gestore rimesso nel `finally`, flock disattivato;
- vivo: `SIG_IGN` dopo il primo SIGTERM (vedi R-1018TG-1).

**Elementi del diff esaminati:**
- scripts/telegram/com.gas.telegram.plist:21 — `/bin/sh -c` con `caffeinate -s -w $$ & exec python gas.py telegram`. Rischio esaminato: iniezione nella shell. La stringa della shell è fissa: la cartella sta solo in WorkingDirectory e la home solo nei percorsi del log. Con `exec` python tiene il PID di `$$`, quindi riceve lui il SIGTERM di launchd e caffeinate esce col bot. Nessun token né chat_id nel plist. — ok
- scripts/telegram/com.gas.telegram.plist:36 — KeepAlive SuccessfulExit=false, ThrottleInterval 30. Rischio esaminato: codice 3 (secondo bot) → nuovo tentativo ogni 30 s, come voluto; errori e getMe fallito (rete assente all'avvio) → riavvio. Ma un SIGTERM che non arriva da launchd ora dà codice 0 → R-1018TG-2. — riserva
- scripts/telegram/installa.sh:29 e scripts/telegram/installa.sh:147 — lista bianca `^[A-Za-z0-9/._ -]+$` su cartella e home prima del `sed` con delimitatore `#`. Rischio esaminato: iniezione nel sed e nell'XML. `#`, `&`, `\`, `<`, `$` e il backtick sono esclusi; lo spazio è innocuo sia nel sed sia nell'XML. — ok
- scripts/telegram/installa.sh:83 — `bot_a_mano` con `pgrep -f`, che esclude il PID del servizio e lo script stesso. — ok
- scripts/telegram/installa.sh — segreti. `valore_env` mette il valore solo in variabili tolte subito con `unset`, mai stampato; `set -x` assente. — ok
- scripts/telegram/installa.sh:154 — bootout, attesa che il servizio sparisca da `launchctl print`, poi bootstrap. Rischio esaminato: se il bot vecchio tiene ancora il lucchetto quando parte quello nuovo, il passo 5 vede «✗ gas telegram» e si ferma, anche se launchd riproverebbe da solo dopo 30 s. È un falso STOP, non un danno (BASSA, non numerata). — ok
- modules/telegram/bot.py:651 — `os.open(O_CREAT, 0o600)` + `flock(LOCK_EX|LOCK_NB)`. Rischio esaminato: race tra due processi. Il flock è atomico. Il PID scritto dopo `ftruncate` può essere letto vuoto da un secondo processo: è gestito (niente PID nel messaggio). Il descrittore non passa ai sottoprocessi (in Python i descrittori non si ereditano di default), quindi `claude -p` e `run_command` non tengono il lucchetto. Su OSError o senza fcntl il bot parte lo stesso (§9). — ok
- modules/telegram/bot.py:706 — il secondo bot esce con 3 prima di getMe. Il test a due processi veri lo prova; il mutante M1 è stato ucciso. — ok
- modules/telegram/bot.py:691 — `_esci` mette `SIG_IGN` e poi solleva KeyboardInterrupt, solo nel thread principale e solo sopra il gestore di serie. Il gestore viene rimesso nel `finally`. Rischio esaminato: stato rotto a metà turno. La storia si salva in modo atomico (gas.py:2328, `os.replace` in `_save_history`), quindi resta l'ultimo stato buono. Il solo `except BaseException` nel kernel (gas.py:3655) chiude il descrittore e rilancia l'eccezione, non la ingoia. `_chiudi_voce` viene chiamata dalla strada del Ctrl-C. Riserva: il ramo `SIG_IGN` non ha test (mutante M3 vivo). — riserva
- modules/telegram/bot.py:700 — `run_bot` resta compatibile coi chiamanti:
  - gas.py:8195 chiama `run_bot()` senza argomento e la radice resta la cartella corrente (sotto launchd è WorkingDirectory);
  - per T46/T47 (tests/test_unit_kernel.py:3085) il lucchetto viene preso prima del controllo della configurazione e il codice 1 resta;
  - i test della notte passano;
  - la radice data a `_giro_del_bot` è la stessa di prima (riga 769, invariata). — ok
- .github/workflows/ci.yml:139 — aggiunto solo un file di test al passo della voce, senza `-k`, deselezioni o `continue-on-error`: non indebolisce nulla. .claude/perimetro_review.txt:40 — aggiunto `scripts/telegram/`, il perimetro diventa solo più stretto. — ok

**Round-trip agentico, cap di 10 iterazioni, `_get_window`:** non toccati. Nessuno slicing della storia e nessuna simulazione dei tool nel diff.

**Riserve (tutte BASSE, da tracciare in reports/stato_progetto.md):**
- **R-1018TG-1**: il `SIG_IGN` dopo il primo SIGTERM (modules/telegram/bot.py:691) non ha test (mutante vivo). Serve un test con due SIGTERM di fila.
- **R-1018TG-2**: un SIGTERM che non viene da launchd (per esempio un `pkill -f "gas.py telegram"` lanciato per errore sul servizio) ora esce con 0. KeepAlive allora NON riavvia il bot fino al prossimo accesso o `kickstart`. È documentato nel plist, ma va detto all'operatore o gestito diversamente, per esempio con un codice d'uscita a parte quando il SIGTERM non arriva da bootout.
- **R-1018TG-3**: launchd manda il SIGKILL dopo ExitTimeOut, 20 s di serie. `_chiudi_voce` può aspettare la voce in corso fino a circa 2×VOCE_TIMEOUT_S + 70 s, quindi l'uscita «in ordine» può essere troncata. Il docstring di modules/telegram/bot.py:1676 lo dà per pulito. Va detto, oppure va impostato ExitTimeOut.
- **R-1018TG-4**: se l'operatore accende un bot a mano dopo l'installazione, il servizio esce con 3 ogni 30 s e scrive 3 righe in ~/Library/Logs/gas-telegram.log ogni volta (circa 0,5 MB al giorno), senza tetto.

**Rischi esclusi (non verificati):**
- Comportamento sul Mac vero: launchctl, plutil e caffeinate sono finti nei test e non riproducibili su Linux. In particolare restano da provare sul Mac: se `launchctl print` sparisce prima che il processo vecchio esca, e il valore reale di ExitTimeOut.
- La zona «firme a voce» (modules/telegram/bot.py ~1214-1560): non toccata dal diff, è nella PR #502.
- Nessun indirizzo IP nel diff.

**Memoria:** riga `#1018-TG` e una lezione nuova aggiunte in coda a .claude/agents/memoria_revisore.md del worktree e messe in stage (`git add`), senza commit come chiesto. Ora il diff staged è di 11 file.

File rilevanti:
- /tmp/claude-0/-home-user-Gas/bbb95bff-21f7-5fb1-9612-e74ec6e464ca/scratchpad/wttg/modules/telegram/bot.py
- /tmp/claude-0/-home-user-Gas/bbb95bff-21f7-5fb1-9612-e74ec6e464ca/scratchpad/wttg/scripts/telegram/installa.sh
- /tmp/claude-0/-home-user-Gas/bbb95bff-21f7-5fb1-9612-e74ec6e464ca/scratchpad/wttg/scripts/telegram/com.gas.telegram.plist
- /tmp/claude-0/-home-user-Gas/bbb95bff-21f7-5fb1-9612-e74ec6e464ca/scratchpad/wttg/.claude/agents/memoria_revisore.md

Review #1019-TG (delta):

## VERDETTO: APPROVATO CON RISERVE

Cosa ho controllato nel diff:
- `scripts/telegram/com.gas.telegram.plist:42-45`: ExitTimeOut 120 con commento (R-1018TG-3). Il rischio era che launchd uccidesse con SIGKILL il bot mentre chiude la voce in corso. Il caso peggiore dichiarato in `modules/telegram/bot.py:1679` (docstring di `_chiudi_voce`) è 2×VOCE_TIMEOUT_S + 70 s, cioè 100 s, quindi 120 lascia margine. Esito: ok.
- `tests/test_unit_telegram_servizio.py:362`: il test fa partire il gestore vero e controlla che, dopo il KeyboardInterrupt, il SIGTERM sia su SIG_IGN, poi rimette il gestore com'era (finally). Quindi il mutante M3 muore (R-1018TG-1 chiusa). Esito: ok.
- `tests/test_unit_telegram_servizio.py:380`: legge il plist con plistlib (il segnaposto CARTELLA_GAS non dà fastidio) e lo lega a `bot.VOCE_TIMEOUT_S`. Esito: riserva BASSA R-1019TG-1: i 70 s di `_send_text` sono un numero scritto a mano nel test, non una costante letta dal codice. Se il timeout di `_send_text` cresce, il test non se ne accorge.
- Contesto: in `modules/telegram/bot.py:691` c'è il SIG_IGN che il nuovo test copre. bot.py non è cambiato rispetto a #1018-TG.
- `scripts/telegram/LEGGIMI.md:28-31` («Limiti da sapere»): R-1018TG-2 (pkill → codice 0 → resta spento fino al prossimo accesso o kickstart) e R-1018TG-4 (log senza tetto con un bot acceso a mano) sono descritte in modo giusto. Il falso STOP di installa.sh sta nella riga del ramo in reports/stato_progetto.md. Restano BASSE e aperte: vanno tenute in «Riserve aperte» quando la PR si mergia.

Test: tests/test_unit_telegram_servizio.py 36 passed, rilanciati da me nel worktree.

Cosa NON ho verificato: il comportamento vero di launchd sul Mac (ExitTimeOut rispettato per un LaunchAgent dell'utente, KeepAlive, caffeinate). Non si può riprodurre su Linux: il launchctl dei test è finto. Non ho rilanciato le suite kernel e notte, perché bot.py non è cambiato dal giro #1018-TG.

Wall of Shame: nessuno slicing della history e nessuna simulazione di tool nel delta. Il cap delle 10 iterazioni e `_get_window` non sono toccati.

Memoria: riga #1019-TG aggiunta in coda a /tmp/claude-0/-home-user-Gas/bbb95bff-21f7-5fb1-9612-e74ec6e464ca/scratchpad/wttg/.claude/agents/memoria_revisore.md e messa in stage (nessun commit, come chiesto). Ora lo stage è di 11 file, +781/−4.

Review #1020-TG-merge:

## VERDETTO: APPROVATO CON RISERVE

Ho fatto la review #1020-TG-merge, solo nel worktree /tmp/claude-0/-home-user-Gas/bbb95bff-21f7-5fb1-9612-e74ec6e464ca/scratchpad/wttg. È il merge in corso di origin/main 90134ecf (#502) in `claude/telegram-launchd` (HEAD b63f1ac2, base 37ed8587). Prima ho letto CLAUDE.md (sezione 5), lo stato del progetto (sezioni toccate) e la mia memoria.

Elementi del diff esaminati:
- `modules/telegram/bot.py:700` — `run_bot` del ramo: lucchetto, poi SIGTERM trattato come Ctrl-C, poi `_giro_del_bot`, e nel `finally` ripristino del gestore e chiusura del descrittore. Rischio esaminato: righe perse o doppie nell'unione automatica di git con le modifiche della #502. Ho confrontato le sole righe +/-: `git diff HEAD` sul file in stage è identico a 37ed8587→90134ecf (#502), e `git diff origin/main` è identico a 37ed8587→b63f1ac2 (il ramo). Nessun marcatore di conflitto, nessuna funzione definita due volte, il file si analizza senza errori. Esito: ok.
- `modules/telegram/bot.py:1346` — `_INDIRIZZO_RE` della #502, usato in `_firma_a_voce` (`modules/telegram/bot.py:1427`). Rischio esaminato: il lato di main alterato dal merge. Esito: ok, il codice è identico a main.
- `tests/test_unit_telegram_servizio.py:253` — `run_bot` col lucchetto già preso deve restituire 3; poi, a lucchetto libero, parte e restituisce 1 (`tests/test_unit_telegram_servizio.py:258`). Rischio esaminato: il test del ramo rotto dalla #502. Esito: ok, il file passa.
- Altri file: `tests/test_unit_telegram_voce.py`, `reports/design_cancello.md`, handoff, ultimo_report e diff_sessione hanno diff zero rispetto a origin/main. La memoria è quella di main più le righe del ramo. Lo stato tiene la riga del ramo, mette la #502 tra le mergiate e segna la sua riga di riserve «mergiata il 18-12». Nel diff non ci sono IP diversi da 127.0.0.1. Nessuno slicing della history e nessuna simulazione di tool.

Test:
- `python tests/test_unit_kernel.py`: 1400 PASS, 0 FAIL, compresi T46, T47 e T77q su `run_bot`.
- pytest su notte, Telegram servizio e Telegram voce: 494 passed.
- Avviso: lanciato sotto pytest, test_unit_kernel.py dà 1 solo FAIL, T93a (percorso di gas_debug.log), seguito da un INTERNALERROR. Il file è uno script: chiama `sys.exit` a fine modulo, e T93a fallisce a causa del plugin di logging di pytest. Lanciato come script passa (1400/0). È un falso rosso, non una regressione del merge.

Riserva:
- COSMETICA R-1020TGM-1: in `reports/stato_progetto.md`, nella riga delle riserve della #497, c'è ancora «Chiuse dalla #502 (aperta)». Ora va scritto «mergiata».

Cosa non ho verificato:
- Il funzionamento come servizio launchd su un Mac vero: qui non si può riprodurre, è già dichiarato nella #1018-TG.
- L'intestazione «Ultimo aggiornamento» dello stato e handoff, report e diff di sessione: non li ho voluti diversi da main, perché il ramo li riscrive al fine-task.

Memoria: ho aggiunto in coda a `.claude/agents/memoria_revisore.md` la riga #1020-TG-merge e una lezione (test_unit_kernel.py va lanciato come script, non con pytest). Il file è in stage nel worktree, senza commit e senza aver lanciato commit_memoria_revisore.sh, come chiesto.

Commit 3931bce3 (delta dopo bot, verifica esterna e secondo passaggio di M1 su 9a6d2022): review #1021-TG, verdetto integrale:

## VERDETTO: APPROVATO CON RISERVE

Review #1021-TG: delta sulla PR #503 (branch claude/telegram-launchd, head 9a6d2022). Ho esaminato le modifiche in stage (5 file, +31/−3) nel worktree /tmp/claude-0/-home-user-Gas/bbb95bff-21f7-5fb1-9612-e74ec6e464ca/scratchpad/wttg. /home/user/Gas non è stato toccato.

Elementi del diff esaminati:
- `modules/telegram/bot.py:707` — senza `root_dir` il lucchetto va in `Path(__file__).resolve().parents[2]`. Rischio esaminato: che quella non sia la radice del repo. Esito: ok. Ho eseguito il comando e risponde proprio la radice del worktree: modules/telegram/bot.py → telegram → modules → repo. Con `root_dir` dato si usa quella cartella, e `root` passato a `_giro_del_bot` resta invariato. Il file `.gas_telegram.lock` è in `.gitignore` (riga 84).
- `scripts/telegram/installa.sh:158-159` — l'attesa dopo il bootout dura fino a 130 s e si regola con `GAS_TELEGRAM_ATTESA_BOOTOUT`. Rischio esaminato: iniezione tramite la variabile. Esito: ok. Il valore è tra virgolette in `seq 1 "$ATTESA_BOOTOUT"`. Con `'x;id'`, `seq` dà errore (rc=1) e non esegue nulla. Con `set -e` un errore dentro la lista del `for` non interrompe lo script: il ciclo resta vuoto, ANDATO resta «no» e lo script si ferma. Quindi si ferma in sicurezza, ma con un messaggio sbagliato (vedi la riserva 1).
- `tests/test_unit_telegram_servizio.py:389-404` — il test della radice del lucchetto. Ho rifatto io la prova col mutante (`radice_lucchetto = root`): il test fallisce, quindi il mutante è ucciso. Poi ho rimesso il file originale e lo stage non è cambiato. Il test usa un lucchetto finto, quindi non scrive nel repo vero.
- Contesto, `gas.py:8196` — l'unico chiamante senza root è `run_bot()`. Gli altri chiamanti con root usano tutti cartelle temporanee e non scrivono nel repo vero: `tests/test_unit_notte.py:1313` e `tests/test_unit_notte.py:1575` (`tmp_path`), `tests/test_unit_kernel.py:3085` e `tests/test_unit_kernel.py:3096` (`kernel_tmp().root`), `tests/test_unit_kernel.py:8211` (`mkdtemp`), `tests/test_unit_telegram_voce.py:620` e `tests/test_unit_telegram_voce.py:748` (`tmp_path`).
- `scripts/telegram/LEGGIMI.md:32-34`: i limiti dichiarati corrispondono al codice. Il lucchetto vale per una sola cartella; se `flock` non si può usare il bot parte lo stesso e lo scrive nel log; c'è il limite di `pgrep`; `GAS_CLAUDE_BIN` viene aggiunto al `.env`.

Test: `tests/test_unit_telegram_servizio.py` 37 passed. Nessun antipattern della sezione 5 di CLAUDE.md: niente history né tool toccati. Nessun IP nel diff.

Riserve:
1. BASSA R-1021TG-1: se `GAS_TELEGRAM_ATTESA_BOOTOUT` non è un numero, lo script si ferma col messaggio «il servizio vecchio non si spegne», che è fuorviante. Basta un controllo `case` sul formato numerico con un messaggio chiaro.
2. COSMETICA R-1021TG-2: senza `root_dir`, il lucchetto sta nella cartella di Gas mentre `.env` e la configurazione si leggono dalla cartella corrente. Le due radici possono essere diverse. Non è un problema pratico: il plist usa WorkingDirectory e `gasclaude` fa `cd ~/Gas`.

Rischio escluso: non ho verificato il comportamento reale su macOS (launchd, `launchctl print` dopo il bootout, i 130 s con una voce in chiusura), perché qui non si può riprodurre. Non ho rilanciato le suite notte, kernel e voce: il delta non cambia la radice per i chiamanti con root.

Memoria: ho aggiunto la riga contatore #1021-TG in coda a /tmp/claude-0/-home-user-Gas/bbb95bff-21f7-5fb1-9612-e74ec6e464ca/scratchpad/wttg/.claude/agents/memoria_revisore.md e l'ho messa in stage, senza commit come chiesto.

Commit 58578c87 (merge di origin/main 1f654e1b; `modules/telegram/bot.py` toccato da entrambi i lati): review #1026-TG-merge, verdetto integrale:

## VERDETTO: APPROVATO

Review #1026-TG-merge. Ho controllato il merge in corso di origin/main 1f654e1b (#494, #505, #504) nel ramo claude/telegram-launchd (PR #503, HEAD 909b49fd), nel worktree /tmp/claude-0/-home-user-Gas/bbb95bff-21f7-5fb1-9612-e74ec6e464ca/scratchpad/wttg.

**Elementi del diff esaminati**
- `modules/telegram/bot.py:700` — `run_bot`: prende il lucchetto (cartella di Gas se non c'è root_dir), poi SIGTERM come Ctrl-C, poi `_giro_del_bot`. Rischio: che la fusione automatica di git abbia toccato questa parte o la abbia mescolata con #494/#505. Esito: ok. `git diff --cached origin/main -- modules/telegram/bot.py` è uguale al diff del solo ramo (`origin/main...HEAD`), cambiano solo indici e numeri di riga. `git diff --cached HEAD -- modules/telegram/bot.py` è uguale al diff del solo main (`HEAD...origin/main`): contiene solo `dal_operatore` in `_handle_update` (~1157) e `mittente_operatore` in `_risposta_del_turno`, `_turno_con_finale` e `_gestisci_parlato` (~1250-1279, 1679). Nessuna riga di main tocca `run_bot`, `_giro_del_bot` (`modules/telegram/bot.py:730`), lucchetto, SIGTERM o la creazione del kernel.
- `modules/telegram/bot.py:1279` — `kernel.run_turn(text, **kw)` ora riceve sempre `mittente_operatore` (da #505). Rischio: che un kernel finto nei test del ramo non accetti la nuova parola chiave. Esito: ok. `run_turn` in `gas.py:6389` è quello di main e i test del ramo passano.
- `tests/test_unit_telegram_servizio.py:389` — test V-1 della verifica esterna #503 (lucchetto nella cartella di Gas senza root_dir). Insieme a `tests/test_unit_telegram_servizio.py:322` (due processi: il secondo esce, il primo si ferma col SIGTERM). Rischio: che il merge ne cambi il comportamento. Esito: ok, il file è identico a HEAD e passa.

**Altri controlli**
- File di codice di main: gas.py, gate, sottofondo, server voce, clients/voice e i loro test sono uguali a origin/main. Fuori dai report e dalla memoria, l'index differisce da origin/main solo nei file del ramo.
- File del ramo: scripts/telegram/, tests/test_unit_telegram_servizio.py, ci.yml, perimetro e .gitignore sono uguali a HEAD (diff vuoto).
- `reports/stato_progetto.md`, regola 3: c'è la riga #503 del ramo. #504 e #505 stanno nell'elenco delle mergiate. La riga di riserve della #504 sostituisce la riga `claude/voce-sigterm-client`. Le righe di riserve di main sono tenute: le righe tolte rispetto a HEAD sono solo aggiornamenti di main. Nessun marcatore di conflitto rimasto.
- Memoria: main più le righe del ramo #1018-TG, #1019-TG, #1020-TG-merge e #1021-TG, con le loro lezioni.
- Indirizzi IP nelle righe aggiunte rispetto a main: solo 127.0.0.1 (loopback).

**Test**
- `python tests/test_unit_kernel.py`: 1419 PASS, 0 FAIL.
- `pytest tests/test_unit_notte.py tests/test_unit_telegram_servizio.py tests/test_unit_telegram_voce.py`: 503 passed.
- Solo i due file telegram: 224 passed, uguale al tuo conteggio.

**Rischio escluso**: non ho provato il comportamento reale con launchd sul Mac né un SIGTERM al bot con #505 attiva in produzione, perché in questo ambiente non si riproduce. Non ho eseguito l'intera suite CI (unit-suite completa, handoff-check); i gate del §4 dell'handoff li controlla la CI.

**Memoria**: ho aggiunto la riga `#1026-TG-merge — 2026-12-18 — APPROVATO — … — nessuna lezione nuova` in /tmp/claude-0/-home-user-Gas/bbb95bff-21f7-5fb1-9612-e74ec6e464ca/scratchpad/wttg/.claude/agents/memoria_revisore.md. È in stage; come richiesto non ho fatto commit e non ho lanciato commit_memoria_revisore.sh.

Merge 86c07a2c (origin/main e1388d9b): review #1035-S-merge, verdetto integrale:

## VERDETTO: APPROVATO CON RISERVE

Review #1035-S-merge. Oggetto: il merge di origin/main e1388d9b dentro claude/telegram-launchd a2c83712 (PR #503, base comune 1f654e1b), messo in staging ma non ancora committato. Worktree: /tmp/claude-0/-home-user-Gas/bbb95bff-21f7-5fb1-9612-e74ec6e464ca/scratchpad/wttg.

Ho letto CLAUDE.md (sezione 5), reports/stato_progetto.md e .claude/agents/memoria_revisore.md dal worktree.

**Controlli meccanici sul merge**
- Ogni file toccato solo da main è identico a MERGE_HEAD (`git diff --cached --quiet MERGE_HEAD`).
- Ogni file toccato solo dal ramo è identico a HEAD: perimetro, ci.yml, scripts/telegram/*, tests/test_unit_telegram_servizio.py.
- Su modules/telegram/bot.py le modifiche dei due lati compaiono identiche nel risultato fuso: confrontate base→main contro HEAD→indice, e base→ramo contro MERGE_HEAD→indice; differiscono solo le righe `index` dei diff.
- Nessun marcatore di conflitto nei file in staging.
- `git diff --cached --check` segnala solo righe vuote in fondo a 3 file di test di main: vengono già così da main, quindi non le ha introdotte il merge.

**Elementi esaminati**
- modules/telegram/bot.py:730 — `_giro_del_bot`, avvolto da `run_bot` (lucchetto e SIGTERM che diventa Ctrl-C). Rischio: che main abbia toccato le stesse funzioni, le uscite o i segnali. Main non tocca né `run_bot`, né `_giro_del_bot`, né `_chiudi_voce`, né i segnali. — ok
- modules/telegram/bot.py:1244 e modules/telegram/bot.py:1264 — i nuovi comandi `/coda` e `/fida` di main dentro `_handle_update` (modules/telegram/bot.py:1153). Rischio: che una cattura troppo larga ingoi l'interruzione (KeyboardInterrupt) prodotta dal SIGTERM. C'è solo `except Exception`, quindi il SIGTERM esce come un Ctrl-C. Nel diff di main su gas.py, sottofondo e crm non compaiono nuove catture di `BaseException`, né `except:` nudi, né gestori di segnali. — ok
- modules/sottofondo/__init__.py:1190 — contesto, file non toccato dal ramo. `avvia` lancia i compiti con `start_new_session=True`, quindi il gestore del SIGTERM del bot non passa al processo figlio. modules/sottofondo/__init__.py:1757: `killpg` viene chiamato solo nel processo del compito, che è capo del proprio gruppo. Rischio: che un `/ferma` dal bot, o la chiusura del compito, colpisca il bot servito da launchd. — ok
- .github/workflows/ci.yml:139 — il file è uguale al ramo e lancia ancora tests/test_unit_telegram_servizio.py. — ok
- .gitignore:84 e .gitignore:85 — `.gas_telegram.lock` (dal ramo) e `.gas_voce_buongiorno*` (da main) ci sono entrambi. Tutte le righe aggiunte dai due lati a .gitignore e a memoria_revisore.md sono presenti. I numeri di review doppi nella memoria (1016-1018, 1025/1032/1038) c'erano già su ciascun lato. — ok
- reports/stato_progetto.md:4 e reports/stato_progetto.md:5 — dopo l'unione ci sono due righe «Ultimo aggiornamento». Inoltre il paragrafo di reports/stato_progetto.md:98, venuto dal ramo, dice ancora «aperte #503, #504, #505, #413». — riserva R-1035Sm-1 COSMETICA (file fuori dal perimetro): tenere una sola riga di aggiornamento e togliere o aggiornare l'elenco vecchio delle PR aperte.

**Test**: telegram* + sottofondo + crm, **849 passed**. `py_compile` di bot.py e gas.py OK.

**Rischi esclusi**
- Il comportamento sul Mac con launchd vero (bootout, SIGKILL al gruppo dopo ExitTimeOut, compiti in sottofondo che sopravvivono allo spegnimento del bot) non è verificato, perché non si riproduce qui. Le riserve già aperte R-1018TG e R-1021TG restano invariate.
- Non ho ri-revisionato il codice di main (gas.py, voce, crm, notte, ingest): era già passato con le sue PR. Ho controllato solo che sia uguale a MERGE_HEAD.
- Non ho lanciato la suite completa: girano solo le suite dei file a rischio di interazione.

**Memoria**: ho aggiunto la riga contatore #1035-S-merge e una lezione in coda a /tmp/claude-0/-home-user-Gas/bbb95bff-21f7-5fb1-9612-e74ec6e464ca/scratchpad/wttg/.claude/agents/memoria_revisore.md. Il file non è in staging (stato `MM`). **Non ho lanciato scripts/commit_memoria_revisore.sh**: durante un merge in corso, `git commit -o` committerebbe il merge a metà. Va messo in staging con il commit di merge, oppure committato subito dopo.

Commit b6ac2f61 (`scripts/telegram/LEGGIMI.md`, `scripts/telegram/installa.sh`): review #1036-S, verdetto integrale:

## VERDETTO: APPROVATO CON RISERVE

Review #1036-S. Ho letto, nel worktree, CLAUDE.md, reports/stato_progetto.md e .claude/agents/memoria_revisore.md. Diff staged: 2 file, +3/−2. Cambiano solo documentazione e un commento, nessun comportamento. Non c'è codice del motore, quindi niente slicing della history, niente simulazione di tool e nessun guardrail toccato.

Elementi esaminati:
- `scripts/telegram/LEGGIMI.md:32` — aggiunge l'avviso: prima di accendere il bot sul server R5 bisogna spegnere quello del Mac con `spegni.sh`, altrimenti Telegram risponde 409. Ho controllato che i riferimenti siano veri: `scripts/server/systemd/gas-telegram.service.in` e `scripts/telegram/spegni.sh` esistono. Esito: ok, chiude la V-1 del bot. Resta una riserva cosmetica (R-1036S-1, sotto).
- `scripts/telegram/installa.sh:157` — il commento ora dice «1300 giri da 0,1 s: almeno 130 s, un po' di più per il tempo di launchctl print». Ho controllato che corrisponda al codice: il default `ATTESA_BOOTOUT` 1300 è in `scripts/telegram/installa.sh:159` e il `sleep 0.1` del ciclo è in `scripts/telegram/installa.sh:162`. Esito: ok, chiude la V-2 del bot.

Riserve:
- R-1036S-1 COSMETICA: (a) manca il caso opposto: se si riaccende il bot del Mac mentre quello del server è acceso, il 409 si ripete. (b) «senza avvisarti» vale per Telegram, ma il 409 viene comunque scritto in gas_debug.log. Si può mettere nel prossimo giro, non blocca.

Cosa non ho verificato: non ho rilanciato `tests/test_unit_telegram_servizio.py` (37 passed lo dichiari tu) perché il diff non tocca codice eseguibile. Non ho verificato il comportamento reale del 409 tra Mac e server: il server R5 non è ancora stato comprato.

Memoria: ho aggiunto la riga `#1036-S` in coda a `/tmp/claude-0/-home-user-Gas/bbb95bff-21f7-5fb1-9612-e74ec6e464ca/scratchpad/wttg/.claude/agents/memoria_revisore.md`. Non l'ho messa in staging e non l'ho committata, come hai chiesto. Nessuna lezione nuova.

## §5 DELTA TEST DEL MOTORE

- `tests/test_unit_kernel.py` (come script): 1400 PASS, 0 FAIL, compresi T46, T47 e T77q su `run_bot` (revisore #1018-TG e #1020-TG-merge).
- Dopo il delta 3931bce3: `tests/test_unit_telegram_servizio.py` 37 passed.
- `tests/test_unit_telegram_servizio.py` (nuovo, 36) + `tests/test_unit_telegram_voce.py`: 215 passed dopo il merge della #502; `tests/test_unit_notte.py`: 279 passed.

- Dopo il merge 86c07a2c: test_unit_telegram* 250 passed (questa sessione); telegram* + sottofondo + crm 849 passed (revisore #1035-S-merge).

## §6 STATO CI

Run sul branch al momento della scrittura (`gh api repos/Gasss23/Gas/actions/runs?branch=claude/telegram-launchd`):

```
50416525525 verifica-bot b6ba1699 completed success
50416523335 CI b6ba1699 in_progress null
50241636494 verifica-bot a2c83712 completed success
```

- a2c83712 (fine-task precedente): CI verde, verifica-bot neutral (tocca ci.yml).
- b6ba1699: verifica-bot FAILURE per «riga del verdetto fuori dal formato» (il testo del verdetto è APPROVATO CON RISERVE senza ALTA/MEDIA); le sue riserve V-1/V-2 sono corrette in b6ac2f61.
- b6ac2f61 e il commit di fine-task: run non ancora disponibili alla scrittura dell'handoff.

## §7 RISERVE APERTE

- Bot su b6ba1699: V-1 BASSA (Mac e server sulla stessa chiave del bot, 409 senza avviso) e V-2 COSMETICA (commento dell'attesa) corrette in b6ac2f61. R-1036S-1 COSMETICA: manca il caso opposto (bot del Mac riacceso col server acceso) e il 409 finisce comunque in gas_debug.log.

- R-1035Sm-1 COSMETICA (due righe «Ultimo aggiornamento» ed elenco vecchio delle PR aperte nello stato dopo il merge): corretta nel commit di fine-task.

- Bot su 909b49fd (BASSE, per la PR dopo il merge, decisione di M1): V-1 un SIGTERM a metà di un update lo fa riconsegnare alla ripartenza (risposta doppia, un'azione può ripetersi: offset da confermare all'uscita); V-2 con getMe che fallisce a lungo il servizio riparte ogni 30 s e scrive nel log senza tetto.

- Dal giro su 9a6d2022, chiuse in 3931bce3: verifica esterna V-1 (lucchetto e cartella corrente), V-2 e bot V-1 (attesa dopo bootout). Restano BASSE e dichiarate: lucchetto fail-open e per cartella (M1), `GAS_CLAUDE_BIN` scritto nel `.env` (M1), `pgrep` (verifica esterna V-3), R-1021TG-1 (attesa non numerica, messaggio fuorviante); COSMETICHE: R-1021TG-2, test lanciato come script senza output (M1).

- R-1018TG-2 BASSA: un `pkill`/`kill` al servizio lo fa uscire con 0 e launchd non lo riaccende fino al prossimo accesso o `kickstart` (dichiarato in `scripts/telegram/LEGGIMI.md`).
- R-1018TG-4 BASSA: con un bot acceso a mano il servizio esce ogni 30 s (codice 3) e scrive nel log senza tetto (dichiarato).
- Falso STOP possibile di `installa.sh` se il bot vecchio tiene ancora il lucchetto quando parte quello nuovo (launchd riprova da solo dopo 30 s).
- R-1019TG-1 BASSA: nel test di ExitTimeOut i 70 s di `_send_text` sono scritti a mano.
- Non verificato: launchctl, caffeinate, ExitTimeOut e `pgrep -f` veri su macOS.

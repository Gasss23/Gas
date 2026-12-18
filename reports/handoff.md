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

```
 .claude/agents/memoria_revisore.md      |   5 +++++
 .claude/perimetro_review.txt            |   1 +
 .github/workflows/ci.yml                |   3 ++-
 .gitignore                              |   2 ++
 modules/telegram/bot.py                 |  96 ++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++--
 reports/diff_sessione.md                |  18 ++++++++++-------
 reports/handoff.md                      | n/d
 reports/stato_progetto.md               |  12 +++++------
 reports/ultimo_report.md                |  29 +++++++++++----------------
 scripts/telegram/LEGGIMI.md             |  32 ++++++++++++++++++++++++++++++
 scripts/telegram/com.gas.telegram.plist |  50 ++++++++++++++++++++++++++++++++++++++++++++++
 scripts/telegram/installa.sh            | 195 ++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++
 scripts/telegram/spegni.sh              |  14 +++++++++++++
 tests/test_unit_telegram_servizio.py    | 386 ++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++
```

NB: la riga di `reports/handoff.md` porta `n/d` (il suo conteggio non è misurabile mentre si scrive) e la riga di totale è tolta (regola «n/d», decisione dell'operatore del 2026-10-24).

## §3 GIT LOG --ONELINE (sessione)

```
ff516ce1 Merge origin/main (#502) in claude/telegram-launchd
b63f1ac2 feat(telegram): bot Telegram come servizio launchd sul Mac
```

NB: il commit di fine-task che contiene questo file non compare in questo log, per costruzione.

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

## §5 DELTA TEST DEL MOTORE

- `tests/test_unit_kernel.py` (come script): 1400 PASS, 0 FAIL, compresi T46, T47 e T77q su `run_bot` (revisore #1018-TG e #1020-TG-merge).
- `tests/test_unit_telegram_servizio.py` (nuovo, 36) + `tests/test_unit_telegram_voce.py`: 215 passed dopo il merge della #502; `tests/test_unit_notte.py`: 279 passed.

## §6 STATO CI

Run sul branch al momento della scrittura (`gh api repos/Gasss23/Gas/actions/runs?branch=claude/telegram-launchd`):

```
50227660132 verifica-bot ff516ce1 completed skipped
50227655116 CI ff516ce1 in_progress null
```

- b63f1ac2 e ff516ce1: pushati insieme; run (se presente sopra) sulla testa ff516ce1, nessuna run propria su b63f1ac2.
- Commit di fine-task: run non ancora disponibile alla scrittura dell'handoff.

## §7 RISERVE APERTE

- R-1018TG-2 BASSA: un `pkill`/`kill` al servizio lo fa uscire con 0 e launchd non lo riaccende fino al prossimo accesso o `kickstart` (dichiarato in `scripts/telegram/LEGGIMI.md`).
- R-1018TG-4 BASSA: con un bot acceso a mano il servizio esce ogni 30 s (codice 3) e scrive nel log senza tetto (dichiarato).
- Falso STOP possibile di `installa.sh` se il bot vecchio tiene ancora il lucchetto quando parte quello nuovo (launchd riprova da solo dopo 30 s).
- R-1019TG-1 BASSA: nel test di ExitTimeOut i 70 s di `_send_text` sono scritti a mano.
- Non verificato: launchctl, caffeinate, ExitTimeOut e `pgrep -f` veri su macOS.

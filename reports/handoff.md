# HANDOFF — Dossier di fine sessione

**Sessione:** 2026-12-19 — Bot Telegram: offset confermato all'uscita e avvisi con tetto

---

## §0 DECISIONI UMANE RICHIESTE

1. Merge della PR del ramo `claude/telegram-offset-uscita` secondo CLAUDE.md §10.
2. Dopo il merge, sul Mac: `git pull` in `~/Gas` e `launchctl kickstart -k gui/$(id -u)/com.gas.telegram`.

---

## §1 SCOPE & ESITO FETTE

- **V-1 bot #503 — offset confermato all'uscita**: `FATTA`
- **V-2 bot #503 e R-1018TG-4 — avvisi ripetuti con tetto**: `FATTA`
- **Riallineamento a main (#509)**: `FATTO`

---

## §2 GIT DIFF --STAT (sessione)

BASE = daaad1a9 (merge-base con main dopo il merge della #509 nel ramo).

```
 .claude/agents/memoria_revisore.md      |   3 +++
 .gitignore                              |   3 +++
 modules/telegram/bot.py                 | 190 ++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++------------
 reports/diff_sessione.md                |  17 +++++++----------
 reports/handoff.md                      | n/d
 reports/stato_progetto.md               |   5 +++--
 reports/ultimo_report.md                |  21 +++++++++------------
 scripts/telegram/LEGGIMI.md             |   3 ++-
 scripts/telegram/com.gas.telegram.plist |   6 ++++--
 scripts/telegram/installa.sh            |   3 +++
 tests/test_unit_telegram_servizio.py    | 250 ++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++
```

NB: la riga di `reports/handoff.md` porta `n/d` (il suo conteggio non è misurabile mentre si scrive) e la riga di totale è tolta (regola «n/d», decisione dell'operatore del 2026-10-24).

## §3 GIT LOG --ONELINE (sessione)

```
4b38973a Merge origin/main (#509) in claude/telegram-offset-uscita
1ffd1c1c chore(revisore): memoria #1040-S
e9814957 fix(telegram): offset confermato all'uscita, avvisi ripetuti con tetto (bot #503 V-1/V-2)
```

NB: il commit di fine-task che contiene questo file non compare in questo log, per costruzione.

## §4 VERDETTO DEL REVISORE (per commit motore)

Commit e9814957 (`modules/telegram/bot.py`, `tests/test_unit_telegram_servizio.py`, `scripts/telegram/`): review #1040-S, verdetto integrale:

## VERDETTO: APPROVATO CON RISERVE

Review #1040-S. Diff staged nel worktree /tmp/claude-0/-home-user-Gas/bbb95bff-21f7-5fb1-9612-e74ec6e464ca/scratchpad/wtoff (branch claude/telegram-offset-uscita). Prima della review ho letto CLAUDE.md, reports/stato_progetto.md (le parti sul bot Telegram e la riga 100 del ramo) e la coda della memoria del revisore.

Ho rilanciato io tests/test_unit_telegram_servizio.py: 54 passed. Il resto dei numeri (285 servizio+voce, notte 279, kernel 1445 PASS) arriva dal chiamante e non l'ho ripetuto.

**Elementi del diff esaminati**
- `modules/telegram/bot.py:975`: `in_corso = uid` dopo che l'offset è già avanzato, prima di `_handle_update`. Ho controllato se un update preso si può ripetere o perdere senza log:
  - interruzione con Ctrl-C a metà di un update: l'offset va oltre quell'update, che viene confermato e scritto nel log col solo numero;
  - interruzione con un gruppo di update a metà: quelli dopo non sono stati presi, restano non confermati e tornano alla ripartenza;
  - un'eccezione dentro `_handle_update` (riga 982, `in_corso=None`) fa saltare l'update come prima (anche il codice vecchio avanzava l'offset prima di gestirlo), con il warning del giro. Gli update successivi tornano.
  
  Non c'è nessuna cattura bare o di BaseException in bot.py che inghiotta il KeyboardInterrupt. Neanche SystemExit o sys.exit in bot.py. **ok**
- `modules/telegram/bot.py:967`: `confermato = offset` solo dopo una getUpdates con `ok`. Ho controllato i casi limite:
  - risposta None o non ok: `confermato` resta indietro, quindi alla peggio una conferma in più, che non fa danni;
  - Ctrl-C durante il long poll con l'offset nuovo: la conferma si ripete, nessun avviso «interrotto»;
  - nulla preso (offset uguale a confermato, compreso il caso 0/0 prima della prima getUpdates): nessuna chiamata.
  
  **ok**
- `modules/telegram/bot.py:839`: `_conferma_offset` manda getUpdates(offset, timeout 0, limit 1), con un tetto di 5 s. Semantica di Telegram: l'offset conferma gli id minori di N. L'update restituito (id ≥ N) NON viene confermato, quindi torna alla ripartenza e non si perde nessun update nuovo. La chiamata non passa `allowed_updates`, quindi Telegram tiene quello dell'ultima chiamata e i bottoni (callback_query) non si spengono. KeyboardInterrupt ed Exception vengono inghiottiti e scritti nel log. Il tetto di 5 s vale per la connessione e per ogni lettura, il DNS è escluso. **ok**
- `modules/telegram/bot.py:906`: il filtro `_TaciGetMe` viene aggiunto e poi tolto in `finally`, quindi anche su eccezione. In quel momento il kernel e i thread della voce non sono ancora partiti, quindi il filtro non può tacere warning di altri thread. **ok**
- `modules/telegram/bot.py:675`: `_scrivi_avvisi` scrive in un file .tmp e poi fa os.replace (scrittura atomica). Il file contiene solo chiavi fisse e timestamp, niente dati personali. Un JSON rovinato, NaN o un errore di scrittura portano al ripiego «si scrive tutto». Il .tmp però ha un nome fisso. **riserva** (R-1040S-2)
- `modules/telegram/bot.py:717`: `_avviso_finito` non controlla `_su_terminale`, a differenza di `_avviso_tacito` e `_avviso_da_scrivere`. **riserva** (R-1040S-1)
- `scripts/telegram/installa.sh:167`: `rm -f` del file di conto prima del bootstrap, così il passo 5 trova l'errore nel log. **ok**
- `scripts/telegram/com.gas.telegram.plist:45`: ExitTimeOut 120. Il tetto è garantito da `tests/test_unit_telegram_servizio.py:534` (2×VOCE_TIMEOUT_S + 70 + 2×5 ≤ 120). `_chiudi_voce` usa shutdown(wait=False): la voce in corso si attende all'uscita del processo, dopo la conferma. **ok**
- isatty: sotto launchd stdout va al file indicato da StandardOutPath, quindi isatty è falso e il conto degli avvisi si usa. Lo stesso vale per systemd, dove stdout va al journal. **ok**

**Riserve**
- R-1040S-1 BASSA: lanciato a mano in un terminale, il bot tocca comunque il file. Quando prende il lucchetto, o quando getMe riesce, toglie le voci dal file e stampa «avvii rifiutati: N», cioè i tentativi del servizio. Non fa danni, ma contraddice la descrizione «su terminale non tocca il file» (anche se il LEGGIMI questo non lo dice). Correzione: aggiungere `or _su_terminale()` in `_avviso_finito`, oppure correggere la descrizione.
- R-1040S-2 BASSA: il .tmp ha un nome fisso. Se il servizio e il bot a mano scrivono nello stesso momento, si può perdere un conteggio, oppure os.replace fallisce (FileNotFoundError, che porta al ripiego: si scrive l'avviso). Tocca solo il conteggio, non i messaggi. Correzione: un nome temporaneo unico, per esempio tempfile.mkstemp nella stessa cartella.
- R-1040S-3 BASSA (c'era già prima): un Ctrl-C o SIGTERM che arriva fuori dai due try, cioè nel ramo `except Exception` prima della pausa di 5 s (durante log.warning), finisce nel `except KeyboardInterrupt` di run_bot. Esce con codice 0 ma senza conferma né `_chiudi_voce`. La finestra dura microsecondi.

**Rischio escluso**: non ho verificato il comportamento reale contro l'API di Telegram, né quello di launchd con SIGTERM e ExitTimeOut sul Mac: non si riproducono qui. La semantica di getUpdates con offset e limit l'ho valutata sulla documentazione pubblica dell'API, non con una prova. Non ho verificato i mutanti dichiarati («8 mutanti presi»).

**Memoria**: ho aggiunto in coda a /tmp/claude-0/-home-user-Gas/bbb95bff-21f7-5fb1-9612-e74ec6e464ca/scratchpad/wtoff/.claude/agents/memoria_revisore.md la riga #1040-S e una lezione sull'offset di Telegram. Il file non è nello stage. Il primo tentativo (righe di memoria più `scripts/commit_memoria_revisore.sh`) è stato bloccato dal classificatore della modalità automatica come azione distruttiva o non voluta, e non ha scritto nulla. Ho poi aggiunto le righe senza lanciare lo script, quindi la memoria NON è committata: va committata con il flusso di fine-task.

Merge 4b38973a (origin/main, #509): review #1041-S-merge, verdetto integrale:

## VERDETTO: APPROVATO CON RISERVE

Review #1041-S-merge. Ho controllato il merge di origin/main (#509, tempi della voce) che è in staging, non ancora committato, nel ramo claude/telegram-offset-uscita.

- `modules/telegram/bot.py:839` — `_conferma_offset` (la conferma dell'offset quando il bot si chiude in ordine, ramo e9814957). Rischio: che il merge l'abbia toccata. Il blob nell'indice è identico a HEAD, come per `.gitignore` e per i 4 file di `scripts/telegram/`. Esito: ok.
- `modules/telegram/bot.py:1934` — qui il bot importa da `modules/voice/server.py` `cervello_voce`, `istruzione_turno_voce` e `_USO_FORTE_PARLATO`. Rischio: che la #509 abbia cambiato queste interfacce. Nel diff di server.py nessuna riga +/- le riguarda; a HEAD le definizioni stanno in `modules/voice/server.py:653`, `modules/voice/server.py:371` e `modules/voice/server.py:138`. Esito: ok, i due lati non si toccano.
- `tests/test_unit_telegram_servizio.py:451` — test V-1 (Ctrl-C a metà di un update, poi conferma con offset 42) identico a HEAD. Ho rilanciato il file di test insieme a `tests/test_unit_voice_tempi.py`: 69 passati. Esito: ok.
- `.github/workflows/ci.yml:139` — è la versione di main, uguale a MERGE_HEAD: aggiunge `test_unit_voice_tempi.py` e tiene `test_unit_telegram_servizio.py` nella suite voce. Nessun passo tolto. Esito: ok.
- File che arrivano solo da main: ci.yml, `modules/voice/server.py`, `modules/voice/tempi.py`, `tests/test_unit_voice_tempi.py`, handoff, ultimo_report e diff_sessione sono tutti uguali a MERGE_HEAD. Memoria del revisore e stato del progetto sono l'unione dei due lati: confrontati con MERGE_HEAD, aggiungono solo le righe del ramo (#1040-S e la sua lezione; la voce `claude/telegram-offset-uscita` nelle PR aperte), nessuna riga persa. Nessun marcatore di conflitto nell'indice.

Riserva:
- R-1041Sm-1 BASSA: `reports/stato_progetto.md:102` tiene ancora `claude/voce-tempi` (#509) tra le «PR aperte», anche se è già su main. Anche `reports/stato_progetto.md:4` dice che la #509 «aspetta CI e il merge di M1». Da correggere nel commit di fine-task.

Cosa non ho verificato: la suite completa (unit e voice con Playwright) non l'ho lanciata. Ho fatto girare solo i due file di test toccati, perché il merge non ha conflitti nel codice. Non ho verificato nemmeno il comportamento sul Mac (launchd vero), che qui non si può riprodurre.

Memoria: ho aggiunto la riga #1041-S-merge in coda a `/tmp/claude-0/-home-user-Gas/bbb95bff-21f7-5fb1-9612-e74ec6e464ca/scratchpad/wtoff/.claude/agents/memoria_revisore.md`. Non l'ho messa in staging e non ho lanciato `commit_memoria_revisore.sh`, come mi avevi chiesto: entra nel commit del merge o in quello di fine-task.

## §5 DELTA TEST DEL MOTORE

- `tests/test_unit_kernel.py` (come script): 1445 PASS, 0 FAIL (esecutore; gas.py non toccato, il file chiama run_bot).
- `tests/test_unit_telegram_servizio.py` + `tests/test_unit_telegram_voce.py`: 285 passed (esecutore); `tests/test_unit_notte.py`: 279 passed (esecutore); `tests/test_unit_telegram_servizio.py`: 54 passed (revisore #1040-S).
- Dopo il merge 4b38973a: telegram_servizio + voice_tempi + telegram_voce 300 passed (questa sessione).

## §6 STATO CI

Nessuna run sul ramo alla scrittura dell'handoff (primo push con il commit di fine-task).

## §7 RISERVE APERTE

- R-1040S-1 BASSA: lanciato a mano in un terminale, il bot tocca comunque il file degli avvisi quando il problema finisce.
- R-1040S-2 BASSA: file .tmp a nome fisso; due scritture insieme possono perdere un conteggio (mai i messaggi).
- R-1040S-3 BASSA preesistente: un Ctrl-C nel ramo `except Exception` prima della pausa di 5 s esce senza conferma né chiusura della voce (finestra di microsecondi).
- Scelta dichiarata: un update interrotto a metà non si ripete (meglio un'azione persa e scritta nel log che ripetuta).
- Non verificato: Telegram vero (conferma dell'offset con timeout 0), launchd e systemd veri.

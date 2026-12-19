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
- **V-1 bot #529 — un 4xx di getMe non si tace mai (70561850)**: `FATTA`
- **Riallineamenti a main (#509, #526, #528, #510, #530)**: `FATTI` (il merge 9e26b1fb della #528 porta solo report, memoria e bacheca: nessun codice, quindi nessuna review)

---

## §2 GIT DIFF --STAT (sessione)

BASE = 6022b6da (merge-base con main dopo il merge della #530 nel ramo).

```
 .claude/agents/memoria_revisore.md      |   9 +++++++++
 .gitignore                              |   3 +++
 modules/telegram/bot.py                 | 212 ++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++------------
 reports/diff_sessione.md                |  13 +++++++------
 reports/handoff.md                      | n/d
 reports/stato_progetto.md               |   9 ++++-----
 reports/ultimo_report.md                |  22 +++++++++++++++-------
 scripts/telegram/LEGGIMI.md             |   3 ++-
 scripts/telegram/com.gas.telegram.plist |   6 ++++--
 scripts/telegram/installa.sh            |   3 +++
 tests/test_unit_telegram_servizio.py    | 284 ++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++
```

NB: la riga di `reports/handoff.md` porta `n/d` (il suo conteggio non è misurabile mentre si scrive) e la riga di totale è tolta (regola «n/d», decisione dell'operatore del 2026-10-24).

## §3 GIT LOG --ONELINE (sessione)

```
91765355 Merge origin/main 6022b6da (#530) in claude/telegram-offset-uscita (#529)
c1e3a49d docs(fine-task): #529 riallineata a main 375349cf (dopo la #510)
d131dd80 Merge origin/main 375349cf (#510) in claude/telegram-offset-uscita (#529)
f4c2e20e docs(fine-task): #529 riallineata a main 807090e7 (dopo la #528)
9e26b1fb Merge origin/main 807090e7 (#528) in claude/telegram-offset-uscita (#529)
2e516063 docs(fine-task): #529 riallineata a main 4207fd6c (dopo la #526)
2cf8120b Merge origin/main 4207fd6c (#526) in claude/telegram-offset-uscita (#529)
e6ac3405 docs(fine-task): 4xx di getMe e riserve di bot e verifica esterna sulla #529
70561850 fix(telegram): un 4xx di getMe non si tace mai (bot #529 V-1)
b1b5662a docs(fine-task): report del bot Telegram con offset all'uscita e avvisi con tetto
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

Commit 70561850 (`modules/telegram/bot.py`, `tests/test_unit_telegram_servizio.py`): review #1042-S, verdetto integrale:

## VERDETTO: APPROVATO CON RISERVE

Review #1042-S. Diff staged della PR #529 nel worktree /tmp/claude-0/-home-user-Gas/bbb95bff-21f7-5fb1-9612-e74ec6e464ca/scratchpad/wtoff. Toccati 2 file: modules/telegram/bot.py e tests/test_unit_telegram_servizio.py. Prima della review ho letto CLAUDE.md, reports/stato_progetto.md (sezione PR aperte) e la mia memoria. Ho rilanciato la suite di tests/test_unit_telegram_servizio.py: 56 passed.

**Elementi esaminati**
- `modules/telegram/bot.py:732` — `_e_4xx`: accetta solo un int tra 400 e 499, esclude i bool. Rischio: un codice di tipo strano preso per 4xx. Esito: ok.
- `modules/telegram/bot.py:747` — `_TaciGetMe.filter`: lascia passare tutto ciò che non riguarda getMe. Sul messaggio «Telegram %s HTTP» con args[1] 4xx imposta `visto_4xx` e lascia passare; il resto lo tace solo se `taci` è acceso. Il formato coincide con quello di `_tg_post` in `modules/telegram/bot.py:191` (`"Telegram %s HTTP %d: %s", method, e.code, e.reason`, quindi args[1] è un int). Rischio: 5xx o errori di rete esclusi per sbaglio dal conto. I 5xx non passano `_e_4xx`; URLError (`modules/telegram/bot.py:194`) ed «errore» (`modules/telegram/bot.py:197`) non cominciano con «Telegram %s HTTP». Restano quindi tutti nel conto orario. Esito: ok.
- `modules/telegram/bot.py:922` — il filtro si aggiunge sempre e si toglie in `finally`. Rischio: un filtro rimasto attaccato al logger. Il test lo verifica sui `log.filters`. A getMe non gira nessun altro thread. Esito: ok.
- `modules/telegram/bot.py:929` — ramo 4xx: un 4xx arriva da `visto_4xx` o da JSON `error_code`. Stampa il messaggio dedicato e ritorna 1 prima di `_avviso_da_scrivere`, quindi il conto della caduta di rete non si tocca. Quando poi getMe torna ok, `_avviso_finito` chiude regolarmente il conto della caduta. Nota: Telegram manda il 401 come HTTPError, quindi il caso JSON ok=false è difensivo. Esito: ok, ma vedi R-1042S-2.
- `tests/test_unit_telegram_servizio.py:657` — test parametrizzato http/json. Prima una caduta di rete scritta, poi due 401 entro l'ora: i 401 si vedono a schermo e nel log, `conto[1] == 0` e nessun filtro residuo. Rischio: un test che non distingue. Il test emette il messaggio con lo stesso letterale di `_tg_post`, non lo chiama davvero: se si cambia quel testo il filtro si rompe senza che il test se ne accorga. Esito: riserva (rientra nella lezione in memoria).

**Riserve (tutte BASSE)**
- R-1042S-1 BASSA: `scripts/telegram/LEGGIMI.md:31` dice che anche l'avviso di getMe si scrive al massimo una volta all'ora, senza l'eccezione dei 4xx. Sotto launchd, che riprova ogni 30 s, una chiave revocata ora scrive due righe a stdout più il warning ogni 30 s. È voluto da M1, ma va dichiarato nel LEGGIMI, per esempio: «un rifiuto della chiave (HTTP 4xx) si scrive sempre».
- R-1042S-2 BASSA: anche il 429 (troppe richieste, limite transitorio) è un 4xx. Non si tace mai e produce il messaggio «chiave sbagliata o revocata», che è fuorviante. Valutare se escludere il 429 da `_e_4xx` (resterebbe nel conto orario) o rendere il messaggio neutro.

**Rischio escluso**: non ho verificato il comportamento reale sotto launchd sul Mac (stdout e stderr nel file di log del servizio, ritmo effettivo dei tentativi), perché qui non è riproducibile. Non ho rilanciato telegram_voce e notte (518 passed dichiarati dall'agente): il diff tocca solo il percorso di getMe. Non ho rifatto il mutante «tacere i 4xx».

Nessuna violazione del Wall of Shame: niente slicing della history, niente simulazione di tool. Il test usa un `_tg_post` finto ma reale nel processo, è un doppio di test e non un output di tool inventato. Il percorso resta fail-safe (§9) e il cap a 10 iterazioni non è toccato.

**Memoria**: in /tmp/claude-0/-home-user-Gas/bbb95bff-21f7-5fb1-9612-e74ec6e464ca/scratchpad/wtoff/.claude/agents/memoria_revisore.md ho aggiunto la riga contatore #1042-S e una lezione (429 transitorio; formato esatto del log da coprire con un test sul messaggio vero). Il file è modificato ma non stageato. Non ho lanciato commit_memoria_revisore.sh perché mi hai chiesto di non stageare: va committata col fine-task.

Merge 2cf8120b (origin/main 4207fd6c, #526): review #1043-S-merge, verdetto integrale:

## VERDETTO: APPROVATO CON RISERVE

Review #1043-S-merge: merge staged di origin/main 4207fd6c (#526) dentro claude/telegram-offset-uscita, HEAD e6ac3405 (PR #529). Hash sha256 del diff staged: 50049a99. Prima di aggiungere la mia riga di memoria il worktree era uguale all'indice.

Elementi esaminati:
- `modules/telegram/bot.py:266` — `testo_da_vocale` importa `transcribe_audio` di stt, che dopo la #526 lancia `GroqSTTError(429)` quando il tetto è raggiunto. Rischio: eccezione non gestita. Esito: ok. Il 429 finisce nel ramo `except GroqSTTError` alle righe 290-292 e non c'è crash (vale §9). Il messaggio generico «Trascrizione non riuscita (Groq)» è già tracciato come R-1057-2, non è una novità di questo merge.
- `modules/telegram/bot.py:2101` — risposta vocale con `synthesize_speech`, che ora può lanciare `ElevenLabsTTSError(429)` per il tetto. Rischio: crash dopo che il testo è già stato inviato. Esito: ok. L'`except Exception` manda l'avviso breve e ritorna.
- `modules/telegram/bot.py:650` e `tests/test_unit_telegram_servizio.py:451` (V-1 del bot sulla #503: conferma dell'offset all'uscita e relativi test). Rischio: file del ramo alterati dal merge. Esito: ok. `git diff HEAD` su modules/telegram, sul test e su scripts/telegram dà 0 righe.
- `tests/conftest.py:36` — nuovo autouse `_tetto_voce_isolato` (toglie i tetti, conto in una cartella finta). Rischio: interferenza con i test del ramo. Esito: ok. Il file di test del ramo non usa né `GAS_VOCE` né il conto della voce.
- `.gitignore:85` — righe del ramo `.gas_telegram.avvisi.json*` presenti, più in coda le tre righe di main `.gas_voce_uso.json*`. Esito: ok, ci sono entrambe le parti.
- File del solo main (`modules/voice/tetto.py`, stt.py, tts.py, `modules/gate/gate.py`, conftest, test voce e gate, roadmap): tutti uguali a MERGE_HEAD (verificato con `git diff --quiet MERGE_HEAD`).
- Memoria del revisore: unione per righe. Base 2610 righe, +5 dal ramo, +15 da main = 2630 nell'indice, nessuna riga persa.
- Stato: una sola riga «Ultimo aggiornamento», #526 segnata come mergiata, #507/#509/#518-#519 in «Su main». Nessun marcatore di conflitto.

Riserve:
- R-1043Sm-1 COSMETICA: riga vuota a fine `tests/test_unit_voice_tts.py`, segnalata da `git diff --check`. Arriva da main ed è uguale a MERGE_HEAD, quindi va sistemata su main e non qui.

Rischio escluso: non ho rilanciato le suite. Mi fido dei vostri 314 passed (telegram_servizio + voice_stt + voice_tts) perché i file dei due lati non si sovrappongono. Comportamento sul Mac con il tetto acceso non verificato: qui non è riproducibile.

Memoria: riga #1043-S-merge aggiunta in coda a /tmp/claude-0/-home-user-Gas/bbb95bff-21f7-5fb1-9612-e74ec6e464ca/scratchpad/wtoff/.claude/agents/memoria_revisore.md, solo nel worktree: non è nell'indice e non è committata (stato `MM`). Devi aggiungerla tu col merge.

Merge d131dd80 (origin/main 375349cf, #510): review #1044-S-merge, verdetto integrale:

## VERDETTO: APPROVATO CON RISERVE

Review #1044-S-merge: merge di origin/main 375349cf, con dentro la #510, nel ramo claude/telegram-offset-uscita (PR #529). Il merge è in staging, non ancora committato.

Elementi del diff esaminati:
- `.github/workflows/verifica-bot.yml:1` — sono le 6 righe aggiunte dalla #510. Rischio: conflitto risolto male. Esito ok: il file è identico a MERGE_HEAD.
- `tests/test_unit_verifica_bot.py:1` — sono le 36 righe aggiunte dalla #510. Rischio: test persi o fusi male. Esito ok: il file è identico a MERGE_HEAD. Lo stesso vale per `reports/bacheca.md`.
- `modules/telegram/bot.py:856` — `_conferma_offset`, il codice del ramo che conferma l'offset all'uscita. Rischio: che il merge lo abbia toccato. Esito ok: `git diff --cached HEAD` è vuoto. Contesto ok anche per `modules/telegram/bot.py:880` (`_esci_in_ordine`).
- `tests/test_unit_telegram_servizio.py:451` — il test V-1 della #503 (Ctrl-C a metà update). Rischio: modifiche entrate col merge. Esito ok: file intatto rispetto a HEAD. Intatti anche `scripts/telegram/` e `.gitignore`.
- `.claude/agents/memoria_revisore.md:2502` — righe di main #1024/#1026/#1029-BOT e #1067-BOT-merge. Rischio: righe perse. Esito ok:
  - rispetto a MERGE_HEAD ci sono solo aggiunte, cioè le righe del ramo #1040…#1043;
  - rispetto a HEAD si tolgono solo le 2 righe del doppione #1065 (riga più lezione), e ne resta una sola copia.
- `reports/stato_progetto.md:4` — c'è una sola riga «Ultimo aggiornamento», aggiornata a 375349cf con la #510. Il paragrafo «#528 (questo ramo)» è stato tolto. Esito: riserva (vedi sotto).
- Nessun marcatore di conflitto nel repo.

Riserva BASSA R-1044SM-1: la #510 è giusto che sparisca dalle «PR aperte», ed è citata in testa come mergiata. Però manca dall'elenco «Su main», a cui hai aggiunto la riga della #528 (`reports/stato_progetto.md:91`). È la stessa incoerenza della lezione #1065. Correzione: aggiungere una riga «#510 (375349cf, 19-12) Bot di verifica: falso rosso #494 corretto nel prompt…». Nota cosmetica, che c'era già in HEAD: la #529 compare due volte nelle «PR aperte», una volta come primo punto e una volta come «#529 (altra chat)».

Cosa non ho verificato:
- Non ho rilanciato i test: le 1098 prove verdi (verifica_bot + telegram_servizio) sono una tua dichiarazione. Il codice non cambia rispetto ai due genitori, quindi il rischio è basso.
- Non ho controllato via API che la #510 sia davvero mergiata: lo deduco da MERGE_HEAD.

Memoria: ho aggiunto la riga #1044-S-merge in coda a /tmp/claude-0/-home-user-Gas/bbb95bff-21f7-5fb1-9612-e74ec6e464ca/scratchpad/wtoff/.claude/agents/memoria_revisore.md. Non l'ho messa in staging e non ho lanciato lo script di commit, perché sono nel tuo worktree con un merge in corso.

Merge 91765355 (origin/main 6022b6da, #530): review #1046-S-merge, verdetto integrale:

## VERDETTO: APPROVATO CON RISERVE

Review #1046-S-merge. Merge in staging di origin/main 6022b6da (#530) dentro claude/telegram-offset-uscita (PR #529), nel worktree /tmp/claude-0/-home-user-Gas/bbb95bff-21f7-5fb1-9612-e74ec6e464ca/scratchpad/wtoff.

**Cosa ho controllato**
- `modules/telegram/bot.py:856` — `_conferma_offset`: all'uscita conferma a Telegram gli update già presi, con limit 1 e tetto di tempo. Gli errori, anche un secondo Ctrl-C, finiscono nel log e l'uscita va avanti. Rischio esaminato: che il merge abbia toccato il file. Esito: ok, non ci sono differenze in staging rispetto a HEAD. Lo stesso vale per `modules/telegram/bot.py:880` (`_esci_in_ordine`).
- `tests/test_unit_telegram_servizio.py:451` — test di Ctrl-C a metà di un update: verifica che la conferma porti offset 42 e che il log dica «update 41 interrotto». Rischio esaminato: test alterato o rotto dal merge. Esito: ok, file intatto; ho rilanciato la suite e passa.
- `modules/voice/tempi.py:1` e `tests/test_unit_voice_tempi.py:1` — sono uguali a MERGE_HEAD. Esito: ok.
- `scripts/telegram/*` e `.gitignore` non hanno differenze in staging. Nessun marcatore di conflitto.
- Test rilanciati da me: voice_tempi + telegram_servizio, 73 passati.
- `reports/stato_progetto.md:107` — la riga della #529 contiene tutti gli identificativi delle sue riserve che c'erano in HEAD (R-1040S-1..3, R-1041Sm-1, R-1042S-1/2, R-1044SM-1). Ci sono anche tutti gli R-1040..1044 delle altre sezioni. Nessuna riga doppia, una sola «Ultimo aggiornamento».

**Riserve (entrambe BASSE)**
1. R-1046Sm-1 BASSA: la #510, mergiata in 375349cf, è ancora in «PR aperte» (`reports/stato_progetto.md:108`), e la frase di testa (`reports/stato_progetto.md:106`) la dà ancora per aperta. L'errore viene da main, ma è esattamente il tipo di incoerenza che la V-1 del bot chiedeva di chiudere. Va tolta dalle aperte e aggiunta in «Su main».
2. R-1046Sm-2 BASSA: la riga di main `claude/voce-tempi-anticipo` (la #530) è stata tolta dalle aperte, ma la #530 non è entrata in «Su main», che si ferma ancora a 4207fd6c. Con quella riga sono uscite dallo stato anche le sue riserve R-1045S-1 e R-1045S-2 (COSMETICHE), che ora stanno solo nella memoria del revisore. Vanno riportate in «Su main» o in «Riserve aperte».

**Cosa NON ho verificato**: lo stato delle PR via API (non l'ho interrogato: per i merge mi sono basato su `git log MERGE_HEAD`). Non ho lanciato la CI completa, solo le due suite toccate.

**Memoria**: ho aggiunto in fondo a `.claude/agents/memoria_revisore.md` del worktree la riga #1046-S-merge e una lezione. Non è in staging. Il commit con `scripts/commit_memoria_revisore.sh` è stato bloccato dalla modalità automatica, perché avrebbe committato durante il merge in corso. Va quindi committata insieme al merge.

## §5 DELTA TEST DEL MOTORE

- `tests/test_unit_kernel.py` (come script): 1445 PASS, 0 FAIL (esecutore; gas.py non toccato, il file chiama run_bot).
- `tests/test_unit_telegram_servizio.py` + `tests/test_unit_telegram_voce.py`: 285 passed (esecutore); `tests/test_unit_notte.py`: 279 passed (esecutore; la verifica esterna ne conta 287 alla testa b1b5662a); `tests/test_unit_telegram_servizio.py`: 54 passed (revisore #1040-S).
- Dopo il merge 4b38973a: telegram_servizio + voice_tempi + telegram_voce 300 passed (questa sessione).

- Dopo 70561850: telegram_servizio 56 passed; telegram_voce + notte 518 passed (questa sessione). Mutante «tacere i 4xx»: 2 test falliscono.

- Dopo il merge 2cf8120b: telegram_servizio + voice_stt + voice_tts 314 passed (questa sessione).

- Dopo il merge d131dd80: verifica_bot + telegram_servizio 1098 passed (questa sessione).

- Dopo il merge 91765355: voice_tempi + telegram_servizio 73 passed (questa sessione e revisore #1046-S-merge).

## §6 STATO CI

Run sul ramo alla scrittura (`gh api repos/Gasss23/Gas/actions/runs?branch=claude/telegram-offset-uscita`):

```
50432912671 verifica-bot c1e3a49d completed success
50432910609 CI c1e3a49d completed success
50431303736 verifica-bot f4c2e20e completed success
```

- b1b5662a: verifica-bot neutral (APPROVATO CON RISERVE, decide l'operatore).
- e6ac3405: CI verde, verifica-bot neutral (APPROVATO CON RISERVE, solo BASSE già nello stato).
- 2e516063: CI verde, verifica-bot neutral (APPROVATO CON RISERVE: V-1 BASSA e V-2 COSMETICA, nello stato).
- f4c2e20e: CI verde, verifica-bot neutral (riserve V-1..V-3 BASSE e V-4 COSMETICA: corrette o nello stato).
- c1e3a49d: CI verde, verifica-bot neutral (V-1 BASSA sullo stato: corretta nel merge 91765355).
- 91765355 e il commit di fine-task: run non ancora disponibili alla scrittura dell'handoff.

## §7 RISERVE APERTE

- Bot #529 V-1 BASSA (4xx di getMe taciuto): corretta in 70561850. R-1042S-1 BASSA (LEGGIMI senza l'eccezione dei 4xx), R-1042S-2 BASSA (429 transitorio trattato come chiave revocata).
- Bot #529 V-2 BASSA, V-3/V-4 COSMETICHE; verifica esterna #529 V-1/V-2/V-3 BASSE, V-4 COSMETICA: dettagli in `reports/stato_progetto.md`, riga del ramo.

- R-1040S-1 BASSA: lanciato a mano in un terminale, il bot tocca comunque il file degli avvisi quando il problema finisce.
- R-1040S-2 BASSA: file .tmp a nome fisso; due scritture insieme possono perdere un conteggio (mai i messaggi).
- R-1040S-3 BASSA preesistente: un Ctrl-C nel ramo `except Exception` prima della pausa di 5 s esce senza conferma né chiusura della voce (finestra di microsecondi).
- Scelta dichiarata: un update interrotto a metà non si ripete (meglio un'azione persa e scritta nel log che ripetuta).
- Non verificato: Telegram vero (conferma dell'offset con timeout 0), launchd e systemd veri.

# HANDOFF — Dossier di fine sessione

**Sessione:** 2026-12-18 — tetto giornaliero di consumo della voce (richiesta di M1: note della #524 nello stato, poi un punto di autonomia della roadmap fuori dai file della #518/#519; R8 scelto con M1)

---

## §0 DECISIONI UMANE RICHIESTE

1. Merge della PR #526 (https://github.com/Gasss23/Gas/pull/526) secondo CLAUDE.md §10 (la mergia M1). Tocca il cancello (un divieto in più): secondo passaggio leggero di M1 o «mergia» dell'operatore.
2. Numeri del tetto da scegliere dall'operatore nel `.env` (`GAS_VOCE_TTS_CARATTERI_GIORNO`, `GAS_VOCE_STT_GIORNO`); dopo il merge pull e riavvio di server voce, ascolto e bot Telegram.

---

## §1 SCOPE & ESITO FETTE

- **Fetta 1 — note cosmetiche della #524 nello stato**: `FATTA`.
- **Fetta 2 — tetto giornaliero di consumo della voce** (R8): `FATTA`. `modules/voice/tetto.py`, innesti in `tts.py` e `stt.py`, divieto nel cancello, `tests/conftest.py`.
- **R-1057-1 (media)**: `FATTA` nel secondo giro (review #1058).
- **R-1058-1, R-1057-2, R-1057-5, test di concorrenza, R-1058-2/3**: `DEFERITA — basse o cosmetiche, o file della #518/#519; nello stato`.

---

## §2 GIT DIFF --STAT (sessione)

```
 .claude/agents/memoria_revisore.md |   6 ++++++
 .gitignore                         |   4 ++++
 modules/gate/gate.py               |   2 ++
 modules/voice/stt.py               |   6 +++++-
 modules/voice/tetto.py             | 117 +++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++
 modules/voice/tts.py               |   6 +++++-
 reports/diff_sessione.md           |  19 +++++++++++--------
 reports/handoff.md                 | n/d
 reports/roadmap.md                 |   2 +-
 reports/stato_progetto.md          |   6 ++++--
 reports/ultimo_report.md           |  24 ++++++++++--------------
 tests/conftest.py                  |  11 +++++++++++
 tests/test_unit_gate.py            |   3 +++
 tests/test_unit_voice_stt.py       |  26 ++++++++++++++++++++++++++
 tests/test_unit_voice_tts.py       |  83 +++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++
```

NB: regola «n/d» — il conteggio di `reports/handoff.md` non è misurabile al momento della scrittura; riga di totale tolta.

## §3 GIT LOG --ONELINE (sessione)

```
5fd3478c voce: tetto giornaliero di consumo per sintesi e trascrizione
14d08d30 chore(revisore): memoria review #1058 — APPROVATO CON RISERVE
cf2cd70a chore(revisore): memoria review #1057 — APPROVATO CON RISERVE
```

NB: il commit di fine-task che contiene questo file non compare in questo log, per costruzione. I commit sono stati scritti sopra bb484f41 e ribasati (ramo mai pushato prima) su main dopo il merge della #524 (1bec0e71): il diff del motore non cambia (la #524 tocca `tools/` e i suoi test); nella memoria del revisore il conflitto in coda è risolto tenendo le righe dei due lati.

## §4 VERDETTO DEL REVISORE (per commit motore)

Commit 5fd3478c — primo giro, review #1057 (verdetto integrale; le citazioni di riga si riferiscono al diff di quel giro):

## VERDETTO: APPROVATO CON RISERVE

Review #1057. Diff staged su `claude/voce-tetto-consumo` (base bb484f41): 8 file, +210/−2, sha256 del diff 215c4290. È identico prima e dopo la review, e il worktree coincide con l'indice. Ho letto CLAUDE.md (sez. 5, 8, 9, 10), le voci voce/R8 di reports/stato_progetto.md e la coda di .claude/agents/memoria_revisore.md. Il diff non contiene antipattern del Wall of Shame: niente slicing della history, niente output di tool simulato. I guardrail del kernel non sono toccati.

### Elementi del diff esaminati
- `modules/voice/tetto.py:70` — `consuma` segna il consumo prima della chiamata, sotto `fcntl.flock` su un `.lock` separato, con mkstemp e os.replace. Rischio esaminato: concorrenza tra server voce e bot. Sonda con 4 processi × 4 thread: il conto torna esatto (2400 su 2400) e non supera mai il tetto (300 su 300). Senza flock il conto arriva a 255 su 2400, quindi il lucchetto serve davvero. — ok.
- `modules/voice/tetto.py:78` — il giorno si calcola PRIMA di prendere il lucchetto. Rischio esaminato: cambio di giorno a metà. Sonda: una chiamata in ritardo col giorno vecchio azzera i conti del giorno nuovo (il 19 si arriva a 180 caratteri con tetto 100 e le trascrizioni ripartono da 0). La finestra è di millisecondi. — riserva BASSA.
- `modules/voice/tetto.py:109` — l'except chiude la voce col tetto acceso. Rischio esaminato: è la scelta giusta? È coerente col precedente `modules/telegram/avviso.py:15`, dove un conto illeggibile ferma tutto. Però il messaggio «voce ferma per oggi» è falso: con un file vuoto o rotto la voce resta chiusa anche nei giorni dopo (sondato il 25-12), e lo stesso vale con la variabile illeggibile. — riserva BASSA.
- `modules/voice/tetto.py:94` — `log.info` quando il tetto è raggiunto. Rischio esaminato: diagnosi dal log. Il root di Gas è a WARNING: ho sondato `isEnabledFor(INFO)` = False, quindi la riga non arriva mai in gas_debug.log. — riserva BASSA (insieme a quella sotto sul bot).
- `modules/voice/tts.py:217` e `modules/voice/stt.py:428` — rifiuto con 429 senza chiamata di rete, dopo `_cap_text`. Rischio esaminato: con il tetto spento cambia qualcosa? No: `limite == 0` esce subito e il file non si tocca (testato, e il mutante che toglie l'uscita viene ucciso). Rischio esaminato: un nuovo tentativo dentro la funzione conta due volte? No, il conto è uno solo. — ok.
- `modules/gate/gate.py:144` e `modules/gate/gate.py:349` — `.gas_voce_uso` aggiunto nei divieti di lettura e di scrittura (livello 3). Rischio esaminato: un prefisso che allarga troppo. Ho confrontato HEAD e indice su `.gas_voce/modelli/x.onnx`, `.gas_voce_buongiorno.json` e `.gas_voce_usato.txt`: nessun cambiamento. `.gas_voce_uso.json`, `.lock` e `.tmp` passano a DENY / livello 3 anche via run_command (echo, rm, cat). La modifica restringe soltanto. — ok.
- `tests/test_unit_voice_stt.py:1656` e `tests/test_unit_voice_tts.py:709` — test del tetto. Rischio esaminato: mutanti. Ne ho provati 8 sull'indice esportato (tts+stt+gate, 1106 passed). Uccisi: `>=`, fail-open e reset del giorno. Restano vivi: «0 chiude» (manca il test di «0 = nessun tetto»), «senza flock», «conta prima di `_cap_text`». «Senza controllo dict» e «scrittura non atomica» sopravvivono ma sono equivalenti nei test. — riserva BASSA/COSMETICA.
- Contesto: `tests/conftest.py:11` — neutralizza GAS_VOCE_BUONGIORNO e le variabili del CRM, ma non i due tetti nuovi. Vedi R-1057-1.
- Contesto: `modules/telegram/bot.py:293` — su GroqSTTError logga «Groq ha risposto 429» e all'operatore dice «Trascrizione non riuscita (Groq)». Contesto: `clients/voice/ascolto.py:1141` — su errore_voce l'ascolto smette di suonare in silenzio.

### Riserve
- **R-1057-1 MEDIA**: se l'operatore mette il tetto nel .env, `~/.zshrc` lo esporta in ogni terminale del Mac (fatto scritto in `tests/conftest.py`). A quel punto la suite pytest consuma il conto VERO `~/Gas/.gas_voce_uso.json`, condiviso col server e col bot, e dà falsi rossi. Sondato con GAS_VOCE_STT_GIORNO=100 esportato: 100 trascrizioni consumate dai test e 1 test fallito con GroqSTTError 429. Correzione da 2 righe in `tests/conftest.py` (autouse: `delenv` dei due tetti oppure `GAS_VOCE_USO_FILE` in tmp_path). Va chiusa prima del merge, perché una MEDIA aperta blocca il merge autonomo esteso.
- **R-1057-2 BASSA**: quando scatta il tetto, in gas_debug.log non resta il motivo vero. Il bot logga «Groq ha risposto 429» e dice «(Groq)», il ramo STT del server non logga nulla, il TTS del bot dice solo «Risposta vocale non riuscita». Correzione: in tetto.py `log.warning` al posto di `log.info`; il messaggio del bot va sistemato dopo la #518/#519.
- **R-1057-3 BASSA**: «voce ferma per oggi» (nel log e nella docstring del modulo) è falso per un file rotto o una variabile illeggibile, perché la voce resta chiusa finché qualcuno non sistema. Due strade: cambiare il testo, oppure azzerare in base alla data di modifica del file.
- **R-1057-4 BASSA**: il giorno va calcolato dentro il lucchetto, e l'azzeramento va fatto solo se il giorno salvato è più vecchio (le date ISO si confrontano come stringhe).
- **R-1057-5 BASSA**: sull'ascolto del Mac, che non ha schermo, al tetto si sente mezza risposta (frasi a pezzi) o un bip: lì il «solo testo» non esiste. È lo stesso comportamento di prima per ogni errore ElevenLabs, ma ora è prevedibile. In più `_SAFE_PATH_DENY_PREFIXES` in gas.py non ha `.gas_voce_uso` (vincolo dichiarato: blocca solo il cancello) e il T68s del kernel non lo copre.
- **COSMETICA**: una riga vuota in più in fondo a `tests/test_unit_voice_stt.py` e a `tests/test_unit_voice_tts.py`; manca un test esplicito di «0 / vuota = nessun tetto»; manca un test di concorrenza (il mutante «senza flock» resta vivo).

Le chiamate multiple per risposta sono corrette come conteggio per chiamata. L'anticipo riusato non conta due volte; quello scartato conta, ma è spesa vera. Le frasi fisse e la conferma sono in cache e contano una volta. Vicino al tetto la voce va a intermittenza: «Sì, signore?» passa e una risposta lunga no.

Secondo passaggio di sicurezza: nel contenuto la modifica al cancello aggiunge solo un divieto. Però CLAUDE.md, per il merge autonomo esteso, chiede il secondo passaggio OK per ogni fetta che tocca il cancello. Quindi serve un passaggio leggero di M1, oppure il «mergia» dell'operatore.

### Cosa non ho verificato
- Il comportamento vero sul Mac (flock su APFS, launchd, il `.env` esportato): non è riproducibile qui. La sonda R-1057-1 l'ho fatta esportando io la variabile.
- Windows: `fcntl` manca e l'import fallirebbe dentro synthesize_speech. Non è una piattaforma di Gas.
- Un blocco infinito di flock con un processo fermo che tiene il lucchetto: non sondato. La sezione critica tocca solo il disco locale.
- La suite `tests/test_unit_telegram_voce.py` non l'ho rilanciata sull'indice da sola (passa nella sonda col tetto esportato, 804 test totali, con il solo fallimento di R-1057-1). Il T68s del kernel non l'ho lanciato.

### Memoria
Ho scritto la riga contatore #1057 e 2 lezioni (tetti letti dal .env da neutralizzare in conftest; log.info che non arriva in gas_debug.log) in `/home/user/Gas/.claude/agents/memoria_revisore.md`. Committata con `scripts/commit_memoria_revisore.sh` (11d155c6). Il diff staged è intatto (sha256 215c4290) e non l'ho committato.

Commit 5fd3478c — secondo giro, review #1058 sul diff committato (verdetto integrale):

## VERDETTO: APPROVATO CON RISERVE

Review #1058. Ho riesaminato il diff staged su `claude/voce-tetto-consumo` (base bb484f41, 9 file, +256/−2). Lo SHA-256 del diff è 696c4cd8, uguale prima e dopo la review; worktree e indice coincidono. Letture obbligatorie fatte: CLAUDE.md, `reports/stato_progetto.md` e `.claude/agents/memoria_revisore.md` (dalla #1057 in poi). Il diff staged non l'ho committato.

**Elementi del diff esaminati**

- `tests/conftest.py:37` — nuova fixture automatica `_tetto_voce_isolato`: toglie i due tetti e manda il conto nella cartella finta. Rischio esaminato: R-1057-1, cioè la suite che consuma il conto vero in `~/Gas`. L'ho provato com'è sul Mac, con i tetti esportati (STT=1, TTS=5) e **senza** `GAS_VOCE_USO_FILE`, che è il caso reale. Ho lanciato le suite voce della CI più voce_ascolto e gate: 2141 passed, e nessun `.gas_voce_uso*` nella radice. Controprova sulla copia esportata dall'indice, togliendo la fixture: su stt+tts 88 failed e il file creato nella radice della copia. Quindi la fixture fa davvero il suo lavoro. — **ok**, R-1057-1 chiusa.
- `modules/voice/tetto.py:86` e `modules/voice/tetto.py:93` — il giorno si calcola dentro il lucchetto e i conti si azzerano solo se il giorno salvato è più vecchio. Rischio esaminato: una chiamata in ritardo che azzera il conto del giorno nuovo (R-1057-4); il mutante «!=» è ucciso dal test nuovo. Rischio nuovo trovato: un giorno salvato **nel futuro** o non in formato data non si azzera mai. Provato direttamente:
  - `"2027-01-05"` con oggi `2026-12-20` → rifiuto, conto bloccato;
  - `"OGGI"` e `"9999-12-31"` → rifiuto per sempre.
  In tutti questi casi il log dice «tetto di oggi raggiunto», che è falso. — **riserva** R-1058-1.
- `modules/voice/tetto.py:99` e `modules/voice/tetto.py:115` — il tetto raggiunto ora logga a warning e i testi dicono «finché non la sistemi / non controlli o sposti …». Rischio esaminato: avvisi che non arrivano in `gas_debug.log` (R-1057-2, parte log) e testi falsi (R-1057-3). Il mutante «info» è ucciso dal test con caplog. — **ok**.
- `modules/voice/tts.py:217` e `modules/voice/stt.py:428` — non cambiano rispetto alla #1057. Ho rilanciato il controllo di concorrenza: 6 processi, conti esatti (1800 su 1800 senza tetto vicino, 500 su 500 a tetto 500). — **ok**.
- `tests/test_unit_voice_tts.py:759` — il nuovo test «0 o vuoto = nessun tetto» uccide il mutante «0 chiude», che nella #1057 restava vivo. — **ok**.
- `tests/test_unit_voice_tts.py:770` — test del giorno salvato più nuovo. — **ok**. Il file però finisce ancora con una riga vuota, che è stata tolta solo nel file stt. — **riserva** COSMETICA R-1058-2.
- Contesto, file non toccato: `modules/voice/server.py:1674` — il server manda al client `exc.message`. `MOTIVO_TTS` e `MOTIVO_STT` dicono «raggiunto… per oggi» anche quando la voce è chiusa per un errore (file rotto, variabile illeggibile). — **riserva** COSMETICA R-1058-3, da sistemare insieme a R-1057-2.

**Mutanti** (5, sui test del tetto): uccisi «!=», «info», «>=», «0 chiude». Resta vivo «senza controllo str» (`salvato is None or …`): nessun test usa un giorno salvato che non sia una stringa.

**Riserve**

- **R-1058-1 BASSA**: un giorno salvato nel futuro o non in formato data blocca il conto (voce chiusa per giorni o per sempre) con un messaggio nel log sbagliato. Prima della correzione R-1057-4, col confronto «!=», si azzerava: è il suo prezzo. Proposta: validare il giorno salvato con `date.fromisoformat` (se fallisce, chiudere col log «illeggibile» oppure azzerare) e azzerare quando il giorno salvato è oltre domani, cioè un orologio sbagliato. Aggiungere un test con un giorno che non è una stringa. Rischio basso: il file lo scrive solo il codice, e Gas non può scriverlo (cancello, livello 3).
- **R-1058-2 COSMETICA**: riga vuota in fondo a `tests/test_unit_voice_tts.py`.
- **R-1058-3 COSMETICA**: i messaggi dell'eccezione non distinguono «tetto raggiunto» da «chiuso per errore»; il server li inoltra al client.
- Ancora aperte (le tieni già nello stato): R-1057-2 (messaggi di bot Telegram e server), R-1057-5 (ascolto senza schermo; `.gas_voce_uso` manca nei percorsi vietati di `gas.py` e nel test T68s del kernel) e il test di concorrenza per il mutante «senza flock».

**Rischi non verificati**

- Non ho provato il comportamento sul Mac vero, cioè col `.env` caricato da launchd dentro server voce e bot, né `fcntl.flock` su APFS: non si riproduce qui. Ho provato solo la suite coi tetti esportati.
- Non ho lanciato le suite fuori dalla CI voce/gate (notte, cassetta, kernel). La suite del kernel è uno script, non pytest, quindi la nuova fixture non la copre; lì però `synthesize_speech` compare solo in un controllo sulla struttura del codice, senza chiamate vere.
- Non ho controllato i messaggi del bot (R-1057-2): li hai rimandati a dopo la #518/#519.

**Memoria**: aggiunta la riga #1058 e due lezioni in `/home/user/Gas/.claude/agents/memoria_revisore.md`, committate da sole con `scripts/commit_memoria_revisore.sh` (b22dc80d). Il diff staged resta intatto (SHA 696c4cd8).

Sonde e copie usate:
- `/tmp/claude-0/s/503663808920/scratchpad/sonde1058/sonda_giorno.py`
- `/tmp/claude-0/s/503663808920/scratchpad/sonde1058/conc.py`
- `/tmp/claude-0/s/503663808920/scratchpad/staged1058.diff`

## §5 DELTA TEST DEL MOTORE

- `gas.py` non toccato; la suite del kernel (script) non usa il tetto.
- TTS + STT + cancello + voce Telegram: 1307 (su main 1bec0e71, contati in un worktree temporaneo) → 1323 passed (`1323 passed in 33.50s` dopo il rebase).
- Con i tetti esportati e un conto «vero» finto (`GAS_VOCE_STT_GIORNO=1 GAS_VOCE_TTS_CARATTERI_GIORNO=5 GAS_VOCE_USO_FILE=…`) STT + TTS 253 passed e il file non si crea (prova di R-1057-1); il revisore ha rifatto la prova sulle suite voce della CI senza `GAS_VOCE_USO_FILE`: 2141 passed.
- Nessun FAIL.

## §6 STATO CI

Run del branch `claude/voce-tetto-consumo` alla scrittura (`gh api …/actions/runs?branch=claude/voce-tetto-consumo`):

```
50407384732 verifica-bot 5fd3478c completed skipped
50407379464 CI 5fd3478c in_progress null
```

Mappatura commit→run:
- 5fd3478c (head del push): run CI 50407379464, in corso alla scrittura dell'handoff; verifica-bot 50407384732 skipped (etichetta `verifica` non ancora messa).
- 14d08d30, cf2cd70a: nessuna run su questo SHA (pushati insieme all'head; il loro albero è compreso in quello di 5fd3478c).
- Commit di fine-task (questo handoff): run non ancora disponibile alla scrittura dell'handoff.

## §7 RISERVE APERTE

- R-1058-1 BASSA: un giorno salvato nel futuro o non in formato data blocca il conto (voce chiusa) con un log «tetto di oggi raggiunto» falso; il file lo scrive solo il codice (Gas no, cancello).
- R-1057-2 BASSA: il bot dice «Trascrizione non riuscita (Groq)» e logga «Groq ha risposto 429»; il server non logga il motivo nel ramo STT (messaggi da sistemare dopo la #518/#519, che tocca `modules/telegram/bot.py`).
- R-1057-5 BASSA: sull'ascolto senza schermo al tetto si sente mezza risposta o un bip; `.gas_voce_uso` manca in `_SAFE_PATH_DENY_PREFIXES` di `gas.py` e nel T68s del kernel (file della #518/#519).
- Test di concorrenza mancante (mutante «senza flock» vivo; la concorrenza l'ha provata il revisore con 4-6 processi).
- R-1058-2 COSMETICA: riga vuota in fondo a `tests/test_unit_voice_tts.py`. R-1058-3 COSMETICA: i messaggi dell'eccezione non distinguono «tetto raggiunto» da «chiuso per errore».
- Non verificato: Mac vero (`.env` caricato da launchd, flock su APFS).

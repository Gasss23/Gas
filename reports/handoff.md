# HANDOFF — Dossier di fine sessione

**Sessione:** 2026-12-19 (tre aggiornamenti con main per il «Mergia tutte»: dopo la #519, la #507 e la #509) e 2026-12-18 — tetto giornaliero di consumo della voce (richiesta di M1: note della #524 nello stato, poi un punto di autonomia della roadmap fuori dai file della #518/#519; R8 scelto con M1)

---

## §0 DECISIONI UMANE RICHIESTE

0. 19-12: l'operatore ha detto «Mergia tutte»; la PR è aggiornata con main (merge 9ccba0e1, review #1064; poi merge 44e5e921 dopo la #507, review #1065, e merge 8e01b3c1 dopo la #509, review #1066) e la mergia M1 con la CI verde.
1. Merge della PR #526 (https://github.com/Gasss23/Gas/pull/526): decide l'operatore («mergia»): verifica-bot neutral perché la PR tocca `tests/test_unit_gate.py` (macchina del bot); verdetto testuale del bot APPROVATO CON RISERVE senza riserve medie o alte; secondo passaggio di M1 OK.
2. Numeri del tetto da scegliere dall'operatore nel `.env` (`GAS_VOCE_TTS_CARATTERI_GIORNO`, `GAS_VOCE_STT_GIORNO`); dopo il merge pull e riavvio di server voce, ascolto e bot Telegram.

---

## §1 SCOPE & ESITO FETTE

- **Fetta 1 — note cosmetiche della #524 nello stato**: `FATTA`.
- **Fetta 2 — tetto giornaliero di consumo della voce** (R8): `FATTA`. `modules/voice/tetto.py`, innesti in `tts.py` e `stt.py`, divieto nel cancello, `tests/conftest.py`.
- **R-1057-1 (media)**: `FATTA` nel secondo giro (review #1058).
- **R-1058-1**: `FATTA` nel terzo giro (review #1059), su richiesta del secondo passaggio di M1.
- **Verifica esterna V-1** (secondo strato in `gas.py`): docstring corretta; sondata dal revisore #1059, gravità bassa (= R-1057-5).
- **Fetta 3 — merge di main (#503, #518, #519) nella PR (19-12, «Mergia tutte»)**: `FATTA` (review #1064); R-1064-1 sistemata nello stato, R-1064-2 cosmetica.
- **Fetta 4 — merge di main (#507) nella PR (19-12, «Prima del verde, rifai il merge della #526 con main se serve», M1)**: `FATTA` (review #1065); R-1065-1 bassa e R-1065-2 cosmetica sistemate nello stato; riserve del bot su b1265bec nello stato.
- **Fetta 5 — merge di main (#509) nella PR (19-12, stessa richiesta di M1)**: `FATTA` (review #1066); R-1066-1/2 basse nello stato; nota cosmetica del bot su 018e2227 nello stato.
- **R-1059-1/2, R-1057-2, R-1057-5, test di concorrenza, R-1059-3, R-1058-2/3**: `DEFERITA — basse o cosmetiche, o file della #518/#519; nello stato`.

---

## §2 GIT DIFF --STAT (sessione)

```
 .claude/agents/memoria_revisore.md |  15 +++++++++++
 .gitignore                         |   4 +++
 modules/gate/gate.py               |   2 ++
 modules/voice/stt.py               |   6 ++++-
 modules/voice/tetto.py             | 122 ++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++
 modules/voice/tts.py               |   6 ++++-
 reports/diff_sessione.md           |  25 ++++++++++--------
 reports/handoff.md                 | n/d
 reports/roadmap.md                 |   2 +-
 reports/stato_progetto.md          |  13 ++++++----
 reports/ultimo_report.md           |  34 +++++++++++++++----------
 tests/conftest.py                  |  11 ++++++++
 tests/test_unit_gate.py            |   3 +++
 tests/test_unit_voice_stt.py       |  26 +++++++++++++++++++
 tests/test_unit_voice_tts.py       |  84 +++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++
```

NB: regola «n/d» — il conteggio di `reports/handoff.md` non è misurabile al momento della scrittura; riga di totale tolta.

## §3 GIT LOG --ONELINE (sessione)

```
8e01b3c1 Merge di main (#509) nella #526
018e2227 docs(fine-task): report della #526 dopo il merge di main con la #507
44e5e921 Merge di main (#507) nella #526
b1265bec docs(fine-task): report della #526 dopo il merge di main
9ccba0e1 Merge di main (#518, #519, #503) nella #526
540fe1bf docs(fine-task): report della #526 dopo il terzo giro
1adc1c89 voce: il conto del tetto riparte a ogni giorno diverso da oggi
c518b549 chore(revisore): memoria review #1059 — APPROVATO CON RISERVE
ac54335d docs(fine-task): report del tetto giornaliero della voce, PR #526
5fd3478c voce: tetto giornaliero di consumo per sintesi e trascrizione
14d08d30 chore(revisore): memoria review #1058 — APPROVATO CON RISERVE
cf2cd70a chore(revisore): memoria review #1057 — APPROVATO CON RISERVE
```

NB: il commit di fine-task che contiene questo file non compare in questo log, per costruzione. La base è ora daaad1a9 (main dopo la #509, entrata col merge 8e01b3c1; prima ff2cf804, main dopo la #507, entrata col merge 44e5e921; prima ancora 621226cd, main dopo la #519, entrata col merge 9ccba0e1). I primi commit sono stati scritti sopra bb484f41 e ribasati (ramo mai pushato prima) su main dopo il merge della #524 (1bec0e71): il diff del motore non cambia (la #524 tocca `tools/` e i suoi test); nella memoria del revisore il conflitto in coda è risolto tenendo le righe dei due lati.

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

Commit 1adc1c89 — terzo giro, review #1059 (verdetto integrale):

## VERDETTO: APPROVATO CON RISERVE

Review #1059: diff staged su `claude/voce-tetto-consumo` (head ac54335d, 2 file, +21/−15). Lo sha256 del diff è e8faad90 ed è uguale prima e dopo la review; worktree e indice coincidono. Ho fatto le tre letture obbligatorie (CLAUDE.md, la riga 101 di `reports/stato_progetto.md`, le righe #1057 e #1058 della mia memoria). Nessuno slicing della history e nessuna simulazione di tool: il diff non tocca il giro del modello. Le 1328 prove (tts, stt, gate, telegram_voce) passano anche sull'indice esportato.

**Righe del diff esaminate**
- `modules/voice/tetto.py:98`: ora c'è `if salvato != giorno:` e i conti ripartono da zero per ogni giorno diverso da oggi. Ho cercato un'eccezione con valori strani nel campo «giorno». Ho provato `[1]`, `{"a":1}`, NaN, `True` e `""` oltre ai 6 casi del test: nessuna eccezione, si riparte da zero e si conta. — **ok, R-1058-1 chiusa.**
- `tests/test_unit_voice_tts.py:770`: il test è parametrizzato su passato, futuro, «9999-12-31», «OGGI», 7 e None. Ho controllato se protegge davvero la correzione con 3 mutanti su una copia dell'indice:
  - «vecchio `<`»: ucciso (3 fallimenti: 2027-01-05, 9999-12-31, OGGI);
  - «mai azzera»: ucciso;
  - «azzera tenendo gli altri conti»: ucciso (il test controlla che `stt_richieste` sparisca).
  — **ok.**
- `modules/voice/tetto.py:91`: il giorno si legge dentro il lucchetto. Con il `!=` questa posizione diventa portante: è proprio l'argomento della docstring. Il mutante «giorno letto fuori dal lucchetto» resta **vivo** (22 prove passate). Il test tolto era l'unico che proteggeva R-1057-4. — **riserva R-1059-2.**
- `modules/voice/tetto.py:27`: la docstring dice che «il secondo strato» non comprende il conto. In realtà manca il terzo strato (vedi la verifica qui sotto): la frase sbaglia per eccesso di prudenza. — **riserva R-1059-3 (cosmetica).**

**Verifica esterna #526 V-1: il fatto regge, la conseguenza no**

Ho fatto una sonda sul kernel vero, in una radice temporanea, chiamando `execute_tool_call` direttamente, cioè **saltando il cancello**.
- `gas.py:2948`: `_SAFE_PATH_DENY_PREFIXES` non contiene `.gas_voce_uso`, e `_safe_path` restituisce il percorso. Questo è confermato.
- Primo strato, il cancello. In `run_turn` c'è `gate_classify` prima di ogni esecuzione (`gas.py:7046`). Anche le azioni firmate ripassano dal cancello (`gas.py:4797`).
- Secondo strato, già presente. `execute_tool_call` ricontrolla sul percorso risolto:
  - in scrittura il livello 3 (`gas.py:6431`);
  - in lettura `lettura_consentita` (`gas.py:3658`).

  Entrambi usano le liste di `modules/gate/gate.py:349`, che comprendono il conto.
- Esiti della sonda a cancello saltato:
  - `write_file` su `.gas_voce_uso.json`, `.GAS_VOCE_USO.JSON`, `./sub/../.gas_voce_uso.json`, `.gas_voce_uso.json.lock` e un collegamento simbolico `innocuo.json`: «non si scrive mai» in tutti i casi. Il conto è rimasto invariato.
  - `read_file` e `leggi_righe`, anche attraverso il collegamento simbolico: «non si può leggere».
  - `cerca_testo` ed `elenca_cartella` sulla radice saltano il file.
  - `run_command` è spento: l'elenco dei comandi ammessi è vuoto.
  - Il cervello `claude -p` gira con `--tools ""` (`brains/claude_cli.py:572`), quindi non ha strumenti propri.
- Non ho trovato nessuna strada del modello che scriva o legga il conto senza passare da almeno due controlli. Manca solo un **terzo** strato, `_SAFE_PATH_DENY_PREFIXES`.
- **Gravità proposta: BASSA, non media.** È una questione di coerenza con gli altri conti, per esempio `.gas_notifiche_uso`, che sta in tutte e due le liste.
- Rimandare la correzione ha senso: via REST risulta che #518 e #519 sono aperte e toccano `gas.py` e `tests/test_unit_kernel.py`. Quando si aggiunge la voce, va aggiunta anche alla lista del T68s (`tests/test_unit_kernel.py:4689`).

**Riserve**
- **R-1059-1 BASSA.** Il `!=` presume che i due processi che scrivono il conto (server voce e bot) vedano la stessa data. Se vedono date alterne, per esempio con fusi orari diversi, ogni chiamata azzera il conto. Sonda: 12 chiamate da 5 caratteri con tetto 10 → 60 consumati. Col vecchio `<` il tetto reggeva. Oggi nessun plist imposta TZ: probabilità bassa. Rimedio, a scelta di M1: scriverlo nella docstring, oppure considerare come stesso giorno un salvato uguale a «domani» e azzerare solo oltre domani.
- **R-1059-2 BASSA.** Manca un test che leghi la lettura del giorno al lucchetto. Per esempio: un `flock` finto che registra la chiamata, e una data finta il cui `today()` controlla che il lucchetto sia già stato preso.
- **R-1059-3 COSMETICA.** Correggere la docstring: il conto manca nel terzo strato, non nel secondo.
- **Ancora aperte:**
  - R-1058-2 COSMETICA: il file `tests/test_unit_voice_tts.py` finisce ancora con una riga vuota, e il diff tocca proprio la fine del file;
  - R-1058-3 cosmetica, R-1057-2 bassa, R-1057-5 bassa e il test di concorrenza.
- La riga 101 di `reports/stato_progetto.md` va aggiornata: R-1058-1 è chiusa, V-1 va segnata bassa, e vanno aggiunte le nuove riserve.

**Rischi esclusi**
- Non ho verificato il comportamento sul Mac: disco APFS che non distingue maiuscole e minuscole, fuso orario reale dei servizi launchd. Qui non si riproduce: ho provato solo su Linux con un fuso unico.
- Non ho rifatto la prova di concorrenza a 6 processi. Nel lucchetto è cambiata solo la condizione; l'ultima prova è della #1058.
- Non ho controllato gli strumenti IRREVERSIBILI (sempre alla firma) come `computer_use` e `browser_submit`, né il dev-agent di `richiedi_sviluppo`, che per costruzione scrive nel repo attraverso le PR.

**Memoria**
- La riga #1059 e due lezioni sono in `/home/user/Gas/.claude/agents/memoria_revisore.md`, committate da sole con `scripts/commit_memoria_revisore.sh` (commit c518b549).
- Il diff staged non è stato committato ed è intatto (sha256 e8faad90).
- Le sonde sono in `/tmp/claude-0/s/503663808920/scratchpad/r1059/` (`sonda_kernel.py`, `sonda_cerca.py`, `sonda_alterna.py`, `muta.py`).

Commit 9ccba0e1 — merge di main (#503, #518, #519), review #1064 (verdetto integrale):

## VERDETTO: APPROVATO CON RISERVE

Review #1064. Ho rivisto il merge staged di origin/main 621226cd (che porta #503, #518 e #519) dentro `claude/voce-tetto-consumo` 540fe1bf (PR #526). La base comune è 1bec0e71. L'impronta sha256 del diff staged contro HEAD è 079288c8: era uguale a inizio e a fine review. Il worktree coincide con l'indice. main e il ramo remoto non si sono mossi durante la review (ls-remote: 621226cd e 540fe1bf).

Ho letto prima CLAUDE.md, `reports/stato_progetto.md` (solo le parti che servivano) e la memoria del revisore. Dalla memoria ho applicato le lezioni sui merge: confronto di ogni file col genitore giusto, impronta dei diff già approvati, catena dell'intestazione, doppioni con `uniq -d`, riga corta di main contro riga dettagliata del ramo.

**Elementi del diff esaminati**
- `.gitignore:84` — main aggiunge `.gas_telegram.lock`, il ramo aggiunge `.gas_voce_uso.json` e le sue due varianti (`.gitignore:87`). Rischio: righe perse nell'unione. Esito **ok**: l'indice è identico a `git merge-file` dei tre lati e ci sono tutte le righe dei due lati.
- `modules/telegram/bot.py:690` — il gestore SIGTERM della #503 solleva KeyboardInterrupt. Rischio: il codice del ramo lo inghiotte a metà conto, sotto il lucchetto. Esito **ok**: `modules/voice/tetto.py:112` è `except BaseException` con `raise`, e `modules/voice/tetto.py:119` prende solo `Exception`. L'interruzione passa, il lucchetto si libera con il `with`.
- `tests/test_unit_telegram_servizio.py:330` — il test nuovo di main lancia `gas.py telegram` in un sottoprocesso, con l'ambiente ereditato. Rischio: senza isolamento il conto vero si consuma. Esito **ok**: la fixture autouse di `tests/conftest.py:37` toglie i tetti e punta `GAS_VOCE_USO_FILE` a una cartella finta. Il sottoprocesso eredita quella.
- Contesto, `modules/gate/gate.py:144` e `modules/gate/gate.py:349` — main non tocca `gate.py`, quindi resta la versione del ramo. Ho sondato il cancello sull'indice esportato: `.gas_voce_uso.json`, `.lock`, il nome in maiuscolo e `./x/../` danno DENY al livello 3; `.gas_telegram.lock` dà DENY. Esito **ok**.
- `reports/stato_progetto.md:104` e `reports/stato_progetto.md:107` — righe #526 e #519 dello stato. Esito **riserva**, vedi R-1064-2.

**File del motore**
- Nessun file del motore è toccato da tutti e due i lati.
- Ogni file del solo main è uguale a MERGE_HEAD: `gas.py`, sottofondo, notte, `bot.py`, `scripts/telegram/`, `ci.yml`, perimetro, test.
- Ogni file del solo ramo è uguale a HEAD: `tetto.py`, `tts.py`, `stt.py`, `gate.py`, `conftest.py`, test di tts, stt e gate.
- Il codice del ramo corrisponde a quello approvato: 14d08d30..5fd3478c ha impronta 696c4cd8 (review #1058), c518b549..1adc1c89 ha e8faad90 (review #1059). I commit di soli report non toccano il motore.
- Main non aggiunge nuovi chiamanti di `synthesize_speech` o `transcribe_audio`.

**Memoria, marcatori, stato**
- Memoria: unione esatta, 2559 + 9 + 35 = 2603 righe, nessuna riga persa, numero più alto #1063.
- Nessun marcatore di conflitto.
- Stato: una sola riga «Ultimo aggiornamento», 52 voci (la nuova, quella del ramo e le 50 di main), nessuna voce persa.
- Le righe dello stato che mancano rispetto ai due lati sono tutte sostituzioni volute.
- Il paragrafo «Elenco controllato…» l'aveva già tolto main, in b6ba1699.
- La riga corta della #526 portata da main non contiene fatti che manchino in quella dettagliata.

**Test**, sull'indice esportato, coi tetti esportati (TTS=5, STT=1) e senza `GAS_VOCE_USO_FILE`, cioè il caso del Mac:
- kernel: 1445 PASS, 0 FAIL;
- servizio, sottofondo, tts, stt, gate, telegram_voce, notte, ingest_fonti: 2094 passed;
- passo voce della CI, con voice_server, voice_contesto, prova_voci e telegram_servizio: 926 passed;
- nessun file `.gas_voce_uso*` creato nella radice.

Ho controllato anche il tuo file dei test (`/tmp/claude-0/s/503663808920/scratchpad/test526.txt`): kernel 1445/0 e 1756 passed, lanciati dopo l'ultimo aggiornamento dell'indice.

**Riserve**
- **R-1064-1 BASSA**:
  - tra le PR aperte dello stato mancano #507, #509 e #528, aperte secondo l'API e assenti da tutti e due i lati;
  - R-1057-2 e R-1057-5 sono ancora scritte «dopo la #518/#519», ma la #518/#519 ora è su main: si possono fare.
  
  Da sistemare nel fine-task.
- **R-1064-2 COSMETICA**:
  - `reports/stato_progetto.md:107`: la #519, segnata mergiata, dice ancora «Da mergiare dopo la #518 (o al suo posto)»;
  - `reports/stato_progetto.md:104`: la riga #526 chiude con «secondo passaggio leggero di M1 o «mergia» dell'operatore», cose già avvenute; e «riavvio del bot» non nomina il kickstart del servizio launchd;
  - nell'intestazione la voce 18-12 del ramo sta tra la nuova del 19-12 e quelle del 19-12 di main;
  - i doppioni #499/#501 e #504 nelle righe 145-147 vengono da main (= R-1063-1, non ancora corretta);
  - `.gas_voce_buongiorno*` ora sta sotto il commento del lucchetto Telegram (lo ha portato main).

**Rischio escluso**: non ho verificato il comportamento sul Mac, cioè il servizio launchd vero, il `.env` reale e il fuso orario di server voce e bot (R-1059-1). Non si riproduce qui. Non ho rifatto la review del codice di main (#503, #518, #519): è già passato dalle review #1035-S-merge, #1036-S, #1045, #1062 e #1063. Qui ho controllato solo che sia arrivato identico e come interagisce col ramo.

**Memoria**: ho aggiunto in coda a `/home/user/Gas/.claude/agents/memoria_revisore.md` la riga contatore #1064 e una lezione nuova, sulle riserve rimandate a «dopo la #N» che il merge rende eseguibili. Non ho committato e non ho lanciato `commit_memoria_revisore.sh`, perché il merge è in corso. Il file ora differisce dall'indice di 2 righe: va rifatto `git add .claude/agents/memoria_revisore.md` prima di chiudere il merge. Poi va ricalcolato il marcatore con `segna_review_ok.sh`, perché l'impronta del diff staged cambia.

Merge 44e5e921 — merge di main (#507), review #1065: verdetto integrale RIEMESSO dal revisore con le citazioni dei file del ramo, dopo il rifiuto del gate B sulla prima stesura (una sola citazione di file del diff di sessione: le altre erano di codice arrivato da main). Stesso esito, stesse riserve; la prima stesura è incollata integrale sotto, in un blocco di codice.

Nota dell'agente, fuori dal verdetto: le righe dello stato citate sotto sono quelle dell'indice del merge; dopo le correzioni di R-1065-1/2 nel commit di fine-task la numerazione è cambiata. Le due righe della memoria sono entrate nel commit di fine-task, dopo il commit del merge fatto col marcatore dell'indice revisionato (02258601).

## VERDETTO: APPROVATO CON RISERVE

Riemissione della review #1065, chiesta perché il gate B contava una sola citazione di file del diff. Esito e riserve sono gli stessi della prima emissione. Ho aggiunto le citazioni dei file del diff di sessione ff2cf804..HEAD (44e5e921): sono i punti che avevo già controllato per gli incroci col merge, e li ho riletti a HEAD. Il merge 44e5e921 non cambia il codice del ramo: `modules/voice`, `modules/gate` e `tests/conftest.py` sono identici al primo genitore.

Oggetto: secondo merge di origin/main ff2cf804 (#507) dentro `claude/voce-tetto-consumo` b1265bec (PR #526), base 621226cd. Diff staged revisionato: sha256 02258601 contro HEAD e 98f02842 contro MERGE_HEAD, uguale prima e dopo la review. Ogni file viene dal genitore giusto:
- **file arrivati solo da main** (`clients/voice/*`, unit systemd, `tests/test_unit_server.py`, `tests/test_unit_voice_server.py`, bacheca): uguali a MERGE_HEAD, e l'albero di ff2cf804 è la head #507 ae6da342;
- **file del solo ramo**: uguali a HEAD;
- **memoria**: unione esatta, 2594 + 11 + 11 righe;
- nessun marcatore di conflitto, nessun file del motore toccato da tutti e due i lati.

Elementi del diff esaminati:
- `modules/voice/tetto.py:112` — scrittura del conto: `except BaseException` toglie il file temporaneo e rilancia (`modules/voice/tetto.py:117`); l'`except Exception` esterno (`modules/voice/tetto.py:119`) non cattura il KeyboardInterrupt. Rischio: che il tetto inghiotta il SIGTERM trasformato in Ctrl-C (dai segnali dei client della #507 e del bot della #503). Esito: ok, il segnale arriva fino al chiamante.
- `modules/voice/tts.py:217` — `tetto.consuma(tetto.TTS, len(text))` prima della chiamata a ElevenLabs; a tetto pieno solleva `ElevenLabsTTSError(429, ...)`. Rischio: che il 429 del tetto apra sessioni nuove nei client della #507. `da_riprovare` reagisce solo al 401 (contesto: `clients/voice/sessione_voce.py:174`). Esito: ok.
- `modules/voice/stt.py:428` — lo stesso per la trascrizione: `GroqSTTError(429, ...)`. Rischio e esito come sopra: ok.
- `tests/conftest.py:37` — la fixture automatica `_tetto_voce_isolato` spegne i tetti e mette il conto in una cartella finta. Rischio: che i test nuovi della #507 consumino il conto vero. Quei test non importano `modules.voice.tts` né `stt`: provano solo la sessione e le aperture dei client contro socket locali (contesto: `tests/test_unit_voice_server.py:4621`, `tests/test_unit_voice_server.py:4259`). Il server voce vero dei test end-to-end gira dentro il processo di pytest, quindi sotto la fixture (contesto: `tests/test_unit_voice_server.py:4480`). Il filtro delle variabili GAS_ vale solo per il client lanciato a parte, che non sintetizza (contesto: `tests/test_unit_voice_server.py:4495`). Esito: ok.
- `modules/gate/gate.py:144` e `modules/gate/gate.py:349` — `.gas_voce_uso` vietato nel cancello e al livello 3. Rischio: che il merge lo perda. La #507 non tocca il cancello e le due voci sono presenti a HEAD. Esito: ok.

Altri punti controllati (contesto, file di main fuori dal diff di sessione):
- `clients/voice/ascolto.py:1187` e `clients/voice/browser_server.py:411`: un server lento dà il codice «apertura scaduta», non «rete giù»; nessun incrocio col tetto.
- `clients/voice/sessione_voce.py:450`: alias dei nomi vecchi tenuti, nessun file del ramo li usa.
- `scripts/server/systemd/gas-telegram.service.in:21` e `scripts/server/systemd/gas-telegram.service.in:24`, con `tests/test_unit_server.py:108`: niente nella unit impedisce di scrivere il conto o taglia la chiusura.

Test sull'indice esportato, coi tetti accesi nell'ambiente (TTS=5, STT=1) e senza `GAS_VOCE_USO_FILE`:
- **mio giro** (voice_server, tts, stt, server, gate): 1502 passati, 2 saltati (manca shellcheck; un test che non gira da root); nessun file del conto creato nella radice;
- **giro del chiamante**: 1922 passati, 2 saltati.

Riserve:
- **R-1065-1 BASSA** — lo stato dà ancora aperta la #507, che è mergiata (ff2cf804; via REST merged=true):
  - `reports/stato_progetto.md:101` (riga in «PR aperte» con «neutral: decide l'operatore») e `reports/stato_progetto.md:110` («#507, #509, #528: aperte»);
  - manca nell'elenco «Su main» (vicino a `reports/stato_progetto.md:86`);
  - manca in «Da fare sul Mac» il pull con il riavvio di ascolto e pagina (`clients/voice` gira sul Mac);
  - le riserve della #507 stanno solo in quella riga: vanno portate in «Riserve aperte» con il segno «mergiata»;
  - è incoerente con la scelta fatta per #518/#519. Da sistemare nel fine-task.
- **R-1065-2 COSMETICA** — tre righe per la #504:
  - la terza, portata da main, è la versione vecchia (`reports/stato_progetto.md:146`, «Il ramo `claude/voce-sigterm-basse` chiude»), accanto alla nuova (`reports/stato_progetto.md:148`) e alla corta (`reports/stato_progetto.md:144`);
  - in più, la riga #526 (`reports/stato_progetto.md:105`) non dice ancora del secondo aggiornamento con questa review.

Cosa non ho verificato, e perché:
- client voce sotto launchd vero sul Mac e unit systemd su un server vero: qui non si possono riprodurre;
- suite del kernel non rilanciata: il merge non tocca `gas.py` né i moduli del kernel;
- handoff, ultimo_report e diff_sessione: non letti nel contenuto, li riscrive il fine-task.

Per questa riemissione non ho toccato memoria né file e non ho fatto commit. La riga contatore #1065 resta quella già scritta nella prima emissione.

Prima stesura della review #1065 (rifiutata dal gate B), integrale:

```
## VERDETTO: APPROVATO CON RISERVE

Review #1065 del merge staged di origin/main ff2cf804 (#507) dentro `claude/voce-tetto-consumo` b1265bec (PR #526), base 621226cd. Ho letto prima CLAUDE.md (sezione 5), lo stato (`reports/stato_progetto.md`) e la mia memoria. L'impronta sha256 del diff staged è 02258601 contro HEAD e 98f02842 contro MERGE_HEAD, uguale prima e dopo la review. Prima che scrivessi la memoria, i file sul disco erano uguali all'indice.

**Ogni file viene dal genitore giusto**
- I file del solo main sono identici a MERGE_HEAD: `clients/voice/*`, `scripts/server/systemd/gas-telegram.service.in`, `tests/test_unit_server.py`, `tests/test_unit_voice_server.py`, `reports/bacheca.md`.
- L'albero di ff2cf804 è identico alla head della #507 (ae6da342). `clients/` non è cambiato da abf3ad5a, il codice già approvato con la review #1031-S.
- I file del solo ramo sono identici a HEAD: tetto, tts, stt, gate, conftest, i test, `.gitignore`, handoff, ultimo_report, diff_sessione, roadmap. L'ultimo commit del ramo (b1265bec) tocca solo documenti.
- Nessun file del motore è toccato da tutti e due i lati.
- Non ci sono marcatori di conflitto e `git diff --check` è pulito.
- Solo due file sono diversi da entrambi i genitori: la memoria e lo stato.

**Memoria e stato**
- Memoria: unione esatta, 2594 + 11 + 11 = 2616 righe, nessuna riga persa. Main inserisce a metà file, quindi l'ho controllata riga per riga.
- Stato: unite le intestazioni «Ultimo aggiornamento». La catena di main era ridotta a una sola voce, quella del ramo è intera.
- Tolte giustamente le righe #518/#519: restano in «Su main» (`reports/stato_progetto.md:86`) e nelle riserve.
- Tolta giustamente la riga corta della #526: quella lunga del ramo contiene già tutti i suoi fatti.

**Elementi del diff esaminati**
- `clients/voice/ascolto.py:1187`: con `except TimeoutError` un server lento diventa CODICE_SCADUTA, non «rete giù». Rischio esaminato: che si leghi col 429 del tetto. Il 429 del tetto arriva sulla sintesi (/tts), non sull'apertura della sessione (/voce/sessione), e `da_riprovare` reagisce solo al 401 (`clients/voice/sessione_voce.py:174`). Esito: ok.
- `clients/voice/browser_server.py:411`: lo stesso caso per la pagina. Rischio esaminato: il nome vecchio della funzione dei segnali importato altrove. Gli alias restano (`clients/voice/sessione_voce.py:450`) e nessun file del ramo usa i nomi vecchi. Esito: ok.
- `tests/test_unit_voice_server.py:4621` e `tests/test_unit_voice_server.py:4259`: i test nuovi della #507. Rischio esaminato: che chiamino la sintesi o la trascrizione vere col tetto. Le righe aggiunte non importano mai `modules.voice.tts` né `stt`. Usano solo `sessione_voce` e le funzioni di apertura dei client, contro socket locali, più un sottoprocesso che apre solo la sessione. Il server voce vero dei test end-to-end (`tests/test_unit_voice_server.py:4480`) gira nel processo di pytest, quindi vale la fixture automatica del conftest (`tests/conftest.py:37`). Il filtro che toglie le variabili GAS_ (`tests/test_unit_voice_server.py:4495`) vale solo per il client lanciato a parte, che non sintetizza. Esito: ok.
- `scripts/server/systemd/gas-telegram.service.in:21` (TimeoutStopSec=120) e `scripts/server/systemd/gas-telegram.service.in:24` (SuccessExitStatus=3), con il test `tests/test_unit_server.py:108`. Rischio esaminato: che la unit impedisca di scrivere il conto del tetto o tagli la chiusura. Non ci sono ReadOnly, Protect* o PrivateTmp, e il tetto rilancia il KeyboardInterrupt del SIGTERM (verificato nella review #1064). Esito: ok.

**Test**
- I miei, sull'indice esportato, coi tetti accesi nel terminale (TTS=5, STT=1) e senza `GAS_VOCE_USO_FILE`: voice_server + tts + stt + server + gate, 1502 passati e 2 saltati (shellcheck non installato; un test che non gira da root). Nessun file del conto creato nella radice.
- I tuoi, in `/tmp/claude-0/s/503663808920/scratchpad/test526b.txt`: 1922 passati, 2 saltati.

**Riserve**
- **R-1065-1 BASSA**: lo stato dà ancora la #507 come aperta, ma è mergiata (ff2cf804; via REST risulta merged=true; oggi sono aperte #528, #526, #510, #509, #413).
  - `reports/stato_progetto.md:101` la mette tra le «PR aperte» con «neutral: decide l'operatore».
  - `reports/stato_progetto.md:110` dice «#507, #509, #528: aperte».
  - La #507 manca nell'elenco «Su main».
  - In «Da fare sul Mac» manca pull e riavvio di ascolto e pagina: `clients/voice` gira sul Mac.
  - Le sue riserve (R-1027S-1, R-1028S-2, R-1029S-1/2, R-1031S-2, V-2 del bot su atexit da Python 3.12, BASSE del secondo passaggio di M1) stanno solo in quella riga: vanno portate in «Riserve aperte» col segno «mergiata».
  - È incoerente con la scelta fatta per #518/#519. Da sistemare nel fine-task.
- **R-1065-2 COSMETICA**: `reports/stato_progetto.md:146` è una terza riga #504 portata da main, la versione vecchia («Il ramo `claude/voce-sigterm-basse` chiude»), accanto alla nuova (`reports/stato_progetto.md:148`) e a quella corta (`reports/stato_progetto.md:144`). Inoltre la riga #526 (`reports/stato_progetto.md:105`) non dice ancora del secondo aggiornamento con questa review.

**Cosa non ho verificato**
- Client voce sotto launchd vero sul Mac e unit systemd su un server vero: non riproducibili qui.
- Suite del kernel non rilanciata: il merge non tocca `gas.py` né i moduli del kernel, e i lati del motore sono identici ai genitori.
- Handoff, ultimo_report e diff_sessione non controllati nel contenuto: sono quelli del ramo e li riscrive il fine-task.

**Memoria**
- Ho aggiunto in coda a `/home/user/Gas/.claude/agents/memoria_revisore.md` la riga contatore #1065 e una lezione. Il numero più alto nel file ora è 1065.
- Le due righe sono solo sul disco: non nell'indice e senza commit (l'indice resta 02258601).
- Quando le aggiungi al merge il diff staged cambia: rigenera il marcatore della review dopo averle aggiunte.
- Nota: un mio primo tentativo di scrivere la memoria da Bash è stato fermato dal gate della review, perché il marcatore non corrisponde ancora al diff staged; la riga l'ho poi scritta con Edit. Non ho fatto nessun commit.
```

Merge 8e01b3c1 — merge di main (#509), review #1066 (verdetto integrale).

Nota dell'agente, fuori dal verdetto: il merge è stato committato col marcatore dell'indice revisionato (cbcc718a), senza le due righe della memoria; quelle righe sono entrate nel commit di fine-task insieme ai report. Le suite che il revisore non ha fatto (server voce, contesto, voce Telegram, cancello) le ho fatte girare prima del commit: 1718 passed.

## VERDETTO: APPROVATO CON RISERVE

Review #1066: terzo merge staged di origin/main daaad1a9 (porta la #509) nel ramo `claude/voce-tetto-consumo`, HEAD 018e2227 (PR #526), base ff2cf804.
- sha256 del diff staged: cbcc718a. Era uguale prima e dopo la review.
- Il worktree era uguale all'indice prima della mia riga di memoria.
- Letture obbligatorie fatte: CLAUDE.md §5/§8/§10, `reports/stato_progetto.md` (parti che servono), coda della memoria (lezioni #1065 e #1039-S-merge applicate).

**Ogni file viene dal genitore giusto (confrontati i blob dell'indice con HEAD, MERGE_HEAD e la base):**
- Uguali a MERGE_HEAD: `modules/voice/server.py`, `modules/voice/tempi.py`, `.github/workflows/ci.yml`, `tests/test_unit_voice_tempi.py`. Sono tutti file toccati solo da main.
- Uguali a HEAD: `modules/voice/tetto.py`, `tts.py`, `stt.py`, `modules/gate/gate.py`, `tests/conftest.py`, i test del ramo, `.gitignore`, `reports/roadmap.md`, e handoff/ultimo_report/diff_sessione.
- Memoria: unione dei due lati. Le 13 righe aggiunte dal ramo e le 5 di main ci sono tutte.
- Stato: unione con le modifiche che hai dichiarato.
- Nessun marcatore di conflitto.
- Stato delle PR verificato via API REST: #509 merged (daaad1a9), #528 aperta, #526 aperta con head 018e2227.

**Elementi esaminati:**
1. `modules/voice/tts.py:217` — il tetto rifiuta con `ElevenLabsTTSError(429)` prima di qualsiasi chiamata. Rischio: la riga TEMPI VOCE di main si rompe sul rifiuto, oppure il rifiuto bypassa il tetto tramite `sintesi`/anticipo. `sintesi`, `AnticipoVoce._sintetizza` e la conferma passano tutti da `synthesize_speech`. Provato con tetto vero raggiunto in 4 formati (audio+testo+pezzi, audio+testo, audio+pezzi, json): risposta 200 col testo ed `errore_voce`, riga `tts_prima_frase=0 primo_audio=- anticipo=no`, conto invariato, nessun crash. Esito: ok.
2. `modules/voice/stt.py:428` — il tetto rifiuta con `GroqSTTError(429)`. Rischio: crash o testo dell'operatore nel log. Il rifiuto finisce in `modules/voice/server.py:1841` → 502 «per oggi scrivimi», riga `stt=0 cervello=- esito=502 ingresso=audio provider=- modello=-`. Nessuna parola del parlato né della risposta nella riga. Esito: ok.
3. `tests/conftest.py:37` — fixture autouse `_tetto_voce_isolato`. Rischio: `tests/test_unit_voice_tempi.py` consuma il conto vero. Il test sostituisce `transcribe_audio`/`synthesize_speech` nel server, e in più c'è la fixture. Provato con `GAS_VOCE_TTS_CARATTERI_GIORNO=1`, `GAS_VOCE_STT_GIORNO=1` e un `GAS_VOCE_USO_FILE` spia esportati: 15 passati, file spia mai creato, `.gas_voce_uso.json` del repo assente. Esito: ok.
4. `modules/gate/gate.py:144` — il conto è negato dal cancello (anche al livello 3, `modules/gate/gate.py:349`). Rischio: il merge perde la protezione. Il blob è uguale a HEAD. Esito: ok.
5. `modules/voice/tempi.py:80` — le statistiche per fase prendono ogni valore numerico, senza filtrare per esito né per `primo_audio`. Rischio: a tetto raggiunto i turni rifiutati (stt=0 con esito 502, tts_prima_frase=0 senza audio) abbassano mediana e 90° percentile. Esito: riserva R-1066-1.
6. `.github/workflows/ci.yml:139` — `tests/test_unit_voice_tempi.py` entra nella suite voce, nessun passo tolto. Esito: ok.
7. Wall of Shame: nessun taglio della storia, nessuna simulazione degli output dei tool nel diff. Cap di 10 iterazioni, `_get_window` e cancello non toccati. Ogni errore resta preso, §9 rispettato (la misura ha il suo try/except in `modules/voice/server.py:836`). Esito: ok.

**Riserve (tutte BASSE, da tracciare in `reports/stato_progetto.md`):**
- R-1066-1 BASSA: a tetto raggiunto i turni rifiutati entrano nel riepilogo di `python -m modules.voice.tempi` e falsano al ribasso le fasi stt e tts_prima_frase. Correzione possibile: escludere le righe con esito diverso da 200, e quelle con `primo_audio=-` per la fase voce, oppure contare gli esiti nel riepilogo. Col tetto spento (default) non succede nulla.
- R-1066-2 BASSA: nessun test combinato tetto + riga TEMPI VOCE. L'ho provato solo io, con uno script nello scratchpad (rete esterna bloccata). Basta un caso in `tests/test_unit_voice_tempi.py` con un tetto acceso e il conto già pieno.

**Test:**
- Fatti da me: `tests/test_unit_voice_tempi.py` + `tests/test_unit_voice_tts.py` + `tests/test_unit_voice_stt.py`, 273 passati. Più la prova d'isolamento qui sopra (15 passati).
- Non fatti da me: voice_server, contesto, telegram_voce e gate. Al momento della review il tuo file `/tmp/claude-0/s/503663808920/scratchpad/test526c.txt` era ancora vuoto: controllane l'esito prima del commit.

**Rischi esclusi:**
- Comportamento sul Mac (launchd vero, ElevenLabs e Groq veri, conto condiviso da server voce e bot Telegram in contemporanea) non verificato: non riproducibile qui. La concorrenza è già nelle riserve del ramo (R-1059-2).
- Testo di handoff, ultimo_report e diff_sessione non rivisto: li riscrivi nel fine-task.

**Memoria:** riga `#1066 — 2026-12-19 — APPROVATO CON RISERVE — …` più una lezione, scritte con Edit in coda a `/home/user/Gas/.claude/agents/memoria_revisore.md`.
- Ho modificato solo il worktree: l'indice è ancora cbcc718a. Rifai `git add .claude/agents/memoria_revisore.md` prima di `segna_review_ok.sh` e del commit del merge: il sha256 del diff staged cambierà per quelle 2 righe.
- Nessun commit, `commit_memoria_revisore.sh` non lanciato.

Script della prova: `/tmp/claude-0/s/503663808920/scratchpad/prova_tetto_tempi.py`. Ho anche fermato, per PID, un mio comando di lettura rimasto appeso (ID btcxrdr2l). Il tuo processo dei test non l'ho toccato.

## §5 DELTA TEST DEL MOTORE

- Dopo il terzo merge di main (19-12, #509, 8e01b3c1): kernel `=== RIEPILOGO: 1445 PASS, 0 FAIL ===`; server voce + contesto + sintesi + trascrizione + tempi + voce Telegram + cancello `1718 passed in 360.30s (0:06:00)`; il revisore #1066 ha fatto tempi + sintesi + trascrizione (273 passed) e la prova d'isolamento coi tetti esportati (15 passed, file spia mai creato).
- Dopo il secondo merge di main (19-12, #507, 44e5e921): kernel `=== RIEPILOGO: 1445 PASS, 0 FAIL ===`; server voce + contesto + sintesi + trascrizione + ascolto + server + cancello `1922 passed, 2 skipped in 385.24s (0:06:25)`; il revisore #1065 ha rifatto server voce + sintesi + trascrizione + server + cancello coi tetti accesi e senza `GAS_VOCE_USO_FILE` (1502 passed, 2 skipped, nessun file del conto creato).
- Dopo il merge di main (19-12): kernel `=== RIEPILOGO: 1445 PASS, 0 FAIL ===`; sintesi + trascrizione + cancello + voce Telegram + servizio Telegram + sottofondo `1756 passed in 48.75s`; il revisore #1064 ha rifatto le suite coi tetti esportati e senza `GAS_VOCE_USO_FILE` (2094 + 926 passed, nessun file del conto creato).

- `gas.py` non toccato; la suite del kernel (script) non usa il tetto.
- TTS + STT + cancello + voce Telegram: 1307 (su main 1bec0e71, contati in un worktree temporaneo) → 1323 passed dopo il rebase → 1328 passed col terzo giro (`1328 passed in 30.18s`).
- Con i tetti esportati e un conto «vero» finto (`GAS_VOCE_STT_GIORNO=1 GAS_VOCE_TTS_CARATTERI_GIORNO=5 GAS_VOCE_USO_FILE=…`) STT + TTS 253 passed e il file non si crea (prova di R-1057-1); il revisore ha rifatto la prova sulle suite voce della CI senza `GAS_VOCE_USO_FILE`: 2141 passed.
- Nessun FAIL.

## §6 STATO CI

Run del branch `claude/voce-tetto-consumo` alla scrittura (`gh api …/actions/runs?branch=claude/voce-tetto-consumo`):

```
50425547976 verifica-bot 018e2227 completed success
50425544555 CI 018e2227 completed success
50423643488 verifica-bot b1265bec completed success
50423640974 CI b1265bec completed success
```

Mappatura commit→run:
- 018e2227 (fine-task dopo il secondo merge di main, 19-12): CI success (unit-suite, handoff-check); check `verifica-bot` neutral (la PR tocca `tests/test_unit_gate.py`, macchina del bot), verdetto APPROVATO CON RISERVE con una sola cosmetica.
- 44e5e921 (secondo merge di main): nessuna run su questo SHA (pushato insieme a 018e2227, testato nell'albero di 018e2227).
- b1265bec (fine-task dopo il primo merge di main): CI success.
- 9ccba0e1 (primo merge di main): nessuna run su questo SHA (testato nell'albero di b1265bec).
- 8e01b3c1 (terzo merge di main) e il commit di fine-task di questo giro: run non ancora disponibile alla scrittura dell'handoff.
- Commit precedenti: testati sulle teste dei loro giri (vedi la storia degli handoff).

## §7 RISERVE APERTE

- Bot su b1265bec (pullrequestreview-6420591424, neutral, APPROVATO CON RISERVE): V-1 BASSA (= R-1057-5 e R-1059-3), V-2 BASSA (= R-1057-2, il vocale si perde a tetto raggiunto), V-3 BASSA (= R-1059-2 e test di concorrenza), V-4 COSMETICA (descrizione della PR ferma a 1323 test, senza #1059/#1064 e senza il kickstart del servizio Telegram: M1 ha detto di non toccarla).
- R-1066-1 BASSA: a tetto raggiunto i turni rifiutati abbassano le statistiche di `python -m modules.voice.tempi` (stt e voce della prima frase).
- R-1066-2 BASSA: manca un test che unisca tetto pieno e riga TEMPI VOCE.
- Bot su 018e2227 (pullrequestreview-6420693359, neutral, APPROVATO CON RISERVE): V-1 COSMETICA, docstring di `tetto.py` ferma (= R-1059-3 e R-1057-5).
- R-1065-1 BASSA e R-1065-2 COSMETICA: sistemate nello stato nel commit di fine-task precedente.
- R-1064-2 COSMETICA: intestazione dello stato (ordine delle voci), doppioni #499/#501/#504 portati da main (= R-1063-1), commento di `.gitignore` sopra `.gas_voce_buongiorno*`.

- R-1059-1 BASSA: se server voce e bot vedessero date diverse (fusi orari), ogni chiamata azzererebbe il conto.
- R-1059-2 BASSA: manca un test che leghi la lettura del giorno al lucchetto.
- R-1059-3 COSMETICA: la docstring dice «secondo strato», è il terzo.
- Bot V-2 BASSA: `GAS_VOCE_USO_FILE` vale anche in produzione (fuori dalla radice il conto esce dalla protezione); V-3 COSMETICA: un avviso per ogni frase a tetto raggiunto.
- Verifica esterna V-3 BASSA: `clients/voice/probe/probe_apis.py` (sonda a mano) chiama Groq ed ElevenLabs fuori dal tetto.
- R-1057-2 BASSA: il bot dice «Trascrizione non riuscita (Groq)» e logga «Groq ha risposto 429»; il server non logga il motivo nel ramo STT (messaggi da sistemare dopo la #518/#519, che tocca `modules/telegram/bot.py`).
- R-1057-5 BASSA: sull'ascolto senza schermo al tetto si sente mezza risposta o un bip; `.gas_voce_uso` manca in `_SAFE_PATH_DENY_PREFIXES` di `gas.py` e nel T68s del kernel (file della #518/#519).
- Test di concorrenza mancante (mutante «senza flock» vivo; la concorrenza l'ha provata il revisore con 4-6 processi).
- R-1058-2 COSMETICA: riga vuota in fondo a `tests/test_unit_voice_tts.py`. R-1058-3 COSMETICA: i messaggi dell'eccezione non distinguono «tetto raggiunto» da «chiuso per errore».
- Non verificato: Mac vero (`.env` caricato da launchd, flock su APFS).

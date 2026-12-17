# HANDOFF — Dossier di fine sessione

**Sessione:** 2026-12-17 — Firme a voce (R8), prima fetta: «Procedi»/«Annulla» sui vocali Telegram per la lista bianca del cancello

---

## §0 DECISIONI UMANE RICHIESTE

1. Merge della PR #489 (https://github.com/Gasss23/Gas/pull/489). Fetta di sicurezza: revisore APPROVATO CON RISERVE (riserve basse in §7), poi verifica esterna, bot e secondo passaggio di M1. Il merge lo fa M1 o lo decide l'operatore.
2. (non urgente) Altre azioni nella lista bianca delle firme a voce (oggi solo `avvisa_operatore`).
3. (non urgente) Firma a voce anche dal microfono del Mac, che non sa chi parla: oggi esclusa.

---

## §1 SCOPE & ESITO FETTE

- **Fetta 1 — Firme a voce sui vocali Telegram**: `FATTA`
  Lista bianca in `modules/gate/gate.py`; rilettura e «Procedi»/«Annulla» in `modules/telegram/bot.py`; design `reports/design_cancello.md` §4g; roadmap R8 a 🟡. Test con coda vera e round-trip T127 col kernel vero.
- **Microfono del Mac**: `DEFERITA — non riconosce chi parla, decide l'operatore`
- **Riga R8 «ElevenLabs a pagamento» (bot V-1 della #487)**: `DEFERITA — resta alla PR #487, per non creare conflitti sulla roadmap`

---

## §2 GIT DIFF --STAT (sessione)

```
 .claude/agents/memoria_revisore.md |   5 +++++
 modules/gate/gate.py               |  25 +++++++++++++++++++++++++
 modules/telegram/bot.py            | 248 ++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++----
 reports/design_cancello.md         |  43 +++++++++++++++++++++++++++++++++++++++++++
 reports/diff_sessione.md           |  27 +++++++++++----------------
 reports/handoff.md                 | n/d
 reports/roadmap.md                 |   2 +-
 reports/stato_progetto.md          |   3 +++
 reports/ultimo_report.md           |  64 +++++++++++++++++++---------------------------------------------
 tests/test_unit_kernel.py          |  88 ++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++
 tests/test_unit_telegram_voce.py   | 283 ++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++-
```

NB: la riga di `reports/handoff.md` porta `n/d` (il suo conteggio non è misurabile mentre si scrive) e la riga di totale è tolta (regola «n/d», decisione dell'operatore del 2026-10-24).

## §3 GIT LOG --ONELINE (sessione)

```
23090cbf fix(voce): «Procedi»/«Annulla» fa cadere la domanda «sì» di annullo e merge a voce (V-1 bot #489)
b5611920 chore(revisore): memoria review #997 — APPROVATO
9b737609 docs(fine-task): report della sessione firme a voce (R8), PR #489
8621cbe5 feat(voce): firme a voce sui vocali Telegram per la lista bianca del cancello (R8)
09bbe6ec chore(revisore): memoria review #996 — APPROVATO CON RISERVE
eab77b38 chore(revisore): memoria review #995 — APPROVATO CON RISERVE
```

NB: il commit di fine-task che contiene questo file non compare in questo log, per costruzione.

## §4 VERDETTO DEL REVISORE (per commit motore)

Commit 8621cbe5 (motore: `modules/gate/gate.py`, `modules/telegram/bot.py`, test). Due verdetti integrali: #995 sul primo diff, #996 dopo la chiusura di R-995-1 nello stesso commit. Sotto, il verdetto #997 sul commit 23090cbf.

Review #995:

## VERDETTO: APPROVATO CON RISERVE

Ho revisionato il diff staged su `claude/voce-firme`, sopra 5c90f36a: 6 file, +630/−6, sha256 del diff staged 37114c9c. L'indice coincide con il working tree. Prima della review ho letto CLAUDE.md e la mia memoria. Di `reports/stato_progetto.md` ho letto solo le parti che servivano.

Prove eseguite:
- `tests/test_unit_telegram_voce.py`: 122 passed.
- Suite kernel: 1387 PASS, 0 FAIL. T127a/b/c passano: è un round-trip col kernel vero, senza simulare l'output dei tool.
- Mutanti su una copia dell'indice:
  - **Uccisi:** senza il controllo «richiesta nuova» e senza il controllo `mittente != chi`.
  - **Restano vivi:** `tool_name == nome` all'offerta, `stato == "pending"` all'offerta e il secondo controllo `firmabile_a_voce` al «Procedi». Sono difese in più, quasi equivalenti: la riga è immutabile con hash e `resolve_approval` rifiuta le richieste non in attesa.

Elementi del diff esaminati:
- `modules/gate/gate.py:899`: lista bianca `FIRMABILI_A_VOCE = {"avvisa_operatore"}`. Rischio esaminato: un'azione delicata firmabile a voce. Esito ok. Il nome viene ricontrollato anche su `gate_classify` (`modules/gate/gate.py:902`), mai eccezioni, nel dubbio False. È giusto lasciare fuori write_file, richiedi_sviluppo, browser_scrape, in_sottofondo e ogni azione IRREVERSIBLE. Questo è coerente con il rifiuto di F1 del 26/11: richiedi_sviluppo resta ai bottoni.
- `modules/telegram/bot.py:1292`: la firma a voce si offre solo se l'output è esattamente il testo fisso, l'evento ha `cancello == "in_attesa"` (lo mette il kernel, `gas.py:6809`) e l'insieme delle richieste nuove è proprio quell'id. Rischio esaminato (punto 2): testo di terzi che imita «Azione in attesa…» o richieste concorrenti dal sottofondo. Esito ok. Un id vecchio viene rifiutato (test dedicato e mutante ucciso). Due richieste nuove portano ai bottoni. Se le richieste in attesa non si leggono (None), l'insieme è vuoto e si va ai bottoni.
- `modules/telegram/bot.py:1368`: al «Procedi» il mittente deve essere quello salvato, ammesso e non inoltrato (`_comandi_dal_mittente`). Poi si ricontrollano scadenza, impronta degli argomenti e lista bianca (`modules/telegram/bot.py:1374`). Rischio esaminato (punto 3): inoltri, altri membri di una chat di gruppo, firma di una richiesta diversa da quella riletta. Esito ok. La firma viene tolta (`prendi`) prima di ogni controllo, quindi un tentativo sbagliato la chiude.
- `modules/telegram/bot.py:1310`: la rilettura a voce vale solo se `testo_da_dire` la dice tutta e uguale. Con 169 caratteri di frase fissa più al più 200 di testo si arriva a 369, sotto i 400 caratteri e le 3 frasi del limite. Rischio esaminato: il vocale dice meno di quanto si firma. Esito ok. Il testo viene dagli argomenti salvati: niente indirizzi web, niente a capo, niente caratteri invisibili.
- `modules/telegram/bot.py:1034`: un messaggio scritto chiude la firma a voce. Esito: **riserva R-995-1**, sotto.
- Contesto: `gas.py:4550`. `applica_firma` dichiara e implementa «mai eccezioni», quindi il percorso a voce è uguale al click (`modules/telegram/bot.py:1685`).

Riserve:
- **R-995-1 BASSA (documentazione e comportamento).** Il bot promette all'operatore che «qualunque altro messaggio chiude la firma a voce». Non è vero in due casi: foto, sticker e documenti escono prima della riga 1034 (ritorno anticipato per «niente testo né vocale»); un vocale la cui trascrizione fallisce esce prima di `_firma_a_voce`. La firma resta aperta al massimo 120 s, solo per lo stesso mittente e sulla stessa richiesta riletta, quindi il rischio è basso. Rimedio: correggere il testo (rilettura e §4g) oppure chiudere la firma anche in quei rami.
- **R-995-2 BASSA (tracciabilità).** Punto 4: va bene `risolto_da="telegram_user"`, anche perché lo store lo impone per 'approved' (`modules/memory/store.py:1961`). Però nel DB e nel diario la firma a voce non si distingue da quella coi bottoni: la distingue solo `gas_debug.log`. Da tracciare in stato_progetto come limite dichiarato. Una colonna o un segno nel diario sarebbe una fetta a parte.
- **COSMETICA.** Se dopo `resolve_approval` partisse un'eccezione, il `except` esterno restituirebbe False e il «Procedi» andrebbe al turno del modello. È un caso teorico: `applica_firma` e `_send_text` non sollevano. Restano anche senza test i tre mutanti vivi elencati sopra.

Punto 5 (fail-closed e §9): ok. Tutti i rami di errore portano a «solo bottoni» o a nessuna firma, con log. Lo stato sta solo in memoria: un riavvio chiude la firma. Niente slicing della history, `_get_window` non è toccato, il tetto delle 10 iterazioni non è toccato.

Rischio escluso: non ho verificato la trascrizione vera di Groq/Whisper. Per esempio non so se un vocale di silenzio o rumore possa diventare «Procedi.»: non si riproduce in sviluppo senza la rete e l'audio veri. La parola deve comunque essere l'unico contenuto del vocale, e la firma vale solo per un avviso diretto all'operatore stesso. Non ho provato il bot su Telegram vero né il thread della voce con ElevenLabs.

Memoria: ho aggiunto la riga #995 e una lezione nuova in `/home/user/Gas/.claude/agents/memoria_revisore.md`, committata da sola (eab77b38). Il diff staged è intatto: 6 file, +630/−6.

Review #996:

## VERDETTO: APPROVATO CON RISERVE

Review #996: R-995-1 è chiusa. Ho rivisto il delta rispetto alla #995 sul diff staged di `claude/voce-firme`, sopra 5c90f36a: 6 file, +657/−6, sha256 del diff staged 48d29aff. L'indice coincide con il working tree.

**Elementi del diff esaminati:**
- `modules/telegram/bot.py:1017`: nel ritorno anticipato «niente testo né vocale» la firma a voce si chiude, ma solo se la chat è ammessa. Rischi esaminati: una chat estranea che chiude la firma di un'altra, e un `chat_id` strano. Esito: ok.
  - La condizione `chat_id in allowed` impedisce a chat estranee di chiudere la firma.
  - Un `chat_id` non hashabile solleverebbe TypeError, preso dal `except` esterno di `_handle_update` (§9). È lo stesso comportamento della riga `chat_id not in allowed` che già c'era.
  - Il vocale modificato passa da qui perché `vocale` è None per `edited_message`.
- `modules/telegram/bot.py:1029`: a trascrizione fallita la firma si chiude prima del messaggio d'errore. Rischio esaminato: un vocale non capito che lascia la finestra aperta. Esito: ok.
  - Una trascrizione vuota ("") non è None, quindi va a `_gestisci_parlato`, dove `_firma_a_voce` toglie comunque la firma.
- `tests/test_unit_telegram_voce.py:1075`: test su foto e vocale modificato, più il test del vocale non trascritto subito sotto. Rischio esaminato: test che non pinzano davvero la modifica. Esito: ok.
  - Mutante `togli→pass` sulla riga 1017: 2 test falliscono.
  - Mutante `togli→pass` sulla riga 1029: 1 test fallisce.
  - Suite `tests/test_unit_telegram_voce.py`: 125 passed.

**Riserve rimaste dalla #995** (nessuna bloccante):
- **R-995-2 BASSA**: con `risolto_da="telegram_user"` la firma a voce non si distingue nel DB da quella coi bottoni. La tracci tu in stato_progetto come limite dichiarato.
- **COSMETICA**: un'eccezione dopo `resolve_approval` dentro `_firma_a_voce` manderebbe il «Procedi» al turno normale. È teorica, perché `applica_firma` e `_send_text` non sollevano.
- **COSMETICA**: senza test restano i tre mutanti vivi della #995: `tool_name == nome` a `modules/telegram/bot.py:1297`, `stato == pending` all'offerta, e il secondo controllo `firmabile_a_voce` a `modules/telegram/bot.py:1374`. Le righe citate sono della #995 e il delta le sposta di qualche riga.

**Rischi esclusi:**
- Non ho rieseguito la suite kernel sul delta. Il delta tocca solo `_handle_update` e i test di telegram_voce, e T127 chiama `_gestisci_parlato` direttamente. Sul diff precedente la suite dava 1387 PASS e 0 FAIL.
- Non ho verificato Groq/Whisper né il bot Telegram veri, perché non si riproducono in sviluppo.

**Memoria:** ho aggiunto la riga #996 a `/home/user/Gas/.claude/agents/memoria_revisore.md` e l'ho committata da sola (09bbe6ec). Il diff staged è intatto: 6 file, +657/−6.

Commit 23090cbf (correzione V-1/V-2 del bot sulla #489), review #997:

## VERDETTO: APPROVATO

Review #997. È il delta sulla #996 e chiude il finding V-1 (MEDIA) e il finding V-2 (BASSA) del bot sulla PR #489. Il diff è quello staged su `claude/voce-firme`, sopra 9b737609: 3 file, +31/−8, sha256 del diff staged 89f59887. L'indice coincide con il working tree e l'hash è rimasto uguale prima e dopo la review.

Letture obbligatorie fatte: CLAUDE.md §5/§8/§9, `reports/stato_progetto.md` (voce #489 e riserve), `.claude/agents/memoria_revisore.md` (#995, #996 e le lezioni del 17-12).

**Elementi del diff esaminati**
1. `modules/telegram/bot.py:1357` — `cassetta.CONFERME.togli(canale)` adesso sta subito dopo `parola_di_firma` e prima della scelta tra i due rami, quindi vale sia con la firma a voce aperta sia senza. Il vecchio `except: pass` è diventato un `log.warning` (§9). Rischio esaminato: che un «Procedi»/«Annulla» con risposta fissa lasci viva la domanda «sì» dell'annullo o del merge a voce. Esito: ok. `Conferme.togli` (`modules/sviluppo/cassetta.py:1037`) fa `pop` senza condizioni, quindi la domanda cade anche quando il vocale arriva da un mittente non ammesso. È lo stesso comportamento del ramo non fidato in `modules/telegram/bot.py:1430`.
2. `modules/telegram/bot.py:1357` — ramo con ritorno False (parola riconosciuta, nessuna firma aperta, nessuna richiesta in coda). Rischio esaminato: un comportamento perso nel flusso che segue. Esito: ok. Prima la domanda la consumava `conferma_annullo` (`modules/sviluppo/cassetta.py:1061`), che con «procedi»/«annulla» non supera `e_si` (`modules/sviluppo/cassetta.py:1058`, regex «sì/confermo») e restituisce None. Adesso la domanda cade prima e `conferma_annullo` trova None. In tutti e due i casi segue `annulla_a_voce`, con lo stesso testo e lo stesso risultato. Il comportamento è identico.
3. `tests/test_unit_telegram_voce.py:1092` — test nuovo: richiesta in coda, domanda di conferma aperta, vocale «Annulla.». Controlla la risposta fissa e che `CONFERME.in_attesa` sia falso, con pulizia nel `finally`. Rischio esaminato: un test che non uccide il mutante. Esito: ok, rieseguito da me. Col codice vero: 126 passed. Col mutante togli→pass: 1 failed, 125 passed (il test nuovo). Il file è stato ripristinato e l'hash staged è rimasto invariato.
4. `modules/telegram/bot.py:1322` — testo «entro N minuti da questo messaggio» (V-2). Esito: ok.
5. `reports/design_cancello.md:327` — §4g: la scadenza parte dal messaggio scritto della rilettura e il vocale arriva dopo. Esito: ok, coerente con il codice.

**Riserve**: solo una COSMETICA, non bloccante. La riga 328 di `reports/design_cancello.md` è lunga 149 caratteri, contro circa 90 delle righe vicine.

Nessun antipattern del Wall of Shame: niente slicing della cronologia, niente simulazione dei tool, nessun guardrail toccato (cap delle iterazioni, `_get_window`).

**Cosa non ho verificato**
- Suite del kernel non rieseguita: il delta tocca solo il bot Telegram (`_firma_a_voce`, un testo e un test) e T127 non passa da lì.
- Trascrizione vera di Groq non provata: non si riproduce in dev, ed è già dichiarata nello stato.
- Restano aperte da prima, senza cambiamenti: R-995-2 BASSA (nella coda la firma a voce è registrata come quella dei bottoni) e la cosmetica sull'eccezione dopo `resolve_approval`.

**Memoria**: riga #997 aggiunta, più una lezione: lo stato che vale un solo turno va consumato prima che il gestore si divida nei rami. Committata da sola con `scripts/commit_memoria_revisore.sh` (b5611920). L'indice staged non è stato toccato.

File: /home/user/Gas/modules/telegram/bot.py, /home/user/Gas/tests/test_unit_telegram_voce.py, /home/user/Gas/reports/design_cancello.md, /home/user/Gas/.claude/agents/memoria_revisore.md

## §5 DELTA TEST DEL MOTORE

- `tests/test_unit_kernel.py`: prima 1384 PASS (suite di main, senza T127), dopo 1387 PASS, 0 FAIL (T127a/b/c nuovi). Riepilogo reale della run sul diff staged della #995:

```
[PASS] T127a round-trip: a finestra contaminata l'avviso va alla firma e il bot lo rilegge per la firma a voce
[PASS] T127b «Procedi» a voce: firmata dall'operatore ammesso, eseguita una volta con gli argomenti salvati, esito nella storia
[PASS] T127c write_file alla firma: solo bottoni, «Procedi» a voce non firma
=== RIEPILOGO: 1387 PASS, 0 FAIL ===
```

- `tests/test_unit_telegram_voce.py`: 126 passed sul diff finale (125 prima della correzione V-1 del bot; il test nuovo uccide il mutante togli→pass) (i test nuovi sono le firme a voce). `tests/test_unit_gate.py` invariato e verde (976 passed insieme a telegram_voce sul diff #995). `tests/test_unit_cassetta.py`, `test_unit_notte.py`, `test_unit_voice_server.py`: 755 passed.
- Nessun FAIL fuori scope.

## §6 STATO CI

Run sul branch al momento della scrittura (`gh api repos/Gasss23/Gas/actions/runs?branch=claude/voce-firme`):

```
50137544567 verifica-bot 9b737609 completed success
50137539327 verifica-bot 9b737609 completed skipped
50137533423 CI 9b737609 in_progress null
50137252301 verifica-bot 8621cbe5 completed skipped
```

- 9b737609 (fine-task precedente): run CI 50137533423 in corso alla scrittura; verifica-bot run 50137544567, check `verifica-bot` failure «NON approvata» (V-1 MEDIA, chiusa in 23090cbf).
- 8621cbe5: run CI 50137212410 (vista in corso alla scrittura precedente); verifica-bot saltato (etichetta non ancora messa).
- 09bbe6ec, eab77b38, b5611920, 23090cbf: nessuna run su questo SHA (pushati insieme a una testa successiva).
- Commit di fine-task: run non ancora disponibile alla scrittura dell'handoff.

## §7 RISERVE APERTE

- R-995-2 BASSA: la firma a voce è registrata nella coda come quella dei bottoni (`risolto_da = telegram_user`); la distingue solo `gas_debug.log`. Limite dichiarato in `reports/stato_progetto.md`.
- COSMETICA #995/#996: un'eccezione dopo `resolve_approval` manderebbe il «Procedi» al turno normale (teorica).
- COSMETICA #995/#996: tre controlli in più senza test (mutanti vivi): nome dello strumento e stato all'offerta, secondo `firmabile_a_voce` al «Procedi».
- Non provato: trascrizione vera di Groq (rumore che diventa «Procedi.»), bot Telegram vero, voce ElevenLabs.
- Bot #489 su 9b737609: V-1 MEDIA e V-2 BASSA chiuse in 23090cbf (review #997 APPROVATO).
- Verifica esterna #489 (https://github.com/Gasss23/Gas/pull/489#issuecomment-7818089198, APPROVATO CON RISERVE): V-1 BASSA, domini nudi ed email passano il filtro degli indirizzi (dichiarato in `reports/design_cancello.md` §4g); V-2 BASSA, «Procedi»/«Annulla» con richieste in coda e nessuna firma a voce aperta riceve il rinvio ai bottoni e non va più al modello (voluto, anche per richieste fuori lista); V-3 = R-995-2; cosmetica = i tre mutanti vivi.
- COSMETICA #997: riga lunga in `reports/design_cancello.md` §4g.

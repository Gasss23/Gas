# HANDOFF — Dossier di fine sessione

**Sessione:** 2026-12-24 — Affidabilità dell'ascolto, fette (a) e (c) (sotto-chat voce di M1)

---

## §0 DECISIONI UMANE RICHIESTE

1. Merge di questa PR: l'operatore la guarda prima del merge (M1, 24-12).
2. `.env` del Mac (fetta (b)), proposta corretta: prima rifare la registrazione della verifica della voce nella stanza vera e usare il tasto; solo dopo, se serve, `GAS_ASCOLTO_SOGLIA_VERIFICA=0.5` per un giorno con `GAS_ASCOLTO_SOGLIA_INTERRUZIONE=0.6` esplicita (misure: 6,6/8,7 falsi all'ora contro 1,3/4,7 a 0,6). `GAS_VOICE_MAX_TURNI=3` lo decide l'operatore (riaccende i seguiti: audio della stanza a Groq).
3. Dopo il merge sul Mac: `git pull` in `~/Gas`, riavvio di `com.gas.ascolto`, scorciatoia di Comandi rapidi con `launchctl kill SIGUSR1 gui/$(id -u)/com.gas.ascolto`.

---

## §1 SCOPE & ESITO FETTE

- **(a) Motivo della richiesta persa dopo la parola, sempre nel log**: `FATTA`
- **(a) Microfono muto che non consuma l'attesa (ipotesi del caso 24-12 00:56)**: `FATTA`
- **(c) Tasto SIGUSR1 per parlare senza la parola**: `FATTA`
- **(b) Configurazione del `.env`**: `PROPOSTA` (§0), corretta dopo la verifica esterna (V-1 MEDIA)
- **Note del bot (V-1..V-3) e della verifica esterna (V-2..V-6) su #555**: `FATTA` (310177fc)
- **Note del bot e della verifica esterna su d1b02482 (tasto scartato nel log, test dell'ordine in main, microfono che finisce, «100%» tolto)**: `FATTA` (6234332a)
- **(d) Trascrizioni in un file locale**: in una PR a parte

---

## §2 GIT DIFF --STAT (sessione)

BASE = c22b2f40 (main dopo l'ultimo merge di main nel ramo, #554).

```
 .claude/agents/memoria_revisore.md |   11 ++++
 clients/voice/ascolto.py           |  151 +++++++++++++++++++++++++++++++++++++++++---
 reports/diff_sessione.md           |   22 +++----
 reports/handoff.md                 | n/d
 reports/stato_progetto.md          |    1 +
 reports/ultimo_report.md           |   61 +++++++++++-------
 scripts/voce/LEGGIMI.md            |   16 +++++
 tests/test_unit_voce_ascolto.py    |  274 ++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++
```

NB: la riga di `reports/handoff.md` porta `n/d` e la riga di totale è tolta (regola «n/d», 2026-10-24).

## §3 GIT LOG --ONELINE (sessione)

```
84c07011 merge: main nel ramo (#554, codice CRM; review di merge #1070-S APPROVATO)
62d12095 docs(fine-task): report della #555 dopo le note su d1b02482
6234332a fix(ascolto): tasto scartato scritto nel log, test dell'ordine in main e del microfono che finisce (note su d1b02482)
c9ce1296 chore(revisore): memoria review #1069 — APPROVATO
d1b02482 docs(fine-task): report della #555 con la proposta del .env corretta e le note chiuse
310177fc fix(ascolto): note del bot e della verifica esterna su #555 (motivi di chiusura veri, tasto all'avvio e al ritorno del microfono, LEGGIMI)
3f07c4f1 chore(revisore): memoria review #1067 — APPROVATO CON RISERVE
3e23c2ab chore(revisore): memoria review #1066 — APPROVATO
66e2c5b1 docs(fine-task): report dell'affidabilità dell'ascolto, fette (a) e (c)
388967d9 feat(ascolto): tasto per parlare senza la parola di attivazione (SIGUSR1)
b6a9144b chore(revisore): memoria review #1063 — APPROVATO
11cbb1f4 chore(revisore): memoria review #1062 — APPROVATO CON RISERVE
b348f3a9 fix(ascolto): la richiesta persa dopo la parola dice sempre perché; il microfono muto non consuma l'attesa
1dfd8449 chore(revisore): memoria review #1060 — APPROVATO
8e2c0ce3 chore(revisore): memoria review #1059 — APPROVATO CON RISERVE
```

NB: il commit di fine-task che contiene questo file non compare in questo log, per costruzione.

## §4 VERDETTO DEL REVISORE (per commit motore)

Commit b348f3a9 (`clients/voice/ascolto.py`, test): review #1059-S, verdetto integrale:

## VERDETTO: APPROVATO CON RISERVE

Review #1059-S, fatta sul diff staged del ramo `claude/voce-ascolto-affidabile` sopra 2fa5eee3. Il file dasc1.diff e il diff staged hanno lo stesso hash (sha256 77511a03…). Prima della review ho letto CLAUDE.md §5, le righe di stato_progetto.md sulla voce e la mia memoria.

Le riserve sono due, entrambe BASSE. Non c'è niente di bloccante e nessun antipattern del Wall of Shame: la history non viene tagliata e nessun output dei tool viene simulato.

**Elementi del diff esaminati**
- `clients/voice/ascolto.py:742` — il ramo per i blocchi di soli zeri (`len(b) and not any(b)`) non consuma l'attesa. Rischi esaminati:
  - Attesa senza fine: esclusa. `muti_attesa` si somma e non si azzera mai, quindi l'attesa totale resta al massimo ATTESA_VOCE_S + MUTO_ATTESA_MAX_S, cioè 10 s.
  - Richiesta aperta da zeri: esclusa. Gli zeri hanno rms 0, e la soglia della voce letta da env non scende sotto 10 (riga `clients/voice/ascolto.py:1929`), quindi uno zero non è mai «forte».
  - Zeri in `presi` prima della voce: esclusi. `presi = presi + [b] if forte else []` viene eseguito prima del ramo muto, quindi uno zero azzera la serie e non entra in `presi`.
  - Blocco vuoto: va nel normale conteggio dell'attesa.
  - Esito: ok.
- `clients/voice/ascolto.py:745` — tetto MUTO: dopo 5 s di zeri `return None` con esito «microfono muto». Il mutante «tetto spento» e quello «tetto doppio» vengono uccisi dai test. Esito: ok.
- `clients/voice/ascolto.py:781` — `_motivo_perso()`. Nel log finiscono solo numeri (secondi, conteggi, volume come multiplo della soglia, come nel log già esistente di «richiesta registrata») e frasi fisse, mai audio. Per il §9: le chiavi si leggono con `get`, la divisione è protetta da `soglia>0`, e in ogni caso `conversazione()` gira dentro il try/except di `gira` (`clients/voice/ascolto.py:1150`). Esito: ok.
- `clients/voice/ascolto.py:1069` — log «richiesta persa dopo la parola». Sul percorso subito, `registra(subito=True)` dà None, si ripiega sulla conferma e poi `registra()` reinizializza `self.attesa_persa`: il motivo registrato è quello dell'ULTIMA registra. Esito: ok.
- `clients/voice/ascolto.py:1129` — log «conversazione chiusa: <motivo>» dopo la finestra. **Riserva R-1059S-1 (BASSA)**: il log non viene mai eseguito. `aspetta_voce` (`clients/voice/ascolto.py:819`) restituisce sempre almeno INIZIO_VOCE_S blocchi forti, quindi `registra` parte con `voce=True` e `confermata=True` e non torna mai None. Questo vale anche se nella finestra si sente la parola: `dopo_parola` diventa True ma `confermata` resta True. Il mutante «togli il log» sopravvive (442 test passati). Non fa danni, ma il commento promette di registrare «una richiesta di seguito persa» e quel caso oggi non esiste. La soluzione è togliere il log o dichiararlo difensivo.
- `clients/voice/ascolto.py:1107` — la divisione `chiudi/riuscito` e il tetto dei turni hanno la stessa semantica di prima, più il log di GAS_VOICE_MAX_TURNI. Esito: ok.
- `clients/voice/ascolto.py:1101` (contesto, riga non toccata) — **Riserva R-1059S-2 (BASSA)**: anche la `registra()` dopo un'interruzione (bip, poi nuova richiesta) può restituire None, ma lì non viene registrato nessun motivo. È la stessa classe di perdita del caso del 24-12, scoperta su questo percorso.
- `tests/test_unit_voce_ascolto.py:108`–`tests/test_unit_voce_ascolto.py:153` — i quattro test nuovi coprono il motivo con i numeri, i zeri che non consumano l'attesa, il tetto del muto e i due log di chiusura. Esito: ok.

**Test e mutanti**
- `python3 -m pytest -q tests/test_unit_voce_ascolto.py` dà 442 passed.
- Mutanti miei (ogni volta ho ripristinato il file):
  - uccisi (6): senza esenzione, senza log «richiesta persa», senza tetto del muto, tetto ×2, log del tetto dei turni e log della finestra abbassati a debug;
  - vivo (1): «togli il log della chiusura dopo la finestra», cioè R-1059S-1.

**Rischi esclusi**
- Non ho verificato sul Mac se il microfono dia davvero zeri esatti durante o dopo la conferma (non si riproduce qui). Gli 8 s del caso reale tornano anche con il normale «conferma + 5 s senza voce». La correzione resta quindi un'ipotesi: lo decideranno i nuovi log sul Mac.
- Non ho verificato l'effetto sul tetto di MICROFONO_MUTO_S in `_prossimo`, che resta immutato e indipendente.

**Memoria**
Ho aggiunto in coda a `/tmp/claude-0/-home-user-Gas/bbb95bff-21f7-5fb1-9612-e74ec6e464ca/scratchpad/wtasc/.claude/agents/memoria_revisore.md` la riga #1059-S e una lezione: un log diagnostico va provato raggiungibile, cioè che il chiamante non escluda già quel caso. L'ho committata con `scripts/commit_memoria_revisore.sh` sul ramo del worktree: il commit contiene solo quel file e l'index del motore resta staged e intatto.

Attenzione: nel file esiste già una riga «#1059» del 2026-12-18, di un'altra review. Il suffisso -S la distingue. Il messaggio di commit generato dallo script dice «review #1059».

Stesso commit: review #1060-S, verdetto integrale:

## VERDETTO: APPROVATO

Review #1060-S: chiude le due riserve BASSE della #1059-S (R-1059S-1 e R-1059S-2), non ne restano altre. È il ramo `claude/voce-ascolto-affidabile` su 8e2c0ce3; il diff staged ha lo stesso sha256 di dasc2.diff (4675e46a) e il worktree coincide con l'indice. La review è valida: ho letto CLAUDE.md §5, le righe di stato_progetto.md sulla voce e la mia memoria. Nessun antipattern del Wall of Shame.

**Cosa ho controllato nel diff**
- `clients/voice/ascolto.py:1107` — dopo un'interruzione (bip, `_svuota`, nuova `registra()`), se la richiesta va persa ora si logga «richiesta persa dopo l'interruzione: <motivo>».
  - Il motivo è quello della `registra` appena fatta, perché `registra` riparte da zero ogni volta che viene chiamata.
  - Nel log finiscono solo numeri e frasi fisse, mai audio.
  - Con richiesta None il `continue` fa uscire dal ciclo e si arriva a «torno ad aspettare».
  - Nessuna eccezione nuova; comunque `conversazione()` gira dentro il try di `gira` (`clients/voice/ascolto.py:1150`).
  - Esito: ok, R-1059S-2 chiusa.
- `clients/voice/ascolto.py:1119` — il log «conversazione chiusa: <motivo>» dopo la `registra` della finestra è tolto (`grep` non lo trova più). Era irraggiungibile: `aspetta_voce` restituisce sempre almeno 3 blocchi forti, quindi quella `registra` non torna mai None. Resta il log «nessuna voce nella finestra». Esito: ok, R-1059S-1 chiusa.
- `tests/test_unit_voce_ascolto.py:364` — il test nuovo fa: parola, richiesta, risposta interrotta dalla parola, poi silenzio oltre ATTESA_VOCE_S. Controlla che parta un solo invio e che nel log ci sia «richiesta persa dopo l'interruzione: nessuna voce entro 5 s». Esito: ok.

**Test e mutanti**
- `python3 -m pytest -q tests/test_unit_voce_ascolto.py`: 443 passed.
- Mutanti (ognuno applicato e poi annullato; ho controllato che indice e worktree siano tornati identici), tutti uccisi:
  - «togli il log dopo l'interruzione»: 1 test fallito;
  - «condizione invertita (`is not None`)»: 1 fallito;
  - «senza l'esenzione per il microfono muto» (dalla #1059-S): 2 falliti;
  - «senza il log della richiesta persa dopo la parola»: 2 falliti.

**Cosa non ho verificato**
- Il comportamento reale sul Mac: non si riproduce qui. Se il microfono dia zeri esatti durante la conferma resta un'ipotesi, che i log nuovi permetteranno di confermare.
- Non ho rifatto la suite completa del repo: solo il file di test della voce, perché il diff tocca solo `clients/voice/ascolto.py` e il suo test.

**Memoria**
Ho aggiunto la riga #1060-S in `/tmp/claude-0/-home-user-Gas/bbb95bff-21f7-5fb1-9612-e74ec6e464ca/scratchpad/wtasc/.claude/agents/memoria_revisore.md`, senza lezioni nuove. L'ho committata con `scripts/commit_memoria_revisore.sh` (commit 1dfd8449, solo quel file); il diff del motore resta staged e intatto (sha256 4675e46a).

Commit 388967d9 (`clients/voice/ascolto.py`, test): review #1062-S, verdetto integrale:

## VERDETTO: APPROVATO CON RISERVE

Review #1062-S della fetta (c), il tasto SIGUSR1. Ramo `claude/voce-ascolto-affidabile` su b348f3a9; il diff staged ha lo stesso sha256 di dasc3.diff (861e7db7) e il worktree è uguale all'indice. Ho letto CLAUDE.md §5, stato_progetto.md (righe sulla voce) e la memoria. Nessuna violazione del Wall of Shame.

C'è una riserva MEDIA (R-1062S-1): consiglio di chiuderla prima del commit, perché il rimedio sono 5 righe. Finché resta aperta, la PR non rientra nel merge autonomo: serve il «mergia» dell'operatore.

**Elementi esaminati**
- `clients/voice/ascolto.py:1186` — il gestore `lambda *_: evento.set()`. **R-1062S-1 MEDIA, stallo provato.**
  - Python esegue il gestore nel thread principale, fra due bytecode.
  - `Event.set()` prende `self._cond`, che è un `Condition(Lock())` con un Lock non rientrante. È lo stesso lock che il thread principale tiene dentro `Event.clear()`, chiamato a `clients/voice/ascolto.py:575` e `clients/voice/ascolto.py:1163`.
  - Se un SIGUSR1 arriva mentre il thread principale è dentro `clear()`, l'ascolto resta bloccato per sempre, senza crash. Un processo appeso non viene riavviato da launchd, perché KeepAlive scatta solo se il processo esce.
  - Sonda: prendo `ev._cond`, poi `os.kill(getpid(), SIGUSR1)`. Risultato: stallo in `threading.py` `set` → `__enter__`, interrotto da faulthandler dopo 3 s.
  - La finestra è minuscola: servono due pressioni a pochi ms l'una dall'altra, oppure una pressione esattamente a fine conversazione. Ma l'effetto è irrecuperabile e contraddice «zero crash».
  - Rimedio: nel gestore solo un'assegnazione semplice, per esempio una classe con un attributo bool, `stato.premuto = True`, letto e azzerato dal ciclo. In alternativa `os.write` su una pipe non bloccante. Poi aggiungere un test con la stessa sonda.
- `clients/voice/ascolto.py:574` — il controllo del tasto a ogni blocco in `aspetta_parola`: lo azzera, imposta `da_tasto` e restituisce True prima del rilevatore. Il rilevatore salta quel blocco e viene comunque azzerato a fine conversazione. Esito: ok.
- `clients/voice/ascolto.py:1070` — col tasto si salta `_voce_subito` e si passa a conferma o bip, poi `registra`. Il primo turno resta `seguito=False`, quindi è un turno normale con gli strumenti. Esito: ok.
  - **Sicurezza (ok):** il SIGUSR1 lo può mandare solo lo stesso utente o root, che sul Mac possono già lanciare qualsiasi cosa. È accesso locale, equivalente o inferiore a dire «Hey Jarvis» in una stanza.
- `clients/voice/ascolto.py:1163` — il `clear()` a fine conversazione: le pressioni fatte durante la conversazione non ne aprono un'altra (il test lo copre).
  - Interruzione mentre Gas parla: `turno` non legge il tasto. Una pressione durante il parlato viene ignorata e poi cancellata a fine conversazione, quindi è corretto che non interrompa.
  - **R-1062S-2 BASSA:** il `clear()` non sta in un `finally`. Se `conversazione()` solleva un'eccezione (intercettata da `gira`, `clients/voice/ascolto.py:1150`), una pressione fatta durante quella conversazione resta accesa e apre subito una nuova conversazione.
- `clients/voice/ascolto.py:2073` — `installa_tasto()` sta in `main()` dopo `segnali_uscita_come_ctrl_c`.
  - I gestori di SIGTERM e SIGHUP di `clients/voice/sessione_voce.py:392` usano segnali diversi e non toccano SIGUSR1: nessuna interferenza.
  - `time.sleep(RIPROVA_MICROFONO_S)`: per la PEP 475 lo sleep riprende dopo il gestore, perché il gestore non solleva eccezioni. L'evento resta acceso e apre la conversazione al giro successivo, il che è accettabile.
  - **R-1062S-3 BASSA:** prima dell'installazione, cioè durante l'avvio e il caricamento dei modelli, il SIGUSR1 di serie termina il processo. KeepAlive lo riavvia entro circa 10 s (`scripts/voce/com.gas.ascolto.plist:19`). Va almeno dichiarato nel LEGGIMI.
- `tests/test_unit_voce_ascolto.py:4613`–`tests/test_unit_voce_ascolto.py:4647` — i quattro test nuovi coprono l'apertura col tasto, l'assenza di invio senza tasto, la pressione durante la conversazione e l'installazione reale del SIGUSR1. Esito: ok.

**Test e mutanti**
- `python3 -m pytest -q tests/test_unit_voce_ascolto.py`: 447 passed.
- Mutanti uccisi: clear finale tolto, gestore che non fa nulla, log del tasto abbassato a debug.
- **R-1062S-4 BASSA, quattro mutanti sopravvivono con la suite intera:**
  - (a) `main` che non passa `tasto=` ad `Ascolto` (`clients/voice/ascolto.py:2089`): la funzione resterebbe spenta sul Mac senza che nessun test se ne accorga. Basta un test con `_main_finto`, che controlli `k["tasto"]`.
  - (b) `da_tasto` non azzerato in `clients/voice/ascolto.py:569`: dopo un tasto, la parola vera successiva verrebbe registrata come «tasto» e salterebbe la voce subito.
  - (c) voce subito anche col tasto (`clients/voice/ascolto.py:1070`).
  - (d) `clear` tolto in `aspetta_parola`: è quasi equivalente, perché c'è il clear finale.

**Rischi esclusi**
- Non ho verificato il comportamento reale sul Mac: `launchctl kill` con l'app Comandi rapidi e la consegna del segnale dentro launchd non si riproducono qui.
- Non ho misurato la probabilità reale dello stallo: è dimostrato solo con il lock tenuto artificialmente.

**Memoria**
Ho aggiunto la riga #1062-S e la lezione «gestore di segnale con Event/Lock: stallo; nel gestore solo un bool o os.write» in `/tmp/claude-0/-home-user-Gas/bbb95bff-21f7-5fb1-9612-e74ec6e464ca/scratchpad/wtasc/.claude/agents/memoria_revisore.md`. Commit 11cbb1f4 con `scripts/commit_memoria_revisore.sh`, solo quel file; l'indice del motore resta intatto (sha256 861e7db7).

La sonda è in `/tmp/claude-0/-home-user-Gas/bbb95bff-21f7-5fb1-9612-e74ec6e464ca/scratchpad/probe_ev.py`.

Stesso commit: review #1063-S, verdetto integrale:

## VERDETTO: APPROVATO

Review #1063-S, delta della fetta (c) sulla #1062-S: le quattro riserve (R-1062S-1..4) sono chiuse o dichiarate e non ne restano aperte. È il ramo `claude/voce-ascolto-affidabile` su 11cbb1f4; il diff staged ha lo stesso sha256 di dasc4.diff (380cfaf3) e il worktree coincide con l'indice. La review è valida: ho letto CLAUDE.md §5, le righe di stato_progetto.md sulla voce e la mia memoria. Nessun antipattern del Wall of Shame.

**Cosa ho controllato nel diff**
- `clients/voice/ascolto.py:1181` — classe `Tasto`: il gestore è il metodo `premi`, che fa solo `self.premuto = True`. Ho guardato se nel percorso del gestore c'è un lock.
  - Il gestore installato è `<bound method Tasto.premi>`: niente Event, niente Condition, niente logging.
  - Sonda (`/tmp/claude-0/-home-user-Gas/bbb95bff-21f7-5fb1-9612-e74ec6e464ca/scratchpad/probe_ev2.py`): 1000 SIGUSR1 di fila, ognuno visto subito, con faulthandler a 3 s. Nessuno stallo.
  - Una pressione che arriva fra la lettura e l'azzeramento si perde: è un compromesso accettabile e dichiarato nella docstring.
  - Esito: ok, R-1062S-1 chiusa.
- `clients/voice/ascolto.py:575` — lettura e azzeramento del tasto in `aspetta_parola`, prima del rilevatore. `da_tasto` viene rimesso a False all'inizio di ogni `aspetta_parola` (`clients/voice/ascolto.py:570`). Esito: ok.
- `clients/voice/ascolto.py:1172` — `finally` in `gira`: azzera `premuto` dopo ogni conversazione, anche dopo un'eccezione intercettata, e anche con KeyboardInterrupt da SIGTERM, perché il finally gira comunque prima che si propaghi. Esito: ok, R-1062S-2 chiusa.
- `clients/voice/ascolto.py:1195` e la docstring del modulo — il SIGUSR1 che arriva prima dell'installazione ferma il processo, e KeepAlive lo riavvia: ora è scritto. Esito: ok, R-1062S-3 dichiarata.
- `clients/voice/ascolto.py:2107` — `main` passa `tasto=tasto` ad `Ascolto`. Il test `tests/test_unit_voce_ascolto.py:4699` lo verifica con `_main_finto`. Esito: ok.
- Test nuovi:
  - `tests/test_unit_voce_ascolto.py:4644`: conversazione rotta;
  - `tests/test_unit_voce_ascolto.py:4661`: la parola vera dopo il tasto resta «parola»;
  - `tests/test_unit_voce_ascolto.py:4674`: col tasto niente «voce subito», c'è il bip;
  - `tests/test_unit_voce_ascolto.py:4685`: SIGUSR1 vero.
  - Esito: ok, R-1062S-4 chiusa.

**Test e mutanti**
- `python3 -m pytest -q tests/test_unit_voce_ascolto.py`: 451 passed.
- Mutanti, applicati uno alla volta e poi annullati; il worktree è tornato uguale all'indice (sha256 380cfaf3):
  - uccisi: finally spento, main senza `tasto=`, `da_tasto` non azzerato, voce subito col tasto, gestore che non fa nulla;
  - vivo: azzeramento tolto in `aspetta_parola`. È equivalente: il finally di `gira` spegne comunque il tasto a fine conversazione, prima che `aspetta_parola` venga richiamata.

**Cosa non ho verificato**
- Il comportamento reale sul Mac: `launchctl kill SIGUSR1` dalla scorciatoia di Comandi rapidi e la consegna del segnale sotto launchd non si riproducono qui.
- I mutanti li ho fatti girare solo sul sottoinsieme `-k "tasto or main or parola"` (100-105 test). La suite intera l'ho lanciata solo sul codice non modificato.

**Memoria**
Ho aggiunto la riga #1063-S in `/tmp/claude-0/-home-user-Gas/bbb95bff-21f7-5fb1-9612-e74ec6e464ca/scratchpad/wtasc/.claude/agents/memoria_revisore.md`, senza lezioni nuove. L'ho committata con `scripts/commit_memoria_revisore.sh` (commit b6a9144b, solo quel file); l'indice del motore resta intatto.

Commit 310177fc (`clients/voice/ascolto.py`, test, LEGGIMI): review #1066-S, verdetto integrale:

## VERDETTO: APPROVATO

Review #1066-S delle note BASSE e COSMETICHE del bot su PR #555 (head 66e2c5b1). Branch `claude/voce-ascolto-affidabile`. Il diff staged ha lo stesso sha256 di dasc5.diff (28c876fe), anche dopo la review. Prima di cominciare ho letto CLAUDE.md §5, le righe sulla voce di stato_progetto.md e la mia memoria. Nessun antipattern del Wall of Shame.

**ATTENZIONE: devi controllare tu.** Mentre giravano i miei mutanti, qualcuno ha modificato il worktree wtasc, quasi certamente tu: in `tests/test_unit_voce_ascolto.py` sono comparsi test NON staged, quelli per V-2, V-4 e V-6 della verifica esterna #555; ora sono +50/−9. Ogni mutante funzionava così: copiava `clients/voice/ascolto.py`, lo modificava e poi rimetteva la copia fatta all'inizio. Adesso `git diff` dice che `clients/voice/ascolto.py` è identico all'indice. Se in quei minuti avevi modificato `clients/voice/ascolto.py` senza averlo ancora staged, il mio ripristino ha cancellato quelle modifiche: rifalle. Il file dei test non l'ho mai toccato.

**Cosa ho controllato nel diff**
- `clients/voice/ascolto.py:1121` — riga di log «conversazione chiusa: tetto delle interruzioni raggiunto» subito prima del `break` del tetto.
  - Il test raggiunge davvero il tetto? Sì. La frase esiste solo in quel ramo, quindi se il test passa il tetto è stato raggiunto. Il test simula TURNI_CON_INTERRUZIONE+1 interruzioni (TURNI_CON_INTERRUZIONE vale 2) con max_turni=1, e la soglia è max(1,2)=2.
  - Mutanti uccisi: «log tolto» (1 test fallito) e «tetto +5» (5 falliti).
  - Esito: ok.
- `clients/voice/ascolto.py:1092` — il log dice «richiesta persa dopo il tasto» se `da_tasto` è vero, altrimenti «dopo la parola». `da_tasto` torna False a ogni `aspetta_parola`, quindi non resta acceso per la conversazione dopo. Il mutante con i due testi scambiati è ucciso (2 test falliti). Esito: ok.
- `scripts/voce/LEGGIMI.md:185` — paragrafo sul tasto. Il comando `launchctl` sta in un blocco di codice a sé; ci sono i passi di Comandi rapidi e l'avviso sull'avvio (cioè R-1062S-3). Esito: ok.
- `tests/test_unit_voce_ascolto.py:4711` e `tests/test_unit_voce_ascolto.py:4726` — i due test nuovi sono corretti e mirati. Esito: ok.

**Test**
`python3 -m pytest -q tests/test_unit_voce_ascolto.py`: 453 passed sul codice staged. I mutanti sono stati uccisi, ma in parte hanno girato mentre il file dei test cambiava: i conteggi dei fallimenti sono indicativi, l'esito «ucciso» regge.

**Cosa NON ho verificato**
- I passi di Comandi rapidi descritti nel LEGGIMI e la consegna del segnale sotto launchd: si possono provare solo sul Mac.
- I test non staged che hai aggiunto durante la review: sono fuori da questo diff e vanno revisionati nel prossimo giro.

**Memoria**
Ho scritto la riga #1066-S più una lezione nuova: niente mutanti «copia, modifica, ripristina» su un worktree condiviso; prima controllare che non ci siano modifiche non staged, oppure lavorare su un export dell'indice. File: `/tmp/claude-0/-home-user-Gas/bbb95bff-21f7-5fb1-9612-e74ec6e464ca/scratchpad/wtasc/.claude/agents/memoria_revisore.md`. Commit 3e23c2ab, fatto con `scripts/commit_memoria_revisore.sh`: contiene solo quel file, indice e test non staged intatti.

Stesso commit, con le note della verifica esterna: review #1067-S, verdetto integrale:

## VERDETTO: APPROVATO CON RISERVE

Review #1067-S: modifiche nuove rispetto a dasc5, cioè la verifica esterna #555 (V-2, V-4, V-5, V-6), worktree wtasc su 3e23c2ab. Diff staged con sha256 1834bd95, identico a dasc6.diff, e nessuna modifica non staged. Prima ho letto CLAUDE.md §5, stato_progetto.md (righe voce) e la memoria. Nessun antipattern del Wall of Shame.

Le tue modifiche non staged a `clients/voice/ascolto.py` le ho cancellate io in #1066-S, me ne scuso. Questa volta i mutanti sono girati SOLO su un export dell'indice (`git checkout-index -a --prefix=…/exp1067/`). Il worktree non l'ho toccato: sha256 dell'indice invariato, `git diff` vuoto.

**Elementi esaminati**
- `clients/voice/ascolto.py:547` — `self.flusso_finito = True` su StopIteration in `_prossimo`. Viene letto solo a `clients/voice/ascolto.py:1150` con `getattr(self, "flusso_finito", False)`, quindi prima dell'assegnazione vale False e non può esserci AttributeError. Non viene mai azzerato, ed è corretto: un generatore esaurito resta esaurito, e `gira` esce al primo `aspetta_parola`. Mutante «mai acceso» ucciso. Esito: ok.
- `clients/voice/ascolto.py:1150` (blocco da 1147) — motivo vero della chiusura della finestra: finestra spenta, poi microfono chiuso, poi nessuna voce. I due casi vengono prima del log «nessuna voce». Mutante «ramo finestra spenta tolto» ucciso dal test a `tests/test_unit_voce_ascolto.py:4743`. Esito: ok.
- `clients/voice/ascolto.py:1178` — `tasto.premuto = False` all'inizio di `gira`. Ogni giro di `main` crea un nuovo `Ascolto` e chiama `gira`, quindi una pressione fatta a microfono assente non apre nulla quando il microfono torna. Il prezzo è che si perde una pressione fatta durante l'avvio o durante la pausa di 5 s prima di riprovare il microfono: accettabile. Mutante ucciso dal test a `tests/test_unit_voce_ascolto.py:4758`. Esito: ok.
- `clients/voice/ascolto.py:2058` — `installa_tasto()` subito dopo `basicConfig`. I `return 1` anticipati (righe 2063, 2068, 2089) escono con il gestore installato: è innocuo, anzi meglio, perché un SIGUSR1 in quella fase alza solo un flag invece di uccidere il processo. Il processo esce comunque e launchd lo riavvia. Il gestore SIGTERM/SIGHUP arriva dopo (`clients/voice/ascolto.py:2099`) su altri segnali, senza interferenze. Fuori dal thread principale `signal.signal` dà ValueError, che viene intercettato (§9). Esito: ok.
  - **R-1067S-1 BASSA**: l'ordine di V-5 non è protetto da nessun test. Ho rimesso `installa_tasto()` dopo il caricamento dei modelli (dopo `sentito_dall_ambiente()`) e la suite dà 456 passed. Il mutante «tasto=None» invece muore. Se l'ordine torna indietro senza accorgersene, si riapre la finestra R-1062S-3, che è dichiarata. Si chiude con un test che faccia fallire `_carica_dotenv` o `_rilevatore_del_modello` e verifichi che il gestore SIGUSR1 sia già installato.
- `tests/test_unit_voce_ascolto.py:4613` — `_premi_al_primo` preme il tasto dopo l'azzeramento di `gira`, mentre il flusso scorre. I test del tasto restano significativi.
- `tests/test_unit_voce_ascolto.py:4768` — V-6: «di cui 2.0 s di silenzio assoluto». Il mutante «muti non contati» viene ucciso. Esito: ok.
- Nota COSMETICA: i test che passano da `main` (`_main_finto`) ora lasciano installato il gestore SIGUSR1 nel processo di pytest; solo `test_main_passa_il_tasto_all_ascolto` lo ripristina. Innocuo: un SIGUSR1 a pytest alza solo un flag.

**Test**
- Suite intera sull'export dell'indice: `python3 -m pytest -q tests/test_unit_voce_ascolto.py` dà 456 passed.
- Mutanti sul sottoinsieme `-k` mirato: 5 uccisi, 1 vivo (R-1067S-1, verificato con la suite intera).

**Rischi esclusi**
Non verificato sul Mac: SIGUSR1 reale da launchd e Comandi rapidi, tempi d'avvio effettivi, chiusura reale del flusso del microfono (CoreAudio). Non si riproducono qui.

**Memoria**
Riga #1067-S in `/tmp/claude-0/-home-user-Gas/bbb95bff-21f7-5fb1-9612-e74ec6e464ca/scratchpad/wtasc/.claude/agents/memoria_revisore.md` (la lezione sui mutanti in place era già scritta in #1066-S). Commit 3f07c4f1 con `scripts/commit_memoria_revisore.sh`, solo quel file; indice intatto (1834bd95). L'export usato per i mutanti è in `/tmp/claude-0/-home-user-Gas/bbb95bff-21f7-5fb1-9612-e74ec6e464ca/scratchpad/exp1067`.

Commit 6234332a (`clients/voice/ascolto.py`, test, LEGGIMI): review #1069-S, verdetto integrale:

## VERDETTO: APPROVATO

Review #1069-S della pulizia delle note basse su d1b02482 (PR #555). Il diff staged ha lo stesso sha256 di dasc7.diff (09ca7757) e non ci sono modifiche non staged. Ho letto CLAUDE.md §5, le parti sulla voce di stato_progetto.md e la memoria. Nessun antipattern del Wall of Shame. I mutanti sono girati solo su un export dell'indice (`git checkout-index`); il worktree non è stato toccato e indice e `git diff` sono rimasti invariati.

**Elementi esaminati**
- `clients/voice/ascolto.py:1195` — `_spegni_tasto(quando)`: spegne il tasto e, se era premuto, scrive nel log un testo fisso con il «quando», senza audio né dati.
  - Una pressione che arriva fra la lettura e lo spegnimento si perde senza log, ma non crea stalli: è lo stesso limite già dichiarato su `Tasto`.
  - Nel gestore del segnale gira ancora solo l'assegnazione: il log è nel ciclo, non nel gestore.
  - Mutante «spegni senza log» ucciso (1 test fallito); mutante «spegni che non spegne» ucciso (3 test falliti).
  - Esito: ok.
- `clients/voice/ascolto.py:1183` e `clients/voice/ascolto.py:1193` — `_spegni_tasto` è chiamata all'inizio di `gira` e nel `finally`, con la semantica di prima più la riga di log. Il controllo `self.tasto is not None` resta. Esito: ok.
- `clients/voice/ascolto.py:795` — l'esito «non confermata» ora è dichiarato difensivo nel commento. Ho ricontrollato che sia vero: l'unico chiamante con `subito=True` (`conversazione`) richiama subito `registra()`, che azzera `attesa_persa`, quindi oggi quell'esito non arriva mai al log. Esito: ok.
- `tests/test_unit_voce_ascolto.py:4801` — il test che chiude R-1067S-1: con un rilevatore che solleva un'eccezione, il gestore di SIGUSR1 trovato durante il caricamento dei modelli è già `Tasto.premi`. Il gestore precedente viene rimesso nel `finally`. Il mutante «installa_tasto dopo il caricamento dei modelli», che a #1067-S era sopravvissuto, ora è ucciso. Esito: ok.
- `tests/test_unit_voce_ascolto.py:4778` e `tests/test_unit_voce_ascolto.py:4793` — test della pressione scartata e del motivo «flusso del microfono finito». Il mutante «esito flusso tolto» è ucciso. Esito: ok.
- `scripts/voce/LEGGIMI.md:198` — il tasto funziona solo mentre Gas aspetta la parola, e va provato sul Mac. Nota COSMETICA: la riga supera la larghezza delle altre.

**Test**
- `python3 -m pytest -q tests/test_unit_voce_ascolto.py` sull'export dell'indice: 459 passed.
- 4 mutanti su 4 uccisi, con la suite intera.

**Rischi esclusi**
- Non verificati sul Mac: il comportamento reale del tasto (launchctl, Comandi rapidi) e la sua consegna sotto launchd. Non si riproducono qui.
- Non ho rifatto i mutanti delle fette precedenti: sono già stati uccisi in #1059-S…#1067-S e questo diff non tocca quel codice.

**Memoria**
Ho aggiunto la riga #1069-S, senza lezioni nuove, in `/tmp/claude-0/-home-user-Gas/bbb95bff-21f7-5fb1-9612-e74ec6e464ca/scratchpad/wtasc/.claude/agents/memoria_revisore.md`. Commit c9ce1296 con `scripts/commit_memoria_revisore.sh`: contiene solo quel file, e l'indice resta intatto (09ca7757). L'export usato per i mutanti è in `/tmp/claude-0/-home-user-Gas/bbb95bff-21f7-5fb1-9612-e74ec6e464ca/scratchpad/exp1069`.

Merge 84c07011 (main con #554, codice CRM): review di merge #1070-S (una per #542, #555, #556), verdetto integrale:

## VERDETTO: APPROVATO

Review #1070-S: merge staged di origin/main c22b2f40 (#554, invio del CRM) in tre rami voce. Base comune 2fa5eee3. Gli head sono: wttra (#556) 5b74d462, wtasc (#555) 62d12095, wtv1 (#542) 117305f1. In tutti e tre i worktree `git ls-files -u` è vuoto e non ci sono marcatori di conflitto.

**Cosa arriva da main e con cosa si tocca (1)**
- Dalla base, main cambia solo questi file: .gitignore, modules/crm/*, tests/test_unit_crm.py, reports/crm/*, report e memoria. Non tocca gas.py, modules/voice, clients, brains né i test della voce. I rami non toccano modules/crm. Quindi i file modificati dalle due parti non si sovrappongono.
- In tutti e tre i worktree il codice CRM nell'indice (`__main__`, invio, messaggi, motore, store), il suo test e reports/crm/* sono blob identici a MERGE_HEAD.
- `.gitignore` aggiunge solo `.gas_crm_invio*`. Le voci `.gas_voce/`, `.gas_voce_buongiorno*` e `.gas_voce_uso.json*` restano intatte. Le trascrizioni di #556 vanno in `~/.gas_trascrizioni/`, fuori dal repo.
- `messaggi.componi` cambia firma (si aggiunge `modello_di`), ma l'unico chiamante è modules/crm/motore.py, che arriva anch'esso da main. In gas.py c'è solo un `_componi` locale, non collegato. gas.py importa dal CRM solo `percorso_db`, `CRMStore`, `ErroreCRM`, `identita_clienti` e `agente`, e nessuno di questi viene tolto.

**Citazioni per worktree**

wtv1 (#542):
- gas.py:1603 — `e_si_al_via`, che riconosce il «sì» al «Vado?». Rischio esaminato: un helper condiviso modificato da main. Main non tocca gas.py, kernel 1453/0 — ok.
- gas.py:2787 — `annulla_via`, che azzera lo stato del via. Rischio esaminato: un'interazione con i tool CRM del kernel. Nessuna (righe 2201-2208 invariate rispetto a HEAD) — ok.
- modules/voice/server.py:217 — `chiede_avanzamento`. Rischio esaminato: il server cambiato dal merge. Il file è uguale a HEAD — ok.
- modules/voice/server.py:487 — `testo_tts_col_vado`. Rischio esaminato: lo stesso. voice_server + crm 701 passati — ok.

wttra (#556):
- modules/voice/server.py:127 — `percorso_trascrizioni`, in `~/.gas_trascrizioni`. Rischio esaminato: il .gitignore di main che riguarda `.gas_voce` o le trascrizioni. Il percorso è fuori dal repo e le voci `.gas_voce` sono intatte — ok.
- modules/voice/server.py:139 — `scrivi_trascrizione`, chiamata alle righe 1900, 1913 e 1935. Rischio esaminato: il server cambiato dal merge. Il file è uguale a HEAD, 689 passati — ok.

wtasc (#555):
- clients/voice/ascolto.py:259 — `MUTO_ATTESA_MAX_S`. Rischio esaminato: un'interazione col CRM. Nessuna, il client non importa nulla dal CRM — ok.
- clients/voice/ascolto.py:801 — `_motivo_perso`. Rischio esaminato: il file cambiato dal merge. Il file è uguale a HEAD, voce_ascolto + crm 775 passati — ok.

**Report risolti (2)**
- Stato: l'indice è uguale a main più la riga del proprio ramo. In wtv1 c'è in più la riga «Priorità V1-V5», che sta in HEAD e non in base né in main. Non si perde nessuna riga di HEAD né di main. Le 4 righe di base che mancano le ha tolte main stesso.
- Memoria e bacheca: nessuna riga persa né da HEAD né da main.
- Log di sessione (handoff, ultimo_report, diff_sessione): uguali a HEAD, come deciso.

**Test**, sull'export dell'indice (checkout-index), uno dopo l'altro:
- wtv1: test_unit_kernel 1453 PASS, 0 FAIL; voice_server + crm 701 passati.
- wttra: voice_server + crm 689 passati.
- wtasc: voce_ascolto + crm 775 passati.

**Cosa non ho verificato**: il comportamento sul Mac (LaunchAgent della voce e invio reale del CRM con WhatsApp) e la CI a merge concluso. Il primo non è riproducibile qui; la seconda arriva solo dopo il commit. Non ho rifatto la review del contenuto di #554, che ha avuto già la sua review su main: ho controllato solo che arrivi identico.

**Memoria**: riga `#1070-S` aggiunta in coda a /tmp/claude-0/-home-user-Gas/bbb95bff-21f7-5fb1-9612-e74ec6e464ca/scratchpad/wtasc/.claude/agents/memoria_revisore.md. Non è in staging (lo stato è MM) e non ho committato nulla. Nessuna lezione nuova.

Gli export usati per i test sono in /tmp/claude-0/-home-user-Gas/bbb95bff-21f7-5fb1-9612-e74ec6e464ca/scratchpad/exp1070_wtv1, /tmp/claude-0/-home-user-Gas/bbb95bff-21f7-5fb1-9612-e74ec6e464ca/scratchpad/exp1070_wttra e /tmp/claude-0/-home-user-Gas/bbb95bff-21f7-5fb1-9612-e74ec6e464ca/scratchpad/exp1070_wtasc.

## §5 DELTA TEST DEL MOTORE

- `tests/test_unit_voce_ascolto.py`: 459 passed dopo 6234332a, 456 dopo 310177fc (base 438): motivo della richiesta persa, microfono muto, log di chiusura, tasto (anche SIGUSR1 vero e `main` che lo passa).
- Mutanti del revisore: #1059-S 6 su 7, #1060-S 4 su 4, #1062-S 3 su 7 (sopravvissuti coperti in #1063-S), #1063-S 5 su 6 (l'ultimo equivalente).
- Motore (`gas.py`, `modules/`) non toccato.

## §6 STATO CI

Su 66e2c5b1: unit-suite, handoff-check, verifica-bot success (bot APPROVATO CON RISERVE, solo BASSE/COSMETICA); verifica esterna (https://github.com/Gasss23/Gas/pull/555#issuecomment-8039525297) APPROVATO CON RISERVE con V-1 MEDIA sulla proposta del `.env` (corretta nei report) e BASSE nel codice (corrette in 310177fc). Sul nuovo head la CI riparte col push di fine-task. Su d1b02482: unit-suite, handoff-check success, verifica-bot neutral (la PR tocca scripts/voce/LEGGIMI.md: decide l'operatore), bot APPROVATO CON RISERVE senza ALTA/MEDIA; verifica esterna (https://github.com/Gasss23/Gas/pull/555#issuecomment-8040088185) APPROVATO CON RISERVE senza ALTA/MEDIA; le note chiuse in 6234332a. Poi main è avanzato con la #554 (codice CRM): merge 84c07011 con review di merge #1070-S APPROVATO. Verifica esterna su 62d12095 (https://github.com/Gasss23/Gas/pull/555#issuecomment-8040912040): APPROVATO CON RISERVE, nessuna ALTA/MEDIA; note BASSE in stato_progetto.

## §7 RISERVE APERTE

- Nessuna riserva aperta dei revisori (R-1067S-1 chiusa in 6234332a).
- Non verificato sul Mac: zeri del microfono durante la conferma (ipotesi del caso 00:56), consegna del SIGUSR1 da Comandi rapidi sotto launchd.

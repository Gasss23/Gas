# HANDOFF — Dossier di fine sessione

**Sessione:** 2026-12-24 — Affidabilità dell'ascolto, fette (a) e (c) (sotto-chat voce di M1)

---

## §0 DECISIONI UMANE RICHIESTE

1. Merge di questa PR: l'operatore la guarda prima del merge (M1, 24-12).
2. `.env` del Mac proposto (fetta (b), lo applica M1): `GAS_ASCOLTO_SOGLIA_VERIFICA=0.45`, `GAS_VOICE_MAX_TURNI=3`; il modello italiano solo dopo averne addestrato la verifica della voce.
3. Dopo il merge sul Mac: `git pull` in `~/Gas`, riavvio di `com.gas.ascolto`, scorciatoia di Comandi rapidi con `launchctl kill SIGUSR1 gui/$(id -u)/com.gas.ascolto`.

---

## §1 SCOPE & ESITO FETTE

- **(a) Motivo della richiesta persa dopo la parola, sempre nel log**: `FATTA`
- **(a) Microfono muto che non consuma l'attesa (ipotesi del caso 24-12 00:56)**: `FATTA`
- **(c) Tasto SIGUSR1 per parlare senza la parola**: `FATTA`
- **(b) Configurazione del `.env`**: `PROPOSTA` (§0)
- **(d) Trascrizioni in un file locale**: in una PR a parte

---

## §2 GIT DIFF --STAT (sessione)

BASE = 2fa5eee3 (main).

```
 .claude/agents/memoria_revisore.md |   6 ++++++
 clients/voice/ascolto.py           | 125 ++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++-------
 reports/diff_sessione.md           |  12 ++++++------
 reports/handoff.md                 | n/d
 reports/stato_progetto.md          |   1 +
 reports/ultimo_report.md           |  32 +++++++++++++++++++++-----------
 tests/test_unit_voce_ascolto.py    | 162 ++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++
```

NB: la riga di `reports/handoff.md` porta `n/d` e la riga di totale è tolta (regola «n/d», 2026-10-24).

## §3 GIT LOG --ONELINE (sessione)

```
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

## §5 DELTA TEST DEL MOTORE

- `tests/test_unit_voce_ascolto.py`: 451 passed (base 438): motivo della richiesta persa, microfono muto, log di chiusura, tasto (anche SIGUSR1 vero e `main` che lo passa).
- Mutanti del revisore: #1059-S 6 su 7, #1060-S 4 su 4, #1062-S 3 su 7 (sopravvissuti coperti in #1063-S), #1063-S 5 su 6 (l'ultimo equivalente).
- Motore (`gas.py`, `modules/`) non toccato.

## §6 STATO CI

Nessuna run sul ramo alla scrittura dell'handoff (primo push con il commit di fine-task).

## §7 RISERVE APERTE

- Nessuna riserva aperta dai revisori.
- Non verificato sul Mac: zeri del microfono durante la conferma (ipotesi del caso 00:56), consegna del SIGUSR1 da Comandi rapidi sotto launchd.

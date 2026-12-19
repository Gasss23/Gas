# HANDOFF — Dossier di fine sessione

**Sessione:** 2026-12-18 — Riserve basse della #506 nei client voce e unit systemd del bot

---

## §0 DECISIONI UMANE RICHIESTE

1. Merge della PR #507 (https://github.com/Gasss23/Gas/pull/507) secondo CLAUDE.md §10. Tocca i token di sessione: serve il secondo passaggio OK di M1.
2. Dopo il merge, sul Mac: `git pull` in `~/Gas`, riavvio dell'ascolto e della pagina «prova voci» se è aperta. Sul server (quando c'è): reinstallare la unit del bot (V-2 del bot #507).

---

## §1 SCOPE & ESITO FETTE

- **Fetta 1 — Sezione a prova di Ctrl-C (verifica esterna #506 V-1)**: `FATTA`
- **Fetta 2 — Eccezione già in volo (M1)**: `FATTA`
- **Fetta 3 — SIGTERM durante chiudi() (M1)**: `FATTA`
- **Fetta 4 — Scadenza della ripetizione del lungo (M1)**: `FATTA`
- **Fetta 5 — Apertura con tetto totale, lock prima della sezione (bot #506 V-1)**: `FATTA`
- **Fetta 6 — Nomi/log, test SIGHUP, condizione ridondante (bot #506 V-2, R-1025S-1/2)**: `FATTA`
- **Fetta 7 — Unit systemd del bot (bot #503 V-1)**: `FATTA`
- **Fetta 8 — Apertura scaduta senza riapertura immediata (V-1 del bot #507, chiesta da M1 prima del merge)**: `FATTA`
- **Fetta 9 — Tetto di apertura a 15 s, sopra il timeout del connect (V-1 della seconda passata del bot #507)**: `FATTA`
- **Fetta 10 — Server lento ≠ rete giù negli apri dei client (V-1 MEDIA della terza passata del bot #507, confermata dalla verifica esterna)**: `FATTA`
- **Bot #503 V-1/V-2 in bot.py**: `DEFERITA — dopo il merge della #503`

---

## §2 GIT DIFF --STAT (sessione)

BASE = 621226cd (merge-base con main dopo il secondo merge del 19-12, dopo la #519).

```
 .claude/agents/memoria_revisore.md             |  11 +++++++
 clients/voice/ascolto.py                       |  24 ++++++++++----
 clients/voice/browser_server.py                |  40 +++++++++++++++--------
 clients/voice/sessione_voce.py                 | 284 ++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++-------------------------------
 reports/bacheca.md                             |   2 ++
 reports/diff_sessione.md                       |  23 ++++++-------
 reports/handoff.md                             | n/d
 reports/stato_progetto.md                      |   8 ++---
 reports/ultimo_report.md                       |  37 +++++++++++----------
 scripts/server/systemd/gas-telegram.service.in |   6 ++++
 tests/test_unit_server.py                      |   3 ++
 tests/test_unit_voice_server.py                | 415 +++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++--------
```

NB: la riga di `reports/handoff.md` porta `n/d` (il suo conteggio non è misurabile mentre si scrive) e la riga di totale è tolta (regola «n/d», decisione dell'operatore del 2026-10-24).

## §3 GIT LOG --ONELINE (sessione)

```
7642bfe5 docs(fine-task): #507 riallineata a main 621226cd (dopo la #519)
446dd95e Merge origin/main 621226cd in claude/voce-segnali-basse (#507)
d2a67fa4 docs(fine-task): #507 riallineata a main 61c650b3, falso rosso del bot in bacheca
0aaa6c04 Merge origin/main 61c650b3 in claude/voce-segnali-basse (#507)
ce2e63e0 docs(fine-task): correzione della MEDIA del bot sulla #507 (server lento)
abf3ad5a fix(voce): server lento non è rete giù negli apri dei client (V-1 MEDIA bot #507, seconda passata)
d7656d07 docs(fine-task): tetto di apertura a 15 s e riserve delle verifiche sulla #507
e4241786 fix(voce): tetto di apertura a 15 s, sopra il timeout del connect (V-1 bot #507, seconda passata)
045de1b9 docs(fine-task): correzione della V-1 del bot sulla #507 e riserve del secondo passaggio
d5c5b0ab fix(voce): apertura scaduta senza riapertura immediata (V-1 bot #507)
f5f328e1 docs(fine-task): report delle riserve basse della #506 e unit systemd del bot, PR #507
b29521bf fix(voce): riserve basse della #506 nei client voce e unit systemd del bot
```

NB: il commit di fine-task che contiene questo file non compare in questo log, per costruzione.

## §4 VERDETTO DEL REVISORE (per commit motore)

Commit b29521bf (`clients/voice/`, `tests/`, `scripts/server/systemd/gas-telegram.service.in`): review #1027-S, verdetto integrale:

## VERDETTO: APPROVATO CON RISERVE

Review #1027-S. Ho lavorato solo nel worktree `/tmp/claude-0/-home-user-Gas/bbb95bff-21f7-5fb1-9612-e74ec6e464ca/scratchpad/wtsig3`. Diff staged: 8 file, +512/−78. Nel diff non c'è niente del Wall of Shame (niente slicing della history, nessuna simulazione dei tool) e nessun IP diverso da 127.0.0.1.

**Cosa ho controllato nel diff**
- `clients/voice/sessione_voce.py:104` — ora token() prende prima il lock e poi apre la sezione che rimanda il segnale. Rischio esaminato: un segnale che arriva tra l'acquire e `__enter__`. In quel caso il KeyboardInterrupt parte subito, ma lo stato non è ancora stato toccato e il lock lo rilascia il `with`. Il mutante che rimette l'ordine di prima viene ucciso dal test che gira solo su Linux. — ok
- `clients/voice/sessione_voce.py:121` e `clients/voice/sessione_voce.py:237` — `_entro` esegue l'apertura in un filo daemon e lo aspetta al più `APRI_TOTALE_S`. Rischi esaminati:
  - fili orfani che salvano il token dopo il timeout: non succede, il filo scrive solo nella lista locale `esito`, quindi nessuna gara con il lock;
  - fili che non partono in atexit: su Python 3.13 partono (provato con un atexit vero). — ok, con la riserva R-1027S-3 qui sotto
- `clients/voice/sessione_voce.py:276` e `clients/voice/sessione_voce.py:398` — la sezione segna il telaio (frame) del metodo, e il gestore controlla se quel telaio è ancora sulla pila. Rischio esaminato: un id riciclato tra telai diversi. Non può succedere, perché i telai segnati restano vivi nella lista. Il costo (proporzionale alla profondità della pila) si paga solo quando arriva un segnale. — ok, con la cosmetica R-1027S-2
- `clients/voice/sessione_voce.py:323` — gestione dell'eccezione già in volo: il Ctrl-C vero e SystemExit passano, un errore normale diventa la causa del KeyboardInterrupt (`raise ... from`). Il test `tests/test_unit_voice_server.py:4172` copre tutti e quattro i casi. — ok
- `clients/voice/sessione_voce.py:183` — il permesso `_lungo_dato` si consuma alla ripetizione, quindi un solo tentativo che conta per richiesta e nessun giro. La modifica al test r504v2 è motivata: il 401 arriva prima della lettura del corpo, quindi un lungo dato 601 s prima non è un caso reale. Il nuovo test `tests/test_unit_voice_server.py:3903` uccide sia il mutante «senza scadenza» sia quello «senza consumo». — ok
- `clients/voice/sessione_voce.py:327` e `clients/voice/sessione_voce.py:368` — `_SegnaliTrattenuti` intorno a chiudi(), poi i segnali vengono riconsegnati con `raise_signal`. In atexit col gestore di serie il processo muore col segnale dopo la POST, ed è quello che avrebbe fatto comunque. Col nostro gestore, `raise_signal` controlla i segnali in sospeso e il KeyboardInterrupt esce. — riserva R-1027S-1
- `scripts/server/systemd/gas-telegram.service.in:21` (`TimeoutStopSec=120`) e `scripts/server/systemd/gas-telegram.service.in:24` (`SuccessExitStatus=3`) — sono coerenti con `Restart=always` e `KillMode=process`. Finché la #503 non è su main, il codice 3 non arriva e la riga non fa nulla. Il test è a `tests/test_unit_server.py:108`. — ok

**Suite e mutanti**
- voice_server + voce_ascolto + server: 789 passed, 2 skipped.
- Mutanti miei: 9.
  - 7 uccisi. Tra questi M8 (acquire senza tetto): il test si appende, quindi lo conto ucciso.
  - 1 equivalente: `bool(sezioni)` è uguale a `bool(vive)` dopo `sezioni[:] = vive`.
  - 1 equivalente non eseguito: SIG_IGN trattenuto e poi riconsegnato resta ignorato.
- Nessun mutante resta vivo. Il file è ripristinato dall'index e l'index è intatto.

**Riserve**
- **R-1027S-1, BASSA.** Durante `_SegnaliTrattenuti` il SIGTERM non ferma il processo. L'ho visto con M8: il `timeout` esterno non riusciva a uccidere pytest e ho dovuto usare SIGKILL. L'unica barriera è il tetto `CHIUSURA_S`, e se il filo non parte (RuntimeError) la POST gira inline senza tetto: restano solo i timeout per singola operazione del socket. Va dichiarato tra i limiti.
- **R-1027S-2, COSMETICA.** Il telaio lasciato da un `__enter__` interrotto resta referenziato in `_rimando["sezioni"]`, con dentro self e il token, finché non arriva un segnale o un'uscita di sezione con `in_attesa`.
- **R-1027S-3, COSMETICA.** In `_entro`, un'eccezione che non deriva da Exception lanciata dentro fn (nel filo) viene riportata come TimeoutError.

**Proporzione.** La complessità aggiunta è alta per delle riserve BASSE, ma è coperta da test mirati e non indebolisce i guardrail. Non vedo rischi peggiori di quelli che chiude.

**Non verificato**
- launchd vero e macOS, dove l'attesa di un lock non si interrompe coi segnali: non riproducibile qui.
- Il comportamento su Python 3.12 o 3.14 in atexit: provato solo su 3.13.
- La unit systemd su una VPS vera.

**Memoria del revisore.** Ho aggiunto la riga #1027-S più una lezione in `/tmp/claude-0/-home-user-Gas/bbb95bff-21f7-5fb1-9612-e74ec6e464ca/scratchpad/wtsig3/.claude/agents/memoria_revisore.md`. Il file è in stage e non è committato, come richiesto.

Commit d5c5b0ab (`clients/voice/sessione_voce.py`, `tests/test_unit_voice_server.py`): review #1028-S, verdetto integrale:

## VERDETTO: APPROVATO CON RISERVE

**Review #1028-S.** Diff staged nel worktree della PR #507: 2 file, +44/−6. È la correzione della V-1 del bot (#507), segnalata come BASSA.

**Cosa ho controllato nel diff**
- `clients/voice/sessione_voce.py:131` — se l'apertura supera il tetto di 10 s (`TimeoutError`), ora il codice salvato è `CODICE_SCADUTA` (-1); gli altri errori restano a 0, cioè «rete giù». Rischio esaminato: altri punti che leggono `_ultimo_codice`. C'è un solo lettore, `clients/voice/sessione_voce.py:194` (`self._ultimo_codice == 0`), quindi con -1 la funzione `da_riprovare("")` risponde False e si aspetta `RIPROVA_S` (60 s). Prima il client riapriva subito: fino a 2 sessioni orfane e 2 aperture dell'ora per ogni turno. Esito: ok.
- `clients/voice/sessione_voce.py:65` — nuova costante `CODICE_SCADUTA = -1`. Rischio esaminato: che -1 venga scambiato per un codice HTTP vero. Nessun ramo controlla -1: finisce nel ramo else, che imposta `_riprova_da` e salva il codice in `_ultimo_codice` (`clients/voice/sessione_voce.py:160-161`). Esito: ok.
- `clients/voice/sessione_voce.py:157-159` — il messaggio di log del ramo else per un'apertura scaduta ora dice «apertura rifiutata (HTTP -1): riprovo tra 60 s» (prima diceva «HTTP 0»). Lo precede comunque «apertura non riuscita (TimeoutError)». Esito: riserva COSMETICA **R-1028S-1**.
- `clients/voice/sessione_voce.py:26-30` e `clients/voice/sessione_voce.py:172-173` — le docstring del modulo e di `da_riprovare` ora spiegano il nuovo comportamento e il limite che resta: al massimo una sessione orfana ogni `RIPROVA_S`; con un server che apre sempre oltre i 10 s la voce non funziona (401). Corrispondono al codice. Esito: ok.
- `tests/test_unit_voice_server.py:4298-4302` — il test esistente ora pretende che `da_riprovare("")` risponda False, che `_ultimo_codice` valga -1 e che non parta una nuova apertura dentro `RIPROVA_S`. Esito: ok.
- `tests/test_unit_voice_server.py:4305-4327` — test nuovo: con un'apertura lenta, tre turni di fila (401 e ripetizione come nei client) fanno una sola apertura, e passato `RIPROVA_S` se ne fa un'altra sola. I thread lenti restano in background solo 0,5 s e sono daemon. Esito: ok.

**Controlli sul contesto (file non toccati)**
- `clients/voice/ascolto.py:1185` e `clients/voice/browser_server.py:405` — le due funzioni `apri` dei client intercettano già ogni `OSError`, compreso il timeout del socket, e restituiscono 0. Quindi un `TimeoutError` arriva a `token()` solo dal tetto totale di `_entro`, oppure dal caso già tracciato R-1027S-3. Non ci sono falsi positivi che scambiano la rete giù per un'apertura scaduta.

**Cosa ho eseguito**
- Mutante (tornare a `codice = 0`): falliscono 2 test, `test_r506bot_v1_apertura_con_scadenza_totale` e `test_r507bot_v1_apertura_scaduta_non_moltiplica_le_aperture`. Poi ho rimesso il file com'era nell'index: il diff staged è identico, nessuna modifica fuori dall'index.
- Test di sessione (`-k "r506 or r507 or sessione or r50"`): 48 passed.
- Suite completa `tests/test_unit_voice_server.py` + `tests/test_unit_voce_ascolto.py`: 758 passed.

**Riserve**
- **R-1028S-1, COSMETICA**: il messaggio di log «apertura rifiutata (HTTP -1)» per un'apertura scaduta è fuorviante. Meglio un messaggio dedicato, oppure lasciarlo com'è vista la riga che lo precede.
- **R-1028S-2, BASSA, problema che c'era già (non introdotto da questa PR)**: se il server tace oltre il timeout del socket dentro `apri`, il codice è 0 come per la rete giù. Quindi il client riapre subito e può restare una sessione orfana sul server. È lo stesso tipo di problema della V-1 ma passa da un'altra strada. La PR non lo peggiora: va solo tracciato.

**Cosa NON ho verificato**: comportamento sul Mac con launchd e con un server voce davvero lento (non riproducibile qui); l'ordine con cui server e client scadono durante una sessione orfana reale. Ho controllato solo 127.0.0.1.

**Memoria**: ho aggiunto in coda a `/tmp/claude-0/-home-user-Gas/bbb95bff-21f7-5fb1-9612-e74ec6e464ca/scratchpad/wtsig3/.claude/agents/memoria_revisore.md` la riga contatore `#1028-S` e una lezione nuova: un codice usato come segnale («0 = rete giù») deve ricevere il valore giusto da ogni strada d'errore. Il file non è staged e non è committato: non ho lanciato `commit_memoria_revisore.sh`, come mi avevi chiesto.

Commit e4241786 (`clients/voice/sessione_voce.py`, `tests/test_unit_voice_server.py`): review #1029-S, verdetto integrale:

## VERDETTO: APPROVATO CON RISERVE

Review #1029-S. Diff staged nel worktree /tmp/claude-0/-home-user-Gas/bbb95bff-21f7-5fb1-9612-e74ec6e464ca/scratchpad/wtsig3, ramo della PR #507: 2 file, +20/−2.

**Elementi del diff che ho controllato**
1. `clients/voice/sessione_voce.py:68`: APRI_TOTALE_S passa da 10 a 15. Ho controllato se un server irraggiungibile che non rifiuta la connessione dà ancora CODICE_SCADUTA. Il connect dei client scade a 10 s, prende il ramo OSError e rende 0, cioè «rete giù», e `da_riprovare("")` riapre subito. Questo succede prima che scada il join di `_entro` (riga 128). La regressione rispetto alla V-1 del bot #499 è chiusa. Esito: ok.
2. `tests/test_unit_voice_server.py:4306-4316`: il test nuovo legge i timeout veri dei client (`browser_server._CONNECT_TIMEOUT` e il default di `ascolto.apri_sessione`) e controlla che APRI_TOTALE_S sia almeno per-op + 2 e sotto 20. Ho controllato se il test uccide i mutanti. Ho rifatto i mutanti con sed: 10 e 11 falliscono, 20 fallisce sul `< 20`, 12 passa (è il margine voluto). Un primo «20 passa» era un .pyc stantio: rifatto, fallisce. Esito: ok.
3. `tests/test_unit_voice_server.py:4285`: il docstring ora dice «apertura scaduta», non «come un errore di rete». La V-2 COSMETICA è chiusa. Esito: ok.
4. Docstring sul tetto: `clients/voice/sessione_voce.py:19`, `clients/voice/sessione_voce.py:25-38`, `clients/voice/ascolto.py:1174`, `clients/voice/browser_server.py:396`. Citano tutti il nome simbolico APRI_TOTALE_S, nessuno ha «10 s» scritto a mano. Esito: ok.
5. Altri fili che aspettano il lock: `clients/voice/sessione_voce.py:212`. `chiudi()` aspetta il lock al più CHIUSURA_S. Con un filo che apre fino a 15 s la chiusura si salta più spesso, ma è il limite già dichiarato (R-1013S-1). Esito: ok.

**Riserve**
- **BASSA R-1029S-1** (`clients/voice/sessione_voce.py:68` con `clients/voice/sessione_voce.py:70`): il caso peggiore di uscita sotto launchd sale a 20 s. Sono 15 s di segnale rimandato dentro `token()` nel thread principale più 5 s di CHIUSURA_S in atexit, ed è esattamente l'ExitTimeOut di default di launchd (20 s; ho controllato che `scripts/voce/com.gas.ascolto.plist` e `scripts/voce/com.gas.voce.server.plist` non lo impostano). Il SIGKILL può quindi arrivare durante la chiusura, e la sessione resta viva fino alla scadenza. Prima il totale era 10 + 5 = 15 s. Il commento a riga 67 («sotto i 20 s») guarda solo il tetto, non tutta la catena d'uscita. Rimedi possibili: ridurre CHIUSURA_S o mettere ExitTimeOut nei plist.
- **BASSA R-1029S-2**: il margine «+2» copre un solo tentativo di connect. Se GAS_VOICE_URL è un nome che risolve in più indirizzi (IPv4 e IPv6), `create_connection` fa un tentativo da 10 s per indirizzo. Anche un DNS lento non è coperto dal timeout del socket. In questi casi si torna a CODICE_SCADUTA. Con il default 127.0.0.1 il caso non si presenta.
- **Nota** (non è una riserva nuova): con il tetto a 15 s anche un server che accetta la connessione e poi tace chiude in 0 al timeout di lettura, quindi allarga un po' l'esposizione alla R-1028S-2, che è preesistente.

**Rischio escluso**: non ho provato il comportamento con launchd vero sul Mac e con un server remoto irraggiungibile (né timeout reali né SIGKILL a 20 s): qui non è riproducibile, ho girato solo su 127.0.0.1. Test di sessione: 43 passed (`-k "r506 or r507 or sessione"`). La suite intera non l'ho rilanciata.

**Memoria**: ho aggiunto la riga #1029-S e una lezione in /tmp/claude-0/-home-user-Gas/bbb95bff-21f7-5fb1-9612-e74ec6e464ca/scratchpad/wtsig3/.claude/agents/memoria_revisore.md. Il file è modificato e non stageato. Non ho lanciato `scripts/commit_memoria_revisore.sh`, perché avrebbe committato sul ramo della PR e tu hai chiesto di non stageare: va committata nel flusso di fine-task. Ho rimesso a posto i file dopo i mutanti: lo staged è intatto e nel working tree resta modificata solo la memoria.

Commit abf3ad5a (`clients/voice/ascolto.py`, `clients/voice/browser_server.py`, `clients/voice/sessione_voce.py`, `tests/test_unit_voice_server.py`): review #1031-S, verdetto integrale:

## VERDETTO: APPROVATO CON RISERVE

Review #1031-S (numero cambiato su indicazione del coordinatore, perché #1030-S è già usato su claude/voce-tempi). Ho letto CLAUDE.md, reports/stato_progetto.md e .claude/agents/memoria_revisore.md dal worktree. Diff staged sopra d7656d07: 4 file, +126/−20. Lo sha256 è 985996362d58…, identico alla copia d507v1c.diff. Nel worktree non ci sono modifiche fuori stage.

**Elementi del diff esaminati**
- `clients/voice/ascolto.py:1187` — fa: `except TimeoutError → CODICE_SCADUTA`, messo prima di `except Exception`. Rischio esaminato: che un timeout di collegamento finisca in -1 invece che in 0. Ho controllato il sorgente di `urllib.request.AbstractHTTPHandler.do_open` sulla Python in uso (3.13.18): solo `h.request(...)` (collegamento, TLS, invio) è avvolto in `URLError(err)`, mentre `h.getresponse()` no; anche `r.read()` sta fuori. Quindi un TimeoutError nudo vuol dire «collegati, ma senza risposta». L'affermazione del commento è vera. Esito: ok.
- `clients/voice/browser_server.py:411` — fa: `request` e `getresponse`/`read` stanno in due try separati; TimeoutError nel secondo dà -1, ogni altro OSError/HTTPException dà 0, e il `finally` con `conn.close()` resta. Rischio esaminato: classificazione dei casi limite. Ho fatto una sonda con socket veri su entrambi i client:
  - server muto, intestazioni a metà, corpo a metà → (-1, None);
  - chiusura senza risposta (RemoteDisconnected), reset (SO_LINGER 0), risposta spazzatura (BadStatusLine/HTTPException) → (0, None);
  - risposte 200 e 401 → invariate.
  Il «chiude senza risposta → 0» è coerente: la chiusura è immediata, non ci sono 10 s di attesa, quindi non nasce la doppia apertura descritta dalla MEDIA. Esito: ok.
- `clients/voice/sessione_voce.py:164` — fa: log dedicato «apertura scaduta» per CODICE_SCADUTA. Questo chiude R-1028S-1 e la V-3 COSMETICA del bot. `_ultimo_codice` resta -1, quindi `da_riprovare("")` non riapre subito. Esito: ok.
- `clients/voice/sessione_voce.py:183` — il docstring di `da_riprovare` (non toccato dal diff) dice ancora solo «apertura scaduta oltre APRI_TOTALE_S» e non nomina il nuovo caso del timeout per operazione dei client. Esito: riserva R-1031S-1 COSMETICA.
- `tests/test_unit_voice_server.py:4621` e `tests/test_unit_voice_server.py:4643` — server `_Muto` vero e porta chiusa, poi tre turni con l'apri vero dell'ascolto: risulta una sola connessione accettata e il log giusto. Mutanti, esportati dall'indice in copie nello scratchpad:
  - A (ascolto: CODICE_SCADUTA→0): fallisce, 2 test rossi;
  - B (pagina: CODICE_SCADUTA→0): fallisce, 1 test rosso.
  Suite completa `tests/test_unit_voice_server.py` sul worktree: 343 passed. Esito: ok.
- Contesto: `clients/voice/sessione_voce.py:131` — `_entro` resta il tetto totale (15 s) e la sua eccezione dà ancora -1. Non c'è regressione rispetto alla #1029-S. Esito: ok.

**Riserve**
- R-1031S-1 COSMETICA: va aggiornato il docstring di `da_riprovare` (`clients/voice/sessione_voce.py:183`).
- R-1031S-2 BASSA (accettata, solo da tracciare): un server che crea la sessione e poi chiude il collegamento senza rispondere dà 0. Il client riapre subito e quella sessione resta orfana. È raro (crash del server a metà richiesta) e non ripete il problema del server lento.
- La V-2 BASSA del bot (in atexit da Python 3.12 la POST di chiusura gira senza tetto oltre i 3 s per operazione) resta aperta come da direttiva: va scritta nello stato.

**Rischi esplicitamente esclusi**
- Non ho verificato il comportamento sul Mac, con la Python di launchd e un server reale lento in rete (il cambio di Python potrebbe spostare il confine di avvolgimento di urllib): l'ho controllato solo su 3.13 e in locale.
- Non ho provato HTTPS/TLS sui client: in urllib l'handshake sta dentro `h.request`, quindi viene avvolto, ma non l'ho sondato.
- Non ho rilanciato la suite del kernel: il diff non tocca gas.py, brains/ né modules/.
- Antipattern del Wall of Shame: nessuno slicing della history e nessuna simulazione dei tool (il diff tocca solo i client voce e i test).

**Memoria**: ho aggiunto in coda a `/tmp/claude-0/-home-user-Gas/bbb95bff-21f7-5fb1-9612-e74ec6e464ca/scratchpad/wtsig3/.claude/agents/memoria_revisore.md` la riga `#1031-S — 2026-12-18 — APPROVATO CON RISERVE — …` e una lezione: per dividere «rete giù» da «server lento» in urllib bisogna guardare il sorgente di do_open e provare con socket veri. Il file NON è in stage e NON è committato: non ho lanciato commit_memoria_revisore.sh perché il chiamante ha chiesto di non stageare.

File utili:
- sonda: /tmp/claude-0/-home-user-Gas/bbb95bff-21f7-5fb1-9612-e74ec6e464ca/scratchpad/sonda1031.py
- copie dei mutanti: /tmp/claude-0/-home-user-Gas/bbb95bff-21f7-5fb1-9612-e74ec6e464ca/scratchpad/mut1031A e /tmp/claude-0/-home-user-Gas/bbb95bff-21f7-5fb1-9612-e74ec6e464ca/scratchpad/mut1031B

Merge 0aaa6c04 (origin/main 61c650b3): review #1037-S-merge, verdetto integrale:

## VERDETTO: APPROVATO CON RISERVE

Review #1037-S-merge: merge di origin/main 61c650b3 nel ramo claude/voce-segnali-basse ce2e63e0 (PR #507), ancora in staging. Prima della review ho letto CLAUDE.md, reports/stato_progetto.md e .claude/agents/memoria_revisore.md nel worktree.

**Cosa ho controllato**
- **Provenienza dei file:** tutti i file toccati solo da main sono identici a MERGE_HEAD. I file toccati solo dal ramo sono identici a HEAD e main non li tocca: clients/voice/sessione_voce.py, ascolto.py, browser_server.py, scripts/server/systemd/gas-telegram.service.in, tests/test_unit_server.py. handoff, ultimo_report e diff_sessione sono quelli del ramo, come vuole la regola 3. Nel codice e nei report non è rimasto nessun marcatore di conflitto.
- **Contatti tra ramo e main:** main non tocca clients/voice. Il suo innesto del buongiorno in modules/voice/server.py aggiunge solo testo davanti alle frasi e non cambia il formato delle risposte che leggono i client del ramo.

**Elementi del diff esaminati**
- `tests/test_unit_voice_server.py:3940` — `_salta_se_ignorato` e la fixture `segnali_di_serie` (riga 3949), arrivate dal ramo, convivono col blocco di main da `class _MemFinta` (`tests/test_unit_voice_server.py:4670`) in coda.
  - Rischio: test persi nell'unione, nomi duplicati, stato globale condiviso.
  - Ho confrontato riga per riga le tre versioni: l'unione è esatta. Tutte le righe aggiunte dai due lati ci sono, 4849 = 4665 + 4460 − 4276, e nessuna `def`/`class` è duplicata.
  - Il buongiorno è spento per tutti i test (`tests/conftest.py:18`, `GAS_VOCE_BUONGIORNO=0`) e i test di main lo accendono da soli con monkeypatch. La fixture dei segnali ripristina il gestore. Non c'è stato condiviso fra i due blocchi.
  - Esito: ok.
- `scripts/server/systemd/gas-telegram.service.in:21` (`TimeoutStopSec=120`) e `scripts/server/systemd/gas-telegram.service.in:24` (`SuccessExitStatus=3`).
  - Rischio: incoerenza con run_bot della #503.
  - `modules/telegram/bot.py:638` definisce `USCITA_GIA_ACCESO = 3`, che run_bot restituisce quando il lucchetto è già preso (`modules/telegram/bot.py:710`). `gas.py:8853` lo passa a `sys.exit`, quindi il codice 3 arriva davvero a systemd.
  - 120 s è lo stesso valore di `ExitTimeOut` del plist launchd (`scripts/telegram/com.gas.telegram.plist:43`) e copre il minimo provato dal test di main (2×15 + 70 = 100 s).
  - Il lucchetto sta nella cartella di gas.py, la stessa di `WorkingDirectory` della unit.
  - Esito: ok.
- `modules/voice/server.py:1437` (contesto, arriva da main con la #520).
  - Rischio: un cambio di protocollo che i client del ramo non gestiscono.
  - È solo il saluto messo davanti alle frasi, con le eccezioni intercettate e loggate.
  - Esito: ok.
- `reports/stato_progetto.md:4` — la riga «Ultimo aggiornamento».
  - Esito: riserva R-1037Sm-1, sotto.
- Report in unione: nessuna informazione persa. Ho controllato riga per riga con uno script: dalla bacheca e dalla memoria non manca nessuna riga di nessuno dei due lati. Dallo stato mancano solo due righe, ed è voluto: l'elenco vecchio delle PR aperte del ramo e la riga «PR aperte» della #503, che è mergiata.

**Prove eseguite (da me, nel worktree)**
- 42 test mirati di test_unit_voice_server, filtro buongiorno, sigterm, r504, r506, r507, segnale: tutti passati.
- tests/test_unit_server.py + tests/test_unit_telegram_servizio.py: 69 passati, 2 saltati.
- Il giro completo in background (scratchpad/tmerge507.txt) era intorno all'8% quando ho chiuso: l'esito completo non l'ho visto.

**Riserve**
- **R-1037Sm-1 COSMETICA:** la riga 4 di `reports/stato_progetto.md` è quella di main («#503 riallineata a main e1388d9b… aspetta CI e il merge di M1»). È superata: la #503 è mergiata e la riga non dice del merge di main nella #507. Va riscritta. Sotto «## PR aperte» c'è anche una riga vuota doppia.

**Cosa NON ho verificato**
- La suite completa del merge: il giro in background era ancora in corso. Prima del commit va controllato che sia verde in scratchpad/tmerge507.txt.
- Il comportamento reale di systemd sul server (SIGTERM, 120 s, codice 3 senza allarme `OnFailure`): non si riproduce in questo ambiente, ho verificato solo il testo della unit e il codice.
- Il codice di main non l'ho rivisto: è già passato dal revisore con le sue PR.

**Memoria**
Ho aggiunto in coda a /tmp/claude-0/-home-user-Gas/bbb95bff-21f7-5fb1-9612-e74ec6e464ca/scratchpad/wtsig3/.claude/agents/memoria_revisore.md la riga contatore «#1037-S-merge — 2026-12-19 — APPROVATO CON RISERVE — …». Il file non è in staging (stato MM). Non ho lanciato commit_memoria_revisore.sh, perché col merge in corso committerebbe il merge a metà (lezione del #1035-S-merge). Nessuna lezione nuova.

Merge 446dd95e (origin/main 621226cd, dopo la #519): review #1038-S-merge, verdetto integrale (riemesso dal revisore con le citazioni dei file del ramo, dopo il rifiuto del gate B sulla prima stesura, che citava solo codice arrivato da main):

## VERDETTO: APPROVATO CON RISERVE

Review #1038-S-merge, riemessa dopo il rifiuto del gate B. L'esito resta lo stesso. Oggetto: secondo riallineamento della PR #507, cioè il merge di origin/main 621226cd (#519, che contiene la #518) in claude/voce-segnali-basse. Il merge è il commit 446dd95e, base 61c650b3. Ho controllato anche HEAD 7642bfe5, che è il commit dei report.

**Cosa ho controllato**
- `clients/voice/sessione_voce.py:43` — gestione di SIGTERM e SIGHUP durante `chiudi()`, che aspettano al più CHIUSURA_S prima di uscire. Rischio: che il merge abbia toccato o perso la logica di chiusura del ramo. Esito: ok. Il file è identico tra il genitore del ramo (446dd95e^1) e HEAD, e main dalla base 61c650b3 non lo tocca.
- `scripts/server/systemd/gas-telegram.service.in:21` e `scripts/server/systemd/gas-telegram.service.in:24` — `TimeoutStopSec=120` e `SuccessExitStatus=3` della unit del bot sul server. Rischio: che il merge le cancelli (la bacheca chiedeva di tenerle). Esito: ok. Ci sono ancora, e il file è intatto rispetto al genitore del ramo.
- `tests/test_unit_server.py:108` — il test che controlla quelle due righe nella unit. Rischio: test perso o cambiato. Esito: ok, il file è intatto.
- `tests/test_unit_voice_server.py:2966` — `test_chiudi_una_sessione_o_tutte`. Rischio: che il merge perda le aggiunte del ramo fatte con la #1037-S-merge. Esito: ok. Il file è identico al genitore del ramo, e main dalla base non lo tocca.
- `clients/voice/ascolto.py` e `clients/voice/browser_server.py` non hanno diff tra 446dd95e^1 e HEAD. Esito: ok.
- Contesto (file del merge fuori dal diff di sessione): `modules/telegram/bot.py:906` (`comando_togli`) e `modules/sottofondo/__init__.py:1748` (`togli`) sono identici a MERGE_HEAD. Lo stesso vale per gli altri file di codice e test di main (gas.py, notte, sottofondo, plist, 4 test), che il ramo non aveva toccato: sono la head della #519 già revisionata.
- handoff, ultimo_report e diff_sessione erano quelli del ramo al momento del merge. Non resta nessun marcatore di conflitto. Nella bacheca entrano solo le due righe «Dopo il merge» di #518 e #519. La memoria è l'unione dei due lati.

**Riserve**
- **R-1038Sm-1 BASSA**: `reports/stato_progetto.md:105-106` elenca ancora #518 e #519 come aperte, ma sono mergiate in 621226cd. Le righe vengono da main.
- **R-1038Sm-2 COSMETICA**: la riga «Ultimo aggiornamento» in `reports/stato_progetto.md:4` è quella di main. Non dice né il merge della #519 né il riallineamento della #507. Non ho ricontrollato se il commit dei report 7642bfe5 l'abbia già corretta.
- Le tre righe sulla #504 in `reports/stato_progetto.md:144`, `reports/stato_progetto.md:146` e `reports/stato_progetto.md:148` erano già in HEAD prima del merge. Il merge non le ha introdotte.

**Cosa non ho verificato**
- Non ho rilanciato i test. Mi baso sui tuoi: 300 passed, 2 skipped. Il codice del ramo è identico byte per byte a prima del merge, e quello di main è la head della #519.
- Non ho controllato il comportamento della unit systemd sul server e del bot sul Mac: non si può riprodurre qui.
- Del commit dei report 7642bfe5 ho controllato solo che non tocchi i file di codice del ramo, non il suo testo.

La riga #1038-S-merge è già in memoria nel worktree: non l'ho committata e non ho toccato altri file.

## §5 DELTA TEST DEL MOTORE

- Nessuna modifica a `gas.py` né ai test del kernel; suite del kernel non rieseguita.
- `tests/test_unit_voice_server.py` + `tests/test_unit_voce_ascolto.py`: 757 passed (esecutore); con `tests/test_unit_server.py` 789 passed, 2 skipped (revisore #1027-S).
- Dopo d5c5b0ab: `tests/test_unit_voice_server.py` + `tests/test_unit_server.py` 372 passed, 2 skipped (questa sessione); voice_server + voce_ascolto 758 passed (revisore #1028-S). Mutante «codice 0 per il TimeoutError»: 2 test falliscono.
- Dopo e4241786: voice_server + server + voce_ascolto 791 passed, 2 skipped (questa sessione). Mutante «tetto a 10»: il test nuovo fallisce.
- Dopo abf3ad5a: voice_server 343 passed (revisore #1031-S); voce_ascolto + server: 450 passed, 2 skipped (questa sessione). Mutanti CODICE_SCADUTA→0 nell'ascolto (2 test rossi) e nella pagina (1 test rosso).

- Dopo il merge 0aaa6c04: voice_server + voce_ascolto + server 805 passed, 2 skipped (questa sessione); 42 test mirati + server + telegram_servizio (69 passed, 2 skipped) (revisore #1037-S-merge).

- Dopo il merge 446dd95e: telegram_voce + telegram_servizio + server 300 passed, 2 skipped (questa sessione); main non tocca i file del ramo (revisore #1038-S-merge).

## §6 STATO CI

Run sul branch al momento della scrittura (`gh api repos/Gasss23/Gas/actions/runs?branch=claude/voce-segnali-basse`):

```
50419902974 verifica-bot d2a67fa4 completed success
50419899094 CI d2a67fa4 completed success
50255206437 verifica-bot ce2e63e0 completed success
```

- ce2e63e0 (fine-task precedente): CI verde, verifica-bot neutral (APPROVATO CON RISERVE senza ALTA/MEDIA).
- d2a67fa4: CI verde, verifica-bot neutral (APPROVATO CON RISERVE, solo COSMETICHE: descrizione della PR aggiornata via API, §7 corretto qui).
- 446dd95e e il commit di fine-task: run non ancora disponibili alla scrittura dell'handoff.

## §7 RISERVE APERTE

- R-1037Sm-1 COSMETICA (riga «Ultimo aggiornamento» superata e riga vuota doppia nello stato dopo il merge): corretta nel commit di fine-task.
- Bot e verifica esterna su ce2e63e0: solo BASSE e COSMETICHE (vedi `reports/stato_progetto.md`, riga del ramo).

- R-1027S-1 BASSA: durante la chiusura trattenuta il SIGTERM non ferma il processo; l'unica barriera è il tetto di 5 s (senza filo la POST gira senza tetto).
- R-1027S-2, R-1027S-3 COSMETICHE: telaio trattenuto dopo un __enter__ interrotto; eccezione non Exception nel filo dell'apertura riportata come TimeoutError.
- Limite dichiarato: un'apertura servita dal server dopo APRI_TOTALE_S (15 s, e4241786) lascia una sessione aperta fino alla scadenza, ora al più una ogni RIPROVA_S (V-1 del bot #507 corretta in d5c5b0ab); tetto portato a 15 s in e4241786 così la rete giù resta «rete giù» (V-1 della seconda passata del bot).
- Terza passata del bot su d7656d07 (failure) e verifica esterna su d7656d07: V-1 MEDIA (timeout di lettura dei client = rete giù, riapertura subito con un server lento) CORRETTA in abf3ad5a; V-2 BASSA (in atexit da Python 3.12 il filo di _entro non parte: POST di chiusura senza tetto oltre i 3 s per operazione; su 3.13 il filo parte, sonda della verifica esterna) APERTA, solo nello stato; V-3 COSMETICA (log «HTTP -1», R-1028S-1) CORRETTA.
- R-1031S-1 COSMETICA: docstring di `da_riprovare` senza il caso del timeout dei client. R-1031S-2 BASSA: un server che crea la sessione e chiude senza rispondere dà 0, riapertura subito e una sessione orfana (raro).
- R-1029S-1 BASSA: uscita sotto launchd fino a 20 s (15 di segnale rimandato + 5 di chiusura), pari all'ExitTimeOut di default: il SIGKILL può arrivare durante la chiusura. R-1029S-2 BASSA: il margine copre un solo tentativo di connect (nomi con più indirizzi o DNS lento tornano ad «apertura scaduta»).
- Verifica esterna #507 (su f5f328e1): V-1 BASSA codice 3 della unit solo con la #503; V-2 BASSA tetto senza filo (= R-1027S-1); V-3 BASSA un test rosso alla base 70ce3b92 non nominato; V-4 COSMETICA R-1027S-2/3 confermate.
- R-1028S-1 COSMETICA: log «apertura rifiutata (HTTP -1)» per un'apertura scaduta. R-1028S-2 BASSA preesistente (CHIUSA in abf3ad5a): timeout del socket dentro `apri` dei client vale 0 (rete giù), riapertura subito.
- Secondo passaggio M1 OK, riserve: BASSE (secondo segnale in chiudi() aspetta fino a 5 s, non «subito»; fili daemon delle aperture scadute; raise_signal con SIG_DFL salta gli altri atexit), COSMETICHE (docstring del modulo lungo; codice 3 della unit esiste solo con la #503).
- Non verificato: macOS (attesa di un lock e segnali), launchd, Python diverso da 3.13 in atexit, unit su una VPS vera.

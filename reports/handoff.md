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
- **Bot #503 V-1/V-2 in bot.py**: `DEFERITA — dopo il merge della #503`

---

## §2 GIT DIFF --STAT (sessione)

```
 .claude/agents/memoria_revisore.md             |   4 ++++
 clients/voice/ascolto.py                       |  14 +++++++++-----
 clients/voice/browser_server.py                |  14 +++++++++-----
 clients/voice/sessione_voce.py                 | 274 +++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++-------------------------------------------------------
 reports/bacheca.md                             |   1 +
 reports/diff_sessione.md                       |  17 +++++++++--------
 reports/handoff.md                             | n/d
 reports/stato_progetto.md                      |   5 +++--
 reports/ultimo_report.md                       |  27 ++++++++++++++-------------
 scripts/server/systemd/gas-telegram.service.in |   6 ++++++
 tests/test_unit_server.py                      |   3 +++
 tests/test_unit_voice_server.py                | 315 ++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++-------------
```

NB: la riga di `reports/handoff.md` porta `n/d` (il suo conteggio non è misurabile mentre si scrive) e la riga di totale è tolta (regola «n/d», decisione dell'operatore del 2026-10-24).

## §3 GIT LOG --ONELINE (sessione)

```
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

## §5 DELTA TEST DEL MOTORE

- Nessuna modifica a `gas.py` né ai test del kernel; suite del kernel non rieseguita.
- `tests/test_unit_voice_server.py` + `tests/test_unit_voce_ascolto.py`: 757 passed (esecutore); con `tests/test_unit_server.py` 789 passed, 2 skipped (revisore #1027-S).
- Dopo d5c5b0ab: `tests/test_unit_voice_server.py` + `tests/test_unit_server.py` 372 passed, 2 skipped (questa sessione); voice_server + voce_ascolto 758 passed (revisore #1028-S). Mutante «codice 0 per il TimeoutError»: 2 test falliscono.

## §6 STATO CI

Run sul branch al momento della scrittura (`gh api repos/Gasss23/Gas/actions/runs?branch=claude/voce-segnali-basse`):

```
50249018214 verifica-bot f5f328e1 completed success
50248993345 verifica-bot f5f328e1 completed skipped
50248990803 CI f5f328e1 completed success
50248926167 verifica-bot b29521bf completed skipped
50248922302 CI b29521bf in_progress null
```

- b29521bf: run (se presente sopra) del primo push del ramo.
- f5f328e1 (fine-task precedente): CI success, verifica-bot success (verdetto testuale APPROVATO CON RISERVE, check neutral sulla PR).
- d5c5b0ab e il nuovo commit di fine-task: run non ancora disponibili alla scrittura dell'handoff.

## §7 RISERVE APERTE

- R-1027S-1 BASSA: durante la chiusura trattenuta il SIGTERM non ferma il processo; l'unica barriera è il tetto di 5 s (senza filo la POST gira senza tetto).
- R-1027S-2, R-1027S-3 COSMETICHE: telaio trattenuto dopo un __enter__ interrotto; eccezione non Exception nel filo dell'apertura riportata come TimeoutError.
- Limite dichiarato: un'apertura servita dal server dopo 10 s lascia una sessione aperta fino alla scadenza, ora al più una ogni RIPROVA_S (V-1 del bot #507 corretta in d5c5b0ab).
- R-1028S-1 COSMETICA: log «apertura rifiutata (HTTP -1)» per un'apertura scaduta. R-1028S-2 BASSA preesistente: timeout del socket dentro `apri` dei client vale 0 (rete giù), riapertura subito.
- Secondo passaggio M1 OK, riserve: BASSE (secondo segnale in chiudi() aspetta fino a 5 s, non «subito»; fili daemon delle aperture scadute; raise_signal con SIG_DFL salta gli altri atexit), COSMETICHE (docstring del modulo lungo; codice 3 della unit esiste solo con la #503).
- Non verificato: macOS (attesa di un lock e segnali), launchd, Python diverso da 3.13 in atexit, unit su una VPS vera.

# HANDOFF — Dossier di fine sessione

**Sessione:** 2026-12-18 — Riserve basse della #506 nei client voce e unit systemd del bot

---

## §0 DECISIONI UMANE RICHIESTE

1. Merge della PR #507 (https://github.com/Gasss23/Gas/pull/507) secondo CLAUDE.md §10. Tocca i token di sessione: serve il secondo passaggio OK di M1.
2. Dopo il merge, sul Mac: `git pull` in `~/Gas`, riavvio dell'ascolto e della pagina «prova voci» se è aperta.

---

## §1 SCOPE & ESITO FETTE

- **Fetta 1 — Sezione a prova di Ctrl-C (verifica esterna #506 V-1)**: `FATTA`
- **Fetta 2 — Eccezione già in volo (M1)**: `FATTA`
- **Fetta 3 — SIGTERM durante chiudi() (M1)**: `FATTA`
- **Fetta 4 — Scadenza della ripetizione del lungo (M1)**: `FATTA`
- **Fetta 5 — Apertura con tetto totale, lock prima della sezione (bot #506 V-1)**: `FATTA`
- **Fetta 6 — Nomi/log, test SIGHUP, condizione ridondante (bot #506 V-2, R-1025S-1/2)**: `FATTA`
- **Fetta 7 — Unit systemd del bot (bot #503 V-1)**: `FATTA`
- **Bot #503 V-1/V-2 in bot.py**: `DEFERITA — dopo il merge della #503`

---

## §2 GIT DIFF --STAT (sessione)

```
 .claude/agents/memoria_revisore.md             |   2 ++
 clients/voice/ascolto.py                       |  14 +++++++++-----
 clients/voice/browser_server.py                |  14 +++++++++-----
 clients/voice/sessione_voce.py                 | 261 ++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++-----------------------------------------------------
 reports/bacheca.md                             |   1 +
 reports/diff_sessione.md                       |  17 +++++++++--------
 reports/handoff.md                             | n/d
 reports/stato_progetto.md                      |   5 +++--
 reports/ultimo_report.md                       |  26 +++++++++++++-------------
 scripts/server/systemd/gas-telegram.service.in |   6 ++++++
 tests/test_unit_server.py                      |   3 +++
 tests/test_unit_voice_server.py                | 286 +++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++-------------
```

NB: la riga di `reports/handoff.md` porta `n/d` (il suo conteggio non è misurabile mentre si scrive) e la riga di totale è tolta (regola «n/d», decisione dell'operatore del 2026-10-24).

## §3 GIT LOG --ONELINE (sessione)

```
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

## §5 DELTA TEST DEL MOTORE

- Nessuna modifica a `gas.py` né ai test del kernel; suite del kernel non rieseguita.
- `tests/test_unit_voice_server.py` + `tests/test_unit_voce_ascolto.py`: 757 passed (esecutore); con `tests/test_unit_server.py` 789 passed, 2 skipped (revisore #1027-S).

## §6 STATO CI

Run sul branch al momento della scrittura (`gh api repos/Gasss23/Gas/actions/runs?branch=claude/voce-segnali-basse`):

```
50248926167 verifica-bot b29521bf completed skipped
50248922302 CI b29521bf in_progress null
```

- b29521bf: run (se presente sopra) del primo push del ramo.
- Commit di fine-task: run non ancora disponibile alla scrittura dell'handoff.

## §7 RISERVE APERTE

- R-1027S-1 BASSA: durante la chiusura trattenuta il SIGTERM non ferma il processo; l'unica barriera è il tetto di 5 s (senza filo la POST gira senza tetto).
- R-1027S-2, R-1027S-3 COSMETICHE: telaio trattenuto dopo un __enter__ interrotto; eccezione non Exception nel filo dell'apertura riportata come TimeoutError.
- Limite nuovo dichiarato: un'apertura servita dal server dopo 10 s lascia una sessione aperta fino alla scadenza.
- Non verificato: macOS (attesa di un lock e segnali), launchd, Python diverso da 3.13 in atexit, unit su una VPS vera.

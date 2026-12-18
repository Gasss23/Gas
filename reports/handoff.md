# HANDOFF — Dossier di fine sessione

**Sessione:** 2026-12-18 — Riserve basse della #504 nei client voce

---

## §0 DECISIONI UMANE RICHIESTE

1. Merge della PR #506 (https://github.com/Gasss23/Gas/pull/506) secondo CLAUDE.md §10. Tocca i token di sessione: serve il secondo passaggio OK di M1.
2. Dopo il merge, sul Mac: `git pull` in `~/Gas`, riavvio dell'ascolto e della pagina «prova voci» se è aperta.

---

## §1 SCOPE & ESITO FETTE

- **Fetta 1 — SIGHUP come SIGTERM (bot su 818e1682 V-1)**: `FATTA`
- **Fetta 2 — Secondo segnale di serie (verifica esterna #504 V-1, M1)**: `FATTA`
- **Fetta 3 — 401 al lungo a modo vecchio appena scaduto (bot su e717655b V-2)**: `FATTA`
- **Fetta 4 — Segnale rimandato durante l'apertura (bot su 6314090b V-1)**: `FATTA`
- **Fetta 5 — Test con tetto vero, pid file riletto (R-1022S-1/2)**: `FATTA`
- **Fetta 6 — Riserve della #504 nello stato, «~17 s» come stima**: `FATTA`
- **Bot #503 V-1/V-2**: `DEFERITA — toccano bot.py: dopo il merge della #503`
- **Segno consumato da un altro filo, SIGINT, kill -9**: `SALTATA — limiti dichiarati`

---

## §2 GIT DIFF --STAT (sessione)

```
 .claude/agents/memoria_revisore.md |   2 ++
 clients/voice/ascolto.py           |   9 ++++++---
 clients/voice/browser_server.py    |  12 +++++++++---
 clients/voice/sessione_voce.py     | 111 +++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++--------------------------
 reports/diff_sessione.md           |  17 ++++++++---------
 reports/handoff.md                 | n/d
 reports/stato_progetto.md          |   7 ++++---
 reports/ultimo_report.md           |  26 ++++++++++++--------------
 tests/test_unit_voice_server.py    | 264 +++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++-------------------------------------
```

NB: la riga di `reports/handoff.md` porta `n/d` (il suo conteggio non è misurabile mentre si scrive) e la riga di totale è tolta (regola «n/d», decisione dell'operatore del 2026-10-24).

## §3 GIT LOG --ONELINE (sessione)

```
c83403bb fix(voce): SIGHUP, secondo segnale di serie, 401 a modo vecchio scaduto, segnale rimandato durante l'apertura
```

NB: il commit di fine-task che contiene questo file non compare in questo log, per costruzione.

## §4 VERDETTO DEL REVISORE (per commit motore)

Commit c83403bb (`clients/voice/`, `tests/test_unit_voice_server.py`): review #1025-S, verdetto integrale:

## VERDETTO: APPROVATO CON RISERVE

Review #1025-S. Ho esaminato il diff staged nel worktree wtsig2 (branch claude/voce-sigterm-basse sopra 1f654e1b): 5 file, +331/−72, sha256 del diff prima della mia riga di memoria 161a83de. Non ho trovato nulla che blocchi il commit.

**Cosa ho controllato nel diff**
- `clients/voice/sessione_voce.py:87` — `token()` usa `with _SegnaleRimandato(), self._lock:` (lo stesso schema è alle righe 145, 167 e 190). Rischio: che il segnale venga alzato mentre il lock è ancora preso. In un `with A, B` Python entra in A e poi in B, ed esce prima da B e poi da A. Quindi il lock si rilascia prima, e solo dopo `_SegnaleRimandato.__exit__` alza il KeyboardInterrupt. Anche un segnale che arriva tra l'acquire e il corpo trova `dentro > 0` e viene rimandato. Esito: ok.
- `clients/voice/sessione_voce.py:215` — `__exit__`. Rischio: che il segnale si perda. Se il segnale arriva tra `dentro -= 1` e il controllo, il gestore vede `dentro == 0` e alza subito, a lock già libero. Se arriva prima, `in_attesa` è vero e l'alza `__exit__` alla riga 221. In nessun caso il segnale va perso. I gestori Python girano solo nel thread principale e la sezione conta solo lì, quindi il segnale non viene mai rimandato né alzato in un altro thread. Il test di `tests/test_unit_voice_server.py:4058` lo copre. Esito: ok.
- `clients/voice/sessione_voce.py:245` — dopo il primo segnale `_esci` rimette SIG_DFL su tutti i segnali installati. Rischio: lasciare la sessione o dei file peggio di prima. Un secondo segnale ora chiude subito senza atexit, cioè la sessione resta viva fino alla scadenza. È lo stesso esito che prima dava il SIGKILL di launchd dopo 20 s, solo anticipato. I client voce non hanno file di stato che atexit debba sistemare. Esito: ok.
- `clients/voice/sessione_voce.py:154` — nuova condizione di `da_riprovare` («`_vecchio_fino` diverso da zero»). Rischio: che il lungo conti due volte per il blocco dell'IP, o che nascano giri. Il segno si accende solo azzerando `_vecchio_fino`; solo `token()` lo riaccende, e spegne il segno all'inizio. Quindi un secondo `da_riprovare("lungo")` è sempre False e non ci sono giri. La ripetizione passa da un'apertura. Con 404 e segno acceso dà il Bearer vuoto, che non conta. Con un 401 all'apertura arriva `_riprova_da` e poi `da_riprovare("")` resta False. Il conteggio per richiesta è quello già accettato per il modo «server vecchio» ancora valido; l'apertura che prima sarebbe toccata alla richiesta dopo ora parte nello stesso turno. Esito: ok.
- `clients/voice/ascolto.py:1894` e `clients/voice/browser_server.py:496` — il gestore ora si installa dentro il try. `clients/voice/browser_server.py:504` cattura l'OSError del print quando il Terminale è già chiuso. Rischio: una finestra scoperta. Prima del try nessuna sessione è aperta (`token()` la apre solo quando serve), e `rimetti_sigterm(None)` non fa nulla. `ThreadingHTTPServer` usa thread daemon, quindi non blocca `_shutdown` prima di atexit. Esito: ok.
- `tests/test_unit_voice_server.py:4110` (`_lettore`) e `tests/test_unit_voice_server.py:4164` (`_numero_nel_file`) — rischio: test instabili con processi veri. La coda ha un tetto vero e il pid file vuoto viene riletto. Ho rilanciato 3 volte gli 11 test sui segnali: sempre verdi, circa 3,9 s ciascuno. Esito: ok.
- `tests/test_unit_voice_server.py:3906` e `tests/test_unit_voice_server.py:4028` — questi test assumono che nel processo di pytest il SIGHUP abbia il gestore di serie, e nei finally lo rimettono a SIG_DFL invece che al valore di prima. Esito: riserva BASSA.

**Prove che ho fatto io**
- Suite intera `tests/test_unit_voice_server.py` + `tests/test_unit_voce_ascolto.py`: 749 passati, 0 falliti (5 min 49 s).
- Ho provato 5 mutanti miei.
  - Uccisi: senza il raise in `__exit__`, SIG_IGN al posto di SIG_DFL, sezione attiva in ogni thread, gestore che non rimanda mai.
  - Equivalente: senza `and not self._lungo_rifiutato` alla riga 154, la condizione resta già impedita da `_vecchio_fino` azzerato. Non è un buco nei test.
  - Nessun mutante residuo vero. Il file originale è ripristinato.

**Riserve**
- **R-1025S-1 (BASSA)**: i test di `tests/test_unit_voice_server.py:3906` assumono il SIGHUP di serie nel processo di pytest. Lanciati sotto nohup, il primo assert fallisce. Inoltre i finally (`_segnali_di_serie`) rimettono SIG_DFL invece del gestore di prima. Correzione: saltare il test se il SIGHUP è già ignorato e salvare/ripristinare il gestore originale.
- **R-1025S-2 (COSMETICA)**: `and not self._lungo_rifiutato` in `clients/voice/sessione_voce.py:154` è ridondante. Si può togliere o lasciare con un commento che dice che la barriera vera è `_vecchio_fino` azzerato.

Restano i limiti già dichiarati: il Ctrl-C vero (SIGINT) non viene rimandato, e un'apertura col lock preso fino a 10 s fa aspettare il segnale per quel tempo.

**Cosa non ho verificato**
- Il comportamento con launchd vero e con la chiusura reale della finestra del Terminale sul Mac: non si riproduce qui.
- La gara «segno consumato dalla token() di un altro filo»: dichiarata nel modulo, non riprovata.
- La suite del kernel: codice separato dal diff.

Solo indirizzi 127.0.0.1.

**Memoria**: ho aggiunto in coda a `/tmp/claude-0/-home-user-Gas/bbb95bff-21f7-5fb1-9612-e74ec6e464ca/scratchpad/wtsig2/.claude/agents/memoria_revisore.md` la riga `#1025-S — 2026-12-18 — APPROVATO CON RISERVE — …` e una lezione (il rimando del segnale va fuori dal lock; una condizione ridondante in una guardia anti-giro può non essere l'unica barriera). Il file è in stage e non committato, come chiesto. Non ho toccato `/home/user/Gas`.

## §5 DELTA TEST DEL MOTORE

- Nessuna modifica a `gas.py` né ai test del kernel; suite del kernel non rieseguita (il diff tocca solo i client voce e i loro test).
- `tests/test_unit_voice_server.py` + `tests/test_unit_voce_ascolto.py`: 749 passed, 0 FAIL (esecutore e revisore #1025-S).

## §6 STATO CI

Run sul branch al momento della scrittura (`gh api repos/Gasss23/Gas/actions/runs?branch=claude/voce-sigterm-basse`):

```
50241752571 verifica-bot c83403bb completed skipped
50241748560 CI c83403bb in_progress null
```

- c83403bb: run (se presente sopra) del primo push del ramo.
- Commit di fine-task: run non ancora disponibile alla scrittura dell'handoff.

## §7 RISERVE APERTE

- R-1025S-1 BASSA: i test sui segnali assumono il SIGHUP di serie nel processo di pytest e nei finally rimettono SIG_DFL invece del gestore di prima.
- R-1025S-2 COSMETICA: condizione ridondante in `da_riprovare`.
- Limiti dichiarati: segno consumato dalla token() di un altro filo, SIGINT non rimandato, kill -9, apertura col lock fino a 10 s che fa aspettare il segnale.
- Non verificato: launchd vero e chiusura reale della finestra del Terminale sul Mac.

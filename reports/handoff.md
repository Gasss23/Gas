# HANDOFF — Dossier di fine sessione

**Sessione:** 2026-12-18 — R8 fetta 4: i client del server voce usano i token di sessione

---

## §0 DECISIONI UMANE RICHIESTE

1. Merge della PR #499 (https://github.com/Gasss23/Gas/pull/499) secondo CLAUDE.md §10. Fetta di sicurezza (token): serve il secondo passaggio OK di M1.
2. Dopo il merge, sul Mac: aggiornare e riavviare PRIMA il server voce, POI l'ascolto e la pagina (R-1008S-3); `GAS_VOICE_SOLO_SESSIONE=1` solo dopo, resta spento di default.

---

## §1 SCOPE & ESITO FETTE

- **Fetta 1 — Modulo comune `SessioneVoce`**: `FATTA`
- **Fetta 2 — Ascolto del Mac col token di sessione**: `FATTA`
- **Fetta 3 — Proxy della pagina col token di sessione**: `FATTA`
- **Fetta 4 — R-1008S-1 (MEDIA): audio lungo dopo un riavvio, connessione chiusa invece di 401**: `FATTA` (sessione scartata, richiesta non ripetuta)
- **Fetta 5 — R-1008S-2: test e mutanti vivi**: `FATTA`
- **Fetta 6 — R-1008S-3: ordine di accensione**: `FATTA` (dichiarato nel piano)
- **`GAS_VOICE_SOLO_SESSIONE` acceso di default**: `SALTATA — vietato da M1`
- **Script in `scripts/voce/`**: `SALTATA — non serviva toccarli`

---

## §2 GIT DIFF --STAT (sessione)

```
 .claude/agents/memoria_revisore.md |   4 ++++
 clients/voice/ascolto.py           |  89 ++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++-------------------
 clients/voice/browser_server.py    |  64 ++++++++++++++++++++++++++++++++++++++++++++++++++++++-----
 clients/voice/sessione_voce.py     | 128 +++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++
 reports/diff_sessione.md           |  25 ++++++++++++-----------
 reports/handoff.md                 | n/d
 reports/lavoro_parallelo.md        |   4 ++++
 reports/proposta_voce_sicura.md    |   1 +
 reports/roadmap.md                 |   2 +-
 reports/stato_progetto.md          |   1 +
 reports/ultimo_report.md           |  35 +++++++++++++++-----------------
 tests/test_unit_voice_server.py    | 392 +++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++
```

NB: la riga di `reports/handoff.md` porta `n/d` (il suo conteggio non è misurabile mentre si scrive) e la riga di totale è tolta (regola «n/d», decisione dell'operatore del 2026-10-24).

## §3 GIT LOG --ONELINE (sessione)

```
01cd3827 feat(voce): R8 fetta 4, ascolto del Mac e proxy della pagina usano i token di sessione
9d3484ba chore(revisore): memoria review #1010 — APPROVATO CON RISERVE
5c17fb05 chore(revisore): memoria review #1008 — APPROVATO CON RISERVE
c39dfb58 chore(revisore): memoria review #1008 — APPROVATO CON RISERVE
```

NB: il commit di fine-task che contiene questo file non compare in questo log, per costruzione.

## §4 VERDETTO DEL REVISORE (per commit motore)

Commit 01cd3827 (`clients/voice/`, `tests/test_unit_voice_server.py`): review #1008-S sul primo diff, poi #1010-S sul delta che chiude R-1008S-1/2/3.

Review #1008-S:

## VERDETTO: APPROVATO CON RISERVE

Review #1008-S. Ho rivisto il diff staged su `claude/voce-client-sessione` sopra 1ec9cf8e: 8 file, +426/−26, sha256 del diff staged 4eefb3f6. Il worktree coincide con l'indice. Ho letto CLAUDE.md (sezioni 5, 8, 9), `reports/stato_progetto.md` (riga del ramo e riserve della #496) e la memoria del revisore.

**Elementi del diff esaminati**
- `clients/voice/sessione_voce.py:59`: `token()` prende il lock, rinnova con margine min(600 s, durata/2), con 404 passa al token lungo e con altri errori dà Bearer "" e riprova dopo 60 s. Rischi esaminati: token lungo che esce dal suo uso, raffiche di aperture, eccezioni. Esito **ok**:
  - le eccezioni di `apri` vengono intercettate e nel log finiscono solo codici e durata;
  - con il token lungo sbagliato si fa al massimo 1 apertura al minuto per client, e il Bearer vuoto non conta per il blocco dell'IP (`modules/voice/server.py:930`);
  - due 401 nello stesso momento (conferma e invio) aprono una sola sessione, perché `scartata` confronta col token corrente (`clients/voice/sessione_voce.py:97`).
- `clients/voice/sessione_voce.py:90`: il 404 manda al token lungo e la scelta resta fissa per tutta la vita del processo. Esito **riserva BASSA (R-1008S-3)**: se il client parte mentre gira ancora il server vecchio, resta sul token lungo fino al riavvio. Con `GAS_VOICE_SOLO_SESSIONE=1` avrebbe poi 401 senza recupero, perché il token lungo non è "di sessione" e non scatta il retry. Va scritto nel piano di accensione: riavviare i client dopo il server.
- `clients/voice/ascolto.py:1165`: `apri_sessione` usa `_OPENER`, senza proxy né redirect (`clients/voice/ascolto.py:1085`), quindi il token lungo resta sull'host di `GAS_VOICE_URL`. Esito **ok** nel codice, ma nessun test lo protegge: il mutante con `urlopen` sopravvive.
- `clients/voice/ascolto.py:1212`: ciclo di 2 tentativi su `/voice`, con retry solo su HTTPError 401 col token di sessione. Due turni non possono partire: il server manda 401 solo da `_autorizza`, prima di leggere il corpo e prima del turno (`modules/voice/server.py:1052`). Esito **riserva MEDIA (R-1008S-1), provata**:
  - il server rifiuta prima di leggere il corpo e chiude la connessione (HTTP/1.0);
  - con un WAV grande il client riceve un RST, cioè ConnectionReset/URLError, invece del 401;
  - su Linux: corpo da 700 KB e da 1 MB → «server voce non raggiungibile», nessuna `scartata`, nessuna riapertura (2 esecuzioni su 2); fino a 500 KB il 401 arriva e il retry funziona. A 16 kHz mono int16 vuol dire circa 16-22 s di audio (il massimo è 30 s). Sul Mac la soglia non è misurata e con buffer più piccoli può essere più bassa;
  - conseguenze dopo un riavvio del solo server voce: la sessione morta resta finché una richiesta corta non la sistema (la conferma è in cache e non aiuta); ogni richiesta lunga conta come `token_non_valido` per il blocco dell'IP (10 in 10 minuti → 127.0.0.1 bloccato 15 minuti, sessioni comprese); l'errore detto all'utente è sbagliato;
  - due correzioni possibili, a scelta dell'agente: (a) lato client, con ConnectionReset/BrokenPipe e un token di sessione chiamare `scartata(usato)` senza ripetere la richiesta; (b) lato server, svuotare il corpo (entro `_MAX_CORPO_BYTE`) prima del 401 su `/voice`.
  - Lo stesso schema c'è nel proxy (`clients/voice/browser_server.py:218`): lì `conn.request` dà OSError e quindi 502, senza `scartata`. Non l'ho misurato.
- `clients/voice/browser_server.py:218`: il token si prende prima di `connect`, così si evita l'auto-blocco col server voce a un thread. Esito **ok**. Thread-safety: il lock resta tenuto durante l'apertura (fino a 10 s) e un rinnovo mentre un altro turno occupa il server aspetta il timeout. Il token valido però resta in uso, perché `_riprova_da` restituisce `_tok` se è ancora valido. È lento ma non si blocca. Quando il server la serve più tardi, resta solo una sessione orfana, che il tetto di 32 assorbe.
- `clients/voice/browser_server.py:336`: `_inoltra_semplice` riprova una volta su 401, ed è sicuro anche per `/voci/aggiungi` perché il 401 viene prima di ogni effetto. Esito **ok**, ma il ramo non è testato (mutante vivo).
- `tests/test_unit_voice_server.py:3003` e seguenti: 17 test, tutti passano. Il test dell'ascolto «dopo un riavvio» chiama `_da_riprovare` a mano invece di `invia_al_server`. Esito **riserva BASSA (R-1008S-2)**: 15 mutanti, 8 uccisi e 7 vivi:
  - «niente retry su /voice» nell'ascolto;
  - «un solo tentativo» nell'ascolto;
  - retry ricorsivo senza tetto in `scarica_conferma`;
  - retry ricorsivo senza tetto in `_proxy_voice`;
  - niente retry in `_inoltra_semplice`;
  - opener con redirect in `apri_sessione`;
  - `scartata` che non azzera `_riprova_da`.

  Il tetto di UN retry è giusto nel codice, ma nessun test lo blocca: senza tetto, un 401 persistente farebbe un ciclo con una apertura per giro. Serve un test di `invia_al_server` con un corpo vero (anche sopra i 500 KB, insieme alla correzione di R-1008S-1) e uno con un server che dà sempre 401.

**Gli altri punti che mi avevi chiesto**
- (1) Il token lungo resta sull'host configurato e non finisce nei log: ok.
- (5) Un'apertura fallita non rompe mai l'ascolto H24 (§9: `token()` e le due `apri` intercettano tutto): ok.
- (6) Le stringhe sono ancora accettate (`_bearer` con isinstance) e i chiamanti esistenti non cambiano: ok.
- Suite `tests/test_unit_voice_server.py` e `tests/test_unit_voce_ascolto.py`: **696 passati, 0 falliti** (eseguite da me).

**Rischi esclusi (non verificati)**
- Soglia del RST sul Mac (macOS, buffer di loopback diversi): non riproducibile qui.
- Comportamento reale di launchd al riavvio del solo server.
- I file sotto `reports/` del diff: sono solo documenti, non li ho rivisti nel merito.
- Il secondo passaggio di sicurezza resta dovuto: è una fetta di sicurezza.

---

Memoria: ho aggiunto la riga #1008-S e una lezione (provare il retry su 401 con un corpo grande contro il server vero) in `/home/user/Gas/.claude/agents/memoria_revisore.md`. L'ho committata da sola con `scripts/commit_memoria_revisore.sh`, commit c39dfb58 e 5c17fb05 (il secondo corregge solo il testo della riga). Lo script ha messo i commit sul ramo corrente, ma l'indice staged è intatto (8 file, sha256 4eefb3f6). Nota: le righe #1005-S e #1007-S che citi non sono in questo file; ho usato #1008-S come mi hai chiesto.

Con la MEDIA aperta e una fetta di sicurezza, il merge chiede il «mergia» dell'operatore, a meno che R-1008S-1 non venga chiusa prima con una nuova review. Lo script dei mutanti è in `/tmp/claude-0/-home-user-Gas/bbb95bff-21f7-5fb1-9612-e74ec6e464ca/scratchpad/mut.sh`, la prova del RST in `/tmp/claude-0/-home-user-Gas/bbb95bff-21f7-5fb1-9612-e74ec6e464ca/scratchpad/prova_rst.py`.

Review #1010-S (delta):

## VERDETTO: APPROVATO CON RISERVE

Review #1010-S. È un delta su #1008-S e riguarda il diff staged di `claude/voce-client-sessione`: 8 file, +655/−26, sha256 del diff `7cc02af9`.

**Cosa ho guardato nel diff**
- `clients/voice/sessione_voce.py:97` — `interrotta` scarta la sessione solo se valgono due condizioni insieme: c'è la prova di una connessione chiusa (`connessione_interrotta`, a `clients/voice/sessione_voce.py:116`) e il token usato è quello di sessione, non il lungo. La richiesta non viene ripetuta. Il rischio era che scartasse la sessione anche su un timeout o su un errore senza prova. Il test a `tests/test_unit_voice_server.py` verifica `TimeoutError` → no e token lungo → no. Ho fatto un mutante (accetta qualsiasi `OSError`) e il test l'ha ucciso. Esito: ok. `ConnectionRefusedError` non è nella tupla, quindi con il server spento la sessione non si scarta.
- `clients/voice/ascolto.py:1228` — `interrotta` sta solo nel ramo `except Exception` dell'apertura; la lettura della risposta è fuori da quel try. Il rischio era un turno doppio. Esito: ok, nessun retry dopo un reset. Il retry su 401 vale solo per `tentativo == 0` (`clients/voice/ascolto.py:1212`).
- `clients/voice/browser_server.py:268` — `interrotta` nel ramo `OSError` del proxy. Il rischio era un timeout scambiato per un reset. `except TimeoutError` (`clients/voice/browser_server.py:256`) viene prima, quindi un timeout non arriva mai lì. Esito: ok.
- Riserva R-1010S-1 (BASSA) su `clients/voice/browser_server.py:268` e `clients/voice/ascolto.py:1228`. Un `RemoteDisconnected` (che è sottoclasse di `ConnectionResetError`) o un reset durante la lettura della risposta del proxy, dopo che il turno è partito (per esempio un crash del server voce), scarta comunque una sessione valida. Non fa danni: la sessione si riapre alla richiesta dopo e il server ne tiene al massimo 32, scartando quella più vecchia (`modules/voice/server.py:676`). Basta una riga nel docstring o nelle riserve di `stato_progetto.md`.
- `tests/test_unit_voice_server.py` — test da 4 MB (ascolto e proxy). Ho controllato se possono fallire a caso. Sia con reset sia con 401 più retry si finisce con 2 aperture e un token nuovo. 4 MB è sotto il tetto di 10 MB del server (`modules/voice/server.py:120`), quindi il retry con una sessione valida non incappa in un 413 che darebbe una terza apertura. Ho lanciato 15 volte i 7 test interessati: 15/15 verdi.

**Altri controlli**
- Suite completa `test_unit_voice_server` + `test_unit_voce_ascolto`: 704 passati, 0 falliti.
- Indirizzi: 25 occorrenze nel diff, tutte `127.0.0.1`; nessun IP fuori dal loopback.
- Nessuno slicing della storia e nessuna simulazione di output dei tool.
- R-1008S-3 è scritta nel piano di accensione di `reports/proposta_voce_sicura.md` (riga 46).

**R-1008S-1 e R-1008S-2 sono chiuse.**

**Cosa non ho verificato**
- Su macOS non ho misurato la soglia oltre cui il client vede un reset invece del 401 (in dev non si riproduce). Il codice gestisce comunque tutti e due i casi.
- Non ho rifatto i tuoi 9 mutanti: ne ho eseguito uno mio, ucciso.

**Stato del repo**
- Worktree uguale all'indice: il mutante è stato ripristinato con `git checkout`, `git diff` è vuoto.
- La riga #1010-S e una lezione sono in `/home/user/Gas/.claude/agents/memoria_revisore.md`, committate da `scripts/commit_memoria_revisore.sh` (commit `9d3484ba`). HEAD adesso è `9d3484ba` (prima `1ec9cf8e`); l'indice non è cambiato.

## §5 DELTA TEST DEL MOTORE

- Nessuna modifica a `gas.py` né ai test del kernel; la suite del kernel non è stata rieseguita (il diff tocca solo i client voce e i loro test).
- `tests/test_unit_voice_server.py` + `tests/test_unit_voce_ascolto.py`: 704 passed sul diff finale (679 su main), 0 FAIL (eseguite dal revisore #1010-S; i test della fetta 25/25 anche da me, più 3 ripetizioni dei test da 4 MB).

## §6 STATO CI

Run sul branch al momento della scrittura (`gh api repos/Gasss23/Gas/actions/runs?branch=claude/voce-client-sessione`):

```
50200946697 verifica-bot 01cd3827 completed skipped
50200942189 CI 01cd3827 in_progress null
```

- c39dfb58, 5c17fb05, 9d3484ba, 01cd3827: pushati insieme; nessuna run propria sui commit intermedi (una run per push, testa solo la testa).
- Commit di fine-task: run non ancora disponibile alla scrittura dell'handoff.

## §7 RISERVE APERTE

- R-1010S-1 BASSA: un reset durante la lettura della risposta (turno già partito, per esempio crash del server voce) scarta comunque una sessione valida; innocuo, si riapre alla richiesta dopo.
- R-1008S-3 BASSA (dichiarata): un client avviato col server vecchio resta sul token lungo fino al suo riavvio; con `GAS_VOICE_SOLO_SESSIONE=1` avrebbe 401 senza recupero. Rimedio: ordine di accensione.
- Non misurato: soglia del reset sul Mac.

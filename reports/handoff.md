# HANDOFF — Dossier di fine sessione

**Sessione:** 2026-12-18 — SIGTERM nei client voce e riserve basse del bot #501

---

## §0 DECISIONI UMANE RICHIESTE

1. Merge della PR #504 (https://github.com/Gasss23/Gas/pull/504) secondo CLAUDE.md §10. Tocca i token di sessione: serve il secondo passaggio OK di M1.
2. Dopo il merge, sul Mac: `git pull` in `~/Gas`, riavvio dell'ascolto e della pagina «prova voci» se è aperta.

---

## §1 SCOPE & ESITO FETTE

- **Fetta 1 — SIGTERM nei client voce (sessione chiusa anche con launchd)**: `FATTA`
- **Fetta 2 — Bot #501 V-1: test della ripetizione di `_proxy_voice`**: `FATTA`
- **Fetta 3 — Bot #501 V-2, R-1014S-1, cosmetica di M1: segno «lungo rifiutato»**: `FATTA`
- **Bot #503 V-1/V-2 (offset all'uscita, log senza tetto)**: `DEFERITA — toccano bot.py, in modifica nella #503: PR dopo il suo merge`

---

## §2 GIT DIFF --STAT (sessione)

```
 .claude/agents/memoria_revisore.md |   2 ++
 clients/voice/ascolto.py           |  69 +++++++++++++++++++++++++++++++++++++--------------------------------
 clients/voice/browser_server.py    |  14 ++++++++------
 clients/voice/sessione_voce.py     |  59 +++++++++++++++++++++++++++++++++++++++++++++++++++--------
 reports/diff_sessione.md           |  16 +++++++++-------
 reports/handoff.md                 | n/d
 reports/lavoro_parallelo.md        |   1 +
 reports/stato_progetto.md          |   3 ++-
 reports/ultimo_report.md           |  27 ++++++++++-----------------
 tests/test_unit_voice_server.py    | 320 ++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++
```

NB: la riga di `reports/handoff.md` porta `n/d` (il suo conteggio non è misurabile mentre si scrive) e la riga di totale è tolta (regola «n/d», decisione dell'operatore del 2026-10-24).

## §3 GIT LOG --ONELINE (sessione)

```
b491a5bc fix(voce): SIGTERM nei client voce chiude la sessione, riserve basse del bot #501
```

NB: il commit di fine-task che contiene questo file non compare in questo log, per costruzione.

## §4 VERDETTO DEL REVISORE (per commit motore)

Commit b491a5bc (`clients/voice/`, `tests/test_unit_voice_server.py`): review #1022-S, verdetto integrale:

## VERDETTO: APPROVATO CON RISERVE

Review #1022-S. Fatta nel worktree /tmp/claude-0/-home-user-Gas/bbb95bff-21f7-5fb1-9612-e74ec6e464ca/scratchpad/wtsig (branch claude/voce-sigterm-client, partito da 90134ecf). Ho letto il diff staged di 6 file (+419/−47); lo sha256 del diff prima della riga in memoria inizia con 8f19438b. Letture obbligatorie fatte: CLAUDE.md §5, le sezioni voce di stato_progetto.md, la coda della memoria.

**Elementi del diff esaminati**
- clients/voice/sessione_voce.py:199 — `_esci` mette SIGTERM a SIG_IGN e alza KeyboardInterrupt. Rischio: un secondo SIGTERM che interrompe l'uscita o atexit. Esito: ok. Il gestore si installa solo nel thread principale e solo sopra SIG_DFL (clients/voice/sessione_voce.py:188). Se l'installazione fallisce, scrive un warning e il client si comporta come prima (§9).
- clients/voice/sessione_voce.py:215 — `rimetti_sigterm` rimette il gestore di prima solo se c'è ancora `_esci`. Rischio: rimettere SIG_DFL durante atexit dopo il primo SIGTERM. Esito: ok (il mutante «if True» viene ucciso).
- clients/voice/ascolto.py:1890 — gestore installato dopo `atexit.register`; `except KeyboardInterrupt` esterno a clients/voice/ascolto.py:1920, `finally rimetti_sigterm` a clients/voice/ascolto.py:1923. Rischio: KeyboardInterrupt ingoiato o ascolto lasciato rotto. Esito: ok.
  - L'`except Exception` del giro non lo prende.
  - L'unico `except BaseException` (clients/voice/ascolto.py:1286, RiproduzioneAfplay) pulisce e rilancia.
  - `mic.chiudi()` resta nel finally (clients/voice/ascolto.py:1917).
  - Il filo della conferma è daemon (clients/voice/ascolto.py:1370), quindi non blocca `threading._shutdown` prima di atexit.
  - Il lock di SessioneVoce si libera col `with`; l'except Exception di `token()` non intercetta KeyboardInterrupt.
  - Il test end-to-end dimostra che afplay viene fermato.
- clients/voice/browser_server.py:492 — gestore installato prima delle print e di `serve_forever`, tutto dentro il try; restore a clients/voice/browser_server.py:502. Rischio: un SIGTERM tra la print e `serve_forever` non viene preso. Esito: ok. I fili delle richieste non c'entrano, perché il segnale arriva solo al thread principale.
- clients/voice/sessione_voce.py:89 — il segno si spegne in testa a ogni `token()`. Conta solo nel ramo 404 (clients/voice/sessione_voce.py:122). Il lungo si riprova solo se il modo «server vecchio» è ancora valido (clients/voice/sessione_voce.py:147). Rischio: il token lungo contato due volte per il blocco dell'IP. Esito: ok, nessun ramo nuovo lo manda due volte.
  - Dopo `da_riprovare` il modo vecchio è azzerato, quindi la ripetizione apre (404 → "") e non rimanda il lungo.
  - Il modo vecchio scaduto non ripete più.
  - Resta solo la gara col filo della conferma, dichiarata nel docstring (righe 21-24 dello stesso file).
  - R-1014S-1, bot #501 V-2 e la cosmetica del 429 sono chiusi.
- tests/test_unit_voice_server.py:4048 (e il test dell'ascolto prima): end-to-end in processo figlio con SIGTERM vero, server su 127.0.0.1, `proc.kill()` nel finally, afplay finto con `exec sleep 30`. Rischio: test instabili o processi lasciati in giro. Esito: riserva BASSA (sotto). A fine suite non restava nessun «sleep 30».

**Riserve (tutte BASSE)**
- R-1022S-1: `_aspetta_riga` (tests/test_unit_voice_server.py:3971) usa `readline` bloccante. Se il figlio si pianta senza scrivere, il tetto di 20 s non scatta e il test resta appeso invece di andare rosso.
- R-1022S-2: piccole gare nei test.
  - Il pid_file viene letto appena esiste (tests/test_unit_voice_server.py:4012). Può essere ancora vuoto: `int('')` dà ValueError, gara rarissima.
  - La porta della pagina viene presa con bind-e-rilascia.
  - Se il test fallisce prima del SIGTERM, l'afplay finto resta orfano fino a 30 s.

**Verifiche fatte**
- voice_server + voce_ascolto: 741 passed.
- 7 mutanti miei, tutti uccisi:
  - SIG_IGN tolto;
  - restore incondizionato;
  - `da_riprovare` col vecchio controllo `self._vecchio_fino`;
  - segno non spento in testa a `token()`;
  - gestore non installato in ascolto;
  - gestore non installato nella pagina;
  - controllo su SIG_DFL tolto.
- Nessun mutante resta vivo. I file sono stati rimessi come prima: nessuna modifica unstaged.
- I chiamanti dei main (test voce_ascolto) restano verdi.
- Nessun IP diverso da 127.0.0.1. Nessun antipattern del Wall of Shame: niente slicing della cronologia, niente tool simulati.

**Rischio escluso**
Non ho provato il comportamento con launchd vero sul Mac (ExitTimeOut di 20 s, SIGTERM anche al gruppo di processi). Non è riproducibile qui. Non ho misurato il caso peggiore dichiarato di circa 17 s (lock di un'apertura fino a 10 s, più la chiusura): i test end-to-end restano sotto i 10 s solo senza un'apertura in corso.

**Memoria**
Ho aggiunto la riga #1022-S e una lezione in /tmp/claude-0/-home-user-Gas/bbb95bff-21f7-5fb1-9612-e74ec6e464ca/scratchpad/wtsig/.claude/agents/memoria_revisore.md. È in stage, nessun commit, come chiesto: per questo non ho lanciato `scripts/commit_memoria_revisore.sh`. Lo stage ora contiene anche questo file, quindi lo SHA del diff staged è cambiato: `segna_review_ok.sh` va lanciato dopo.

## §5 DELTA TEST DEL MOTORE

- Nessuna modifica a `gas.py` né ai test del kernel; suite del kernel non rieseguita (il diff tocca solo i client voce e i loro test).
- `tests/test_unit_voice_server.py` + `tests/test_unit_voce_ascolto.py`: 741 passed, 0 FAIL (esecutore e revisore #1022-S).

## §6 STATO CI

Run sul branch al momento della scrittura (`gh api repos/Gasss23/Gas/actions/runs?branch=claude/voce-sigterm-client`):

```
50231576509 verifica-bot b491a5bc completed skipped
50231570266 CI b491a5bc in_progress null
```

- b491a5bc: run (se presente sopra) del primo push del ramo.
- Commit di fine-task: run non ancora disponibile alla scrittura dell'handoff.

## §7 RISERVE APERTE

- R-1022S-1 BASSA: `_aspetta_riga` nei test end-to-end usa una lettura bloccante: un figlio piantato fa restare appeso il test.
- R-1022S-2 BASSA: piccole gare nei test (file del pid vuoto, porta presa e rilasciata, afplay finto orfano fino a 30 s).
- Limite dichiarato: con un altro filo che chiama `token()` per primo, la ripetizione col lungo conta un tentativo in più; il `kill -9` non chiude la sessione.
- Non verificato: launchd vero sul Mac e il tempo reale di chiusura.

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

BASE = d15a871c (merge-base con main dopo il merge della #505 nel ramo).

```
 .claude/agents/memoria_revisore.md |   4 ++++
 clients/voice/ascolto.py           |  69 +++++++++++++++++++++++++++++++++++++--------------------------------
 clients/voice/browser_server.py    |  14 ++++++++------
 clients/voice/sessione_voce.py     |  59 +++++++++++++++++++++++++++++++++++++++++++++++++++--------
 reports/diff_sessione.md           |  22 ++++++++++++----------
 reports/handoff.md                 | n/d
 reports/lavoro_parallelo.md        |   1 +
 reports/stato_progetto.md          |   7 ++++---
 reports/ultimo_report.md           |  28 ++++++++++++++--------------
 tests/test_unit_voice_server.py    | 320 ++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++
```

NB: la riga di `reports/handoff.md` porta `n/d` (il suo conteggio non è misurabile mentre si scrive) e la riga di totale è tolta (regola «n/d», decisione dell'operatore del 2026-10-24).

## §3 GIT LOG --ONELINE (sessione)

```
a48b4e5a Merge origin/main (#505) in claude/voce-sigterm-client
e717655b docs(fine-task): handoff della #504 dopo il merge di main (#494)
0c5f4cb7 Merge origin/main (#494) in claude/voce-sigterm-client
818e1682 docs(fine-task): report della fetta SIGTERM nei client voce, PR #504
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

Commit 0c5f4cb7 (merge di origin/main 255c177e, la #494; `tests/test_unit_voice_server.py` toccato da entrambi i lati): review #1023-S-merge, verdetto integrale:

## VERDETTO: APPROVATO CON RISERVE

Review #1023-S-merge. È il merge in corso di origin/main 255c177e (#494) in claude/voce-sigterm-client (PR #504, HEAD 818e1682, base 90134ecf). Ho lavorato solo nel worktree /tmp/claude-0/-home-user-Gas/bbb95bff-21f7-5fb1-9612-e74ec6e464ca/scratchpad/wtsig. Controllato con ls-remote: main è ancora a 255c177e.

Elementi del diff esaminati:
- `clients/voice/sessione_voce.py:188` — `sigterm_come_ctrl_c`. Trasforma il SIGTERM in un KeyboardInterrupt, solo nel thread principale e solo se c'è il gestore di serie (SIG_DFL); dopo il primo segnale imposta SIG_IGN. In caso di errore registra un warning e prosegue (fail-safe §9). Rischio esaminato: che il merge abbia alterato il client. Il file staged è identico a HEAD, come gli altri due file di clients/voice/. Esito: ok.
- `tests/test_unit_voice_server.py:3877` — `test_sigterm_come_ctrl_c_diventa_keyboardinterrupt_e_poi_ignora`, uno dei test del ramo, insieme a `tests/test_unit_voice_server.py:3836` (il test R-1014S-1 con parametrize). Rischio esaminato: un'unione automatica sbagliata di git su un file toccato da entrambi i lati.
  - Rispetto a origin/main, le righe +/- del file sono identiche riga per riga a quelle del ramo (90134ecf..HEAD): 10 funzioni `def`, 17 test contando il parametrize.
  - Rispetto a HEAD, sono identiche a quelle della #494 (90134ecf..origin/main): solo `run_turn(..., **kw)` e `mittente_operatore: True`.
  - Nessun test nuovo del ramo finge `run_turn` senza `**kw`, quindi nessuno diventa vacuo.
  - Esito: ok.
- `reports/stato_progetto.md:85` — riga del ramo «PR #504» presente, con R-1022S-1/2. La riga #499+#501 ha in coda «il ramo chiude». Le righe #502, #497 e #490/#491/#494 sono quelle di main. Esito: ok, salvo la riserva qui sotto.

Gli altri file:
- handoff, ultimo_report e diff_sessione sono uguali a HEAD (regola 3).
- Tutti gli altri file di main sono uguali a origin/main: verificato file per file con `git diff --cached --quiet`.
- La memoria è quella di main più le 2 righe del ramo (#1022-S e la sua lezione).
- Negli IP aggiunti c'è solo 127.0.0.1.

Test:
- `tests/test_unit_voice_server.py`: 323 passati, 0 falliti (5 min 09 s).
- `test_unit_telegram_voce`, `voice_stt`, `voice_tts` e `voce_ascolto` (i test della #494 che toccano la voce, più l'ascolto): 826 passati, 0 falliti.

Riserve:
- **R-1023SM-1, BASSA (già presente su main):** la parte «PR aperte» dello stato (righe 82-84, testo di main) dice ancora «aperte #494, #491, #490» e «La #494 è riallineata», anche dopo il merge della #494 (255c177e). La #504 manca dall'elenco controllato via API. Da riallineare nel report.

Rischi esclusi:
- `test_unit_kernel.py`, `test_unit_sottofondo.py` e `test_unit_notte.py` non li ho rieseguiti. Quei file e il codice che provano (gas.py, sottofondo, gate) sono uguali a origin/main e il ramo non li tocca.
- Il comportamento con launchd vero sul Mac non è verificato: in questo ambiente non si può riprodurre.

Memoria: la riga #1023-S-merge è in coda a /tmp/claude-0/-home-user-Gas/bbb95bff-21f7-5fb1-9612-e74ec6e464ca/scratchpad/wtsig/.claude/agents/memoria_revisore.md, già in stage. Non ho fatto commit (merge in corso): lo fa il chiamante.

Commit a48b4e5a (merge di origin/main d15a871c, la #505): review #1024-S-merge, verdetto integrale:

## VERDETTO: APPROVATO CON RISERVE

Review #1024-S-merge: merge in corso di origin/main d15a871c (la #505) nel ramo claude/voce-sigterm-client (PR #504, HEAD e717655b). Ho lavorato solo nel worktree /tmp/claude-0/-home-user-Gas/bbb95bff-21f7-5fb1-9612-e74ec6e464ca/scratchpad/wtsig.

Elementi esaminati:
- `clients/voice/sessione_voce.py:188`: `sigterm_come_ctrl_c`, la parte SIGTERM del ramo. Rischio controllato: che il merge l'abbia toccata o persa. Il file staged è uguale a HEAD, come anche `clients/voice/ascolto.py` e `clients/voice/browser_server.py`. Esito: ok.
- `tests/test_unit_voice_server.py:3771`: `test_r501v1_errore_nella_ripetizione_di_proxy_voice_non_torna_nel_try`, il test del ramo per il punto V-1 del bot sulla #501. Rischio controllato: che la risoluzione del conflitto lo perda o lo mescoli col codice di main. Il file staged è uguale a HEAD (lo è anche `tests/test_unit_voice_server.py:3877`, il test del SIGTERM). Esito: ok.
- `gas.py`, `modules/telegram/bot.py`, `tests/test_unit_kernel.py` e `reports/bacheca.md` staged sono uguali a origin/main. Esito: ok.
- Nessun file di codice è stato toccato da entrambi i lati: in comune ci sono solo la memoria del revisore e quattro file di reports/ (handoff, ultimo_report, diff_sessione, stato_progetto). Esito: ok.
- `reports/stato_progetto.md:83`: delle 8 righe che main aggiunge allo stato ne mancano solo 2, ed è voluto. La frase «PR aperte» è riscritta e finisce con «poi mergiata #505 (d15a871c)»; la riga «Ramo finestra-non-operatore, PR da aprire» è tolta perché la #505 è mergiata. Le righe #503 e PR #504 sono tenute (`reports/stato_progetto.md:84`, `reports/stato_progetto.md:85`). Esito: ok.
- Memoria: è quella di main più le righe del ramo (#1022-S con la sua lezione, #1023-S-merge). Esito: ok.

Test:
- `python tests/test_unit_kernel.py` lanciato come script: 1419 PASS, 0 FAIL.
- `tests/test_unit_telegram_voce.py`: 187 passed.

Riserva:
- R-1024SM-1, COSMETICA: la frase a `reports/stato_progetto.md:83` ripete «#502 (90134ecf)», già presente nell'elenco della stessa frase. Inoltre la #505 non ha una voce in «Su main» né righe di riserve proprie nello stato. Sul punto «righe di riserve della #505 di main tenute»: nello stato di main non ci sono righe di riserve della #505, quindi non c'era niente da tenere. La R-1017-1 BASSA (la riserva aperta della #505) manca già nello stato di main: il problema viene da main, non da questo merge.

Cosa non ho verificato: i test di voice_server/voce_ascolto non li ho rieseguiti. Quei file sono byte-identici a HEAD, già revisionato nelle #1022-S e #1023-S-merge, e il codice di main non li tocca. Non ho controllato via API lo stato reale delle PR: mi sono fidato del testo della frase. Nessun IP fuori da 127.0.0.1.

Ho aggiunto la riga #1024-S-merge in `/tmp/claude-0/-home-user-Gas/bbb95bff-21f7-5fb1-9612-e74ec6e464ca/scratchpad/wtsig/.claude/agents/memoria_revisore.md` e l'ho messa in stage. Nessun commit, perché il merge è in corso; nessuna lezione nuova.

## §5 DELTA TEST DEL MOTORE

- Nessuna modifica a `gas.py` né ai test del kernel; suite del kernel non rieseguita (il diff tocca solo i client voce e i loro test).
- `tests/test_unit_voice_server.py` + `tests/test_unit_voce_ascolto.py`: 741 passed, 0 FAIL (esecutore e revisore #1022-S; rifatto da me dopo il merge della #494: 741 passed).
- Dopo il merge della #494: Telegram voce, stt, tts, ascolto 826 passed (revisore #1023-S-merge).

## §6 STATO CI

Run sul branch al momento della scrittura (`gh api repos/Gasss23/Gas/actions/runs?branch=claude/voce-sigterm-client`):

```
50233723636 verifica-bot e717655b completed success
50233721416 CI e717655b completed success
50231643270 verifica-bot 818e1682 completed success
```

- e717655b (fine-task precedente): unit-suite, handoff-check e verifica-bot success.
- a48b4e5a (merge della #505) e commit di fine-task: run non ancora disponibili alla scrittura dell'handoff.

## §7 RISERVE APERTE

- Su 818e1682 (tutte BASSE/COSMETICHE, per la PR dopo): bot V-1 (la pagina non gira sotto launchd: chiudere il Terminale manda un SIGHUP che salta atexit), verifica esterna V-1 e secondo passaggio di M1 (dopo il primo SIGTERM gli altri sono ignorati: se l'uscita si pianta serve SIGKILL; SIG_IGN ereditato dai processi lanciati dopo), M1 (il segno si consuma se token() la chiama un altro thread; piccola finestra prima del gestore in ascolto.py), verifica esterna V-3 (tempo dei test).
- Su e717655b, bot (BASSE, per la PR dopo): le riserve di 818e1682 stanno nel §7 e non nello stato; un 401 al lungo a modo vecchio appena scaduto non si ripete (turno perso, finestra di millisecondi); COSMETICA, «~17 s» è una stima non misurata. R-1024SM-1 COSMETICA (frase dello stato ripetuta).
- R-1023SM-1 chiusa qui (elenco delle PR aperte ricontrollato via API).

- R-1022S-1 BASSA: `_aspetta_riga` nei test end-to-end usa una lettura bloccante: un figlio piantato fa restare appeso il test.
- R-1022S-2 BASSA: piccole gare nei test (file del pid vuoto, porta presa e rilasciata, afplay finto orfano fino a 30 s).
- Limite dichiarato: con un altro filo che chiama `token()` per primo, la ripetizione col lungo conta un tentativo in più; il `kill -9` non chiude la sessione.
- Non verificato: launchd vero sul Mac e il tempo reale di chiusura.

# HANDOFF — Dossier di fine sessione

**Sessione:** 2026-12-06 — Coda notte voce 9: test del bot #281 (V-1) e fonte dell'esito della firma (V-2)

Sotto-chat di M1 (il turno di notte automatico è fermo da fine ottobre). Ramo `claude/coda-notte-voce9` da origin/main `078a32af`. Fetta di sicurezza (firme): nessun cambio di regola, solo test e una lettura del DB in meno.

## §0 DECISIONI UMANE RICHIESTE

1. Merge della PR #440 (https://github.com/Gasss23/Gas/pull/440), a cura di M1. Il check `verifica-bot` oggi finisce in `startup_failure` su tutte le PR (problema dell'account, in mano a M1): la PR aspetta il bot.
2. Fetta di sicurezza (firme): secondo passaggio indipendente nella chat claude.ai col link della PR (fine-task §4quater).

## §1 SCOPE & ESITO FETTE

- **Fetta 1 — V-1 bot #281, test mancanti**: `FATTA`. T78ai (rifiuto dell'operatore), T78aj (firma non riconosciuta, via click del bridge), T78ak (hash non integro), T78al (memoria degradata, tabella dei segni illeggibile, memoria senza il metodo).
- **Fetta 2 — V-2 bot #281, DB letto più volte**: `FATTA`. `_fonte_esito_firma` restituisce la fonte; `recupera_esito_firma` non rilegge il segno (clear 2 → 1 lettura; riscrittura 3 → 2, la seconda è il controllo anti-doppione di `_storia_esito_firma`). T78am.
- **Fetta 3 — coda notte e stato**: `FATTA`. Voce 9 tolta da «Da fare» di `reports/coda_notte.md`, «Fatte» aggiornata con la PR #440; `reports/stato_progetto.md` aggiornato.
- **Nota cosmetica del revisore** (commento in `recupera_esito_firma`): `SALTATA — non è una riserva; cambiarla avrebbe richiesto un nuovo giro di review per un commento`.

## §2 GIT DIFF --STAT (sessione)

```
 .claude/agents/memoria_revisore.md |   2 ++
 gas.py                             |  49 +++++++++++++++++++++++++++++++++----------------
 reports/coda_notte.md              |   3 +--
 reports/diff_sessione.md           |  18 ++++++++++--------
 reports/handoff.md                 | n/d
 reports/stato_progetto.md          |   3 ++-
 reports/ultimo_report.md           |  26 +++++++++++++-------------
 tests/test_unit_kernel.py          | 170 ++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++
```

NB: regola «n/d» — il conteggio di `reports/handoff.md` non è misurabile mentre lo si scrive; riga di totale tolta.

## §3 GIT LOG --ONELINE (sessione)

```
45ce3ff2 feat(firme): coda notte voce 9 — test del bot #281 V-1 e fonte dell'esito (V-2)
74b60b54 chore(revisore): memoria review #921 — APPROVATO
```

NB: il commit di fine-task che contiene questo file non compare in questo log, per costruzione.

## §4 VERDETTO DEL REVISORE (per commit motore)

Verdetto integrale della review #921-CN sul commit `45ce3ff2` (diff staged sha256 06a16662…, marcatore aca52d5a…):

## VERDETTO: APPROVATO

Review #921-CN (sotto-chat di M1, voce 9 della coda notte). Ho guardato il diff STAGED su `claude/coda-notte-voce9`, base origin/main 078a32a: 2 file, +203/−16, sha256 del diff 06a16662. Dopo la scrittura e il commit della memoria l'indice è ancora identico (stesso sha).

Letture obbligatorie fatte: CLAUDE.md sez. 5, `reports/stato_progetto.md` e `reports/coda_notte.md` (voce 9, residuo V-1/V-2 bot #281, solo le parti che servono), la memoria del revisore (lezioni generali e voci #873–#891 sulle firme).

**Elementi del diff esaminati**

- `gas.py:4036`: `_fonte_esito_firma` restituisce una delle quattro fonti (cronologia, clear, segno, nessuna) e legge il segno nel DB al più una volta. Ho controllato che la regola fosse la stessa di prima: il blocco in cronologia viene guardato per primo (senza leggere il DB); un segno illeggibile (None) vale «nessuna»; il clear vale solo se è letto come vero. Esito: ok.
- `gas.py:4054`: `_esito_firma_in_storia` ora passa dalla fonte e restituisce sempre un bool. L'unico chiamante, il controllo anti-doppione in `gas.py:4104`, è invariato. Ho cercato casi in cui il nuovo dica «in storia» dove il vecchio non lo diceva, o il contrario. Ho fatto un confronto vecchio/nuovo: ho caricato il gas.py di main con importlib sotto un altro nome e ho usato uno store finto che conta letture, salvataggi e segni. Sono 1536 combinazioni: blocco sì/no, segno True/False/None/eccezione, clear True/False/None/eccezione, 6 esiti, riga presente o assente, salvataggio riuscito o fallito, memoria None. Risultato: 0 differenze sul predicato e 0 su `recupera_esito_firma` (valore restituito, cronologia, salvataggi, segni, esiti registrati). Esito: ok.
- `gas.py:4031`: `_leggi_segno_esito` usa getattr + callable, come chiesto dal V-2. Il confronto ha trovato una sola differenza: memoria con un attributo `esito_in_storia` presente ma NON chiamabile, blocco in cronologia. Prima nasceva un TypeError, preso dall'except esterno: niente salvataggio, ritorno None. Ora la storia viene salvata e il segno scritto. È la conseguenza voluta del V-2, va nella direzione giusta (il segno si mette solo con la storia su disco) e non si può verificare con il MemoryStore vero (`modules/memory/store.py:2055` restituisce sempre True/False/None). Esito: ok.
- `gas.py:4281` e `gas.py:4288`: con fonte clear si esce subito con None. Prima si rileggeva il segno, che era vero, e non si faceva niente: stesso effetto. Con fonte cronologia c'è una sola lettura del segno, e il segno si scrive solo se `_save_history()` riesce (R-531-1 intatto: il mutante «senza save» fa cadere T78u). Esito: ok.
- `gas.py:4306`: `gia_notificato = fonte == _FONTE_SEGNO` sostituisce la terza lettura. È equivalente perché lo store restituisce solo True/False/None, quindi «vero» e `is True` coincidono. Il recupero continua a non eseguire mai nulla: nessun reclamo né `execute_tool_call` nel ramo. Esito: ok.
- `tests/test_unit_kernel.py:8607` (T78ai rifiuto), `tests/test_unit_kernel.py:8634` (T78aj firma non riconosciuta, passando dal click del bridge), `tests/test_unit_kernel.py:8652` (T78ak hash non integro): coprono i percorsi del V-1. Per ognuno: segno nel DB, nessuna esecuzione né reclamo, e dopo un clear nessuna riscrittura. Esito: ok.
- `tests/test_unit_kernel.py:8675` (T78al): memoria degradata (`available=False`), tabella dei segni eliminata, memoria senza il metodo. Il rischio guardato era un'eccezione che esce o un'esecuzione ripetuta: entrambi esclusi (`_ex78al == ["run_command"]`, cioè solo l'esecuzione originale). Esito: ok.
- `tests/test_unit_kernel.py:8714` (T78am): fonte giusta nei 4 casi e numero di letture. Ho riprodotto: 1 lettura con fonte cronologia o clear, 2 con fonte segno o nessuna (la seconda è il controllo anti-doppione). Esito: ok.

**Prove rifatte da me**

- Suite del kernel sull'indice (`HF_HUB_OFFLINE=1`): 1241 PASS, 0 FAIL; le 16 verifiche nuove passano tutte.
- `tests/test_unit_manutenzione.py` (l'altro test che chiama le funzioni della firma): 51 passed.
- Mutanti su una copia esportata dell'indice, uccisi 8 su 8:
  - M1 `gia_notificato=False`: falliscono T78v e T78am.
  - M2 clear senza uscita: falliscono T78w, T78z, T78q e T78am.
  - M3 terza lettura reintrodotta: falliscono T78am segno e nessuna (letture=3).
  - M4 None trattato come segno: fallisce T78al per 2 volte.
  - M5 senza callable: la suite si ferma con AttributeError (exit diverso da 0, niente riga di RIEPILOGO).
  - M6 segno contato come «in storia»: 9 FAIL.
  - M7 cronologia senza lettura del segno: fallisce T78am (letture=0).
  - M8 cronologia senza `_save_history`: fallisce T78u.
- CLAUDE.md §5: nessun taglio della cronologia nel diff (i soli `[:150]` sono sul testo di dettaglio dei check) e nessuna simulazione di tool. §9: `recupera_esito_firma` resta tutto dentro try/except con `logging.warning`; l'unico punto che può sollevare (`esito_in_storia`) è chiamato solo dentro i try di `_storia_esito_firma` e `recupera_esito_firma`, come prima. Cap delle 10 iterazioni, cap 8k e `_get_window` non toccati.

**Nota cosmetica (non è una riserva)**

- Il commento a `gas.py:4279` dice «il segno nel DB si legge una volta sola, qui o dentro la fonte». È vero per il codice di `recupera_esito_firma`, ma quando riscrive c'è una seconda lettura nel controllo anti-doppione di `_storia_esito_firma` (`gas.py:4104`), scritta solo nel commento del test. Basta aggiungere mezza riga.

**Rischi esclusi (non verificati)**

- Scritture concorrenti di un altro processo sullo stesso DB fra lettura e scrittura (kernel del bot e kernel della notte): non provate. La tabella accetta solo inserimenti, quindi il segno può solo passare da False a True. Prima la lettura per `gia_notificato` avveniva più tardi, ora una volta sola prima: in una gara il testo potrebbe dire la causa classica invece di «già notificato». Mai una nuova esecuzione.
- Comportamento sul Mac e sulla VPS non verificato: solo container. Non ho lanciato la suite pytest larga (telegram, notte, voce): `modules/telegram/bot.py` non è toccato e le funzioni cambiate non sono chiamate fuori da gas.py.

**Memoria**

- Riga contatore `#921-CN` e una lezione nuova aggiunte in fondo a `/home/user/Gas/.claude/agents/memoria_revisore.md`. La lezione: un mutante che fa crashare la suite non compare come FAIL, quindi i mutanti uccisi vanno contati dal codice d'uscita e dalla riga di RIEPILOGO, non cercando «FAIL».
- Committata con `scripts/commit_memoria_revisore.sh` nel commit 74b60b5 (solo quel file). Il diff staged sotto review è rimasto intatto.

File utili: `/home/user/Gas/gas.py`, `/home/user/Gas/tests/test_unit_kernel.py`, lo script del confronto vecchio/nuovo `/tmp/claude-0/s/503663808920/scratchpad/rev921/script/differenziale.py`, lo script dei mutanti `/tmp/claude-0/s/503663808920/scratchpad/rev921/script/mutanti.py`.

## §5 DELTA TEST DEL MOTORE

`python tests/test_unit_kernel.py` con `HF_HUB_OFFLINE=1` (nel container il download del modello di embedding si blocca nel proxy: T30e in SKIP come previsto), main `078a32af` → ramo:

```
main:  === RIEPILOGO: 1225 PASS, 0 FAIL ===
ramo:  === RIEPILOGO: 1241 PASS, 0 FAIL ===
```

+16 verifiche (T78ai 3, T78aj 2, T78ak 2, T78al 5, T78am 4), nessun FAIL. Mutante V-2 (letture del segno in `recupera_esito_firma`, gas.py di main → ramo): clear 2 → 1, riscrittura 3 → 2. Round-trip agentico (§7 CLAUDE.md): coperto dai T78l/T78r esistenti, invariati e verdi.

## §6 STATO CI

Run sul commit di codice `45ce3ff2` (push del ramo), lette via `gh api repos/Gasss23/Gas/actions/runs?branch=claude/coda-notte-voce9` alla scrittura:

```
{"conclusion":"startup_failure","event":"pull_request_target","head_sha":"45ce3ff","id":47707869399,"name":"verifica-bot","status":"completed"}
{"conclusion":"startup_failure","event":"pull_request_target","head_sha":"45ce3ff","id":47707863453,"name":"verifica-bot","status":"completed"}
{"conclusion":null,"event":"push","head_sha":"45ce3ff","id":47707844389,"name":"CI","status":"in_progress"}
```

- `74b60b54` (memoria del revisore): nessuna run su questo SHA (pushato insieme a `45ce3ff2`).
- `45ce3ff2`: CI run 47707844389 in corso alla scrittura; `verifica-bot` in `startup_failure` (problema noto dell'account dal 4-12, in mano a M1).
- Commit di fine-task: run non ancora disponibile alla scrittura dell'handoff.

## §7 RISERVE APERTE

Nessuna riserva dalla review #921-CN. Nota cosmetica non applicata: commento in `recupera_esito_firma` (vedi §1).

# HANDOFF — Dossier di fine sessione

**Sessione:** 2026-12-18 — integrità della coda dei compiti (secondo passaggio di M1 sulla #513; sotto-chat di M1)

---

## §0 DECISIONI UMANE RICHIESTE

1. Merge della PR #514 (https://github.com/Gasss23/Gas/pull/514) secondo CLAUDE.md §10 (numero e URL da `gh api repos/Gasss23/Gas/pulls`, POST del 18-12). Fetta di sicurezza: serve il secondo passaggio di M1.
2. Dopo il merge, sul Mac: `git pull` in `~/Gas`, riavvio del bot Telegram e del server voce (vedi «Pull e riavvii» in `reports/stato_progetto.md`).

---

## §1 SCOPE & ESITO FETTE

- **Fetta 1 — (1) di M1: integrità del file di coda (segno «pulito» firmato, rivalida all'avvio della fila)**: `FATTA`
- **Fetta 2 — (2) di M1: tetto del forte all'avvio del computer**: `FATTA`
- **Fetta 3 — (3) /coda nei gruppi senza titoli, (4) pausa quando la ripresa non parte**: `FATTA`
- **Fetta 4 — Bot #513 V-1 (ordine pausa/ripresa) e V-2 (default prudente)**: `FATTA`
- **Fetta 5 — Riserve #1034 (chiave atomica, test, doppione)**: `FATTA`
- **(5) di M1 (`compiti_aperti` fuori dal lock), R-1034-4, R-1035-1/2**: `DEFERITA — limiti e riserve basse/cosmetiche, tracciati in reports/stato_progetto.md`

---

## §2 GIT DIFF --STAT (sessione)

BASE = 564619cf (main dopo il merge della #513; ramo impilato sulla #513 e riallineato con rebase).

```
 .claude/agents/memoria_revisore.md |   5 +++++
 gas.py                             |  27 +++++++++++++++++++++------
 modules/gate/gate.py               |   3 ++-
 modules/sottofondo/__init__.py     | 157 +++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++----------------
 modules/telegram/bot.py            |   5 ++++-
 reports/bacheca.md                 |   1 +
 reports/diff_sessione.md           |  21 ++++++++++-----------
 reports/handoff.md                 | n/d
 reports/stato_progetto.md          |  13 +++++++------
 reports/ultimo_report.md           |  34 ++++++++++++++++------------------
 tests/test_unit_sottofondo.py      | 167 +++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++--
 tests/test_unit_telegram_voce.py   |  17 +++++++++++++++--
```

NB: la riga di `reports/handoff.md` porta `n/d` (il suo conteggio non è misurabile mentre si scrive) e la riga di totale è tolta (regola «n/d», decisione dell'operatore del 2026-10-24).

## §3 GIT LOG --ONELINE (sessione)

```
7a7d9fcd chore(revisore): memoria review #1035 — APPROVATO CON RISERVE
96fe620c fix(sottofondo): chiave del segno scritta in modo atomico, test dell'avvio
813d6473 chore(revisore): memoria review #1034 — APPROVATO CON RISERVE
e2855232 fix(sottofondo): integrità della coda, segno «pulito» firmato e rivalida all'avvio
```

NB: il commit di fine-task che contiene questo file non compare in questo log, per costruzione. I commit sono stati riapplicati sopra main 564619cf dopo il merge della #513 (gli SHA citati come HEAD nei verdetti, 9610aa37 e 4ca2383c, sono quelli di prima del rebase; contenuto invariato).

## §4 VERDETTO DEL REVISORE (per commit motore)

Commit e2855232 (integrità della coda; prima del rebase aedf029c): review #1034, verdetto integrale:

## VERDETTO: APPROVATO CON RISERVE

Review #1034. Diff in stage su `claude/sottofondo-coda-integrita` sopra 9610aa37: 6 file, +276/−27. Lo sha256 del diff è 7d1a4a18…, uguale alla copia staged1034.diff, prima e dopo la mia riga di memoria. Il worktree coincide con l'indice. Ho letto CLAUDE.md (sez. 5, 8, 9), la memoria (#1030-#1032 e relative lezioni) e lo stato della #513.

Prove fatte sull'indice esportato:
- suite del kernel: 1438 PASS, 0 FAIL;
- sottofondo + telegram_voce + gate: 1403 passed;
- 17 mutanti: 12 uccisi, 5 vivi (sono quelli citati nelle riserve qui sotto);
- 5 sonde.

### Elementi del diff esaminati

- `modules/sottofondo/__init__.py:1252` — `compito_pulito`: un compito è pulito solo se ha `contaminato` False e un HMAC valido; il confronto usa `compare_digest`.
  - Rischio: un compito parte «pulito» senza essere stato scritto dal kernel.
  - Esito: **ok**. Il file del compito lo scrivono solo `accoda` e `metti_in_fila`, tramite `_campi_contaminazione` (`modules/sottofondo/__init__.py:1265`). `_riprendi`, `avvia_prossimo` ed `_esegui` modificano solo con `job.update`, quindi il segno resta. `claude -p` gira con `--tools ""`.
  - Casi sondati: segno non ascii, `contaminato` uguale a 0, "false" o None → tutti False.
  - Mutanti uccisi: «HMAC ignorato», «campo contaminato ignorato», «controllo vecchio» al posto di `modules/sottofondo/__init__.py:1752`.
- `modules/sottofondo/__init__.py:1214` — `_chiave`: chiave di 32 byte, file 0600 creato con O_EXCL.
  - Rischio: chiave rovinata.
  - Esito: **riserva R-1034-1**. Se `.chiave` resta vuota o corta, la riga `modules/sottofondo/__init__.py:1220` restituisce None per sempre, senza log e senza riparazione. Succede con disco pieno durante `os.write`, con un kill tra l'O_EXCL (`modules/sottofondo/__init__.py:1228`) e la scrittura, o alla prima creazione fatta da due processi insieme.
  - Effetto (sonda): ogni compito pulito dell'operatore gira contaminato. Il guasto è dal lato prudente, ma è permanente e invisibile in gas_debug.log.
  - Il mutante «accetta qualsiasi lunghezza» resta vivo.
- `modules/sottofondo/__init__.py:1349` — `_fila_valida`, chiamata col lock (`modules/sottofondo/__init__.py:1397`).
  - Rischio: chiude per errore compiti buoni.
  - Esito: **ok**. Il kernel salva il compito già ripulito e lungo al massimo COMPITO_MAX. Il tetto usa CODA_TETTO (`modules/sottofondo/__init__.py:1360`), non `_coda_max()`.
  - Sonda: 9 compiti del kernel con `GAS_SOTTOFONDO_CODA` a 9, poi abbassato a 2, uno lungo esattamente 2000 caratteri → 0 chiusi, 8 in fila, il primo pulito.
  - Mutanti uccisi: COMPITO_MAX tolto, CODA_TETTO tolto, `_fila_valida` tolta, tetto uguale a `_coda_max`.
- `modules/sottofondo/__init__.py:1134` — `contaminato` vale True di default.
  - Rischio: cambia il comportamento dei chiamanti veri o rende vuoti dei test.
  - Esito: **ok**. Il kernel passa sempre il valore esplicito (`gas.py:6276`, `gas.py:6314`) e prova-m1 passa False (`gas.py:7425`). Il `_Kernel` finto dei test ignora il segno. T131a controlla ancora `contaminato is False` e passa, perché il kernel firma. Il mutante «default False» è ucciso.
- `modules/gate/gate.py:146` — `.gas_sottofondo` aggiunto a `_DENY_PREFIXES`.
  - Rischio: il modello legge la chiave per altre strade.
  - Esito: **riserva R-1034-3 (COSMETICA)**. La voce c'era già in `modules/gate/gate.py:163` e in `_LIVELLO3_PREFISSI` (`modules/gate/gate.py:349`), che è la lista usata per la lettura (`_LETTURA_NEGATA`). Il cancello dà gli stessi esiti a HEAD e sull'indice su 9 casi: read_file, leggi_righe, elenca_cartella, cerca_testo, conta_file, `cat`/`xxd` via run_command, write_file.
  - Sul kernel vero, cerca_testo ed elenca_cartella dalla radice saltano la cartella; il browser accetta solo http/https.
  - La chiave è protetta da barriere che esistevano già. La riga nuova è un doppione che non cambia nulla: report e handoff non devono presentarla come protezione nuova.
- `gas.py:1792` — `_motivo_coda_avvio`, passato come `pronto` in `gas.py:8840`.
  - Rischio: all'avvio del computer parte un compito col tetto del forte superato.
  - Esito: **funziona, ma riserva R-1034-2**. Sonda su `gas.main()` con `sottofondo-riprendi`: tetto superato → nessun avvio; senza tetto → avvio. Conto illeggibile → fermo; notifiche esaurite → fermo; eccezione → «controllo non riuscito».
  - Nessun test però: i mutanti «tetto tolto» (`gas.py:1799`), «restituisce sempre None» e «prova_m1 senza contaminato=False» restano vivi (kernel 1438/0, pytest 549 passed). È una recidiva di R-1032-2.
- `modules/telegram/bot.py:1159` — /coda in un gruppo mostra solo i numeri.
  - Rischio: i titoli finiscono in un supergruppo.
  - Esito: **ok**. Il codice ammette solo `private` o tipo assente, non esclude «group» e basta. /ferma risponde senza titolo. Il mutante «sempre privata» è ucciso.
  - Lacuna di test, R-1034-5 (COSMETICA): il mutante `!= "group"` resta vivo, perché il test (`tests/test_unit_telegram_voce.py:1512`) prova solo «group».
- `modules/sottofondo/__init__.py:627` (R-1032-1, pausa prima di annulla in `_riprendi`) e `modules/sottofondo/__init__.py:1087` (riprendi_coda prima di `_ripulisci`): **ok**. I mutanti sono uccisi da `tests/test_unit_sottofondo.py:3736` e dal test sull'ordine di controlla. Togliere la pausa mentre un compito è in corso è coerente con «il messaggio dell'operatore fa ripartire la coda».

### Riserve
1. **R-1034-1 BASSA**: chiave vuota o corta → tutti i compiti puliti girano contaminati per sempre, in silenzio. Correzione: scrivere la chiave in un file temporaneo e poi `os.link` (come già si fa per il posto della coda) e mettere un `logging.warning` quando la lunghezza è sbagliata. Aggiungere un test sulla chiave di lunghezza errata.
2. **R-1034-2 BASSA**: `_motivo_coda_avvio` e `contaminato=False` di prova_m1 sono senza test (3 mutanti vivi).
3. **R-1034-3 COSMETICA**: doppione in `_DENY_PREFIXES`; va scritto che non aggiunge protezione.
4. **R-1034-4 BASSA, limite da dichiarare in stato e handoff**:
   - la chiave sta nella stessa cartella, con lo stesso utente: chi scrive in `.gas_sottofondo` con l'utente dell'operatore può leggere `.chiave` e firmare (sonda: compito falsificato → pulito);
   - replay: un compito pulito già «ok», rimesso in attesa a mano, riparte pulito (il segno copre id e compito, non lo stato).

   Oggi gli unici scrittori sono il codice del kernel. L'integrità protegge da file estranei o alterati che non leggono la chiave, non da un avversario con lo stesso utente.
5. **R-1034-5 COSMETICA**: mutante «supergruppo» vivo; parametro `monkeypatch` inutilizzato in `tests/test_unit_sottofondo.py:3716`.
6. Punto (5) di M1 (COSMETICA, `compiti_aperti` fuori dal lock) non toccato: da dichiarare come previsto.

### Cosa NON ho verificato
- Comportamento sul Mac: launchd con `sottofondo-riprendi`, forte vero, `/coda` in un gruppo o supergruppo Telegram vero. Non riproducibile qui.
- Gara reale fra due processi alla prima creazione della chiave: solo ragionata, non messa sotto stress.
- `_fila_valida` contro file planted con `creato` vecchio che spingono un compito buono oltre il tetto: richiede accesso in scrittura alla cartella, cioè lo stesso avversario di R-1034-4.

Memoria: ho aggiunto in coda a `/home/user/Gas/.claude/agents/memoria_revisore.md` la riga #1034 e 2 lezioni (chiave scritta in modo non atomico; doppione nella denylist venduto come protezione). È solo nel working tree: niente stage, niente commit, come chiesto. Il diff in stage è rimasto invariato (sha256 7d1a4a18…). File di prova in `/tmp/claude-0/s/503663808920/scratchpad/r1034/sonde/`.

Commit 96fe620c (riserve #1034; prima del rebase f1d70646): review #1035, verdetto integrale:

## VERDETTO: APPROVATO CON RISERVE

Review #1035: secondo giro della #1034 sul ramo `claude/sottofondo-coda-integrita` (HEAD 4ca2383c). Il diff in stage tocca 4 file (+95/−24). Lo sha256 del diff in stage è 929af631, uguale alla copia `staged1035.diff`, sia prima sia dopo che ho scritto la mia riga. La copia di lavoro è uguale all'indice, salvo la riga di memoria.

Letture fatte: CLAUDE.md (sezioni 5, 8 e 9), `reports/stato_progetto.md` (con grep sul sottofondo), coda di `.claude/agents/memoria_revisore.md`. Il diff non contiene slicing della history né output di tool simulati. Non tocca il tetto di 10 iterazioni, il tetto degli 8k in uscita né `_get_window`.

**Elementi del diff esaminati**

1. `modules/sottofondo/__init__.py:1231` — `_chiave` scrive la chiave in un file temporaneo (`.chiave.tmp.<pid>.<hex>`, O_EXCL, 0600). Controlla che la scrittura sia completa, fa `os.fsync` e poi `os.link(tmp, percorso)` (`modules/sottofondo/__init__.py:1251`). Il `finally` toglie il temporaneo.
   - Rischio esaminato: chiave vuota o corta dopo un errore a metà, temporanei che restano, corsa fra più processi alla prima creazione.
   - Esito: **ok**.
   - Sonda: 30 giri × 12 processi che partono insieme su una cartella vuota. Risultato: 0 None, 0 giri con chiavi diverse, 0 temporanei rimasti.
   - Con `os.link` che fallisce (EPERM): None, riga nel log, cartella vuota, e il giro dopo scrive una chiave di 32 byte con modo 0600.
   - Un `.chiave.tmp.*` lasciato da un crash lo toglie `_pulisci_vecchi`: contiene ".tmp." (`modules/sottofondo/__init__.py:1064`). `.chiave` invece non viene mai cancellata.
   - Mutanti uccisi: scrittura diretta sul file finale (9 test falliti), unlink del temporaneo tolto (`test_chiave_scritta_in_modo_atomico`).

2. `modules/sottofondo/__init__.py:1214` — `_leggi_chiave`: con lunghezza diversa da 32 (`modules/sottofondo/__init__.py:1224`) scrive un warning e restituisce None. Un errore OSError diverso da «file assente» finisce anch'esso nel log.
   - Rischio esaminato: chiave rovinata che tace per sempre.
   - Esito: **ok**.
   - Mutanti uccisi: «lunghezza qualsiasi» e «log tolto», da `tests/test_unit_sottofondo.py:3786` (casi vuota e corta; il compito risulta contaminato e senza segno).

3. `modules/sottofondo/__init__.py:1237` — `if percorso.exists() or not crea:` sta fuori dal `try`.
   - Rischio esaminato: il contratto «Mai eccezioni» del docstring.
   - Esito: **riserva COSMETICA** (R-1035-1, sotto).
   - Sonda: se `Path.stat` solleva PermissionError, `_chiave` solleva sia con `crea=False` sia con `crea=True`. Su Python 3.13, `Path.exists` ignora solo ENOENT, ENOTDIR, EBADF ed ELOOP. A HEAD tutto stava nel `try`.

4. `modules/sottofondo/__init__.py:1252` — ramo `except FileExistsError: pass` e poi rilettura della chiave dell'altro processo.
   - Rischio esaminato: la corsa alla prima creazione, che è proprio uno degli scenari di R-1034-1.
   - Esito: **riserva BASSA** (R-1035-2, sotto).
   - La sonda (`Path.exists` finto False su file presente) dà la stessa chiave e nessun temporaneo. Però il mutante `return None` sopravvive alla suite (555/0).

5. `tests/test_unit_sottofondo.py:3812` — `test_motivo_coda_avvio` prova i casi spento, tetto, ok, notifiche finite ed eccezione. Il monkeypatch su `gas.tetto_claude_cli_superato` e su `sf.notifica_possibile` funziona davvero, perché `gas._motivo_coda_avvio` usa il nome globale del modulo e fa `from modules import sottofondo` a ogni chiamata.
   - Rischio esaminato: test vuoto per un patch sul nome sbagliato.
   - Esito: **ok**. Mutanti uccisi: «tetto tolto» e «sempre None».

6. `tests/test_unit_sottofondo.py:2862` — nella prova M1, assert che il compito sia `contaminato is False` e che `compito_pulito` dia True.
   - Esito: **ok**. Il mutante «default in prova_m1» (`gas.py:7425` senza `contaminato=False`) viene ucciso.

7. `tests/test_unit_telegram_voce.py:1512` — il test di /coda gira con group, supergroup e channel.
   - Esito: **ok**. Il mutante «`!= "group"`» su `modules/telegram/bot.py:1159` viene ucciso da supergroup e da channel. In `tests/test_unit_sottofondo.py:3722` è stato tolto il parametro inutilizzato.

8. `modules/gate/gate.py:159` — tolta la voce doppia `.gas_sottofondo`; resta una sola voce, col commento aggiornato.
   - Rischio esaminato: indebolimento della denylist.
   - Esito: **ok**. Confronto AST con HEAD: l'insieme è uguale, le voci passano da 23 a 22 (era un doppione). La lettura resta governata da `modules/gate/gate.py:347`, che non cambia. Test del cancello: 854 passed.

**Test rifatti sull'indice esportato**
- sottofondo + telegram_voce: 555 passed
- gate: 854 passed
- kernel (`tests/test_unit_kernel.py`): 1438 PASS, 0 FAIL

**Mutanti sopravvissuti, equivalenti o non provabili**
- «exists ignorato»: stesso esito passando per FileExistsError, cambia solo il costo.
- fsync tolto e controllo della scrittura corta tolto: difese non provabili con un test unitario.

**Riserve**
- **R-1035-1 COSMETICA**: `percorso.exists()` fuori dal `try` in `modules/sottofondo/__init__.py:1237` va contro il «Mai eccezioni» del docstring. Tutti i chiamanti sono protetti: `compito_pulito` ha `except Exception`, `metti_in_fila` ha il §9, e il kernel avvolge `accoda` in un try (`gas.py:6276`). Inoltre la cartella è appena stata scritta da `accoda` e da `metti_in_fila`. Quindi in pratica non succede. Correzione possibile: `os.path.exists(percorso)` oppure il controllo dentro il `try`.
- **R-1035-2 BASSA**: il ramo FileExistsError non ha test. Basta un test con `Path.exists` finto False su chiave già presente, che controlli stessa chiave e nessun temporaneo.
- **Da scrivere nello stato e nell'handoff**:
  - R-1034-4 BASSA come limite: lo stesso utente può leggere la chiave e firmare; un compito «ok» rimesso in attesa può ripartire.
  - Punto 5 di M1: `compiti_aperti` sta fuori dal lock.
  - R-1034-3 va descritta come «protezione già esistente, tolto un doppione», non come una protezione nuova.

**Rischi esclusi**
- Filesystem del Mac reale (APFS, `os.link` e fsync su disco vero) non verificato: qui c'è solo il filesystem Linux del sandbox.
- Il percorso con permessi negati è provato solo con `Path.stat` finto: siamo root nel sandbox, quindi chmod non nega niente.
- `reports/` non rivisto: questo diff non lo tocca.

**Memoria**
- Riga `#1035` aggiunta in coda a `/home/user/Gas/.claude/agents/memoria_revisore.md`, con una lezione nuova (Path.exists fuori dal try in una funzione «Mai eccezioni»; ramo FileExistsError da provare con un test).
- Solo nella copia di lavoro: non in stage, non committata, come chiesto. Per lo stesso motivo non ho lanciato `scripts/commit_memoria_revisore.sh`.
- Il diff in stage non è cambiato (sha256 929af631 prima e dopo).

File utili:
- `/tmp/claude-0/s/503663808920/scratchpad/mut1035/run.py` (mutanti)
- `/tmp/claude-0/s/503663808920/scratchpad/sonda1035/s.py` (sonda)
- `/tmp/claude-0/s/503663808920/scratchpad/kernel1035.log` (suite kernel)

## §5 DELTA TEST DEL MOTORE

- Kernel (`tests/test_unit_kernel.py`, script): 1438 PASS → 1438 PASS, 0 FAIL (nessun test nuovo nel kernel; i test nuovi sono nel modulo e nel bot).
- `tests/test_unit_sottofondo.py`: 328 → 343 passed.
- Dopo il rebase: sottofondo + Telegram voce + cancello + notte 1688 passed.
- Nessun FAIL fuori scope.

## §6 STATO CI

Run sul branch al momento della scrittura (`gh api repos/Gasss23/Gas/actions/runs?branch=claude/sottofondo-coda-integrita`):

```
50320403346 verifica-bot 7a7d9fcd completed skipped
50320366506 CI 7a7d9fcd in_progress null
```

- Testa del primo push (fatto per aprire la PR): CI in corso alla scrittura; verifica-bot saltato (PR ancora senza etichetta `verifica`); handoff-check atteso rosso a quello SHA (handoff di main).
- e2855232, 813d6473, 96fe620c: nessuna run su questi SHA (pushati insieme alla testa).
- Commit di fine-task: run non ancora disponibile alla scrittura dell'handoff.

## §7 RISERVE APERTE

- R-1034-4 BASSA (limite): lo stesso utente può leggere la chiave e firmare; un compito pulito già finito, rimesso in attesa a mano, ripartirebbe pulito. L'integrità protegge da file estranei o alterati, non da un avversario con lo stesso utente.
- Una chiave rovinata non si rigenera da sola (lo dice il log, va tolta a mano).
- R-1035-1 COSMETICA (`Path.exists` fuori dal try in `_chiave`), R-1035-2 BASSA (ramo della chiave creata insieme da due processi senza test).
- (5) di M1 COSMETICA: `compiti_aperti` letto fuori dal lock.
- R-1034-3: la cartella della coda era già negata al modello; tolto un doppione, nessuna protezione nuova.
- Chiuse: (1)-(4) di M1, bot #513 V-1 e V-2, R-1034-1, R-1034-2, R-1034-5.

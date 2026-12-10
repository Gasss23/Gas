# HANDOFF — Dossier di fine sessione

**Sessione:** 2026-12-10 — Test dei comandi dei vettori e voci di roadmap già chiuse (sotto-chat di M1). Ramo `claude/test-comandi-vettori` da main 7c5b2700.

---

## §0 DECISIONI UMANE RICHIESTE

1. Merge della PR #456 (https://github.com/Gasss23/Gas/pull/456). Numero e URL presi dalla risposta JSON di `gh api -X POST repos/Gasss23/Gas/pulls`, perché GraphQL non è disponibile in questa sessione. Il merge lo fa M1, secondo la regola di CLAUDE.md §10.

---

## §1 SCOPE & ESITO FETTE

Scope dato da M1: una voce della roadmap fuori da R6 e R9, non di sicurezza, senza decisioni dell'operatore. Scelta: §5.4 «Nessun test per i due comandi dei vettori».
- **Fetta 1 — Test T93c** su `calibrate-vectors` ed `eval-vectors`: `FATTA`.
- **Fetta 2 — Tre voci di §5 segnate ✅**: `FATTA`, verificate nel codice: `setup_notte.md` riallineato, R-tel-budget-perf (`_COSTI_CACHE`, T94) e la voce dei test.
- **Fetta 3 — Riserve del bot #455 come prossima fetta R26 in `reports/stato_progetto.md`**: `FATTA`, chiesta da M1.

---

## §2 GIT DIFF --STAT (sessione)

```
 .claude/agents/memoria_revisore.md |  3 +++
 reports/diff_sessione.md           | 13 +++++--------
 reports/handoff.md                 | n/d
 reports/roadmap.md                 |  6 +++---
 reports/stato_progetto.md          |  2 ++
 reports/ultimo_report.md           | 27 ++++++++++++++-------------
 tests/test_unit_kernel.py          | 67 +++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++
```

NB: regola «n/d»: il conteggio di `reports/handoff.md` non si può misurare mentre il file si sta scrivendo. Per questo la sua riga dice `n/d` e la riga del totale è tolta. Gli altri conteggi vengono da `git -c core.quotePath=false diff --cached --stat=400 7c5b270090bafb307b1f85891a9dc59e45c84438`, lanciato coi report in stage.

## §3 GIT LOG --ONELINE (sessione)

```
22a632fb test(vettori): T93c — calibrate-vectors ed eval-vectors con un archivio finto disponibile (roadmap §5.4)
6ea53f6e chore(revisore): memoria review #938 — APPROVATO
966ef268 chore(revisore): memoria review #937 — APPROVATO CON RISERVE
```

NB: il commit di fine-task che contiene questo file non compare in questo log, per costruzione.

## §4 VERDETTO DEL REVISORE (per commit motore)

Due verdetti per il commit dei test `22a632fb`, incollati integrali (`.claude/agents/revisore.md`): #937-VEC sul diff 6dbb5d70, poi #938-VEC sul diff c14bea34, quello committato, con R-937VEC-1 chiusa.

### Review #937-VEC (diff 6dbb5d70)

## VERDETTO: APPROVATO CON RISERVE

Review #937-VEC del diff staged sul ramo `claude/test-comandi-vettori`, partito da main 7c5b2700. Il diff tocca 1 file (+57). Lo sha256 è 6dbb5d7016128c88…: ho controllato e coincide con quello dichiarato. Prima della review ho letto CLAUDE.md (sez. 5, 8 e 10), reports/stato_progetto.md e la memoria del revisore.

Elementi del diff esaminati:
1. `tests/test_unit_kernel.py:7367` — `_VsPronto93` è un VectorStore finto con `available=True`, `conta` che restituisce 7 e `search` che restituisce risposte fisse. Rischio esaminato: il finto viene sostituito al modulo e potrebbe non tornare a posto. Il ripristino avviene nel `finally`, come in T93b. Il finto non simula strumenti del modello: sostituisce una dipendenza locale, quindi non viola il Wall of Shame. Esito: ok.
2. `tests/test_unit_kernel.py:7379` — `MemoryStore(default_db_path(_root93c))` lavora in una cartella temporanea. Rischio esaminato: scrittura nel DB reale dell'operatore. `modules/memory/store.py:472` costruisce solo `<root>/.gas_memory.db` e non legge variabili d'ambiente, quindi il rischio non c'è. La cartella si cancella nel `finally`. Esito: ok.
3. `tests/test_unit_kernel.py:7390` — `GAS_VECTORS_MIN_SIM` viene tolta e poi rimessa solo se c'era. Rischio esaminato: un valore nell'ambiente dell'operatore che falsa i segni ✓/✗. Con la variabile tolta vale la soglia di default 0.30, e il ripristino è corretto. Esito: ok.
4. `tests/test_unit_kernel.py:7411` — controllo della soglia suggerita da `calibrate_vectors_cmd` (`gas.py:6960`). L'ho rifatta a mano: 5 campioni × 2 risultati (0.62, 0.21) danno 10 valori ordinati. p25 = scores[7] = 0.21, quindi la soglia è 0.21 − 0.05 = 0.16, come atteso, e il risultato non dipende dal campione casuale. Riserva **R-937VEC-1 (BASSA)**: con due soli valori p25 e p50 coincidono (l'output del test stampa `p50=0.210 p25=0.210`). Quindi un errore che usasse p50 al posto di p25 passerebbe inosservato. Restano non provati anche i limiti 0.10/0.80 della soglia, l'esclusione dei risultati che coincidono con la riga cercata e il `min_sim=0.0` passato a `search`, che il finto ignora. Correzione suggerita: risultati con valori tutti distinti. Esito: riserva.
5. `tests/test_unit_kernel.py:7416` — controllo di `eval_vectors_cmd` (`gas.py:7012`). Senza query mostra statistiche e uso; con la query 0.62 è sopra la soglia 0.30 (✓) e 0.21 è sotto (✗). Le stringhe controllate corrispondono alle `print` del codice. Esito: ok.

Contesto:
- Suite del kernel letta dal file `/tmp/claude-0/s/783638956785/scratchpad/kernel_vec.txt`, non rilanciata: 1227 PASS, 0 FAIL, exit=0, entrambe le righe di T93c PASS.
- Le tre voci della roadmap segnate ✅ nel working tree (fuori dal diff) sono davvero chiuse. `reports/setup_notte.md:37` dice già che il motore si modifica solo con la firma. `_COSTI_CACHE` è a `gas.py:1383` e T94 c'è.
- Il diff non tocca la cronologia né `_get_window` e non tocca guardrail o provider.

Cose COSMETICHE:
- `import shutil as _sh93c` dentro il `finally`, quando `_sh39e` esiste già.
- Se un comando sollevasse un'eccezione, i `check` andrebbero in NameError e fermerebbero tutto lo script, come già succede in T93b: il guasto sarebbe comunque visibile, non nascosto.

Rischio escluso: non ho fatto girare i mutanti né rilanciato la suite, come chiesto. L'errore che sopravvive (p50 al posto di p25) l'ho ricavato dal calcolo e dai valori stampati nell'output, non da un mutante eseguito. Non ho verificato il comportamento con fastembed e numpy veri: il test usa di proposito un archivio finto.

Memoria: in `/home/user/Gas/.claude/agents/memoria_revisore.md` ho aggiunto la riga contatore #937-VEC e una lezione: i dati finti per un test su un percentile devono avere valori tutti distinti. Il file è committato da solo con `scripts/commit_memoria_revisore.sh` (commit 966ef268). Il diff staged di `tests/test_unit_kernel.py` è rimasto intatto nell'indice.

### Review #938-VEC (commit 22a632fb)

## VERDETTO: APPROVATO

Review #938-VEC: ho rifatto la review dopo la chiusura di R-937VEC-1. Il diff staged è sul ramo `claude/test-comandi-vettori` (1 file, +67) e il suo sha256 c14bea34000aa390… coincide con quello che mi hai dato.

Cosa ho esaminato nel diff:
1. `tests/test_unit_kernel.py:7400` — i valori ora sono tutti distinti (0.90, 0.62, 0.40, 0.21), 5 campioni × 4 = 20 punteggi. Ho rifatto i conti a mano e con uno script a parte: p75 = 0.62, p50 = 0.40, p25 = 0.21, soglia 0.16. Il rischio di R-937VEC-1 (p50 usato al posto di p25 senza che il test se ne accorga) è chiuso. Esito: ok.
2. `tests/test_unit_kernel.py:7376` — il finto restituisce anche la riga cercata stessa (score 0.99, con l'id della riga). Il rischio era che non scattasse mai: in quel caso l'esclusione resterebbe non provata anche con i test verdi. Con uno script a parte ho verificato che scatta su tutte le 8 righe: le chiavi descrizione/id coincidono con quelle che usa `calibrate_vectors_cmd` (`gas.py:6960`). Se si toglie l'esclusione, il test fallisce due volte: max diventa 0.99 e il caso «solo auto-match» esce con 0 invece di 1. Esito: ok.
3. `tests/test_unit_kernel.py:7405` — tetto della soglia. Con un solo risultato a 0.95 la soglia calcolata sarebbe 0.90 e viene tagliata a 0.80, come atteso. La pulizia usa `_sh39e` e non c'è più un import nuovo, quindi la cosmetica è chiusa. Esito: ok.

Altri controlli:
- Suite letta, non rilanciata (`/tmp/claude-0/s/783638956785/scratchpad/kernel_vec2.txt`): 1227 PASS, 0 FAIL, exit=0. Le due righe di T93c sono PASS e mostrano `max=0.900  p75=0.620  p50=0.400  p25=0.210`.
- Il ripristino di `VectorStore` e di `GAS_VECTORS_MIN_SIM` nel `finally` è invariato rispetto alla #937.

Cose non verificate:
- Il limite minimo della soglia (0.10) e il `min_sim=0.0` passato a `search`: il finto lo ignora, come avete dichiarato. Restano non provati, ma non sono tra le cose che la PR dice di provare.
- Non ho fatto girare i mutanti sulla suite. La morte dei mutanti l'ho ricavata dal calcolo e dalla prova che il finto scatta, non da un'esecuzione.

Memoria: in `/home/user/Gas/.claude/agents/memoria_revisore.md` ho aggiunto la riga contatore #938-VEC (nessuna lezione nuova), committata da sola nel commit 6ea53f6e. Il diff staged del test è ancora nell'indice, invariato (c14bea34).

## §5 DELTA TEST DEL MOTORE

`tests/test_unit_kernel.py`: da 1225 a 1227 PASS (2 controlli T93c nuovi). Riepilogo reale, eseguito sul diff committato:

```
=== RIEPILOGO: 1227 PASS, 0 FAIL ===
```

Nessun FAIL.

## §6 STATO CI

Run del ramo al momento della scrittura (`gh api …/actions/runs?branch=claude/test-comandi-vettori`):

```
48518686384	verifica-bot	completed/skipped	22a632fb
48518671630	CI	in_progress/null	22a632fb
```

Mappatura commit → run:
- `22a632fb` (commit dei test, testa del primo push fatto per aprire la PR prima dei report): le run elencate qui sopra. Il job `handoff-check` non può passare, perché l'handoff non era ancora nel diff.
- `6ea53f6e` `966ef268` (memoria del revisore): nessuna run su questi SHA, perché sono stati pushati insieme alla testa.
- commit di fine-task (questo file): run non ancora disponibile alla scrittura dell'handoff.

## §7 RISERVE APERTE

- Nessuna dalla review #938-VEC, che è APPROVATO. R-937VEC-1 (BASSA) è chiusa nello stesso diff.
- Non provati, e non dichiarati come provati: il limite minimo della soglia (0.10) e il `min_sim=0.0` passato a `search`, che il finto ignora.
- Riserve del bot #455 (exit 2, cartelle temporanee): registrate in `reports/stato_progetto.md` come prossima fetta R26.

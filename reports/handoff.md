# HANDOFF — Dossier di fine sessione

**Sessione:** 2026-12-15 — Lezioni: riserve della #472 (Cn e caratteri vuoti rifiutati e mostrati, controllo prima dello strip, codici in ordine di valore, T68v); errore del filtro di rete scritto una volta; etichetta della riserva sul tetto (PR #483, sotto-chat di M1). Ramo `claude/riserve-lezioni-472`. Nata impilata sulla #479; la #479 è mergiata il 17-12 (e492bfbf) e il ramo è riallineato a main: §2, §3 e §4 contengono solo questa fetta. In più il fix della V-1 BASSA del bot su eb3d8bb2 (#479).

---

## §0 DECISIONI UMANE RICHIESTE

1. Merge della PR #483 (https://github.com/Gasss23/Gas/pull/483). Il numero e l'URL vengono dalla risposta JSON di `gh api -X POST repos/Gasss23/Gas/pulls`. La #479 è già mergiata (e492bfbf). Il merge lo fa M1, secondo CLAUDE.md §10.

---

## §1 SCOPE & ESITO FETTE

Scope dato da M1: l'etichetta della riserva sul tetto, la V-2 della verifica esterna sulla #478 e le riserve della #472.

- **Fetta 1 — Etichetta** (bot su 4d41f1ca V-1): `FATTA`.
- **Fetta 2 — Errore del filtro di rete scritto una volta** (V-2 della verifica esterna #478): `FATTA`.
- **Fetta 3 — Cn e caratteri vuoti rifiutati e mostrati** (bot su bef86f04 V-1, su 26084e2e V-2): `FATTA` (T68t2, T68v).
- **Fetta 4 — Controllo prima dello strip, codici in ordine di valore** (bot su 26084e2e V-3): `FATTA` (T68t2).
- **Fetta 5 — T68v in un blocco suo** (bot su bef86f04 V-3): `FATTA`.
- **Fetta 7 — Totale degli avvisi con un avviso scaduto che ricompare** (bot su eb3d8bb2 V-1, sulla #479): `FATTA` (review #989-LEZ-RETE, test nuovo in telegram_voce).
- **Fetta 6 — Etichetta `verifica` e verifica esterna**: `FATTA` dopo il riallineamento (bozza tolta, etichetta messa, verifica esterna lanciata dopo questo push).
- **Fetta 8 — Riallineamento a main e492bfbf** (#479 mergiata, #482, #486): `FATTA`, review #990-LEZ-merge. Stato: quello di main con la sola riga della #483 (richiesta di M1).

---

## §2 GIT DIFF --STAT (sessione)

```
 .claude/agents/memoria_revisore.md |   3 +++
 gas.py                             |   7 +++++--
 modules/memory/store.py            |  48 +++++++++++++++++++++++++++++++++++++++---------
 modules/telegram/bot.py            |  23 ++++++++++++++++++++---
 reports/diff_sessione.md           |  21 ++++++++++-----------
 reports/handoff.md                 | n/d
 reports/stato_progetto.md          |   2 +-
 reports/ultimo_report.md           |  69 ++++++++++++++++++---------------------------------------------------
 tests/conftest.py                  |   2 ++
 tests/test_unit_kernel.py          |  60 ++++++++++++++++++++++++++++++++++++++++++++++--------------
 tests/test_unit_telegram_voce.py   |  21 ++++++++++++++++++++-
```

NB: regola «n/d» (decisione dell'operatore, 2026-10-24). La riga di `reports/handoff.md` dice `n/d` e manca la riga di totale. La base è e492bfbf, il merge-base con main dopo il riallineamento.

## §3 GIT LOG --ONELINE (sessione)

```
5d7d31c9 Merge origin/main e492bfbf (#479 mergiata, #482, #486) nel ramo della #483: backup da main, stato di main con la sola riga della #483, memoria unita; report del ramo (review #990-LEZ-merge)
9df0647b docs(fine-task): report e handoff della PR #483 dopo il fix della V-1 del bot su eb3d8bb2 (review #989)
7aa59b3b fix: un avviso di rete scaduto che ricompare porta i tentativi di prima nel totale di _rete_tornata (bot su eb3d8bb2, #479 V-1)
f91a9e71 docs(fine-task): report e handoff della PR #483 (riserve della #472 e filtro di rete; impilata sulla #479)
cf48517b fix: riserve della #472 sulle lezioni (Cn e caratteri vuoti rifiutati e mostrati, controllo prima dello strip, codici in ordine di valore, T68v in un blocco suo); errore del filtro di rete scritto una volta (ve #478 V-2); etichetta della riserva sul tetto (bot su 4d41f1ca V-1)
```

NB: il commit di fine-task che contiene questo file non compare in questo log, per costruzione. Il suo hash è nel `git log` del branch dopo il push.

## §4 VERDETTO DEL REVISORE (per commit motore)

### Review #988-LEZ (APPROVATO, diff committato in cf48517b, sha256 36208f98) — questa fetta

## VERDETTO: APPROVATO

Review #988-LEZ: riserve #472, V-2 della verifica esterna #478 ed etichetta del bot su 4d41f1ca.
- Diff staged su claude/riserve-lezioni-472, impilato su 4d41f1ca (#479): 6 file, +113/−28. Lo sha256 è 36208f98 (36208f98ea72b3f749540de0cea7841f387421d14cda6d3627bd3774852386ad), uguale all'inizio e alla fine della review.
- Letture obbligatorie: CLAUDE.md in contesto; coda della memoria.
- Numero: su main l'ultima è #985-R4-merge e la mia #987, quindi questa è la #988.
- Prove sull'indice esportato:
  - T78p estratto ed eseguito da solo: PASS. Ho applicato la lezione della #987.
  - harness da T68t a T68v: 14 PASS, 0 FAIL;
  - voce + notte: 364 passed.
- Mutanti: 9 uccisi su 10.

**Elementi esaminati**
- `modules/memory/store.py:79` e `modules/memory/store.py:87` — Cn vietato, più gli intervalli Default_Ignorable_Code_Point e U+2800. Rischio: intervalli sbagliati o incompleti. Esito: **ok**.
  - Ho confrontato gli intervalli con DerivedCoreProperties di Unicode: coincidono, con 2060–2064, 2065 e 2066–206F uniti in un solo intervallo.
  - Uccisi «senza Cn», «senza U+2800», «intervallo dei tag fino a E00FF» e «vietato senza i vuoti».
- `modules/memory/store.py:1709` — il controllo avviene prima dello `strip()` e i codici sono ordinati per valore. Esito: **ok**.
  - Uccisi «controllo dopo lo strip» e «ordine come stringhe».
  - Un `\n` in coda ora viene rifiutato invece di sparire: le proposte della riflessione non ne hanno, perché passano da `" ".join(split())`.
- `gas.py:136` — `_lezione_visibile` mostra anche i caratteri vuoti. Esito: **ok**. Il mutante «visibile senza vuoti» viene ucciso da T68t2 (`tests/test_unit_kernel.py:4556`) e da T68v (`tests/test_unit_kernel.py:4633`).
- `modules/telegram/bot.py:95` e `modules/telegram/bot.py:121` — l'errore del filtro scritto una sola volta sul logger figlio. Rischio: un giro del filtro su se stesso, oppure T78p. Esito: **ok**.
  - I filtri di `log` non si applicano ai record dei figli: il record sale solo agli handler. Quindi niente giro.
  - Nessun `global`: si usa un flag `List[bool]` e T78p è verde.
  - Uccisi «segnale non messo» e «log tolto».

**Cosmetiche**
- Il mutante «senza U+FFA0» sopravvive: il riempitivo Hangul a mezza larghezza (categoria Lo) è coperto solo dall'intervallo e non da un caso di T68t2. Basta aggiungere `"ﾠ"` ai casi.
- `_lezione_una_riga` resta invariata, come hai dichiarato: una lezione VECCHIA con U+3164 entra nel pin così com'è e non conta come doppione di quella pulita.
- Cn dipende dalla versione Unicode di Python: un'emoji recente può risultare Cn su un Python vecchio ed essere rifiutata.

**Rischi esplicitamente esclusi (non verificati)**
- La suite completa del kernel con la versione rinforzata di T68t2 è ancora in corso da te: va salvato in git solo con exit=0. Io ho eseguito T78p e l'harness.
- Il ramo è impilato sulla #479 non ancora mergiata: dopo il riallineamento a main servirà una review del merge.

Memoria: riga #988-LEZ aggiunta al working tree di `/home/user/Gas/.claude/agents/memoria_revisore.md` (+1/−0). NON è salvata in git: va nel tuo commit di fine-task. L'indice sotto review non è stato toccato.

### Review #989-LEZ-RETE (APPROVATO, 7aa59b3b, sha256 dd250972) — questa fetta

## VERDETTO: APPROVATO

Review #989-LEZ-RETE: V-1 BASSA del bot su eb3d8bb2 (#479).
- Diff staged su claude/riserve-lezioni-472 sopra f91a9e71 (PR #483): 2 file, +19/−1. Lo sha256 è dd250972 (dd250972026ce4ecd2f80eaf406a1fcccc1b5e3572de5bf8b31306152062aceb), uguale all'inizio e alla fine della review.
- Letture obbligatorie: CLAUDE.md §5 in contesto; stato_progetto mirato (righe #479 e #483); coda della memoria. Il numero #989 è libero anche su main.

**Elementi esaminati**
- `modules/telegram/bot.py:143` — una voce scaduta che ricompare passa i suoi tentativi precedenti (1 + taciuti) in `_avvisi_rete_persi` prima di ripartire da `[adesso, 0]`. Rischio: V-1, cioè il totale di `_rete_tornata` sotto il vero. Esito: **ok, chiusa**.
  - Il caso del bot (6 tentativi, poi un ritorno a intervallo scaduto) ora dà «almeno 7)».
  - `tests/test_unit_telegram_voce.py:665` uccide tre mutanti: «riga tolta», «senza l'uno dello scritto» e «senza i taciuti».
- `modules/telegram/bot.py:144` — il ramo del tetto diventa `elif`. Rischio: un cambio di semantica. Esito: **ok**.
  - È equivalente al vecchio `if voce is None and …`: le voci non scadute ritornano prima, quindi qui `voce` non è None solo se è scaduta.
  - Il mutante «`elif` diventa `if`» però sopravvive, vedi sotto.
- T78p, estratto dalla suite del kernel ed eseguito da solo sull'indice: **PASS**. Il fix usa `_avvisi_rete_persi[0]` senza `global`.
- `tests/test_unit_telegram_voce.py` + `tests/test_unit_notte.py` sull'indice: 365 passed.

**Cosmetica**
- Il mutante «`elif` diventa `if`» sopravvive. Con `if`, al tetto il rinnovo di una voce scaduta toglierebbe anche un altro avviso; e se togliesse la voce stessa, la conterebbe due volte. Il codice con `elif` è giusto, ma nessun test rinnova una voce a tabella piena.

**Rischi esplicitamente esclusi (non verificati)**
- La suite completa del kernel non l'ho lanciata. Ho eseguito T78p da solo, l'unica guardia del kernel che legge bot.py: va salvato in git solo con il tuo RIEPILOGO 0 FAIL.
- Il comportamento col bot vero sul Mac non l'ho provato.

Memoria: riga #989-LEZ-RETE aggiunta al working tree di `/home/user/Gas/.claude/agents/memoria_revisore.md` (+1/−0). NON è salvata in git: va nel tuo commit di fine-task. L'indice non è stato toccato.

### Review #990-LEZ-merge (APPROVATO, merge 5d7d31c9 di main e492bfbf, sha256 85c0cfc1)

## VERDETTO: APPROVATO

Review #990-LEZ-merge: merge in corso di origin/main e492bfbf (#479, #482, #486) dentro claude/riserve-lezioni-472.
- PR #483, HEAD 9df0647b, base 4d41f1ca.
- Diff staged: 5 file, +343/−36. Lo sha256 è 85c0cfc1 (85c0cfc19f1c3558ed2bae36014bf5c592a391f0abd4c8cf981ebc2a2f650b34), uguale all'inizio e alla fine della review.
- Letture obbligatorie: CLAUDE.md in contesto; stato e memoria letti nell'indice.

**Elementi esaminati**
- `modules/backup/cifrato.py:58` e `tests/test_unit_backup_cifrato.py:4` — arrivati solo da main (#482). Esito: **ok**.
  - Identici a e492bfbf, come `reports/bacheca.md`.
  - Dalla base, main cambia solo questi file più report e memoria: la #486 non porta codice.
- `gas.py:136`, `modules/memory/store.py:79`, `modules/telegram/bot.py:143`, `tests/conftest.py:57`, `tests/test_unit_kernel.py:4556` e `tests/test_unit_telegram_voce.py:665` — i file del solo ramo. Esito: **ok**.
  - Identici a HEAD, cioè al codice delle review #988 e #989.
  - I report di sessione sono quelli di HEAD (regola 3). 0 voci non risolte e 0 marcatori.
- `.claude/agents/memoria_revisore.md:1` — memoria. Esito: **ok**.
  - L'indice è esattamente HEAD + main − base.
  - Rispetto a main aggiunge solo #988 e #989. I 3 caratteri U+2028 sono invariati.
- `reports/stato_progetto.md:1` — stato. Esito: **ok**. Rispetto a main cambia la sola riga della #483, come chiesto da M1.

**Risposta alla tua domanda: nessuna interazione tra la #482 e i file della #483.**
- `modules/backup/cifrato.py` importa solo la libreria standard e non tocca gas.py, store.py né bot.py.
- Il backup copia `.gas_memory.db` intero; la #483 cambia le regole di scrittura delle lezioni, non lo schema della tabella.
- La fixture autouse di `tests/conftest.py` vale anche per i test del backup, ma agisce solo se il modulo del bot è già caricato. Lì non lo è, quindi non fa niente.

**Rischi esplicitamente esclusi (non verificati)**
- I test sull'indice (backup + notte + voce, 446 passed) sono un dato tuo: non li ho rilanciati.
- La suite del kernel è in corso da te: va salvato in git solo con 0 FAIL.
- Il contenuto della #482 è stato revisionato nella sua PR.

Memoria: riga #990-LEZ-merge aggiunta al working tree di `/home/user/Gas/.claude/agents/memoria_revisore.md` (+1/−0). NON è salvata in git (merge in corso): va nel tuo commit di fine-task. L'indice non è stato toccato.

## §5 DELTA TEST DEL MOTORE

- `tests/test_unit_kernel.py`: T68t2 nuovo, con 5 check e i casi rinforzati; T68w2 con U+0001; T68v spostato.

```
=== RIEPILOGO: 1374 PASS, 0 FAIL ===
```

- Notte + backup cifrato + telegram_voce nella stessa sessione: `434 passed`.
- Su 7aa59b3b (fix della V-1 del bot su eb3d8bb2): `tests/test_unit_kernel.py` di nuovo `=== RIEPILOGO: 1374 PASS, 0 FAIL ===` (T78p compreso); `tests/test_unit_telegram_voce.py` da 85 a 86 test, `86 passed`; mutante «riga del fix tolta» → il test nuovo fallisce.
- Sul merge 5d7d31c9 (main e492bfbf con #482): `tests/test_unit_kernel.py` `=== RIEPILOGO: 1374 PASS, 0 FAIL ===`; backup cifrato + notte + telegram_voce `446 passed`.
- La suite voce intera come in CI non è stata rilanciata per questa fetta. Il bot cambia solo nel ramo d'errore del filtro, provato da telegram_voce; la suite voce intera dava `612 passed` sulla #479.

## §6 STATO CI

Run del ramo al momento della scrittura (`gh api …/actions/runs?branch=claude/riserve-lezioni-472`):

```
49643338279	verifica-bot	completed/skipped	9df0647b
49643329192	CI	completed/success	9df0647b
49641153973	verifica-bot	completed/skipped	7aa59b3b
49641145098	CI	completed/success	7aa59b3b
49641153973	verifica-bot	completed/skipped	7aa59b3b
49641145098	CI	in_progress/null	7aa59b3b
49612866087	verifica-bot	completed/skipped	f91a9e71
49612857554	CI	completed/success	f91a9e71
49612674513	verifica-bot	completed/skipped	cf48517b
49612527652	CI	completed/failure	cf48517b
```

Mappatura commit → run:
- `cf48517b`: CI 49612527652 failure (`handoff-check` prima dell'handoff, atteso); bot saltato (bozza, senza etichetta).
- `f91a9e71` (fine-task precedente): CI 49612857554 success; bot saltato.
- `7aa59b3b` (fix V-1 del bot su eb3d8bb2): CI 49641145098 success; bot saltato.
- `9df0647b` (fine-task precedente): CI 49643329192 success; bot saltato.
- `5d7d31c9` (merge di main e492bfbf): nessuna run propria, pushato insieme al commit di fine-task.
- Commit di fine-task (questo file): run non ancora disponibile alla scrittura dell'handoff.

## §7 RISERVE APERTE

- #988-LEZ, cosmetiche:
  - il mutante «senza U+FFA0» sopravvive (coperto dall'intervallo, non da un caso);
  - `_lezione_una_riga` non toglie i caratteri vuoti dalle lezioni vecchie;
  - Cn dipende dalla versione Unicode di Python.
- Limiti dichiarati:
  - le emoji col selettore di variante sono rifiutate;
  - NBSP e U+3000 sono accettati.
- La #479 è mergiata: le sue riserve stanno nel suo handoff e nello stato.
- #989-LEZ-RETE, cosmetica: il mutante «`elif` diventa `if`» sopravvive (nessun test rinnova un avviso scaduto a tabella piena); il codice con `elif` è giusto.
- Verifica esterna e bot: lanciati dopo questo push; esiti a M1.

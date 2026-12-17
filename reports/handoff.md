# HANDOFF — Dossier di fine sessione

**Sessione:** 2026-12-15 — Lezioni: riserve della #472 (Cn e caratteri vuoti rifiutati e mostrati, controllo prima dello strip, codici in ordine di valore, T68v); errore del filtro di rete scritto una volta; etichetta della riserva sul tetto (PR #483, sotto-chat di M1). Ramo `claude/riserve-lezioni-472`. Nata impilata sulla #479; la #479 è mergiata il 17-12 (e492bfbf) e il ramo è riallineato a main: §2, §3 e §4 contengono solo questa fetta. In più il fix della V-1 BASSA del bot su eb3d8bb2 (#479) e, dopo il primo giro di verifiche su 1ebe418b, le emoji col selettore di presentazione dopo un simbolo di nuovo accettate (V-1 MEDIA della verifica esterna, R-991LEZ-1), il caso Cf U+FFF9 e il messaggio dell'errore del filtro (V-1 e V-2 del bot). Poi riallineata a main 56ea462f (#481), poi a 653de276 (#480) e a 5c90f36a (#485), e dopo il bot su 20fda423, la riga di una lezione toglie anche Cn e i caratteri vuoti.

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
- **Fetta 9 — Verdetti su 1ebe418b**: `FATTA` (702218d7, review #991-LEZ e #992-LEZ).
  - V-1 MEDIA della verifica esterna (https://github.com/Gasss23/Gas/pull/483#issuecomment-7815761375): le emoji col selettore U+FE0F, come «⚠️», erano rifiutate. È una regressione della #483 stessa: ora un selettore di presentazione dopo un simbolo So non vietato si accetta. Lo restringe così la R-991LEZ-1: dopo una lettera ogni carattere potrebbe portare un bit nascosto.
  - Bot V-1 BASSA: caso U+FFF9 (Cf fuori dagli intervalli) in T68t2. Bot V-2 COSMETICA: messaggio dell'errore del filtro corretto.
- **Fetta 10 — Riallineamento a main 56ea462f** (#481 R6, gas.py/store.py/test fusi da soli): `FATTA`, review #993-LEZ-merge, kernel 1392/0 sull'albero fuso.
- **Fetta 11 — Verdetti su 20fda423**: `FATTA` (68f1a4a9, review #994-LEZ con riserva sul test, #995-LEZ APPROVATO).
  - Bot V-1 BASSA: `_lezione_una_riga` non toglieva Cn né i caratteri vuoti, quindi una lezione vecchia con U+3164 non era doppione di quella pulita. Ora li toglie, compreso il selettore dell'emoji: nel prompt non resta il bit per simbolo (V-2 BASSA della seconda verifica esterna).
  - Bot V-2 COSMETICA (documenti vecchi dopo 702218d7): report, §7 e descrizione della PR allineati.
  - Seconda verifica esterna V-1 MEDIA (PR in conflitto con main): chiusa dal riallineamento a 56ea462f.
- **Fetta 12 — Riallineamento a main 653de276** (#480, macchina del bot: file arrivati solo da main): `FATTA`, review #996-LEZ-merge, kernel 1393/0 sull'albero fuso. Chiude la V-1 MEDIA della terza verifica esterna (PR di nuovo in conflitto con main) e la cosmetica del bot su 1e24d3fd (§7 che si contraddiceva).
- **Fetta 13 — Ultimo riallineamento a main 5c90f36a** (#485, macchina del bot: file arrivati solo da main; M1: main non si muove più fino al merge della #483): `FATTA`, review #997-LEZ-merge. Bot su 36e8d8c7: V-1 BASSA (il canale per simbolo So è circa 1,6 bit, non 1) e V-2 COSMETICA (numeri dei test tra i documenti): corretti nei documenti e nella descrizione della PR.
- **Fetta 8 — Riallineamento a main e492bfbf** (#479 mergiata, #482, #486): `FATTA`, review #990-LEZ-merge. Stato: quello di main con la sola riga della #483 (richiesta di M1).

---

## §2 GIT DIFF --STAT (sessione)

```
 .claude/agents/memoria_revisore.md |  12 ++++++++
 gas.py                             |  27 +++++++++++++-----
 modules/memory/store.py            |  66 +++++++++++++++++++++++++++++++++++++------
 modules/telegram/bot.py            |  24 ++++++++++++++--
 reports/diff_sessione.md           |  29 +++++++++----------
 reports/handoff.md                 | n/d
 reports/stato_progetto.md          |   2 +-
 reports/ultimo_report.md           |  84 ++++++++++++++++++++++--------------------------------
 tests/conftest.py                  |   2 ++
 tests/test_unit_kernel.py          |  87 +++++++++++++++++++++++++++++++++++++++++++++++---------
 tests/test_unit_telegram_voce.py   |  21 +++++++++++++-
```

NB: regola «n/d» (decisione dell'operatore, 2026-10-24). La riga di `reports/handoff.md` dice `n/d` e manca la riga di totale. La base è 5c90f36a, il merge-base con main dopo l'ultimo riallineamento.

## §3 GIT LOG --ONELINE (sessione)

```
f2c79a93 Merge origin/main 5c90f36a (#485) nel ramo della #483: file del bot da main, stato di main con la sola riga della #483, memoria unita; report del ramo (review #997-LEZ-merge)
36e8d8c7 docs(fine-task): report e handoff della PR #483 dopo il riallineamento a main 653de276 (#480, review #996) e i verdetti su 1e24d3fd
9f7ff754 Merge origin/main 653de276 (#480) nel ramo della #483: file del bot da main, stato di main con la sola riga della #483, memoria unita; report del ramo (review #996-LEZ-merge, kernel 1393/0)
1e24d3fd docs(fine-task): report e handoff della PR #483 dopo il riallineamento a main 56ea462f e i verdetti su 20fda423 (review #993-#995)
68f1a4a9 fix: la riga di una lezione toglie anche Cn e i caratteri vuoti, compreso il selettore dell'emoji (bot su 20fda423 V-1, #483)
66220fe1 Merge origin/main 56ea462f (#481 R6) nel ramo della #483: codice fuso da solo, stato di main con la sola riga della #483, memoria unita; report del ramo (review #993-LEZ-merge, kernel 1392/0)
20fda423 docs(fine-task): report e handoff della PR #483 dopo i verdetti su 1ebe418b (review #991 e #992)
702218d7 fix: emoji col selettore di presentazione dopo un simbolo di nuovo accettate nelle lezioni (ve #483 V-1, R-991LEZ-1); caso Cf U+FFF9 e messaggio dell'errore del filtro (bot su 1ebe418b V-1, V-2)
1ebe418b docs(fine-task): report e handoff della PR #483 riallineata a main e492bfbf dopo il merge della #479 (review #990)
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

### Review #991-LEZ (APPROVATO CON RISERVE, diff poi corretto e committato con la #992 in 702218d7, sha256 a34f266d)

## VERDETTO: APPROVATO CON RISERVE

Review #991-LEZ: V-1 MEDIA della verifica esterna su 1ebe418b (#483).
- Diff staged su claude/riserve-lezioni-472 sopra 1ebe418b: 3 file, +52/−13. Lo sha256 è a34f266d (a34f266d0c250f14f8a3a915419f9883bf1b3b31a7ff536a7254cd47da338624), uguale all'inizio e alla fine della review.
- Il numero #991 è libero su origin/main.
- Letture obbligatorie: CLAUDE.md §5 in contesto; coda della memoria (#988, #989).
- Harness da T68t a T68v (T68t3 compreso) preso dall'indice: 17 PASS, 0 FAIL.

**Elementi esaminati**
- `modules/memory/store.py:107` e `modules/memory/store.py:111` — `selettore_emoji_ammesso`. Rischio: la MEDIA, cioè «⚠️» rifiutata. Esito: **ok, la MEDIA è chiusa**.
  - ⚠️, ✔️ e ❤️ vengono accettate.
  - In testa, dopo uno spazio, ripetuto o dopo un carattere vietato il selettore resta rifiutato.
  - Niente ricorsione infinita: con `prima=""` la seconda chiamata si ferma su `bool("")`.
- `modules/memory/store.py:1725` e `gas.py:140` — il carattere precedente passato sia al rifiuto sia alla lista. Esito: **ok**: le due regole sono le stesse.
- `tests/test_unit_kernel.py:4583` e `tests/test_unit_kernel.py:4587` — T68t3. Rischio: la tua domanda, cioè se il selettore ammesso apra un modo di nascondere testo (§5.4). Esito: **riserva R-991LEZ-1**.

**R-991LEZ-1 BASSA — sì, si apre un canale nascosto, piccolo ma reale.**
- L'eccezione vale dopo QUALSIASI carattere visibile, anche una lettera. Quindi ogni lettera può portare un bit invisibile: FE0E, FE0F o niente.
- Sonda: «rispondi sempre in breve» con un selettore dopo ogni lettera viene ACCETTATA. I selettori sono 21; `gas lezioni lista` non mostra nessun codice; `_lezione_una_riga` li lascia nel pin.
- È proprio il «nascondere all'operatore quello che approva» che la §5.4 voleva evitare. Il rischio è piccolo (1 bit per lettera, poco leggibile per un modello), ma la porta è aperta e il test la fissa: il caso «testo\ufe0e» di `tests/test_unit_kernel.py:4587` è una lettera, non un'emoji.
- Correzione provata: ammettere il selettore solo dopo un simbolo, cioè `unicodedata.category(prima) == "So"` (⚠ ✔ ❤ ♥ ☀ sono tutti So).
  - Con questa variante l'harness fallisce SOLO su «testo\ufe0e»: tutte le emoji vere passano.
  - Va tolto quel caso dalle accettate e messo tra le rifiutate.
  - Limite da dichiarare: i keycap «1️⃣», dove il carattere prima è una cifra, verrebbero rifiutati.

**Rischi esplicitamente esclusi (non verificati)**
- La suite completa del kernel (1377/0) e il tuo harness dei mutanti sono dati tuoi: io ho eseguito solo l'harness da T68t a T68v e la sonda.
- Se un modello legga davvero un messaggio codificato così non l'ho provato: la riserva sta sul fatto che l'operatore non lo vede, non sull'attacco provato.

Memoria: riga #991-LEZ e 1 lezione (un'eccezione che riammette un carattere invisibile va misurata come canale nascosto) aggiunte al working tree di `/home/user/Gas/.claude/agents/memoria_revisore.md` (+2/−0). NON sono salvate in git: vanno nel tuo commit di fine-task. L'indice non è stato toccato.

### Review #992-LEZ (APPROVATO, 702218d7, sha256 81892e59)

## VERDETTO: APPROVATO

Review #992-LEZ: R-991LEZ-1 e V-1/V-2 del bot su 1ebe418b.
- Diff staged su claude/riserve-lezioni-472 sopra 1ebe418b, che comprende anche il diff della #991: 4 file, +61/−15. Lo sha256 è 81892e59 (81892e594574cf7b077bdfa793a2fad2cfbbace9b35c69e4f23416077e0e19d9), uguale all'inizio e alla fine della review.
- Il numero #992 è libero su origin/main.
- Letture obbligatorie: CLAUDE.md §5 in contesto; coda della memoria (#991).
- Prove sull'indice:
  - harness da T68t a T68v: 17 PASS, 0 FAIL;
  - T78p estratto da solo: PASS;
  - `tests/test_unit_telegram_voce.py`: 86 passed.
- Mutanti: 4 uccisi su 4.

**Elementi esaminati**
- `modules/memory/store.py:108` e `modules/memory/store.py:114` — il selettore è ammesso solo dopo un simbolo So non vietato. Rischio: R-991LEZ-1, il bit nascosto per lettera. Esito: **ok, chiusa**.
  - «testo\ufe0e» ora è rifiutato.
  - Il mutante «senza So», cioè la politica della #991, viene ucciso da `tests/test_unit_kernel.py:4593`. Uccisi anche «So senza "prima non vietato"» (caso U+2800 + FE0F) e «tutti i VS ammessi» (caso «⚠\ufe00»).
  - Il canale che resta è al massimo un bit per simbolo So: trascurabile. I limiti dichiarati nel commento (ZWJ, keycap, ‼️, ↔️) sono corretti.
- `tests/test_unit_kernel.py:4564` — U+FFF9, un Cf che sta fuori dagli intervalli dei vuoti. Rischio: V-1 del bot. Esito: **ok**. Il mutante «Cf tolto da CATEGORIE_VIETATE_LEZIONE» ora viene ucciso da T68t2.
- `modules/telegram/bot.py:123` — il messaggio dell'errore del filtro ora corrisponde al comportamento. Rischio: V-2 del bot. Esito: **ok**. Cambia solo il testo e T78p resta verde.

**Rischi esplicitamente esclusi (non verificati)**
- La suite completa del kernel è in corso da te: va salvato in git solo con 0 FAIL.
- Il tuo harness dei mutanti sullo store non l'ho rilanciato: ho rifatto i mutanti principali con l'harness del kernel.
- La resa di «☀︎» e «⚠️» nel terminale del Mac non l'ho provata.

Memoria: riga #992-LEZ aggiunta al working tree di `/home/user/Gas/.claude/agents/memoria_revisore.md`. Nel working tree ci sono +3 righe rispetto all'indice: le 2 della #991 e questa. NON sono salvate in git: vanno nel tuo commit di fine-task. L'indice non è stato toccato.

### Review #993-LEZ-merge (APPROVATO, merge 66220fe1 di main 56ea462f, sha256 1b8c43e8)

## VERDETTO: APPROVATO

Review #993-LEZ-merge: merge in corso di origin/main 56ea462f (#481 R6) dentro claude/riserve-lezioni-472.
- PR #483, HEAD 20fda423, base e492bfbf.
- Diff staged: 5 file, +326/−47. Lo sha256 è 1b8c43e8 (1b8c43e8aca1e3b1b45a5686588bd0616717bd00cc0cf6c490ea20129df66f43), uguale all'inizio e alla fine della review.
- Il numero #993 è libero su origin/main.
- Letture obbligatorie: CLAUDE.md in contesto; stato e memoria letti nell'indice.

**Elementi esaminati**
- `gas.py:1`, `modules/memory/store.py:1` e `tests/test_unit_kernel.py:1` — toccati da entrambi i lati. Rischio: una fusione automatica giusta come testo ma che si incrocia nel significato. Esito: **ok, nessuna interazione**.
  - Per tutti e tre, `git merge-file` a tre vie è pulito e uguale byte per byte all'indice.
  - La #481 tocca:
    - in gas.py, il pin del diario (`_riga_diario_pin`, `_chiave_diario`, `_TIPO_TOOL_RISERVATO`, metodi di `GasKernel`);
    - in store.py, il segno `non_fidato` dei contatti (UPDATE su `id` o `chiave_norm`).
  - La #483 tocca solo le lezioni: `_lezione_visibile`, categorie, selettori, `aggiungi_lezione`.
  - L'unico nome in comune è `_sanitize_memory_text`: la #481 lo usa e la #483 non lo cambia.
  - Nessun id di check del kernel in comune: 8 nuovi della #481, 4 della #483.
- `modules/telegram/bot.py:123`, `tests/conftest.py:57` e `tests/test_unit_telegram_voce.py:665` — i file del solo ramo. Esito: **ok**. Identici a HEAD.
- I report di sessione sono quelli di HEAD (regola 3). 0 voci non risolte e 0 marcatori.
- `.claude/agents/memoria_revisore.md:1` — memoria. Esito: **ok**.
  - L'indice è esattamente HEAD + main − base.
  - Rispetto a main aggiunge le righe da #988 a #992 e la lezione della #991. I caratteri U+2028 sono 3 su main e 3 nell'indice.
- `reports/stato_progetto.md:1` — stato. Esito: **ok**. Rispetto a main cambia la sola riga della #483.

**Rischi esplicitamente esclusi (non verificati)**
- La suite del kernel sull'albero fuso è in corso da te: va salvato in git solo con il RIEPILOGO a 0 FAIL. Non ho rilanciato test: i due lati toccano parti disgiunte e i blob coincidono col merge a tre vie.
- Il contenuto della #481 è stato revisionato nella sua PR.

Memoria: riga #993-LEZ-merge aggiunta al working tree di `/home/user/Gas/.claude/agents/memoria_revisore.md` (+1/−0). NON è salvata in git (merge in corso): va nel tuo commit di fine-task. L'indice non è stato toccato.

### Review #994-LEZ (APPROVATO CON RISERVE, diff poi corretto e committato con la #995 in 68f1a4a9, sha256 b164650e)

## VERDETTO: APPROVATO CON RISERVE

Review #994-LEZ: V-1 BASSA del bot su 20fda423 (#483).
- Diff staged su claude/riserve-lezioni-472 sopra 66220fe1: 2 file, +13/−3. Lo sha256 è b164650e (b164650e3c731d2274c548e43459f2d9573c6fdc190c8f59cf39f656080eda86), uguale all'inizio e alla fine della review.
- Il numero #994 è libero su origin/main.
- Letture obbligatorie: CLAUDE.md in contesto; coda della memoria (#988–#993).
- Harness del blocco T80 intero, preso dall'indice: 62 PASS, 0 FAIL.

**Elementi esaminati**
- `gas.py:112` e `gas.py:128` — `_lezione_una_riga` toglie anche i Cn e i caratteri vuoti, compreso il selettore di un'emoji. Rischio: V-1, e il bit per simbolo che arriva nel prompt. Esito: **ok nel codice**.
  - Gli usi sono solo nelle lezioni: pin (`gas.py:5084`), riflessione (`gas.py:5306`), doppioni (da `gas.py:5428` a `gas.py:5451`).
  - La lezione nel DB e `gas lezioni lista` restano invariate.
  - `_carattere_vuoto_lezione` era già importato.
- `tests/test_unit_kernel.py:10121` — T80lz6. Rischio: un test che non fissa davvero il Cn. Esito: **riserva R-994LEZ-1**.
  - Il mutante «senza i vuoti» viene ucciso.

**R-994LEZ-1 BASSA (test)**: il mutante «senza Cn» SOPRAVVIVE (62/0), al contrario di quanto mi hai scritto.
- U+2065 è Cn ma sta anche nell'intervallo 2060–206F dei vuoti, quindi lo toglie l'altro ramo.
- Un mutante va eseguito sul codice mutato, non verificato solo sul valore atteso.
- Correzione di un carattere: nel caso di T80lz6 usare U+0378 (Cn fuori dagli intervalli, come già in T68t2), cioè `"a\u0378b\u3164c\u2800d \u26a0\ufe0f e"` con lo stesso atteso `"abcd \u26a0 e"`.
- Lo sha cambia, quindi serve una nuova review: una riga, si chiude in fretta.

**Rischi esplicitamente esclusi (non verificati)**
- La suite completa del kernel è in corso da te.
- Togliere i selettori mongoli e Khmer cambia la resa, non il significato: per l'uso di Gas (italiano) non l'ho provato con testi veri in quelle lingue.

Memoria: riga #994-LEZ e 1 lezione (il carattere scelto per provare una regola non deve essere preso anche da un'altra) aggiunte al working tree di `/home/user/Gas/.claude/agents/memoria_revisore.md`. Nel working tree ci sono +3 righe rispetto all'indice: la #993 e le 2 di questa review. NON sono salvate in git: vanno nel tuo commit di fine-task. L'indice non è stato toccato.

### Review #995-LEZ (APPROVATO, 68f1a4a9, sha256 8ab2d1f9)

## VERDETTO: APPROVATO

Review #995-LEZ: R-994LEZ-1.
- Diff staged su claude/riserve-lezioni-472 sopra 66220fe1: 2 file, +13/−3. Lo sha256 è 8ab2d1f9 (8ab2d1f910ac284c5262ec0df20a0bc4e4614ddad983e1950ce8dbb3a22a69a9), uguale all'inizio e alla fine della review.
- Il numero #995 è libero su origin/main.
- Letture obbligatorie: CLAUDE.md in contesto; coda della memoria (#994).

**Elementi esaminati**
- `tests/test_unit_kernel.py:10122` — T80lz6 usa ora U+0378, un Cn che sta fuori dagli intervalli dei vuoti, con lo stesso atteso «abcd ⚠ e». Rischio: R-994LEZ-1. Esito: **ok, chiusa**.
  - Rispetto all'indice della #994 cambiano solo queste due righe del test.
- `gas.py:112` e `gas.py:128` — il codice di `_lezione_una_riga`. Esito: **ok**. Identico a quello già esaminato nella #994.
- Harness del blocco T80 intero, preso dall'indice: 62 PASS, 0 FAIL.
- Mutanti ESEGUITI sul codice mutato: «senza Cn» ora viene ucciso, «senza i vuoti» viene ucciso. 2 su 2.

**Rischi esplicitamente esclusi (non verificati)**
- La suite completa del kernel col carattere nuovo è in corso da te: va salvato in git solo con 0 FAIL. Con U+2065 hai avuto 1393/0.
- Il tuo `mut80lz6.py` non l'ho rilanciato: ho rifatto io gli stessi due mutanti con l'harness del kernel.

Memoria: riga #995-LEZ aggiunta al working tree di `/home/user/Gas/.claude/agents/memoria_revisore.md`. Nel working tree ci sono +4 righe rispetto all'indice: #993, #994 con la sua lezione, e #995. NON sono salvate in git: vanno nel tuo commit di fine-task. L'indice non è stato toccato.

### Review #996-LEZ-merge (APPROVATO, merge 9f7ff754 di main 653de276, sha256 68f3d260)

## VERDETTO: APPROVATO

Review #996-LEZ-merge: merge in corso di origin/main 653de276 (#480, bot di verifica) dentro claude/riserve-lezioni-472.
- PR #483, HEAD 1e24d3fd, base 56ea462f.
- Diff staged: 7 file, +309/−49. Lo sha256 è 68f3d260 (68f3d260b955012a4a3cd0397025c2cae72361453acb620fc103d0aa5067e7bf), uguale all'inizio e alla fine della review.
- Il numero #996 è libero su origin/main.
- Letture obbligatorie: CLAUDE.md in contesto; stato e memoria letti nell'indice.

**Elementi esaminati**
- `scripts/bot_esito.py:57` e `tests/test_unit_verifica_bot.py:20` — i file della #480, arrivati solo da main. Esito: **ok**.
  - Identici a 653de276, come `.github/workflows/verifica-bot.yml`, `tests/dati_verifica_bot/verdetto_479_032a780e.txt` e `reports/bacheca.md`.
- `gas.py:112`, `modules/memory/store.py:114`, `modules/telegram/bot.py:123`, `tests/conftest.py:57`, `tests/test_unit_kernel.py:10122` e `tests/test_unit_telegram_voce.py:665` — i file del solo ramo. Esito: **ok**. Identici a HEAD.
- I report di sessione sono quelli di HEAD (regola 3). 0 voci non risolte e 0 marcatori.
- `.claude/agents/memoria_revisore.md:1` — memoria. Esito: **ok**.
  - L'indice è esattamente HEAD + main − base.
  - Rispetto a main aggiunge le righe da #988 a #995 e le due lezioni. I caratteri U+2028 sono 3 su main e 3 nell'indice.
- `reports/stato_progetto.md:1` — stato. Esito: **ok**. Rispetto a main cambia la sola riga della #483.

**Risposta alla tua domanda: la #480 e la #483 non si toccano.**
- `scripts/bot_esito.py` importa solo la libreria standard; `tests/test_unit_verifica_bot.py` importa solo `bot_esito` e `yaml`. Nessuno dei due carica gas.py, store.py o il bot Telegram.
- La #480 non cambia `MACCHINA_BOT` (`scripts/bot_esito.py:57`), e nessun file della #483 vi rientra: il check del bot sulla #483 non diventa neutral.
- La fixture autouse di `tests/conftest.py` vale anche per i test del bot di verifica, ma non fa niente se il modulo del bot Telegram non è caricato.

**Rischi esplicitamente esclusi (non verificati)**
- Le suite sull'indice (1435 passed) sono un dato tuo e il kernel è in corso da te: va salvato in git solo con 0 FAIL.
- Il contenuto della #480 è stato revisionato nella sua PR (chat BOT).

Memoria: riga #996-LEZ-merge aggiunta al working tree di `/home/user/Gas/.claude/agents/memoria_revisore.md` (+1/−0). NON è salvata in git (merge in corso): va nel tuo commit di fine-task. L'indice non è stato toccato.

### Review #997-LEZ-merge (APPROVATO, merge f2c79a93 di main 5c90f36a, sha256 f26e79c9)

## VERDETTO: APPROVATO

Review #997-LEZ-merge: merge in corso di origin/main 5c90f36a (#485, bot di verifica) dentro claude/riserve-lezioni-472.
- PR #483, HEAD 36e8d8c7, base 653de276.
- Diff staged: 5 file, +100/−4. Lo sha256 è f26e79c9 (f26e79c99730abcd26e105d2b86c90c9651238378119446513c6ea64efb635b1), uguale all'inizio e alla fine della review.
- Il numero #997 è libero su origin/main.
- Letture obbligatorie: CLAUDE.md in contesto; stato e memoria letti nell'indice.

**Elementi esaminati**
- `scripts/bot_esito.py:29` e `tests/test_unit_verifica_bot.py:20` — i file della #485, arrivati solo da main, insieme a `.github/workflows/verifica-bot.yml`. Esito: **ok**.
  - Identici a 5c90f36a.
  - `bot_esito.py` importa solo la libreria standard.
  - La #485 non tocca `MACCHINA_BOT`, né nomi di conftest, Telegram o memoria (grep sulla sua diff: 0 righe).
- `gas.py:112`, `modules/memory/store.py:114`, `modules/telegram/bot.py:123`, `tests/conftest.py:57`, `tests/test_unit_kernel.py:10122` e `tests/test_unit_telegram_voce.py:665` — i file del solo ramo. Esito: **ok**. Identici a HEAD.
- I report di sessione sono quelli di HEAD (regola 3). 0 voci non risolte e 0 marcatori.
- `.claude/agents/memoria_revisore.md:1` — memoria. Esito: **ok**.
  - L'indice è esattamente HEAD + main − base: 11 righe in più rispetto a main, cioè #988–#996 con le due lezioni.
  - I caratteri U+2028 sono 3 su main e 3 nell'indice.
- `reports/stato_progetto.md:1` — stato. Esito: **ok**. Rispetto a main cambia la sola riga della #483.

**Kernel**: sono d'accordo a non rilanciarlo. La #485 tocca solo la macchina del bot (scripts/, workflow, test del bot), che il kernel non carica. I file del motore sono identici a quelli su cui hai avuto 1393/0.

**Rischi esplicitamente esclusi (non verificati)**
- Le suite sull'indice (1487 passed) sono un dato tuo: non le ho rilanciate.
- Il contenuto della #485 è stato revisionato nella sua PR (chat BOT).

Memoria: riga #997-LEZ-merge aggiunta al working tree di `/home/user/Gas/.claude/agents/memoria_revisore.md` (+1/−0). NON è salvata in git (merge in corso): va nel tuo commit di fine-task. L'indice non è stato toccato.

## §5 DELTA TEST DEL MOTORE

- `tests/test_unit_kernel.py`: T68t2 nuovo, con 5 check e i casi rinforzati; T68w2 con U+0001; T68v spostato.

```
=== RIEPILOGO: 1374 PASS, 0 FAIL ===
```

- Notte + backup cifrato + telegram_voce nella stessa sessione: `434 passed`.
- Su 7aa59b3b (fix della V-1 del bot su eb3d8bb2): `tests/test_unit_kernel.py` di nuovo `=== RIEPILOGO: 1374 PASS, 0 FAIL ===` (T78p compreso); `tests/test_unit_telegram_voce.py` da 85 a 86 test, `86 passed`; mutante «riga del fix tolta» → il test nuovo fallisce.
- Sul merge 5d7d31c9 (main e492bfbf con #482): `tests/test_unit_kernel.py` `=== RIEPILOGO: 1374 PASS, 0 FAIL ===`; backup cifrato + notte + telegram_voce `446 passed`.
- Su 702218d7 (emoji, U+FFF9, messaggio del filtro): `tests/test_unit_kernel.py` `=== RIEPILOGO: 1377 PASS, 0 FAIL ===` (1374 + 3 check di T68t3); `tests/test_unit_telegram_voce.py` `86 passed`; mutanti su `selettore_emoji_ammesso` e «Cf tolto»: 5 su 5 uccisi.
- Sul merge 66220fe1 (main 56ea462f, #481): `tests/test_unit_kernel.py` `=== RIEPILOGO: 1392 PASS, 0 FAIL ===`.
- Su 68f1a4a9 (riga della lezione senza Cn e vuoti, T80lz6 con U+0378): `=== RIEPILOGO: 1393 PASS, 0 FAIL ===`; mutanti «senza Cn» e «senza vuoti» eseguiti sul codice mutato: 2 su 2 uccisi (con U+2065, che sta anche tra i vuoti, «senza Cn» sopravviveva: R-994LEZ-1).
- Sul merge 9f7ff754 (main 653de276, #480): `tests/test_unit_kernel.py` `=== RIEPILOGO: 1393 PASS, 0 FAIL ===`; verifica_bot + telegram_voce + notte + backup cifrato `1435 passed`.
- Sul merge f2c79a93 (main 5c90f36a, #485): verifica_bot + telegram_voce + notte + backup cifrato `1487 passed`; kernel non rilanciato (la #485 tocca solo la macchina del bot; motore identico a quello del 1393/0, d'accordo il revisore #997).
- La suite voce intera come in CI non è stata rilanciata per questa fetta. Il bot cambia solo nel ramo d'errore del filtro, provato da telegram_voce; la suite voce intera dava `612 passed` sulla #479.

## §6 STATO CI

Run del ramo al momento della scrittura (`gh api …/actions/runs?branch=claude/riserve-lezioni-472`):

```
50129122223	verifica-bot	completed/success	36e8d8c7
50129115063	CI	in_progress/null	36e8d8c7
50127672967	verifica-bot	completed/success	1e24d3fd
50127665431	CI	completed/success	1e24d3fd
```

Mappatura commit → run:
- `cf48517b`: CI 49612527652 failure (`handoff-check` prima dell'handoff, atteso); bot saltato (bozza, senza etichetta).
- `f91a9e71` (fine-task precedente): CI 49612857554 success; bot saltato.
- `7aa59b3b` (fix V-1 del bot su eb3d8bb2): CI 49641145098 success; bot saltato.
- `9df0647b` (fine-task precedente): CI 49643329192 success; bot saltato.
- `5d7d31c9` (merge di main e492bfbf): nessuna run propria, pushato con 1ebe418b.
- `1ebe418b` (fine-task del riallineamento): CI 50121389988 success; workflow del bot 50121414385 success, check `verifica-bot` success (APPROVATO CON RISERVE: V-1 BASSA, V-2 COSMETICA, chiuse in 702218d7); le altre due run del bot sullo stesso SHA sono saltata e annullata (etichetta e bozza tolta).
- `702218d7` (fix delle riserve su 1ebe418b): nessuna run propria, pushato con 20fda423.
- `20fda423` (fine-task): CI 50124365790 success; check `verifica-bot` 50124371328 success (APPROVATO CON RISERVE: V-1 BASSA e V-2 COSMETICA, chiuse in 68f1a4a9 e in questo commit di documenti).
- `66220fe1` (merge di main 56ea462f) e `68f1a4a9` (fix): nessuna run propria, pushati con 1e24d3fd.
- `1e24d3fd` (fine-task): CI 50127665431 in corso alla scrittura; check `verifica-bot` 50127672967 success (APPROVATO CON RISERVE, una COSMETICA: §7 che si contraddiceva, corretta qui).
- `1e24d3fd`: CI 50127665431 success.
- `9f7ff754` (merge di main 653de276): nessuna run propria, pushato con 36e8d8c7.
- `36e8d8c7` (fine-task): CI 50129115063 in corso alla scrittura; check `verifica-bot` 50129122223 success (APPROVATO CON RISERVE: V-1 BASSA e V-2 COSMETICA, corrette nei documenti di questo commit).
- `f2c79a93` (merge di main 5c90f36a): nessuna run propria, pushato insieme al commit di fine-task.
- Commit di fine-task (questo file): run non ancora disponibile alla scrittura dell'handoff.

## §7 RISERVE APERTE

- #988-LEZ, cosmetiche:
  - il mutante «senza U+FFA0» sopravvive (coperto dall'intervallo, non da un caso);
  - Cn dipende dalla versione Unicode di Python.
- Limiti dichiarati:
  - le emoji con ZWJ, i keycap («1️⃣») e i selettori dopo punteggiatura o simboli matematici («‼️», «↔️») sono rifiutati; l'errore li chiama «invisibili» anche se il simbolo si vede (cosmetica della seconda verifica esterna);
  - nel DB restano tre stati per simbolo So (nessun selettore, U+FE0E o U+FE0F: circa 1,6 bit, bot su 36e8d8c7 V-1): nel prompt e nei doppioni il selettore si toglie (68f1a4a9);
  - NBSP e U+3000 sono accettati.
- La #479 è mergiata: le sue riserve stanno nel suo handoff e nello stato.
- #989-LEZ-RETE, cosmetica: il mutante «`elif` diventa `if`» sopravvive (nessun test rinnova un avviso scaduto a tabella piena); il codice con `elif` è giusto.
- Verifica esterna su 1ebe418b (https://github.com/Gasss23/Gas/pull/483#issuecomment-7815761375), APPROVATO CON RISERVE:
  - V-1 MEDIA (emoji «⚠️» rifiutate): chiusa in 702218d7;
  - V-2 BASSA: un tab o un controllo in testa o in coda («ok\t») prima veniva tolto, ora è rifiutato. È il cambio voluto dalla V-3 del bot su 26084e2e (controllo prima dello strip), dichiarato qui;
  - V-3 BASSA: Cn dipende dalla versione Unicode del Python (qui 15.1); su un Python vecchio emoji recenti sarebbero rifiutate. Va controllato il Python del Mac e del VPS;
  - V-4 e V-5 COSMETICHE: mutanti già dichiarati (U+FFA0, «elif»), §6 senza la CI sul commit fissato.
- Bot su 1ebe418b: V-1 BASSA e V-2 COSMETICA chiuse in 702218d7.
- #992-LEZ, limiti dichiarati: selettori rifiutati dopo lettere, punteggiatura e simboli matematici (keycap «1️⃣», «‼️», «↔️»); resta al massimo un bit nascosto per simbolo So.
- Seconda verifica esterna su 20fda423 (https://github.com/Gasss23/Gas/pull/483#issuecomment-7816264907), APPROVATO CON RISERVE: V-1 MEDIA (PR in conflitto con main) chiusa dal riallineamento; V-2 BASSA (bit per simbolo So) tolto nel prompt, resta nel DB, dichiarato; V-3 BASSA (Cn e versione Unicode) come sopra; V-4 e V-5 COSMETICHE.
- Bot su 20fda423: V-1 BASSA chiusa in 68f1a4a9; V-2 COSMETICA chiusa in questo commit (report e descrizione della PR).
- #988-LEZ cosmetica «`_lezione_una_riga` non toglie i caratteri vuoti dalle lezioni vecchie»: chiusa in 68f1a4a9.
- Terza verifica esterna su 1e24d3fd (https://github.com/Gasss23/Gas/pull/483#issuecomment-7816694742), APPROVATO CON RISERVE:
  - V-1 MEDIA (di nuovo in conflitto con main): chiusa dal riallineamento a 653de276;
  - V-2 BASSA: U+1D159 (simbolo musicale «testa di nota nulla», So, che si vede vuoto) è ancora accettato. Il filtro va per categorie e intervalli e non è completo: limite dichiarato qui;
  - V-3 e V-4 BASSE: Cn e versione Unicode; il canale per simbolo So nel DB (già sopra, circa 1,6 bit e non 1);
  - V-5 COSMETICA: anche gli spazi sottili U+2009 e U+200A sono accettati, come NBSP e U+3000;
  - V-6 COSMETICA: §6 senza la CI sul commit fissato.
- Bot su 1e24d3fd: V-1 COSMETICA (§7 si contraddiceva) corretta qui.
- Bot su 36e8d8c7: V-1 BASSA (capacità del canale per simbolo So: tre stati, circa 1,6 bit) e V-2 COSMETICA (numeri dei test e data del report): corrette nei documenti.
- Nuovo giro del bot su questo push: esito a M1.

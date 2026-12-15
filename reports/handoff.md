# HANDOFF — Dossier di fine sessione

**Sessione:** 2026-12-15 — Lezioni: riserve della #472 (Cn e caratteri vuoti rifiutati e mostrati, controllo prima dello strip, codici in ordine di valore, T68v); errore del filtro di rete scritto una volta; etichetta della riserva sul tetto (PR #483, sotto-chat di M1). Ramo `claude/riserve-lezioni-472`, IMPILATO sulla #479 (4d41f1ca), non ancora mergiata: §2, §3 e §4 contengono anche i commit e i verdetti della #479.

---

## §0 DECISIONI UMANE RICHIESTE

1. Merge della PR #479 (https://github.com/Gasss23/Gas/pull/479), da fare prima.
2. Merge della PR #483 (https://github.com/Gasss23/Gas/pull/483), dopo la #479. Il numero e l'URL vengono dalla risposta JSON di `gh api -X POST repos/Gasss23/Gas/pulls`. È in bozza: dopo il merge della #479 la riallineo a main, tolgo la bozza, metto `verifica` e lancio la verifica esterna. Il merge lo fa M1, secondo CLAUDE.md §10.

---

## §1 SCOPE & ESITO FETTE

Scope dato da M1: l'etichetta della riserva sul tetto, la V-2 della verifica esterna sulla #478 e le riserve della #472.

- **Fetta 1 — Etichetta** (bot su 4d41f1ca V-1): `FATTA`.
- **Fetta 2 — Errore del filtro di rete scritto una volta** (V-2 della verifica esterna #478): `FATTA`.
- **Fetta 3 — Cn e caratteri vuoti rifiutati e mostrati** (bot su bef86f04 V-1, su 26084e2e V-2): `FATTA` (T68t2, T68v).
- **Fetta 4 — Controllo prima dello strip, codici in ordine di valore** (bot su 26084e2e V-3): `FATTA` (T68t2).
- **Fetta 5 — T68v in un blocco suo** (bot su bef86f04 V-3): `FATTA`.
- **Fetta 7 — Totale degli avvisi con un avviso scaduto che ricompare** (bot su eb3d8bb2 V-1, sulla #479): `FATTA` (review #989-LEZ-RETE, test nuovo in telegram_voce).
- **Fetta 6 — Etichetta `verifica` e verifica esterna**: `DEFERITA`. Si fanno dopo il merge della #479 e il riallineamento, altrimenti guarderebbero di nuovo tutta la #479.

---

## §2 GIT DIFF --STAT (sessione)

```
 .claude/agents/memoria_revisore.md |   9 +++++
 gas.py                             |  45 +++++++++++++++++-----
 modules/memory/store.py            |  48 +++++++++++++++++++-----
 modules/telegram/bot.py            |  44 ++++++++++++++++++----
 reports/bacheca.md                 |   2 +
 reports/diff_sessione.md           |  17 +++++----
 reports/handoff.md                 | n/d
 reports/stato_progetto.md          |  15 +++++---
 reports/ultimo_report.md           |  72 +++++++++++++----------------------
 tests/conftest.py                  |  18 +++++++++
 tests/test_unit_kernel.py          | 101 ++++++++++++++++++++++++++++++++++++++-----------
 tests/test_unit_notte.py           |   2 +
 tests/test_unit_telegram_voce.py   | 121 +++++++++++++++++++++++++++++++++++++++++++++++++++++++++--
```

NB: regola «n/d» (decisione dell'operatore, 2026-10-24). La riga di `reports/handoff.md` dice `n/d` e manca la riga di totale. La base è ffa92163, il merge-base con main. Siccome il ramo è impilato, qui ci sono anche i file della #479.

## §3 GIT LOG --ONELINE (sessione)

```
7aa59b3b fix: un avviso di rete scaduto che ricompare porta i tentativi di prima nel totale di _rete_tornata (bot su eb3d8bb2, #479 V-1)
f91a9e71 docs(fine-task): report e handoff della PR #483 (riserve della #472 e filtro di rete; impilata sulla #479)
cf48517b fix: riserve della #472 sulle lezioni (Cn e caratteri vuoti rifiutati e mostrati, controllo prima dello strip, codici in ordine di valore, T68v in un blocco suo); errore del filtro di rete scritto una volta (ve #478 V-2); etichetta della riserva sul tetto (bot su 4d41f1ca V-1)
4d41f1ca docs(fine-task): report e handoff finali della PR #479 (review #986 e #987, merge di main con #468)
0ddcb89b Merge di origin/main ffa92163 (#468) nel ramo della #479: stato con #468 tra le mergiate e i testi di main per #474, #478 e #472 più le chiusure della #479; bacheca e memoria unite; report del ramo (regola 3; solo documenti, fuori dal perimetro di review)
89f3cf19 docs(stato): #479 dopo le review #986 e #987 (tetto degli avvisi, contatore senza global), memoria del revisore
228ca4a5 fix: contatore dei tentativi persi come lista di un elemento, senza «global» nel modulo del bot (T78p, R-730-2)
120db7b8 fix: al tetto degli avvisi di rete prima uno scaduto senza taciuti, poi il più vecchio coi tentativi nel totale (ve #479 V-1 su 703db7fe); sys.path controllato nei test di run_bot (anche notte)
703db7fe docs(fine-task): report e handoff della PR #479 dopo il delta dei test e il merge di main (#477)
cad8569f Merge di origin/main d1297918 (#477) nel ramo della #479: stato con #477 e #478 tra le mergiate, #479 aperta coi verdetti su 032a780e; memoria unita; report del ramo (regola 3, review #985-LEZ-RETE-merge)
a2cf9abf test: il giro di run_bot nei test non lascia username né sys.path sporchi (bot #479 V-1); effetto dello sfratto al tetto dichiarato (ve #479 V-2)
032a780e docs(fine-task): report e handoff della PR #479 (riserve minori di lezioni e rete)
3dec2d3a fix: riserve minori di lezioni e rete (#478 V-1/V-2, bot #475 V-1, bot #474 V-1/V-2, ve #475 V-1)
```

NB: il commit di fine-task che contiene questo file non compare in questo log, per costruzione. Il suo hash è nel `git log` del branch dopo il push. Tutti i commit fino a 4d41f1ca sono della #479; quelli di questa fetta vengono dopo.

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

### Review della #479 (commit impilati sotto questa fetta)

#### Review #982-LEZ-RETE (APPROVATO, 3dec2d3a, sha256 75e5b73a)

## VERDETTO: APPROVATO

Review #982-LEZ-RETE: riserve minori di lezioni e rete.
- Diff staged su claude/riserve-minori-lez-rete-notte sopra 36049507: 5 file, +145/−26. Lo sha256 è 75e5b73a (75e5b73ad1e781b0faf83bc488a62448d471032334573fab11725fa2f81cd2c2), uguale all'inizio e alla fine della review.
- Letture obbligatorie: CLAUDE.md in contesto; stato_progetto («Riserve aperte»: righe 89, 129–130); coda della memoria. L'ultimo numero usato era #981-BOT, quindi questa è la #982.
- Prove sull'indice esportato:
  - harness da T68t a T68w2 più il blocco T80 intero: 66 PASS, 0 FAIL;
  - `tests/test_unit_telegram_voce.py`: 83 passed.
- Mutanti: 11 uccisi su 12.

**Elementi esaminati**
- `gas.py:125` e `gas.py:139` — `_lezione_visibile` col tetto, che taglia dopo l'espansione e solo tra un pezzo e l'altro. È usata da `gas.py:7981` per le lezioni scartate. Rischio: V-1 della verifica esterna #478. Esito: **ok**.
  - T80lz4 (`tests/test_unit_kernel.py:10028`) uccide quattro mutanti: «`>` diventa `>=`», «senza «…»», «stampa senza tetto» e «stampa col taglio vecchio».
- `gas.py:110` — `_lezione_una_riga` toglie anche i Cc che non sono spazi e i Cs; tab e NEL restano spazi. Rischio: V-1 del bot #475. Esito: **ok**.
  - T80lz5 (`tests/test_unit_kernel.py:10040`) uccide «senza Cc», «senza Cs» e «senza `isspace`».
  - Nel pin il testo passa comunque anche da `_sanitize_memory_text`.
- `modules/telegram/bot.py:131` — al tetto si toglie il più vecchio tra gli avvisi senza taciuti, e solo se non ce ne sono il più vecchio in assoluto. Rischio: V-2 della verifica esterna #478. Esito: **ok**.
  - `tests/test_unit_telegram_voce.py:766` uccide sia «il più vecchio in assoluto» sia «senza ripiego» (lista vuota: `min` solleva e il try del filtro la cattura).
  - Il limite dichiarato (si perde il conteggio quando tutti hanno taciuti) è scritto nel commento.
- `tests/test_unit_telegram_voce.py:700` — il test del giro ora è comportamentale: vero `_tg_post` e vero filtro, con urlopen e sleep sostituiti, quindi niente rete vera. Rischio: V-1 del bot #474. Esito: **ok**. Il mutante «`_rete_tornata()` non chiamata» viene ucciso.
- `tests/conftest.py:47` — fixture autouse che azzera `_avvisi_rete`. Rischio: V-2 del bot #474. Esito: **ok**. Il mutante «fixture tolta» sopravvive, ma è normale: è igiene contro l'ordine dei test, e la fixture `rete` azzera già nei test che contano.
- T31g: `available` atteso solo con numpy e fastembed presenti (`_np` e `_TextEmbedding` esistono in `modules/memory/vectors.py`). Esito: **ok**.

**Rischi esplicitamente esclusi (non verificati)**
- La suite completa del kernel (1369/0), la suite voce della CI (610) e i test della notte (279) sono dati tuoi: non li ho rilanciati.
- T31g in un ambiente con fastembed installato ma modello non scaricabile: `available` potrebbe essere False anche con `_attesa31g` True. Non provato.
- Il comportamento col bot vero sul Mac non l'ho visto.

**Memoria**: riga #982-LEZ-RETE aggiunta al working tree di `/home/user/Gas/.claude/agents/memoria_revisore.md` (+1/−0). Come mi hai chiesto, NON l'ho salvata in git: lancia `bash scripts/commit_memoria_revisore.sh` dopo il tuo commit del codice, oppure includila nel commit di fine-task. L'indice sotto review non è stato toccato.

#### Review #983-LEZ-RETE (APPROVATO, a2cf9abf, sha256 322bc63d)

## VERDETTO: APPROVATO

Review #983-LEZ-RETE: delta su 032a780e (PR #479).
- Diff staged su claude/riserve-minori-lez-rete-notte: 3 file, +20/−2. Lo sha256 è 322bc63d (322bc63d5e2b3b3ab0adf5c051484b23906a006182a604c1ece318443f3167b6), uguale all'inizio e alla fine della review.
- Letture obbligatorie: CLAUDE.md in contesto; coda della memoria. La #982 è già salvata a HEAD, quindi questa è la #983.
- `tests/test_unit_telegram_voce.py` + `tests/test_unit_notte.py` sull'indice esportato: 363 passed. Mutanti: 3 uccisi su 3.

**Elementi esaminati**
- `tests/conftest.py:57` — la fixture autouse rimette `_BOT_USERNAME` com'era a fine test. Rischio: V-1 del bot sulla #479. Esito: **ok**. Il mutante «restauro tolto» viene ucciso da `tests/test_unit_telegram_voce.py:742`.
- `tests/test_unit_telegram_voce.py:614` e `tests/test_unit_telegram_voce.py:724` — `sys.path` copiato nei due test che lanciano `run_bot`. Rischio: la radice lasciata in `sys.path`. Esito: **ok**.
  - `run_bot` fa `_sys.path.insert(0, …)` (`modules/telegram/bot.py:660`), con `_sys` che è lo stesso oggetto modulo `sys`, quindi la copia lo assorbe.
  - Uccisi sia «patch tolta nel giro» sia «patch tolta nel test Ctrl-C». Il secondo sporca `sys.path` prima del giro e la copia del giro lo conserverebbe.
- `modules/telegram/bot.py:130` — solo un commento che dichiara l'effetto dello sfratto al tetto. Rischio: V-2 della verifica esterna #479. Esito: **ok**. Il codice non cambia.

**Cosmetiche**
- Il test nuovo (`tests/test_unit_telegram_voce.py:742`) dipende dall'ordine del file: lanciato da solo passa a vuoto. Lo hai dichiarato.
- I due test della notte che lanciano `run_bot` (`tests/test_unit_notte.py:1294`, `tests/test_unit_notte.py:1561`) lasciano ancora la radice in `sys.path`: è un problema che c'era già, fuori dal perimetro del V-1.

**Rischi esplicitamente esclusi (non verificati)**
- La suite del kernel non l'ho rilanciata: gas.py non cambia e bot.py ha solo un commento.
- La suite voce della CI è tua ed è in corso.
- Il falso rosso del bot (`_RIGA_TITOLO` che legge «- Verifica esterna #478 V-1 (…): VERO» come titolo) riguarda la macchina del bot: non l'ho verificato.

**Memoria**: riga #983-LEZ-RETE aggiunta al working tree di `/home/user/Gas/.claude/agents/memoria_revisore.md` (+1/−0). NON l'ho salvata in git: come dici, va nel tuo commit di fine-task. L'indice sotto review non è stato toccato.

#### Review #985-LEZ-RETE-merge (APPROVATO, cad8569f, sha256 488b92be)

## VERDETTO: APPROVATO

Review #985-LEZ-RETE-merge: merge in corso di origin/main d1297918 (#477) dentro claude/riserve-minori-lez-rete-notte.
- PR #479, HEAD a2cf9abf, base 36049507.
- Diff staged: 4 file, +162/−24. Lo sha256 è 488b92be, uguale all'inizio e alla fine della review.
- Letture obbligatorie: CLAUDE.md in contesto; stato e memoria letti nell'indice.
- Numero: la chat R4 ha già usato #982–#984 col suffisso R4, quindi questa è la #985.

**Elementi esaminati**
- `modules/backup/cifrato.py:1` e `tests/test_unit_backup_cifrato.py:1` — arrivati solo da main (#477). Esito: **ok**. Identici a d1297918.
- `gas.py:110`, `modules/telegram/bot.py:131`, `tests/conftest.py:57`, `tests/test_unit_telegram_voce.py:742` e `tests/test_unit_kernel.py` — i file del solo ramo. Esito: **ok**. Identici a HEAD.
- I report di sessione sono quelli di HEAD (regola 3). 0 voci non risolte e 0 marcatori.
- `.claude/agents/memoria_revisore.md:1` — memoria. Esito: **ok**.
  - L'indice è uguale a HEAD + main − base, più la riga #983-LEZ-RETE che stava nel working tree; rispetto a main sono +2 righe.
  - I 3 caratteri U+2028 sono invariati.
- `reports/stato_progetto.md:1` — i 4 conflitti dello stato. Rischio: righe perse o inventate. Esito: **ok**.
  - Confronto a tre vie riga per riga: le righe perse e quelle nuove sono quelle dichiarate (intestazioni, #477 e #478 nelle mergiate, riga «Subito» del «Da fare sul Mac» unita, riga #478 di main aggiornata, riga #479 nuova).
  - La riga del ramo «Mergiata il 15-12» (#478) non c'è più, ma il suo contenuto resta altrove: #478 nell'elenco delle mergiate, `git pull` e riavvio del bot nella riga «Subito», riserve nella riga #478.
  - Nessuna riga della base è stata resuscitata.

**Cosmetiche**
- Tra le «PR aperte» manca la #480 (`claude/bot-riserve-minori`), aperta il 15-12 alle 17:15. GitHub (REST) dà come aperte 413, 468, 479 e 480.
- Lo stato è a 195 righe, contro le ~100 di CLAUDE.md §11.

**Rischi esplicitamente esclusi (non verificati)**
- I test sul merge (backup + voce + notte, 433 passed) sono un dato tuo: non li ho rilanciati. I file dei due lati sono identici a quelli già provati nelle loro review e non si toccano.
- Il contenuto della #477 è stato revisionato nelle review della chat R4.

**Nota sul gate**: il mio primo comando per scrivere la riga è stato bloccato dall'hook del gate, perché il testo conteneva la parola del salvataggio git (lezione già nota, #957). Ho verificato che non era partito nulla e l'ho rifatto. L'indice non è stato toccato.

Memoria: riga #985-LEZ-RETE-merge aggiunta al working tree di `/home/user/Gas/.claude/agents/memoria_revisore.md` (+1/−0). NON è salvata in git (merge in corso): come dici, va nel tuo commit di fine-task.

#### Review #986-LEZ-RETE (APPROVATO, 120db7b8, sha256 284092f6)

## VERDETTO: APPROVATO

Review #986-LEZ-RETE: delta su 703db7fe (PR #479).
- Diff staged su claude/riserve-minori-lez-rete-notte: 4 file, +55/−20. Lo sha256 è 284092f6 (284092f63ae943e10eaf3f9cc5c70c8943d97d23e51c68bc2a8d4b85ee37ef4c), uguale all'inizio e alla fine della review.
- Letture obbligatorie: CLAUDE.md in contesto; coda della memoria.
- Numero: #985 è la mia del merge; su main la chat R4 arriva a #984, quindi questa è la #986.
- `tests/test_unit_telegram_voce.py` + `tests/test_unit_notte.py` nella stessa sessione, sull'indice: 364 passed. Mutanti: 9 uccisi su 10.

**Elementi esaminati**
- `modules/telegram/bot.py:134` e `modules/telegram/bot.py:137` — la nuova politica al tetto. Rischio: V-1 della verifica esterna #479, che è una regressione della politica che io avevo approvato nella #982. Esito: **ok, chiusa**.
  - Al tetto esce prima un avviso con l'intervallo scaduto e senza taciuti; se non c'è, il più vecchio in assoluto.
  - In entrambi i casi i suoi tentativi (1 + taciuti) passano in `_avvisi_rete_persi`. Il totale di `_rete_tornata` resta quindi esatto; si perde solo il «(altre N volte)» dell'avviso tolto.
  - Tutto avviene sotto lock. `_tg_post` è invariato, quindi T78p non cambia.
  - Mutanti uccisi:
    - «senza scadenza», cioè la politica della #982;
    - «sempre il più vecchio»;
    - «`>=` diventa `>`»;
    - «persi non accumulati»;
    - «persi senza i taciuti».
- `modules/telegram/bot.py:152` — `_rete_tornata` somma e azzera i persi. Esito: **ok**. Uccisi «persi non sommati al ritorno» e «persi non azzerati al ritorno».
  - Uccido anche «conftest senza azzerare i persi» (3 failed): la fixture di `tests/conftest.py` serve davvero.
- `tests/test_unit_telegram_voce.py:614` e `tests/test_unit_telegram_voce.py:726` — il controllo su `sys.path` ora sta nei due test che lanciano `run_bot`. Esito: **ok**. L'oggetto vero viene preso PRIMA della copia e confrontato dopo il giro: il controllo è significativo e non dipende più dalle altre suite.
- `tests/test_unit_notte.py:1312` e `tests/test_unit_notte.py:1574` — la copia di `sys.path` nei due test della notte. Esito: **cosmetica**. Il mutante «notte senza copia» sopravvive: la cosmetica #983 è chiusa nel codice, ma nessun test la controlla più.

**Rischi esplicitamente esclusi (non verificati)**
- La suite del kernel non l'ho rilanciata: gas.py non cambia.
- La suite voce della CI è tua.
- Il comportamento col bot vero e la rete staccata sul Mac non l'ho provato.

Memoria: riga #986-LEZ-RETE e 1 lezione (una politica di sfratto al tetto va provata col caso peggiore, come quello che ha trovato la verifica esterna; io l'avevo mancato nella #982) aggiunte al working tree di `/home/user/Gas/.claude/agents/memoria_revisore.md` (+2/−0). NON sono salvate in git: come dici, vanno nel tuo commit di fine-task. L'indice sotto review non è stato toccato.

#### Review #987-LEZ-RETE (APPROVATO, 228ca4a5, sha256 3d7778b0)

## VERDETTO: APPROVATO

Review #987-LEZ-RETE: delta su 120db7b8 (PR #479).
- Diff staged su claude/riserve-minori-lez-rete-notte: 3 file, +9/−9. Lo sha256 è 3d7778b0 (3d7778b0d03f4a411f13ef6cf3a6d79c13d3b134ed58e29e78293aa76705256c), uguale all'inizio e alla fine della review.
- Letture obbligatorie: CLAUDE.md in contesto; coda della memoria.
- Numero: su main esiste già una #985-R4-merge e la mia ultima è #986, quindi questa è la #987.

**Elementi esaminati**
- `modules/telegram/bot.py:91`, `modules/telegram/bot.py:138` e `modules/telegram/bot.py:154` — il contatore dei tentativi persi diventa una lista di un elemento, `[0] += …` sotto lock, `[0] = 0` al ritorno, senza `global`. Rischio: T78p. Esito: **ok**.
  - T78p estratto ed eseguito da solo:
    - a HEAD (120db7b8, il codice che avevo approvato nella #986) FALLISCE con `('global', '_avvisi_rete_persi')`;
    - sull'indice PASSA.
  - `[0] +=` modifica un elemento della lista, non rilega il nome: R-730-2 è rispettata.
- `tests/conftest.py:57` e `tests/test_unit_telegram_voce.py:800` — azzeramento a `[0]` e confronti con `[1]` e `[0]`. Esito: **ok**.
  - Voce + notte sull'indice: 364 passed.
  - Mutanti uccisi, 3 su 3: «persi non accumulati», «persi non sommati al ritorno», «persi non azzerati».

**Ammissione**: il FAIL di T78p sulla #986 è una mia mancanza. Avevo già scritto la lezione dopo la #965 («lanciare le guardie statiche che seguono le chiamate») e non l'ho applicata. L'ho registrata come recidiva, con la regola resa esplicita: dopo qualsiasi modifica a `modules/telegram/bot.py`, T78p va lanciato prima del verdetto, perché R-730-2 controlla `global` e i nomi rilegati in tutto il modulo.

**Rischi esplicitamente esclusi (non verificati)**
- La suite completa del kernel (1369/0), quella di backup e la suite voce della CI sono dati tuoi. Io ho eseguito T78p da solo e voce + notte.

Memoria: riga #987-LEZ-RETE e la lezione sulla recidiva aggiunte al working tree di `/home/user/Gas/.claude/agents/memoria_revisore.md`. Nel working tree ci sono +4 righe rispetto all'indice: le 2 della #986, che a HEAD non risultano salvate, e le 2 di questa review. Non le ho salvate in git: vanno nel tuo commit di fine-task. L'indice sotto review non è stato toccato.

Il merge 0ddcb89b (main ffa92163, #468) tocca solo documenti fuori dal perimetro, quindi il revisore non è richiesto.

#### Review #989-LEZ-RETE (APPROVATO, 7aa59b3b, sha256 dd250972)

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

## §5 DELTA TEST DEL MOTORE

- `tests/test_unit_kernel.py`: T68t2 nuovo, con 5 check e i casi rinforzati; T68w2 con U+0001; T68v spostato.

```
=== RIEPILOGO: 1374 PASS, 0 FAIL ===
```

- Notte + backup cifrato + telegram_voce nella stessa sessione: `434 passed`.
- Su 7aa59b3b (fix della V-1 del bot su eb3d8bb2): `tests/test_unit_kernel.py` di nuovo `=== RIEPILOGO: 1374 PASS, 0 FAIL ===` (T78p compreso); `tests/test_unit_telegram_voce.py` da 85 a 86 test, `86 passed`; mutante «riga del fix tolta» → il test nuovo fallisce.
- La suite voce intera come in CI non è stata rilanciata per questa fetta. Il bot cambia solo nel ramo d'errore del filtro, provato da telegram_voce; la suite voce intera dava `612 passed` sulla #479.

## §6 STATO CI

Run del ramo al momento della scrittura (`gh api …/actions/runs?branch=claude/riserve-lezioni-472`):

```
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
- `7aa59b3b` (fix V-1 del bot su eb3d8bb2): CI 49641145098 in corso alla scrittura; bot saltato.
- I commit della #479, fino a 4d41f1ca: le loro run sono sulla #479. Il check `verifica-bot` è success su 4d41f1ca.
- Commit di fine-task (questo file): run non ancora disponibile alla scrittura dell'handoff.

## §7 RISERVE APERTE

- #988-LEZ, cosmetiche:
  - il mutante «senza U+FFA0» sopravvive (coperto dall'intervallo, non da un caso);
  - `_lezione_una_riga` non toglie i caratteri vuoti dalle lezioni vecchie;
  - Cn dipende dalla versione Unicode di Python.
- Limiti dichiarati:
  - le emoji col selettore di variante sono rifiutate;
  - NBSP e U+3000 sono accettati.
- La #479 e le sue riserve sono descritte nel suo handoff e nello stato.
- #989-LEZ-RETE, cosmetica: il mutante «`elif` diventa `if`» sopravvive (nessun test rinnova un avviso scaduto a tabella piena); il codice con `elif` è giusto.
- Verifica esterna ed etichetta `verifica`: rimandate al riallineamento dopo la #479.

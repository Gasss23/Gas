# HANDOFF — Dossier di fine sessione

**Sessione:** 2026-12-15 — Riserve minori di lezioni e rete dopo la #478 (PR #479, sotto-chat di M1): taglio delle scartate tra codici interi, doppioni con Cc/Cs, tetto degli avvisi (prima uno scaduto senza taciuti, poi il più vecchio coi tentativi nel totale, senza `global`), giro del bot provato davvero e senza sporcare username e `sys.path`, fixture degli avvisi, T31g. Merge di main d1297918 (#477), ffa92163 (#468) e d441e4d4 (#484). Ramo `claude/riserve-minori-lez-rete-notte`.

---

## §0 DECISIONI UMANE RICHIESTE

1. Merge della PR #479 (https://github.com/Gasss23/Gas/pull/479). Numero e URL presi dalla risposta JSON di `gh api -X POST repos/Gasss23/Gas/pulls`. Il merge lo fa M1, secondo CLAUDE.md §10.

---

## §1 SCOPE & ESITO FETTE

Scope dato da M1 dopo il merge della #478: le riserve minori aperte di lezioni, rete e notte (V-1 e V-2 della #478, più le altre BASSE e COSMETICHE di «Riserve aperte»).

- **Fetta 1 — Scartate tagliate a 80 caratteri visibili dopo i codici** (V-1 della verifica esterna #478): `FATTA` (T80lz4).
- **Fetta 2 — Tetto degli avvisi di rete** (V-2 della verifica esterna #478): `FATTA`.
  - La prima versione (#982) aveva una regressione, trovata dalla verifica esterna su 703db7fe (V-1): chiusa dalla #986.
  - La #986 usava un `global` vietato da T78p: corretto dalla #987.
- **Fetta 3 — Doppioni con Cc non spazi e Cs** (V-1 del bot su 9860afa3): `FATTA` (T80lz5).
- **Fetta 4 — Giro di `run_bot` provato davvero** (V-1 del bot su 35314194): `FATTA`.
- **Fetta 5 — `_avvisi_rete` azzerata per ogni test** (V-2 del bot su 35314194): `FATTA`.
- **Fetta 6 — Timeout del long-poll** (V-4 della verifica esterna #474): `FATTA`, dichiarati scelta voluta.
- **Fetta 7 — T31g secondo l'ambiente** (V-1 della verifica esterna #475): `FATTA`.
- **Fetta 8 — Username e `sys.path` rimessi dopo i test di `run_bot`** (V-1 del bot su 032a780e, cosmetica #983 per la notte): `FATTA`.
- **Fetta 9 — Merge di main**: `FATTA`.
  - d1297918 (#477): review #985-LEZ-RETE-merge.
  - ffa92163 (#468): solo documenti, fuori dal perimetro.
  - d441e4d4 (#484): solo documenti, fuori dal perimetro; conflitto nei report risolto a mano.
- **Fetta 10 — Limiti dichiarati della #472**: `SALTATA`. Sono limiti dichiarati: cambiarli è una scelta di comportamento.
- **Fetta 11 — Riserve «Notte #423 e CRM»**: `SALTATA`. Sono dell'area della chat CRM e non sono piccole.
- **Fetta 12 — Riserve della #472 aggiunte da main con la #468** (caratteri vuoti di altre categorie, `strip()`, ordine dei codici): `DEFERITA`. Sono arrivate a fetta in corso: proposte a M1 come fetta dopo.
- **Fetta 13 — Falso rosso del bot su 032a780e**: `SEGNALATO` in bacheca e a M1.

---

## §2 GIT DIFF --STAT (sessione)

```
 .claude/agents/memoria_revisore.md |   7 +++++++
 gas.py                             |  42 ++++++++++++++++++++++++++++++++----------
 modules/telegram/bot.py            |  23 ++++++++++++++++++-----
 reports/bacheca.md                 |   2 ++
 reports/diff_sessione.md           |  12 ++++++++++--
 reports/handoff.md                 | n/d
 reports/stato_progetto.md          |  15 +++++++++------
 reports/ultimo_report.md           |  63 ++++++++++++++++++++++++++++++++++++++++++++++++++++-----------
 tests/conftest.py                  |  16 ++++++++++++++++
 tests/test_unit_kernel.py          |  41 +++++++++++++++++++++++++++++++++--------
 tests/test_unit_notte.py           |   2 ++
 tests/test_unit_telegram_voce.py   | 102 ++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++----
```

NB: regola «n/d» (decisione dell'operatore, 2026-10-24). La riga di `reports/handoff.md` dice `n/d` e manca la riga di totale, perché il conteggio di questo file non si può misurare mentre lo si scrive. La base è d441e4d4, il merge-base con main dopo il merge della #484 nel ramo.

## §3 GIT LOG --ONELINE (sessione)

```
eb3d8bb2 docs(fine-task): report e handoff della PR #479 dopo il merge di main d441e4d4 (#484), verdetti su 4d41f1ca
f0e06a9b Merge origin/main (d441e4d4, #484) nel ramo della #479: solo report; stato unito a mano (#484 tra le mergiate, #485 tra le aperte)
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

NB: il commit di fine-task che contiene questo file non compare in questo log, per costruzione. Il suo hash è nel `git log` del branch dopo il push.

## §4 VERDETTO DEL REVISORE (per commit motore)

### Review #982-LEZ-RETE (APPROVATO, diff committato in 3dec2d3a, sha256 75e5b73a)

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

### Review #983-LEZ-RETE (APPROVATO, diff committato in a2cf9abf, sha256 322bc63d)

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

### Review #985-LEZ-RETE-merge (APPROVATO, merge committato in cad8569f, sha256 488b92be)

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

### Review #986-LEZ-RETE (APPROVATO, diff committato in 120db7b8, sha256 284092f6)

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

### Review #987-LEZ-RETE (APPROVATO, diff committato in 228ca4a5, sha256 3d7778b0)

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

Il merge 0ddcb89b (main ffa92163, #468) tocca solo documenti fuori dal perimetro (`reports/`, memoria del revisore), quindi il revisore non è richiesto. Lo stesso vale per il merge f0e06a9b (main d441e4d4, #484): solo `reports/stato_progetto.md` rispetto all'head precedente.

## §5 DELTA TEST DEL MOTORE

- `tests/test_unit_kernel.py` sul codice finale (contatore a lista, T78p verde). Su 120db7b8 era 1368/1, col T78p rosso per il `global`:

```
=== RIEPILOGO: 1369 PASS, 0 FAIL ===
exit=0
```

- Suite voce come in CI su 120db7b8: `612 passed in 335.71s`. Dopo cambia solo il tipo del contatore.
- `tests/test_unit_telegram_voce.py`: da 82 a 85 test, `85 passed`.
- Notte + backup cifrato + telegram_voce nella stessa sessione: `434 passed`.

## §6 STATO CI

Run del ramo al momento della scrittura (`gh api …/actions/runs?branch=claude/riserve-minori-lez-rete-notte`):

```
49637517541	verifica-bot	completed/success	eb3d8bb2
49637509691	CI	completed/success	eb3d8bb2
49607311857	verifica-bot	completed/success	4d41f1ca
49607301325	CI	completed/success	4d41f1ca
49601269962	verifica-bot	completed/success	703db7fe
49601258127	CI	completed/success	703db7fe
49597026550	verifica-bot	completed/success	032a780e
49597018927	CI	completed/success	032a780e
49596667331	verifica-bot	completed/cancelled	3dec2d3a
49596667210	verifica-bot	completed/cancelled	3dec2d3a
49596604825	CI	completed/failure	3dec2d3a
```

Mappatura commit → run:
- `3dec2d3a`: CI 49596604825 failure (`handoff-check` prima dell'handoff, atteso).
- `032a780e`: CI 49597018927 success; check `verifica-bot` failure per il falso rosso (bacheca 15-12).
- `703db7fe`: le run elencate su quello SHA. Il check `verifica-bot` è success, APPROVATA.
- `a2cf9abf`, `cad8569f`: nessuna run propria, pushati con 703db7fe.
- `120db7b8`, `228ca4a5`, `89f3cf19` e `0ddcb89b`: nessuna run propria, pushati con 4d41f1ca.
- `4d41f1ca`: CI 49607301325 success; check `verifica-bot` 49607311857 success (APPROVATO CON RISERVE, una BASSA).
- `f0e06a9b` (merge di main d441e4d4): nessuna run propria, pushato con eb3d8bb2.
- `eb3d8bb2`: CI 49637509691 success; workflow del bot 49637517541 success, ma il check `verifica-bot` è failure per il falso rosso «verdetto ambiguo» (bacheca).
- Commit di fine-task (questo file): run non ancora disponibile alla scrittura dell'handoff.

## §7 RISERVE APERTE

- Cosmetiche:
  - #982: il mutante «fixture tolta» sopravvive.
  - #983: il test sullo username dipende dall'ordine del file.
  - #986: nessun test controlla la copia di `sys.path` nei test della notte.
- Verifica esterna su 703db7fe (https://github.com/Gasss23/Gas/pull/479#issuecomment-7743664824):
  - V-1 chiusa (#986, #987);
  - V-2 BASSA: si perde solo il «(altre N volte)» dell'avviso tolto, limite dichiarato;
  - V-3 COSMETICA: T31g senza fastembed;
  - V-4 COSMETICA: ESC tolto in silenzio.
- V-2 della verifica esterna #478 (try del filtro senza log): COSMETICA, aperta (la chiude la #483).
- Bot su 4d41f1ca: APPROVATO CON RISERVE, una BASSA (etichetta della riserva sul tetto: V-2 del bot su 28c7129e, non della verifica esterna #478), corretta nella #483.
- Terza verifica esterna su 4d41f1ca (https://github.com/Gasss23/Gas/pull/479#issuecomment-7744535245): APPROVATO CON RISERVE. V-1 BASSA (si perde il «(altre N volte)» dell'avviso tolto, dichiarato); V-2, V-3, V-4 COSMETICHE (copia di `sys.path` nella notte, ordine del test dello username, numeri di voce in CI non rifatti).
- Dalla #472, riportate da main: BASSE sui caratteri vuoti di altre categorie e COSMETICHE su `strip()` e sull'ordine dei codici. Proposte per la fetta dopo.
- Bot su eb3d8bb2: check failure per il falso rosso «verdetto ambiguo» (bacheca); verdetto testuale APPROVATO CON RISERVE. V-1 BASSA: un avviso scaduto che ricompare riparte da zero e i suoi tentativi di prima non entrano nel totale di `_rete_tornata` (c'era già prima della PR; la chiude la #483). V-2 COSMETICA: test dello username (già #983).
- Non verificato: il bot vero sul Mac con la rete staccata a lungo.

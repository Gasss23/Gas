# HANDOFF — Dossier di fine sessione

**Sessione:** 2026-12-15 — Riserve minori di lezioni e rete dopo la #478 (PR #479, sotto-chat di M1): taglio delle scartate tra codici interi, doppioni con Cc/Cs, tetto degli avvisi senza taciuti, giro del bot provato davvero e senza sporcare username e `sys.path`, fixture degli avvisi, T31g; merge di main d1297918 (#477). Ramo `claude/riserve-minori-lez-rete-notte`.

---

## §0 DECISIONI UMANE RICHIESTE

1. Merge della PR #479 (https://github.com/Gasss23/Gas/pull/479). Numero e URL presi dalla risposta JSON di `gh api -X POST repos/Gasss23/Gas/pulls`. Il merge lo fa M1, secondo CLAUDE.md §10.

---

## §1 SCOPE & ESITO FETTE

Scope dato da M1 dopo il merge della #478: le riserve minori aperte di lezioni, rete e notte (V-1 e V-2 della #478, più le altre BASSE e COSMETICHE di «Riserve aperte»).

- **Fetta 1 — Scartate tagliate a 80 caratteri visibili dopo i codici** (V-1 della verifica esterna #478): `FATTA` (T80lz4).
- **Fetta 2 — Al tetto prima l'avviso più vecchio senza taciuti** (V-2 della verifica esterna #478): `FATTA`. Limite ed effetto dichiarati nel commento (V-1 e V-2 della verifica esterna #479).
- **Fetta 3 — Doppioni con Cc non spazi e Cs** (V-1 del bot su 9860afa3): `FATTA` (T80lz5).
- **Fetta 4 — Giro di `run_bot` provato davvero** (V-1 del bot su 35314194): `FATTA`.
- **Fetta 5 — `_avvisi_rete` azzerata per ogni test** (V-2 del bot su 35314194): `FATTA`.
- **Fetta 6 — Timeout del long-poll** (V-4 della verifica esterna #474): `FATTA`. Dichiarati scelta voluta.
- **Fetta 7 — T31g secondo l'ambiente** (V-1 della verifica esterna #475): `FATTA`.
- **Fetta 8 — Username e `sys.path` rimessi dopo i test di `run_bot`** (V-1 del bot su 032a780e): `FATTA`.
- **Fetta 9 — Merge di main d1297918 (#477)**: `FATTA` (review #985-LEZ-RETE-merge).
- **Fetta 10 — Limiti dichiarati della #472**: `SALTATA`. Sono limiti dichiarati: cambiarli è una scelta di comportamento.
- **Fetta 11 — Riserve «Notte #423 e CRM»**: `SALTATA`. Sono dell'area della chat CRM e non sono piccole.
- **Fetta 12 — Falso rosso del bot su 032a780e**: `SEGNALATO` in bacheca e a M1. La macchina del bot non è toccata.

---

## §2 GIT DIFF --STAT (sessione)

```
 .claude/agents/memoria_revisore.md |   3 +++
 gas.py                             |  42 ++++++++++++++++++++++++++++++++----------
 modules/telegram/bot.py            |  17 +++++++++++++----
 reports/bacheca.md                 |   1 +
 reports/diff_sessione.md           |  31 +++++++++++++------------------
 reports/handoff.md                 | n/d
 reports/stato_progetto.md          |  18 +++++++++++-------
 reports/ultimo_report.md           |  70 ++++++++++++++++++++++++++++++++++++++++------------------------------
 tests/conftest.py                  |  14 ++++++++++++++
 tests/test_unit_kernel.py          |  41 +++++++++++++++++++++++++++++++++--------
 tests/test_unit_telegram_voce.py   |  75 +++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++----
```

NB: regola «n/d» (decisione dell'operatore, 2026-10-24). La riga di `reports/handoff.md` dice `n/d` e manca la riga di totale, perché il conteggio di questo file non si può misurare mentre lo si scrive. La base è d1297918 (merge-base con main dopo il merge della #477 nel ramo).

## §3 GIT LOG --ONELINE (sessione)

```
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

## §5 DELTA TEST DEL MOTORE

- `tests/test_unit_kernel.py` (T80lz4 aggiornato, T80lz5 nuovo con due check, T31g secondo l'ambiente), sul commit 3dec2d3a. Dopo cambiano solo test pytest e un commento di `modules/telegram/bot.py`; `gas.py` non cambia:

```
=== RIEPILOGO: 1369 PASS, 0 FAIL ===
exit=0
```

- `tests/test_unit_telegram_voce.py`: da 82 a 84 test, `84 passed`.
- Suite voce come in CI, su 3dec2d3a: `610 passed in 342.22s`.
- `tests/test_unit_notte.py`: `279 passed`.
- Sull'albero unito a main: backup cifrato + telegram_voce + notte, `433 passed in 4.91s`.

## §6 STATO CI

Run del ramo al momento della scrittura (`gh api …/actions/runs?branch=claude/riserve-minori-lez-rete-notte`):

```
49597026550	verifica-bot	completed/success	032a780e
49597018927	CI	completed/success	032a780e
49596667331	verifica-bot	completed/cancelled	3dec2d3a
49596667210	verifica-bot	completed/cancelled	3dec2d3a
49596604825	CI	completed/failure	3dec2d3a
```

Mappatura commit → run:
- `3dec2d3a` (fix): CI 49596604825 failure. È `handoff-check` sul commit che precede l'handoff, atteso; unit-suite era verde. Le due `verifica-bot` sono annullate.
- `032a780e` (fine-task): CI 49597018927 success. Il workflow verifica-bot 49597026550 è success, ma il check `verifica-bot` è failure per il falso rosso «verdetto ambiguo» (bacheca, 15-12).
- `a2cf9abf` (delta dei test): nessuna run su questo SHA, pushato insieme al merge.
- `cad8569f` (merge di main): nessuna run su questo SHA, pushato insieme al fine-task.
- commit di fine-task (questo file): run non ancora disponibile alla scrittura dell'handoff.

## §7 RISERVE APERTE

- #982-LEZ-RETE: nessun finding. Cosmetica: il mutante «fixture tolta» sopravvive.
- #983-LEZ-RETE, cosmetiche:
  - il test sullo username dipende dall'ordine del file;
  - i due test della notte che lanciano `run_bot` lasciano ancora la radice in `sys.path` (preesistente).
- #985-LEZ-RETE-merge, cosmetiche:
  - la #480 in «PR aperte» (aggiunta in questo commit);
  - lo stato è a circa 195 righe.
- Verifica esterna #479 (https://github.com/Gasss23/Gas/pull/479#issuecomment-7743098891):
  - V-1 BASSA: limite dichiarato;
  - V-2 BASSA: effetto ora dichiarato nel commento;
  - V-3 COSMETICA: mutante della fixture;
  - V-4 COSMETICA: ESC tolto in silenzio come gli altri controlli.
- Bot su 032a780e: V-1 BASSA chiusa da #983; il falso rosso è per la chat della macchina del bot.
- V-2 della verifica esterna #478 (il try del filtro di rete inghiotte l'errore senza log): resta aperta, COSMETICA.
- Non verificato: T31g con fastembed installato ma modello non scaricabile; il bot vero sul Mac.

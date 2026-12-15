# HANDOFF — Dossier di fine sessione

**Sessione:** 2026-12-15 — Riserve minori di lezioni e rete dopo la #478: taglio delle scartate tra codici interi, doppioni con Cc/Cs, tetto degli avvisi senza taciuti, giro del bot provato davvero, fixture degli avvisi, T31g (PR #479, sotto-chat di M1). Ramo `claude/riserve-minori-lez-rete-notte` da main 36049507.

---

## §0 DECISIONI UMANE RICHIESTE

1. Merge della PR #479 (https://github.com/Gasss23/Gas/pull/479). Numero e URL presi dalla risposta JSON di `gh api -X POST repos/Gasss23/Gas/pulls`. Il merge lo fa M1, secondo CLAUDE.md §10.

---

## §1 SCOPE & ESITO FETTE

Scope dato da M1 dopo il merge della #478: riserve minori aperte di lezioni, rete e notte (V-1 e V-2 della #478 più le altre BASSE e COSMETICHE di «Riserve aperte»).
- **Fetta 1 — Scartate tagliate a 80 caratteri visibili dopo i codici, mai a metà** (verifica esterna #478 V-1): `FATTA` (T80lz4).
- **Fetta 2 — Al tetto prima l'avviso più vecchio senza taciuti** (verifica esterna #478 V-2): `FATTA`; limite dichiarato se tutti hanno taciuti.
- **Fetta 3 — Doppioni con controlli Cc non spazi e Cs** (bot su 9860afa3, #475, V-1): `FATTA` (T80lz5).
- **Fetta 4 — Giro di `run_bot` provato davvero** (bot su 35314194, #474, V-1): `FATTA`.
- **Fetta 5 — `_avvisi_rete` azzerata per ogni test** (bot su 35314194, #474, V-2): `FATTA` (`tests/conftest.py`).
- **Fetta 6 — Timeout del long-poll taciuti** (verifica esterna #474 V-4): `FATTA`, dichiarati scelta voluta nel commento.
- **Fetta 7 — T31g secondo l'ambiente** (verifica esterna #475 V-1): `FATTA`.
- **Fetta 8 — Limiti dichiarati della #472** (emoji con ZWJ, uso privato, spazio non separabile): `SALTATA` — sono limiti dichiarati, cambiarli è una scelta di comportamento.
- **Fetta 9 — Riserve «Notte #423 e CRM»** (R-876-2, bot su 1207b3ef V-1, R-868-3): `SALTATA` — area della chat CRM (tag e notifiche, lock della scheda), non piccole; quelle della notte nella mia area (#444) erano già chiuse.

---

## §2 GIT DIFF --STAT (sessione)

```
 .claude/agents/memoria_revisore.md |   1 +
 gas.py                             |  42 ++++++++++++++++++++++++++++++++----------
 modules/telegram/bot.py            |  14 ++++++++++----
 reports/diff_sessione.md           |  15 ++++++++-------
 reports/handoff.md                 | n/d
 reports/stato_progetto.md          |  12 +++++++-----
 reports/ultimo_report.md           |  53 ++++++++++++++++++++++++++++++++++++++++++-----------
 tests/conftest.py                  |  10 ++++++++++
 tests/test_unit_kernel.py          |  41 +++++++++++++++++++++++++++++++++--------
 tests/test_unit_telegram_voce.py   |  64 ++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++----
```

NB: regola «n/d» (decisione dell'operatore, 2026-10-24): la riga di `reports/handoff.md` dice `n/d` e manca la riga di totale, perché il conteggio di questo file non si può misurare mentre lo si scrive.

## §3 GIT LOG --ONELINE (sessione)

```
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

## §5 DELTA TEST DEL MOTORE

- `tests/test_unit_telegram_voce.py`: da 82 a 83 test (uno nuovo sul tetto; il test del giro riscritto da lettura del sorgente a giro vero): `83 passed`.
- Suite voce come in CI: `610 passed in 342.22s`.
- `tests/test_unit_notte.py`: `279 passed in 4.69s`.
- `tests/test_unit_kernel.py` (T80lz4 aggiornato, T80lz5 nuovo con due check, T31g secondo l'ambiente):

```
=== RIEPILOGO: 1369 PASS, 0 FAIL ===
exit=0
```

## §6 STATO CI

Run del ramo al momento della scrittura (`gh api …/actions/runs?branch=claude/riserve-minori-lez-rete-notte`):

```
49596667331	verifica-bot	in_progress/null	3dec2d3a
49596667210	verifica-bot	completed/cancelled	3dec2d3a
49596604825	CI	in_progress/null	3dec2d3a
```

Mappatura commit → run:
- `3dec2d3a` (fix, unico commit del primo push): le run elencate qui sopra (la `verifica-bot` annullata è il doppio avvio sull'etichetta, l'altra prosegue).
- commit di fine-task (questo file): run non ancora disponibile alla scrittura dell'handoff.

## §7 RISERVE APERTE

- Dalla review #982-LEZ-RETE (APPROVATO): nessun finding. Cosmetica: il mutante «fixture tolta» sopravvive (igiene contro l'ordine dei test, la fixture `rete` azzera già).
- Non verificato (dichiarato dal revisore): T31g con fastembed installato ma modello non scaricabile; il bot vero sul Mac.
- Limite dichiarato: al tetto, se tutti gli avvisi hanno taciuti, il più vecchio perde il conteggio (il totale dice «almeno»).

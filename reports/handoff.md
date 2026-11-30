# HANDOFF — Dossier di fine sessione

**Sessione:** 2026-11-30 — Bot di verifica: «la gravità si legge dall'etichetta» (PR ALTERNATIVA #424, sotto-chat di M1, lavoro «fantasma»: niente merge)

---

## §0 DECISIONI UMANE RICHIESTE

1. Merge della PR #424 (https://github.com/Gasss23/Gas/pull/424) SOLO se l'operatore sceglie questa variante invece della via stretta (ramo `claude/bot-codice-citato`, scelta di M1): toccano le stesse righe di `scripts/bot_esito.py`, si mergia una sola delle due. Prima di un eventuale merge va chiusa R-889-1 (BASSA, vedi §7). Macchina del bot: check `verifica-bot` neutral, decide l'operatore (CLAUDE.md §10).

---

## §1 SCOPE & ESITO FETTE

- **B — la gravità di un finding minore si legge dalla sua etichetta (alternativa)**: `FATTA` — f7903de0, 81c9a292; revisore #888-BOT → #889-BOT APPROVATO CON RISERVE.
- **A — via stretta (backtick nei finding minori)**: `DEFERITA — in un'altra PR (ramo claude/bot-codice-citato)`.
- **C — macchina dei merge delle richieste in MACCHINA_BOT (V-1 verifica esterna #419)**: `DEFERITA — in un'altra PR, compito di M1 arrivato durante la sessione`.

---

## §2 GIT DIFF --STAT (sessione)

```
 .claude/agents/memoria_revisore.md                |   4 ++++
 reports/diff_sessione.md                          |  19 +++++++------------
 reports/handoff.md                                | n/d
 reports/ultimo_report.md                          |  27 +++++++++++++--------------
 scripts/bot_esito.py                              | 146 +++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++-------
 tests/dati_verifica_bot/verdetto_394_73dbff1b.txt |  31 +++++++++++++++++++++++++++++++
 tests/dati_verifica_bot/verdetto_411_e6d30207.txt |  32 ++++++++++++++++++++++++++++++++
 tests/test_unit_verifica_bot.py                   | 318 ++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++----------------------------------
```

NB: regola «n/d» — il conteggio di `reports/handoff.md` non è misurabile mentre lo si scrive; tolta la riga di totale.

## §3 GIT LOG --ONELINE (sessione)

```
81c9a292 fix(bot): chiuse R-888-1/2/3 della variante «gravità dall'etichetta»
79ee9d18 chore(revisore): memoria review #889 — APPROVATO CON RISERVE
f7903de0 fix(bot): la gravità di un finding minore si legge dalla sua etichetta (variante alternativa)
e4af4eb6 chore(revisore): memoria review #888 — APPROVATO CON RISERVE
```

NB: il commit di fine-task che contiene questo file non compare in questo log, per costruzione.

## §4 VERDETTO DEL REVISORE (per commit motore)

### Commit f7903de0 — review #888-BOT (verdetto integrale)

## VERDETTO: APPROVATO CON RISERVE

Review #888-BOT. Diff staged del ramo claude/bot-gravita-etichetta, base 4c6b658. L'hash del diff con `scripts/hash_diff_staged.sh` è 36ee2be4931594202dec45bef313fbf4248ae016f5e659737eee4d1a2b889199: coincide col tuo, ed è rimasto uguale anche dopo il commit della memoria. Prima della review ho letto CLAUDE.md, stato_progetto (le parti sul bot), la bacheca di main e le lezioni della memoria sul classificatore (#205, #441, #671/#672, #690-#692, #877).

**Prove rifatte da me**
- Suite su una copia dell'indice: 752 passed.
- `confronto.py`: il modulo «vecchio» è identico a HEAD (verificato con cmp). Cambiano 5 esiti, tutti da COMMENT ad APPROVE (#358, #365, #394, #395, #411); nessun esito va da APPROVE a COMMENT.
- `sottoinsieme.py`: 0 casi su 60401. Senza campo strutturato le gravità di HEAD restano un sottoinsieme di quelle nuove.
- I due file in tests/dati_verifica_bot/ sono identici, byte per byte, ai verdetti del corpus.
- Nel diff non ci sono caratteri invisibili e `--check` è pulito.

**Elementi del diff esaminati**
- `scripts/bot_esito.py:201` — `_ETICHETTA_MINORE` riconosce l'etichetta minore in testa alla riga. Rischio esaminato: il tempo di calcolo. Esito: **riserva** (R-888-2). La forma `[ \t>*_•#\d.)-]*[ \t]*` ha due quantificatori di fila con classi sovrapposte, quindi è quadratica su una riga di spazi che non combacia: con 2000, 4000 e 8000 spazi `decidi` impiega 0,07 s, 0,26 s e 1,0 s (HEAD 0,025 s). È nel verso sicuro (job lento, nessuna approvazione), ma è una recidiva della lezione R-673-2-M2. Correzione provata: togliere `[ \t]*`, che non cambia nulla perché la prima classe contiene già spazio e tab; risultato 752 passed e 64000 spazi in 0,5 ms. `test_viste_tempo_lineare` (`tests/test_unit_verifica_bot.py:1780`) non copre questo caso: la sua riga combacia subito con l'etichetta.
- `scripts/bot_esito.py:235` — `_id_minori`: un id conta come minore solo se tutte le sue voci nel campo sono BASSA o COSMETICA. Rischio esaminato: un id con gravità miste, o invisibili nell'id. Esito: **ok**. Il mutante che accetta gravità miste viene ucciso, e un invisibile nel testo dell'etichetta fa ricadere la riga sulle regole vecchie (verso sicuro).
- `scripts/bot_esito.py:257` e `scripts/bot_esito.py:258` — le citazioni "…", `…`, “…” e «…» vengono tolte dal corpo PRIMA di dividerlo nei finding annidati. Rischio esaminato: il commento a `scripts/bot_esito.py:197` promette che un secondo finding sulla stessa riga si legge «con le regole di prima». Esito: **riserva** (R-888-1). Con V-2 assente dal campo, quindi proprio il caso per cui esiste la lettura del testo, ho provato queste righe contro HEAD; passano tutte da COMMENT ad APPROVE:
  - `V-1 (BASSA) — x; V-2 — "grave"`
  - `V-1 (BASSA) — x; V-2 — `grave``
  - `V-1 (BASSA) — x; V-2 — “grave”`
  - `V-1 (BASSA) — "x; V-2 — grave, rompe il merge"` (cioè il finding annidato intero tra virgolette, lezione #690)
  - `V-1 (BASSA) — x; V-2, grave: rompe il merge` e `V-1 (BASSA) — x; V-2 è anche grave` (qui l'intestazione annidata a `scripts/bot_esito.py:222` vuole un separatore fra —, –, : e -)

  La stessa riga `V-2 — "grave"` da sola resta COMMENT. Correzione proposta: dividere il corpo grezzo, poi togliere le citazioni larghe solo nei pezzi minori confermati e usare `_senza_citazioni_riga` negli altri. Valutare anche «V-n,» e «V-n è» come punti di divisione, considerando che il caso «vedi V-2 della #300: in media 3 s» oggi è atteso APPROVE.
- `scripts/bot_esito.py:265` — un pezzo annidato con etichetta minore vale come minore solo se il campo lo conferma. Rischio esaminato: questo controllo è senza test? Esito: **riserva** (R-888-3). Il mutante `if k and e is None:` sopravvive (752 passed). Sulla riga `V-1 (BASSA) — x; V-2 (BASSA) — il difetto è grave`, con il solo V-1 nel campo, il codice dà COMMENT e il mutante APPROVE: manca il test.
- `scripts/bot_esito.py:375` — `_GRAVITA_DICHIARATA` e `_ID_CON_GRAVITA` valgono su tutta la sezione FINDING. Rischio esaminato: falsi rossi nuovi. Esito: **ok, con una nota cosmetica**. «Nessun finding di priorità alta.» ora dà COMMENT (HEAD APPROVE): è un falso rosso nuovo, ma nel verso sicuro, e nel corpus non compare mai.
- `tests/test_unit_verifica_bot.py:1568` — `_tre_letture`, con le sue tre letture (etichetta confermata, etichetta tolta, campo discorde). Rischio esaminato: lo spostamento dei 31 casi indebolisce i test? Esito: **ok, lo spostamento è onesto**. La lettura «etichetta tolta» riafferma il vecchio COMMENT sullo stesso testo. Ho fatto 7 mutanti sulle esenzioni vecchie e sono tutti uccisi:
  - `\b` tolto davanti a `[Nn]on` (R-831-1);
  - `[\s:,]+` fra le parole della negazione (R-832-1);
  - eccezione «la più» tolta (R-442-1);
  - lookahead di «a voce alta» tolto (R-687-1);
  - `\s` al posto di `[ \t]` in `_ALTA_VOCE`;
  - `_BLOCCANTE_TECNICO` allargato a `\w+`;
  - soglia di R-690-2 tolta.

  Cambia solo la prima lettura, e quella è la regola nuova voluta, non un test più debole. Riferimenti: `tests/test_unit_verifica_bot.py:1673`, `tests/test_unit_verifica_bot.py:1708`, `tests/test_unit_verifica_bot.py:1711`.
- `tests/test_unit_verifica_bot.py:1739` — 51 forme strane di una gravità vera (minuscolo, «gravità media», Media, HIGH, CRITICAL, invisibili, \r, U+2028, seconda etichetta). Rischio esaminato: tenuta fail-closed. Esito: **ok**: tutte COMMENT, ripassate.

**Decisione che spetta all'operatore (non è un difetto, ma va detta in chiaro)**
Con etichetta e campo concordi, una gravità scritta a parole minuscole nel corpo non blocca più. L'ho provato contro HEAD: passano da COMMENT ad APPROVE «grave difetto: il gate resta aperto», «critico il bypass del gate», «rialzata a media dopo la prova», «in realtà è media», «la gravità reale è media» e le righe con «[grave] x», «"grave": x», «'grave': x» (seconda etichetta tra virgolette o quadre in testa al corpo, nota cosmetica). Restano a difesa: il campo strutturato, le parole maiuscole, le parentesi, «gravità X» e la seconda etichetta senza virgolette. È lo scambio chiesto da M1, e il merge resta dell'operatore (PR sulla macchina del bot, check neutral).

**Note cosmetiche**
- Nel corpus il campo strutturato è ricostruito dalle etichette del testo, quindi il conto dei cambi è una stima ottimistica (nel verso sicuro).
- Il mutante «solo grezzo» (`_gravita_nel_testo(testo, …)` tolto) sopravvive anche a HEAD: è preesistente, non viene da questo diff.

**Riserve da tracciare in stato_progetto.md**: R-888-1, R-888-2, R-888-3, tutte BASSA. Sono economiche: consiglio di chiuderle in questa PR prima di passarla all'operatore.

**Rischio escluso**: non ho verificato il comportamento reale nel workflow `verifica-bot` (pull_request_target, GitHub App, campo strutturato vero prodotto dal modello): non è riproducibile in dev, e il corpus pubblica solo il testo. Il job `esito` non ha un `timeout-minutes` esplicito (vale quello di GitHub): conta per R-888-2, ma non l'ho provato in CI. Non ho rieseguito il tuo `mutanti.py` (13 mutanti): al suo posto ho fatto i miei 16.

**Memoria**: riga #888-BOT e una lezione aggiunte a /home/user/Gas/.claude/agents/memoria_revisore.md, committate da sole con `scripts/commit_memoria_revisore.sh` (commit e4af4eb). Il diff staged è intatto e il suo hash è ancora 36ee2be4…

Sonde e mutanti miei, da rilanciare:
- /tmp/claude-0/-home-user-Gas/9f559db5-e5db-51c1-9c6f-7316f8e7adce/scratchpad/rev/sonde_rev.py
- /tmp/claude-0/-home-user-Gas/9f559db5-e5db-51c1-9c6f-7316f8e7adce/scratchpad/rev/tempo_rev.py
- /tmp/claude-0/-home-user-Gas/9f559db5-e5db-51c1-9c6f-7316f8e7adce/scratchpad/rev/mutanti_vecchi.py
- /tmp/claude-0/-home-user-Gas/9f559db5-e5db-51c1-9c6f-7316f8e7adce/scratchpad/rev/nidificato.py

### Commit 81c9a292 — review #889-BOT (verdetto integrale)

## VERDETTO: APPROVATO CON RISERVE

Ri-review del diff staged sul ramo `claude/bot-gravita-etichetta` (HEAD f7903de; 2 file, +52/−13). Lo sha256 calcolato da `scripts/hash_diff_staged.sh` è 67c8616c5ec7…, uguale a quello dichiarato, e non è cambiato dopo il commit della memoria.

Letture fatte prima della review: CLAUDE.md (§5, §8, §10), `reports/stato_progetto.md` (voci sul bot e sulle riserve aperte), `.claude/agents/memoria_revisore.md` (#888-BOT, #690–#692, lezione del 2026-11-30).

**Le tre riserve della review #888 sono chiuse.**

- `scripts/bot_esito.py:203` — tolto `[ \t]*` dopo la classe d'elenco di `_ETICHETTA_MINORE`. Rischio esaminato: che la regex accetti righe diverse da prima, o che resti quadratica. Esito: ok. La classe contiene già spazio e tab, quindi accetta esattamente le stesse righe. `match` è ancorato e quindi lineare. Il test a `tests/test_unit_verifica_bot.py:1796` uccide il mutante «due quantificatori», rifatto da me: 20 s contro 5 s.
- `scripts/bot_esito.py:274` — la riga si divide sul testo grezzo; solo le citazioni «…» sono coperte, a parità di lunghezza (`scripts/bot_esito.py:238`). Rischio: che gli id dentro «…» nascondano un finding vero. Esito: ok. Su main le «…» dopo la prima lettera erano già esenti per tutte le regole a parole (residuo R-691-4). Ho controllato anche «…» annidate e citazioni oltre gli 80 caratteri: risultato uguale a main.
- `scripts/bot_esito.py:226` — tra i separatori dell'intestazione annidata entrano anche «,» e «è». Rischio: falsi rossi nuovi e falsi verdi. Esito: ok. I falsi rossi nuovi rispetto a HEAD vanno nel verso sicuro e coincidono con main: «vedi V-2, in media 3 s», «il caso V-2 è stato chiuso, in media…», «G-1, grave». Sui 401 verdetti veri non cambiano nulla. I due mutanti separati «solo senza è» e «solo senza virgola» sono uccisi entrambi (1 failed ciascuno).
- `scripts/bot_esito.py:282` — un pezzo annidato non minore si legge con `_senza_citazioni_riga`, cioè come una riga a sé. Rischio: che non segua le regole di prima. Esito: ok. Tutte le mie sonde di R-888-1 passano da APPROVE (HEAD) a COMMENT, come su main: «x; V-2 — "MEDIA"», «x; V-2 — `MEDIA`», «"x; V-2 — MEDIA — rompe"», «x; V-2, grave: rompe», «x; V-2 è anche grave», «x “V-2 — grave”», «x `V-2: grave`».
- `tests/test_unit_verifica_bot.py:1759` — R-888-3: due casi con un'etichetta annidata non confermata dal campo. Esito: ok. Il mutante `if e is None:` è ucciso (2 failed).
- `tests/test_unit_verifica_bot.py:1776` — il caso preso dal verdetto vero #389. Esito: ok. Il mutante «annidati anche nelle «»» è ucciso (2 failed).

**Prove rifatte da me**
- Suite: 767 passed su una copia dell'indice.
- Confronto main/HEAD/staged sui 401 verdetti veri: HEAD e staged danno lo stesso esito su tutti; rispetto a main cambiano solo i 5 casi dichiarati, da COMMENT ad APPROVE (#358, #365, #394, #395, #411).
- I 19 mutanti di `mutanti.py`, rilanciati su una copia nuova: tutti uccisi, stessi numeri di giro3.txt, file ripristinato (sha256 verificato).

**Riserva**

- **R-889-1 BASSA, nuova: regressione rispetto a HEAD, nel verso non sicuro.** A `scripts/bot_esito.py:285` le citazioni si tolgono pezzo per pezzo, dopo la divisione. Se una citazione "…" o `…` contiene un'etichetta minore annidata confermata dal campo, la divisione la taglia. La sua virgoletta di chiusura si accoppia allora con quella della citazione successiva, e il testo che sta fuori dalle citazioni viene tolto come se fosse citato.
  - Caso provato con `_decidi_verdetto`: `V-1 (BASSA) — il caso "V-2 (BASSA): x" resta ALTA: rompe "main"`, col campo V-1 e V-2 BASSA. Lo staged dà APPROVE, HEAD e main danno COMMENT.
  - Confronto casuale HEAD/staged col campo: 1 caso su 200000 con pezzi generici, 80 su 200000 con pezzi mirati (seed 11), tutti di questa classe. Le virgolette “…”, che non sono simmetriche, non hanno il problema.
  - Il caso è improbabile: il campo strutturato dovrebbe dire BASSA e il testo, fuori dalle virgolette, ALTA.
  - Correzione suggerita: decidere le coppie di virgolette sulla riga intera, cioè cercare con `_CITAZIONE_CORPO` le citazioni su `grezzo` coperto a parità di lunghezza. Poi, in ogni pezzo minore, sostituire con «…» la parte di quelle citazioni che cade nel pezzo, mantenendo la sostituzione «…» di adesso.
  - Avvertenza: il mio prototipo con la copertura a parità di lunghezza anche nella riga per le maiuscole chiude il caso ma apre 6 casi nuovi. `_GRAVITA_DICHIARATA` accetta al massimo 4 segni tra le parole (`\W{0,4}`), e una citazione coperta a lunghezza piena li supera.
  - Alternativa: un'etichetta minore annidata dentro una citazione "…" non apre un pezzo minore.
  - Test da aggiungere: il caso sopra, che deve dare COMMENT.
  - Va corretta prima di un eventuale merge di questa variante.

**Note COSMETICHE**
- Gli id annidati con separatori fuori elenco restano APPROVE, come a HEAD (main dà COMMENT): «→», «;», «/», «.», U+2012, U+2212, U+2015, U+2011, «：», «V-2 e grave», «x e V-2 molto grave», «V-2 (BASSA, ma grave)», «R-2-1 — grave». Fanno parte della scelta già accettata in #888; vanno dichiarati nel commento a `scripts/bot_esito.py:197`.
- Il commento a `scripts/bot_esito.py:223` dice «anche dentro una citazione», ma il codice a `scripts/bot_esito.py:274` copre le «…».

**Rischi esclusi**
- Non ho verificato il comportamento nel workflow vero (`.github/workflows/verifica-bot.yml`), né sui verdetti che il bot genererà in futuro con questa regola: il corpus copre solo i 401 verdetti passati, e il campo strutturato è ricostruito dalle etichette del testo.
- Non ho misurato il tetto di tempo del job sui verdetti lunghi. Il costo quadratico sulle righe lunghe c'è già su main, ed è uguale su main, HEAD e staged (56–80 mila caratteri in 1,3–2,1 s; 700 mila caratteri oltre 10 minuti). È della regola R-159-3, non di questo diff.
- Non ho ripetuto `sottoinsieme.py`: chiama `_gravita_nel_testo` senza il campo, quindi non passa per il ramo nuovo. Al suo posto ho fatto il confronto casuale col campo descritto sopra.

**Memoria**
Riga `#889-BOT` e una lezione nuova aggiunte in coda a `/home/user/Gas/.claude/agents/memoria_revisore.md`, committate da sole con `scripts/commit_memoria_revisore.sh` (commit 79ee9d1). L'indice non è stato toccato: hash ancora 67c8616c.

File delle sonde, in `/tmp/claude-0/-home-user-Gas/9f559db5-e5db-51c1-9c6f-7316f8e7adce/scratchpad/r889/`:
- `/tmp/claude-0/-home-user-Gas/9f559db5-e5db-51c1-9c6f-7316f8e7adce/scratchpad/r889/sonde.py` (forme strane, tre versioni)
- `/tmp/claude-0/-home-user-Gas/9f559db5-e5db-51c1-9c6f-7316f8e7adce/scratchpad/r889/ripar.py` (casi di R-889-1)
- `/tmp/claude-0/-home-user-Gas/9f559db5-e5db-51c1-9c6f-7316f8e7adce/scratchpad/r889/diff_rand.py` e `/tmp/claude-0/-home-user-Gas/9f559db5-e5db-51c1-9c6f-7316f8e7adce/scratchpad/r889/diff_rand2.py` (confronto casuale col campo)
- `/tmp/claude-0/-home-user-Gas/9f559db5-e5db-51c1-9c6f-7316f8e7adce/scratchpad/r889/tre.py` (401 verdetti su main, HEAD e staged)
- `/tmp/claude-0/-home-user-Gas/9f559db5-e5db-51c1-9c6f-7316f8e7adce/scratchpad/r889/tempi2.py` (tempi)
- `/tmp/claude-0/-home-user-Gas/9f559db5-e5db-51c1-9c6f-7316f8e7adce/scratchpad/r889/bot_fix.py` (prototipo scartato)

## §5 DELTA TEST DEL MOTORE

- `tests/test_unit_verifica_bot.py`: 632 → 752 (f7903de0) → 767 (81c9a292). `python3 -m pytest -q tests/test_unit_verifica_bot.py` → `767 passed in 5.40s`.
- 31 casi parametrizzati di prima cambiano esito con l'etichetta confermata dal campo: spostati in `TestEtichettaDecide` con tre letture (confermata → APPROVE, etichetta tolta → COMMENT, campo discorde → COMMENT); nei test originali le stesse righe restano senza etichetta e COMMENT.
- Nessuna modifica a gas.py: suite del kernel non toccata.

## §6 STATO CI

- f7903de0: nessuna run su questo SHA (pushato insieme a 81c9a292).
- 81c9a292: run 46329530337 (CI) in_progress alla scrittura; run 46329551591 (verifica-bot) skipped (etichetta `verifica` non ancora messa).
- e4af4eb6, 79ee9d18: nessuna run su questi SHA (pushati insieme a 81c9a292).
- commit di fine-task: run non ancora disponibile alla scrittura dell'handoff (`gh run list` non è disponibile qui; si legge con `gh api`).

## §7 RISERVE APERTE

- **R-889-1 BASSA** — divisione dei finding annidati dentro una citazione "…" o `…`: la chiusura si accoppia con la citazione dopo e nasconde testo fuori dalle virgolette (`V-1 (BASSA) — il caso "V-2 (BASSA): x" resta ALTA: rompe "main"` col campo V-1 e V-2 BASSA → APPROVE, main COMMENT). Da chiudere prima di un eventuale merge di questa variante.
- Note COSMETICHE #889-BOT: id annidati con separatori fuori elenco («→», «;», «/», «.», U+2012…) restano APPROVE come a HEAD, da dichiarare nel commento; commento a `scripts/bot_esito.py:223` («anche dentro una citazione») da allineare.
- Nota #888-BOT: «Nessun finding di priorità alta.» ora blocca (verso sicuro).
- Decisione dell'operatore (#888-BOT): con etichetta e campo concordi, una gravità minuscola nel corpo non blocca più.
- Preesistente: regola R-159-3 (`_FINDING_GRAVITA`) quadratica su righe lunghe con tanti id senza parentesi.

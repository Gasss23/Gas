# HANDOFF — Dossier di fine sessione

**Sessione:** 2026-11-30 → 2026-12-02 — Bot di verifica: «la gravità si legge dall'etichetta» (PR #424, sotto-chat di M1). Il 2-12: ok dell'operatore al merge (via M1) e due riallineamenti a main (#428, #433, #434; poi #423).

---

## §0 DECISIONI UMANE RICHIESTE

1. Merge della PR #424 (https://github.com/Gasss23/Gas/pull/424): l'operatore ha scelto questa variante (30/11) e il 2/12 ha dato l'ok al merge, via M1; **il merge lo fa M1**, non questa chat. La via stretta #429 è scartata. Ramo riallineato a main due volte (merge 3457977c, review #914-BOT; merge 5ef69f7e con la #423, review #916-BOT). Restano aperte R-895-2, R-895-3 e R-896-1 (BASSE, solo test mancanti), la V-1 BASSA del bot su e222d635 (righe BASSE confermate che chiedono di correggere «prima del merge» passano: decide l'operatore) e, fuori da questa PR, R-914-2 e R-916-1 (BASSE, preesistenti su main), vedi §7. Con etichetta e campo concordi passano anche frasi minuscole come «ma sta rompendo la produzione, bloccante», «in realtà è alta la gravità», «x; V-2 → grave» (V-2 della verifica esterna #424). Macchina del bot: check `verifica-bot` neutral, decide l'operatore (CLAUDE.md §10).

---

## §1 SCOPE & ESITO FETTE

- **B — la gravità di un finding minore si legge dalla sua etichetta (alternativa)**: `FATTA` — f7903de0, 81c9a292, 2022f2e5, ba3460cd, 3d9834bb; revisore #888-BOT → #889-BOT → #894-BOT → #895-BOT → #896-BOT APPROVATO CON RISERVE.
- **A — via stretta (backtick nei finding minori)**: `SCARTATA — PR #429, scelta dell'operatore per la #424`.
- **C — macchina dei merge delle richieste in MACCHINA_BOT (V-1 verifica esterna #419)**: `FATTA — PR #428, altro ramo, mergiata da M1 (ec95ed86)`.
- **Riallineamento a main dopo l'ok dell'operatore (2-12)**: `FATTA` — 3457977c (merge di origin/main 79ac26b0: #428, #433, #434); revisore #914-BOT APPROVATO CON RISERVE (R-914-1 risolta prima del commit, R-914-2 portata in stato). Secondo riallineamento: `FATTA` — 5ef69f7e (merge di origin/main a490de73: #423); revisore #916-BOT APPROVATO CON RISERVE (R-916-1 portata in stato).

---

## §2 GIT DIFF --STAT (sessione)

```
 .claude/agents/memoria_revisore.md                |   13 ++
 reports/bacheca.md                                |    1 +
 reports/diff_sessione.md                          |   21 ++-
 reports/handoff.md                                | n/d
 reports/stato_progetto.md                         |    7 +-
 reports/ultimo_report.md                          |   60 +++------
 scripts/bot_esito.py                              |  197 +++++++++++++++++++++++++++-
 tests/dati_verifica_bot/verdetto_394_73dbff1b.txt |   31 +++++
 tests/dati_verifica_bot/verdetto_411_e6d30207.txt |   32 +++++
 tests/dati_verifica_bot/verdetto_429_ac84b3da.txt |   32 +++++
 tests/test_unit_verifica_bot.py                   |  370 +++++++++++++++++++++++++++++++++++++++++++++++-----
```

NB: regola «n/d» — il conteggio di `reports/handoff.md` non è misurabile mentre lo si scrive; tolta la riga di totale.

## §3 GIT LOG --ONELINE (sessione)

```
5ef69f7e Merge origin/main (a490de73: #423) nella #424 — review #916-BOT
e222d635 docs(fine-task): report e handoff — #424 riallineata a main (review #914-BOT), R-914-2 in stato
3457977c Merge origin/main (79ac26b0: #428, #433, #434) nella #424 — review #914-BOT
4981588b docs(fine-task): report e handoff — #424 dopo la V-1 MEDIA del bot (review #896-BOT)
3d9834bb fix(bot): nella coda del verdetto l'etichetta non decide (V-1 MEDIA bot #424), chiusa R-895-1
26aeef1c chore(revisore): memoria review #896 — APPROVATO CON RISERVE
56ef6481 docs(fine-task): report e handoff — #424 dopo R-894 (review #895-BOT), falsi rossi del bot registrati
ba3460cd fix(bot): chiuse R-894-1/2/3/4 della variante «gravità dall'etichetta» (V-1 MEDIA ve #424)
b41cd3b5 chore(revisore): memoria review #895 — APPROVATO CON RISERVE
7bab85b9 docs(fine-task): report e handoff — #424 dopo la chiusura di R-889-1 (review #894-BOT)
2022f2e5 fix(bot): chiusa R-889-1 della variante «gravità dall'etichetta» (citazioni tagliate)
d7192129 chore(revisore): memoria review #894 — APPROVATO CON RISERVE
fe00ce36 chore(revisore): memoria review #892 — APPROVATO CON RISERVE
4a404c92 docs(fine-task): report e handoff — variante alternativa del classificatore del bot (PR #424)
81c9a292 fix(bot): chiuse R-888-1/2/3 della variante «gravità dall'etichetta»
79ee9d18 chore(revisore): memoria review #889 — APPROVATO CON RISERVE
f7903de0 fix(bot): la gravità di un finding minore si legge dalla sua etichetta (variante alternativa)
e4af4eb6 chore(revisore): memoria review #888 — APPROVATO CON RISERVE
```

NB: il commit di fine-task che contiene questo file non compare in questo log, per costruzione. Sono elencati i commit del ramo (`git log --first-parent`); i commit di main entrati coi merge 3457977c e 5ef69f7e non sono di questa sessione. fe00ce36 e d7192129 sono la stessa review registrata prima come #892 e poi corretta in #894 (il numero #892 era già usato sul ramo della #429).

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

### Commit 2022f2e5 — review #894-BOT (verdetto integrale)

## VERDETTO: APPROVATO CON RISERVE

Review del diff staged nel worktree `/tmp/claude-0/-home-user-Gas/9f559db5-e5db-51c1-9c6f-7316f8e7adce/scratchpad/wt-etichetta` (PR #424, HEAD 4a404c92; 2 file, +36/−5). Lo sha256 calcolato da `scripts/hash_diff_staged.sh` è 6ddbd90053f4…, uguale al tuo, e non è cambiato dopo il commit della memoria. Il `bot_esito.py` di HEAD è identico a quello che avevo revisionato in #889.

Ho riletto CLAUDE.md §5, §8 e §10, lo stato del progetto, la memoria del worktree e le review #890/#891 della PR gemella.

Numerazione: ho registrato questa review come **#894-BOT**, non #892. Sulla gemella (`claude/bot-codice-citato`) #892-BOT e #893-BOT erano già usati da un'altra istanza; la riga dice il perché. Le riserve si chiamano quindi R-894-x.

**Cosa ho controllato nel diff**

- `scripts/bot_esito.py:291` — un'etichetta annidata che comincia dentro una citazione "…", “…” o `…` non è mai minore. Rischio: falso verde per R-889-1, oppure crash su un indice. Esito: ok. Gli span non si sovrappongono e sono in ordine, quindi basta l'ultimo span che comincia prima del taglio. Il taglio cade su una lettera e non può coincidere con l'inizio di uno span. `bisect` era già importato. Il mutante «niente controllo» è ucciso (3 failed). Il mio caso e le sue varianti danno COMMENT.
- `scripts/bot_esito.py:237` — R-890-1 portato qui: coppie senza tetto, e si toglie solo una citazione di al massimo 82 caratteri. Rischio: tempi quadratici e coppie spostate. Esito sul comportamento: ok. Tempi lineari: 160–400 mila caratteri in meno di 0,06 s. «Tetto 80 di nuovo» è ucciso (2 failed). Il controllo `<= 82` invece non ha un test: vedi R-894-4.
- `scripts/bot_esito.py:226` — note cosmetiche di #889 nel commento. Esito: ok.
- `tests/test_unit_verifica_bot.py:1762` — 8 casi nuovi. Esito: ok. Col `bot_esito.py` di HEAD danno 8 failed.
- Numeri rifatti da me: 775 passed. Sui 401 verdetti veri: gli stessi 5 cambi rispetto a main (#358, #365, #394, #395, #411); HEAD e staged danno lo stesso esito su tutti.

**Riserve, tutte BASSE**

- **R-894-1, regressione rispetto a HEAD, verso non sicuro.** Il cambio di regex con «``» (`scripts/bot_esito.py:235`) toglie le citazioni a backtick, e così cambia anche l'accoppiamento delle virgolette dritte.
  - Caso: `V-1 (BASSA) — il carattere `"` va escapato, la stringa `` resta GRAVE: vedi "f"`. Staged dà APPROVE, HEAD e main COMMENT.
  - Confronto casuale HEAD/staged col campo: 26 casi su 150000 dove HEAD blocca e staged no, tutti con «``».
- **R-894-2, stessa classe di R-890-1 e R-891-1, già presente a HEAD.** Anche le dritte vuote «""» e le triple «"""» spostano le coppie.
  - Caso: `V-1 (BASSA) — con frasi=[""] il ramo resta MEDIA: vedi "pezzi"`. Staged dà APPROVE, main COMMENT.
  - È un caso realistico: nel corpus vero ci sono 16 righe di finding minori con «""», per esempio `frasi=[""]`.
- **R-894-3, già presente a HEAD.** La presenza di «``» si decide pezzo per pezzo (`scripts/bot_esito.py:299`), non sulla riga intera.
  - Caso: `V-1 (BASSA) — ``a`` x `V-2 (BASSA): y` ALTA `z``, col campo V-1 e V-2 BASSA, dà APPROVE (main COMMENT). Gli span di `_CITAZIONE_CORPO` accoppiano male a causa di «``», quindi l'etichetta V-2 risulta fuori da ogni citazione.
- **R-894-4, test mancante.** Il mutante «lunghe tolte anche» (senza il controllo `<= 82`) sopravvive.
  - Caso che lo uccide: `V-1 (BASSA) — il testo "<80 x> resta MEDIA" va riscritto` (anche con i backtick). Staged dà COMMENT, il mutante APPROVE. Sopravvivono anche le soglie 80 e 84.

**Correzione suggerita per R-894-1, 2 e 3**
- Decidere sulla riga intera (`grezzo`) quali delimitatori simmetrici non citano: " se c'è «""», ` se c'è «``». Poi passare quella regex a `_senza_citazioni_corpo`.
- Il controllo con gli span deve continuare a usare `_CITAZIONE_CORPO`. Il mio prototipo, che usava la regex scelta anche per gli span, era più debole dello staged in 148 casi su 150000.
- Nemmeno il prototipo azzera R-894-1 (24 casi su 150000 contro HEAD). Come prova di accettazione propongo il confronto casuale vecchio/nuovo col campo, su testi pieni di virgolette miste, con un elenco dichiarato delle classi che restano.
- Non serve per il merge oggi (la variante resta una proposta), ma va corretto prima di un eventuale merge.

**Rischi esclusi**
- Non ho verificato il comportamento nel workflow vero del bot né su verdetti futuri: il corpus contiene solo i 401 verdetti passati, e il campo è ricostruito dalle etichette.
- Non ho rifatto la batteria completa dei 19 mutanti di #889: ho provato solo gli 8 mutanti sul codice nuovo.

**Memoria**
Riga #894-BOT e una lezione aggiunte in `.claude/agents/memoria_revisore.md` del worktree, committate con `scripts/commit_memoria_revisore.sh`: prima fe00ce36 col numero #892, poi d7192129 con la correzione a #894.

Sonde: `/tmp/claude-0/-home-user-Gas/9f559db5-e5db-51c1-9c6f-7316f8e7adce/scratchpad/r892/sonde.py`, `/tmp/claude-0/-home-user-Gas/9f559db5-e5db-51c1-9c6f-7316f8e7adce/scratchpad/r892/diff_rand.py`, prototipo `/tmp/claude-0/-home-user-Gas/9f559db5-e5db-51c1-9c6f-7316f8e7adce/scratchpad/r892/bot_fix.py`.

### Commit ba3460cd — review #895-BOT (verdetto integrale)

## VERDETTO: APPROVATO CON RISERVE

Review del diff staged nel worktree `/tmp/claude-0/-home-user-Gas/9f559db5-e5db-51c1-9c6f-7316f8e7adce/scratchpad/wt-etichetta` (PR #424, HEAD 7bab85b9; 3 file, +83/−6). L'hash da `scripts/hash_diff_staged.sh` è 47b847660294…, uguale al tuo, e non è cambiato dopo il commit della memoria.

Riletti CLAUDE.md §5/§8/§10, lo stato del progetto, la memoria del worktree e il verdetto del bot sulla #429.

**Esito in breve**: i casi di R-894-1/2/3/4, cioè la V-1 MEDIA della verifica esterna, sono chiusi. Restano tre riserve BASSE: una a verso non sicuro (già presente a HEAD), molti mutanti vivi, e due residui già segnalati dal bot sulla #429.

**Cosa ho controllato**

- `scripts/bot_esito.py:300` — il dubbio si decide sulla riga intera. Rischio esaminato: R-894-3. Esito: ok. Il caso «``a`` x `V-2 (BASSA): y` ALTA `z`» dà COMMENT. Il test però non distingue la riga dal pezzo: vedi R-895-2.
- `scripts/bot_esito.py:321` — nel dubbio il corpo si legge come su main. Rischio: che il taglio della stringa per lunghezza sia sbagliato. Esito: ok. L'etichetta non contiene «, quindi la parte iniziale non cambia. Il mutante «dubbio non come main» è ucciso (6 failed).
- `scripts/bot_esito.py:219` — una virgoletta dritta cita solo se è attaccata al testo. Rischio: coppie sbagliate e tempi quadratici. Esito: ok. Tempi lineari (200–400 mila caratteri in meno di 0,07 s). Le sonde «27" e 32" restano MEDIA», «x " MEDIA " y», «<a href="x">MEDIA</a>» e le forme con apici, virgolette larghe e NBSP danno tutte COMMENT.
- `scripts/bot_esito.py:257` — R-894-4. Esito: ok. Il mutante «lunghe tolte anche» è ucciso (2 failed). La soglia 84 sopravvive: nota cosmetica.
- `tests/test_unit_verifica_bot.py:1594` — il sesto falso rosso vero, il verdetto del bot sulla #429. Esito: ok. La fixture è identica alla review vera del bot su ac84b3da (review 6113666812 letta con gh api). Senza l'etichetta il test dà COMMENT.
- Numeri rifatti da me:
  - 784 passed; col `bot_esito.py` di HEAD 5 failed.
  - Sui 401 verdetti veri: gli stessi 5 cambi (#358, #365, #394, #395, #411).
  - Mio confronto casuale a tre vie (150000 testi, solo parole maiuscole): 55 casi in cui HEAD blocca e lo staged no, 26 di questi bloccati anche da main. Quelli che ho guardato hanno tutti la parola dentro una coppia di backtick o di dritte attaccate, cioè l'esenzione voluta. Su questo sono d'accordo con te.

**Riserve, tutte BASSE**

- **R-895-1 — verso non sicuro, già presente a HEAD.** È la stessa classe di R-889-1, rimasta aperta per la regola nuova.
  - Causa: il controllo «taglio dentro una citazione» usa gli span semplici di `_CITAZIONE_CORPO` (`scripts/bot_esito.py:305`), mentre la pulizia accoppia le dritte con la regola «attaccata». Le due regole possono vedere coppie diverse.
  - Caso: `V-1 (BASSA) — il carattere " si scrive "a, V-2 (BASSA) — b.", resta ALTA." fine`, col campo V-1 e V-2 BASSA, dà APPROVE (main COMMENT). Gli span semplici sono «" si scrive "» e «", resta ALTA."», quindi il taglio su V-2 cade fuori; la regola attaccata vede «"a, V-2 (BASSA) — b."», che lo contiene.
  - Correzione provata: per il controllo prendere l'unione degli span di `_CITAZIONE_CORPO` e di `ammesse`. Risultato: 784 passed, corpus invariato, il caso dà COMMENT.
  - Da chiudere insieme alla V-1 della verifica esterna, prima del merge.
- **R-895-2 — test mancanti.** Le regole del dubbio non sono provate una per una: 10 mutanti sopravvivono, perché ogni strato è coperto da un altro. Per ognuno ho trovato col confronto casuale un caso che lo uccide (staged COMMENT, mutante APPROVE):
  - dritte in numero dispari: «"MEDIA"”"»
  - backtick in numero dispari: «"MEDIA`"» preceduto da «
  - `_DUBBIO_DRITTE` tolto del tutto: «<"MEDIA"»
  - barra davanti al backtick: «\`MEDIA`(»
  - «<» con backtick: «27`<MEDIA`»
  - dritta attaccata, i 4 lookaround: «x=27"MEDIA"», «" \MEDIA"», «"MEDIA "«», «">MEDIA"x»
  - decisione per pezzo invece che per riga (R-894-3 non distinta dal test attuale): «x`.MEDIA`V-2 (BASSA) — `»
- **R-895-3 — già presente a HEAD.** Sono gli analoghi di V-1 e V-2 del bot sulla #429, che il bot probabilmente segnalerà anche qui. Da chiudere o dichiarare.
  - Backtick accoppiati tra righe dello stesso paragrafo: «nota `foo» seguito da «V-1 (BASSA) — x `MEDIA` y» dà APPROVE (main COMMENT).
  - Id annidato col trattino U+2011: «x; V‑2 — `MEDIA`» dà APPROVE.

**Rischi esclusi**
- Non ho verificato come il Markdown di GitHub mostra davvero le righe sonda: il «Markdown» delle mie valutazioni è letto a mano, non reso.
- Non ho verificato il comportamento nel workflow vero del bot.
- I 401 verdetti hanno un campo ricostruito dalle etichette.

**Memoria**
Riga **#895-BOT** e una lezione aggiunte nella memoria del worktree, committate con `scripts/commit_memoria_revisore.sh` (b41cd3b5). Ho usato #895 perché la gemella è ferma a #893-BOT e #894-BOT era il mio giro precedente.

Prove in `/tmp/claude-0/-home-user-Gas/9f559db5-e5db-51c1-9c6f-7316f8e7adce/scratchpad/r896/`:
- `/tmp/claude-0/-home-user-Gas/9f559db5-e5db-51c1-9c6f-7316f8e7adce/scratchpad/r896/sonde.py`
- `/tmp/claude-0/-home-user-Gas/9f559db5-e5db-51c1-9c6f-7316f8e7adce/scratchpad/r896/diff3.py`
- `/tmp/claude-0/-home-user-Gas/9f559db5-e5db-51c1-9c6f-7316f8e7adce/scratchpad/r896/mut_diff.py` (i casi che uccidono i mutanti)
- `/tmp/claude-0/-home-user-Gas/9f559db5-e5db-51c1-9c6f-7316f8e7adce/scratchpad/r896/bot_fix.py` (prototipo per R-895-1)

### Commit 3d9834bb — review #896-BOT (verdetto integrale)

## VERDETTO: APPROVATO CON RISERVE

Review del diff staged nel checkout principale `/home/user/Gas` (ramo `claude/bot-gravita-etichetta`, HEAD 56ef6481; 2 file, +35/−8). L'hash da `scripts/hash_diff_staged.sh` è d69288b8ded5…, uguale al tuo, e non è cambiato dopo il commit della memoria. Il `bot_esito.py` di HEAD è identico allo staged che avevo revisionato in #895.

Riletti CLAUDE.md §5/§8/§10, lo stato del progetto e la memoria.

**Esito**: la V-1 MEDIA del bot e la mia R-895-1 sono chiuse. Resta una riserva BASSA sui test e una nota cosmetica da dichiarare.

**Cosa ho controllato**

- `scripts/bot_esito.py:447` — la regola a parole legge la coda (NON VERIFICATO / RACCOMANDAZIONE) così com'è, come su main; l'etichetta decide solo nella sezione FINDING. Rischio esaminato: che la coda resti esente, o che si perdano i confini tra le righe.
  - Esito: ok. `finding` finisce con un a capo e la vista delle righe lo conserva, quindi le righe della coda restano separate.
  - Il caso del bot «RACCOMANDAZIONE:\nV-1 (BASSA) — grave: bypass» passa da APPROVE (HEAD) a COMMENT, come main. Anche «il difetto è grave» e «**RACCOMANDAZIONE**:» danno COMMENT.
  - Su 40000 code casuali dopo un FINDING senza etichette lo staged dà sempre lo stesso esito di main.
  - Mutanti: «coda come prima» 4 failed, «coda tolta» 5 failed.
- `scripts/bot_esito.py:436` — la vista a parole del FINDING ora viene riusata invece di ricalcolare tutta la sezione. Rischio: perdere la sostituzione delle riserve già registrate (`_RISERVA_REGISTRATA`). Esito: ok, `finding` è una parte della `sezione` già sostituita.
- `scripts/bot_esito.py:309` e `scripts/bot_esito.py:323` — R-895-1: il controllo «taglio dentro una citazione» guarda l'unione delle coppie delle due regole. Rischio: un indice sbagliato quando `ammesse` è None. Esito: ok.
  - In ogni elenco le coppie sono in ordine e non si sovrappongono, e il valore None viene scartato.
  - Il mio caso (`tests/test_unit_verifica_bot.py:1779`) dà COMMENT.
  - Mutanti: «solo _CITAZIONE_CORPO» 1 failed, «solo il primo elenco» 1 failed.
- `tests/test_unit_verifica_bot.py:1829` — 4 test sulla coda. Esito: ok, falliscono col `bot_esito.py` di HEAD.
- Numeri rifatti da me: 789 passed; col `bot_esito.py` di HEAD 5 failed. Sui 401 verdetti veri: gli stessi 5 cambi (#358, #365, #394, #395, #411), e HEAD e staged danno lo stesso esito su tutti.

**Riserva BASSA (stessa famiglia di R-895-2, test mancanti)**
- Il mutante «span solo ammesse» sopravvive: la metà `_CITAZIONE_CORPO` dell'unione non è provata da nessun test.
- Due casi che lo uccidono, col campo V-1 e V-2 BASSA (staged COMMENT, mutante APPROVE, main COMMENT):
  - `V-1 (BASSA) — x " V-2 (BASSA) — il difetto è grave " y`
  - `V-1 (BASSA) — il caso "V-2 (BASSA): il difetto è grave" e "y`

**Nota COSMETICA, da dichiarare**
- Quando `_CODA_NON_FINDING` non riconosce la coda, l'etichetta decide anche lì, con tutti i controlli di contorno. Succede con «Raccomandazione:» minuscolo, con un FINDING che ricompare dopo la coda, o senza nessun FINDING.
- In quei casi «— grave: bypass» resta COMMENT, mentre «il difetto è grave» dà APPROVE (main COMMENT).
- È coerente con la regola «senza coda riconosciuta, tutto è FINDING».

R-895-2 e R-895-3 restano aperte e dichiarate, come scrivi.

**Rischi esclusi**
- Non ho verificato l'esito del bot e della CI sul nuovo commit: il diff non è ancora committato.
- Il corpus contiene solo verdetti passati, con il campo ricostruito dalle etichette: non dice nulla sui verdetti futuri che il bot scriverà con questa regola.
- Non ho rifatto tutta la batteria di mutanti di #895: solo i 6 mutanti sul codice nuovo.

**Memoria**
Riga **#896-BOT** aggiunta in `/home/user/Gas/.claude/agents/memoria_revisore.md`, committata da sola con `scripts/commit_memoria_revisore.sh` (26aeef1c). L'indice non è stato toccato.

Prove in `/tmp/claude-0/-home-user-Gas/9f559db5-e5db-51c1-9c6f-7316f8e7adce/scratchpad/r897/`:
- `/tmp/claude-0/-home-user-Gas/9f559db5-e5db-51c1-9c6f-7316f8e7adce/scratchpad/r897/coda.py` (sonde sulla coda e confronto con main)
- `/tmp/claude-0/-home-user-Gas/9f559db5-e5db-51c1-9c6f-7316f8e7adce/scratchpad/r897/bot_mut.py` (il mutante «span solo ammesse»)

### Commit 3457977c (merge di origin/main 79ac26b0) — review #914-BOT (verdetto integrale)

## VERDETTO: APPROVATO CON RISERVE

Review **#914-BOT**: merge in corso di origin/main 79ac26b0 (con dentro #428, #433 e #434) nel ramo `claude/bot-gravita-etichetta` (HEAD 4981588b, PR #424). L'hash del diff staged, cioè dei file già aggiunti all'indice, è f976832fd71f64f979dacd1a2a9888edc2393a9465eb16c5fe22b95624422968. Non l'ho cambiato: ho toccato solo la mia memoria, e solo nel working tree.

Prima della review ho letto CLAUDE.md (sez. 5, 8, 10), `reports/stato_progetto.md` (le righe del bot, della #428 e del piano di Luca) e `.claude/agents/memoria_revisore.md` (le serie #888–#896-BOT e #909–#913-MB, con le lezioni sul porto della regola 3).

### Elementi del diff esaminati
- `scripts/bot_esito.py:83` — le voci della #428 in `MACCHINA_BOT` (il prompt dell'esecutore, `modules/__init__.py`, `modules/sviluppo/` in `scripts/bot_esito.py:85`, i test fino a `scripts/bot_esito.py:90`). Rischio esaminato: un'unione automatica che perde o raddoppia delle voci. Esito: **ok**. Ho rifatto io il merge a tre vie (`git merge-file`) di `bot_esito.py` e del test: viene un blob identico allo staged (8eed032a e 78e99a6c). `MACCHINA_BOT` e `NOMI_MACCHINA_BOT` dello staged sono uguali a quelli di main. Mutanti: «senza modules/sviluppo/» dà 8 failed, «senza il prompt dell'esecutore» 4 failed.
- `scripts/bot_esito.py:673` — `minori = _id_minori(finding)` in `_decidi_verdetto` (la logica della #424), insieme a `scripts/bot_esito.py:614` (la macchina del bot trasforma in OPERATORE solo un APPROVE già deciso). Rischio esaminato: che la #424, allentando il classificatore, apra un sì automatico sulla macchina dei merge. Esito: **ok**. Il verdetto vero #411 su una PR che tocca `modules/sviluppo/esecutore.py` o `.claude/esecutore_richieste.md` dà OPERATORE (neutral; su main dava COMMENT). Su `reports/funnel/x.md` dà APPROVE. Su `modules/gate/gate.py` dà APPROVE: è la decisione ancora aperta R-912MB-2, non un effetto del merge. Il mutante «minori sempre vuoti» dà 46 failed.
- `tests/test_unit_verifica_bot.py:879` — i test della #428 (`tests/test_unit_verifica_bot.py:908` e `tests/test_unit_verifica_bot.py:1007`) convivono con `TestEtichettaDecide` della #424 (`tests/test_unit_verifica_bot.py:1644`). Rischio esaminato: nomi doppi che si oscurano a vicenda, o l'helper `_verdetto` cambiato sotto i test della #428. Esito: **ok**. L'analisi del codice non trova nomi doppi né nel modulo né nelle classi, e `_verdetto` è identico a main.
- `.claude/agents/memoria_revisore.md` (file di contesto, non conta come citazione). È un'unione: 0 righe di HEAD o di main mancanti, la base è un prefisso, 0 righe estranee, 0 marcatori di conflitto.

### Le tue misure, rifatte
1. Test:
   - `tests/test_unit_verifica_bot.py` su una copia dell'indice: **808 passed**.
   - Nel checkout, con un venv con tutte le dipendenze: **1883 passed** su verifica_bot, esecutore, cassetta, esiti, richieste, voce_ascolto, telegram_voce e voice_server.
   - Senza il venv completo c'è 1 failure per `openai` mancante: è un problema dell'ambiente, non del merge.
2. Corpus di 401 verdetti veri: rispetto al `bot_esito.py` di main cambiano solo #358, #365, #394, #395 e #411, tutti da COMMENT ad APPROVE. HEAD e staged danno lo stesso esito su tutti i 401.
3. Punto 3: è vero. `git diff --cached origin/main` tocca 9 file: `bot_esito.py`, il test, i 3 file `verdetto_*` (blob uguale a HEAD), handoff, ultimo_report e diff_sessione (uguali a HEAD) e la memoria (unione). Gli altri 22 file sono identici a MERGE_HEAD, blob per blob. `ls-files -u` è vuoto, `diff --cached --check` è pulito, 0 marcatori.
4. Riserve dei report di main (#433/#434): è vero, niente da portare. Il §0.1 (merge della #434) è fatto. Il §0.2 (esperto, Yassine e Andrei, repo pubblico, un link per piattaforma) è già in `reports/stato_progetto.md:9`. Del §7, V-1 e V-2 COSMETICHE sono corrette; la parte di correttezza normativa, affidata all'esperto, è nella stessa riga 9.

### Riserve
- **R-914-1 — condizione prima di chiudere il merge.** Le tue risoluzioni a mano di `reports/bacheca.md` e `reports/stato_progetto.md` NON sono nell'indice. Lo staged contiene i blob di MAIN (ce753f89 e 6875d5c4), cioè senza la riga «Bot di verifica, falsi rossi del classificatore», senza R-895-2, R-895-3, R-896-1 e la V-1 «[media]» del bot, e senza il prefisso del 2026-12-02. Quelle modifiche stanno solo nel working tree (dd32cf10 e 0ca00801); `git status` le mostra come «not staged». Se chiudi il merge così, lo stato non traccia le riserve aperte della #424. Il contenuto del working tree l'ho rivisto ed è giusto: rispetto a main ha +1 riga nella bacheca, +1 riga e il prefisso nello stato, 0 caratteri invisibili. Prima del commit aggiungi all'indice i due report e la memoria, poi rigenera il marcatore con `bash scripts/segna_review_ok.sh`: l'hash cambierà rispetto a f976832f.
- **R-914-2 BASSA — c'era già su main.** La V-1 BASSA del bot su 160510f1 della #428 (`reports/bacheca.md` e `reports/mani_voce_piano.md` li legge l'esecutore ma sono fuori da `MACCHINA_BOT`) era nel §7 dell'handoff finale della #428 (ec95ed86^2). Oggi non è in nessun report di main: `git grep 160510f1` su `reports/` non trova niente. Si è persa al merge della #432, che conteneva già la #428. Non nasce da questo merge, ma riguarda `MACCHINA_BOT`: consiglio di portarla nella riga della macchina dei merge, `reports/stato_progetto.md:21`.
- COSMETICHE:
  - La riga nuova della bacheca è datata 2026-11-30, ma viene scritta oggi (non era in HEAD).
  - La riga dello stato non nomina V-2 e V-3 BASSE delle verifiche esterne (frasi minuscole forti, «Gravità reale: alta», «x is critical»), la nota COSMETICA #896 e R-159-3. In sostanza sono coperte da «le parole minuscole del corpo non decidono più» e dal limite dichiarato.

### Rischi esclusi (non verificati)
- La CI reale (unit-suite, handoff-check) sul commit di merge: il commit non esiste ancora, e il §2 dell'handoff lo riscrivi a fine task.
- Il resto della suite (kernel, hooks, web…): quei file arrivano identici da main e nessuno importa `bot_esito.py` (cercato con grep: lo usano solo il test e i workflow).
- Il comportamento del bot vero (GitHub App, `verifica-bot.yml`): non si può riprodurre qui.
- Il contenuto del piano di Luca (md e PDF): arriva identico da main ed è fuori dal perimetro.

### Memoria
- Ho aggiunto riga contatore e lezione in coda a `/home/user/Gas/.claude/agents/memoria_revisore.md`, solo nel working tree (+2 righe; l'indice resta f976832f). La lezione: in un merge, confrontare il blob dell'indice di ogni file risolto con working tree, HEAD e MERGE_HEAD.
- `bash scripts/commit_memoria_revisore.sh` NON l'ho lanciato. Hai chiesto di non committare. Inoltre durante un merge git rifiuta il commit parziale (`git commit -o`): non l'ho potuto provare, perché il hook del gate blocca ogni comando che contiene «git commit», anche in una cartella di prova. La memoria entra col commit del merge: va aggiunta all'indice come scritto in R-914-1.

File di lavoro (corpus, mutanti, confronti): `/tmp/claude-0/-home-user-Gas/9f559db5-e5db-51c1-9c6f-7316f8e7adce/scratchpad/rev897/`

Esito delle riserve (mio): R-914-1 risolta prima del commit 3457977c (stato, bacheca e memoria aggiunti all'indice, blob dd32cf10 e 0ca00801 come rivisti, marcatore rigenerato). R-914-2 portata nella riga della macchina dei merge di `reports/stato_progetto.md` col commit di fine-task. Cosmetica sulla data: riga della bacheca ridatata 2026-12-02 nel commit di fine-task.

### Commit 5ef69f7e (secondo merge, origin/main a490de73) — review #916-BOT (verdetto integrale)

## VERDETTO: APPROVATO CON RISERVE

Review **#916-BOT**: secondo merge in corso di origin/main a490de73 (entra la #423: firme e scheda del CRM) nel ramo `claude/bot-gravita-etichetta` (HEAD e222d635, PR #424). Ho preso #916 perché #914-BOT, #914-MERGE, #914-MV e #915-MV sono già usati. Hash del diff staged: be808cc71869f9fa2f815d67f9f51913e8fdaa2defba48ce6253d071ba14922b. Non l'ho cambiato: la mia memoria è aggiornata solo nel working tree.

Prima della review ho letto CLAUDE.md (già in contesto: sez. 5, 8, 10), `reports/stato_progetto.md` (righe 9, 11, 13, 21-24 dello staged) e la coda di `.claude/agents/memoria_revisore.md`, comprese #914-MERGE e la sua lezione «leggere il verdetto FINALE del bot di ogni PR entrata».

### Elementi del diff esaminati
- `scripts/bot_esito.py:673` — `_decidi_verdetto` con `minori` (la #424), insieme a `scripts/bot_esito.py:83` (le voci della #428 in `MACCHINA_BOT`). Rischio esaminato: che il merge con la #423 cambi il blob o la logica. Esito: **ok**. Il blob staged è 8eed032a, uguale a HEAD; main non ha toccato il file dalla base (main = base). Sui 401 verdetti veri: stessi 5 cambi COMMENT→APPROVE rispetto a main, HEAD uguale allo staged su tutti.
- `tests/test_unit_verifica_bot.py:879` — `test_moduli_caricati_dalla_macchina_dei_merge`: la guardia sugli import del processo dell'esecutore. Rischio esaminato: che i cambi della #423 (`gas.py`, `modules/memory/store.py`, `modules/crm/`) facciano entrare nel processo dell'esecutore file fuori da `MACCHINA_BOT`. Esito: **ok**, verde nel checkout dove working tree e indice coincidono. Il blob del test è 78e99a6c, uguale a HEAD; main = base.
- `reports/stato_progetto.md:22` (contesto) — riga della macchina dei merge, unico conflitto. Rischio esaminato: perdere un lato. Esito: **ok**. Confronto parola per parola: base + «PR #428 MERGIATA il 30-11, ec95ed86» di main + R-914-2 del ramo; nient'altro cambia.
- `reports/stato_progetto.md:9` (contesto) — riga della #423, a cui hai aggiunto §0.5, §0.6 e §0.7 del suo handoff. Rischio esaminato: un pezzo aperto di handoff o ultimo_report della #423 che va perso. Esito: **ok** per i report. Riga per riga:
  - §0.1 merge: fatto.
  - §0.2, §0.3, §0.4: già nella riga.
  - §0.5, §0.6, §0.7: portati.
  - §7: R-876-2, V-1 del bot su 1207b3ef, V-2 su 8c0203b9 / R-868-3 e V-2 su cf544ad6 sono nella riga 9; R-864-7 è in `reports/stato_progetto.md:11`, R-854-2 in `reports/stato_progetto.md:13`; il residuo della voce 9 e il «non provato sul Mac/iPhone» sono presenti.
  - «Cosa devi fare tu» dell'ultimo report: tutto coperto. Le voci 7 e 8 della coda restano in `reports/coda_notte.md`, che arriva da main.

### Merge, blob per blob
- Il codice dei due lati è disgiunto. I 12 file di main (gas.py, modules/crm/*, modules/memory/store.py, scripts/crm/*, test di crm e kernel, coda_notte, report_notte, guida del CRM) hanno HEAD = base e nello staged sono uguali a MERGE_HEAD. `bot_esito.py`, il test, i 3 file `verdetto_*` e handoff, ultimo_report e diff_sessione nello staged sono uguali a HEAD.
- `git diff --cached origin/main` tocca 11 file: i 9 del ramo più stato e bacheca, come dichiarato. `ls-files -u` è vuoto, `diff --cached --check` è pulito, 0 marcatori, 0 caratteri Cf nuovi (la memoria ne ha 5 su tutti e tre i lati).
- Memoria e bacheca: unione vera. 0 righe mancanti da HEAD o da main, nessuna riga con più copie che nei due lati, nessuna riga tolta da un lato e rimasta. Memoria: 1871 righe di base, +11 da HEAD, +20 da main = 1902. Bacheca: 35, +1, +1 = 37, con la riga del 2026-12-02 in cima.

### Test (checkout, working tree uguale all'indice)
- pytest su verifica_bot, crm, esecutore e cassetta: **1239 passed**.
- `python tests/test_unit_kernel.py`, come lo lancia la CI: **1225 PASS / 0 FAIL**. La #423 dichiarava 1229 in locale: `gas.py` e il test sono identici a main, quindi lo scarto viene dall'ambiente (salti per modello di embedding o variabili), non dal merge.

### Riserve
- **R-916-1 BASSA (regola 3, è la lezione di #914-MERGE applicata alla PR i cui report scarti).** Il verdetto FINALE del bot sulla #423 (head 4b5ccc29, del 2-12 alle 00:28, quindi DOPO i suoi report) ha due finding che non sono in nessun report (`git grep` di «4b5ccc29» e «nome_e_porta» su `reports/` non trova niente):
  - V-1 BASSA: il tetto dei 50 tag del riepilogo (`gas.py:4037`, `_tag_serve_nel_riepilogo`) si riempie anche di tag falsi scritti in un messaggio user. I tag veri escono dal riepilogo e arriva una notifica doppia, mai una riesecuzione. Parente di R-876-2, ma l'effetto sul tetto nasce dalla #423.
  - V-2 COSMETICA: `nome_e_porta` (`modules/crm/server.py:366`) non ha un test diretto (IPv6 con porta, parentesi non chiusa).

  Da aggiungere alla riga 9 dello stato, insieme o prima del commit del merge. Se le porti prima, rigenera il marcatore con `segna_review_ok.sh` dopo averle aggiunte all'indice.
- COSMETICA: la riga 9 dello stato dice «mergia dell'operatore il 2-12» ma non «MERGIATA il 2-12, a490de73», a differenza della riga della #428.

### Rischi esclusi (non verificati)
- La CI vera sul commit di merge e l'handoff-check: l'handoff lo riscrivi a fine task.
- Le suite voce, web e hooks: quei file non sono toccati né da questo merge né dalla #423.
- Il comportamento sul Mac della #423 (flock su APFS, launchd, Tailscale): non riproducibile qui.
- La V-1 del bot sulla #423 nel merito: l'ho solo riportata, non l'ho riprodotta.

### Memoria
- In coda a `/home/user/Gas/.claude/agents/memoria_revisore.md` (solo working tree, +2 righe; l'indice resta be808cc7) ho aggiunto la riga #916-BOT e una lezione che corregge quella di #914-MERGE: il verdetto finale del bot va letto anche per la PR i cui report si scartano, perché il bot gira sull'head del fine-task, dopo che quei report sono scritti.
- Non ho committato e non ho lanciato `commit_memoria_revisore.sh`: lo hai chiesto tu, e durante un merge il commit parziale non è possibile. La memoria la aggiungi tu all'indice, come previsto.

File di lavoro: `/tmp/claude-0/-home-user-Gas/9f559db5-e5db-51c1-9c6f-7316f8e7adce/scratchpad/rev897/` (contiene `kernel916.txt` e `conf.py`).

Esito delle riserve (mio): memoria aggiunta all'indice e marcatore rigenerato prima del commit 5ef69f7e. R-916-1 e la cosmetica («MERGIATA il 2-12, a490de73») portate nella riga della #423 di `reports/stato_progetto.md` col commit di fine-task.

## §5 DELTA TEST DEL MOTORE

- `tests/test_unit_verifica_bot.py`: 632 → 752 (f7903de0) → 767 (81c9a292) → 775 (2022f2e5) → 784 (ba3460cd) → 789 (3d9834bb) → 808 (3457977c, merge di main: entrano i test della #428; invariato in 5ef69f7e). `python3 -m pytest -q tests/test_unit_verifica_bot.py` → `808 passed`.
- 31 casi parametrizzati di prima cambiano esito con l'etichetta confermata dal campo: spostati in `TestEtichettaDecide` con tre letture (confermata → APPROVE, etichetta tolta → COMMENT, campo discorde → COMMENT); nei test originali le stesse righe restano senza etichetta e COMMENT.
- Sui 401 verdetti veri del bot (PR #300-#414): cambiano solo i 5 falsi rossi (#358, #365, #394, #395, #411), nessun sì diventa NO. In più il sesto (#429 su ac84b3da) con test.
- Nessuna modifica a gas.py: suite del kernel non toccata.

## §6 STATO CI

- f7903de0, e4af4eb6, 79ee9d18: nessuna run su questi SHA (pushati insieme a 81c9a292).
- 81c9a292: CI failure (handoff-check prima del commit dei report); verifica-bot skipped.
- 4a404c92: CI success; il check `verifica-bot` dell'App va letto sulla PR.
- fe00ce36, d7192129, 2022f2e5: nessuna run su questi SHA (pushati insieme a 7bab85b9).
- 7bab85b9: handoff-check success; unit-suite in corso alla scrittura; check `verifica-bot` **failure** «finding MEDIA» su un verdetto di sole BASSE (falso rosso del classificatore di main: «gravità grave», «alta copertura» nel testo; NO definitivo su quello SHA). Verifica esterna #424 (https://github.com/Gasss23/Gas/pull/424#issuecomment-7280945396): APPROVATO CON RISERVE, V-1 MEDIA (R-894-1/2) chiusa in ba3460cd.
- b41cd3b5, ba3460cd: nessuna run su questi SHA (pushati insieme a 56ef6481).
- 56ef6481: handoff-check success; check `verifica-bot` failure con una V-1 MEDIA vera (esenzione anche nella coda), chiusa in 3d9834bb. Verifica esterna su 56ef6481 (https://github.com/Gasss23/Gas/pull/424#issuecomment-7281502132): APPROVATO CON RISERVE, solo BASSE (R-895-1 ripresa, chiusa in 3d9834bb).
- 26aeef1c, 3d9834bb: nessuna run su questi SHA (pushati insieme a 4981588b).
- 4981588b: unit-suite success, handoff-check success, verifica-bot **neutral** (bot APPROVATO CON RISERVE senza finding ALTA/MEDIA; macchina del bot, decide l'operatore).
- 3457977c: nessuna run su questo SHA (pushato insieme a e222d635).
- e222d635: unit-suite success, handoff-check success, verifica-bot **neutral** (bot APPROVATO CON RISERVE senza finding ALTA/MEDIA; V-1 BASSA, vedi §7; https://github.com/Gasss23/Gas/pull/424#pullrequestreview-6142714984). Poi main si è mosso (#423): PR in conflitto, secondo merge.
- 5ef69f7e (secondo merge di main) e il commit di fine-task: run non ancora disponibile alla scrittura dell'handoff (si legge con `gh api`).

## §7 RISERVE APERTE

- **Bot su e222d635, V-1 BASSA**: `tests/test_unit_verifica_bot.py:1764-1778` fissa APPROVE per quattro righe BASSE confermate dal campo il cui corpo chiede di correggere prima del merge (su main sono NO). È il residuo dichiarato in §0; fix proposto dal bot: tenere come segnale di stop le frasi sul merge, oppure lasciare quelle righe a NO. Decide l'operatore.
- **R-916-1 BASSA, fuori da questa PR** (verdetto finale del bot sulla #423, head 4b5ccc29): V-1 BASSA tetto dei 50 tag del riepilogo riempito da tag falsi; V-2 COSMETICA `nome_e_porta` senza test diretto. Portata nella riga della #423 di `reports/stato_progetto.md`.
- **R-914-2 BASSA, preesistente su main** (V-1 del bot su 160510f1 della #428, persa al merge della #432): `reports/bacheca.md` e `reports/mani_voce_piano.md`, letti dall'esecutore, non sono in `MACCHINA_BOT`. Portata nella riga della macchina dei merge di `reports/stato_progetto.md`.
- R-914-1 risolta prima del commit 3457977c. Cosmetiche #914-BOT: data della riga in bacheca corretta (2026-12-02); la riga dello stato non elenca V-2/V-3 delle verifiche esterne né la nota #896, coperte dal limite dichiarato.
- R-895-1 CHIUSA in 3d9834bb (unione delle coppie delle due regole). V-1 MEDIA del bot su 56ef6481 CHIUSA in 3d9834bb (la coda del verdetto si legge come su main).
- **R-896-1 BASSA** — manca il test della metà `_CITAZIONE_CORPO` dell'unione (casi che uccidono il mutante nel verdetto #896-BOT).
- Nota COSMETICA #896-BOT: se la coda non è riconosciuta («Raccomandazione:» minuscolo, FINDING che ricompare, nessun FINDING), l'etichetta decide anche lì («il difetto è grave» passa, «— grave: bypass» resta NO).
- Verifica esterna su 56ef6481, V-3 (BASSA): con etichetta e campo concordi passano anche «Gravità reale: alta» e «x is critical» minuscoli.
- **R-895-2 BASSA** — test mancanti per le singole regole del dubbio (10 mutanti vivi, casi che li uccidono nel verdetto #895-BOT).
- **R-895-3 BASSA** — backtick accoppiati fra righe dello stesso paragrafo; id col trattino Unicode («V‑2») non fa scattare il taglio (come V-1/V-2 del bot sulla #429).
- V-2 della verifica esterna #424 (BASSA): con etichetta e campo concordi passano anche frasi minuscole forti («ma sta rompendo la produzione, bloccante», «in realtà è alta la gravità», «x; V-2 → grave»), dichiarate in §0. V-3 (BASSA): la difesa dipende dal campo scritto dallo stesso modello.
- Nota #888-BOT e V-1 del bot su 7bab85b9: le regole nuove su tutta la sezione FINDING («gravità X», id con gravità) bloccano anche frasi come «Nessun finding di gravità alta» (verso sicuro).
- Il bot di main dà failure sui verdetti di questa PR quando parlano di parole di gravità: per il ruleset serve un commit nuovo o la decisione dell'operatore.
- Decisione dell'operatore (#888-BOT): con etichetta e campo concordi, una gravità minuscola nel corpo non blocca più.
- Preesistente: regola R-159-3 (`_FINDING_GRAVITA`) quadratica su righe lunghe con tanti id senza parentesi.

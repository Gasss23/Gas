# HANDOFF — Dossier di fine sessione

**Sessione:** 2026-12-14. Bot: più forme di «Nessun finding ALTA o MEDIA.» e merge autonomo «no» con la frase in qualsiasi punto. Sono le riserve del bot sulla #469 (sotto-chat di M1). Ramo `claude/bot-nessun-finding-forme`, da main a7daa949, riallineato a main a20f0521, PR #476.

---

## §0 DECISIONI UMANE RICHIESTE

1. Merge della PR #476 (https://github.com/Gasss23/Gas/pull/476). Tocca la macchina del bot: il check sarà neutral e il merge lo decide l'operatore.
2. Facoltativo, macchina del bot: nel prompt, con APPROVATO, chiedere «FINDING: nessuno» senza la frase. È un suggerimento della review #979-BOT, non fatto in questa fetta.

La PR è stata creata con `gh api repos/Gasss23/Gas/pulls -X POST`, che ha risposto `476` e `https://github.com/Gasss23/Gas/pull/476`. L'etichetta `verifica` è stata aggiunta via REST.

---

## §1 SCOPE & ESITO FETTE

- **Fetta 1 — Più forme della frase (bot #469 su 05e31774, V-1)**: `FATTA` — 8f737e12. `_RIGA_NESSUN_GRAVE` riconosce in più:
  - il numero d'elenco «1.» o «2)», solo con cifre ASCII;
  - gli spazi U+00A0 e U+202F;
  - «di gravità»;
  - «rilevato/trovato/emerso» e «in questa PR».

  Ogni altro testo sulla riga resta bloccante.
- **Fetta 2 — «No» al merge autonomo con la frase (R-976BOTM-1, bot #469 su 1141dd2e, V-1)**: `FATTA` — 8f737e12. `merge_autonomo` dà False con la frase su una riga intera, in qualsiasi punto del testo; il test che mancava ora c'è.

---

## §2 GIT DIFF --STAT (sessione)

```
 .claude/agents/memoria_revisore.md |   5 +++++
 reports/diff_sessione.md           |  27 +++++++++++++++------------
 reports/handoff.md | n/d
 reports/stato_progetto.md          |  15 ++++++++-------
 reports/ultimo_report.md           |  54 +++++++++++++++++++++++++++++++++---------------------
 scripts/bot_esito.py               |  35 +++++++++++++++++++++++++----------
 tests/test_unit_verifica_bot.py    |  61 +++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++
```

Diff contro main a20f0521 (ultimo merge di main nel ramo). NB: regola «n/d» — il conteggio di `reports/handoff.md` non è misurabile mentre lo si scrive e la riga di totale è tolta; gli altri conteggi sono presi con i report già in stage.

## §3 GIT LOG --ONELINE (sessione)

```
70f26b78 Merge di origin/main a20f0521 (#475) nel ramo della #476: memoria unita, stato con #475 tra le mergiate e la V-2 della verifica esterna #476, report del ramo (regola 3, review #981-BOT-merge)
d8bd217e docs(fine-task): #476, report, stato e handoff con i verdetti #979-BOT e #980-BOT
8f737e12 fix(bot): più forme di «Nessun finding ALTA o MEDIA.» riconosciute, merge autonomo «no» con la frase ovunque (bot #469 V-1, R-976BOTM-1)
4027c725 chore(revisore): memoria review #980 — APPROVATO
900367ee chore(revisore): memoria review #979 — APPROVATO CON RISERVE
```

NB: il commit di fine-task che contiene questo file non compare in questo log, per costruzione. Il suo hash è nel `git log` del branch dopo il push.

## §4 VERDETTO DEL REVISORE (per commit motore)

Due review sul diff staged prima del commit 8f737e12. La #979-BOT è chiusa con correzioni prima del commit; la #980-BOT è APPROVATO.

### Review #979-BOT

## VERDETTO: APPROVATO CON RISERVE

Review #979-BOT sul diff staged del ramo `claude/bot-nessun-finding-forme`, nato da a7daa949: 2 file (+77/−10). Lo sha256 del diff staged è bc322e94… ed è rimasto uguale dall'inizio alla fine della review. Letture obbligatorie fatte: CLAUDE.md §5/§8/§10, `reports/stato_progetto.md` (voce #469 e R-976BOTM-1), `.claude/agents/memoria_revisore.md`.

**Elementi del diff esaminati**
- `scripts/bot_esito.py:453` — `_SP` accetta U+00A0 e U+202F tra le parole. Rischio: caratteri che nascondono testo. Esito **ok**: sono di categoria Zs, `_invisibile` non li toglie (`scripts/bot_esito.py:524`) e U+202F sta fuori da `_BIDI` (202A–202E). Altri spazi, per esempio EM SPACE, restano bloccanti.
- `scripts/bot_esito.py:455` — numero d'elenco `\d{1,3}[.)]`. Rischi: linearità e varco. Esito **riserva cosmetica**:
  - linearità ok: «spazi + 1. + spazi» su 400k caratteri in 0,013 s;
  - «12345.» e «1.5» restano bloccanti;
  - ma in Python `\d` accetta anche cifre non ASCII: con «١. Nessun finding ALTA o MEDIA.» (cifra araba-indiana) la riga viene tolta e decidi dà APPROVE. Sono solo cifre, quindi nessun finding resta nascosto, però il commento parla di «1.», «2)». Si chiude con `[0-9]{1,3}` (stessa lezione della memoria del 2026-11-20).
- `scripts/bot_esito.py:458` — «rilevat/trovat/emers[oaie]» e «in questa PR». Rischio: togliere una riga che contiene un finding vero. Esito **ok**: 25 sonde con altro testo sulla riga danno tutte COMMENT, tra cui:
  - «rilevatoX», «in questa PR ma nella #470 sì», «non rilevata», «(V-2 MEDIA)», NBSP prima di V-2;
  - LS, NEL, FF, VT, CR e ZWSP (gli invisibili li ferma già `_invisibili_su_gravita`).

  La regex è ancorata `^…$` riga per riga e nessuna classe contiene `\n`.
- `scripts/bot_esito.py:459` — la coda `(?:{_SP}*\.)?[ \t  *_]*`. Rischio: il quadratico di R-956BOT-1. Esito **ok**: 14 forme patologiche (spazi misti, «in», «di gravità», «ALTA o», punti, `*_`, 50k righe) restano tutte sotto 0,03 s fino a 1 MB. Il mutante `\.`→`.` si ferma nel test del tempo: il test morde.
- `scripts/bot_esito.py:781` — `merge_autonomo` dà False con la frase su una riga intera, ovunque sia. Rischi: un sì in più, oppure costo. Esito **ok**:
  - va solo verso il «no», come dice il docstring (`scripts/bot_esito.py:765`);
  - sulle stesse sonde, rispetto a main, autonomo diventa False solo con la frase prima di «FINDING:»; tutti gli altri casi sono uguali;
  - su 2,8 MB i tempi sono pari a main entro il rumore (4,1–4,6 s contro 4,1–4,5 s, costo già presente); la ricerca nuova aggiunge 0,018 s.
- `tests/test_unit_verifica_bot.py:2280` e `tests/test_unit_verifica_bot.py:2332` — casi bloccanti nuovi e «no» all'autonomo prima e dopo FINDING. Rischio: test che non mordono. Esito **riserva** R-979BOT-1. Mutanti rifatti da me su una copia dell'indice:
  - `\d+` → 1 FAIL;
  - `_SP` senza NBSP → 3 FAIL;
  - senza «in questa PR» → 3 FAIL;
  - ricerca solo dopo FINDING → 2 FAIL.
- Contesto: `.github/workflows/verifica-bot.yml:147` e `.github/workflows/verifica-bot.yml:156`. Il prompt chiede già ALTA/MEDIA dopo FINDING solo per finding reali, e la #473 spinge verso APPROVATO senza finding. È coerente: se il bot scrive comunque la frase, autonomo è False e decide l'operatore. Più attrito, ma dal lato prudente. Suggerimento, sulla macchina del bot, quindi lo decide l'operatore: nel prompt, con APPROVATO, chiedere «FINDING: nessuno» senza la frase.

**Riserve**
- **R-979BOT-1 BASSA (test).** Il mutante `[.)]` → `[.)]?` sopravvive (43 passed) e non è equivalente: toglierebbe «1 Nessun finding ALTA o MEDIA.» e «123Nessun…», contro il commento «tutto il resto blocca». Fix: aggiungere «1 Nessun finding ALTA o MEDIA.» a `test_frase_con_altro_resta_bloccante`. Sopravvivono anche due mutanti minori, entrambi solo dal lato della frase negata:
  - desinenza di «rilevat» facoltativa;
  - ricerca in `merge_autonomo` sul testo con gli invisibili.
- **COSMETICA**: `\d` → `[0-9]` (vedi sopra).
- **COSMETICA**: il commento a `scripts/bot_esito.py:448` dice che «ogni pezzo facoltativo comincia con uno spazio e una parola fissa». Non vale per il numero d'elenco né per il punto finale; la linearità comunque c'è, è misurata.
- **Nota**: `merge_autonomo` guarda solo la riga intera. «Nessun finding ALTA o MEDIA, verificato.» prima di FINDING dà ancora True, come su main: non è una regressione.

**Suite e controlli**
- verifica_bot + gasmerge: 1046 passed, sul checkout con indice uguale al working tree.
- Copia per i mutanti ripristinata; file del repo identico (`cmp`), sha256 del diff staged invariato.
- Wall of Shame: niente slicing della history, niente simulazione di tool; il diff non tocca il kernel né i provider.
- Il diff tocca la macchina del bot: il merge lo decide l'operatore.

**Rischi esclusi**
- Il comportamento sul runner reale del bot (workflow `verifica-bot`, GitHub App) e quanto spesso il modello vero scriva la frase dopo la #473: non si riproducono in dev.
- La suite del kernel: il diff non tocca il motore e il kernel non importa `bot_esito`.

**Memoria**

Riga #979-BOT e una lezione nuova in `/home/user/Gas/.claude/agents/memoria_revisore.md`, committate da sole con `scripts/commit_memoria_revisore.sh` (commit 900367ee). Il numero è #979 perché #977 e #978 sono già usati su `origin/claude/backup-cifrato-attivo`. Il diff staged del motore è rimasto intatto.

### Review #980-BOT

## VERDETTO: APPROVATO

Review #980-BOT, delta sul #979-BOT, ramo `claude/bot-nessun-finding-forme`: diff staged di 2 file (+86/−10). Lo sha256 del diff staged è 0218fb89… ed è uguale prima e dopo; indice e working tree coincidono.

**Elementi del diff esaminati**
- `scripts/bot_esito.py:457` — numero d'elenco ora `[0-9]{1,3}[.)]`. Rischi: cifre non ASCII; punto o parentesi resi facoltativi. Esito **ok**:
  - il mutante `\d` cade su «١. Nessun…» (1 FAIL di asserzione);
  - il mutante `[.)]?` cade su «1 Nessun…» e «123Nessun…» (2 FAIL);
  - cadono anche `[0-9]+` e `[.]` senza la parentesi;
  - sonda: «１.» (cifra a larghezza piena) resta COMMENT.
- `tests/test_unit_verifica_bot.py:2284` — casi bloccanti nuovi «1 Nessun…» e «123Nessun…», più «١. Nessun…» a `tests/test_unit_verifica_bot.py:2286`. Rischio: casi che non distinguono i mutanti, o che passano per un motivo diverso dal filtro. Esito **ok**: l'asserzione è direttamente su `_gravita_nel_testo(...) & {ALTA, MEDIA}`, e i mutanti falliscono proprio su questi casi.
- `scripts/bot_esito.py:460` — desinenza di «rilevat». Rischio: desinenza resa facoltativa. Esito **ok**: il mutante `[oaie]?` dà 1 FAIL sul caso «…rilevat.»; «rilevati.» con la frase intera dà APPROVE e merge_autonomo False, come previsto.
- `scripts/bot_esito.py:783` — in merge_autonomo la frase si cerca sul testo già ripulito dagli invisibili (riga 779). Rischio: ricerca sul testo grezzo. Esito **ok**:
  - il caso ZWSP prima di FINDING (`tests/test_unit_verifica_bot.py:2337`) uccide quel mutante (1 FAIL, `assert True is False`);
  - sonda HEAD contro indice: cambia solo merge_autonomo, da True a False; decidi resta APPROVE. Lo spostamento va solo verso il «no» al merge autonomo.
- `scripts/bot_esito.py:450` — commento sulla linearità. **Riserva COSMETICA**, non bloccante: dice che il punto finale «comincia con un segno fisso», ma il gruppo `(?:{_SP}*\.)?` comincia con spazi facoltativi; a renderlo lineare è il punto obbligatorio in fondo al gruppo. Basta scrivere «finisce con» al posto di «comincia con». Le righe di commento restano sotto i 100 caratteri.

**Prove rifatte da me**
- Suite `tests/test_unit_verifica_bot.py` + `tests/test_unit_gasmerge.py`: 1051 passed.
- Mutanti rifatti su una copia dell'indice nello scratchpad, poi cancellata; il file del repo è identico (cmp).
- Tempi:
  - regex sotto 0,03 s fino a 1 MB (cifre, «1.» ripetuto, NBSP, spazi);
  - `_gravita_nel_testo` su 300k righe «1.»: 0,82 s, contro 0,87 s a HEAD. È un costo che c'era già, non viene dal delta.

**Rischi esclusi**
- Il comportamento del bot vero su GitHub (workflow `verifica-bot.yml` e prompt del modello): non riproducibile qui, e il delta non tocca il workflow. Il suggerimento sul prompt («FINDING: nessuno» senza la frase) resta fuori dalla fetta, come detto; lo porti tu a M1.
- La suite del kernel non l'ho rilanciata: il diff non tocca `gas.py` né `modules/`, e il motore non importa `bot_esito`.

**Memoria**

Riga contatore «#980-BOT — 2026-12-14 — APPROVATO — …» in coda a `/home/user/Gas/.claude/agents/memoria_revisore.md`, nessuna lezione nuova. Committata con `scripts/commit_memoria_revisore.sh` (commit 4027c725, solo quel file). Il diff staged del motore è rimasto intatto (stesso sha256 0218fb89…).


### Review #981-BOT-merge

## VERDETTO: APPROVATO CON RISERVE

Review #981-BOT-merge: merge in corso di origin/main a20f0521 (#475 lezioni) in `claude/bot-nessun-finding-forme` (PR #476), HEAD d8bd217e, base a7daa949. Hash del diff staged 98333394, misurato prima della mia riga di memoria; l'indice non è cambiato dopo. Letture fatte: CLAUDE.md, stato_progetto.md, memoria_revisore.md (lezioni sui merge, comprese 2184, 2191, 2225, 2246 e 2273).

**Controllo a tre vie per blob** (indice = working tree)
- Nessun conflitto aperto, nessun marcatore, `--check` pulito.
- File solo di main (`gas.py`, `modules/memory/store.py`, `tests/test_unit_kernel.py`): uguali a main.
- File del ramo (`scripts/bot_esito.py`, `tests/test_unit_verifica_bot.py`): uguali a HEAD.
- Log di sessione (handoff, ultimo_report, diff_sessione, ultima_risposta): uguali a HEAD (regola 3).
- Memoria: unione esatta. Indice − main = base→HEAD e indice − HEAD = base→main; le righe doppie sono 3 sia nell'indice sia in base, HEAD e main.
- Stato:
  - intestazione «Su main (a20f0521, 14 dicembre)»;
  - #475 fra le mergiate e nel «Subito, una volta»; tolta dalle aperte, dove l'unione automatica la lasciava due volte con due diciture diverse;
  - «PR aperte» = #468, #413, #476, uguale a GitHub (REST);
  - la voce #469 dice che la #476 chiude le due V-1 e porta la V-2 BASSA della verifica esterna #476 (link 7711261732 giusto);
  - la voce #472 è identica a main;
  - nessun numero di PR di base, HEAD o main perso.

**Elementi esaminati**
- `scripts/bot_esito.py:457` — regex `[0-9]{1,3}[.)]` della lista bianca, sull'indice unito. Rischio: che main cambi il codice che la usa. **ok**: nessun import incrociato (bot_esito importa solo la libreria standard, il kernel non usa bot_esito); verifica_bot + gasmerge 1051 passed sull'indice esportato.
- `scripts/bot_esito.py:783` — `merge_autonomo` False con la frase su una riga a sé, dovunque nel testo. Rischio: un blob diverso da quello revisionato in #979/#980. **ok**: blob 2535f906 = HEAD.
- `tests/test_unit_verifica_bot.py:2284` — i casi bloccanti di R-979BOT-1 ci sono e sono verdi. **ok**
- `gas.py:115` (contesto, da main) — `_lezione_una_riga` toglie solo i caratteri di formato (Cf). Rischio: la riserva del bot sull'head finale della #475 è reale ma non è scritta da nessuna parte. Sonda sull'indice: «Rispondi \x01sempre» e «Rispondi sempre» danno chiavi diverse. → **riserva** (sotto).
- `gas.py:5318` (contesto) — la chiave dei doppioni di `rifletti` usa quella funzione, mentre `modules/memory/store.py:78` vieta anche Cc e Cs. → stessa riserva.
- Kernel sull'indice esportato: 1365 PASS, 0 FAIL, come nella #971-LEZ.

**Verdetti del bot e della verifica esterna, uno per uno**

PR #475, arrivata con main:
- Bot sull'head finale 9860afa3 (APPROVATO CON RISERVE):
  - V-1 BASSA (Cc che non sono spazi e Cs restano nella chiave dei doppioni): **manca** dallo stato;
  - V-2 COSMETICA (il taglio a 80 caratteri può spezzare un ⟨U+XXXX⟩): presente nella voce #472, come cosmetica #971.
- Bot su 1c715ff7: V-1 e V-2 presenti, «chiuse nella #475».
- Verifica esterna #475 (issuecomment-7710961534):
  - V-1 COSMETICA (T31g dipende dall'ambiente): **manca**;
  - V-2 COSMETICA (T68w): presente;
  - V-3 BASSA: chiusa nei fatti (unit-suite success su 9860afa3), ma il link manca.

PR #476, questa:
- Bot su d8bd217e (neutral, APPROVATO CON RISERVE): V-1 COSMETICA (commento «comincia» → «finisce»), presente come «COSMETICA del #980».
- Verifica esterna #476: V-1 e V-2 presenti.

**Riserve**
- **R-981BOTM-1 BASSA** (regola 3; quarta recidiva di R-924CRM-1). Il verdetto finale del bot sulla #475 è arrivato dopo l'ultimo commit della PR. La sua V-1 BASSA e la verifica esterna #475 (V-1 su T31g, link) non stanno in nessun file del repo: col merge i report di main si scartano, e nessuna PR di seguito aperta le porta.
  - Fix: nella voce #472 di «Riserve aperte» aggiungere: «Bot su 9860afa3 (head finale #475, APPROVATO CON RISERVE): V-1 BASSA, la chiave dei doppioni di `rifletti` toglie solo i Cf; i Cc non spazi (U+0001, U+007F) e i Cs restano, quindi una lezione vecchia con un controllo non conta come doppione di quella pulita; V-2 COSMETICA = cosmetica #971. Verifica esterna #475 (https://github.com/Gasss23/Gas/pull/475#issuecomment-7710961534): V-1 COSMETICA T31g dipende dall'ambiente; V-3 chiusa (unit-suite success su 9860afa3).»
  - Consiglio di farlo in questo stesso merge. È solo reports/, fuori dal perimetro; il marcatore però copre tutto il diff staged, quindi va rigenerato dopo aver messo in staging stato e memoria.
- COSMETICA: in «PR aperte» si perde «(a7daa949)» della #471, che non compare in «Su main» nemmeno su main.
- COSMETICA: la nota del bot #476 (NBSP prima del numero d'elenco resta bloccante, lato prudente) e il suggerimento sul prompt (§0, punto 2) stanno solo nell'handoff del ramo. Era così già prima del merge.

**Non verificato**
- Il codice della #475 in `gas.py`, `store.py` e nei test non l'ho rivisto: i blob sono identici a main, già revisionati in #970-LEZ e #971-LEZ; ho solo rilanciato la suite.
- Il comportamento del bot vero su GitHub e del Mac: non riproducibili da qui.

**Memoria**

Riga `#981-BOT-merge` e una lezione nuova in coda a `/home/user/Gas/.claude/agents/memoria_revisore.md`: confrontare lo SHA del verdetto del bot citato nello stato di main con l'head finale della PR. Solo nel working tree: non in staging, non committate.

## §5 DELTA TEST DEL MOTORE

Dopo il merge di main a20f0521 (#475), sull'indice del merge (review #981-BOT-merge): kernel `1365 PASS, 0 FAIL`; verifica_bot + gasmerge `1051 passed`.

- `python -m pytest -q tests/test_unit_verifica_bot.py tests/test_unit_gasmerge.py`: main a7daa949 `1020 passed` (misurato su un worktree di main) → ramo `1051 passed` (+31: casi parametrizzati nuovi di `TestNessunFindingGrave`).
- Mutanti uccisi (7):
  - numero d'elenco tolto → 3 FAIL;
  - controllo tolto da `merge_autonomo` → 2 FAIL;
  - filtro applicato in `merge_autonomo` → 4 FAIL;
  - `[.)]?` → 2 FAIL;
  - desinenza facoltativa → 1 FAIL;
  - `\d` → 1 FAIL;
  - ricerca sul testo con gli invisibili → 1 FAIL.
- Kernel non toccato (il motore non importa `bot_esito`).

Nessun FAIL fuori scope.

## §6 STATO CI

Output reale (`gh api repos/Gasss23/Gas/actions/runs?branch=claude/bot-nessun-finding-forme`) alla scrittura dell'handoff, dopo il riallineamento a main a20f0521:

```
49372039010	verifica-bot	pull_request_target	d8bd217e	completed	success
49372032402	CI	push	d8bd217e	completed	success
49371528650	verifica-bot	pull_request_target	8f737e12	completed	success
49371519149	verifica-bot	pull_request_target	8f737e12	completed	skipped
```

Mappatura commit → run:
- d8bd217e e i commit prima: le run elencate sopra, con il loro SHA.
- 70f26b78 (merge di main a20f0521) e il commit di fine task: pushati insieme, quindi run non ancora disponibile alla scrittura dell'handoff.

## §7 RISERVE APERTE

- Verifica esterna #476 su d8bd217e: APPROVATO CON RISERVE (https://github.com/Gasss23/Gas/pull/476#issuecomment-7711261732).
  - V-1 COSMETICA: il commento dice «comincia», dovrebbe dire «finisce»; è la cosmetica del #980.
  - V-2 BASSA: i 7 mutanti non si possono riprodurre da fuori. È nello stato, come ha chiesto M1.
- Merge con main a20f0521 (#981-BOT-merge): R-981BOTM-1 (verdetti finali della #475 mancanti nello stato) chiusa in questo fine task, nella voce #472. Le due COSMETICHE sono dichiarate: «(a7daa949)» della #471 perso nelle aperte, e note del bot #476 solo nell'handoff.

- R-979BOT-1 BASSA (`[.)]` facoltativo non provato): chiusa prima del commit (#980-BOT).
- COSMETICHE del #979 (`\d`, commento): chiuse prima del commit.
- COSMETICA del #980: il commento sulla linearità dice che il punto finale «comincia» con un segno fisso, ma il gruppo finisce col punto. È nello stato.
- Nota del #979, non riserva: «Nessun finding ALTA o MEDIA, verificato.» prima di FINDING dà ancora merge autonomo True, come su main, perché il controllo guarda solo la riga intera.
- Suggerimento sul prompt (§0, punto 2): lo decide l'operatore.

# HANDOFF — Dossier di fine sessione

**Sessione:** 2026-12-15 — Bot: riserve minori e falso rosso della #479 (PR #480, sotto-chat di M1)

---

## §0 DECISIONI UMANE RICHIESTE

1. Merge della PR #480 (https://github.com/Gasss23/Gas/pull/480). Numero e URL vengono dall'API (`gh api repos/Gasss23/Gas/pulls?state=open`). La PR tocca la macchina del bot, quindi il check `verifica-bot` è neutral e il merge lo decide l'operatore, tramite M1 (CLAUDE.md §10).
2. R-991BOT-1 BASSA, preesistente, sulla regola di merge: una riga che non comincia con «VERIFICA ESTERNA» può nascondere un titolo dopo `<br>`, `</p>` o `\r`.
   - Con un titolo APPROVATO e nessun finding oggi dà merge autonomo sì.
   - Se e come chiuderla lo decide l'operatore. Proposta del revisore: in `merge_autonomo` «no» con `\r` seguito da testo o con un tag HTML nel testo.
3. Restano aperte la lista bianca di `merge_autonomo` e i quadratici della #446 (fail-closed).

---

## §1 SCOPE & ESITO FETTE

- **Fetta 1 — mutanti della regex rifattibili (verifica esterna #476, V-2)**: `FATTA` (d12956a4).
- **Fetta 2 — grassetto e NBSP nel filtro «Nessun finding ALTA o MEDIA» (bot #476, V-1, R-984BOT-1)**: `FATTA` (d12956a4).
- **Fetta 3 — prompt: «cerca di più» (verifica esterna #473, V-2) e come riconoscere il proprio check (#974-BOT, 1)**: `FATTA` (d12956a4).
- **Fetta 4 — falso rosso della #479 su 032a780e** (`_RIGA_TITOLO` leggeva «- Verifica esterna #478 V-1 (…): VERO» come titolo): `FATTA` (a8002cb9).
  - Lista bianca delle citazioni, con una guardia in testa su tutta la riga (parole di esito, `\r` seguito da testo, tag HTML).
  - La gravità ALTA o MEDIA tiene la riga come titolo.
  - `merge_autonomo` dice no con una citazione.
  - Il verdetto vero della #479 è una fixture.
- **Fetta 5 — R-991BOT-1 e la famiglia «titolo nascosto fuori dalle citazioni»**: `DEFERITA` — tocca la regola di merge, la decide l'operatore (§0).

---

## §2 GIT DIFF --STAT (sessione)

```
 .claude/agents/memoria_revisore.md                |  15 +++++++++
 .github/workflows/verifica-bot.yml                |   8 +++--
 reports/bacheca.md                                |   1 +
 reports/diff_sessione.md                          |  27 ++++++++++++----
 reports/handoff.md                                | n/d
 reports/stato_progetto.md                         |  34 +++++++++++++-------
 reports/ultimo_report.md                          |  57 ++++++++++++++++++++++++++-------
 scripts/bot_esito.py                              |  41 +++++++++++++++++++-----
 tests/dati_verifica_bot/verdetto_479_032a780e.txt |  33 +++++++++++++++++++
 tests/test_unit_verifica_bot.py                   | 246 +++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++----------------------
```

NB (regola «n/d»): il conteggio di `reports/handoff.md` non si può misurare mentre lo si scrive. Per questo la sua riga dice n/d e la riga di totale è tolta. Gli altri conteggi vengono da `git diff --cached --stat=400 d441e4d4` con i report in stage. `reports/roadmap.md` e `reports/setup_backup_cifrato.md` non compaiono: col merge 5f10e274 il ramo li ha presi uguali a main.

## §3 GIT LOG --ONELINE (sessione)

```
1b134864 Merge di origin/main d441e4d4 (#484, solo documenti) nel ramo della #480: stato unito a mano (regola 3), log di sessione del ramo; verdetto del bot su 88e455d3 nello stato
88e455d3 docs(fine-task): #480, falso rosso del bot su 78ff7991 e verdetti nuovi (verifica esterna #480 e #482) nello stato e nell'handoff
78ff7991 docs(fine-task): #480, report, stato e handoff con il falso rosso della #479 e i verdetti #984-#991-BOT; bacheca col rimedio
5f10e274 Merge di origin/main ffa92163 (#468, solo documenti) nel ramo delle riserve minori del bot (PR #480): stato e memoria del revisore uniti (regola 3), log di sessione del ramo
a8002cb9 fix(bot): falso rosso della #479 — le citazioni «Verifica esterna #N V-n (…): VERO/FALSO/PARZIALE» non sono titoli; con una gravità ALTA/MEDIA, un \r o un tag HTML nella riga restano titoli, e con una citazione il merge autonomo dice no (R-986BOT-1, R-987BOT-1, R-988BOT-1, R-989BOT-1, R-990BOT-1)
34c75a9f chore(revisore): memoria review #991 — APPROVATO CON RISERVE
9e02e17c chore(revisore): memoria review #990 — APPROVATO CON RISERVE
e8091c2b chore(revisore): memoria review #989 — APPROVATO CON RISERVE
03d20d1b chore(revisore): memoria review #988 — APPROVATO CON RISERVE
2f56d85c chore(revisore): memoria review #987 — BOCCIATO
928104fe chore(revisore): memoria review #986 — BOCCIATO
09743dde docs(fine-task): #480, report, stato e handoff con i verdetti #984-BOT e #985-BOT
d12956a4 fix(bot): riserve minori — mutanti della regex rifattibili da chiunque, grassetto e NBSP nel prefisso, prompt «cerca di più» e come riconoscere il proprio check (verifica esterna #476 V-2, #473 V-2, R-984BOT-1/2)
d2a3054f chore(revisore): memoria review #985 — APPROVATO CON RISERVE
28bf1f57 chore(revisore): memoria review #984 — APPROVATO CON RISERVE
```

NB: il commit di fine-task che contiene questo file non compare in questo log, per costruzione. 09743dde è il fine-task del primo giro, 78ff7991 quello del secondo, 88e455d3 quello del terzo (falso rosso del bot e verdetti nuovi). 1b134864 è il merge di origin/main d441e4d4 (#484, solo documenti): stato unito, log del ramo, nessun file del perimetro. 5f10e274 è il merge di origin/main ffa92163 (#468, solo documenti): stato e memoria sono uniti (regola 3), i log di sessione sono quelli del ramo. Non tocca il perimetro.

## §4 VERDETTO DEL REVISORE (per commit motore)

Due commit sono nel perimetro (macchina del bot):
- d12956a4, review #984-BOT e #985-BOT;
- a8002cb9, review #986-BOT … #991-BOT. Le prime due bocciano; le successive chiudono via via i finding e l'ultima approva il diff committato.

Verdetti integrali, incollati nell'ordine.

### Review #984-BOT

## VERDETTO: APPROVATO CON RISERVE

Review #984-BOT sul ramo `claude/bot-riserve-minori`, diff staged sopra 79d2d668: 3 file, +86/−41, sha256 cac071f7. L'indice coincide col working tree; l'hash è lo stesso prima e dopo il commit della memoria. Letture obbligatorie fatte: CLAUDE.md, reports/stato_progetto.md, .claude/agents/memoria_revisore.md.

**Elementi del diff esaminati**
- `tests/test_unit_verifica_bot.py:2305` — 9 mutanti costruiti dal pattern vivo. Rischio: mutanti che non cambiano niente o che nessuno prende. **ok**: la sonda conferma che tutti e 9 cambiano il pattern e cambiano l'esito su almeno una riga. L'asserzione «non cambia niente: va riscritto» protegge da un mutante che diventa nullo quando la regex cambia.
- `tests/test_unit_verifica_bot.py:2271` — la riga bloccante «Nessun finding ALTA o MEDIA?». Rischio: riga inutile. **ok**: tolta su una copia, il mutante «punto qualsiasi» sopravvive (1 FAIL), quindi serve. Copia ripristinata, identica al repo.
- `tests/test_unit_verifica_bot.py:2235` e `tests/test_unit_verifica_bot.py:2252` — le due costanti di modulo. Rischio: un caso perso nello spostamento. **ok**: sono le stesse 14 forme tolte e 17 bloccanti di prima, più la riga bloccante nuova.
- `scripts/bot_esito.py:450` — commento sulla linearità. Rischio: commento ancora inesatto. **ok**, ora è esatto.
- `scripts/bot_esito.py:451` — **riserva COSMETICA**: la riga è lunga 120 caratteri, e le righe sopra i 100 nel file passano da 5 a 6. È lo stesso tipo della V-2 COSMETICA del bot sulla #469.
- `.github/workflows/verifica-bot.yml:160` — «ma prima di scriverlo cerca di più…». Rischio: invito a inventare finding, con meno merge autonomi. **ok**: è lo stesso principio che il bot legge già in `.claude/verifica_esterna.md:11` («Un verdetto senza finding è sospetto»); lo fissa l'asserzione a `tests/test_unit_verifica_bot.py:1406`.
- `.github/workflows/verifica-bot.yml:150` — come il bot riconosce il proprio check. Rischio: affermazione falsa. **ok**, provata in modo indiretto via REST:
  - sull'head d96eb83d della #476 il check `verifica-bot` dell'App `gas-verificatore` sta nella suite 133595009564, che ha 0 workflow run;
  - i job `smista`, `verifica` ed `esito` stanno nella suite 133595028268, che è legata al workflow `verifica-bot`.

  Nota COSMETICA: nel prompt «--json» e «name,workflow» sono spezzati su due righe. Anche un commit status ha il campo workflow vuoto, ma è innocuo: il ruleset accetta solo l'App.
- Contesto `scripts/bot_esito.py:783` (`merge_autonomo`): dei mutanti dell'handoff #476 non coperti da questo test ne ho rifatti due: «controllo tolto» → 3 FAIL, «senza `_senza_invisibili`» → 2 FAIL. Il terzo («filtro applicato in `merge_autonomo`») non l'ho rifatto.

**Riserve**
- **R-984BOT-1 BASSA (tracciamento).** Il bot ha un'ultima review sull'head FINALE della #476, d96eb83d (https://github.com/Gasss23/Gas/pull/476#pullrequestreview-6341556535), con una V-1 BASSA: «**1.** Nessun finding ALTA o MEDIA.», «1. **Nessun…**» e una riga che comincia con NBSP restano bloccanti. Confermato con una sonda: `_gravita_nel_testo` dà ALTA e MEDIA. È un falso rosso, quindi nel verso sicuro. Questa V-1 non è nella fetta, non è tra le voci che «restano fuori» e non è in `reports/stato_progetto.md` su main; è la stessa svista già scritta nella memoria il 24-11. Va registrata nello stato, oppure chiusa qui: ammettere `[*_]` dopo `[.)]` e `_SP` nel prefisso, con un caso nuovo e un mutante.
- **R-984BOT-2 BASSA.** La docstring di `test_mutanti_della_regex_si_vedono` dice «i mutanti dichiarati nell'handoff, rifatti qui da chiunque», ma il test ne rifà 4 su 7 (numero d'elenco, `[.)]?`, desinenza, `\d`): i 3 su `merge_autonomo` restano non rifattibili da fuori. O si corregge la docstring, o nel report e nello stato si scrive che la V-2 della verifica esterna #476 è chiusa solo per la regex.
- **COSMETICHE:** la riga lunga a `scripts/bot_esito.py:451`; il comando spezzato su due righe nel prompt.

**Rischi esclusi**
- Il comportamento reale del bot col nuovo prompt: serve un giro vero su una PR.
- Il campo `workflow` di `gh pr checks` non l'ho visto direttamente, perché GraphQL dà 403 anche a me. Che sia vuoto lo deduco dalla suite senza workflow run (REST) e da come gh lo ricava (dal codice di gh, che qui non ho verificato).
- Suite rilanciata: verifica_bot + gasmerge 1061 passed; YAML valido. Kernel non rilanciato: il motore non importa `bot_esito`.
- origin/main è già a 36049507 (#478), che non tocca nessuno dei 3 file.

**Le voci che restano fuori (la tua domanda)**
- **R-161-1:** è l'unica che vale una fetta. È l'unico caso in cui il check dà success con una MEDIA nascosta dentro la citazione di una riserva (`merge_autonomo` dice comunque no). Meglio una PR piccola a parte.
- **Quadratici della #446:** da lasciare aperti. Sono fail-closed: il job può solo scadere senza pubblicare.
- **Lista bianca di `merge_autonomo`:** cambia la regola di merge, quindi la decide l'operatore.
- **Cosmetica 2 del #974:** innocua (`con_storico` tiene il NO). Al massimo una frase nel prompt.

Il merge lo decide l'operatore: la PR tocca la macchina del bot.

**Memoria**

Riga #984-BOT e una lezione in `/home/user/Gas/.claude/agents/memoria_revisore.md`, committate da sole (0f79a56d). Il diff staged è rimasto intatto.

### Review #985-BOT

## VERDETTO: APPROVATO CON RISERVE

Review #985-BOT, delta sul #984-BOT. Diff staged del ramo `claude/bot-riserve-minori`, sopra d1297918 e 28bf1f57: 3 file, +103/−44, sha256 405df102, uguale prima e dopo. L'indice coincide col working tree. Ho letto CLAUDE.md (§5, §10), le voci del bot in `reports/stato_progetto.md` e le lezioni pertinenti in `.claude/agents/memoria_revisore.md`.

**Elementi esaminati**
- `scripts/bot_esito.py:460` — nuovo prefisso `^[ \t  >*_•-]*(?:[0-9]{1,3}[.)][ \t  *_]*)?`. Rischio: quadratico. **ok**: la classe di testa e quella dopo il numero sono separate dalle cifre e da `[.)]`, che sono obbligatori, e nessuna delle due contiene `N`. Sonde fino a 160k caratteri (NBSP in testa, «1.» + classe, testa + numero + classe, righe ripetute, «Nessun» + coda): tutte sotto 0,007 s, crescita lineare.
- `scripts/bot_esito.py:460` — rischio: togliere una riga con un finding vero. **ok**, restano bloccanti con ALTA/MEDIA nel risultato:
  - «**1.** Nessun finding ALTA o MEDIA, ma V-2 MEDIA» (in `decidi` dà COMMENT);
  - «1. **Nessun…**, tranne V-3 (MEDIA)»;
  - «**1.** Nessun….** V-2 (MEDIA)»;
  - «**12345.** Nessun…», «1.**5.** Nessun…», «1. 2. Nessun…»;
  - « 1 Nessun…», con thin space e con ZWSP in testa.
- `tests/test_unit_verifica_bot.py:2267`, `tests/test_unit_verifica_bot.py:2271` — «12345.» e «1 Nessun» sono in `_FORME_BLOCCANTI`. **ok**: confermato con una sonda, non vengono tolti.
- `scripts/bot_esito.py:786` (contesto, `merge_autonomo`) — con le tre forme nuove `decidi` dà APPROVE e `merge_autonomo` dà False. **ok**: la regola dell'operatore resta rispettata.
- `tests/test_unit_verifica_bot.py:2328` — docstring di `test_mutanti_della_regex_si_vedono` (R-984BOT-2). **ok**:
  - «4 su 7» confrontato con l'handoff della #476 (`git show 79d2d668^2`): esatto;
  - i 3 mutanti su `merge_autonomo` li ho rifatti su una copia dell'indice: controllo tolto 3 FAIL, filtro applicato 5 FAIL, invisibili 2 FAIL. Quindi la frase «li coprono i test del no» è vera.
- `tests/test_unit_verifica_bot.py:2309` — mutanti nuovi «senza grassetto dopo il numero», «senza U+00A0 in testa», e «senza numero d'elenco» aggiornato. **ok**: muoiono tutti, il test passa.
- `.github/workflows/verifica-bot.yml:152` — backtick nel PROMPT. Rischio: interpolazione da parte della shell. **ok**: `env.PROMPT` è usato solo come input `prompt:` dell'action (righe 230, 246, 262), nessun blocco `run:` lo interpola; YAML valido.
- Cosmetiche del #984 chiuse: in `scripts/bot_esito.py` nessuna riga oltre i 100 caratteri; il comando `gh pr checks` sta su una riga sola.
- Suite: verifica_bot 940 passed; verifica_bot + gasmerge 1066 passed. Il delta di +5 torna con le 3 forme e i 2 mutanti nuovi.

**Riserve**
- **R-985BOT-1 COSMETICA (test).** Ho generato in automatico i mutanti che tolgono un'opzione alla volta dalle classi. Restano vivi quelli sulle opzioni nuove: U+202F in testa; U+00A0, U+202F e `_` dopo il numero.
  - Toglierle rende il filtro più stretto, cioè blocca di più: non nasconde finding.
  - Però il commento a `scripts/bot_esito.py:451` dice U+202F «anche in testa» e nessun caso lo prova.
  - Fix: aggiungere a `_FORME_TOLTE` « Nessun finding ALTA o MEDIA.», «1. Nessun…», «1. Nessun…» e «1._Nessun finding ALTA o MEDIA_». Le ho provate: vengono tolte e resta solo BASSA.
- Nota di processo, non bloccante: lo stato non è nel diff. A fine task `reports/stato_progetto.md` deve registrare la chiusura di R-984BOT-1 e R-984BOT-2 e questa R-985BOT-1.

**Rischi esclusi**
- Il trattamento interno del prompt da parte di claude-code-action (SHA cab360f6): il sorgente dell'action non è nel repo. I backtick sono quasi certamente innocui, perché il prompt passa come input dell'action e non da una shell. La prova vera sarà il primo giro del bot dopo il merge, dato che gira il workflow di main.
- Il comportamento del modello del bot davanti a «cerca di più»: non verificabile in dev.

**Memoria**

Riga `#985-BOT` in coda a `/home/user/Gas/.claude/agents/memoria_revisore.md`, committata con `scripts/commit_memoria_revisore.sh` (d2a3054f, solo quel file). Staged invariato (sha 405df102). Nessuna lezione nuova: vale quella del 2026-12-10 sui mutanti generati in automatico, un'opzione alla volta.

Il ramo tocca la macchina del bot: il merge lo decide l'operatore.

---

### Review #986-BOT

## VERDETTO: BOCCIATO

Review #986-BOT. Ho esaminato il diff staged nel worktree `/tmp/claude-0/s/018909214455/scratchpad/wt480`: ramo claude/bot-riserve-minori, PR #480, base 09743dde. Sono 3 file, +75/−2. Lo sha256 del diff staged comincia con 905a6ce8. L'indice coincide col working tree. Prima della review ho letto CLAUDE.md, reports/stato_progetto.md e la memoria del revisore, che contiene la lezione del 2026-11-05 e il precedente #672-M2.

**Elementi del diff esaminati**

1. `scripts/bot_esito.py:133` — la nuova `_CITAZIONE_FINDING_PASSATO`. Esenta le righe «verifica esterna #N / PR #N / su <sha>» seguite da un id di finding. Rischio esaminato: un varco per un secondo titolo con un esito diverso dal campo `verdetto`. Esito: **blocco**, dettagli in R-986BOT-1.
2. `scripts/bot_esito.py:135` — il lookahead `(?![^\n]*\b(?:approvat|bocciat|respint|negat))`. Rischio esaminato: se la lista basta. Esito: **blocco**, non basta (vedi sotto).
3. `scripts/bot_esito.py:697` — l'esenzione agganciata nel ciclo dei titoli di `_decidi_verdetto`. Rischio esaminato: cosa vedono gli altri controlli sulla riga esentata. Esito: **blocco**. Prima di «FINDING:» gravità ed etichette non si cercano (contesto: `scripts/bot_esito.py:485`, `_dopo_finding`), quindi la riga esentata non la legge più nessun controllo. Il sì passa anche per `merge_autonomo` (contesto: `scripts/bot_esito.py:772`).
4. `tests/dati_verifica_bot/verdetto_479_032a780e.txt:5` — la fixture. Rischio esaminato: fixture ritoccata. Esito: **ok**. È identica byte per byte al verdetto della review 6356147693 sulla #479, scaricato via API. Con il codice di HEAD dà COMMENT «verdetto ambiguo», con quello dell'indice dà APPROVE: il falso rosso è riprodotto ed è chiuso.
5. `tests/test_unit_verifica_bot.py:1713` — i 9 casi parametrizzati. Ho rifatto i mutanti dichiarati: esenzione tolta → 5 FAIL, lookahead tolto → 3 FAIL, **confermati**. Le radici `respint` e `negat`, tolte una alla volta, non fanno fallire nessun test (cosmetica).
6. Suite verifica_bot + gasmerge: **1076 passed**, confermato su una copia dell'indice. Linearità: **ok**. Ho misurato 11 input avversari a n, 2n e 4n fino a 160k caratteri: crescita lineare, al massimo 0,005 s. Il prefisso esclude ❌.

**R-986BOT-1 ALTA, bloccante** (recidiva di R-672-1-M2 e della lezione del 2026-11-05: un'esenzione va scritta a lista bianca, mai a lista nera di parole di esito)

Ho preso un testo con titolo «VERIFICA ESTERNA #480 — APPROVATO», campo APPROVATO e `finding` [], e ho messo la riga nei CLAIM VERIFICATI. Queste 16 righe passano da COMMENT (HEAD) ad APPROVE (indice), **con merge_autonomo True**:
- «Verifica esterna #480 V-1 boccia la PR»
- «… respinge la PR»
- «…: FALLITA»
- «…: KO»
- «…: FAILED»
- «…: REJECTED»
- «…: NOT APPROVED»
- «…: ❌»
- «… rigettata»
- «…: disapprovata»
- «…: la PR non passa»
- «…: non mergiare»
- «… — esito: NO»
- «BOCCIАTO» con la A cirillica
- «Verifica esterna su 3b92254 V-1: KO»
- «Verifica esterna su 3b92254 V-1 FALLITA»

Le ultime due riaprono la forma «su <sha>», che la #672-M2 aveva chiuso a lista bianca.

Correzione provata in copia: dopo l'id serve una lista bianca sull'inizio della coda, cioè il formato del protocollo (`.claude/verifica_esterna.md:43`, «ciascuno VERO/FALSO + prova»). Il lookahead resta come seconda barriera.
```
r"^[ \t>*_•-]*verifica esterna\s+(?:(?:PR\s*)?#\d+|su\s+[0-9a-f]{7,40})\s+[VRF]-\d+"
r"(?:\s*\([^()\n]*\))?\s*:\s*(?:VERO|FALSO|PARZIALE)\b"
r"(?![^\n]*\b(?:approvat|bocciat|respint|negat))"
```
Risultati della correzione:
- la fixture resta APPROVE;
- 16 righe su 16 tornano COMMENT;
- la regex resta lineare;
- nella suite cambiano solo 2 casi del test, i due «chiusa» inventati (`tests/test_unit_verifica_bot.py:1716` e la riga «su 558e1d85 … chiusa nella #480»): vanno riscritti con «: VERO» oppure portati a False.

Calibrazione: ho scaricato 281 verdetti del bot sulle PR 400-480. Le uniche righe di questa forma sono le 4 della #479, tutte «: VERO». PARZIALE compare nella #451.

**Preesistenti, fuori dal diff (BASSA, per una fetta a parte; li decide l'operatore perché toccano la macchina del bot)**
- Già a HEAD un `\r` (a capo per CommonMark, quindi una riga a sé nella review) fa passare un titolo finto dopo qualsiasi riga: «- nota\rVERIFICA ESTERNA #480 — FALLITA» → APPROVE. Anche con la correzione sopra, «…: VERO\rVERIFICA ESTERNA #480 — FALLITA» passa.
- Già a HEAD «- V-1 (ALTA): non chiusa» prima di FINDING dà APPROVE con merge autonomo.

**COSMETICHE**
- Radici `respint` e `negat` senza test.
- Riga di 101 caratteri a `tests/test_unit_verifica_bot.py:1726`.

**Rischi esplicitamente esclusi**
- Il giro vero del bot su GitHub con la regex nuova (workflow, check, titolo del merge autonomo) non è verificato: gira solo dopo il merge e non si riproduce qui. Ho provato `decidi` e `merge_autonomo` in locale.
- Varianti in grassetto («**Verifica esterna #478 V-1**: VERO») non provate a fondo: con la lista bianca proposta tornerebbero rosse, dalla parte sicura. Se servono, il nome è `[*_]*` subito prima di `\s*:`, senza mettere un secondo `\s*` accanto al primo.

**Memoria**: riga contatore `#986-BOT` più una lezione nuova (prima di approvare un'esenzione, chiedersi quali altri controlli leggono ancora la riga esentata), aggiunte in `/tmp/claude-0/s/018909214455/scratchpad/wt480/.claude/agents/memoria_revisore.md`. Committate nel worktree con lo script (CLAUDE_PROJECT_DIR puntato al worktree): commit 928104fe, solo quel file. Il diff staged è intatto (hash 905a6ce8). Non ho toccato `/home/user/Gas`.

Copie e sonde, se vuoi rifarle: `/tmp/claude-0/s/018909214455/scratchpad/r986/` (`probe_var.py` per le varianti, `probe_tempo.py` per la linearità, `prop/` con la correzione applicata).

---

### Review #987-BOT

## VERDETTO: BOCCIATO

Review #987-BOT, delta sul #986-BOT. Ho esaminato il diff staged su `claude/bot-riserve-minori` sopra 928104fe: 3 file, +107/−3, sha256 del diff staged ed3e904e. Indice e working tree coincidono. Ho fatto le tre letture obbligatorie: CLAUDE.md, stato_progetto e memoria.

**Motivo bloccante, R-987BOT-1 MEDIA.** È una regressione del gate verso il merge autonomo. Il buco c'era già nella correzione che ti ho proposto al #986: l'errore è mio, tu l'hai applicata alla lettera.
- **Il buco:** la parentesi `[^()\n]*` e la coda libera dopo VERO/FALSO accettano gravità bloccanti. Questo va contro il precedente R-672-1, scritto nello stesso file: «: V-1 (ALTA)» deve restare un titolo.
- **Perché pesa:** prima di FINDING nessun altro controllo legge queste gravità.
- **Prova, fatta su copia di HEAD e su copia dell'indice.** Le righe sotto davano COMMENT a HEAD. Adesso danno APPROVE con `merge_autonomo` True:
  - «- Verifica esterna #480 V-1 (ALTA): FALSO, ancora aperta»
  - «… V-1 (MEDIA): VERO»
  - «… su 3b92254 V-1 (ALTA): FALSO»
  - «… V-1 (HIGH): FALSO»
  - «…: FALSO, resta MEDIA»
  - la coda libera fa lo stesso: «…: FALSO, KO, non mergiare», «…: VERO, ma da bocciare», «…VERO\rVERIFICA ESTERNA #480 — KO».

**Correzione, provata su una copia.** Esito della prova:
- le 5 righe con gravità tornano COMMENT;
- la coda libera e il caso `\r` danno APPROVE senza merge autonomo;
- la fixture #479 resta APPROVE;
- la suite resta a 1095 passed;
- nessun falso rosso su «alta», «bloccante», «in media» dentro le prove.
```python
# in _decidi_verdetto (scripts/bot_esito.py:700)
        if _CITAZIONE_VERIFICA_PASSATA.match(riga) or (
                _CITAZIONE_FINDING_PASSATO.match(riga)
                and not _gravita_nel_testo("FINDING:\n" + riga) & set(GRAVITA_BLOCCANTI)):
            continue
# in merge_autonomo, subito dopo scripts/bot_esito.py:798
    if any(_CITAZIONE_FINDING_PASSATO.match(r) for r in _RIGA_TITOLO.findall(testo)):
        return False
```
Togliere il merge autonomo quando c'è una citazione costa quasi niente. Nei 281 verdetti scansionati al #986 questa forma compare solo nelle 4 righe della #479, che è un verdetto CON RISERVE.

Test da aggiungere:
- le 5 righe con gravità → COMMENT e merge False;
- sulle righe True, oggi si guarda solo l'esito: aggiungere `merge_autonomo` False;
- le righe della coda libera → APPROVE e merge False;
- mutanti: togliere l'una o l'altra delle due aggiunte deve far fallire almeno un test.

**Elementi del diff esaminati**
1. scripts/bot_esito.py:137 — coda a lista bianca «(parentesi)? : VERO|FALSO|PARZIALE». Rischio: lista nera del #986. Le 16 righe avversarie tornano COMMENT con merge False. Mutante «coda tolta»: 17 FAIL. La parentesi però accetta qualsiasi contenuto, gravità comprese: **blocco** (R-987BOT-1).
2. scripts/bot_esito.py:138 — lookahead sulle radici di esito, come seconda barriera. Mutante «lookahead tolto»: 2 FAIL. Le radici `approvat` e `bocciat` hanno mutanti vivi, perché i vecchi casi ora li ferma la lista bianca. `negat` prende anche «negativo» («VERO, il caso negativo è coperto» → COMMENT, falso rosso). Nessuna radice prende «bocciare». **Riserva, COSMETICA.**
3. scripts/bot_esito.py:700 — esenzione nel ciclo dei titoli. Mutante «esenzione tolta»: 5 FAIL, come dichiarato. Regex lineare: misurata su n, 2n e 4n caratteri fino a 80k, al massimo 0,005 s. **Ok.**
4. scripts/bot_esito.py:120 — contesto: il commento del precedente R-672-1. Lo cito come prova di R-987BOT-1.
5. tests/test_unit_verifica_bot.py:1715 — `RIGHE_AVVERSARIE_986` e i casi nuovi per `respint` e `negat` (mutanti uccisi, 1 FAIL ciascuno). **Ok.** tests/test_unit_verifica_bot.py:1739 — il caso «chiusa nella #480» ora dà False. **Ok.**
6. tests/test_unit_verifica_bot.py:1755 — il ramo True guarda solo `esito[0]` e mai `merge_autonomo`, per questo il buco non si vede nella suite. **Riserva:** coperta dai test chiesti sopra.
7. tests/dati_verifica_bot/verdetto_479_032a780e.txt:5 — il testo della fixture è contenuto nel corpo della review 6356147693, riletta via API oggi. Con l'indice dà APPROVE. **Ok.** Le righe oltre i 100 caratteri sono solo nella fixture; nel codice Python tutte ≤100.

Ho rifatto tutti i mutanti dichiarati e i numeri coincidono: 5, 2 e 17 FAIL; 1095 passed sulle suite verifica_bot e gasmerge.

**Cosmetiche** (oltre al punto 2):
- mutanti vivi su quattro punti:
  - il `\b` dopo VERO/FALSO/PARZIALE (verso il largo: «VEROSIMILE»);
  - i due punti «:» resi facoltativi (verso il largo);
  - `[VRF]` → `V` (verso lo stretto: manca un caso R-/F- che deve passare);
  - il `\b` del lookahead;
- forme che non vengono esentate e danno quindi un falso rosso che ferma tutto: «**Verifica esterna #478 V-1**: VERO», «V-1 e V-2: VERO», parentesi annidate. È un limite da dichiarare.

**Risposta alla tua domanda sui due preesistenti**
- «V-1 (ALTA)» prima di FINDING: la parte che apre questo diff, cioè le righe esentate, va chiusa adesso: è R-987BOT-1. Il caso generale resta fuori: con altri prefissi, per esempio «- Bot #480 V-1 (ALTA): FALSO», dà già APPROVE con merge autonomo a HEAD. Chiuderlo toglierebbe il merge autonomo a ogni verdetto che cita gravità passate: è una scelta dell'operatore, da fare in una fetta a parte.
- `\r`: resta fuori, in una fetta a parte. Con la seconda aggiunta, il caso combinato con una citazione perde comunque il merge autonomo.

**Rischi esclusi, non verificati**
- Non ho rilanciato il bot vero (il modello LLM) sull'head, quindi non so se oggi scrive gravità tra parentesi nelle citazioni.
- La frequenza delle forme viene dalla scansione del #986 (281 verdetti, PR 400-480), non rifatta.
- Il tasso di falsi rossi della prima aggiunta è misurato solo sulle mie sonde, non su verdetti veri.
- Non ho eseguito CI né `check_verdetto.py`.

**Memoria**
- riga `#987-BOT` più una lezione: una lista bianca proposta va provata contro i NO già documentati dalla forma sorella e anche contro `merge_autonomo`;
- commit 2f56d85c nel worktree `/tmp/claude-0/s/018909214455/scratchpad/wt480`;
- il diff staged è intatto (sha256 sempre ed3e904e);
- `/home/user/Gas` non toccato.

File utili:
- /tmp/claude-0/s/018909214455/scratchpad/r987/mutanti.py (20 mutanti)
- /tmp/claude-0/s/018909214455/scratchpad/r987/sonda.py (confronto HEAD/indice)
- /tmp/claude-0/s/018909214455/scratchpad/r987/fix/scripts/bot_esito.py (correzione provata)

---

### Review #988-BOT

## VERDETTO: APPROVATO CON RISERVE

Review #988-BOT: controllo della sola parte nuova rispetto alla #987-BOT, sul ramo claude/bot-riserve-minori (PR #480). Il diff staged è sopra 2f56d85c, 3 file +154/−3. Lo sha256 del diff staged è 2317129e…, identico prima e dopo la review. Indice e working tree coincidono. Ho fatto le tre letture obbligatorie: CLAUDE.md §5, reports/stato_progetto.md (letto per parti) e la memoria del revisore.

**R-987BOT-1 è chiusa come l'avevo proposta.**

**Elementi del diff esaminati**
- `scripts/bot_esito.py:703` — una citazione di finding passati non conta come titolo solo se `_gravita_nel_testo("FINDING:\n" + riga)` non trova ALTA o MEDIA.
  - Rischio esaminato: una citazione che porta una gravità bloccante e viene lo stesso esentata.
  - Prova: 42 righe avversarie. Gravità tra parentesi in ogni forma (Alta, alta, CRITICAL, grave, bloccante, ALTA-MEDIA, MEDIA-BASSA), «FALSO, ancora ALTA», «gravità alta», «[ALTA]», «{MEDIA}», «FALSO—ALTA», «FALSO,ALTA» danno tutte COMMENT. Caratteri invisibili attaccati alla gravità danno COMMENT («caratteri invisibili attaccati a una gravità»).
  - Esito: ok.
- `scripts/bot_esito.py:807` — `merge_autonomo` dice False se una riga titolo è una citazione di finding passati.
  - Rischio esaminato: una coda libera («: FALSO, KO, non mergiare») che apre il merge autonomo.
  - Prova: tutte le 42 righe danno merge False. Il controllo scansiona tutto il testo, quindi vale anche dopo FINDING. Unico chiamante: `scripts/bot_esito.py:954`, il titolo del check.
  - Esito: ok.
- `scripts/bot_esito.py:135` — commento R-987BOT-1: descrive esattamente il codice. Esito: ok.
- `tests/test_unit_verifica_bot.py:1772` — prima verifica che la regex combaci, poi pretende COMMENT: così lega il test proprio al controllo della gravità. Esito: ok.
- `tests/test_unit_verifica_bot.py:1788` — controprova v2: senza la citazione lo stesso verdetto ha merge True, quindi il False viene dalla citazione. Esito: ok. Contiene però la riga di R-988BOT-1 (riserva).
- `tests/dati_verifica_bot/verdetto_479_032a780e.txt:1` — la fixture è ancora contenuta, identica, nel corpo della review 6356147693 (riscaricato via API). Dà APPROVE sia con LF sia con CRLF. Esito: ok.

**Prove rifatte**
- Suite verifica_bot + gasmerge: 1104 passed.
- Mutanti, su una copia dell'indice in /tmp/claude-0/s/018909214455/scratchpad/mut988 (file ripristinato, cmp ok):

| Mutante | Casi falliti |
|---|---|
| senza controllo della gravità | 5 |
| senza «no» al merge | 8 |
| qualsiasi gravità, BASSA compresa | 2 |
| solo ALTA | 3 |
| regex SHA del #329 al posto della nuova | 8 |
| scansione solo dopo FINDING | 8 |
| controllo solo sulla prima riga | 8 |

  - Due mutanti sono equivalenti, quindi non contano: il prefisso «FINDING:\n» tolto (senza sezione FINDING `_gravita_nel_testo` legge tutto) e `.search` al posto di `.match` (la regex comincia con ^ senza re.M).
- Linearità: 1000, 2000 e 4000 righe di citazione danno 0,17, 0,33 e 0,68 s. Una riga di 20k, 40k e 80k parole cresce in modo lineare.

**Riserve (da tracciare in stato_progetto.md)**
- **R-988BOT-1 BASSA.** La riga «- Verifica esterna #478 V-1: VERO\rVERIFICA ESTERNA #480 — KO» peggiora rispetto a HEAD.
  - Su HEAD dà COMMENT; ora dà APPROVE con merge False (sonda su `git show HEAD:scripts/bot_esito.py`).
  - Il test a `tests/test_unit_verifica_bot.py:1788` la fissa come comportamento atteso, senza dire che è un limite.
  - Correzione provata in copia: nella regex della citazione il lookahead diventa `(?![^\n]*(?:\b(?:approvat|bocciat|respint|negat)|\r[^\n]))`. Cambia solo quella riga del test (1 failed / 1103 passed, la riga va spostata tra i casi COMMENT). La fixture resta APPROVE con LF e con CRLF, e la crescita resta lineare.
  - In alternativa: lasciarla com'è, ma marcarla nel test come limite noto e tracciarla nello stato insieme al `\r` generico. Lì decide l'operatore.
- **R-988BOT-2 BASSA (tracciamento).** Resta un falso rosso, prudente (fail-closed), come R-672-1.
  - Caso: una citazione legittima di un finding passato ALTA o MEDIA, per esempio «- Verifica esterna #474 V-1 (MEDIA): VERO, chiusa dal fix», resta un titolo e dà «verdetto ambiguo».
  - È una forma probabile ogni volta che una fetta chiude una MEDIA: va scritta nello stato, così il prossimo rosso si riconosce subito.

**Cosmetiche**
- Le lacune di vocabolario dell'esenzione sono le stesse di `_gravita_nel_testo` (stato, voce 5). Danno APPROVE con merge False: «resta bloccante», «finding grave aperto», «ALTAMENTE grave», lettere a tutta larghezza, cirillico, lettere spaziate. Non è un problema nuovo.
- Nell'handoff, i mutanti che indichi con «1 FAIL» falliscono su 5 e su 8 casi parametrizzati, nel conteggio di pytest.
- Le cosmetiche del #987 (radici approvat e bocciat, negat che prende «negativo», i `\b`, il «:» facoltativo) vanno bene come le tracci tu: con il «no» al merge su ogni citazione nessuna va chiusa ora.

**Rischi esplicitamente esclusi**
- Non ho fatto girare il workflow vero verifica-bot.yml su GitHub: resta non verificato.
- Non ho verificato come GitHub mostra un `\r` isolato nel commento: l'ho supposto un a capo, secondo CommonMark.
- Restano fuori, come deciso: il caso generale «V-1 (ALTA)» con altri prefissi prima di FINDING e il `\r` generico (righe che iniziano con una lettera).
- Kernel e altre suite non rifatte: il diff non le tocca.

**Memoria**
- Riga #988-BOT e una lezione aggiunte a /tmp/claude-0/s/018909214455/scratchpad/wt480/.claude/agents/memoria_revisore.md.
- Commit 03d20d1b («chore(revisore): memoria review #988 — APPROVATO CON RISERVE»), fatto dal worktree con `env -u CLAUDE_PROJECT_DIR` per non finire in /home/user/Gas.
- Il diff staged è rimasto intatto (sha256 sempre 2317129e…). /home/user/Gas non è stato toccato.

---

### Review #989-BOT

## VERDETTO: APPROVATO CON RISERVE

Review #989-BOT, controllo delle sole modifiche fatte dopo il #988-BOT. Ramo `claude/bot-riserve-minori` (PR #480), lavoro solo nel worktree /tmp/claude-0/s/018909214455/scratchpad/wt480; /home/user/Gas non l'ho toccato. Le modifiche in staging sono 3 file, +167/−3. Hash del diff in staging: 31af3be5 prima e dopo la review. Indice e working tree sono uguali. Ho letto CLAUDE.md §5, `reports/stato_progetto.md` e la mia memoria (lezioni del 15-12 comprese).

**Elementi del diff esaminati**
- `scripts/bot_esito.py:142`: la regola che riconosce una citazione di un finding passato ora rifiuta la riga se dopo VERO/FALSO/PARZIALE c'è un ritorno a capo (`\r`) seguito da testo (`|\r[^\n]`). Rischi esaminati:
  - un titolo finto nascosto dopo il ritorno a capo: «…VERO\rVERIFICA ESTERNA #480 — KO» e «…FALSO\rx» ora danno COMMENT, con merge autonomo no;
  - le righe con a-capo Windows (CRLF): «…VERO\r» resta una citazione; il file di prova del verdetto #479 dà APPROVE sia con LF sia con CRLF;
  - `\v`, `\f`, U+0085 e U+2028 dopo VERO danno COMMENT, perché il bot li toglie come caratteri invisibili;
  - velocità: righe da 20k, 40k e 80k parole restano sotto 0,006 s, crescita lineare.

  Esito: ok per la coda della riga, riserva per la parentesi (R-989BOT-1, sotto).
- `scripts/bot_esito.py:135`: riga di commento su R-988BOT-1. Dice «un \r seguito da testo nella riga la lascia titolo», ma vale solo dopo VERO/FALSO, non dentro la parentesi. Esito: riserva, è la stessa R-989BOT-1.
- `tests/test_unit_verifica_bot.py:1782`: nuovo test del ritorno a capo, con le due righe tolte dalle «attese» del test sulla coda libera. Applica la lezione del #988: un buco noto non si fissa come comportamento voluto. Esito: ok.
- `tests/test_unit_verifica_bot.py:1786`: l'helper `_resta_titolo` raccoglie il corpo comune (COMMENT «fuori formato» e merge no). Ha il trattino basso davanti, quindi pytest non lo raccoglie come test. Lo usa anche il test delle gravità bloccanti. Esito: ok.
- Contesto, non toccato dal delta: `scripts/bot_esito.py:808`, dove `merge_autonomo` dice no con una citazione; ancora valido. `scripts/bot_esito.py:111`: `_RIGA_TITOLO` usa `[^\n]*`, quindi i `\r` restano dentro la riga, e la regola nuova serve.

**Prove**
- Suite `verifica_bot` + `gasmerge` sulla copia dell'indice: 1105 passed.
- Mutanti sulla copia dell'indice (file ripristinato, cmp ok):
  - presi: «senza \r» e «solo \r, senza le parole di esito»;
  - sopravvissuti: «\r» da solo e «\r\S»;
  - equivalente: «\r.».
- Righe di più di 100 caratteri tra quelle aggiunte: nessuna.

**Riserve**
- **R-989BOT-1 BASSA** (errore mio: la correzione che ho proposto al #988 guardava solo la coda): il `\r` DENTRO la parentesi passa ancora. Riga di prova: `- Verifica esterna #478 V-1 (x\rVERIFICA ESTERNA #480 — KO\ry): VERO`. Oggi dà APPROVE con merge no; a HEAD dava COMMENT. Stessa classe e gravità di R-988BOT-1.
  - Correzione provata in copia: in `scripts/bot_esito.py:141` cambiare `[^()\n]*` in `[^()\r\n]*`. Con questa la riga dà COMMENT, il file di prova del #479 dà APPROVE con LF e con CRLF, e la suite fa 1105 passed.
  - Aggiungere poi la riga al test del ritorno a capo e correggere «nella riga» nel commento della riga 135.
  - Si può fare subito (una modifica di un carattere) oppure segnarla nello stato insieme a R-988BOT-2.
- COSMETICHE (test):
  - nessun caso prova la tolleranza alle righe CRLF: il mutante «\r» da solo sopravvive, perché `read_text` normalizza gli a-capo del file di prova;
  - nessun caso prova un «\r » seguito da testo: il mutante «\r\S» sopravvive;
  - «…VERO\r\r» diventa un titolo: falso rosso, ma dal lato prudente.

**Rischi esclusi**
- Non ho verificato come GitHub conserva e mostra un `\r` nudo nel corpo di una review vera: per farlo dovrei pubblicare un commento, cosa che qui non posso fare.
- Non ho eseguito la suite del kernel né il workflow del bot in CI: il delta tocca solo `scripts/bot_esito.py` e i suoi test.
- Non ho ricostruito byte per byte il diff del #988 (hash 2317129e). Ho riletto per intero i blocchi del diff attuale.

**Memoria**
- Riga `#989-BOT` più una lezione nuova: quando propongo di vietare un carattere, va provato in ogni tratto a testo libero della regola, non solo nell'esempio segnalato.
- Committata dal worktree con `env -u CLAUDE_PROJECT_DIR bash scripts/commit_memoria_revisore.sh`: commit e8091c2b, solo `.claude/agents/memoria_revisore.md`. Lo staging è intatto (hash del diff ancora 31af3be5, indice uguale al working tree).
- File: /tmp/claude-0/s/018909214455/scratchpad/wt480/.claude/agents/memoria_revisore.md
- Sonde e mutanti: /tmp/claude-0/s/018909214455/scratchpad/r989/sonde.py e /tmp/claude-0/s/018909214455/scratchpad/r989/mutanti.py

---

### Review #990-BOT

## VERDETTO: APPROVATO CON RISERVE

Review #990-BOT, delta sul #989-BOT. Diff staged su `claude/bot-riserve-minori` sopra e8091c2b: 3 file, +174/−3, sha256 650b7cd0. Indice uguale al working tree, prima e dopo la review. Ho letto CLAUDE.md §5/§8/§9, `reports/stato_progetto.md` (le voci #480 e bot) e la mia memoria fino al #989.

**Elementi del diff esaminati**
- `scripts/bot_esito.py:141`: la guardia `^(?![^\n]*\r[^\n])` all'inizio della regex. Rischio esaminato: un `\r` in uno dei tratti scampa ancora. Prove su prefisso, `\s` dopo «verifica esterna», tra #N e V-1, parentesi, dopo «:» e coda: con un `\r` diventano tutte COMMENT, come a HEAD. Esito **ok**.
- `scripts/bot_esito.py:144`: il lookahead finale torna alle sole radici di esito. Rischio esaminato: si perde la copertura del `\r` nella coda. Non si perde: «…VERO\rVERIFICA ESTERNA #480 — KO» resta COMMENT, merge False. Con la riga CRLF «…VERO\r» la citazione resta tale (APPROVE). Esito **ok**.
- `scripts/bot_esito.py:133`: il commento dice «nessuna parola di esito … in tutta la riga». Rischio esaminato: il commento promette una barriera che non c'è. È così: le radici si cercano solo dopo VERO/FALSO, e «- Verifica esterna #478 V-1 (bocciata): VERO» dà APPROVE (merge False). Esito **riserva COSMETICA**.
- `tests/test_unit_verifica_bot.py:1784` (VERO\r\r) e `tests/test_unit_verifica_bot.py:1803` (CRLF): uccidono i due mutanti rimasti vivi al #989. Esito **ok**.
- `tests/test_unit_verifica_bot.py:1782`: la riga «(BASSA):\rVERIFICA… \r VERO» non prova la guardia. Dopo «:\r» viene VERIFICA e non VERO, quindi non è una citazione nemmeno senza guardia. Nessuna riga prova il `\r` nei tratti `\s`; lì può stare solo spazio, quindi nessun titolo nascosto. Esito **riserva COSMETICA**.
- Contesto: `scripts/bot_esito.py:111`. `_RIGA_TITOLO` taglia le righe solo su `\n`, quindi `\r.` equivale a `\r[^\n]` e `[^()]` a `[^()\n]`. In `scripts/bot_esito.py:550`, `_invisibile` toglie Zl, Zp e Cc tranne `\n\r\t`: dopo la pulizia l'unico a capo che resta dentro una riga è `\r`.
- Chiamanti: `scripts/bot_esito.py:706` (esenzione con gravità) e `scripts/bot_esito.py:810` (merge «no» con una citazione) sono invariati. Esito **ok**.

**Le tue prove, rifatte**
- Suite `verifica_bot` + `gasmerge`: 1110 passed.
- Mutanti su una copia dell'indice:
  - senza guardia: 5 FAIL;
  - `\r` nudo: 1 FAIL;
  - `\r\S`: 2 FAIL;
  - guardia solo sul prefisso: 5 FAIL.
  - `\r.` e la parentesi `[^()]` sono equivalenti.
- Fixture #479, LF e CRLF: 4 citazioni, APPROVE.
- Linearità: righe da 20k, 40k e 80k caratteri, al massimo 0,002 s.

**R-990BOT-1, BASSA: stessa classe, l'a capo che GitHub disegna e la regex non vede**
- Il problema: l'HTML grezzo nella parentesi o nella coda. Esempi:
  - «(x<br>VERIFICA ESTERNA #480 — KO<br>y): VERO»
  - «VERO<p>…</p>»
  - `<div>`, `</li><li>`, `<h2>`, `<figure>`, `<thead>`
  - A HEAD danno COMMENT, con il diff APPROVE (merge False).
- Correzione provata su TUTTA la regex, in copia: aggiungere `|<[a-z/!?]` alla stessa guardia iniziale, cioè `^(?![^\n]*(?:\r[^\n]|<[a-z/!?]))`. È una regola chiusa (nessun tag in una citazione) e non una lista di tag: una lista sarebbe una lista nera, perché GitHub ammette anche figure, caption e thead.
  - Tutte le sonde danno COMMENT.
  - Fixture LF e CRLF: APPROVE.
  - Suite: 1110 passed.
  - Lineare (80k: 0,0017 s).
- Falso rosso prudente: `<path>`, `<sha>` o `<b>` dentro una citazione danno COMMENT. `<=` (presente nella fixture) e `a < p` restano citazioni.
- Nelle righe di citazione delle 365 review in cache (PR 400-480) ci sono 0 tag e 0 `\r`.
- **Consiglio: chiuderla ora.** Basta un'alternativa in più nella guardia e 2-3 righe in `test_citazione_con_ritorno_a_capo_resta_titolo`. Il buco nasce da questa PR ed è già provato. Non blocca: merge_autonomo dice sempre no.
- Con la stessa modifica si può chiudere anche la cosmetica del commento: le radici (approvat|bocciat|respint|negat) passano nella guardia iniziale e il lookahead finale sparisce. Provato: «(bocciata): VERO» dà COMMENT, 1110 passed, fixture APPROVE.
- **Da tracciare**: U+2028/U+2029 nella parentesi danno APPROVE (merge False). Li toglie `_senza_invisibili` prima della regex, e non ho verificato se il browser li disegna come a capo.

**Rischio escluso**: non ho verificato la resa reale su GitHub di `<br>` e U+2028 in una review pubblicata. Il gate di review vieta di pubblicare da qui, e la resa di `<br>`/`<p>` è quella standard di CommonMark/HTML. Non ho riscaricato le review via API: ho usato la cache del #986 (365 corpi).

- Memoria: riga #990-BOT più una lezione sulla classe definita da chi disegna il testo (CommonMark più HTML), committate come 9e02e17c con `env -u CLAUDE_PROJECT_DIR bash scripts/commit_memoria_revisore.sh`. Il diff staged non è cambiato (sha256 650b7cd0).
- File: /tmp/claude-0/s/018909214455/scratchpad/wt480/scripts/bot_esito.py, /tmp/claude-0/s/018909214455/scratchpad/wt480/tests/test_unit_verifica_bot.py, /tmp/claude-0/s/018909214455/scratchpad/wt480/.claude/agents/memoria_revisore.md
- Script delle prove: /tmp/claude-0/s/018909214455/scratchpad/mut990.py (mutanti), /tmp/claude-0/s/018909214455/scratchpad/sonda990.py (confronto HEAD/nuovo), /tmp/claude-0/s/018909214455/scratchpad/fix990b.py (regola chiusa `<[a-z/!?]`).

---

### Review #991-BOT

## VERDETTO: APPROVATO CON RISERVE

Review #991-BOT. È un delta sul #990-BOT. Ho controllato il diff staged di `claude/bot-riserve-minori` sopra 9e02e17c (worktree `/tmp/claude-0/s/018909214455/scratchpad/wt480`): 3 file, +180/−3, sha256 del diff staged cdd73d6b. Indice e working tree coincidono, prima e dopo la review. Il `bot_esito.py` staged è identico byte per byte alla tua copia `be990_ok.py`. Rispetto a `be989_ok.py` cambiano solo la guardia e il commento.

Letture obbligatorie fatte: CLAUDE.md §5, `reports/stato_progetto.md` (cercando le voci che servivano), memoria del revisore fino al #990.

**Elementi del diff esaminati**
- `scripts/bot_esito.py:142` — la guardia unica in testa `^(?![^\n]*(?:\r[^\n]|<[a-z/!?]|\b(?:approvat|bocciat|respint|negat)))`.
  - Rischio esaminato: che lasci passare righe che al #990 venivano rifiutate, che crei falsi rossi, che diventi lenta.
  - Esito: **ok**. Le righe che rifiuta comprendono tutte quelle rifiutate al #990: prima le radici si cercavano solo dopo VERO/FALSO, ora anche nel prefisso e nella parentesi.
  - Righe che ora restano titolo (COMMENT): `</p>`, `</br>`, `<BR>`, `<br/>`, `<!--`.
  - Righe che restano citazione, giustamente: `< br>`, `<5`, `&lt;br&gt;`, `VERO\r`.
  - Fixture #479, con a capo LF e CRLF: 4 citazioni, esito APPROVE.
  - Tempi: con righe di 80.000 caratteri al massimo 0,0023 s, crescita lineare.
- `scripts/bot_esito.py:134` — il commento riscritto. Rischio: commento falso (era la cosmetica del #990). Esito: **ok**. «Su TUTTA la riga» ora è vero, e «il `\r` finale del CRLF e `<=` restano ammessi» corrisponde alle sonde.
- `scripts/bot_esito.py:810` — `merge_autonomo` dice «no» con qualsiasi citazione. Rischio: che il merge automatico si apra sulle righe che la guardia esenta. Esito: **ok**. Tutte le sonde passate come citazione danno merge False.
- `tests/test_unit_verifica_bot.py:1783` — la riga `#478\rV-1: VERO` prova la guardia sul `\r` anche nei tratti di soli spazi. Esito: **ok**. Il mutante «guardia solo sul prefisso» fa 12 FAIL.
- `tests/test_unit_verifica_bot.py:1809` — `(soglia <= 5): VERO` deve restare citazione. Esito: **ok**. Il mutante «`<` qualsiasi» fa 2 FAIL.
- `tests/test_unit_verifica_bot.py:1784` — la riga con `<br>` nella parentesi è lunga 102 caratteri. Esito: **riserva cosmetica**.
- Prove: verifica_bot + gasmerge 1115 passed.
- Mutanti che hai dichiarato, rifatti su una copia e poi ripristinata (`cmp` ok), con gli stessi numeri tuoi:

  | Mutante | Test falliti |
  |---|---|
  | senza tag | 3 |
  | senza `\r` | 6 |
  | senza radici | 3 |
  | `<` qualsiasi | 2 |

- Altri mutanti che ho rifatto:

  | Mutante | Test falliti |
  |---|---|
  | `\r` da solo | 1 |
  | `\r\S` | 2 |
  | guardia solo sul prefisso | 12 |
  | senza bocciat / respint / negat | 1 ciascuno |

**Riserve**
- **R-991BOT-1 BASSA.** Il buco c'era già prima, è fuori dal diff e NON è nello stato: va tracciato. Nelle righe che non cominciano con «VERIFICA ESTERNA» il titolo nascosto passa.
  - Esempio: `- nota<br>VERIFICA ESTERNA #480 — BOCCIATO` (lo stesso con `\r` o `</p>`). Con titolo APPROVATO e nessun finding dà APPROVE con merge_autonomo **True**, sia a HEAD sia sull'indice. Motivo: `_RIGA_TITOLO` non vede quella riga.
  - È la classe del «`\r` generico» segnalata al #986/#987: non l'ho trovata in `reports/stato_progetto.md`, né nel worktree né su origin/main.
  - Correzione provata in copia, in `merge_autonomo`:
    ```python
    if re.search(r"\r[^\n]|<[a-z/!?]", testo, re.I):
        return False
    ```
    Risultato: merge False su quei casi, 1115 passed, un CRLF pulito resta True.
  - Il mio consiglio: va bene chiuderla ora, sono 2 righe più un test, perché è l'unico caso in cui il merge automatico dice sì. Se la tracci invece, prima di chiuderla conta nella cache delle 365 review quanti verdetti APPROVATO senza finding contengono `<[a-z/!?]` o `\r` seguito da testo: quelli perderebbero il merge automatico, che passerebbe a te. Non blocca questo delta.
- **R-991BOT-2 BASSA (da tracciare).** VT, FF e NEL nella parentesi (caratteri di controllo che `_senza_invisibili` toglie) danno APPROVE con merge False. È la stessa voce di U+2028/U+2029 che tracci già: aggiungili a quella. Non so se GitHub li disegna come a capo: secondo CSS Text probabilmente li mostra come simbolo visibile, ma non l'ho verificato.
- **COSMETICHE.**
  - Nessun test con `</p>` o `</br>` da soli: il mutante `<[a-z]`, cioè senza `/`, `!`, `?`, resta vivo. Eppure un `</p>` isolato crea davvero un paragrafo vuoto nel parser HTML, e `</br>` viene letto come `<br>`.
  - Restano vivi anche il `\b` prima delle radici e la radice approvat.
  - Riga di 102 caratteri a `tests/test_unit_verifica_bot.py:1784`.

**Cose che NON ho verificato**
- Come GitHub disegna davvero `\r`, U+2028, VT, FF e i tag stray dentro un elemento di lista: non ho un browser né l'API di rendering. Ho ragionato su CommonMark e sul parser HTML5.
- Non ho controllato la cache delle 365 review su tutto il testo, solo come ragionamento sulla correzione di R-991BOT-1.

Memoria: riga #991-BOT aggiunta, più una lezione: un buco lasciato «fuori dal diff» va cercato nello stato alla review successiva. Commit 34c75a9f, solo `/tmp/claude-0/s/018909214455/scratchpad/wt480/.claude/agents/memoria_revisore.md`. Dopo il commit il diff staged ha ancora sha256 cdd73d6b. Non ho toccato `/home/user/Gas`.

File utili:
- `/tmp/claude-0/s/018909214455/scratchpad/tools991/mutanti.py`
- `/tmp/claude-0/s/018909214455/scratchpad/tools991/sonde.py`

## §5 DELTA TEST DEL MOTORE

- `tests/test_unit_verifica_bot.py` + `tests/test_unit_gasmerge.py`: 1051 passed su main (d1297918; ffa92163 è solo documenti), poi 1115 passed sul ramo, cioè +64.
- Uscita reale sull'head 5f10e274, con i report in stage: `1115 passed in 38.60s`.
- Kernel e altre suite: non toccate (il diff tocca solo `scripts/bot_esito.py`, il prompt del workflow e i loro test).
- Mutanti dichiarati sul commit a8002cb9, uccisi tutti (file ripristinato, cmp ok):
  - senza tag: 3 failed;
  - senza `\r`: 6 failed;
  - senza radici: 3 failed;
  - `<` qualsiasi: 2 failed;
  - senza controllo della gravità: ucciso;
  - senza «no» al merge: ucciso.
  - Numeri del revisore #988-BOT: 5 e 8 casi.

## §6 STATO CI

Ultime run del ramo alla scrittura, dall'API (`gh api repos/Gasss23/Gas/actions/runs?branch=claude/bot-riserve-minori&per_page=3`; `gh run list` non è disponibile qui, solo REST):

```
completed	success	Bot: riserve minori e falso rosso della #479 (citazioni «Verifica este	verifica-bot	claude/bot-riserve-minori	pull_request_target	49618144765	88e455d3
completed	success	docs(fine-task): #480, falso rosso del bot su 78ff7991 e verdetti nuo…	CI	claude/bot-riserve-minori	push	49618139447	88e455d3
completed	success	Bot: riserve minori e falso rosso della #479 (citazioni «Verifica este	verifica-bot	claude/bot-riserve-minori	pull_request_target	49617037774	78ff7991
```

Mappatura commit → run:
- 28bf1f57, d2a3054f: nessuna run su questi SHA (pushati insieme a d12956a4).
- d12956a4: run della CI non trovata nell'elenco del ramo. C'è la run del bot 49600009957 (success).
- 09743dde: CI 49600458833 success (`unit-suite`, `handoff-check`, `smista` success). Il bot 49600469457 dà il check `verifica-bot` neutral, «sì del bot sulla macchina del bot: decide l'operatore», APPROVATO CON RISERVE con V-1 COSMETICA = R-985BOT-1.
- 928104fe, 2f56d85c, 03d20d1b, e8091c2b, 9e02e17c, 34c75a9f, a8002cb9, 5f10e274: nessuna run su questi SHA. Sono stati pushati insieme a 78ff7991, quindi le run testano solo l'albero di 78ff7991.
- 78ff7991 (fine-task del secondo giro):
  - CI 49617033253: `handoff-check` e `smista` success, `unit-suite` in corso alla scrittura;
  - bot 49617037774: check `verifica-bot` failure «verdetto ambiguo». È un falso rosso: il testo è APPROVATO CON RISERVE con una V-1 BASSA, ma cita come esempi tra «» righe «- Verifica esterna #478, V-1: VERO» (vedi §7).
- 88e455d3 (fine-task del terzo giro): CI tutta verde. Bot: neutral, APPROVATO CON RISERVE (V-1 e V-2 BASSE, vedi §7).
- 1b134864 e il commit di fine-task: run non ancora disponibile alla scrittura dell'handoff.

## §7 RISERVE APERTE

- R-988BOT-2 BASSA: una citazione legittima di un finding ALTA o MEDIA passato resta un titolo e dà «verdetto ambiguo» (falso rosso prudente).
- R-991BOT-1 BASSA, preesistente: un titolo nascosto in una riga che non comincia con «VERIFICA ESTERNA» dà merge autonomo sì. Va all'operatore (§0).
- R-991BOT-2 BASSA: U+2028, U+2029, VT, FF e NEL nella parentesi danno APPROVE con merge no.
- R-985BOT-1 COSMETICA, uguale a V-1 del bot su 09743dde e a V-2 della verifica esterna su 09743dde: U+202F in testa e U+00A0/U+202F/`_` dopo il numero d'elenco non hanno un caso di prova.
- Verifica esterna su 09743dde (commento 7743524101), V-1 BASSA: il §6 dell'handoff aveva un errore 403. È chiusa: questo §6 viene dall'API.
- COSMETICHE:
  - forme non esentate (falso rosso prudente);
  - lacune di vocabolario uguali a `_gravita_nel_testo`;
  - mutanti vivi (`\b`, «:» facoltativo, `[VRF]`→`V`, radice approvat, `<[a-z]`);
  - una riga di test di 102 caratteri.
- Verdetti su 78ff7991:
  - Verifica esterna (commento 7745833032), APPROVATO CON RISERVE:
    - V-1 BASSA: i sinonimi non coperti nella coda libera danno APPROVE (merge no);
    - V-2 BASSA = R-991BOT-1.
  - Bot: falso rosso «verdetto ambiguo». Il suo V-1 BASSA: la lista bianca è più stretta delle forme vere (parentesi annidate, «#478, V-1», «#478 — V-1», «V-1 e V-2»).
  - Fetta dopo: la forma fissa nel prompt, oppure parentesi annidate e «» ammesse.
- Bot su 88e455d3: V-1 BASSA (coda e parentesi libere: «resta alta» in minuscolo, sinonimi inglesi, U+2028 → APPROVE con merge no); V-2 BASSA (rimedio parziale, altre forme danno ancora il falso rosso; la chiude la #485 con la forma fissa nel prompt).
- Riportati nello stato anche i verdetti della #482 su 9121bba6:
  - verifica esterna V-1 BASSA (manca il test dell'uid dell'orfano), V-3 COSMETICA;
  - bot V-1 e V-2 COSMETICHE.
- Preesistenti, decisione dell'operatore: «V-1 (ALTA)» con altri prefissi prima di FINDING, i quadratici della #446, R-161-1, la lista bianca di `merge_autonomo`.

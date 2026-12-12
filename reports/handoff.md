# HANDOFF — Dossier di fine sessione

**Sessione:** 2026-12-12 — Bot: il proprio check in corso non è una riserva, «CON RISERVE» vuole almeno un finding V-n (sotto-chat di M1). Ramo `claude/bot-prompt-check-in-corso`, da main 6486c86c, PR #473.

---

## §0 DECISIONI UMANE RICHIESTE

1. Merge della PR #473 (https://github.com/Gasss23/Gas/pull/473). Tocca la macchina del bot: il check sarà neutral e il merge lo decide l'operatore.

La PR è stata creata con `gh api repos/Gasss23/Gas/pulls -X POST`, che ha risposto `473` e `https://github.com/Gasss23/Gas/pull/473`. L'etichetta `verifica` è stata aggiunta via REST.

---

## §1 SCOPE & ESITO FETTE

- **Fetta 1 — Prompt del bot**: `FATTA` — f3dd518a. Un punto nuovo del PROMPT in `.github/workflows/verifica-bot.yml`:
  - il lavoro del bot stesso in corso, o un suo check annullato in un giro prima, non è una riserva;
  - i check della CI non conclusi vanno in NON VERIFICATO, quelli conclusi in failure o annullati si giudicano;
  - «CON RISERVE» vuole almeno un finding V-n.

  Test sul verdetto vero della #466 (fixture identico al check-run) e sulle frasi del prompt.
- **Fetta 2 — Controllo in `scripts/bot_esito.py`**: `SALTATA — voluto`. «CON RISERVE senza finding» resta incoerente (`test_con_riserve_senza_finding`).

---

## §2 GIT DIFF --STAT (sessione)

```
 .claude/agents/memoria_revisore.md                |   7 ++++
 .github/workflows/verifica-bot.yml                |  11 ++++++
 reports/bacheca.md                                |   1 +
 reports/diff_sessione.md                          |  37 +++++++------------
 reports/handoff.md | n/d
 reports/stato_progetto.md                         |   2 +
 reports/ultimo_report.md                          |  90 +++++++++++++++++----------------------------
 tests/dati_verifica_bot/verdetto_466_8b360d64.txt |  23 ++++++++++++
 tests/test_unit_verifica_bot.py                   |  35 ++++++++++++++++++
```

NB: regola «n/d» — il conteggio di `reports/handoff.md` non è misurabile mentre lo si scrive e la riga di totale è tolta; gli altri conteggi sono presi con i report già in stage.

## §3 GIT LOG --ONELINE (sessione)

```
558e1d85 docs(fine-task): #473, report, stato, bacheca e handoff con i verdetti #972-BOT, #973-BOT e #974-BOT
f3dd518a fix(bot): prompt — il proprio check in corso non è una riserva, «CON RISERVE» vuole almeno un V-n (falso rosso #466 su 8b360d64)
c4868a3c chore(revisore): memoria review #974 — APPROVATO
cc8d2905 chore(revisore): memoria review #973 — APPROVATO CON RISERVE
6f41c186 chore(revisore): memoria review #972 — APPROVATO CON RISERVE
```

NB: il commit di fine-task che contiene questo file non compare in questo log, per costruzione. Il suo hash è nel `git log` del branch dopo il push.

## §4 VERDETTO DEL REVISORE (per commit motore)

Tre review sul diff staged prima del commit f3dd518a: #972-BOT e #973-BOT con riserve chiuse prima del commit, #974-BOT APPROVATO.

### Review #972-BOT

## VERDETTO: APPROVATO CON RISERVE

Review #972-BOT. Diff staged su `claude/bot-prompt-check-in-corso`, base main 6486c86c: 3 file, +56/−0. Sha256 del diff staged (`scripts/hash_diff_staged.sh`): 7b7bc303, invariato dopo il commit della memoria. Prima della review ho letto CLAUDE.md (sez. 5, 8, 10), reports/stato_progetto.md e la mia memoria; ho applicato la lezione del 30-10: una regola di prompt si prova passando a decidi il testo nella forma nuova.

**Elementi del diff esaminati**
- `.github/workflows/verifica-bot.yml:149` — punto nuovo del PROMPT: il proprio check è sempre in corso, la CI non conclusa va in NON VERIFICATO, CON RISERVE vuole almeno un V-n. Esito: **ok**, con la riserva R-972BOT-1. Rischi esaminati:
  - iniezione: nessuna espressione `${{ }}` nuova, YAML valido;
  - coerenza col protocollo: `.claude/verifica_esterna.md:11` («un verdetto senza finding è sospetto, cerca di più») non è contraddetto, perché il punto fissa solo il legame tra esito e campo finding. La regola 3 del protocollo («se non puoi, scrivilo in NON VERIFICATO») segue la stessa logica;
  - spinta ad approvare: il punto riguarda solo i check «non ancora conclusi». Il controllo deterministico resta intatto (`scripts/bot_esito.py:672`): se il modello ignora il prompt, il caso torna in failure come prima.
- `tests/test_unit_verifica_bot.py:1674` — il verdetto vero della #466 dà COMMENT «incoerente»; lo stesso testo con APPROVATO dà APPROVE. Rischio esaminato: un test che non morde. Senza il controllo di bot_esito il primo assert cade, e il `count(titolo) == 1` protegge la sostituzione. **ok**
- `tests/test_unit_verifica_bot.py:1386` — test delle frasi del prompt: prende tutte e tre le parti del punto. **ok**, salvo la cosmetica sull'assert che dipende dagli a capo.
- `tests/dati_verifica_bot/verdetto_466_8b360d64.txt:18` — fixture (riga NON VERIFICATO con «pending/in_progress»). Rischio esaminato: dati sensibili e forme di segreti. **ok**. Sonda:
  - `contiene_segreti` = False;
  - nessuna forma sk-ant-, gh*_, github_pat_, -----BEGIN, nessuna email, nessun IP di quattro numeri (l'invariante IP di gasmerge non scatta);
  - 0 caratteri invisibili o di controllo;
  - nessun nome di cliente né cifra vera: «Beta/CPA/250/10.000» sono le parole del test CRM.

**Contesto verificato** (file non toccati)
- `scripts/gasmerge.sh:90` e `scripts/gasmerge.sh:111`: `gh pr checks --watch --fail-fast`, poi BLOCCO se un check qualsiasi non è pass/skipping. «Il merge li aspetta comunque» è vero per `gasmerge --auto`, e il ruleset (unit-suite e handoff-check required) ferma anche il merge dallo strumento GitHub. È coerente con CLAUDE.md §10: CI verde e verdetto APPROVATO sono condizioni separate.
- `scripts/bot_esito.py:732` (merge_autonomo), sonde sul fixture:
  - CON RISERVE senza finding → COMMENT;
  - APPROVATO senza finding → APPROVE, col titolo «merge autonomo consentito»;
  - stesso caso con macchina_bot → OPERATORE (neutral, come per questa PR).
- Sovrapposizione con la #469 (`claude/bot-nessun-finding`): stesso file di test, ma in un punto lontano (riga 2188 contro 1383 e 1660), e il workflow non è toccato. Nessun conflitto atteso.

**Suite** (rilanciate da me): verifica_bot 877 passed; verifica_bot + gasmerge 1003 passed, come dichiarato. YAML caricato senza errori.

**Riserve**
- **R-972BOT-1 BASSA (prompt)**: il punto non dice cosa fare di un check CONCLUSO in failure o annullato. Il modello potrebbe estendere «il merge li aspetta comunque» anche ai check rossi, e decidi/merge_autonomo non leggono lo stato della CI. Sonda: APPROVATO senza finding, con «unit-suite in failure» nel testo → APPROVE col titolo del merge autonomo. Sul merge l'effetto è nullo (gasmerge e ruleset lo fermano); il danno sarebbe un verdetto fuorviante. Fix: una frase in più, «Un check della CI concluso in failure o annullato è invece un fatto da giudicare (finding o BOCCIATO)».
- COSMETICA: l'assert a `tests/test_unit_verifica_bot.py:1394` dipende da a capo e rientro del prompt. Se si riformatta il testo il test fallisce, ma nel verso sicuro.
- COSMETICA: «SEMPRE in corso» non vale alla lettera quando si rilancia con l'etichetta sullo stesso SHA, perché il check dell'App di prima è già concluso. Il check dell'App nasce solo alla fine (`scripts/bot_esito.py:908`); in corso ci sono i job «verifica» ed «esito».
- COSMETICA (per i report): su questo ramo il controllo «CON RISERVE senza finding» è a `scripts/bot_esito.py:672`; la 688 della richiesta è la riga sul ramo della #469.

**Rischi esclusi**
- L'effetto reale del prompt sul modello (Opus 5.5 e le riserve m2/m3): non riproducibile qui, si vedrà al primo giro vero.
- La fedeltà del fixture al summary del check-run su 8b360d64: non confrontata via API, perché il gate di review blocca `gh api …/commits/…` (diff staged senza marcatore). Conferme indirette: bacheca su main e handoff del ramo.
- Il contenuto del ruleset `main-lock`: non riletto via API, mi fido di CLAUDE.md §10 (verificato il 2026-10-08).

**Memoria**

Riga contatore #972-BOT e due lezioni, committate da sole con `scripts/commit_memoria_revisore.sh` (commit 6f41c186). Diff staged intatto (stesso hash 7b7bc303).

### Review #973-BOT

## VERDETTO: APPROVATO CON RISERVE

Review #973-BOT: delta sul #972-BOT, ramo `claude/bot-prompt-check-in-corso`. Diff staged: 3 file (+64/−0), sha256 96eb8b0e, uguale prima e dopo il commit della memoria. Ho letto CLAUDE.md (sez. 5), reports/stato_progetto.md e la memoria del revisore, comprese le lezioni del #972-BOT.

**Elementi del diff esaminati**
- `.github/workflows/verifica-bot.yml:152` — chiude R-972BOT-1: un check della CI già concluso in failure o annullato è un fatto da giudicare (un finding o BOCCIATO), mai una voce di NON VERIFICATO. Rischio esaminato: un check rosso finito in NON VERIFICATO per effetto della regola sui check in corso. Esito: **ok** per la failure; riserva per «annullato» (R-973BOT-1).
- `.github/workflows/verifica-bot.yml:149` — chiude la cosmetica «SEMPRE in corso». Il testo ora dice: «il tuo stesso lavoro (i job "verifica" ed "esito", da cui nasce il check "verifica-bot") risulta in corso». Ho verificato che il check dell'App nasce davvero dal job `esito` (pubblicazione con `NOME_CHECK` in scripts/bot_esito.py:908). Rischio esaminato: un'affermazione falsa sul workflow, o un'iniezione. Nessuna espressione `${{ }}` nuova, YAML caricato. **ok**
- `tests/test_unit_verifica_bot.py:1391` — l'assert confronta il testo normalizzato (`" ".join(prompt.split())`); `tests/test_unit_verifica_bot.py:1396` controlla la frase della R-972BOT-1. Rischio esaminato: un test inutile o fragile. Mutanti su una copia dell'indice (`git checkout-index`, repo non toccato):
  - frase della R-972BOT-1 tolta → rosso;
  - «SEMPRE in corso» rimesso → rosso;
  - solo a capo e rientri cambiati → verde.
  **ok**
- Citazione di contesto, `scripts/bot_esito.py:672`: il controllo «CON RISERVE senza finding → COMMENT incoerente» è intatto. La 673 indicata dall'agente è il `return`; la condizione è la 672. **ok**

Suite `tests/test_unit_verifica_bot.py` + `tests/test_unit_gasmerge.py` rilanciata da me: 1003 passed. Sez. 5: niente slicing della history. Il fixture è un testo vero usato come dato di test, non output di tool simulato.

**Riserve**
- **R-973BOT-1 BASSA**: «annullato» non esclude il check `verifica-bot` dell'App annullato in un giro precedente sullo stesso SHA. Un giro che finisce in RIPROVA pubblica il check `cancelled` (`scripts/bot_esito.py:45`), e il rilancio sullo stesso commit è ammesso. Al rilancio `gh pr checks` mostra quel check annullato, e la parte del prompt sul proprio lavoro copre solo «in corso»: il bot può dare BOCCIATO o un finding per il proprio tentativo annullato. È un errore nel verso sicuro, non apre nessun merge; al peggio serve un commit nuovo o si perde il merge autonomo. Fix: nella frase della riga 149 aggiungere che anche un `verifica-bot` annullato in un giro precedente è lavoro del bot, non un check della CI da giudicare. Nota collegata, non bloccante: anche una `unit-suite` annullata per l'ambiente diventa «un finding o BOCCIATO»; è più severo del necessario, ma il ruleset blocca comunque.
- Pendente dal #972: il confronto del fixture `tests/dati_verifica_bot/verdetto_466_8b360d64.txt` col check-run vero di 8b360d64, che l'agente fa dopo il commit, come dichiarato.

**Rischi esclusi**

Il comportamento reale del modello col nuovo prompt e quello che mostra `gh pr checks` al rilancio (un check dell'App annullato insieme a job in corso): servirebbe un giro vero del workflow. Inoltre il gate di review blocca `gh api …/commits/…` finché il marcatore non è scritto.

**Memoria**

Riga contatore #973-BOT e una lezione nuova sul caso «annullato» in `/home/user/Gas/.claude/agents/memoria_revisore.md`, committate con `scripts/commit_memoria_revisore.sh` (commit cc8d2905). Indice intatto: gli stessi 3 file staged, sha256 96eb8b0e. R-973BOT-1 va tracciata in `reports/stato_progetto.md` prima del commit, come vuole la regola del gate.

### Review #974-BOT

## VERDETTO: APPROVATO

Review #974-BOT: delta sul #973-BOT, ramo `claude/bot-prompt-check-in-corso`, sopra cc8d2905. Diff staged: 3 file (+69/−0), sha256 c09848a9, uguale prima e dopo il commit della memoria. Letture obbligatorie fatte (CLAUDE.md sez. 5, 8 e 10; reports/stato_progetto.md; .claude/agents/memoria_revisore.md, con le lezioni del 12-12 su #972 e #973).

**Elementi del diff esaminati**
- `.github/workflows/verifica-bot.yml:150` — frase nuova: un "verifica-bot" annullato in un giro precedente sullo stesso commit è un tentativo non concluso del bot, non un check della CI da giudicare. Rischio esaminato: un varco. **ok**, nessun varco:
  - il check dell'App è annullato solo quando il bot stesso non conclude (RIPROVA), mai per un giudizio (`scripts/bot_esito.py:45`);
  - l'App pubblica il check già concluso (`scripts/bot_esito.py:908`). Se qualcuno annulla a mano il workflow, il job esito non parte e nessun check viene pubblicato (`.github/workflows/verifica-bot.yml:318`): nessun altro può «annullare» il check dell'App;
  - la regola «un NO resta NO sullo stesso commit» (G-2) conta solo i failure dell'App, mai gli annullati (`scripts/bot_esito.py:543`, `scripts/bot_esito.py:836`). La frase dice solo «annullato», non «fallito»: un NO precedente resta NO per codice;
  - un check con lo stesso nome ma di un'altra App o di un job di Actions non conta per il ruleset, che è legato all'integration_id dell'App (`.github/workflows/verifica-bot.yml:16`). Se è annullato, blocca comunque `gasmerge`, che si ferma su ogni check che non sia pass/skipping (`scripts/gasmerge.sh:111`). Se il bot lo ignora come «suo tentativo» non si perde nessun segnale sul codice: chi lo definisce sta nel diff che il bot legge.

  Nessuna espressione `${{ }}` nuova; YAML valido.
- `tests/test_unit_verifica_bot.py:1395` — nuovo assert sulla frase, sul testo normalizzato. Rischio esaminato: un assert che non distingue. **ok**. Mutanti su una copia dell'indice:
  - frase tolta → rosso;
  - «un check» al posto di "verifica-bot" → rosso;
  - senza «sullo stesso commit» → rosso;
  - «annullato o fallito» (allargamento pericoloso) → rosso;
  - solo a capo spostati → verde, come deve.
- Suite verifica_bot + gasmerge sull'indice esportato: 1003 passed.

**Cosmetiche (non bloccanti)**
- La frase non spiega come il bot distingue il proprio check (quello dell'App, senza workflow) da un job con lo stesso nome in un altro workflow; si può dire con `gh pr checks --json name,workflow`.
- Un "verifica-bot" in failure in un giro precedente sullo stesso commit non è classificato dal prompt. È innocuo: `con_storico` lo tiene comunque NO.

La nota lasciata com'è (una `unit-suite` annullata per l'ambiente diventa «un finding o BOCCIATO») va bene, perché è prudente. Il costo: con BOCCIATO quel commit resta NO e serve un commit nuovo.

**Non verificato**
- Il fixture contro il check-run vero di 8b360d64: il gate blocca `gh api …/commits/…` con un diff staged senza marcatore. Resta all'agente dopo il commit.
- Il comportamento reale del modello del bot con la frase nuova: serve un giro vero.
- Come `gh pr checks` ordina e scarta i check con lo stesso nome: non provato su GitHub vivo.

**Memoria**

Riga contatore #974-BOT e una lezione nuova in `/home/user/Gas/.claude/agents/memoria_revisore.md`. La lezione: un'esclusione per nome in un prompt va provata contro i check con lo stesso nome (check scritto solo dall'App, ruleset legato all'integration_id, `gasmerge` che blocca su ogni bucket diverso da pass/skipping). Committata da sola con `scripts/commit_memoria_revisore.sh` (c4868a3c); i 3 file del diff restano in staging, intatti.


## §5 DELTA TEST DEL MOTORE

- `python -m pytest -q tests/test_unit_verifica_bot.py tests/test_unit_gasmerge.py`: main 6486c86c 1001 passed → ramo `1003 passed` (+2: `test_prompt_check_in_corso_e_riserve_senza_finding`, `test_466_riserve_senza_finding_resta_no_e_approvato_passa`).
- Il fixture `tests/dati_verifica_bot/verdetto_466_8b360d64.txt` è identico al verdetto del check-run `verifica-bot` su 8b360d64: confronto via API dopo il commit, risultato True.
- Kernel non toccato.

Nessun FAIL fuori scope.

## §6 STATO CI

Output reale (`gh api repos/Gasss23/Gas/actions/runs?branch=claude/bot-prompt-check-in-corso`) alla scrittura dell'handoff:

```
48912482839	verifica-bot	pull_request_target	558e1d85	completed	failure
48912481007	CI	push	558e1d85	in_progress	-
48912302388	verifica-bot	pull_request_target	f3dd518a	completed	cancelled
48912297526	verifica-bot	pull_request_target	f3dd518a	completed	skipped
48912292846	CI	push	f3dd518a	in_progress	-
```

Mappatura commit → run:
- 558e1d85: CI 48912481007; verifica-bot 48912482839 failure.
  - Il job «verifica» è fallito nel passo del sandbox: `apt-get update` ha preso «403 Forbidden» da packages.microsoft.com (exit 100), un problema dell'ambiente.
  - Il check `verifica-bot` è stato pubblicato cancelled: «verifica NON conclusa, si può rilanciare».
- f3dd518a: verifica-bot annullata dalla run successiva; CI 48912292846.
- Commit di fine task: il bot riparte da solo, perché c'è l'etichetta `verifica`; la run non è ancora disponibile alla scrittura dell'handoff.

## §7 RISERVE APERTE

- Verifica esterna su 558e1d85: APPROVATO CON RISERVE (https://github.com/Gasss23/Gas/pull/473#issuecomment-7641206310).
  - V-1 BASSA: §6 non aggiornato (bot annullato per l'ambiente). Aggiornato qui; il bot riparte sul commit nuovo.
  - V-2 BASSA: incentivo a tacere finding minori. Nello stato, col fix proposto («ma prima cerca di più»).
  - V-3 COSMETICA: `unit-suite` annullata → finding o BOCCIATO. Scelta prudente, dichiarata.

- R-972BOT-1 BASSA (check della CI già rosso): chiusa prima del commit (#973-BOT).
- R-973BOT-1 BASSA (proprio check annullato in un giro prima): chiusa prima del commit (#974-BOT).
- Cosmetiche del #974-BOT, nello stato:
  - il prompt non dice come distinguere il proprio check da un job con lo stesso nome;
  - un `verifica-bot` in failure in un giro prima non è classificato dal prompt (innocuo).
- Scelta prudente dichiarata: una `unit-suite` annullata per l'ambiente diventa «un finding o BOCCIATO».
- Non verificabile qui: l'effetto reale del prompt sul modello, visibile al primo giro vero del bot.

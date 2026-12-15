# HANDOFF — Dossier di fine sessione

**Sessione:** 2026-12-15 — Bot: riserve minori (sotto-chat di M1). Ramo `claude/bot-riserve-minori`, da main d1297918, PR #480.

---

## §0 DECISIONI UMANE RICHIESTE

1. Merge della PR #480 (https://github.com/Gasss23/Gas/pull/480). Tocca la macchina del bot: il check sarà neutral e il merge lo decide l'operatore.
2. Restano aperte voci che decide l'operatore, perché toccano la regola di merge: la lista bianca di `merge_autonomo` e i quadratici della #446 (fail-closed). R-161-1 va in una PR piccola a parte.

La PR è stata creata con `gh api repos/Gasss23/Gas/pulls -X POST`, che ha risposto `480` e `https://github.com/Gasss23/Gas/pull/480`. Etichetta `verifica` aggiunta via REST.

---

## §1 SCOPE & ESITO FETTE

- **Fetta 1 — Mutanti della regex rifattibili (verifica esterna #476, V-2)**: `FATTA` — d12956a4.
- **Fetta 2 — Grassetto e NBSP nel filtro (R-984BOT-1; bot sull'head finale della #476, V-1)**: `FATTA` — d12956a4.
- **Fetta 3 — «Cerca di più» nel prompt (verifica esterna #473, V-2)**: `FATTA` — d12956a4.
- **Fetta 4 — Come riconoscere il proprio check (#974-BOT, cosmetica 1)**: `FATTA` — d12956a4.
- **Fetta 5 — Riserve del backup**: `SALTATA — va in una PR separata`, come detto a M1.

---

## §2 GIT DIFF --STAT (sessione)

```
 .claude/agents/memoria_revisore.md |   3 +++
 .github/workflows/verifica-bot.yml |   8 ++++++--
 reports/diff_sessione.md           |  31 ++++++++++++++-----------------
 reports/handoff.md | n/d
 reports/stato_progetto.md          |  18 ++++++++++--------
 reports/ultimo_report.md           |  35 +++++++++++++----------------------
 scripts/bot_esito.py               |  13 ++++++++-----
 tests/test_unit_verifica_bot.py    | 126 +++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++-------------------------------------
```

NB: regola «n/d» — il conteggio di `reports/handoff.md` non è misurabile mentre lo si scrive e la riga di totale è tolta; gli altri conteggi sono presi con i report già in stage.

## §3 GIT LOG --ONELINE (sessione)

```
d12956a4 fix(bot): riserve minori — mutanti della regex rifattibili da chiunque, grassetto e NBSP nel prefisso, prompt «cerca di più» e come riconoscere il proprio check (verifica esterna #476 V-2, #473 V-2, R-984BOT-1/2)
d2a3054f chore(revisore): memoria review #985 — APPROVATO CON RISERVE
28bf1f57 chore(revisore): memoria review #984 — APPROVATO CON RISERVE
```

NB: il commit di fine-task che contiene questo file non compare in questo log, per costruzione. Il suo hash è nel `git log` del branch dopo il push. La riga di memoria #984-BOT (28bf1f57) è un cherry-pick: il ramo è stato ricostruito sopra main d1297918 dopo il merge della #477.

## §4 VERDETTO DEL REVISORE (per commit motore)

Due review: #984-BOT sulla prima versione (sopra 79d2d668), #985-BOT sul delta sopra d1297918, che è il diff del commit d12956a4.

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


## §5 DELTA TEST DEL MOTORE

- `python -m pytest -q tests/test_unit_verifica_bot.py tests/test_unit_gasmerge.py`: main d1297918 `1051 passed`, misurato su un worktree di main → ramo `1066 passed` (+15).
- I mutanti della regex ora sono nel test stesso (`test_mutanti_della_regex_si_vedono`, 11 casi).
- Kernel non toccato: il motore non importa `bot_esito`.

Nessun FAIL fuori scope.

## §6 STATO CI

Output reale (`gh api repos/Gasss23/Gas/actions/runs?branch=claude/bot-riserve-minori`) alla scrittura dell'handoff:

```
49600009957	verifica-bot	pull_request_target	d12956a4	in_progress	-
49599988894	verifica-bot	pull_request_target	d12956a4	completed	skipped
49599938737	CI	push	d12956a4	in_progress	-
```

Mappatura commit → run:
- d12956a4, pushato con i commit di memoria: le run elencate sopra (i commit di memoria non hanno una run propria).
- Commit di fine task: run non ancora disponibile alla scrittura dell'handoff.

## §7 RISERVE APERTE

- R-984BOT-1 e R-984BOT-2 BASSE: chiuse prima del commit (#985-BOT).
- COSMETICHE del #984 (riga lunga, comando spezzato nel prompt): chiuse.
- R-985BOT-1 COSMETICA (test): le opzioni nuove U+202F in testa e U+00A0/U+202F/`_` dopo il numero non hanno un caso di prova. Toglierle stringe il filtro, quindi non nasconde finding. È nello stato.
- Restano aperte nello stato: i quadratici della #446, R-161-1, la lista bianca di `merge_autonomo`, la cosmetica 2 del #974.

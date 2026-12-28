# HANDOFF — sessione M1, PR #559 (regola del secondo passaggio di sicurezza)

Ramo: `feat/merge-automatico-z1xjx2`. Base: `origin/main`.

## §0 DECISIONI UMANE RICHIESTE

- La PR tocca CLAUDE.md e `.claude/commands/fine-task.md` (macchina di controllo): il bot dà `neutral` o chiede il «mergia» dell'operatore. La decisione che la PR registra è dell'operatore (26-12: «fai quello che è meglio per quanto riguarda sicurezza e efficienza»).

## §1 SCOPE & ESITO FETTE

- CLAUDE.md §3-E: il secondo passaggio delle fette di sicurezza lo lancia M1 con un agente nuovo, a sola lettura; il verdetto integrale va come commento sulla PR, con lo SHA. Un MEDIA o ALTA blocca il merge. Sono dichiarati i limiti (integralità affidata a M1, prompt non fisso, verdetti precedenti visibili sulla PR) e il ripiego quando l'autrice è M1.
- fine-task §4quater/§5: la procedura delle chat è allineata (la chat autrice manda link e head a M1; non lo chiede all'operatore).
- CLAUDE.md, merge autonomo esteso: l'elenco delle fette di sicurezza è lo stesso di fine-task.
- Chiude V-1/V-2/V-3 del bot su 7ea3ee69 e 1846e534 e le riserve del revisore #1101.

## §2 GIT DIFF --STAT (sessione)

```
 .claude/agents/memoria_revisore.md | 2 ++
 .claude/commands/fine-task.md      | 10 ++++++----
 CLAUDE.md                          | 2 +-
 reports/handoff.md                 | 60 ++++++++++++++++++++++++
```

## §3 GIT LOG --ONELINE (sessione)

```
(questo commit) fine-task e CLAUDE.md: ripiego quando l'autrice è M1, elenco unico delle fette di sicurezza, handoff
Merge origin/main in feat/merge-automatico-z1xjx2 (memoria del revisore unita)
1846e534 fine-task §4quater/§5 e CLAUDE.md §3-E: procedura del secondo passaggio allineata
6d0b1c43 chore(revisore): memoria review #1101 — APPROVATO CON RISERVE
7ea3ee69 CLAUDE.md §3-E: secondo passaggio delle fette di sicurezza lanciato da M1 con agente nuovo
```

## §4 VERDETTO DEL REVISORE (per commit motore)

Nessun diff sul motore (gas.py, brains/, modules/, tests/). Revisione della macchina di controllo, review #1101, incollata integralmente:

VERDETTO: APPROVATO CON RISERVE

Ho revisionato la PR #559 (ramo feat/merge-automatico-z1xjx2): le modifiche non committate a 2 file di documentazione del perimetro di review più il commit 7ea3ee69 (CLAUDE.md). `git diff --check` è pulito. Le modifiche non sono committate, come chiesto.

Elementi del diff esaminati
1. `CLAUDE.md:26` — §3-E: il secondo passaggio delle fette di sicurezza lo lancia M1 con un agente nuovo e pubblica il verdetto integrale sulla PR. Ora dichiara due limiti: l'integralità del verdetto dipende dalla fiducia in M1; l'agente può vedere i verdetti già sulla PR. Rimanda anche a fine-task §4quater. — rischio: limiti di provabilità non dichiarati (V-2 del bot) — ok, V-2 BASSA chiusa.
2. `.claude/commands/fine-task.md:306` — §4quater: la chat autrice non lancia da sé il secondo passaggio e non lo chiede all'operatore; manda a M1 il link della PR e l'head; M1 pubblica il verdetto; un MEDIA o un ALTA blocca il merge. Nell'elenco delle fette di sicurezza ora ci sono anche token e segreti. — rischio: procedura non allineata a CLAUDE.md (V-1 del bot) — ok, V-1 MEDIA chiusa.
3. fine-task §5: «a M1 basta il link della PR». — rischio: contraddice la riga di §4quater, che chiede link e head — riserva cosmetica.
4. Contesto (file non toccato): CLAUDE.md, merge autonomo esteso. Una fetta di sicurezza senza secondo passaggio OK richiede ancora il «mergia» dell'operatore, quindi il caso scoperto della R-1101-1 fallisce chiuso.

Riserve
- R-1101-1 BASSA: manca il caso in cui la fetta di sicurezza la scrive M1 stesso. Con la regola «mai la chat che ha scritto la fetta» non resta nessuno designato a lanciare il secondo passaggio. Fallisce chiuso (serve il «mergia»), ma va scritta la soluzione di ripiego, per esempio un'altra chat o claude.ai. Inoltre il prompt del secondo passaggio non è fisso come quello della verifica esterna: intento e proprietà da provare li scrive M1, e questo non è tra i limiti dichiarati.
- R-1101-2 COSMETICA: fine-task §5 dice «basta il link della PR», mentre §4quater chiede link e head. Senza head il link non è legato a uno SHA (limite già annotato nella review #280).

Cosa non ho verificato: non ho confrontato il testo con l'originale della decisione dell'operatore del 26-12. Sta nella chat di coordinamento e non è nel repo; ho preso per buona la citazione riportata in CLAUDE.md. Non ho verificato neanche il commento del bot su 7ea3ee69 né la CI della PR: lavoro solo sul diff locale.

Memoria: riga contatore #1101 più una lezione aggiunte in coda a .claude/agents/memoria_revisore.md e committate con lo script dedicato (commit 6d0b1c43, solo quel file).

Esito: R-1101-1 e R-1101-2 chiuse in 1846e534 e in questo commit (ripiego in CLAUDE.md §3-E e in fine-task §4quater; §5 dice «link della PR e SHA dell'head»).

## §5 DELTA TEST DEL MOTORE

Nessuno: la PR non tocca codice né test.

## §6 STATO CI

Su 1846e534: unit-suite success, handoff-check failure (mancava questo handoff). Su questo head: da leggere sulla PR.

## §7 RISERVE APERTE

Nessuna riserva aperta nata da questa PR.

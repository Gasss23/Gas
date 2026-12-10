# HANDOFF — Dossier di fine sessione

**Sessione:** 10 dicembre 2026, copia cifrata del CRM accesa sul Mac (ramo `claude/nifty-galileo-3k7kbm`, ripartito da main `48457a13`, poi merge di main `e69bc4b0` con la PR #448 e `23d7b1e5` con la PR #457 delle altre chat)

---

## §0 DECISIONI UMANE RICHIESTE

1. Merge della PR #459 (https://github.com/Gasss23/Gas/pull/459): solo documenti, si mergia secondo la regola di CLAUDE.md §10.

## §1 SCOPE & ESITO FETTE

- **Fetta 1 — Copia cifrata del CRM**: FATTA sul Mac dall'operatore, con la guida passo per passo in chat. L'uscita di `installa.sh` dice «ATTIVA … (prova di scrittura riuscita)». Scritto in `reports/stato_progetto.md`, «Fatti sul Mac», col rischio accettato (password comparsa in chat, non cambiata) e lo stash della memoria del revisore sul Mac.
- **Fetta 1bis — Password della scheda in «Fatti sul Mac»**: FATTA (V-1 BASSA del bot sulla #459, verdetto su a1bce8e0).
- **Fetta 2 — Prova di ripristino**: FATTA dall'operatore sul Mac il 10-12. Il ripristino in `/tmp/prova_crm.db` ha detto «Database ripristinato»; copia di prova cancellata. Tolta da «Da fare sul Mac» e scritta in «Fatti sul Mac». Nella copia c'erano 0 clienti, ed è giusto: l'operatore non ne ha ancora inseriti (confermato il 10-12).
- **Fetta 3 — Merge di main (#448)**: FATTA. Merge 0c6de22f; i conflitti erano solo nei log di sessione, risolti con la regola 3. Review #947-CRM APPROVATO CON RISERVE; le riserve R-947CRM-1, R-947CRM-2 e la cosmetica sono chiuse in `reports/stato_progetto.md`.
- **Fetta 4 — Note del bot sulla #459 (head eefdc007)**: FATTA. Il verdetto era APPROVATO CON RISERVE, tutte chiuse: V-1 BASSA («PR aperte» ripulita; anche #452 e #457 tra le mergiate, riserve della #448 in «Riserve aperte»), V-2 COSMETICA (tolti due doppioni), V-3 COSMETICA (frase di §4).
- **Fetta 5 — Merge di main (#457)**: FATTA, merge e8fcc4ee. Erano solo documenti: conflitti nei log di sessione risolti con la regola 3, revisore non richiesto.
- **Fetta 6 — Decisioni 26-28 dell'operatore**: SCRITTE in `reports/crm/decisioni.md`, `domande.md`, `guida.md` §7, roadmap e stato. Broker attuale più storico e più deal per broker; le cifre dei deal le dà l'operatore all'agente, mai nel repo; messaggi al momento giusto. Costruzione: prossima fetta.

## §2 GIT DIFF --STAT (sessione)

```
 .claude/agents/memoria_revisore.md |   2 ++
 reports/crm/decisioni.md           |   6 ++++++
 reports/crm/domande.md             |   2 +-
 reports/crm/guida.md               |   3 ++-
 reports/diff_sessione.md           |  14 +++++++++-----
 reports/handoff.md                 | n/d
 reports/roadmap.md                 |   2 +-
 reports/stato_progetto.md          |  25 ++++++++++++-------------
 reports/ultimo_report.md           |  50 ++++++++++++++++++++++++++++----------------------
```

Base del diff: `23d7b1e5`, cioè main dopo i merge della #448 e della #457.

NB: la riga di `reports/handoff.md` dice `n/d` e manca la riga di totale (regola «n/d»): il conteggio dell'handoff non si può misurare mentre lo si scrive.

## §3 GIT LOG --ONELINE (sessione)

```
e6d22dc9 docs(fine-task): base del diff dell'handoff (bot V-1 sulla #459)
138601d9 docs(fine-task): note del bot sulla #459 chiuse e decisioni 26-28
e8fcc4ee Merge di main (#457) e decisioni 26-28 del CRM
eefdc007 docs(fine-task): prova di ripristino fatta e riserve della review #947
18e9f65f chore(revisore): memoria review #947 — APPROVATO CON RISERVE
0c6de22f Merge di main (PR #448) nella PR #459
2659f842 docs(fine-task): report con la password della scheda
2ce748d4 docs(stato): password della scheda tra i fatti sul Mac
a1bce8e0 docs(fine-task): report della copia cifrata del CRM accesa
49ffb0e3 docs(stato): copia cifrata del CRM attiva sul Mac dal 10-12
```

NB: il commit di fine-task che contiene questo file non compare in questo log, per costruzione.

## §4 VERDETTO DEL REVISORE (per commit motore)

Unica review della sessione: il merge di main 0c6de22f, che porta `tests/test_unit_kernel.py` dalla PR #448. Gli altri commit nostri toccano solo `reports/` e la memoria del revisore (18e9f65f, scritta con `scripts/commit_memoria_revisore.sh`), fuori da `.claude/perimetro_review.txt`. Il secondo merge di main (e8fcc4ee, PR #457) porta solo documenti: revisore non richiesto. Verdetto integrale:

## VERDETTO: APPROVATO CON RISERVE

Review #947-CRM. È il merge staged di origin/main e69bc4b0 (PR #448) in `claude/nifty-galileo-3k7kbm` (PR #459). HEAD è 2659f842, la base 48457a13 (il merge della #455). L'hash del diff staged è 21f66a0ce22134d7aebe9c3f782e5b6d4d6f41e6d362495109084a147ce8dbe0, calcolato con `scripts/hash_diff_staged.sh` e uguale prima e dopo la review. Il merge in sé è corretto. Le riserve riguardano solo `reports/stato_progetto.md` e si chiudono nel fine-task.

**Controllo a tre vie**
- Da main, rispetto alla base, arriva solo la #448. Il ramo, sempre rispetto alla base, tocca soltanto i 4 report.
- `git diff --cached origin/main -- tests/ reports/roadmap.md .claude/agents/memoria_revisore.md` è vuoto: i tre file arrivano identici a main.
- handoff, ultimo_report e diff_sessione sono identici a HEAD (regola 3). Non restano conflitti né voci non risolte.
- Lo stato coincide con `git merge-file` pulito più UNA sola riga cambiata a mano: quella della #448. Ho verificato via API sia l'unione sia la data e lo sha.
- L'albero del codice nell'indice (tutto tranne `reports/`) è identico a 5f007aec, l'head finale della #448, ed è uguale a e69bc4b0. Su 5f007aec la unit-suite è success (16:24:25Z). Su e69bc4b0 era ancora in corso al momento della lettura.

**Elementi del diff esaminati**
1. `tests/test_unit_kernel.py:14687` — inizio del blocco T121, che arriva da main. Rischio: il merge rovina o duplica il blocco. Esito: **ok**. Il file nell'indice è identico byte per byte a quello di main, ed è già stato revisionato (#939-R6…#946-R6).
2. `tests/test_unit_kernel.py:14889` — il `finally` di T121 che rimette a posto le variabili d'ambiente. Rischio: stato globale sporco tra T120 e T121 dopo l'unione. Esito: **ok**. Identico a main; la CI è verde sullo stesso albero (5f007aec).
3. `reports/stato_progetto.md:29` — la riga cambiata a mano: «#448 MERGIATA il 10-12 (e69bc4b0)». Rischio: fatto falso, oppure riserve dell'altro lato perse. Esito: **ok**.
   - Via API: merged_at 2026-12-10T16:24:53Z, merge_commit e69bc4b0.
   - R-942R6-1 e la cosmetica di `reports/design_cancello.md` sono ancora scritte nella riga.
4. `reports/stato_progetto.md:30` — la #455 è ancora fra le «PR aperte». Rischio: stato superato. Esito: **riserva**. Via API la #455 è MERGIATA alle 16:09:46Z, e 48457a13 è proprio la base di questo ramo.
5. `reports/stato_progetto.md:32` — la #446 è ancora fra le «PR aperte». Esito: **riserva**.
   - È mergiata in d6e348bd, ed è già elencata fra le mergiate a `reports/stato_progetto.md:14`.
   - A `reports/stato_progetto.md:33` c'è anche un doppione della #440 senza la spunta di mergiata.

**Riserve**
- **R-947CRM-1 BASSA** (seconda recidiva della lezione R-924CRM-1): la riga della #448 ha data e sha, ma non il verdetto del bot sull'head finale 5f007aec. Quel verdetto è APPROVATO CON RISERVE, con tre BASSE «da aggiustare dopo il merge», e la sua V-1 è ancora vera nello stato unito:
  - la #455 risulta aperta (riga 30);
  - l'intestazione «Su main (d6e348bd, 10 dicembre)» è superata (`reports/stato_progetto.md:8`); main ora è e69bc4b0.
  - Correzione: spuntare la #455 come mergiata (48457a13), aggiornare l'intestazione e aggiungere il verdetto del bot sull'head alla riga della #448.
- **R-947CRM-2 BASSA**: resta un pezzo di R-946R6-1, che l'altro lato ha dichiarato chiusa. La #446 è ancora fra le aperte e c'è il doppione della #440. Correzione: togliere le due righe da «PR aperte».
- **COSMETICA** (regola 3): tre note dell'altro lato non sono nello stato. Dopo il merge sopravvivono solo nell'handoff di main, che il nostro sovrascrive:
  - C-941R6-1 (commento «PRIMA del lotto»);
  - il frammento «Palestra Sole, sole@esempio.it.» di 31 caratteri (#942-R6, è anche la V-1 del bot su 0a15f370);
  - la V-2 del bot su 5f007aec (l'handoff della #448 non cita il merge 5f007aec).
  - Correzione: una riga sotto «Riserve aperte».

Le §0 «decisioni umane richieste» dell'altro lato non si perdono: c'era solo il merge della #448, ed è fatto. Nessuna riserva blocca il commit del merge: sono tutte da chiudere nel fine-task, e sono file fuori dal perimetro di review.

**Rischi esclusi**
- La suite del kernel non l'ho rieseguita sull'indice. L'albero del codice è identico a 5f007aec, dove la unit-suite della CI è verde, e non ci sono file di codice unificati a mano. Sulla CI di e69bc4b0 non posso dire nulla: era ancora in corso.
- Non ho rivisto nel merito il blocco T121, la roadmap né le righe della memoria arrivate da main: le hanno già revisionate #939-R6…#946-R6.
- Non ho verificato il comportamento sul Mac: le righe «Fatti sul Mac» sono solo del nostro ramo e restano come sono.

**Memoria**: in coda a `/home/user/Gas/.claude/agents/memoria_revisore.md` ho aggiunto la riga contatore #947-CRM e una lezione (a un merge di main, leggere le «Riserve minori da aggiustare dopo il merge» del bot sull'head finale della PR arrivata). Le due righe sono solo nel working tree: non sono in staging né committate, come hai chiesto. Lo staging della memoria resta quello di main (+8 righe), quindi l'hash del diff staged è ancora 21f66a0c… e puoi segnare la review e committare il merge. Committale tu dopo il merge con `scripts/commit_memoria_revisore.sh`.

Dopo il verdetto: marcatore con `scripts/segna_review_ok.sh` sull'hash 21f66a0c…, commit del merge 0c6de22f, memoria con `scripts/commit_memoria_revisore.sh` (18e9f65f). R-947CRM-1, R-947CRM-2 e la cosmetica sono chiuse nel commit di fine-task (solo `reports/stato_progetto.md`).

## §5 DELTA TEST DEL MOTORE

Nessuna modifica nostra a gas.py o ai test. Il merge di main porta il blocco T121 della #448 (+209 righe in `tests/test_unit_kernel.py`, suite del kernel 1239 passati secondo le review #941-R6 e #942-R6). Il diff di §2 parte dalla base `23d7b1e5`, cioè main dopo i due merge (#448 e #457), quindi il test non compare in §2. Rispetto alla base di partenza `48457a13`, il test arriva identico a main (review #947-CRM).

## §6 STATO CI

```
completed	success	Stato: copia cifrata del CRM attiva sul Mac (10 dicembre)	verifica-bot	claude/nifty-galileo-3k7kbm	pull_request_target	48597097953	2m33s	2026-12-10T16:47:15Z
in_progress		docs(fine-task): base del diff dell'handoff (bot V-1 sulla #459)	CI	claude/nifty-galileo-3k7kbm	push	48597085113	2m49s	2026-12-10T16:47:11Z
completed	success	Stato: copia cifrata del CRM attiva sul Mac (10 dicembre)	verifica-bot	claude/nifty-galileo-3k7kbm	pull_request_target	48596548527	2m7s	2026-12-10T16:44:39Z
```

- Commit di sessione e commit di fine-task: run non ancora disponibile alla scrittura dell'handoff, oppure in corso come nell'elenco qui sopra. Lo stato vero è sulla pagina della PR #459.

## §7 RISERVE APERTE

- Deal per broker e messaggi al momento giusto (decisioni 24, 26-28): da costruire; servono le cifre dall'operatore.
- Password della copia cifrata comparsa in chat: rischio accettato dall'operatore il 10-12.
- Restano le riserve delle PR precedenti in `reports/stato_progetto.md`.

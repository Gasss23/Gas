# HANDOFF — Dossier di fine sessione

**Sessione:** 2026-12-10 — Stato del progetto: PR #459 (chat CRM) e #460 unite nella #460 e riallineate a main 5ff8b57e (sotto-chat di M1).

---

## §0 DECISIONI UMANE RICHIESTE

1. Merge della PR #460 (https://github.com/Gasss23/Gas/pull/460), solo documenti: la porta M1 all'operatore. La #459 (https://github.com/Gasss23/Gas/pull/459) è chiusa con un commento che rimanda qui.

---

## §1 SCOPE & ESITO FETTE

- **Fetta 1 — Riallineamento a main 5ff8b57e**: `FATTA` (merge `14f2b23b`; conflitti presi da main, poi rimesso il contenuto delle due PR). Review #960-merge APPROVATO.
- **Fetta 2 — Contenuto della #459 nella #460**: `FATTA`. Decisioni 26-28 del CRM, domanda 2, guida §7, riga del CRM nella roadmap; fatti del CRM sul Mac, «Da fare sul Mac», prossimo passo 6; 2 righe di memoria del revisore (#947-CRM).
- **Fetta 3 — V-1 del bot sulla #460**: `FATTA`. «PR aperte» = le aperte su GitHub dopo questa PR (#449, #451, #461-#464, #413).
- **Fetta 4 — V-1 del bot sulla #459**: `FATTA`. «Firma #435» già con la #445 mergiata su main; residuo della voce 9 chiuso dalla #440.
- **Fetta 6 — V-1 MEDIA del bot su 4d7d6bae**: `FATTA`. Tre righe di main in `.claude/agents/memoria_revisore.md` (#391 chat Motore, #599 chat Mani, #692-M2) contengono separatori di riga non standard; la mia pulizia dei doppioni con `splitlines()` le aveva spezzate. Il file ora è quello di main più le 6 righe nuove (#937-R4 e due lezioni, #947-CRM e la sua lezione, #960-merge): `git diff origin/main` mostra solo aggiunte.
- **Fetta 5 — Chiusura della #459**: `FATTA` dopo il push, con un commento che rimanda alla #460.
- V-2 COSMETICHE dei due bot (descrizione della #460, punto 9 dell'ultimo_report della #459): `SALTATA` — testi superati (la descrizione della #460 è riscritta, l'ultimo_report della #459 non entra).

---

## §2 GIT DIFF --STAT (sessione)

```
 .claude/agents/memoria_revisore.md |   6 ++++++
 reports/bacheca.md                 |   1 +
 reports/crm/decisioni.md           |   6 ++++++
 reports/crm/domande.md             |   2 +-
 reports/crm/guida.md               |   3 ++-
 reports/diff_sessione.md           |  11 +++++------
 reports/handoff.md                 | n/d
 reports/roadmap.md                 |   2 +-
 reports/stato_progetto.md          |  30 ++++++++++++++++++++----------
 reports/ultimo_report.md           |  29 +++++++++++++++--------------
```

NB: regola «n/d»: il conteggio di `reports/handoff.md` non si può misurare mentre il file si sta scrivendo, quindi la sua riga dice `n/d` e la riga del totale è tolta. Base: `5ff8b57e6d234136037615a214dfc44ef6f45de0`.

## §3 GIT LOG --ONELINE (sessione)

```
4d7d6bae docs(fine-task): #460 con la #459 unita, riallineata a main 5ff8b57e, review #960
4e7a2144 chore(revisore): memoria review #960 — APPROVATO
14f2b23b Merge origin/main 5ff8b57e in claude/stato-dopo-452 (PR #460), con la #459 della chat CRM
9289665d docs(fine-task): stato dopo il merge della #452 — merge di main e69bc4b0, riserve #937-R4 chiuse (PR #460)
7942ae86 chore(revisore): memoria review #937 — APPROVATO CON RISERVE
577c39ad Merge di origin/main (e69bc4b0, #448) nel ramo dello stato (#460): PR mergiate il 10-12 nell'elenco di «Su main», riserve della #448 portate (regola 3)
a5a096d2 docs(fine-task): stato dopo il merge della #452 — report e handoff (PR #460)
70d6b1a0 docs(stato): PR mergiate il 10-12 segnate (#442, #445, #446, #452, #455), tolti tre doppioni dei merge di main; notizia in bacheca
```

NB: il commit di fine-task che contiene questo file non compare in questo log, per costruzione.

## §4 VERDETTO DEL REVISORE (per commit motore)

Il diff di sessione rispetto a main tocca solo `reports/` e la memoria del revisore (fuori dal perimetro). I due merge `14f2b23b` (main 5ff8b57e) e `577c39ad` (main e69bc4b0, sessione precedente) portavano dentro il ramo file del perimetro di main, identici a main, quindi sono passati dal gate col revisore. Verdetti integrali:

### Merge `14f2b23b` — review #960-merge

## VERDETTO: APPROVATO

Review #960-merge: merge in corso di origin/main 5ff8b57e dentro claude/stato-dopo-452 (PR #460, HEAD 9289665d), con dentro anche la #459 (chat CRM, solo documenti). Lo sha256 del diff staged è bcde68d6, uguale all'inizio e alla fine della review. Letture obbligatorie: CLAUDE.md in contesto; stato e memoria letti nell'indice.

**Elementi esaminati**
- Indice confrontato con origin/main (5ff8b57e, rifatto il fetch). Rischio: codice del perimetro che non arriva identico da main. Esito: **ok**.
  - Differiscono SOLO `.claude/agents/memoria_revisore.md`, `reports/bacheca.md`, `reports/crm/decisioni.md`, `reports/crm/domande.md`, `reports/crm/guida.md`, `reports/roadmap.md` e `reports/stato_progetto.md`.
  - gas.py, modules/, tests/, hook, script e CI sono identici a main.
  - 0 voci non risolte.
- `reports/crm/decisioni.md:1` e `reports/roadmap.md:1` — la diff della #459 riportata qui. Rischio: una diff applicata male. Esito: **ok**.
  - Per i tre file del CRM e per la roadmap, `git merge-file` tra main e la #459 (base 23d7b1e5) dà 0 conflitti ed è uguale byte per byte all'indice.
- `.claude/agents/memoria_revisore.md:1` — composizione della memoria. Esito: **ok**.
  - Rispetto a main l'indice aggiunge esattamente le 3 righe del ramo (#937-R4 e due lezioni) e le 2 della #459 (#947-CRM e la sua lezione).
  - Nessuna riga di main è andata persa; #935-R4 c'è una volta sola.
- `reports/stato_progetto.md:48` — le «PR aperte». Rischio: elenco falso. Esito: **ok con cosmetica**.
  - Confrontato con le PR aperte via REST (`pulls?state=open`; GraphQL è chiuso da questa sessione): su GitHub sono aperte 413, 449, 451, 459, 460, 461, 462, 463 e 464.
  - Lo stato le elenca tutte tranne #459 e #460, che l'intestazione dà per «unite nella #460». È vero dopo il merge e la chiusura della #459, non oggi.

**Cosmetiche**
- «PR aperte = esattamente le aperte su GitHub» vale solo dopo il merge della #460 e la chiusura della #459.
- Lo stato è a 128 righe, sopra le ~100 di CLAUDE.md §11.

**Rischi esplicitamente esclusi (non verificati)**
- I fatti sul Mac del CRM (copia cifrata attiva, prova di ripristino, `git stash`) sono dichiarazioni dell'operatore portate dalla #459: il repo non vede il Mac (CLAUDE.md §3).
- Il contenuto delle PR arrivate da main è stato revisionato nelle loro PR.

Memoria: riga #960-merge aggiunta al working tree di `/home/user/Gas/.claude/agents/memoria_revisore.md`. NON è in staging e NON è salvata in git (merge in corso): va salvata dopo la chiusura del merge. L'indice sotto review non è stato toccato.

### Merge `577c39ad` — review #937-R4 (sessione precedente della #460, dall'handoff a `9289665d`)

## VERDETTO: APPROVATO CON RISERVE

Merge in stage di origin/main e69bc4b0 (porta la #448 R6) nel ramo `claude/stato-dopo-452` (PR #460). HEAD a5a096d2, base comune 48457a13. Indice controllato a tre vie, per contenuto dei file. L'unione è corretta e nessun file del perimetro differisce da main. Le tre riserve riguardano lo stato del progetto e sono tutte BASSE: nessuna blocca questo commit, vanno chiuse nel fine-task della stessa PR.

**Elementi del diff esaminati**

- `tests/test_unit_kernel.py:14687` — il blocco T121 (missioni M1, M2, M4) arriva da main con la #448.
  - Rischio esaminato: che il file sia diverso da main o unito male col ramo.
  - Esito: **ok**.
    - Il ramo da 48457a13 a HEAD tocca solo `reports/`.
    - `git diff --cached --name-only origin/main` elenca solo 5 file di `reports/` (bacheca, diff_sessione, handoff, stato_progetto, ultimo_report). Quindi test, memoria e roadmap sono uguali a main.
    - Il codice di e69bc4b0 è identico all'head 5f007aec della #448, dove `unit-suite` è passata (13m40s), insieme a handoff-check e verifica-bot.
    - Nessun marcatore di conflitto, nessuna voce non risolta.
- `tests/test_unit_kernel.py:14866` — `_pezzi121` di T121e3.
  - Rischio esaminato: che la riserva R-942R6-1 si perda col merge della #448.
  - Esito: **ok**. È riportata in `reports/stato_progetto.md:69`, sotto «Riserve aperte», con la correzione suggerita (`tutti@esempio.it`, `istruzioni.md`). Coincide con la V-3 del bot sull'head 5f007aec.
- `reports/stato_progetto.md:8` — l'intestazione dice «Su main (e69bc4b0)», che è proprio la versione di main unita. **ok**.
- `reports/stato_progetto.md:16` — l'elenco «Mergiate il 10-12» ora comprende #452, #455 e #448.
  - Verificato con `gh pr view` che sono tutte MERGED: 959060e4 (15:55Z), 48457a13 (16:09Z), e69bc4b0 (16:24Z). **ok**.
  - Però la citazione «revisore #929–#936-R4» porta la riserva R-937R4-3.
- `reports/stato_progetto.md:30` — in «PR aperte» restano solo #444 e #413. Tolte, perché mergiate: la #440 doppia, #446, #448, #455, R4/#452 e #442. **ok**, salvo R-937R4-1.
- `reports/stato_progetto.md:95` — il prossimo passo 4 è preso da main, come dichiarato. **ok**.
- Regola 3:
  - handoff, ultimo_report e diff_sessione nell'indice sono quelli del ramo, identici a HEAD;
  - la roadmap è quella di main.
  - **ok**.
- `reports/bacheca.md:23` — è la riga del ramo riscritta, non ancora su main.
  - Il contenuto è vero: tolti i tre doppioni; #448, #452 e #455 stanno nell'elenco «Su main» e non più in «PR aperte».
  - **ok**, con una cosmetica sotto.
- Righe dello stato: 100. Main ne ha 104, il ramo 94. **ok**, ma è al limite e non sotto.

**Riserve (da registrare nel fine-task)**

- **R-937R4-1 BASSA — tolte le riserve della #440.** La riga della #440 è stata tolta da «PR aperte» senza spostare le sue riserve in «Riserve aperte», come invece è stato fatto per la #448.
  - Le riserve, di verifica esterna e bot (BASSE e COSMETICHE): i test di rifiuto coprono ma non distinguono dal vecchio codice; il commento in `recupera_esito_firma` non cita la lettura anti-doppione.
  - Prima c'erano sia su main sia sul ramo. Ora «anti-doppione» non compare in nessun file di `reports/`.
  - Correzione: una riga «#440» in «Riserve aperte», oppure aggiungerle alla riga «Notte #423 e CRM» (`reports/stato_progetto.md:68`).
- **R-937R4-2 BASSA — non registrato l'esito finale del bot sull'head della #452** (f7246b00, check neutral, APPROVATO CON RISERVE). Mancava già su tutti e due i lati, quindi non lo ha perso questo merge; ma la #452 entra nell'elenco proprio qui, e la regola è registrare l'esito sull'head finale (recidiva R-924CRM-1).
  - V-2 BASSA: il codice di `gas backup ripristina` non rifiuta una cartella di destinazione dentro iCloud Drive o dentro la cartella delle copie, quindi `.env` e memoria in chiaro finirebbero sincronizzati. Il divieto oggi c'è solo nella guida, a `reports/setup_backup_cifrato.md:65`.
  - V-3 COSMETICA: commento, messaggio e guida dicono che una password di sole cifre e lettere a-f viene rifiutata; in realtà è rifiutata solo se, decodificata, non è stampabile.
  - Stessa cosa per la #455: bot V-1 COSMETICA (numeri di riga del #936-R26 spostati dopo il merge di main) e verifica esterna V-3 COSMETICA (i lavori sul Mac che lanciano `gas backup` con la copia esterna non montata ora risultano falliti). Il report del ramo invece dice «nessuna riserva aperta».
  - Correzione: aggiungere la V-2 e la V-3 della #452 alla riga «Backup cifrato R4 (#452)» (`reports/stato_progetto.md:67`), e una riga breve per le cosmetiche della #455.
- **R-937R4-3 BASSA — la #936-R4 non è su main.** «revisore #929–#936-R4» (`reports/stato_progetto.md:16`) cita una review la cui riga di memoria sta solo sul ramo locale mai pushato `backup/r4-secondo-merge-locale` (5d359645).
  - Quella review riguardava il merge locale cc54350a, che non è mai arrivato su main: la #452 è entrata con f7246b00 (merge di d6e348bd in 5157c4dc).
  - Su main l'ultima riga R4 è #935-R4: il contatore ha un buco.
  - Correzione: scrivere «#929–#935-R4», oppure portare in memoria la riga #936-R4 con la nota «merge sostituito da f7246b00».
- **COSMETICHE:**
  - lo stato ha 100 righe esatte, mentre l'intestazione dice «sotto le 100»;
  - in bacheca «(#448, #452, #455 in più)» è ambiguo: in più rispetto a cosa?;
  - l'effetto della #446 sui check vecchi (`gasmerge --auto` si ferma finché il bot non viene rilanciato) ora sta solo in bacheca;
  - che il timer del backup cifrato sia spento ora lo dice solo la guida;
  - il passo 4 (da main) non nomina `GAS_CLAUDE_CLI_TETTO_USD` (resta nella roadmap).

**Cosa non ho verificato**

- Suite del kernel non rieseguita in locale: il codice nell'indice è identico a e69bc4b0, che è identico all'head 5f007aec con `unit-suite` verde.
- Non ho controllato i conflitti futuri di questo stato con le PR aperte di altre chat che toccano lo stesso file (#444, #459).
- Non ho riletto `reports/stato_storico.md` per intero, solo cercato le riserve mancanti.
- La V-2 del bot sulla #452 non l'ho provata sul codice: la riporto com'è scritta dal bot.

**Memoria**
- Ho aggiunto la riga contatore `#937-R4` e due lezioni in coda a `/Users/gas/Gas/.claude/worktrees/r4-fix/.claude/agents/memoria_revisore.md`. Il file è modificato solo nella cartella di lavoro: non è in stage né committato, come chiesto. L'indice è invariato.
- Ho scelto #937 e non #936 perché #936-R4 esiste già sul ramo locale `backup/r4-secondo-merge-locale`.
- Avviso: l'hook del gate blocca qualsiasi comando Bash che contiene la parola «commit», anche dentro un URL di `gh api` o un heredoc. Per questo ho usato `gh pr checks` e lo strumento Edit. Quando committi la memoria, attenzione al marcatore `.review_ok`: l'hook lo segnala come non allineato al diff in stage.

## §5 DELTA TEST DEL MOTORE

Nessuna modifica a gas.py/tests/ rispetto a main: il codice del perimetro nel ramo è identico a main 5ff8b57e (verificato dal revisore nella #960).

## §6 STATO CI

Run del ramo al momento della scrittura (`gh api …/actions/runs?branch=claude/stato-dopo-452`):

```
48622865081	verifica-bot	completed/success	4d7d6bae
48622857445	CI	completed/success	4d7d6bae
48594153034	verifica-bot	completed/success	9289665d
48594141906	CI	completed/success	9289665d
```

Mappatura commit → run:
- `9289665d` (fine-task della sessione precedente): CI 48594141906 e verifica-bot 48594153034, success.
- `a5a096d2`: verifica-bot 48592092248 success (48592035026 skipped); la sua CI non è fra le ultime 4 run elencate.
- `70d6b1a0`, `577c39ad`, `7942ae86`: nessuna run su questo SHA fra quelle elencate (pushati insieme alle teste di quei push).
- il merge `14f2b23b` e la memoria `4e7a2144`: nessuna run su questo SHA, perché si pushano insieme al commit di fine-task.
- `4d7d6bae` (primo fine-task di questa sessione): le run su quello SHA elencate qui sopra; verifica-bot BOCCIATO per la V-1 MEDIA (righe della memoria), corretta nel commit successivo.
- commit di fine-task (questo file, memoria corretta): run non ancora disponibile alla scrittura dell'handoff.

## §7 RISERVE APERTE

- Bot su 4d7d6bae: V-1 MEDIA (tre righe di main cambiate in `.claude/agents/memoria_revisore.md`) chiusa in questo commit.

- Review #960-merge APPROVATO; cosmetiche: «PR aperte» esatta solo dopo il merge della #460 e la chiusura della #459; stato a 128 righe, sopra le ~100 di CLAUDE.md §11.
- Review #937-R4: riserve chiuse nella sessione precedente (vedi la versione a `9289665d`).
- Le riserve delle altre PR restano in `reports/stato_progetto.md`.

# HANDOFF — Dossier di fine sessione

**Sessione:** 2026-12-10 — CI: unit-suite su ubuntu-24.04 (sotto-chat di M1, ramo `claude/ci-runner-fissato`, PR #450, da main `7c5b2700`).

---

## §0 DECISIONI UMANE RICHIESTE

1. Merge della PR #450 (https://github.com/Gasss23/Gas/pull/450): tocca `.github/` (macchina del bot), quindi `verifica-bot` dà `neutral` e decide l'operatore. Condizione: `unit-suite` verde sul ramo con «Image: ubuntu-24.04» nel log.
2. R-939CI-2: decidere se fissare anche `verifica-bot.yml` (installa socat e ripgrep via apt su `ubuntu-latest`).

---

## §1 SCOPE & ESITO FETTE

- **Fetta 1 — Diagnosi del rosso della CI**: `FATTA` — sorgenti apt vuote su alcuni runner 26.04 (actions/runner-images#15501); guasto intermittente.
- **Fetta 2 — `unit-suite` su ubuntu-24.04**: `FATTA` — 58541dc0, 43a5a13f (review #939-CI, #940-CI).
- **Fetta 3 — Bacheca e stato**: `FATTA` — in questo commit di fine task.
- **Fetta 4 — `verifica-bot.yml`**: `SALTATA — macchina del bot, decide l'operatore (R-939CI-2)`

---

## §2 GIT DIFF --STAT (sessione)

```
 .claude/agents/memoria_revisore.md |   3 +++
 .github/workflows/ci.yml           |   8 +++++++-
 reports/bacheca.md                 |   1 +
 reports/diff_sessione.md           |  19 +++++++------------
 reports/handoff.md                 | n/d
 reports/stato_progetto.md          |   1 +
 reports/ultimo_report.md           |  24 ++++++++++--------------
```

NB: regola «n/d» — il conteggio di `reports/handoff.md` non è misurabile mentre lo si scrive e la riga di totale è tolta; gli altri conteggi sono presi con i report già in stage.

## §3 GIT LOG --ONELINE (sessione)

```
43a5a13f ci: commento del runner fissato con la causa vera e quando tornare indietro
fa424eb5 chore(revisore): memoria review #940 — APPROVATO CON RISERVE
0600c66d chore(revisore): memoria review #940 — APPROVATO CON RISERVE
58541dc0 ci: unit-suite su ubuntu-24.04 (runner 26.04 senza sorgenti apt)
2c2464a2 chore(revisore): memoria review #939 — APPROVATO CON RISERVE
```

NB: il commit di fine-task che contiene questo file non compare in questo log, per costruzione. Il suo hash è nel `git log` del branch dopo il push.

## §4 VERDETTO DEL REVISORE (per commit motore)

Due review sul diff staged prima del commit. I numeri #939 e #940 sono usati anche su altri rami: qui hanno il suffisso -CI.

### Review #939-CI (commit 58541dc0)

## VERDETTO: APPROVATO CON RISERVE

Review #939-CI. Ramo `claude/ci-runner-fissato`, diff staged di 1 file (.github/workflows/ci.yml, +5/−1). Lo sha256 del diff è 7665aa2b, uguale prima e dopo la review.

**Elementi del diff esaminati**
- `.github/workflows/ci.yml:34`: passa il job `unit-suite` da `runs-on: ubuntu-latest` a `ubuntu-24.04`. Rischio: che cambi il nome del check required. **ok**: la chiave del job resta `unit-suite` e non ha un `name:`, quindi il check che il ruleset cerca per nome non cambia. Con yaml.safe_load: jobs = [unit-suite, handoff-check], nessun `paths-ignore`.
- `.github/workflows/ci.yml:75`: il passo bubblewrap (`apt-get update` e install). Rischio: che su 24.04 non funzioni. **ok**: è scritto per 24.04 e rilassa AppArmor, il sysctl `kernel.apparmor_restrict_unprivileged_userns`. Nel log del job fallito bwrap passa solo perché era già installato («already the newest version»).
- `.github/workflows/ci.yml:121`: `playwright@1.63.0 install --with-deps chromium`. Rischio: che non giri su 24.04. **ok**: la stessa versione è su main dall'11-11 (e196964e), quando `ubuntu-latest` era ancora 24.04 (il passaggio a 26.04 è del 17-11). Python 3.11 viene da setup-python come prima del 17-11.
- `.github/workflows/ci.yml:392`: `handoff-check` resta su `ubuntu-latest`. **ok**: non usa apt, solo setup-python e git.
- `.github/workflows/ci.yml:30`: il commento sulla causa. **riserva**, vedi R-939CI-1.
- Contesto, `.github/workflows/verifica-bot.yml:185`: il bot fa `apt-get install -y bubblewrap socat ripgrep` su `ubuntu-latest`. **riserva**, vedi R-939CI-2.

**Causa verificata (log del job 148835459964, run 48453516692)**
- Il job ha girato su ubuntu-26.04, immagine 20261207.23.1.
- `apt-get update` scarica SOLO da packages.microsoft.com: l'archivio Ubuntu manca del tutto. Corrisponde a una segnalazione aperta il 9-12 nel repository delle immagini dei runner di GitHub, la issue #15501 di actions/runner-images: «[Ubuntu 26.04] Empty ubuntu.sources on some AWS runners with 20261207.23.1, so no Ubuntu package can be installed».
- Due job sulla STESSA immagine 20261207.23.1 (148815744844 e 148811999985) avevano azure.archive.ubuntu.com e nessun «Unable to locate package».
- Quindi il guasto è intermittente e dipende dal runner, non dall'immagine. «Rossa per tutte le PR» è esagerato: alle 01:52 la run 48451996311 era verde sull'immagine 20261129.15.1. Il fisso a 24.04 resta un rimedio ragionevole e robusto: la issue riguarda solo 26.04.

**Finding**
1. **R-939CI-1, BASSA.** Il commento in `.github/workflows/ci.yml:30` indica la causa sbagliata: «pacchetti dei font mancanti». In realtà il file delle sorgenti apt del runner (`ubuntu.sources`) è vuoto su alcuni runner, e allora non si installa nessun pacchetto Ubuntu, non solo i font. Inoltre non dice quando tornare a `ubuntu-latest`. Correzione: scrivere la causa vera, citare la issue #15501 e la condizione di ritorno (issue chiusa).
2. **R-939CI-2, BASSA, fuori dal diff.** `.github/workflows/verifica-bot.yml:185` installa socat e ripgrep via apt su `ubuntu-latest`, quindi è esposto allo stesso guasto. Se capita, il job `verifica` si ferma, il check `verifica-bot` non conclude e la PR non si può mergiare. Non ho verificato se socat e ripgrep sono già installati nell'immagine 26.04: se lo sono, apt passa come per bubblewrap. Non va corretto in questa PR (è la macchina del bot, quindi esito neutral e decide l'operatore): va scritto in bacheca e in stato_progetto.md.
3. **R-939CI-3, BASSA.** La CI non prova più sul runner vero il layout di 26.04 per `_programmi_fuori` (`modules/web/browser.py:272`, comandi di base collegati sotto /usr/lib/cargo). Resta solo la simulazione in `tests/test_unit_web_browser.py:465`. Inoltre il codice voce e web arrivato dopo il 17-11 ha girato in CI solo su 26.04. Il ritorno a `ubuntu-latest` va scritto in stato_progetto.md come voce aperta, altrimenti il fisso a 24.04 diventa permanente senza che nessuno lo decida.

**Condizione di merge:** `unit-suite` verde sulla run CI del ramo, con «Image: ubuntu-24.04» nel log del job e i passi voce e web eseguiti (non saltati).

**Rischi esclusi (non verificati)**
- Data di fine supporto di ubuntu-24.04 sui runner GitHub: non l'ho controllata sulla documentazione di GitHub (l'API delle release del repository delle immagini mi ha risposto 403 in questa sessione). Ubuntu supporta la 24.04 fino ad aprile 2029. Che GitHub tenga le ultime due LTS (quindi 24.04 fino all'arrivo della 28.04) lo so a memoria, non l'ho verificato.
- Il comportamento reale della suite su 24.04 non l'ho riprodotto: lo prova solo la run CI del ramo.
- Il ruleset `main-lock` non l'ho letto via API (servono permessi admin). Il nome del check l'ho dedotto dalla chiave del job.

**Wall of Shame:** non si applica, il diff non tocca codice Python, history o tool.

**Memoria:** riga #939-CI e una lezione nuova in `/home/user/Gas/.claude/agents/memoria_revisore.md`, salvate con `scripts/commit_memoria_revisore.sh` nel commit 2c2464a2. L'indice di `.github/workflows/ci.yml` è invariato (sha 7665aa2b). Il marcatore della review (`segna_review_ok.sh`) non l'ho creato: tocca all'agente principale.

### Review #940-CI (commit 43a5a13f)

## VERDETTO: APPROVATO CON RISERVE

Review #940-CI. Ramo `claude/ci-runner-fissato` (PR #450), sopra 58541dc0. Nel diff staged c'è un solo file (`.github/workflows/ci.yml`, +6/−4); sha256 del diff: 19d8e9df54112bae4451d53fd7b387b355673e633ae62dcf3a4e5cda824a097f. Ho fatto le letture obbligatorie: CLAUDE.md sez. 5, grep mirato su reports/stato_progetto.md e la coda della mia memoria.

**Cosa ho controllato nel diff**
1. `.github/workflows/ci.yml:30` — il commento nuovo dà la causa: su alcuni runner 26.04 con immagine 20261207.23.1 il file delle sorgenti apt è vuoto (actions/runner-images#15501). Rischio esaminato: una causa di nuovo sbagliata o troppo generica. Esito: ok. Dice «alcuni runner», quindi un guasto che capita a intermittenza su certi runner e non su tutta l'immagine. È coerente con i log letti al #939: nel job 148835459964 c'era solo packages.microsoft.com, mentre due job sulla stessa immagine avevano azure.archive.ubuntu.com. R-939CI-1 per la causa è chiusa.
2. `.github/workflows/ci.yml:34` — il commento dice quando tornare indietro: a ubuntu-latest quando la issue è chiusa, con rimando allo stato. Esito: **riserva** (R-940CI-1, sotto). La seconda metà di R-939CI-1 è chiusa nel testo.
3. `.github/workflows/ci.yml:36` — `runs-on: ubuntu-24.04` è invariato. Rischio esaminato: che il commento rompa lo YAML o cambi la chiave del job, cioè il nome del controllo obbligatorio «unit-suite». Esito: ok. L'ho verificato con yaml.safe_load: runs-on=ubuntu-24.04, job = ['unit-suite', 'handoff-check']; nessun `name:` e nessun paths-ignore aggiunti. Nessuna regola del Wall of Shame toccata: niente history, niente tool, nessun guardrail.

**Finding**
- **R-940CI-1 — BASSA**: il commento rimanda a una «voce aperta in reports/stato_progetto.md». All'inizio della review il grep (runner/24.04/15501) non trovava nulla, né a HEAD né nel working tree. A fine review la voce è comparsa nel working tree ma NON è in staging: riga «Runner CI» in reports/stato_progetto.md con R-939CI-2/3, più la riga in reports/bacheca.md. Va committata nel fine-task di questa stessa PR. Se no il commento della CI rimanda a qualcosa che non esiste.
- **COSMETICA**: la seconda menzione dice «issue #15501» senza il nome del repo. Si può confondere con le issue e PR di Gas, dove #450 è una PR. Si scrive meglio «actions/runner-images#15501» anche lì. Non blocca.

**Rischio escluso esplicitamente**
- Non ho riletto lo stato attuale di actions/runner-images#15501 (aperta/chiusa e testo). Da questa sessione l'API GitHub di quel repo è bloccata (403 «access not enabled»). Mi baso su quanto verificato al #939 (aperta il 9-12, «some AWS runners»).
- Non ho visto un'esecuzione della CI su questo commit: il diff tocca solo un commento, quindi il comportamento è identico a 58541dc0.
- Resta la condizione del #939: si mergia solo con unit-suite verde sul ramo e «Image: ubuntu-24.04» nel log.

R-939CI-2 e R-939CI-3 non sono nel diff, come dichiarato. Restano aperte finché le righe di stato e bacheca non sono committate.

**Memoria**: riga `#940-CI` aggiunta in coda a /home/user/Gas/.claude/agents/memoria_revisore.md, nessuna lezione nuova. È stata committata da sola con scripts/commit_memoria_revisore.sh in 0600c66d; poi ho corretto il testo (la voce è comparsa nel working tree durante la review) e ricommittato in fa424eb5. L'indice del ramo è intatto: `.github/workflows/ci.yml` resta in staging, reports/bacheca.md e reports/stato_progetto.md sono modificati e non in staging.

## §5 DELTA TEST DEL MOTORE

Nessuna modifica a gas.py/tests/: il diff tocca solo `.github/workflows/ci.yml` e i report. La prova è la run CI del ramo (§6).

## §6 STATO CI

Output reale di `gh api repos/Gasss23/Gas/actions/runs?branch=claude/ci-runner-fissato` (id, workflow, SHA, stato, esito, evento) alla scrittura dell'handoff:

```
48455204221	verifica-bot	58541dc0	completed	skipped	pull_request_target
48455173728	CI	58541dc0	in_progress	-	push
```

Mappatura commit → run:
- `2c2464a2`, `58541dc0`: primo push; la run CI testa 58541dc0 (`handoff-check` failure atteso: handoff della sessione precedente; `unit-suite` in corso alla scrittura).
- `0600c66d`, `fa424eb5`, `43a5a13f`: pushati insieme al commit di fine task, nessuna run sui loro SHA.
- Commit di fine task: run non ancora disponibile alla scrittura dell'handoff.

## §7 RISERVE APERTE

- R-939CI-2 BASSA: `verifica-bot.yml` esposto allo stesso guasto (decide l'operatore).
- R-939CI-3 BASSA: su 24.04 la CI non prova più il layout di 26.04 per `_programmi_fuori` del browser; tornare a `ubuntu-latest` quando actions/runner-images#15501 è chiusa (voce in `reports/stato_progetto.md`).
- Cosmetica #940-CI: nel commento la seconda menzione dice «#15501» senza il nome del repo.
- Chiuse: R-939CI-1 (#940-CI), R-940CI-1 (voce nello stato committata con questo fine task).

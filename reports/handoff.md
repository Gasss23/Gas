# HANDOFF — Dossier di fine sessione

**Sessione:** 2026-12-11 — CRM: deal per broker (chat CRM, PR #466), con le correzioni dopo verifica esterna e bot (due giri) e cinque riallineamenti a main

---

## §0 DECISIONI UMANE RICHIESTE

1. Merge della PR #466 (https://github.com/Gasss23/Gas/pull/466): l'operatore ha detto «mergia la 466» l'11-12; si fa appena i tre check required sono verdi sullo SHA nuovo.
2. Dopo il merge, sul Mac: `git pull` e `bash scripts/crm/installa.sh` (riavvio del CRM col codice nuovo).
3. Le cifre vere dei deal all'agente in chat (decisione 27); l'agente prepara il comando `deal-importa` da incollare.

---

## §1 SCOPE & ESITO FETTE

- **Fetta 1 — Dati di broker e deal** (`modules/crm/store.py`): `FATTA`. Tabelle `crm_broker`, `crm_deal`, `crm_clienti_broker`; import tutto o niente; broker attuale unico e storico senza accavallamenti.
- **Fetta 2 — Conti** (`modules/crm/analisi.py`): `FATTA`. Vista per broker, storico, CPA possibili per cliente.
- **Fetta 3 — Dashboard** (`modules/crm/server.py`, `modules/crm/web/app.js`): `FATTA`. Scheda Broker e riquadro nella scheda cliente; nessuna rotta per le cifre. Provata con Playwright sul demo.
- **Fetta 4 — Comandi** (`deal-importa`, `deal-elenco`): `FATTA`.
- **Fetta 5 — Riservatezza** (scheda offline, consultazione di Gas, testi per i clienti, diario): `FATTA`.
- **Fetta 6 — Riserve della review #961-CRM**: `FATTA` (6e9697a7, review #962-CRM APPROVATO).
- **Fetta 7 — Verifica esterna** (https://github.com/Gasss23/Gas/pull/466#issuecomment-7624495312, APPROVATO CON RISERVE): `FATTA`. V-1 MEDIA (PR in conflitto con main) chiusa col merge f7f1b16f di main 0dbb9bc1 (review #963-MERGE-CRM APPROVATO CON RISERVE); V-2 BASSA chiusa con la regola `.gitignore` `deal*.json` nello stesso commit.
- **Fetta 8 — Verdetto del bot su a333ee97** (APPROVATO CON RISERVE): `FATTA` in 4e31d6fe (review #964-CRM APPROVATO CON RISERVE): niente periodi broker di zero giorni, il cambio nel giorno d'arrivo corregge il broker attuale; controllo della cartella di Gas senza maiuscole; «0,00» come zero; nomi dei broker NFKC. Le tre BASSE della #964 sono chiuse in 660bdc08 (review #965-CRM APPROVATO).
- **Fetta 9 — Secondo riallineamento a main 927b3abc** (#463, #451; PR di nuovo in conflitto): `FATTA` (merge e8b95caa, review #966-MERGE-CRM APPROVATO CON RISERVE). Le sue quattro riserve riguardano solo lo stato del progetto e sono sistemate nel commit di fine-task che contiene questo file.
- **Fetta 10 — Secondo giro di verdetti su 14a42075**: `FATTA` in f8ec69f6 (review #967-CRM APPROVATO CON RISERVE). Bot V-1 BASSA: tornare al broker di prima con la data del cambio e lo stesso deal riapre il suo periodo; bot V-2 COSMETICA: descrizione della PR aggiornata. Verifica esterna (https://github.com/Gasss23/Gas/pull/466#issuecomment-7625928253) V-1 BASSA: performance fee al massimo 100%; V-2 BASSA: importo enorme «troppo grande». R-967CRM-1 chiusa nella guida; R-967CRM-2 (solo test) aperta nello stato.
- **Fetta 11 — Terzo riallineamento a main d9816b6a** (#464, #449; PR di nuovo in conflitto): `FATTA` (merge 6bcf8fab, review #968-MERGE-CRM APPROVATO CON RISERVE). R-968MC-1/2 riguardano lo stato e sono sistemate nel commit di fine-task che contiene questo file.
- **Fetta 11b — Quarto riallineamento a main 4e741caf** (#465, solo CLAUDE.md e documenti): `FATTA` in b33292ea; un'altra sessione aveva pushato lo stesso merge (a73acafe), unito senza force-push nel commit che contiene questo file (stato: tenuta la versione del ramo, con «Subito, una volta» in cima a «Da fare sul Mac» come nell'altra); conflitti solo nella bacheca e nello stato, nessun codice, quindi niente review.
- **Fetta 11c — Quinto riallineamento a main 9fa54d9e** (#467: `gas.py`, `modules/memory/store.py`, test del kernel): `FATTA`. Un'altra sessione ha pushato lo stesso merge (e033e606) mentre lo facevo; il mio merge, uguale nei file del motore e nella memoria, è passato dalla review #970-MERGE-CRM (APPROVATO CON RISERVE, §4), poi l'ho annullato e sono passato in avanti a e033e606, senza riscrivere niente. R-970MC-1/2 corrette nello stato nel commit che contiene questo file. Bot su e033e606 APPROVATO CON RISERVE: V-2 COSMETICA (conteggi dei test) corretta nel report e nella descrizione della PR.
- **Fetta 12 — Cifre vere dei deal**: `DEFERITA` — le dà l'operatore (decisione 27).
- **Fetta 13 — Conti su rebate e performance fee, proposte del motore legate alle CPA**: `DEFERITA` — servono lotti e profitti fatti sul broker, oggi non nel CRM.
- Ramo: la PR #459 era chiusa (contenuto su main con la #460); ramo ripartito da main 28332bce e storia vecchia unita con un merge `-s ours` (2eb20419, file invariati), quindi nel §3 compaiono anche i commit della #459, già su main nel contenuto.

---

## §2 GIT DIFF --STAT (sessione)

```
 .claude/agents/memoria_revisore.md |  19 ++
 .gitignore                         |   3 +
 modules/crm/__main__.py            | 163 +++++++++-
 modules/crm/agente.py              |   3 +
 modules/crm/analisi.py             | 169 ++++++++++-
 modules/crm/demo.py                |  37 +++
 modules/crm/scheda.py              |   6 +
 modules/crm/server.py              |  24 ++
 modules/crm/store.py               | 595 ++++++++++++++++++++++++++++++++++++-
 modules/crm/web/app.js             | 136 ++++++++-
 reports/bacheca.md                 |   3 +
 reports/crm/decisioni.md           |   2 +-
 reports/crm/guida.md               |   5 +-
 reports/diff_sessione.md           |  33 +-
 reports/handoff.md                 | n/d
 reports/roadmap.md                 |   2 +-
 reports/stato_progetto.md          |  47 +--
 reports/ultimo_report.md           |  73 +++--
 tests/test_unit_crm.py             | 502 +++++++++++++++++++++++++++++++
```

NB: regola «n/d»: il conteggio di `reports/handoff.md` non si può misurare mentre il file si sta scrivendo, quindi la sua riga dice `n/d` e la riga del totale è tolta. Base: `9fa54d9ec89678b5cd1e37061af65a28269ceddf` (merge-base con main dopo il quinto riallineamento, #467).

## §3 GIT LOG --ONELINE (sessione)

```
e033e606 merge main in #466 (log di sessione: versione del ramo; stato unito a mano, #467 mergiata; memoria: entrambe le parti)
c6c9a5da docs(fine-task): esiti di CI, bot e terza verifica esterna su 8b360d64 nell'handoff; falso rosso del bot in bacheca
8b360d64 Merge del merge di main fatto in parallelo da un'altra sessione (a73acafe) nella PR #466: stato del ramo con «Subito, una volta» in cima a «Da fare sul Mac»; handoff aggiornato
b33292ea Merge di origin/main (4e741caf: #465) nella PR #466: solo documenti, conflitti nella bacheca (unione) e nello stato; handoff e report aggiornati
a73acafe merge main in #466 (stato: PR aperte e Da fare sul Mac uniti a mano; bacheca: entrambe le parti)
a605dfaa docs(fine-task): report della #466 dopo il secondo giro di verdetti e il terzo riallineamento a main; riserve #967 e #968 nello stato
6bcf8fab Merge di origin/main (d9816b6a: #464, #449) nella PR #466: conflitti in .gitignore (unite le due regole), memoria (unione), stato e log di sessione (regola 3); review #968-MERGE-CRM APPROVATO CON RISERVE
f8ec69f6 fix(crm): verdetti su 14a42075 — tornare al broker di prima con la data del cambio riapre il suo periodo (bot V-1), performance fee al massimo 100% e importo enorme «troppo grande» (verifica esterna V-1/V-2)
fcdf5f67 chore(revisore): memoria review #967 — APPROVATO CON RISERVE
2549f377 chore(revisore): memoria review #967 — APPROVATO CON RISERVE
14a42075 docs(fine-task): report della #466 dopo verifica esterna, bot e due riallineamenti a main; riserve #963 e #966 nello stato
e8b95caa Merge di origin/main (927b3abc: #463, #451) nella PR #466: conflitti nei log di sessione (regola 3), nella memoria (unione) e nello stato; review #966-MERGE-CRM APPROVATO CON RISERVE
660bdc08 fix(crm): riserve della review #964 — test del broker attuale con un periodo vecchio di un giorno, lunghezza del nome del broker dopo NFKC, frase della guida sulla correzione
f7fb3576 chore(revisore): memoria review #965 — APPROVATO
4e31d6fe fix(crm): verdetto del bot sulla #466 — niente periodi broker di zero giorni (il cambio nel giorno d'arrivo corregge), cartella di Gas senza maiuscole, «0,00» come zero, nomi dei broker NFKC
5b0724dd chore(revisore): memoria review #964 — APPROVATO CON RISERVE
f7f1b16f Merge di origin/main (0dbb9bc1: #462, #461) nella PR #466: conflitti solo nei log di sessione (regola 3); regola .gitignore deal*.json (verifica esterna #466 V-2); review #963-MERGE-CRM APPROVATO CON RISERVE
a333ee97 docs(fine-task): report della fetta deal per broker (PR #466)
6e9697a7 fix(crm): riserve della review #961 sui deal per broker
454d8e1f chore(revisore): memoria review #962 — APPROVATO
2eb20419 Merge della storia vecchia del ramo (PR #459, chiusa e unita nella #460): file invariati
eeca39b9 feat(crm): deal per broker, broker attuale e storico dei clienti, CPA possibili
c69a6ec8 chore(revisore): memoria review #961 — APPROVATO CON RISERVE
ca38e5e4 docs(stato): verdetto del bot su 5f007aec nella riga della #448 (bot V-1 sulla #459)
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

NB: i commit da `ca38e5e4` a `49ffb0e3` sono della PR #459 (chiusa); il loro contenuto è già su main con la #460 e il merge `2eb20419` non cambia nessun file (albero uguale a `eeca39b9`). `a73acafe` ed `e033e606` sono merge di main (4e741caf e 9fa54d9e) fatti in parallelo da un'altra sessione sullo stesso ramo: il primo è unito in 8b360d64, sul secondo sono passato in avanti; niente riscritto. Il commit che contiene questo file per costruzione non compare in questo log.

## §4 VERDETTO DEL REVISORE (per commit motore)

Commit `eeca39b9` — verdetto integrale della review #961-CRM:

## VERDETTO: APPROVATO CON RISERVE

Review #961-CRM. Diff staged su claude/nifty-galileo-3k7kbm sopra 28332bce: 12 file, +1359/−8, sha256 del diff 3a36aa33, uguale prima e dopo la review. Il working tree non ha modifiche non staged. Le letture obbligatorie (CLAUDE.md, stato_progetto.md, lezioni CRM e recenti della memoria) sono fatte.

**Elementi del diff esaminati**

- `modules/crm/store.py:303` — CHECK di coerenza tipo/cifra di `crm_deal` dentro il DB. Rischio: un deal senza cifra scritto a mano, o un messaggio d'errore illeggibile. Sonda su SQLite 3.53: l'INSERT grezzo viene rifiutato e `_spiega_integrity` traduce bene il messaggio. **ok**
- `modules/crm/store.py:325` — indice unico parziale `idx_crm_cb_attuale` (un solo broker attuale per cliente). Rischio: due broker attuali. L'INSERT grezzo viene rifiutato con «il cliente ha già un broker attuale». **ok**
- `modules/crm/store.py:1607` — `importa_broker_deal`, tutto o niente. Rischio: scrittura a metà (lezione del 17-11). Tutto passa da `_scrivi`, che apre con `BEGIN IMMEDIATE` e su errore fa rollback, quindi le righe del diario non restano. Il mutante «commit dopo ogni broker» viene preso da `tests/test_unit_crm.py:4106`. **ok**
- `modules/crm/store.py:1604` — riga del diario per un deal nuovo: contiene solo gli id e il tipo, nessuna cifra. Il mutante «importo nella descrizione» viene preso. Anche nelle righe dei periodi non ci sono nomi di clienti. **ok**
- `modules/crm/store.py:1737` e `modules/crm/store.py:1768` — controllo che i periodi non si accavallino e `cambia_broker` (prima UPDATE, poi controllo, poi INSERT nella stessa transazione). Rischio: una lettura seguita da una scrittura non atomica. Va bene grazie a BEGIN IMMEDIATE, e il mutante «niente controllo di accavallamento» viene preso. **ok**
- `modules/crm/store.py:1918` — `fotografia()` con le 3 tabelle nuove. Rischio: regressione su un DB già esistente. Sonda: ho creato un DB col codice di main (cliente e servizio) e l'ho aperto col codice nuovo. Risultato: available True, tabelle create, dati intatti, 8 chiavi. Gli errori restano dentro il try e restituiscono None (§9). **ok**
- `modules/crm/analisi.py:506` — `cpa_possibili`, che confronta il deposito minimo solo per le CPA in euro e usa solo interi. Il mutante «solo_clienti_nuovi ignorato» viene preso. **ok**
- `modules/crm/scheda.py:198` — nella scheda offline il broker attuale si ricava da `storico[0]["al"] is None`. **riserva** (R-961CRM-1, sotto)
- `modules/crm/server.py:836` e `modules/crm/server.py:994` — rotte del broker e dei periodi dentro il percorso autenticato, con catch-all §9. Non c'è nessuna rotta per le cifre (`/api/deal` dà 404 nel test). **ok**
- `modules/crm/__main__.py:371` — `voci_da_json`: importi come testo, campi sconosciuti rifiutati, float rifiutati da `parse_importo`. **ok**
- `modules/crm/agente.py:745` — nella scheda letta da Gas compare solo il nome del broker. Il mutante «cifre nell'agente» viene preso da `tests/test_unit_crm.py:4231`. **ok**
- Contesto (file non toccato): `modules/crm/scrittore.py:159` — `contesto` è una lista bianca senza broker né deal, quindi le cifre non arrivano ai testi per i clienti. **ok**
- `modules/crm/web/app.js:748` — il DOM si costruisce solo con `el`/textContent (nessun innerHTML). Con versioni miste la pagina degrada senza rompersi: se il server vecchio serve `app.js` nuovo, la scheda Broker resta vuota e le POST danno 404. Questo l'ho dedotto leggendo il codice, non l'ho provato. **ok**

**Riserve (tutte BASSE o COSMETICHE)**

- **R-961CRM-1 BASSA** — `modules/crm/scheda.py:198` ricava il broker attuale dall'ordinamento e non con `analisi.broker_attuale`. Caso riprodotto: cliente attuale su Alfa dal giorno D, poi con `aggiungi_periodo_broker` si aggiunge Gamma dal D al D (periodo di durata zero, inserito dopo). Ordinando per (dal, id), `storico[0]` diventa Gamma, che è chiuso: la scheda offline non mostra nessun broker, mentre la panoramica dice Alfa. Correzione: usare `analisi.broker_attuale(d, cid)`. Con lo stesso caso la dashboard mostra il periodo chiuso sopra quello «adesso» (cosmetico).
- **R-961CRM-2 BASSA** — la guida (`reports/crm/guida.md:53`) non dice dove mettere il JSON con le cifre. `deal-importa FILE` è accettato, ma nessuna regola di `.gitignore` copre per esempio un `deal.json` nella cartella di Gas: con un `git add -A` finirebbe nel repo pubblico. Proposta: scrivere «solo dallo standard input (heredoc), mai un file nella cartella di Gas», oppure aggiungere una regola a `.gitignore`. Va anche detto che il comando con le cifre non va mai in report, handoff o bacheca.
- COSMETICA: `modules/crm/demo.py:153` ha un `assert` che `cmd_demo` non intercetta (lui prende solo RuntimeError). Scatta solo se il DB demo ha già quei nomi di broker ma nessun cliente né servizio: caso artificiale.
- COSMETICA: i nomi dei broker si confrontano con `COLLATE NOCASE`, che vale solo per l'ASCII (Python usa `casefold`), e gli spazi interni non vengono compattati: «Alfa  Markets» e «Alfa Markets» diventano due broker. Si vede e si corregge dalla dashboard.

**Esiti rifatti sull'indice esportato**

- `tests/test_unit_crm.py`: 237 passed.
- `tests/test_unit_kernel.py`: 1308 PASS, 0 FAIL, exit 0.
- 6 mutanti, tutti presi: commit a metà, solo_clienti_nuovi, cifra nel diario, accavallamento, cifra nella scheda, cifra nell'agente.
- Nel diff ho controllato le cifre: sono tutte di prova o con l'etichetta DEMO, nessuna cifra vera.

**Rischi esplicitamente esclusi**

- Dashboard non provata in un browser (Playwright, iPhone, Safari): non riproducibile qui, mi fido della prova dichiarata dal chiamante.
- Comportamento sul Mac con il servizio `com.gas.crm` ancora col codice vecchio non provato: ho solo ragionato sul codice. Dopo il merge servono `git pull` e il riavvio del CRM: va scritto nel §0 dell'handoff o in «Da fare sul Mac».
- Il percorso reale delle cifre (chat → comando incollato → cronologia della shell sul Mac) non l'ho verificato: è un processo, non codice.

**Note per il chiamante**

- La memoria è registrata con `scripts/commit_memoria_revisore.sh`: nuovo commit **c69a6ec8** sul ramo, sopra 28332bce. Ha toccato solo `.claude/agents/memoria_revisore.md`; il diff staged è rimasto identico (3a36aa33).
- Le due riserve BASSE vanno scritte in `reports/stato_progetto.md`.

---

Commit `6e9697a7` — verdetto integrale della review #962-CRM:

## VERDETTO: APPROVATO

Review #962-CRM, secondo giro della #961-CRM. Il diff staged è su claude/nifty-galileo-3k7kbm sopra 2eb20419: 7 file, +101/−16, sha256 8e1529c4, uguale prima e dopo la review.

**Base verificata.** L'albero del merge `-s ours` 2eb20419 è identico a eeca39b9 (a4cc4c52). La differenza c69a6ec8..eeca39b9 ha sha 3a36aa33, la stessa del diff approvato nella #961, quindi la fetta committata è quella revisionata.

**Elementi del diff esaminati**
- `modules/crm/scheda.py:197` — la scheda offline ora prende il broker dal periodo aperto (`analisi.broker_attuale`), con il nome letto da `d.broker`. Rischio: il periodo di un giorno solo che passava sopra quello attuale. Il test riproduce il mio caso della #961 (Alfa attuale dal 02-11, Gamma dal 02-11 al 02-11 aggiunto dopo) e la scheda mostra «Broker: Alfa». **ok**
- `modules/crm/analisi.py:497` — `storico_broker` mette prima il periodo attuale, poi i periodi chiusi dal più recente. Rischio: ordine sbagliato in dashboard. Il mutante «ordine vecchio» viene preso. **ok**
- `modules/crm/__main__.py:434` — un file dentro la cartella di Gas viene rifiutato prima di leggerlo, sia con percorso relativo sia con percorso assoluto, e un file fuori passa. Rischio: cifre in un file del repo pubblico. Il mutante «senza controllo» viene preso. **ok**
- `modules/crm/store.py:1491` (`_broker_per_nome`) e `modules/crm/store.py:468` (`nome_broker`) — nomi dei broker confrontati con casefold e con gli spazi compattati. Il controllo vale in aggiunta, in rinomina (escluso il broker stesso, `modules/crm/store.py:1532`) e nell'import (`modules/crm/store.py:1680`), sempre dentro `_scrivi` con BEGIN IMMEDIATE, quindi senza finestra di corsa. L'UNIQUE COLLATE NOCASE del DB resta come rete. I mutanti «rinomina senza escluso», «spazi non compattati» e «solo NOCASE» vengono presi. **ok**
- `modules/crm/demo.py:154` — ora c'è `RuntimeError` al posto dell'assert, e `cmd_demo` lo intercetta. **ok**
- `tests/test_unit_crm.py:4274` — il test nuovo copre i quattro punti; dei miei 5 mutanti non ne sopravvive nessuno. **ok**

**Esiti rifatti sull'indice esportato.** `tests/test_unit_crm.py` dà 238 passed. Il kernel non è toccato in questo giro, quindi non l'ho rilanciato: l'ultimo esito è quello della #961, 1308 PASS e 0 FAIL.

**Cosmetiche rimaste (non bloccano, una riga ciascuna)**
- Sul Mac il file system di solito non distingue le maiuscole: un percorso assoluto scritto con maiuscole diverse dalla cartella di Gas (es. `/users/gas/gas/deal.json`) passerebbe il controllo. Non l'ho provato sul Mac. La strada consigliata resta lo standard input.
- I nomi dei broker non passano da NFKC/NFC: una «È» scritta in forma scomposta, o un nome a larghezza piena, farebbe un broker nuovo. La lezione CRM del 18-06 dice di usare NFKC.
- Con Python 3.11, se il file passato è un loop di symlink, `Path.resolve()` solleva RuntimeError, che `except OSError` non prende. Con Python 3.13 (qui) non succede.
- Le cifre incollate con l'heredoc restano nella cronologia di zsh sul Mac: non nel repo, ma è una copia in più oltre alla chat e al DB.

**Rischi esplicitamente esclusi**
- Il controllo della cartella non l'ho provato su macOS (file system che non distingue le maiuscole, percorsi iCloud): qui non si può riprodurre.
- La dashboard non l'ho riprovata nel browser: questo giro non tocca `app.js`.

**Note per il chiamante**
- La memoria è registrata con `scripts/commit_memoria_revisore.sh`: nuovo commit **454d8e1f** sopra 2eb20419, che tocca solo `.claude/agents/memoria_revisore.md`. Il diff staged è rimasto identico (8e1529c4).
- Nel working tree `reports/bacheca.md` e `reports/diff_sessione.md` sono modificati ma NON in staging, quindi fuori da questa review.
- Le riserve R-961CRM-1 e R-961CRM-2 vanno segnate come chiuse in `reports/stato_progetto.md`. Le cosmetiche sopra vanno nelle riserve aperte, in una riga.

---

Merge `f7f1b16f` — verdetto integrale della review #963-MERGE-CRM:

## VERDETTO: APPROVATO CON RISERVE

Review #963-MERGE-CRM: merge in corso di origin/main 0dbb9bc1 (#462, #461) in claude/nifty-galileo-3k7kbm (PR #466). HEAD a333ee97, MERGE_HEAD 0dbb9bc1, merge-base 28332bce. Lo SHA-256 del diff staged (`scripts/hash_diff_staged.sh`) è ffe5acc5…, identico prima e dopo i miei test e dopo la scrittura della memoria.

Letture obbligatorie fatte: CLAUDE.md, reports/stato_progetto.md, la memoria del revisore (in particolare le lezioni sui merge: 1129, 1838, 1911, 1947, 2097, 2120, 2175).

**Integrità del merge (tutto ok)**
- I file toccati dal ramo e quelli toccati da main dalla base sono disgiunti, salvo memoria, roadmap, stato e i tre log di sessione.
- `git diff --cached origin/main -- gas.py modules/backup tests/test_unit_kernel.py tests/test_unit_backup_cifrato.py brains reports/setup_backup_cifrato.md` è vuoto.
- `git diff --cached a333ee97 -- modules/crm tests/test_unit_crm.py reports/diff_sessione.md reports/handoff.md reports/ultimo_report.md reports/crm reports/bacheca.md` è vuoto: regola 3 applicata come dichiarato.
- reports/roadmap.md e la memoria coincidono byte per byte con `git merge-file` a tre vie. Memoria: 2160 + 4 + 16 = 2180 righe; le righe doppie #746/#747 c'erano già su tutti e due i lati.
- reports/stato_progetto.md è il merge-file più 3 ritocchi a mano (intestazione, riga «Mergiate dopo il 10-12», #461/#462 tolte dalle aperte, riga della #466).
- `git ls-files -u` è vuoto, nessun marcatore di conflitto, `--check` pulito.
- Nessuna dipendenza incrociata: modules/crm non importa modules/backup.
- Test rilanciati da me sull'albero unito: `pytest tests/test_unit_crm.py tests/test_unit_backup_cifrato.py` dà 297 passed. `python tests/test_unit_kernel.py` dà «1308 PASS, 0 FAIL», exit 0 (/tmp/claude-0/s/529647849916/scratchpad/kernel_rev963.txt).
- CI: push su main 0dbb9bc1 success. Su a333ee97 verifica-bot success, CI push ancora in corso al momento della lettura.

**Elementi del diff esaminati**
- `.gitignore:79` — nuova regola `deal*.json`, seconda difesa per il file con le cifre dei deal. Rischi esaminati: che nasconda file tracciati, e dove agisce. `git ls-files` non ha nessun file che corrisponde. `git check-ignore -v --no-index` ignora deals.json, deal_esempio.json, modules/crm/deal.json e tests/fixtures/deal_x.json. Su Linux non ignora Deals.json né deal.JSON. Esito: ok, con una cosmetica: senza `/` iniziale la regola vale a ogni profondità, quindi un futuro fixture `tests/…/deal*.json` verrebbe ignorato in silenzio (lezione 226).
- `modules/crm/__main__.py:434` — rifiuto di un file dentro ROOT in `deal-importa`, il primo strato a cui la regola .gitignore si somma. Rischio esaminato: che il merge l'abbia toccato. Il file è identico a HEAD. Esito: ok. Resta il caso delle maiuscole su macOS: il bot sull'head a333ee97 lo classifica BASSA, lo stato lo tiene come COSMETICA.
- `tests/test_unit_crm.py:4316` — test del rifiuto (file dentro la cartella: exit 1; file fuori: exit 0). Rischio esaminato: test perso o cambiato nel merge. Identico a HEAD e passa. Esito: ok.
- `modules/crm/store.py:1783` — controllo dell'accavallamento dei periodi broker (codice del ramo, non toccato dal merge). Rischio esaminato: la V-1 BASSA del bot sull'head a333ee97 è vera? Sì: con `dal < al_r`, un periodo [d,d] non si accavalla con niente. Esito: riserva (R-963-2, non tracciata nello stato).
- Contesto da main (non diff del ramo): `gas.py:6984`, il `return 2` della #461, identico a main. `modules/backup/cifrato.py:279`, la `_copia_provvisorio` della #462, oggetto della V-2 del bot #462.

**Riserve (tutte BASSE, sui documenti; da correggere nello stato, va bene anche nel commit di fine-task di soli report)**
- **R-963-1 BASSA** (terza recidiva di R-924CRM-1 e della lezione 2175). Lo stato non porta i verdetti finali del bot sulle head mergiate: 792e200e per la #461, b3e8235d per la #462. Tutti e due APPROVATO CON RISERVE, letti con `gh api pulls/N/reviews`. Quindi:
  - (a) la riga 76 tiene aperte «R26 #455 V-1/V-2», che la #461 chiude (exit 2, rmtree in T33i/T33j), e la riga 18 dice ancora «exit 1». È la V-1 del bot #461.
  - (b) la riga 97 tiene aperta «bot #452 su a98fb620 V-1», che la #462 chiude. È la V-1 del bot #462.
  - (c) la V-2 BASSA del bot #462 manca del tutto: `_copia_provvisorio` usa O_EXCL con un nome che contiene solo il PID, quindi un provvisorio orfano con un PID riusato fa fallire un backup.
  - (d) manca il «non verificato» del §7 dell'handoff di main (#939): uno script sul Mac che controlla proprio `== 1` ora riceve 2.

  La frase del chiamante «R-939-1 e R-950-1 già chiuse, nulla da portare» guardava solo i report di main. Le riserve del bot stanno solo su GitHub.
- **R-963-2 BASSA** (lezione 1947). Lo stato non porta il verdetto del bot sull'head a333ee97 della #466 stessa:
  - V-1 BASSA: periodi broker [d,d] accettati, anche doppi. `cambia_broker` nel giorno d'arrivo lascia sullo storico il broker sbagliato e `cpa_possibili` esclude per errore la sua CPA «solo clienti nuovi».
  - V-2 BASSA: maiuscole su macOS, oggi scritta COSMETICA nella riga 80.
  - V-3 COSMETICA: «0,00» rifiutato, «1.50» nei lotti.

  La riga 47 cita solo la verifica esterna.
- Cosmetica: la regola `deal*.json` senza `/` vale anche in modules/ e tests/.

**Rischi esplicitamente esclusi**
- Comportamento sul Mac non verificato: file system senza maiuscole, `core.ignorecase` con `Deals.json`, script launchd che leggono il codice d'uscita di `gas backup`. Non riproducibile qui.
- Non ho rifatto la review del codice della #461 e della #462: è arrivato identico a main ed era già revisionato e mergiato (#939, #950, #954, #955, #961-merge, #962-merge). La sua correttezza la do per acquisita.
- Il codice CRM della #466 non l'ho rivisto oltre alle righe citate (review #961/#962-CRM).
- La CI push su a333ee97 era ancora in corso: esito non visto.

**Note operative**
- Memoria: ho aggiunto la riga `#963-MERGE-CRM` e una lezione in coda a /home/user/Gas/.claude/agents/memoria_revisore.md, con lo strumento Edit, solo nel working tree e NON in staging. Non ho lanciato `scripts/commit_memoria_revisore.sh`: con un merge in corso git rifiuta il commit parziale (lezioni 1200 e 2120). Va messa in staging (`git add .claude/agents/memoria_revisore.md`) PRIMA di `bash scripts/segna_review_ok.sh`, altrimenti lo SHA del marcatore non corrisponde. Dopo il `git add` lo SHA del diff staged non sarà più ffe5acc5: è previsto.
- Citazioni per il gate B: dopo il merge, gas.py, modules/backup e i test del kernel escono dal diff di sessione. Le citazioni valide sono `.gitignore:79`, `modules/crm/__main__.py:434`, `tests/test_unit_crm.py:4316` e `modules/crm/store.py:1783`, tutte verificate a HEAD dell'indice.
- Se correggete lo stato PRIMA del commit di merge, il diff staged cambia: serve un nuovo marcatore e quindi un nuovo passaggio del revisore. Correggerlo nel commit di fine-task di soli report non richiede review.

---

Commit `4e31d6fe` — verdetto integrale della review #964-CRM:

## VERDETTO: APPROVATO CON RISERVE

Review #964-CRM. Diff staged su claude/nifty-galileo-3k7kbm (PR #466), sopra f7f1b16f: 4 file, +106/−10. SHA-256 del diff staged 288c899848c0…, uguale prima e dopo la review. Ho letto CLAUDE.md, la parte CRM di reports/stato_progetto.md e la memoria del revisore.

**Prove fatte.** Ho esportato l'indice in una cartella a parte e lì ho lanciato `pytest tests/test_unit_crm.py`: 239 passed. Ho provato 10 mutanti (modifiche apposta per vedere se i test se ne accorgono): 9 muoiono. Sopravvive solo il mutante che toglie l'NFKC dentro `_broker_per_nome`, che serve solo per nomi salvati prima della normalizzazione, e oggi non ce ne sono. Ho fatto anche sonde dirette su atomicità, indice unico, NFKC, forme dello zero e casefold.

### Elementi del diff esaminati
1. `modules/crm/store.py:1781`: rifiuta i periodi chiusi con al == dal. Rischio: un periodo [d,d] che esclude per errore la CPA «solo clienti nuovi». Esito **ok**: il mutante «niente controllo» muore.
2. `modules/crm/store.py:1818`: un cambio di broker nel giorno d'arrivo diventa una correzione del periodo aperto. Esito **ok** su quattro punti:
   - Atomicità: la correzione gira dentro `_scrivi`, con `BEGIN IMMEDIATE` a `modules/crm/store.py:685` e rollback del context manager. Sonda: ho fatto fallire `_evento` con `sqlite3.OperationalError` dopo l'UPDATE. Risultato: errore «database non disponibile», periodo ancora su Alfa.
   - Indice `idx_crm_cb_attuale` (`modules/crm/store.py:326`): l'UPDATE non tocca né `al` né `cliente_id`. Sonda con due correzioni di fila: 1 sola riga aperta, `integrity_check` ok.
   - `escluso=att.id` serve davvero: il mutante che lo toglie muore.
   - L'id restituito (quello del periodo) va bene per `modules/crm/server.py:839`. La dashboard a `modules/crm/web/app.js:817` usa solo «c'è o non c'è». Dopo `carica()` mostra «Adesso su Beta dal …» e uno storico senza il broker sbagliato, quindi l'esito è sensato.
3. `modules/crm/store.py:1854`: `lascia_broker` nel giorno d'arrivo viene rifiutato con un messaggio chiaro. Esito **ok**: il mutante muore.
4. `modules/crm/__main__.py:443`: confronto con casefold sulle parti del percorso. Rischio: rifiutare a torto file fuori dalla cartella. Esito **ok**:
   - `Gasoline/deal.json` risulta fuori: si confrontano le parti, non un prefisso di stringa.
   - `GAS/../deal.json` risulta fuori.
   - Un loop di symlink porta a `dentro=False`, poi la lettura fallisce con OSError, che viene preso, e il comando esce con 1. Niente crash.
   - Il mutante «senza casefold» muore.
5. `modules/crm/__main__.py:371`: le forme dello zero «0,00», «0.00», «€ 0», «00» e lo spazio indivisibile danno 0. `False` e `0.0` si comportano come prima. Esito **ok**: il mutante con la versione vecchia muore.
6. `modules/crm/store.py:475`: NFKC in `nome_broker`. Esito **riserva**, vedi R-964CRM-2.
7. `tests/test_unit_crm.py:4289`: dato del vecchio test cambiato. Esito **riserva**, vedi R-964CRM-1.
8. `reports/crm/guida.md:63`: frase nuova sulla correzione. Esito **riserva**, vedi R-964CRM-3.

### Coerenza col progetto
- Il kernel non è toccato.
- I guardrail (10 iterazioni, `_get_window`, tetto 8k) non sono toccati.
- Wall of Shame: nessuno slicing della history (`pezzi[:len(radice)]` taglia una lista di parti di un percorso, non la cronologia) e nessuna simulazione di tool.
- Errori: ogni ErroreCRM o errore del DB viene tradotto e loggato, niente propaga fino al crash.
- Dati esistenti: le tabelle non sono ancora su main, quindi non c'è niente da migrare. La demo (`modules/crm/demo.py:165`) usa date diverse, quindi non crea periodi di zero giorni.

### Riserve (BASSE)
- **R-964CRM-1 BASSA.** Il test a `tests/test_unit_crm.py:4289` non prende più la regressione R-961CRM-1. Il commento nel test dice il contrario, ed è falso.
  - Prova: il mutante «ordine vecchio `reversed` in `storico_broker` + scheda che legge `storico[0]`» sopravvive a tutti i 239 test.
  - Perché: l'ordine vecchio era DECRESCENTE. Dopo V-1 ogni periodo chiuso inizia prima di quello aperto, quindi l'aperto finisce comunque in testa.
  - Dall'API il caso non si riproduce più, ma da SQL grezzo sì: il CHECK a `modules/crm/store.py:321` è `al >= dal`, e ho provato che un INSERT [d,d] viene accettato.
  - Correzione: nel test inserire il [d,d] di Gamma con sqlite3 diretto, come dato vecchio. Facoltativo: CHECK `al > dal`, visto che la tabella non è ancora su main.
- **R-964CRM-2 BASSA.** A `modules/crm/store.py:475` l'NFKC arriva dopo il controllo di lunghezza NOME_MAX=120 fatto da `_testo`. Provato: 120 volte U+FDFA diventano un nome di 2160 caratteri, che viene salvato. È una recidiva della lezione del 2026-12-06. Correzione: ricontrollare la lunghezza dopo la normalizzazione. Impatto basso: è solo un problema di visualizzazione, e i nomi li scrivono l'operatore o l'agente.
- **R-964CRM-3 BASSA.** La frase a `reports/crm/guida.md:63` («se lo cambi lo stesso giorno in cui l'hai segnato, è una correzione») non corrisponde al codice.
  - La correzione scatta solo se la DATA del cambio è uguale alla data d'arrivo (`modules/crm/store.py:1818`).
  - Caso concreto: l'operatore segna oggi Alfa «dal 01/10», si accorge dell'errore e fa «Cambia broker» lasciando il Dal di default (oggi). Alfa resta nello storico dal 01/10 a oggi e la sua CPA «solo clienti nuovi» resta esclusa: è proprio l'effetto di V-1.
  - Correzione: dire «se come data del cambio metti la stessa data d'arrivo è una correzione; altrimenti togli il periodo sbagliato con ✕».

### Cosmetiche
- `modules/crm/store.py:1823`: `COALESCE` lascia la nota del broker sbagliato sul periodo corretto (provato).
- Se cambia solo il deal, il diario scrive «ora #1 (era #1)».
- `modules/crm/__main__.py:368`: «0 €» ed «EUR 0» vengono rifiutati con un messaggio chiaro (si ferma, non scrive niente).
- Su Linux (il futuro VPS) una cartella sorella `gas` accanto a `Gas` viene rifiutata anche se è un'altra cartella (provato; anche qui si ferma senza scrivere niente).
- Non si può più registrare un conto aperto e chiuso nello stesso giorno: compromesso accettabile.

### Rischi esplicitamente esclusi
- Mac vero non provato (APFS senza maiuscole, nomi di cartella in forma NFD): qui non c'è un Mac. Il test simula con `swapcase` su Linux.
- Dashboard non aperta in un browser: ho letto solo il codice di `modules/crm/web/app.js`.
- Suite del kernel non rilanciata: il kernel non è toccato. Vale l'esito del chiamante su f7f1b16f (1308 PASS, 0 FAIL).
- mypy non è in CI. Sulle righe toccate non dà errori; i 123 errori che segnala sono già presenti altrove.

### Memoria
- Riga `#964-CRM` più 2 lezioni aggiunte a `/home/user/Gas/.claude/agents/memoria_revisore.md` e committate con `scripts/commit_memoria_revisore.sh`: commit 5b0724dd.
- Attenzione: HEAD adesso è 5b0724dd, non più f7f1b16f.
- Il diff staged è intatto (sha256 ancora 288c8998…).
- `reports/stato_progetto.md` risulta modificato ma non in staging: non fa parte di questa review.
- Le tre riserve BASSE vanno portate nello stato.

---

Commit `660bdc08` — verdetto integrale della review #965-CRM:

(Unico ritocco al testo del revisore: tre citazioni scritte `store.py:N` sono completate in `modules/crm/store.py:N`, perché a HEAD il nome corto è ambiguo con `modules/memory/store.py` e il gate B le rifiuta; il revisore parlava del file del CRM.)

## VERDETTO: APPROVATO

Review #965-CRM. Diff staged sul ramo claude/nifty-galileo-3k7kbm (PR #466): 3 file, +14/−5. Lo SHA-256 del diff staged è 6a0c1693…, uguale prima e dopo la review e dopo il salvataggio della memoria. Ho fatto le tre letture obbligatorie: CLAUDE.md, la sezione CRM di stato_progetto.md e la coda di memoria_revisore.md, comprese le lezioni del 2026-12-11 sui test svuotati e sul controllo di lunghezza prima di NFKC.

**Elementi del diff esaminati**

- `tests/test_unit_crm.py:4290`
  - Cosa fa: il periodo di un giorno di Gamma, [2026-11-02, 2026-11-02], entra da SQL grezzo.
  - Rischio esaminato: test ancora vuoto, oppure un INSERT che il database rifiuta.
  - Esito: **ok**.
    - Il CHECK di `modules/crm/store.py:321` (`al >= dal`) accetta il periodo.
    - L'indice unico parziale non c'entra, perché il periodo ha una data di fine.
    - Ho usato l'ordinamento VERO di prima della fix. A eeca39b9 era `reversed(periodi_broker)`, con i periodi letti `ORDER BY cliente_id, dal, id`.
    - Mutante «ordine vecchio»: il test muore.
    - Mutante «ordine vecchio + `storico[0]` nella scheda» (la R-961CRM-1 completa): muore sull'intera suite, con 1 test fallito e 238 passati.
    - Mutante «solo `storico[0]` col nuovo ordine»: equivalente, come atteso. Col nuovo ordine il primo elemento è sempre il periodo aperto.
- `modules/crm/store.py:476`
  - Cosa fa: ricontrolla NOME_MAX (120) sul nome già normalizzato con NFKC.
  - Rischio esaminato: un percorso di scrittura che salta il controllo, un nome vuoto o con caratteri di controllo dopo NFKC, il bordo del limite.
  - Esito: **ok**.
    - Mutante senza il controllo: muore (`test_riserve_bot_466_broker`).
    - Sonda: 6 × U+FDFA (108 caratteri) è accettato; 7 × viene rifiutato in creazione (modules/crm/store.py:1492), rinomina (modules/crm/store.py:1527) e import (modules/crm/store.py:1652).
    - L'import resta tutto o niente: il broker «Zeta», messo prima di quello troppo lungo, non viene salvato.
    - Scansione di tutti i codepoint (Python 3.13, Unicode 15.1): nessuno diventa vuoto o un carattere di controllo dopo NFKC, e l'espansione massima è 18, proprio U+FDFA.
- `reports/crm/guida.md:63`
  - Cosa fa: la frase sul riquadro Broker è allineata al codice.
  - Rischio esaminato: dire una cosa ancora falsa, oppure indicare un rimedio che non si può eseguire.
  - Esito: **ok**.
    - In `modules/crm/store.py:1820` la correzione scatta solo se la data del cambio è uguale alla data d'arrivo (`giorno == att["dal"]`).
    - Il pulsante ✕ c'è su ogni periodo, anche quello attuale (`modules/crm/web/app.js:839`), e `modules/crm/store.py:1888` accetta di togliere anche il periodo aperto. Il rimedio «togli con ✕ e segna quello giusto» si può fare.
- Contesto, file non toccato: `modules/crm/scheda.py:197` usa `analisi.broker_attuale`, quindi la scheda non dipende più dall'ordine.

Esito dei test: CRM **239 passed** sull'indice esportato.

**Note cosmetiche, non bloccanti (nessuna riserva)**
1. Il messaggio nuovo «nome del broker troppo lungo» non ha i due punti che usa `_testo` («nome del broker: troppo lungo»).
2. Il test apre il database con `tmp_path / "crm.db"` invece di `st.db_path` e non chiude la connessione. È lo stesso schema degli altri 3 punti del file, e nessun filtro di warning lo trasforma in errore.
3. La guida non dice un caso: se il cambio è già stato fatto con un'altra data, togliere il periodo sbagliato lascia il broker giusto con inizio dalla data del cambio. Per avere la data d'arrivo giusta va tolto anche quel periodo e il broker va segnato di nuovo.

**Rischi esplicitamente esclusi**
- Suite del kernel non rilanciata: il diff non tocca gas.py né il loop, solo modules/crm, il suo test e la guida.
- Dashboard non provata in un browser vero: ho letto solo il codice di app.js e server.py.
- Nessuna prova sul Mac dell'operatore: la normalizzazione Unicode è stata provata solo su Python 3.13 / Unicode 15.1 di questo ambiente.
- `reports/stato_progetto.md` è modificato nel working tree ma non è in staging, quindi è fuori da questa review.

**Memoria**
- Ho aggiunto in coda a `/home/user/Gas/.claude/agents/memoria_revisore.md` la riga contatore «#965-CRM — 2026-12-11 — APPROVATO — … Nessuna lezione nuova».
- L'ho salvata con `scripts/commit_memoria_revisore.sh` (f7fb3576, «chore(revisore): memoria review #965 — APPROVATO»).
- Il diff staged non è cambiato: 3 file, stesso SHA 6a0c1693.
- Attenzione: HEAD adesso è f7fb3576, non più 4e31d6fe.

I mutanti e la sonda sono in `/tmp/claude-0/s/529647849916/scratchpad/tools/mutanti.py` e `/tmp/claude-0/s/529647849916/scratchpad/tools/sonda.py`. L'indice esportato è in `/tmp/claude-0/s/529647849916/scratchpad/r965`.

---

Merge `e8b95caa` — verdetto integrale della review #966-MERGE-CRM:

## VERDETTO: APPROVATO CON RISERVE

Review #966-MERGE-CRM: secondo merge di origin/main 927b3abc (#463, #451) in claude/nifty-galileo-3k7kbm (PR #466). HEAD 660bdc08, MERGE_HEAD 927b3abc, base 0dbb9bc1. Lo SHA-256 del diff staged è aa1625e2…, uguale prima e dopo i test.

Letture fatte: CLAUDE.md (sez. 1, 5, 8, 10), reports/stato_progetto.md e le lezioni della memoria sui merge. Le ho applicate: R-924CRM-1 (2026-12-11, verdetto finale del bot per ogni PR), unione della memoria (2026-12-10), memoria scritta con Edit durante un merge (2026-12-10), citazioni sui file del ramo (#943).

**Elementi del diff esaminati**
- `modules/crm/agente.py:745` — la scheda di `crm_consulta` ora mostra «Broker attuale». Rischio: che il nome arrivi nel diario, dove #463 ha appena ristretto gli argomenti. Esito: ok. Il diario di `crm_consulta` registra solo `cosa` e l'esito [OK]/[KO]; il file è identico a HEAD.
- `.gitignore:79` — `deal*.json` arriva dal ramo. Rischio: che nasconda file tracciati, anche quelli portati da main. Esito: ok. `git ls-files -ci --exclude-standard` è vuoto e nessun file tracciato corrisponde.
- `tests/test_unit_crm.py:1` — l'indice coincide con HEAD (diff vuoto, come anche `modules/crm`). Rischio: una regressione dovuta all'unione. Esito: ok. Rilanciate nell'albero vero CRM, server e backup cifrato: 330 passed, 2 skipped. Il working tree è rimasto pulito e l'hash invariato.
- `gas.py:3259` (contesto, arriva da main) — `_esito_diario` per `crm_consulta`/`crm_modifica`. Rischio: che #463 abbia toccato il ramo CRM del diario. Esito: ok. Nel diff base→main queste righe sono solo contesto.
- `gas.py:3226` (contesto) — `_riassumi_args` di `crm_consulta`: solo `cosa`, al massimo 20 caratteri. Esito: ok.

**Controllo meccanico del merge**
- A tre vie per blob: i 13 file solo del ramo coincidono con HEAD, i 15 solo di main con MAIN.
- I file toccati dai due lati sono 6:
  - handoff, ultimo_report e diff_sessione: presi da HEAD (regola 3);
  - roadmap: uguale a `git merge-file` pulito;
  - memoria: unione esatta a multiinsieme, nell'ordine, 2186 + 2207 − 2176 = 2217. Il ramo aggiunge 10 righe, main 31, nessuna tolta. I doppioni #746/#747 c'erano già nella base;
  - stato: risolto a mano.
- 0 voci non risolte, 0 marcatori, working tree uguale all'indice.
- `git diff --cached origin/main` su gas.py, modules, brains, scripts, .github, tests, perimetro, hook, settings e .gitignore mostra solo modules/crm (7 file più app.js), tests/test_unit_crm.py e .gitignore.
- `git diff --cached HEAD -- modules/crm tests/test_unit_crm.py .gitignore reports/crm` è vuoto.
- Kernel: 1337 PASS, 0 FAIL sia sull'indice sia su main puro (git archive di 927b3abc). Il ramo non cambia il conteggio.

**Verdetti finali del bot per ogni PR (lezione R-924CRM-1)**
- #463, head c35ad9fd: V-1 COSMETICA, nell'handoff «+28» invece di «+29». Manca nello stato, ma è superata: su main l'handoff della #463 è già stato sostituito da quello della #451. Nessuna azione.
- #451, head 7980e6d1 (bot delle 15:12, merge alle 15:22): V-1 BASSA, V-2 BASSA, V-3 COSMETICA. **Mancano**, vedi R-966MC-1.
- #466, head a333ee97: V-1 e V-2 BASSE, V-3 COSMETICA, chiuse nel codice in 4e31d6fe (review #964-CRM). Nello stato mancano, vedi R-966MC-4.

**Riserve (da registrare in reports/stato_progetto.md)**
- **R-966MC-1 BASSA** (quarta recidiva di R-924CRM-1). Il verdetto finale del bot sulla #451 non è né nello stato unito né in quello di main. Il blocco R5 cita solo la verifica esterna precedente. Da aggiungere al blocco R5 di «Riserve aperte»:
  - V-1 BASSA: `reports/guida_server_netcup.md:167` dice che dopo `systemctl kill -s KILL gas-telegram` «l'allarme che arriva di sicuro è quello dell'uomo morto». È falso: il bot riparte in 30 s e il controllo ogni 15 minuti lo trova attivo. Se OnFailure non scatta, non arriva nulla. Fix (fetta su main): dirlo nella guida e aggiungere la prova dell'uomo morto con `systemctl stop`.
  - V-2 BASSA: il riavvio automatico delle 04:30 non aspetta la fine del giro delle 03:00.
  - V-3 COSMETICA: `test_niente_segreti_negli_script` cerca solo 3 stringhe letterali.
- **R-966MC-2 COSMETICA.** In «Riserve aperte», il blocco R5 della #451 (`reports/stato_progetto.md:78`) sta SOPRA la riga d'intestazione della sezione «Tutte BASSE o COSMETICHE salvo dove è scritto…» (`reports/stato_progetto.md:86`). Nella base, in HEAD e su main quella riga segue subito il titolo. Ora sembra la coda del blocco R5 e in Markdown continua il punto «`PrivateTmp`.». Va spostato il blocco sotto. È superata anche la frase «il bot dà neutral, il merge lo decide l'operatore», perché la PR è mergiata.
- **R-966MC-3 BASSA** (ereditata, ma la frase è stata riscritta in questo merge). «PR aperte» (`reports/stato_progetto.md:46`) non elenca #465 (CLAUDE.md, riepilogo finale, aperta l'11-12 alle 14:26) né #467 (R6, riserve basse della #463, aperta l'11-12 alle 15:26). Le PR aperte verificate via API ora sono #467, #466, #465, #464, #449 e #413.
- **R-966MC-4 BASSA** (la PR stessa). Le righe della #466 (`reports/stato_progetto.md:50` e `reports/stato_progetto.md:95`) sono ferme alla review #962-CRM:
  - mancano le review #963, #964 e #965;
  - mancano il bot su a333ee97 (V-1..V-3, chiuse in 4e31d6fe) e R-964CRM-1..3, chiuse in 660bdc08;
  - le cosmetiche #962 sulle maiuscole e su NFKC risultano aperte ma sono chiuse;
  - mancano le cosmetiche ancora aperte di #964 e #965.
  Si può allineare al fine-task della #466.
- Cosmetica ereditata da main, fuori numerazione: in «Su main» la #458 compare due volte (`reports/stato_progetto.md:23` e `reports/stato_progetto.md:26`).

Il resto dello stato va bene:
- «Su main (927b3abc)»;
- #463 e #451 tra le mergiate, la #451 una volta sola come voce (R-952R5M-1 e R-952R5M-2 risolte);
- §0 e §7 dell'handoff di main portati: decisioni 10, cosmetiche R5, verifica esterna, prove del primo giorno;
- prossimi passi 5 (main) e 6 (ramo), decisione 10 R5 conservata.

**Rischi esclusi (non verificati)**
- La CI GitHub sull'head di merge non è verificata: il merge non è ancora registrato né pushato. Ho rilanciato in locale solo kernel, CRM, server e backup cifrato, non la suite completa della CI (voce, browser, hook).
- Comportamento reale sotto systemd e su Netcup delle unità della #451: non riproducibile qui. L'ho accettato com'è su main, già revisionato (#939–#952-R5).
- La UI della dashboard (`modules/crm/web/app.js`) non è provata in un browser; è identica a HEAD, già revisionata.

**Note per il chiamante**
- La riga contatore #966-MERGE-CRM e una lezione nuova sono in coda a `/home/user/Gas/.claude/agents/memoria_revisore.md`, scritte con Edit e **NON in staging** (stato `MM`, +2 righe nel working tree).
- Non ho lanciato `scripts/commit_memoria_revisore.sh`: con un merge in corso non può funzionare (lezione 2026-12-10).
- Metti in staging la memoria, e le righe di stato per R-966MC-1..4 se le porti in questo stesso merge, PRIMA di `bash scripts/segna_review_ok.sh`, altrimenti lo SHA del marcatore non corrisponde.
- Lezione nuova: in un merge, un blocco spostato da «PR aperte» a «Riserve aperte» va messo dopo la riga d'intestazione della sezione.

---

Commit `f8ec69f6` — verdetto integrale della review #967-CRM:

## VERDETTO: APPROVATO CON RISERVE

**Review #967-CRM**: diff staged su `claude/nifty-galileo-3k7kbm` (PR #466), sopra 14a42075. Tre file, +88/−3. Lo SHA-256 del diff staged è f01c7e5b0ad0a950511323caa3d2d7e2877bd2180a9e5e7a8745d02ffeaeca0d: uguale prima e dopo la review e dopo i due commit della memoria. Nel working tree non c'è niente fuori dallo staging.

Prima della review ho letto CLAUDE.md (sezioni 5, 8, 9 e 10), le parti CRM e #466 di `reports/stato_progetto.md` e le lezioni della memoria su CRM, BEGIN IMMEDIATE e NFKC.

**Elementi del diff esaminati**

- `modules/crm/store.py:1820` — `_riapri` cerca un periodo chiuso dello stesso cliente con stesso broker, stesso deal (`deal_id IS ?`, a modules/crm/store.py:1827) e `al = giorno`, e lo riapre. Rischi esaminati: riapertura a torto, atomicità, indice unico parziale `idx_crm_cb_attuale`. Esito: **ok**.
  - Il DELETE dell'attuale (modules/crm/store.py:1831) viene prima dell'UPDATE. Tre andate e ritorni nello stesso giorno lasciano 0 clienti con più di un periodo aperto, `integrity_check` ok.
  - Ho provato un errore che arriva dopo il DELETE: un periodo vecchio [d,d] inserito da SQL grezzo fa fallire `_controlla_periodo`. Risultato: rollback, periodi ed eventi invariati.
  - Uscita e ritorno sullo stesso broker con un buco di date: il buco resta, nessuna riapertura.
  - Senza broker attuale e con un periodo chiuso dopo quel giorno: errore «si accavallano», niente cambia.
  - Un `lascia_broker` annullato lo stesso giorno riapre il periodo; mi sembra il comportamento giusto.
  - Nel ramo del cambio vero (`giorno > dal`) `_riapri` non viene chiamato. È corretto: l'unico periodo che finisce in `giorno` è quello appena chiuso, salvo vecchi periodi di zero giorni.
- `modules/crm/store.py:1850` e `modules/crm/store.py:1865` — chiamate di `_riapri` nel ramo correzione e nel ramo senza broker attuale. Il controllo delle date sul periodo riaperto (modules/crm/store.py:1832) equivale a quello del percorso normale: il periodo riaperto è il periodo di prima più quello nuovo. Esito: **ok**.
- `modules/crm/store.py:1591` — tetto della performance fee a `PERFORMANCE_FEE_MAX_BP` (modules/crm/store.py:83) dentro `_deal_coerente`. Copre inserimento, `deal-importa` (nuovi e aggiornati) e `aggiorna_deal`; il rebate resta a `BP_MAX`. Esito: **ok**. Effetto collaterale: un deal già salvato sopra il 100% blocca anche la modifica di note/attivo (vedi cosmetiche).
- `modules/crm/store.py:385` — `parse_importo` oltre 24 caratteri ora dice «importo troppo grande: controlla le cifre», lo stesso messaggio del tetto in centesimi (modules/crm/store.py:426). Nessun test esistente confrontava «mancante» con una stringa lunga, l'unico è quello nuovo. Esito: **ok**.
- `tests/test_unit_crm.py:4390` e `tests/test_unit_crm.py:4423` — i due test nuovi. CRM **241 passed** sull'indice esportato. Mutanti: 11 lanciati, 8 morti:
  - morti: niente riapertura nel ramo correzione, niente riapertura senza broker attuale, condizione sul deal tolta, DELETE tolto, evento tolto, tetto della fee tolto, `>` cambiato in `>=`, messaggio «mancante» rimesso;
  - vivi: 3, elencati nelle riserve e nelle cosmetiche.
  - Esito: **riserva** (vedi R-967CRM-2).
- `reports/crm/guida.md:63` — la frase nuova sul ritorno al broker di prima. Esito: **riserva** (vedi R-967CRM-1).
- Contesto, file non toccati: `modules/crm/server.py:839` passa `deal_id` così com'è; `modules/crm/web/app.js:807` fa partire il campo deal da «nessun deal in particolare»; `modules/crm/demo.py:165` non attiva `_riapri` (il periodo di prima è su un altro broker).

**Riserve (tutte BASSE)**

- **R-967CRM-1 BASSA (guida).** La frase a `reports/crm/guida.md:63` («se torni al broker di prima con la data del cambio, il suo periodo si riapre») vale solo se si sceglie lo STESSO deal. La dashboard parte da «nessun deal» e mostra solo i deal attivi (`modules/crm/web/app.js:807`).
  - Sonda: periodo di prima con una CPA, ritorno dalla dashboard senza scegliere il deal. Risultato: storico ancora spezzato, [(1, deal 1, 10-01, 11-20), (1, nessun deal, 11-20, attuale)], e diario «corretto il broker attuale … ora #1 (era #2)».
  - Correzione: scrivere «con lo stesso deal» nella guida. In alternativa (decisione di design) fare in modo che, se il deal non viene scelto, il periodo riaperto tenga il suo deal.
- **R-967CRM-2 BASSA (solo test).** Due mutanti sopravvivono a tutti i 241 test, ma il codice si comporta bene (provato con le sonde):
  - (a) senza `_controlla_periodo` dentro `_riapri` (modules/crm/store.py:1832): il controllo serve, perché senza broker attuale e con un periodo chiuso dopo quel giorno nascerebbe un broker attuale accavallato;
  - (b) `al = ?` cambiato in `al <= ?`: la riapertura passerebbe sopra un buco di date.
  - Correzione: aggiungere al test i due casi negativi.

**Cosmetiche**

- Il mutante «tetto di 24 caratteri tolto» sopravvive, perché `"9"*30` ricade sul tetto in centesimi con lo stesso messaggio. Per provare il tetto di lunghezza serve una stringa lunga ma piccola, es. `"0"*22 + "1,00"`.
- Un testo di 25 o più lettere ora dice «troppo grande» invece di «non valido».
- La nota del periodo tolto da `_riapri` sparisce dal database; il diario registra solo il broker.
- Una performance fee già salvata sopra il 100% (solo da dati vecchi o SQL) blocca `aggiorna_deal` e la reimportazione anche quando si cambiano solo note o attivo. Messaggio chiaro, nessun dato vero ancora inserito.

**Rischi esplicitamente esclusi**

- Dashboard non provata nel browser né via HTTP: le sonde chiamano lo store direttamente.
- Concorrenza vera fra due processi non rifatta: `_scrivi` apre con BEGIN IMMEDIATE (modules/crm/store.py:691), già provato nella review #964. Qui ho provato solo il rollback.
- Niente provato sul Mac.
- Kernel non toccato dal diff, suite del kernel non lanciata.

**Altri controlli**: Wall of Shame non toccato (nessuno slicing della cronologia, nessuna simulazione di tool, modulo CRM). Eccezioni gestite da `_scrivi` (ErroreCRM). Type hint presenti. Coerente con le decisioni 24, 26 e 27 del CRM.

**Memoria**: riga `#967-CRM` più 2 lezioni in coda a `/home/user/Gas/.claude/agents/memoria_revisore.md`. Commit 2549f377, poi fcdf5f67, che corregge la citazione di app.js da :806 a :807; entrambi fatti con `scripts/commit_memoria_revisore.sh`. Il diff staged non è stato toccato (stessi 3 file, stesso hash f01c7e5b…).

File utili:
- `/home/user/Gas/modules/crm/store.py`
- `/home/user/Gas/tests/test_unit_crm.py`
- `/home/user/Gas/reports/crm/guida.md`
- `/home/user/Gas/modules/crm/web/app.js`
- sonde: `/tmp/claude-0/s/529647849916/scratchpad/tools/sonde967.py`
- mutanti: `/tmp/claude-0/s/529647849916/scratchpad/tools/mutanti.py` e `/tmp/claude-0/s/529647849916/scratchpad/tools/mutanti2.py`

---

Merge `6bcf8fab` — verdetto integrale della review #968-MERGE-CRM:

## VERDETTO: APPROVATO CON RISERVE

Review #968-MERGE-CRM. Riguarda il merge staged di origin/main d9816b6a (#464 e #449) nel ramo claude/nifty-galileo-3k7kbm (PR #466): HEAD f8ec69f6, MERGE_HEAD d9816b6a, merge-base 927b3abc. Lo SHA-256 del diff staged è ecf88bca66017c3b6571ba8934b563ec4bbe90aee72210d44003c64e9cad625d, uguale prima e dopo la review. Prima di cominciare ho letto CLAUDE.md (sez. 5, 8, 10), lo stato del progetto (versione dell'indice) e la memoria del revisore, in particolare le lezioni sui merge: regola 3, R-924CRM-1, blocco dopo l'intestazione, confronto dei diff e non dei multiinsiemi.

### Elementi del diff esaminati
- `.gitignore:79`: regola `deal*.json` del ramo. Ho guardato se l'unione perde una delle due regole o nasconde file tracciati. L'unione è esatta: indice−HEAD = solo il blocco di main (riga vuota, commento, `gas_regole.md`) e indice−main = solo le 3 righe del ramo. `git ls-files -ci --exclude-standard` è vuoto e nessun file tracciato corrisponde ai due schemi. Esito: ok.
- `.gitignore:82`: `gas_regole.md` di main. Ho controllato se lo schema senza barra copre anche `gas_regole.example.md`: `git check-ignore` lo lascia fuori, mentre `gas_regole.md`, `deal.json` e `modules/crm/deal.json` risultano ignorati. Il test della cassetta su `.gitignore` passa. Esito: ok.
- `modules/crm/store.py:1820` (`_riapri`, fix della #967) e `modules/crm/__main__.py:434` (`cmd_deal_importa`): ho guardato se il merge tocca il codice CRM già revisionato. `git diff --cached HEAD -- modules/crm tests/test_unit_crm.py` è vuoto e i blob dell'indice sono uguali a HEAD per tutti gli 8 file di modules/crm e per il test. Esito: ok.
- Contesto, file portati da main: `gas.py:619` (`_RE_COMMENTO_HTML`), `gas.py:622` (`leggi_regole_fisse`), `modules/gate/gate.py:174` (prefisso `gas_regole` negato). Ho guardato se c'è un intreccio col CRM. gas.py, modules/gate/gate.py, tests/test_unit_kernel.py e gas_regole.example.md sono uguali a MAIN per blob. `git diff --cached origin/main -- gas.py modules brains scripts .github tests/test_unit_kernel.py` mostra solo gli 8 file di modules/crm (+1127/−6). Il modulo CRM non contiene né `gas_regole` né `regole_fisse`. Esito: ok.
- `reports/stato_progetto.md:79` e `reports/stato_progetto.md:80` (contesto): il blocco R5 sta DOPO «Tutte BASSE…», come vuole la lezione #966. La riga vuota a :96 c'era già su HEAD e su main. Esito: ok.

### Controlli meccanici
- Tre vie per blob sui 26 file: quelli solo di main sono uguali a MAIN, quelli solo del ramo a HEAD, i log di sessione (handoff, ultimo_report, diff_sessione) a HEAD. Nessuna voce non risolta (`ls-files -u` vuoto) e 0 marcatori.
- Roadmap: `git merge-file` a tre vie pulito, rc 0, uguale all'indice.
- Memoria: 2207 + 15 + 13 = 2235. Indice−main = base→HEAD e indice−HEAD = base→main riga per riga, nell'ordine. I soli doppioni sono #746/#747, che c'erano già nella base.
- Suite sull'albero unito (worktree = indice al momento del lancio):
  - kernel `=== RIEPILOGO: 1343 PASS, 0 FAIL ===` rc 0, cioè 1337 del #966 + T122a-f, 6 PASS (/tmp/claude-0/s/529647849916/scratchpad/rev968_kernel.txt);
  - CRM 241 passed;
  - gate 854 passed.
- Sonda sul codice unito: un `gas_regole.md` con `<!-- esempio: aperto` senza chiusura fa restituire a `leggi_regole_fisse` `'# Regole\n## Chi non contattare\n<!-- esempio: aperto\n- rossi@x.it'`.

### Regola 3: verdetti finali delle PR arrivate e righe dello stato
- **#449, head 18999bb9** (bot, APPROVATO CON RISERVE): V-1 BASSA (risposte del forte ai gratuiti con GAS_SOLO_OPUS=0) → `reports/stato_progetto.md:93`. V-2 COSMETICA (diff_sessione) → stessa riga. R-944R6-1/2/3 → :89-91, R-948R6M-2 → :92.
- **#449, verifica esterna del 10-12** (commento sulla PR, giro precedente):
  - V-1 = R-944R6-2 → presente;
  - V-3 = R-944R6-1/3 → presenti;
  - **V-2 BASSA (commento HTML non chiuso) → MANCA** (vedi R-968MC-1);
  - V-4 e V-5 cosmetiche → mancano.
- **#464, head a0e1de73** (bot): V-1 BASSA (stato >100 righe, classificatore), V-2 BASSA (handoff §3/§6 senza fd716857), V-3 COSMETICA (148 righe) → tutte su `reports/stato_progetto.md:94`. Nessun commento di verifica esterna sulla PR.
- **#466, head 14a42075** (bot V-1 BASSA, V-2 COSMETICA descrizione della PR; verifica esterna V-1/V-2 BASSE): chiuse da f8ec69f6 (review #967). Nel worktree, NON in staging, la tua bozza di stato porta già R-967CRM-1 chiusa e R-967CRM-2 aperta.

### Riserve
- **R-968MC-1 BASSA** (regola 3, ereditata dalla #449): la V-2 BASSA della verifica esterna #449 non è nello stato. Un `<!--` non chiuso in `gas_regole.md` fa entrare tutto il testo che segue come regola ad alta autorità. Il codice unito è invariato (`gas.py:619`, regex `<!--.*?-->`) e la sonda sopra lo conferma. Stava solo nel §7 dell'handoff di main, come «C-4 … commento non chiuso» tra le cosmetiche, e questo merge scarta quel file. Manca anche il consiglio della stessa verifica: «prima di scrivere gas_regole.md chiudere ogni `<!--` e lanciare doctor; non spegnere GAS_SOLO_OPUS finché V-1 non è corretta». Da portare nello stato accanto a R-944R6-x, e in «Da fare sul Mac» insieme a «scrivere le regole» (§0 di main; oggi è solo nella roadmap come «⏳ 👤 Le scrive Gas-operatore»).
- **R-968MC-2 BASSA** (report): in «PR aperte» (`reports/stato_progetto.md:47`, «controllato l'11-12») mancano la #468 (claude/backup-cifrato-attivo) e la #469 (claude/bot-nessun-finding), che risultano aperte su GitHub adesso.
- COSMETICA: `reports/stato_progetto.md:30` chiude la voce #451 con un punto fermo a metà elenco, seguita da #464 «;» e da #449 «.».

### Cosa non ho verificato
- Il comportamento sul Mac (installa.sh del CRM, `deal-importa` con le cifre vere) e la CI sullo SHA del merge: qui non si riproducono, e il commit di merge non esiste ancora.
- I test con download HF: il proxy blocca huggingface.co, quindi non sono girati qui.
- Le modifiche NON in staging che trovi nel worktree (reports/stato_progetto.md, ultimo_report.md, diff_sessione.md, reports/crm/guida.md con il segnaposto `__MERGE3__`): non fanno parte di questa review. Le ho solo lette per capire dove arrivano le riserve #967.
- Il contenuto CRM della PR: già revisionato nelle review #961-#967, qui ho controllato solo che il merge non lo cambi.

### Note per te
- Memoria: ho scritto con Edit la riga `#968-MERGE-CRM` e una lezione in coda a `/home/user/Gas/.claude/agents/memoria_revisore.md`, che ora ha 2237 righe. Il file è **NON in staging** (git status `MM`) e NON ho lanciato `commit_memoria_revisore.sh`, perché il merge è in corso. Mettilo tu in staging PRIMA di `segna_review_ok.sh`.
- Hash: lo SHA-256 copre l'intero diff staged, report compresi. Se metti in staging anche le modifiche ai report del worktree prima di segnare il marcatore, l'hash cambia rispetto a ecf88bca… e quello della sola memoria. Tienile fuori dal commit di merge, oppure fai rivedere il nuovo diff staged.

### Review #970-MERGE-CRM (merge di main 9fa54d9e, #467) — verdetto integrale

Nota: il verdetto è sul mio merge in staging (HEAD c6c9a5da + 9fa54d9e). Sul ramo un'altra sessione aveva già pushato lo stesso merge (e033e606). I file del motore e la memoria di e033e606 hanno blob uguali al mio indice; l'unica differenza era `reports/stato_progetto.md`. Quindi ho annullato il mio merge e sono passato in avanti a e033e606. Lo stato l'ho riportato alla versione revisionata, con R-970MC-1/2 corrette, nel commit di fine-task che contiene questo file. Le righe citate dello stato si riferiscono al mio indice: dopo la correzione di R-970MC-1, dalla riga 25 in giù sono più avanti di una.

## VERDETTO: APPROVATO CON RISERVE

Review #970-MERGE-CRM: il merge, ancora in staging, di origin/main 9fa54d9e (solo la #467) in claude/nifty-galileo-3k7kbm (PR #466). HEAD c6c9a5da, base 4e741caf. Lo sha256 del diff in staging è 3d46ab44…46bf8 (5 file, +269/−49): era questo all'inizio ed è ancora questo dopo la mia modifica alla memoria, che non è in staging. Prima della review ho letto CLAUDE.md, reports/stato_progetto.md e la memoria (lezioni di dicembre sui merge, R-924CRM-1).

**Elementi del diff esaminati**

1. `modules/crm/server.py:290` — la conversione di un lead in cliente CRM chiama `mem.update_stato_contatto(contatto_id, "chiuso", prossima_azione=…)`. Rischio: la #467 ha cambiato la firma e l'UPDATE della funzione. `non_fidato` è passato per parola chiave con default False. `CASE WHEN 0 THEN 1 ELSE non_fidato END` conserva un segno già messo. È il percorso dell'operatore, quindi è giusto che non metta il segno. Il ramo non tocca quel punto. Esito: ok.
2. `tests/test_unit_crm.py:842` — il test `test_r803_1_conversione_lead_tracciata_e_unica` copre proprio quel percorso, col MemoryStore di main. Ho anche controllato `tests/test_unit_crm.py:823`: `upsert_contatto`/`update_stato_contatto` sono chiamati in modo compatibile. Ho lanciato la suite CRM nell'albero vero (working tree uguale all'indice, controllato): 241 passed. Esito: ok.
3. `gas.py:127` (`_campo_pin`), `gas.py:5346` (`_trova_contatto_per_id`), `gas.py:6634` (flag `_scrittura_lead_non_fidata`) — punto (1) della richiesta. Il blob di gas.py nell'indice è bf370ad1, uguale a MERGE_HEAD e al working tree. Nessuna funzione usata dal CRM (`_env_flag`, `_DOTENV_*`, `_carica_dotenv`, `registra_uso_claude_cli`) è fra quelle cambiate dalla #467. Esito: ok.
4. `modules/memory/store.py:867` e `modules/memory/store.py:898` — il segno «non fidato» scritto nella stessa transazione e nello stesso UPDATE. Blob nell'indice 93e5028f, uguale a main. `tests/test_unit_kernel.py:15585` (T124i): blob 0f4575d0, uguale a main. Kernel sull'indice esportato: 1357 PASS, 0 FAIL, exit 0. Esito: ok.
5. `.claude/agents/memoria_revisore.md:2244` — punto (2), unione della memoria. Righe: base 2220, HEAD 2237, main 2227, indice 2244 (= 2237 + 2227 − 2220). Controllo per ordine: righe indice−main = base→HEAD (+17/−0) e righe indice−HEAD = base→main (+7/−0). Nessun marcatore di conflitto; `git diff --cached --check` pulito. Le tre righe ripetute (#746 e #747 della chat M3, una lezione del 10-11) c'erano già in base, HEAD e main: il merge non le ha introdotte. Esito: ok.
6. `reports/stato_progetto.md:33` e `reports/stato_progetto.md:97` — punto (3), la #467 tra le mergiate e le sue riserve. Esito: ok.
   - Ho letto via API la review del bot sull'head finale della #467 (6742d4dc): APPROVATO CON RISERVE, V-1 BASSA e V-2 COSMETICA. Sono tutte e due a :97.
   - Verifiche esterne della #467 (commenti sulla PR):
     - su 259f9d8c: V-2 e V-3 BASSE sono a :119, punti (1) e (2). V-1 MEDIA è chiusa col merge. V-4 COSMETICA è superata (l'handoff della #467 è stato sostituito).
     - su 732104c1: V-1 BASSA (U+FFFC) e V-3 COSMETICA sono a :119. V-2 BASSA è chiusa a 6742d4dc (il bot dice «§2 … memoria 7: VERO»).
   - Il §7 dell'handoff di main è tutto nella voce «R6 pin-campi».
   - PR aperte controllate via API: #470, #469, #468, #466, #413, coi rami giusti; la voce #470 è a `reports/stato_progetto.md:50`.
   - La riga #449 di main, che viene dalla #969-CN, equivale a quella del ramo che è stata tolta: nessun contenuto perso.
7. `reports/stato_progetto.md:24` — **riserva R-970MC-1 (BASSA)**: in «Su main» manca la **#458 (5ff8b57e)**. La base aveva due varianti della stessa voce (righe 23 e 26). HEAD ha tolto la prima, main la seconda. Il merge a tre vie le toglie entrambe fuori dalle zone in conflitto: l'ho rifatto con `git merge-file` e il risultato è lo stesso. Ora la #458 compare solo in «Da fare sul Mac» (:129). Correzione: rimettere una riga `- #458 (5ff8b57e) R-412-1: le parole vuote non entrano nella ricerca della memoria;` dopo la #444 (:24). Conviene farlo nel commit di soli documenti di fine-task, dopo il commit del merge: lo stato è fuori dal perimetro, quindi non serve review. Se invece la si fa prima di chiudere il merge, il diff in staging cambia e servono un nuovo verdetto e un nuovo marcatore.
8. `reports/stato_progetto.md:96` — **riserva R-970MC-2 (COSMETICA)**: la voce R-968MC-1 dice «non spegnere `GAS_SOLO_OPUS` finché la V-1 qui sotto non è corretta». Con la risoluzione, però, la V-1 della #449 (bot su 18999bb9) è passata sopra, a `reports/stato_progetto.md:90`. Va scritto «qui sopra» oppure «la V-1 del bot sulla #449».

**Punto (4), dati personali e cifre dei deal**: nel diff in staging nessuna cifra (€, %, USD), nessuna email o telefono vero. Le uniche email sono finte (`…@esempio.it`), nei test T124i e T124l di main. Lo stato parla dei deal solo in generale.

**Tabella R-924CRM-1** (PR arrivate con questo main)

| PR | Bot sull'head finale | Riga di stato |
|---|---|---|
| #467 | 6742d4dc: V-1 BASSA, V-2 COSMETICA | `reports/stato_progetto.md:97` (sì) |
| #466 (questa PR) | riserve invariate rispetto a HEAD | `reports/stato_progetto.md:107` (sì) |

Log di sessione tenuti «ours» per la regola 3 (diff_sessione, handoff, ultimo_report): i blob sono uguali a HEAD. Nel prossimo fine-task l'handoff deve riportare questo merge (§3) e questo verdetto (§4).

**Cosa NON ho verificato**
- La CI sullo SHA del merge: il commit non esiste ancora.
- La concorrenza su `_scrittura_lead_non_fidata`, che è uno stato dell'istanza (il bot l'ha dichiarata «non verificata» sulla #467). Ho guardato solo il server voce, che è a thread singolo (`modules/voice/server.py:72`). Il bot Telegram non l'ho guardato: è codice di main già revisionato nella catena #965–#969-CN, fuori dal perimetro di questo merge.
- La CI già oltre le 100 righe dello stato (159 righe; V-2 del bot sulla #467): è un problema che c'era già.

**Memoria**: in fondo a `/home/user/Gas/.claude/agents/memoria_revisore.md` ho aggiunto la riga contatore `#970-MERGE-CRM — 2026-12-11 — APPROVATO CON RISERVE — …` e una lezione nuova: un doppione a testo diverso nella base, tolto in copie diverse dai due lati, sparisce del tutto; si scopre solo controllando i numeri di PR sezione per sezione. Le due righe sono nel working tree, NON in staging. `scripts/commit_memoria_revisore.sh` non l'ho lanciato: con un merge in corso git rifiuta il commit parziale, e il gate blocca i comandi che contengono quella parola. Per la lezione del 2026-12-10 va messa in staging da te, PRIMA di `bash scripts/segna_review_ok.sh`.

## §5 DELTA TEST DEL MOTORE

`gas.py` non toccato dal ramo (arriva solo da main coi merge). `tests/test_unit_crm.py`: 228 → 241 test (13 nuovi), `241 passed` (pytest, locale, su f8ec69f6 e sull'albero unito con la #467). I conteggi 237/238/239 dentro i verdetti #961-#965 sono quelli dei commit di quei giri (verifica esterna su 14a42075, V-3). Suite del kernel sull'albero unito con la #467 (uguale a e033e606 nei file del motore; il conteggio cresce per i test arrivati da main, non per il ramo):

```
=== RIEPILOGO: 1357 PASS, 0 FAIL ===
```

## §6 STATO CI

Run sul ramo al momento della scrittura (`gh api repos/Gasss23/Gas/actions/runs?branch=claude/nifty-galileo-3k7kbm`):

```
48816101141 verifica-bot 14a42075 completed success pull_request_target
48816098679 CI 14a42075 completed success push
48807934285 verifica-bot a333ee97 completed success pull_request_target
48807925470 verifica-bot a333ee97 completed skipped pull_request_target
48807919858 CI a333ee97 completed success push
48807380302 verifica-bot 6e9697a7 completed skipped pull_request_target
48807331948 CI 6e9697a7 completed failure push
48806466555 CI 2eb20419 completed failure push
```

Mappatura commit → run:
- `14a42075` (fine-task precedente): CI 48816098679 success (unit-suite e handoff-check); verifica-bot 48816101141 success, verdetto testuale APPROVATO CON RISERVE (V-1 BASSA chiusa in f8ec69f6, V-2 COSMETICA chiusa aggiornando la descrizione della PR).
- `a333ee97`: CI success; verifica-bot success, verdetto APPROVATO CON RISERVE (V-1/V-2 BASSE, V-3 COSMETICA, chiuse in 4e31d6fe).
- `6e9697a7` e `2eb20419`: CI failure solo nel job handoff-check (handoff di quei commit ancora quello della sessione prima); unit-suite success. Superati dai fine-task successivi, verdi.
- `2549f377`, `fcdf5f67`, `f8ec69f6`, `6bcf8fab`, `a605dfaa` (fine-task, pushati insieme): run su a605dfaa in corso alla scrittura dell'handoff.
- `b33292ea`, `a73acafe`: pushati insieme a `8b360d64`.
- `8b360d64`: CI success (unit-suite e handoff-check); verifica-bot **failure** «APPROVATO CON RISERVE senza finding elencati: verdetto incoerente» (https://github.com/Gasss23/Gas/pull/466#pullrequestreview-6302346460). Il verdetto testuale non trova difetti; l'unica riserva è procedurale (check ancora in corso quando ha letto). È un falso rosso del classificatore del bot, definitivo su quello SHA: per questo il commit che contiene questo file (solo documenti) dà al bot uno SHA nuovo.
- `c6c9a5da` (commit di soli documenti per avere uno SHA nuovo dopo il falso rosso): CI 48825101925 ancora in corso e verifica-bot annullata (sostituiti dal push di e033e606).
- `e033e606` (merge di main 9fa54d9e, pushato da un'altra sessione): CI 48825255938 in corso alla scrittura; verifica-bot 48825275769 success, verdetto testuale APPROVATO CON RISERVE (V-1 BASSA: CI non finita quando ha letto; V-2 COSMETICA: conteggi dei test nella descrizione e nel report, corretti).
- Commit che contiene questo file: run non ancora disponibile alla scrittura dell'handoff.

## §7 RISERVE APERTE

- Chiuse in questa sessione: R-961CRM-1/2; verifica esterna su a333ee97 V-1 MEDIA e V-2 BASSA; bot su a333ee97 V-1/V-2/V-3; R-964CRM-1/2/3; bot su 14a42075 V-1 BASSA e V-2 COSMETICA; verifica esterna su 14a42075 V-1/V-2 BASSE; R-967CRM-1; R-963-1/2, R-966MC-1/2/3/4, R-968MC-1/2, R-970MC-1/2 (stato del progetto, commit di fine-task che contiene questo file); bot su e033e606 V-2 COSMETICA (report e descrizione della PR).
- Verifica esterna su 8b360d64 (https://github.com/Gasss23/Gas/pull/466#issuecomment-7626899647): APPROVATO CON RISERVE. V-1 BASSA (CI non ancora completa quando ha letto: ora unit-suite e handoff-check sono verdi, vedi §6); V-2 COSMETICA (riga «n/d» dell'handoff, per regola).
- Aperta, BASSA solo test: R-967CRM-2 (due casi negativi di `_riapri` senza test; codice giusto alle sonde).
- Aperte, COSMETICHE (in `reports/stato_progetto.md`): verifica esterna su 14a42075 V-3/V-4; cifre incollate nella cronologia di zsh del Mac; `deal*.json` in ogni cartella; nota del periodo sbagliato e diario «ora #N (era #N)»; «0 €» rifiutato; cartella sorella `gas` rifiutata su Linux; niente conto aperto e chiuso nello stesso giorno; nota tolta da `_riapri`; performance fee vecchia oltre il 100% che blocca la modifica; testo lungo «troppo grande»; messaggio «troppo lungo» senza due punti.
- Fuori dal CRM, portate nello stato da questo ramo: bot #462 V-2 BASSA; bot #451 V-1/V-2 BASSE; «non verificato» della #461; bot #449 V-1 BASSA e verifica esterna #449 V-2 BASSA (R-968MC-1, con la riga in «Da fare sul Mac»); bot #464 sui documenti; bot #467 sull'head 6742d4dc V-1 BASSA e V-2 COSMETICA.

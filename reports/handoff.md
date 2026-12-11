# HANDOFF — Dossier di fine sessione

**Sessione:** 2026-12-11 — CRM: deal per broker (chat CRM, PR #466)

---

## §0 DECISIONI UMANE RICHIESTE

1. Merge della PR #466 (https://github.com/Gasss23/Gas/pull/466), secondo la regola di CLAUDE.md §10.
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
- **Fetta 7 — Cifre vere dei deal**: `DEFERITA` — le dà l'operatore (decisione 27).
- **Fetta 8 — Conti su rebate e performance fee, proposte del motore legate alle CPA**: `DEFERITA` — servono lotti e profitti fatti sul broker, oggi non nel CRM.
- Ramo: la PR #459 era chiusa (contenuto su main con la #460); ramo ripartito da main 28332bce e storia vecchia unita con un merge `-s ours` (2eb20419, file invariati), quindi nel §3 compaiono anche i commit della #459, già su main nel contenuto.

---

## §2 GIT DIFF --STAT (sessione)

```
 .claude/agents/memoria_revisore.md |   4 +++
 modules/crm/__main__.py            | 152 ++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++--
 modules/crm/agente.py              |   3 +++
 modules/crm/analisi.py             | 169 +++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++-
 modules/crm/demo.py                |  37 +++++++++++++++++++++++++
 modules/crm/scheda.py              |   6 +++++
 modules/crm/server.py              |  24 +++++++++++++++++
 modules/crm/store.py               | 531 ++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++
 modules/crm/web/app.js             | 136 ++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++--
 reports/bacheca.md                 |   1 +
 reports/crm/decisioni.md           |   2 +-
 reports/crm/guida.md               |   5 +++-
 reports/diff_sessione.md           |  18 +++++++++----
 reports/handoff.md                 | n/d
 reports/roadmap.md                 |   2 +-
 reports/stato_progetto.md          |   9 ++++---
 reports/ultimo_report.md           |  46 ++++++++++++++++++++-----------
 tests/test_unit_crm.py             | 385 ++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++
```

NB: regola «n/d»: il conteggio di `reports/handoff.md` non si può misurare mentre il file si sta scrivendo, quindi la sua riga dice `n/d` e la riga del totale è tolta. Base: `28332bce469b1df1adb7aec81505a3b2ed9f440a`.

## §3 GIT LOG --ONELINE (sessione)

```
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

NB: i commit da `ca38e5e4` a `49ffb0e3` sono della PR #459 (chiusa); il loro contenuto è già su main con la #460 e il merge `2eb20419` non cambia nessun file (albero uguale a `eeca39b9`).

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

## §5 DELTA TEST DEL MOTORE

`gas.py` non toccato. `tests/test_unit_crm.py`: 228 → 238 test (10 nuovi), `238 passed` (pytest, locale, su 6e9697a7). Suite del kernel invariata nei file, rilanciata sulla fetta (eeca39b9):

```
=== RIEPILOGO: 1308 PASS, 0 FAIL ===
```

## §6 STATO CI

Run sul ramo al momento della scrittura (`gh api repos/Gasss23/Gas/actions/runs?branch=claude/nifty-galileo-3k7kbm`):

```
48807380302 verifica-bot 6e9697a7 completed skipped pull_request_target
48807331948 CI 6e9697a7 in_progress null push
48806466555 CI 2eb20419 in_progress null push
48597709372 verifica-bot ca38e5e4 completed success pull_request_target
48597700083 CI ca38e5e4 completed success push
48597097953 verifica-bot e6d22dc9 completed success pull_request_target
```

Mappatura commit → run:
- `6e9697a7`: CI 48807331948 in corso alla scrittura; verifica-bot saltato (PR senza etichetta `verifica` a quel momento).
- `2eb20419` (merge, albero uguale a `eeca39b9`): CI 48806466555 in corso alla scrittura.
- `454d8e1f`, `eeca39b9`, `c69a6ec8`: nessuna run su questi SHA (pushati insieme alla testa del loro push).
- Commit della #459 (`ca38e5e4` … `49ffb0e3`): run della sessione del 10-12 (ca38e5e4: CI success, verifica-bot success).
- Commit di fine-task che contiene questo file: run non ancora disponibile alla scrittura dell'handoff.

## §7 RISERVE APERTE

- R-961CRM-1 e R-961CRM-2 (BASSE): chiuse in `6e9697a7` (review #962-CRM APPROVATO).
- Cosmetiche della review #962-CRM (in `reports/stato_progetto.md`): controllo della cartella di Gas sensibile alle maiuscole sul Mac; nomi dei broker senza NFKC; `Path.resolve()` con loop di symlink su Python 3.11; cifre incollate nella cronologia di zsh.

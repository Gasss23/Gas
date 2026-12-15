# HANDOFF — Dossier di fine sessione

**Sessione:** 2026-12-14 e 15 — Backup cifrato R4 attivo e provato sul Mac; Mac aggiornato a main e servizi riavviati (solo documenti). Ramo `claude/backup-cifrato-attivo`; BASE = main d1297918, unito nel ramo con 9f173c7a.

---

## §0 DECISIONI UMANE RICHIESTE

1. Merge della PR #468 (https://github.com/Gasss23/Gas/pull/468). Numero e URL da `gh pr list --head claude/backup-cifrato-attivo --base main --json number,url`. Il 15-12, visto il verdetto su 57fae2d5 con una sola nota cosmetica, l'operatore ha scritto «mergia 468»: l'agente la mergia con CI verde, nessun conflitto e nessuna ALTA o MEDIA nel verdetto nuovo; altrimenti torna a chiedere.
2. Firma dei comandi: prima della PR con la chiave pubblica serve la decisione 1 di `reports/stato_progetto.md` (regola «Restrict updates» su main).

---

## §1 SCOPE & ESITO FETTE

- **Fetta 1 — Backup cifrato sul Mac** (operatore, guidato in chat, 11-12): `FATTA`. Password nel Portachiavi; backup `gas-20261211-164658.dmg` e `gas-20261211-165021.dmg`, entrambi `[OK]`; il primo aperto col doppio clic e la password del gestore.
- **Fetta 2 — Prova del ripristino col Portachiavi vero** (11-12): `FATTA`. `.env` e `.gas_history.json` identici agli originali (sha256); `.gas_memory.db` con quick_check ok e le stesse righe in ogni tabella.
- **Fetta 3 — Mac aggiornato e servizi riavviati** (richiesta dell'operatore): `FATTA`.
  - `~/Gas` portato a main con `git pull --ff-only` l'11-12 (6486c86c) e il 14-12 (3135c8a9, con #474, #473, #470, #472 e #469).
  - CRM, server voce e ascolto riavviati. Il Mac si è riavviato il 12-12: per launchd quei tre erano in funzione dal 14-12 alle 13:57 (non è provato che siano ripartiti subito dopo il riavvio), il bot Telegram era spento. Il 14-12 alle 15:21 tutti e quattro riavviati dall'agente col codice della #472.
  - 15-12: il Mac si è riavviato verso le 13:04 e il bot Telegram era spento. Alle 18:01 `~/Gas` portato a 36049507 (#475, #476, #478), server voce e ascolto riavviati; alle 18:13 a d1297918 (#477, solo il comando del backup, nessun riavvio); bot Telegram riacceso dall'agente in una finestra di Terminal.app (non più nella scheda del terminale dell'app, che si chiude con la chat).
  - `GAS_RICHIESTE_AUTORI` non aggiunta (serve solo a F5); modello italiano della parola non attivato (scelta dell'operatore).
- **Fetta 4 — Stato, roadmap e guida**: `FATTA`. Le righe sulla #466 sono uguali a quelle della PR #471 della chat CRM.
- **Fetta 5 — Merge di main 6486c86c nel ramo** (dfe690eb): `FATTA`. Regola 3. Review #971-R4-merge APPROVATO CON RISERVE; riserve chiuse (§7).
- **Fetta 6 — Merge di main b3bb7b13 nel ramo** (0128848d, la #474): `FATTA`. Regola 3. Review #972-R4-merge APPROVATO CON RISERVE; riserve chiuse o registrate (§7).
- **Fetta 7 — Merge di main 8a107ed3 nel ramo** (3a3cbeb8, la #473): `FATTA`. Regola 3. Review #975-R4-merge (PR #468) APPROVATO CON RISERVE, una COSMETICA chiusa. La #473 non cambia codice che gira sul Mac.
- **Fetta 8 — Merge di main f9650465 nel ramo** (6f714165, la #470): `FATTA`. Regola 3. Review #977-R4-merge APPROVATO CON RISERVE; riserve chiuse o registrate (§7). Il backup vero sul Mac è di prima della #470: il salvataggio di `gas_regole.md` è provato solo dai test.
- **Fetta 9 — Merge di main 3135c8a9 nel ramo** (640b7f89, la #472 e la #469): `FATTA`. Regola 3. Review #978-R4-merge APPROVATO CON RISERVE; riserve chiuse o registrate (§7). Controllato anche il merge 3a4eaa77 della #469, che non aveva una review.
- **Fetta 10 — Merge di main a7daa949 nel ramo** (8e72a173, la #471, solo documenti): `FATTA`. Regola 3. Nessun file del perimetro: revisore non richiesto. Le voci di riserve di #469 e #472 arrivate dalla #471 erano doppie: tenute quelle del ramo, completate con la V-3 COSMETICA del bot su 05e31774.
- **Fetta 11 — Merge di main 36049507 nel ramo** (ec5b1f3e, #475, #476 e #478): `FATTA`. Regola 3. Review #982-R4-merge APPROVATO CON RISERVE; riserve in §7. Le voci delle riserve di #469 e #472 sono quelle di main, aggiornate da #475 e #476, con in coda i verdetti finali che mancavano (#469, #472, #476); voce nuova per la #478. Riserve #982 chiuse nel commit dopo.
- **Fetta 12 — Merge di main d1297918 nel ramo** (9f173c7a, la #477, riserve del backup cifrato): `FATTA`. Regola 3. Review #985-R4-merge APPROVATO CON RISERVE; riserve in §7.
- **Fetta 13 — Riserve del bot**: `FATTA`. Su 57fae2d5 (check verde, CI verde, nessun conflitto): V-1 COSMETICA, il titolo «Mergiate il 10-12» raccoglieva PR del 14 e del 15-12; ora è «Mergiate dal 10 al 15-12». Poi #478 e #477 sono entrate in main e la PR è tornata in conflitto (fette 11 e 12). Su b92a4894 (check verde, CI verde, nessun conflitto): V-1 BASSA (una cosmetica della #469 persa nello stato), V-2 e V-3 COSMETICHE (esempio superato in bacheca, uno SHA mancante nel §6); corrette. Su 1aa284cb (check verde): V-1 COSMETICA, nella cronologia dell'intestazione dello stato si perdeva il merge della #466; corretta. Su ca3fae3f: BOCCIATO solo per il conflitto, V-1 MEDIA (la #472 mergiata 82 secondi dopo il push) e V-2 BASSA (#472 tra le aperte), chiuse da 640b7f89. Su b4d84074: APPROVATO senza note, CI verde, ma PR in conflitto per la #470 appena mergiata. Su 323f3fbb (check verde): V-1 BASSA, scritto come fatto che i servizi fossero ripartiti da soli dopo il riavvio del 12-12; corretta nello stato, qui e in `reports/ultimo_report.md`. Su 62925c5f: V-1 MEDIA (conflitto con main per la #474) e V-2 BASSA (#474 tra le aperte), chiuse da 0128848d. V-1 MEDIA su 6f5d7dd4 (il Mac non aveva la #467 e «Da fare sul Mac» non lo diceva) chiusa nei fatti e nello stato. Chiuse anche le note BASSE e COSMETICHE su 1a81c9f5, 67949974 e 1a9de0f2.

---

## §2 GIT DIFF --STAT (sessione)

```
 .claude/agents/memoria_revisore.md |  18 ++++++++++++
 reports/bacheca.md                 |   5 ++--
 reports/diff_sessione.md           |  28 +++++++------------
 reports/handoff.md                 |  n/d
 reports/roadmap.md                 |   2 +-
 reports/setup_backup_cifrato.md    |   4 +--
 reports/stato_progetto.md          |  79 ++++++++++++++++++++++++++++-------------------------
 reports/ultimo_report.md           |  61 +++++++++++++++++++++++++----------------
```

NB: regola «n/d»: il conteggio di `reports/handoff.md` non si può misurare mentre il file si sta scrivendo. Per questo la sua riga dice `n/d` e la riga del totale è tolta. Gli altri conteggi vengono da `git -c core.quotePath=false diff --cached --stat=400 d1297918b5d3ff523e427fede44484be3506a3ea` (BASE = merge-base con origin/main), lanciato coi report in stage.

## §3 GIT LOG --ONELINE (sessione)

```
d0baf0e5 docs(stato): riserve #985-R4-merge (due bot Telegram alle 18:13, verdetto finale del bot sulla #477, #480 tra le aperte, titolo di «Su main»)
5db77ca4 chore(revisore): memoria review #985 — APPROVATO CON RISERVE
9f173c7a Merge di origin/main d1297918 (#477) nel ramo del backup cifrato (#468): stato unito a mano (regola 3), review #985-R4-merge
809d3112 docs(stato): riserve #982-R4-merge chiuse (forme ancora bloccanti della frase, #479 tra le aperte, installatori del 15-12, verifica esterna #478, riga di T74b5)
deeca0f8 chore(revisore): memoria review #982 — APPROVATO CON RISERVE
ec5b1f3e Merge di origin/main 36049507 (#475, #476, #478) nel ramo del backup cifrato (#468): stato unito a mano (regola 3), review #982-R4-merge
57fae2d5 docs(fine-task): report e handoff con le ultime note del bot su b92a4894 chiuse (PR #468)
f7a92936 docs(stato): ultime note del bot su b92a4894 corrette (cosmetica della #469, esempio superato in bacheca)
b92a4894 docs(fine-task): backup cifrato R4 attivo, main a7daa949 unito (#471) — report e handoff (PR #468)
8e72a173 Merge di origin/main (a7daa949, #471, solo documenti) nel ramo del backup cifrato (#468): stato unito a mano (regola 3)
1aa284cb docs(fine-task): backup cifrato R4 attivo, main 3135c8a9 unito (#472, #469) — report e handoff (PR #468)
6a46818f docs(stato): riserve #978-R4-merge chiuse o registrate; in bacheca chiuse le notizie della #469 e della #473
e829aadb chore(revisore): memoria review #978 — APPROVATO CON RISERVE
640b7f89 Merge di origin/main (3135c8a9, #472 e #469) nel ramo del backup cifrato (#468): stato unito a mano (regola 3)
ca3fae3f docs(fine-task): backup cifrato R4 attivo, main f9650465 unito (#470) — report e handoff (PR #468)
a89affb4 docs(stato): riserve #977-R4-merge chiuse o registrate; guida e roadmap citano le regole fisse nel backup
0f1c9712 chore(revisore): memoria review #977 — APPROVATO CON RISERVE
6f714165 Merge di origin/main (f9650465, #470) nel ramo del backup cifrato (#468): stato unito a mano (regola 3)
b4d84074 docs(fine-task): backup cifrato R4 attivo, main 8a107ed3 unito — V-1 del bot su 323f3fbb chiusa (PR #468)
688f602d docs(stato): riserva #975-R4-merge chiusa, note finali della #473 nello stato
a5c722b8 chore(revisore): memoria review #975 — APPROVATO CON RISERVE
3a3cbeb8 Merge di origin/main (8a107ed3, #473) nel ramo del backup cifrato (#468): stato unito a mano (regola 3)
323f3fbb docs(fine-task): backup cifrato R4 attivo, Mac a main b3bb7b13 — conflitto con la #474 chiuso (PR #468)
7656b7b2 docs(stato): riserve #972-R4-merge chiuse, verifica esterna della #474 nello stato, bacheca col Mac a b3bb7b13
204c095a chore(revisore): memoria review #972 — APPROVATO CON RISERVE
0128848d Merge di origin/main (b3bb7b13, #474) nel ramo del backup cifrato (#468): stato unito a mano (regola 3)
62925c5f docs(fine-task): backup cifrato R4 attivo, Mac a main 6486c86c — V-1 MEDIA del bot su 6f5d7dd4 chiusa (PR #468)
e86e4c53 docs(stato): riserve #971-R4-merge chiuse, PR aperte ricontrollate, bot Telegram riacceso; notizia in bacheca
874e1819 chore(revisore): memoria review #971 — APPROVATO CON RISERVE
dfe690eb Merge di origin/main (6486c86c, #466) nel ramo del backup cifrato (#468): stato unito a mano (regola 3)
6f5d7dd4 docs(fine-task): Mac aggiornato a main e servizi riavviati; riserve del bot su 1a9de0f2 chiuse (PR #468)
a89e2bc6 docs(stato): Mac aggiornato a main e servizi riavviati, bot Telegram acceso; #467 con SHA (riserve del bot su 1a9de0f2)
1a9de0f2 merge main in #468 (log di sessione: versione del ramo; stato unito a mano, #467 mergiata)
febef706 docs(fine-task): backup cifrato R4 attivo e provato — ripristino vero, riserve del bot su 67949974 chiuse (PR #468)
c68adf2f docs(backup): ripristino vero riuscito; secondo backup e #465 nello stato (riserve del bot su 67949974)
67949974 Merge remote-tracking branch 'origin/main' into tmp-468
1c868105 docs(fine-task): backup cifrato R4 attivo — riserve del bot su 1a81c9f5 chiuse (PR #468)
edb14743 docs(backup): roadmap, stato e guida dicono che il primo backup vero è fatto (V-1, V-2 del bot sulla #468)
1a81c9f5 docs(fine-task): backup cifrato R4 attivo sul Mac — report e handoff (PR #468)
87139b1e docs(stato): backup cifrato R4 attivo sul Mac (password nel Portachiavi, primo backup aperto dall'operatore)
```

NB: il commit di fine-task che contiene questo file non compare in questo log, per costruzione. 67949974 e 1a9de0f2 sono merge di main fatti da un'altra sessione. I commit delle PR #466, #474, #473, #470, #472, #469, #471, #475, #476, #478 e #477 non compaiono: sono già in main.

## §4 VERDETTO DEL REVISORE (per commit motore)

Nessun diff motore rispetto a main: il diff di sessione tocca solo `reports/` e la memoria del revisore (fuori dal perimetro). Sette merge di main portavano nel ramo codice identico a main, quindi sono passati dal revisore; gli ultimi due sono ec5b1f3e (#475, #476 e #478, review #982-R4-merge) e 9f173c7a (#477, review #985-R4-merge). Il merge 8e72a173 (la #471) porta solo `reports/`: nessun diff motore, revisore non richiesto.

### Merge dfe690eb (#466) — verdetto integrale della review #971-R4-merge

## VERDETTO: APPROVATO CON RISERVE

Review #971-R4-merge. È il merge in corso di origin/main 6486c86c, che porta la #466 (CRM: deal per broker), nel ramo `claude/backup-cifrato-attivo` (PR #468). HEAD è 6f5d7dd4, la base 9fa54d9e. Lo sha256 del diff staged è 46c08fb8: uguale prima e dopo i test e dopo la scrittura della memoria.

Prima ho letto CLAUDE.md, `reports/stato_progetto.md` e le lezioni della memoria sui merge. Le lezioni applicate: confronto a tre vie per blob; ogni numero di PR controllato sezione per sezione; §7 dell'handoff scartato riconfrontato; citazioni dei file presenti a HEAD.

**Elementi del diff esaminati**
- `modules/crm/store.py:1820` — `_riapri`, codice della #466 arrivato da main. Rischio esaminato: che il merge lo alteri. Il blob dell'indice è uguale a origin/main e l'albero è uguale all'indice; la suite CRM dà 241 passed. R-967CRM-2, che riguarda proprio questa funzione, resta aperta in `reports/stato_progetto.md:108`. Esito: ok.
- `modules/crm/__main__.py:469` — docstring di `descrivi_deal` («stessa forma in Terminale e dashboard»). Rischio esaminato: che il verdetto finale del bot sulla #466 (head 9021d848, letto dal check-run) sia tracciato. V-2 COSMETICA (questa docstring) e V-3 COSMETICA (`modules/crm/analisi.py:455`, `vista_broker`) non sono in questo stato: li porta la #471. Esito: riserva cosmetica.
- `.gitignore:79` — regola `deal*.json`. Rischio esaminato: che si perda o nasconda file tracciati. Il file è uguale a main. Esito: ok.
- `tests/test_unit_crm.py:4390` — test della riapertura del periodo. Uguale a main, compreso nei 241 passed. Esito: ok.
- Controllo 1 della richiesta. `git diff --cached --stat origin/main` mostra solo 6 file di reports/: roadmap, setup_backup_cifrato, stato_progetto, handoff, ultimo_report, diff_sessione. Confronto a tre vie per blob:
  - uguali a MAIN i 13 file della sola main: `modules/crm/` (8 file), `tests/test_unit_crm.py`, `.gitignore`, memoria del revisore, bacheca, `reports/crm/decisioni.md`, `reports/crm/guida.md`;
  - uguali a HEAD `reports/setup_backup_cifrato.md` e i 3 log di sessione;
  - roadmap identica a `git merge-file`, pulita;
  - 0 voci non risolte, 0 marcatori di conflitto.
- Controllo 2: `reports/stato_progetto.md` confrontato con `git merge-file`, che dà 4 conflitti.
  - Fuori dai conflitti l'indice è uguale all'unione automatica.
  - I conflitti sono risolti come dichiarato: intestazione con le due voci; #466 (6486c86c) a `reports/stato_progetto.md:35` (`gh pr view 466`: MERGED alle 16:50:51Z, merge commit 6486c86c); #466 tolta dalle aperte e aggiunta a `reports/stato_progetto.md:50`; «Subito, una volta» tolta; «Regole fisse (#449)» tenuta; `reports/stato_progetto.md:131` ridotta alle cifre dei deal; voci F5 e voce prese dal ramo; `reports/stato_progetto.md:148` aggiornata.
  - Ogni #N e ogni SHA di base, HEAD e main è presente nell'indice, con due eccezioni. #400 manca: la voce è chiusa (sondato, `GAS_ASCOLTO_SOGLIA_INTERRUZIONE` non è nel `.env`). Mancano anche #961, #968, #970, 8b360d64 ed e033e606, che erano nella riga #466 delle aperte. La #471 fa la stessa cosa. Le loro riserve sono nella riga `reports/stato_progetto.md:108` oppure chiuse: la V-1 della verifica su 8b360d64 è chiusa dalla CI verde, la V-2 è cosmetica.
  - Il §0 e il §7 dell'handoff di main, che il merge scarta, sono coperti dallo stato.
- Fatti sul Mac verificati qui, in sola lettura:
  - `~/Gas` è su main a 6486c86c, con la memoria del revisore modificata in locale come dichiarato;
  - CRM, server voce, ascolto e bot Telegram sono partiti fra le 17:52:38 e le 17:52:47 (`ps -o lstart`; il bot gira con `caffeinate`);
  - `gas_regole.md` non c'è e `chiave_comandi.pub` contiene solo commenti: le due voci «da fare» corrispondenti sono vere.
  - La V-1 MEDIA del bot su 6f5d7dd4 è chiusa nei fatti.

**Riserve**
- **R-971R4M-1 BASSA.** Con la voce «Subito, una volta» tolta restano due frasi appese.
  - `reports/stato_progetto.md:121` dice «#442 V-3 (… vedi «Da fare sul Mac»)», ma quella voce non esiste più e la V-3 è risolta dal pull e dai riavvii delle 17:52.
  - `reports/stato_progetto.md:36` dice ancora «Dopo il merge della #442: riavviare bot, voce e CRM sul Mac».
  - È lo stesso tipo di incoerenza fra stato e Mac della V-1 MEDIA del bot: correggere prima del push.
- **R-971R4M-2 BASSA.** La #466 risulta mergiata a `reports/stato_progetto.md:35` e `reports/stato_progetto.md:50`, ma `reports/stato_progetto.md:42` dice «nella PR #466 (aperta, …)» e `reports/stato_progetto.md:157` dice «merge della #466». Sono frasi ereditate da main. La #471 le corregge: conviene copiarne le righe identiche, così il merge successivo fra le due PR resta pulito.
- **R-971R4M-3 BASSA.** `reports/stato_progetto.md:137` chiede di cancellare `~/Gas-ripristino-20261211-171531`, ma alle 17:55 la cartella non è più nella home (`ls`: No such file). Il Cestino non l'ho potuto leggere (Operation not permitted, permessi di macOS). Bisogna chiedere all'operatore e riscrivere la voce con ciò che resta davvero, per esempio «svuotare il Cestino»: dentro c'è il `.env` in chiaro.
- **Cosmetiche:**
  - `reports/stato_progetto.md:8` dice «Su main (9fa54d9e…)» ma elenca anche la #466 (6486c86c);
  - la #471 (aperta alle 17:51:46) manca da «PR aperte», benché `reports/stato_progetto.md:50` dica «Elenco controllato su GitHub»;
  - il verdetto finale del bot sulla #466 (9021d848: V-1 BASSA sulla CI, V-2 e V-3 COSMETICHE) oggi sta solo nella #471. Non si perde: lo porta chi mergia per secondo.

**Contraddizioni con la #471.** Nessun fatto contraddittorio, salvo uno: la #471 tiene ancora «Subito, una volta» e «#466 mergiata: `git pull`, poi `installa.sh`» come cose da fare, mentre qui risultano fatte, ed è vero. Chi mergia per secondo deve tenere la versione di questo ramo per «Da fare sul Mac» e «Fatti sul Mac». Conviene scriverlo in bacheca.

**Rischi esclusi**
- Il contenuto del Cestino non l'ho verificato (permessi di macOS).
- Del bot Telegram ho visto solo che il processo esiste, non che risponda.
- Non ho rilanciato la suite del kernel: gas.py e i test del kernel sono uguali in HEAD, main e indice.
- Il giro di notte con il codice nuovo non l'ho provato.

**Memoria.** Ho scritto in coda a `/Users/gas/Gas/.claude/worktrees/r4-fix/.claude/agents/memoria_revisore.md` la riga «#971-R4-merge» e una lezione nuova: quando si toglie una voce «Da fare» perché fatta, cercare nel file i rimandi a quella voce e le frasi gemelle, e sondare sul Mac i fatti dichiarati. Il file risulta MM: la riga sta nell'albero di lavoro, NON in staging, e non l'ho committata come richiesto. Durante un merge `git commit -o` non funzionerebbe comunque. Lo sha256 del diff staged è rimasto 46c08fb8.

### Merge 0128848d (#474) — verdetto integrale della review #972-R4-merge

## VERDETTO: APPROVATO CON RISERVE

Review #972-R4-merge — 2026-12-14. Merge in corso di origin/main b3bb7b13 (sola PR #474) in `claude/backup-cifrato-attivo` (PR #468), HEAD 62925c5f, base 6486c86c. Lo sha256 di `git diff --cached` è 68c639ed6c64ad370ada860687b5821d77a5f353ddd93851fbb44a87cd49c0d4, uguale prima e dopo la review. Nessun blocco: il merge si può committare. Restano 2 riserve BASSE sui documenti, da correggere nel fine-task, 1 COSMETICA e 1 BASSA preesistente fuori dal diff.

**Dichiarazioni, provate una per una**
1. Codice uguale a main: VERO. `modules/telegram/bot.py` (blob 3a7f83c6) e `tests/test_unit_telegram_voce.py` (blob 0181b941) sono gli stessi di MERGE_HEAD. Anche `modules/`, `tests/`, `gas.py`, `brains/`, `scripts/`, `.github/`, gli hook, `settings.json` e `CLAUDE.md` non hanno differenze da main. Rispetto a main cambiano solo 7 file di `reports/` e la memoria del revisore.
2. Memoria del revisore: VERO. È l'unione esatta dei due lati, senza righe perse, aggiunte o doppie. Le righe #965/#966/#967-RETE vengono prima della #971. Anche roadmap e bacheca sono unioni esatte.
3. Log di sessione nella versione del ramo: VERO, come vuole la regola 3. La base vecchia non la conto. La parte «riportare prima le riserve dell'altro lato» è rispettata solo in parte: vedi R-972R4M-1.
4. Stato risolto a mano: VERO, con le riserve sotto. Nessun marcatore di conflitto e nessun identificativo R-xxx perso. I numeri di PR e gli SHA assenti sono solo quelli già spiegati nella #971. L'elenco «PR aperte» coincide con GitHub (#413, #468-#473).
5. Riserve della #971 chiuse in e86e4c53: VERO per R-971R4M-1, R-971R4M-2, R-971R4M-3 e per le cosmetiche. Non restano frasi appese né la #466 data per aperta.

**Elementi esaminati**
- `modules/telegram/bot.py:105` — `_FiltroRete`, il filtro che tace le ripetizioni degli avvisi di rete di `getUpdates`. Rischio: che il merge alteri la versione approvata nella #967-RETE o taccia anche gli errori 4xx e gli altri metodi. Esito: ok, blob identico a main.
- `modules/telegram/bot.py:668` — `_rete_tornata()` chiamata dopo una risposta valida. Rischio: posizione spostata dal merge, con righe «di nuovo raggiungibile» false. Esito: ok, sta dopo il controllo su `resp`.
- `tests/test_unit_telegram_voce.py:700` — test sul sorgente del giro, citato nello stato come V-1 BASSA del bot. Rischio: citazione sbagliata. Esito: ok, la riga è giusta.
- `reports/stato_progetto.md:112` — riserve della #474. Rischio: riserve perse nello scambio dei log. Esito: riserva R-972R4M-1. Le tre del bot sono riportate fedelmente, quelle della verifica esterna mancano.
- `reports/stato_progetto.md:153` — fatti sul Mac. Rischio: affermazioni non vere. Esito: ok con una cosmetica. Dal Mac: `~/Gas` è a b3bb7b13; il bot è partito il 14-12 alle 14:17:28, dopo il merge delle 14:15, in una sola istanza; le tre righe locali della memoria ci sono ancora; `~/Gas-ripristino-20261211-171531` non è nella home.
- `reports/bacheca.md:23` — notizia del 14-12. Rischio: contraddice lo stato. Esito: riserva R-972R4M-2.

**Riserve**
- **R-972R4M-1 (BASSA)** — La verifica esterna della #474 non è nello stato, né nel §7 dell'handoff di main. È un commento sulla PR del 13-12, su 35314194: APPROVATO CON RISERVE.
  - V-1 BASSA: il §6 dell'handoff contiene un errore 403 e le run di un altro commit.
  - V-2 COSMETICA: al tetto di 50 avvisi si azzera anche il conteggio dei taciuti.
  - V-3 COSMETICA: filtro senza try, già tracciata.
  - V-4 COSMETICA: sono taciuti anche i timeout normali.
  - Correzione: una frase in `reports/stato_progetto.md:112`. In `reports/stato_progetto.md:36` scrivere «riserve» al posto di «cosmetica», perché due sono BASSE.
- **R-972R4M-2 (BASSA)** — `reports/bacheca.md:23` dice ancora «Il Mac è a main 6486c86c dall'11-12» e chiede alle altre chat di tenere la versione della #468. Dalle 14:15 del 14-12 il Mac è a b3bb7b13, come dice `reports/stato_progetto.md:37`. La riga esiste solo in questo ramo: va corretta prima che arrivi su main.
- **R-972R4M-3 (COSMETICA)** — `reports/stato_progetto.md:153` dice che dopo il riavvio del 12-12 voce, ascolto e CRM «sono ripartiti da soli». Per launchd sono tutti e tre al primo avvio (`runs = 1`, mai usciti), partito il 14-12 alle 13:57:27. Quindi dal riavvio delle 12:26 del 12-12 fino a quell'ora probabilmente erano fermi. Proposta: aggiungere «(in funzione dal 14-12, 13:57)».
- **R-972R4M-4 (BASSA, preesistente, fuori da questo diff)** — La fixture ermetica `tests/test_unit_notte.py:27` non toglie `GAS_CLAUDE_CLI`. Se la suite parte da una shell del Mac che ha quella variabile, `tests/test_unit_notte.py:2416` chiama davvero `claude -p` e fallisce. Correzione: aggiungere `GAS_CLAUDE_CLI` al `delenv` della fixture, in una fetta tecnica. Da registrare nello stato.

**Test**
- Suite voce del bot e suite della notte, sull'indice esportato e con ambiente vuoto (`env -i`, HOME usa e getta): 359 passed.

**Effetto collaterale di questa review, da riferire all'operatore**
- Il mio primo lancio dei test ha ereditato l'ambiente della shell, che contiene le variabili vere di Gas.
- È partita una chiamata vera a `claude -p` sull'abbonamento: circa 7.700 token in ingresso e 168 in uscita, prompt di prova «p» e contatti finti.
- È quella che ho visto nel log del test fallito. La differenza di durata tra i due lanci è compatibile con una sola chiamata, ma non ho una prova che sia stata l'unica.
- In quel test l'invio su Telegram è finto e nella suite della notte il trasporto è bloccato. Non ho trovato file modificati in `~/Gas` né nelle cartelle di configurazione controllate.
- Ho aggiunto una lezione in memoria: lanciare sempre le suite con `env -i`.

**Rischi esplicitamente esclusi (non verificati)**
- Suite completa del kernel non lanciata: il codice è identico a main e `unit-suite` era verde su 35314194. Non ho guardato la CI su b3bb7b13.
- Bot vero con la rete staccata sul Mac: non provato.
- Contenuto del Cestino (non leggibile) e validità del backup: non ricontrollati. Ho visto solo che la voce nel Portachiavi c'è.
- Report del fine-task: non valutati, perché vanno riscritti dopo questo commit.

**Memoria**: riga #972-R4-merge e 1 lezione aggiunte solo nell'albero di lavoro, in `/Users/gas/Gas/.claude/worktrees/r4-fix/.claude/agents/memoria_revisore.md`. Come richiesto non ho committato (nemmeno con `commit_memoria_revisore.sh`), non ho cambiato lo stage e non ho riavviato servizi.

### Merge 3a3cbeb8 (#473) — verdetto integrale della review #975-R4-merge (PR #468)

## VERDETTO: APPROVATO CON RISERVE

Review #975-R4-merge (PR #468): merge in corso di origin/main 8a107ed3 (sola #473) in `claude/backup-cifrato-attivo`, HEAD 323f3fbb, base b3bb7b13. Sha256 di `git diff --cached` = 4acf8e6d, uguale prima e dopo la review. Letture obbligatorie fatte: CLAUDE.md, `reports/stato_progetto.md`, memoria del revisore. C'è una sola riserva, COSMETICA: il commit del merge si può fare.

**Elementi del diff esaminati**
- `.github/workflows/verifica-bot.yml:149` — punto nuovo del prompt del bot, portato da main. Rischio esaminato: una versione diversa da quella già revisionata, o un'iniezione. Il blob è identico a main (162779e3), lo YAML è valido e non ci sono espressioni `${{ }}` nuove. **ok**
- `tests/test_unit_verifica_bot.py:1386` e `tests/test_unit_verifica_bot.py:1683` — i due test della #473. Rischio esaminato: file alterato nel merge. Blob identico a main (7b49d8a8). **ok**
- `tests/dati_verifica_bot/verdetto_466_8b360d64.txt:21` — fixture nuovo, blob identico a main (0baa4ec5). **ok**
- `reports/bacheca.md:23` e `reports/bacheca.md:24` — le due notizie in conflitto. Rischio esaminato: una notizia persa o fuori ordine. Ci sono tutte e due, la più nuova in cima, e nessun'altra riga è persa o doppia. Quella del ramo cambia solo in «a b3bb7b13 (#474)», che è giusto. **ok**
- `reports/stato_progetto.md:37` e `reports/stato_progetto.md:52` — #473 fra le mergiate e tolta dalle aperte. Confrontato con GitHub: #473 MERGED il 14-12 alle 13:28:33Z con 8a107ed3; aperte #413, #468, #469, #470, #471, #472, uguali all'elenco. **ok**
- `reports/stato_progetto.md:117` — riserve della #473. Il testo di main è tenuto parola per parola. Il bot sulla testa finale d14180ae (V-1 e V-2 BASSE) è riportato in modo fedele al suo verdetto. **ok**, con la riserva R-975R4A-1.
- `reports/stato_progetto.md:155` — V-1 BASSA del bot su 323f3fbb. Sondato sul Mac:
  - avvio del Mac il 12-12 alle 12:26:42;
  - voce, ascolto e CRM con `runs = 1`, partiti il 14-12 alle 13:57:27;
  - bot Telegram dalle 14:17:28;
  - `~/Gas` a b3bb7b13.

  La frase nuova dice solo quello che è provato. **ok**

**Le cinque dichiarazioni**
1. VERA: workflow, test e fixture uguali a main. Rispetto a main il diff tocca solo `reports/` e la memoria del revisore.
2. VERA: la memoria è il blob del merge automatico (94b88a8d). L'unione è esatta, senza righe perse o doppie.
3. VERA.
4. VERA: i tre log di sessione sono quelli del ramo. Le riserve aperte dell'handoff scartato sono già nello stato; la sua decisione umana (merge della #473) è superata.
5. VERA: dello stato del ramo non manca nessun R-xxx, #N o SHA. Di main mancano solo quelli già accettati nella #971 (#400 e la riga «aperta» della #466).

**Controllo in più**: il bot aveva segnalato che il merge d14180ae della #473 non era passato da una review. L'ho controllato ora. Ogni file è uguale al ramo o a main, tranne la memoria (unione esatta) e lo stato, uniti nel merge. Dello stato unito non ho riletto il testo. Si può scrivere nello stato accanto alla V-1.

**Suite** (indice esportato, `env -i`, HOME usa e getta, niente `claude -p`):
- verifica_bot + gasmerge: 1002 passed, 1 skipped;
- gasmerge + handoff_check + esecutore + gate: 1146 passed, 1 skipped.

Il test saltato è sempre lo stesso: APFS rifiuta i nomi di file non UTF-8.

**Riserve**
- **R-975R4A-1 COSMETICA**: manca nello stato una V-2 COSMETICA che il bot aveva dato alla #473 sul commit e2aa619d. Dice che `tests/test_unit_verifica_bot.py:1695` approva un testo che contiene ancora il blocco «RISERVA (motivo del «con riserve»)». Il bot non l'ha ripetuta su d14180ae, ma non è corretta. Fix: una frase in `reports/stato_progetto.md:117`, nel fine-task.

**Note, non riserve**
- La sigla #975-R4-merge esiste già sul ramo della #470 (`claude/backup-gas-regole`), per un'altra review. Al merge delle due PR ci saranno due righe con la stessa sigla: nei report scrivere sempre «#975-R4-merge (PR #468)». Nella riga di memoria la PR è indicata, e l'id R-975R4A-1 è diverso dai R-975R4M-1/2 della #470.
- L'handoff della #473 dava come non verificabile l'effetto del prompt nuovo. I primi due giri del bot partiti dopo il merge (#470 su 963815f9, #472 su 1edb9486) mettono `unit-suite` in corso in NON VERIFICATO e danno «CON RISERVE» con finding V-n veri, come voluto. Si può aggiungere nello stato.
- La frase «ripartiti da soli» resta in `reports/handoff.md` e `reports/ultimo_report.md`, da correggere nel fine-task come dichiarato.

**Rischi esclusi (non verificati)**
- La CI di main su 8a107ed3 era ancora in corso. L'albero è però identico a quello di d14180ae, che ha `unit-suite` e `handoff-check` verdi.
- La suite del kernel non è stata rilanciata: tra main e indice cambiano solo `reports/` e la memoria.
- Perché i servizi non siano partiti tra il 12-12 e il 14-12 non è stato indagato.
- Il Cestino del Mac non è stato controllato.

**Memoria**: riga #975-R4-merge e due lezioni scritte solo nell'albero di lavoro di `/Users/gas/Gas/.claude/worktrees/r4-fix/.claude/agents/memoria_revisore.md`. Non sono in stage né committate, perché il merge è in corso e così era chiesto: vanno aggiunte nel commit dopo il merge.
- Lezione 1: raccogliere le riserve da tutti i verdetti del bot su una PR, non solo dall'ultimo.
- Lezione 2: cercare la sigla della review sui rami remoti prima di usarla.

### Merge 6f714165 (#470) — verdetto integrale della review #977-R4-merge (PR #468)

## VERDETTO: APPROVATO CON RISERVE

Review #977-R4-merge (PR #468): merge in corso di origin/main f9650465 (sola #470) in `claude/backup-cifrato-attivo`, HEAD b4d84074, base 8a107ed3. Lo sha256 di `git diff --cached` è 25e3b9f1…, uguale prima e dopo la review. Le riserve riguardano solo documenti e stato: due BASSE e due COSMETICHE, nessuna blocca il commit.

**Letture fatte:** CLAUDE.md (§5 in particolare), `reports/stato_progetto.md` per intero, la coda della mia memoria, `reports/lavoro_parallelo.md`.

### Le tue dichiarazioni

1. **Codice identico a main: VERO.** `modules/backup/cifrato.py` (blob 803b0ff0) e `tests/test_unit_backup_cifrato.py` (81559371) sono quelli di MERGE_HEAD. Rispetto a main cambiano solo `reports/` e la memoria.
2. **Memoria: VERO.** È l'unione esatta, con la parte di main prima. Nessuna riga persa; le 3 righe doppie c'erano già nella base. L'ordine non è «per numero» come dice la regola 3, come nei merge precedenti.
3. **Guida: VERO.** Coincide byte per byte col merge automatico.
4. **Log di sessione: VERO.** I tre file sono quelli del ramo. Come concordato, la base vecchia non è un finding.
5. **Stato: VERO.** I conflitti erano 6. Di main manca solo l'id R-975R4M-1, ma il suo contenuto c'è (`reports/stato_progetto.md:122`), più `#400`, già noto. L'elenco «PR aperte» coincide con GitHub: #472, #471, #469, #468, #413.
6. **Riserve della #470: QUASI.** Ho confrontato gli 8 giri del bot, le 3 verifiche esterne e il §7 dell'handoff di main. Ne manca una (R-977R4M-2).

### Elementi del diff esaminati

- `modules/backup/cifrato.py:164` — `_copia_facoltativo`: copia e chmod 0600 nello stesso try. Rischio: le regole illeggibili fanno perdere tutto il backup. Sonda con file senza permessi: `.env` salvato, «gas_regole.md non leggibile» tra i saltati, nessun file a metà. Esito: ok.
- `modules/backup/cifrato.py:360` — le sole regole non bastano per un backup. Rischio: un'immagine «OK» senza memoria né chiavi. Coperto da `tests/test_unit_backup_cifrato.py:883`. Esito: ok.
- `modules/backup/cifrato.py:142` — un facoltativo assente si salta senza dirlo. Rischio: si tace anche quando al suo posto c'è una cartella o un collegamento rotto. Confermato con la sonda. Esito: riserva R-977R4M-2.
- `reports/stato_progetto.md:109` — riserva della #465 arrivata da main. Rischio: dare per aperta una cosa chiusa. Esito: riserva R-977R4M-1.
- `reports/stato_progetto.md:39` — «Sul Mac il codice è a f9650465». Verificato: pull alle 15:02 del 14-12. Esito: ok.
- `reports/stato_progetto.md:146` — promemoria «rifare il backup cifrato» dopo aver scritto le regole. È giusto: sul Mac `gas_regole.md` non esiste ancora e le due copie presenti sono dell'11-12. Esito: ok.
- `reports/bacheca.md:23` — «bot e servizi girano col codice nuovo». Il bot è partito alle 14:17:28, prima del pull della #470. La frase resta vera perché il modulo backup lo carica solo il comando, in `gas.py:7245` (contesto). Nessun servizio da riavviare. Esito: ok.

Nessun marcatore di conflitto, nessun carattere invisibile aggiunto, nessuno slicing della history, nessun guardrail toccato.

### Prove eseguite

Sull'indice esportato, con `env -i`, HOME usa e getta, e `sandbox-exec` che blocca rete, `security`, `hdiutil`, `launchctl` e `claude` veri:
- backup cifrato: 65 passed;
- `handoff_check`: 44 passed.

La CI su main f9650465 è success (run 49300984813).

### Riserve

- **R-977R4M-1 BASSA (stato).** `reports/stato_progetto.md:109` dà aperta la V-2 BASSA della #465: la riga «Dopo il merge della #442: riavviare…» in «Su main». In questo ramo quella riga non c'è più, l'ha sostituita la 39. Correzione: segnarla chiusa e lasciare aperta solo la V-3.
- **R-977R4M-2 BASSA (stato, riserva persa).** Il backup salta senza dirlo una cartella o un collegamento rotto al posto di `gas_regole.md`. L'hanno scritto la verifica esterna su 4e5a42ce (V-3) e il bot su 4e5a42ce e bbdd529e. `reports/stato_progetto.md:99` (R-944R6-3) parla solo del doctor. Correzione: aggiungere lì «e il backup cifrato li salta senza dirlo (#470)». Nella stessa riga può stare la V-3 COSMETICA della verifica su 43d7010d: un errore di lettura delle regole si vede solo nel messaggio, con esito [OK] (voluto).
- **R-977R4M-3 COSMETICA.** `reports/setup_backup_cifrato.md:118` dice ancora che in chiaro stanno «i tre file», e `reports/roadmap.md:195` ne elenca tre. Con le regole sono quattro, e possono contenere dati di persone.
- **R-977R4M-4 COSMETICA, preesistente.** Con `env -i` senza `LOGNAME`, il caso `[altri]` di `tests/test_unit_backup_cifrato.py:771` fallisce. È un falso rosso: il test finge l'uid e `getpass.getuser()` non trova il nome. Succede anche prima della #470. `reports/stato_progetto.md:121` consiglia `env -i`: aggiungere «con LOGNAME».

Le prime tre si chiudono nel fine-task dopo il commit di merge. La quarta basta scriverla nello stato.

### Rischio escluso (non verificato)

- Backup e ripristino veri con `hdiutil` e Portachiavi dopo la #470: vietati in questa review. Le prove dell'11-12 sono di prima della #470 e non coprono `gas_regole.md`.
- Suite completa del kernel non rilanciata: il codice è identico a main f9650465, dove la CI è verde.
- Contenuto di `handoff.md`, `ultimo_report.md` e `diff_sessione.md`: da riscrivere, quindi non valutato.

### Memoria

Ho aggiunto la riga #977-R4-merge e due lezioni in `/Users/gas/Gas/.claude/worktrees/r4-fix/.claude/agents/memoria_revisore.md`, solo nell'albero di lavoro. Non ho committato, non ho toccato lo stage e non ho lanciato `commit_memoria_revisore.sh`. Il numero è libero: sui rami remoti esiste solo #976-BOT-merge (PR #469).

### Merge 640b7f89 (#472 e #469) — verdetto integrale della review #978-R4-merge (PR #468)

## VERDETTO: APPROVATO CON RISERVE

Review #978-R4-merge (PR #468). Merge in corso di origin/main 3135c8a9 (#472 e #469) in `claude/backup-cifrato-attivo`, HEAD ca3fae3f, base f9650465. Sha256 di `git diff --cached` = c4f52b7f…, uguale prima e dopo la review. Nessuna riserva blocca il commit del merge: una BASSA e quattro COSMETICHE, tutte su documenti o già presenti prima.

### Elementi del diff esaminati

- `scripts/bot_esito.py:447` — regex che toglie la riga intera «Nessun finding…» — rischio: merge che altera la macchina del bot — blob 6146a5bc identico a main — ok.
- `scripts/bot_esito.py:783` — dopo la #469 è l'unica riga che dice «no» al merge autonomo con quella frase — rischio: la riserva R-976BOTM-1 descritta male nello stato — rifatto il mutante su una copia usa e getta (filtro anche in `merge_autonomo`): 894 passed, e quel verdetto diventa autonomo True. Lo stato dice il vero — ok.
- `tests/test_unit_verifica_bot.py:2228` — classe dei test della #469 — rischio: test persi o doppi — blob 38384d50 identico a main, suite verde — ok.
- `gas.py:5195` — le lezioni vecchie passano da `_lezione_una_riga` nella riflessione — rischio: codice diverso da main — blob 881b7b60 identico a main — ok.
- `gas.py:7953` — stampa grezza delle lezioni scartate — rischio: riserva V-1 della #472 non vera — sonda: un surrogato solitario dà davvero UnicodeEncodeError. Riserva vera e tracciata — ok.
- `modules/memory/store.py:1682` — rifiuto dei caratteri invisibili — sonda: U+3164, U+115F, U+2800, U+034F, U+FE0F e U+2065 passano come scritto nello stato; U+202E, U+2028, U+200D e U+D800 sono rifiutati — ok.
- `reports/stato_progetto.md:126` e `reports/stato_progetto.md:131` — le due voci nuove di riserve — confrontate con tutti i giri del bot e con le due verifiche esterne — nessuna BASSA sul codice manca; una BASSA sulla bacheca e alcune COSMETICHE sono sotto — riserva.
- `reports/bacheca.md:29` — notizia della #469 — è superata — riserva.

### I sette punti dichiarati

1. **Codice identico a main: VERO.** Nessuna differenza in `gas.py`, `brains`, `modules`, `scripts`, `tests`, `.github`, hook e CLAUDE.md. Rispetto a main cambiano solo 7 file di `reports/` e la memoria.
2. **Memoria: VERO.** È tutta la memoria di main (2286 righe) più le 10 del ramo: unione esatta, i tre doppioni c'erano già nella base.
3. **Roadmap, guida, bacheca: VERO.** Roadmap e guida sono uguali al merge automatico. La bacheca differisce solo per la tua notizia.
4. **Log di sessione = HEAD: VERO**, per tutti e tre.
5. **Stato: VERO, salvo le omissioni di R-978R4M-2.**
   - Del ramo non è perso nessun numero di PR, riserva o SHA.
   - Di main mancano #400 e R-975R4M-1 (già noti), R-976BOTM-2 (chiusa dalla #473) e lo SHA 8b360d64.
   - «PR aperte» (#471, #468, #413) coincide con GitHub.
6. **Merge 3a4eaa77: controllato davvero, la frase può restare.**
   - I genitori sono 87ad513c (#469) e 743e958d (main con la #472).
   - `gas.py`, `modules/memory/store.py`, `tests/test_unit_kernel.py` e `reports/roadmap.md` vengono da main.
   - `scripts/bot_esito.py`, `tests/test_unit_verifica_bot.py`, bacheca e log di sessione vengono dalla #469.
   - Lo stato è uguale al merge automatico a tre vie. Conteneva informazioni vecchie (#472 tra le aperte, main a f9650465), che questo merge corregge.
   - La memoria è un'unione esatta. L'albero è identico a main 3135c8a9 e `unit-suite` su 3a4eaa77 è verde.
7. **Mac: VERO.**
   - `~/Gas` è a 3135c8a9, con pull alle 15:21:20.
   - Voce, ascolto e CRM sono partiti circa 0,1 secondi dopo la scrittura dei file. Il bot è partito alle 15:21:32.
   - Le cadute di rete delle 14:20 e delle 15:07 ci sono, con la riga di ritorno.

### Riserve

- **R-978R4M-1 BASSA** — `reports/bacheca.md:29` (#469) e `reports/bacheca.md:24` (#473) dicono ancora «finché non è mergiata», ma sono mergiate tutte e due. La prima insegna a leggere un failure del bot come «questo falso rosso», e da oggi è un consiglio sbagliato. Non cita nemmeno il numero #469: è la V-1 BASSA del bot su e6076446, mai chiusa in bacheca. Correzione: spostarle in «Chiuse» con data e numero di PR.
- **R-978R4M-2 COSMETICA** — mancano nello stato:
  - U+3000 accettato (bot su 26084e2e, V-2);
  - codici del messaggio ordinati come stringhe (bot su 26084e2e, V-3);
  - le forme «ALTA O MEDIA» (bot su 87ad513c, V-2) e «di gravità…» (bot su 05e31774, V-1) ancora lette come gravità: sondate, sbagliano dal lato prudente;
  - la forma sulla riga di «FINDING:» viene da e6ecece6 e 87ad513c, non da 05e31774.
- **R-978R4M-3 COSMETICA** — `reports/stato_progetto.md:134` sta sotto «Aperte», ma questa review la chiude: segnarla chiusa.
- **R-978R4M-4 COSMETICA** — c'è una terza caduta di rete breve alle 15:21:33, con ritorno alle 15:22:28, subito dopo il riavvio del bot. `reports/stato_progetto.md:122` ne conta due.
- **R-978R4M-5 COSMETICA, preesistente** — sul Mac la suite del kernel dà sempre 1 FAIL: T74b5 «nomi lunghi», `tests/test_unit_kernel.py:6237`. Il percorso di prova supera i 1024 byte ammessi da macOS (errno 63, riprodotto a parte); su Linux è verde. Da registrare accanto a R-972R4M-4, `reports/stato_progetto.md:121`.

Per il fine-task: il bot su ca3fae3f ha dato BOCCIATO, con V-1 MEDIA (conflitto con main per la #472) e V-2 BASSA (#472 tra le aperte). Questo merge chiude entrambe; va scritto nell'handoff.

### Test rilanciati

Sull'indice esportato, con `env -i`, LOGNAME, HOME usa e getta, rete esterna bloccata e `claude`, `security`, `hdiutil` vietati:
- kernel: 1358 PASS, 1 FAIL (quello ambientale di R-978R4M-5);
- `verifica_bot` + `gasmerge` + `handoff_check`: 1063 passed, 1 skipped.

### Rischio escluso (non verificato)

- `unit-suite` su main 3135c8a9 era ancora in corso; è verde su 3a4eaa77, che ha lo stesso albero.
- Handoff, ultimo_report e diff_sessione non valutati: sono ancora quelli vecchi e li riscrivi dopo questo commit.
- Non provati: una caduta di rete lunga del bot vero, la resa dei codici dei caratteri nel terminale, il database vero delle lezioni e il contenuto del Cestino.
- Suite di voce, notte, CRM e backup non rilanciate: il loro codice è identico a main.

### Memoria

Riga #978-R4-merge e due lezioni scritte in `/Users/gas/Gas/.claude/worktrees/r4-fix/.claude/agents/memoria_revisore.md`, solo nell'albero di lavoro e non in stage. Non ho lanciato `commit_memoria_revisore.sh`, perché il merge è in corso e hai chiesto di non committare. Indice, HEAD e MERGE_HEAD sono invariati; i miei file temporanei sono cancellati.

### Merge ec5b1f3e (#475, #476 e #478) — verdetto integrale della review #982-R4-merge (PR #468)

## VERDETTO: APPROVATO CON RISERVE

Review #982-R4-merge (PR #468). Il merge in corso di origin/main 36049507 (#475, #476, #478) entra in `claude/backup-cifrato-attivo` (HEAD 57fae2d5, base a7daa949). sha256 di `git diff --cached` = 197fd1a2b8f53390…: corrisponde al tuo, misurato prima della mia riga in memoria. Letti CLAUDE.md (§5, §8, §10), reports/stato_progetto.md e la memoria; applicate le lezioni su R-924CRM-1, su `env -i` + LOGNAME, su T74b5 e sui numeri di review che si ripetono.

**Elementi del diff esaminati**
- gas.py:31 — importa `CATEGORIE_VIETATE_LEZIONE` da store (una sola fonte, #475). Rischio esaminato: codice del ramo diverso da main. `git diff --cached origin/main -- gas.py modules tests scripts brains .github .claude/hooks .claude/settings.json` è vuoto e il ramo non aveva toccato codice dalla base. — ok
- gas.py:7959 — `_lezione_visibile(str(testo)[:80])` sulle lezioni scartate (#478). Rischio: stampa grezza di caratteri invisibili. È chiusa; la riga può arrivare a circa 640 caratteri, e questo è già scritto come V-1 COSMETICA del bot su 28c7129e. — ok
- modules/memory/store.py:78 — la costante cambia solo nome (da privata a pubblica). Rischio: un CRM non riavviato che gira col codice vecchio. Il processo del CRM è partito alle 17:59:49, a 3135c8a9, ma per lui il cambio non ha effetti. — ok
- modules/telegram/bot.py:107 — try nel filtro di rete (§9). modules/telegram/bot.py:126 — al tetto si toglie l'avviso più vecchio. Rischio: un'eccezione del filtro che risale fino al bot. Il try copre il caso; il conteggio dei taciuti perso al tetto è registrato come chiuso solo in parte. — ok
- tests/test_unit_telegram_voce.py:706 e tests/test_unit_telegram_voce.py:716 — i due test nuovi della #478. Rischio: date per chiuse la V-1 e la V-2 BASSE del bot sulla #474 (giro di `run_bot`, fixture autouse). Non le chiudono, e lo stato le lascia aperte. — ok
- scripts/bot_esito.py:457 — `_RIGA_NESSUN_GRAVE` (#476). Rischio: riserve perse quando si toglie la voce «Bot, frase (#469)» del ramo. Sonda: «Nessun finding ALTA O MEDIA.» → False, «FINDING: Nessun finding ALTA o MEDIA.» → False. Restano bloccanti (lato prudente), ma lo stato non le nomina più. — riserva (R-982R4M-1)
- scripts/bot_esito.py:783 — `merge_autonomo` dice «no» con la frase in qualsiasi punto. Rischio: R-976BOTM-1 data per chiusa senza esserlo. È chiusa (#979-BOT, #980-BOT). — ok
- reports/stato_progetto.md:90 e reports/stato_progetto.md:91 — le voci #469 e #472 di main sono intatte come prefisso (controllo con script), e in coda ci sono i verdetti finali. Confermati via API: bot su 3a4eaa77 (V-1/V-2 BASSE, V-3 COSMETICA); bot su b8414742 (V-1 BASSA, V-2 COSMETICA); bot su d96eb83d (V-1 BASSA, NBSP e grassetto); bot su d8bd217e (V-1 COSMETICA); verifica esterna #476 (V-1 COSMETICA, V-2 BASSA). Le voci «Lezioni (#472)» e «Bot, frase (#469)» del ramo sono tutte riprese o chiuse dal codice, salvo R-982R4M-1. — ok
- reports/stato_progetto.md:129 — voce #478. Confermati via API il bot su 28c7129e (V-1/V-2 COSMETICHE) e la verifica esterna 7719614903. — riserva cosmetica (R-982R4M-4)
- reports/stato_progetto.md:173 — fatti del Mac del 15-12. Li ho sondati in sola lettura perché il revisore gira su questo Mac. Confermati: avvio alle 13:03:41 con login alle 13:04, ascolto pronto alle 13:04:19, pull alle 18:01:28 a 36049507, voce e ascolto ripartiti alle 18:01:28 (runs = 2), bot alle 18:01:40 dal `.venv` con `caffeinate`, `gas_regole.md` identico al modello. — riserva (R-982R4M-3)
- .claude/agents/memoria_revisore.md — unione esatta: 2311 righe = HEAD + main − base; le 9 righe di main stanno subito dopo la base, poi quelle del ramo; nessun marcatore di conflitto. — ok

Verdetti del bot sull'head finale di ogni PR arrivata (R-924CRM-1):
- #475, su 9860afa3: V-1 BASSA nella voce #472; V-2 = cosmetica #971, chiusa dalla #478.
- #476, su d96eb83d: V-1 BASSA nella voce #469. Su 8f737e12 il giro è annullato.
- #478, su 28c7129e: V-1 e V-2 COSMETICHE nella voce #478. Su c49608b7 il giro è annullato.

**Test**: ho rilanciato le suite toccate dal codice entrato, partendo dall'indice esportato e con `env -i` (PATH, LOGNAME, HOME usa e getta).
- telegram_voce + verifica_bot: 1007 passed.
- kernel: 1367 PASS, 1 FAIL. È T74b5 «nomi lunghi», il FAIL noto di macOS (R-978R4M-5).
- CI di main 36049507: unit-suite e handoff-check success.

**Riserve**
- **R-982R4M-1 BASSA**: con la voce «Bot, frase (#469)» del ramo, tolta nel merge, escono dallo stato due forme ancora bloccanti: «ALTA O MEDIA» con la O maiuscola e la frase sulla stessa riga di «FINDING:». La voce #469 di main dice che la #476 chiude la V-1, e il residuo del bot su d96eb83d nomina solo NBSP e grassetto. Correzione: aggiungerle al residuo della voce #469, oppure dichiararle fra i limiti.
- **R-982R4M-2 BASSA**: nella sezione «PR aperte» manca la **#479** «Riserve minori di lezioni e rete (#478 V-1/V-2, bot #474 e #475)», aperta alle 17:00:19Z, un minuto dopo l'inizio del merge. L'intestazione dice «PR aperte ricontrollate». Va aggiunta al fine-task.
- **R-982R4M-3 BASSA**: nei «Fatti sul Mac» del 15-12 mancano due reinstallazioni. I plist `com.gas.voce.server` e `com.gas.ascolto` sono stati riscritti alle 17:46 (nel log dell'ascolto c'è un «ascolto pronto» alle 17:46:27). Il plist `com.gas.crm` è stato riscritto alle 17:59 (`launchctl print`: runs = 1, processo dalle 17:59:49). Qualcuno ha lanciato `installa.sh`, non so chi. «Il CRM non cambia» è vero per il pull, ma il CRM era stato reinstallato un minuto e mezzo prima. Va verificato e scritto (CLAUDE.md §3).
- **R-982R4M-4 COSMETICA**: la voce #478 dice che la verifica esterna riporta «le stesse due cose» del bot. In realtà riporta il taglio a 80 caratteri (V-1) e il try che inghiotte l'eccezione senza log (V-2); il punto del tetto non lo cita.
- **R-982R4M-5 COSMETICA**: la voce R-972R4M-4 dello stato cita `tests/test_unit_kernel.py:6237` per T74b5. Con le righe arrivate da main ora quel numero punta a un altro test; T74b5 è a tests/test_unit_kernel.py:6260.

Nota senza effetto sul verdetto: il log dell'ascolto ha un WARNING alle 15:38 («solo silenzio assoluto da 10 s — permesso del microfono negato?»), da guardare a parte.

**Rischi esplicitamente esclusi**
- Handoff, ultimo_report e diff_sessione non giudicati: li rigeneri tu.
- Le altre suite (notte, backup, voce completa, gate) non le ho rilanciate: il codice dell'indice è identico a main, che ha la CI verde.
- Comportamento vero del bot Telegram con la rete staccata: non provato.
- Chi abbia lanciato `installa.sh` alle 17:46 e alle 17:59: non stabilito.

**Memoria**: scritti in coda a /Users/gas/Gas/.claude/worktrees/r4-fix/.claude/agents/memoria_revisore.md la riga contatore `#982-R4-merge` e due lezioni. Nella riga c'è la PR: #982-R4 esiste già sulla #477 e #982-LEZ-RETE sulla #479. `scripts/commit_memoria_revisore.sh` è uscito con rc 0 senza fare il commit, come previsto: un commit parziale non è possibile durante un merge (warning in gas_debug.log). HEAD resta 57fae2d5 e il merge è ancora in corso. La memoria ora è «MM»: prima del commit del merge va aggiunta con `git add .claude/agents/memoria_revisore.md`. Così lo sha256 del diff staged cambia rispetto a 197fd1a2, perché quello era stato preso prima della riga.

### Merge 9f173c7a (#477) — verdetto integrale della review #985-R4-merge (PR #468)

## VERDETTO: APPROVATO CON RISERVE

Review #985-R4-merge (PR #468). È il merge in corso di origin/main d1297918 (porta solo la #477) in `claude/backup-cifrato-attivo`: HEAD 809d3112, base 36049507. L'sha256 di `git diff --cached` comincia con 36e2d55db5cf9230, come dichiarato, ed è rimasto uguale dopo che ho scritto la riga in memoria.

**Elementi del diff esaminati**
- `modules/backup/cifrato.py:181`: dopo una copia o una chmod fallita, `_esiste_ancora(dest)` decide se il backup deve fermarsi. Rischio esaminato: un test che non distingue il codice vecchio dal nuovo. Il blob nell'indice è quello di main. Ho rifatto il mutante `os.path.lexists(dest)` sull'indice esportato: la suite resta 70/70, quindi R-983R4-1 è ancora aperta, come dice lo stato. Esito: ok (il buco nei test è già registrato).
- `modules/backup/cifrato.py:141`: la variabile si chiama `saltati`, mentre la docstring a `modules/backup/cifrato.py:137` la chiama «mancanti». Rischio: un finding del bot che non è finito nello stato. È proprio la V-2 COSMETICA del bot sull'head finale c9c0c0ae e nello stato non c'è. Esito: riserva (R-985R4M-2).
- `tests/test_unit_backup_cifrato.py:987` e `tests/test_unit_backup_cifrato.py:968`: sono i test della #477 (regole non tolte che fermano il backup, ripristino delle sole regole rifiutato). Rischio: una suite rossa nell'ambiente del Mac. Ho lanciato la suite sull'indice esportato con `env -i` (PATH, HOME usa e getta, TMPDIR, LOGNAME) e con sandbox-exec che blocca security, hdiutil e la rete: 70 passed. Esito: ok.
- `reports/stato_progetto.md:111`, `reports/stato_progetto.md:113`, `reports/stato_progetto.md:114`: le voci della #477 arrivate da main sono identiche a quelle di main. Esito: ok, salvo R-985R4M-2.
- Contesto, `gas.py:7267` e `gas.py:8013`: `modules.backup` si importa solo dentro `backup_cifrato_cmd`, che viene chiamato solo dal comando `gas backup cifrato|ripristina`. Esito: ok, nessun riavvio serve per la #477.

**1. Codice identico a main**
- `git diff --cached origin/main -- gas.py modules tests scripts brains .github .claude/hooks .claude/settings.json` è vuoto (0 byte). `ls-files -u` è vuoto e `--check` pulito.
- I blob sono a posto:
  - `modules/backup/cifrato.py` e `tests/test_unit_backup_cifrato.py` sono quelli di main;
  - handoff, ultimo_report, diff_sessione, bacheca, roadmap e la guida del backup sono quelli di HEAD (main non li ha toccati).
- unit-suite è verde su c9c0c0ae, che ha lo stesso albero di d1297918 (3a9ef8ec). La CI di main su d1297918 era ancora in corso quando ho controllato.

**2. Stato unito a mano**
- Ho rifatto il merge a tre vie: 6 conflitti, risolti come hai dichiarato.
  - Intestazione: la voce del ramo aggiornata più la catena di main.
  - #477 è fra le mergiate ed è tolta da «PR aperte».
  - Le voci S470-3/4, R-962R4-1/2, R-983R4-1, R-984R4M-2 e le 4 BASSE di M1 sono identiche a main.
  - Le voci di main sulla #474, sulla #478 e sulla #473 (review #974) sono tolte; il loro contenuto è tutto nelle voci del ramo (`reports/stato_progetto.md:136`, `reports/stato_progetto.md:137`, `reports/stato_progetto.md:141`), che ne sono un sovrainsieme.
  - «Subito, una volta» è tolto: corretto, il Mac è a d1297918.
- Ho confrontato ogni #N, R-xxx, SHA e URL di base, main e HEAD con l'indice: manca solo #400, già nota (voce chiusa).
- La V-1 COSMETICA del bot sull'head 57fae2d5 della #468 («Mergiate il 10-12») è chiusa: ora il titolo dice «dal 10 al 15-12».

Verdetti sull'head finale (lezione R-924CRM-1):

| PR | Verdetto | Nello stato? |
|---|---|---|
| #477, bot su c9c0c0ae (success, APPROVATO CON RISERVE) | V-1 BASSA = R-983R4-1, e chiede di portarla a BASSA nello stato | Il contenuto c'è, ma `reports/stato_progetto.md:113` la dice ancora COSMETICA; c9c0c0ae non è mai citato. **MANCA** |
| | V-2 COSMETICA: «non leggibili» anche quando fallisce solo la chmod | c'è (ve V-3, `reports/stato_progetto.md:114`) |
| | V-2 COSMETICA: `saltati` contro «mancanti» | **MANCA** |
| | V-2 COSMETICA: «; Chiusa» maiuscolo | **MANCA**, e il refuso è ancora a `reports/stato_progetto.md:111` |
| #477, verifica esterna sull'head finale | non esiste: l'unica è su 8ec5e8a7 (commento 7719568995) | c'è (`reports/stato_progetto.md:114`) |
| #477, bot su 8ec5e8a7 e su 33ad88a0 | il primo è nello stato; il secondo è cancelled, senza finding | ok |

**3. Fatti sul Mac**
- Confermato:
  - `~/Gas` è a d1297918; il reflog dice 18:13:30 «pull: Fast-forward»;
  - nessun servizio launchd (ascolto, voce.server, crm, notte) importa `modules.backup`;
  - il catalogo `~/.gas_notte.yaml` non contiene backup;
  - il bot non chiama il backup.
- **Però lo stato è incompleto, e c'è un problema da risolvere SUBITO.**
  - Alle 18:13:34-41 qualcuno ha riscritto i plist di CRM, voce e ascolto: hanno runs=1 e PID nuovi (10721, 10853, 10855).
  - Alle 18:13:48 è partito un **secondo** `gas.py telegram`: pid 10980, sul ttys000 (shell aperta alle 17:59:34), senza caffeinate. Gira accanto al tuo (pid 4538, ttys003, lanciato alle 18:01:40 da `avvia_bot_telegram.command` del tuo scratchpad, con caffeinate).
  - In gas_debug.log ci sono 61 righe «Telegram getUpdates HTTP 409: Conflict», una ogni ~5 s dalle 18:13:49.
  - Rischio possibile, non osservato: un messaggio gestito due volte. Ogni processo tiene il suo offset, quindi mentre uno elabora (per esempio una chiamata a Opus) l'altro può ricevere lo stesso aggiornamento non ancora confermato.
  - Ipotesi, non provata: la forma del pull («pull: Fast-forward», cioè un `git pull` semplice, mentre i pull dell'agente sono «pull -q --ff-only origin main»), seguito in 18 s da installatori e bot sul ttys000, fa pensare che l'operatore abbia eseguito il «Subito, una volta» dello stato di main (pull e riavvio di bot, voce e CRM).

**Riserve**
- **R-985R4M-1 MEDIA** (Mac, fuori dal diff): due bot Telegram in conflitto. Bisogna tenerne uno solo. Hai due strade:
  - fermi tu il tuo (4538): resta quello del ttys000, che però non ha caffeinate, quindi se il Mac va in stop il bot si ferma;
  - chiedi all'operatore di chiudere la finestra del ttys000.
  Poi va corretta la riga del 15-12 in «Fatti sul Mac» (`reports/stato_progetto.md:181`): installatori rilanciati di nuovo alle 18:13 e secondo bot. Oggi lo stato dice «nessun riavvio».
- **R-985R4M-2 BASSA** (recidiva di R-924CRM-1): va aggiunto nello stato il bot su c9c0c0ae (tabella sopra), con R-983R4-1 portata a BASSA e la nota `saltati`/«mancanti». Già che ci sei, correggi «; Chiusa» a `reports/stato_progetto.md:111`.
- **R-985R4M-3 BASSA**: in «PR aperte» manca la #480 (`claude/bot-riserve-minori`, aperta alle 17:15:26Z, un minuto prima del mio controllo; tocca `scripts/bot_esito.py` e `verifica-bot.yml`). Le PR aperte su GitHub ora sono #480, #479, #468, #413.
- **R-985R4M-4 COSMETICA**: `reports/stato_progetto.md:8` dice «## Su main (36049507, 15 dicembre)» ma la lista sotto contiene la #477 (d1297918).

**4. Memoria del revisore**: è unita correttamente. L'indice è esattamente main (2299 righe) più le 16 righe del ramo, nell'ordine giusto.

**Rischi esclusi**
- Non ho giudicato i report di sessione (handoff, ultimo_report, diff_sessione), come mi hai chiesto: li rigeneri tu.
- Non ho rifatto il kernel né le altre suite: la #477 tocca solo il backup, e il codice dell'indice è identico a main, con unit-suite verde sullo stesso albero.
- Non ho provato il comportamento reale su macOS di hdiutil e del Portachiavi: i test usano finti, e il sandbox ha bloccato i binari veri.
- Non ho letto `~/.zsh_history` per sapere chi ha lanciato il secondo bot: è riservato. Che sia stato l'operatore resta un'ipotesi.

**Memoria**: ho aggiunto in coda a `/Users/gas/Gas/.claude/worktrees/r4-fix/.claude/agents/memoria_revisore.md` la riga `#985-R4-merge — 2026-12-15 — APPROVATO CON RISERVE — …`. Indica la PR #468 nella riga perché `#985-BOT` esiste già sulla #480. Ho aggiunto anche una lezione: dopo un merge, controllare con `ps` quanti `gas.py telegram` girano, cercare le righe 409 in gas_debug.log e guardare la forma del pull nel reflog. Sono solo nel working tree, non in staging e non committate (il merge è in corso). Quando le metti in staging, l'hash del diff cambia: va rifatto `segna_review_ok.sh` su quello nuovo.

## §5 DELTA TEST DEL MOTORE

Nessuna modifica a gas.py/tests/ rispetto a main. Suite rilanciate dal revisore: CRM 241 passed (merge dfe690eb); bot Telegram a voce e notte 359 passed (merge 0128848d); verifica_bot con gasmerge 1002 passed e gate 1146 passed, 1 saltato ciascuna (merge 3a3cbeb8); backup cifrato 65 passed e handoff_check 44 passed (merge 6f714165); kernel 1358 PASS e 1 FAIL (T74b5, solo su macOS: R-978R4M-5), verifica_bot con gasmerge e handoff_check 1063 passed (merge 640b7f89). Merge ec5b1f3e, review #982-R4-merge: telegram_voce con verifica_bot 1007 passed; kernel 1367 PASS e 1 FAIL (T74b5, solo su macOS: R-978R4M-5). Merge 9f173c7a, review #985-R4-merge: backup cifrato 70 passed; mutante `os.path.lexists(dest)` ancora vivo (R-983R4-1, aperta). Tutte lanciate con `env -i`.

## §6 STATO CI

Output reale di `gh run list -L 3 --branch claude/backup-cifrato-attivo` alla scrittura:

```
completed	success	Stato: backup cifrato R4 attivo sul Mac (solo documenti)	verifica-bot	claude/backup-cifrato-attivo	pull_request_target	49316025715	2m11s	2026-12-14T15:00:38Z
completed	success	docs(fine-task): report e handoff con le ultime note del bot su b92a4…	CI	claude/backup-cifrato-attivo	push	49316016523	11m24s	2026-12-14T15:00:36Z
completed	success	Stato: backup cifrato R4 attivo sul Mac (solo documenti)	verifica-bot	claude/backup-cifrato-attivo	pull_request_target	49312937767	2m29s	2026-12-14T14:45:59Z
```

Mappatura commit → run:
- `57fae2d5` (ultima testa pushata prima di questa): CI run 49316016523, `unit-suite` e `handoff-check` passati; `verifica-bot` success, APPROVATO CON RISERVE con una V-1 COSMETICA (fetta 13).
- `b92a4894`: CI run 49312927332, `unit-suite` e `handoff-check` passati; `verifica-bot` success, APPROVATO CON RISERVE con una V-1 BASSA e due COSMETICHE (fetta 13).
- `1aa284cb`: CI run 49309779405, `unit-suite` e `handoff-check` passati; `verifica-bot` success, APPROVATO CON RISERVE con una V-1 COSMETICA (fetta 13).
- `ca3fae3f`: CI run 49304809126, `unit-suite` e `handoff-check` passati; `verifica-bot` failure, BOCCIATO per il conflitto con main (fetta 13).
- `b4d84074`: CI run 49300579575, `unit-suite` e `handoff-check` passati; `verifica-bot` run 49300585268, APPROVATO senza note (fetta 13).
- `323f3fbb`: CI run 49296222508, `unit-suite` e `handoff-check` passati; `verifica-bot` success, APPROVATO CON RISERVE con una V-1 BASSA (fetta 13).
- `62925c5f`: CI run 49295110266, stato `completed`, esito `success`; `verifica-bot` run 49295112919, NON approvata per il conflitto con main (fetta 13).
- `6f5d7dd4`: CI run 48826928584, `unit-suite` e `handoff-check` passati; `verifica-bot` run 48826934546, NON approvata per la V-1 MEDIA (fetta 13).
- Teste precedenti (`87139b1e`, `1a81c9f5`, `1c868105`, `67949974`, `febef706`, `1a9de0f2`): ognuna ha la sua run CI, tutte passate (`gh run list --workflow CI`).
- `edb14743`, `c68adf2f`, `a89e2bc6`: nessuna run su questi SHA (pushati insieme a un commit successivo).
- `dfe690eb`, `874e1819`, `e86e4c53`: nessuna run su questi SHA (pushati insieme a `62925c5f`).
- `0128848d`, `204c095a`, `7656b7b2`: nessuna run su questi SHA (pushati insieme a `323f3fbb`).
- `3a3cbeb8`, `a5c722b8`, `688f602d`: nessuna run su questi SHA (pushati insieme a `b4d84074`).
- `6f714165`, `0f1c9712`, `a89affb4`: nessuna run su questi SHA (pushati insieme a `ca3fae3f`).
- `640b7f89`, `e829aadb`, `6a46818f`: nessuna run su questi SHA (pushati insieme a `1aa284cb`).
- `8e72a173`: nessuna run su questo SHA (pushato insieme a `b92a4894`).
- `f7a92936` (correzione delle ultime note): nessuna run su questo SHA (pushato insieme a `57fae2d5`).
- `ec5b1f3e`, `deeca0f8`, `809d3112`, `9f173c7a`, `5db77ca4`, `d0baf0e5`: nessuna run su questi SHA (pushati insieme al fine-task).
- commit di fine-task (questo file): run non ancora disponibile alla scrittura dell'handoff.

## §7 RISERVE APERTE

Review #971-R4-merge, chiuse in questa PR:
- R-971R4M-1 BASSA (frasi appese alla voce «Subito, una volta»): corrette tutte e due.
- R-971R4M-2 BASSA (#466 ancora «aperta» in due righe): righe uguali a quelle della #471.
- R-971R4M-3 BASSA (cartella di prova non più nella home): voce riscritta; resta da svuotare il Cestino, se la cartella è lì.
- Cosmetiche: titolo «Su main» e «PR aperte» allineati (ricontrollati il 14-12); verdetto finale del bot sulla #466 nello stato.

Review #972-R4-merge:
- R-972R4M-1 BASSA (verifica esterna della #474 non riportata): chiusa, è in «Riserve aperte» dello stato.
- R-972R4M-2 BASSA (bacheca col Mac a 6486c86c): chiusa.
- R-972R4M-3 COSMETICA (ora di ripartenza dei servizi): chiusa del tutto ora, con la V-1 del bot su 323f3fbb.
- R-972R4M-4 BASSA, preesistente e fuori da questa PR: APERTA, registrata nello stato. La fixture della suite della notte non toglie `GAS_CLAUDE_CLI`; per questo il primo lancio del revisore ha fatto almeno una chiamata vera a `claude -p`.

Review #975-R4-merge (PR #468; sul ramo della #470 la stessa sigla indica un'altra review):
- R-975R4A-1 COSMETICA (una V-2 COSMETICA del bot sulla #473 non riportata): chiusa, è in «Riserve aperte» dello stato.

Review #977-R4-merge:
- R-977R4M-1 BASSA (V-2 della #465 data ancora per aperta): chiusa nello stato.
- R-977R4M-2 BASSA (il backup salta senza dirlo una cartella o un collegamento rotto al posto di `gas_regole.md`): registrata nello stato con R-944R6-3; il codice resta da correggere in una fetta tecnica.
- R-977R4M-3 COSMETICA (guida e roadmap con tre file): chiusa.
- R-977R4M-4 COSMETICA, preesistente (falso rosso senza `LOGNAME`): registrata nello stato.

Review #978-R4-merge:
- R-978R4M-1 BASSA (bacheca: notizie della #469 e della #473 superate): chiusa, spostate in «Chiuse».
- R-978R4M-2, R-978R4M-3 e R-978R4M-4 COSMETICHE (dettagli delle riserve di #472 e #469, terza caduta di rete): chiuse nello stato.
- R-978R4M-5 COSMETICA, preesistente (T74b5 rosso solo su macOS): registrata nello stato.

Bot sull'head finale della #471 (083f4001, APPROVATO CON RISERVE):
- V-1 BASSA (mancano i verdetti finali di #469 e #472), V-3 BASSA (#472 assente da «Da fare sul Mac») e V-4 COSMETICA (ordine delle voci): chiuse dallo stato di questa PR.
- V-2 BASSA (report e descrizione della #471 vecchi): superata, i report sono riscritti qui.

Bot su 57fae2d5 (success, APPROVATO CON RISERVE):
- V-1 COSMETICA (titolo «Mergiate il 10-12» con PR del 14 e 15-12): chiusa, «Mergiate dal 10 al 15-12».

Review #982-R4-merge:
- R-982R4M-1 BASSA (forme della frase ancora bloccanti uscite dallo stato): chiusa in 809d3112, aggiunte al residuo della voce #469.
- R-982R4M-2 BASSA (#479 mancante tra le aperte): chiusa in 809d3112.
- R-982R4M-3 BASSA (installatori rilanciati alle 17:46 e alle 17:59 da qualcuno che non è l'agente di questa chat): chiusa in 809d3112, scritti in «Fatti sul Mac» con la nota del microfono; chi li abbia lanciati resta non stabilito.
- R-982R4M-4 COSMETICA (verifica esterna #478 riassunta male): chiusa in 809d3112.
- R-982R4M-5 COSMETICA (riga di T74b5): chiusa in 809d3112, ora `tests/test_unit_kernel.py:6260`.

Review #985-R4-merge:
- R-985R4M-1 MEDIA (due bot Telegram in conflitto sul Mac, fuori dal diff): chiusa nei fatti. Verso le 18:19 i due bot si sono fermati, senza che l'agente ne fermasse uno; dalle 18:20:46 ne gira uno solo, sul ttys000, senza `caffeinate`. Scritto in «Fatti sul Mac» (d0baf0e5).
- R-985R4M-2 BASSA (verdetto del bot sull'head finale c9c0c0ae della #477 mancante, R-983R4-1 da portare a BASSA, `saltati`/«mancanti», «; Chiusa»): chiusa in d0baf0e5.
- R-985R4M-3 BASSA (#480 mancante tra le aperte): chiusa in d0baf0e5.
- R-985R4M-4 COSMETICA (titolo «Su main» con lo SHA vecchio): chiusa in d0baf0e5.

Arrivate col merge di main (#475, #476, #478), registrate nello stato:
- #476, bot sull'head finale d96eb83d: V-1 BASSA, `scripts/bot_esito.py:457` non ammette U+00A0/U+202F nel prefisso né il grassetto dopo il numero d'elenco (falso rosso residuo, nel verso sicuro).
- #478, bot sull'head finale 28c7129e: V-1 COSMETICA (`gas.py:7959`, riga delle scartate senza limite dopo l'espansione dei codici) e V-2 COSMETICA (`modules/telegram/bot.py:126`, al tetto si perdono i taciuti dell'avviso tolto).
- #472, ancora aperte: bot su bef86f04 V-1 e su 26084e2e V-2 BASSE (caratteri vuoti di altre categorie), V-2 COSMETICA sull'head finale b8414742 (T68v spezzato), cosmetiche `strip()` e ordinamento dei codici.

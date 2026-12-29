# HANDOFF — Dossier di fine sessione

**Sessione:** 2026-12-29 — comandi sul Mac: note basse dopo la #567 (sotto-chat di M1; PR #570)

---

## §0 DECISIONI UMANE RICHIESTE

1. Merge della PR #570 (https://github.com/Gasss23/Gas/pull/570): lo fa M1. Il secondo passaggio c'è già su 75211eb3 (https://github.com/Gasss23/Gas/pull/570#issuecomment-8174030173, APPROVATO CON RISERVE); M1 non lo rifà se la testa nuova aggiunge solo main e i report, ed è così (§1). Mancano CI, bot e verifica esterna sulla testa nuova.
2. **Prova di revoca del token di Claude**, prima del primo lavoro vero (passi in `scripts/gabbia/LEGGIMI.md`): se un token non si può revocare, il rischio che esca dalla gabbia diventa MEDIA e ci si ferma.
3. PR a parte sulla macchina di controllo (`python3 -I -c` nei due hook `promemoria_end.sh` e `review_gate.sh`): assegnata da M1 a questa sotto-chat, in preparazione.
4. Regola di merge per il codice di Gas (§8 della proposta): il merge resta all'operatore anche col verdetto pulito. Raccomandazione: sì.
5. Account GitHub di Gas, solo se si vuole usare `/proponi_…` (passi in `scripts/gabbia/LEGGIMI.md`).

---

## §1 SCOPE & ESITO FETTE

- **#567 mergiata** (023dacfa, 29-12, da M1), con dentro #561, #562 e #564. M1 ha confermato chiuse le MEDIE e ha provato la sonda sul Mac: `(True, …)` in 2,8 secondi (https://github.com/Gasss23/Gas/pull/567#issuecomment-8173104259).
- **S-1 BASSA di M1** (https://github.com/Gasss23/Gas/pull/567#issuecomment-8173104259), V-1 BASSA del bot (https://github.com/Gasss23/Gas/pull/567#pullrequestreview-6539083913) e V-1 BASSA della verifica esterna (https://github.com/Gasss23/Gas/pull/567#issuecomment-8171889784): `CHIUSA` in 74960c3b. Un `/sblocca` mandato subito dopo `/blocca` faceva salvare le modifiche del lavoro.
- **S-2 BASSA di M1**: `CHIUSA` in 8d26083f. Da una raccolta incompleta Gas non offre né accetta la richiesta di una PR.
- **S-3 BASSA di M1**: `CHIUSA` in 8d26083f. Il numero dei file nuovi esclusi da `.gitignore` è anche nel testo della PR.
- **S-4 BASSA di M1** (file di test e requisiti proponibili): `NON CAMBIATA — limite dichiarato, i file sono segnati e il LEGGIMI vieta di lanciare i test sul Mac`.
- **Cosmetiche** di bot e verifica esterna: `CHIUSE` in 74960c3b. Una copia senza diario non è un lavoro interrotto; un processo morto senza avvisare lascia una riga nel log.
- **Stato snellito**: le voci di #561, #562, #564 e #567 sono in `reports/stato_storico.md`; nello stato resta una riga con quello che è aperto.
- **Main riunito** (d8ea6063): #547 e #548. Conflitti solo nei report; il codice della fetta non cambia: `git diff` del codice rispetto a main ha la stessa impronta (`git patch-id`) prima e dopo, 7df5104e6b85e2a7 per moduli, test e script, ac3bf07e13a351cf per `gas.py`.
- **Giri su 75211eb3**, nessuna ALTA o MEDIA: bot neutral, APPROVATO CON RISERVE (https://github.com/Gasss23/Gas/pull/570#pullrequestreview-6539781157: V-1 BASSA, V-2 e V-3 COSMETICHE); secondo passaggio di M1 APPROVATO CON RISERVE (https://github.com/Gasss23/Gas/pull/570#issuecomment-8174030173: S-1 BASSA, S-2, S-3 e S-4 COSMETICHE). `DEFERITE` a una PR dopo, perché M1 mergia questa senza rifare il passaggio solo se il codice non cambia. La verifica esterna su 75211eb3 è APPROVATO CON RISERVE (https://github.com/Gasss23/Gas/pull/570#issuecomment-8174318732: V-1 BASSA, il conflitto con main, chiusa dal merge; V-2 BASSA e V-5 COSMETICA, uguali a V-1 e V-3 del bot; V-3 e V-4 COSMETICHE, `DEFERITE` alla stessa PR; V-6 COSMETICA, righe superate in «Da fare sul Mac», corretta nello stato).
- **Riserve finali di #547 e #548** nello stato: `FATTA`. Il bot aveva segnalato che non c'erano (https://github.com/Gasss23/Gas/pull/547#pullrequestreview-6539723354, https://github.com/Gasss23/Gas/pull/548#pullrequestreview-6539830246).

---

## §2 GIT DIFF --STAT (sessione)

BASE = 5286da4b (merge-base con main).

```
 .claude/agents/memoria_revisore.md |   7 ++++++
 gas.py                             |   2 +-
 modules/gabbia/lavoro.py           |  41 ++++++++++++++++++++++----------
 modules/gabbia/proposta.py         |  17 ++++++++-----
 reports/bacheca.md                 |   1 +
 reports/diff_sessione.md           |  23 +++++++++---------
 reports/handoff.md                 | n/d
 reports/roadmap.md                 |   2 +-
 reports/stato_progetto.md          | 106 +++++++++++++++++++++------------------------------------------------------------
 reports/stato_storico.md           |  56 +++++++++++++++++++++++++++++++++++++++++++
 reports/ultimo_report.md           |  72 ++++++++++++++++++++++++++++---------------------------
 scripts/gabbia/LEGGIMI.md          |   4 +++-
 tests/test_unit_gabbia_lavoro.py   |  50 ++++++++++++++++++++++++++++++++++++++
 tests/test_unit_gabbia_proposta.py |  34 ++++++++++++++++++++------
```

NB: la riga di `reports/handoff.md` porta `n/d` (il suo conteggio non è misurabile mentre si scrive) e la riga di totale è tolta (regola «n/d», decisione dell'operatore del 24-10).

## §3 GIT LOG --ONELINE (sessione)

```
d8ea6063 Merge remote-tracking branch 'origin/main' into claude/mac-gabbia-fetta7
75211eb3 docs(fine-task): #570, note dopo la #567, verdetti da #1145-G a #1148-G; voci mergiate nello storico, stato e report
8d26083f fix(gabbia): niente PR da una raccolta incompleta, file esclusi da .gitignore detti nella PR
40e75e56 Merge remote-tracking branch 'origin/main' into claude/mac-gabbia-fetta7
03fd5331 chore(revisore): memoria review #1145-G e #1146-G
74960c3b fix(gabbia): /blocca non salva niente neanche con /sblocca subito dopo; note su 42b5072a
```

NB: il commit di fine-task che contiene questo file non compare in questo log, per costruzione.

## §4 VERDETTO DEL REVISORE (per commit motore)

Commit 74960c3b (`/blocca` e cosmetiche): review #1145-G su una prima versione, mai messa in un commit, e #1146-G su quella committata. Commit 8d26083f (S-2 e S-3 di M1): review #1147-G su una prima versione, mai messa in un commit, e #1148-G su quella committata. 03fd5331 è la memoria del revisore; il merge 40e75e56 porta main (#567) senza conflitti e senza cambiare file rispetto al ramo; 75211eb3 sono i report. Merge d8ea6063 (main con #547 e #548): review #1150-G. Verdetti integrali; tolte solo le note per chi committa, che il revisore ha messo fuori dal verdetto.

Review #1145-G:

## VERDETTO: APPROVATO CON RISERVE

Review #1145-G — note di bot (pullrequestreview-6539083913) e verifica esterna (issuecomment-8171889784) sulla #567 a 42b5072a. Diff in stage di `claude/mac-gabbia-fetta7`: 2 file, +69/−11, sha256 a6e16fc766644eb1c7fba1286182a2dddc935fc6650b703de566bfadebd52083, uguale prima e dopo la review. Nessuna ALTA o MEDIA: una BASSA e due COSMETICHE.

**Il codice è giusto; uno dei test nuovi è instabile e va corretto prima del push** (R-1145G-1), altrimenti può far rossa la CI.

**Le quattro cose che mi hai chiesto**
- **Lavori chiesti vicino al /blocca**: giusto. 9000 confronti in ogni verso senza pausa, nessuno sbagliato. Un lavoro chiesto subito dopo `/blocca` e `/sblocca` parte; uno chiesto un attimo prima no.
- **La data dei segni**: giusta. Resta un caso raro, che c'era già con `/ferma`: vedi nota 1.
- **Copie senza diario**: non nascondono processi vivi. In un lavoro vero, ogni volta che nella gabbia parte qualcosa il diario c'è già. Quando un diario vecchio viene tolto, è perché sta partendo un altro lavoro, che uccide tutto con la sonda.
- **L'uscita 1 nel log**: sì, può confondere: R-1145G-3.

**Elementi esaminati**
- `modules/gabbia/lavoro.py:642` — `bloccato()` vale anche dopo `/sblocca` — rischio: raccolta che riparte — ok. `/blocca` e `/sblocca` a pausa zero in cinque momenti del lavoro: mai un diff salvato.
- `modules/gabbia/lavoro.py:786` — raccolta saltata dopo `/blocca` — ok, mutante ucciso.
- `modules/gabbia/lavoro.py:258` — il segno si scrive prima del kill — ok: se non si riesce a scriverlo restano STOP e `FERMA`, come prima.
- `modules/gabbia/lavoro.py:331` — copia senza diario non contata — ok nel codice, ma il test non lo prova: R-1145G-2.
- `modules/gabbia/lavoro.py:1029` — riga nel log se il processo esce male — ok: dice solo il nome del comando, niente argomenti.

**Riserve**
- **R-1145G-1 BASSA** (`tests/test_unit_gabbia_lavoro.py:766`): `test_blocca_a_raccolta_partita_poi_sblocca` cade **3 volte su 40** lanciato da solo, e una volta nella mia suite completa.
  - Il lavoro a volte legge il motivo prima che `/sblocca` tolga lo STOP, e trova «bloccato dall'operatore (/sblocca per riaprire)». Il test pretende la frase senza la parentesi.
  - Il comportamento è giusto: niente viene salvato. Correzione provata: `e.motivo.startswith("bloccato dall'operatore")`, 0 cadute su 40.
- **R-1145G-2 COSMETICA**, due mutanti vivi:
  - `tests/test_unit_gabbia_lavoro.py:1573`: togliendo la correzione sulle copie senza diario i test restano verdi. La copia creata all'inizio viene tolta dal lavoro che parte dopo, quindi al controllo non c'è più. Basta crearla dopo quel lavoro: provato, così il mutante muore;
  - il controllo durante la raccolta che guarda di nuovo solo lo STOP: conta solo se il kill non riesce, e nessun test lo copre.
- **R-1145G-3 COSMETICA** (`modules/gabbia/lavoro.py:1029`): un lavoro fermato con `/ferma` e una PR rifiutata escono con 1, lo stesso codice di un errore di import. Nel log le due cose sono uguali, e ogni `/ferma` lascia un avviso. Basta aggiungere alla riga che 1 di solito vuol dire «non riuscito, già detto all'operatore», oppure un codice diverso per quel caso.

**Prove fatte** (in copie esportate dall'indice)
- Suite gabbia_lavoro, gabbia_proposta, gabbia e telegram_voce: 877 passed, 4 skipped, 1 failed (il test instabile).
- 8 mutanti miei: 6 uccisi, 2 vivi.

**Coerenza col progetto**: `/blocca` ora mantiene la promessa della docstring e del LEGGIMI («non salva niente»), nel verso della decisione 5. Nessuno slicing della cronologia, nessun output simulato, guardrail del kernel non toccati, eccezioni intercettate (§9).

**Rischio escluso, non verificato**
- macOS e i tempi veri dell'arresto sul Mac.
- Kernel non rilanciato: `gas.py` non cambia.
- Il giro da utente senza privilegi: la mia cartella di prova è chiusa a tutti tranne root.

Review #1146-G:

## VERDETTO: APPROVATO

Review #1146-G — PR #567, chiusura delle riserve della #1145-G. Diff in stage di `claude/mac-gabbia-fetta7` su 42b5072a, che comprende quello della #1145-G: 2 file, +77/−11, sha256 71ab96bbb8fb1198ab0ac9d611a2ae8a25ad872be9f0372d3b646eed8cb14b36, uguale prima e dopo la review. Nessuna riserva nuova.

Nel codice cambia solo il testo di una riga del log: per il resto vale il verdetto della #1145-G.

**Riserve chiuse**
- **R-1145G-1 BASSA**: il test che era instabile non è caduto nemmeno una volta su 60 giri, ognuno con tutti e due i casi. Prima cadeva 3 volte su 40.
- **R-1145G-2 COSMETICA**: gli stessi 8 mutanti della #1145-G ora muoiono tutti, compresi i due che erano vivi.
- **R-1145G-3 COSMETICA**: la riga del log dice cosa vuol dire di solito l'uscita 1.

**Elementi esaminati**
- `modules/gabbia/lavoro.py:1030` — nota sull'uscita 1 nel log — rischio: nascondere un errore vero — ok: la riga resta un avviso, dice «di solito» e non compare per gli altri codici.
- `tests/test_unit_gabbia_lavoro.py:772` — il motivo accettato con e senza la parentesi — rischio: un test troppo largo — ok: pretende ancora che sia bloccato, che non ci sia nessun diff e che finisca in fretta.
- `tests/test_unit_gabbia_lavoro.py:1585` — copia senza diario creata dopo il lavoro — ok, ora il test prova davvero la correzione.

**Prove fatte** (in copie esportate dall'indice)
- Suite gabbia_lavoro, gabbia_proposta, gabbia e telegram_voce: 879 passed, 4 skipped.

**Coerenza col progetto**: solo un testo di log e i test, nessun comportamento cambia. Nessuno slicing della cronologia, nessun output simulato, guardrail del kernel non toccati, eccezioni intercettate (§9).

**Rischio escluso, non verificato**
- macOS e i tempi veri dell'arresto sul Mac.
- Kernel non rilanciato: `gas.py` non cambia.
- Il giro da utente senza privilegi: la mia cartella di prova è chiusa a tutti tranne root.

Review #1147-G:

## VERDETTO: APPROVATO CON RISERVE

Review #1147-G — note del secondo passaggio di M1 sulla #567 (issuecomment-8173104259). Diff in stage di `claude/mac-gabbia-fetta7` su 40e75e56, con `main` 023dacfa dentro: 5 file, +30/−14, sha256 86f6d9293d61f2cbc94b47942990f6d5d97c32642f7f9d3931d53a7074ef7bc7, uguale prima e dopo la review. S-2 e S-3 sono chiuse. Nessuna ALTA, MEDIA o BASSA: una COSMETICA.

**Le tre cose che mi hai chiesto**
- **Schede salvate prima**: senza `esclusi` la PR si apre come prima, solo senza quella riga. `incompleto` c'era già, quindi il rifiuto vale anche per loro.
- **Valori strani**: un `incompleto` strano porta al rifiuto, nel verso sicuro. Un `esclusi` strano si scopre troppo tardi: R-1147G-1.
- **Lavori normali fermati?** Non ne ho trovati.
  - La raccolta vera sul repo intero di Gas esce intera.
  - Escono intere anche dieci situazioni che possono capitare: `.gitattributes` rotto, fine riga misti, un repo dentro il repo, collegamenti rotti, nomi con spazi e a capo, una pipe, un file da 60 MB, `.gitignore` strano.
  - Resta un'incognita: il git del Mac potrebbe lamentarsi sempre di qualcosa, e allora nessun lavoro sarebbe proponibile. Si vede col primo lavoro vero (nota 1).

**Elementi esaminati**
- `modules/gabbia/proposta.py:268` — raccolta incompleta rifiutata — rischio: una modifica sparita che finisce in una PR — ok: il rifiuto arriva prima di ogni chiamata a GitHub.
- `gas.py:9035` — al posto del comando Gas dice il perché — rischio: due criteri diversi — ok, è la stessa funzione.
- `modules/gabbia/lavoro.py:832` — numero degli esclusi nella scheda — ok, scritto dopo che è stato contato.
- `modules/gabbia/proposta.py:232` — il numero nel testo pubblico — rischio: dati privati — ok: solo il numero, nessun nome.
- `scripts/gabbia/LEGGIMI.md:114` — raccolte incomplete e file esclusi — ok, corrisponde al codice.

**Riserva**
- **R-1147G-1 COSMETICA** (`modules/gabbia/proposta.py:232`): se `esclusi` nella scheda non è un numero, Gas se ne accorge **dopo** aver spinto il ramo.
  - Riprodotto: il ramo resta sul fork senza PR, e il messaggio è «invalid literal for int()…» col valore dentro. Un numero negativo finisce nella PR così com'è.
  - È COSMETICA perché la scheda la scrive solo Gas: serve che qualcuno la cambi a mano.
  - Correzione provata: controllarlo in `_leggi` (`modules/gabbia/proposta.py:140`), insieme a commit e data. Così risponde «la scheda di questo lavoro è rovinata» senza spingere niente, e i 152 test della proposta restano verdi.

**Prove fatte** (in copie esportate dall'indice)
- Kernel: 1453 PASS, 0 FAIL. Suite gabbia_lavoro, gabbia_proposta e telegram_voce: 706 passed, 1 skipped.
- 5 mutanti miei: tutti uccisi.

**Coerenza col progetto**: segue i rilievi di M1 e va nel verso sicuro. La S-4 come limite dichiarato è già coperta: file segnati come delicati, avviso nella PR, regola nel LEGGIMI. Nessuno slicing della cronologia, nessun output simulato, guardrail del kernel non toccati, eccezioni intercettate (§9).

**Rischio escluso, non verificato**
- Una raccolta vera sul Mac, col suo git e il suo disco.
- GitHub e Telegram veri.
- Il giro da utente senza privilegi: la mia cartella di prova è chiusa a tutti tranne root.

Review #1148-G:

## VERDETTO: APPROVATO

Review #1148-G — PR #570, chiusura della riserva R-1147G-1. Diff in stage di `claude/mac-gabbia-fetta7` su 40e75e56, che comprende quello della #1147-G: 5 file, +44/−16, sha256 4ca9bdac290d20d115fe6d81b78429e3189986ff98ab744e01749068d7e02054, uguale prima e dopo la review. Nessuna riserva nuova.

Nel codice cambia solo il controllo della scheda: per il resto vale il verdetto della #1147-G.

**Riserva chiusa**
- **R-1147G-1 COSMETICA**: otto valori strani di `esclusi` (testo, lista, negativo, infinito, booleano, numero scritto come testo, vuoto) rispondono «la scheda di questo lavoro è rovinata». Nessun ramo spinto, e il valore non compare più nel messaggio.

**Elementi esaminati**
- `modules/gabbia/proposta.py:140` — schede salvate prima, senza `esclusi` — rischio: rifiutare lavori già fatti — ok: valgono zero e la PR si apre, senza quella riga.
- `modules/gabbia/proposta.py:142` — numero intero non negativo, booleani esclusi — rischio: un errore scoperto dopo il push — ok, il controllo è prima di ogni chiamata a GitHub.
- `modules/gabbia/proposta.py:234` — il numero nel testo della PR — ok: a quel punto è già controllato.

**Prove fatte** (in copie esportate dall'indice)
- Suite gabbia_proposta e gabbia_lavoro: 481 passed, 1 skipped.
- Rifatte le 12 prove sulle schede della #1147-G.
- 5 mutanti miei sulle righe nuove: tutti uccisi.

**Coerenza col progetto**: stringe un controllo nel verso sicuro. Nessuno slicing della cronologia, nessun output simulato, guardrail del kernel non toccati, eccezioni intercettate (§9).

**Rischio escluso, non verificato**
- macOS, GitHub e Telegram veri.
- Kernel non rilanciato: `gas.py` è uguale a quello della #1147-G, dove era 1453 PASS.
- Il giro da utente senza privilegi: la mia cartella di prova è chiusa a tutti tranne root.

Review #1150-G:

## VERDETTO: APPROVATO CON RISERVE

Review #1150-G — merge di main (5286da4b, con #547 e #548) in `claude/mac-gabbia-fetta7` sopra 75211eb3, in stage. 13 file, +1416/−20, hash 3c1a62dd8757aae476ffd2cbabdbedbb294bd58aec3a36f7853b945275fc5f63, uguale prima e dopo la review. Nessuna riserva ALTA, MEDIA o BASSA; due COSMETICHE, solo in `reports/stato_progetto.md`.

**1. Il merge non cambia il codice della fetta**
- La modifica del ramo rispetto a main è la stessa prima e dopo il merge. Il patch-id coincide per `modules`, `tests`, `scripts`, `brains`, hook, perimetro e CI (7df5104e6b85e2a7), e per `gas.py` (ac3bf07e13a351cf).
- I file di codice cambiati solo da main sono uguali a main. `gas.py` e la memoria del revisore sono uguali all'unione automatica. Nessun conflitto residuo, nessun marcatore.
- La testa nuova aggiunge quindi solo main e i report, che è la condizione posta da M1.

**Elementi esaminati**
- `gas.py:9193` — `lavora_cmd` passa `esito.incompleto` a `perche_no` prima di offrire `/proponi_`. È l'unica riga di `gas.py` che il ramo cambia rispetto a main. Rischio: unione automatica che pesta il codice della ricerca web. Esito: ok, main tocca altre funzioni.
- `gas.py:6534` — `_web_da_firmare`, arrivata da main, decide quando una ricerca va alla firma. Rischio: incontro con la strada di `/lavora` e `/proponi_`. Esito: ok, le due strade non si toccano.
- `modules/gabbia/lavoro.py:786` — dopo `/blocca` non parte nemmeno la raccolta. Rischio: controllo perso nel merge. Esito: ok, identico a 75211eb3.
- `modules/gabbia/lavoro.py:832` — la scheda scrive `incompleto` ed `esclusi`. Rischio: campi persi nel merge. Esito: ok, identico.
- `modules/gabbia/proposta.py:204` — rifiuto delle raccolte incomplete. L'ho provato su quattro file toccati da main (`modules/web/cerca.py`, `brains/claude_cli.py`, la sonda e il test nuovo). Esito: ok, si possono proporre se la raccolta è completa e sono rifiutati se è incompleta.
- `modules/gabbia/proposta.py:169` — ambiente chiuso del git della PR. Rischio: la chiave del motore di ricerca arriva a quel git. Esito: ok, prova vera con una chiave finta nell'ambiente, che lì non compare.
- `modules/gabbia/rete.py:38` — elenco dei siti permessi dalla gabbia. Rischio: il motore di ricerca raggiungibile da dentro. Esito: ok, `api.search.brave.com` non c'è.
- `modules/web/cerca.py:53` — indirizzo fisso del motore. Rischio: la gabbia carica questo modulo. Esito: ok, con i tre moduli della gabbia caricati `modules.web.cerca` non risulta importato.

**2. Report**
- **Niente perso:** in stato e storico non manca nessun identificativo di main o del ramo (numeri di PR, riserve, commenti, sigle dei commit).
- **Righe cambiate:** le righe di main che non sono uguali nello stato sono aggiornate lì oppure intere in `reports/stato_storico.md`.
- **Doppioni:** nessuno nuovo in stato, storico e bacheca.
- **Voci #547 e #548:** vere. Date e sigle dei merge confermate da GitHub. Riserve confrontate con i verdetti di M1 (issuecomment-8173254563, issuecomment-8173474869) e del bot (pullrequestreview-6539723354, pullrequestreview-6539830246).
- **Voce #570:** vera, salvo le due riserve sotto. Confrontata con M1 (issuecomment-8174030173) e bot (pullrequestreview-6539781157).
- **Gabbia da non reinstallare:** vero. Fra db9f6b12, installato sul Mac, e questo albero in `scripts/gabbia/` cambia solo il LEGGIMI.

**Riserve**
- **R-1150G-1 COSMETICA** (`reports/stato_progetto.md:141`): «V-2 e V-3 COSMETICHE, il diario di una copia rimasta e un commento in `proposta.py`» ha l'ordine invertito. Nel verdetto del bot la V-2 è il commento in testa a `proposta.py`, la V-3 è il diario.
- **R-1150G-2 COSMETICA** (`reports/stato_progetto.md:183`): la fetta sugli hook passa da «da assegnare» a «assegnata da M1 alla sotto-chat della gabbia (29-12)» senza una fonte. Non ne ho trovata in bacheca, in `reports/lavoro_parallelo.md` o nei commenti letti. Va indicata, per esempio «messaggio di M1 del 29-12».

**Antipattern (CLAUDE.md §5):** nessun taglio diretto della cronologia e nessun output di strumenti simulato nella parte del ramo; tetti e guardrail non toccati.

**Rischio escluso, non verificato:**
- Non ho rilanciato la suite, come richiesto: era ancora in corso e l'esito non è in questo verdetto.
- Non ho riesaminato a fondo il codice di #547 e #548, già passato da revisore, bot e M1 nelle sue PR: qui ho guardato solo l'incontro con la gabbia.
- macOS e la vera API di Brave non sono provati.

## §5 DELTA TEST DEL MOTORE

Prima = main; i file della gabbia in 5286da4b sono uguali a quelli di 023dacfa, dove li ho misurati. Dopo = albero del merge d8ea6063.

- `tests/test_unit_gabbia_lavoro.py`: `317 passed, 1 skipped` → `323 passed, 1 skipped`; `tests/test_unit_gabbia_proposta.py`: `150 passed` → `158 passed`; `tests/test_unit_gabbia.py`: `175 passed, 3 skipped`, invariato. Misurati su 8d26083f, stessi file.
- Insieme largo (le suite `test_unit_` di telegram, sottofondo, claude_cli, gate, voce, voice, manutenzione, dotenv, richieste, web_proxy, web_cerca e gabbia, 20 file), sull'albero unito: `3764 passed, 5 skipped`.
- gabbia + gabbia_lavoro + gabbia_proposta da utente senza privilegi (uid 65534), sull'albero unito: `658 passed, 2 skipped`.
- Kernel, sull'albero unito: `=== RIEPILOGO: 1471 PASS, 0 FAIL ===`. Erano 1453 prima di #547 e #548; questa PR non ne aggiunge.
- 17 mutanti miei sul codice nuovo: tutti uccisi; due erano vivi al primo giro e hanno chiesto un test migliore.

## §6 STATO CI

Run sul ramo al momento della scrittura (`gh api repos/Gasss23/Gas/actions/runs?branch=claude/mac-gabbia-fetta7`):

```
52443902149 verifica-bot 75211eb3 completed success
52443868526 verifica-bot 75211eb3 completed skipped
52443868178 verifica-bot 75211eb3 completed skipped
52443865681 CI 75211eb3 completed success
52442266438 verifica-bot 03fd5331 completed skipped
52437585037 CI 03fd5331 completed success
```

- 74960c3b: nessuna run su questo SHA; viaggia nello stesso push di 03fd5331, che ha la sua, verde.
- 40e75e56 e 8d26083f: nessuna run su questi SHA; viaggiano nello stesso push di 75211eb3, e il loro albero lo prova la sua run.
- 75211eb3: CI verde; `verifica-bot` neutral.
- d8ea6063 (merge): nessuna run su questo SHA; viaggia nello stesso push di questo commit di report.
- Commit di questo giro: run non ancora disponibile alla scrittura dell'handoff.

## §7 RISERVE APERTE

- Da fare su questa testa: CI, bot e verifica esterna.
- Per una PR dopo (dettagli nella riga della #570 in `reports/stato_progetto.md`):
  - S-1 BASSA, S-2, S-3 e S-4 COSMETICHE di M1 su 75211eb3;
  - V-1 BASSA, V-2 e V-3 COSMETICHE del bot su 75211eb3; V-2 BASSA e V-5 COSMETICA della verifica esterna sono le stesse; V-3 e V-4 COSMETICHE della verifica esterna;
  - R-1149G-1 BASSA e R-1149G-2 COSMETICA del revisore, trovate provando le correzioni delle note del bot, che non sono in questa PR.
- S-4 BASSA di M1 sulla #567: limite dichiarato.
- Hook con `python3 -c` senza `-I`: PR a parte, decisione 3 del §0.
- S-1 di M1 sulla #561, resto: il token di Claude della gabbia può uscire verso `github.com` e i registri; diventa MEDIA se non si può revocare, decisione 2 del §0.
- Limite: se l'ora del Mac torna indietro dopo un `/ferma` o un `/blocca`, i lavori nuovi restano fermi finché l'ora non lo raggiunge; rimedio nello stato.
- macOS (tempi veri dell'arresto), GitHub vero e Telegram vero non provati da qui.
- Le altre aperte sulla gabbia sono nella riga della #567 in `reports/stato_progetto.md`, «Riserve aperte».

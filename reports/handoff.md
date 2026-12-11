# HANDOFF — Dossier di fine sessione

**Sessione:** 2026-12-11 — R6, riserve basse della #463 (fetta di sicurezza piccola)

Sotto-chat di M1. Ramo `claude/r6-pin-riserve` da main `b7b7c169` (dopo il merge della #463). Richiesta di M1 dell'11-12: le due BASSE del suo secondo passaggio di sicurezza e le BASSE del bot sulla #463, su un ramo nuovo; PR da aprire quando la coda dei merge è vuota.

## §0 DECISIONI UMANE RICHIESTE

1. Merge della PR #467 (https://github.com/Gasss23/Gas/pull/467) col sì dell'operatore: secondo passaggio di sicurezza di M1 OK (11-12), bot e verifica esterna APPROVATO CON RISERVE (la MEDIA della verifica esterna era il conflitto con main, risolto).
2. Decisione 9 di `reports/stato_progetto.md` (scelta del pin applicata da M1 il 10-12) da confermare dall'operatore.

## §1 SCOPE & ESITO FETTE

- **Segno «non fidato» atomico** (M1, punto 1): `FATTA`. `modules/memory/store.py`: `upsert_contatto(..., non_fidato)` mette il segno sul canonico nella stessa transazione dell'INSERT; `update_stato_contatto(..., non_fidato)` nello stesso UPDATE; il segno non si toglie mai lì. `gas.py`: `run_turn` imposta `_scrittura_lead_non_fidata` intorno a `execute_tool_call` (try/finally) quando il turno ha letto testo di terzi; `_salva_contatto` e `_imposta_stato_contatto` lo passano. La marcatura separata resta come rete.
- **`_campo_pin`** (M1, punto 2; verifica esterna su a1deae39 V-3): `FATTA`. NFC, poi via Cf, Mn, Me, Co, Cn e U+2800.
- **Lead in attesa di firma** (bot su daa4a976 V-1): `FATTA`. `_esito_diario` → «[IN ATTESA] firma dell'operatore».
- **`_trova_contatto_per_id`** (bot su daa4a976 V-2, bot su 87200ccf V-1, R-961CN-1, R-961CN-2): `FATTA`.
- **Riserve della review #965-CN** (test di atomicità, 10 salti, formati veri): `FATTA` (review #966-CN APPROVATO).
- **R-957CN-1, R-932CN-3, R-934CN-2, R-935CN-1, contatto_id nel diario**: `SALTATA — fuori dalle BASSE chieste da M1 per questa fetta; restano nello stato`.
- **PR**: `FATTA` — #467, etichetta `verifica` (aperta su indicazione di M1 dell'11-12).
- **Secondo passaggio di M1 e bot sulla #467**: `FATTA` (commit `c368e970`, review #967-CN APPROVATO). `_CATEGORIE_VIA_PIN` con Cs (richiesta di M1); in `_trova_contatto_per_id` se `get_contatto` non trova l'id si legge la rubrica prima di dare il lead con chiave «#N» (V-1 BASSA del bot). Le altre 5 BASSE di M1 e le BASSE della verifica esterna nello stato.
- **Merge di origin/main `7e14f177`** (#451, #464; V-1 MEDIA della verifica esterna sulla #467): `FATTA` (commit `696aff45`). Codice unito in automatico; conflitti solo nei report. Review #968-CN APPROVATO.
- **Merge di origin/main `d9816b6a`** (#449): `FATTA`. Codice unito in automatico; conflitti solo nei report. Review #969-CN APPROVATO CON RISERVE (BASSE: verdetto del bot sulla #449 e cosmetiche, chiuse nello stato di questo commit).
- **Merge di origin/main `4e741caf`** (#465, solo documenti): `FATTA`. Conflitto solo nello stato; nessun file del perimetro, revisore non richiesto.

## §2 GIT DIFF --STAT (sessione)

```
 .claude/agents/memoria_revisore.md |   7 ++
 gas.py                             | 126 +++++++++++++++++++++++---------
 modules/memory/store.py            |  24 +++++--
 reports/diff_sessione.md           |  28 ++++----
 reports/handoff.md                 | n/d
 reports/stato_progetto.md          |  17 ++---
 reports/ultimo_report.md           |  36 ++++------
 tests/test_unit_kernel.py          | 144 ++++++++++++++++++++++++++++++++++++-
```

NB: regola «n/d» — il conteggio di `reports/handoff.md` non è misurabile mentre lo si scrive; riga di totale tolta. Base: `4e741caf` (main).

## §3 GIT LOG --ONELINE (sessione)

```
aea8ec5c merge: origin/main 4e741caf (#465, solo documenti) in claude/r6-pin-riserve (PR #467)
cba122ad docs(fine-task): R6 #467 — merge di main con la #449 (#969-CN), verdetto del bot sulla #449 nello stato
fcacd140 chore(revisore): memoria review #969 — APPROVATO CON RISERVE
19a9fdcb merge: origin/main d9816b6a (#449) in claude/r6-pin-riserve (PR #467)
732104c1 docs(fine-task): R6 #467 — verdetto #968-CN riemesso con le citazioni del ramo (gate B)
5e339dd4 chore(revisore): memoria review #968 — APPROVATO
ba036375 docs(fine-task): R6 #467 — Cs e priorità dell'id (#967-CN), merge di main (#968-CN), riserve basse di M1 nello stato
6a46034f chore(revisore): memoria review #968 — APPROVATO
696aff45 merge: origin/main 7e14f177 (#451 #464) in claude/r6-pin-riserve (PR #467)
c368e970 fix(memoria): R6 #467 — surrogati isolati fuori dal pin, l'id prima della chiave «#N» anche con get_contatto guasta
66644830 chore(revisore): memoria review #967 — APPROVATO
259f9d8c docs(fine-task): R6 riserve della #463 — PR #467 nei report
dfa3dca1 docs(fine-task): R6 riserve basse della #463 — report, stato e dossier con le review #965-CN e #966-CN (PR quando la coda dei merge è vuota)
2744baba test(memoria): R6 riserve #965-CN — atomicità del segno «non fidato» provata, catena di 10 salti, formati veri del parcheggio
c442c16f chore(revisore): memoria review #966 — APPROVATO
97231447 fix(memoria): R6 riserve basse della #463 — segno «non fidato» atomico, pin senza segni combinanti, ricorda per #id più robusto
555f6c3d chore(revisore): memoria review #965 — APPROVATO CON RISERVE
```

NB: il commit di fine-task che contiene questo file non compare in questo log, per costruzione. I merge portano in questo log solo i commit del ramo.

## §4 VERDETTO DEL REVISORE (per commit motore)

Cinque verdetti integrali: #965-CN sul commit `97231447`, #966-CN sul commit `2744baba`, #967-CN sul commit `c368e970`, #968-CN sul merge di main `696aff45` (riemesso); #969-CN sul merge di main con la #449.

### Review #965-CN (commit 97231447)

## VERDETTO: APPROVATO CON RISERVE

**Review #965-CN.** Fetta di sicurezza sulle riserve BASSE della #463. Diff staged sul ramo `claude/r6-pin-riserve` sopra b7b7c169: 3 file, +182/−41. Lo sha256 del diff staged è 6b10fc28, identico prima e dopo la review e dopo il salvataggio della memoria. Prima della review ho letto CLAUDE.md (§5, §8, §9), reports/stato_progetto.md (riserve «R6 pin-campi») e la memoria, compresa la lezione #806 sulle transazioni «legacy» di sqlite3.

**Elementi del diff esaminati**

1. `modules/memory/store.py:867` — con `non_fidato=True`, `upsert_contatto` mette il segno sul lead canonico (`_risolvi_canonico`) dentro la transazione aperta dall'INSERT.
   - Rischio esaminato: atomicità vera, e la lettura del canonico fuori dal lock (lezione #806).
   - Lettura del canonico: avviene DOPO l'INSERT, quindi col lock di scrittura già preso. Nessun altro processo può cambiare la catena `merged_into` in mezzo.
   - Sonda con un `sqlite3.OperationalError` iniettato fra INSERT e segno:
     - `upsert_contatto` restituisce None e la riga non esiste;
     - su un lead già esistente anche il nome torna com'era (tutto annullato);
     - con un TypeError fra le due scritture tutto viene annullato, ma l'eccezione sale (caso non realistico).
   - Con una lapide il segno va sul canonico, come in `marca_contatto_non_fidato`.
   - Esito: ok.
2. `modules/memory/store.py:898` — `non_fidato = CASE WHEN ? THEN 1 ELSE non_fidato END` nello stesso UPDATE del cambio di stato.
   - Rischio esaminato: che il segno si tolga.
   - Sonda: upsert senza flag dopo uno con flag, poi cambio di stato senza flag → il segno resta 1. Un id inesistente dà False. Uno stato non valido dà ValueError prima di toccare il DB.
   - Esito: ok.
3. `gas.py:6561` — `self._scrittura_lead_non_fidata = _lead_contaminato` intorno a `execute_tool_call`, con try/finally che lo rimette a False.
   - Rischio esaminato: flag che resta acceso, flag acceso in un turno pulito.
   - Dentro il try non c'è nessun yield, quindi la chiusura del generatore non lo lascia acceso.
   - La marcatura separata (`_marca_contatto_non_fidato`) resta come rete subito dopo.
   - Con più thread sullo stesso kernel il caso peggiore è il comportamento di prima.
   - Mutanti uccisi: «flag non azzerato» (T124i), «flag sempre acceso» (T22h e T74b4), «flag solo per salva_contatto» (T124i).
   - Esito: ok.
4. `gas.py:124` — `_campo_pin`: composizione NFC, poi via Cf, Mn, Me, Co, Cn e U+2800.
   - Rischio esaminato: rottura dei nomi normali, e NFC che ricrea caratteri già tolti da `_sanitize_memory_text`.
   - Scansione di tutti i code point fino a 0x10FFFF: 0 uscite con `<`, `>` o caratteri di controllo. NFC porta in ASCII solo `;`, il backtick e `K`, già ammessi.
   - Nomi provati: José (composto e scomposto), François, Müller, Đặng Nguyễn, Ελένη, Dvořák, İstanbul, 李小龙, 김민수 → intatti.
   - Thai e devanagari perdono i segni nel pin: «สมศักดิ์» → «สมศกด», «कुमार» → «कमार». È il limite scritto nel docstring, e riguarda solo il pin, non la rubrica.
   - Esito: ok.
5. `gas.py:3269` — `[IN ATTESA] firma dell'operatore` per i tre strumenti dei lead parcheggiati alla firma.
   - Rischio esaminato: un testo falso del modello che si presenta come parcheggio.
   - Il prefisso «Azione in attesa di approvazione umana» lo scrive solo `_parcheggia_e_notifica`; le uscite di `_salva_contatto` e `_imposta_stato_contatto` iniziano con testo fisso.
   - Nel pin l'etichetta non corrisponde a `_ESITO_PIN` e diventa «(dettagli con ricorda)». Non conta più in `_turno_tool_ko`.
   - Esito: ok.
6. `gas.py:5286` — `_trova_contatto_per_id`.
   - Rischio esaminato: regressioni rispetto al ramo «#id» di HEAD, e casi di ambiguità.
   - Coperto ora:
     - la nota quando l'id N e la chiave «#N» sono due lead diversi (dopo aver seguito la catena);
     - la catena di lapidi rotta a metà;
     - la rubrica letta con `includi_lapidi=True` quando fallisce solo `get_contatto`;
     - la rubrica vuota, che dà «Nessun lead».
   - Le note sono testo fisso con le sole cifre.
   - Esito: ok, salvo la cosmetica 1 sotto (riserva).
7. `tests/test_unit_kernel.py:15574`, `tests/test_unit_kernel.py:15594`, `tests/test_unit_kernel.py:15601`, `tests/test_unit_kernel.py:15607`, `tests/test_unit_kernel.py:15645` — T124i (con round-trip §7: lettura, salva_contatto, imposta_stato_contatto, risposta finale, con la marcatura separata disattivata), T124j, T124k, T124l.
   - Rischio esaminato: test vacui.
   - Mutanti: 17 su 18 uccisi. Elenco: upsert senza segno, cambio di stato che toglie il segno, flag non azzerato, cambio di stato e salvataggio senza flag, senza NFC, senza Mn, senza Cn, senza U+2800, senza [IN ATTESA], senza nota della chiave, senza lapidi, rubrica vuota trattata come non letta, catena rotta muta, rubrica per id tolta, flag sempre acceso, flag solo per salva_contatto.
   - Sopravvive solo «commit fra INSERT e segno», cioè due transazioni separate.
   - Esito: riserva (R-965CN-1).

**Suite** sull'indice esportato: kernel 1342 PASS, 0 FAIL, rc 0 (stesso numero dichiarato); `pytest tests/test_unit_crm.py` 228 passed. In `tests/` non esiste un file di test separato per la memoria: la memoria è provata dentro la suite del kernel.

**Wall of Shame:** nessuno slicing della history e nessuna simulazione di output dei tool. Il `range(10)` di `_segui` è un limite di salti, non tocca il ciclo agentico. Cap e `_get_window` non toccati.

**Riserve**
- **R-965CN-1 BASSA (solo test):** nessun test prova l'atomicità dichiarata. Il mutante «commit fra INSERT e segno» passa tutta la suite (1342/0). Serve un test che inietti un `sqlite3.Error` dopo l'INSERT (per esempio da `_risolvi_canonico`) e provi che il lead non resta scritto. Il codice è atomico, l'ho verificato con la sonda.
- **COSMETICA 1:** `_segui` (`gas.py:5300`) accetta 9 salti, non i 10 di HEAD e del docstring. Sondato: una catena di 10 salti dà «catena troppo lunga», mentre HEAD dava il canonico. È innocuo, perché l'invariante tiene la catena a 1.
- **COSMETICA 2:** T124k usa «(id=3)» e «approvata id=3», non i formati veri «(ID: 3).» e «pending id=3».
- **COSMETICA 3 (limite):** nel cambio di stato il canonico si risolve in una connessione separata prima dell'UPDATE. Se un altro processo fonde i lead proprio in mezzo, il segno va sulla lapide; la marcatura separata resta come rete.

**Rischi esplicitamente esclusi**
- Concorrenza vera fra processi (bot Telegram, voce e notte sullo stesso `.gas_memory.db`) e fallimento del commit per lock reale (SQLITE_BUSY): non riprodotti qui. Il rollback passa dallo stesso `with con:` della sonda.
- Comportamento sul Mac e sul VPS: non verificato.
- Resa dei nomi thai e devanagari nel pin: accettata come limite dichiarato, non valutata con l'operatore.

**Memoria:** riga «#965-CN — 2026-12-11 — APPROVATO CON RISERVE» e una lezione (atomicità: pretendere il test con errore iniettato dopo la prima scrittura) aggiunte in coda a `/home/user/Gas/.claude/agents/memoria_revisore.md`. Salvate con `scripts/commit_memoria_revisore.sh` nel commit 555f6c3d, che contiene solo quel file (+2 righe). Lo staged di gas.py, modules/memory/store.py e tests/test_unit_kernel.py è intatto (sha256 6b10fc28).

Output delle prove nello scratchpad:
- suite: `/tmp/claude-0/s/503663808920/scratchpad/k965.txt`
- mutanti: `/tmp/claude-0/s/503663808920/scratchpad/mut965_riepilogo.txt`

### Review #966-CN (commit 2744baba)

## VERDETTO: APPROVATO

**Review #966-CN.** Secondo giro sulle riserve di #965-CN. Diff staged sul ramo `claude/r6-pin-riserve` sopra 97231447: 2 file, +35/−3. Lo sha256 del diff staged è 238ce1cd, identico prima e dopo la review e dopo il salvataggio della memoria.

Ho controllato anche che 97231447 sia proprio quello che ho rivisto in #965-CN: `git diff 555f6c3d 97231447` sui 3 file dà sha256 6b10fc28, lo stesso del diff di allora.

Restano le stesse letture obbligatorie del giro #965-CN (CLAUDE.md §5, §8, §9, stato_progetto, memoria), più la lezione appena registrata sulle transazioni.

**Elementi del diff esaminati**

1. `tests/test_unit_kernel.py:15585` — test di atomicità (R-965CN-1). `_risolvi_canonico` viene sostituito sull'istanza da una funzione che solleva `OperationalError` dopo l'INSERT.
   - Il test controlla tre cose: un lead nuovo non resta scritto; un lead esistente conserva nome e segno di prima; tutti e due gli upsert restituiscono None.
   - Rischio esaminato: test vacuo, e un ripristino sbagliato della funzione.
   - Ripristino: rimettere sull'istanza la funzione presa dall'istanza funziona, perché la funzione non si lega all'oggetto e mantiene la firma giusta.
   - Mutanti:
     - «commit fra INSERT e segno» (due transazioni) → ucciso da questo test;
     - «errore del canonico ingoiato» (try/except intorno a `_risolvi_canonico`) → ucciso.
   - Esito: ok, R-965CN-1 chiusa.
2. `gas.py:5300` — il ciclo di `_segui` passa a `range(11)`.
   - Rischio esaminato: limite sbagliato di uno in più o in meno, e cicli.
   - Sonda con una memoria finta: 9 e 10 salti arrivano al canonico, 11 salti danno «catena troppo lunga» (come HEAD prima della #965). Il ciclo a→b→a finisce in 12 letture, 0,02 ms.
   - Il mutante `range(10)` è ucciso dal test nuovo (`tests/test_unit_kernel.py:15604`, catena di 10 salti con `get_contatto` finto).
   - Esito: ok, cosmetica 1 chiusa.
3. `tests/test_unit_kernel.py:15641` — T124k ora usa i formati veri «(ID: 3).» e «pending id=3», gli stessi che scrive `_parcheggia_e_notifica` (`gas.py:4252`).
   - Esito: ok, cosmetica 2 chiusa.

**Suite** sull'indice esportato: kernel 1344 PASS, 0 FAIL, rc 0 (stesso numero dichiarato). I 2 casi T124i nuovi sono PASS.

**Wall of Shame:** nessuno slicing della history e nessuna simulazione di output dei tool. Il `range(11)` è un limite di salti nella rubrica, non tocca il ciclo agentico di `run_turn` (cap 10 invariato).

**Note (solo COSMETICHE, non bloccanti)**
- I mutanti `range(12)` e `range(1000)` passano tutta la suite. Nessun test prova il limite in alto: manca un caso con 11 salti o con un ciclo che dia «catena troppo lunga». Era già così prima: in #957-CN il ciclo era stato provato solo con una sonda. Il limite resta finito in ogni caso.
- Se la lettura dell'undicesimo salto fallisce, il messaggio è «che non riesco a leggere» invece di «troppo lunga». È innocuo.
- Cosmetica 3 di #965-CN (nel cambio di stato il canonico si risolve prima dell'UPDATE): non toccata, resta un limite dichiarato, con la marcatura separata come rete.

**Rischi esplicitamente esclusi**
- Concorrenza vera fra processi sullo stesso `.gas_memory.db` e commit fallito per lock reale: non riprodotti qui. Il test simula l'errore con un'eccezione iniettata, non con un lock vero.
- Comportamento sul Mac e sul VPS: non verificato.

**Memoria:** riga «#966-CN — 2026-12-11 — APPROVATO» aggiunta in coda a `/home/user/Gas/.claude/agents/memoria_revisore.md` (nessuna lezione nuova). Salvata con `scripts/commit_memoria_revisore.sh` nel commit c442c16f, che contiene solo quel file (+1 riga). Lo staged di gas.py e tests/test_unit_kernel.py è intatto (sha256 238ce1cd).

Output delle prove nello scratchpad:
- suite: `/tmp/claude-0/s/503663808920/scratchpad/k966.txt`
- uscite dei mutanti: `/tmp/claude-0/s/503663808920/scratchpad/mut966`

### Review #967-CN (commit c368e970)

## VERDETTO: APPROVATO

**Review #967-CN.** Secondo passaggio di sicurezza di M1 e V-1 BASSA del bot sulla PR #467. Diff staged sul ramo `claude/r6-pin-riserve` sopra 259f9d8c: 2 file, +44/−5. Lo sha256 del diff staged è 2574192b, identico prima e dopo la review e dopo il salvataggio della memoria.

Ho controllato che sotto ci sia solo codice già rivisto:
- 2744baba è esattamente il diff di #966-CN (rifatto: sha256 238ce1cd);
- dfa3dca1 e 259f9d8c toccano solo reports/.

Restano valide le letture obbligatorie dei giri #965 e #966 (CLAUDE.md §5, §8, §9, stato_progetto, memoria).

**Elementi del diff esaminati**

1. `gas.py:124` — `_CATEGORIE_VIA_PIN` ora contiene anche «Cs» (docstring aggiornato: Cn dipende dalla versione di Unicode del Python).
   - Rischio esaminato: che si perdano caratteri veri, e che un surrogato arrivi davvero al pin.
   - Sonda:
     - `'a\udfffb'` → `'ab'` e `'x\ud800'` → `'x'`; su 2744baba restavano.
     - Le emoji vere (U+1F600) restano.
     - NFC con surrogati non solleva.
   - Contesto: un surrogato isolato non entra nella rubrica. `salva_contatto` con `"Lu\ud800ca"` dà «Errore eseguendo salva_contatto: … surrogates not allowed», preso da `execute_tool_call`, nessun crash. Il filtro sul pin è quindi una difesa in più (dati scritti per altre strade, righe del diario).
   - Mutante «senza Cs» → ucciso da `tests/test_unit_kernel.py:15638`.
   - Esito: ok.
2. `gas.py:5324` — se `get_contatto(n)` dà None, la rubrica (con le lapidi) si legge PRIMA di restituire il lead con chiave «#N»:
   - se l'id c'è, vince l'id; se la chiave «#N» è di un altro lead si aggiunge la nota (`gas.py:5337`);
   - se la rubrica è illeggibile si restituisce la chiave, con la nota «non so se esiste anche un lead con id N» (`gas.py:5331`);
   - se l'id manca, si restituisce la chiave senza nota (T124g4 resta verde).
   - Rischio esaminato: un guasto passeggero che fa vincere in silenzio un lead con chiave «#N», magari scritta da terzi, e regressioni sui casi già coperti.
   - Le note sono testo fisso con le sole cifre.
   - Mutanti:
     - ritorno presto della chiave → ucciso (`tests/test_unit_kernel.py:15688` e `tests/test_unit_kernel.py:15699`);
     - nota tolta a rubrica illeggibile → ucciso;
     - chiave ignorata a rubrica illeggibile → ucciso;
     - nota tolta nel ramo della rubrica → ucciso;
     - chiave finale tolta → ucciso (T124g4).
   - Esito: ok.
3. `tests/test_unit_kernel.py:15688`, `tests/test_unit_kernel.py:15699` — i due casi nuovi di T124l (get_contatto che fallisce con id e chiave «#N» di lead diversi; rubrica illeggibile con la chiave trovata).
   - Rischio esaminato: test vacui.
   - Sul codice di 2744baba tutti e due fallirebbero: là la chiave tornava subito e senza nota. Lo confermano i mutanti «ritorno presto» e «senza nota».
   - Esito: ok.

**Suite** sull'indice esportato: kernel 1347 PASS, 0 FAIL, rc 0 (stesso numero dichiarato). T124g, T124g4, T124j, T124l e il caso della rubrica vuota sono tutti PASS.

**Wall of Shame:** nessuno slicing della history e nessuna simulazione di output dei tool. Provider, cap del ciclo e `_get_window` non toccati.

**Note (solo COSMETICHE, non bloccanti)**
- Il mutante «nota anche quando la chiave «#N» è lo stesso lead con id N» passa la suite. Servirebbe un lead la cui chiave è proprio «#<suo id>» con `get_contatto` guasta: una coincidenza, con effetto solo una nota in più.
- Costo: ogni «#N» senza quell'id ora legge tutta la rubrica, lapidi comprese (piccola, accettabile).

**Rischi esplicitamente esclusi**
- Concorrenza fra processi e guasti veri del DB (lock): simulati con funzioni finte, non riprodotti.
- Comportamento con un Python che ha una versione di Unicode diversa (il limite sui Cn scritto nel docstring): non provato, qui c'è solo Python 3.13.
- Mac e VPS: non verificati.

**Memoria:** riga «#967-CN — 2026-12-11 — APPROVATO» aggiunta in coda a `/home/user/Gas/.claude/agents/memoria_revisore.md` (nessuna lezione nuova). Salvata con `scripts/commit_memoria_revisore.sh` nel commit 66644830, che contiene solo quel file (+1 riga). Lo staged di gas.py e tests/test_unit_kernel.py è intatto (sha256 2574192b).

Output delle prove nello scratchpad:
- suite: `/tmp/claude-0/s/503663808920/scratchpad/k967.txt`
- uscite dei mutanti: `/tmp/claude-0/s/503663808920/scratchpad/mut967`

### Review #968-CN (merge di origin/main 7e14f177, commit 696aff45; riemissione)

## VERDETTO: APPROVATO

Riemissione della review **#968-CN**, non una review nuova: stesso esito, stesso contenuto. Il gate B la rifiutava perché le citazioni erano di file arrivati da main o di report; ora ci sono 5 citazioni del codice del ramo, che ho controllato davvero nel merge. Oggetto: merge di origin/main 7e14f177 (porta la #451 R5 server e la #464 documenti) nel ramo `claude/r6-pin-riserve` (PR #467). HEAD della review c368e970, base b7b7c169. Merge committato in 696aff45, ora HEAD 5e339dd4. Il diff c368e970..696aff45 ha sha256 2a86c827, lo stesso del diff staged rivisto.

**Letture obbligatorie fatte**: CLAUDE.md (sez. 5, 8, 10), `reports/stato_progetto.md` (intestazione, «Su main», «PR aperte», riserve) e `.claude/agents/memoria_revisore.md` (le righe da #950 a #967).

**Codice del ramo: intatto nel merge** (blob uguali a c368e970, al merge 696aff45 e a HEAD; main non li tocca dalla base)
- `gas.py:124`: `_CATEGORIE_VIA_PIN` con Cs, il filtro dei campi del pin rivisto in #967-CN. Rischio esaminato: il merge riporta la versione di main senza Cf/Mn/Me/Co/Cn/Cs. Esito: ok, blob fabeef04 uguale al ramo.
- `gas.py:5324`: `_trova_contatto_per_id`, che legge la rubrica prima di dare la chiave «#N» (#967-CN). Rischio esaminato: perdita della priorità dell'id. Esito: ok, stesso blob.
- `modules/memory/store.py:867`: segno «non fidato» nella transazione dell'upsert, dopo l'INSERT (#965-CN). Rischio esaminato: atomicità persa nel merge. Esito: ok, blob 93e5028f uguale al ramo.
- `modules/memory/store.py:898`: il segno nello stesso UPDATE del cambio di stato, mai tolto. Rischio esaminato: come sopra. Esito: ok.
- `tests/test_unit_kernel.py:15585`: T124i, errore iniettato dopo l'INSERT (chiude R-965CN-1). Rischio esaminato: test del ramo perso o duplicato. Esito: ok, blob f2308bc0 uguale al ramo. Kernel sull'indice: 1347 PASS.

**Controllo a tre vie, file per file, fra base, HEAD, main e indice (25 file)**
- Codice e test del ramo: identici a HEAD. Sono `gas.py`, `modules/memory/store.py` e `tests/test_unit_kernel.py`.
- File portati da main, identici a main perché il ramo non li tocca: macchina di controllo, server e documenti.
- Indice contro main: dentro il perimetro di review differiscono solo quei 3 file. Nessun file della macchina di controllo è diverso da main.
- Nessuna voce non risolta e nessun marcatore di conflitto.

**Contesto da main** (citazioni di contesto: i file sono arrivati da main, il loro blob è identico a main)
- `.claude/perimetro_review.txt:39`: aggiunge `scripts/server/` al perimetro. Esito: ok, nessun indebolimento.
- `.github/workflows/ci.yml:287`: passo «Run server suite», con `if: always()` e `pipefail`, senza `paths-ignore`. Esito: ok.
- `tests/test_unit_server.py:40`: test di shellcheck, saltato se manca. Saltato qui insieme a `tests/test_unit_server.py:156` (caso «da root»); in CI shellcheck c'è. Esito: ok.
- `scripts/server/installa_server.sh:1`: file nuovo, blob identico a main, già rivisto nella #451 (review #939-941-R5, #949/#952-R5-merge). Esito: ok.

**Memoria e report**
- Memoria: indice = main + le 4 righe del ramo, che partono da `.claude/agents/memoria_revisore.md:2212`. Confronto esatto, main prima. Nella prima emissione avevo scritto riga 2216, ed era sbagliato: nell'indice il file aveva 2215 righe.
- Stato: rispetto a main cambiano solo intestazione 7e14f177 (`reports/stato_progetto.md:8`), #464 fra le mergiate (`reports/stato_progetto.md:32`), #467 aggiornata (`reports/stato_progetto.md:50`), #464 segnata MERGIATA (`reports/stato_progetto.md:51`) e le 5 BASSE del secondo passaggio di M1 nelle riserve R6 (`reports/stato_progetto.md:112`).
- Log di sessione: identici a HEAD (regola 3).

**Suite, rifatte da me sull'indice esportato e su main esportato**
- Kernel sull'indice: 1347 PASS, 0 FAIL.
- Kernel su main: 1333 PASS, 0 FAIL. Il delta del ramo è +14 (9 + 2 + 3 di #965, #966 e #967-CN).
- Server sull'indice: 32 passed, 2 skipped.

**COSMETICHE**
1. `reports/stato_progetto.md:4`: «Ultimo aggiornamento» diceva «main 927b3abc». Corretta dopo la review in ba036375.
2. `reports/stato_progetto.md:23` e `reports/stato_progetto.md:26`: la #458 compare due volte in «Su main». Viene da main ed è ancora aperta.
3. `reports/stato_progetto.md:47`: «tolte poi le PR mergiate» non citava la #464. Corretta dopo la review in ba036375.

**Rischi esplicitamente esclusi**
- Non ho confrontato le 5 BASSE di M1 con la loro fonte, che sta in chat.
- Non ho rivisto nel merito `scripts/server/` (già rivisto, blob uguali a main).
- Shellcheck non è installato qui: lo copre la CI.
- Nessuna prova su un server Netcup vero.
- Non ho rivisto nel merito ba036375 (solo reports/, fuori dal perimetro): ho solo letto le righe dello stato citate qui.

### Review #969-CN (merge di origin/main d9816b6a)

## VERDETTO: APPROVATO CON RISERVE

Review #969-CN. Merge in corso di origin/main d9816b6a (porta la #449, R6 regole fisse) nel ramo `claude/r6-pin-riserve` (PR #467). HEAD 732104c1, base 7e14f177. Lo sha256 del diff staged è cd4d9c78 e non è cambiato tra prima e dopo la review. In tutto 8 file, +242/−12.

Ho fatto le letture obbligatorie: CLAUDE.md §5, lo stato in modo mirato e la mia memoria (lezioni #814-CRM, R-924CRM-1 e successive, 2210). Nel diff non ci sono slicing della history né output di tool simulati. `_get_window` e il tetto delle 10 iterazioni non sono toccati.

**Elementi del diff esaminati**
- `gas.py:124`: `_CATEGORIE_VIA_PIN` con Cs, codice del ramo. Rischio esaminato: perso o sovrascritto nell'unione con `_TOOL_LETTURA_REGOLE` di main, che sta a poche righe (`gas.py:161`). Esito: ok. git merge-file a tre vie dà lo stesso testo dell'indice. Le righe indice−main hanno lo stesso hash di base→HEAD e quelle indice−HEAD lo stesso di base→main.
- `gas.py:5346`: `_trova_contatto_per_id` del ramo (pin «#N»). Rischio esaminato: un'interazione con le regole fisse. Esito: ok. Il pezzo è intatto e le regole non passano da `ricorda`.
- `gas.py:3329`: `_esito_diario`, dove un'azione in attesa di firma diventa «[IN ATTESA]». Rischio esaminato: `read_file` del file delle regole che scrive testo nel diario. Esito: ok. Per `read_file` nel diario va solo il conteggio dei caratteri.
- `gas.py:6634`: il segno «non fidato» del ramo, messo nella stessa transazione della scrittura del lead. Rischio esaminato: `regole_pin` di main (`gas.py:6449`) che sporca la contaminazione o il segno. Esito: ok. `regole_pin` va solo al ramo Opus del payload e non tocca né `_pin_non_fidato` né `_finestra_e_contaminata`. Le regole sono lette con `errors="replace"`, quindi non portano surrogati isolati (il caso Cs del ramo).
- `modules/memory/store.py:867`: `non_fidato` scritto nella stessa transazione dell'upsert. Rischio esaminato: un blob diverso dal ramo. Esito: ok, il blob è uguale a HEAD e main non tocca il file.
- `tests/test_unit_kernel.py:15585`: T124i del ramo. `tests/test_unit_kernel.py:15804`: T122a di main, messo dopo i blocchi del ramo. Rischio esaminato: un blocco perso o duplicato. Esito: ok. Il merge a tre vie coincide con l'indice. Nell'output ci sono 6 controlli T122 e 37 T124 PASS.
- Suite: l'ho rilanciata io sull'indice esportato (checkout-index nella scratchpad). Kernel **1353 PASS, 0 FAIL, rc 0**, cioè main 1339 (dichiarato nell'handoff della #449) più i 14 del ramo. Coincide con quanto dichiarato.
- Perimetro: tra indice e main nel perimetro cambiano solo `gas.py`, `modules/memory/store.py` e `tests/test_unit_kernel.py`. `.gitignore`, `gas_regole.example.md`, `modules/gate/gate.py` e `reports/roadmap.md` sono uguali a main. I 3 log di sessione sono uguali a HEAD (regola 3). La memoria è esattamente base + righe di main + righe del ramo, in quest'ordine.

**Riserve**
- R-969CN-1 BASSA (stato): manca nello stato la V-1 BASSA del bot sull'head finale della #449 (18999bb9). Con `GAS_SOLO_OPUS=0` le risposte del forte che citano «chi non contattare» restano nella storia e possono arrivare ai gratuiti. Va aggiunta tra le riserve della #449, accanto a R-944R6-1, insieme al verdetto del bot sull'head (APPROVATO CON RISERVE, merge col sì dell'operatore). È la terza recidiva di R-924CRM-1.
- COSMETICA: la riga «Ultimo aggiornamento» dello stato (`reports/stato_progetto.md:4`) dice ancora «main 7e14f177» e non nomina la #449.
- COSMETICA: due finding su 732104c1 non sono nello stato. La V-2 BASSA della verifica esterna (l'handoff §2 dà +5 righe di memoria, sono +6) si chiude col nuovo handoff. La V-2 COSMETICA del bot (il corpo della PR è rimasto indietro) si chiude aggiornando il corpo della PR. Le BASSE su 732104c1 portate nello stato (U+FFFC, `merged_into` verso un id assente, manca il test degli 11 salti) ci sono e corrispondono ai commenti su GitHub.
- Nota: l'elenco «Mergiate il 10-12» contiene anche PR dell'11-12. Arriva così da main.

**Rischio escluso**: non ho rifatto mutanti sul codice unito né provato `GAS_SOLO_OPUS=0` dal vivo. È un merge pulito a tre vie di due parti già passate da review e mutanti (#939/#944-R6, #965–#967-CN), e la loro interazione l'ho controllata leggendo il codice, non eseguendolo. Non ho lanciato la suite del server né quella del CRM: il merge non tocca quei file.

**Memoria**: la riga #969-CN è scritta in /home/user/Gas/.claude/agents/memoria_revisore.md nel working tree e NON è in staging (stato `MM`, l'hash del diff staged resta cd4d9c78). Non ho lanciato `commit_memoria_revisore.sh`: con un merge in corso git rifiuta il commit parziale (lezione del 2026-12-10). Nessuna lezione nuova.

## §5 DELTA TEST DEL MOTORE

`python tests/test_unit_kernel.py` con `HF_HUB_OFFLINE=1` (nel container il modello di embedding non si scarica: T30e in SKIP):

```
main b7b7c169:        === RIEPILOGO: 1333 PASS, 0 FAIL ===
97231447:             === RIEPILOGO: 1342 PASS, 0 FAIL ===
2744baba:             === RIEPILOGO: 1344 PASS, 0 FAIL ===
c368e970:             === RIEPILOGO: 1347 PASS, 0 FAIL ===
main 7e14f177:        === RIEPILOGO: 1333 PASS, 0 FAIL ===
dopo il merge:        === RIEPILOGO: 1347 PASS, 0 FAIL === (server: 32 passed, 2 skipped)
main d9816b6a:        === RIEPILOGO: 1339 PASS, 0 FAIL === (dichiarato dalla #449)
dopo il 2° merge:     === RIEPILOGO: 1353 PASS, 0 FAIL ===
```

+14 controlli del ramo (T124i ×5, T124j ×2, T124k, T124l ×6). `pytest tests/test_unit_crm.py`: 228 passed. Round-trip §7: T124i (lettura, salva_contatto, imposta_stato_contatto, risposta finale, con la marcatura separata che fallisce). Output: `/tmp/claude-0/s/503663808920/scratchpad/kpr2.txt`.

## §6 STATO CI

- `259f9d8c` (PR #467): unit-suite, handoff-check e verifica-bot success; bot APPROVATO CON RISERVE, V-1 BASSA (id e chiave «#N» con `get_contatto` guasta → corretta in `c368e970`).
- Verifica esterna su `259f9d8c`: APPROVATO CON RISERVE (https://github.com/Gasss23/Gas/pull/467#issuecomment-7625418730): V-1 MEDIA (PR in conflitto con main → risolto col merge `696aff45`), V-2 BASSA (Cn dipende dalla versione di Unicode → nel docstring), V-3 BASSA (Mn mutila anche nomi latini non precomposti → nello stato), V-4 COSMETICA.
- `732104c1`: unit-suite, handoff-check e verifica-bot success; bot APPROVATO CON RISERVE (V-1 e V-2 COSMETICHE: `merged_into` verso un id assente con rubrica letta; corpo della PR indietro → aggiornato). Verifica esterna APPROVATO CON RISERVE (https://github.com/Gasss23/Gas/pull/467#issuecomment-7626427977): V-1 BASSA U+FFFC (nello stato), V-2 BASSA conteggio della memoria in §2 (rigenerato qui), V-3 COSMETICA. Poi la #449 e la #465 l'hanno rimessa in conflitto (`cba122ad`, merge della #449, non aspettato).
- Commit di fine-task: run non ancora disponibili alla scrittura.

## §7 RISERVE APERTE

- Dal secondo passaggio di M1 sulla #467 (BASSE, nello stato): Mn mutila nomi senza forma composta; Cn dipende dalla versione di Unicode; scrittura contaminata verso una lapide (dato sulla lapide, segno sul canonico); `_ESITO_PIN` non riconosce [IN ATTESA]; `ricorda` mostra nome e note senza filtro nel risultato dello strumento.
- Da #965-CN/#966-CN: nel cambio di stato il canonico si risolve prima dell'UPDATE (limite; la marcatura separata resta come rete); nessun test sul limite alto della catena di lapidi (11 salti); nomi in thai o devanagari perdono i segni nel pin (limite dichiarato).
- Fuori da questa fetta, nello stato: R-957CN-1, R-932CN-3, R-934CN-2, R-935CN-1, contatto_id nel diario.
- 👤 Decisione 9 da confermare dall'operatore (§0).

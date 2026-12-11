# HANDOFF — Dossier di fine sessione

**Sessione:** 2026-12-11 — R6, riserve basse della #463 (fetta di sicurezza piccola)

Sotto-chat di M1. Ramo `claude/r6-pin-riserve` da main `b7b7c169` (dopo il merge della #463). Richiesta di M1 dell'11-12: le due BASSE del suo secondo passaggio di sicurezza e le BASSE del bot sulla #463, su un ramo nuovo; PR da aprire quando la coda dei merge è vuota.

## §0 DECISIONI UMANE RICHIESTE

1. PR NON ancora aperta, per indicazione di M1 (si apre quando la coda dei merge è vuota). Poi verifica esterna e secondo passaggio di sicurezza di M1; merge col sì dell'operatore.
2. Decisione 9 di `reports/stato_progetto.md` (scelta del pin applicata da M1 il 10-12) da confermare dall'operatore.

## §1 SCOPE & ESITO FETTE

- **Segno «non fidato» atomico** (M1, punto 1): `FATTA`. `modules/memory/store.py`: `upsert_contatto(..., non_fidato)` mette il segno sul canonico nella stessa transazione dell'INSERT; `update_stato_contatto(..., non_fidato)` nello stesso UPDATE; il segno non si toglie mai lì. `gas.py`: `run_turn` imposta `_scrittura_lead_non_fidata` intorno a `execute_tool_call` (try/finally) quando il turno ha letto testo di terzi; `_salva_contatto` e `_imposta_stato_contatto` lo passano. La marcatura separata resta come rete.
- **`_campo_pin`** (M1, punto 2; verifica esterna su a1deae39 V-3): `FATTA`. NFC, poi via Cf, Mn, Me, Co, Cn e U+2800.
- **Lead in attesa di firma** (bot su daa4a976 V-1): `FATTA`. `_esito_diario` → «[IN ATTESA] firma dell'operatore».
- **`_trova_contatto_per_id`** (bot su daa4a976 V-2, bot su 87200ccf V-1, R-961CN-1, R-961CN-2): `FATTA`.
- **Riserve della review #965-CN** (test di atomicità, 10 salti, formati veri): `FATTA` (review #966-CN APPROVATO).
- **R-957CN-1, R-932CN-3, R-934CN-2, R-935CN-1, contatto_id nel diario**: `SALTATA — fuori dalle BASSE chieste da M1 per questa fetta; restano nello stato`.
- **PR**: `DEFERITA — indicazione di M1: dopo la coda dei merge`.

## §2 GIT DIFF --STAT (sessione)

```
 .claude/agents/memoria_revisore.md |   3 +
 gas.py                             | 113 ++++++++++++++++++++++++-----------
 modules/memory/store.py            |  24 ++++++--
 reports/diff_sessione.md           |  13 ++--
 reports/handoff.md                 | n/d
 reports/stato_progetto.md          |   9 +--
 reports/ultimo_report.md           |  27 ++++-----
 tests/test_unit_kernel.py          | 118 ++++++++++++++++++++++++++++++++++++-
```

NB: regola «n/d» — il conteggio di `reports/handoff.md` non è misurabile mentre lo si scrive; riga di totale tolta. Base: `b7b7c169` (main).

## §3 GIT LOG --ONELINE (sessione)

```
2744baba test(memoria): R6 riserve #965-CN — atomicità del segno «non fidato» provata, catena di 10 salti, formati veri del parcheggio
c442c16f chore(revisore): memoria review #966 — APPROVATO
97231447 fix(memoria): R6 riserve basse della #463 — segno «non fidato» atomico, pin senza segni combinanti, ricorda per #id più robusto
555f6c3d chore(revisore): memoria review #965 — APPROVATO CON RISERVE
```

NB: il commit di fine-task che contiene questo file non compare in questo log, per costruzione.

## §4 VERDETTO DEL REVISORE (per commit motore)

Due verdetti integrali: #965-CN sul commit `97231447`, #966-CN sul commit `2744baba`.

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

## §5 DELTA TEST DEL MOTORE

`python tests/test_unit_kernel.py` con `HF_HUB_OFFLINE=1` (nel container il modello di embedding non si scarica: T30e in SKIP):

```
main b7b7c169:        === RIEPILOGO: 1333 PASS, 0 FAIL ===
97231447:             === RIEPILOGO: 1342 PASS, 0 FAIL ===
2744baba:             === RIEPILOGO: 1344 PASS, 0 FAIL ===
```

+11 controlli (T124i ×5, T124j, T124k, T124l ×4). `pytest tests/test_unit_crm.py`: 228 passed. Round-trip §7: T124i (lettura, salva_contatto, imposta_stato_contatto, risposta finale, con la marcatura separata che fallisce). Output: `/tmp/claude-0/s/503663808920/scratchpad/kpr2.txt`.

## §6 STATO CI

Ramo pushato senza PR (nessuna etichetta): il bot non parte senza PR ed etichetta. Le run del ramo si leggono con `gh api repos/Gasss23/Gas/actions/runs?branch=claude/r6-pin-riserve`; alla scrittura non sono ancora disponibili.

## §7 RISERVE APERTE

- Da #965-CN/#966-CN: nel cambio di stato il canonico si risolve prima dell'UPDATE (limite; la marcatura separata resta come rete); nessun test sul limite alto della catena di lapidi (11 salti); nomi in thai o devanagari perdono i segni nel pin (limite dichiarato).
- Fuori da questa fetta, nello stato: R-957CN-1, R-932CN-3, R-934CN-2, R-935CN-1, contatto_id nel diario.
- 👤 Decisione 9 da confermare dall'operatore (§0).

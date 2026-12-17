# HANDOFF — Dossier di fine sessione

**Sessione:** 2026-12-15 — R6, riserve minori della memoria (#463, #467)

Sotto-chat di M1. Ramo `claude/r6-riserve-minori` da main `79d2d668`. Richiesta di M1 del 15-12: le riserve minori ancora aperte della memoria R6 in «Riserve aperte», senza toccare la decisione 9.

## §0 DECISIONI UMANE RICHIESTE

1. Merge della PR #481 (https://github.com/Gasss23/Gas/pull/481) col sì dell'operatore, dopo bot e verifica esterna.
2. Decisione 9 di `reports/stato_progetto.md` (scelta del pin applicata da M1 il 10-12): ancora da confermare dall'operatore; questa fetta non la tocca.

## §1 SCOPE & ESITO FETTE

- **Tipi del pin solo noti** (R-930CN-2, R-957CN-1, R-985CN-1): `FATTA`. `_tipi_diario_noti` (strumenti dello schema, del sottofondo, di segna_passo e manutenzione; tipi del kernel e dei moduli) e `tipi_noti` di `_riga_diario_pin`; tipi dei moduli riservati in `_tipo_diario_tool`.
- **Esito solo dal kernel** (R-930CN-3, bot #447 V-1, #467 punto 4, R-985CN-2/3, R-986CN-1): `FATTA`. `_ESITO_PIN` sul separatore del kernel con [IN ATTESA], solo per le righe degli strumenti; `_senza_barre` sugli argomenti e sul nome riservato; [IN ATTESA] nel diario dal segnale del cancello (`_esito_diario(in_attesa=...)`).
- **contatto_id nel diario dei lead**: `FATTA`. `_contatto_id_diario`; `contatto_id` in `_diario_log_tool`/`_diario_log`.
- **Piccole** (U+FFFC; segno sulla lapide scritta, #467 punto 3; nota «non è nella rubrica»; schema di ricorda; R-935CN-1; test degli 11 salti): `FATTA`.
- **Decisione 9 e riserve legate (R-932CN-3, Mn/Cn nel pin)**: `SALTATA — richiesta di M1: la decisione 9 aspetta l'operatore`.
- **R-934CN-2, `ricorda` senza filtro, canonico prima dell'UPDATE, doppione «Azione già in attesa…», «approvata id=N» senza contatto_id**: `SALTATA — limiti dichiarati o cosmetiche preesistenti, nello stato`.
- **Merge di origin/main `d1297918`** (#478, #477): `FATTA`. Codice unito in automatico; conflitti solo nei report. Review #988-CN-merge APPROVATO CON RISERVE (BASSE: conteggio dei test, #477 nella lista del pull, verdetto del bot sulla #477; chiuse in questo commit).
- **Merge di origin/main `ffa92163`** (#468, solo documenti): `FATTA`. Conflitti solo nei report; nessun file del perimetro, revisore non richiesto.
- **Secondo passaggio di sicurezza di M1 sulla #481**: OK. MEDIA-BASSA corretta (commit sopra 50c3aa1c, review #989-CN APPROVATO): nelle righe col nome riservato l'esito si cerca dopo il separatore del nome. Le due BASSE di M1 nello stato.
- **Bot su 8cf5b9d6, V-1 BASSA** (strumento chiamato «tool_nome_riservato»): non riproducibile per il nome esatto (`_diario_log_tool` confronta il tipo restituito, review #990-CN); tenuta come irrigidimento: anche le varianti di maiuscole e spazi sono rimappate e col prefisso. Test round-trip in T126b. Review #990-CN APPROVATO CON RISERVE.
- **PR**: `FATTA` — #481, etichetta `verifica`.

## §2 GIT DIFF --STAT (sessione)

```
 .claude/agents/memoria_revisore.md |  12 +++
 gas.py                             | 142 +++++++++++++++++++++------
 modules/memory/store.py            |   7 +-
 reports/diff_sessione.md           |  20 ++--
 reports/handoff.md                 | n/d
 reports/stato_progetto.md          |  13 +--
 reports/ultimo_report.md           |  66 ++++---------
 tests/test_unit_kernel.py          | 194 +++++++++++++++++++++++++++++++++++--
```

NB: regola «n/d» — il conteggio di `reports/handoff.md` non è misurabile mentre lo si scrive; riga di totale tolta. Base: `ffa92163` (main).

## §3 GIT LOG --ONELINE (sessione)

```
8c59bf46 fix(memoria): R6 #481 — anche il nome «tool_nome_riservato» è riservato (irrigidimento, bot #481 V-1)
ea513368 chore(revisore): memoria review #990 — APPROVATO CON RISERVE
8cf5b9d6 docs(fine-task): R6 #481 — correzione del secondo passaggio di M1 (#989-CN), riserve basse nello stato
d7a23002 fix(memoria): R6 #481 — nelle righe col nome riservato l'esito si cerca dopo il separatore del nome
b6eddbb5 chore(revisore): memoria review #989 — APPROVATO
50c3aa1c docs(fine-task): R6 #481 — merge di main con la #468, esiti di bot e verifica esterna su 3ee15e22, §3 completo
6cda31c0 merge: origin/main ffa92163 (#468, solo documenti) in claude/r6-riserve-minori (PR #481)
3ee15e22 docs(fine-task): R6 riserve minori — PR #481 nei report
3a4f0186 docs(fine-task): R6 riserve minori — merge di main con #478 e #477 (#988-CN-merge), conteggi dei test corretti, #477 nella lista del pull
b1c32849 chore(revisore): memoria review #988 — APPROVATO CON RISERVE
f7e3ea56 merge: origin/main d1297918 (#478 #477) in claude/r6-riserve-minori
0dbe229d docs(fine-task): R6 riserve minori della memoria — report, stato e dossier con le review #985-CN, #986-CN, #987-CN
a864e186 fix(memoria): R6 R-986CN-1 — [IN ATTESA] nel diario solo dal segnale del cancello, mai dal testo dell'output
407ffd9e chore(revisore): memoria review #987 — APPROVATO
d8cadf58 fix(memoria): R6 riserve #985-CN — segna_passo e manutenzione tra i tipi noti, esito solo per le righe degli strumenti, [IN ATTESA] per ogni parcheggio
e6736819 chore(revisore): memoria review #986 — APPROVATO CON RISERVE
1e4036e8 fix(memoria): R6 riserve minori — tipi del pin solo noti, esito dal separatore del kernel, contatto_id nel diario dei lead
87609acc chore(revisore): memoria review #985 — APPROVATO CON RISERVE
```

NB: qui ci sono tutti i commit del ramo dalla base, compresi quelli dei report; manca solo il commit di fine-task che contiene questo file, per costruzione. I merge portano in questo log solo i commit del ramo.

## §4 VERDETTO DEL REVISORE (per commit motore)

Sei verdetti integrali: #985-CN sul commit `1e4036e8`, #986-CN sul commit `d8cadf58`, #987-CN sul commit `a864e186`, #988-CN-merge sul merge di main, #989-CN sulla correzione del secondo passaggio di M1, #990-CN sull'irrigidimento del nome riservato.

### Review #985-CN (commit 1e4036e8)

## VERDETTO: APPROVATO CON RISERVE

Review **#985-CN**, ramo `claude/r6-riserve-minori` sopra main 79d2d668. Il diff staged tocca 3 file (+215/−30). Lo sha256 del diff staged è 1005e2e4, uguale prima e dopo la review; l'indice coincide col working tree.

Prima della review ho letto CLAUDE.md (sez. 5, 8, 9), le riserve R6 in reports/stato_progetto.md (righe 140-141) e la memoria (#955-CN…#969-CN, lezioni sul pin del 10-12).

**Prove sull'indice esportato**
- Suite kernel: 1373 PASS, 0 FAIL, rc 0.
- `pytest tests/test_unit_crm.py tests/test_unit_notte.py`: 520 passed.

**Elementi del diff esaminati**
1. `gas.py:3411` — `_tipi_diario_noti` mette insieme `tools_schema`, STRUMENTO_SOTTOFONDO, `_TIPI_DIARIO_KERNEL` e `_TIPI_DIARIO_ALTRI`. Rischio esaminato: un tipo reale che finisce nascosto. **Esito: riserva R-985CN-1.**
   - Ho controllato tutte le scritture nel diario: kernel (recap*, apprendimento, turno_fine, tool call, firme), store (merge_snapshot, merge_evento, contatto_fidato, sospetto_duplicato_email/telefono), CRM (crm_conversione) e notte. Sono tutte coperte tranne due strumenti offerti al modello solo in alcuni turni: `segna_passo` (STRUMENTO_SEGNA_PASSO, nel sottofondo) e `manutenzione` (STRUMENTO_MANUTENZIONE, nei turni a testo).
   - Sonda su un kernel vero: nel pin escono `[azione] [OK] passo 2 → fatto` e `[azione] [OK]`, mentre prima uscivano `[segna_passo] …` e `[manutenzione] [OK]`.
   - Proprio il tipo che ha un campo del kernel previsto dalla decisione 9 perde il nome. Nessun test se ne accorge.
2. `gas.py:4967` — `tipi_noti` passato a `_riga_diario_pin`. Anche la variante anonima usa lo stesso `tipo` già filtrato, quindi R-957CN-1 è chiusa su tutti e due i pin. Esito: ok.
3. `gas.py:1177` e `gas.py:1258` — `_ESITO_PIN.search` prende il primo « | [OK|KO|IN ATTESA]». Rischio esaminato: l'etichetta presa dal testo. Esito per le righe delle tool call: ok, perché gli argomenti hanno «¦» e il primo tag è quello del kernel (T126a caso 3, T126c). **Esito per le righe dei moduli: riserva R-985CN-2** (vedi sotto).
4. `gas.py:6748` — `_senza_barre` sul riassunto degli argomenti. Rischio esaminato: rompere `_FILE_PIN`, `_PASSO_PIN` e `_NOTTE_PIN`. Esito: ok.
   - Sonda: `path='doc/ab.txt' | [OK]` dà `[OK] ab.txt`; segna_passo dà `passo 3 → fatto`; la notte scrive senza separatore.
   - Con grep su gas.py, modules/ e scripts/ non ho trovato altri lettori del formato.
5. `gas.py:3449` — `_senza_barre` sul nome riservato. Non cambia nulla: un nome è riservato solo se, in casefold, è un tipo del kernel, quindi non può contenere «|». Il mutante resta vivo ma è equivalente. Esito: ok.
6. `gas.py:3424` e `gas.py:6751` — `_contatto_id_diario`. Rischi esaminati: eccezione nel loop, cambio del pin anonimo o della contaminazione. Esito: ok.
   - Il codice è dentro try/except, con warning e ritorno None.
   - Sonda: pin pieno e pin anonimo identici con e senza contatto_id, `_pin_non_fidato` uguale. Le righe dei lead erano già omesse all'anonimo (`_TOOL_DATI_LEAD`).
   - Il nome del lead che `_fmt_evento_datato` aggiunge in `ricorda(query)` arriva solo al forte: ricorda sta in `_TOOL_DATI_LEAD` e in UNTRUSTED_INPUT_TOOLS.
   - Tutti i finti dei test accettano `**kw`.
7. `modules/memory/store.py:876` — segno «non fidato» sul canonico e sulla riga scritta, nella stessa transazione. Esito: ok.
   - Le lapidi restano fuori da `leggi_contatti()` di default, quindi `gas fida-contatto` non le elenca.
   - T126d uccide sia il mutante «solo canonico» sia quello «solo riga».
8. `gas.py:5446` e `gas.py:5477` — `da_rubrica`. Se la rubrica è stata letta (con le lapidi) e il puntatore va verso un id assente, la risposta è «non è nella rubrica». Esito: ok.
9. `gas.py:138` — U+FFFC aggiunto a `_INVISIBILE_PIN`. Esito: ok.
10. `tests/test_unit_kernel.py:15843` — email di 84 caratteri. La parte locale è di 60 caratteri (≤64), quindi la regex la accetta e la respinge solo il tetto di 80 (lezione del 2026-12-10). Il mutante «tetto tolto» viene ucciso. Esito: ok.
11. `tests/test_unit_kernel.py:16109` — T126f, round-trip §7 col forte: salva_contatto → imposta_stato_contatto → final. `ricorda` ritrova le due righe tramite contatto_id. Esito: ok.

**Mutanti: 16 uccisi su 20**
- Uccisi:
  - esito con findall sull'ultimo tag;
  - [IN ATTESA] tolto;
  - separatore tolto;
  - `_senza_barre` che restituisce il testo intatto;
  - `_senza_barre` tolto dal punto di chiamata;
  - tipi_noti tolto dal punto di chiamata;
  - noto sempre vero;
  - sospetto_duplicato/tool_nome_riservato tolti;
  - contatto_id sempre None;
  - contatto_id non passato;
  - da_rubrica tolto;
  - U+FFFC tolto;
  - segno solo sul canonico;
  - segno solo sulla riga;
  - range(12) (vivo in #966-CN);
  - tetto degli 80 caratteri tolto.
- Vivi:
  - `_senza_barre` sul nome riservato (equivalente);
  - contatto_id anche quando l'esito è KO (innocuo);
  - tipi del kernel tolti dall'elenco (manca un test: merge_* e contatto_fidato non compaiono mai nel pin);
  - in_sottofondo tolto (manca un test).
- Nota: il primo mutante findall che avevo scritto era rotto (IndexError, 19 FAIL). L'ho rifatto con un gruppo di cattura: 1 FAIL, ucciso da T126a.

**Riserve**
- **R-985CN-1 BASSA** (perdita di informazione, nessun impatto di sicurezza): in `_tipi_diario_noti` mancano `self.STRUMENTO_SEGNA_PASSO` e `self.STRUMENTO_MANUTENZIONE`. Consiglio di correggerla in questa stessa fetta: basta una riga nel giro e un caso in T126b con le righe `segna_passo` e `manutenzione` nel pin di un kernel vero. Poi va rivisto il delta.
- **R-985CN-2 BASSA** (solo l'etichetta, mai testo): le righe scritte dai moduli non hanno un esito del kernel. Se il loro testo di terzi contiene « | [OK]» (chiavi in `sospetto_duplicato_*`, JSON del lead in `merge_snapshot`), prendono ancora l'etichetta.
  - Sonda: con la chiave `'x | [OK] y'` il pin mostra `[sospetto_duplicato_email] [OK]`.
  - Il docstring di `_riga_diario_pin` dice «una riga senza esito del kernel non prende etichette dal suo testo»: è più di quanto il codice garantisce.
  - Proposta: applicare `_ESITO_PIN` solo ai tipi delle tool call (non a `_TIPI_DIARIO_KERNEL` e non a `_TIPI_DIARIO_ALTRI`, salvo tool_nome_riservato), più un caso in T126a.
- **R-985CN-3 BASSA, preesistente e fuori dal diff, ma ora più visibile**: write_file e avvisa_operatore parcheggiati alla firma vanno nel diario come `pending id=N | [OK] Azione in attesa…`. Nel pin escono quindi come `[write_file] [OK]`, mentre per i lead lo stesso caso dà `[IN ATTESA]` (sonda su `_esito_diario`). Proposta: `_esito_diario` dia `[IN ATTESA]` per ogni «Azione in attesa di approvazione umana».
- **COSMETICHE**
  - `notte`, `crm_conversione` e `sospetto_*` non sono riservati: uno strumento inventato con quel nome compare col suo tipo, anche se solo come etichetta fissa e, al cancello, con `[KO]`.
  - Il docstring dice «subito dopo il PRIMO separatore», ma nelle righe col nome riservato il tag sta dopo il secondo.
  - Le righe «approvata id=N» (gas.py:4630) non portano il contatto_id.

**Rischi esclusi, cioè cosa NON ho verificato**
- Il comportamento su un `.gas_memory.db` reale del Mac, con righe vecchie (tipi non più esistenti che ora diventano «azione», « | [KO]» dentro argomenti scritti prima di `_senza_barre`): non ho accesso al DB dell'operatore. Il limite è dichiarato nel docstring.
- Un processo in sottofondo vero che scrive `segna_passo`: R-985CN-1 è provata leggendo il codice dell'offerta e con `append_diario` diretto su un kernel vero, non con un compito reale.
- Nessuna prova con un modello reale.

**Memoria del revisore**: ho aggiunto la riga `#985-CN` e due lezioni, committate da sole con `scripts/commit_memoria_revisore.sh` (commit 87609acc, 1 file, +3). Lo staged non è stato toccato: dopo il commit lo sha del diff è ancora 1005e2e4.

File rilevanti:
- /home/user/Gas/gas.py
- /home/user/Gas/modules/memory/store.py
- /home/user/Gas/tests/test_unit_kernel.py
- /home/user/Gas/.claude/agents/memoria_revisore.md
- Output della suite: /tmp/claude-0/s/503663808920/scratchpad/cn126_kernel.txt
- Mutanti: /tmp/claude-0/s/503663808920/scratchpad/probe126/

### Review #986-CN (commit d8cadf58)

## VERDETTO: APPROVATO CON RISERVE

Review **#986-CN**. È il nuovo giro, con numero nuovo, su `claude/r6-riserve-minori` sopra 1e4036e8.
- Il diff staged tocca 2 file (+42/−10); sha256 50cdb32c, uguale prima e dopo la review. L'indice coincide col working tree.
- Ho controllato che 1e4036e8 sia proprio il diff di #985-CN: `git diff 87609acc 1e4036e8` dà di nuovo lo sha 1005e2e4.
- Prima di questo giro ho riletto le lezioni di #985-CN e il mio verdetto #985-CN in memoria.

**Prove sull'indice esportato**
- Suite kernel: 1376 PASS, 0 FAIL, rc 0.
- `pytest tests/test_unit_crm.py tests/test_unit_notte.py`: 520 passed.

**Elementi del diff esaminati**
1. `gas.py:3423` — `_tipi_diario_noti` ora comprende anche STRUMENTO_SEGNA_PASSO e STRUMENTO_MANUTENZIONE, oltre a STRUMENTO_SOTTOFONDO. Rischio esaminato: tipi reali nascosti. Esito: ok, **R-985CN-1 chiusa**.
   - Sonda su un kernel vero: nel pin escono `[segna_passo] [OK] passo 2 → fatto`, `[manutenzione] [OK]` e `[in_sottofondo] [OK]`.
2. `gas.py:1261` — `da_tool` cerca l'esito solo nelle righe delle tool call e in tool_nome_riservato. Rischio esaminato: righe che perdono un esito vero. Esito: ok, **R-985CN-2 chiusa**.
   - Nessuno dei tipi del kernel e dei moduli (recap*, apprendimento, turno_fine, contatto_fidato, merge_*, notte, crm_conversione, sospetto_*) scrive un tag del kernel.
   - Sonde: `sospetto_duplicato_email` con « | [OK]» nella chiave e `merge_snapshot` con « | [OK]» nel JSON danno entrambi «(dettagli con ricorda)».
   - Una riga col nome riservato (`nome='recap' ¦ x | [KO] …`) dà `[KO]`.
   - Il docstring a `gas.py:1247` ora dice il vero.
3. `gas.py:3365` — `[IN ATTESA]` per ogni «Azione in attesa di approvazione umana». Rischio esaminato: output di terzi con quel prefisso. Esito: **R-985CN-3 chiusa** (write_file, avvisa_operatore e salva_contatto parcheggiati danno tutti `[IN ATTESA]`), ma con la **riserva R-986CN-1** qui sotto.
4. `gas.py:3414` — vengono riservati anche notte, crm_conversione e sospetto_*. Rischio esaminato: rimappare una scrittura legittima. Esito: ok.
   - Notte, CRM e store scrivono con `_diario_log` / `append_diario`, mai con `_diario_log_tool`.
   - `" CRM_Conversione "` e `"Sospetto_Duplicato_Telefono"` diventano tool_nome_riservato.
5. `tests/test_unit_kernel.py:16051` e `tests/test_unit_kernel.py:16064` — nuovi casi di T126b sul pin di un kernel vero, sul parcheggio e sui nomi riservati. Esito: ok, a parte un mutante vivo (vedi sotto).

**Mutanti del delta: 7 uccisi su 8**
- Uccisi:
  - segna_passo tolto;
  - manutenzione tolta;
  - in_sottofondo tolto;
  - tipi del kernel tolti (i due vivi di #985-CN ora muoiono);
  - `da_tool` sempre vero;
  - `[IN ATTESA]` solo per i lead;
  - nomi riservati come prima.
- **Vivo**: «`da_tool` senza la clausola `t == _TIPO_TOOL_RISERVATO`». Con quel mutante le righe col nome riservato perdono l'etichetta e nessun test se ne accorge.

**Riserve**
- **R-986CN-1 BASSA** (etichetta nel diario, mai nel pin): il controllo sul prefisso «Azione in attesa di approvazione umana» prima valeva solo per i lead, che hanno output del kernel. Ora vale per tutti gli strumenti, compresi quelli il cui output è testo di terzi.
  - Sonda: read_file di un file che inizia con quella frase scrive nel diario `[IN ATTESA] firma dell'operatore` invece di `[OK] N caratteri letti`.
  - Un run_command eseguito con uno stdout così (out = stdout + stderr) scrive lo stesso al posto di `[OK] exit=… stdout=…`. Questo va contro R-c4b3-1 («mai dal testo dell'output, che è di terzi»).
  - read_file e run_command sono tipi di rumore, quindi l'effetto arriva solo nel diario e in `ricorda`. Restano corretti il conteggio dei KO e l'esito delle firme (che per run_command usa la meta).
  - Proposta: in run_turn usare il segnale del kernel (`_cancello == "in_attesa"`) per l'esito del diario, oppure escludere dal controllo read_file e run_command eseguito. Per run_command parcheggiato `[IN ATTESA]` è giusto e va tenuto.
- **COSMETICA (test)**: aggiungere a T126a una riga `tool_nome_riservato` con esito, così il mutante vivo muore.
- **COSMETICA (preesistente)**: il doppione «Azione già in attesa di approvazione umana…» resta `[OK]` per gli strumenti che non sono lead e `[KO]` per i lead.
- Le righe «approvata id=N» senza contatto_id restano come sono, come deciso.

**Rischi esclusi, cioè cosa NON ho verificato**
- Un run_command eseguito davvero dentro bwrap con quello stdout: R-986CN-1 su run_command viene dalla lettura del codice (`gas.py`, `out = res.stdout + res.stderr`). Per read_file invece c'è una sonda vera.
- Un compito in sottofondo reale che scrive `segna_passo`.
- Il `.gas_memory.db` del Mac con righe vecchie.
- Nessuna prova con un modello reale.

**Memoria del revisore**: ho aggiunto la riga `#986-CN` e una lezione, committate da sole con `scripts/commit_memoria_revisore.sh` (commit e6736819, 1 file, +2). Lo staged non è stato toccato: dopo il commit lo sha del diff è ancora 50cdb32c.

File rilevanti:
- /home/user/Gas/gas.py
- /home/user/Gas/tests/test_unit_kernel.py
- /home/user/Gas/.claude/agents/memoria_revisore.md
- Output della suite: /tmp/claude-0/s/503663808920/scratchpad/cn127_kernel.txt
- Mutanti e sonde: /tmp/claude-0/s/503663808920/scratchpad/probe126/

### Review #987-CN (commit a864e186)

## VERDETTO: APPROVATO

Review **#987-CN**. Nuovo giro, con numero nuovo, su `claude/r6-riserve-minori` sopra d8cadf58.
- Il diff staged tocca 2 file (+28/−12); sha256 7d74963d, uguale prima e dopo la review. L'indice coincide col working tree.
- Ho controllato che d8cadf58 sia proprio il diff di #986-CN: `git diff e6736819 d8cadf58` dà di nuovo lo sha 50cdb32c.

**Prove sull'indice esportato**
- Suite kernel: 1378 PASS, 0 FAIL, rc 0.
- `pytest tests/test_unit_crm.py tests/test_unit_notte.py`: 520 passed.

**Elementi del diff esaminati**
1. `gas.py:3365` — `[IN ATTESA]` solo se arriva `in_attesa=True` (firma a `gas.py:3359`). Il testo dell'output non conta più. Rischio esaminato: un output di terzi che si spaccia per un parcheggio. Esito: ok, **R-986CN-1 chiusa**.
   - Sonda: read_file di un file che inizia con «Azione in attesa di approvazione umana» dà `[OK] 76 caratteri letti` (nel giro #986-CN dava `[IN ATTESA] firma dell'operatore`).
   - Il ramo dei lead ora guarda solo «Successo»: un lead parcheggiato viene deciso dallo stesso segnale, che arriva prima.
2. `gas.py:6749` — in run_turn `in_attesa=_cancello == "in_attesa"`. Rischio esaminato: un segnale che non viene dal kernel. Esito: ok.
   - `_cancello = "in_attesa"` si scrive in un solo punto, nel ramo del parcheggio. Lo decide l'uscita di `_parcheggia_e_notifica`, che è testo del kernel.
   - `_cancello` è inizializzato a None prima di tutti i rami.
   - Il percorso delle firme (`gas.py:4593`, `gas.py:4603`) non passa il segnale. È corretto: lì l'azione si esegue e non si parcheggia mai.
3. `tests/test_unit_kernel.py:5174` — T70g, round-trip §7 vero: un run_command parcheggiato dal cancello scrive «| [IN ATTESA] firma dell'operatore» nel diario e non «| [OK]». Esito: ok.
4. `tests/test_unit_kernel.py:16037` — T126a, riga col nome riservato con l'esito dopo il secondo separatore. Uccide il mutante rimasto vivo in #986-CN. Esito: ok.
5. `tests/test_unit_kernel.py:16077` — T126b, read_file e run_command con la frase del parcheggio non danno `[IN ATTESA]`. Esito: ok.

**Mutanti del delta: 5 uccisi su 5**
- segnale False al punto di chiamata: T70g;
- segnale «qualunque cancello» (`_cancello is not None`): T77v, il run_command negato diventerebbe [IN ATTESA];
- testo dell'output di nuovo valido: T126b;
- `da_tool` senza la clausola del nome riservato: T126a;
- ramo [IN ATTESA] tolto: T70g, T124k, T126b.

**Note, nessuna riserva**
- Il doppione «Azione già in attesa…» resta com'era: preesistente e cosmetico, come deciso.
- Per un lead parcheggiato non c'è un round-trip vero (T124k è un test unitario con `in_attesa=True`). Il percorso però è lo stesso del run_command coperto da T70g.

**Rischi esclusi, cioè cosa NON ho verificato**
- Un run_command eseguito davvero dentro bwrap con quello stdout. L'esito normale l'ho provato con `_esito_diario` (T126b) e leggendo il codice, non con un'esecuzione reale.
- Il `.gas_memory.db` del Mac con le righe vecchie: le righe «pending … | [OK] Azione in attesa…» già scritte restano `[OK]`, perché il diario è immutabile.
- Nessuna prova con un modello reale.

**Memoria del revisore**: ho aggiunto la riga `#987-CN` (nessuna lezione nuova), committata da sola con `scripts/commit_memoria_revisore.sh` (commit 407ffd9e, 1 file, +1). Lo staged non è stato toccato: dopo il commit lo sha del diff è ancora 7d74963d.

File rilevanti:
- /home/user/Gas/gas.py
- /home/user/Gas/tests/test_unit_kernel.py
- /home/user/Gas/.claude/agents/memoria_revisore.md
- Output della suite: /tmp/claude-0/s/503663808920/scratchpad/cn128_kernel.txt
- Mutanti: /tmp/claude-0/s/503663808920/scratchpad/probe126/

### Review #988-CN-merge (merge di origin/main d1297918)

## VERDETTO: APPROVATO CON RISERVE

Review #988-CN-merge: merge in corso di origin/main d1297918 (#478 e #477) nel ramo `claude/r6-riserve-minori`. HEAD 0dbe229d, base 79d2d668. Lo sha256 del diff staged è 29855c9a, lo stesso prima e dopo la riga di memoria.

**Elementi del diff esaminati**
- `gas.py:8033`: la riga di main (#478) taglia le lezioni scartate a 80 caratteri prima di espanderle. Rischio esaminato: un'interferenza col pin del ramo. Esito ok. `_lezione_visibile` (`gas.py:119`) usa `_CATEGORIE_VIETATE_LEZIONE`. `_INVISIBILE_PIN` del ramo (`gas.py:138`) è una costante diversa. Ho rifatto il merge a tre vie di gas.py con `git merge-file` ed è uguale byte per byte all'indice.
- `gas.py:3359` e `gas.py:3418`: `_esito_diario` e `_tipi_diario_noti` del ramo sono arrivati intatti. Rischio esaminato: che main tocchi pin, diario o esito. Esito ok. Su gas.py main cambia solo il blocco di `_stampa_riflessione`.
- `tests/test_unit_kernel.py:4549` (T68w2) e `tests/test_unit_kernel.py:10037` (T80lz4), di main, insieme a `tests/test_unit_kernel.py:16168` (T126f round-trip), del ramo. Rischio esaminato: test persi o duplicati nell'unione. Esito ok. Il merge-file a tre vie è uguale all'indice. Le etichette PASS dell'indice coincidono esattamente con main più (HEAD − base).
- `reports/stato_progetto.md:44`: la #477 è tra le mergiate, tolta dalle aperte, e l'intestazione è aggiornata a d1297918. Esito ok. Lo stato è il merge-file a tre vie più le sole modifiche chieste. Esito riserva per `reports/stato_progetto.md:59` e `reports/stato_progetto.md:162`, vedi R-988CNM-2.
- Altri file. modules/backup/cifrato.py, modules/telegram/bot.py e i test di backup e voce sono uguali a MAIN. modules/memory/store.py e i log di sessione sono uguali a HEAD. `ls-files -u` è vuoto, i marcatori sono 0 e `--check` è pulito. Il perimetro differisce da main solo in gas.py, modules/memory/store.py e tests/test_unit_kernel.py. La memoria è base + main + ramo, in quest'ordine, esatta.

**Suite rifatte da me su esportazioni con `git archive` e `checkout-index`**
- Kernel: base 79d2d668 1365, main d1297918 1367, HEAD 1378, indice 1380 PASS, 0 FAIL, rc 0.
- pytest backup + voce + CRM + notte sull'indice: 672 passed (152 + 520).

**Riserve**
- **R-988CNM-1 BASSA.** Il ramo aggiunge 13 controlli, non 25. Anche la premessa «main + 25» della richiesta è sbagliata. Il conto giusto è 1380 = main 1367 + 13 del ramo, cioè 1378 − 1365 sulla base esportata. La «base 1353» di `reports/ultimo_report.md:13` e `reports/handoff.md:259`, e il «+25 controlli» dell'handoff, vengono da `/tmp/claude-0/s/503663808920/scratchpad/kpr5.txt`. Quel file è dell'11-12, più vecchio della base 79d2d668 che è del 15-12. Va corretto nei log del ramo al fine-task del merge.
- **R-988CNM-2 BASSA.** La #477 cambia modules/backup/cifrato.py, che gira sul Mac quando l'operatore lancia il backup. Manca nella lista del pull (`reports/stato_progetto.md:162`). Manca anche nella riga «il 15-12 anche #478» delle mergiate (`reports/stato_progetto.md:59`). Se l'operatore ha già fatto il pull dopo la #478, la lista attuale non gli dice di rifarlo.
- **COSMETICA (recidiva R-924CRM-1).** Lo stato non cita il verdetto del bot sull'head finale della #477, c9c0c0ae (review 6356032029, APPROVATO CON RISERVE); cita solo 8ec5e8a7. Il contenuto è quasi tutto già nello stato: V-1 BASSA = R-983R4-1. Della V-2 COSMETICA mancano solo due punti: la variabile `saltati` non corrisponde alla docstring, e lo stato scrive «; Chiusa» con la maiuscola alla voce R-962R4-1. Sull'head finale non c'è una verifica esterna, c'è solo il commento 7719568995 su 8ec5e8a7.

**Rischi esclusi**
- Non ho rifatto i mutanti, perché il codice è un'unione pulita senza righe nuove. Quelli del ramo sono nelle review #985, #986 e #987.
- Il comportamento sul Mac (backup e bot dopo il pull) non è verificabile qui.
- Non ho controllato la CI sull'head del merge, che non è ancora committato.

**Memoria**
- Ho aggiunto in coda a `/home/user/Gas/.claude/agents/memoria_revisore.md` la riga #988-CN-merge e una lezione: il conto della base va rifatto sull'esportazione del commit base, mai preso da un output dello scratchpad più vecchio del commit.
- La riga è solo nel working tree, NON in staging. Non ho lanciato `commit_memoria_revisore.sh` perché il merge è in corso. L'indice resta 29855c9a.

### Review #989-CN (correzione del secondo passaggio di M1)

## VERDETTO: APPROVATO

Review **#989-CN**. Nuovo giro, con numero nuovo, su `claude/r6-riserve-minori` (PR #481) sopra 50c3aa1c.
- Il diff staged tocca 2 file (+24/−2); sha256 bc71d4a8, uguale prima e dopo la review. L'indice coincide col working tree.
- I due merge di main entrati dopo #987-CN (#988-CN-merge, già rivisto, e #468, solo documenti) non fanno parte di questo diff e non li ho rivisti di nuovo.

**Prove sull'indice esportato**
- Suite kernel: 1381 PASS, 0 FAIL, rc 0.

**Elementi del diff esaminati**
1. `gas.py:1267` e `gas.py:1270` — per `_TIPO_TOOL_RISERVATO` l'esito si cerca solo dopo il primo « | », cioè dopo il separatore del nome. Rischio esaminato: un tag scelto dal modello all'inizio degli argomenti. Esito: ok, **finding MEDIA-BASSA di M1 chiuso**.
   - Sonda sulla stessa riga `nome='recap' | [OK]='x' | [KO] Operazione negata`, costruita con `_riassumi_args` e `_senza_barre` veri: su HEAD dà `[OK]` (il bug c'era davvero), sull'indice dà `[KO]`.
   - Il nome riservato passa da `_senza_barre(repr(...))`, che toglie le barre. Gli argomenti passano anch'essi da `_senza_barre`. Quindi il primo « | » della riga è sempre quello del nome.
2. Casi vicini, sondati sull'indice. Esito: ok.
   - Parcheggio col nome riservato (`nome='recap' | pending id=3 | [IN ATTESA] …`) dà `[IN ATTESA]`.
   - Riga senza separatore dà «(dettagli con ricorda)», perché si cerca da `len(d)`.
   - Righe normali che cominciano con `[OK]='x' | [KO]` danno `[KO]`, uguale a HEAD: senza un « | » davanti, il tag iniziale non combacia.
   - Le righe [NON FIDATO] restano omesse prima di arrivare a `_riga_diario_pin`.
3. `gas.py:1247` — il docstring dice dove si cerca l'esito nelle righe col nome riservato e perché. Esito: ok.
4. `tests/test_unit_kernel.py:16060` — caso nuovo in T126a, `nome='recap' | [OK]='x' | [KO] negato` → `[KO]`. Esito: ok.
5. `tests/test_unit_kernel.py:16130` — T126c, round-trip §7 vero.
   - Lo strumento «recap» con argomento `{"[OK]": "x"}` arriva al cancello e viene negato.
   - Il diario ha una sola riga tool_nome_riservato, che contiene `[OK]=`.
   - Il pin del turno dopo mostra `[tool_nome_riservato] [KO]` e non `[OK]`.
   - Esito: ok.

**Mutanti del delta: 3 uccisi su 3**
- ricerca dall'inizio (`if False`): T126a, T126c;
- ricerca da `k` senza `+3`, che ricadrebbe sul separatore del nome: T126a, T126c;
- salto applicato a tutti i tipi: 19 FAIL (T21a, T65a, T114f…).
- Non ho lanciato il mutante «k<0 → 0» perché è equivalente: senza « | » nessun tag può combaciare.

**Note**: nessuna riserva. Questo caso mi era sfuggito in #985-CN e #986-CN. L'ha trovato il secondo passaggio di M1 e l'ho registrato come lezione.

**Rischi esclusi, cioè cosa NON ho verificato**
- Le righe tool_nome_riservato vecchie, scritte prima di `_senza_barre`, nel `.gas_memory.db` del Mac: se hanno un « | [OK]» dentro gli argomenti possono ancora valere. È il limite già dichiarato nel docstring, e non ho accesso a quel DB.
- Nessuna prova con un modello reale.
- I merge #988-CN-merge e #468 non li ho rivisti di nuovo: sono fuori da questo diff.

**Memoria del revisore**: ho aggiunto la riga `#989-CN` e una lezione, committate da sole con `scripts/commit_memoria_revisore.sh` (commit b6eddbb5, 1 file, +2). Ho controllato le altre chat sui rami remoti: #989 non è usato altrove. Lo staged non è stato toccato: dopo il commit lo sha del diff è ancora bc71d4a8.

File rilevanti:
- /home/user/Gas/gas.py
- /home/user/Gas/tests/test_unit_kernel.py
- /home/user/Gas/.claude/agents/memoria_revisore.md
- Output della suite: /tmp/claude-0/s/503663808920/scratchpad/cn129_kernel.txt
- Mutanti: /tmp/claude-0/s/503663808920/scratchpad/probe126/

### Review #990-CN (irrigidimento del nome riservato)

## VERDETTO: APPROVATO CON RISERVE

Review **#990-CN**. Nuovo giro, con numero nuovo, su `claude/r6-riserve-minori` (PR #481) sopra 8cf5b9d6.
- Il diff staged tocca 2 file (+13/−1); sha256 436b62d0, uguale prima e dopo la review. L'indice coincide col working tree.

In breve: la modifica è corretta e non fa danni, ma la regressione descritta dalla V-1 del bot **non si riproduce** su 8cf5b9d6. Va registrata come irrigidimento, non come chiusura di una regressione.

**Prove sull'indice esportato**
- Suite kernel: 1382 PASS, 0 FAIL, rc 0.

**Elementi del diff esaminati**
1. `gas.py:3425` — `riservati = _TIPI_DIARIO_KERNEL | _TIPI_DIARIO_ALTRI`, compreso il tipo riservato stesso. Rischio esaminato: righe di tipo tool_nome_riservato senza il prefisso «nome=… | », a cui `_riga_diario_pin` salterebbe il separatore del kernel. Esito: ok, con la riserva R-990CN-1 sotto.
   - Sonda sull'indice: `"tool_nome_riservato"`, `" Tool_Nome_Riservato "` e `"TOOL_NOME_RISERVATO"` diventano tutti tool_nome_riservato e scrivono `nome='…' | a='b' | [KO] …`. Nel pin escono come `[KO]`.
   - `_tipo_diario_tool` non ha altri chiamanti oltre a `_diario_log_tool`.
2. `gas.py:3461` — `_diario_log_tool` (contesto, non toccato dal diff) aggiunge il prefisso quando il tipo **restituito** è `_TIPO_TOOL_RISERVATO`, non quando il nome sta nell'insieme. Rischio esaminato: che lo scenario della V-1 ci fosse davvero. Esito: non si riproduce.
   - Già su HEAD il nome esatto restava «tool_nome_riservato» e quindi prendeva il prefisso.
   - Sonda su HEAD (8cf5b9d6): `nome='tool_nome_riservato' | a='b' | [KO] Operazione negata` → `('tool_nome_riservato', '[KO]')`.
   - Su HEAD le varianti come «TOOL_NOME_RISERVATO» venivano salvate col loro tipo, senza prefisso. Il salto del separatore però vale solo per il tipo esatto, quindi l'esito restava giusto (`[KO]`) e nel pin il tipo usciva come `[azione]`.
3. `tests/test_unit_kernel.py:16119` — T126b, round-trip §7: lo strumento «tool_nome_riservato» viene negato, il diario ha una sola riga che comincia con «nome=», il pin mostra `[tool_nome_riservato] [KO]`. Esito: ok come guardia dell'invariante «ogni riga di quel tipo ha il prefisso».
   - Il mutante «prefisso tolto per il nome esatto» viene ucciso.
   - Il mutante «ritorno alla riga di prima» resta **VIVO**: il test passa anche sul codice vecchio.

**Mutanti**
- Ucciso: prefisso tolto per il nome esatto, da T126b.
- Vivo: ritorno a `_TIPI_DIARIO_ALTRI - {_TIPO_TOOL_RISERVATO}`. È coerente col fatto che la V-1 non si riproduce.

**Riserve**
- **R-990CN-1 BASSA (documentazione)**: la V-1 del bot su 8cf5b9d6 è un falso positivo per il nome esatto.
  - Nello stato, nell'handoff e nella risposta al bot va scritto come «non riproducibile su 8cf5b9d6 (`_diario_log_tool` confronta il tipo restituito); tenuto come irrigidimento: anche le varianti di maiuscole e spazi ora sono rimappate e col prefisso». Non va scritto «regressione chiusa».
- **COSMETICA (test)**: aggiungere a T126b la variante `" TOOL_NOME_RISERVATO "` (tipo tool_nome_riservato e riga che comincia con «nome=»). È l'unico caso in cui la modifica cambia il comportamento, e ucciderebbe il mutante vivo.

**Note**: prefisso «nome=» e tipo tool_nome_riservato sono nati nello stesso cambiamento (47df3c00, secondo `git log -S`). Quindi nel DB non dovrebbero esserci righe vecchie di quel tipo senza prefisso.

**Rischi esclusi, cioè cosa NON ho verificato**
- Il `.gas_memory.db` reale del Mac: righe tool_nome_riservato scritte da versioni intermedie con un altro formato del prefisso. Non ho accesso a quel DB; il caso peggiore è «(dettagli con ricorda)», cioè meno informazione e nessun rischio di sicurezza.
- Il testo integrale della V-1 del bot: non l'ho letto alla fonte, ho lavorato sulla sintesi del coordinatore e sulle sonde su HEAD.
- Nessuna prova con un modello reale.

**Memoria del revisore**: ho aggiunto la riga `#990-CN` e una lezione, committate da sole con `scripts/commit_memoria_revisore.sh` (commit ea513368, 1 file, +2). #990 non è usato su nessun ramo remoto. Lo staged non è stato toccato: dopo il commit lo sha del diff è ancora 436b62d0.

File rilevanti:
- /home/user/Gas/gas.py
- /home/user/Gas/tests/test_unit_kernel.py
- /home/user/Gas/.claude/agents/memoria_revisore.md
- Output della suite: /tmp/claude-0/s/503663808920/scratchpad/cn130_kernel.txt
- Sonda HEAD contro indice: /tmp/claude-0/s/503663808920/scratchpad/probe126/p7.py

## §5 DELTA TEST DEL MOTORE

`python tests/test_unit_kernel.py` con `HF_HUB_OFFLINE=1` (nel container il modello di embedding non si scarica: T30e in SKIP). Conteggi rifatti dal revisore #988-CN-merge su esportazioni dei commit:

```
base 79d2d668:        === RIEPILOGO: 1365 PASS, 0 FAIL ===
a864e186 (ramo):      === RIEPILOGO: 1378 PASS, 0 FAIL ===
main d1297918:        === RIEPILOGO: 1367 PASS, 0 FAIL ===
dopo il merge:        === RIEPILOGO: 1380 PASS, 0 FAIL ===
#989-CN:              === RIEPILOGO: 1381 PASS, 0 FAIL ===
#990-CN:              === RIEPILOGO: 1382 PASS, 0 FAIL ===
```

+13 controlli del ramo (T126a-f, T70g, T125a; i passi intermedi 1373 e 1376 dichiarati prima partivano da un conteggio di base sbagliato, R-988CNM-1). `pytest tests/test_unit_crm.py tests/test_unit_notte.py`: 520 passed; backup e voce: 152 passed. Round-trip §7: T126c, T126f, T70g.

## §6 STATO CI

- `3ee15e22` (PR #481): unit-suite, handoff-check e verifica-bot success; bot **APPROVATO** senza finding, «merge autonomo consentito». Poi la #468 l'ha messa in conflitto (solo report): riallineata in questo commit.
- Verifica esterna su `3ee15e22`: APPROVATO CON RISERVE (https://github.com/Gasss23/Gas/pull/481#issuecomment-7743871601): V-1 BASSA (§3 senza due commit dei report → corretto qui), V-2 BASSA (righe vecchie del diario, limite già dichiarato), V-3 COSMETICA (§6 scritto prima delle run → corretto qui).
- `50c3aa1c`: unit-suite, handoff-check e verifica-bot success, nessun conflitto; bot APPROVATO CON RISERVE, V-1 BASSA (strumento tolto dallo schema → «azione»; nello stato).
- `8cf5b9d6`: unit-suite, handoff-check e verifica-bot success; bot APPROVATO CON RISERVE: V-1 BASSA (nome «tool_nome_riservato», non riproducibile, irrigidimento in questo commit), V-2 COSMETICA (conteggio nella descrizione della PR → aggiornato).
- Commit di fine-task: run non ancora disponibili alla scrittura.

## §7 RISERVE APERTE

- BASSE dichiarate nello stato (voce «R6 pin-campi»): R-934CN-2; R-932CN-3 e Mn/Cn nel pin (legate alla decisione 9); `ricorda` mostra nome e note nel risultato dello strumento; canonico risolto prima dell'UPDATE nel cambio di stato; doppione «Azione già in attesa…»; righe «approvata id=N» senza contatto_id.
- Limite: righe del diario scritte prima di questa fetta con « | [KO]» negli argomenti possono ancora dare quell'etichetta (solo l'etichetta, mai testo).
- 👤 Decisione 9 da confermare dall'operatore (§0).

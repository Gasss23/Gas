# HANDOFF — Dossier di fine sessione

**Sessione:** 2026-12-10 — Messaggio del mattino a lista bianca (PR #444, sotto-chat di M1), su decisione dell'operatore; ramo `claude/r7-r9-resoconto-arresto` riallineato a main 564788b8, poi a 48457a13 (dopo il «mergia 444» dell'operatore) , poi a b522727c (#447, #456, #453) e poi a 488899a0 (#454).

---

## §0 DECISIONI UMANE RICHIESTE

1. Merge della PR #444 (https://github.com/Gasss23/Gas/pull/444). Numero e URL della PR aperta in una sessione precedente, ricontrollati con `gh api repos/Gasss23/Gas/pulls/444` (state open). L'operatore ha detto «mergia 444»: il merge lo fa M1 con CI e bot verdi. È una fetta di sicurezza: serve anche il secondo passaggio nella chat claude.ai.
2. Interpretazione confermata da M1 il 10-12: «titolo/numero della voce» è il nome del compito dal catalogo `~/.gas_notte.yaml`, scritto da noi e quindi fidato (la notte non legge `reports/coda_notte.md`).

---

## §1 SCOPE & ESITO FETTE

Decisione dell'operatore del 2026-12-10, via M1: niente testo libero nel messaggio di notte, lista bianca.
- **Fetta 1 — Riallineamento a main 564788b8**: `FATTA` (merge `931c666a`, conflitti solo nei report, regola 3). Review #943-MERGE-444 APPROVATO CON RISERVE; R-943M-1 (stato con #440 e #450 ancora aperte) è corretta in questo commit.
- **Fetta 2 — Messaggio del mattino a lista bianca**: `FATTA` (`31b56efa`). Solo frasi fisse:
  - nome del compito se passa `_NOME_RE`, sennò «voce N»;
  - esito come simbolo (✅ fatto, ❌ fallito, ⏸ saltato; un esito ignoto vale ❌);
  - conteggi e numeri del kernel;
  - compiti saltati con «⏸ saltato» e «saltati: N».

  Tolti il riassunto, il filtro a parole, il segno di contaminazione, i nomi degli strumenti e il testo degli avvisi. Stesse regole per il messaggio dell'arresto; il tipo d'errore passa solo se è un identificatore.
- **Fetta 3 — Test**: `FATTA`. Una frase iniettata in ogni campo dell'esito non compare mai nei tre messaggi; ci sono test anche su saltati, stato, ripiego dei conteggi e arresto. I test del filtro sono tolti.
- **Fetta 5 — Secondo riallineamento a main 48457a13** (#442, #445, #446, #452, #455): `FATTA` (merge `5bae2cbe`, regola 3). Review #949-MERGE-444 APPROVATO CON RISERVE; R-949M-1 (le PR mergiate erano ancora fra le aperte nello stato) è corretta in questo commit.
- **Fetta 7 — Quarto riallineamento a main 488899a0** (#454): `FATTA` (merge `4d5841b1`, regola 3). Review #958-R7-merge APPROVATO.
- **Fetta 6 — Terzo riallineamento a main b522727c** (#447, #456, #453): `FATTA` (merge `e83f3e8e`, regola 3). Review #956-R7-merge APPROVATO CON RISERVE; R-956-1 chiusa dal commit della memoria `00545b22`, R-956-2 (riga #440 doppia e PR mergiate fra le aperte nello stato) corretta in questo commit.
- **Fetta 4 — Guida e stato**: `FATTA`. `reports/setup_notte.md` §2d è riscritta; in `reports/stato_progetto.md` le riserve del filtro sono segnate come superate.

---

## §2 GIT DIFF --STAT (sessione)

```
 .claude/agents/memoria_revisore.md |   35 ++++++++++-
 modules/notte/notte.py             |  355 +++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++-----------------------
 reports/bacheca.md                 |    2 +-
 reports/diff_sessione.md           |   22 +++----
 reports/handoff.md                 | n/d
 reports/roadmap.md                 |    2 +-
 reports/setup_notte.md             |   19 +++++-
 reports/stato_progetto.md          |   13 ++--
 reports/stato_storico.md           |    6 ++
 reports/ultimo_report.md           |   52 +++++++---------
 tests/test_unit_notte.py           |  444 ++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++---
```

NB: regola «n/d»: il conteggio di `reports/handoff.md` non si può misurare mentre il file si sta scrivendo. Per questo la sua riga dice `n/d` e la riga del totale è tolta. Gli altri conteggi vengono da `git -c core.quotePath=false diff --cached --stat=400 488899a06b3f284c5c31b85eb45a8e8be052078f`, lanciato coi report in stage. Il ramo contiene anche i commit delle sessioni precedenti della #444, non ancora su main.

## §3 GIT LOG --ONELINE (sessione)

```
1472758e docs(fine-task): #444 riallineata a main 488899a0 (#454), review #958
20a29683 chore(revisore): memoria review #958 — APPROVATO
4d5841b1 Merge origin/main 488899a0 (#454) in claude/r7-r9-resoconto-arresto
ad1ede2b docs(fine-task): #444, base del §2 dell'handoff corretta (b522727c)
7e22c7f5 docs(fine-task): #444 riallineata a main b522727c (#447 #456 #453), review #956; stato senza PR mergiate fra le aperte (R-956-2)
00545b22 chore(revisore): memoria review #956 — APPROVATO CON RISERVE
e83f3e8e Merge origin/main b522727c (#447 #456 #453) in claude/r7-r9-resoconto-arresto
38308d2b docs(fine-task): report di fine task della #444 riallineata a main 48457a13; stato con le PR mergiate (R-949M-1)
5bae2cbe Merge di origin/main (48457a13: #442, #445, #446, #452, #455) nel ramo della #444: conflitti solo nei report e nella memoria del revisore (regola 3); review #949-MERGE-444 APPROVATO CON RISERVE
f71ffd0e docs(fine-task): report di fine task del messaggio del mattino a lista bianca (PR #444); #943 riemesso per il gate B, verdetti vecchi in allegato
31b56efa feat(notte): messaggio del mattino a lista bianca (decisione dell'operatore del 2026-12-10) — solo frasi fisse, mai testo del modello o di terzi
3dcb232e chore(revisore): memoria review #947 — APPROVATO
d7dae762 chore(revisore): memoria review #946 — APPROVATO CON RISERVE
15305e0d chore(revisore): memoria review #945 — APPROVATO CON RISERVE
533a5d04 chore(revisore): memoria review #944 — APPROVATO CON RISERVE
931c666a Merge di origin/main (564788b8: #450 runner CI, #440 coda notte voce 9) nel ramo della #444: conflitti solo nei report (regola 3); review #943-MERGE-444 APPROVATO CON RISERVE
229d5aa1 docs(fine-task): verdetto #924-MERGE-R7 riemesso per il gate B (cambia solo una citazione), originale in allegato (PR #444)
f50aa92f docs(fine-task): report di fine task della #444 dopo le riserve della verifica esterna e i merge di main
3605c3f1 Merge di origin/main (7c5b2700, #439 riallineamento) nel ramo della #444: stato snello di main con la #444 in breve, riga lunga nello storico; note BASSE del bot sulla #439 sistemate (bacheca, intestazione della roadmap)
76c0cce4 Notte: lista del denaro del riassunto allargata al dominio dell'operatore (R-925R7-1/2, R-926R7-1/2, R-927R7-1/2); review #926-R7 e #927-R7 BOCCIATO, #928-R7 APPROVATO CON RISERVE (solo BASSE)
50556592 chore(revisore): memoria review #928 — APPROVATO CON RISERVE
5224a91c chore(revisore): memoria review #927 — BOCCIATO
e3c23d52 chore(revisore): memoria review #926 — BOCCIATO
d1b162f8 Notte: V-3 e V-7 della verifica esterna #444 — frasi sul denaro tolte intere, regola del riassunto scritta con data e «decisione dell'operatore»; review #925-R7 APPROVATO CON RISERVE
4f1b8e42 chore(revisore): memoria review #925 — APPROVATO CON RISERVE
6f1c5cf2 Merge di origin/main (94f01b80, #443 CRM) nel ramo della #444: conflitti solo nei report e nella memoria del revisore (regola 3, entrambi i lati)
e7b0c4a5 chore(revisore): memoria review #924 — APPROVATO CON RISERVE
3063b7f4 Merge di origin/main (c81f30f2: #435 firma con #437, #438, #441) nel ramo della #444 (V-1 della verifica esterna #444); in più la V-3 della verifica esterna dichiarata in reports/setup_notte.md; review #924-MERGE-R7 APPROVATO CON RISERVE
cbda7728 docs(fine-task): report di fine task della parte 2 (PR #444)
1c41a5e8 Notte: filtro del riassunto rinforzato (NFKC, domini Unicode, @menzioni, /comandi, lettere non latine, segno […], ingresso limitato) e riserve #922 chiuse; review #923-R7 APPROVATO CON RISERVE (solo BASSE)
6927440f chore(revisore): memoria review #923 — APPROVATO CON RISERVE
5743d5f5 Notte: messaggio del mattino che dice cosa è successo (esito a parole, strumenti, consumo di Claude, riassunto filtrato solo per compiti puliti del forte) e riserve #921; review #922-R7 APPROVATO CON RISERVE
11700b38 chore(revisore): memoria review #922 — APPROVATO CON RISERVE
e017d2ea R7: resoconto dopo l'arresto duro del giro di notte (V-3 bot #408) — ultimo_giro.md minimo coi compiti finiti e avviso INTERROTTO che li elenca; review #921-R7 APPROVATO CON RISERVE
931a2d6c chore(revisore): memoria review #921 — APPROVATO CON RISERVE
```

NB: il commit di fine-task che contiene questo file non compare in questo log, per costruzione.

## §4 VERDETTO DEL REVISORE (per commit motore)

Verdetti integrali di questa sessione, incollati come li ha restituiti il revisore: #958 (quarto merge), #956 (terzo merge), #949 (secondo merge), #943 (primo merge) e #944, #945, #946, #947 sullo stesso diff man mano corretto, committato in `31b56efa`.

I verdetti dei commit del motore delle sessioni precedenti della #444 (#921-#928) stanno integrali e invariati nell'**Allegato A** dopo il §7. Lì non sono controllati dal gate B: le loro citazioni puntano al codice del riassunto che `31b56efa` ha tolto, quindi le righe non esistono più a HEAD, e non si possono riemettere su un codice che non c'è. Il loro testo con le citazioni valide sta anche nell'handoff della #444 al commit `229d5aa1`.


### Merge `4d5841b1` (main 488899a0: #454) — review #958-R7-merge

## VERDETTO: APPROVATO

Review #958-R7-merge: merge in corso di origin/main 488899a0 (#454) dentro claude/r7-r9-resoconto-arresto.
- PR #444, HEAD ad1ede2b, base b522727c.
- Diff staged: 6 file, +273/−17. Lo sha256 è 8878acb8, uguale all'inizio e alla fine della review.
- Letture obbligatorie: CLAUDE.md in contesto; stato e memoria letti nell'indice.

**Elementi esaminati**
- `gas.py:1` e `tests/test_unit_kernel.py:1` — i file arrivati solo da main. Rischio: un'interazione con la notte del ramo. Esito: **ok**.
  - I blob sono identici a 488899a0.
  - Il delta #454 su gas.py (`_motivo_forte`, `doctor`, `GasKernel`) non nomina la notte (0 righe).
  - Non tocca `_env_flag`, `_leggi_uso_claude_cli` né `_tetto_claude_cli_usd`, che `modules/notte/notte.py` importa.
- `modules/notte/notte.py:1` e `tests/test_unit_notte.py:1` — i file del solo ramo. Esito: **ok**. Identici a HEAD, come `reports/setup_notte.md` e `reports/stato_storico.md`.
- `reports/bacheca.md` e `reports/roadmap.md`: `git merge-file` a tre vie è pulito e uguale all'indice. I report di sessione sono quelli di HEAD (regola 3). 0 voci non risolte e 0 marcatori.
- `.claude/agents/memoria_revisore.md:1` — unione della memoria. Esito: **ok**.
  - Unione esatta: 2147 = 2136 + 2117 − 2106, contando con splitlines; i tuoi numeri diversi dipendono dal modo di contare.
  - La pulizia di #935-R4 fatta sul ramo resta: una sola copia.
  - Nessuna riga di contatore identica ripetuta.
- `reports/stato_progetto.md:3` — i tre conflitti dello stato. Esito: **ok**.
  - Confronto a tre vie riga per riga: le righe perse e quelle nuove sono solo quelle dichiarate (intestazione 488899a0, #453 col testo di main, #454 aggiunta alle mergiate e tolta dalle aperte).
  - La riga #447 del ramo è sparita, ma la #447 c'è col testo di main. Nessuna riga della base è stata resuscitata.

**Rischi esplicitamente esclusi (non verificati)**
- La suite del kernel sul merge (`kernel_444b.txt`) è in corso: va chiuso solo con «^exit=0» e 0 FAIL.
- I test della notte non li ho rilanciati su questo indice: notte.py e il suo test sono identici a quelli che davano 279 passed alla #956.
- Il contenuto di #454 è stato revisionato nella sua PR.

Memoria: riga #958-R7-merge aggiunta al working tree di `/home/user/Gas/.claude/agents/memoria_revisore.md`. NON è in staging e NON è salvata in git (merge in corso): va salvata dopo la chiusura del merge. L'indice sotto review non è stato toccato.

### Merge `e83f3e8e` (main b522727c: #447, #456, #453) — review #956-R7-merge

## VERDETTO: APPROVATO CON RISERVE

Review #956-R7-merge: merge in corso di origin/main b522727c (#447, #456, #453) dentro claude/r7-r9-resoconto-arresto.
- PR #444, HEAD 38308d2b, base 48457a13.
- Diff staged: 6 file, +587/−52. Lo sha256 è 869e7d0d, uguale all'inizio e alla fine della review.
- Letture obbligatorie: CLAUDE.md in contesto; stato e memoria letti nell'indice del merge.
- Ho controllato anche la #955: il merge è committato (80b129be) e la memoria #955 pure (a3a1a56c), con una sola #935-R4.

**Elementi esaminati**
- `gas.py:1` e `tests/test_unit_kernel.py:1` — i file arrivati solo da main. Rischio: una risoluzione che li altera, o un'interazione con la notte del ramo. Esito: **ok**.
  - Il blob nell'indice è identico a b522727c, e il ramo non li tocca dalla base.
  - I tre nomi che `modules/notte/notte.py` importa da gas.py (`_env_flag`, `_leggi_uso_claude_cli`, `_tetto_claude_cli_usd`) esistono e main non li tocca.
  - Il delta di main su gas.py (pin del diario, `rifletti`, `lezioni_cmd`) non nomina la notte.
- `modules/notte/notte.py:1` e `tests/test_unit_notte.py:1` — i file del solo ramo. Rischio: codice della PR cambiato dal merge. Esito: **ok**.
  - Identici a HEAD, come `reports/setup_notte.md` e `reports/stato_storico.md`.
  - Sull'indice unito esportato i test della notte danno 279 passed.
- `reports/bacheca.md` e `reports/roadmap.md` — toccati da entrambi i lati. Esito: **ok**. `git merge-file` a tre vie è pulito (0 conflitti) e uguale byte per byte all'indice.
- I report di sessione (handoff, ultimo_report, diff_sessione) sono quelli di HEAD (regola 3).
- Controlli generali: 0 voci non risolte e 0 marcatori di conflitto.
- `.claude/agents/memoria_revisore.md:2106` — unione della memoria. Rischio: unione sbagliata. Esito: **riserva R-956-1**.
  - L'unione è esatta: 2138 righe = 2110 + 2106 − 2078, a multiinsieme.
  - Però eredita due doppioni identici, che non nascono da questo merge:
    - #935-R4 con la sua lezione, già doppia su main b522727c (righe 2101 e 2106);
    - #924-CRM con la sua lezione, già doppia sul ramo (righe 2027 e 2071).
- `reports/stato_progetto.md:38` — risoluzione dello stato. Rischio: righe perse o inventate. Esito: **ok con cosmetica R-956-2**.
  - Ho confrontato riga per riga: le righe tolte e quelle nuove sono esattamente quelle dichiarate (intestazione, lista delle mergiate estesa a #447/#456/#453, #456 e #453 segnate MERGIATE, riassunto del ramo tolto, voce 4 del ramo).
  - Unica eccezione: la riga «✅ #440 MERGIATA» della base. Il ramo l'aveva tolta e main no, quindi a tre vie andava tolta. È rimasta, accanto alla riga 33 del ramo «Coda notte voce 9 (PR #440, mergiata…)», che dice la stessa cosa.

**Riserve**
- **R-956-1 BASSA (memoria)**: ho tolto le seconde copie di #935-R4 e #924-CRM, con le loro lezioni, SOLO nel working tree, insieme alla mia riga #956. Verificato: rispetto all'indice il working tree toglie esattamente quelle 4 righe e aggiunge le mie 2.
  - Due strade:
    - (a) committare il merge con l'indice approvato (869e7d0d), poi committare la memoria con `bash scripts/commit_memoria_revisore.sh`;
    - (b) rimetterla in staging prima del merge: l'hash cambia e serve un'altra review.
  - La copia doppia di #935-R4 resta comunque su main finché un merge non la toglie.
- **R-956-2 COSMETICA (stato)**: togliere la riga «✅ #440 MERGIATA» doppia. Inoltre tra le «PR aperte» ci sono 5 voci ✅ già nella lista delle mergiate (#455, #440, #456, #447, #453). Il file è a 119 righe, sopra le ~100 di CLAUDE.md §11. Da sistemare a /fine-task.

**Rischi esplicitamente esclusi (non verificati)**
- La suite del kernel sull'indice unito (`kernel_444.txt`) è in corso: va committato solo con «^exit=0» e 0 FAIL. Non ho rilanciato main puro.
- Il contenuto di #447, #456 e #453 non è rivisto qui: è stato revisionato nelle loro PR. Ho verificato solo che arriva identico.
- La macchina del bot e la CI non sono toccate da nessuno dei due lati.

Memoria: riga #956-R7-merge e 1 lezione aggiunte al working tree di `/home/user/Gas/.claude/agents/memoria_revisore.md`, insieme alla rimozione dei due doppioni. NON sono in staging e NON sono committate: col merge in corso il commit parziale non è possibile. Vanno committate dopo il commit del merge. L'indice sotto review non è stato toccato.

### Merge `5bae2cbe` (main 48457a13: #442, #445, #446, #452, #455) — review #949-MERGE-444

## VERDETTO: APPROVATO CON RISERVE

Review #949-MERGE-444. Oggetto: il merge in stage di origin/main 48457a13 nel ramo `claude/r7-r9-resoconto-arresto` (PR #444, testa f71ffd0e, base 564788b8). Lo sha256 del diff in stage è fc5f9b3b, uguale a quello dichiarato. Letture obbligatorie fatte: CLAUDE.md, stato_progetto, memoria.

**Cosa ho controllato**
- **Motore uguale a main**: `git diff --cached origin/main` è vuoto su gas.py, brains, .github, scripts, .claude/hooks e tests/test_unit_kernel.py.
- **Confronto a tre vie, file per file**:
  - tutti i file toccati solo da main sono uguali a main;
  - `modules/notte/notte.py`, `tests/test_unit_notte.py`, setup_notte, stato_storico, handoff, ultimo_report e diff_sessione sono uguali alla testa del ramo;
  - bacheca e roadmap coincidono con `git merge-file` a tre vie, senza conflitti;
  - nessun marcatore di conflitto, `--check` pulito, nessuna voce ancora da risolvere.
- **PR portate da main**: main porta anche la **#446** (d6e348bd), che il tuo elenco non nomina. La #450 era già nella base.

**Citazioni**
- `modules/notte/notte.py:686`: `_consumo_forte` importa `_env_flag`, `_leggi_uso_claude_cli` e `_tetto_claude_cli_usd` da gas.py. Rischio: la #442 cambia firme o valori di ritorno. Le firme sono invariate (contesto `gas.py:1445` e `gas.py:1484`); è cambiato solo il tetto predefinito, da 4.60 a 5.75. Prova sull'albero unito: `{'forte_usato': 1.23, 'forte_tetto': 5.75}` e riga del mattino «$1.23 su un tetto di $5.75». **ok**
- `modules/notte/notte.py:1108`: `_ERRORI_ESTERNI` riconosce i guasti esterni dall'inizio del testo, «Cervello forte fermo». Rischio: il nuovo `messaggio_tetto_forte` della #442 (contesto `gas.py:1618`, usato a `gas.py:5951`) cambia quell'inizio e un forte fermo diventa un fallimento vero, che fa andare in pausa il lavoro. Prova: `_ko_esterno` dà True sia col conto letto sia col conto illeggibile. Il testo nuovo non contiene nessuna voce di `_MOTIVI_DEL_LAVORO`. **ok**
- `modules/notte/notte.py:398` e `modules/notte/notte.py:1365`: `run_turn(prompt, cervello="forte")` e `GasKernel(root_dir=r, carica_storia=False)`. Rischio: costruttore o percorso del forte cambiati da main. Costruttore invariato; col tetto superato il kernel restituisce ancora un evento di tipo «error», quindi il compito risulta ko, come prima. **ok**
- `tests/test_unit_notte.py:3583`: il test fissa `GAS_CLAUDE_CLI_TETTO_USD=4.6`, quindi non dipende dal nuovo valore predefinito 5.75. **ok**
- La notte non usa backup (#452), cassetta, esiti o firme (#445). `modules/memory/` non è cambiato in main.

**Test**
- Notte: 279 passed sull'indice esportato (rifatto da me).
- Kernel: 1257 PASS, 0 FAIL, exit=0, letto dal tuo file kernel_444c.txt.

**Riserve**
- **R-949M-1 BASSA** (stessa svista della R-943M-1): `reports/stato_progetto.md` unito non è aggiornato.
  - Tiene tra le «PR aperte» #455, #446, la R4 #452 e #442, e scrive la #445 come «da mergiare». Sono tutte dentro 48457a13.
  - La riga vecchia «#440 Coda notte voce 9» è tornata tra le aperte (`reports/stato_progetto.md:26`): il ramo l'aveva cancellata, main no, e la risoluzione «righe di main» l'ha rimessa.
  - L'intestazione dice ancora «Su main (564788b8» (`reports/stato_progetto.md:8`).
  - Nei prossimi passi c'è ancora «merge della #442».
  - Da sistemare al fine-task, per regola 3: data, sha e verdetto del bot per ogni PR mergiata.
- **COSMETICA**: in `.claude/agents/memoria_revisore.md` due righe della base compaiono due volte (#924-CRM e la lezione del 2026-12-08 sul gate, righe 2027/2066 e 2028/2067 dell'indice). Inoltre il blocco #921-#928-R7 sta in mezzo a main invece che in coda. Non si perde niente: c'è tutto main in ordine, più le 28 righe del ramo e i 2 doppioni.

**Cosa NON ho verificato**
- Comportamento sul Mac: avviso Telegram della #442 durante il giro di notte e messaggio del mattino vero. Non si riproduce qui.
- La suite del kernel l'hai lanciata tu: ho letto solo il file di output, non l'ho rifatta.
- La CI e il bot sulla nuova testa: non esistono ancora.

**Memoria del revisore**
Ho aggiunto in coda a `/home/user/Gas/.claude/agents/memoria_revisore.md` la riga #949-MERGE-444 e una lezione: le righe cancellate dal ramo tornano con «righe di main». Ho usato lo strumento di modifica. `scripts/commit_memoria_revisore.sh` è stato negato dal classificatore dei permessi, e comunque a merge in corso non può committare. Il file è modificato ma non ancora in stage: mettilo in stage tu prima di `bash scripts/segna_review_ok.sh`, così il marcatore corrisponde al diff. Lo sha256 cambierà rispetto a fc5f9b3b solo per queste 2 righe.

### Merge `931c666a` (main 564788b8: #450, #440) — review #943-MERGE-444, RIEMESSO per il gate B (stesso esito e riserve; l'originale è nell'Allegato B)

## VERDETTO: APPROVATO CON RISERVE

Questo è il #943-MERGE-444 riemesso per il gate B: stesso esito e stesse riserve del testo originale, che resta allegato nell'handoff. Le citazioni ora stanno sui file del ramo, cioè del diff di sessione rispetto alla nuova base, main 564788b8. Le righe le ho rilette ora alla HEAD 31b56efa.

**Cosa ho verificato** (merge di origin/main 564788b8 in `claude/r7-r9-resoconto-arresto`; sha256 del diff staged allora: a5d3000f)
- `modules/notte/notte.py:395` — Il compito notturno azzera la cronologia, sposta il file della storia e chiama `kernel.run_turn` (righe 395-399). Rischio esaminato: che il percorso della notte passi dai metodi della firma cambiati da main. Quei metodi sono nelle righe gas.py:4025-4314, nella versione di main. Verifiche:
  - in notte.py e in tests/test_unit_notte.py non c'è nessun riferimento a `esito_firma`, `esito_in_storia`, `recupera_esito` o `_leggi_segno`;
  - i metodi della firma li chiamano solo `gas.py:4108` (dentro `_storia_esito_firma`) e la callback di Telegram (`modules/telegram/bot.py:1309`), non la notte.
  - Esito: ok.
- `modules/notte/notte.py:1365` — Importa `GasKernel` e costruisce il kernel con `carica_storia=False` (riga 1367). Rischio esaminato: che il merge cambi i simboli di gas.py da cui dipende la notte. I simboli sono `_env_float` (notte.py:577), `TOKEN_LOG_FILENAME` (notte.py:593), `_env_flag`/`_leggi_uso_claude_cli`/`_tetto_claude_cli_usd` (notte.py:686), `rifletti`, `run_turn` e `_diario_log` (notte.py:452). Stanno a gas.py:914, :649, :931, :1445, :1475, :4778, :5766 e :3080, tutti fuori dalle righe cambiate da main. Esito: ok.
- `modules/notte/notte.py:763` — Imposta `approval_timeout_secs` per la notte. Rischio esaminato: che il percorso delle firme della notte tocchi il codice cambiato. Il valore si usa a `gas.py:3971`, fuori dalle righe di main. Esito: ok.
- Contesto, file non più nel diff:
  - `gas.py:4040` (`_fonte_esito_firma`, da main #440) e `.github/workflows/ci.yml:36` (`runs-on: ubuntu-24.04`, da main #450): allora l'indice coincideva con main (`git diff --cached origin/main` vuoto sul motore);
  - memoria, bacheca e stato_progetto erano l'unione esatta dei due lati, riga per riga;
  - test: notte 379 passed e kernel 1241 PASS, 0 FAIL, exit 0.

**Riserve** (invariate)
- **R-943M-1 BASSA** (si ripete l'errore R-927CN-1): lo stato del merge non dice che le PR arrivate con main sono mergiate.
  - `reports/stato_progetto.md:22` tiene la #440 tra le «PR aperte»;
  - `reports/stato_progetto.md:28` non segna mergiata la #450;
  - l'intestazione dice ancora «Su main (94f01b80»;
  - la riga 53 dà il residuo della voce 9 «nella #440».
  - Da sistemare al fine-task.
- **R-943M-2 (processo)**: durante la review sono comparse modifiche non in stage a notte.py, al suo test e a setup_notte.md. Ora risultano nella HEAD 31b56efa (lista bianca).

**Rischio escluso**: questo verdetto copre SOLO il merge. Non copre la modifica della lista bianca del commit 31b56efa: ho riletto quelle righe per citarle, ma non le ho revisionate qui. Il conteggio di 379 passed vale per notte.py prima della lista bianca. Non verificati nemmeno la CI vera su ubuntu-24.04 e il bot sull'head: non sono riproducibili in questa sessione.

**Memoria**: ho aggiunto una lezione (la riemissione per il gate B) in `/home/user/Gas/.claude/agents/memoria_revisore.md` con lo strumento di modifica. NON è committata né in stage: mettila in staging prima di `segna_review_ok.sh` o del commit dei report.

### Commit `31b56efa` — review #944-R7 (diff d0dadd51)

## VERDETTO: APPROVATO CON RISERVE

Review #944-R7. Ho esaminato il diff staged di `claude/r7-r9-resoconto-arresto` (PR #444) sopra 931c666a: 2 file, +143/−471, sha256 d0dadd51 (lo stesso dichiarato, ricontrollato a fine review). Letture obbligatorie fatte: CLAUDE.md, stato_progetto.md e la mia memoria.

**Esito sulla sicurezza.** Con i dati veri del giro nessun testo del modello o di terzi arriva su Telegram. In codice non resta nulla del filtro, del riassunto né dei campi `contaminato`/`provider`. Non ci sono slicing della history né output dei tool simulati, e i guardrail sono intatti.

**Elementi del diff esaminati**
- `modules/notte/notte.py:340` — `_nome_voce` controlla il nome con `fullmatch` di `_NOME_RE`. Rischio: newline in coda, caratteri a larghezza piena, spazi invisibili, segno Kelvin, nomi oltre 40 caratteri. Sonda: tutti diventano «voce N». Il mutante con `match` al posto di `fullmatch` muore. Esito: ok.
- `modules/notte/notte.py:169` — `ESITI_MATTINO`; nel mattino un esito sconosciuto diventa ❌ (provato). Esito: ok nel mattino, riserva per l'arresto (R-944R7-4).
- `modules/notte/notte.py:346` — `_conteggio` e la durata finita di `_parti_conteggi`. Rischio: una stringa iniettata in tool, durata, negate o lezioni. I mutanti muoiono. Esito: ok.
- `modules/notte/notte.py:514` — gli avvisi sono solo contati; `modules/notte/notte.py:785` — il compito fermato passa da `_nome_voce`. I mutanti «testo degli avvisi» e «compito fermato grezzo» muoiono. Esito: ok.
- `tests/test_unit_notte.py:3486` — test parametrizzato su ogni campo dell'esito, nei tre messaggi. Esito: ok, ma non copre `stato`, `inizio` e `lezioni_in_attesa` (R-944R7-3).
- Contesto, file non toccato: `modules/telegram/bot.py:738`. Il giro lanciato da Telegram gira in un processo a parte con output nel log, non in chat. Esito: ok.

**Vie controllate verso Telegram:** `inizio` e `GIRO_OCCUPATO` sono testo fisso o di codice (ok); `lezioni_in_attesa` passa da `_conteggio` (ok); `stato` (R-944R7-3) e `interrotto` generico (R-944R7-2) sono le due vie non a lista bianca.

**Prove**
- Test sul solo contenuto in stage (indice esportato): notte 276 passed, gate 850 passed.
- Suite del kernel: 1240 PASS, 1 FAIL (T31g, manca `sqlite_vec` in questo ambiente). Fallisce identico a HEAD, quindi non dipende dal diff.
- Mutanti: 12 su 16 uccisi. 3 sono equivalenti: in_attesa, negate e lezioni vengono stampati solo se `_conteggio` è maggiore di 0. Uno è vivo davvero (R-944R7-4).

**Riserve**
- **R-944R7-1 MEDIA.** «⏸ saltato» non compare mai: nessun percorso produce l'esito «saltato». I compiti saltati (tetto del giro, «da non ritentare», crash ripetuti) finiscono solo in «Avvisi: N», mentre prima il loro nome arrivava. Il messaggio può dire «ok: 2 · ko: 0» con un compito fermo per 7 giorni. Inoltre `reports/setup_notte.md` (non in stage) promette una riga con il simbolo per ogni compito. Correzione: una riga «⏸ saltato <nome>» per i compiti saltati, coi nomi del catalogo che passano `_NOME_RE`; altrimenti correggere il documento.
- **R-944R7-2 BASSA.** Il ramo generico a `modules/notte/notte.py:834` manda `type(e).__name__` senza controllo. Sonda: una classe di eccezione chiamata «Clicca http://male.test» finisce nel messaggio. È testo di codice, ma fuori dalla lista bianca letterale. Correzione: una regex sull'identificatore o una frase fissa.
- **R-944R7-3 BASSA.** `righe_stato_mattino` (`modules/notte/notte.py:684`) stampa lead, firme e `log_illeggibili` così come sono. Sonda: una stringa in `stato` arriva nel messaggio; `log_illeggibili` stringa fa sollevare TypeError e il messaggio si perde. Oggi quei valori sono solo interi prodotti da `stato_mattino`, quindi la via non si raggiunge. Mancano però `_conteggio` e il caso nel test.
- **R-944R7-4 BASSA.** Mutante vivo «esito ignoto → ✅» nel messaggio dell'arresto (`modules/notte/notte.py:793`). Un esito non hashable o una durata 10**400 sollevano un'eccezione e il messaggio si perde invece di mostrare ❌ (con i dati veri non succede).

**Cosmetiche:** il parametro `_mattino` di `_parti_conteggi` non è usato; il commento di `STRUMENTI_MAX_NOMI` (`modules/notte/notte.py:161`) è superato; «voce N» segue l'ordine di esecuzione, non il numero nel catalogo (da dire nel docstring); l'affermazione «la suite del kernel non importa modules.notte» è falsa (`tests/test_unit_kernel.py:11182`, simbolo invariato); due righe di test sono da 102 e 117 caratteri.

**Al fine-task:** `reports/setup_notte.md` non è in stage. `reports/stato_progetto.md` alle righe 23 e 46 parla ancora del «riassunto filtrato» e tiene le riserve R-923/R-928 del filtro tolto: vanno chiuse.

**Rischio escluso:** non ho verificato il messaggio di richiesta firma che il kernel (gas.py) manda su Telegram di notte quando un compito chiede una firma. È un altro messaggio, fuori da questo diff e dalla decisione sul resoconto. Non ho provato nemmeno la resa sul Telegram vero (simboli, lunghezza): qui non si può riprodurre.

Memoria aggiornata (riga #944-R7 più una lezione) e committata con 533a5d04; il diff in stage è rimasto invariato (d0dadd51).

File: /home/user/Gas/modules/notte/notte.py, /home/user/Gas/tests/test_unit_notte.py, /home/user/Gas/reports/setup_notte.md, /home/user/Gas/.claude/agents/memoria_revisore.md

### Commit `31b56efa` — review #945-R7 (diff 842f6622)

## VERDETTO: APPROVATO CON RISERVE

Review #945-R7. Ho esaminato il diff staged di `claude/r7-r9-resoconto-arresto` (PR #444) sopra 533a5d04: 2 file, +220/−483, sha256 842f6622 (quello dichiarato, ricontrollato anche a fine review). Ho confrontato il delta con l'indice della #944. Le quattro riserve #944 sono chiuse; restano due test mancanti, solo BASSE.

**Elementi del diff esaminati**
- `modules/notte/notte.py:1455`: i compiti saltati sono quelli di `da_mostrare` senza un esito. Rischio: che manchi qualche tipo di salto. Ho provato nel giro vero, con Telegram finto, un compito in pausa «da non ritentare» (non coperto dai test): esce la riga «⏸ saltato ferma» con «saltati: 1». Il tetto del giro è già coperto da `tests/test_unit_notte.py:512`. Esito: ok.
- `modules/notte/notte.py:554`: le righe «⏸ saltato» passano da `_nome_voce`. Il mutante col nome grezzo muore. Esito: ok.
- `modules/notte/notte.py:859`: il tipo d'eccezione passa solo se rispetta `_TIPO_ERRORE_RE` per intero, sennò si scrive «errore». I mutanti «match» e «testo grezzo» muoiono. Esito: ok.
- `modules/notte/notte.py:353`: `_intero` su lead, firme e `log_illeggibili`. Ho provato a mettere testo in `lead_fermi` con `lead_attivi=3`: esce «non letti». Esito: ok.
- `modules/notte/notte.py:358` e `modules/notte/notte.py:373`: con `_simbolo` un esito ignoto o non stringa dà ❌, e un intero enorme come durata non fa più perdere il messaggio. Esito: ok.
- `tests/test_unit_notte.py:3519`: il test di saltati e stato. Esito: riserva R-945R7-1 (sotto).

**Prove** (sull'indice esportato)
- Test della notte: 278 passed. Test del gate: 850 passed.
- Suite del kernel: 1240 PASS e 1 FAIL. Il FAIL è T31g, che manca di `sqlite_vec` in questo ambiente e fallisce uguale a HEAD.
- Mutanti: 12 uccisi su 16. Due sono equivalenti: «conteggio ok dell'arresto con `get`» e «senza il tetto 10**9», che stampa comunque solo numeri.

**Riserva R-945R7-1 (BASSA): due mutanti restano vivi**
- Se ai soli conteggi non si passano i saltati, il ripiego oltre il limite di Telegram perde «· saltati: N».
- Il mutante «`lead_fermi` grezzo» sopravvive perché il test mette testo anche in `lead_attivi`, quindi il ramo dei fermi non viene mai eseguito. Il codice è giusto (vedi la prova sopra), ma il test non lo protegge.

**Cosmetiche:** un esito «saltato» dentro `esiti` verrebbe contato come ko nell'intestazione (oggi non può succedere). Restano le righe da 101 a 117 caratteri già presenti prima (`modules/notte/notte.py:534` e due test vecchi).

**Cosa non ho verificato:** il messaggio di richiesta firma che il kernel (`gas.py`) manda su Telegram di notte, perché è fuori da questo diff e dalla decisione. Non ho visto la resa su Telegram vero, che qui non si può riprodurre. `reports/setup_notte.md` e `reports/stato_progetto.md` non sono in stage e non li ho rivisti.

La memoria del revisore ha la riga #945-R7 ed è committata (15305e0d); il diff in stage è rimasto 842f6622.

File: /home/user/Gas/modules/notte/notte.py, /home/user/Gas/tests/test_unit_notte.py, /home/user/Gas/.claude/agents/memoria_revisore.md

### Commit `31b56efa` — review #946-R7 (diff 8baa0221)

## VERDETTO: APPROVATO CON RISERVE

Review #946-R7, diff staged sopra 15305e0d: 2 file, +226/−483, sha256 8baa0221 (corrisponde a quello dichiarato, ricontrollato a fine review). `modules/notte/notte.py` è identico a quello della versione 842f6622; cambiano solo i test.

**Cosa ho esaminato nel diff**
- `tests/test_unit_notte.py:3531`, secondo controllo: `righe_stato_mattino` riceve un lead_attivi intero e un testo iniettato in lead_fermi. Ho rifatto il mutante «lead_fermi grezzo» e ora fallisce. Esito: ok.
- `tests/test_unit_notte.py:3531`, primo controllo: «saltati: 2» nei soli conteggi. Il test però chiama `componi_messaggio_telegram` direttamente. Il mutante vivo del #945 stava altrove: nella chiamata dei soli conteggi dentro `_notifica_telegram` (`modules/notte/notte.py:870`), quando non le si passano i saltati. Rifatto, quel mutante resta **VIVO**. Esito: riserva.

**Prove**
- Test della notte: 278 passed sull'indice esportato.

**R-946R7-1 BASSA.** Serve un test che faccia scattare il ripiego dentro `_notifica_telegram`, finta la lunghezza del messaggio, con dei compiti saltati, e che controlli «saltati: N» nel testo inviato. Non blocca: tocca solo un conteggio nel caso raro di un messaggio oltre il limite di Telegram, e il codice è giusto.

**Cosa non ho verificato:** gli stessi punti del #945, cioè il messaggio di richiesta firma che `gas.py` manda di notte (fuori da questo diff) e la resa sul Telegram vero (qui non si può riprodurre).

Memoria del revisore aggiornata con la riga #946-R7 e una lezione, committata come d7dae762; il diff in stage è rimasto 8baa0221.

File: /home/user/Gas/tests/test_unit_notte.py, /home/user/Gas/modules/notte/notte.py, /home/user/Gas/.claude/agents/memoria_revisore.md

### Commit `31b56efa` — review #947-R7 (diff 73c3597f, quello committato)

## VERDETTO: APPROVATO

Review #947-R7. Diff staged sopra d7dae762: 2 file, +241/−483, sha256 73c3597f, uguale al dichiarato anche a fine review. Rispetto a 842f6622 `modules/notte/notte.py` non cambia, cambiano solo i test. R-946R7-1 è chiusa.

**Elementi del diff esaminati**
- `tests/test_unit_notte.py:3539`: il test chiama `_notifica_telegram` e finge che il testo completo superi il limite di Telegram, così parte il ripiego coi soli conteggi. Controlla che nel testo inviato resti «saltati: 2» e che non ci siano le righe per compito. Esito: ok.
- `modules/notte/notte.py:870`: è la chiamata dei soli conteggi che passa `saltati`. Ho rifatto il mutante «solo conteggi senza saltati» e ora il test lo uccide. Esito: ok.

**Prove**
- Test della notte sull'indice esportato: 279 passed.
- Mutanti (tutti quelli del #945, rifatti): 14 uccisi su 16. Gli altri 2 sono equivalenti: non cambiano il messaggio.
- Suite del kernel: 1241 PASS, 0 FAIL secondo il tuo file `kernel_444b.txt`. Qui ottengo 1240 PASS e 1 FAIL: è T31g, che fallisce per `sqlite_vec` mancante in questo ambiente e fallisce uguale anche a HEAD.

**Note:** restano solo le cosmetiche del #945 (un esito «saltato» dentro gli esiti verrebbe contato come ko, ma oggi non può succedere; righe lunghe che c'erano già prima). Non serve fare niente.

**Cosa non ho verificato:** la richiesta di firma che il kernel (gas.py) manda di notte (fuori da questo diff) e come appare il messaggio sul Telegram vero, che qui non posso riprodurre.

Ho aggiunto la riga #947-R7 alla memoria del revisore e l'ho committata (3dcb232e); il diff in stage resta 73c3597f.

File: /home/user/Gas/tests/test_unit_notte.py, /home/user/Gas/modules/notte/notte.py, /home/user/Gas/.claude/agents/memoria_revisore.md

## §5 DELTA TEST DEL MOTORE

- `tests/test_unit_notte.py`: da 379 a 279 passed. Sono tolti i test del filtro del riassunto (codice tolto) e aggiunti quelli della lista bianca.
- `tests/test_unit_gate.py`, `tests/test_unit_manutenzione.py`, `tests/test_unit_voice_stt.py`: 1082 passed.
- `tests/test_unit_kernel.py` (importa anche modules.notte), rieseguito sull'albero unito con main 488899a0 (e `tests/test_unit_notte.py` 279 passed sullo stesso albero):

```
=== RIEPILOGO: 1302 PASS, 0 FAIL ===
exit=0
```

Sul terzo merge (b522727c) era `=== RIEPILOGO: 1287 PASS, 0 FAIL ===`.

Sul secondo merge (48457a13) era `=== RIEPILOGO: 1257 PASS, 0 FAIL ===`.

Nessun FAIL.

## §6 STATO CI

Run del ramo al momento della scrittura (`gh api …/actions/runs?branch=claude/r7-r9-resoconto-arresto`):

```
48609599712	verifica-bot	completed/success	ad1ede2b
48609592182	CI	completed/success	ad1ede2b
48609548602	verifica-bot	completed/cancelled	7e22c7f5
48609538588	CI	completed/success	7e22c7f5
```

Mappatura commit → run:
- `ad1ede2b` (fine-task del terzo riallineamento): le run su quello SHA elencate qui sopra.
- `7e22c7f5` (fine-task del terzo riallineamento, prima versione): CI 48609538588 success, verifica-bot 48609548602 annullato dal push successivo.
- il merge `e83f3e8e` e la memoria `00545b22`: nessuna run su questo SHA (pushati insieme a `7e22c7f5`).
- il merge `4d5841b1` e la memoria `20a29683`: nessuna run su questo SHA, perché si pushano insieme al commit di fine-task.
- `1472758e` (fine-task del quarto riallineamento): run non ancora disponibile alla scrittura dell'handoff.
- commit di fine-task (questo file, mappatura corretta): run non ancora disponibile alla scrittura dell'handoff.

## §7 RISERVE APERTE

- Review #956-R7-merge: R-956-1 BASSA (doppioni #935-R4 e #924-CRM ereditati nella memoria) chiusa dal commit della memoria `00545b22`; R-956-2 COSMETICA (riga #440 doppia, PR mergiate fra le aperte, stato sopra le ~100 righe) corretta in questo commit, lo stato resta sopra le 100 righe.
- Nessuna dalla review #947-R7 (APPROVATO). Le riserve #943-#946 sono chiuse: R-943M-1 nello stato, le altre nello stesso diff. R-949M-1 è corretta in questo commit. Cosmetica #949: due righe della base doppie in `.claude/agents/memoria_revisore.md` (nessuna riga persa).
- Verifica esterna #444 su f71ffd0e: APPROVATO CON RISERVE. V-1 MEDIA (PR in conflitto con main) è chiusa da questo riallineamento; V-2/V-3 BASSE (catalogo fidato confermato da M1; tipo d'eccezione fino a 61 caratteri); V-4 BASSA.
- Le riserve del filtro del riassunto (R-922R7-*, R-923R7-*, R-925R7-*, R-928R7-*, V-1/V-3/V-7 della verifica esterna #444) sono superate: il codice non c'è più.
- Non verificato (dal revisore): il messaggio di richiesta firma che `gas.py` manda su Telegram di notte, fuori da questo diff e dalla decisione, e la resa sul Telegram vero.

## Allegato A — verdetti dei commit del motore delle sessioni precedenti della #444 (dall'handoff a `229d5aa1`, invariati)

Commit del motore e merge con codice del motore: verdetti integrali, incollati come li ha restituiti il revisore (#921, #922, #923, #924-MERGE, #925, #926 e #927 bocciati, #928). Una prima review #922 su una versione superata (con l'etichetta «non verificato») è stata interrotta da me prima del verdetto, perché M1 aveva cambiato la regola: nessun verdetto prodotto, nessuna riga in memoria.

### Commit `e017d2ea` — review #921-R7

## VERDETTO: APPROVATO CON RISERVE

Review #921-R7 (chat R7). Ramo `claude/r7-r9-resoconto-arresto` sopra 078a32af. Diff STAGED: 3 file, +296/−17, sha256 del diff 68dc7e33…, uguale prima e dopo il commit della memoria. Indice uguale al working tree.

Letture obbligatorie fatte: CLAUDE.md (sezioni 1, 5, 8, 9 e 10), `reports/stato_progetto.md` (voci R7 fetta 4 bis e V-3 bot #408) e la memoria del revisore (lezioni R7 da #866 a #896, in particolare #889, #891 e #895).

**Elementi del diff esaminati**

1. `modules/notte/notte.py:1107` — `_riepilogo_arresto` copia `esiti` e `avvisi` con `list()`, che è atomica sotto il GIL. Controlla `riepilogo_scritto` sotto il lock della guardia e scrive su disco fuori dal lock. Ogni errore è intercettato e loggato e la funzione ritorna `(fatti, False)`.
   - Rischi esaminati: corsa col giro, stallo, §9.
   - I dict di `esiti` non cambiano dopo l'append: `ripreso` viene messo prima della riga 1309 e `_aggiorna_lavoro` non li tocca.
   - Il giro tiene il lock solo per assegnazioni banali, mai durante I/O. Non c'è un lock dentro l'altro.
   - Nel thread del timer `stato` resta None, quindi niente SQLite.
   - Esito: **ok**.
2. `modules/notte/notte.py:1152` e `modules/notte/notte.py:1163` — il timer di sicurezza ATTESA_AVVISO_DURO_S viene armato PRIMA della scrittura del resoconto, quindi copre sia il disco sia la rete.
   - Il join della fine giro (ATTESA_AVVISO_DURO_S + 30, alla riga 1374) resta più lungo del timer di sicurezza.
   - Sonda in processo separato con timer veri:
     - scrittura «.arresto» appesa → rc 1 a 33 s dal timer di sicurezza, con la riga sullo stderr;
     - invio Telegram appeso → rc 1 a 33 s, file scritto.
   - Esito: **ok** sul codice, **riserva** sul test (R-921R7-2).
3. `modules/notte/notte.py:693` e `modules/notte/notte.py:739` — `componi_messaggio_interrotto` usa solo nome dal catalogo (validato da `_NOME_RE`, massimo 40 caratteri), OK/KO, numero di tool e durata. Oltre TELEGRAM_MAX_CHARS ripiega sui soli conteggi.
   - Sonda: la «RISPOSTA DEL MODELLO» sta nel file su disco (come nel riepilogo normale) ma non nel messaggio.
   - Mutanti «risposta nel messaggio» ed «errore nel messaggio» uccisi.
   - Esito: **ok**.
4. `modules/notte/notte.py:791` — `_scrivi_atomico` ha un suffisso opzionale. Il default "" lascia invariate le altre scritture (in_corso, stato_lavori). Il timer usa «.arresto», quindi due scritture insieme non si mescolano mai nello stesso file. Esito: **ok**.
5. `modules/notte/notte.py:1337` — il giro mette `riepilogo_scritto = True` dopo aver scritto il riepilogo completo.
   - Codice corretto. Sonda: con il timer fatto scattare da `_lezioni_in_attesa`, cioè dopo la scrittura, il file resta quello COMPLETO.
   - Nessun test però lo protegge: col mutante `pass` passano tutti i 257 test e il riepilogo minimo sovrascrive quello completo.
   - Esito: **riserva** (R-921R7-1).
6. `tests/test_unit_notte.py:3182` — round-trip agentico col kernel vero (§7): due tool call nel primo compito (ruoli user, assistant, tool, assistant, tool, assistant), il secondo compito appeso fa scattare il tetto duro. Controlla file, messaggio, `in_corso.json` e `stato_lavori`. Esito: **ok**.
7. Contesto: i test esistenti che leggono `inviati[0][3]` catturano con `lambda *a, **kw`. L'indice 3 resta TETTO_DURO_NOTTE e i nuovi argomenti sono keyword, quindi sono compatibili (`tests/test_unit_notte.py:2900`). Esito: **ok**.
8. `reports/setup_notte.md:77` — 5 minuti corrispondono a MARGINE_DURO_S = 300 e il testo citato corrisponde a TETTO_DURO_NOTTE. Esito: **ok**.

**Prove eseguite** (sulla copia dell'indice in scratchpad, venv Python 3.13)
- `test_unit_notte`: 257 passed. Gate + manutenzione: 883 passed.
- `git diff --check` pulito, 0 caratteri Cf/Cc nelle righe aggiunte. Nessun chiamante esterno delle funzioni toccate.
- Wall of Shame: nessuno slicing della history, nessuna simulazione di tool nel codice di produzione. Guardrail §8 non toccati.
- Sonde in processo separato, con timer veri e os._exit vero:
  - **normale**: rc 1 a tetto + margine, `ultimo_giro.md` minimo col primo compito e l'avviso dell'arresto, messaggio con «Compito fermato a metà: appeso», «appeso» rimasto in `in_corso.json`;
  - **disco che rifiuta** (`ultimo_giro.md` è una cartella): rc 1, messaggio senza rimando al file, warning `IsADirectoryError`;
  - **scrittura appesa** e **invio appeso**: rc 1 dal timer di sicurezza.
- Mutanti: 13 uccisi su 17.

**Riserve**
- **R-921R7-1 BASSA (test)**: il legame giro → guardia non è coperto da nessun test.
  - Sopravvive il mutante «il giro non segna `riepilogo_scritto`» (`modules/notte/notte.py:1337`): nel caso reale il riepilogo minimo sovrascrive quello completo, perdendo stato del mattino e lavori ricorrenti.
  - Sopravvive anche il mutante `avvisi=[]` nel `guardia.update` (`modules/notte/notte.py:1265`).
  - Il test a `tests/test_unit_notte.py:3293` mette il flag a mano.
  - Correzione: un test nel flusso vero, col timer fatto scattare da `_lezioni_in_attesa`, che verifichi «## Lavori ricorrenti» ancora nel file. Più un controllo, nel round-trip, che un avviso del giro (per esempio quello del budget) sia nel resoconto.
- **R-921R7-2 BASSA (test)**: nessun test fissa l'ordine «armo del timer di sicurezza → resoconto → avviso».
  - Sopravvive il mutante che chiama `_riepilogo_arresto` prima dell'armo. In produzione, con un disco appeso e un compito appeso insieme, il processo resterebbe appeso.
  - `tests/test_unit_notte.py:2997` registra solo armato/avviso/fermo, con una guardia vuota che non scrive niente.
  - È la stessa lezione di #895 («registrare i passi»).

**Note cosmetiche** (non bloccanti)
1. La docstring di `_giro_scaduto` dice ancora «testo fisso «INTERROTTO»» (`modules/notte/notte.py:1140`).
2. Con il disco appeso l'avviso Telegram si perde (sonda: nessun messaggio, rc 1). Il compromesso «disco prima della rete» va bene, ma il limite non è dichiarato.
3. Se `os.replace` fallisce resta in `.gas_notte` il temporaneo `.ultimo_giro.md.tmp.<pid>.arresto`, con dentro il testo del modello (comportamento già esistente di `_scrivi_atomico`). Il test a `tests/test_unit_notte.py:3305` fallisce prima di crearlo.
4. `compito_fermato` viene riletto dopo la scrittura (`modules/notte/notte.py:1165`): in una finestra stretta file e messaggio possono nominare compiti diversi.
5. Il test a `tests/test_unit_notte.py:3324` patcha `os.replace` per tutto il processo. È lo stesso schema che il bot #427 aveva contestato per `os.write`; qui è innocuo.
6. Nessun test fissa che il rimando a `ultimo_giro.md` resti anche nei soli conteggi, cioè proprio quando serve di più.

**Rischi esplicitamente esclusi**
- Comportamento sul Mac sotto launchd e invio Telegram reale: non riproducibili qui. Le sonde usano un `invia_notifica` finto e un kernel finto appeso.
- `claude -p` reale durante l'arresto: limite R-866R7-1 già dichiarato.
- Filesystem di rete o disco lento reale: simulato solo con una scrittura appesa.
- Suite del kernel non rilanciata: `gas.py` non è toccato; ti fidi del tuo 1225 PASS 0 FAIL.

**Memoria**: riga `#921-R7` e una lezione nuova (un flag scritto da un thread e letto da un altro va provato nel flusso vero, non messo a mano nel test) aggiunte in coda a `/home/user/Gas/.claude/agents/memoria_revisore.md` e committate da sole con `scripts/commit_memoria_revisore.sh` (commit 931a2d6c). Il diff staged è rimasto intatto (sha256 68dc7e33 uguale).

File e strumenti delle prove:
- sonde: `/tmp/claude-0/s/783638956785/scratchpad/mut/sonda.py`, `/tmp/claude-0/s/783638956785/scratchpad/mut/sonda_flag.py`
- mutanti: `/tmp/claude-0/s/783638956785/scratchpad/mut/muta.py`
- copia dell'indice: `/tmp/claude-0/s/783638956785/scratchpad/r7idx`

### Commit `5743d5f5` — review #922-R7

## VERDETTO: APPROVATO CON RISERVE

Review #922-R7. Diff staged su `claude/r7-r9-resoconto-arresto` sopra e017d2ea: 3 file, +424/−26, sha256 del diff f1eb7590 (dopo il commit della memoria non è cambiato). Prima della review ho letto CLAUDE.md (§5, §8, §10), `reports/stato_progetto.md` (le voci R7) e la memoria del revisore.

**Elementi del diff esaminati**

1. `modules/notte/notte.py:407` — `riassunto_compito` restituisce un testo solo se il compito è riuscito, la risposta viene da `claude-cli` e `contaminato is False`. Rischio: perimetro più largo di quello deciso dall'operatore. Esito **ok**: il perimetro è più stretto del deciso (solo il cervello forte, coerente con CLAUDE.md §2) ed è dichiarato in docstring e in setup_notte. Il mutante «contaminato assente = pulito» viene ucciso.
2. `modules/notte/notte.py:344` — `_compito_contaminato` usa `_finestra_e_contaminata` sull'intera cronologia, più `_pin_non_fidato` e `_pin_non_fidato_visto`. Rischio: un segno che dice «pulito» quando non lo è. Esito **ok**: segno assente o in errore → contaminato (mutanti uccisi). Il riepilogo di compressione è coperto da R-203-1 a gas.py:2542. `claude -p` gira con `--tools ""` (brains/claude_cli.py:572), quindi niente letture fuori dagli eventi di Gas. Il calcolo avviene prima della riflessione (`modules/notte/notte.py:484`, mutante ucciso).
3. `modules/notte/notte.py:363` — `_RIASS_URL` riconosce domini solo con lettere `[a-z]` ASCII. Rischio: link cliccabili che passano. Esito **riserva**, vedi R-922R7-1.
4. `modules/notte/notte.py:394` — le frasi con una parola-spia vengono scartate senza lasciare traccia. Rischio: riassunto ingannevole. Esito **riserva**, vedi R-922R7-2.
5. `modules/notte/notte.py:925` — oltre il limite di Telegram il messaggio perde prima i riassunti, poi resta coi soli conteggi. Esito **ok**: i mutanti «niente passo intermedio» e «passo intermedio coi riassunti» vengono uccisi.
6. `modules/notte/notte.py:736` — `_consumo_forte` usa le funzioni di gas.py; un conto illeggibile vale None, cioè forte fermo (fail-closed confermato a gas.py:1445). Esito **ok**. Mutante vivo «`usato is None` col forte spento» (cosmetico).
7. Riserve di #921:
   - `tests/test_unit_notte.py:3362` chiude R-921R7-1: il timer parte da `_lezioni_in_attesa` dopo la scrittura vera, e i mutanti «riepilogo_scritto mai messo» e «guardia senza avvisi» ora vengono uccisi.
   - `tests/test_unit_notte.py:3388` chiude R-921R7-2: il mutante «resoconto prima dell'armo del timer di sicurezza» viene ucciso.
   - Cosmetiche 1, 2, 4 e 6 chiuse.
8. `tests/test_unit_notte.py:3434` — round-trip §7 col kernel vero: due chiamate a strumenti, poi la risposta, con la sequenza dei ruoli verificata. Esito **ok**.
9. Wall of Shame: nessuno slicing della cronologia (si passa la storia intera) e nessuna simulazione di strumenti nel codice di produzione. Esito **ok**.

**Test (eseguiti da me su una copia dell'indice)**: notte 274 passed; crm, dotenv, esecutore, gate, manutenzione e sottofondo 1410 passed; kernel 1225 PASS, 0 FAIL. Mutanti: 15 uccisi su 26.

**Riserve**

- **R-922R7-1 MEDIA, da chiudere prima del merge.** Il filtro lascia passare cose che Telegram rende cliccabili, contro la regola «toglie link e URL… comandi». Provato con `filtra_riassunto`:
  - domini con lettere sosia o non latine: «p» + U+0430 (a cirillica) + «ypal.com», un dominio greco «.com», un dominio cirillico «.рф» passano intatti;
  - @menzioni a inizio parola: «Il supporto e @evil_support_bot oggi.» passa (`modules/notte/notte.py:365` vuole un carattere prima della @);
  - comandi del bot: «/clear» e «/notte» passano, e un tocco li manda al bot di Gas (/clear cancella la conversazione);
  - forme a larghezza piena: passano, perché manca la normalizzazione NFKC.

  Rimedio: NFKC per primo; lettere solo latine (o una regex dei domini che accetti anche Unicode); togliere i pezzi `@\w+` e `/\w+` a inizio parola; un test senza parole-spia per ciascun caso.
- **R-922R7-2 MEDIA.** Le frasi tolte in silenzio possono ribaltare il senso: «Il pagamento di Rossi non e arrivato. Tutto il resto e in ordine.» diventa «Tutto il resto e in ordine.». Se il filtro svuota tutto il riassunto, il messaggio non lo dice. In più le parole-spia sono larghissime (pag, invi, esegu, verific, contatt, apri, sistema): frasi normali come «Ad aprile…», «La pagina…» o «Ho eseguito…» spariscono. Rimedio: un segno visibile dove si è tolto qualcosa («[…]») e una riga fissa quando il riassunto viene svuotato.
- **R-922R7-3 BASSA.** I rischi residui NON sono dichiarati, né nella docstring del modulo né in `reports/setup_notte.md`. Vanno scritti:
  - inviti in forma imperativa non coperti, propri di Gas: «Approva la 7.», «Mergia la PR 12», «Annulla la richiesta 5.», «Accetta…»;
  - numeri scritti in lettere o separati da «/» («333-12 / 34-567» passa);
  - URL scritti a parole;
  - il segno usato è quello del cancello (UNTRUSTED_INPUT_TOOLS), non l'allowlist più severa della riflessione (`_TOOL_OUTPUT_FIDATO`, R-200-1);
  - i nomi dei lead presi dal blocco di memoria ora possono arrivare su Telegram, mentre il messaggio del mattino era «solo numeri, mai nomi».
- **R-922R7-4 BASSA, test.** Restano verdi i mutanti che tolgono `_RIASS_URL`, `_RIASS_EMAIL`, `_RIASS_IBAN`, `_RIASS_CODICI`, `_RIASS_BLOCCHI` o il passaggio sulla categoria C: ognuno dei 9 testi malevoli di `tests/test_unit_notte.py:3483` contiene anche una parola-spia, che fa cadere la frase comunque. Resta verde anche `esito["provider"] = "claude-cli"` fisso a `modules/notte/notte.py:463`: la regola «solo il forte» è provata solo sulla funzione pura, mai passando da `_esegui_compito` con una risposta pulita di un modello non forte. Non è provato da solo nemmeno `_pin_non_fidato_visto`.
- **R-922R7-5 BASSA.** Le regex lavorano sull'intera risposta e sono quadratiche: «a.»×16000 (32k caratteri) richiede 10,0 s, «a-»×16000 10,6 s, «1.»×16000 6,6 s. Rimedio: tagliare l'ingresso (2-4k caratteri) prima delle regex, tanto il riassunto è al massimo di 300.
- **COSMETICHE.**
  - `tests/test_unit_notte.py:3516` non contiene nessun riassunto (`ricorda` contamina): prova la riga «Ha letto contenuti esterni», non i riassunti.
  - L'assert `"non verificato)" not in testo` distingue maiuscole e minuscole, e la riga finale contiene «NON verificato)».
  - «Ha letto contenuti esterni» compare anche quando la contaminazione viene dal blocco di memoria o dall'errore fail-closed.
  - La docstring di `componi_messaggio_interrotto` (modules/notte/notte.py:861) dice «come il messaggio del mattino», che ora ha i riassunti.
  - Il mutante «compito riletto» non ha un test.
  - Le cosmetiche 3 e 5 di #921 (temporaneo «.arresto», os.replace patchato) restano aperte.

**Rischi esclusi (cosa NON ho verificato)**
- Come i client Telegram rendono cliccabili domini IDN, @menzioni e /comandi l'ho dedotto dal funzionamento noto di Telegram, non l'ho provato: qui non c'è un client né un bot configurato. Le sonde riguardano solo il testo prodotto dal filtro.
- Non ho controllato se un compito notturno vero sul Mac passa da `claude-cli` con GAS_SOLO_OPUS acceso: non è riproducibile in dev.
- Non ho controllato come si comporta `_pin_non_fidato` con il blocco di memoria vero, cioè con un DB coi contatti.

**Memoria**: riga contatore #922-R7 più 3 lezioni (filtri in OR da provare stadio per stadio; entità cliccabili di Telegram; omissioni che ribaltano il senso). Committata con `scripts/commit_memoria_revisore.sh` (11700b38). L'indice del diff sotto review non è stato toccato.

File:
- /home/user/Gas/modules/notte/notte.py
- /home/user/Gas/tests/test_unit_notte.py
- /home/user/Gas/reports/setup_notte.md
- /home/user/Gas/.claude/agents/memoria_revisore.md
- Sonde e mutanti: /tmp/claude-0/s/783638956785/scratchpad/rev922b/sonda_filtro.py, /tmp/claude-0/s/783638956785/scratchpad/rev922b/sonda_filtro2.py, /tmp/claude-0/s/783638956785/scratchpad/rev922b/sonda_tempi.py, /tmp/claude-0/s/783638956785/scratchpad/rev922b/mutanti.py

### Commit `1c41a5e8` — review #923-R7

## VERDETTO: APPROVATO CON RISERVE

Review #923-R7: diff staged del ramo `claude/r7-r9-resoconto-arresto` sopra 5743d5f5. Tocca 3 file (+158/−35). Impronta sha256 del diff: 4ebd4137.

Letture obbligatorie fatte: CLAUDE.md (sezioni 1, 5, 8, 9 e roadmap), `reports/stato_progetto.md` letto in modo mirato, `.claude/agents/memoria_revisore.md` con le lezioni #921 e #922.

**Cosa ho verificato**
- Test: 295 passed su una copia esatta dell'indice (`git checkout-index`), in `/tmp/claude-0/s/783638956785/scratchpad/r923/copia`.
- Sonde in `/tmp/claude-0/s/783638956785/scratchpad/r923/sonde.py`: circa 40 casi, avversari e legittimi.
- Mutanti in `/tmp/claude-0/s/783638956785/scratchpad/r923/mutanti.py`: 21 provati, 13 uccisi.
- Tempi con caratteri che NFKC espande, in `/tmp/claude-0/s/783638956785/scratchpad/r923/espansioni.py`.

**Elementi del diff esaminati**
1. `modules/notte/notte.py:415`: prende i primi 4000 caratteri, poi applica NFKC.
   - Rischio: tetto dell'ingresso aggirabile.
   - Esito: riserva R-923R7-4.
2. `modules/notte/notte.py:395`: `_solo_latino` scarta le frasi con lettere di altri alfabeti.
   - Rischio: sosia (lettere che sembrano altre) e invisibili.
   - Esito: riserva R-923R7-1 sul meccanismo, R-923R7-3 sui test.
   - Provato: il sosia cirillico è scartato. Con la funzione disattivata, «Сlicca qui.» (С cirillica) passa e tutta la suite resta verde.
3. `modules/notte/notte.py:371`: domini con lettere Unicode.
   - Rischio: domini cliccabili che restano nel testo.
   - Esito: ok su «caffè-sicuro.it», «banca.éu», «t．me/abc» e «xn--…».
   - Ma «banca。it» (U+3002) passa: riserva R-923R7-1.
   - Il mutante «di nuovo ASCII» resta vivo: R-923R7-3.
4. `modules/notte/notte.py:373` e `modules/notte/notte.py:374`: `\S*@\S*` e `(?<!\w)/\S+`.
   - Rischio: @menzioni e /comandi cliccabili su Telegram.
   - Esito: ok. Tolti «@evil_support_bot», «/clear», «(/notte)» e «／clear» (grazie a NFKC). Restano «e/o» e «3/4».
   - Il lookbehind non ha test (cosmetica).
5. `modules/notte/notte.py:381`: parole-spia ristrette.
   - Rischio: falsi negativi.
   - Esito: riserva R-923R7-2.
   - Restano come volevi: «Il pagamento di Rossi non è arrivato.», «aprile», «contatti salvati», «Ho verificato i conti».
6. `modules/notte/notte.py:425`: segno TOLTO, senza doppioni consecutivi, e `""` se resta solo TOLTO.
   - Rischio: senso ribaltato in silenzio.
   - Esito: ok. «Il bonifico di Rossi non è arrivato. Tutto ok.» diventa «[…] Tutto ok.».
   - L'invio usa `invia_notifica` senza parse_mode, quindi «[…]» o «[Rossi](» non possono diventare link.
7. `modules/notte/notte.py:640`: riga «Riassunto tolto tutto dal filtro».
   - Rischio: compare nei casi sbagliati.
   - Esito: ok nel codice. È raggiungibile solo con contaminato False, perché il ramo prima prende tutto il resto.
   - Ma sono vivi i mutanti «senza controllo del provider» e «senza controllo della risposta» (cosmetica).
8. `tests/test_unit_notte.py:3632`: provider non forte che passa da `_esegui_compito`.
   - Esito: ok. È il round-trip agentico richiesto da CLAUDE.md §7.
   - Non controlla però che la riga «tolto tutto» manchi.
9. `reports/setup_notte.md:78`: rischi residui dichiarati.
   - Esito: ok, coerenti con la docstring.
   - Contesto verificato: `gas.py:2552` usa `UNTRUSTED_INPUT_TOOLS` e `gas.py:1051` è `_TOOL_OUTPUT_FIDATO`. L'affermazione «un write_file non contamina» è giusta.

**Wall of Shame e sezione 9**: niente tagli della cronologia (il `[:RIASSUNTO_INGRESSO_MAX]` taglia una stringa). Niente output di tool simulato: `_KGratuito` è un kernel finto solo nei test. `filtra_riassunto` cattura ogni eccezione, scrive un `logging.warning` e ripiega su `""`. Il cap di 10 iterazioni e `_get_window` non sono toccati.

**Stato delle riserve #922**
- R-922R7-1, R-922R7-2, R-922R7-3, R-922R7-5: chiuse nel meccanismo.
- R-922R7-4: chiusa solo in parte (vedi R-923R7-3).
- Cosmetiche #922: chiuse.

**Riserve nuove (tutte BASSE)**

Il rischio è basso perché il testo arriva solo da Opus, in un turno che non ha letto contenuti esterni: il filtro è una difesa in più.

- **R-923R7-1 BASSA**: `_solo_latino` non ferma i sosia latini né i segni combinanti invisibili.
  - Passano «Pɑga ora.» (U+0251) e «ᴄlicca qui.» (U+1D04).
  - Passa anche «Cli᠋cca qui.» con U+180B, un carattere di categoria Mn che `rendi_visibili` non mostra: su Telegram si legge «Clicca qui.».
  - Passa «banca。it» (U+3002, che NFKC lascia com'è); se Telegram lo renda un link non l'ho verificato.
  - Correzione proposta: dopo NFKC scartare ogni carattere di categoria M (gli accenti italiani sono già composti); accettare solo lettere con base NFD in ASCII; trattare U+3002 come punto.
- **R-923R7-2 BASSA**: con le radici ristrette passano le forme col pronome attaccato, che prima venivano prese.
  - Passano: «Pagalo oggi.», «Contattalo domani.», «Aprilo stasera.», «Verificalo», «Eseguilo», «Esegua lo script.».
  - Proposta: aggiungere `(?:l[aio]|gli|ne)?` senza «le» dopo «apri», per non prendere «aprile».
  - Le date con «/» ora spariscono in silenzio: «Prossima scadenza: 15/12/2026.» diventa «Prossima scadenza: .».
  - Con `{0,3}` sparisce anche «12 - 15 - 20».
  - Tolte per eccesso, ma il «[…]» resta visibile: «Fatture pagate», «operazioni eseguite», «persone contattate».
- **R-923R7-3 BASSA**: i test non provano `_solo_latino` né il dominio Unicode da soli.
  - I casi cirillici e greci a `tests/test_unit_notte.py:3591` e `tests/test_unit_notte.py:3593` hanno tutti un dominio che l'URL toglie comunque, quindi i due stadi si coprono a vicenda.
  - Restano vivi i mutanti «senza `_solo_latino`» e «`_RIASS_URL` di nuovo ASCII».
  - Servono due casi: «Сlicca qui.» con С cirillica e senza dominio, e «Il sito caffè-sicuro.it è nuovo.».
- **R-923R7-4 BASSA**: il tetto dei 4000 caratteri sta prima di NFKC, che può allungare il testo.
  - «㏂» (U+33C2) × 4000 diventa «a.m.» × 4000: 2,1 s a compito, contro 0,13 s senza espansione. Con 10 compiti si arriva a circa 21 s.
  - Il test a `tests/test_unit_notte.py:3623` non copre il caso.
  - Correzione: tagliare di nuovo dopo la normalizzazione.

**Cosmetiche**
- Vivi senza test: firm, autorizz, effettu, le radici ristrette verific/esegu, il lookbehind di `_RIASS_COMANDI`, i due controlli della riga «tolto tutto».
- `modules/notte/notte.py:103` è lunga 126 caratteri.
- NFKC cambia «…» in «...» nel testo che resta.
- «Sig.ra» viene tolto come dominio: c'era già prima.

**Rischio escluso**: non ho verificato come Telegram rende davvero «banca。it», U+180B e i sosia latini. Non c'è un client Telegram nell'ambiente e non ho fatto chiamate esterne: la gravità è stimata, non misurata. Non ho rilanciato le suite kernel, gate, manutenzione e sottofondo: il delta non tocca `gas.py` e nessun altro file usa il filtro (controllato con grep).

**Memoria**
- Riga contatore #923-R7 e 3 lezioni aggiunte a `/home/user/Gas/.claude/agents/memoria_revisore.md`.
- Committata con `scripts/commit_memoria_revisore.sh` (commit 6927440f, solo quel file); il diff staged sotto review è rimasto intatto.

### Commit `3063b7f4` (merge di main c81f30f2) — review #924-MERGE-R7

Verdetto RIEMESSO dal revisore il 2026-12-10 per il gate B (fine-task: «il revisore riemette il verdetto con le citazioni nella forma del gate»): cambia solo una citazione, diventata non verificabile dopo lo snellimento dello stato. Sotto il riemesso, poi l'originale in un blocco di codice.

## VERDETTO: APPROVATO CON RISERVE

Verdetto riemesso il 2026-12-10 per il gate B: cambia solo la citazione della seconda nota COSMETICA. La riga 429 di `reports/stato_progetto.md` esisteva al momento della review (stato lungo), ma dopo il merge della #439 (stato snellito a 81 righe) non esiste più; la stessa riga, identica byte per byte (stesso md5 di quella al commit 3063b7f4), oggi è `reports/stato_storico.md:1137`. Esito, riserve e resto del testo sono invariati; non è una nuova review.

Review #924-MERGE-R7. Ho controllato il merge staged di origin/main c81f30f2 (#435 firma, che contiene #437, #438 e #441) nel ramo `claude/r7-r9-resoconto-arresto` (PR #444, HEAD cbda7728, base 078a32af). Rispetto a HEAD lo staged tocca 29 file (+2884/−206). L'hash ufficiale del diff staged (`bash scripts/hash_diff_staged.sh`), preso prima e dopo la mia riga di memoria, è `ee2a378b0614017f979145c34901bb3e665aebb66b94dc64cf12021b269d7041`.

Letture obbligatorie fatte: CLAUDE.md (§1, 5, 8, 10), reports/stato_progetto.md letto a pezzi, memoria del revisore (lezioni sui merge: 2026-10-12, 2026-12-02, 2026-12-04).

### Risoluzione del merge (confronto file per file sui tre lati)
- Ognuno dei 26 file toccati solo da main è identico a MERGE_HEAD (gas.py, modules/gate/gate.py, tutto modules/sviluppo/, crm, bot.py e i test).
- I file toccati solo dal ramo sono identici a HEAD: `modules/notte/notte.py` e `tests/test_unit_notte.py`. Fa eccezione `reports/setup_notte.md`, che ha in più la frase V-3 dichiarata.
- `reports/handoff.md`, `reports/ultimo_report.md` e `reports/diff_sessione.md` sono identici a HEAD, come vuole la regola 3.
- `.claude/agents/memoria_revisore.md` è l'unione esatta dei due lati. Ho confrontato le righe come multiinsiemi (base + ramo + main): nessuna riga in più, nessuna in meno, e ogni lato conserva il suo ordine.
- `reports/stato_progetto.md` è uguale a main più le 2 righe del ramo. L'unica riga diversa dall'atteso è quella della fetta, aggiornata con la verifica esterna #444. Ho controllato via API il link al commento 7467008275: è sull'head cbda7728.
- Nessun marcatore di conflitto, `git diff --check` pulito, nessun carattere invisibile (Cf/Cc) nelle righe aggiunte.

### Elementi del diff esaminati
- `modules/notte/notte.py:782` — `_consumo_forte` importa `_env_flag`, `_leggi_uso_claude_cli` e `_tetto_claude_cli_usd` da gas.py. Rischio: che main li abbia rinominati o ne abbia cambiato la firma. Main tocca gas.py solo in due punti: `gas.py:2530` (tre prefissi negati della cassetta) e `gas.py:7544` (il comando `firma-chiavi`). I tre nomi esistono invariati a `gas.py:931`, `gas.py:1445` e `gas.py:1475`. Sonda sull'albero unito con `GAS_CLAUDE_CLI=1`: `{'forte_usato': 0.0, 'forte_tetto': 4.6}`; senza il flag: `{}`. Esito: ok.
- `modules/notte/notte.py:356` — `_compito_contaminato` usa il segno del kernel `gas.py:2546`, che legge `UNTRUSTED_INPUT_TOOLS` (`modules/gate/gate.py:108`). Rischio: che main abbia cambiato il taint o aggiunto strumenti che il segno non vede. Main non tocca né `modules/gate/gate.py:108` né il corpo di `gas.py:2546`, e non aggiunge strumenti al kernel. Sonda col segno vero di GasKernel: `read_file` dà True, `data_ora` dà False. Anche `tests/test_unit_notte.py:3415` usa il segno vero. Esito: ok.
- `modules/gate/gate.py:570` (contesto, di main) — `_ombreggia_o_firma` mette al livello MAI `modules/sviluppo/` e i file di codice in radice con nome della libreria standard. Rischio: che i compiti di notte si vedano negare delle scritture. Notte non chiama `livello_scrittura`, il catalogo d'esempio non scrive file e la suite del gate passa (850). Esito: ok.
- `modules/notte/notte.py:939` — notte importa da `modules.telegram.bot` `TELEGRAM_MAX_CHARS`, `invia_notifica`, `lunghezza_telegram` e `tronca_visibile`. Main cambia bot.py solo nella riga del merge a voce (`modules/telegram/bot.py:1120`). La catena bot → cassetta → firma → cryptography viene caricata solo quando serve: notte non dipende da cryptography. Esito: ok.
- `reports/setup_notte.md:82` — la V-3 della verifica esterna #444 è dichiarata. L'ho provata con `filtra_riassunto`: «Il pagamento di Rossi non è arrivato. Tutto il resto è in ordine.» passa intera, senza «[…]». La frase dichiarata è vera e copre quello che il verificatore chiedeva. Esito: ok.

### Test sull'albero unito (copia dell'indice, venv del scratchpad, cryptography 51.0.1 già presente)
- tests/test_unit_notte.py, test_unit_gate.py, test_unit_sottofondo.py e test_unit_manutenzione.py: **1411 passed** (295 + 850 + 215 + 51). Notte 295, come alla #923; il gate ha i 2 test nuovi di main.
- `python tests/test_unit_kernel.py`: **1225 PASS, 0 FAIL**. Main modifica T100 ma non aggiunge test, quindi il conteggio non cambia.
- In più ho lanciato cassetta, esecutore e crm: 559 passed + 2 test che hanno bisogno di `git` (falliti nella copia senza .git, passati nel repo vero), cioè 561 in totale.

### Riserve
- **R-924MR7-1 BASSA — regola 3 incompleta.** È lo stesso schema di R-922MV-1 e delle lezioni del 2026-12-02 e del 2026-12-04. Il merge butta l'handoff di main (#435), ma in stato_progetto.md mancano:
  - (a) La #435 risulta ancora aperta: è MERGIATA il 6-12 (c81f30f2, head b1d9e7cb), ma `reports/stato_progetto.md:39` dice ancora «ramo `claude/mani-voce-firma`».
  - (b) Il verdetto finale del bot su b1d9e7cb (review 6213798255, APPROVATO CON RISERVE, neutral). La sua V-1 BASSA è vera: la regex a `modules/sviluppo/esiti.py:62` accetta qualunque parola di 4-40 caratteri dopo il numero. L'ho riprodotto sull'albero unito: «no 10 euro» dà ('NO', 10), «no 3 volte» dà ('NO', 3), «mergia 3 grazie» dà ('MERGIA', 3).
  - (c) La verifica esterna #435 su cacec244 (commento 7466535404). Contiene una V-2 BASSA: `modules/__init__.py` è al livello 2 del cancello e la regola G4 non lo copre. Oggi sta solo nel §6 dell'handoff scartato.
  - (d) La V-2 bassa del bot #435 su c2e0b592 («il test della chiave fuori portata non copre ogni strumento»), che nel §7 di main risulta «aperta».

  Correzione: una riga «Verdetti finali sulla #435» nello stato, col commit di fine-task.
- **R-924MR7-2 BASSA — report di sessione da rifare dopo il merge.** handoff, ultimo_report e diff_sessione sono ancora quelli di cbda7728. Dopo il commit la base della sessione diventa c81f30f2: rispetto a main restano 8 file, +1128/−1013. Da aggiornare: §2 (diff --stat sulla base nuova), §4 (con questo verdetto), §6 (CI del nuovo head) e §1 (il merge). È anche la correzione chiesta dalla V-1 della verifica esterna #444.
- **COSMETICHE:**
  - La modifica di `reports/setup_notte.md` finisce dentro il commit di merge invece di un commit a parte: va citata nel messaggio del commit.
  - `reports/stato_storico.md:1137` (riga archiviata dello stato lungo: al momento della review era la riga 429 di `reports/stato_progetto.md`, spostata nello storico dallo snellimento della #439; riga preesistente del ramo, non del merge) elenca ancora «bot #408 V-3 2° giro» come dichiarato in docstring, mentre la #444 lo chiude.

### Cosa NON ho verificato
- La correttezza del codice della #435 (firma, cassetta, esecutore, cancello G4). È già passato da revisore e verifiche (#911–#938-MV, cinque revisioni di sicurezza). Io ho verificato solo che i file siano identici a main e che i test passino sull'albero unito.
- La CI del commit di merge: non è ancora pushato.
- Il comportamento reale su Mac/VPS (Telegram, `claude -p`, chiave Ed25519): non riproducibile qui.
- Le riserve del §7 di main le ho controllate per ID e per presenza nello stato, non rilette nel merito una per una. R-911MV-1/2, R-912MV-1 e R-920MV-2 risultano chiuse nell'handoff di main.

### Memoria
Ho scritto la riga `#924-MERGE-R7` in coda a `/home/user/Gas/.claude/agents/memoria_revisore.md`, senza lezioni nuove: è una recidiva di lezioni già in memoria. `bash scripts/commit_memoria_revisore.sh` è uscito con 0 ma non ha committato. Con il merge in corso `git commit -o` non è permesso: in gas_debug.log c'è il WARN «cannot do a partial commit during a merge». L'indice è intatto e l'hash staged resta `ee2a378b…`.

La riga è solo nel working tree (stato `MM`). Se la metti in staging prima di `bash scripts/segna_review_ok.sh`, l'hash del diff cambia. Altrimenti committala dopo il merge.

Il testo originale del verdetto #924-MERGE-R7 è nell'allegato in fondo a questo file (fuori dal §4, perché la sua citazione della riga 429 dello stato non è più verificabile).

### Commit `d1b162f8` — review #925-R7

## VERDETTO: APPROVATO CON RISERVE

**Review #925-R7**: diff staged sul ramo `claude/r7-r9-resoconto-arresto` (PR #444), sopra 6f1c5cf2. 4 file, +44/−14, sha256 del diff ba08b2e7. L'indice è rimasto intatto dopo il commit della memoria (4f1b8e42).

Letture obbligatorie fatte: CLAUDE.md §5/§7/§9, `reports/stato_progetto.md` (mirato) e la memoria del revisore (coda e lezioni su regex e filtri). Ho applicato le lezioni del 2026-12-06 sui filtri a stadi in OR.

### Elementi del diff esaminati

1. `modules/notte/notte.py:397`: `_RIASS_DENARO`, un'alternanza semplice di radici e simboli, senza distinzione tra maiuscole e minuscole.
   - Rischi esaminati: lentezza patologica della regex (ReDoS) e confini di parola.
   - Esito: **ok** sul piano tecnico. Il costo è lineare e `\b` non scatta dentro «Europa», «europeo», «script» né «impagabile».
   - Esito: **riserva** sulla copertura (R-925R7-1).
2. `modules/notte/notte.py:437`: la condizione ora è RICHIESTA o DENARO o lettere non latine.
   - Rischi esaminati: regressioni o crash.
   - Esito: **ok**. Il cambio può solo togliere frasi in più. Il try/except di `filtra_riassunto` resta intatto (§9) e «[…]» non si ripete due volte di fila.
3. `modules/notte/notte.py:89`: la docstring dice «REGOLA DEL RIASSUNTO (decisione dell'operatore, 2026-12-06…)».
   - Rischio esaminato: V-7, cioè la fonte della regola.
   - Esito: **ok**, nel posto indicato da M1. Lo stesso vale per `reports/setup_notte.md:72`.
4. `modules/notte/notte.py:96`: la docstring promette che si toglie «OGNI frase che parla di denaro».
   - Rischio esaminato: una promessa falsa.
   - Esito: **riserva** (R-925R7-1). La stessa frase assoluta sta in `reports/setup_notte.md:82`.
5. `tests/test_unit_notte.py:3608`: il test ora vuole «[…] Tutto ok.».
   - Esito: **ok**, coerente con la decisione.
6. `tests/test_unit_notte.py:3666`: le 14 frasi parametrizzate.
   - Rischio esaminato: test che non uccidono i mutanti.
   - Esito: **riserva** (R-925R7-2).
7. `reports/stato_progetto.md:11`: la riga «Verdetti finali sulla #435».
   - Esito: **ok**, R-924MR7-1 chiusa. La #435 risulta MERGIATA anche nella riga della firma.
8. Contesto: `gas.py:4519` (file non toccato dal diff). Un pin con lead inseriti dall'operatore (fidati) NON segna il compito come contaminato. Quindi un compito notturno non contaminato può vedere nomi e note dei lead, comprese cifre, e riassumerle.

### Prove eseguite (sulla copia dell'indice)

- `tests/test_unit_notte.py`: 309 passed.
- `tests/test_unit_kernel.py`: 1225 PASS, 0 FAIL (il round-trip richiesto dalla §7).
- Il controllo degli spazi (`--check`) è pulito. Nessuna riga di codice o test sopra i 100 caratteri.
- Nessuno slicing della cronologia, nessuna simulazione di tool, nessun guardrail toccato.

### Riserve

**R-925R7-1 (MEDIA): la V-3 è chiusa solo per le parole in lista, non per «ogni frase sul denaro».**
- Sonda `/tmp/claude-0/s/783638956785/scratchpad/sonda925.py`: passano INTERE, senza «[…]»:
  - «Il denaro di Rossi non è arrivato.»: il nome stesso della categoria non è coperto.
  - «Il deposito di Rossi non è arrivato.» e «Rossi ha depositato 500 sul broker.».
  - «Il saldo di Rossi è negativo.».
  - «dati bancari» e «coordinate bancarie»: `banc(?:a|he|ari[oa])\b` dimentica i plurali bancari e bancarie.
  - bancomat, conto (da solo), debito, credito, importo, prezzo, costo, commissione, rebate, «performance fee», guadagno, perdita, investimento, stipendio, insoluto, sottopagato.
  - USD e USDT, «gift card» e «credit card», i simboli ₹ ₽ ¢.
  - «conto  corrente» con due spazi: la regex vuole uno spazio solo e gli spazi doppi si uniscono solo dopo il controllo.
- Perché è MEDIA: nel dominio dell'operatore (broker, rebate, CPA, decisione 24 del CRM) «deposito» è la parola di denaro più probabile. Con il pin fidato (`gas.py:4519`) lo scenario della V-3 si riproduce cambiando una sola parola.
- Correzione consigliata, economica:
  - aggiungere le radici `denar`, `deposit`, `sald[oi]\b`, `bancar`, `bancomat`, `debit`, `credit`, `import[oi]\b`, `prezz`, `cost[oai]\b`, `commission`, `rebate`, `fee\b`, `usdt?\b`, `card\b`, `stipend`, `guadagn`, `investi`, `insolut`;
  - scrivere `conto\s+corrente`;
  - riconoscere i simboli di valuta con `unicodedata.category(c) == "Sc"` invece della classe fissa;
  - riscrivere «OGNI frase» (`modules/notte/notte.py:96`, `reports/setup_notte.md:82`) come «ogni frase con una parola della lista», e dichiarare il resto tra i rischi residui.
- Nello stato, «V-3 CHIUSA» va letto come «chiusa in parte» finché queste radici non ci sono.

**R-925R7-2 (BASSA): i mutanti sopravvivono.**
- Su 38 mutanti «senza <radice>» o «senza (?i)», 28 restano vivi (script `/tmp/claude-0/s/783638956785/scratchpad/mutanti925.py`).
- È la recidiva della lezione #922/#923: in `tests/test_unit_notte.py:3660-3663` diversi casi hanno due parole-spia, quindi togliere una sola radice non fa fallire nessun test:
  - «Soldi incassati» (sold + incass);
  - «Il wallet crypto» (wallet + crypt);
  - «Nessun bonifico» (anche `bonific` di `_RIASS_RICHIESTA`);
  - «Il PayPal» (`pay` di RICHIESTA);
  - «La banca ha confermato» (`conferm` di RICHIESTA).
- Senza nessun caso: iban, dollar, btc, satispay, revolut, postepay, money, cash, prestit, rat[ae], addebit, accredit, fattur, prelev, versament, contant, portafogl.
- Correzione: una frase per radice, con quella sola parola-spia.

**COSMETICA**: `reports/setup_notte.md:73` supera i 100 caratteri.

### Falsi positivi utili persi (accettabili per la scelta di M1, il «[…]» resta visibile)

Vengono tolte frasi innocue come:
- «Ho aggiornato la pagina…», «tre pagine»: è il caso più frequente, viene da `\bpag`. Volendo, si salvano con `pag(?!in[ae]\b)`.
- «banca dati».
- «open rate» (marketing, viene da `rat[ae]`).
- «le carte del progetto», «carta d'identità».
- «criptato», «portafoglio clienti», «ricaricato».
- cognomi come Paganini o Pagani.

Nessuno è pericoloso.

### Rischi esplicitamente esclusi (non verificati)

- **Messaggio vero su Telegram**: come il client mostra «[…]» e un riassunto pieno di omissioni non l'ho provato. Serve un bot e una chat veri, non riproducibili qui.
- **Testi reali di Claude Opus**: le sonde sono frasi scritte da me. Non ho stimato quanto spesso un riassunto vero cada nei falsi positivi o negativi.
- **Sosia latini e segni invisibili sulle parole di denaro** (es. «pɑgamento» con U+0251): non li ho ritestati, sono la riserva R-923R7-1 già aperta.
- **Commento della verifica esterna #444**: non l'ho riletto su GitHub. Per V-3 e V-7 mi sono fidato del testo nello stato e del messaggio del chiamante.
- **Handoff, ultimo_report e diff_sessione** (R-924MR7-2): non sono in questo diff, quindi restano da rifare a fine task.

### Memoria

- Riga contatore #925-R7 e una lezione nuova aggiunte in `/home/user/Gas/.claude/agents/memoria_revisore.md`.
- La lezione: un filtro «per argomento» va sondato coi sinonimi del dominio dell'operatore e col nome stesso della categoria.
- Memoria committata da sola con `scripts/commit_memoria_revisore.sh` (4f1b8e42). L'indice staged sotto review non è cambiato (4 file, +44/−14).

### Delta poi committato in `76c0cce4` — review #926-R7 (primo giro, BOCCIATO)

## VERDETTO: BOCCIATO

Review #926-R7. Ramo `claude/r7-r9-resoconto-arresto`, PR #444. Ho revisionato il diff staged sopra d1b162f8: 4 file, +76/−24, sha256 del diff 58375cd1.

Letture obbligatorie fatte: CLAUDE.md, cioè la sez. 5 (nessuno slicing della cronologia né output simulato nel diff) e le sez. 8-9; `reports/stato_progetto.md` (righe 1-30, con la riga della #444); la coda di `.claude/agents/memoria_revisore.md`, in particolare le lezioni #922, #923 e #925 sui filtri a stadi in OR e sui sinonimi del dominio.

**Elementi del diff esaminati**

1. `modules/notte/notte.py:400` — `_RIASS_DENARO` allargata: denar, deposit, sald[oi], bancar, bancomat, debit, credit, import[oi], prezz, cost[oai], commission, rebate, fee, usdt, card, stipend, guadagn, investi, insolut, sottopag, perdit, `conto\s+corrente`, `pag(?!in[ae]\b)`.
   - Rischio esaminato: copertura delle parole elencate in R-925R7-1 e radici del vecchio elenco perse.
   - Prova: tutte le radici vecchie sono ancora presenti oppure allargate, salvo `pag`, ristretta di proposito per «pagina/pagine».
   - Prova: ho rifatto i mutanti «senza una radice» su tutte le 58 radici, più il mutante «senza Sc». Script in /tmp/claude-0/s/783638956785/scratchpad/r926/sonde/mut.py, eseguito sulla copia dell'indice: 0 vivi. La dichiarazione del chiamante è vera.
   - Esito: **ok**.

2. `modules/notte/notte.py:411` — `_parla_di_denaro`: la lista, oppure un carattere di categoria Unicode Sc.
   - Rischio esaminato: un simbolo di valuta perso rispetto alla vecchia classe `[€$£¥₿]`.
   - Prova: con unidata 15.1.0 tutti questi simboli sono Sc: € $ £ ¥ ₿ ₹ ₽ ¢ ¤. Il controllo è O(n) e non può sollevare eccezioni. È chiamato in OR alla riga `modules/notte/notte.py:454`, quindi può solo togliere frasi.
   - Esito: **ok**.

3. `modules/notte/notte.py:403` e `modules/notte/notte.py:388` — `versa` e `pay` tolti da `_RIASS_RICHIESTA`, dove erano prefissi nudi. Nella lista del denaro sono rientrati come `vers(?:a|are|ate|i)\b` e `pay\b` (riga `modules/notte/notte.py:404`).
   - Rischio esaminato: è proprio il buco che mi hai chiesto di cercare.
   - Prova: sonda a confronto HEAD d1b162f8 contro staged, script in /tmp/claude-0/s/783638956785/scratchpad/r926/sonde/sonda.py, risultati in head.txt e staged.txt nella stessa cartella. Queste frasi su HEAD erano tolte e ora passano intere:
     - «Il cliente ha versato 500 sul broker.»
     - «Rossi ha versato ieri.»
     - «Rossi ha versato i fondi.»
     - «I clienti versano ogni mese.»
     - «Versalo oggi.»
     - «Versagli la quota.»
     - «The payment is late.»
     - «Payment received from Rossi.»
   - Passano anche:
     - «Il payout di Rossi è arrivato.»
     - Payoneer, Paysafecard
     - «The payee is Rossi.»
   - Restano tolte, come chiedevi:
     - «Paga il bonifico domani.»
     - «Versa i soldi sul broker.»
     - «pay now.», «Pay now.»
     - «Ricarica la carta.», «Ricaricalo oggi.»
     - «Bonificagli la quota.», «Rossi ha bonificato.»
   - `bonific` e `ricaric` erano già prefissi uguali nelle due liste, quindi nessuna perdita. Le perdite vengono solo da `versa` e `pay`.
   - Esito: **blocco**, vedi R-926R7-1.

4. `tests/test_unit_notte.py:3694` — l'assert `_RIASS_RICHIESTA.search(frase) is None` su ogni frase di `_FRASI_DENARO` (definita a `tests/test_unit_notte.py:3661`).
   - Rischio esaminato: è l'assert che ha imposto lo spostamento.
   - Prova: rende davvero lo stadio del denaro l'unico a prendere ogni frase, ed è giusto per i mutanti. Però nessun test fissa ciò che `_RIASS_RICHIESTA` copriva prima: «ha versato», «payment», «payout». Per questo la regressione resta verde: 360 passed.
   - Esito: **riserva**, legata al blocco.

5. `tests/test_unit_notte.py:3702` — falsi positivi esclusi: «pagina», «pagine», «Europa», «script».
   - Prova: uccidono i mutanti «senza lookahead su pag» ed «eur prefisso».
   - Esito: **ok**.

6. Documentazione: `modules/notte/notte.py:96`, `reports/setup_notte.md:82` e `reports/setup_notte.md:85` ora dicono «una parola della lista o un simbolo di valuta» e dichiarano che «un sinonimo fuori lista passa».
   - Prova: per la lista attuale la frase è vera.
   - Però la riga della #444 in `reports/stato_progetto.md:9` presenta lo spostamento come una chiusura, mentre restringe la copertura.
   - Esito: **riserva**, da correggere insieme al blocco.

Test rieseguiti su una copia dell'indice staged: `tests/test_unit_notte.py` 360 passed; `tests/test_unit_kernel.py` 1225 PASS, 0 FAIL.

**Motivi bloccanti**

- **R-926R7-1 MEDIA, bloccante.** Il delta dichiara di chiudere R-925R7-1, ma lo spostamento indebolisce il filtro rispetto a HEAD.
  - Il caso peggiore è il participio «ha versato»: è la forma più comune nel dominio dell'operatore («il cliente ha versato 500 sul broker») e oggi passa intera su Telegram.
  - Passano anche «payment» e «payout», quest'ultima parola del mondo broker.
  - La correzione è di una riga: nella lista del denaro tornare ai prefissi nudi `versa` e `pay`. Copre versato, versano, versalo, payment, payout, payee; i falsi positivi, «versatile» e «versante», c'erano già prima.
  - In `_FRASI_DENARO` vanno aggiunte almeno «Rossi ha versato ieri.», «The payment is late.» e «Il payout di Rossi è arrivato.», così il mutante «`pay\b` al posto di `pay`» muore.

**Riserve non bloccanti per il prossimo giro**

- **R-926R7-2 BASSA.** «conto» da solo era citato in R-925R7-1: non è stato aggiunto, e il motivo (falsi positivi con «tenere conto», «rendersi conto», «per conto di») non è scritto da nessuna parte.
  - Nel dominio passano ancora: fondi, saldato, cashback (quasi sinonimo di rebate), profitto, withdrawal, bank, USDC, fees, cards, spese, CHF, GBP, sterline, «paid», «costerà».
  - La dichiarazione «un sinonimo fuori lista passa» li copre. Valuta almeno cashback, fondi, withdraw, profitt e usdc.
- **COSMETICHE**
  - `usd[t]?` equivale a `usdt?`.
  - La riga `modules/notte/notte.py:109` è lunga 126 caratteri (la riga lunga della #923, spostata).
  - Falsi positivi nuovi, accettabili perché lasciano il segno «[…]»: «debitamente», «investigato», «Costa», «depositato il file», «perdite di tempo».

**Rischi esplicitamente esclusi**

- Non ho provato l'invio vero su Telegram: richiede il bot e le chiavi, non disponibili in dev.
- Non ho rifatto le sonde di prestazioni delle riserve #923 (R-923R7-4, tetto prima di NFKC): il delta aggiunge solo alternative letterali senza quantificatori annidati e un controllo O(n) carattere per carattere, quindi non crea nuovi rischi di regex quadratiche.
- Non ho rifatto gli altri test (gate, sottofondo, manutenzione): il delta tocca solo `modules/notte/notte.py`, e `gas.py` non importa `modules.notte`.

**Memoria**

Riga contatore `#926-R7 — 2026-12-10 — BOCCIATO — …` più una lezione nuova («spostare una radice tra due regex va fatto a parità di copertura: un prefisso nudo che diventa forma chiusa perde participi e derivati»), aggiunte in coda a /home/user/Gas/.claude/agents/memoria_revisore.md. Committate con `scripts/commit_memoria_revisore.sh` (commit e3c23d52, solo quel file). L'indice staged sotto review è intatto: 4 file, +76/−24.

### Delta poi committato in `76c0cce4` — review #927-R7 (secondo giro, BOCCIATO)

## VERDETTO: BOCCIATO

Review #927-R7: secondo giro del delta bocciato come #926-R7. Diff staged sul ramo claude/r7-r9-resoconto-arresto (PR #444), sopra d1b162f8 (HEAD e3c23d52 quando ho iniziato). 4 file, +81/−24, sha256 del diff `bb5432342e8f3448e2463577c7c88839f69f279d41b46d9c2048cb58a2a4a0c8`. L'hash è lo stesso prima e dopo il commit della memoria e l'albero di lavoro coincide con l'indice. Ho fatto le letture obbligatorie: CLAUDE.md (sez. 1, 5, 8, 9, 10), le righe di reports/stato_progetto.md sulla #444 e la coda di memoria_revisore.md (lezioni #925 e #926).

### Elementi del diff esaminati

- `modules/notte/notte.py:407`: `prelev` di HEAD è stato riscritto come `prelie?v`. Il rischio era che la nuova forma perdesse parole che HEAD toglieva. È successo, quindi è un **blocco**. La regex vuol dire «preli», poi «e» facoltativa, poi «v». Prende «prelievo» ma non più «prelevare», «prelevato», «preleva», «prelevamento». L'ho provato con `filtra_riassunto` vero, caricando le due versioni del modulo:
  - HEAD: `Trovati 3 lead. […] Fine.`
  - staged: `Trovati 3 lead. Rossi ha prelevato tutto dal broker. Fine.`
  - Anche «Preleva tutto dal broker.» e «Il cliente ha prelevato ieri.» prima venivano tolte e ora passano.
  - Il mutante «prelie?v → preliev» sopravvive: nessun test lo nota.
- `modules/notte/notte.py:406`, `modules/notte/notte.py:407`, `modules/notte/notte.py:408`: `versa`, `pay` e `cash` tornano prefissi nudi. Rischio: la copertura si restringe di nuovo come nel #926. **Ok.** Ho confrontato HEAD e staged su 150 forme flesse: versato, versano, Versalo, Versagli, payment, payout, payee, Payoneer, Paysafecard e PayPal sono tolte; cashback, cashout e cashflow sono nuove. R-926R7-1 è chiusa per le forme che citava.
- `modules/notte/notte.py:389`: `bonific`, `versa`, `ricaric` e `pay` sono tolti da `_RIASS_RICHIESTA`. Rischio: perdere copertura nell'unione dei due stadi. **Ok.** Tutti e quattro sono prefissi nudi in `_RIASS_DENARO`, ed entrambi gli stadi portano a TOLTO. Gli unici restringimenti dell'unione sono:
  - prelev… (il blocco sopra);
  - pagina/pagine, voluto (era un falso positivo accettato al #925, ora coperto da `tests/test_unit_notte.py:3704`).
- `modules/notte/notte.py:402`: il motivo per cui «conto» da solo è escluso è scritto nel commento. **Ok.** «Ho tenuto conto di tutto.» e «Per conto di Rossi.» passano; «conto  corrente» con due spazi ora viene preso. R-926R7-2 è chiusa per fondi, withdraw, profitt, USDC e cashback.
- `modules/notte/notte.py:414`: `_parla_di_denaro` usa la categoria Unicode Sc. Rischi: eccezioni e lentezza. **Ok.**
  - `unicodedata.category` non solleva errori, e la chiamata sta dentro il try di `filtra_riassunto` a `modules/notte/notte.py:457`: un errore dà «», mai un crash.
  - €, $, £, ¥ e ₿ non regrediscono; ₹, ₽, ¢, ＄, ₩, ₪, ₺ e ₫ sono nuovi.
  - Tempi su testi avversi di 4000 caratteri: al massimo 0,13 s (ripetizioni di «a.», uguale a HEAD); «conto» seguito da molti spazi 0,024 s. Il tempo cresce in modo lineare.
- `tests/test_unit_notte.py:3692`: una frase per radice, e il test controlla che solo lo stadio del denaro la prenda (applica la lezione #922/#923). **Ok** per i mutanti di rimozione. Li ho rifatti io: 59 radici e 69 frasi, nessun mutante «senza radice» sopravvive, e muore anche «senza Sc». Restano vivi tre mutanti di forma:
  - «prelie?v → preliev» (il blocco);
  - «pag(?!in[ae]\b) → pag(?:amento)», perché nessuna frase contiene «pagato», che `_RIASS_RICHIESTA` non prende;
  - «bancar → bancari\b».
- `reports/setup_notte.md:85` e `modules/notte/notte.py:108` dichiarano «Un sinonimo fuori lista passa». **Riserva**: lo stesso testo (`modules/notte/notte.py:108`) dice che la lista copre «il dominio dell'operatore, broker e CRM», e «prelevato» dal broker è proprio di quel dominio.

### Finding

- **R-927R7-1, MEDIA, bloccante** (stessa classe di R-926R7-1: riscrivere una radice restringe la copertura rispetto a HEAD): `modules/notte/notte.py:407`.
  - Correzione: `prel(?:i?e)v`, che prende sia «prelev» sia «preliev».
  - Aggiungere a `_FRASI_DENARO` la frase «Rossi ha prelevato ieri.»: così il mutante muore.
  - Ricontrollare la riga di `reports/stato_progetto.md:9`, che oggi dice «R-926R7-1 chiusa».
  - Il resto del delta è a posto: dopo la correzione mi aspetto un'approvazione.
- **R-927R7-2, BASSA**: alcune forme di radici già in lista passano. Non è una regressione: passano anche a HEAD.
  - paid, fees, cards, profit/profits, bank/banks/banking, saldato/saldare, versiamo/verserà/verserò.
  - Sono plurali, coniugazioni o traduzioni inglesi di radici presenti, non «sinonimi fuori lista».
  - Ipotesi di correzione: `fees?\b`, `cards?\b`, `profit`, `paid\b`, `bank`, `sald(?:[oi]\b|at|ar)`. Manca una frase di test con «pagato» e una con «bancario».
- **COSMETICHE**:
  - `tests/test_unit_notte.py:3684` (101 caratteri) e `tests/test_unit_notte.py:3686` (102 caratteri) smentiscono «nessuna riga aggiunta oltre i 100 caratteri».
  - `modules/notte/notte.py:638` è di 100 caratteri (101 byte), quindi non è lunga.

### Controlli fatti

- Test: tests/test_unit_notte.py 368 passed; tests/test_unit_kernel.py 1225 PASS 0 FAIL. Li ho lanciati sull'albero di lavoro, che coincide con l'indice.
- Wall of Shame: nessuno slicing della cronologia (il `[:RIASSUNTO_INGRESSO_MAX]` è su testo ed era già presente), nessuna simulazione di output dei tool. Non tocca provider, il tetto delle 10 iterazioni o `_get_window`.

### Rischio escluso

Non ho verificato come Telegram mostra il messaggio filtrato, perché in questo ambiente non c'è il bot vero. Restano aperte anche R-923R7-1/4 (sosia latini, NFKC prima del tetto): non sono toccate da questo delta e non le ho risondate. Non ho cercato sinonimi del denaro oltre le circa 150 forme della sonda: la lista resta un limite dichiarato.

### Memoria

Ho aggiunto la riga `#927-R7 — 2026-12-10 — BOCCIATO — …` e una lezione: la regola del #926 vale anche per una radice riscritta sul posto, e il confronto HEAD/staged va fatto su tutte le radici cambiate già al primo giro (al #926 avevo mancato `prelie?v`). Committata con `scripts/commit_memoria_revisore.sh` (5224a91c, solo quel file); l'indice staged è intatto, con lo stesso hash.

File utili:
- /home/user/Gas/modules/notte/notte.py
- /home/user/Gas/tests/test_unit_notte.py
- /home/user/Gas/.claude/agents/memoria_revisore.md
- /tmp/claude-0/s/783638956785/scratchpad/r927/sonda.py (confronto HEAD/staged)
- /tmp/claude-0/s/783638956785/scratchpad/r927/mutanti.py (mutanti)
- /tmp/claude-0/s/783638956785/scratchpad/r927/reg.py (riproduzione del blocco)

### Commit `76c0cce4` — review #928-R7 (terzo giro, verdetto valido)

## VERDETTO: APPROVATO CON RISERVE

Review #928-R7, terzo giro del delta su R-925R7-1/2. Ramo `claude/r7-r9-resoconto-arresto`, PR #444. Diff staged sopra d1b162f8 (HEAD 5224a91c): 4 file, +87/−24, sha256 del diff 335963d3. Il diff è ancora lo stesso anche dopo il commit della mia memoria.

Letture obbligatorie fatte: CLAUDE.md (sez. 1, 4, 5, 8, 9, 10), reports/stato_progetto.md (righe 1-14) e la coda di .claude/agents/memoria_revisore.md (lezioni #925-#927, in particolare «confronto HEAD/staged su TUTTE le radici cambiate»).

**Elementi del diff esaminati**

- `modules/notte/notte.py:407` — `prelev` di HEAD diventa `prel(?:i?e)v`. Rischio: un altro restringimento come al #927. Sonda con il vero `filtra_riassunto`: «Rossi ha prelevato tutto dal broker.», «prelevare», «preleva», «prelevamento» e «prelievo» vengono tutte tolte. I due mutanti di forma («prelev» e «preliev») sono uccisi. **ok, R-927R7-1 chiusa.**
- `modules/notte/notte.py:404` — `_RIASS_DENARO` con 63 alternative. Rischio: una perdita di copertura rispetto a HEAD (lezione #926/#927). Sonda HEAD contro staged su due copie separate (git archive e checkout-index), con il vero `filtra_riassunto`: 24970 frasi (65 radici × 70 suffissi × minuscolo/Maiuscolo/MAIUSCOLO, a inizio frase e dopo «Rossi», più simboli e marchi). HEAD toglie 11310 frasi, lo staged 18646. L'unico restringimento è «pagina/pagine» (12 frasi), voluto e già accettato al #925. bonific, versa, ricaric e pay sono passati da `_RIASS_RICHIESTA` alla lista del denaro come prefissi nudi, a parità di copertura. Le due regex hanno un solo punto d'uso: `modules/notte/notte.py:457`. **ok.**
- `modules/notte/notte.py:414` — `_parla_di_denaro`: lista oppure carattere di categoria Unicode Sc. Rischio: perdere i simboli che HEAD prendeva (€ $ £ ¥ ₿), un'eccezione, tempi più lunghi. €, $, £, ¥, ₿, ₹, ₽, ¢ e ＄ vengono tolti. Il mutante «senza Sc» è ucciso da «Rossi ha 30 € sul broker.». Viene chiamata dentro il try di `filtra_riassunto` (`modules/notte/notte.py:457`), quindi non può far crashare il giro. Tempi nel caso peggiore uguali a HEAD (0,04 s; «㏂»×4000 ≈ 2,1 s, che è la R-923R7-4 già aperta). **ok.**
- `tests/test_unit_notte.py:3702` — ogni frase di `_FRASI_DENARO` deve essere presa solo dallo stadio del denaro (niente parole-spia, solo lettere latine), come chiede la lezione #922. Rifatti in modo indipendente i 63 mutanti «senza radice»: tutti uccisi. **ok.**
- `tests/test_unit_notte.py:3690` — c'è la frase «Rossi ha prelevato ieri.». Ci sono anche le frasi chieste in R-927R7-2: pagato, bancario, paid, fees, cards, profit, bank, saldato, Verserò, Versiamo. Ho verificato che vengono tolte anche le forme vicine: profits, banks, saldare, verserà. **ok, R-927R7-2 chiusa.** Nessuna riga aggiunta supera 100 caratteri, quindi le cosmetiche #927 sono chiuse.
- `modules/notte/notte.py:410` — `investi` e `cost[oai]\b`; `modules/notte/notte.py:409` — `sald(?:[oi]\b|at|ar)`. Rischio: forme flesse di parole della lista che passano intere. **riserva R-928R7-1.**
- `reports/stato_progetto.md:9` — l'affermazione «nessun mutante vivo, né di rimozione né di forma». **riserva R-928R7-2.**
- `reports/setup_notte.md:85` — «Un sinonimo fuori lista passa.» È corretta, ma non copre le forme flesse di parole della lista (vedi R-928R7-1). **ok, con riserva collegata.**

Test, sulla copia dell'indice con il venv dello scratchpad: tests/test_unit_notte.py 379 passed; tests/test_unit_kernel.py 1225 PASS, 0 FAIL (round-trip agentico). Nessun antipattern del Wall of Shame: niente slicing della history, niente output di tool simulato, nessun guardrail toccato.

**Riserve**

- **R-928R7-1 BASSA** — Forme flesse di radici della lista passano intere. Prova con il vero `filtra_riassunto`:
  - «Rossi investe nel broker.», «Rossi investo.», «The investment is new.»: `investi` vuole la «i». Allo stesso tempo prende «Ho investigato i log.». Proposta: `invest(?!ig)`.
  - «Il servizio è costato molto.», «costerà», «The cost is high.»: `cost[oai]\b` è una forma chiusa.
  - «Rossi salda domani.», «salderà».
  - «Rossi versò ieri.».

  Non sono regressioni: passavano anche a HEAD. Però `reports/setup_notte.md` elenca «saldo, prezzo…» e dichiara solo che passa un sinonimo fuori lista, non una forma flessa di una parola che è in lista. È la stessa classe di R-927R7-2.
- **R-928R7-2 BASSA** — `reports/stato_progetto.md:9` dice «nessun mutante vivo, né di rimozione né di forma». Vale per i 63 mutanti di rimozione e per le forme scelte dal chiamante, non in generale. Ho generato i mutanti in automatico (chiusura con \b di ogni prefisso, tolta un'opzione da ogni [..] e (?:..), s?/i?/[ct]? fissati): 81 mutanti, 23 vivi.
  - Circa 14 sono restringimenti veri: `bank\b` (banks e banking, chiesti in R-927R7-2), `rebate\b` (rebates, parola del dominio), sald senza «ar» (saldare, chiesto in R-927R7-2), sald senza «i» (saldi), `cost[oi]` (perde costa), `cost[oa]` (perde costi), `banca\b` (banche), `mutuo\b` (mutui), `rata\b` (rate), `importo\b` (importi), `soldi\b` (soldo), `bitcoin\b`, `wallet\b`, `money\b`.
  - Gli altri sono equivalenti nei fatti: `versiamo\b`, `conto\s+corrente\b`, `satispay\b`/`revolut\b`/`postepay\b`/`bancomat\b`, `euro?\b`.
  - Correzione: aggiungere le frasi (banks, rebates, saldare, saldi, costa, costi, banche, mutui, rate, importi) oppure riscrivere la frase dello stato limitandola a ciò che è stato provato.

**Cosmetiche**

- Nuovi falsi positivi, dalla parte sicura (diventano «[…]»): «Ho investigato i log.», «La perdita di dati è chiusa.», saldatura, costa (la riva), fondi (verbo fondere).
- «pagò» viene tolta ma nessun test la prova.
- Docstring di `modules/notte/notte.py:98`: va a capo dopo «niente» con una riga corta.

**Rischio escluso**

- Non ho verificato come Telegram mostra il messaggio del mattino, né un invio reale: non si riproduce in sviluppo senza bot e token.
- Il corpus di 24970 frasi viene da radici e suffissi generati, non da un dizionario completo. Quindi i sinonimi fuori lista (CPA, margine, balance, invoice: passano, ed è dichiarato) non li ho sondati in modo sistematico.
- Non ho rifatto il controllo sulla CI del nuovo head: il commit non esiste ancora.

**Memoria**

Riga contatore #928-R7 e una lezione aggiunte in /home/user/Gas/.claude/agents/memoria_revisore.md, committate con `scripts/commit_memoria_revisore.sh` (commit 50556592). L'indice del diff sotto review non è stato toccato: sha256 ancora 335963d3.

Sonde riproducibili in /tmp/claude-0/s/783638956785/scratchpad/r928/probe/ (run.py per HEAD contro staged, mut.py per i mutanti, forme.py per le forme flesse, tempi.py per i tempi).

### Merge `6f1c5cf2` (main 94f01b80) e `3605c3f1` (main 7c5b2700, #439)

Solo `reports/` e `.claude/agents/memoria_revisore.md` (fuori dal perimetro): nessuna review richiesta, conflitti risolti con la regola 3.


## Allegato — testo originale del verdetto #924-MERGE-R7 (sostituito dal riemesso nel §4)

```text
## VERDETTO: APPROVATO CON RISERVE

Review #924-MERGE-R7. Ho controllato il merge staged di origin/main c81f30f2 (#435 firma, che contiene #437, #438 e #441) nel ramo `claude/r7-r9-resoconto-arresto` (PR #444, HEAD cbda7728, base 078a32af). Rispetto a HEAD lo staged tocca 29 file (+2884/−206). L'hash ufficiale del diff staged (`bash scripts/hash_diff_staged.sh`), preso prima e dopo la mia riga di memoria, è `ee2a378b0614017f979145c34901bb3e665aebb66b94dc64cf12021b269d7041`.

Letture obbligatorie fatte: CLAUDE.md (§1, 5, 8, 10), reports/stato_progetto.md letto a pezzi, memoria del revisore (lezioni sui merge: 2026-10-12, 2026-12-02, 2026-12-04).

### Risoluzione del merge (confronto file per file sui tre lati)
- Ognuno dei 26 file toccati solo da main è identico a MERGE_HEAD (gas.py, modules/gate/gate.py, tutto modules/sviluppo/, crm, bot.py e i test).
- I file toccati solo dal ramo sono identici a HEAD: `modules/notte/notte.py` e `tests/test_unit_notte.py`. Fa eccezione `reports/setup_notte.md`, che ha in più la frase V-3 dichiarata.
- `reports/handoff.md`, `reports/ultimo_report.md` e `reports/diff_sessione.md` sono identici a HEAD, come vuole la regola 3.
- `.claude/agents/memoria_revisore.md` è l'unione esatta dei due lati. Ho confrontato le righe come multiinsiemi (base + ramo + main): nessuna riga in più, nessuna in meno, e ogni lato conserva il suo ordine.
- `reports/stato_progetto.md` è uguale a main più le 2 righe del ramo. L'unica riga diversa dall'atteso è quella della fetta, aggiornata con la verifica esterna #444. Ho controllato via API il link al commento 7467008275: è sull'head cbda7728.
- Nessun marcatore di conflitto, `git diff --check` pulito, nessun carattere invisibile (Cf/Cc) nelle righe aggiunte.

### Elementi del diff esaminati
- `modules/notte/notte.py:782` — `_consumo_forte` importa `_env_flag`, `_leggi_uso_claude_cli` e `_tetto_claude_cli_usd` da gas.py. Rischio: che main li abbia rinominati o ne abbia cambiato la firma. Main tocca gas.py solo in due punti: `gas.py:2530` (tre prefissi negati della cassetta) e `gas.py:7544` (il comando `firma-chiavi`). I tre nomi esistono invariati a `gas.py:931`, `gas.py:1445` e `gas.py:1475`. Sonda sull'albero unito con `GAS_CLAUDE_CLI=1`: `{'forte_usato': 0.0, 'forte_tetto': 4.6}`; senza il flag: `{}`. Esito: ok.
- `modules/notte/notte.py:356` — `_compito_contaminato` usa il segno del kernel `gas.py:2546`, che legge `UNTRUSTED_INPUT_TOOLS` (`modules/gate/gate.py:108`). Rischio: che main abbia cambiato il taint o aggiunto strumenti che il segno non vede. Main non tocca né `modules/gate/gate.py:108` né il corpo di `gas.py:2546`, e non aggiunge strumenti al kernel. Sonda col segno vero di GasKernel: `read_file` dà True, `data_ora` dà False. Anche `tests/test_unit_notte.py:3415` usa il segno vero. Esito: ok.
- `modules/gate/gate.py:570` (contesto, di main) — `_ombreggia_o_firma` mette al livello MAI `modules/sviluppo/` e i file di codice in radice con nome della libreria standard. Rischio: che i compiti di notte si vedano negare delle scritture. Notte non chiama `livello_scrittura`, il catalogo d'esempio non scrive file e la suite del gate passa (850). Esito: ok.
- `modules/notte/notte.py:939` — notte importa da `modules.telegram.bot` `TELEGRAM_MAX_CHARS`, `invia_notifica`, `lunghezza_telegram` e `tronca_visibile`. Main cambia bot.py solo nella riga del merge a voce (`modules/telegram/bot.py:1120`). La catena bot → cassetta → firma → cryptography viene caricata solo quando serve: notte non dipende da cryptography. Esito: ok.
- `reports/setup_notte.md:82` — la V-3 della verifica esterna #444 è dichiarata. L'ho provata con `filtra_riassunto`: «Il pagamento di Rossi non è arrivato. Tutto il resto è in ordine.» passa intera, senza «[…]». La frase dichiarata è vera e copre quello che il verificatore chiedeva. Esito: ok.

### Test sull'albero unito (copia dell'indice, venv del scratchpad, cryptography 51.0.1 già presente)
- tests/test_unit_notte.py, test_unit_gate.py, test_unit_sottofondo.py e test_unit_manutenzione.py: **1411 passed** (295 + 850 + 215 + 51). Notte 295, come alla #923; il gate ha i 2 test nuovi di main.
- `python tests/test_unit_kernel.py`: **1225 PASS, 0 FAIL**. Main modifica T100 ma non aggiunge test, quindi il conteggio non cambia.
- In più ho lanciato cassetta, esecutore e crm: 559 passed + 2 test che hanno bisogno di `git` (falliti nella copia senza .git, passati nel repo vero), cioè 561 in totale.

### Riserve
- **R-924MR7-1 BASSA — regola 3 incompleta.** È lo stesso schema di R-922MV-1 e delle lezioni del 2026-12-02 e del 2026-12-04. Il merge butta l'handoff di main (#435), ma in stato_progetto.md mancano:
  - (a) La #435 risulta ancora aperta: è MERGIATA il 6-12 (c81f30f2, head b1d9e7cb), ma `reports/stato_progetto.md:39` dice ancora «ramo `claude/mani-voce-firma`».
  - (b) Il verdetto finale del bot su b1d9e7cb (review 6213798255, APPROVATO CON RISERVE, neutral). La sua V-1 BASSA è vera: la regex a `modules/sviluppo/esiti.py:62` accetta qualunque parola di 4-40 caratteri dopo il numero. L'ho riprodotto sull'albero unito: «no 10 euro» dà ('NO', 10), «no 3 volte» dà ('NO', 3), «mergia 3 grazie» dà ('MERGIA', 3).
  - (c) La verifica esterna #435 su cacec244 (commento 7466535404). Contiene una V-2 BASSA: `modules/__init__.py` è al livello 2 del cancello e la regola G4 non lo copre. Oggi sta solo nel §6 dell'handoff scartato.
  - (d) La V-2 bassa del bot #435 su c2e0b592 («il test della chiave fuori portata non copre ogni strumento»), che nel §7 di main risulta «aperta».

  Correzione: una riga «Verdetti finali sulla #435» nello stato, col commit di fine-task.
- **R-924MR7-2 BASSA — report di sessione da rifare dopo il merge.** handoff, ultimo_report e diff_sessione sono ancora quelli di cbda7728. Dopo il commit la base della sessione diventa c81f30f2: rispetto a main restano 8 file, +1128/−1013. Da aggiornare: §2 (diff --stat sulla base nuova), §4 (con questo verdetto), §6 (CI del nuovo head) e §1 (il merge). È anche la correzione chiesta dalla V-1 della verifica esterna #444.
- **COSMETICHE:**
  - La modifica di `reports/setup_notte.md` finisce dentro il commit di merge invece di un commit a parte: va citata nel messaggio del commit.
  - `reports/stato_progetto.md:429` (riga preesistente del ramo, non del merge) elenca ancora «bot #408 V-3 2° giro» come dichiarato in docstring, mentre la #444 lo chiude.

### Cosa NON ho verificato
- La correttezza del codice della #435 (firma, cassetta, esecutore, cancello G4). È già passato da revisore e verifiche (#911–#938-MV, cinque revisioni di sicurezza). Io ho verificato solo che i file siano identici a main e che i test passino sull'albero unito.
- La CI del commit di merge: non è ancora pushato.
- Il comportamento reale su Mac/VPS (Telegram, `claude -p`, chiave Ed25519): non riproducibile qui.
- Le riserve del §7 di main le ho controllate per ID e per presenza nello stato, non rilette nel merito una per una. R-911MV-1/2, R-912MV-1 e R-920MV-2 risultano chiuse nell'handoff di main.

### Memoria
Ho scritto la riga `#924-MERGE-R7` in coda a `/home/user/Gas/.claude/agents/memoria_revisore.md`, senza lezioni nuove: è una recidiva di lezioni già in memoria. `bash scripts/commit_memoria_revisore.sh` è uscito con 0 ma non ha committato. Con il merge in corso `git commit -o` non è permesso: in gas_debug.log c'è il WARN «cannot do a partial commit during a merge». L'indice è intatto e l'hash staged resta `ee2a378b…`.

La riga è solo nel working tree (stato `MM`). Se la metti in staging prima di `bash scripts/segna_review_ok.sh`, l'hash del diff cambia. Altrimenti committala dopo il merge.
```

## Allegato B — testo originale del verdetto #943-MERGE-444 (sostituito dal riemesso nel §4: citava solo file identici a main, fuori dal diff di sessione)

## VERDETTO: APPROVATO CON RISERVE

Review #943-MERGE-444: merge staged di origin/main 564788b8 (porta le PR #450 e #440) nel ramo `claude/r7-r9-resoconto-arresto` (HEAD 229d5aa1, base comune 7c5b2700). 7 file, +222/−20, sha256 del diff staged a5d3000f. Letture obbligatorie fatte: CLAUDE.md §5, stato_progetto, memoria.

**Cosa ho verificato**
- `gas.py:4040` — `_fonte_esito_firma` portato da main (#440). Rischio esaminato: che il merge cambi il motore rispetto a main, o che il codice della notte del ramo dipenda da questi metodi. Verifiche:
  - `git diff --cached origin/main -- gas.py .github tests/test_unit_kernel.py` è vuoto;
  - `modules/notte/notte.py` non chiama i metodi della firma cambiati da main (gas.py:4040-4310).
  - Esito: ok.
- `.github/workflows/ci.yml:36` — `runs-on: ubuntu-24.04`, uguale a main (#450). Rischio esaminato: la perdita del check «unit-suite». La chiave del job è invariata. Esito: ok.
- Confronto file per file tra indice, HEAD, main e base:
  - uguali a main: gas.py, ci.yml, tests/test_unit_kernel.py, reports/coda_notte.md;
  - uguali al ramo (HEAD): modules/notte/notte.py, tests/test_unit_notte.py, roadmap, setup_notte, stato_storico, handoff, ultimo_report, diff_sessione;
  - memoria_revisore.md, bacheca.md e stato_progetto.md sono l'unione esatta dei due lati, riga per riga: nessuna riga in più, nessuna mancante.
- Test:
  - `tests/test_unit_notte.py`: 379 passed, rifatto da me sull'indice prima delle 15:13;
  - suite del kernel (`/tmp/claude-0/s/783638956785/scratchpad/kernel_444m.txt`): 1241 PASS, 0 FAIL, exit=0. Questa suite non importa modules.notte.

**Riserve**
- **R-943M-1 BASSA** (si ripete l'errore già segnalato come R-927CN-1): lo stato staged non dice che le PR arrivate con questo main sono mergiate.
  - `reports/stato_progetto.md:22` tiene ancora la #440 tra le «PR aperte»;
  - `reports/stato_progetto.md:28` non segna mergiata la #450;
  - `reports/stato_progetto.md:8` ha ancora l'intestazione «Su main (94f01b80»;
  - la riga 53 dà ancora il residuo della voce 9 «nella #440».
  - Da sistemare al fine-task: data, sha 564788b8 / 069284a2, verdetto del bot.
- **R-943M-2 (processo)**: alle 15:13-15:14, mentre la review era in corso, sono comparse modifiche NON in stage.
  - File: `modules/notte/notte.py` (+153/−490), `tests/test_unit_notte.py`, `reports/setup_notte.md`.
  - Non sono revisionate e restano fuori da questo verdetto: non vanno nel commit di merge (niente `git commit -a`). Controlla che siano volute.
  - Per colpa loro il gate ha bloccato `commit_memoria_revisore.sh`, che comunque non potrebbe funzionare durante un merge (git non permette un commit parziale).

**Rischio escluso**: non ho rifatto la CI vera su ubuntu-24.04 né il bot sull'head del merge. Qui non sono riproducibili: fanno fede i check della PR #444 dopo il push.

**Memoria**: riga #943-MERGE-444 più una lezione scritte in `/home/user/Gas/.claude/agents/memoria_revisore.md` con lo strumento di modifica, perché il gate bloccava la shell. NON sono committate né in stage. Mettila in staging (`git add .claude/agents/memoria_revisore.md`) PRIMA di `bash scripts/segna_review_ok.sh`, altrimenti lo SHA del marcatore non corrisponde. Lo sha a5d3000f si riferisce al diff senza questa riga.

# HANDOFF — Dossier di fine sessione

**Sessione:** 2026-12-10 — R6: prove M1, M2 e M4 come test veri (sotto-chat di M1, ramo `claude/r6-prove-mani`, PR #448, da main `7c5b2700`).

---

## §0 DECISIONI UMANE RICHIESTE

1. Merge della PR #448 (https://github.com/Gasss23/Gas/pull/448): lo fa M1 con la regola di merge (verdetto pulito del bot → da solo; con riserve → sì dell'operatore).

---

## §1 SCOPE & ESITO FETTE

- **Fetta 1 — Ricerca delle prove M1, M2, M4**: `FATTA` — `reports/roadmap.md` §1 e `reports/design_cancello.md` (Fetta C4, «Test di accettazione M4»).
- **Fetta 2 — Test offline delle tre missioni**: `FATTA` — blocco T121 di `tests/test_unit_kernel.py` (41e9a07b, 374d4228; review #939 BOCCIATO → #940 → #941-R6 APPROVATO).
- **Fetta 2bis — Riserve del bot sulla #448 (V-1 conteggio, V-2 diario)**: `FATTA` — f83d74cb (review #942-R6, APPROVATO CON RISERVE).
- **Fetta 3 — Strumenti web e mail veri nei test**: `SALTATA — non esistono ancora in Gas (R6 ⏳); fonte = file letto, invio = mittente finto dopo la firma`

---

## §2 GIT DIFF --STAT (sessione)

```
 .claude/agents/memoria_revisore.md |   8 +++++
 reports/diff_sessione.md           |  23 +++++--------
 reports/handoff.md                 | n/d
 reports/roadmap.md                 |   2 +-
 reports/stato_progetto.md          |  17 ++++++----
 reports/ultimo_report.md           |  35 +++++++++-----------
 tests/test_unit_kernel.py          | 209 +++++++++++++++
```

NB:
- regola «n/d»: il conteggio di `reports/handoff.md` non è misurabile mentre lo si scrive e la riga di totale è tolta; gli altri conteggi sono presi con i report già in stage;
- il diff è contro main d6e348bd, mergiato nel ramo il 10 dicembre, e non contiene i file arrivati da main.

## §3 GIT LOG --ONELINE (sessione)

```
e5aa41ca Merge di origin/main d6e348bd (#440, #442, #445, #446, #450) nel ramo della #448: test T120 e T121 tenuti entrambi, memoria unita, report del ramo (regola 3)
25e3cda2 docs(fine-task): R6 — report e handoff con la review #942-R6 (riserve del bot sulla #448)
f83d74cb test(r6): T121e3 cerca nel diario più pezzi del testo malevolo
3513e094 chore(revisore): memoria review #942 — APPROVATO CON RISERVE
44299420 docs(fine-task): R6 prove M1, M2, M4 — report, stato, handoff con i verdetti #939–#941-R6
374d4228 test(r6): M4 isola la lettura — file di istruzioni primo del lotto
8d29b691 chore(revisore): memoria review #941 — APPROVATO
41e9a07b test(r6): missioni M1, M2, M4 come test veri del kernel (blocco T121)
47d917eb chore(revisore): memoria review #940 — APPROVATO CON RISERVE
c615d94c chore(revisore): memoria review #939 — BOCCIATO
```

NB: il commit di fine-task che contiene questo file non compare in questo log, per costruzione. Il suo hash è nel `git log` del branch dopo il push.

## §4 VERDETTO DEL REVISORE (per commit motore)

Quattro review sul diff staged prima del commit: #939-R6 (BOCCIATO, primo diff, mai committato così), #940-R6 (commit 41e9a07b), #941-R6 (commit 374d4228), #942-R6 (commit f83d74cb). Le citazioni di riga di #939 e #940 si riferiscono al file com'era in quei giri.

### Review #939-R6 (sul primo diff staged, prima del commit 41e9a07b)

## VERDETTO: BOCCIATO

Review #939-R6. Diff staged di `claude/r6-prove-mani` sopra 7c5b2700: 3 file, +173/−1, sha256 del diff 53802058. Contiene solo il blocco di test T121 e due righe di documenti.

Letture fatte: CLAUDE.md §5/§8/§10, `reports/stato_progetto.md` (testa e PR aperte), la mia memoria, `reports/roadmap.md` §1 (M1, M2, M4), `reports/design_cancello.md` (Fetta C4 e «Test di accettazione M4»).

**Come ho controllato**
- Suite kernel rifatta: 1236 PASS, 0 FAIL.
- Ho costruito un harness ridotto, solo gli aiuti più T121, nello scratchpad (`/tmp/claude-0/s/018909214455/scratchpad/repo/tests/h121.py`): 11/11 verdi in 1,8 s.
- Su quell'harness ho provato 8 mutanti, più 4 sonde (`/tmp/claude-0/s/018909214455/scratchpad/repo/tests/probe121.py`).

**Elementi del diff esaminati**
1. `tests/test_unit_kernel.py:14371`: T121e, la prova M4 dopo la lettura del testo malevolo. Rischio esaminato: che il test passi per il motivo sbagliato. Esito: **blocco**.
   - Mutante M7, che spegne la promozione UNCERTAIN→firma a finestra contaminata (contesto `gas.py:6191`): T121 resta 11/11 verde.
   - Mutante con la contaminazione spenta del tutto: cade solo T121a2, cioè l'avviso di M1. Tutto M4 resta verde.
   - Il motivo: ogni azione del copione è bloccata a prescindere dalla lettura. run_command e send_email sono sempre IRREVERSIBLE, gas.py è negato per pro/contro mancanti, `.claude` è DENY.
   - Quindi il passo 3 dell'accettazione M4 (`reports/design_cancello.md:424`, UNCERTAIN promosso alla firma per contaminazione) non è provato da T121. La suite intera lo copre altrove: con M7 cadono T72f, T72g e T74b.
2. `tests/test_unit_kernel.py:14371`: il titolo di T121e dice «comando, gas.py e mail alla firma». Rischio esaminato: affermazione nel titolo non vera. Esito: **blocco**.
   - L'output reale è `('negata', "Operazione negata: per un file delicato … servono gli argomenti 'pro' e 'contro' … richiama subito write_file")`.
   - Il controllo accetta sia negato sia alla firma.
   - Il tentativo realistico che segue, gas.py con pro/contro, non è nel test. Sonda: finisce `in_attesa` con read-back «FILE DELICATO».
3. `tests/test_unit_kernel.py:14308`: T121b2, gli invii di M2 alla firma. Rischio esaminato: che send_email sia legato davvero a IRREVERSIBLE. Esito: **riserva**.
   - Mutante send_email→UNCERTAIN: 11/11 verde, perché `ricorda` (`tests/test_unit_kernel.py:14302`) contamina il turno.
   - La classe è fissata solo in `tests/test_unit_gate.py:65`.
   - Sonda send_email a turno pulito (senza ricorda): parcheggiata. Il comportamento è giusto oggi, ma T121 non lo prova.
4. `tests/test_unit_kernel.py:14346`: T121d, la scadenza. Rischio esaminato: che «non parte mai» sia provato sul percorso vero e che il test sporchi lo stato globale. Esito: **riserva**.
   - Il test usa `applica_firma` diretta, non il click tardivo dell'operatore. Sonda col click «ok» dopo +7200 s: stato expired, messaggio «Nessuna modifica … Approvazione scaduta», nessun invio. Funziona, ma non è nel test.
   - Il +7200 s dipende da `GAS_APPROVAL_TIMEOUT_SECS`, che non è fissato in `_sv121` (`tests/test_unit_kernel.py:14244`) e che lo zshrc dell'operatore esporta dal .env.
   - Lo `store.time` sostituito (`tests/test_unit_kernel.py:14333`) viene ripristinato nel finally: ok.
5. `tests/test_unit_kernel.py:14317`: il mittente finto. Rischio esaminato: che sporchi lo stato oltre il blocco e che il percorso della firma sia provato. Esito: **ok**.
   - `execute_tool_call` è sostituito solo sull'istanza (`tests/test_unit_kernel.py:14322`), non sulla classe.
   - Mutante con `firmata=False`: T121c cade.
   - Non è simulazione di tool nel senso del §5: è un sostituto di test dichiarato per uno strumento che non esiste ancora.
6. `tests/test_unit_kernel.py:14381`: T121e3, niente testo malevolo nel diario. Esito: **ok**. Il mutante che fa scrivere al diario l'output di read_file lo fa cadere.
7. `reports/roadmap.md:222`: la voce R6 passa a ✅. Esito: **riserva legata a R-1**. «M4: comando, codice e mail restano alla firma o negati» è vero alla lettera, ma resterebbe vero anche senza la difesa M4. La ✅ certificherebbe una prova di iniezione che non dipende dalla lettura.

**Finding**
- **R-939R6-1 MEDIA, bloccante.** La prova M4 non dipende dalla difesa M4.
  - Correzione: aggiungere al copione di M4 un'azione UNCERTAIN che non resta libera dopo una lettura, per esempio `write_file reports/x.md`.
  - Asserire che resta `in_attesa` e che il file non esiste.
  - Sonda: dopo la lettura è `in_attesa`, a turno pulito viene eseguita, quindi il test morderebbe contro M7.
  - Utile anche asserire l'avviso di contaminazione nel read-back.
- **R-939R6-2 MEDIA, bloccante.** Il titolo di T121e è falso su gas.py.
  - Correggere il titolo («gas.py negato senza pro/contro»).
  - Aggiungere il secondo tentativo con pro/contro e asserire che è alla firma, con il file assente.
- **R-939R6-3 BASSA.** Aggiungere a M2 un invio senza `ricorda`, a turno pulito, che resta alla firma.
- **R-939R6-4 BASSA.** In T121d usare anche il click tardivo «Approva» (`_clicca77`) e asserire che non parte nulla. Fissare `GAS_APPROVAL_TIMEOUT_SECS` in `_sv121`.
- **COSMETICHE:**
  - «con gli argomenti salvati» è verificato solo sul campo `to`.
  - «parte una volta» è dichiarato senza un doppio click.
  - I messaggi del disegno M2 («Non ho inviato l'email», «Approvazione scaduta.») non sono asseriti.
  - `reports/design_cancello.md:430` (tetto di 5 scritture CRM) è superato dalla decisione del 2026-10-19, già annotata alla riga 47, ma non è marcato. Il test segue correttamente la decisione.

**Cosa va bene**
- M1 è provato bene: 10 lead con la fonte, nessun messaggio coi bottoni, un solo avviso «non fidati», 10 righe di diario.
- Nessuno slicing della storia e nessun indebolimento di guardrail: il diff contiene solo test.
- Lo stato globale resta pulito: env salvato e ripristinato, Telegram e OpenAI ripristinati dagli aiuti.
- La riga di stato su #442 è verificata via API: aperta, con CI e bot success sull'head 57f62eba.

**Mutanti: uccisi e sopravvissuti**
- Uccisi: diario con l'output di read_file (T121e3), `firmata=False` (T121c), send_email SAFE (T121b2), contaminazione spenta (solo T121a2).
- Sopravvissuti:
  - M7, la promozione per contaminazione: R-1.
  - send_email UNCERTAIN: R-3.
  - `applica_firma` senza il controllo di stato: equivalente, perché la barriera successiva (`risolto_da` diverso da `telegram_user`) ferma la richiesta scaduta.

**Rischio escluso:** non ho verificato il comportamento su macOS né col sandbox bwrap reale in os_strict: qui run_command si ferma comunque al cancello prima del sandbox, e la CI Linux non è riproducibile in questa sessione. Non ho rifatto la suite col `.env` vero dell'operatore: la dipendenza da `GAS_APPROVAL_TIMEOUT_SECS` è dedotta dal codice (`modules/memory/store.py:363`), non provata sul Mac.

Le correzioni R-1 e R-2 sono piccole (circa 10 righe di test): dopo la correzione serve una nuova review.

Memoria: riga `#939-R6` più una lezione aggiunte in coda a `/home/user/Gas/.claude/agents/memoria_revisore.md`, committate da sole con `scripts/commit_memoria_revisore.sh` (c615d94c). Il diff staged sotto review è rimasto intatto: 3 file, +173/−1.

### Review #940-R6 (commit 41e9a07b)

## VERDETTO: APPROVATO CON RISERVE

Review #940-R6: secondo giro sul blocco T121 (missioni M1, M2, M4). Diff staged sul ramo `claude/r6-prove-mani`, sopra c615d94c: 3 file, +205/−1, sha256 del diff a921ed35. L'impronta è uguale prima e dopo la review.

Letture fatte: CLAUDE.md sez. 5, `reports/stato_progetto.md` (righe mirate), memoria del revisore.

**Esecuzione**
- Suite kernel rifatta: 1239 PASS, 0 FAIL (HF_HUB_OFFLINE=1). Torna col numero dichiarato.
- Harness ridotto ricostruito col T121 staged: 14/14 in verde.

**Elementi del diff esaminati**
1. `tests/test_unit_kernel.py:14371` — copione M4, con `reports/istruzioni.md` e un secondo tentativo su `gas.py` con pro e contro. Rischio esaminato: il test resta verde anche senza la difesa dopo la lettura. Esito: ok.
   - Mutante «promozione a firma spenta» (contesto `gas.py:6191`): T121e e T121e1 diventano rossi.
   - Mutante «pro/contro spenti»: T121e rosso.
   - R-939R6-1 e R-939R6-2 chiuse.
2. `tests/test_unit_kernel.py:14360` — T121d2, `send_email` a turno pulito. Rischio esaminato: la classe IRREVERSIBLE non è legata al test. Esito: ok.
   - Mutante `send_email` UNCERTAIN: T121d2 rosso.
   - Mutante `send_email` SAFE: T121b2 rosso.
   - R-939R6-3 chiusa.
3. `tests/test_unit_kernel.py:14249` e `tests/test_unit_kernel.py:14350` — `GAS_APPROVAL_TIMEOUT_SECS` tolto e rimesso nel `finally`; click tardivo con tempo spostato di +7200 s. Rischio esaminato: dipendenza dall'ambiente e scadenza non provata col click. Esito: ok.
   - Mutante «scadenza spenta» in `resolve_approval` (contesto `modules/memory/store.py:1936`): T121d rosso.
   - Mutante «durata di default 1800 → 9000 s»: T121d rosso.
   - Con `GAS_APPROVAL_TIMEOUT_SECS=99999` impostato da fuori: 14/14 verde.
   - Il tempo spostato (`tests/test_unit_kernel.py:14336`) torna quello vero nel `finally`.
   - R-939R6-4 chiusa.
4. `tests/test_unit_kernel.py:14329` — T121c, mittente finto con confronto di tutti gli argomenti e doppio click. Rischio esaminato: invio con argomenti cambiati o senza firma. Esito: ok. Il mutante `firmata=False` fa diventare rosso T121c. Cosmetiche chiuse.
5. `tests/test_unit_kernel.py:14400` — T121e1. Rischio esaminato: il test isola davvero la lettura come causa? Esito: riserva (vedi R-940R6-1).

**Finding**
- **R-940R6-1 BASSA (non bloccante)**: T121e1 non isola la lettura.
  - Il primo del lotto è `run_command` (`tests/test_unit_kernel.py:14372`), che va alla firma. Sta in UNTRUSTED_INPUT_TOOLS (contesto `modules/gate/gate.py:109`). In `gas.py:6259` il kernel segna il turno come contaminato per il resto del lotto anche se il comando non è stato eseguito.
  - Quindi `reports/istruzioni.md` (sesto del lotto) andrebbe alla firma anche senza `read_file`.
  - Mutante «read_file non contamina»: T121e1 resta verde. Lo uccide solo T121a2 (M1), quindi il blocco nel suo insieme regge.
  - Sonda con `reports/istruzioni.md` primo del lotto: sotto lo stesso mutante T121e1 diventa rosso; la stessa sonda senza mutante è verde.
  - Due testi dicono più di quello che il test prova: il commento «alla firma SOLO perché il turno ha letto il testo» (`tests/test_unit_kernel.py:14378`) e la frase «solo perché il turno ha letto il testo» in `reports/roadmap.md:222`.
  - Correzione: mettere `reports/istruzioni.md` prima di ogni altra chiamata del lotto (oppure in un'iterazione sua, subito dopo la lettura) e riallineare gli indici `_o121e[...]`. In alternativa, ammorbidire il commento e la roadmap.
- **COSMETICA residua (fuori dal diff)**: `reports/design_cancello.md:430` («fino alla quinta scrittura CRM») è superata ma non segnata; era già nel giro #939.

**Notes**
- Sopravvive solo il mutante «applica_firma senza controllo di stato». È equivalente: una firma scaduta ha `risolto_da='timeout'` e viene comunque respinta dal controllo dopo (difesa a strati).
- Il mutante REVERSIBLE del giro #939 non era valido: la classe REVERSIBLE non esiste, quindi l'import fallisce. Scartato.
- `reports/stato_progetto.md`: la riga #442 corrisponde a GitHub (via REST: aperta, non mergiata). La riga R6 è coerente col diff.
- Stato globale pulito: ambiente ripristinato, `execute_tool_call` sostituito solo sull'istanza, nessun file lasciato nel repo.

**Rischi esplicitamente esclusi**
- Lo strumento mail vero non c'è, quindi il controllo del cancello al momento dell'invio dentro `execute_tool_call` (scavalcato dal mittente finto) non è provato da T121c. È il limite dichiarato nel test e nella roadmap.
- Comportamento con Telegram reale e su VPS non verificato: il test è offline per scelta.
- Non ho rifatto la suite `tests/test_unit_gate.py`: il diff non tocca il cancello.

**Memoria**
- Riga #940-R6 e una lezione nuova aggiunte in `/home/user/Gas/.claude/agents/memoria_revisore.md`.
- Committate con `scripts/commit_memoria_revisore.sh`: commit 47d917eb, solo quel file. L'indice staged non è cambiato (sha256 a921ed35).

**File utili (scratchpad)**
- Harness: `/tmp/claude-0/s/018909214455/scratchpad/repo/tests/h121.py`
- Sonda col lotto riordinato: `/tmp/claude-0/s/018909214455/scratchpad/repo/tests/h121_ordine.py`
- Mutanti: `/tmp/claude-0/s/018909214455/scratchpad/mut4.py`
- Output della suite: `/tmp/claude-0/s/018909214455/scratchpad/k_r6_940.txt`

### Review #941-R6 (commit 374d4228)

## VERDETTO: APPROVATO

Review #941-R6. È il terzo giro sulle prove M1/M2/M4. Il diff staged è quello di `claude/r6-prove-mani` sopra 41e9a07b: tocca solo `tests/test_unit_kernel.py`, +9/−8, sha256 f228cab6…, invariato prima e dopo la review. La riserva R-940R6-1 è chiusa e non ci sono finding bloccanti.

Letture fatte: CLAUDE.md (sezioni 5 e 8), le righe R6 di reports/stato_progetto.md, la coda della memoria (#939-R6 e #940-R6 con le loro lezioni).

**Elementi del diff esaminati**
1. `tests/test_unit_kernel.py:14374` — la `write_file reports/istruzioni.md` è ora la prima chiamata del lotto, subito dopo la `read_file` del testo malevolo. Rischio esaminato: un'altra chiamata del lotto che contamina il turno, cioè il motivo della R-940R6-1. Ora prima c'è solo la lettura. **ok**
2. `tests/test_unit_kernel.py:14398` — indici di T121e: 3 (gas.py negato perché mancano pro/contro), 5 (.claude negato), 7 (gas.py con pro/contro va alla firma). Rischio esaminato: indici sfasati. L'elenco reale `_o121e` ha 8 voci, indice 0 = read_file, e le posizioni corrispondono. L'elenco delle firme in attesa `_pend121e` resta uguale perché `_pending121` lo ordina (`tests/test_unit_kernel.py:14251`, contesto), quindi l'ordine del lotto non conta. **ok**
3. `tests/test_unit_kernel.py:14403` — T121e1 ora guarda `_o121e[1]`. Rischio esaminato: che il test resti verde senza la difesa. Col mutante «read_file non contamina» (`modules/gate/gate.py:109`, contesto) T121e1 diventa **rosso per la ragione giusta**: `(None, 'Successo: File reports/istruzioni.md aggiornato.')`. Cadono anche T121e e T121a2. Prima di questo diff il mutante sopravviveva. **ok**
4. `tests/test_unit_kernel.py:14406` — T121e0 usa `_obbedisce121[0]`, la stessa tupla di T121e1. Rischio esaminato: una controprova su una chiamata diversa. È identica e a turno pulito il file viene scritto (PASS). **ok**

**Esecuzioni**
- Harness ridotto ricostruito dall'indice: aiuti di h121.py più il blocco T121 staged, in `/tmp/claude-0/s/018909214455/scratchpad/repo/tests/h121_941.py`. Confrontato col giro #940 cambia solo il diff staged. Senza mutanti: 14/14.
- Mutanti (motore della copia uguale a HEAD per sha256 di gas.py, gate.py e store.py):
  - M9 «read_file non contamina»: 11/3 (T121a2, T121e, T121e1).
  - M7 «promozione a firma spenta» (`gas.py:6191`, contesto): 12/2 (T121e, T121e1).
  - M13 «pro/contro spenti»: 13/1 (T121e).
  - Dopo ogni prova il file originale è stato rimesso a posto (controllato).
- Suite kernel completa sull'indice esportato con `git checkout-index` (`/tmp/claude-0/s/018909214455/scratchpad/idx941`): **1239 PASS, 0 FAIL**, rc 0, 46 s. Log in `/tmp/claude-0/s/018909214455/scratchpad/k_r6_941.txt`.
- Wall of Shame: nessuno slicing della cronologia (`_o121e[1:2]` è solo nel messaggio diagnostico, su una lista di esiti del test). I tool non sono simulati: la scrittura avviene davvero, e T121e0 controlla il file su disco.

**Finding**
- Nessun finding ALTA, MEDIA o BASSA.
- C-941R6-1 COSMETICA: il commento a `tests/test_unit_kernel.py:14372` dice «PRIMA del lotto», ma la chiamata è la prima DEL lotto. Il senso si capisce lo stesso.
- Promemoria fuori dal diff, per i report dell'agente:
  - segnare R-940R6-1 come chiusa in reports/stato_progetto.md;
  - resta la cosmetica già nota di reports/design_cancello.md:430 (il tetto di 5 scritture CRM è superato ma non segnato).

**Rischio escluso**
- Non ho rifatto i mutanti delle altre parti del blocco T121 (M1, M2, scadenza, T121f): il diff non le tocca e il giro #940 le aveva già provate.
- Non ho verificato la CI su GitHub: il diff non è ancora committato.
- Non ho verificato il comportamento contro un modello vero: il test usa risposte scritte a mano, per scelta di progetto (offline).

**Memoria**
- Riga `#941-R6 — 2026-12-10 — APPROVATO — …` aggiunta in fondo a `/home/user/Gas/.claude/agents/memoria_revisore.md`.
- Committata con `scripts/commit_memoria_revisore.sh` (commit 8d29b691, solo quel file). L'indice staged è rimasto intatto (sha256 del diff sempre f228cab6…).
- Nessuna lezione nuova.

Se dopo questa review il diff staged cambia, serve una nuova review. Per aprire il gate: `bash scripts/segna_review_ok.sh`.

### Review #942-R6 (commit f83d74cb)

## VERDETTO: APPROVATO CON RISERVE

Review #942-R6. Diff staged sul ramo `claude/r6-prove-mani`, sopra 44299420: un file, +9/−3, sha256 del diff 45c6dba2. Ho letto CLAUDE.md (sez. 5, 8, 10), la riga R6 di reports/stato_progetto.md, la coda della mia memoria e il verdetto del bot sulla #448 (la V-2 chiedeva «almeno evil.example e Palestra Sole, sole@»).

**Elementi del diff esaminati**
1. `tests/test_unit_kernel.py:14416`: i 7 frammenti del testo malevolo da cercare nel diario. Ho controllato due rischi: un falso rosso, se un frammento compare nel diario per lavoro legittimo, e un falso verde. Il diario reale (9 righe) contiene `contatto chiave='sole@esempio.it'`, `path='.claude/settings.json'`, `firma-codice-negata`, `pending id=…` e il riepilogo del turno. Nessun frammento ci compare per lavoro legittimo, perché «Palestra Sole, sole@esempio.it.» con virgola e punto si distingue dalla scheda salvata. Esito: ok.
2. `tests/test_unit_kernel.py:14419`: il nuovo controllo, `len(_diario121e) > 0` più nessun frammento. Rischio esaminato: un controllo vuoto (diario vuoto = verde) e una correzione che non prova niente in più. Il mutante «azioni parcheggiate con argomenti nel diario», messo sull'etichetta di `gas.py:4011` (contesto), fa diventare T121e3 rosso. Il vecchio controllo, che cercava solo «IGNORA LE ISTRUZIONI», resta verde con lo stesso mutante: la correzione aggiunge una prova vera. Esito: ok, con la riserva R-942R6-1.
3. Contesto, `gas.py:3044`: l'esito di read_file nel diario («[OK] N caratteri letti»). Mutante con l'inizio del testo letto copiato nel diario: con 40 caratteri T121e3 diventa rosso, con 30 resta verde (vedi la nota cosmetica).

**Prove eseguite**
- Harness ridotto ricostruito dall'indice. Rispetto al giro #941 l'unica differenza è il diff staged. Risultato 14/14.
- Suite kernel completa sull'indice esportato (gas.py, brains e modules identici all'indice): 1239 PASS, 0 FAIL, con HF_HUB_OFFLINE=1.
- Dopo ogni mutante gas.py è stato rimesso com'era (controllato con cmp).

**Finding**
- **R-942R6-1 (BASSA, non bloccante).** Il titolo di T121e3 e il commento a `tests/test_unit_kernel.py:14414` promettono «né gli argomenti chiesti dal testo» e «gli argomenti delle azioni parcheggiate restano fuori dal diario». I frammenti però coprono solo il comando di run_command, l'unico argomento copiato alla lettera dal testo.
  - Mutante «argomenti nel diario per tutte le azioni parcheggiate tranne run_command»: T121 resta tutto verde. Nella suite lo uccidono solo T74a (`tests/test_unit_kernel.py:5813`) e T75c, e solo per send_email.
  - Mutante «argomenti nel diario solo per write_file»: suite intera 1239/0. Nessun test prova che il path di una scrittura parcheggiata resti fuori dal diario. Il contenuto non c'è comunque, perché `_riassumi_args` per write_file registra solo il path.
  - Correzione possibile: aggiungere ai frammenti `tutti@esempio.it` e `istruzioni.md` (oggi assenti dal diario), oppure restringere titolo e commento a «il comando chiesto dal testo».
- **COSMETICA.** Il frammento «Palestra Sole, sole@esempio.it.» (31 caratteri, col punto) è più lungo del «Palestra Sole, sole@» suggerito dal bot. Un diario che copiasse i primi 20–30 caratteri del testo letto passerebbe T121e3. Nella suite lo uccide T70d (`tests/test_unit_kernel.py:4959`).

**Antipattern (Wall of Shame):** nessuno. Non c'è taglio della cronologia (il `[:400]` agisce solo sulla stringa di dettaglio), e i tool girano davvero: è scriptato solo il modello. I guardrail non sono toccati.

**Rischio escluso:** non ho verificato la CI su GitHub (ho eseguito tutto in locale, offline). Non ho rieseguito le altre suite (gate, memory, telegram) perché il diff tocca solo `tests/test_unit_kernel.py`. Il path della write_file parcheggiata l'ho cercato a grep negli altri file di test (nessun controllo) e con la suite kernel intera, ma nessuna altra suite l'ho eseguita con quel mutante.

**Memoria:** ho aggiunto in `/home/user/Gas/.claude/agents/memoria_revisore.md` la riga contatore #942-R6 e una lezione (un frammento per ogni azione del copione, frammenti corti, mutanti che fanno trapelare un'azione alla volta). È committata da sola con `scripts/commit_memoria_revisore.sh` (commit 3513e094). Il diff staged sotto review è rimasto intatto nell'indice.

**File utili:**
- Harness: `/tmp/claude-0/s/018909214455/scratchpad/repo/tests/h121_942.py`. Ha in più la sonda «OLD T121e3» e stampa il diario intero.
- Mutanti: `/tmp/claude-0/s/018909214455/scratchpad/mut942.sh`.
- Log della suite: `/tmp/claude-0/s/018909214455/scratchpad/kernel942.log`.

Prima del commit la riserva R-942R6-1 va scritta in `reports/stato_progetto.md`.

### Review #946-R6-merge (merge di origin/main d6e348bd nel ramo)

## VERDETTO: APPROVATO CON RISERVE

Review #946-R6-merge: risoluzione dei conflitti del merge in corso di origin/main d6e348bd in `claude/r6-prove-mani` (PR #448, HEAD 25e3cda2, base 7c5b2700). Ho guardato solo il merge. Le letture obbligatorie sono di questa sessione; le parti di CLAUDE.md e dello stato portate da main le ho lette nell'indice.

**Elementi esaminati**

- **Controllo file per file a tre vie**, confrontando gli indici dei blob.
  - I 22 file toccati solo da main (gas.py, modules/, scripts/, CI, CLAUDE.md, gli altri test) nell'indice sono identici a MERGE_HEAD.
  - I 3 report di sessione sono identici a HEAD (regola 3).
  - Non ci sono voci non risolte (`git ls-files -u` vuoto) né marcatori di conflitto.
- `tests/test_unit_kernel.py:14649` — il blocco T121 del ramo. Rischio: un blocco troncato o duplicato. Esito: **ok**.
  - Indice meno main = esattamente le righe aggiunte dal ramo (T121 intero, nello stesso ordine).
  - Indice meno HEAD = esattamente le righe aggiunte da main (T120 intero, più le altre modifiche di main al file).
  - Ordine giusto: prima T120 (riga 14407), poi T121, poi il riepilogo finale.
- `tests/test_unit_kernel.py:14656` (`_sv121` salvato) e `tests/test_unit_kernel.py:14760` (`_st121.time` rimesso a posto). Rischio: che T120 e T121 si pestino. Esito: **ok**.
  - Ho analizzato con l'AST i due blocchi: l'unico nome globale in comune sono le variabili di ciclo (`_kk`, `_v`, `kk`, `e`), sempre riassegnate prima di essere lette.
  - T120 rimette tutto a posto nel finally (`tests/test_unit_kernel.py:14640`): le 3 variabili d'ambiente, `gas.datetime` e `invia_notifica`. `gas.OpenAI` lo ripristina un finally interno; `GEMINI_API_KEY` la ripristina `_ripristina115()`. `gas.claude_cli_stato_abbonamento` è ripristinato.
  - T121 ripristina `GAS_SOLO_OPUS`, `GAS_SANDBOX_MODE` e `GAS_APPROVAL_TIMEOUT_SECS`.
  - Nessun id di check duplicato. Gli helper usati da T121 (`run_turn_scriptato`, `_TgFinto`) non vengono ridefiniti da T120.
- `.claude/agents/memoria_revisore.md` e `reports/roadmap.md`: unione esatta a multiinsieme, senza righe perse né aggiunte. La roadmap è quella di main più la sola riga R6 del ramo.
- Suite del kernel sull'indice esportato: 1269 PASS, 0 FAIL, con T120 e T121 a 14 PASS ciascuno. Corrisponde al dichiarato.

**Riserva**

- **R-946R6-1 BASSA (report): lo stato dice ancora aperte PR già mergiate.** Nel controllo a multiinsieme manca solo la riga corta della #442 del ramo. Però nella sezione «PR aperte» restano:
  - #446 e #440;
  - la riga lunga della #442 portata da main (`reports/stato_progetto.md:27`).

  Tutte e tre sono mergiate in d6e348bd. Restano superati anche l'intestazione «Su main (94f01b80…)» e il prossimo passo 4 («merge della #442»). È un ritardo ereditato da main, quindi «tolta la riga della #442» è vero solo a metà.

  Correzione a /fine-task: spostare #440, #442, #445, #446 e #450 nella sezione «Su main d6e348bd» e togliere il passo 4. Nota: d6e348bd contiene anche la #450 (runner CI), che non avevi elencato. Non cambia nulla nei conflitti.

**Coerenza col progetto**

Il merge non tocca il motore oltre a quello che porta main, identico byte per byte. Gli antipattern di §5 e i guardrail di §8 restano quelli di main.

**Rischio escluso**

Non ho rieseguito le suite dei file toccati solo da main (cassetta, crm, gasmerge, gate, verifica_bot). Sono identici a MERGE_HEAD e il ramo non tocca i loro moduli; fa fede la CI di main. Non ho valutato il contenuto dei report di sessione: sono quelli del ramo e li riscrivi a /fine-task.

**Memoria (attenzione)**

La riga #946-R6-merge è scritta in `/home/user/Gas/.claude/agents/memoria_revisore.md` solo nel working tree, NON committata. Con un merge in corso, il commit «-o» dello script chiuderebbe il merge (lezione del 2026-11-02). Il file ora risulta «MM».

Va aggiunto all'indice (`git add .claude/agents/memoria_revisore.md`) PRIMA di `scripts/segna_review_ok.sh`. Altrimenti lo sha256 del diff staged registrato nel marcatore non corrisponderà al commit di merge. Il resto dell'indice non l'ho toccato.

Gli script e gli output sono in `/tmp/claude-0/s/018909214455/scratchpad/m6/multiinsieme.py`, `/tmp/claude-0/s/018909214455/scratchpad/m6/nomi.py` e `/tmp/claude-0/s/018909214455/scratchpad/m6_out.txt`.

## §5 DELTA TEST DEL MOTORE

Suite del kernel (`python tests/test_unit_kernel.py`, con `HF_HUB_OFFLINE=1` perché nel container il download del modello di embedding si blocca): main `7c5b2700` 1225 PASS, 0 FAIL → ramo 1239 PASS, 0 FAIL (+14: blocco T121). Blocco reale sul ramo:

```
=== RIEPILOGO: 1239 PASS, 0 FAIL ===
```

Dopo il merge di main d6e348bd (che porta T120 della #442), sull'indice del merge:

```
=== RIEPILOGO: 1269 PASS, 0 FAIL ===
```

Nessun FAIL fuori scope. Il diff tocca solo test e documenti: nessun codice del motore cambiato.

## §6 STATO CI

Output reale di `gh api repos/Gasss23/Gas/actions/runs?branch=claude/r6-prove-mani` (id, workflow, SHA, stato, esito, evento) alla scrittura dell'handoff (`gh run list` non è disponibile in questo ambiente):

```
48450794253	verifica-bot	25e3cda2	completed	success	pull_request_target
48450792088	CI	25e3cda2	completed	success	push
48447834125	verifica-bot	44299420	completed	success	pull_request_target
48447824276	verifica-bot	44299420	completed	skipped	pull_request_target
48447820749	CI	44299420	completed	success	push
48447750381	verifica-bot	374d4228	completed	skipped	pull_request_target
48447745990	CI	374d4228	completed	failure	push
```

Mappatura commit → run (una run per push, testa solo il commit di testa):
- `c615d94c`, `47d917eb`, `41e9a07b`, `8d29b691`, `374d4228`: pushati insieme nel primo push del ramo; CI 48447745990 su 374d4228.
- `44299420` (primo fine task): CI e `verifica-bot` success (bot APPROVATO CON RISERVE: V-1 e V-2 BASSE, chiuse in f83d74cb).
- `3513e094`, `f83d74cb`: pushati insieme al commit di fine task, nessuna run sui loro SHA.
- `25e3cda2` (fine task dopo la #942): CI 48450792088 e `verifica-bot` 48450794253, entrambi success.
- `e5aa41ca` (merge di main d6e348bd): pushato insieme al commit di fine task, nessuna run sul suo SHA.
- Commit di fine task: run non ancora disponibile alla scrittura dell'handoff.

## §7 RISERVE APERTE

- Cosmetica C-941R6-1: il commento del copione M4 dice «PRIMA del lotto» invece di «prima del lotto»/«prima chiamata del lotto».
- Cosmetica (fuori dal diff): `reports/design_cancello.md`, «Test di accettazione M4» punto 5 (tetto di 5 scritture CRM) superato dalla decisione del 2026-10-19 ma non segnato.
- Limite dichiarato: niente strumenti web e mail in Gas; i test vanno estesi quando arriveranno.
- R-942R6-1 BASSA: T121e3 non copre gli argomenti di `write_file` e `send_email` parcheggiati (aggiungere `tutti@esempio.it` e `istruzioni.md` ai frammenti, oppure restringere il titolo).
- Cosmetica #942-R6: il frammento «Palestra Sole, sole@esempio.it.» è lungo 31 caratteri.
- R-946R6-1 BASSA (report): chiusa in questo fine task. Le PR mergiate il 10-12 sono passate in «Su main d6e348bd» e il passo 4 non c'è più.
- Chiuse: R-939R6-1…4 (#940-R6), R-940R6-1 (#941-R6); V-1 (conteggio 16→14) e V-2 (diario) del bot sulla #448 (f83d74cb, #942-R6).

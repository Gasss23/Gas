# HANDOFF — Dossier di fine sessione

**Sessione:** 2026-12-24 sera — dopo il merge della #554: pull sul Mac e CRM riavviato; chiuse le note BASSE rimaste sull'invio automatico C (chat CRM)

---

## §0 DECISIONI UMANE RICHIESTE

1. Merge di questa PR secondo CLAUDE.md §10 (merge autonomo esteso solo con bot e verifica esterna senza MEDIE o ALTE; tocca l'invio verso l'esterno, che resta spento).
2. **Accettazione scritta del rischio della C** (blocco del numero di sempre) prima del primo invio vero (decisione 40): fino ad allora `GAS_CRM_WHATSAPP_AUTO` resta non impostato e non parte niente.
3. **Controllo dell'esperto** sulla frase «si sta rivelando veramente molto interessante» del testo 3 (decisione 39).
4. **Backup delle chat di WhatsApp** sull'iPhone, **permesso Accessibilità** sul Mac e **numero di prova** (`GAS_CRM_NUMERO_PROVA`, il numero dell'operatore) nel `.env` prima delle prove.
5. **`--attendi` sì o no** (R-1092CRM-4) e **Mac da non usare durante l'invio** (R-1090CRM-1).
6. **Clienti con consenso nel CRM**: senza consenso segnato un cliente non entra nella lista.
7. **Merge della PR con la riga di CLAUDE.md** (decisione 41), da aprire dopo questa: tocca la macchina del bot, decide l'operatore.

---

## §1 SCOPE & ESITO FETTE

- **Fetta 1 — Merge della #554 e Mac**: #554 mergiata (c22b2f40) col merge autonomo esteso (bot e quarta verifica esterna APPROVATO CON RISERVE, solo BASSE e COSMETICHE; `verifica-bot`, `unit-suite`, `handoff-check` success; nessun conflitto; token non admin). Pull `--ff-only` sul Mac (a c22b2f40) e CRM riavviato dalla chat CRM (regola 6); interruttore dell'invio spento: `FATTA`.
- **Fetta 2 — Note BASSE rimaste sull'invio**: ripristino della proposta e riga della lista nella stessa transazione (R-1095CRM-1); errori prima del tasto Invio sempre «sicuri» (7098; V-1 della quarta verifica esterna); `invio-prova` con l'invio acceso solo al numero dell'operatore (V-1 del bot su eccfbe8f); riassunto che dice «lista chiusa» (V-2 del bot, R-1096CRM-3); test per `controlla()` fallito (V-2 della quarta verifica); nota della riga secondo lo stato vero della proposta (R-1098CRM-1, R-1099CRM-1); script compilato sul Mac con `osacompile`: `FATTA`.
- **Fetta 3 — Riga di CLAUDE.md §3** (decisione 41) e idee in più: `DEFERITA` — PR a parte, lasciata all'operatore.

---

## §2 GIT DIFF --STAT (sessione)

```
 .claude/agents/memoria_revisore.md |    5 ++
 modules/crm/invio.py               |  115 ++++++++++++++++++++++++++----------
 modules/crm/store.py               |   21 +++++--
 reports/bacheca.md                 |    1 +
 reports/crm/guida.md               |    5 +-
 reports/diff_sessione.md           |   24 +++-----
 reports/handoff.md                 | n/d
 reports/stato_progetto.md          |   13 ++--
 reports/ultimo_report.md           |   42 +++++++------
 tests/test_unit_crm.py             |  125 ++++++++++++++++++++++++++++++++++-----
```

NB: regola «n/d» — il conteggio di `reports/handoff.md` non è misurabile al momento della scrittura; riga di totale tolta. Base: c22b2f40 (main dopo il merge della #554).

## §3 GIT LOG --ONELINE (sessione)

```
1653d18a CRM invio: ripristino e riga della lista insieme, errori prima del tasto sicuri, prova acceso solo al numero dell'operatore
d43eb9b7 chore(revisore): memoria review #1100 — APPROVATO CON RISERVE
7045b78c chore(revisore): memoria review #1099 — APPROVATO CON RISERVE
8c972bcd chore(revisore): memoria review #1098 — APPROVATO CON RISERVE
```

NB: i commit di fine-task non compaiono in questo log: quello che contiene questo file per costruzione, e 911e0998 (fine-task precedente di questa stessa sessione, già pushato: il suo handoff citava nel §3 un commit di fine-task rifatto prima del push, f5340303, che non esiste sul branch; questo handoff lo corregge).

## §4 VERDETTO DEL REVISORE (per commit motore)

Commit nel perimetro: 1653d18a (note BASSE dell'invio): review #1098-CRM, #1099-CRM, #1100-CRM sullo stesso diff staged; il commit è il diff dell'ultima (hash fdbb5aa0, marcatore di `scripts/segna_review_ok.sh`).

### Review #1098-CRM (verdetto integrale)

## VERDETTO: APPROVATO CON RISERVE

**Cosa ho revisionato**: il diff staged su `claude/nifty-galileo-3k7kbm`, base c22b2f40. Sono 4 file, +144/−47, sha256 `cd8e32f1` (misurato con `scripts/hash_diff_staged.sh`, identico prima e dopo la review). Per i 4 file il worktree coincide con l'indice e `diff --check` è pulito. Ho letto CLAUDE.md sez. 5, `reports/stato_progetto.md` (la riga #554 e le riserve) e la memoria del revisore.

**Prove eseguite**:
- **Test**: 319 test CRM verdi. Con le 6 variabili dell'invio esportate (compresa `GAS_CRM_NUMERO_PROVA`) passano anche i 65 test dell'invio.
- **Mutanti**: 12, provati su una copia dell'indice, tutti uccisi:
  - ripristino senza la riga;
  - controllo `rowcount` della riga tolto;
  - nota non riscritta quando il ripristino fallisce;
  - ramo 7098 tolto;
  - ramo 7098 messo prima del 7099;
  - `prova` senza il controllo del numero;
  - numero di prova non normalizzato;
  - controllo del numero anche a invio spento;
  - `finita` non messa;
  - `ripristinata=True` anche quando il ripristino fallisce;
  - ripristino anche negli errori incerti;
  - «lista chiusa» non detta.

**Elementi del diff esaminati**:

1. `modules/crm/store.py:1392`: l'UPDATE della riga sta nella stessa transazione del ripristino; se `rowcount` non è 1 parte un ErroreCRM (`modules/crm/store.py:1395`). Rischio esaminato: riga segnata «torna da approvare» con la proposta rimasta «inviata», o il contrario. Sonda: con `_evento` rotto dopo l'UPDATE, la proposta resta «inviata» e la riga resta senza esito, quindi il rollback di `_scrivi` funziona. **ok**
2. `modules/crm/invio.py:690`: ripristino atomico solo se l'errore è sicuro; altrimenti `segna_riga_lista` come prima. Rischio esaminato: doppio invio. Una proposta torna da approvare solo con `non_partito=True`, e la sua riga ha già un esito, quindi un nuovo `lista-invia` non la riprende. **ok**
3. `modules/crm/invio.py:694`: la nota quando il ripristino fallisce. R-1095CRM-1 è chiusa: la nota non dice più «torna da approvare». Però dice «la mandi dalla scheda», cosa impossibile per una proposta «inviata»: `modules/crm/store.py:80` non ammette il passaggio inviata → inviata, e l'azione «invia» di `modules/crm/server.py:966` risponde «passaggio non ammesso». **riserva R-1098CRM-1**
4. `modules/crm/invio.py:107`: nello script AppleScript, `on error messaggio number numero`, poi `if numero is in {7001, 7003, 7004}` (riga 108) che li rilancia col loro numero, e `error "…" & messaggio number 7098` (riga 109). Per ragionamento la sintassi è valida: è la stessa forma delle righe 103 e 114 già presenti. Prima del tasto (`key code 36`) non c'è nessuna istruzione che possa mandare il messaggio. Ho calcolato gli offset dei caratteri (7098 a 1100:1162, rilancio a 1062:1091): nessun «1002/1719/7001/7098» spurio. **ok**
5. `modules/crm/invio.py:352`: il ramo 7099 resta il primo, e il ramo 7098 viene dopo (`modules/crm/invio.py:367`). Un 7099 il cui messaggio contiene «7098» resta incerto: lo prova il terzo caso di `tests/test_unit_crm.py:6008`, e il mutante che inverte l'ordine muore. Un 7098 che il controllo del permesso o del 7003 prende prima finisce comunque tra i sicuri: cambia solo il testo del motivo. **ok**
6. `modules/crm/invio.py:810`: con l'invio acceso e lo stop spento, la prova parte solo se il numero coincide con `GAS_CRM_NUMERO_PROVA` normalizzato (`modules/crm/invio.py:798`). La CLI normalizza già `--telefono` (`modules/crm/__main__.py:622`). `interruttore_acceso` legge solo `os.environ`, quindi le due letture non possono dare esiti diversi. Gli unici chiamanti di `canale.invia` sono la lista e la prova. **ok**
7. `modules/crm/invio.py:713`: errore sull'ultima riga con la lista chiusa, quindi `finita=True` e «lista #N chiusa». Nel ciclo di `--attendi` `finita` conta solo per `--max`, e lì evita di coprire l'errore. **ok**
8. `tests/test_unit_crm.py:4998`: il numero di prova scritto con gli spazi viene normalizzato. `GAS_CRM_NUMERO_PROVA` è ora nella fixture autouse. **ok**

**Riserve**:

- **R-1098CRM-1 BASSA**: `modules/crm/invio.py:694-696`. Se il ripristino fallisce dopo un errore sicuro, la nota dice «la mandi dalla scheda solo dopo aver cancellato la bozza», ma la scheda non può mandare una proposta «inviata». L'operatore, seguendo la nota (la prima parte dice anche «cancellalo e non mandarlo a mano»), cancella la bozza, la scheda rifiuta e il messaggio non parte mai, con la proposta «inviata» per sempre. In più, se il motivo del fallimento è «non è «inviata»» (sonda: STOP dato dalla dashboard, proposta passata a «rifiutata»), la nota dice «resta «inviata»», che è falso. In quel caso la persona non va proprio contattata.
  - Direzione sicura (nessun doppio invio); serve un doppio guasto, quindi è raro.
  - Correzione suggerita: un testo che dipenda dallo stato vero. Se la proposta è ancora «inviata»: «premi Invio tu sulla bozza oppure cancellala; il CRM la conta già come mandata». Se è cambiata: «non mandarla».
- **R-1098CRM-2 COSMETICA**:
  - il 7098 non è citato nel commento dei casi sicuri (`modules/crm/invio.py:344`), nella docstring di `ripristina_non_inviata` (`modules/crm/store.py:1366`) e nell'elenco dei casi sicuri della guida (`reports/crm/guida.md:64`);
  - la guida chiede ancora una «prima prova con l'invio acceso sul numero finto», che ora richiede di mettere `GAS_CRM_NUMERO_PROVA=+39000…`, e questo non è scritto;
  - con `GAS_CRM_NUMERO_PROVA` sbagliato l'errore è «telefono non valido» senza nominare la variabile (`modules/crm/invio.py:801`).
- **Nota sui test**: i test dello script controllano solo le stringhe. Spostare il `try` sotto la prima lettura non fa fallire niente, ma la conseguenza va nella direzione sicura (l'errore diventa incerto).

**Rischi esclusi (non verificati)**:
- **Compilazione reale di `_SCRIPT_INVIO`**: nel container non c'è osascript e su richiesta non ho lanciato comandi sul Mac collegato. Lo script non è mai stato compilato sul Mac, perché `invio-prova` a invio spento non lo usa. Prima di mettere `GAS_CRM_WHATSAPP_AUTO=1` va compilato sul Mac, per esempio con `osacompile -o /tmp/prova.scpt -e …`.
- **Message vuoto in `on error`**: non ho verificato cosa fa AppleScript con un errore senza testo. Se `messaggio` restasse indefinito, il risultato sarebbe un -2753, cioè un errore sconosciuto e quindi incerto (direzione sicura).
- **Report**: non ho esaminato `reports/` fuori dalla guida, perché non sono in staging.

**Memoria**: la riga #1098-CRM e una lezione sono committate da sole in 8c972bcd. L'indice dei 4 file è intatto e lo sha256 del diff staged resta `cd8e32f1`.

File rilevanti:
- /home/user/Gas/modules/crm/invio.py
- /home/user/Gas/modules/crm/store.py
- /home/user/Gas/tests/test_unit_crm.py
- /home/user/Gas/reports/crm/guida.md
- /home/user/Gas/.claude/agents/memoria_revisore.md

### Review #1099-CRM (verdetto integrale)

**Verdetto integrale NON disponibile**: il revisore ha concluso la review #1099-CRM (APPROVATO CON RISERVE, solo COSMETICHE) ma il suo messaggio finale è andato perso in un riavvio del contenitore. Resta, verificabile, la riga che il revisore stesso ha scritto e committato nella sua memoria (commit 7045b78c), copiata qui alla lettera, salvo i percorsi: «store.py:N» è scritto per intero come «modules/crm/store.py:N» (nel repo ci sono due `store.py`, e il controllo delle citazioni vuole il percorso completo). Per avere un verdetto integrale sul diff finale è stata fatta la review #1100-CRM (sotto), dopo aver corretto R-1099CRM-1 e R-1099CRM-2.

> #1099-CRM — 2026-12-24 — APPROVATO CON RISERVE — secondo giro dopo #1098-CRM (base c22b2f40, HEAD 8c972bcd = base + memoria), diff staged 4 file +200/−51, sha256 77f6cfe0 (scripts/hash_diff_staged.sh, misurato prima di questa riga), motore nell'indice = worktree, diff --check pulito; 321 test CRM verdi, anche con le 6 variabili dell'invio esportate (GAS_CRM_NUMERO_PROVA=abc compreso). R-1098CRM-1 chiusa: _nota_non_ripristinata (invio.py:797) legge lo stato vero; «inviata» → premi Invio tu o cancella (sonda DB occupato: la proposta resta fuori dalla lista nuova, nessun doppio invio; il taglio a 300 della riga tronca il motivo, non l'istruzione); altro stato → cancella e non mandarla (sonda STOP dalla dashboard → «ora «rifiutata»»). R-1098CRM-2 chiusa. 7 mutanti (rami invertiti, lettura non protetta, lettura rotta = inviata, vecchia nota, numero_prova senza try, invalido → None, seconda nota «premi Invio») tutti uccisi. R-1099CRM-1 COSMETICA: nel ramo «inviata» il motivo in coda porta ancora BOZZA_DA_CANCELLARE («cancellalo e non mandarlo a mano»), che nell'uscita della CLI contraddice «premi Invio tu» (nella riga del DB è tagliato); «forse per uno STOP o un «Non va bene»»: «Non va bene» annulla la lista e non cambia lo stato della proposta (modules/crm/store.py:1564); lettura fallita → «non è più inviata (ora «?»)», forse falso (direzione sicura); «la bozza è nella chat» anche quando la chat non si è aperta (controlla fallito a metà lista, raro). R-1099CRM-2 COSMETICA: docstring di ripristina_non_inviata a 130 colonne (modules/crm/store.py:1367), tre righe vuote prima di tests/test_unit_crm.py:6043, raise senza from None in numero_prova. Nessuna lezione nuova.

### Review #1100-CRM (verdetto integrale)

## VERDETTO: APPROVATO CON RISERVE

Review #1100-CRM. È il terzo giro sullo stesso diff e sostituisce il verdetto integrale di #1099-CRM, andato perso. Diff staged in /home/user/Gas: branch claude/nifty-galileo-3k7kbm, base c22b2f40. Prima della review HEAD era 7045b78c, ora è d43eb9b7 (commit della sola memoria). 4 file, +214/−52. sha256 `fdbb5aa0a7d415df55439fe87a6079e0a06c7447884600de87398fbc9df567e8` (scripts/hash_diff_staged.sh), misurato prima e dopo il commit della memoria: è identico, l'indice non è stato toccato.

Letture fatte: CLAUDE.md sez. 5, reports/stato_progetto.md (grep su #554 e R-109), memoria del revisore (righe #1095–#1099-CRM e lezioni del 2026-12-24).
Verifiche generali:
- I 4 file nell'indice sono uguali al worktree; `git diff --staged --check` pulito.
- 321 test CRM verdi.
- 70 test dell'invio verdi anche con le 6 variabili esportate: GAS_CRM_WHATSAPP_AUTO=1, ORE, PAUSA, INVII_PER_LOTTO, LOTTO_MINUTI, NUMERO_PROVA=abc.
- Wall of Shame: nessuno slicing della history, nessun tool simulato (il diff non tocca il kernel).

### Elementi del diff esaminati

- `modules/crm/invio.py:107` — gestore `on error messaggio number numero` del primo `try`: rilancia 7001/7003/7004 col loro numero, ogni altro errore diventa 7098.
  - Rischio: un errore dopo il tasto segnato come «sicuro», cioè doppio invio.
  - Esito **ok**. `key code 36` è dopo `end try`, nel suo `try` (7099). Offset dello script (1346 caratteri, tutto ASCII): l'unico codice corto che può essere un indice è 1002, e cade dentro la parola `number` (1000-1006). Nessun token ci comincia o ci finisce; 1719, 1743, 700x, 7098 e 7099 sono impossibili.
  - Mutanti uccisi: 7004 non rilanciato, tasto dentro il primo try, 7098 rilanciato col numero originale.
- `modules/crm/invio.py:368` — ramo 7098 nella classificazione.
  - Rischio: ordine dei rami.
  - Esito **ok**. Viene dopo il controllo 7099, che resta sempre incerto, e dopo i rami sicuri; con rc<0 resta incerto (R-1095CRM-2). Un -1743 rilanciato come 7098 perde il numero, ma finisce comunque in un ramo sicuro (permesso o 7098), ed è corretto perché è prima del tasto.
  - Mutanti uccisi: ramo tolto, 7098 controllato prima di 7099.
- `modules/crm/store.py:1390` — l'UPDATE della riga sta dentro la transazione del ripristino; con rowcount ≠ 1 la transazione si annulla.
  - Rischio: riga e proposta che si contraddicono.
  - Esito **ok**. Lo prova test_ripristino_atomico_con_la_riga (`tests/test_unit_crm.py:5891`). Mutanti uccisi: rowcount ignorato, ripristino senza riga.
- `modules/crm/store.py:1374` — taglio preventivo a 300 caratteri della nota.
  - Rischio: una nota lunga fa fallire il ripristino e la proposta resta «inviata» per sempre anche se di sicuro non è partita.
  - Esito **ok**. La nota più lunga possibile è di 230 caratteri, quindi il mutante che toglie il taglio (vivo) è equivalente: è solo una difesa.
- `modules/crm/invio.py:691` — chiamata con `riga_lista` e flag `ripristinata`; se il ripristino non riesce, la riga si segna a parte.
  - Rischio: riga segnata due volte o mai.
  - Esito **ok**. Ucciso il mutante «ripristinata=True anche sul fallimento». Se falliscono sia il ripristino sia la riga, il giro dopo segna «esito sconosciuto» e non rimanda il messaggio.
- `modules/crm/invio.py:797` — `_nota_non_ripristinata` sullo stato vero della proposta.
  - Rischio: note che dicono il contrario dello stato o dell'avviso finale.
  - Esito **ok**. Sonda «STOP dalla dashboard mentre la chat è aperta»: la proposta passa a «rifiutata», la riga va in «errore» con «ora «rifiutata»… cancellalo e non mandarlo», e l'avviso della CLI è coerente («la lista #1 resta aperta…»).
  - Sonda lunghezze (3 errori del ripristino × 3 motivi × 3 stati): l'istruzione resta sempre entro i 300 caratteri della riga e non compare mai «a mano».
  - Mutanti uccisi: avvisi non tolti, rami «inviata»/altro stato scambiati, lettura rotta trattata come «inviata», nota non riscritta.
  - Residuo noto, nessuna riserva nuova: nel ramo «inviata», se l'operatore cancella il testo, il CRM conta come mandato un messaggio mai partito. La nota lo dice onestamente; serve un doppio guasto del DB; nessun doppio invio.
- `modules/crm/invio.py:712` — `finita = True` e «lista #N chiusa».
  - Esito **ok**. Mutanti uccisi: finita non messa, «chiusa» non detto.
- `modules/crm/invio.py:839` e `modules/crm/invio.py:822` — controllo della prova sul numero normalizzato di GAS_CRM_NUMERO_PROVA, con `from None`.
  - Esito **ok**. Mutanti uccisi: controllo tolto, numero non normalizzato, controllo anche a invio spento, controllo anche con lo stop acceso, numero non valido trattato come vuoto.
  - Sonda della CLI con invio acceso: senza numero → errore che nomina la variabile; «abc» → errore che nomina la variabile; «3331234567» contro «+39 333 1234567» → combaciano. Contesto: `modules/crm/__main__.py:627` normalizza `--telefono` allo stesso modo.
- `reports/crm/guida.md:64` («Caso raro: … segui quello che dice la riga») e `reports/crm/guida.md:154` (riga della tabella GAS_CRM_NUMERO_PROVA) — esito **ok**.
- Contesto, non nel diff: `modules/crm/store.py:1564` (annulla_lista non tocca le righe, quindi il ripristino non fallisce per un «Non va bene») e `modules/crm/store.py:80` (inviata → da_approvare non è una transizione ammessa).

### Mutanti
22 in tutto, su una copia dell'indice in /tmp/claude-0/s/489192101350/scratchpad/copia1100: 19 uccisi, 3 vivi.
- M6: viene tolto solo BOZZA_DA_CANCELLARE; BOZZA_FORSE non è provato.
- M17: «lista non chiusa» non detto.
- M21: niente taglio a 300; equivalente.

### Riserve (tutte COSMETICHE)
- **R-1100CRM-1 COSMETICA** (forma):
  - la docstring di ripristina_non_inviata è ancora a 128 colonne (`modules/crm/store.py:1368`): R-1099CRM-2 era dichiarata chiusa con «docstring a capo», ma questa riga non è cambiata;
  - la docstring del modulo è a 115 colonne (`modules/crm/invio.py:12`);
  - la docstring di `tests/test_unit_crm.py:6044` dice ancora «(STOP, «Non va bene»)», ma «Non va bene» non cambia lo stato della proposta;
  - nella nota del ramo «altro stato» «Invio NON premuto» compare due volte (inizio e motivo).
- **R-1100CRM-2 COSMETICA**:
  - M6 e M17 vivi (mancano due test su rami rari);
  - ipotesi non verificata: un errore AppleScript senza testo potrebbe lasciare `messaggio` non definita, e il gestore stesso fallirebbe (-2753) fuori dai try. Finirebbe in «incerto», cioè la proposta resta «inviata» anche se Invio non è stato premuto: direzione sicura, quasi impossibile (tutti gli errori lanciati hanno un testo);
  - in `_nota_non_ripristinata` la lettura fallita non è loggata; il fatto arriva comunque nel log dentro la nota.

### Rischio escluso
Non ho eseguito né compilato lo script AppleScript su macOS: nel container non c'è osascript, e non ho lanciato comandi sul Mac per non far comparire all'operatore altre richieste di permesso. La compilazione con `osacompile` (script dell'invio e del permesso) e la lettura di HIDIdleTime le dichiara l'agente; io non le ho verificate. Non verificati neanche il contenuto di `messaggio` per un errore senza testo e il comportamento reale di WhatsApp. Ho lanciato solo i test CRM, non la suite completa: il diff tocca solo modules/crm e il suo test.

### Memoria
Ho aggiunto la riga contatore #1100-CRM e una lezione: rimisurare con awk la riga citata nelle riserve di forma dichiarate chiuse. File: /home/user/Gas/.claude/agents/memoria_revisore.md. Commit d43eb9b7 con `scripts/commit_memoria_revisore.sh`: contiene solo quel file, i 4 file staged sono intatti e l'hash è invariato.

Per il gate: dopo questo verdetto, `bash scripts/segna_review_ok.sh` sul diff con sha256 fdbb5aa0…; le riserve R-1100CRM-1 e -2 (COSMETICHE) vanno tracciate in reports/stato_progetto.md.

## §5 DELTA TEST DEL MOTORE

- `tests/test_unit_crm.py`: 316 → 321 passati (5 nuovi, 3 aggiornati; canale WhatsApp sempre finto). Il file intero passa anche con le variabili dell'invio esportate, compresa `GAS_CRM_NUMERO_PROVA`.
- `tests/test_unit_kernel.py` (nessuna modifica, lanciato per controllo): vedi `reports/ultimo_report.md`.
- Nessuna modifica a `gas.py`.

## §6 STATO CI

Run sul branch alla scrittura (`gh api actions/runs?branch=claude/nifty-galileo-3k7kbm`, le ultime 3):

```
51632519006 CI c22b2f40 completed success
51627583575 verifica-bot eccfbe8f completed success
51627580770 CI eccfbe8f completed success
```

c22b2f40 è la base della sessione (main dopo la #554, branch ripartito da lì): CI success.
Check-runs su eccfbe8f (testa della #554 al merge): `unit-suite`, `handoff-check`, `verifica-bot` success (bot APPROVATO CON RISERVE, pullrequestreview-6498920651).

Mappatura dei commit:
- 8c972bcd, 7045b78c, d43eb9b7 (memoria del revisore), 1653d18a (codice): nessuna run su questi SHA (la run del push testerà solo la testa, cioè il commit di fine-task che contiene questo handoff).
- Commit di fine-task (questo handoff): run non ancora disponibile alla scrittura dell'handoff.

## §7 RISERVE APERTE

- Bot sulla #554 su eccfbe8f (pullrequestreview-6498920651): V-1 BASSA e V-2 COSMETICA chiuse in questa PR.
- Quarta verifica esterna sulla #554 su eccfbe8f (https://github.com/Gasss23/Gas/pull/554#issuecomment-8040711997): V-1 BASSA e V-2 COSMETICA chiuse in questa PR; il nome con cui System Events vede WhatsApp (possibile carattere invisibile U+200E) resta da controllare alla prima prova (direzione sicura: Invio non parte).
- Revisore: R-1095CRM-1, R-1096CRM-3 (parte di sostanza), R-1098CRM-1 BASSA e R-1098CRM-2 COSMETICA chiuse in questa PR; R-1099CRM-1 chiusa prima di #1100-CRM (R-1099CRM-2 in parte: una docstring resta lunga, ripresa in R-1100CRM-1). Aperte, COSMETICHE: R-1100CRM-1 (forma: docstring lunghe, una docstring di test che cita il «Non va bene», «Invio NON premuto» ripetuto) e R-1100CRM-2 (due rami rari senza test, errore AppleScript senza testo: direzione sicura, lettura fallita non loggata a parte), tracciate in `reports/stato_progetto.md`.
- Limite dichiarato: comportamento reale di WhatsApp per Mac, AppleScript e `caffeinate` non provato; lo script di Invio e quello del permesso compilano sul Mac (`osacompile`, 24-12 sera, solo compilati) ma non sono mai stati eseguiti.
- Nota sull'handoff della #554 (già su main): i verdetti #1090…#1093-CRM vi comparivano due volte (incollati di nuovo dal costruttore). Questo handoff lo sostituisce; la storia sta in git.
- Restano quelle nello stato (V-1 BASSA della #550 in attesa della PR di CLAUDE.md, R-1068CRM-1, R-1069CRM-1/2, V-1 BASSA e V-3 COSMETICA del bot sulla #533, V-2 COSMETICA della #493: stato oltre le 100 righe).

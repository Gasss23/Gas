# HANDOFF — Dossier di fine sessione

**Sessione:** 2026-12-24 notte — lista da approvare e invio automatico gratuito da WhatsApp sul Mac (canale C), testi approvati nel CRM (chat CRM)

---

## §0 DECISIONI UMANE RICHIESTE

1. Merge della PR #554 (https://github.com/Gasss23/Gas/pull/554) secondo CLAUDE.md §10.
2. **Accettazione scritta del rischio della C** (blocco del numero di sempre) prima del primo invio vero (decisione 40): fino ad allora `GAS_CRM_WHATSAPP_AUTO` resta non impostato e non parte niente.
3. **Controllo dell'esperto** sulla frase «si sta rivelando veramente molto interessante» del testo 3 (decisione 39).
4. **Backup delle chat di WhatsApp** sull'iPhone attivo prima della prova.
5. **Permesso Accessibilità** sul Mac e prova `invio-prova` a invio spento sul numero dell'operatore e su un numero finto `+39000…` (dopo il pull; la lancia la chat CRM).
6. **Clienti con consenso nel CRM**: senza consenso segnato un cliente non entra nella lista.
7. **Merge della PR con la riga di CLAUDE.md** (decisione 41), da aprire dopo questa: tocca la macchina del bot, decide l'operatore.

---

## §1 SCOPE & ESITO FETTE

- **Fetta 1 — Testi approvati nel CRM** (decisioni 37 e 39; V-3 della #551): `FATTA`.
- **Fetta 2 — Lista da approvare** (decisioni 29, 32, 33): `FATTA`.
- **Fetta 3 — Invio automatico gratuito dal Mac, canale C** (decisione 40): `FATTA` nel codice e nei test; prova sul Mac vero `DEFERITA` — servono accettazione scritta, controllo dell'esperto, backup e permesso Accessibilità.
- **Fetta 4 — Bottoni «Va bene / Non va bene / Modifica» su Telegram**: `DEFERITA` — zona di M1 (decisione 32); il CRM ha già `lista-approva`, `lista-annulla`, `lista-togli`.
- **Fetta 5 — Note cosmetiche della #553**: V-2 corretta, V-3 superata: `FATTA`.
- **Fetta 6 — Riga di CLAUDE.md §3** (decisione 41): `DEFERITA` — va in una PR a parte che mergia l'operatore (macchina del bot).

---

## §2 GIT DIFF --STAT (sessione)

```
 .claude/agents/memoria_revisore.md      |   6 +
 modules/crm/__main__.py                 | 116 +++++
 modules/crm/invio.py                    | 433 ++++++++++++++++
 modules/crm/messaggi.py                 |  61 ++-
 modules/crm/motore.py                   |  20 +-
 modules/crm/store.py                    | 199 +++++++-
 reports/crm/decisioni.md                |   2 +-
 reports/crm/guida.md                    |  16 +-
 reports/crm/proposta_whatsapp_upsell.md |   4 +-
 reports/diff_sessione.md                |  19 +-
 reports/handoff.md                      | n/d
 reports/stato_progetto.md               |  11 +-
 reports/ultimo_report.md                |  34 +-
 tests/test_unit_crm.py                  | 528 +++++++++++++++++++-
```

NB: regola «n/d» — il conteggio di `reports/handoff.md` non è misurabile al momento della scrittura; riga di totale tolta. Base: 2fa5eee3 (main dopo il merge della #553).

## §3 GIT LOG --ONELINE (sessione)

```
13e382a7 CRM: lista da approvare e invio automatico gratuito da WhatsApp sul Mac (canale C), testi approvati nel CRM
1d91a625 chore(revisore): memoria review #1089 — APPROVATO
c9050796 chore(revisore): memoria review #1088 — APPROVATO CON RISERVE
cbbf72fd chore(revisore): memoria review #1087 — APPROVATO CON RISERVE
```

NB: il commit di fine-task che contiene questo file non compare in questo log, per costruzione.

## §4 VERDETTO DEL REVISORE (per commit motore)

Commit nel perimetro: 13e382a7 (`modules/crm/`, `tests/test_unit_crm.py`). Tre giri del revisore sullo stesso diff staged, che cambiava a ogni correzione; il commit è il diff del terzo giro (hash 2db05f3e, marcatore di `scripts/segna_review_ok.sh`).

### Primo giro — review #1087-CRM (verdetto integrale)

## VERDETTO: APPROVATO CON RISERVE

Review #1087-CRM: diff staged su `claude/nifty-galileo-3k7kbm` (base main 2fa5eee3), 9 file, +1113/−35. Hash del diff staged 507e99eb (`scripts/hash_diff_staged.sh`), uguale prima e dopo il commit della memoria. Il worktree coincide con l'indice e `git diff --check` è pulito. I 269 test CRM passano. Il mutante «niente controllo della lista approvata» viene preso da 2 test.

Wall of Shame: nessuno slicing della storia (gli slice nel diff sono solo su stringhe) e nessun output di tool simulato. Il `CanaleFinto` dei test sostituisce un canale esterno, non simula un tool del modello.

Ho fatto tre sonde col canale finto (script in `/tmp/claude-0/s/489192101350/scratchpad/sonda_invio.py`); da lì vengono i finding 1, 2 e 3.

**Elementi esaminati**
- `modules/crm/invio.py:57`: lo script AppleScript è costante e preme Invio solo se WhatsApp è in primo piano. Rischio esaminato: iniezione nello script. Esito: ok.
- `modules/crm/invio.py:157`: telefono validato con `\+[0-9]{8,15}`, testo passato con `quote(safe='')` e comando `open` lanciato come lista, senza shell. Il test prova `& ? \n`. Rischio esaminato: iniezione nell'URL. Esito: ok (punto c).
- `modules/crm/invio.py:281`: all'avvio controlla che la lista sia approvata e che l'interruttore sia acceso. Esito: ok all'avvio, riserva durante il ciclo (R-1).
- `modules/crm/invio.py:311`: impronta del testo e modello vengono letti fuori dalla transizione, mentre l'invio usa `nuova["messaggio"]` (riga 333). Esito: riserva (R-3).
- `modules/crm/invio.py:139`: il comando di default usa `subprocess.run(timeout=60)`, ma il canale controlla solo il codice di uscita. Esito: riserva (R-2).
- `modules/crm/store.py:1330` e `modules/crm/store.py:1364`: il modello si azzera quando il testo cambia. Ho controllato che le uniche scritture di `messaggio` siano queste due; la riscrittura con Opus passa da `aggiorna_messaggio` e parte solo a comando. Esito: ok.
- `modules/crm/store.py:1415`: crea_lista accetta solo proposte da approvare e lascia una sola lista da approvare (indice unico a `modules/crm/store.py:348`), il tutto dentro `BEGIN IMMEDIATE`. Esito: ok.
- `modules/crm/motore.py:345`: `profitto_cross` è uguale a `rif_profitto`, cioè la somma di tutte le posizioni del cliente nel mese (contesto: `modules/crm/analisi.py:236`). I tre testi non hanno segnaposti di servizio; il testo neutro nomina il servizio ma senza cifre e resta fuori dalla lista. Non torna il bug «profitto di un altro servizio sotto un nome». Esito: ok.
- `modules/crm/messaggi.py:93`: tra i modelli approvati ci sono solo i tre cross_sell «d39»; le proposte vecchie (modello NULL) restano escluse. Esito: ok.
- `modules/crm/__main__.py:567`: il comando annulla e stampa «non parte nessun messaggio», cosa che non è vera mentre un invio è in corso. Esito: riserva (R-1).
- `tests/test_unit_crm.py:4830`: i test dell'invio dipendono dalla fascia oraria di default. Esito: riserva (R-4).

**Finding**
- **R-1087CRM-1 (MEDIA)**: `invia_lista` legge lo stato della lista solo all'avvio (`modules/crm/invio.py:294`), ma `annulla_lista` (`modules/crm/store.py:1499`) accetta anche una lista già «approvata». La sonda conferma: dopo un «Non va bene» dato mentre l'invio è in corso partono altri 2 messaggi. Poi `chiudi_lista` solleva un errore e il riassunto del giro si perde. Questo smentisce il punto (a) e la riga 11 della docstring. Correzione: rileggere lo stato della lista a ogni messaggio, insieme al file di stop.
- **R-1087CRM-2 (MEDIA)**: `TimeoutExpired` e `OSError` di subprocess non diventano `ErroreInvio` (`modules/crm/invio.py:158`, `modules/crm/invio.py:164`). `main` intercetta solo `ErroreCRM` (`modules/crm/__main__.py:717`), quindi esce un traceback. Caso realistico al primo invio: osascript resta in attesa del permesso di macOS. Sonda: la proposta resta «inviata», la riga senza esito, e al rilancio risulta «saltata» invece di «errore», contro le righe 18-19 della docstring. Va gestito anche l'`OSError` di `accendi_stop` e `spegni_stop` (punto d).
- **R-1087CRM-3 (BASSA)**: se il testo cambia tra il controllo dell'impronta e la transizione, parte il testo non approvato. La sonda lo conferma iniettando la modifica in quella finestra, che nella realtà dura pochi millisecondi. Correzione completa: dopo la transizione confrontare impronta e modello di `nuova` prima di premere Invio (punto b).
- **R-1087CRM-4 (BASSA, recidiva della lezione del 2026-12-18)**: con `GAS_CRM_INVIO_ORE=11-20` esportato falliscono 4 test (provato). Anche `GAS_CRM_WHATSAPP_AUTO` e `GAS_CRM_INVIO_PAUSA` non sono neutralizzati. Va aggiunta una fixture autouse in `tests/test_unit_crm.py`, che è zona CRM; `tests/conftest.py` è condiviso con le altre chat.
- **R-1087CRM-5 (BASSA)**: la frase «Invio premuto sulla chat giusta» (`modules/crm/invio.py:24` e `guida.md`) non è verificata da niente. Con un numero che non è su WhatsApp, Invio chiude l'avviso e la riga risulta «inviata» anche se non è partito nulla; la prova sul numero dell'operatore non può mostrarlo. Inoltre il formato del numero si controlla solo dopo la transizione (`modules/crm/invio.py:154`). Proposta: provare anche un numero demo `+39000…` e validare il numero prima della transizione.
- **R-1087CRM-6 (BASSA, documenti)**: la decisione 39 chiede il «controllo dell'esperto prima dell'uso» sulla frase del testo 3. Quel testo è già tra i modelli approvati, ma la condizione non compare tra quelle per accendere l'invio, né in guida §5 né in «Da fare».
- **R-1087CRM-7 (COSMETICA)**: la docstring di `modules/crm/messaggi.py:10` dice ancora «il livello 3 è più DIRETTO (chiede una chiamata)», ma il nuovo livello 3 è il più morbido. Inoltre `invio-prova` ignora il file di stop.

Punto (e): la lista mostra solo nome, tipo e servizio, senza telefoni, cifre o testo (provato dai test). Le note e il log non contengono numeri e nel diff dei documenti non ci sono cifre dei deal. Ok.

Punto (f): il diff tocca solo `modules/crm/*`, `tests/test_unit_crm.py` e `reports/crm/*`; niente Telegram, gate, kernel o `conftest.py`. Ok.

Nessuna strada automatica fuori da `lista-invia`: server, agente e bot non importano `invio`. Con l'interruttore spento non parte nulla, quindi il merge in sé non comporta rischi immediati. R-1 e R-2 vanno però chiuse prima di mettere `GAS_CRM_WHATSAPP_AUTO=1`, meglio in questa stessa PR: sono poche righe ciascuna, ma cambiano il diff e serve una nuova review. Finché restano aperte due MEDIA, per la regola del merge autonomo esteso serve il «mergia» dell'operatore.

**Rischi esclusi (non verificati)**
- Comportamento reale di WhatsApp per Mac: apertura dell'URL `whatsapp://send`, avviso per un numero non su WhatsApp, permessi Accessibilità/Automazione, nome del processo «WhatsApp». Non riproducibile in questo container Linux e non ho lanciato nulla sul Mac.
- Conformità legale e commerciale dei testi approvati («si sta rivelando veramente molto interessante»): è una scelta dell'operatore, con controllo dell'esperto previsto dalla decisione 39.
- Il caso del limite di 200 messaggi per lista.

File rilevanti:
- `/home/user/Gas/modules/crm/invio.py`
- `/home/user/Gas/modules/crm/store.py`
- `/home/user/Gas/modules/crm/motore.py`
- `/home/user/Gas/modules/crm/messaggi.py`
- `/home/user/Gas/modules/crm/__main__.py`
- `/home/user/Gas/tests/test_unit_crm.py`
- `/home/user/Gas/.claude/agents/memoria_revisore.md`: riga contatore #1087-CRM e due lezioni, committate in cbbf72fd con `scripts/commit_memoria_revisore.sh`.

### Secondo giro — review #1088-CRM (verdetto integrale)

## VERDETTO: APPROVATO CON RISERVE

Secondo giro della review #1087-CRM; nella memoria del revisore è la riga contatore **#1088-CRM**. Diff staged sullo stesso ramo, 9 file, +1289/−40. L'hash del diff staged è nuovo: a737f76b (`scripts/hash_diff_staged.sh`), uguale prima e dopo il commit della memoria. Il worktree coincide con l'indice e `git diff --check` è pulito.

I 275 test CRM passano. I 28 test dell'invio passano anche con le cinque variabili dell'invio esportate (fascia 11-20, pausa 60-90, interruttore acceso, lotto 1, 600 minuti). Le tre sonde del primo giro, rilanciate sul nuovo codice, danno ora l'esito giusto.

Wall of Shame: nessuno slicing della storia e nessun output di tool simulato. Zona: gli stessi 9 file CRM, niente Telegram, gate, kernel o `conftest.py`.

**Elementi esaminati**
- `modules/crm/invio.py:323`: rilegge lo stato della lista prima di ogni messaggio; una lista sparita o con errore di lettura ferma l'invio, cioè sbaglia dalla parte sicura. Sonda: dopo l'annullamento parte 0 messaggi. Mutante preso. **R-1 chiusa.**
- `modules/crm/invio.py:382`: se `chiudi_lista` fallisce, l'errore va nel risultato e il riassunto del giro resta. Esito: ok.
- `modules/crm/invio.py:168`: `_lancia` trasforma `TimeoutExpired`, `OSError` e `SubprocessError` in `ErroreInvio`. Sonda: riga «errore», invio fermo, nessun traceback; al rilancio quella riga non riparte. Mutante preso. **R-2 chiusa.** Anche `modules/crm/invio.py:116` (stop non scrivibile) dà un messaggio chiaro.
- `modules/crm/store.py:1299`: ricontrolla lo SHA-256 del testo dentro `BEGIN IMMEDIATE`, prima della `UPDATE` condizionata sullo stato. `aggiorna_messaggio` non può infilarsi in mezzo, e la proposta restituita contiene proprio il testo approvato. La sonda della race rifiuta il testo cambiato. Mutante preso. **R-3 chiusa nel codice.**
- `modules/crm/invio.py:359`: `invia_lista` passa davvero `impronta_attesa`. Il codice è giusto, ma nessun test lo prova (vedi R-1088CRM-1).
- `modules/crm/invio.py:349`: il numero si controlla prima della transizione. Il codice è giusto, ma il test non lo isola (vedi R-1088CRM-1).
- `tests/test_unit_crm.py:4692`: fixture autouse che toglie le cinque variabili; provata con le variabili esportate. **R-4 chiusa.**
- `modules/crm/__main__.py:570` e `modules/crm/__main__.py:608`: messaggio di annullamento corretto, e `invio-prova` riceve lo stato dello stop di emergenza. Insieme a `modules/crm/messaggi.py:12` (docstring sistemata): **R-7 chiusa.**
- `reports/crm/guida.md:64`: tre condizioni prima di accendere l'interruttore e limite riformulato. **R-5 e R-6 chiuse.** La riga in «Da fare sul Mac» arriva col commit dei report, che è fuori dal perimetro di review.

**Finding**
- **R-1088CRM-1 (BASSA)**: due mutanti sopravvivono, perché i test non isolano due delle correzioni.
  - «`invia_lista` non passa `impronta_attesa`»: il test `tests/test_unit_crm.py:5059` lavora solo sullo store; manca un test come la sonda, che cambia il testo dentro la transizione e controlla che il canale non mandi nulla.
  - «Niente controllo del numero prima della transizione»: `tests/test_unit_crm.py:5074` toglie il numero, ma quel caso lo store lo rifiutava già, con un messaggio che contiene anche lui «numero». Il caso che solo il controllo nuovo prende è un numero non vuoto in formato sbagliato, da scrivere direttamente nel DB con sqlite3.

  Il codice è corretto: rischiano solo i refactor futuri.
- **R-1088CRM-2 (COSMETICA)**: `reports/crm/guida.md:64` dà per fatto che «Invio lo chiude, non parte niente», ma la prova a invio spento non preme Invio, quindi non può confermarlo. Basta scriverlo come comportamento atteso, da verificare alla prima prova con l'invio acceso sul numero finto `+39000…`.

Restano solo note BASSA e COSMETICA: vanno tracciate in `reports/stato_progetto.md`. Con interruttore spento di default e lo stop di emergenza funzionante, il merge non comporta rischi.

**Rischi esclusi (non verificati)**
- Comportamento reale di WhatsApp per Mac e dei permessi di macOS (Accessibilità/Automazione, nome del processo, avviso per un numero non su WhatsApp): non riproducibile in questo container Linux, e non ho lanciato niente sul Mac.
- Conformità dei testi approvati: è una decisione dell'operatore, col controllo dell'esperto ora tra le condizioni di accensione.
- Il caso di `Path.exists()` che solleva `PermissionError` sul file di stop: un errore lì blocca l'invio, quindi sbaglia dalla parte sicura.

File rilevanti:
- `/home/user/Gas/modules/crm/invio.py`
- `/home/user/Gas/modules/crm/store.py`
- `/home/user/Gas/modules/crm/__main__.py`
- `/home/user/Gas/tests/test_unit_crm.py`
- `/home/user/Gas/reports/crm/guida.md`
- `/home/user/Gas/.claude/agents/memoria_revisore.md`: riga #1088-CRM e una lezione, committate in c9050796.
- `/tmp/claude-0/s/489192101350/scratchpad/sonda_invio.py` e `/tmp/claude-0/s/489192101350/scratchpad/mutanti.py`: sonde e mutanti usati.

### Terzo giro — review #1089-CRM (verdetto integrale)

## VERDETTO: APPROVATO

Terzo giro della review #1087-CRM; nella memoria del revisore è la riga contatore **#1089-CRM**. Diff staged sullo stesso ramo, 9 file, +1339/−40. L'hash del diff staged è 2db05f3e (`scripts/hash_diff_staged.sh`), uguale prima e dopo il commit della memoria. Il worktree coincide con l'indice e `git diff --check` è pulito.

Ho confrontato l'indice con quello del secondo giro. Cambiano solo due test nuovi in fondo a `tests/test_unit_crm.py`, la docstring di `modules/crm/invio.py` e la guida §5. Il codice eseguibile è identico a quello già approvato nel secondo giro.

I 277 test CRM passano. I 30 test dell'invio passano anche con le cinque variabili dell'invio esportate. Wall of Shame: nessuno slicing della storia e nessun output di tool simulato. Zona: solo file CRM.

**Elementi esaminati**
- `tests/test_unit_crm.py:5148`: il test cambia il testo con sqlite3 dentro la transizione, senza azzerare il modello. Così l'unica barriera rimasta è `impronta_attesa`, che `invia_lista` passa allo store. Il canale non manda il testo cambiato, la riga risulta saltata e la proposta resta «da approvare». Rischio esaminato: test che passa anche senza la correzione. Il mutante «`invia_lista` non passa l'impronta» ora viene preso. Esito: ok.
- `tests/test_unit_crm.py:5176`: il telefono `3331234567` viene scritto direttamente nel DB, quindi non è vuoto ma ha il formato sbagliato. Lo store lo accetterebbe; lo prende solo il pre-controllo di `modules/crm/invio.py:349`. Il test controlla il motivo esatto e i numeri effettivamente mandati. Il mutante «niente controllo del numero prima della transizione» ora viene preso. Esito: ok.
- I cinque mutanti del secondo giro (rilettura della lista, impronta nello store, numero prima della transizione, timeout di osascript, impronta passata da `invia_lista`) li ho rilanciati su una copia dell'indice: vengono presi tutti. **R-1088CRM-1 chiusa.**
- `modules/crm/invio.py:29` e `reports/crm/guida.md:64`: ora dicono che «ci si aspetta» che Invio chiuda l'avviso del numero non su WhatsApp, e che va verificato alla prima prova con l'invio acceso sul numero finto. **R-1088CRM-2 chiusa.**

Nessun finding aperto in questo giro. Le riserve dei giri precedenti sono chiuse. Resta da fare solo la riga in «Da fare sul Mac» con le tre condizioni prima di mettere `GAS_CRM_WHATSAPP_AUTO=1`, da aggiungere col commit dei report.

**Rischi esclusi (non verificati)**
- Comportamento reale di WhatsApp per Mac e dei permessi di macOS (apertura dell'URL, avviso per un numero non su WhatsApp, Accessibilità/Automazione): non riproducibile in questo container Linux, e non ho lanciato niente sul Mac. Lo verificherà la prima prova prevista dalla guida.
- Non ho rilanciato le tre sonde del secondo giro: il codice eseguibile è identico a quello su cui avevano dato l'esito giusto.

File rilevanti:
- `/home/user/Gas/tests/test_unit_crm.py`
- `/home/user/Gas/modules/crm/invio.py`
- `/home/user/Gas/reports/crm/guida.md`
- `/home/user/Gas/.claude/agents/memoria_revisore.md`: riga #1089-CRM, committata in 1d91a625.
- `/tmp/claude-0/s/489192101350/scratchpad/mutanti.py`: i mutanti usati.

## §5 DELTA TEST DEL MOTORE

- `tests/test_unit_crm.py`: 253 → 277 passati (3 test aggiornati ai testi nuovi, 24 nuovi; canale WhatsApp sempre finto). Ultima esecuzione: `277 passed in 58.50s`.
- `tests/test_unit_kernel.py` (nessuna modifica, lanciato per controllo): `=== RIEPILOGO: 1445 PASS, 0 FAIL ===`.
- Nessuna modifica a `gas.py`.

## §6 STATO CI

Run sui commit della sessione alla scrittura (check-runs via API):

- 13e382a7 (push del commit del CRM, testa del branch al primo push): `unit-suite` in corso; `handoff-check` failure (atteso: l'handoff di quel commit era ancora quello della #553, lo sostituisce questo commit di fine-task); `esito`, `verifica`, `smista` skipped (etichetta `verifica` non ancora messa).
- cbbf72fd, c9050796, 1d91a625 (memoria del revisore): nessuna run su questi SHA (pushati insieme a 13e382a7, la run testa solo la testa).
- Commit di fine-task (questo handoff): run non ancora disponibile alla scrittura dell'handoff.

## §7 RISERVE APERTE

- Review #1087-CRM: nessuna riserva aperta (primo e secondo giro corretti, terzo giro APPROVATO senza finding).
- Bot sulla #553 su 0d4e18dc: V-2 COSMETICA corretta in questa PR; V-3 COSMETICA superata.
- Limite dichiarato (non una riserva del revisore): comportamento reale di WhatsApp per Mac non provato; «inviata» = Invio premuto con WhatsApp in primo piano.
- Restano quelle nello stato (V-1 BASSA della #550 in attesa della PR di CLAUDE.md, V-1 BASSA della #539 sull'handoff di allora, R-1068CRM-1, R-1069CRM-1/2, V-1 BASSA e V-3 COSMETICA del bot sulla #533, V-2 COSMETICA della #493: stato oltre le 100 righe).

# HANDOFF — Dossier di fine sessione

**Sessione:** 2026-12-24 — lista da approvare e invio automatico gratuito da WhatsApp sul Mac (canale C), testi approvati nel CRM, correzioni dopo bot e verifica esterna sulla PR #554 (chat CRM)

---

## §0 DECISIONI UMANE RICHIESTE

1. Merge della PR #554 (https://github.com/Gasss23/Gas/pull/554) secondo CLAUDE.md §10, dopo il verdetto del bot e la quarta verifica esterna sulla testa nuova.
2. **Accettazione scritta del rischio della C** (blocco del numero di sempre) prima del primo invio vero (decisione 40): fino ad allora `GAS_CRM_WHATSAPP_AUTO` resta non impostato e non parte niente.
3. **Controllo dell'esperto** sulla frase «si sta rivelando veramente molto interessante» del testo 3 (decisione 39).
4. **Backup delle chat di WhatsApp** sull'iPhone attivo prima della prova.
5. **Permesso Accessibilità** sul Mac e prova `invio-prova` a invio spento sul numero dell'operatore e su un numero finto `+39000…` (dopo il pull; la lancia la chat CRM; dice anche se il permesso c'è).
6. **`--attendi` sì o no** (R-1092CRM-4): con `--attendi` il Mac resta sbloccato e acceso, con WhatsApp aperto, fino a 3 giorni; senza, l'invio si ferma al tetto.
7. **Durante l'invio il Mac non si usa** (R-1090CRM-1): un tasto o il mouse dopo l'apertura della chat fermano l'invio.
8. **Clienti con consenso nel CRM**: senza consenso segnato un cliente non entra nella lista.
9. **Merge della PR con la riga di CLAUDE.md** (decisione 41), da aprire dopo questa: tocca la macchina del bot, decide l'operatore.

---

## §1 SCOPE & ESITO FETTE

- **Fetta 1 — Testi approvati nel CRM** (decisioni 37 e 39; V-3 della #551): `FATTA`.
- **Fetta 2 — Lista da approvare** (decisioni 29, 32, 33): `FATTA`.
- **Fetta 3 — Invio automatico gratuito dal Mac, canale C** (decisione 40): `FATTA` nel codice e nei test; prova sul Mac vero `DEFERITA` — servono accettazione scritta, controllo dell'esperto, backup e permesso Accessibilità.
- **Fetta 4 — Correzioni dopo bot e verifica esterna su ec295668**: bot V-1 MEDIA (lucchetto) e V-2 COSMETICA; verifica esterna V-1, V-2, V-3 MEDIE, V-4, V-5 BASSE, V-6, V-7 COSMETICHE; riserve dei revisori #1090…#1093-CRM (tasti dell'operatore nel messaggio, schermo bloccato, liste scadute, una lista per persona, test): `FATTA`.
- **Fetta 4ter — Correzioni dopo bot e terza verifica esterna su fbb1a862**: errore sul tasto Invio ora incerto (solo 7001/7003/7004/permesso prima del tasto sono sicuri), lista chiusa con l'errore sull'ultima riga, bozza segnalata per ogni errore dopo l'apertura, prova senza parlare di proposte, `--max` ≥ 1: `FATTA`.
- **Fetta 4bis — Correzioni dopo bot e verifica esterna su 224589b4**: verifica V-1 MEDIA (= bot V-1 BASSA: proposta «inviata» per sempre quando Invio non parte → ora torna da approvare), V-2…V-5 BASSE (`ioreg` non decodificabile, lista chiusa senza righe, oltre 200 proposte, testo onesto sulla scansione), V-6 COSMETICA e bot V-3 (numeri e descrizione della PR); riserve di #1093-CRM: `FATTA`.
- **Fetta 5 — Bottoni «Va bene / Non va bene / Modifica» su Telegram**: `DEFERITA` — zona di M1 (decisione 32); il CRM ha già `lista-approva`, `lista-annulla`, `lista-togli`.
- **Fetta 6 — Note cosmetiche della #553**: V-2 corretta, V-3 superata: `FATTA`.
- **Fetta 7 — Riga di CLAUDE.md §3** (decisione 41): `DEFERITA` — va in una PR a parte che mergia l'operatore (macchina del bot).

---

## §2 GIT DIFF --STAT (sessione)

```
 .claude/agents/memoria_revisore.md      |   25 +++++++
 .gitignore                              |    2 +
 modules/crm/__main__.py                 |  136 +++++++++++++++++++++++++++++++++++++
 modules/crm/invio.py                    |  801 ++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++
 modules/crm/messaggi.py                 |   61 +++++++++++++----
 modules/crm/motore.py                   |   34 ++++++++--
 modules/crm/store.py                    |  248 ++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++---
 reports/bacheca.md                      |    1 +
 reports/crm/decisioni.md                |    2 +-
 reports/crm/guida.md                    |   16 ++++-
 reports/crm/proposta_whatsapp_upsell.md |    4 +-
 reports/diff_sessione.md                |   21 ++++--
 reports/handoff.md                      | n/d
 reports/stato_progetto.md               |   11 +--
 reports/ultimo_report.md                |   39 ++++++++---
 tests/test_unit_crm.py                  | 1312 +++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++--
```

NB: regola «n/d» — il conteggio di `reports/handoff.md` non è misurabile al momento della scrittura; riga di totale tolta. Base: 2fa5eee3 (main dopo il merge della #553).

## §3 GIT LOG --ONELINE (sessione)

```
8edcdfbb CRM invio: sicuri solo gli errori prima del tasto Invio, lista chiusa con l'errore sull'ultima riga, bozza sempre segnalata
89222f6f chore(revisore): memoria review #1097 — APPROVATO CON RISERVE
a2cddc8e chore(revisore): memoria review #1096 — APPROVATO CON RISERVE
fbb1a862 fine-task: report, handoff e stato del terzo giro della PR #554 (proposta di nuovo da approvare se Invio non parte)
a2b58cd5 CRM invio: se Invio di sicuro non è partito la proposta torna da approvare, mai «mandalo a mano»
9f7c9618 chore(revisore): memoria review #1095 — APPROVATO CON RISERVE
383b1566 chore(revisore): memoria review #1094 — APPROVATO CON RISERVE
224589b4 fine-task: report, handoff e stato delle correzioni dopo bot e verifica esterna sulla PR #554
1b31255f CRM invio: prima lettura della tastiera in Python, liste scadute annullate da sole, schermo controllato anche se ioreg non risponde
7bd806ef chore(revisore): memoria review #1093 — APPROVATO CON RISERVE
e3d13034 CRM invio: tastiera controllata due volte, schermo bloccato, caffeinate, una lista approvata per persona
23089c4e chore(revisore): memoria review #1092 — APPROVATO CON RISERVE
43ca3665 CRM invio: niente Invio se si usa il Mac, permesso provato prima, testi del mese passato fuori, --max sul totale
9a456d74 chore(revisore): memoria review #1091 — APPROVATO CON RISERVE
545d375f CRM invio: un solo invio alla volta (lucchetto flock), V-1 del bot sulla #554
3d1ca9d8 chore(revisore): memoria review #1090 — APPROVATO CON RISERVE
ec295668 fine-task: report, handoff e stato della fetta dell'invio C (PR #554)
13e382a7 CRM: lista da approvare e invio automatico gratuito da WhatsApp sul Mac (canale C), testi approvati nel CRM
1d91a625 chore(revisore): memoria review #1089 — APPROVATO
c9050796 chore(revisore): memoria review #1088 — APPROVATO CON RISERVE
cbbf72fd chore(revisore): memoria review #1087 — APPROVATO CON RISERVE
```

NB: il commit di fine-task che contiene questo file non compare in questo log, per costruzione.

## §4 VERDETTO DEL REVISORE (per commit motore)

Commit nel perimetro:
- 13e382a7 (primo commit della fetta): tre giri sullo stesso diff staged (#1087, #1088, #1089-CRM); il commit è il diff del terzo giro (hash 2db05f3e).
- 545d375f (lucchetto, V-1 del bot): review #1090-CRM.
- 43ca3665 (tastiera, permesso, testi del mese passato, `--max`, giro interrotto, `.gitignore`): review #1091-CRM (hash cf257d1f).
- e3d13034 (tastiera a due letture, schermo bloccato, `caffeinate`, una lista per persona): review #1092-CRM (hash e94b8252).
- 1b31255f (prima lettura in Python, liste scadute annullate, controllo dello schermo che si ferma se `ioreg` non risponde): review #1093-CRM (hash 18a18d1b).
- a2b58cd5 (proposta di nuovo da approvare se Invio non è partito, finding della seconda verifica esterna e del bot, riserve di #1093-CRM e di #1094-CRM, tra cui il «mandalo a mano» che avrebbe portato a un doppio invio): due giri sullo stesso diff staged, #1094-CRM e #1095-CRM; il commit a2b58cd5 è il diff del secondo (hash 652c04a2).
- 8edcdfbb (solo gli errori riconosciuti prima del tasto sono «sicuri», lista chiusa con l'errore sull'ultima riga, bozza sempre segnalata, `--max` ≥ 1, errore sul tasto Invio sempre incerto): due giri sullo stesso diff staged, #1096-CRM e #1097-CRM; il commit è il diff del secondo (hash 423e56dd).
Ogni commit è il diff staged revisionato (marcatore di `scripts/segna_review_ok.sh`).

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

### Quarto giro — review #1090-CRM (verdetto integrale)

## VERDETTO: APPROVATO CON RISERVE

Review **#1090-CRM**: correzione della V-1 MEDIA del bot sulla PR #554, cioè due `lista-invia` lanciati insieme. Diff staged su ec295668, 4 file, +169/−12. Hash del diff staged 8c2f7eee (`scripts/hash_diff_staged.sh`), uguale prima e dopo il commit della memoria. Il worktree coincide con l'indice e `git diff --check` è pulito.

I 281 test CRM passano. Ho provato sei mutanti su una copia dell'indice e vengono presi tutti:
- `invia_lista` senza lucchetto;
- `invia_lista_fino_in_fondo` senza lucchetto;
- `invio-prova` senza lucchetto;
- lucchetto condiviso (`LOCK_SH`) invece che esclusivo;
- tolto il `try` intorno a `segna_riga_lista`;
- `_fino_in_fondo` che richiama `invia_lista`, cioè riprende il lucchetto che ha già.

Wall of Shame: nessuno slicing della storia e nessun output di tool simulato. Zona: solo file CRM.

**Elementi esaminati**
- `modules/crm/invio.py:162`: `flock` esclusivo e non bloccante su un file aperto a parte. Il lucchetto vale anche tra due aperture nello stesso processo, sia su macOS sia su Linux, e il sistema lo toglie se il processo muore. Lo conferma il test con un processo figlio vero, `tests/test_unit_crm.py:5219`. Il file è creato con permessi 0600; senza `fcntl` si ferma con `ErroreCRM`, mai con un crash. Esito: ok.
- `modules/crm/invio.py:341` e `modules/crm/invio.py:462`: `invia_lista` prende il lucchetto. `invia_lista_fino_in_fondo` lo tiene per tutta la durata, attese comprese, e chiama `_invia_lista` senza riprenderlo, quindi non si blocca da solo. `invio-stop` non prende il lucchetto e quindi funziona durante un invio: il processo con `--attendi` si ferma entro 10 minuti. Esito: ok. **La V-1 del bot è chiusa.**
- `modules/crm/invio.py:429`: se `segna_riga_lista(..., "inviata")` fallisce dopo un invio riuscito, l'errore va nel risultato, il messaggio è già contato e l'invio si ferma, senza crash. Esito: ok.
- `modules/crm/__main__.py:609`: `invio-prova` gira dentro il lucchetto; con un invio in corso esce con codice 1 e il messaggio «c'è già un invio in corso». Esito: ok.
- `modules/crm/invio.py:222` e `modules/crm/invio.py:75` (contesto: codice del primo giro, non toccato da questo diff): `open -a` e `activate` portano WhatsApp davanti circa 6+1 secondi prima di premere Invio. Esito: riserva, vedi R-1090CRM-1.

**Finding**
- **R-1090CRM-1 (MEDIA, codice del primo giro che mi era sfuggito nelle review #1087-#1089)**: a ogni messaggio WhatsApp passa davanti e resta col testo già scritto per circa 7 secondi. Se in quel momento l'operatore sta scrivendo sul Mac, magari in un'altra app, i suoi tasti finiscono nel messaggio al cliente, e Invio lo manda. Con `--attendi` l'invio dura ore sul suo computer di lavoro, quindi il caso è probabile. Il controllo «WhatsApp in primo piano» non lo impedisce, e la guida non ne parla.
  - Correzione proposta: subito prima di premere Invio, leggere da quanto tempo tastiera e mouse sono fermi (`HIDIdleTime` da `ioreg -c IOHIDSystem`). Se c'è stato input dopo l'apertura della chat, non premere Invio, segnare «errore» e fermarsi.
  - In più, nella guida: durante l'invio non usare il Mac.

  Il merge non comporta rischi immediati, perché l'interruttore resta spento. La riserva va però chiusa prima di mettere `GAS_CRM_WHATSAPP_AUTO=1`, ed è da aggiungere alle tre condizioni di accensione.
- **R-1090CRM-2 (BASSA)**: `.gas_crm_invio.lock` e `.gas_crm_invio_stop` nascono accanto al DB, che sul Mac sta nella radice del repo. `git check-ignore` non li copre: `.gitignore` ha solo `.gas_memory_crm*` e `.gas_crm_demo.db*`. Risultato: compaiono tra i file non tracciati e rischiano di finire in un `git add -A` nel repo pubblico. Il contenuto è innocuo (testo fisso o file vuoto). Basta aggiungere `.gas_crm_invio*` a `.gitignore`, che è un file condiviso: va detto in bacheca.

**Rischi esclusi (non verificati)**
- Comportamento reale di `flock`, di `open -a` e dell'attivazione di WhatsApp sul Mac: non ho eseguito nulla sul Mac. La semantica di `flock` è quella BSD, provata qui su Linux con un processo figlio vero.
- Interferenza con un clic manuale su un link wa.me dalla scheda durante un invio: rientra nel caso di R-1090CRM-1 e non l'ho sondata a parte.
- Non ho verificato la V-2 COSMETICA del bot (`diff_sessione`): sta nei report, fuori da questo diff.

File rilevanti:
- `/home/user/Gas/modules/crm/invio.py`
- `/home/user/Gas/modules/crm/__main__.py`
- `/home/user/Gas/tests/test_unit_crm.py`
- `/home/user/Gas/reports/crm/guida.md`
- `/home/user/Gas/.gitignore`: dove va la riga di R-1090CRM-2.
- `/home/user/Gas/.claude/agents/memoria_revisore.md`: riga #1090-CRM e due lezioni, committate in 3d1ca9d8.
- `/tmp/claude-0/s/489192101350/scratchpad/mutanti2.py`: i mutanti usati.

### Quinto giro — review #1091-CRM (verdetto integrale)

## VERDETTO: APPROVATO CON RISERVE

Review **#1091-CRM**: correzioni di R-1090CRM-1/-2 e dei finding V-2..V-6 della verifica esterna su ec295668. Diff staged su 545d375f, 5 file, +292/−20. Hash del diff staged cf257d1f (`scripts/hash_diff_staged.sh`), uguale prima e dopo il commit della memoria. Il worktree coincide con l'indice e `git diff --check` è pulito.

I 290 test CRM passano. I 46 test dell'invio passano anche con le cinque variabili dell'invio esportate. Ho provato 11 mutanti su una copia dell'indice: 9 vengono presi, 2 sopravvivono (vedi R-1091CRM-3).

Wall of Shame: nessuno slicing della storia e nessun output di tool simulato. Zona: file CRM più `.gitignore`, che è condiviso; la riga in bacheca la scrivi col commit dei report.

**Elementi esaminati**
- `modules/crm/invio.py:83`: lo script è costante e l'unico argomento è un intero (`str(int)`), quindi non c'è iniezione. Controlla nell'ordine:
  1. WhatsApp davanti (errore 7001);
  2. inattività letta da `HIDIdleTime` con `ioreg` e `awk` a percorso assoluto (errore 7003, `modules/crm/invio.py:92`);
  3. solo dopo, il tasto Invio.

  Se `ioreg` non risponde, la conversione in intero fallisce e Invio non viene premuto: sbaglia dalla parte sicura. Esito: ok, con riserva sui tempi (R-1091CRM-1).
- `modules/crm/invio.py:287`: il cronometro parte prima di `open`, e lo script riceve `int(secondi trascorsi)`. Esito: riserva (R-1091CRM-1).
- `modules/crm/invio.py:254` e `modules/crm/invio.py:430`: il permesso «Accessibilità» si prova leggendo i menu del Finder, senza premere nulla, prima di segnare qualsiasi proposta. Un timeout sulla richiesta di permesso di macOS diventa `ErroreCRM`. Il test conferma che senza permesso non si segna niente. **V-4 chiusa.**
- `modules/crm/invio.py:308` e `modules/crm/motore.py:449`: un testo di un mese passato resta fuori dalla lista e viene saltato all'invio. Il passo 2bis della scansione lo segna «superata» solo se ha un modello, quindi i testi riscritti e quelli di prima (modello NULL) restano. Dopo, `scansiona` ricarica la fotografia, così il passo 3 rifà la proposta nello stesso giro. **V-3 chiusa.**
- `modules/crm/invio.py:419`: l'ok sulla lista scade dopo 72 ore. Entrambi gli orologi sono «aware», quindi non c'è il `TypeError` tra date con e senza fuso; una data illeggibile vale come scaduta. Esito: ok.
- `modules/crm/invio.py:552`: con `--attendi`, `--max` vale sul totale, e c'è un secondo controllo a fine giro. Il codice è giusto. **V-2 chiusa** (test debole, R-1091CRM-3).
- `modules/crm/invio.py:456`: una riga senza esito con la proposta già «inviata» da questo canale diventa «errore: esito sconosciuto» e il giro continua, senza doppio invio. **V-5 chiusa** (nota cosmetica, R-1091CRM-4).
- `.gitignore:74`: `git check-ignore` conferma che `.gas_crm_invio*` copre sia il lucchetto sia lo stop. **R-1090CRM-2 e V-6 chiuse.**

**Finding**
- **R-1091CRM-1 (BASSA)**: il minimo passato allo script copre solo il tempo fino al lancio di osascript, troncato all'intero. Il controllo però avviene circa 1-2 secondi dopo: avvio di osascript più il `delay 1`. Così i tasti premuti nel primo secondo e mezzo dopo `open`, proprio mentre WhatsApp passa davanti, non vengono visti.
  - Caso tipico: l'operatore sta scrivendo, vede la finestra cambiare e si ferma. I due o tre caratteri finiti nella chat partono col messaggio.
  - Correzione di una riga: `premi_invio(math.ceil(elapsed) + 2)`, aggiornando il test che oggi si aspetta «7».
  - Da chiudere prima di accendere l'invio.
- **R-1091CRM-2 (BASSA, ipotesi non verificabile qui)**: con `--attendi` nessuno tocca il Mac per ore, quindi lo schermo si blocca da solo. Due esiti possibili, in entrambi i casi con una proposta «inviata» senza messaggio:
  - davanti risulta `loginwindow`: l'invio si ferma con 7001;
  - davanti risulta ancora WhatsApp: Invio va alla schermata di blocco e la riga risulta «inviata» anche se non è partito niente.

  La guida non ne parla. Proposta: lanciare l'invio sotto `caffeinate -d` (o farlo fare al comando stesso) e/o controllare lo schermo bloccato prima di segnare l'invio; in ogni caso scriverlo nella guida e provarlo alla prima prova.
- **R-1091CRM-3 (BASSA, test)**: due mutanti sopravvivono.
  - «`--max` non sottratto»: il test usa tetto 1 e max 2, e in quel caso il mutante si comporta uguale. Serve tetto 2, max 3 e 4 clienti.
  - «`approvata_il` illeggibile = valida»: il ramo difensivo non ha nessun test.

  Il codice è corretto: rischiano solo i refactor futuri.
- **R-1091CRM-4 (COSMETICA)**: `crea_lista` annulla solo le liste da approvare. Se due liste approvate contengono le stesse proposte, all'invio della seconda la nota dice «l'invio si era interrotto» per messaggi mandati in realtà dalla prima. Non c'è doppio invio.

Restano solo note BASSA e COSMETICA. R-1091CRM-1 e R-1091CRM-2 vanno chiuse, o almeno scritte, prima di mettere `GAS_CRM_WHATSAPP_AUTO=1`.

**Rischi esclusi (non verificati)**
- Esecuzione vera degli AppleScript e di `ioreg` su macOS: sintassi di `on run argv`, `HIDIdleTime` su Apple Silicon, se i tasti sintetici di System Events azzerano l'inattività, comportamento con lo schermo bloccato. Questo container è Linux e non ho lanciato nulla sul Mac.
- Il comportamento della scheda quando la scansione segna «superata» una proposta che l'operatore ha aperta in quel momento.

File rilevanti:
- `/home/user/Gas/modules/crm/invio.py`
- `/home/user/Gas/modules/crm/motore.py`
- `/home/user/Gas/tests/test_unit_crm.py`
- `/home/user/Gas/reports/crm/guida.md`
- `/home/user/Gas/.gitignore`
- `/home/user/Gas/.claude/agents/memoria_revisore.md`: riga #1091-CRM e due lezioni, committate in 9a456d74.
- `/tmp/claude-0/s/489192101350/scratchpad/mutanti3.py`: i mutanti usati.

### Sesto giro — review #1092-CRM (verdetto integrale)

## VERDETTO: APPROVATO CON RISERVE

Review #1092-CRM, sul diff staged di `claude/nifty-galileo-3k7kbm` (PR #554, base 43ca3665): 5 file, +198/−20. Lo sha256 del diff staged è `e94b8252`, uguale prima e dopo il commit della memoria. Indice e cartella di lavoro coincidono, salvo `reports/bacheca.md` e `reports/stato_progetto.md`, che non sono in staging. `diff --check` è pulito.

Ho letto CLAUDE.md (sez. 5 inclusa), `reports/stato_progetto.md` (le righe su #554 e «Da fare sul Mac») e la mia memoria. Nel diff non c'è slicing della history né output di tool simulato, e i guardrail del motore non vengono toccati.

**Test e prove fatte:**
- `tests/test_unit_crm.py`: 296 test verdi.
- 41 test dell'invio verdi con le variabili d'ambiente dell'invio esportate.
- Mutanti su una copia dell'indice: 6 su 8 vengono presi dai test.
  - Presi: «--max non sottratto», «ok illeggibile vale come valido», «niente esclusione delle liste», «schermo bloccato senza attesa», «controllo dello schermo in Python tolto», «controllo 7004 tolto dallo script».
  - Sopravvivono: i due confronti 7003 dello script (vedi R-1092CRM-3).

**Elementi esaminati:**
- `modules/crm/invio.py:86-104`: lo script di Invio legge due volte l'inattività in millesimi. Rischio esaminato: falsi allarmi.
  - Portare WhatsApp davanti (`open -a` o `activate`) non è un evento di tastiera o mouse.
  - `caffeinate` gira senza `-u`, quindi non dichiara attività dell'utente.
  - Il tasto Invio del messaggio precedente arriva almeno 20 secondi prima della partenza del successivo.
  - Senza nessun evento, la prima lettura vale almeno il tempo passato dalla partenza, quindi supera il minimo anche senza margine.
  - Il tetto 500000000 resta sotto il limite degli interi di AppleScript (536870911); una lettura vuota dà un errore, e quindi Invio non viene premuto.
  - Esito: ok, con riserva (R-1092CRM-2).
- `modules/crm/invio.py:524-532`: controllo dello schermo prima della transizione. Rischio esaminato: righe segnate a vuoto. Bloccato significa attesa (ritenta ogni 10 minuti, al massimo per 3 giorni); illeggibile significa stop; nessuna proposta cambia stato. Esito: ok.
- `modules/crm/invio.py:203-216` e `modules/crm/__main__.py:579`: `tieni_sveglio`. Rischio esaminato: crash fuori dal Mac. Parte solo su darwin, gli errori di avvio vanno nel log, e `-w <pid>` chiude `caffeinate` quando finisce il processo. Esito: ok, con riserva (R-1092CRM-4).
- `modules/crm/store.py:1474-1478` e `modules/crm/invio.py:369`: esclusione di chi è già in una lista approvata. Rischio esaminato: proposte bloccate per sempre. Esito: riserva (R-1092CRM-1).
- `tests/test_unit_crm.py:5329`: il test conta le letture dell'inattività, non i confronti. Esito: riserva (R-1092CRM-3).
- Contesto: `modules/crm/invio.py:467` (messaggio della lista scaduta).

**Finding:**

1. **R-1092CRM-1 (BASSA): la correzione di R-1091CRM-4 crea un vicolo cieco.** Dopo 72 ore una lista approvata resta nello stato «approvata». `invia_lista` dice «rifai la lista (lista-prepara)» (`modules/crm/invio.py:467`), ma `candidate` esclude tutte le sue proposte. L'ho provato con una sonda:
   ```
   PREPARA: nessun messaggio pronto per la lista (3 proposte escluse)
   ```
   Il messaggio non dice il motivo, e serve `lista-annulla`, che nessun messaggio nomina. Correzione: annullare la lista scaduta quando la si rileva, oppure escludere solo le liste approvate da meno di 72 ore, oppure almeno nominare `lista-annulla N` nel messaggio. È economica: la consiglio prima del merge.
2. **R-1092CRM-2 (BASSA): R-1091CRM-1 è ridotta ma non chiusa.** Un evento all'istante t_e viene preso solo se t_e > partenza + 200 ms + (avvio di osascript e ioreg). I tasti dei primi 0,3-0,7 secondi circa dopo la partenza non si vedono (prima erano circa 2 secondi). Il ritardo tra il cronometro e la prima lettura ricompare all'inizio, non alla fine. Il commento a `modules/crm/invio.py:327` lo dà invece per coperto. Per chiuderla: fare la prima lettura in Python, con il cronometro preso subito prima di ioreg, e passare quel valore allo script come base che non deve scendere. In alternativa correggere almeno il commento e la docstring (`modules/crm/invio.py:27`).
3. **R-1092CRM-3 (BASSA): i due confronti 7003 non sono coperti dai test.** Togliendo il primo (`modules/crm/invio.py:93`) o il secondo (`modules/crm/invio.py:102`) i test restano verdi. Basta controllare che `number 7003` compaia due volte e che il secondo confronto venga dopo 7004 e prima di `key code 36`.
4. **R-1092CRM-4 (BASSA): con `--attendi` il Mac resta sbloccato a lungo.** Se `caffeinate -d` funziona come previsto, il Mac resta sbloccato con lo schermo acceso anche durante le attese notturne fuori orario, fino a 3 giorni, con WhatsApp davanti. La guida (`reports/crm/guida.md:64`) non lo dice: va scritto, perché la decisione spetta all'operatore.
5. **R-1092CRM-5 (COSMETICA):** il controllo dello schermo dentro lo script lascia passare se ioreg non risponde (`|| true` a `modules/crm/invio.py:100`), mentre quello in Python si ferma (`modules/crm/invio.py:320`). Inoltre `-> set` invece di `Set[int]` a `modules/crm/store.py:1474`.

**Cosa non ho verificato:**
- Nessuna prova sul Mac reale: compilazione dello script AppleScript, formato di ioreg sulla versione di macOS dell'operatore, esistenza della chiave `CGSSessionScreenIsLocked` a schermo bloccato, effetto di `caffeinate -d` su salvaschermo e blocco automatico, ritardo reale di avvio di osascript. Ho chiesto di lanciare sul Mac (`macbook-air-di-gaspare`) un solo comando di sola lettura: `sw_vers`, `ioreg -n Root -d1`, la lettura di `HIDIdleTime` e i tempi di osascript. Nessuno l'ha approvato entro 30 minuti, quindi non è partito e non ho fatto altre richieste. Lo rilancio quando l'operatore lo dice.
- Una proposta resta «inviata» anche dopo un 7003/7004 a transizione già fatta: è un comportamento che c'era già prima e questo diff non lo tocca.

**Memoria:** ho aggiunto la riga #1092-CRM e due lezioni in `/home/user/Gas/.claude/agents/memoria_revisore.md`, committata da sola (23089c4e). L'indice dei 5 file non è stato toccato.

Sonda: `/tmp/claude-0/s/489192101350/scratchpad/sonde/test_sonda_1092.py`. Mutanti: `/tmp/claude-0/s/489192101350/scratchpad/mut/run.sh`.

### Settimo giro — review #1093-CRM (verdetto integrale)

## VERDETTO: APPROVATO CON RISERVE

Review #1093-CRM sulla PR #554. Ho esaminato il diff staged su e3d13034: 4 file, +147/−47, sha256 `18a18d1b…` (calcolato con scripts/hash_diff_staged.sh). Nei file del motore indice e cartella di lavoro coincidono, `git diff --cached --check` è pulito. Test: 297 CRM verdi, e 39 test dell'invio verdi anche con `GAS_CRM_WHATSAPP_AUTO`, `GAS_CRM_INVIO_ORE` e `GAS_CRM_INVIO_PAUSA` esportati. Nessun antipattern del Wall of Shame: il CRM non tocca la history, non simula output dei tool e non tocca i guardrail del loop.

**Elementi esaminati**

1. `modules/crm/invio.py:344` — `invia` legge il cronometro, poi `fermo_ms()` (ioreg in Python), e alla riga 346 confronta con `passati − MARGINE`. Se l'utente ha toccato tastiera o mouse, osascript non parte. Rischio esaminato: finestra scoperta all'inizio. Esito: **ok, con riserva R-1093CRM-1**. Il ritardo di avvio di osascript è sparito; resta scoperto solo il margine più l'avvio di ioreg. Mutante «niente pre-controllo»: muore.
2. `modules/crm/invio.py:298` — `fermo_ms`: regex su `"HIDIdleTime" = N`, conversione da nanosecondi a millesimi, tetto, e `ErroreInvio` se il valore è illeggibile. Rischio: arrotondamenti diversi tra Python e awk. Esito: **ok**. Entrambi arrotondano per difetto e la lettura dello script è successiva, quindi nessun falso allarme da arrotondamento. Mutante «ns non divisi»: muore.
3. `modules/crm/invio.py:102` — controllo dello schermo nello script, ora fail-closed (`do shell script` senza `|| true`, poi `contains`). Rischio: ioreg rotto che apre il controllo. Esito: **ok**. Un ioreg in errore produce un errore AppleScript, che `premi_invio` traduce in «AppleScript ha dato errore», quindi Invio non viene premuto. Nessun test però lo protegge (R-1093CRM-3).
4. `modules/crm/invio.py:410` — `annulla_liste_scadute`, chiamata da `prepara_lista` alla riga 435 con `store.adesso()` (`modules/crm/store.py:715`). Rischio: datetime con e senza fuso misti, che farebbero risultare scadute tutte le liste; corsa con una lista chiusa nel frattempo. Esito: **ok**. `approvata_il` nasce da `_ts()` con lo stesso orologio dello store, quindi è coerente col fuso. `ErroreCRM` da una lista già chiusa viene intercettato e loggato. Mutanti «niente annulla in prepara», «annulla tutte le approvate», «data illeggibile non scaduta» e «motivi tolti»: muoiono tutti.
5. `modules/crm/invio.py:513` — `_invia_lista` annulla la lista scaduta prima di sollevare l'errore, anche dentro `--attendi`. Rischio: doppio invio dopo l'annullamento. Esito: **ok**. Le proposte già inviate o finite in errore restano in stato «inviata» e non tornano in lista; una corsa con `lista-prepara` cade nel ramo «esito sconosciuto» (riga 551). Mutante «niente annulla in _invia_lista»: muore.
6. `tests/test_unit_crm.py:5312` — conta due `number 7003` e verifica l'ordine. Rischio: confronti tolti senza che nessun test fallisca (era R-1092CRM-3). Esito: **ok**. I mutanti «secondo 7003 tolto», «spostato prima dello schermo» e «primo confronto dopo activate» muoiono. Resta vivo «secondo confronto contro minimo», ma è quasi equivalente: `minimo` vale almeno ~5,8 s, più della finestra dello script.

Contesto: `modules/crm/__main__.py:529` (chiamante di `prepara_lista`). Il caso caffeinate/`--attendi` in `reports/crm/guida.md:64` risulta documentato.

**Riserve #1092-CRM**: R-1092CRM-1 chiusa; R-1092CRM-2 chiusa nella sostanza, il residuo è in R-1093CRM-1; R-1092CRM-3, R-1092CRM-4 e R-1092CRM-5 chiuse.

**Finding nuovi**

- **R-1093CRM-1 (BASSA)** — il margine di 200 ms non è fissato da nessun test.
  - `modules/crm/invio.py:109` lo giustifica come «arrotondamenti», ma i due arrotondamenti per difetto valgono al massimo ~2 ms.
  - Quei 200 ms, più l'avvio di ioreg, sono tutta finestra scoperta all'inizio. Il commento a `modules/crm/invio.py:341` invece dice «deve coprire tutto il tempo».
  - L'esposizione pratica è bassa: la finestra cade prima che `open` abbia aperto la chat.
  - Il test usa un caso lontano (3 s contro 7,4 s): i mutanti col margine a 2000 e a 4000 ms restano verdi, ne muore solo uno da 4400 in su. Una regressione riaprirebbe R-1090CRM-1 senza che nessun test fallisca.
  - Correzione: un test al confine (`passati − MARGINE − 1` → `ErroreInvio`; `passati − MARGINE` → osascript lanciato), e un commento che dichiari la finestra iniziale (oppure un margine più piccolo).
- **R-1093CRM-2 (COSMETICA)** — `modules/crm/invio.py:435` scarta il valore di ritorno di `annulla_liste_scadute`. `lista-prepara` non dice «ho annullato la lista #N, ok scaduto», e l'evento scritto da `modules/crm/store.py:1509` dice solo «Lista #N: annullata» (autore sistema), senza motivo.
- **R-1093CRM-3 (COSMETICA)** — tre punti senza test (mutanti vivi, casi innocui o irrealistici):
  - il fail-closed di `modules/crm/invio.py:102`: basterebbe `assert "|| true" not in script`;
  - il controllo del `returncode` di ioreg a `modules/crm/invio.py:303`;
  - il tetto `_FERMO_MAX_MS` lato Python.

  Inoltre il messaggio «non leggibile» non avverte che il testo resta scritto nella chat.

**Rischio escluso**: non ho verificato il comportamento reale sul Mac (formato di `ioreg -c IOHIDSystem` e `-n Root -d1` sulla versione di macOS installata, tempi di avvio di ioreg e osascript, eventuali azzeramenti di HIDIdleTime da `open` o activate, schermo che resta acceso con `caffeinate -d`). Non è riproducibile in questo container e la consegna esclude prove sul Mac; nei test il canale è finto.

Memoria aggiornata e committata da sola (commit 7bd806ef, solo `/home/user/Gas/.claude/agents/memoria_revisore.md`): riga #1093-CRM e due lezioni nuove. Il diff staged è rimasto intatto. File rilevanti: `/home/user/Gas/modules/crm/invio.py`, `/home/user/Gas/modules/crm/store.py`, `/home/user/Gas/tests/test_unit_crm.py`, `/home/user/Gas/reports/crm/guida.md`.

### Quarto giro — review #1090-CRM (verdetto integrale)

## VERDETTO: APPROVATO CON RISERVE

Review **#1090-CRM**: correzione della V-1 MEDIA del bot sulla PR #554, cioè due `lista-invia` lanciati insieme. Diff staged su ec295668, 4 file, +169/−12. Hash del diff staged 8c2f7eee (`scripts/hash_diff_staged.sh`), uguale prima e dopo il commit della memoria. Il worktree coincide con l'indice e `git diff --check` è pulito.

I 281 test CRM passano. Ho provato sei mutanti su una copia dell'indice e vengono presi tutti:
- `invia_lista` senza lucchetto;
- `invia_lista_fino_in_fondo` senza lucchetto;
- `invio-prova` senza lucchetto;
- lucchetto condiviso (`LOCK_SH`) invece che esclusivo;
- tolto il `try` intorno a `segna_riga_lista`;
- `_fino_in_fondo` che richiama `invia_lista`, cioè riprende il lucchetto che ha già.

Wall of Shame: nessuno slicing della storia e nessun output di tool simulato. Zona: solo file CRM.

**Elementi esaminati**
- `modules/crm/invio.py:162`: `flock` esclusivo e non bloccante su un file aperto a parte. Il lucchetto vale anche tra due aperture nello stesso processo, sia su macOS sia su Linux, e il sistema lo toglie se il processo muore. Lo conferma il test con un processo figlio vero, `tests/test_unit_crm.py:5219`. Il file è creato con permessi 0600; senza `fcntl` si ferma con `ErroreCRM`, mai con un crash. Esito: ok.
- `modules/crm/invio.py:341` e `modules/crm/invio.py:462`: `invia_lista` prende il lucchetto. `invia_lista_fino_in_fondo` lo tiene per tutta la durata, attese comprese, e chiama `_invia_lista` senza riprenderlo, quindi non si blocca da solo. `invio-stop` non prende il lucchetto e quindi funziona durante un invio: il processo con `--attendi` si ferma entro 10 minuti. Esito: ok. **La V-1 del bot è chiusa.**
- `modules/crm/invio.py:429`: se `segna_riga_lista(..., "inviata")` fallisce dopo un invio riuscito, l'errore va nel risultato, il messaggio è già contato e l'invio si ferma, senza crash. Esito: ok.
- `modules/crm/__main__.py:609`: `invio-prova` gira dentro il lucchetto; con un invio in corso esce con codice 1 e il messaggio «c'è già un invio in corso». Esito: ok.
- `modules/crm/invio.py:222` e `modules/crm/invio.py:75` (contesto: codice del primo giro, non toccato da questo diff): `open -a` e `activate` portano WhatsApp davanti circa 6+1 secondi prima di premere Invio. Esito: riserva, vedi R-1090CRM-1.

**Finding**
- **R-1090CRM-1 (MEDIA, codice del primo giro che mi era sfuggito nelle review #1087-#1089)**: a ogni messaggio WhatsApp passa davanti e resta col testo già scritto per circa 7 secondi. Se in quel momento l'operatore sta scrivendo sul Mac, magari in un'altra app, i suoi tasti finiscono nel messaggio al cliente, e Invio lo manda. Con `--attendi` l'invio dura ore sul suo computer di lavoro, quindi il caso è probabile. Il controllo «WhatsApp in primo piano» non lo impedisce, e la guida non ne parla.
  - Correzione proposta: subito prima di premere Invio, leggere da quanto tempo tastiera e mouse sono fermi (`HIDIdleTime` da `ioreg -c IOHIDSystem`). Se c'è stato input dopo l'apertura della chat, non premere Invio, segnare «errore» e fermarsi.
  - In più, nella guida: durante l'invio non usare il Mac.

  Il merge non comporta rischi immediati, perché l'interruttore resta spento. La riserva va però chiusa prima di mettere `GAS_CRM_WHATSAPP_AUTO=1`, ed è da aggiungere alle tre condizioni di accensione.
- **R-1090CRM-2 (BASSA)**: `.gas_crm_invio.lock` e `.gas_crm_invio_stop` nascono accanto al DB, che sul Mac sta nella radice del repo. `git check-ignore` non li copre: `.gitignore` ha solo `.gas_memory_crm*` e `.gas_crm_demo.db*`. Risultato: compaiono tra i file non tracciati e rischiano di finire in un `git add -A` nel repo pubblico. Il contenuto è innocuo (testo fisso o file vuoto). Basta aggiungere `.gas_crm_invio*` a `.gitignore`, che è un file condiviso: va detto in bacheca.

**Rischi esclusi (non verificati)**
- Comportamento reale di `flock`, di `open -a` e dell'attivazione di WhatsApp sul Mac: non ho eseguito nulla sul Mac. La semantica di `flock` è quella BSD, provata qui su Linux con un processo figlio vero.
- Interferenza con un clic manuale su un link wa.me dalla scheda durante un invio: rientra nel caso di R-1090CRM-1 e non l'ho sondata a parte.
- Non ho verificato la V-2 COSMETICA del bot (`diff_sessione`): sta nei report, fuori da questo diff.

File rilevanti:
- `/home/user/Gas/modules/crm/invio.py`
- `/home/user/Gas/modules/crm/__main__.py`
- `/home/user/Gas/tests/test_unit_crm.py`
- `/home/user/Gas/reports/crm/guida.md`
- `/home/user/Gas/.gitignore`: dove va la riga di R-1090CRM-2.
- `/home/user/Gas/.claude/agents/memoria_revisore.md`: riga #1090-CRM e due lezioni, committate in 3d1ca9d8.
- `/tmp/claude-0/s/489192101350/scratchpad/mutanti2.py`: i mutanti usati.

### Quinto giro — review #1091-CRM (verdetto integrale)

## VERDETTO: APPROVATO CON RISERVE

Review **#1091-CRM**: correzioni di R-1090CRM-1/-2 e dei finding V-2..V-6 della verifica esterna su ec295668. Diff staged su 545d375f, 5 file, +292/−20. Hash del diff staged cf257d1f (`scripts/hash_diff_staged.sh`), uguale prima e dopo il commit della memoria. Il worktree coincide con l'indice e `git diff --check` è pulito.

I 290 test CRM passano. I 46 test dell'invio passano anche con le cinque variabili dell'invio esportate. Ho provato 11 mutanti su una copia dell'indice: 9 vengono presi, 2 sopravvivono (vedi R-1091CRM-3).

Wall of Shame: nessuno slicing della storia e nessun output di tool simulato. Zona: file CRM più `.gitignore`, che è condiviso; la riga in bacheca la scrivi col commit dei report.

**Elementi esaminati**
- `modules/crm/invio.py:83`: lo script è costante e l'unico argomento è un intero (`str(int)`), quindi non c'è iniezione. Controlla nell'ordine:
  1. WhatsApp davanti (errore 7001);
  2. inattività letta da `HIDIdleTime` con `ioreg` e `awk` a percorso assoluto (errore 7003, `modules/crm/invio.py:92`);
  3. solo dopo, il tasto Invio.

  Se `ioreg` non risponde, la conversione in intero fallisce e Invio non viene premuto: sbaglia dalla parte sicura. Esito: ok, con riserva sui tempi (R-1091CRM-1).
- `modules/crm/invio.py:287`: il cronometro parte prima di `open`, e lo script riceve `int(secondi trascorsi)`. Esito: riserva (R-1091CRM-1).
- `modules/crm/invio.py:254` e `modules/crm/invio.py:430`: il permesso «Accessibilità» si prova leggendo i menu del Finder, senza premere nulla, prima di segnare qualsiasi proposta. Un timeout sulla richiesta di permesso di macOS diventa `ErroreCRM`. Il test conferma che senza permesso non si segna niente. **V-4 chiusa.**
- `modules/crm/invio.py:308` e `modules/crm/motore.py:449`: un testo di un mese passato resta fuori dalla lista e viene saltato all'invio. Il passo 2bis della scansione lo segna «superata» solo se ha un modello, quindi i testi riscritti e quelli di prima (modello NULL) restano. Dopo, `scansiona` ricarica la fotografia, così il passo 3 rifà la proposta nello stesso giro. **V-3 chiusa.**
- `modules/crm/invio.py:419`: l'ok sulla lista scade dopo 72 ore. Entrambi gli orologi sono «aware», quindi non c'è il `TypeError` tra date con e senza fuso; una data illeggibile vale come scaduta. Esito: ok.
- `modules/crm/invio.py:552`: con `--attendi`, `--max` vale sul totale, e c'è un secondo controllo a fine giro. Il codice è giusto. **V-2 chiusa** (test debole, R-1091CRM-3).
- `modules/crm/invio.py:456`: una riga senza esito con la proposta già «inviata» da questo canale diventa «errore: esito sconosciuto» e il giro continua, senza doppio invio. **V-5 chiusa** (nota cosmetica, R-1091CRM-4).
- `.gitignore:74`: `git check-ignore` conferma che `.gas_crm_invio*` copre sia il lucchetto sia lo stop. **R-1090CRM-2 e V-6 chiuse.**

**Finding**
- **R-1091CRM-1 (BASSA)**: il minimo passato allo script copre solo il tempo fino al lancio di osascript, troncato all'intero. Il controllo però avviene circa 1-2 secondi dopo: avvio di osascript più il `delay 1`. Così i tasti premuti nel primo secondo e mezzo dopo `open`, proprio mentre WhatsApp passa davanti, non vengono visti.
  - Caso tipico: l'operatore sta scrivendo, vede la finestra cambiare e si ferma. I due o tre caratteri finiti nella chat partono col messaggio.
  - Correzione di una riga: `premi_invio(math.ceil(elapsed) + 2)`, aggiornando il test che oggi si aspetta «7».
  - Da chiudere prima di accendere l'invio.
- **R-1091CRM-2 (BASSA, ipotesi non verificabile qui)**: con `--attendi` nessuno tocca il Mac per ore, quindi lo schermo si blocca da solo. Due esiti possibili, in entrambi i casi con una proposta «inviata» senza messaggio:
  - davanti risulta `loginwindow`: l'invio si ferma con 7001;
  - davanti risulta ancora WhatsApp: Invio va alla schermata di blocco e la riga risulta «inviata» anche se non è partito niente.

  La guida non ne parla. Proposta: lanciare l'invio sotto `caffeinate -d` (o farlo fare al comando stesso) e/o controllare lo schermo bloccato prima di segnare l'invio; in ogni caso scriverlo nella guida e provarlo alla prima prova.
- **R-1091CRM-3 (BASSA, test)**: due mutanti sopravvivono.
  - «`--max` non sottratto»: il test usa tetto 1 e max 2, e in quel caso il mutante si comporta uguale. Serve tetto 2, max 3 e 4 clienti.
  - «`approvata_il` illeggibile = valida»: il ramo difensivo non ha nessun test.

  Il codice è corretto: rischiano solo i refactor futuri.
- **R-1091CRM-4 (COSMETICA)**: `crea_lista` annulla solo le liste da approvare. Se due liste approvate contengono le stesse proposte, all'invio della seconda la nota dice «l'invio si era interrotto» per messaggi mandati in realtà dalla prima. Non c'è doppio invio.

Restano solo note BASSA e COSMETICA. R-1091CRM-1 e R-1091CRM-2 vanno chiuse, o almeno scritte, prima di mettere `GAS_CRM_WHATSAPP_AUTO=1`.

**Rischi esclusi (non verificati)**
- Esecuzione vera degli AppleScript e di `ioreg` su macOS: sintassi di `on run argv`, `HIDIdleTime` su Apple Silicon, se i tasti sintetici di System Events azzerano l'inattività, comportamento con lo schermo bloccato. Questo container è Linux e non ho lanciato nulla sul Mac.
- Il comportamento della scheda quando la scansione segna «superata» una proposta che l'operatore ha aperta in quel momento.

File rilevanti:
- `/home/user/Gas/modules/crm/invio.py`
- `/home/user/Gas/modules/crm/motore.py`
- `/home/user/Gas/tests/test_unit_crm.py`
- `/home/user/Gas/reports/crm/guida.md`
- `/home/user/Gas/.gitignore`
- `/home/user/Gas/.claude/agents/memoria_revisore.md`: riga #1091-CRM e due lezioni, committate in 9a456d74.
- `/tmp/claude-0/s/489192101350/scratchpad/mutanti3.py`: i mutanti usati.

### Sesto giro — review #1092-CRM (verdetto integrale)

## VERDETTO: APPROVATO CON RISERVE

Review #1092-CRM, sul diff staged di `claude/nifty-galileo-3k7kbm` (PR #554, base 43ca3665): 5 file, +198/−20. Lo sha256 del diff staged è `e94b8252`, uguale prima e dopo il commit della memoria. Indice e cartella di lavoro coincidono, salvo `reports/bacheca.md` e `reports/stato_progetto.md`, che non sono in staging. `diff --check` è pulito.

Ho letto CLAUDE.md (sez. 5 inclusa), `reports/stato_progetto.md` (le righe su #554 e «Da fare sul Mac») e la mia memoria. Nel diff non c'è slicing della history né output di tool simulato, e i guardrail del motore non vengono toccati.

**Test e prove fatte:**
- `tests/test_unit_crm.py`: 296 test verdi.
- 41 test dell'invio verdi con le variabili d'ambiente dell'invio esportate.
- Mutanti su una copia dell'indice: 6 su 8 vengono presi dai test.
  - Presi: «--max non sottratto», «ok illeggibile vale come valido», «niente esclusione delle liste», «schermo bloccato senza attesa», «controllo dello schermo in Python tolto», «controllo 7004 tolto dallo script».
  - Sopravvivono: i due confronti 7003 dello script (vedi R-1092CRM-3).

**Elementi esaminati:**
- `modules/crm/invio.py:86-104`: lo script di Invio legge due volte l'inattività in millesimi. Rischio esaminato: falsi allarmi.
  - Portare WhatsApp davanti (`open -a` o `activate`) non è un evento di tastiera o mouse.
  - `caffeinate` gira senza `-u`, quindi non dichiara attività dell'utente.
  - Il tasto Invio del messaggio precedente arriva almeno 20 secondi prima della partenza del successivo.
  - Senza nessun evento, la prima lettura vale almeno il tempo passato dalla partenza, quindi supera il minimo anche senza margine.
  - Il tetto 500000000 resta sotto il limite degli interi di AppleScript (536870911); una lettura vuota dà un errore, e quindi Invio non viene premuto.
  - Esito: ok, con riserva (R-1092CRM-2).
- `modules/crm/invio.py:524-532`: controllo dello schermo prima della transizione. Rischio esaminato: righe segnate a vuoto. Bloccato significa attesa (ritenta ogni 10 minuti, al massimo per 3 giorni); illeggibile significa stop; nessuna proposta cambia stato. Esito: ok.
- `modules/crm/invio.py:203-216` e `modules/crm/__main__.py:579`: `tieni_sveglio`. Rischio esaminato: crash fuori dal Mac. Parte solo su darwin, gli errori di avvio vanno nel log, e `-w <pid>` chiude `caffeinate` quando finisce il processo. Esito: ok, con riserva (R-1092CRM-4).
- `modules/crm/store.py:1474-1478` e `modules/crm/invio.py:369`: esclusione di chi è già in una lista approvata. Rischio esaminato: proposte bloccate per sempre. Esito: riserva (R-1092CRM-1).
- `tests/test_unit_crm.py:5329`: il test conta le letture dell'inattività, non i confronti. Esito: riserva (R-1092CRM-3).
- Contesto: `modules/crm/invio.py:467` (messaggio della lista scaduta).

**Finding:**

1. **R-1092CRM-1 (BASSA): la correzione di R-1091CRM-4 crea un vicolo cieco.** Dopo 72 ore una lista approvata resta nello stato «approvata». `invia_lista` dice «rifai la lista (lista-prepara)» (`modules/crm/invio.py:467`), ma `candidate` esclude tutte le sue proposte. L'ho provato con una sonda:
   ```
   PREPARA: nessun messaggio pronto per la lista (3 proposte escluse)
   ```
   Il messaggio non dice il motivo, e serve `lista-annulla`, che nessun messaggio nomina. Correzione: annullare la lista scaduta quando la si rileva, oppure escludere solo le liste approvate da meno di 72 ore, oppure almeno nominare `lista-annulla N` nel messaggio. È economica: la consiglio prima del merge.
2. **R-1092CRM-2 (BASSA): R-1091CRM-1 è ridotta ma non chiusa.** Un evento all'istante t_e viene preso solo se t_e > partenza + 200 ms + (avvio di osascript e ioreg). I tasti dei primi 0,3-0,7 secondi circa dopo la partenza non si vedono (prima erano circa 2 secondi). Il ritardo tra il cronometro e la prima lettura ricompare all'inizio, non alla fine. Il commento a `modules/crm/invio.py:327` lo dà invece per coperto. Per chiuderla: fare la prima lettura in Python, con il cronometro preso subito prima di ioreg, e passare quel valore allo script come base che non deve scendere. In alternativa correggere almeno il commento e la docstring (`modules/crm/invio.py:27`).
3. **R-1092CRM-3 (BASSA): i due confronti 7003 non sono coperti dai test.** Togliendo il primo (`modules/crm/invio.py:93`) o il secondo (`modules/crm/invio.py:102`) i test restano verdi. Basta controllare che `number 7003` compaia due volte e che il secondo confronto venga dopo 7004 e prima di `key code 36`.
4. **R-1092CRM-4 (BASSA): con `--attendi` il Mac resta sbloccato a lungo.** Se `caffeinate -d` funziona come previsto, il Mac resta sbloccato con lo schermo acceso anche durante le attese notturne fuori orario, fino a 3 giorni, con WhatsApp davanti. La guida (`reports/crm/guida.md:64`) non lo dice: va scritto, perché la decisione spetta all'operatore.
5. **R-1092CRM-5 (COSMETICA):** il controllo dello schermo dentro lo script lascia passare se ioreg non risponde (`|| true` a `modules/crm/invio.py:100`), mentre quello in Python si ferma (`modules/crm/invio.py:320`). Inoltre `-> set` invece di `Set[int]` a `modules/crm/store.py:1474`.

**Cosa non ho verificato:**
- Nessuna prova sul Mac reale: compilazione dello script AppleScript, formato di ioreg sulla versione di macOS dell'operatore, esistenza della chiave `CGSSessionScreenIsLocked` a schermo bloccato, effetto di `caffeinate -d` su salvaschermo e blocco automatico, ritardo reale di avvio di osascript. Ho chiesto di lanciare sul Mac (`macbook-air-di-gaspare`) un solo comando di sola lettura: `sw_vers`, `ioreg -n Root -d1`, la lettura di `HIDIdleTime` e i tempi di osascript. Nessuno l'ha approvato entro 30 minuti, quindi non è partito e non ho fatto altre richieste. Lo rilancio quando l'operatore lo dice.
- Una proposta resta «inviata» anche dopo un 7003/7004 a transizione già fatta: è un comportamento che c'era già prima e questo diff non lo tocca.

**Memoria:** ho aggiunto la riga #1092-CRM e due lezioni in `/home/user/Gas/.claude/agents/memoria_revisore.md`, committata da sola (23089c4e). L'indice dei 5 file non è stato toccato.

Sonda: `/tmp/claude-0/s/489192101350/scratchpad/sonde/test_sonda_1092.py`. Mutanti: `/tmp/claude-0/s/489192101350/scratchpad/mut/run.sh`.

### Settimo giro — review #1093-CRM (verdetto integrale)

## VERDETTO: APPROVATO CON RISERVE

Review #1093-CRM sulla PR #554. Ho esaminato il diff staged su e3d13034: 4 file, +147/−47, sha256 `18a18d1b…` (calcolato con scripts/hash_diff_staged.sh). Nei file del motore indice e cartella di lavoro coincidono, `git diff --cached --check` è pulito. Test: 297 CRM verdi, e 39 test dell'invio verdi anche con `GAS_CRM_WHATSAPP_AUTO`, `GAS_CRM_INVIO_ORE` e `GAS_CRM_INVIO_PAUSA` esportati. Nessun antipattern del Wall of Shame: il CRM non tocca la history, non simula output dei tool e non tocca i guardrail del loop.

**Elementi esaminati**

1. `modules/crm/invio.py:344` — `invia` legge il cronometro, poi `fermo_ms()` (ioreg in Python), e alla riga 346 confronta con `passati − MARGINE`. Se l'utente ha toccato tastiera o mouse, osascript non parte. Rischio esaminato: finestra scoperta all'inizio. Esito: **ok, con riserva R-1093CRM-1**. Il ritardo di avvio di osascript è sparito; resta scoperto solo il margine più l'avvio di ioreg. Mutante «niente pre-controllo»: muore.
2. `modules/crm/invio.py:298` — `fermo_ms`: regex su `"HIDIdleTime" = N`, conversione da nanosecondi a millesimi, tetto, e `ErroreInvio` se il valore è illeggibile. Rischio: arrotondamenti diversi tra Python e awk. Esito: **ok**. Entrambi arrotondano per difetto e la lettura dello script è successiva, quindi nessun falso allarme da arrotondamento. Mutante «ns non divisi»: muore.
3. `modules/crm/invio.py:102` — controllo dello schermo nello script, ora fail-closed (`do shell script` senza `|| true`, poi `contains`). Rischio: ioreg rotto che apre il controllo. Esito: **ok**. Un ioreg in errore produce un errore AppleScript, che `premi_invio` traduce in «AppleScript ha dato errore», quindi Invio non viene premuto. Nessun test però lo protegge (R-1093CRM-3).
4. `modules/crm/invio.py:410` — `annulla_liste_scadute`, chiamata da `prepara_lista` alla riga 435 con `store.adesso()` (`modules/crm/store.py:715`). Rischio: datetime con e senza fuso misti, che farebbero risultare scadute tutte le liste; corsa con una lista chiusa nel frattempo. Esito: **ok**. `approvata_il` nasce da `_ts()` con lo stesso orologio dello store, quindi è coerente col fuso. `ErroreCRM` da una lista già chiusa viene intercettato e loggato. Mutanti «niente annulla in prepara», «annulla tutte le approvate», «data illeggibile non scaduta» e «motivi tolti»: muoiono tutti.
5. `modules/crm/invio.py:513` — `_invia_lista` annulla la lista scaduta prima di sollevare l'errore, anche dentro `--attendi`. Rischio: doppio invio dopo l'annullamento. Esito: **ok**. Le proposte già inviate o finite in errore restano in stato «inviata» e non tornano in lista; una corsa con `lista-prepara` cade nel ramo «esito sconosciuto» (riga 551). Mutante «niente annulla in _invia_lista»: muore.
6. `tests/test_unit_crm.py:5312` — conta due `number 7003` e verifica l'ordine. Rischio: confronti tolti senza che nessun test fallisca (era R-1092CRM-3). Esito: **ok**. I mutanti «secondo 7003 tolto», «spostato prima dello schermo» e «primo confronto dopo activate» muoiono. Resta vivo «secondo confronto contro minimo», ma è quasi equivalente: `minimo` vale almeno ~5,8 s, più della finestra dello script.

Contesto: `modules/crm/__main__.py:529` (chiamante di `prepara_lista`). Il caso caffeinate/`--attendi` in `reports/crm/guida.md:64` risulta documentato.

**Riserve #1092-CRM**: R-1092CRM-1 chiusa; R-1092CRM-2 chiusa nella sostanza, il residuo è in R-1093CRM-1; R-1092CRM-3, R-1092CRM-4 e R-1092CRM-5 chiuse.

**Finding nuovi**

- **R-1093CRM-1 (BASSA)** — il margine di 200 ms non è fissato da nessun test.
  - `modules/crm/invio.py:109` lo giustifica come «arrotondamenti», ma i due arrotondamenti per difetto valgono al massimo ~2 ms.
  - Quei 200 ms, più l'avvio di ioreg, sono tutta finestra scoperta all'inizio. Il commento a `modules/crm/invio.py:341` invece dice «deve coprire tutto il tempo».
  - L'esposizione pratica è bassa: la finestra cade prima che `open` abbia aperto la chat.
  - Il test usa un caso lontano (3 s contro 7,4 s): i mutanti col margine a 2000 e a 4000 ms restano verdi, ne muore solo uno da 4400 in su. Una regressione riaprirebbe R-1090CRM-1 senza che nessun test fallisca.
  - Correzione: un test al confine (`passati − MARGINE − 1` → `ErroreInvio`; `passati − MARGINE` → osascript lanciato), e un commento che dichiari la finestra iniziale (oppure un margine più piccolo).
- **R-1093CRM-2 (COSMETICA)** — `modules/crm/invio.py:435` scarta il valore di ritorno di `annulla_liste_scadute`. `lista-prepara` non dice «ho annullato la lista #N, ok scaduto», e l'evento scritto da `modules/crm/store.py:1509` dice solo «Lista #N: annullata» (autore sistema), senza motivo.
- **R-1093CRM-3 (COSMETICA)** — tre punti senza test (mutanti vivi, casi innocui o irrealistici):
  - il fail-closed di `modules/crm/invio.py:102`: basterebbe `assert "|| true" not in script`;
  - il controllo del `returncode` di ioreg a `modules/crm/invio.py:303`;
  - il tetto `_FERMO_MAX_MS` lato Python.

  Inoltre il messaggio «non leggibile» non avverte che il testo resta scritto nella chat.

**Rischio escluso**: non ho verificato il comportamento reale sul Mac (formato di `ioreg -c IOHIDSystem` e `-n Root -d1` sulla versione di macOS installata, tempi di avvio di ioreg e osascript, eventuali azzeramenti di HIDIdleTime da `open` o activate, schermo che resta acceso con `caffeinate -d`). Non è riproducibile in questo container e la consegna esclude prove sul Mac; nei test il canale è finto.

Memoria aggiornata e committata da sola (commit 7bd806ef, solo `/home/user/Gas/.claude/agents/memoria_revisore.md`): riga #1093-CRM e due lezioni nuove. Il diff staged è rimasto intatto. File rilevanti: `/home/user/Gas/modules/crm/invio.py`, `/home/user/Gas/modules/crm/store.py`, `/home/user/Gas/tests/test_unit_crm.py`, `/home/user/Gas/reports/crm/guida.md`.

### Ottavo giro — review #1094-CRM (verdetto integrale)

## VERDETTO: APPROVATO CON RISERVE

**Cosa ho esaminato.** Il diff staged in `/home/user/Gas` (claude/nifty-galileo-3k7kbm, base 224589b4): 5 file, +297/−34, sha256 c020c97f misurato con `scripts/hash_diff_staged.sh`, uguale prima e dopo il commit della memoria. Il motore nell'indice coincide con il worktree e `diff --check` è pulito. Sono passati tutti i 306 test CRM, e anche i 50 test dell'invio con le variabili `GAS_CRM_WHATSAPP_AUTO`, `GAS_CRM_INVIO_ORE` e `GAS_CRM_INVIO_PAUSA` esportate. Ho controllato il Wall of Shame: nessun taglio della history, nessuna simulazione di tool. I canali finti dei test non fingono output di tool del modello.

**Elementi del diff esaminati**
1. `modules/crm/invio.py:350-367`: `invia` segna `non_partito=True` per ogni errore che arriva prima di `premi_invio` (apertura, numero, ioreg, pre-controllo). Rischio esaminato: che venga segnato «sicuro» un caso in cui Invio può essere partito. In quel blocco non gira nessun osascript che preme tasti. Esito: ok.
2. `modules/crm/invio.py:317-339`: con returncode≠0, `premi_invio` dà `non_partito=True`. Timeout, OSError e ValueError presi da `_lancia` mentre gira lo script restano incerti (sonda: proposta «inviata»). Esito: ok, con riserva 3.
3. `modules/crm/store.py:1362-1390`: `ripristina_non_inviata` agisce solo su una proposta «inviata» dallo stesso canale, con l'UPDATE condizionato dentro BEGIN IMMEDIATE e un evento nel diario. Rischio: un passaggio inviata → da_approvare che non sta in `TRANSIZIONI_PROPOSTA`. È accettabile per tre motivi: c'è un solo chiamante (`modules/crm/invio.py:629`), che lo usa subito dopo la propria transizione e col lucchetto preso; il server segna gli invii a mano con `canale="whatsapp"` (`modules/crm/server.py:976`), quindi non li può toccare; l'indice unico `idx_crm_prop_aperta` copre già «inviata», quindi nessun conflitto al ripristino. Esito: ok.
4. `modules/crm/invio.py:650-653`: se le righe lette sono vuote, la lista non si chiude. Una lista approvata ha sempre almeno una riga, perché `approva_lista` rifiuta le liste vuote e `togli_da_lista` vale solo prima dell'ok. Esito: ok.
5. `modules/crm/invio.py:459-460` e `modules/crm/__main__.py:534`: la lista si tronca a `LISTA_MAX` e la CLI dice quante proposte restano fuori. Esito: ok.

**Mutanti** (su una copia dell'indice nello scratchpad)
- Muoiono: `invia` senza `non_partito`, fallback incerto, 7001 incerto, niente ripristino, ripristino sempre, timeout segnato sicuro, righe vuote ignorate, niente troncamento, `rimaste` = 0.
- Restano vivi:
  - 7003, 7004 e permesso dello script segnati incerti (direzione sicura);
  - ValueError → sicuro in `_lancia` (direzione pericolosa);
  - `MARGINE_FERMO_MS = 2000`.

**Finding**
- **R-1094CRM-1 MEDIA (provato con una sonda: doppio invio).** I messaggi con `non_partito=True` dicono ancora «il testo resta scritto nella chat di WhatsApp, cancellalo o **mandalo a mano**» (`modules/crm/invio.py:312`, `modules/crm/invio.py:326`, `modules/crm/invio.py:361`), e `_invia_lista` aggiunge «; la proposta torna da approvare». Se l'operatore lo manda a mano da WhatsApp, il CRM non lo sa. Quando la lista attuale si chiude, la proposta entra nella lista successiva e parte una seconda volta. Sonda col canale finto, percorso 7003: «GIRO 3: 1 inviati» allo stesso cliente. Prima di questo diff quel testo era innocuo, perché la proposta restava «inviata». Correzione: nei casi sicuri dire «cancellalo; la proposta torna da approvare (mandala dalla scheda o con la prossima lista), non mandarla a mano da WhatsApp», con un test sulla nota. Consiglio di correggerlo prima del commit e di ripassare la review.
- **R-1094CRM-2 BASSA.** L'etichetta `"Invio NON premuto"` di `modules/crm/invio.py:321` prefissa anche gli errori incerti. Sonda col timeout: «Invio NON premuto: nessuna risposta entro 60 secondi…; non si sa se è partito». Una frase contraddice l'altra e spinge a rimandare a mano un messaggio che forse è già partito.
- **R-1094CRM-3 BASSA.** Il mutante ValueError → sicuro sopravvive: nessun test fissa che un UnicodeDecodeError di osascript dentro `premi_invio` resti incerto. Inoltre un returncode negativo (osascript ucciso da un segnale dopo `key code 36`) viene trattato come sicuro (`modules/crm/invio.py:339`). Il caso è teorico, ma basta `returncode > 0` per chiuderlo.
- **R-1094CRM-4 BASSA.** Il ripristino (`modules/crm/invio.py:629`) avviene prima di `segna_riga_lista` (`modules/crm/invio.py:636`, non protetto). Se la riga non si segna (DB occupato), resta una proposta «da approvare» con la riga senza esito, e il giro dopo la rimanda da sola sopra la bozza rimasta in chat. Prima di questo diff lo stesso caso dava «esito sconosciuto». Conviene segnare prima la riga e poi ripristinare.
- **R-1094CRM-5 BASSA.** Non è verificato cosa fa `whatsapp://send?text=` su una chat che ha già una bozza: il testo di prima, più gli eventuali tasti dell'operatore nel caso 7003. La proposta ripristinata passa proprio da lì. Va aggiunto alla prova a invio spento: `invio-prova` due volte di seguito, controllando che il testo compaia una volta sola.
- **R-1094CRM-6 BASSA.** Il test al confine calcola la soglia dalla costante (`tests/test_unit_crm.py:5774`): fissa l'operatore di confronto ma non il valore del margine (con 2000 resta verde). La parte «test» di R-1093CRM-1 non è chiusa. Serve il letterale 7200.
- **R-1094CRM-7 COSMETICA.** `reports/crm/guida.md:64` dice che la proposta «entra nella prossima lista», ma ci entra solo dopo che la lista attuale è finita o annullata. Sonda: `lista-prepara` lanciato subito dopo l'errore risponde «3 già in una lista approvata non ancora finita». Inoltre la CLI scrive «Altre 1 proposte».

**Rischi esclusi**
- Non ho verificato sul Mac il comportamento vero di osascript, ioreg e WhatsApp: tempi, se un returncode≠0 esclude davvero Invio, se la finestra iniziale di 200 ms cade prima che la chat si apra, la bozza. Non è riproducibile qui e non ho chiesto comandi sul Mac.
- Non ho rifatto il controllo del motore dei testi: questo diff non lo tocca.

Memoria aggiornata con la riga #1094-CRM e due lezioni, già committata (383b1566). L'indice dei 5 file è intatto.

File:
- /home/user/Gas/modules/crm/invio.py
- /home/user/Gas/modules/crm/store.py
- /home/user/Gas/tests/test_unit_crm.py
- /home/user/Gas/reports/crm/guida.md
- /home/user/Gas/.claude/agents/memoria_revisore.md
- /tmp/claude-0/s/489192101350/scratchpad/sonde/sonda_doppio.py (sonda del doppio invio)

### Nono giro — review #1095-CRM (verdetto integrale)

## VERDETTO: APPROVATO CON RISERVE

**Cosa ho esaminato.** Il diff staged aggiornato in `/home/user/Gas` (claude/nifty-galileo-3k7kbm, base 224589b4): 5 file, +402/−45, sha256 652c04a2 con `scripts/hash_diff_staged.sh`, uguale prima e dopo il commit della memoria. Il motore nell'indice coincide con il worktree e `diff --check` è pulito. Ho confrontato il nuovo indice con la copia revisionata nel giro #1094-CRM.

**Test.** 309 test CRM verdi due volte sul file intero: una normale e una con `GAS_CRM_WHATSAPP_AUTO`, `GAS_CRM_INVIO_ORE` e `GAS_CRM_INVIO_PAUSA` esportati. Wall of Shame: niente da segnalare.

**Elementi del diff esaminati**
1. `modules/crm/invio.py:112`: la costante `BOZZA_DA_CANCELLARE`. La usano il pre-controllo (`modules/crm/invio.py:372`), ioreg non leggibile (`modules/crm/invio.py:317`) e tutti i casi sicuri dello script (`modules/crm/invio.py:349`). Rischio esaminato: il doppio invio di R-1094CRM-1. In invio.py non resta nessun «mandalo a mano»; ne parla solo il commento in testa e la docstring di `ErroreInvio`, riferita ai casi incerti. Sonda 7003: nota «cancellalo e non mandarlo a mano, la proposta torna da approvare», stato «da_approvare». Esito: ok.
2. `modules/crm/invio.py:326-349`: l'etichetta ora è «pressione di Invio», e il caso è sicuro solo con `rc > 0`. Con rc −9 esce «osascript interrotto… non si sa» e la proposta resta «inviata». Il timeout dà «pressione di Invio: nessuna risposta…; non si sa se è partito… (la proposta resta «inviata»)», senza più «Invio NON premuto». Esito: ok, con la nota cosmetica R-1095CRM-2.
3. `modules/crm/invio.py:643-655`: prima si segna la riga (con protezione), poi si ripristina. Rischio: un rinvio automatico se la scrittura nel DB fallisce. Se la riga non si segna, la proposta resta «inviata» e il giro dopo la tratta come «esito sconosciuto». Esito: ok, con R-1095CRM-1.
4. `tests/test_unit_crm.py:5776`: soglia letterale 7200. `tests/test_unit_crm.py:5798`, `tests/test_unit_crm.py:5829` e `tests/test_unit_crm.py:5853` coprono casi sicuri, casi incerti e ordine riga/ripristino. Esito: ok.

**Mutanti** (su una copia dell'indice nello scratchpad). Muoiono tutti e 10:
- margine 2000;
- rc<0 sicuro, rc≠0 sicuro;
- ValueError sicuro;
- «o mandalo a mano» rimesso nel testo;
- ripristino prima della riga;
- 7003 e 7004 incerti;
- suffisso incerto tolto;
- etichetta vecchia.

Le riserve R-1094CRM-1..7 sono chiuse, compresa la prova doppia di `invio-prova` in `reports/crm/guida.md:62`.

**Finding**
- **R-1095CRM-1 BASSA (sonda).** Se `ripristina_non_inviata` fallisce, la riga è già salvata nel DB con «cancellalo e non mandarlo a mano, la proposta torna da approvare», ma la proposta resta «inviata». Solo l'uscita del comando dice «ATTENZIONE… resta «inviata»» (`modules/crm/invio.py:655`). La stessa contraddizione appare nell'uscita quando la riga non si segna (`modules/crm/invio.py:643-647`). La direzione è sicura: nessun doppio invio. Al peggio un messaggio non parte più senza che la scheda lo dica.
- **R-1095CRM-2 COSMETICA.** Un rc<0 con «7003» nello stderr produrrebbe un testo con «torna da approvare» più il suffisso «resta «inviata»» (`modules/crm/invio.py:333-349`). Il caso è quasi impossibile: con un errore dello script osascript esce con 1.

**Rischi esclusi**
- Non ho verificato sul Mac il comportamento di osascript, ioreg e WhatsApp, né la bozza già presente quando si riapre la chat: non è riproducibile qui, e la prova doppia di `invio-prova` è scritta in guida e nello stato.
- Non ho revisionato `reports/stato_progetto.md`, `reports/ultimo_report.md` e `reports/diff_sessione.md`: sono modificati ma non in staging.

Memoria aggiornata con la riga #1095-CRM (nessuna lezione nuova), già committata (9f7c9618). L'indice dei 5 file è intatto.

File:
- /home/user/Gas/modules/crm/invio.py
- /home/user/Gas/tests/test_unit_crm.py
- /home/user/Gas/reports/crm/guida.md
- /home/user/Gas/.claude/agents/memoria_revisore.md
- /tmp/claude-0/s/489192101350/scratchpad/sonde/sonda2.py (sonda dei percorsi d'errore)

### Quarto giro — review #1090-CRM (verdetto integrale)

## VERDETTO: APPROVATO CON RISERVE

Review **#1090-CRM**: correzione della V-1 MEDIA del bot sulla PR #554, cioè due `lista-invia` lanciati insieme. Diff staged su ec295668, 4 file, +169/−12. Hash del diff staged 8c2f7eee (`scripts/hash_diff_staged.sh`), uguale prima e dopo il commit della memoria. Il worktree coincide con l'indice e `git diff --check` è pulito.

I 281 test CRM passano. Ho provato sei mutanti su una copia dell'indice e vengono presi tutti:
- `invia_lista` senza lucchetto;
- `invia_lista_fino_in_fondo` senza lucchetto;
- `invio-prova` senza lucchetto;
- lucchetto condiviso (`LOCK_SH`) invece che esclusivo;
- tolto il `try` intorno a `segna_riga_lista`;
- `_fino_in_fondo` che richiama `invia_lista`, cioè riprende il lucchetto che ha già.

Wall of Shame: nessuno slicing della storia e nessun output di tool simulato. Zona: solo file CRM.

**Elementi esaminati**
- `modules/crm/invio.py:162`: `flock` esclusivo e non bloccante su un file aperto a parte. Il lucchetto vale anche tra due aperture nello stesso processo, sia su macOS sia su Linux, e il sistema lo toglie se il processo muore. Lo conferma il test con un processo figlio vero, `tests/test_unit_crm.py:5219`. Il file è creato con permessi 0600; senza `fcntl` si ferma con `ErroreCRM`, mai con un crash. Esito: ok.
- `modules/crm/invio.py:341` e `modules/crm/invio.py:462`: `invia_lista` prende il lucchetto. `invia_lista_fino_in_fondo` lo tiene per tutta la durata, attese comprese, e chiama `_invia_lista` senza riprenderlo, quindi non si blocca da solo. `invio-stop` non prende il lucchetto e quindi funziona durante un invio: il processo con `--attendi` si ferma entro 10 minuti. Esito: ok. **La V-1 del bot è chiusa.**
- `modules/crm/invio.py:429`: se `segna_riga_lista(..., "inviata")` fallisce dopo un invio riuscito, l'errore va nel risultato, il messaggio è già contato e l'invio si ferma, senza crash. Esito: ok.
- `modules/crm/__main__.py:609`: `invio-prova` gira dentro il lucchetto; con un invio in corso esce con codice 1 e il messaggio «c'è già un invio in corso». Esito: ok.
- `modules/crm/invio.py:222` e `modules/crm/invio.py:75` (contesto: codice del primo giro, non toccato da questo diff): `open -a` e `activate` portano WhatsApp davanti circa 6+1 secondi prima di premere Invio. Esito: riserva, vedi R-1090CRM-1.

**Finding**
- **R-1090CRM-1 (MEDIA, codice del primo giro che mi era sfuggito nelle review #1087-#1089)**: a ogni messaggio WhatsApp passa davanti e resta col testo già scritto per circa 7 secondi. Se in quel momento l'operatore sta scrivendo sul Mac, magari in un'altra app, i suoi tasti finiscono nel messaggio al cliente, e Invio lo manda. Con `--attendi` l'invio dura ore sul suo computer di lavoro, quindi il caso è probabile. Il controllo «WhatsApp in primo piano» non lo impedisce, e la guida non ne parla.
  - Correzione proposta: subito prima di premere Invio, leggere da quanto tempo tastiera e mouse sono fermi (`HIDIdleTime` da `ioreg -c IOHIDSystem`). Se c'è stato input dopo l'apertura della chat, non premere Invio, segnare «errore» e fermarsi.
  - In più, nella guida: durante l'invio non usare il Mac.

  Il merge non comporta rischi immediati, perché l'interruttore resta spento. La riserva va però chiusa prima di mettere `GAS_CRM_WHATSAPP_AUTO=1`, ed è da aggiungere alle tre condizioni di accensione.
- **R-1090CRM-2 (BASSA)**: `.gas_crm_invio.lock` e `.gas_crm_invio_stop` nascono accanto al DB, che sul Mac sta nella radice del repo. `git check-ignore` non li copre: `.gitignore` ha solo `.gas_memory_crm*` e `.gas_crm_demo.db*`. Risultato: compaiono tra i file non tracciati e rischiano di finire in un `git add -A` nel repo pubblico. Il contenuto è innocuo (testo fisso o file vuoto). Basta aggiungere `.gas_crm_invio*` a `.gitignore`, che è un file condiviso: va detto in bacheca.

**Rischi esclusi (non verificati)**
- Comportamento reale di `flock`, di `open -a` e dell'attivazione di WhatsApp sul Mac: non ho eseguito nulla sul Mac. La semantica di `flock` è quella BSD, provata qui su Linux con un processo figlio vero.
- Interferenza con un clic manuale su un link wa.me dalla scheda durante un invio: rientra nel caso di R-1090CRM-1 e non l'ho sondata a parte.
- Non ho verificato la V-2 COSMETICA del bot (`diff_sessione`): sta nei report, fuori da questo diff.

File rilevanti:
- `/home/user/Gas/modules/crm/invio.py`
- `/home/user/Gas/modules/crm/__main__.py`
- `/home/user/Gas/tests/test_unit_crm.py`
- `/home/user/Gas/reports/crm/guida.md`
- `/home/user/Gas/.gitignore`: dove va la riga di R-1090CRM-2.
- `/home/user/Gas/.claude/agents/memoria_revisore.md`: riga #1090-CRM e due lezioni, committate in 3d1ca9d8.
- `/tmp/claude-0/s/489192101350/scratchpad/mutanti2.py`: i mutanti usati.

### Quinto giro — review #1091-CRM (verdetto integrale)

## VERDETTO: APPROVATO CON RISERVE

Review **#1091-CRM**: correzioni di R-1090CRM-1/-2 e dei finding V-2..V-6 della verifica esterna su ec295668. Diff staged su 545d375f, 5 file, +292/−20. Hash del diff staged cf257d1f (`scripts/hash_diff_staged.sh`), uguale prima e dopo il commit della memoria. Il worktree coincide con l'indice e `git diff --check` è pulito.

I 290 test CRM passano. I 46 test dell'invio passano anche con le cinque variabili dell'invio esportate. Ho provato 11 mutanti su una copia dell'indice: 9 vengono presi, 2 sopravvivono (vedi R-1091CRM-3).

Wall of Shame: nessuno slicing della storia e nessun output di tool simulato. Zona: file CRM più `.gitignore`, che è condiviso; la riga in bacheca la scrivi col commit dei report.

**Elementi esaminati**
- `modules/crm/invio.py:83`: lo script è costante e l'unico argomento è un intero (`str(int)`), quindi non c'è iniezione. Controlla nell'ordine:
  1. WhatsApp davanti (errore 7001);
  2. inattività letta da `HIDIdleTime` con `ioreg` e `awk` a percorso assoluto (errore 7003, `modules/crm/invio.py:92`);
  3. solo dopo, il tasto Invio.

  Se `ioreg` non risponde, la conversione in intero fallisce e Invio non viene premuto: sbaglia dalla parte sicura. Esito: ok, con riserva sui tempi (R-1091CRM-1).
- `modules/crm/invio.py:287`: il cronometro parte prima di `open`, e lo script riceve `int(secondi trascorsi)`. Esito: riserva (R-1091CRM-1).
- `modules/crm/invio.py:254` e `modules/crm/invio.py:430`: il permesso «Accessibilità» si prova leggendo i menu del Finder, senza premere nulla, prima di segnare qualsiasi proposta. Un timeout sulla richiesta di permesso di macOS diventa `ErroreCRM`. Il test conferma che senza permesso non si segna niente. **V-4 chiusa.**
- `modules/crm/invio.py:308` e `modules/crm/motore.py:449`: un testo di un mese passato resta fuori dalla lista e viene saltato all'invio. Il passo 2bis della scansione lo segna «superata» solo se ha un modello, quindi i testi riscritti e quelli di prima (modello NULL) restano. Dopo, `scansiona` ricarica la fotografia, così il passo 3 rifà la proposta nello stesso giro. **V-3 chiusa.**
- `modules/crm/invio.py:419`: l'ok sulla lista scade dopo 72 ore. Entrambi gli orologi sono «aware», quindi non c'è il `TypeError` tra date con e senza fuso; una data illeggibile vale come scaduta. Esito: ok.
- `modules/crm/invio.py:552`: con `--attendi`, `--max` vale sul totale, e c'è un secondo controllo a fine giro. Il codice è giusto. **V-2 chiusa** (test debole, R-1091CRM-3).
- `modules/crm/invio.py:456`: una riga senza esito con la proposta già «inviata» da questo canale diventa «errore: esito sconosciuto» e il giro continua, senza doppio invio. **V-5 chiusa** (nota cosmetica, R-1091CRM-4).
- `.gitignore:74`: `git check-ignore` conferma che `.gas_crm_invio*` copre sia il lucchetto sia lo stop. **R-1090CRM-2 e V-6 chiuse.**

**Finding**
- **R-1091CRM-1 (BASSA)**: il minimo passato allo script copre solo il tempo fino al lancio di osascript, troncato all'intero. Il controllo però avviene circa 1-2 secondi dopo: avvio di osascript più il `delay 1`. Così i tasti premuti nel primo secondo e mezzo dopo `open`, proprio mentre WhatsApp passa davanti, non vengono visti.
  - Caso tipico: l'operatore sta scrivendo, vede la finestra cambiare e si ferma. I due o tre caratteri finiti nella chat partono col messaggio.
  - Correzione di una riga: `premi_invio(math.ceil(elapsed) + 2)`, aggiornando il test che oggi si aspetta «7».
  - Da chiudere prima di accendere l'invio.
- **R-1091CRM-2 (BASSA, ipotesi non verificabile qui)**: con `--attendi` nessuno tocca il Mac per ore, quindi lo schermo si blocca da solo. Due esiti possibili, in entrambi i casi con una proposta «inviata» senza messaggio:
  - davanti risulta `loginwindow`: l'invio si ferma con 7001;
  - davanti risulta ancora WhatsApp: Invio va alla schermata di blocco e la riga risulta «inviata» anche se non è partito niente.

  La guida non ne parla. Proposta: lanciare l'invio sotto `caffeinate -d` (o farlo fare al comando stesso) e/o controllare lo schermo bloccato prima di segnare l'invio; in ogni caso scriverlo nella guida e provarlo alla prima prova.
- **R-1091CRM-3 (BASSA, test)**: due mutanti sopravvivono.
  - «`--max` non sottratto»: il test usa tetto 1 e max 2, e in quel caso il mutante si comporta uguale. Serve tetto 2, max 3 e 4 clienti.
  - «`approvata_il` illeggibile = valida»: il ramo difensivo non ha nessun test.

  Il codice è corretto: rischiano solo i refactor futuri.
- **R-1091CRM-4 (COSMETICA)**: `crea_lista` annulla solo le liste da approvare. Se due liste approvate contengono le stesse proposte, all'invio della seconda la nota dice «l'invio si era interrotto» per messaggi mandati in realtà dalla prima. Non c'è doppio invio.

Restano solo note BASSA e COSMETICA. R-1091CRM-1 e R-1091CRM-2 vanno chiuse, o almeno scritte, prima di mettere `GAS_CRM_WHATSAPP_AUTO=1`.

**Rischi esclusi (non verificati)**
- Esecuzione vera degli AppleScript e di `ioreg` su macOS: sintassi di `on run argv`, `HIDIdleTime` su Apple Silicon, se i tasti sintetici di System Events azzerano l'inattività, comportamento con lo schermo bloccato. Questo container è Linux e non ho lanciato nulla sul Mac.
- Il comportamento della scheda quando la scansione segna «superata» una proposta che l'operatore ha aperta in quel momento.

File rilevanti:
- `/home/user/Gas/modules/crm/invio.py`
- `/home/user/Gas/modules/crm/motore.py`
- `/home/user/Gas/tests/test_unit_crm.py`
- `/home/user/Gas/reports/crm/guida.md`
- `/home/user/Gas/.gitignore`
- `/home/user/Gas/.claude/agents/memoria_revisore.md`: riga #1091-CRM e due lezioni, committate in 9a456d74.
- `/tmp/claude-0/s/489192101350/scratchpad/mutanti3.py`: i mutanti usati.

### Sesto giro — review #1092-CRM (verdetto integrale)

## VERDETTO: APPROVATO CON RISERVE

Review #1092-CRM, sul diff staged di `claude/nifty-galileo-3k7kbm` (PR #554, base 43ca3665): 5 file, +198/−20. Lo sha256 del diff staged è `e94b8252`, uguale prima e dopo il commit della memoria. Indice e cartella di lavoro coincidono, salvo `reports/bacheca.md` e `reports/stato_progetto.md`, che non sono in staging. `diff --check` è pulito.

Ho letto CLAUDE.md (sez. 5 inclusa), `reports/stato_progetto.md` (le righe su #554 e «Da fare sul Mac») e la mia memoria. Nel diff non c'è slicing della history né output di tool simulato, e i guardrail del motore non vengono toccati.

**Test e prove fatte:**
- `tests/test_unit_crm.py`: 296 test verdi.
- 41 test dell'invio verdi con le variabili d'ambiente dell'invio esportate.
- Mutanti su una copia dell'indice: 6 su 8 vengono presi dai test.
  - Presi: «--max non sottratto», «ok illeggibile vale come valido», «niente esclusione delle liste», «schermo bloccato senza attesa», «controllo dello schermo in Python tolto», «controllo 7004 tolto dallo script».
  - Sopravvivono: i due confronti 7003 dello script (vedi R-1092CRM-3).

**Elementi esaminati:**
- `modules/crm/invio.py:86-104`: lo script di Invio legge due volte l'inattività in millesimi. Rischio esaminato: falsi allarmi.
  - Portare WhatsApp davanti (`open -a` o `activate`) non è un evento di tastiera o mouse.
  - `caffeinate` gira senza `-u`, quindi non dichiara attività dell'utente.
  - Il tasto Invio del messaggio precedente arriva almeno 20 secondi prima della partenza del successivo.
  - Senza nessun evento, la prima lettura vale almeno il tempo passato dalla partenza, quindi supera il minimo anche senza margine.
  - Il tetto 500000000 resta sotto il limite degli interi di AppleScript (536870911); una lettura vuota dà un errore, e quindi Invio non viene premuto.
  - Esito: ok, con riserva (R-1092CRM-2).
- `modules/crm/invio.py:524-532`: controllo dello schermo prima della transizione. Rischio esaminato: righe segnate a vuoto. Bloccato significa attesa (ritenta ogni 10 minuti, al massimo per 3 giorni); illeggibile significa stop; nessuna proposta cambia stato. Esito: ok.
- `modules/crm/invio.py:203-216` e `modules/crm/__main__.py:579`: `tieni_sveglio`. Rischio esaminato: crash fuori dal Mac. Parte solo su darwin, gli errori di avvio vanno nel log, e `-w <pid>` chiude `caffeinate` quando finisce il processo. Esito: ok, con riserva (R-1092CRM-4).
- `modules/crm/store.py:1474-1478` e `modules/crm/invio.py:369`: esclusione di chi è già in una lista approvata. Rischio esaminato: proposte bloccate per sempre. Esito: riserva (R-1092CRM-1).
- `tests/test_unit_crm.py:5329`: il test conta le letture dell'inattività, non i confronti. Esito: riserva (R-1092CRM-3).
- Contesto: `modules/crm/invio.py:467` (messaggio della lista scaduta).

**Finding:**

1. **R-1092CRM-1 (BASSA): la correzione di R-1091CRM-4 crea un vicolo cieco.** Dopo 72 ore una lista approvata resta nello stato «approvata». `invia_lista` dice «rifai la lista (lista-prepara)» (`modules/crm/invio.py:467`), ma `candidate` esclude tutte le sue proposte. L'ho provato con una sonda:
   ```
   PREPARA: nessun messaggio pronto per la lista (3 proposte escluse)
   ```
   Il messaggio non dice il motivo, e serve `lista-annulla`, che nessun messaggio nomina. Correzione: annullare la lista scaduta quando la si rileva, oppure escludere solo le liste approvate da meno di 72 ore, oppure almeno nominare `lista-annulla N` nel messaggio. È economica: la consiglio prima del merge.
2. **R-1092CRM-2 (BASSA): R-1091CRM-1 è ridotta ma non chiusa.** Un evento all'istante t_e viene preso solo se t_e > partenza + 200 ms + (avvio di osascript e ioreg). I tasti dei primi 0,3-0,7 secondi circa dopo la partenza non si vedono (prima erano circa 2 secondi). Il ritardo tra il cronometro e la prima lettura ricompare all'inizio, non alla fine. Il commento a `modules/crm/invio.py:327` lo dà invece per coperto. Per chiuderla: fare la prima lettura in Python, con il cronometro preso subito prima di ioreg, e passare quel valore allo script come base che non deve scendere. In alternativa correggere almeno il commento e la docstring (`modules/crm/invio.py:27`).
3. **R-1092CRM-3 (BASSA): i due confronti 7003 non sono coperti dai test.** Togliendo il primo (`modules/crm/invio.py:93`) o il secondo (`modules/crm/invio.py:102`) i test restano verdi. Basta controllare che `number 7003` compaia due volte e che il secondo confronto venga dopo 7004 e prima di `key code 36`.
4. **R-1092CRM-4 (BASSA): con `--attendi` il Mac resta sbloccato a lungo.** Se `caffeinate -d` funziona come previsto, il Mac resta sbloccato con lo schermo acceso anche durante le attese notturne fuori orario, fino a 3 giorni, con WhatsApp davanti. La guida (`reports/crm/guida.md:64`) non lo dice: va scritto, perché la decisione spetta all'operatore.
5. **R-1092CRM-5 (COSMETICA):** il controllo dello schermo dentro lo script lascia passare se ioreg non risponde (`|| true` a `modules/crm/invio.py:100`), mentre quello in Python si ferma (`modules/crm/invio.py:320`). Inoltre `-> set` invece di `Set[int]` a `modules/crm/store.py:1474`.

**Cosa non ho verificato:**
- Nessuna prova sul Mac reale: compilazione dello script AppleScript, formato di ioreg sulla versione di macOS dell'operatore, esistenza della chiave `CGSSessionScreenIsLocked` a schermo bloccato, effetto di `caffeinate -d` su salvaschermo e blocco automatico, ritardo reale di avvio di osascript. Ho chiesto di lanciare sul Mac (`macbook-air-di-gaspare`) un solo comando di sola lettura: `sw_vers`, `ioreg -n Root -d1`, la lettura di `HIDIdleTime` e i tempi di osascript. Nessuno l'ha approvato entro 30 minuti, quindi non è partito e non ho fatto altre richieste. Lo rilancio quando l'operatore lo dice.
- Una proposta resta «inviata» anche dopo un 7003/7004 a transizione già fatta: è un comportamento che c'era già prima e questo diff non lo tocca.

**Memoria:** ho aggiunto la riga #1092-CRM e due lezioni in `/home/user/Gas/.claude/agents/memoria_revisore.md`, committata da sola (23089c4e). L'indice dei 5 file non è stato toccato.

Sonda: `/tmp/claude-0/s/489192101350/scratchpad/sonde/test_sonda_1092.py`. Mutanti: `/tmp/claude-0/s/489192101350/scratchpad/mut/run.sh`.

### Settimo giro — review #1093-CRM (verdetto integrale)

## VERDETTO: APPROVATO CON RISERVE

Review #1093-CRM sulla PR #554. Ho esaminato il diff staged su e3d13034: 4 file, +147/−47, sha256 `18a18d1b…` (calcolato con scripts/hash_diff_staged.sh). Nei file del motore indice e cartella di lavoro coincidono, `git diff --cached --check` è pulito. Test: 297 CRM verdi, e 39 test dell'invio verdi anche con `GAS_CRM_WHATSAPP_AUTO`, `GAS_CRM_INVIO_ORE` e `GAS_CRM_INVIO_PAUSA` esportati. Nessun antipattern del Wall of Shame: il CRM non tocca la history, non simula output dei tool e non tocca i guardrail del loop.

**Elementi esaminati**

1. `modules/crm/invio.py:344` — `invia` legge il cronometro, poi `fermo_ms()` (ioreg in Python), e alla riga 346 confronta con `passati − MARGINE`. Se l'utente ha toccato tastiera o mouse, osascript non parte. Rischio esaminato: finestra scoperta all'inizio. Esito: **ok, con riserva R-1093CRM-1**. Il ritardo di avvio di osascript è sparito; resta scoperto solo il margine più l'avvio di ioreg. Mutante «niente pre-controllo»: muore.
2. `modules/crm/invio.py:298` — `fermo_ms`: regex su `"HIDIdleTime" = N`, conversione da nanosecondi a millesimi, tetto, e `ErroreInvio` se il valore è illeggibile. Rischio: arrotondamenti diversi tra Python e awk. Esito: **ok**. Entrambi arrotondano per difetto e la lettura dello script è successiva, quindi nessun falso allarme da arrotondamento. Mutante «ns non divisi»: muore.
3. `modules/crm/invio.py:102` — controllo dello schermo nello script, ora fail-closed (`do shell script` senza `|| true`, poi `contains`). Rischio: ioreg rotto che apre il controllo. Esito: **ok**. Un ioreg in errore produce un errore AppleScript, che `premi_invio` traduce in «AppleScript ha dato errore», quindi Invio non viene premuto. Nessun test però lo protegge (R-1093CRM-3).
4. `modules/crm/invio.py:410` — `annulla_liste_scadute`, chiamata da `prepara_lista` alla riga 435 con `store.adesso()` (`modules/crm/store.py:715`). Rischio: datetime con e senza fuso misti, che farebbero risultare scadute tutte le liste; corsa con una lista chiusa nel frattempo. Esito: **ok**. `approvata_il` nasce da `_ts()` con lo stesso orologio dello store, quindi è coerente col fuso. `ErroreCRM` da una lista già chiusa viene intercettato e loggato. Mutanti «niente annulla in prepara», «annulla tutte le approvate», «data illeggibile non scaduta» e «motivi tolti»: muoiono tutti.
5. `modules/crm/invio.py:513` — `_invia_lista` annulla la lista scaduta prima di sollevare l'errore, anche dentro `--attendi`. Rischio: doppio invio dopo l'annullamento. Esito: **ok**. Le proposte già inviate o finite in errore restano in stato «inviata» e non tornano in lista; una corsa con `lista-prepara` cade nel ramo «esito sconosciuto» (riga 551). Mutante «niente annulla in _invia_lista»: muore.
6. `tests/test_unit_crm.py:5312` — conta due `number 7003` e verifica l'ordine. Rischio: confronti tolti senza che nessun test fallisca (era R-1092CRM-3). Esito: **ok**. I mutanti «secondo 7003 tolto», «spostato prima dello schermo» e «primo confronto dopo activate» muoiono. Resta vivo «secondo confronto contro minimo», ma è quasi equivalente: `minimo` vale almeno ~5,8 s, più della finestra dello script.

Contesto: `modules/crm/__main__.py:529` (chiamante di `prepara_lista`). Il caso caffeinate/`--attendi` in `reports/crm/guida.md:64` risulta documentato.

**Riserve #1092-CRM**: R-1092CRM-1 chiusa; R-1092CRM-2 chiusa nella sostanza, il residuo è in R-1093CRM-1; R-1092CRM-3, R-1092CRM-4 e R-1092CRM-5 chiuse.

**Finding nuovi**

- **R-1093CRM-1 (BASSA)** — il margine di 200 ms non è fissato da nessun test.
  - `modules/crm/invio.py:109` lo giustifica come «arrotondamenti», ma i due arrotondamenti per difetto valgono al massimo ~2 ms.
  - Quei 200 ms, più l'avvio di ioreg, sono tutta finestra scoperta all'inizio. Il commento a `modules/crm/invio.py:341` invece dice «deve coprire tutto il tempo».
  - L'esposizione pratica è bassa: la finestra cade prima che `open` abbia aperto la chat.
  - Il test usa un caso lontano (3 s contro 7,4 s): i mutanti col margine a 2000 e a 4000 ms restano verdi, ne muore solo uno da 4400 in su. Una regressione riaprirebbe R-1090CRM-1 senza che nessun test fallisca.
  - Correzione: un test al confine (`passati − MARGINE − 1` → `ErroreInvio`; `passati − MARGINE` → osascript lanciato), e un commento che dichiari la finestra iniziale (oppure un margine più piccolo).
- **R-1093CRM-2 (COSMETICA)** — `modules/crm/invio.py:435` scarta il valore di ritorno di `annulla_liste_scadute`. `lista-prepara` non dice «ho annullato la lista #N, ok scaduto», e l'evento scritto da `modules/crm/store.py:1509` dice solo «Lista #N: annullata» (autore sistema), senza motivo.
- **R-1093CRM-3 (COSMETICA)** — tre punti senza test (mutanti vivi, casi innocui o irrealistici):
  - il fail-closed di `modules/crm/invio.py:102`: basterebbe `assert "|| true" not in script`;
  - il controllo del `returncode` di ioreg a `modules/crm/invio.py:303`;
  - il tetto `_FERMO_MAX_MS` lato Python.

  Inoltre il messaggio «non leggibile» non avverte che il testo resta scritto nella chat.

**Rischio escluso**: non ho verificato il comportamento reale sul Mac (formato di `ioreg -c IOHIDSystem` e `-n Root -d1` sulla versione di macOS installata, tempi di avvio di ioreg e osascript, eventuali azzeramenti di HIDIdleTime da `open` o activate, schermo che resta acceso con `caffeinate -d`). Non è riproducibile in questo container e la consegna esclude prove sul Mac; nei test il canale è finto.

Memoria aggiornata e committata da sola (commit 7bd806ef, solo `/home/user/Gas/.claude/agents/memoria_revisore.md`): riga #1093-CRM e due lezioni nuove. Il diff staged è rimasto intatto. File rilevanti: `/home/user/Gas/modules/crm/invio.py`, `/home/user/Gas/modules/crm/store.py`, `/home/user/Gas/tests/test_unit_crm.py`, `/home/user/Gas/reports/crm/guida.md`.

### Ottavo giro — review #1094-CRM (verdetto integrale)

## VERDETTO: APPROVATO CON RISERVE

**Cosa ho esaminato.** Il diff staged in `/home/user/Gas` (claude/nifty-galileo-3k7kbm, base 224589b4): 5 file, +297/−34, sha256 c020c97f misurato con `scripts/hash_diff_staged.sh`, uguale prima e dopo il commit della memoria. Il motore nell'indice coincide con il worktree e `diff --check` è pulito. Sono passati tutti i 306 test CRM, e anche i 50 test dell'invio con le variabili `GAS_CRM_WHATSAPP_AUTO`, `GAS_CRM_INVIO_ORE` e `GAS_CRM_INVIO_PAUSA` esportate. Ho controllato il Wall of Shame: nessun taglio della history, nessuna simulazione di tool. I canali finti dei test non fingono output di tool del modello.

**Elementi del diff esaminati**
1. `modules/crm/invio.py:350-367`: `invia` segna `non_partito=True` per ogni errore che arriva prima di `premi_invio` (apertura, numero, ioreg, pre-controllo). Rischio esaminato: che venga segnato «sicuro» un caso in cui Invio può essere partito. In quel blocco non gira nessun osascript che preme tasti. Esito: ok.
2. `modules/crm/invio.py:317-339`: con returncode≠0, `premi_invio` dà `non_partito=True`. Timeout, OSError e ValueError presi da `_lancia` mentre gira lo script restano incerti (sonda: proposta «inviata»). Esito: ok, con riserva 3.
3. `modules/crm/store.py:1362-1390`: `ripristina_non_inviata` agisce solo su una proposta «inviata» dallo stesso canale, con l'UPDATE condizionato dentro BEGIN IMMEDIATE e un evento nel diario. Rischio: un passaggio inviata → da_approvare che non sta in `TRANSIZIONI_PROPOSTA`. È accettabile per tre motivi: c'è un solo chiamante (`modules/crm/invio.py:629`), che lo usa subito dopo la propria transizione e col lucchetto preso; il server segna gli invii a mano con `canale="whatsapp"` (`modules/crm/server.py:976`), quindi non li può toccare; l'indice unico `idx_crm_prop_aperta` copre già «inviata», quindi nessun conflitto al ripristino. Esito: ok.
4. `modules/crm/invio.py:650-653`: se le righe lette sono vuote, la lista non si chiude. Una lista approvata ha sempre almeno una riga, perché `approva_lista` rifiuta le liste vuote e `togli_da_lista` vale solo prima dell'ok. Esito: ok.
5. `modules/crm/invio.py:459-460` e `modules/crm/__main__.py:534`: la lista si tronca a `LISTA_MAX` e la CLI dice quante proposte restano fuori. Esito: ok.

**Mutanti** (su una copia dell'indice nello scratchpad)
- Muoiono: `invia` senza `non_partito`, fallback incerto, 7001 incerto, niente ripristino, ripristino sempre, timeout segnato sicuro, righe vuote ignorate, niente troncamento, `rimaste` = 0.
- Restano vivi:
  - 7003, 7004 e permesso dello script segnati incerti (direzione sicura);
  - ValueError → sicuro in `_lancia` (direzione pericolosa);
  - `MARGINE_FERMO_MS = 2000`.

**Finding**
- **R-1094CRM-1 MEDIA (provato con una sonda: doppio invio).** I messaggi con `non_partito=True` dicono ancora «il testo resta scritto nella chat di WhatsApp, cancellalo o **mandalo a mano**» (`modules/crm/invio.py:312`, `modules/crm/invio.py:326`, `modules/crm/invio.py:361`), e `_invia_lista` aggiunge «; la proposta torna da approvare». Se l'operatore lo manda a mano da WhatsApp, il CRM non lo sa. Quando la lista attuale si chiude, la proposta entra nella lista successiva e parte una seconda volta. Sonda col canale finto, percorso 7003: «GIRO 3: 1 inviati» allo stesso cliente. Prima di questo diff quel testo era innocuo, perché la proposta restava «inviata». Correzione: nei casi sicuri dire «cancellalo; la proposta torna da approvare (mandala dalla scheda o con la prossima lista), non mandarla a mano da WhatsApp», con un test sulla nota. Consiglio di correggerlo prima del commit e di ripassare la review.
- **R-1094CRM-2 BASSA.** L'etichetta `"Invio NON premuto"` di `modules/crm/invio.py:321` prefissa anche gli errori incerti. Sonda col timeout: «Invio NON premuto: nessuna risposta entro 60 secondi…; non si sa se è partito». Una frase contraddice l'altra e spinge a rimandare a mano un messaggio che forse è già partito.
- **R-1094CRM-3 BASSA.** Il mutante ValueError → sicuro sopravvive: nessun test fissa che un UnicodeDecodeError di osascript dentro `premi_invio` resti incerto. Inoltre un returncode negativo (osascript ucciso da un segnale dopo `key code 36`) viene trattato come sicuro (`modules/crm/invio.py:339`). Il caso è teorico, ma basta `returncode > 0` per chiuderlo.
- **R-1094CRM-4 BASSA.** Il ripristino (`modules/crm/invio.py:629`) avviene prima di `segna_riga_lista` (`modules/crm/invio.py:636`, non protetto). Se la riga non si segna (DB occupato), resta una proposta «da approvare» con la riga senza esito, e il giro dopo la rimanda da sola sopra la bozza rimasta in chat. Prima di questo diff lo stesso caso dava «esito sconosciuto». Conviene segnare prima la riga e poi ripristinare.
- **R-1094CRM-5 BASSA.** Non è verificato cosa fa `whatsapp://send?text=` su una chat che ha già una bozza: il testo di prima, più gli eventuali tasti dell'operatore nel caso 7003. La proposta ripristinata passa proprio da lì. Va aggiunto alla prova a invio spento: `invio-prova` due volte di seguito, controllando che il testo compaia una volta sola.
- **R-1094CRM-6 BASSA.** Il test al confine calcola la soglia dalla costante (`tests/test_unit_crm.py:5774`): fissa l'operatore di confronto ma non il valore del margine (con 2000 resta verde). La parte «test» di R-1093CRM-1 non è chiusa. Serve il letterale 7200.
- **R-1094CRM-7 COSMETICA.** `reports/crm/guida.md:64` dice che la proposta «entra nella prossima lista», ma ci entra solo dopo che la lista attuale è finita o annullata. Sonda: `lista-prepara` lanciato subito dopo l'errore risponde «3 già in una lista approvata non ancora finita». Inoltre la CLI scrive «Altre 1 proposte».

**Rischi esclusi**
- Non ho verificato sul Mac il comportamento vero di osascript, ioreg e WhatsApp: tempi, se un returncode≠0 esclude davvero Invio, se la finestra iniziale di 200 ms cade prima che la chat si apra, la bozza. Non è riproducibile qui e non ho chiesto comandi sul Mac.
- Non ho rifatto il controllo del motore dei testi: questo diff non lo tocca.

Memoria aggiornata con la riga #1094-CRM e due lezioni, già committata (383b1566). L'indice dei 5 file è intatto.

File:
- /home/user/Gas/modules/crm/invio.py
- /home/user/Gas/modules/crm/store.py
- /home/user/Gas/tests/test_unit_crm.py
- /home/user/Gas/reports/crm/guida.md
- /home/user/Gas/.claude/agents/memoria_revisore.md
- /tmp/claude-0/s/489192101350/scratchpad/sonde/sonda_doppio.py (sonda del doppio invio)

### Nono giro — review #1095-CRM (verdetto integrale)

## VERDETTO: APPROVATO CON RISERVE

**Cosa ho esaminato.** Il diff staged aggiornato in `/home/user/Gas` (claude/nifty-galileo-3k7kbm, base 224589b4): 5 file, +402/−45, sha256 652c04a2 con `scripts/hash_diff_staged.sh`, uguale prima e dopo il commit della memoria. Il motore nell'indice coincide con il worktree e `diff --check` è pulito. Ho confrontato il nuovo indice con la copia revisionata nel giro #1094-CRM.

**Test.** 309 test CRM verdi due volte sul file intero: una normale e una con `GAS_CRM_WHATSAPP_AUTO`, `GAS_CRM_INVIO_ORE` e `GAS_CRM_INVIO_PAUSA` esportati. Wall of Shame: niente da segnalare.

**Elementi del diff esaminati**
1. `modules/crm/invio.py:112`: la costante `BOZZA_DA_CANCELLARE`. La usano il pre-controllo (`modules/crm/invio.py:372`), ioreg non leggibile (`modules/crm/invio.py:317`) e tutti i casi sicuri dello script (`modules/crm/invio.py:349`). Rischio esaminato: il doppio invio di R-1094CRM-1. In invio.py non resta nessun «mandalo a mano»; ne parla solo il commento in testa e la docstring di `ErroreInvio`, riferita ai casi incerti. Sonda 7003: nota «cancellalo e non mandarlo a mano, la proposta torna da approvare», stato «da_approvare». Esito: ok.
2. `modules/crm/invio.py:326-349`: l'etichetta ora è «pressione di Invio», e il caso è sicuro solo con `rc > 0`. Con rc −9 esce «osascript interrotto… non si sa» e la proposta resta «inviata». Il timeout dà «pressione di Invio: nessuna risposta…; non si sa se è partito… (la proposta resta «inviata»)», senza più «Invio NON premuto». Esito: ok, con la nota cosmetica R-1095CRM-2.
3. `modules/crm/invio.py:643-655`: prima si segna la riga (con protezione), poi si ripristina. Rischio: un rinvio automatico se la scrittura nel DB fallisce. Se la riga non si segna, la proposta resta «inviata» e il giro dopo la tratta come «esito sconosciuto». Esito: ok, con R-1095CRM-1.
4. `tests/test_unit_crm.py:5776`: soglia letterale 7200. `tests/test_unit_crm.py:5798`, `tests/test_unit_crm.py:5829` e `tests/test_unit_crm.py:5853` coprono casi sicuri, casi incerti e ordine riga/ripristino. Esito: ok.

**Mutanti** (su una copia dell'indice nello scratchpad). Muoiono tutti e 10:
- margine 2000;
- rc<0 sicuro, rc≠0 sicuro;
- ValueError sicuro;
- «o mandalo a mano» rimesso nel testo;
- ripristino prima della riga;
- 7003 e 7004 incerti;
- suffisso incerto tolto;
- etichetta vecchia.

Le riserve R-1094CRM-1..7 sono chiuse, compresa la prova doppia di `invio-prova` in `reports/crm/guida.md:62`.

**Finding**
- **R-1095CRM-1 BASSA (sonda).** Se `ripristina_non_inviata` fallisce, la riga è già salvata nel DB con «cancellalo e non mandarlo a mano, la proposta torna da approvare», ma la proposta resta «inviata». Solo l'uscita del comando dice «ATTENZIONE… resta «inviata»» (`modules/crm/invio.py:655`). La stessa contraddizione appare nell'uscita quando la riga non si segna (`modules/crm/invio.py:643-647`). La direzione è sicura: nessun doppio invio. Al peggio un messaggio non parte più senza che la scheda lo dica.
- **R-1095CRM-2 COSMETICA.** Un rc<0 con «7003» nello stderr produrrebbe un testo con «torna da approvare» più il suffisso «resta «inviata»» (`modules/crm/invio.py:333-349`). Il caso è quasi impossibile: con un errore dello script osascript esce con 1.

**Rischi esclusi**
- Non ho verificato sul Mac il comportamento di osascript, ioreg e WhatsApp, né la bozza già presente quando si riapre la chat: non è riproducibile qui, e la prova doppia di `invio-prova` è scritta in guida e nello stato.
- Non ho revisionato `reports/stato_progetto.md`, `reports/ultimo_report.md` e `reports/diff_sessione.md`: sono modificati ma non in staging.

Memoria aggiornata con la riga #1095-CRM (nessuna lezione nuova), già committata (9f7c9618). L'indice dei 5 file è intatto.

File:
- /home/user/Gas/modules/crm/invio.py
- /home/user/Gas/tests/test_unit_crm.py
- /home/user/Gas/reports/crm/guida.md
- /home/user/Gas/.claude/agents/memoria_revisore.md
- /tmp/claude-0/s/489192101350/scratchpad/sonde/sonda2.py (sonda dei percorsi d'errore)

### Decimo giro — review #1096-CRM (verdetto integrale)

## VERDETTO: APPROVATO CON RISERVE

**Review #1096-CRM.** Diff staged su fbb1a862: 4 file, +167/−19. Lo sha256 del diff staged, calcolato con `scripts/hash_diff_staged.sh`, è `cc08daa3…` ed è rimasto uguale dopo il commit della memoria. Per i 4 file del motore il worktree coincide con l'indice e `git diff --cached --check` è pulito. I 315 test CRM passano. I 59 test dell'invio passano anche con `GAS_CRM_WHATSAPP_AUTO`, `GAS_CRM_INVIO_ORE` e `GAS_CRM_INVIO_PAUSA` esportati. Dei mutanti (provati su una copia dell'indice nello scratchpad) 9 muoiono e 5 sopravvivono, elencati sotto. Nessun antipattern del Wall of Shame: il diff non tocca la history né simula tool.

**Elementi del diff esaminati**

1. `modules/crm/invio.py:105` — `key code 36` ora sta dentro un `try` che rilancia l'errore come 7099. Rischio esaminato: un errore sul tasto stesso classificato come sicuro. Esito: ok. Dopo il `try` non c'è altro, quindi ogni altro errore dello script arriva prima del tasto.
2. `modules/crm/invio.py:346` — un 7099 è sicuro solo con rc > 0 e permesso negato. Rischio esaminato: doppio invio.
   - La regola in sé è prudente: col permesso negato macOS rifiuta il tasto prima di mandarlo.
   - Il riconoscimento del permesso però è fragile, vedi R-1096CRM-1. Esito: riserva.
3. `modules/crm/invio.py:361` e `modules/crm/invio.py:367` — un errore sconosciuto con rc > 0 ora è incerto; con rc < 0 è sempre incerto, anche se lo stderr ha un codice riconosciuto. Rischio esaminato: falsi «sicuro». Esito: ok, R-1095CRM-2 chiusa. I mutanti «sconosciuto sicuro» e «rc<0 con codice sicuro» muoiono.
4. `modules/crm/invio.py:383` e `modules/crm/invio.py:393` — `invia` controlla numero e Mac prima di aprire la chat; un errore di `apri` dà `BOZZA_FORSE`, un errore dopo l'apertura (anche ioreg che non parte) dà `BOZZA_DA_CANCELLARE`. Rischio esaminato: bozza non segnalata. Esito: ok. Muoiono i mutanti «apri senza BOZZA_FORSE», «niente pre-controllo numero», «bozza mai aggiunta» e «dopo l'apertura non sicuro».
5. `modules/crm/invio.py:697` — la lista si chiude se tutte le righe hanno un esito, altrimenti il messaggio dice come continuare. Rischio esaminato: chiudere una lista senza averne letto le righe. Esito: ok. `righe_lista` non solleva mai (`modules/crm/store.py:1519`, che usa `_leggi`), la guardia `righe_ora and` regge e gli errori di `chiudi_lista` sono intercettati. Muoiono «non chiude sull'ultima» e «chiude sempre».
6. `modules/crm/__main__.py:526` — `_intero_almeno_uno` rifiuta 0, i negativi e i non interi con exit 2, prima di aprire il DB. Esito: ok.
7. `reports/crm/guida.md:64` — la guida elenca i casi incerti e spiega come continuare una lista dopo un errore. Esito: ok, coerente col codice.

**Finding**

- **R-1096CRM-1 BASSA (provato con una sonda)**: nel ramo 7099 il permesso negato si riconosce cercando dei testi in tutto lo stderr di osascript.
  - Lo stderr comincia con gli offset di carattere dell'errore («inizio:fine:»), e `_permesso_mancante` cerca anche «1002».
  - Ho calcolato che 1002 è proprio l'offset di «messaggio» nella riga `on error messaggio` (`modules/crm/invio.py:107`). Oggi l'errore sta a 1020:1076 e non scatta.
  - Se lo script si accorcia di 18 caratteri, un timeout di System Events dopo il tasto (stderr «1002:1058: … AppleEvent timed out. (7099)») diventa «sicuro»: ho ottenuto `non_partito=True` col canale finto. La direzione è quella pericolosa; il rischio è attenuato dal fatto che l'operatore deve riapprovare la lista e troverebbe il messaggio già partito in chat.
  - C'è anche un secondo effetto: `on error messaggio` perde il numero dell'errore originale, quindi su un Mac in italiano il permesso negato probabilmente finisce fra gli incerti. Questa è la direzione sicura.
  - Correzione suggerita: `on error m number n` e, se `n` è un codice di permesso negato, rilanciare con un codice dedicato da classificare come sicuro, invece di cercare parole nello stderr.
- **R-1096CRM-2 BASSA**: due mutanti nella direzione pericolosa sopravvivono.
  - M1: «7099 + permesso con rc < 0 → sicuro» (`modules/crm/invio.py:347`). Manca il test con rc < 0.
  - M2: «ramo 7099 tolto» (`modules/crm/invio.py:346`). Oggi è equivalente, salvo un messaggio di System Events che contenga «primo piano», «7001» o «schermo bloccato»: nessun test fissa che un 7099 del genere resti incerto.
- **R-1096CRM-3 COSMETICA**:
  - Sopravvivono M8 (pre-controllo del Mac tolto: cambia solo il testo), M11 (chiusura senza righe lette: la guardia di `modules/crm/invio.py:698` è giusta ma non testata) e M12 (testo della bozza ripetuto due volte).
  - Quando la lista si chiude nel ramo d'errore il riassunto non lo dice: `finita` resta False e una chiusura fallita finisce solo nel log. Lo stato si vede comunque in `testo_lista`.
  - Nei test nuovi ci sono tre righe vuote di fila e un `tmp_path` che non serve.

R-1095CRM-1 BASSA resta aperta, già tracciata in `reports/stato_progetto.md`.

**Cosa non ho verificato**: comportamento reale sul Mac. Non ho potuto controllare che lo script compili in osascript, gli offset che osascript stampa davvero, il testo del permesso negato su macOS in italiano, né il tasto con l'Accessibilità revocata: osascript non esiste in questo container e non ho chiesto comandi sul Mac. Non ho rivisto `reports/stato_progetto.md`, `reports/ultimo_report.md` e `reports/diff_sessione.md`: sono modificati nel worktree ma non in staging, quindi fuori da questa review.

Memoria aggiornata con la riga #1096-CRM e una lezione nuova (offset nello stderr di osascript, numero dell'errore perso in `on error`), committata da sola in a2cddc8e: /home/user/Gas/.claude/agents/memoria_revisore.md

### Undicesimo giro — review #1097-CRM (verdetto integrale)

## VERDETTO: APPROVATO CON RISERVE

**Review #1097-CRM.** Diff staged sulla stessa base fbb1a862: 4 file, +190/−19. Lo sha256 del diff staged, calcolato con `scripts/hash_diff_staged.sh`, è `423e56dd…` e non cambia dopo il commit della memoria. Per il motore il worktree coincide con l'indice e `git diff --cached --check` è pulito. I 316 test CRM passano sia normali sia con `GAS_CRM_WHATSAPP_AUTO`, `GAS_CRM_INVIO_ORE` e `GAS_CRM_INVIO_PAUSA` esportati. Rispetto a #1096-CRM cambiano solo il ramo 7099 e i test; `modules/crm/__main__.py` e `reports/crm/guida.md` sono identici.

**Elementi del diff esaminati**

1. `modules/crm/invio.py:346` — un errore sul tasto Invio (7099) ora è sempre incerto: in quel ramo non si cercano più testi né numeri nello stderr.
   - Rischio esaminato: doppio invio per un errore preso per permesso negato (R-1096CRM-1).
   - Prova con lo stderr nel formato di osascript, col canale finto:
     - «1002:1058: … AppleEvent timed out. (7099)» → incerto;
     - permesso negato proprio sul tasto → incerto;
     - permesso negato prima del tasto (-1743) e 7003 → restano sicuri, ed è giusto perché arrivano prima del tasto.
   - Esito: ok, R-1096CRM-1 chiusa.
2. `modules/crm/invio.py:358` — il controllo del permesso negato resta solo per gli errori fuori dal `try`. Rischio esaminato: collisione fra codici e offset. Esito: ok. Gli errori prima del tasto hanno offset sotto 925 (al massimo 3 cifre, quindi niente «1002») e sono davvero prima del tasto: classificarli sicuri è corretto.
3. `tests/test_unit_crm.py:5682` — tre casi nuovi: «1002:1058 … (1002) (7099)», 7099 con «primo piano / schermo bloccato / 7001», 7099 con rc −9. Esito: ok. I mutanti «7099 + permesso → sicuro» (con e senza il controllo rc > 0) e «ramo 7099 tolto» muoiono: R-1096CRM-2 chiusa.
4. `tests/test_unit_crm.py:5963` — `test_errore_in_lista_senza_righe_lette_non_chiude`: errore sulla prima riga, seconda lettura delle righe vuota, la lista resta approvata. Rischio esaminato: un test che non isola davvero la guardia di `modules/crm/invio.py:698`. Esito: ok. L'unico altro uso di `self.righe_lista` nello store (`modules/crm/store.py:1546`, in `approva_lista`) gira prima del monkeypatch, e il mutante «chiude senza righe lette» muore.

**Riserve aperte**

- **R-1096CRM-3, resto (COSMETICA)**: tenuta come nota, come indicato dal coordinatore.
  - Due mutanti sopravvivono: M8 (pre-controllo del Mac tolto, cambia solo il testo) e M12 (testo della bozza ripetuto due volte).
  - Il riassunto non dice che la lista si è chiusa nel ramo d'errore.
  - Nei test ci sono tre righe vuote di fila, anche prima del test nuovo, e un `tmp_path` che non serve in `test_script_tasto_invio_in_un_try`.
- R-1095CRM-1 BASSA resta invariata e già tracciata.

**Compromesso accettato**: se il permesso Accessibilità viene tolto a metà lista, il tasto dà errore e la proposta resta «inviata» anche se non è partita. È la direzione sicura: il giro si ferma, la nota dice «controlla in WhatsApp» e la guida dice di mandarlo a mano se non è partito, quindi niente doppio invio.

**Cosa non ho verificato**: comportamento reale sul Mac. Non ho potuto controllare che lo script compili in osascript, gli offset che osascript stampa davvero e il testo del permesso negato in italiano: osascript non esiste nel container e non ho chiesto comandi sul Mac. Non ho rivisto `reports/stato_progetto.md`, `reports/ultimo_report.md` e `reports/diff_sessione.md`: sono modificati nel worktree ma non in staging, quindi fuori da questa review.

Memoria aggiornata con la riga #1097-CRM («nessuna lezione nuova») e committata da sola in 89222f6f; l'indice dei 4 file è intatto: /home/user/Gas/.claude/agents/memoria_revisore.md

## §5 DELTA TEST DEL MOTORE

- `tests/test_unit_crm.py`: 253 → 316 passati (3 test aggiornati ai testi nuovi, 63 nuovi; canale WhatsApp sempre finto). Il file intero passa (316) anche con le cinque variabili dell'invio esportate.
- `tests/test_unit_kernel.py` (nessuna modifica, lanciato per controllo): `=== RIEPILOGO: 1445 PASS, 0 FAIL ===`.
- Nessuna modifica a `gas.py`.

## §6 STATO CI

Run sul branch alla scrittura (`gh api actions/runs?branch=claude/nifty-galileo-3k7kbm`, le ultime 3):

```
51615651096 verifica-bot fbb1a862 completed success
51615647467 CI fbb1a862 completed success
51608631557 verifica-bot 224589b4 completed success
```

Check-runs su fbb1a862 (testa precedente della PR, fine-task del terzo giro): `unit-suite` success, `handoff-check` success, `verifica-bot` success (verdetto del bot APPROVATO CON RISERVE, pullrequestreview-6498205136: V-1 BASSA, V-2 COSMETICA, corrette in questo giro).
Check-runs su 224589b4: `unit-suite`, `handoff-check`, `verifica-bot` success. Su ec295668: `unit-suite`, `handoff-check` success, `verifica-bot` failure (V-1 MEDIA, corretta).

Mappatura dei commit:
- a2cddc8e, 89222f6f, 8edcdfbb (questo giro, non pushati prima di questo fine-task): nessuna run su questi SHA (la run del push testerà solo la testa, cioè il commit di fine-task che contiene questo handoff).
- Commit di fine-task (questo handoff): run non ancora disponibile alla scrittura dell'handoff.
- 383b1566, 9f7c9618, a2b58cd5: testati solo attraverso la testa fbb1a862 (run 51615647467, success).
- 3d1ca9d8, 545d375f, 9a456d74, 43ca3665, 23089c4e, e3d13034, 7bd806ef, 1b31255f: testati solo attraverso la testa 224589b4 (run 51608629554, success).
- 13e382a7, cbbf72fd, c9050796, 1d91a625: testati solo attraverso la testa ec295668 (run 51502301254, success).

## §7 RISERVE APERTE

- Bot sulla #554: su ec295668 V-1 MEDIA e V-2 COSMETICA corrette; su 224589b4 (pullrequestreview-6497787988) V-1, V-2 BASSE e V-3 COSMETICA corrette; su fbb1a862 (pullrequestreview-6498205136) V-1 BASSA e V-2 COSMETICA corrette; serve il verdetto sulla testa nuova.
- Verifica esterna sulla #554: su ec295668 (https://github.com/Gasss23/Gas/pull/554#issuecomment-8019690220) V-1…V-7 corrette; su 224589b4 (https://github.com/Gasss23/Gas/pull/554#issuecomment-8037220274) V-1 MEDIA, V-2…V-5 BASSE, V-6 COSMETICA corrette; su fbb1a862 (copia pubblicata dall'agente principale: https://github.com/Gasss23/Gas/pull/554#issuecomment-8038963557) V-1…V-3 BASSE e V-4…V-6 COSMETICHE corrette; serve una quarta verifica sulla testa nuova.
- Revisore: le riserve di #1090…#1094-CRM, R-1095CRM-2 e R-1096CRM-1/2 sono chiuse nei commit successivi. Aperte: R-1095CRM-1 BASSA (ripristino fallito: la riga dice «torna da approvare» ma la proposta resta «inviata»; direzione sicura) e R-1096CRM-3 COSMETICA (mutanti vivi solo sul testo; il riassunto non dice che la lista si è chiusa nel ramo d'errore; righe vuote e un `tmp_path` inutile nei test).
- Limite dichiarato (non una riserva del revisore): comportamento reale di WhatsApp per Mac, AppleScript, `ioreg` e `caffeinate` non provato; «inviata» = Invio premuto con WhatsApp in primo piano, schermo sbloccato e nessuno alla tastiera.
- Restano quelle nello stato (V-1 BASSA della #550 in attesa della PR di CLAUDE.md, R-1068CRM-1, R-1069CRM-1/2, V-1 BASSA e V-3 COSMETICA del bot sulla #533, V-2 COSMETICA della #493: stato oltre le 100 righe).

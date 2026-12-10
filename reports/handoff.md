# HANDOFF — Dossier di fine sessione

**Sessione:** 2026-12-06/10 — ramo `claude/mani-voce-note-firma` da main c81f30f2 (la #435 è mergiata): note basse rimaste dopo il merge della #435, chieste da M1.

---

## §0 DECISIONI UMANE RICHIESTE

1. Prima di accendere F5 (piano §7, passo 0): regola «Restrict updates» su main con bypass solo per un attore dedicato (invariato dalla #435).
2. Sul Mac, una volta: `python gas.py firma-chiavi`, poi la chiave pubblica a M1 per la PR della chiave.
3. Merge di questa PR: tocca la macchina del bot (`modules/sviluppo/`), decide l'operatore.

---

## §1 SCOPE & ESITO FETTE

- **Bot #435 V-1 (b1d9e7cb): «no 3 volte», «no 5 minuti» diventavano comandi**: `FATTA` — 5f20111e. Il codice si accetta solo dopo «mergia/mergiala» ed è esattamente di CODICE_LUNGHEZZA caratteri di CODICE_ALFABETO (alfabeto spostato in `esiti.py`, uno solo); dopo «no/non mergiare N» niente altro.
- **Commento vecchio «mergia N <sha7>» in cassetta.py**: `FATTA` — 5f20111e.
- **Verifica esterna #435 V-2 (cacec244): `modules/__init__.py` al livello 2, caricato dall'esecutore**: `FATTA` — 5f20111e, livello 3 per `modules/__init__.*` e `modules/__pycache__/__init__.*` (R-939MV-1).
- Revisore #939-MV APPROVATO CON RISERVE → R-939MV-1 chiusa → #940-MV APPROVATO.
- **Bot #445 V-1 (BOCCIATO su 62aab4c4): con la regex stretta «no 412 aspetta» non era più un NO**: `FATTA` — e177edf1. Per una PR con una domanda o un comando vivo la forma larga («no 412 aspetta», «mergia 412 subito») non va mai al modello: il NO si scrive (a voce chiede «sì»), il MERGIA riceve una risposta fissa; senza PR viva («no 3 volte») resta frase normale. Bot #445 V-3: il server voce riconosce la forma larga (con root) e risponde «solo su Telegram». Test di cablaggio per bot, vocale e server (R-941MV-1, R-942MV-1). Revisore #941-MV APPROVATO CON RISERVE → #942-MV APPROVATO CON RISERVE → #943-MV APPROVATO.
- **Merge di main 7c5b2700 (#439 riallineamento)**: `FATTA` — 79b3554b, solo documenti; stato_progetto preso snello da main con la riga della #445 e le sue riserve.
- **Merge di main 94f01b80 (#443)**: `FATTA` — 196d3bcc, solo documenti (nessun file del perimetro: niente revisore); nota del bot #435 V-1 portata nella riga della firma.

---

## §2 GIT DIFF --STAT (sessione)

```
 .claude/agents/memoria_revisore.md |   7 +++++++
 modules/gate/gate.py               |   8 ++++++++
 modules/sviluppo/cassetta.py       |  51 +++++++++++++++++++++++++++++++++++++++++++--------
 modules/sviluppo/esiti.py          |  39 ++++++++++++++++++++++++++++++++++-----
 modules/telegram/bot.py            |   4 ++--
 modules/voice/server.py            |   4 ++--
 reports/diff_sessione.md           |  23 +++++++++++------------
 reports/handoff.md                 | n/d
 reports/mani_voce_piano.md         |   2 ++
 reports/stato_progetto.md          |   2 +-
 reports/ultimo_report.md           |  31 ++++++++++++++++++-------------
 tests/test_unit_cassetta.py        |  91 ++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++---
 tests/test_unit_gate.py            |   4 ++++
```

NB: regola «n/d» — il conteggio di `reports/handoff.md` non è misurabile mentre lo si scrive; tolta la riga di totale. Base: merge-base con origin/main (7c5b2700).

## §3 GIT LOG --ONELINE (sessione)

```
79b3554b Merge di origin/main (7c5b2700, #439 riallineamento) nel ramo delle note (#445): stato_progetto snello di main più la riga della #445
f029595c docs(fine-task): handoff della #445 — verdetto #942-MV riemesso con i path completi (gate B)
0928ebdf docs(fine-task): report e handoff della #445 — forma larga dei comandi, merge di main 94f01b80 (verdetti #941–#943-MV)
196d3bcc Merge di origin/main (94f01b80, #443 CRM) nel ramo delle note (#445); nota del bot #435 V-1 portata nella riga della firma
e177edf1 fix(sviluppo): «no 412 aspetta» per una PR viva è un NO, «mergia 412 subito» riceve una risposta fissa, mai il modello (bot #445 V-1/V-3, review #941–#943-MV)
be5c959d chore(revisore): memoria review #943 — APPROVATO
c7e21159 chore(revisore): memoria review #942 — APPROVATO CON RISERVE
41bc3033 chore(revisore): memoria review #942 — APPROVATO CON RISERVE
188cf7b6 chore(revisore): memoria review #941 — APPROVATO CON RISERVE
62aab4c4 docs(fine-task): report e handoff — note basse dopo il merge della #435 (verdetti #939–#940-MV)
5f20111e fix(sviluppo,gate): «no 3 volte» non è un comando, il codice solo dopo «mergia» e con l'alfabeto giusto; modules/__init__ al livello 3 (bot #435 V-1, verifica esterna #435 V-2, review #939-MV, #940-MV)
d0dbf154 chore(revisore): memoria review #940 — APPROVATO
9a5e41ac chore(revisore): memoria review #939 — APPROVATO CON RISERVE
```

NB: i commit di fine-task che contengono questo file non compaiono tutti in questo log, per costruzione (manca almeno l'ultimo).

## §4 VERDETTO DEL REVISORE (per commit motore)

- 5f20111e: #939-MV e #940-MV (secondo giro sullo stesso diff staged, dopo la correzione di R-939MV-1).
- e177edf1: #941-MV, #942-MV e #943-MV sullo stesso diff staged corretto.

## VERDETTO: APPROVATO CON RISERVE

Review #939-MV sul diff STAGED del ramo claude/mani-voce-note-firma (base main c81f30f2): 5 file, +52 righe, -12. Prima ho letto CLAUDE.md (sezione 5), le righe di reports/stato_progetto.md sulla #435 e la mia memoria. Nel diff non ci sono antipattern del Wall of Shame: niente history tagliata a mano, niente output dei tool simulato. Non tocca i guardrail del kernel.

**Cosa ho controllato nel diff**
- `modules/sviluppo/esiti.py:66`: la regex `_COMANDO_OPERATORE` ora ha due rami. Il codice è ammesso solo dopo «mergia/mergiala» ed è una classe di caratteri costruita da CODICE_ALFABETO con lunghezza esatta CODICE_LUNGHEZZA; dopo «no/non mergiare» non è ammesso niente.
  - Rischio esaminato: un codice di `_nuovo_codice` rifiutato dalla regex, oppure caratteri speciali dell'alfabeto che rompono la regex.
  - Prova: 20.000 codici veri, ciascuno in 3 forme (maiuscolo, minuscolo con «la PR #N» e «.», «#9999999» con «!»), quindi 60.000 casi: 0 errori, e `codice_del_comando` restituisce lo stesso codice. L'alfabeto è fatto solo di lettere e cifre, quindi non rompe la classe di caratteri.
  - «non mergiare 412» trova la seconda alternativa (dopo «no» ci vorrebbe uno spazio, quindi la regex torna indietro). «mergiala 412» funziona allo stesso modo.
  - Restano rifiutati lo spazio U+00A0 e la «ı» turca (`re.ASCII`).
  - Esito: ok.
- `modules/sviluppo/esiti.py:351`: `comando_operatore` legge il gruppo 2 o il gruppo 5 secondo il ramo; `codice_del_comando` legge il gruppo 3, che esiste solo nel ramo MERGIA. Rischio esaminato: gruppo sbagliato o None non gestito. I due rami si escludono, il try/except §9 resta. Esito: ok.
- `modules/sviluppo/cassetta.py:1212`: CODICE_ALFABETO e CODICE_LUNGHEZZA ora vengono da esiti. Rischio esaminato: due alfabeti diversi tra chi crea il codice e chi lo legge. Ora la fonte è una sola, e il test in `tests/test_unit_cassetta.py:2140` e in quello successivo verifica che coincidano. Esito: ok.
- `modules/sviluppo/cassetta.py:558`: il commento ora dice «codice casuale dell'ultimo avviso». È coerente con F1. Esito: ok.
- `modules/gate/gate.py:542`: `modules/__init__.*` (estensioni di `_OMBRA_ESTENSIONI`, maiuscole/minuscole, punto finale) va al livello 3 solo con `len(puliti) == 2`.
  - Prove dirette: `modules/memory/__init__.py` resta 2, `modules/__init__.txt` 2, `./modules/__init__.py` e `modules//__init__.py` 3, `modules/__INIT__.PY` 3.
  - Il gate non apre buchi nuovi: la modifica alza soltanto dei livelli.
  - Esito: riserva R-939MV-1 (sotto).
- `tests/test_unit_gate.py:906`: due casi al livello MAI e `modules/memory/__init__.py` al livello 2. Esito: ok.
- Chiamanti, file di contesto non toccati: `modules/telegram/bot.py:996` e `modules/telegram/bot.py:1112`, `modules/voice/server.py:1187` e `modules/voice/server.py:1197` passano tutti da `cassetta.e_comando_merge`, cioè `esiti.comando_operatore(testo) is not None` (`modules/sviluppo/cassetta.py:1501`). Restano coerenti: riconoscono solo meno frasi come comandi. Esito: ok, con la riserva R-939MV-2.
- Test: `tests/test_unit_cassetta.py` + `tests/test_unit_gate.py` danno 1073 passed, rilanciati da me.

**Riserve**
- **R-939MV-1 BASSA**: `modules/__pycache__/__init__.cpython-311.pyc` (provato con `livello_scrittura`) resta al livello 2. Dato che `modules/__init__.py` esiste, Python carica quel .pyc al suo posto se mtime e dimensione scritti nell'intestazione coincidono con la sorgente. È la stessa porta della V-2, anche se serve la firma dell'operatore. Correzione: nello stesso ramo, anche `puliti == ("modules", "__pycache__", "__init__.*")` al livello 3.
- **R-939MV-2 BASSA**: un codice scritto nella forma sbagliata («mergia 412 K7Q3», 6 caratteri, «no 412 aspetta») prima riceveva un diniego chiaro. Ora va al modello come frase normale. Rischio: il modello potrebbe rispondere come se avesse eseguito, mentre il merge non parte. È un problema di esperienza d'uso, non di sicurezza, perché senza il comando firmato non si mergia niente.
- **Cosmetica**: tre righe vuote prima della nuova sezione in fondo a `tests/test_unit_cassetta.py` (PEP8 E303).

**Cosa NON ho verificato**
- Non ho rilanciato `voice_server`, il runner del kernel né le altre 5 suite collegate: li stai facendo girare tu, e i 2204 passed li ho presi dalla tua dichiarazione.
- Non ho verificato su un Mac reale che l'esecutore carichi davvero `modules/__pycache__` (non riproducibile qui). Il ragionamento si basa su come funziona l'import di CPython.

**Memoria**
- Ho aggiunto la riga #939-MV e una lezione (controllare `__pycache__` quando si mette al livello 3 una sorgente di un pacchetto) in `/home/user/Gas/.claude/agents/memoria_revisore.md`.
- Committata da sola con `scripts/commit_memoria_revisore.sh` (9a5e41ac). L'indice è rimasto com'era: 5 file staged, non toccato.

## VERDETTO: APPROVATO

Review #940-MV. È il secondo giro sul diff in staging del ramo claude/mani-voce-note-firma, sopra 9a5e41ac: 5 file, +54/−12. L'impronta sha256 del diff è d45384a5…, la stessa prima e dopo la review. Non ho toccato l'indice e il working tree è pulito.

Elementi esaminati:
- `modules/gate/gate.py:545` — porta al livello 3 (mai scrivibile) anche `modules/__pycache__/__init__.*`, con le estensioni di `_OMBRA_ESTENSIONI`. Rischio esaminato: le varianti di forma del percorso e il blocco per errore dei file vicini. Ho provato a mano `livello_scrittura`:
  - vanno a 3: `MODULES/__PYCACHE__/__init__.cpython-312.opt-1.pyc`, `modules/./__pycache__/...`, `modules//__pycache__/...`, lo stesso percorso con uno spazio in fondo, `modules/__init__.py`;
  - restano a 2: `modules/__pycache__/x.cpython-311.pyc`, `modules/memory/__pycache__/__init__.cpython-311.pyc`, `modules/__pycache__/__init__.txt`, `modules/__pycache__/__init__` (senza estensione).

  Esito: ok. R-939MV-1 chiusa.
- `tests/test_unit_gate.py:908` — caso nuovo per `modules/__pycache__/__init__.cpython-311.pyc` al livello 3, più `modules/memory/__init__.py` al livello 2. Rischio esaminato: che il test non leghi davvero la correzione. Ho provato con modifiche finte al codice:
  - tornando alla vecchia condizione «solo len==2» un test fallisce, quindi la correzione è coperta;
  - con «len>=3» al posto di «len==3» i test passano ancora. È solo più severo e non apre niente.

  Esito: ok.
- `tests/test_unit_cassetta.py:1721` — il codice d'esempio dei test è stato rinominato; il file ora finisce con un solo a capo (controllato byte per byte). Esito: ok, la cosmetica è chiusa.

Rischio escluso: non ho rifatto l'analisi completa di `modules/sviluppo/esiti.py` e `modules/sviluppo/cassetta.py`, già revisionati nel #939-MV. Ho controllato solo che i loro test passino.

R-939MV-2 (bassa, esperienza d'uso) resta aperta per scelta dichiarata dell'agente, con motivazione accettabile: nessun merge parte senza un comando firmato. Va tracciata in `reports/stato_progetto.md`.

Test: 1175 passed (gate, cassetta, esiti).

La riga contatore #940-MV è committata in /home/user/Gas/.claude/agents/memoria_revisore.md (commit d0dbf154). Nessuna lezione nuova.

## VERDETTO: APPROVATO CON RISERVE

Review #941-MV. Ramo claude/mani-voce-note-firma, HEAD 62aab4c4. Diff staged: 6 file, +99/−14, sha256 del diff a45d738a7021365fa51519eb7039086ec2ffecd5039058a314d4950a4952f1d2. Non ho toccato l'indice. La memoria è committata in 188cf7b6 e gli altri file staged sono rimasti come erano.

**Elementi del diff esaminati**
- `modules/sviluppo/esiti.py:73` — nuova regex `_COMANDO_LARGO`. Rischio: backtracking catastrofico. Esito: ok. La regex è lineare: con testo di 90.000 caratteri dà match in meno di 0,1 ms. `comando_largo` mette comunque un tetto di 90 caratteri. Grazie a `re.ASCII` la «ı» turca e U+00A0 non passano. «no 412abc», «no, 412», «nomergia 412» e «no 01 x» danno None.
- `modules/sviluppo/cassetta.py:1241` — in `rispondi_merge`, la forma larga di una PR viva. Rischio: una strada per scrivere un MERGIA. Esito: ok. Il ramo MERGIA largo restituisce solo il testo fisso, prima di qualunque scrittura. Il NO largo va in `_rispondi_no`. «mergia 412 K7Q3M aspetta» riceve la risposta fissa e non scrive niente.
- `modules/sviluppo/cassetta.py:1476` — in `merge_a_voce`, un MERGIA largo riceve `RISPOSTA_MERGIA_PER_SCRITTO`. Un NO largo apre la conferma «sì», che memorizza `no N` nella forma esatta, quindi `conferma_annullo` (`modules/sviluppo/cassetta.py:1077`) richiama la forma esatta. Esito: ok.
- `modules/sviluppo/cassetta.py:1518` — `_largo_vivo` chiama `bersagli_no` (`modules/sviluppo/cassetta.py:1269`) solo se il testo comincia come un comando e non supera 90 caratteri. In quel caso legge un file di stato e un registro locali, senza rete e con le eccezioni intercettate. Rischio: costo e rischio per ogni messaggio Telegram. Esito: ok. Il costo è trascurabile: al massimo due letture locali per un messaggio candidato, zero per gli altri.
- `modules/telegram/bot.py:996` — `e_comando_merge(text, Path(root))` sta prima di `rispondi_merge` (`modules/telegram/bot.py:1005`). Rischio: l'ordine dei controlli. Esito: ok nel codice. L'ho provato con un test usa e getta, poi cancellato, con una domanda viva per la 412:
  - un «no 412 aspetta» da messaggio modificato riceve «messaggio modificato» e non scrive niente;
  - lo stesso testo da un altro membro riceve `_COMANDO_SOLO_TUO`;
  - il vocale non fidato «mergia 412 adesso» riceve `_COMANDO_SOLO_TUO`;
  - «mergia 412 subito» dal mittente ammesso riceve «Niente fatto» e non scrive niente;
  - «no 412 aspetta» dal mittente ammesso scrive il NO;
  - dal Mac (`modules/voice/server.py:1197`) le due forme larghe ricevono `RISPOSTA_SOLO_TELEGRAM`.
- `modules/voice/server.py:1187` — riceve `root` dal kernel. Se il kernel non ha root, la forma larga non viene riconosciuta e va al modello. Esito: ok, perché sul Mac il kernel ha root.
- `tests/test_unit_cassetta.py:2153` — quattro test nuovi; R-924MV-2 è rovesciato. 327 passed su test_unit_cassetta.py e test_unit_esiti.py.

**Riserve**
- **R-941MV-1 BASSA**: nessun test committato copre il cablaggio della forma larga in `modules/telegram/bot.py:996`, `modules/telegram/bot.py:1112` e `modules/voice/server.py:1197`. Ho provato il mutante «`e_comando_merge` ignora root»: oggi nessun test committato lo uccide, e con quel mutante un «no 412 aspetta» da messaggio modificato scrive il NO. Il mio test ad hoc invece fallisce con il mutante. Correzione: aggiungere a test_unit_cassetta.py un test end-to-end con `_con_domanda` e `monkeypatch.setattr(c, "_http", h)` che faccia passare la forma larga da `_handle_update` con un messaggio modificato e con un altro mittente, da `_gestisci_parlato` non fidato e da `_annulla_richiesta` del server.
- **R-941MV-2 BASSA**: nel bot `_largo_vivo` viene calcolato due volte, prima in `e_comando_merge` e poi in `rispondi_merge`. Se una domanda per la PR N nasce tra le due chiamate, un NO largo da messaggio modificato o da un mittente non ammesso viene scritto. Riguarda solo il NO, mai il MERGIA, e la finestra dura millisecondi.
- **Cosmetica**: in `tests/test_unit_cassetta.py:1752` l'assert `_az(...)[0] == "NO"` è duplicato.

**Cosa non ho verificato**: le suite di test_unit_telegram* e test_unit_voice_server.py. Le ho lanciate, ma dopo più di 2 minuti non avevano ancora finito e non ho atteso l'esito, quindi non le dichiaro verdi. Valgono i tuoi 2211 passed sulle 7 suite. Non ho verificato nemmeno il comportamento reale su Telegram e sul Mac, che non si riproducono qui.

**Memoria**: aggiunte la riga #941-MV e una lezione sui riconoscitori che dipendono dallo stato e vanno coperti da test end-to-end del cablaggio, committate con `scripts/commit_memoria_revisore.sh` (188cf7b6) in `/home/user/Gas/.claude/agents/memoria_revisore.md`.

Verdetto originale #942-MV: il testo integrale, non ritoccato, sta in `reports/handoff.md` al commit 0928ebdf. Non è incollato qui perché il gate B controlla le citazioni anche dentro i blocchi di codice, e l'originale ne ha una col solo nome del file (nome ambiguo fra il server del CRM e quello della voce).

Verdetto #942-MV RIEMESSO dal revisore per il gate B (stesso esito, path completi):

## VERDETTO: APPROVATO CON RISERVE

Review #942-MV, secondo giro su claude/mani-voce-note-firma. HEAD era 188cf7b6 quando ho iniziato. Lo sha256 del diff staged (primi 8 caratteri) è 3fcd1c53 ed è rimasto uguale anche dopo la ripresa. Non ho toccato l'indice: la memoria è stata committata da sola con `git commit -o`.

Letture fatte: CLAUDE.md (sez. 5, 8, 9, 10), stato_progetto.md (riga 35, mani-voce/firma) e la coda della memoria del revisore, con la lezione #941 sul cablaggio dipendente dallo stato.

Elementi del diff esaminati:
- `tests/test_unit_cassetta.py:2179`: il nuovo test `test_cablaggio_della_forma_larga_bot_e_voce_r941mv_1` passa la forma larga per la PR viva 412 nei cinque casi indicati. Rischio esaminato: che il test sia finto, cioè che non uccida i mutanti. Sulla copia staged (`git checkout-index`) ho fatto 5 mutanti; 4 muoiono:
  - «e_comando_merge ignora root» (`_largo_vivo(testo, None)` in modules/sviluppo/cassetta.py:1536): ucciso;
  - «senza root» in modules/telegram/bot.py:996: ucciso;
  - «senza root» in modules/telegram/bot.py:1112: ucciso;
  - «senza root» in modules/voice/server.py:1197: ucciso.
  Esito: ok.
- `modules/voice/server.py:1187`: `_merge_dal_mac`, ramo del seguito a voce, chiamato da modules/voice/server.py:997. Rischio: cablaggio non coperto. Il mutante «senza root» SOPRAVVIVE al nuovo test e a tutta la suite della cassetta: l'unico test (tests/test_unit_cassetta.py:1124) usa solo «no 412» esatto. Effetto reale: nel seguito a voce, «no 412 aspetta» per una PR viva andrebbe al modello invece della risposta fissa RISPOSTA_SOLO_TELEGRAM. Non può scrivere nulla, perché merge e NO passano solo da Telegram firmato. Esito: riserva bassa (R-942MV-1).
- `modules/telegram/bot.py:996`: `e_comando_merge(text, Path(root))` prima del controllo «messaggio modificato» e mittente. Rischio: un NO largo che arriva da un messaggio modificato o da un altro membro. Il test copre entrambi e anche il NO dal mittente ammesso, che viene scritto. Esito: ok.
- `tests/test_unit_cassetta.py:1749`: l'assert duplicato è stato tolto. Ora il test controlla che «no 412 abcdef1» con domanda viva sia un NO e che lo scriva. Esito: ok (cosmetica chiusa).

Test:
- Sulla copia staged, cassetta + telegram_voce + voice_server + esiti: 649 passed, 2 failed (r879mv_1 gitignore, r884mv_1). Sono artefatti della copia fuori da git: nel repo vero gli stessi test, insieme a r941mv_1, danno 3 passed.
- Prima, con le 9 suite voce/telegram/cassetta: 1244 passed, gli stessi 2 artefatti.

Riserve:
- R-942MV-1 BASSA: per chiudere R-941MV-1 manca la copertura di `modules/voice/server.py:1187`. Basta aggiungere al nuovo test `assert v._merge_dal_mac("no 412 aspetta")`, così muore anche quel mutante.
- R-941MV-2 BASSA resta dichiarata dall'agente (finestra di millisecondi, al massimo un NO in più): non l'ho riverificata.

Rischio escluso: non ho verificato il comportamento reale end-to-end su Telegram e sul server voce del Mac (rete, `_send_text` vero, trascrizione Groq), perché in dev non si riproduce. Il test sostituisce `_send_text` e `_http` con monkeypatch. Non ho rifatto le 7 suite complete da 2212.

Memoria: riga #942-MV aggiunta nella memoria del revisore e committata (c7e21159). Nessuna lezione nuova.

## VERDETTO: APPROVATO

Review #943-MV, terzo giro sul ramo claude/mani-voce-note-firma. Il diff staged ha uno sha256 che inizia con 74ab6153, tocca 6 file (+135/−14) e alla fine della review era identico a prima: l'indice non è stato toccato.

Elementi del diff esaminati:
1. `tests/test_unit_cassetta.py:2209` — nuova riga `assert v._merge_dal_mac("no 412 aspetta")`. Controlla che il comando nella forma larga, passato dal seguito a voce sul Mac, venga riconosciuto come comando di merge quando la PR è aperta. Rischio esaminato: che il test non coprisse il ramo indicato in R-942MV-1. Esito: ok. Ho messo il mutante in un file di lavoro: sostituito `cassetta.e_comando_merge(prompt)` alla chiamata con `root` e lanciato il test. Il test fallisce proprio a questa riga (1 failed). Poi ho rimesso il file originale: nessuna differenza rispetto all'indice.
2. `modules/voice/server.py:1183` — `_merge_dal_mac` passa a `e_comando_merge` il `root` del kernel e, se c'è un errore, lo registra nel log e restituisce False (regola §9). Rischio esaminato: che senza il `root` la forma larga non venga riconosciuta e un «no 412 aspetta» finisca al modello invece di ricevere la risposta fissa. Esito: ok, ora il test copre questo caso.
3. Citazione di contesto: `modules/voice/server.py:997` — il ramo `elif self._merge_dal_mac(prompt):` del seguito, che usa la funzione sopra. Esito: ok.

Altri controlli:
- Tutto `tests/test_unit_cassetta.py`: 227 passed.
- Il resto del diff è invariato rispetto al #942-MV, come dichiarato.
- Nessuno slicing della history, nessuna simulazione di output dei tool.
- R-942MV-1 è CHIUSA.
- R-941MV-2 resta aperta (BASSA, già tracciata e dichiarata).

Cosa NON ho verificato:
- Non ho rilanciato l'intera suite del motore: ho eseguito solo `tests/test_unit_cassetta.py`, l'unico file di test cambiato in questo giro.
- Non ho provato a voce dal vero sul Mac: non si può riprodurre in questo ambiente.
- Durante i test ci sono stati 2 tentativi di connessione a un host «x» rifiutati dal proxy. Vengono dalle URL di prova del test, non cambiano l'esito e non li ho analizzati.

Memoria: ho aggiunto la riga `#943-MV — 2026-12-10 — APPROVATO — …` in /home/user/Gas/.claude/agents/memoria_revisore.md e l'ho committata con `scripts/commit_memoria_revisore.sh` (commit be5c959d). L'indice è rimasto intatto.

## §5 DELTA TEST DEL MOTORE

- Test nuovi: 8 frasi normali che non sono comandi («no 3 volte», «no 5 minuti», «no 10 euro», «mergia 2 volte», codici con caratteri fuori alfabeto o di lunghezza sbagliata, «no 412 K7Q3M», «non mergiare 412 adesso»); codice generato accettato dopo «mergia/mergiala» e alfabeto unico fra cassetta ed esiti; `modules/__init__.py`, `Modules/__init__.pyc` e `modules/__pycache__/__init__.cpython-311.pyc` al livello 3, `modules/memory/__init__.py` al livello 2.
- Test adattati: «no 412 abcdef1» e «mergia 412 fffffff» non sono più comandi (frasi normali).
- Cassetta, esecutore, esiti, gate, richieste, telegram_voce e verifica_bot: `2204 passed` (primo giro); cassetta, gate ed esiti `1175 passed` dopo R-939MV-1.
- Su e177edf1 (forma larga): 7 suite collegate `2212 passed`; test nuovi su NO largo per PR viva (3 frasi), MERGIA largo con risposta fissa, «no 3 volte» senza PR viva, forma larga a voce, cablaggio bot/vocale/server; «no 412 abcdef1» torna a scrivere il NO; `tests/test_unit_voice_server.py` `249 passed`; runner del kernel `=== RIEPILOGO: 1225 PASS, 0 FAIL ===` (prima dell'ultimo assert, solo test).
- Su 5f20111e: `tests/test_unit_voice_server.py` `249 passed`; runner del kernel `=== RIEPILOGO: 1225 PASS, 0 FAIL ===` (sul primo giro; il secondo tocca solo il cancello).

## §6 STATO CI

- 62aab4c4: handoff-check success; bot BOCCIATO (V-1 MEDIA forma larga, V-2 bassa CI non conclusa, V-3 bassa voce) → corretto in e177edf1; verifica esterna APPROVATO CON RISERVE (https://github.com/Gasss23/Gas/pull/445#issuecomment-7467099853: V-1 bassa `modules/__init__.pyi` al livello 2, non caricabile; V-2 bassa = R-939MV-2; V-3 cosmetica R-924MV-2 non aggiornata, ora superata perché «no 412 abcdef1» torna NO).
- f029595c: unit-suite, handoff-check, verifica, smista ed esito success; verifica-bot neutral (macchina del bot) APPROVATO CON RISERVE (https://github.com/Gasss23/Gas/pull/445#pullrequestreview-6271738330): V-1 BASSA alfabeto del codice che forma parole di 5 lettere, V-2 BASSA «PR viva» conta anche domande vecchie, V-3 COSMETICA §3. Verifica esterna APPROVATO CON RISERVE (https://github.com/Gasss23/Gas/pull/445#issuecomment-7570718139): V-1 BASSA coda della forma larga su più righe, V-2 BASSA `modules/__init__.pyi`, V-3 COSMETICA commento. Poi main avanzato con la #439: merge 79b3554b.
- 79b3554b e questo commit: CI non ancora disponibile alla scrittura.

## §7 RISERVE APERTE

- Bot e verifica esterna su f029595c: solo BASSE e COSMETICHE (vedi §6), tracciate in stato_progetto.
- R-941MV-2 bassa: nel bot la forma larga si valuta due volte (in `e_comando_merge` e in `rispondi_merge`); se in quei millisecondi nasce una domanda per la PR, un NO largo da messaggio modificato o da un altro mittente può essere scritto (solo NO, mai MERGIA).
- R-939MV-2 bassa (esperienza d'uso, ridotta da e177edf1: vale solo per PR senza domanda né comando): un codice scritto in forma sbagliata («mergia 412 K7Q3», «no 412 aspetta») ora va al modello come frase normale invece di un diniego; senza un comando firmato non si mergia niente. Un diniego per le «quasi-frasi di comando» farebbe tornare il problema del bot (diniego al posto della risposta normale).
- Restano dalla #435 (in stato_progetto): H2 e H5 nel LIMITE; V-1 bassa del bot su ee8f4943 (pacchetti di terze parti in radice al livello 2, = H5); verifica esterna #438 V-1/V-2 basse.

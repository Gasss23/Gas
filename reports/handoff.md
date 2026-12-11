# HANDOFF — Dossier di fine sessione

**Sessione:** 2026-12-10 — R6: regole fisse dell'operatore, struttura vuota (sotto-chat di M1, ramo `claude/r6-regole-fisse`, PR #449, da main `7c5b2700`).

---

## §0 DECISIONI UMANE RICHIESTE

1. Merge della PR #449 (https://github.com/Gasss23/Gas/pull/449): lo fa M1 con la regola di merge.
2. Scrivere le regole sul computer di Gas: `cp gas_regole.example.md gas_regole.md`, riempire i titoli, controllare con `python3 gas.py doctor`.

---

## §1 SCOPE & ESITO FETTE

- **Fetta 1 — File delle regole e modello vuoto**: `FATTA` — 6a738445.
- **Fetta 2 — Uso solo al forte, protezione, doctor**: `FATTA` — 6a738445 e 6e0d32c1 (review #939-R6 ramo regole fisse, #944-R6).
- **Fetta 3 — Controllo nel codice di «chi non contattare»**: `SALTATA — non chiesta (solo struttura); gli invii verso l'esterno restano alla firma`
- **Fetta 4 — Regole nello scrittore del CRM e nella riflessione**: `SALTATA — fuori dalla struttura chiesta, dichiarata nella roadmap`

---

## §2 GIT DIFF --STAT (sessione)

```
 .claude/agents/memoria_revisore.md |   9 +++++++++
 .gitignore                         |   3 +++
 gas.py                             |  76 +++++++++++++++-
 gas_regole.example.md              |  32 +++++++++++++++
 modules/gate/gate.py               |   1 +
 reports/diff_sessione.md           |  25 +++++++++++++------------
 reports/handoff.md                 | n/d
 reports/roadmap.md                 |   2 +-
 reports/stato_progetto.md          |  17 +++++++++--------
 reports/ultimo_report.md           |  52 +++++++++++++++---------------
 tests/test_unit_kernel.py          | 111 +++++++++++++++
```

NB: regola «n/d» — il conteggio di `reports/handoff.md` non è misurabile mentre lo si scrive e la riga di totale è tolta; gli altri conteggi sono presi con i report già in stage.

## §3 GIT LOG --ONELINE (sessione)

```
68fc43d0 Merge di origin/main 7e14f177 (#451, #464) nel ramo della #449: stato con #451 e #464 tra le mergiate, riserve unite, report del ramo (regola 3)
fb9ec914 docs: #449, riserve R-944R6-1/2/3 portate nello stato (V-1 MEDIA del bot)
6f622ecf docs(fine-task): R6 regole fisse — report dopo il merge di main b7b7c169 (review #951-R6-merge)
b71f59b0 Merge di origin/main b7b7c169 (#461, #463) nel ramo della #449: T122 dopo T124 e T125, stato di main, memoria unita, report del ramo (regola 3)
4bec7c2d docs(fine-task): #449, corretto l'esito reale della run CI 48453301171 nell'handoff
1e772428 docs(fine-task): R6 regole fisse — report dopo il merge di main 5ff8b57e (review #948-R6-merge)
f23e37b5 Merge di origin/main 5ff8b57e nel ramo della #449: T122 dopo i blocchi di main, stato con la sola #449 tra le aperte, memoria unita, report del ramo (regola 3)
fbd7de02 docs(fine-task): R6 regole fisse — report, stato, handoff con i verdetti #939-R6 e #944-R6
6e0d32c1 fix(r6): regole fisse — lettura del file solo al forte, doctor in WARN, BOM
5ff4977d chore(revisore): memoria review #944 — APPROVATO CON RISERVE
6a738445 feat(r6): regole fisse dell'operatore — struttura vuota e file d'esempio
1cadea8c chore(revisore): memoria review #939 — APPROVATO CON RISERVE
```

NB: il commit di fine-task che contiene questo file non compare in questo log, per costruzione. Il suo hash è nel `git log` del branch dopo il push.

## §4 VERDETTO DEL REVISORE (per commit motore)

Due review sul diff staged prima del commit. Il numero #939-R6 è usato anche sul ramo `claude/r6-prove-mani` (PR #448) per un'altra review: qui indica quella del ramo delle regole fisse.

### Review #939-R6, ramo regole fisse (commit 6a738445)

## VERDETTO: APPROVATO CON RISERVE

Revisione n. 939-R6 del diff staged su `claude/r6-regole-fisse`, partito da main 7c5b2700: 7 file, +163/−2, nessuna modifica fuori dall'indice. Ho fatto le tre letture obbligatorie (CLAUDE.md §5, stato_progetto.md, la mia memoria, letta in modo mirato). Ho rilanciato la suite del kernel sull'indice esportato con HF_HUB_OFFLINE=1: **1229 PASS, 0 FAIL**, e T122a–d sono tutti PASS. Il diff non contiene slicing della history (l'unico `[:CAP]` è su una stringa), né output di tool simulato, e non tocca `_get_window` né il tetto delle 10 iterazioni.

### Elementi del diff esaminati
1. `gas.py:6089` — `_pin_rung` aggiunge `regole_pin` solo se `_forte_rung`, cioè claude-cli con un modello Opus. Il controllo usa `_model_call` e si ricalcola a ogni chiamata (gas.py:6088). Rischio esaminato: che il blocco arrivi a un modello minore. Esito: **ok**. È l'unico punto in cui run_turn costruisce il payload (gas.py:6091). Ci passano tutti i canali: Telegram (`modules/telegram/bot.py:1044`), voce (`modules/voice/server.py:1110`), sottofondo (`modules/sottofondo/__init__.py:1214`), notte (`modules/notte/notte.py:318`) e la CLI (gas.py:7634). Il retry del 400 di Gemini riusa il payload già costruito per Gemini, quindi senza regole. La diagnosi del 400 scrive nel log solo i ruoli dei messaggi. claude-cli mette il messaggio system in un file temporaneo (`brains/claude_cli.py:565`), come fa già con il blocco dei lead.
2. `gas.py:5961` — `blocco_regole_fisse` viene calcolato a ogni turno. Rischio esaminato: che un cambio del file non venga visto prima del riavvio. Esito: **ok**. T122c lo dimostra: il terzo turno vede «Dai del lei.» e non vede più il nome della lista.
3. `gas.py:610` — `read_text(errors="replace")` dentro `try/except Exception`, con log senza il contenuto. Rischio esaminato: file non UTF-8 o enormi. Esito: **ok con nota** (vedi C-2). Prove fatte nello scratchpad:
   - byte `\xff\xfe\x80`: diventano U+FFFD, nessuna eccezione;
   - NUL ed ESC: passano così come sono;
   - cartella al posto del file: risultato vuoto;
   - file da 50 MB: 4039 caratteri in 0,19 s.
4. `gas.py:616` — troncamento a `REGOLE_FISSE_CHAR_CAP`. Il modello vede la nota «[… regole troncate]», l'operatore no. Esito: **riserva** (R-2).
5. `modules/gate/gate.py:174` — prefisso «gas_regole» nella lista dei file scrivibili solo con firma. Rischio esaminato: che il modello si riscriva da solo le regole, cioè iniezione persistente. Esito: **ok**. Ho provato 12 forme del percorso: `./`, `x/../`, punti e spazi finali, maiuscole, caratteri a larghezza piena, cartella. Tutte danno IRREVERSIBLE, livello 2. Il percorso assoluto dà DENY, livello 3. `run_command` è sempre IRREVERSIBLE. `docs/gas_regole.md` resta al livello 1, ma il kernel non lo legge, quindi va bene. modules/gate/gate.py non fa parte della macchina del bot.
6. `tests/test_unit_kernel.py:14272` — T122c. Il gratuito non vede le regole (con GAS_SOLO_OPUS=0), il forte le vede in entrambe le chiamate del round-trip tool → final previsto da §7, e la rilettura avviene a ogni turno. Esito: **ok**. Il caso «forte non Opus», cioè claude-cli con Sonnet, non è coperto da T122; la condizione è la stessa del blocco memoria.
7. `gas_regole.example.md:9` — dice che il file passa «solo al cervello forte». Esito: **riserva** (R-1): è vero per il messaggio system, non per gli strumenti di lettura.

### Finding
- **R-1 BASSA (sondata)** — `read_file`, `leggi_righe` e `cerca_testo` su gas_regole.md sono SAFE per qualunque modello. Una finestra che contiene quella lettura non conta come «dati di clienti»: `_finestra_ha_dati_lead` restituisce False con GAS_SOLO_OPUS=0 (provato). Quindi, con l'interruttore spento, un gratuito può leggere i nomi di «chi non contattare». Con il default (acceso) ogni turno va solo a Opus, quindi sul default non c'è buco. Correzione proposta: trattare come «solo forte» una finestra che contiene una lettura di `gas_regole*`, come già si fa con `_TOOL_DATI_LEAD`. In alternativa, dichiarare il limite nel file d'esempio e in `reports/roadmap.md:224`.
- **R-2 BASSA (sondata)** — Il doctor (`gas.py:6523`) dà sempre OK:
  - con un file da 5000 caratteri dice «[OK] presenti (4039 caratteri…)» e non avverte che la coda è persa (per esempio «Cosa vendi»);
  - con un file presente ma non letto (una cartella, o un file illeggibile) dice «nessuna regola fissa scritta (modello: cp …)», che è fuorviante;
  - al troncamento non arriva nessun `logging.warning`.
  Correzione proposta: WARN nel doctor per «troncate oltre 4000» e per «presente ma non letto», più un warning nel log.
- **R-3 BASSA (perimetro, da dichiarare)** — Le regole non arrivano a due chiamate che non passano da run_turn:
  - lo scrittore del CRM (`modules/crm/scrittore.py:233`), che con Opus riscrive i messaggi ai clienti: è proprio il posto dove contano «tono» e «cosa vendi»;
  - la riflessione (`gas.py:4895`): qui l'esclusione è una scelta accettabile, perché non contatta nessuno.
  Per una fetta «solo struttura» va bene, ma va scritto nella voce «Non ancora» della roadmap.
- **Risposta alla domanda su voce, riflessione e sottofondo**: non è un buco. Voce e sottofondo passano da run_turn e ricevono le regole quando la chiamata va a Opus, cioè sempre con il default. La riflessione è esclusa per scelta accettabile. L'unico punto scoperto che conta è il CRM (R-3).
- **Iniezione dal file**: il rischio è accettabile. Il testo entra così com'è e con un'autorità alta («valgono sempre, anche sopra…»), ma lo scrive solo l'operatore oppure passa dalla firma col diff. Un `</regole_operatore>` dentro il file passa intatto (sondato). È un errore dell'operatore, il modello non ha un modo di inserirlo senza firma.
- **COSMETICHE**:
  - C-1: se il file d'esempio viene salvato con BOM, «﻿# Regole» non viene riconosciuto come titolo, quindi si iniettano i soli titoli e il doctor dice «presenti». Correzione: `encoding="utf-8-sig"`.
  - C-2: il file viene letto per intero a ogni turno; meglio leggere solo un prefisso limitato. Rischio trascurabile, perché lo scrive solo l'operatore.
  - C-3: la descrizione di `write_file` (gas.py:1735) elenca i file delicati, ma non gas_regole.md.
  - C-4: un commento non chiuso nel file d'esempio fa entrare i titoli e il testo del commento come se fossero regole (sondato).

### Cosa non ho verificato
- Il comportamento reale di `claude -p` con le regole nel `--system-prompt-file` (byte NUL, lunghezza): qui non c'è la CLI con l'abbonamento.
- Il troncamento del diff nella firma su Telegram per file lunghi: è un comportamento già esistente, non toccato da questo diff.
- La riga su PR #448 in reports/stato_progetto.md: è fuori dal tema del diff.
- I mutanti di T122: non li ho eseguiti, ho solo controllato a lettura che i controlli fallirebbero sulle mutazioni ovvie.

### Memoria
Ho scritto in `/home/user/Gas/.claude/agents/memoria_revisore.md` la riga contatore `#939-R6` e due lezioni: provare la promessa «solo al forte» anche sugli strumenti di lettura, e mai un doctor «sempre OK» su un file che si può troncare o ignorare. Ho committato con `scripts/commit_memoria_revisore.sh`: commit **1cadea8c** sul ramo `claude/r6-regole-fisse`, solo la memoria; l'indice staged è intatto. **Attenzione: HEAD del ramo si è spostato su 1cadea8c.** L'hash del diff staged usato da `segna_review_ok.sh` non cambia.

### Review #944-R6 (commit 6e0d32c1)

## VERDETTO: APPROVATO CON RISERVE

Review #944-R6. Ho esaminato il diff staged su `claude/r6-regole-fisse`, sopra 6a738445: 3 file, +67/−5, sha256 del diff `4b519b63…`. L'impronta è identica prima e dopo il commit della memoria, quindi l'indice non è stato toccato. Letti prima della review: CLAUDE.md §5, stato_progetto e la mia memoria.

Esecuzione: suite kernel 1231 PASS, 0 FAIL, rilanciata da me sull'indice esportato.

**Cosa ho controllato nel diff**
- `gas.py:428` — una chiamata `read_file`, `leggi_righe` o `cerca_testo` con argomenti che contengono «gas_regole» (senza distinguere le maiuscole) fa contare la finestra come «dati di clienti». Rischio esaminato: un modello gratuito che legge «chi non contattare». Ho fatto prove end-to-end con `GAS_SOLO_OPUS=0` e un vero `read_file`:
  - il gratuito fa una sola chiamata e non vede mai `rossi@esempio.it`;
  - con il forte acceso risponde il forte, che vede il dato;
  - con il forte spento il turno si ferma con un errore.
  - Esito: ok.
- `gas.py:415` — il risultato di `cerca_testo` che cita il file conta come dati di clienti. Prova con `cerca_testo {"testo":"rossi"}` sulla radice: stesso esito del punto sopra, con forte acceso e spento. Esito: ok.
- `gas.py:143` — `re.I` sul nome del file. Togliendolo, il test T122e diventa rosso. Esito: ok.
- `gas.py:623` — lettura con `utf-8-sig`. Senza il fix, la riga `﻿# Regole` non comincia per «#» e verrebbe presa per una regola: il test T122f la cattura. Esito: ok.
- `gas.py:629` — `logging.warning` quando le regole vengono troncate. La lettura avviene una volta per turno (`gas.py:5976`), quindi al massimo un avviso per turno. Esito: ok.
- `gas.py:6539` — il doctor dà WARN su regole troncate («accorcialo») e su una cartella al posto del file. Esito: ok, con la riserva R-944R6-3.
- `tests/test_unit_kernel.py:14300` e `tests/test_unit_kernel.py:14316` — test T122e e T122f; l'ambiente viene ripristinato nel `finally` del blocco T122. Ho provato 6 mutanti del codice: 5 fanno fallire i test (`re.I`, controllo sul risultato, controllo sugli argomenti, BOM, ramo della cartella). Uno sopravvive: aggiungere `elenca_cartella` all'insieme degli strumenti di lettura non rompe nessun test (vedi C-1). Esito: ok.
- `reports/roadmap.md:224` — R-3 dichiarata. Ho verificato che `blocco_regole_fisse` è chiamato solo in `run_turn` (`gas.py:5976`): né lo scrittore del CRM né la riflessione ricevono le regole. Esito: ok.
- Wall of Shame: nessuno slicing della storia (`testo[:REGOLE_FISSE_CHAR_CAP]` taglia il testo del file, non la storia), nessuna simulazione di tool nel motore. Cap a 10 iterazioni, `_get_window`, cap 8k e regole §9 intatti.

**Finding**
- **R-944R6-1 BASSA** (residuo di R-1) — `gas.py:2128`: la compressione della storia tiene nel riepilogo 300 caratteri del risultato di `read_file` ma perde il percorso letto. Il riepilogo entra nella finestra di 40 messaggi della riflessione (`gas.py:4845`); la storia compressa ne tiene solo 20, quindi il riepilogo ci rientra. Sonda: dopo la compressione la finestra contiene `rossi@esempio.it` e `_finestra_ha_dati_lead` dà False. Conseguenza: con `GAS_SOLO_OPUS=0` la riflessione può mandare il riepilogo ai gratuiti. Con l'interruttore acceso (il default) il problema non c'è. Correzione suggerita: nella compressione omettere il contenuto dei risultati che leggevano le regole, oppure segnare il riepilogo come solo per il forte, come già si fa con `CHIAVE_SEGUITO_VOCE`. In alternativa, dichiarare il limite.
- **R-944R6-2 BASSA** — `gas.py:428` confronta gli argomenti JSON così come arrivano. Con `{"relative_path": "gas_regole.md"}` la sonda mostra che il gratuito vede rossi, perché il kernel poi decodifica il percorso. Serve un'iniezione di istruzioni, quindi è rilevante solo in caso di attacco. Correzione: fare `json.loads` degli argomenti prima del confronto.
- **R-944R6-3 BASSA** (residuo di R-2) — `gas.py:6546` riconosce solo la cartella. Con un file presente ma illeggibile (PermissionError) o un collegamento rotto il doctor dice «OK nessuna regola fissa scritta (modello: cp gas_regole.example.md gas_regole.md)»: entrambi i casi provati con una sonda. Il consiglio di `cp` invita a sovrascrivere un file esistente.
- **C-1 COSMETICA** — T122e non fissa davvero l'esclusione di `elenca_cartella` (il mutante sopravvive). Per farlo, il risultato del caso dovrebbe contenere «gas_regole.md».
- **C-2 COSMETICA** — il doctor riconosce il troncamento dal suffisso del testo (`gas.py:6539`), un legame fragile; meglio un valore di ritorno esplicito o una costante condivisa.
- **C-3 COSMETICA** — falso positivo voluto: una `cerca_testo` sul codice che trova la stringa «gas_regole» manda il turno solo al forte, e con il forte spento il turno si ferma. È la scelta più prudente (fail-closed), ma va dichiarata.

**Cosa NON ho verificato**
- Recap e lezioni prodotti da una riflessione sul forte che parafrasano le regole: arrivano ai gratuiti, perché il filtro guarda solo i nomi dei lead noti (`gas.py:5981`)? Probabile ma non provato: servirebbe una riflessione finta completa, fuori dal diff.
- Comportamento sulla VPS e permessi reali dei file: provati solo con un PermissionError simulato, perché l'ambiente gira come root.
- `run_command` (`cat gas_regole.md`) non è coperto, ma oggi non viene offerto al modello (`SHELL_ALLOWLIST` vuota). Se l'operatore la riapre, va aggiunto a `_TOOL_LETTURA_REGOLE`.

**Memoria**
Riga `#944-R6` e due lezioni aggiunte in /home/user/Gas/.claude/agents/memoria_revisore.md, committate da sole (5ff4977d). Ho usato #944 perché 940–943 sono già usati nei rami `r6-prove-mani` e `mani-voce-note-firma`. Il diff in revisione resta in staging, invariato.

Le riserve R-944R6-1, R-944R6-2 e R-944R6-3 vanno riportate in reports/stato_progetto.md.

### Review #948-R6-merge (merge di origin/main 5ff8b57e nel ramo)

## VERDETTO: APPROVATO CON RISERVE

Review #948-R6-merge: merge in corso di origin/main 5ff8b57e in `claude/r6-regole-fisse` (PR #449, HEAD fbd7de02, base 7c5b2700). 5ff8b57e arriva fino a #458 e #444. Ho guardato solo la risoluzione dei conflitti. Lo sha256 del diff staged (8f76aa59…) è uguale prima e dopo la review.

**Elementi esaminati**

- **Controllo file per file a tre vie**, confrontando gli indici dei blob.
  - Tutti i file toccati solo da main sono identici a MERGE_HEAD.
  - Quelli solo del ramo (`.gitignore`, `gas_regole.example.md`) sono identici a HEAD.
  - I report di sessione sono identici a HEAD (regola 3).
  - Non ci sono voci non risolte né marcatori di conflitto.
- `gas.py:614` (`leggi_regole_fisse`), `gas.py:6154` (`regole_pin`) e `gas.py:6282` (`_pin_rung`: le regole vanno solo al forte Opus). Rischio: che l'auto-merge abbia mescolato male le regole fisse con le modifiche di main. Esito: **ok**.
  - Indice meno main = esattamente le righe del ramo, e indice meno HEAD = esattamente quelle di main, nello stesso ordine.
  - Gli hunk di main sono lontani da quelli del ramo. Il più vicino è `_errore_tetto_forte`, che ora chiama `messaggio_tetto_forte`; non tocca il pin.
  - Il ramo `_finestra_ha_dati_lead` (righe 415 e 427) è intatto dentro il codice unito.
- `modules/gate/gate.py:174` — `"gas_regole"` nei prefissi di sola scrittura. Fusione pulita: 854 test del gate passati sull'indice esportato.
- `tests/test_unit_kernel.py:15347` — T122 dopo T120, T121 e T123 di main, identico al ramo. Rischio: che i blocchi si pestino. Esito: **ok**.
  - Con l'AST: fra T122 e i blocchi di main i nomi comuni sono solo variabili temporanee (`_`, `_kk`, `_v`, `e`, `kk`, `l`), sempre riassegnate.
  - L'unica patch di T122 (`gas.claude_cli_stato_abbonamento`) è rimessa a posto in due finally.
  - `GAS_SOLO_OPUS` è rimessa a posto nel finally finale (`tests/test_unit_kernel.py:15451`); T122 non tocca altre variabili d'ambiente.
- Suite del kernel sull'indice esportato: 1310 PASS, 0 FAIL, uguale al dichiarato (tutti e 7 i check di T122 verdi).

**Riserve**

- **R-948R6M-1 BASSA (report).** `reports/stato_progetto.md:8` dice ancora «Su main (905b1a2f)», e la #458 (5ff8b57e) è stata tolta dalle «PR aperte» ma non aggiunta fra le mergiate. Va sistemato a /fine-task.
- **R-948R6M-2 BASSA (due fette che si incontrano, non un errore del merge).** Il backup cifrato di main (#452) non salva `gas_regole.md`: `FILE_SALVATI` in `modules/backup/cifrato.py` contiene solo memoria, `.env` e cronologia. Il file delle regole è fuori da git e lo scrive solo l'operatore, quindi se il Mac si rompe le regole fisse si perdono. Va deciso se aggiungerlo a `FILE_SALVATI`: contiene dati di persone, ma la copia è cifrata. Da tracciare nello stato.

**Coerenza col progetto**

La regola dei modelli è conservata: le regole fisse vanno solo al forte Opus (`_pin_rung`), e chi legge il file finisce sul forte (`_finestra_ha_dati_lead`). Il cancello livello 2 su `gas_regole` resta. §5, §8 e §9 restano come su main.

**Rischio escluso**

Non ho rieseguito le suite dei file solo di main (backup, cassetta, crm, gasmerge, verifica_bot): sono identici a MERGE_HEAD, fa fede la CI di main. Non ho valutato il contenuto dei report di sessione del ramo.

**Memoria**

La riga #948-R6-merge è in `/home/user/Gas/.claude/agents/memoria_revisore.md` solo nel working tree (stato «MM»), NON committata e NON in staging. Aggiungila tu all'indice PRIMA di `scripts/segna_review_ok.sh`.

Gli output sono in `/tmp/claude-0/s/018909214455/scratchpad/m8_out.txt`; lo script dei nomi è `/tmp/claude-0/s/018909214455/scratchpad/m6/nomi2.py`.

### Review #951-R6-merge (merge di origin/main b7b7c169 nel ramo)

## VERDETTO: APPROVATO CON RISERVE

**#951-R6-merge**: PR #449, albero `/tmp/claude-0/s/018909214455/scratchpad/wt449`, ramo `claude/r6-regole-fisse`, HEAD 4bec7c2d, base 5ff8b57e. sha256 del diff staged a8925847.

Metodo comune: controllo a tre vie confrontando gli indici dei blob. Per i file toccati da tutti e due i lati, il criterio decisivo è questo: indice meno main = esattamente il diff base→HEAD, e indice meno HEAD = esattamente il diff base→main, riga per riga nello stesso ordine. Il confronto a multiinsieme dà falsi «in più» su righe comuni come quelle vuote, `try:` e `finally:`; ho aggiunto in memoria una lezione su questo.

**Elementi esaminati**
- `gas.py:150` — `_TOOL_LETTURA_REGOLE` del ramo, accanto all'hunk di main a 117-139 (`_campo_pin` della #463). Rischio: le due modifiche intrecciate male. Esito: **ok**. Fusione esatta nell'ordine; il frozenset `_TOOL_DATI_LEAD` e le definizioni delle regole sono integri.
- `gas.py:6273` (`regole_pin`) e `gas.py:6401` (`_pin_rung`): le regole vanno ancora solo al forte. Esito: **ok**.
- `tests/test_unit_kernel.py:15646` — T122 dopo T124 (riga 15360) e T125 (riga 15572) di main, identico al ramo. Rischio: che i blocchi si pestino. Esito: **ok**. Con l'AST, gli unici nomi in comune sono `e` e `v`. T124, T125 e T122 rimettono ciascuno a posto `GAS_SOLO_OPUS` nel proprio finally; T124 ripristina anche i metodi della memoria che sostituisce.
- I file solo di main sono identici a MERGE_HEAD; i report di sessione sono identici a HEAD. Roadmap e memoria sono l'unione esatta. Non ci sono voci non risolte né marcatori.
- Suite del kernel sull'indice esportato: 1339 PASS, 0 FAIL, rc 0, uguale al dichiarato.
- Stato: la versione di main più quello che aggiunge il ramo (riga #458 fra le mergiate, riserva R-948R6M-2), meno la riga #463.

**Riserva**
- R-951R6M-1 BASSA (report, ereditata da main): l'intestazione dice ancora «Su main (0dbb9bc1)», e la #463 (b7b7c169) è tolta dalle aperte ma non aggiunta fra le mergiate.

**Rischio escluso**: non ho rieseguito le suite dei file solo di main (fa fede la CI di main) e non ho valutato il contenuto dei report di sessione.

### Review #955-R6-merge (merge di origin/main 7e14f177, con #451 e #464)

## VERDETTO: APPROVATO

**#955-R6-merge**: merge in corso di origin/main 7e14f177 (che porta #451 e #464) in `claude/r6-regole-fisse` (PR #449, HEAD fb9ec914, base b7b7c169), in `/home/user/Gas`. Lo sha256 del diff staged (82907dd4…) è uguale prima e dopo la review.

**Elementi esaminati**

- `gas.py:622` (`leggi_regole_fisse`), `gas.py:6273` (`regole_pin`) e `tests/test_unit_kernel.py:15646` (T122). Rischio: che il codice della #449 sia cambiato dopo il #951. Esito: **ok**.
  - `gas.py`, `modules/gate/gate.py` e `tests/test_unit_kernel.py` nell'indice sono gli stessi file del commit di merge b71f59b0 (genitori 4bec7c2d e b7b7c169, cioè il merge revisionato al #951).
  - Ho ricontrollato che b71f59b0 meno main = esattamente il diff del ramo.
  - Dopo b71f59b0 ci sono solo commit di report (6f622ecf, fb9ec914). In questo merge main non tocca quei tre file.
- **File arrivati da main**: tutti e 16 identici a MERGE_HEAD. Sono `scripts/server/` (i due script e le 7 unità systemd), `.github/workflows/ci.yml`, `.claude/perimetro_review.txt`, `tests/test_unit_server.py` e i documenti della #464.
- Report di sessione identici a HEAD (regola 3). Roadmap e memoria sono l'unione esatta, nello stesso ordine. Non ci sono voci non risolte né marcatori.
- `reports/stato_progetto.md`:
  - intestazione a 7e14f177;
  - #451 e #464 fra le mergiate (righe 31 e 32);
  - #464 tolta dalle aperte, dove restano solo #449 e #413;
  - il blocco della #451 è sotto «Riserve aperte» (riga 79), e questo chiude la mia R-954DOC-1;
  - R-944R6-1/2/3 (righe 88-90) e R-948R6M-2 (riga 91) ci sono.

**Nota COSMETICA**

Insieme al blocco della #464 nelle «PR aperte» è sparita anche la sua V-3 COSMETICA: il titolo del commit 92a0f1af nomina `setup_notte`, e non si può correggere. Ora sta solo nell'handoff della #464. V-1 e V-2 erano già corrette.

**Coerenza col progetto**

Il codice della #449 è invariato rispetto al #951. Il resto del perimetro è quello di main byte per byte.

**Rischio escluso**

Non ho rieseguito il kernel: i tre file del codice sono identici al merge del #951, dove il kernel dava 1339/0 sull'indice, e main non li tocca. Non ho rieseguito la suite del server: i file sono identici a MERGE_HEAD, fa fede la CI di main. Non ho valutato il contenuto dei report di sessione.

**Memoria**

La riga #955-R6-merge è in `/home/user/Gas/.claude/agents/memoria_revisore.md` solo nel working tree (stato «MM»), NON in staging e NON committata. Aggiungila tu all'indice prima di `scripts/segna_review_ok.sh`.

## §5 DELTA TEST DEL MOTORE

Dopo il merge di main 7e14f177: il codice della #449 è identico al merge del #951 (kernel 1339 PASS, 0 FAIL sull'indice di allora); main non tocca quei file.

Dopo il merge di main b7b7c169, sull'indice del merge: `=== RIEPILOGO: 1339 PASS, 0 FAIL ===`.

Suite del kernel (`python tests/test_unit_kernel.py`, con `HF_HUB_OFFLINE=1` perché nel container il download del modello di embedding si blocca): main `7c5b2700` 1225 PASS, 0 FAIL → ramo 1231 PASS, 0 FAIL (+6: blocco T122). Blocco reale sul ramo:

```
=== RIEPILOGO: 1231 PASS, 0 FAIL ===
```

Dopo il merge di main 5ff8b57e, sull'indice del merge:

```
=== RIEPILOGO: 1310 PASS, 0 FAIL ===
```

Nessun FAIL fuori scope.

## §6 STATO CI

Output reale (`gh api repos/Gasss23/Gas/actions/runs?branch=claude/r6-regole-fisse`) alla scrittura dell'handoff, dopo il riallineamento a main 7e14f177:

```
48810279111	verifica-bot	pull_request_target	6f622ecf	completed	success
48810271337	CI	push	6f622ecf	completed	success
48623023704	verifica-bot	pull_request_target	4bec7c2d	completed	success
```

Mappatura commit → run:
- 68fc43d0 (merge di main 7e14f177) e il commit di fine task: pushati insieme, quindi run non ancora disponibile alla scrittura dell'handoff.
- I commit precedenti: le run sono quelle elencate sopra e nei giri prima; i commit pushati insieme non hanno una run sul loro SHA.

## §7 RISERVE APERTE

- V-1 MEDIA del bot (R-944R6-1/2/3 solo nell'handoff): chiusa in fb9ec914, ora sono in `reports/stato_progetto.md` insieme a R-948R6M-2.

- Riserve del merge con main 7e14f177: chiuse in questo fine task (vedi il verdetto).

- Riserve del merge con main b7b7c169 (stato in ritardo su main, doppione della #451): chiuse in questo fine task.

- R-948R6M-1 BASSA (stato in ritardo rispetto a main): chiusa in questo fine task.
- R-948R6M-2 BASSA: il backup cifrato (#452) non salva `gas_regole.md`. Da decidere se aggiungerlo a `FILE_SALVATI`; tracciata nello stato.
- R-944R6-1 BASSA: con `GAS_SOLO_OPUS=0` la compressione della storia porta nel riepilogo 300 caratteri letti dal file delle regole, e la riflessione può mandarli ai gratuiti.
- R-944R6-2 BASSA: argomenti JSON con escape (`\u0067as_regole.md`) non riconosciuti dal controllo della finestra (serve un'iniezione).
- R-944R6-3 BASSA: il doctor dice «OK, nessuna regola» con un file illeggibile o un collegamento rotto.
- Cosmetiche: C-1 (T122e non fissa l'esclusione di `elenca_cartella`), C-2 (troncamento riconosciuto dal suffisso), C-3 (falso positivo voluto di `cerca_testo`), e C-2…C-4 del primo giro (lettura del file intero, descrizione di `write_file`, commento non chiuso).
- Chiuse: R-1, R-2, C-1 del primo giro (#944-R6); R-3 dichiarata nella roadmap.

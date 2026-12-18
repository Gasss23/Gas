# HANDOFF — Dossier di fine sessione

**Sessione:** 2026-12-18 — fonti di studio da indirizzo web, aggiornata con main dopo la #525 (richiesta di M1: riserve della #523 nello stato, poi un punto di autonomia R9 fuori dai file della #518/#519; sotto-chat di M1)

---

## §0 DECISIONI UMANE RICHIESTE

1. Merge della PR #524 (https://github.com/Gasss23/Gas/pull/524) secondo CLAUDE.md §10 (la mergia M1).
2. Fonti vere da scegliere dall'operatore (commit su `knowledge/sources.yaml`), poi ingest sul Mac.

---

## §1 SCOPE & ESITO FETTE

- **Fetta 1 — riserve della #523 nello stato**: `FATTA`.
- **Fetta 2 — fonti `url` nel catalogo della conoscenza** (R9): `FATTA`. `tools/ingest_knowledge.py` + test.
- **R-1052-1 (media) e R-1052-2/3/4**: `FATTA` (secondo giro, review #1053).
- **R-1053-1 COSMETICA**: `DEFERITA — cosmetica, nello stato`.
- **Fetta 3 — riserva media del secondo passaggio di M1** (etichetta sui chunk web, avviso di pagina cambiata): `FATTA` (review #1055).
- **Fetta 4 — merge di main (#525) nella #524** (richiesta di M1: merge e non rebase): `FATTA` (review #1056); stato fuso, descrizione della PR riscritta contro il falso rosso del bot, riserva «Titolo:» falsa tolta.
- **R-1055-1..6**: `DEFERITA — basse e cosmetica, nello stato (la correzione vera di R-1055-1 è nell'intestazione di `gas.py`, dopo la #518/#519)`.

---

## §2 GIT DIFF --STAT (sessione)

```
 .claude/agents/memoria_revisore.md |   8 ++++++++
 knowledge/sources.yaml             |   6 +++++-
 reports/diff_sessione.md           |  14 ++++++++------
 reports/handoff.md                 | n/d
 reports/roadmap.md                 |   2 +-
 reports/stato_progetto.md          |  11 +++++++----
 reports/ultimo_report.md           |  25 ++++++++++++++-----------
 tests/test_unit_ingest_fonti.py    | 190 ++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++
 tools/ingest_knowledge.py          | 131 +++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++--------
```

NB: regola «n/d» — il conteggio di `reports/handoff.md` non è misurabile al momento della scrittura; riga di totale tolta.

## §3 GIT LOG --ONELINE (sessione)

```
c9719c42 Merge di main (#525) nella #524
07b14a94 docs(fine-task): report della #524 dopo il secondo passaggio di M1
fe490ae6 conoscenza: etichetta sui pezzi web e avviso di pagina cambiata
a2b1bfd8 chore(revisore): memoria review #1055 — APPROVATO CON RISERVE
f71fd26a docs(fine-task): report delle fonti di studio da indirizzo web, PR #524
2bc02a4d docs(conoscenza): tipo url nel commento del catalogo e roadmap R9
482c9021 conoscenza: fonti di studio da indirizzo web nel catalogo
fa863593 chore(revisore): memoria review #1053 — APPROVATO CON RISERVE
fd3939f0 chore(revisore): memoria review #1052 — APPROVATO CON RISERVE
```

NB: il commit di fine-task che contiene questo file non compare in questo log, per costruzione. La base è ora bb484f41 (main dopo la #525, entrata col merge c9719c42). I primi commit sono stati scritti sopra 7cc4dbf6 e poi ribasati su main dopo il merge della #523 (f61d1ff5): il diff di `tools/` e `tests/` non cambia (la #523 non li tocca); nella memoria del revisore il conflitto con la riga #1051 è risolto tenendo le due righe.

## §4 VERDETTO DEL REVISORE (per commit motore)

Commit 482c9021 — primo giro, review #1052 (verdetto integrale; le citazioni di riga si riferiscono al diff di quel giro):

## VERDETTO: APPROVATO CON RISERVE

Review #1052. Diff staged su `claude/conoscenza-fonti-web` (base 7cc4dbf6): 2 file, +169/−7. Lo sha256 del diff (8915a067…) è lo stesso prima e dopo la review; per tools/ e tests/ worktree e indice coincidono. Non ho committato il diff. La memoria è committata a parte (a9d312ea, `scripts/commit_memoria_revisore.sh`).

Letture obbligatorie fatte: CLAUDE.md (sezioni 1, 4, 5, 8, 9, 10), le sezioni pertinenti di reports/stato_progetto.md e le lezioni pertinenti di .claude/agents/memoria_revisore.md (ingest/FTS, testo non fidato, URL e redirect, test d'integrazione di leggi_pagina).

**Elementi del diff esaminati**

- `tools/ingest_knowledge.py:193`: `_senza_cornice` accetta la pagina solo se prima e ultima riga sono la cornice costruita col `codice` di quella lettura.
  - Rischio esaminato: una pagina che falsifica la cornice.
  - Il codice è `secrets.token_hex(6)` e viene generato dopo il download (`modules/web/leggi.py:1609`, contesto), quindi la pagina non può indovinarlo. Marcatori con un altro codice restano dentro come dati. Il codice vuoto è rifiutato (`tools/ingest_knowledge.py:199`). Il browser senza schermo usa la stessa `_incornicia`.
  - Esito: ok (con la riserva sui test, R-1052-2).
- `tools/ingest_knowledge.py:229`: ramo «pagina vuota». Esito: **riserva MEDIA (R-1052-1)**.
  - `_incornicia` scrive sempre la riga `Fonte: <url>` (`modules/web/leggi.py:1613`, contesto), quindi con corpo vuoto il testo non è mai vuoto.
  - Sonda col lettore vero contro un server locale: prima una pagina buona (5 chunk), poi una pagina solo JavaScript col browser spento (il default). Risultato: ingest «riuscito», i 5 chunk buoni passano a superseded e resta un solo chunk `Fonte: http://esempio.it/js`, senza errore e con exit 0.
  - Il test `tests/test_unit_ingest_fonti.py:203` lo nasconde: alla riga 206 toglie a mano la riga Fonte, cioè prova un input che `leggi_pagina` non può produrre.
  - Contraddice la docstring e la descrizione della fetta («testo vuoto: i chunk di prima restano»).
- `tools/ingest_knowledge.py:236`: `_ingest_testo` raccoglie la logica comune alle fonti file e url.
  - Rischio esaminato: un cambio di comportamento per le fonti file.
  - Prova differenziale HEAD contro indice sullo stesso file: troncamento a `chunk_max`, skip per hash, superseded per fonte accorciata, `origine_uri` = percorso assoluto, errori con `chunk_max` non valido e file mancante. Esiti e righe del DB identici.
  - Unica differenza: `int(chunk_max)` ora si valuta dopo il controllo del percorso; il conteggio degli errori resta lo stesso.
  - Esito: ok.
- `tools/ingest_knowledge.py:213`, `tools/ingest_knowledge.py:219` e `tools/ingest_knowledge.py:222`: controllo dello schema, `ok is not True`, log del motivo.
  - Rischio esaminato: testo della pagina nei log, indirizzi interni.
  - Il motivo è sempre una stringa fissa di leggi.py (codice HTTP numerico, nome del tipo di eccezione).
  - Sonda col lettore vero e log a DEBUG: nessuna parola della pagina (titolo, corpo, script) compare nei log.
  - `https://127.0.0.1/`, `https://[::1]/`, `http://localhost:8443/` e `http://user:pw@…` sono rifiutati. `sys.path` funziona anche lanciando lo script fuori dal repo.
  - Esito: ok.
- `tools/ingest_knowledge.py:348`: `ImportError` aggiunto all'except di `ingest_fonti`. Esito: ok, con nota cosmetica (R-1052-4).

**Test e mutanti**

- `tests/test_unit_ingest_fonti.py`: 35 passed; con `tests/test_unit_handoff_check.py`: 79 passed.
- 10 mutanti sull'indice esportato, 6 uccisi: controllo dello schema, `ok` trattato come vero/falso, controllo del vuoto, origine = uri del catalogo, strip dell'uri, cornice tenuta.
- 4 vivi: «solo riga iniziale», «solo riga finale», «codice vuoto ammesso», «ImportError tolto».

**Sicurezza: serve un secondo passaggio?**

Secondo me no, non un passaggio dedicato in claude.ai. La fetta non tocca cancello, firma, token, sandbox o segreti, e il kernel tratta già la conoscenza come non fidata:
- `ricorda` è in `UNTRUSTED_INPUT_TOOLS` (`modules/gate/gate.py:114`, contesto), quindi contamina il turno;
- `ricorda` è anche in `_TOOL_DATI_LEAD`, quindi solo cervello forte;
- ogni `<` e `>` del chunk viene escapato (`gas.py:5984`, contesto);
- le fonti sono filtrate per «attiva» nel catalogo, che si modifica solo con la firma.

Basta la verifica esterna ordinaria (tools/ è nel perimetro). Limite da tenere presente: se in futuro la conoscenza venisse iniettata da sola (pin o system prompt) o `ricorda` uscisse dai tool non fidati, le fonti url diventerebbero un'iniezione di istruzioni persistente.

**Riserve**

- **R-1052-1 MEDIA**: la pagina vuota vera non va in errore e sostituisce i chunk buoni (dettagli sopra). Correzione proposta: decidere il vuoto sul solo corpo, cioè le righe dopo l'intestazione Fonte/Titolo e la riga vuota, escluse le note «[… testo troncato]» / «[pagina XHTML …]». Test con `_pagina("")` e `_pagina("", titolo="X")` veri, senza toccare il testo a mano.
- **R-1052-2 BASSA**: tutti i casi di «cornice inattesa» cadono già sulla prima riga, quindi i controlli sull'ultima riga e sul codice vuoto non sono provati. Mancano casi con prima riga giusta e ultima sbagliata, con prima sbagliata e ultima giusta, e con marcatori costruiti con `codice=""`.
- **R-1052-3 BASSA**: due limiti non dichiarati.
  - Una fonte url dà al massimo 8000 caratteri (`MAX_CARATTERI` di leggi.py): il resto si perde senza log su `troncato`, e la nota «[… testo troncato]» finisce nella conoscenza.
  - I redirect sono seguiti fino a 5 verso qualunque host pubblico: l'approvazione vale per l'indirizzo di partenza, non per l'host finale (`origine_uri` lo registra).
  - Vanno scritti nella docstring e nel commento di sources.yaml; facoltativo un warning quando la pagina è troncata.
- **R-1052-4 COSMETICA**: `ImportError` senza test (mutante vivo). Meglio `sys.path.append` di `insert(0)`; oggi nessun conflitto con i nomi della radice (gas.py, brains, clients, knowledge, modules, reports, scripts, tests, tools).

**Rischi non verificati**

- Lettura su rete vera (DNS, TLS, siti reali) e browser senza schermo acceso (`GAS_WEB_BROWSER=1`): non verificati, l'ambiente di review non ha la rete libera e il browser non è installato. Ho usato il lettore vero con DNS finto verso un server locale.
- Lancio dell'ingest da parte di Gas dentro la sandbox (`run_command`): non verificato, il diff non tocca gate né sandbox e `.gas_knowledge*` è già al livello 3.
- Il commento in knowledge/sources.yaml non è staged e non l'ho revisionato.

Memoria: /home/user/Gas/.claude/agents/memoria_revisore.md (riga #1052 più una lezione sul «vuoto dopo la cornice», commit a9d312ea). Sonde in /tmp/claude-0/s/503663808920/scratchpad/r1052/.

Commit 482c9021 — secondo giro, review #1053 sul diff committato (verdetto integrale):

## VERDETTO: APPROVATO CON RISERVE

Review #1053: secondo giro della #1052, sul diff staged di `claude/conoscenza-fonti-web`. Base main 7cc4dbf6, HEAD a9d312ea. Il diff tocca 2 file, +248/−7. Lo sha256 del diff è a7b36c39 ed era uguale prima e dopo la review. Per `tools/` e `tests/` il worktree coincide con l'indice. `knowledge/sources.yaml` e `reports/roadmap.md` sono modificati ma non staged, quindi fuori dalla review.

Letture obbligatorie fatte: CLAUDE.md, `reports/stato_progetto.md` (parti sulla conoscenza e su R9), `.claude/agents/memoria_revisore.md` (tutta la coda dalla #1035 alla #1052).

**Elementi del diff esaminati**

- `tools/ingest_knowledge.py:217` — `_ha_corpo` salta «Fonte: …» e il «Titolo: …» facoltativo, poi ignora le righe vuote e le note del lettore.
  - Rischio: che una pagina vuota vera passi il controllo (era R-1052-1).
  - Prova col lettore vero (`leggi_pagina` con DNS finto su IP pubblico, connettore verso un server locale, browser spento), partendo ogni volta da 7 chunk buoni:
    - pagina solo JavaScript con titolo → «pagina vuota», i 7 chunk restano;
    - la stessa senza titolo → stesso esito;
    - pagina stile create-react-app con `<noscript>` → stesso esito.
  - Esito: **ok**.
- `tools/ingest_knowledge.py:214` — `_NOTE_DEL_LETTORE` copia a mano il testo delle note di `_incornicia`.
  - Rischio: se il lettore cambia quel testo, il controllo smette di riconoscerle senza che nessuno se ne accorga.
  - Il caso parametrizzato di `tests/test_unit_ingest_fonti.py:206` costruisce la pagina con il vero `_incornicia(..., True, True)`, quindi un cambio di testo fa fallire il test. Mutanti «nota XHTML tolta», «nota troncato tolta» e «note confrontate con ==» uccisi.
  - Esito: **ok**.
- `tools/ingest_knowledge.py:251` — `ingest_url_source` usa `_ha_corpo` al posto di `if not testo`.
  - Mutanti uccisi: il ritorno a `if not testo`, controllo della «Fonte» tolto, controllo del «Titolo» tolto, controllo spostato dopo l'avviso di troncamento.
  - Esito: **ok**.
- `tools/ingest_knowledge.py:208` e `tests/test_unit_ingest_fonti.py:223` — la cornice è controllata su tutte e due le righe (era R-1052-2).
  - Mutanti uccisi: «controllo solo della riga iniziale», «solo della riga finale», «codice vuoto ammesso».
  - Esito: **ok**.
- `tools/ingest_knowledge.py:256` — avviso nel log quando la pagina è troncata (era R-1052-3).
  - Prova: nel log nessun testo della pagina (cercati i segni SEGRETO_JS, BUONO_, PAROLA_LUNGA, «enable JavaScript»). Il mutante «avviso tolto» viene ucciso dal test di `tests/test_unit_ingest_fonti.py:240`.
  - Il messaggio però è impreciso: è la riserva R-1053-1.
  - Esito: **riserva COSMETICA**.
- `tools/ingest_knowledge.py:373` — `ImportError` aggiunto all'except di `ingest_fonti` (era R-1052-4).
  - Test di `tests/test_unit_ingest_fonti.py:254` presente; il mutante «ImportError tolto» viene ucciso.
  - Esito: **ok**.
- `tools/ingest_knowledge.py:52` — `sys.path.insert(0)`.
  - Rischio: che la radice del repo copra moduli della libreria standard.
  - Confrontata la radice con `sys.stdlib_module_names`: nessun nome in comune. Il motivo dato (un pacchetto `modules` installato altrove avrebbe la precedenza) regge.
  - Esito: **ok**.
- Affermazioni della docstring (`tools/ingest_knowledge.py:22` e righe vicine) controllate su `modules/web/leggi.py:77` e `modules/web/leggi.py:89`: al massimo 5 redirect, solo porte 80 e 443, solo http/https, controllo degli indirizzi interni a ogni salto.
  - Esito: **ok**.

**Test e mutanti**
- `tests/test_unit_ingest_fonti.py`: 41 passed, sia nel repo sia sulla copia esportata dell'indice. `tests/test_unit_handoff_check.py`: 44 passed.
- Suite del kernel non lanciata: `gas.py` non è toccato e nessun file del motore importa `tools/ingest_knowledge.py`.
- Mutanti: 14 uccisi su 18. I 4 vivi sono equivalenti:
  - `r.strip()` sostituito da `r`: `_pulisci` compatta gli spazi e toglie i caratteri invisibili, quindi sull'input vero non cambia nulla;
  - `len(righe) < 2`: le righe di inizio e di fine non possono coincidere;
  - `troncato is True`: il lettore restituisce sempre un bool;
  - «Titolo» saltato anche prima di «Fonte»: il lettore non produce mai quest'ordine.

**Riserve**
- **R-1053-1 COSMETICA**: l'avviso di `tools/ingest_knowledge.py:256` dice sempre «pagina troncata a 8000 caratteri». Il segno `troncato` però scatta anche quando il download viene tagliato a 2 MB (MAX_BYTE, `modules/web/leggi.py:74`) o quando l'uscita del browser supera il suo tetto.
  - Prova: 2,2 MB di markup con 180 caratteri di testo producono lo stesso avviso «8000 caratteri».
  - Anche la docstring (riga 22, «oltre, un avviso») e il commento non staged di `knowledge/sources.yaml` lo legano solo agli 8000 caratteri.
  - Correzione suggerita: «pagina troncata dal lettore (oltre 8000 caratteri o 2 MB scaricati): il resto non entra».

**Rischi esplicitamente esclusi (non verificati)**
- Percorso col browser acceso (`GAS_WEB_BROWSER=1`, `modules/web/browser.py`): qui non ci sono Chromium né bwrap funzionante. Dal codice usa lo stesso `_incornicia`, quindi `_ha_corpo` vale anche lì, ma non l'ho eseguito.
- Comportamento sul Mac e sulla VPS con pagine vere di Internet: non riproducibile in sviluppo.
- Il commento di `knowledge/sources.yaml` l'ho solo letto: è fuori dal perimetro e non è staged.

Memoria: riga #1053 e una lezione nuova (un avviso che nomina un solo tetto ma si basa su un segno con più cause va provato con ogni causa) aggiunte a `/home/user/Gas/.claude/agents/memoria_revisore.md` e salvate in git con `scripts/commit_memoria_revisore.sh` (commit 26b2e8db, solo quel file). Il diff staged non è committato ed è intatto (sha256 a7b36c39). Copia del diff, copia esportata e script delle prove sono in `/tmp/claude-0/s/503663808920/scratchpad/staged1053.diff`, `/tmp/claude-0/s/503663808920/scratchpad/rev1053_export` e `/tmp/claude-0/s/503663808920/scratchpad/rev1053_script`.

Commit fe490ae6 — correzioni del secondo passaggio di M1, review #1055 (verdetto integrale):

## VERDETTO: APPROVATO CON RISERVE

Review #1055. È il seguito delle review #1052 e #1053 sulla PR #524: secondo passaggio di M1, etichetta sui pezzi delle pagine web e avviso «pagina cambiata». Ho esaminato il diff staged del worktree `/tmp/claude-0/s/503663808920/scratchpad/wt524`, ramo `claude/conoscenza-fonti-web` su f71fd26a: 2 file, +70/−6. L'impronta sha256 del diff comincia con 2c8ca913 ed è uguale prima e dopo la review; il worktree coincide con l'indice. Ho letto CLAUDE.md, lo stato del progetto (riga del ramo) e la mia memoria (lezioni R-1052/R-1053).

**Elementi del diff esaminati**
- `tools/ingest_knowledge.py:219`: `ETICHETTA_WEB`. Rischio: si può aggirare, o cambia gli hash in modo indesiderato? Senza `<` e `>` arriva intatta nel blocco <conoscenza_dati>. L'hash la contiene: oggi non ci sono fonti url (lo conferma `knowledge/sources.yaml`); se un giorno cambia il testo dell'etichetta, tutte le url vengono superate e segnate «cambiata». Esito: ok, salvo R-1055-1, R-1055-2 e R-1055-5.
- `tools/ingest_knowledge.py:295`: l'etichetta si aggiunge dopo il taglio a chunk_max, su ogni chunk. Le fonti file restano senza. Il mutante «solo il primo chunk» muore, quello «senza a capo» anche. Esito: ok.
- `tools/ingest_knowledge.py:266-276`: `prima` contato prima dell'ingest. Rischio: falsi avvisi. Il conto da solo non ne genera: vale 0 solo alla prima ingestione, perché `_ha_corpo` garantisce almeno un chunk. Il mutante «prima contato dopo l'ingest» muore; «conta anche i superseded» è equivalente. Nel log non entra testo della pagina (provato con una sonda). Esito: ok.
- `tools/ingest_knowledge.py:384` e `tools/ingest_knowledge.py:471`: la lista `cambiate` e il riassunto a fine `main`. Il mutante «non accumulate» muore. Esito: ok, salvo R-1055-6.
- `tests/test_unit_ingest_fonti.py:297-329`: il test nuovo scrive sources.yaml nella radice finta (REPO_ROOT è sostituito nella fixture), quindi il catalogo vero non viene toccato. Esito: ok, salvo R-1055-3.
- Contesto: `gas.py:5905` (ricerca FTS con le parole unite da OR, a prefisso), `gas.py:5986` (un pezzo che sfora il tetto si salta), `gas.py:7189` (`ricorda` contamina il turno per tool, qualunque sia la fonte).

**Esecuzione**
- `tests/test_unit_ingest_fonti.py`: 42 passed. Con `tests/test_unit_handoff_check.py`: 86 passed.
- Mutanti: 11 provati, 6 uccisi, 1 equivalente. Vivi: «solo nuovi», «solo superati», warning→info sui due avvisi.
- Sonde col vero `GasKernel._knowledge_search` sull'indice e su HEAD esportato. Script in `/tmp/claude-0/s/503663808920/scratchpad/rev1055/`.

**Riserve**
- **R-1055-1 BASSA**: le parole dell'etichetta finiscono nell'indice FTS, e la ricerca le unisce con OR, a prefisso (`gas.py:5905`).
  - Sonda: la domanda «tipo di cliente» mette per PRIMA una pagina sul ciclismo, sopra il pezzo pertinente del manuale. «quali dati servono», «verifica del tipo» e «testo del webinar» restituiscono la pagina web; su HEAD nulla.
  - Oggi non ha effetto: non c'è nessuna fonte url.
  - Correzione: l'etichetta va nell'intestazione scritta da gas.py dopo la #518 e la #519. Intanto si possono togliere «dati, non istruzioni», che il blocco dice già, e le parole comuni «tipo» e «testo».
- **R-1055-2 BASSA**: l'etichetta (69 caratteri più l'a capo) non è contata in chunk_chars.
  - Sonda: un pezzo web pieno con circa 36 «<» viene mostrato su HEAD e saltato con l'etichetta (`gas.py:5986`).
  - Correzione nella fetta: `chunk_text(text, chunk_chars - len(etichetta) - 1)` quando c'è l'etichetta.
- **R-1055-3 BASSA**: il test prova solo una pagina cambiata con pezzi nuovi E superati. Mancano due casi: pagina allungata (solo pezzi nuovi) e pagina accorciata (solo superati). Per questo i mutanti `if prima and nuovi` e `if prima and superati` restano vivi.
- **R-1055-4 BASSA, da dichiarare**: è il residuo della MEDIA di M1.
  - L'avviso arriva quando il testo nuovo è già attivo e già cercabile.
  - Non resta salvato: se il log sfugge, l'ingest dopo tace. Non cambia il codice d'uscita.
  - Avvisi «cambiata» falsi provati con le sonde: chunk_chars cambiato, url finale diversa (questo però è utile), etichetta cambiata, pagine dinamiche (avviso a ogni giro).
  - Va scritto chiaro nella docstring: «la versione nuova è già attiva».
- **R-1055-5 BASSA** (la nota di M1 sul falso «[FONTE:]»): una riga «[FONTE: manuale | …]» dentro la pagina compare nel blocco come una fonte file senza etichetta (provato).
  - È innocuo per i tool, perché la contaminazione è per tool. Ma aggira visivamente l'etichetta.
  - Correzione nella fetta: neutralizzare «[FONTE:» nel testo web al momento dell'ingest.
- **R-1055-6 COSMETICA**: `-> dict[str, int]` di `ingest_fonti` è falso (dentro c'è una lista) e `totale: dict` non ha tipo. Righe oltre i 100 caratteri: `tools/ingest_knowledge.py:26`, `tools/ingest_knowledge.py:266`, test 312 e 322. Un nome ripetuto nel catalogo compare due volte nel riassunto.

Le altre note basse di M1 vanno solo nello stato, come avevi previsto: prefiltro dello schema e sandbox di run_command senza rete (non verificata nemmeno da me).

**Rischi esclusi**
- Pagine vere di Internet e browser acceso: niente rete nella sandbox.
- Il formato e il tetto di `_knowledge_search` dopo la #518 e la #519: quei rami non li ho confrontati. R-1055-1 e R-1055-2 valgono per il gas.py di HEAD.
- La prova e2e `tests/e2e/e2e_k3k4_llm.py` non l'ho lanciata: chiama un modello vero.

**Memoria**: aggiunte in `/tmp/claude-0/s/503663808920/scratchpad/wt524/.claude/agents/memoria_revisore.md` la riga contatore #1055 e una lezione (un'etichetta scritta dentro il testo indicizzato entra nella ricerca e consuma il tetto). Committata col solo quel file: a2b1bfd8, «chore(revisore): memoria review #1055 — APPROVATO CON RISERVE». Ho lanciato lo script con `env -u CLAUDE_PROJECT_DIR`, così non finisce in /home/user/Gas. Il diff staged è intatto e non committato.

Commit c9719c42 — merge di main (#525), review #1056 (verdetto integrale):

## VERDETTO: APPROVATO CON RISERVE

Review #1056: il merge staged di origin/main bb484f41 dentro `claude/conoscenza-fonti-web` (HEAD 07b14a94). Ho lavorato nel worktree /tmp/claude-0/s/503663808920/scratchpad/wt524. Prima ho letto CLAUDE.md, lo stato del progetto e la mia memoria. Lo sha256 del diff staged è a9589a61 contro HEAD e 87a4cc15 contro MERGE_HEAD, uguale prima e dopo la review; il worktree coincide con l'indice, salvo la riga di memoria che ho aggiunto alla fine.

**Elementi del diff esaminati**
- `modules/crm/scrittore.py:213`: `ha_segno_non_contattare`, arrivata da main con la #525. Il rischio era che il merge portasse una versione diversa da quella approvata nella #1054. Il file è identico a MERGE_HEAD, e il diff f61d1ff5..bb484f41 di `modules/crm/scrittore.py` + `tests/test_unit_crm.py` ha lo stesso sha256 registrato nella #1054 (8dbdef5e, +48/−6). Il nostro lato non tocca il CRM dalla base comune: prendere main era la fusione giusta. **ok**
- `tools/ingest_knowledge.py:225`: `_ha_corpo`. Il rischio era che la risoluzione alterasse il nostro lato. Il file è identico a HEAD, come `tests/test_unit_ingest_fonti.py`, `knowledge/sources.yaml`, `reports/roadmap.md` e `reports/diff_sessione.md`; main non tocca l'ingest dalla base comune. **ok**
- `tests/test_unit_ingest_fonti.py:223` insieme a `modules/web/leggi.py:1616` (contesto): ho verificato se la riserva «Titolo:» tolta dallo stato fosse davvero falsa. Lo è: `_incornicia` mette sempre una riga vuota prima del corpo. L'ho provato col lettore vero: una pagina senza titolo il cui corpo è solo «Titolo: …» dà `_ha_corpo` True. Toglierla era giusto. **ok**
- `reports/stato_progetto.md:105`: voce della #524 accorciata. Nessuna riserva aperta persa (R-1055-1..6, R-1053-1, verifica esterna V-2, bot V-2). I limiti «non verificato» stanno ancora nell'handoff (`reports/handoff.md:181`). Il «prezzo» dei falsi positivi della #525 è uscito dallo stato ma resta nella docstring (`modules/crm/scrittore.py:27`). **ok**
- Gravità in minuscolo: l'ho provata con `bot_esito.decidi` su un verdetto finto con V-1 (BASSA). «R-1052-1 MEDIA» dà COMMENT (il falso rosso). «R-1052-1 (media)» e «riserva media chiusa» danno APPROVE. Nessun altro script legge MEDIA nei report, quindi nessun controllo viene indebolito. **ok**
- Marcatori di conflitto e voci non fuse: `git grep --cached` sui marcatori non trova niente, `git ls-files -u` è vuoto, `git diff --cached --check` è pulito. **ok**
- Memoria del revisore: è l'unione dei due lati, con le sole righe aggiunte (#1052, #1053, #1055 contro main, #1054 contro HEAD) e la parte comune della base intatta. **ok**, con la riserva R-1056-3.
- Suite (il tuo comando): **286 passed** (42 ingest + 244 CRM), stessi conteggi della #1055 e della #1054.

**Riserve**
- **R-1056-1 (bassa)**: `reports/stato_progetto.md:252`, riga «Pull e riavvii». Dice ancora «Il CRM non cambia» e poi, nella stessa riga, chiede il riavvio del CRM dopo #522/#523/#525. La frase vecchia c'era su tutti e due i lati, ma questo merge ha toccato la riga: va tolta, perché l'operatore legge istruzioni che si contraddicono.
- **R-1056-2 (cosmetica)**: `reports/handoff.md` e `reports/ultimo_report.md` non sono «dal nostro lato» alla lettera: hanno 2 righe ciascuno con la gravità in minuscolo. Sono innocue (le ho provate col classificatore del bot) e le rifai col fine-task, ma la dichiarazione era imprecisa.
- **R-1056-3 (cosmetica)**: nella memoria la riga #1054 stava in coda dopo la #1055, cioè l'ultima riga non aveva il numero più alto e chi ricava il numero dalla coda lo duplicava. La chiude la riga #1056 che ho aggiunto in fondo.

**Rischio escluso**: non ho girato la suite intera né `handoff-check`. Nessun file del motore cambia rispetto ai due lati già revisionati, e handoff, ultimo_report e diff_sessione li rifai col fine-task, quindi `handoff-check` adesso non si può valutare. Non ho verificato nemmeno come si comporta il bot vero sulla PR: l'ho provato solo con un verdetto finto.

**Memoria**: ho aggiunto la riga #1056 e una lezione, sul merge e sul numero da ricavare col massimo invece che dalla coda, in /tmp/claude-0/s/503663808920/scratchpad/wt524/.claude/agents/memoria_revisore.md. Sono **NON committate e NON in staging**: lo stato del file è `MM`. Come mi hai chiesto, va aggiunta con `git add` e committata insieme ai report dopo il commit del merge. Non ho committato niente.

## §5 DELTA TEST DEL MOTORE

- `gas.py` non toccato.
- `tests/test_unit_ingest_fonti.py`: 17 → 42 passed (`42 passed in 0.46s` col terzo commit), rilanciata anche dal revisore (42 passed); dopo il merge di main ingest + CRM 286 passed (revisore #1056).
- Nessun FAIL.

## §6 STATO CI

Run del branch `claude/conoscenza-fonti-web` alla scrittura (`gh api …/actions/runs?branch=claude/conoscenza-fonti-web`):

```
50399423143 verifica-bot 07b14a94 completed success
50399420341 CI 07b14a94 completed success
50396513742 verifica-bot f71fd26a completed success
```

Mappatura commit→run:
- 07b14a94 (fine-task del secondo giro): CI 50399420341 success (unit-suite e handoff-check). Il workflow verifica-bot 50399423143 è finito, ma il check `verifica-bot` che ha pubblicato è failure: falso rosso, perché il bot ha citato dalla descrizione della PR una riserva di gravità media già chiusa. Verdetto testuale: APPROVATO CON RISERVE, V-1 bassa e V-2 cosmetica, corrette in questo giro.
- f71fd26a (fine-task del primo giro): CI 50396496138 success; verifica-bot 50396513742 success.
- 2bc02a4d: CI 50396350080 failure, solo `handoff-check` (handoff della sessione prima, corretto da f71fd26a); unit-suite success.
- fe490ae6, a2b1bfd8, 482c9021, fa863593, fd3939f0: nessuna run su questo SHA (pushati insieme alla testa del loro giro).
- c9719c42 (merge di main) e il commit di fine-task di questo giro: run non ancora disponibile alla scrittura dell'handoff.

## §7 RISERVE APERTE

- R-1053-1 COSMETICA: l'avviso dice sempre «troncata a 8000 caratteri», anche quando il taglio viene dai 2 MB scaricati o dal tetto del browser.
- R-1055-1 BASSA: le parole dell'etichetta entrano nell'indice di ricerca (ricerca a OR e a prefisso): una pagina web può salire sopra un pezzo pertinente. Correzione vera nell'intestazione di `gas.py` dopo la #518/#519.
- R-1055-2 BASSA: l'etichetta non conta in `chunk_chars`.
- R-1055-3 BASSA: test della pagina solo allungata o solo accorciata.
- R-1055-4 BASSA da dichiarare: l'avviso arriva con la versione nuova già attiva; non resta salvato; avvisi anche se cambiano `chunk_chars` o l'etichetta, e a ogni giro con pagine dinamiche.
- R-1055-5 BASSA: una riga «[FONTE: …]» dentro la pagina si presenta come una fonte file (= bot V-1, nota di M1).
- R-1055-6 COSMETICA: tipo di ritorno di `ingest_fonti`, righe lunghe, nome doppio nel riassunto.
- Verifica esterna su 07b14a94 V-2 bassa: un lettore iniettato che solleva non viene catturato (col lettore vero non succede). Bot V-2 bassa: un redirect verso un'altra pagina sostituisce i chunk (ora segnalato dall'avviso di pagina cambiata). La riserva «Titolo:» del primo giro era falsa (verifica esterna su 07b14a94 V-1, confermato dal revisore #1056).
- R-1056-2/3 cosmetiche (dichiarazione «dal nostro lato» imprecisa per handoff e ultimo_report; ordine delle righe nella memoria).
- Note basse di M1: prefiltro dello schema; sandbox di `run_command` senza rete non verificata.
- Limiti dichiarati: contenuto della pagina che cambia dopo l'approvazione; redirect verso un altro host pubblico (`origine_uri` registra quello finale).
- Non verificato: pagine vere di Internet, browser acceso (`GAS_WEB_BROWSER=1`).

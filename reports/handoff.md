# HANDOFF — Dossier di fine sessione

**Sessione:** 2026-12-18 — fonti di studio da indirizzo web (richiesta di M1: riserve della #523 nello stato, poi un punto di autonomia R9 fuori dai file della #518/#519; sotto-chat di M1)

---

## §0 DECISIONI UMANE RICHIESTE

1. Merge della PR #524 (https://github.com/Gasss23/Gas/pull/524) secondo CLAUDE.md §10 (la mergia M1).
2. Fonti vere da scegliere dall'operatore (commit su `knowledge/sources.yaml`), poi ingest sul Mac.

---

## §1 SCOPE & ESITO FETTE

- **Fetta 1 — riserve della #523 nello stato**: `FATTA`.
- **Fetta 2 — fonti `url` nel catalogo della conoscenza** (R9): `FATTA`. `tools/ingest_knowledge.py` + test.
- **R-1052-1 MEDIA e R-1052-2/3/4**: `FATTA` (secondo giro, review #1053).
- **R-1053-1 COSMETICA**: `DEFERITA — cosmetica, nello stato`.

---

## §2 GIT DIFF --STAT (sessione)

```
 .claude/agents/memoria_revisore.md |   4 ++++
 knowledge/sources.yaml             |   6 +++++-
 reports/diff_sessione.md           |  15 ++++++++-------
 reports/handoff.md                 | n/d
 reports/roadmap.md                 |   2 +-
 reports/stato_progetto.md          |   8 +++++---
 reports/ultimo_report.md           |  24 ++++++++++--------------
 tests/test_unit_ingest_fonti.py    | 152 ++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++
 tools/ingest_knowledge.py          | 103 ++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++-------
```

NB: regola «n/d» — il conteggio di `reports/handoff.md` non è misurabile al momento della scrittura; riga di totale tolta.

## §3 GIT LOG --ONELINE (sessione)

```
2bc02a4d docs(conoscenza): tipo url nel commento del catalogo e roadmap R9
482c9021 conoscenza: fonti di studio da indirizzo web nel catalogo
fa863593 chore(revisore): memoria review #1053 — APPROVATO CON RISERVE
fd3939f0 chore(revisore): memoria review #1052 — APPROVATO CON RISERVE
```

NB: il commit di fine-task che contiene questo file non compare in questo log, per costruzione. I commit sono stati scritti sopra 7cc4dbf6 e poi ribasati su main dopo il merge della #523 (f61d1ff5): il diff di `tools/` e `tests/` non cambia (la #523 non li tocca); nella memoria del revisore il conflitto con la riga #1051 è risolto tenendo le due righe.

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

## §5 DELTA TEST DEL MOTORE

- `gas.py` non toccato.
- `tests/test_unit_ingest_fonti.py`: 17 → 41 passed (`41 passed in 0.40s` dopo il rebase su main), rilanciata anche dal revisore (41 passed).
- Nessun FAIL.

## §6 STATO CI

Run del branch `claude/conoscenza-fonti-web` alla scrittura (`gh api …/actions/runs?branch=claude/conoscenza-fonti-web`):

```
50396354810 verifica-bot 2bc02a4d completed skipped
50396350080 CI 2bc02a4d in_progress null
```

Mappatura commit→run:
- 2bc02a4d (head del push): run CI 50396350080, in corso alla scrittura dell'handoff; verifica-bot 50396354810 skipped (etichetta `verifica` non ancora messa).
- 482c9021, fa863593, fd3939f0: nessuna run su questo SHA (pushati insieme all'head; il loro albero è compreso in quello di 2bc02a4d).
- Commit di fine-task (questo handoff): run non ancora disponibile alla scrittura dell'handoff.

## §7 RISERVE APERTE

- R-1053-1 COSMETICA: l'avviso dice sempre «troncata a 8000 caratteri», anche quando il taglio viene dai 2 MB scaricati o dal tetto del browser.
- Limiti dichiarati: contenuto della pagina che cambia dopo l'approvazione; redirect verso un altro host pubblico (`origine_uri` registra quello finale).
- Non verificato: pagine vere di Internet, browser acceso (`GAS_WEB_BROWSER=1`).

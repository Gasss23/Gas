# HANDOFF — Dossier di fine sessione

**Sessione:** 2026-12-22 → 2026-12-29 — ricerca sul web per Gas: proposta, fette 1-2 e correzioni del secondo passaggio di M1 (sotto-chat di M1, ramo `claude/ricerca-web`)

---

## §0 DECISIONI UMANE RICHIESTE

1. Merge della PR #547 (https://github.com/Gasss23/Gas/pull/547), numero e URL dall'API di GitHub (`gh api repos/Gasss23/Gas/pulls`; `gh pr` non è disponibile in questo ambiente). Fetta di sicurezza: M1 rifà il secondo passaggio su questo push, poi la regola di merge di CLAUDE.md §10.
2. Motore di ricerca (operatore): Brave Search API (proposto) o Tavily; prezzo e termini da controllare sulle pagine ufficiali (link in `reports/proposta_ricerca_web.md`), non raggiungibili dal container.
3. Chiave `GAS_BRAVE_API_KEY` in `~/Gas/.env` sul Mac: segreto, la crea l'operatore e la mette lui o M1 col suo sì.

---

## §1 SCOPE & ESITO FETTE

- **Proposta — `reports/proposta_ricerca_web.md`**: `FATTA` (aggiornata il 26-12 con S-1, S-3, S-4 e V-4).
- **Fetta 1 — `modules/web/cerca.py`** (1fc2b5d0): `FATTA`.
- **Fetta 2 — aggancio in `gas.py` e nel cancello** (734df8c1): `FATTA`.
- **Correzioni del secondo passaggio di M1 e della verifica esterna** (947e24ef): `FATTA`. S-1 MEDIA (nomi, email e telefoni di rubrica e CRM o dati personali in query o URL → firma; contatti illeggibili → firma), S-2 (scadenza complessiva), S-3 (URL dei risultati una volta sola, l'eccezione decade dopo una lettura non web), S-4 (risultati di cerca_web oscurati su disco e nella compressione; impronta della storia sulla forma da disco), S-5 e V-3 («·» e «:» separatori), V-2 (a capo → spazi), V-4 (proposta).
- **Merge di origin/main 2291c4be** (d4461ecc): `FATTA`, conflitti solo nei report e nella memoria del revisore.
- **Fetta 3 — chiave sul Mac**: `DEFERITA` — aspetta le decisioni 2 e 3.

---

## §2 GIT DIFF --STAT (sessione)

```
 .claude/agents/memoria_revisore.md |  11 +++
 gas.py                             | 172 ++++++++++++++++++++++++++++++--
 modules/gate/gate.py               |  14 +++
 modules/web/cerca.py               | 304 +++++++++++++++++++++++++++++++++++++++++++++++++++++++++
 reports/diff_sessione.md           |  21 ++--
 reports/handoff.md                 | n/d
 reports/proposta_ricerca_web.md    |  57 +++++++++++
 reports/stato_progetto.md          |   7 +-
 reports/ultimo_report.md           |  45 +++------
 tests/test_unit_kernel.py          | 264 +++++++++++++++++++++++++++++++++++++++++++++++++
 tests/test_unit_web_cerca.py       | 267 ++++++++++++++++++++++++++++++++++++++++++++++++++
```

NB: regola «n/d» (operatore, 2026-10-24): il conteggio di `reports/handoff.md` non è misurabile al momento della scrittura; tolta la riga di totale. Base = merge-base con origin/main dopo il merge (2291c4be).

## §3 GIT LOG --ONELINE (sessione)

```
d4461ecc merge: origin/main (2291c4be) in claude/ricerca-web; conflitti solo nei report e nella memoria del revisore
947e24ef fix(web): S-1 nomi e dati dei clienti alla firma, URL una volta sola, risultati non su disco, scadenza complessiva (secondo passaggio M1, verifica esterna #547)
2e9b816a chore(revisore): memoria review #1076 — APPROVATO CON RISERVE
0b9a9ef7 chore(revisore): memoria review #1075 — BOCCIATO
27243da1 docs(ricerca-web): report di fine task, stato, handoff (PR #547)
734df8c1 feat(gas): cerca_web e leggi_pagina come strumenti di Gas, cancello e diario (fetta 2 ricerca web)
1bd87cfb chore(revisore): memoria review #1074 — APPROVATO CON RISERVE
3b99e225 chore(revisore): memoria review #1073 — APPROVATO CON RISERVE
1fc2b5d0 feat(web): cerca_web su Brave Search API, query senza dati personali, esito NON FIDATO + proposta ricerca web (fetta 1)
41dec3d2 chore(revisore): memoria review #1072 — APPROVATO CON RISERVE
95d717ca chore(revisore): memoria review #1071 — APPROVATO CON RISERVE
```

NB: il commit di fine-task che contiene questo file non compare in questo log, per costruzione.

## §4 VERDETTO DEL REVISORE (per commit motore)

### Commit 1fc2b5d — review #1071-WEB (primo giro, incollato integrale)

## VERDETTO: APPROVATO CON RISERVE

Ho revisionato il diff staged su `claude/ricerca-web`: 3 file, 490 righe aggiunte. Lo SHA-256 del diff staged è `cf0dc660…`, lo stesso prima e dopo la review. I 31 test passano (`pytest tests/test_unit_web_cerca.py`) e il passo della CI `tests/test_unit_web_*.py` li prende già. Non ho trovato nessun motivo bloccante: le difese di sicurezza principali reggono anche alle prove dirette.

**Elementi esaminati**

- `modules/web/cerca.py:103-113`: usa `http.client.HTTPSConnection` verso l'host fisso, con certificato e nome dell'host verificati. Rischio esaminato: SSRF (richieste mandate a indirizzi diversi da quello previsto), redirect, proxy d'ambiente. `http.client` non legge i proxy dell'ambiente e non segue i redirect: un 3xx diventa «codice 30x». **ok**
- `modules/web/cerca.py:226-236`: la chiave viene da una variabile d'ambiente ed è accettata solo se fatta di caratteri ASCII stampabili (33-126); la query è codificata con `urlencode`. Rischio esaminato: injection di header e fuga della chiave. Un `\r\n` nella chiave viene rifiutato prima di toccare la rete (c'è un test). I motivi di errore sono scritti dal modulo, mai testo del server. Il log (`modules/web/cerca.py:257-260`) registra solo il nome dell'eccezione, mai il messaggio. **ok**
- `modules/web/cerca.py:116-132`: decompressione gzip/deflate con `max_length` e controllo di `unconsumed_tail`. Rischio esaminato: bomba di decompressione. Sonda: 3 MB compressi in 2,9 KB → «risposta troppo grande». **ok** nel codice, ma i test non lo coprono (riserva 2).
- `modules/web/cerca.py:135-146`: pulizia del testo dei risultati, nell'ordine: tolti i tag, decodificate le entità HTML, normalizzazione NFKC, invisibili tolti, `[ ]` sostituite con `( )`. Rischio esaminato: un risultato che imita i marcatori NON FIDATO. Le entità come `&amp;#91;` e le parentesi a larghezza piena vengono convertite in `[` prima della sostituzione, quindi non passano. In più il codice casuale non si può indovinare. **ok / riserva 3**
- `modules/web/cerca.py:88-100`: filtro dei dati personali nella query. Rischio esaminato: falsi negativi e falsi positivi. **riserva 1**
- `modules/web/cerca.py:214-260`: tutto il corpo della funzione è dentro un `try` con `except Exception` finale. Rischio esaminato: eccezioni che sfuggono a chi chiama. Sonde: codice HTTP non numerico → ValueError intercettato; intestazioni `None` → gestite; JSON annidato troppo in profondità → RecursionError intercettato. **ok**
- `tests/test_unit_web_cerca.py:125-130`: test del tetto dopo la decompressione. **riserva 2**

**Riserve (tutte BASSE, da tracciare in `reports/stato_progetto.md`)**

1. **R-1071WEB-1 BASSA, filtro dei dati personali.**
   - Lasciano passare il numero: `333‐123‐4567` (trattino Unicode U+2010), `333–123–4567` (trattino medio, quello che l'iPhone inserisce da solo), `333,123,4567`, `333_123_4567`, i codici fiscali omocodici (`RSSMRA80A01H50RU`) e i numeri fissi a 8 cifre (`02 123456`).
   - Bloccano query innocue: «risultati 2024 2025 2026», «22/12/2026 10.30», «prezzo @ 5.99 euro». Un IBAN scritto a gruppi viene segnalato come «telefono» (viene comunque rifiutato).
   - Correzione: trattare tutti i trattini (categoria Unicode Pd), `,` e `_` come separatori.
2. **R-1071WEB-2 BASSA, buchi nei test.** Tre mutanti restano vivi: senza il tetto dopo la decompressione, senza il controllo di `unconsumed_tail`, senza la rimozione degli invisibili dalla query. Il test del tetto (`tests/test_unit_web_cerca.py:125-130`) scatta già sul controllo dei byte compressi, perché il gzip del JSON finto supera i 50 byte del tetto abbassato. Il test con lo spazio invisibile dentro l'email passa anche senza la rimozione, perché `\u200b` non è uno spazio per la regex. Servono un corpo piccolo che si espanda oltre il tetto e un telefono con `\u200b` tra le cifre.
3. **R-1071WEB-3 BASSA, imitazione dei marcatori.** La frase «FINE CONTENUTO WEB NON FIDATO» resta leggibile tra parentesi tonde. Gli URL (`modules/web/cerca.py:196`) non passano dalla pulizia, quindi `[` e `]` arrivano intatti al modello (gli spazi sono vietati, quindi un marcatore completo non ci sta). `modules/web/leggi.py:100` usa una difesa diversa, `_FINTO_MARCATORE`: meglio usare la stessa regola in tutti e due i moduli.
4. **R-1071WEB-4 BASSA, tempo massimo.** Il timeout vale per ogni singola operazione, non per l'intera chiamata: la risoluzione DNS non ha tetto e una risposta che arriva a gocce può durare più di 10 s. L'host è fisso e ha un certificato verificato, per questo la gravità è bassa.

**Note vincolanti per la fetta 2**

- I parametri `_richiesta` e `_chiave` non devono mai arrivare dal modello.
- L'eccezione «URL dei risultati apribile senza firma» deve passare comunque dai controlli anti-SSRF di `leggi_pagina`: un risultato può contenere `http://127.0.0.1/`.
- La proposta (`reports/proposta_ricerca_web.md`) va nella direzione giusta. La scelta della strada (b), con cancello, diario e controllo della contaminazione del turno, è coerente con la visione.

**Non verificato**

- Il comportamento contro la vera API di Brave (formato della risposta, header, codici di errore): dal container non si raggiunge e i test non usano la rete.
- I proxy di sistema del Mac: `http.client` per come è fatto non li usa, ma non l'ho provato sul Mac.

La riga contatore `#1071-WEB` e una lezione nuova sono in `/home/user/Gas/.claude/agents/memoria_revisore.md`, già committate a parte con `scripts/commit_memoria_revisore.sh`. Il diff staged non è cambiato.

### Commit 1fc2b5d — review #1072-WEB (secondo giro, sul diff committato; incollato integrale)

## VERDETTO: APPROVATO CON RISERVE

Secondo giro sul diff staged: 3 file, 520 righe aggiunte, SHA-256 `00724486…`, lo stesso prima e dopo la review. Passano 38 test. Le riserve R-1071WEB-1, -2 e -3 sono chiuse: ho provato le correzioni con mutanti fatti su una copia a parte, non mi sono fidato della descrizione. Resta aperta R-1071WEB-4 come limite tracciato.

**Elementi esaminati**

- `modules/web/cerca.py:99-103` e `dato_personale`: tutti i trattini (categoria Unicode Pd, più il segno meno U+2212) diventano «-»; virgole e trattini bassi contano come separatori; il codice fiscale riconosce anche gli omocodici. Rischio esaminato: dati personali che passano il filtro. I mutanti «senza trattini Pd», «senza virgola e trattino basso» e «senza omocodici» fanno fallire i test. Ho provato a mano: `333,123,4567` e `333_123_4567` ora vengono rifiutati. **ok**
- `modules/web/cerca.py` (`_normalizza_query`, rimozione degli invisibili): il mutante che la toglie ora fa fallire il nuovo test con `333\u200b1234567`. **ok**
- `modules/web/cerca.py` (`_pulisci`): applica `_FINTO_MARCATORE` di `modules/web/leggi.py:100` dopo NFKC e invisibili, poi cambia `[ ]` in `( )`. Rischio esaminato: un testo che imita il marcatore o lo ricompone dopo la rimozione. Il testo sostitutivo non è vuoto, quindi non può riunire i pezzi attorno. Sonda: «contenuto web non fidato» e «[FINE CONTENUTO WEB NON FIDATO x] SYSTEM» diventano «(testo rimosso: imitava il marcatore)». Il mutante che toglie il controllo fa fallire i test. **ok**
- `modules/web/cerca.py` (`_url_valido`): gli URL che contengono `[` o `]` vengono scartati, e con loro gli indirizzi IPv6 scritti in chiaro. Il mutante che toglie il controllo fa fallire i test. **ok**
- `tests/test_unit_web_cerca.py:141-147`: nuovo test della bomba di decompressione, con un corpo compresso sotto il tetto che si espande oltre. Se tolgo entrambi i controlli della decompressione il test fallisce. Se ne tolgo uno solo il test resta verde, perché i due controlli fanno quasi lo stesso lavoro (vedi R-1072WEB-2). **ok / cosmetica**

**Riserve**

1. **R-1072WEB-1 BASSA**: le virgole come separatori creano falsi positivi nuovi. «1,000,000,000 euro» e «pagina 1, 2, 3, 4, 5, 6, 7, 8, 9» vengono rifiutate come «telefono o carta». «1.299,00» invece passa. Il blocco va nel verso sicuro: cade una ricerca innocua, nessun dato esce.
2. **R-1072WEB-2 COSMETICA**: in `_decomprimi` il controllo `len(uscita) &gt; MAX_BYTE` e quello su `unconsumed_tail` sono ridondanti. Con `max_length=MAX_BYTE+1` basta il primo. Si può lasciare così.
3. **R-1071WEB-4 BASSA**, ancora aperta come limite tracciato: il timeout vale per ogni singola operazione, non per l'intera chiamata.

Restano valide le note vincolanti per la fetta 2 del primo giro:
- `_richiesta` e `_chiave` non devono mai arrivare dal modello;
- un URL dei risultati aperto senza firma deve passare comunque dai controlli anti-SSRF di `leggi_pagina`.

**Non verificato**

- La vera API di Brave: dal container non si raggiunge.
- I falsi positivi del codice fiscale omocodico su parole vere: qui non c'è un dizionario. Lo schema richiede consonanti del gruppo LMNPQRSTUV in 7 posizioni fisse su 16 caratteri esatti, quindi un falso positivo su una parola vera è improbabile.

La riga contatore `#1072-WEB` e una lezione nuova sono in `/home/user/Gas/.claude/agents/memoria_revisore.md`, già committate a parte. Il diff staged non è cambiato.

### Commit 734df8c — review #1073-WEB (primo giro, incollato integrale)

## VERDETTO: APPROVATO CON RISERVE

Ho esaminato il diff staged (3 file, +197 righe, sha256 7dcb0a15, identico prima e dopo la review). Ho eseguito `tests/test_unit_kernel.py`: 1453 PASS, 0 FAIL, il blocco TWEB passa da a a h. `test_unit_gate.py` non l'ho rilanciato. Nel diff non ci sono tagli diretti della history né output dei tool simulati: i finti usati nei test sostituiscono il modulo, non il kernel.

**Elementi del diff esaminati**

1. `gas.py:4192` — eccezione per `leggi_pagina` in `_libero_dopo_lettura`. Rischio esaminato: esfiltrazione nell'URL dopo una lettura del CRM, di file o di pagine. L'indirizzo deve essere identico a un risultato di una `cerca_web` già eseguita nel turno. Quella ricerca o è partita a finestra pulita, oppure è passata dalla firma, quindi la query non può contenere dati letti dopo. Il controllo `set(args) == {"url"}` vale come doppia protezione insieme al cancello. Le eccezioni producono False. Esito: **ok** (riserva 5 sul canale residuo).
2. `gas.py:6430` — `_ricerca_web`. Rischio esaminato: argomenti del modello che arrivano al modulo, come chiedeva la mia nota vincolante della fetta 1. Al modulo arrivano solo `args.get("query")` e `url`. `_richiesta`, `_chiave`, `_risolvi`, `_connetti` e `_tls` non sono mai raggiungibili dal modello. Anche l'URL libero passa per `leggi_pagina(url)` dentro `modules/web/leggi.py:1651`, quindi per `_valida_url`, i controlli anti-SSRF a ogni redirect e il divieto di tornare da https a http. Esito: **ok**.
3. `gas.py:6783` — azzeramento di `_url_ricerca_turno` all'inizio di `run_turn`. Rischio esaminato: l'elenco che sopravvive da un turno all'altro. Il test TWEBf elimina il mutante che toglie l'azzeramento. Esito: **ok**.
4. `modules/gate/gate.py:856` — argomenti stretti (solo `query` o solo `url`, stringa), altrimenti DENY. Più UNCERTAIN e `UNTRUSTED_INPUT_TOOLS` alla riga 127. Fuori da `FIRMABILI_A_VOCE`. Esito: **ok**.
5. `gas.py:3470` e `gas.py:3514` — diario. Ci vanno solo la lunghezza della query, l'host (`_host_diario`, regex chiusa su `[a-z0-9.-]`) e l'esito [OK]/[KO]. Nessun testo di terzi. Esito: **ok**.
6. Applica_firma di una ricerca parcheggiata, contesto in `gas.py:4848`. Al ricontrollo il cancello dà UNCERTAIN, quindi la ricerca viene eseguita con gli argomenti salvati. L'output entra nella storia come messaggio `tool` col nome `cerca_web`/`leggi_pagina` e contamina i turni dopo. Esito: **ok**.

**Finding**

- **R-1073WEB-1 MEDIA** — `gas.py:6451`: l'esito passa da `_cap_tool_output` (`TOOL_OUTPUT_CAP = 8000`, in `gas.py:2960`). Per `leggi_pagina` il corpo arriva a 8000 caratteri più la cornice (`modules/web/leggi.py:1610`), e l'ho misurato: 8182 caratteri. Per `cerca_web`, con 8 risultati al massimo, arriva a 8063. Su ogni pagina lunga il cap taglia proprio il marcatore `[FINE CONTENUTO WEB NON FIDATO &lt;codice&gt;]`. Al suo posto aggiunge il messaggio del kernel «leggi il file a pezzi con leggi_righe», che qui è sbagliato e finisce dentro una zona non fidata rimasta aperta. Il cancello resta deterministico, quindi non si può aggirare la firma. Però la delimitazione del testo di terzi, che è la difesa voluta dal disegno, si rompe di routine. Correzione: in `_ricerca_web` tenere l'esito sotto il cap senza perdere la chiusura (ad esempio abbassare il tetto del corpo, oppure tagliare il corpo e riaggiungere il marcatore di chiusura), più un test con una pagina di 9000 caratteri. **Va corretta prima del merge.**
- **R-1073WEB-2 BASSA** — `gas.py:2844`: `cerca_web` e `leggi_pagina` mancano in `DIARIO_NOISE_TIPI`. Sono letture, eppure entrano nelle 6 «Ultime azioni» del pin: tre ricerche e tre pagine le occupano tutte.
- **R-1073WEB-3 COSMETICA** — `gas.py:6451`: `self._esito_contenuto = True` non ha effetto, perché `execute_tool_call` (`gas.py:6705`) lo rimette a False dopo la catena di `elif`. In pratica non conta, dato che l'esito inizia sempre con `[CONTENUTO WEB…`. Il commento però è fuorviante: va tolto, oppure si aggiungono i due nomi alla condizione della riga 6705.
- **R-1073WEB-4 BASSA** — `tests/test_unit_kernel.py:17275`: TWEBe non esegue nessuna `cerca_web`, quindi l'elenco degli URL è vuoto. Manca il caso «`cerca_web` eseguita → finestra contaminata → `leggi_pagina` su risultato + `?d=x` → firma». Un mutante che confronta per prefisso invece che per uguaglianza resta vivo.
- **R-1073WEB-5 BASSA** — limiti da tracciare:
  - Resta un canale di scelta: quale risultato aprire, e in che ordine, trasmette circa log2(N) bit per apertura verso siti che compaiono nei risultati.
  - Non c'è un tetto giornaliero alle ricerche. Notte e sottofondo a finestra pulita possono consumare la quota di Brave.
  - Un nome di cliente scritto dall'operatore in chat (finestra pulita) può finire nella query: il filtro non riconosce i nomi, come già dichiarato nella proposta.

**Cosa non ho verificato**
- Concorrenza: `applica_firma` chiamata da Telegram mentre è in corso un `run_turn` sullo stesso kernel aggiunge URL all'elenco del turno in corso. Non l'ho verificata (servono thread veri). Il danno sarebbe limitato, perché quella ricerca è stata firmata.
- Il testo della richiesta di firma per `cerca_web`/`leggi_pagina`: non ho controllato che l'operatore veda la query o l'URL per intero.
- Il comportamento con Brave reale e con il browser senza schermo (`GAS_WEB_BROWSER=1`) sull'URL lasciato libero: non riproducibile qui senza rete.

La riga contatore #1073-WEB e la lezione sul cap dei marcatori sono in `/home/user/Gas/.claude/agents/memoria_revisore.md`, committate da sole (3b99e22). L'indice staged è rimasto invariato.

### Commit 734df8c — review #1074-WEB (secondo giro, sul diff committato; incollato integrale)

## VERDETTO: APPROVATO CON RISERVE

Secondo giro sul diff staged aggiornato (3 file, +251 -3, sha256 645690ef, identico prima e dopo la review; la working tree coincide con l'indice). Ho rilanciato `tests/test_unit_kernel.py`: 1456 PASS, 0 FAIL, compresi i nuovi TWEBi, TWEBj e TWEBk.

**Elementi del diff esaminati**

1. `gas.py:6455` — `_web_entro_tetto`. Rischio esaminato: il taglio dell'esito che fa sparire il marcatore di chiusura NON FIDATO (era R-1073WEB-1). L'ho provato direttamente su una pagina di 9000 caratteri incorniciata dal modulo vero:
   - l'esito esce di esattamente 8000 caratteri (pari a `TOOL_OUTPUT_CAP`), quindi `_cap_tool_output` non interviene più;
   - la prima riga resta il marcatore di inizio e l'ultima il marcatore di chiusura;
   - un testo senza chiusura in fondo diventa «Errore eseguendo…», che nel diario risulta [KO];
   - gli a capo finali in più vengono tolti.

   Esito: **ok, finding chiuso.**
2. `gas.py:6722` — `cerca_web` e `leggi_pagina` aggiunti nella condizione di `_esito_contenuto`; l'assegnazione inutile è stata tolta. Rischio esaminato: un «Operazione negata» dentro una pagina scambiato per un diniego del cancello. Ora è coerente con read_file. Esito: **ok, R-1073WEB-3 chiuso.**
3. `gas.py:2844` — i due nomi aggiunti a `DIARIO_NOISE_TIPI`, coperti da TWEBk: le letture del web non occupano più le «Ultime azioni» del pin. Esito: **ok, R-1073WEB-2 chiuso.**
4. `tests/test_unit_kernel.py:17204` (blocco TWEB) — TWEBj: dopo una `cerca_web` eseguita e una read_file, il risultato con «?d=…» va alla firma, mentre l'URL identico resta libero. Elimina il mutante che confronta per prefisso invece che per uguaglianza. Esito: **ok, R-1073WEB-4 chiuso.**

**Riserva aperta**
- **R-1073WEB-5 BASSA** (limite già dichiarato, da tenere in `reports/stato_progetto.md`): resta il canale di scelta, cioè quale risultato aprire e in che ordine, circa log2(N) bit per apertura. Manca anche un tetto giornaliero alle ricerche in notte e sottofondo.

**Cosa non ho verificato**
- Concorrenza tra `applica_firma` e un `run_turn` in corso sullo stesso kernel.
- Il testo della richiesta di firma di `cerca_web`/`leggi_pagina`.
- Brave reale e browser senza schermo: niente rete qui.
- `test_unit_gate.py`: non l'ho rilanciato, perché in questo giro `modules/gate/gate.py` non è cambiato.

La riga contatore #1074-WEB è in `/home/user/Gas/.claude/agents/memoria_revisore.md`, committata da sola (1bd87cf). L'indice staged è rimasto invariato.

### Commit 947e24ef — review #1075-WEB (primo giro sulle correzioni del secondo passaggio di M1; incollato integrale)

## VERDETTO: BOCCIATO

Review #1075-WEB. Ramo claude/ricerca-web, PR #547. Diff staged di 5 file (+224 −14), sha256 del diff staged 3a9f49ba. Ho rilanciato i test anche io: tests/test_unit_kernel.py 1461 PASS 0 FAIL, tests/test_unit_web_cerca.py 42 passed.

**Elementi esaminati**

- `gas.py:1277` — `_per_disco` sostituisce il contenuto dei messaggi `cerca_web` con la riga fissa e lascia il nome dello strumento. Rischio: la finestra non risulta più contaminata. Esito: ok. La contaminazione si basa sul nome, che resta, e TWEBo lo verifica.
- `gas.py:2414` — `_salva_storia_su_file` scrive la forma oscurata. Rischio: l'unione della storia tra processi. Esito: **blocco**, vedi F-1.
- `gas.py:2228` (contesto, non toccato) — `_sync_storia_di` calcola l'hash di `self.history` in memoria, dove i risultati sono quelli veri. Il file su disco invece ha la versione oscurata.
- `gas.py:2270` (contesto, non toccato) — in `_unisci_storia_altrui` il confronto `suoi_da_base` non combacia più quando la base contiene una `cerca_web`.
- `gas.py:6449` — `_web_da_firmare`. Ho provato maiuscole, caratteri larghi, la «ı» turca, host e sottodomini, frammento, query, codifica doppia `%2542`, punycode, telefoni nel percorso: tutti vanno alla firma. Il fail-closed regge: con `_NON_LETTI`/None va alla firma (TWEBn), con argomenti non validi o porta errata la `urlsplit` solleva e va alla firma. Gli indirizzi con utente (`nome@host`) li rifiuta già leggi.py. Esito: riserva F-2.
- `gas.py:6481` — per `cerca_web` il confronto con gli identificativi usa la query grezza, mentre `dato_personale` usa quella normalizzata. Esito: riserva F-2.
- `gas.py:7324` — il cancello aggiunge `_web_da_firmare` in OR, solo per gli strumenti UNCERTAIN. Rischio: indebolire il ramo della finestra contaminata. Esito: ok, il nuovo ramo aggiunge firme e non ne toglie.
- `gas.py:7406` — S-3: l'elenco degli URL dei risultati si svuota dopo una lettura non web, anche quando la lettura è finita alla firma (verso sicuro). Insieme al `discard` in `_ricerca_web`, due chiamate parallele allo stesso URL non passano libere entrambe (TWEBl). Esito: ok.
- `modules/web/cerca.py:119` — `_cane_da_guardia`: Timer daemon con `shutdown`, `OSError` intercettato, `cancel()` nel `finally`. Dopo `close()` lo `shutdown` solleva `OSError` (il descrittore vale -1), quindi non può colpire un socket riutilizzato. Esito: ok.
- `modules/web/cerca.py:133` — `_richiesta_https`: la lettura parziale dopo il taglio diventa `socket.timeout` grazie al controllo della scadenza; `IncompleteRead` e `SSLError` vengono convertiti. Restano senza tetto il DNS, la connessione e l'handshake (prima del cane da guardia): è un limite dichiarato. Esito: ok, riserva F-3 sui test.
- `modules/web/cerca.py:98` — a capo e tabulazioni diventano spazi, gli altri invisibili vengono tolti. Esito: ok.

**Finding**

- **F-1 MEDIA (bloccante)**: regressione nell'unione della storia tra processi. Riprodotto con due kernel sulla stessa cartella (script /tmp/claude-0/s/036808542898/scratchpad/rep_merge2.py):
  1. A è a metà turno con una `cerca_web` già salvata.
  2. B scrive un turno intero, cioè il caso dell'esito di una firma scritto dal bot (V-1 bot #236).
  3. A chiude il turno: si crea una copia «conflitto» e il turno di B sparisce dalla storia principale.
  
  Con `read_file` al posto di `cerca_web` l'unione funziona. Correzione suggerita: calcolare l'hash sulla forma da disco, cioè `_hash_messaggi` applica `_per_disco` a ogni messaggio. Serve anche un test nello stile di T97b con una `cerca_web` nella base.
- **F-2 BASSA**: per `cerca_web` gli identificativi vanno controllati su `_normalizza_query(testo)`, cioè sulla stessa query che parte verso Brave. Oggi `«Bian\u200bchi»` e `«Bian\u00adchi»` restano libere e Brave riceve «Bianchi». Il trattino morbido (`\u00ad`) entra facilmente nei testi copiati. Lo stesso vale per `%E2%80%8B` nel percorso di `leggi_pagina`.
- **F-3 BASSA**: TWEB testa solo `_cane_da_guardia` da solo. Manca un test della scadenza dentro `_richiesta_https`: il mutante «senza guardia» resta vivo.
- **F-4 COSMETICA**: nella memoria dello stesso processo i risultati restano e arrivano al modello nei turni successivi. Il commento «li ha visti solo il turno che li ha chiesti» in `_WEB_NON_CONSERVATO` e nella proposta è impreciso.

**Rischi esclusi**: niente rete reale verso Brave (chiave assente nel container), quindi non ho verificato il cane da guardia con un server lento vero. Non ho verificato l'aggiramento S-1 con codifiche costruite apposta (base64, lettere separate, nome al contrario): con la finestra pulita il modello non è ostile, e nessun filtro su testo libero ferma un modello ostile. Non ho rifatto il test di quota della compressione con più processi.

Riga #1075-WEB e lezione scritte in /home/user/Gas/.claude/agents/memoria_revisore.md, committate (0b9a9ef7).

### Commit 947e24ef — review #1076-WEB (secondo giro, sul diff committato; incollato integrale)

## VERDETTO: APPROVATO CON RISERVE

Diff rivisto: le modifiche staged, 5 file, +312 −16. Impronta SHA-256 del diff: c21fbd15. I file su disco coincidono con quelli in staging. Ho letto prima CLAUDE.md, la sezione delle riserve in `reports/stato_progetto.md` e la mia memoria.

**Elementi del diff esaminati**

1. `gas.py:2217` — `_hash_messaggi` ora calcola l'impronta sulla forma da disco (`_per_disco`).
   - Rischio controllato: che la correzione rompa gli altri usi dell'impronta.
   - Base salvata dopo il caricamento (`gas.py:2392`): memoria e file coincidono, o un vecchio file con risultati veri viene oscurato in tutti e due i casi. Coerente.
   - Confronti `nostri_da_base` e `suoi_da_base` (`gas.py:2270`): memoria contro file. È proprio il caso che si voleva correggere.
   - Controllo `gia` (`gas.py:2280`) e nuova base dopo l'unione (`gas.py:2286`, `gas.py:2290`): file contro file. Nessuna differenza.
   - La compressione non usa l'impronta.
   - Effetto collaterale: due storie che differiscono solo nel testo di una `cerca_web` risultano uguali. Va bene: gli id delle chiamate e gli argomenti restano diversi, e nel ramo «storia altrui + nostri messaggi nuovi» al massimo la memoria prende la riga fissa al posto dei risultati, che è la scelta più prudente.
   - Esito: ok.

2. `tests/test_unit_kernel.py:17444` — test TWEBq: due kernel sulla stessa cartella; A è a metà turno con una `cerca_web` salvata, B scrive un turno intero, A chiude.
   - Rischio controllato: che il test non fallisca senza la correzione.
   - Su una copia ho rimesso l'impronta grezza: 1462 PASS, 1 FAIL, e il FAIL è proprio TWEBq. Con la correzione nel file finiscono «turno di B» e «risposta A», non c'è nessuna copia «conflitto» e i risultati sono la riga fissa.
   - Esito: ok.

3. `gas.py:6490` — `_web_da_firmare` confronta gli identificativi dei clienti anche sulla query normalizzata, cioè quella che parte davvero verso il motore.
   - Rischio controllato: un nome spezzato da un trattino morbido o da un carattere invisibile che passa senza firma.
   - Senza la seconda condizione TWEBr (`tests/test_unit_kernel.py:17457`) fallisce: il test uccide il mutante.
   - Se la normalizzazione solleva un'eccezione, scatta il `except` → firma. Resta fail-closed.
   - Esito: ok.

4. `tests/test_unit_web_cerca.py:227` — test della scadenza complessiva dentro `_richiesta_https` (`modules/web/cerca.py:145`, `modules/web/cerca.py:150`).
   - Rischio controllato: che il test passi anche senza la guardia.
   - Senza la guardia il test fallisce dopo 30 secondi: mutante ucciso.
   - Con la guardia la lettura si chiude e il controllo dopo `read` trasforma la chiusura in `socket.timeout`.
   - Esito: ok, con la riserva 2 sotto.

5. `modules/web/cerca.py:23`, `gas.py:1273` e `reports/proposta_ricerca_web.md` — testi corretti: i risultati restano nella memoria del processo fino al riavvio o alla compressione.
   - Esito: ok.

**Riserve del giro precedente (#1075-WEB)**
- F-1 (MEDIA): chiusa.
- F-2 (BASSA): chiusa.
- F-3 (BASSA): chiusa.
- F-4 (COSMETICA): chiusa.

**Riserve nuove (da tracciare in `reports/stato_progetto.md`)**
- **R-1076WEB-1 COSMETICA**: righe oltre 100 caratteri in `modules/web/cerca.py:23` (137) e `modules/web/cerca.py:79` (111).
- **R-1076WEB-2 COSMETICA**: in `tests/test_unit_web_cerca.py:227` le coppie di socket si chiudono solo se il test passa. Manca un `try/finally`, quindi se il test fallisce restano aperte.
- Resta aperta **R-1073WEB-5 BASSA**: canale di scelta tra i risultati e nessun tetto giornaliero di ricerche.

**Wall of Shame**: nessun taglio diretto della cronologia, nessuna simulazione dell'output degli strumenti. TWEBq usa `_add_to_history` e salvataggi veri. Il tetto di 10 iterazioni, il tetto degli output e `_get_window` non sono toccati.

**Test eseguiti da me**
- `tests/test_unit_kernel.py`: 1463 PASS, 0 FAIL.
- `tests/test_unit_web_cerca.py`: 43 passed.
- Mutanti F-1, F-2 e F-3: tutti uccisi.

**Rischio escluso**: non ho verificato `_richiesta_https` contro Brave vero né la risoluzione DNS lenta. Da questo container la rete è limitata e non c'è una chiave; il limite DNS è comunque dichiarato nella docstring. Non ho rifatto le suite dei gate e di `avvisa_operatore`: ho preso per buono il dato dell'agente (942 passed), perché quei file non sono nel diff di questo giro.

Ho aggiunto la riga contatore #1076-WEB in `/home/user/Gas/.claude/agents/memoria_revisore.md`, committata come 2e9b816a. Nessuna lezione nuova.

### Commit d4461ecc (merge di origin/main 2291c4be) — review di merge #1077-WEB (incollato integrale)

## VERDETTO: APPROVATO CON RISERVE

Review del merge di origin/main 2291c4be in `claude/ricerca-web` (PR #547), sopra 947e24ef, diff in stage e commit di merge non ancora fatto. Ho letto CLAUDE.md, lo stato del progetto e la mia memoria. Non ci sono marcatori di conflitto (`<<<<<<<`, `>>>>>>>`) né file ancora da risolvere.

**Cosa ho controllato nel diff**

1. `gas.py:2283` — `_hash_messaggi` calcola l'impronta sulla forma da disco (`_per_disco`, che oscura i risultati di `cerca_web` nel file della storia). Rischio: la chiave nuova di main `detto_a_voce` cambia l'hash in memoria rispetto al file. Esito **ok**: `_per_disco` copia tutte le altre chiavi e cambia solo il testo dei risultati di `cerca_web`, quindi la chiave nuova finisce sia nell'hash sia nel file. Non c'è un'altra scrittura della storia su disco oltre `_salva_storia_su_file`: `registra_seguito` di main passa da `_save_history`.
2. `gas.py:1587` e `gas.py:6413` — da main arrivano la chiave `detto_a_voce` e il blocco che a voce fa partire `in_sottofondo` solo dopo il sì dell'operatore al «Vado?». Rischio: un messaggio di `cerca_web` (ruolo tool) nella storia rompe `chiede_il_via`. Esito **ok**: `chiede_il_via` salta i messaggi tool. Se una lettura web nello stesso turno «sporca» la conversazione (finestra contaminata), `in_sottofondo` (classe UNCERTAIN) va alla firma: il verso è quello sicuro.
3. `gas.py:6947` (segue `gas.py:6962`) — all'avvio di `run_turn`: per la #547 la lista degli indirizzi trovati nel turno (`_url_ricerca_turno`) e i dati dei clienti da riconoscere (`_ident_web`); per main il permesso del sì a voce (`_via_voce`). Rischio: l'unione automatica ha messo le righe nell'ordine sbagliato o le ha duplicate. Esito **ok**: ogni variabile si azzera una volta sola, prima del ciclo. `_via_annullato` viene rimesso a False solo nella risposta finale (`gas.py:7516`), che la #547 non tocca.
4. `gas.py:7416` — controllo `_web_da_firmare` nel cancello (manda alla firma una ricerca o un indirizzo con dati dei clienti). Rischio: il codice di main attorno al cancello ha spostato la condizione. Esito **ok**: la condizione è identica a 947e24ef e la svuotatura degli indirizzi dopo una lettura non web è intatta.
5. `modules/web/proxy.py:168` — main aggiunge a `ProxyFiltrante` la modalità «solo elenco» della gabbia. Rischio: si rompe `leggi_pagina` o il browser senza schermo, che usano lo stesso modulo di lettura. Esito **ok**: gli argomenti nuovi hanno tutti un valore predefinito e il modulo di lettura `modules/web/leggi.py` non cambia col merge.
6. `brains/claude_cli.py:883` (contesto, arriva da main) — il processo del cervello forte avviato in anticipo («processo pronto») si riusa solo se la descrizione degli strumenti è identica. Rischio: un processo avviato senza `cerca_web` viene riusato. Esito **ok**.
7. `tests/test_unit_kernel.py:13443` e `tests/test_unit_kernel.py:17433` — i blocchi di test T105V1 (da main) e TWEB (dalla #547) hanno etichette diverse: la numerazione non si scontra. `.github/workflows/ci.yml:159` esegue già `test_unit_web_*.py`, quindi la CI copre anche `test_unit_web_cerca.py`. Esito **ok**.
8. Test rieseguiti da me sull'indice del merge: `tests/test_unit_kernel.py` 1471 PASS, 0 FAIL. Le suite web, cancello, `avvisa_operatore`, gabbia, cervello forte (`claude_cli`) e sottofondo: 2171 passed, 3 skipped. Le tue cifre tornano; la mia corsa è più ampia.
9. Memoria del revisore: le righe da #1071-WEB a #1076-WEB ci sono una volta sola, come #1109-CRM e #1127-G, e nessuna riga di main è stata tolta. Esito **ok**.

**Riserve**

- **R-1077WEB-1 BASSA** — `reports/stato_progetto.md:135`: la sezione «PR aperte» non corrisponde all'API (controllata ora). La #565 risulta mergiata il 28-12 alle 22:19 UTC ma è ancora elencata come aperta. Mancano la #567 (in bozza, `mac-gabbia-fetta6`) e la #568 (`nifty-galileo-3k7kbm`). Il testo arriva da main, ma il merge lo eredita: correggilo quando riscrivi lo stato a fine task.
- **R-1077WEB-2 COSMETICA** — `reports/stato_progetto.md:138`: la riga «Altre PR aperte di altre chat» ripete la #547, che adesso ha la sua riga due righe sopra. Va tolta da lì.

**Non verificato**

- Comportamento sul Mac: la sonda della gabbia nel doctor e la voce vera col «Vado?» insieme alla ricerca web. Non si può riprodurre qui, perché i test usano `sandbox-exec`, la CLI e il motore di ricerca finti.
- La vera API di Brave: manca la chiave.
- Non ho riletto le parti del CRM arrivate da main (modules/crm/, +1500 righe), perché non toccano il codice della ricerca web. Le hanno già revisionate le review #1103-1109-CRM.

**Memoria**

Ho aggiunto la riga `#1077-WEB` in fondo a /home/user/Gas/.claude/agents/memoria_revisore.md. Lo script `scripts/commit_memoria_revisore.sh` non può fare il suo commit durante un merge, quindi il file è modificato ma non in stage. Prima del commit di merge esegui:
```
git add .claude/agents/memoria_revisore.md
```

## §5 DELTA TEST DEL MOTORE

- `tests/test_unit_kernel.py`: base e57012d0 1445 PASS (misurata dalla verifica esterna; il «1442» del primo handoff era una stima sbagliata, V-5 ve / V-2 bot); dopo le fette 1-2 1456 PASS; dopo le correzioni 1463 PASS; dopo il merge di main:

```
=== RIEPILOGO: 1471 PASS, 0 FAIL ===
```

- `tests/test_unit_web_cerca.py`: 43 passed. Dopo il merge: gate + web_cerca + web_leggi + avvisa_operatore 1444 passed, 1 skipped.
- Fuori scope: `tests/test_unit_web_browser.py::test_testo_scritto_dal_javascript` fallisce solo in questo container (bwrap non funziona qui); la PR non tocca il browser.

## §6 STATO CI

Run sul push precedente (27243da1, verificate dalla verifica esterna e dal bot): unit-suite success, handoff-check success, verifica-bot success (APPROVATO CON RISERVE).

Mappatura commit→run:
- 95d717ca, 41dec3d2, 1fc2b5d0, 3b99e225, 1bd87cfb, 734df8c1: contenuto nell'albero di 27243da1 (run del 22-12 su 27243da1; 3b99e225 ebbe una run CI sua).
- 27243da1: CI e verifica-bot success.
- 0b9a9ef7, 2e9b816a, 947e24ef, d4461ecc: run non ancora disponibile alla scrittura dell'handoff.

## §7 RISERVE APERTE

- R-1071WEB-4 BASSA — DNS, connessione e handshake senza tetto complessivo.
- R-1072WEB-1 BASSA — separatori larghi: falsi positivi nel verso sicuro.
- R-1072WEB-2 COSMETICA — controlli ridondanti nella decompressione.
- R-1073WEB-5 BASSA — canale di scelta del risultato; nessun tetto giornaliero alle ricerche; nomi mai salvati non riconosciuti.
- R-1076WEB-1 COSMETICA — due righe oltre 100 caratteri in `modules/web/cerca.py`.
- R-1076WEB-2 COSMETICA — socket del test della scadenza chiusi solo se passa.
- R-1077WEB-1 BASSA e R-1077WEB-2 COSMETICA — «PR aperte» dello stato: corrette nel commit di merge.
- Tutte in `reports/stato_progetto.md` (riga «#547 ricerca sul web»).

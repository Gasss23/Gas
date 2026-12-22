# HANDOFF — Dossier di fine sessione

**Sessione:** 2026-12-22 — ricerca sul web per Gas: proposta e fette 1-2 (sotto-chat di M1, ramo `claude/ricerca-web`)

---

## §0 DECISIONI UMANE RICHIESTE

1. Merge della PR #547 (https://github.com/Gasss23/Gas/pull/547), numero e URL dall'API di GitHub (`gh api repos/Gasss23/Gas/pulls`; `gh pr` non è disponibile in questo ambiente). Fetta di sicurezza: prima del merge il secondo passaggio indipendente di M1, poi la regola di merge di CLAUDE.md §10.
2. Motore di ricerca (operatore): Brave Search API (proposto) o Tavily; prezzo e termini da controllare sulle pagine ufficiali (link in `reports/proposta_ricerca_web.md`), non raggiungibili dal container.
3. Chiave `GAS_BRAVE_API_KEY` nel `.env` di Gas sul Mac: segreto, la crea e la mette l'operatore (o M1 col suo sì).

---

## §1 SCOPE & ESITO FETTE

- **Proposta — `reports/proposta_ricerca_web.md`**: `FATTA`. Strada (b), strumenti di Gas dentro cancello e diario; (a) scartata perché il kernel non vedrebbe la lettura del web.
- **Fetta 1 — `modules/web/cerca.py`** (1fc2b5d): `FATTA`. 38 test zero rete.
- **Fetta 2 — aggancio in `gas.py` e nel cancello** (734df8c): `FATTA`. Round-trip §7 nel blocco TWEB.
- **Fetta 3 — chiave sul Mac**: `DEFERITA` — aspetta le decisioni 2 e 3.

---

## §2 GIT DIFF --STAT (sessione)

```
 .claude/agents/memoria_revisore.md |   7 +++++++
 gas.py                             |  89 +++++++++++++++++++++++++++++++++++---
 modules/gate/gate.py               |  14 ++++++
 modules/web/cerca.py               | 269 ++++++++++++++++++++++++++++++++++++++++
 reports/diff_sessione.md           |  26 +++++++------
 reports/handoff.md                 | n/d
 reports/proposta_ricerca_web.md    |  55 ++++++++++++++
 reports/stato_progetto.md          |   5 ++
 reports/ultimo_report.md           |  69 ++++-----------
 tests/test_unit_kernel.py          | 151 ++++++++++++++++++++++++
 tests/test_unit_web_cerca.py       | 196 ++++++++++++++++++++++++++++
```

NB: regola «n/d» (operatore, 2026-10-24): il conteggio di `reports/handoff.md` non è misurabile al momento della scrittura; tolta la riga di totale. Grafici a barre accorciati, conteggi reali.

## §3 GIT LOG --ONELINE (sessione)

```
734df8c feat(gas): cerca_web e leggi_pagina come strumenti di Gas, cancello e diario (fetta 2 ricerca web)
1bd87cf chore(revisore): memoria review #1074 — APPROVATO CON RISERVE
3b99e22 chore(revisore): memoria review #1073 — APPROVATO CON RISERVE
1fc2b5d feat(web): cerca_web su Brave Search API, query senza dati personali, esito NON FIDATO + proposta ricerca web (fetta 1)
41dec3d chore(revisore): memoria review #1072 — APPROVATO CON RISERVE
95d717c chore(revisore): memoria review #1071 — APPROVATO CON RISERVE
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

## §5 DELTA TEST DEL MOTORE

- `tests/test_unit_kernel.py`: prima 1442 PASS (stima: 1456 meno gli 11 controlli TWEB nuovi, base non rilanciata a parte), dopo:

```
=== RIEPILOGO: 1456 PASS, 0 FAIL ===
```

- `tests/test_unit_web_cerca.py` (nuovo): 38 passed. `tests/test_unit_gate.py` + `tests/test_unit_avvisa_operatore.py` + `tests/test_unit_web_cerca.py`: 937 passed.
- `python -m pytest tests/ -x` prima della fetta 2: 5418 passed, 1 failed — `tests/test_unit_web_browser.py::test_testo_scritto_dal_javascript`, fuori scope: in questo container bwrap non funziona («bwrap non funziona, il browser resta spento»); la PR non tocca il browser.

## §6 STATO CI

Run sul ramo al momento della scrittura (`gh api repos/Gasss23/Gas/actions/runs?branch=claude/ricerca-web`):

```
51056884219 verifica-bot 3b99e225 completed skipped
51056843382 CI 3b99e225 in_progress null
```

Mappatura commit→run:
- 95d717c, 41dec3d, 1fc2b5d: nessuna run su questi SHA (il primo push, a 1fc2b5d, è avvenuto prima dell'apertura della PR); il loro contenuto è nell'albero di 3b99e225.
- 3b99e225: run CI 51056843382 in corso alla scrittura; verifica-bot skipped (etichetta `verifica` non ancora messa).
- 1bd87cf, 734df8c: run non ancora disponibile alla scrittura dell'handoff.

## §7 RISERVE APERTE

- R-1071WEB-4 BASSA — tempo massimo per operazione, non per l'intera chiamata.
- R-1072WEB-1 BASSA — virgole come separatori: falsi positivi nel verso sicuro.
- R-1072WEB-2 COSMETICA — controlli ridondanti nella decompressione.
- R-1073WEB-5 BASSA — canale di scelta del risultato; nessun tetto giornaliero alle ricerche; nomi di clienti non riconosciuti dal filtro.
- Tutte in `reports/stato_progetto.md` (riga «#547 ricerca sul web»).

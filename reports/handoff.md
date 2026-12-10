# HANDOFF — Dossier di fine sessione

**Sessione:** 2026-12-06 — R2 salvavita del cervello forte (sotto-chat di M1, ramo `claude/r2-budget-settimanale`, PR #442; ripartito da main `078a32af`; main `c81f30f2` mergiato il 6 dicembre e `94f01b80` il 10 dicembre).

---

## §0 DECISIONI UMANE RICHIESTE

1. Merge della PR #442 (https://github.com/Gasss23/Gas/pull/442): verdetti con riserve, il sì all'operatore lo chiede M1.
2. **Dopo il merge, sul Mac: riavviare bot Telegram, server voce e CRM.** Finché girano col codice di prima si fermano a 4,60 $ invece di 5,75 $ e non mandano l'avviso su Telegram.
3. Facoltativo: ritarare la stima del limite settimanale (23,00 $) come spiega `reports/r2_salvavita_forte.md` e mettere `GAS_CLAUDE_CLI_TETTO_USD` nel `.env`.

Decisione dell'operatore del 6 dicembre (via M1), che sostituisce quella di poche ore prima (23 $ a settimana e 20% al giorno): niente budget settimanale né quota; solo un salvavita, in un giorno al massimo il 25% del limite settimanale stimato; al superamento stop, avviso su Telegram e ripresa il giorno dopo; un solo numero via env.

---

## §1 SCOPE & ESITO FETTE

- **Fetta 1 — Riverifica delle regole dell'abbonamento**: `FATTA`
  Pagine ufficiali rilette il 6 dicembre: nessun cambiamento per la via B (`reports/r2_regole_abbonamento.md`).
- **Fetta 2 — Dubbio aperto: come legge Gas il limite residuo**: `FATTA`
  Le letture ufficiali danno l'uso di tutto l'account e non vanno col token del server: Gas conta da solo il proprio consumo.
- **Fetta 3 — Budget settimanale con quota del 20%**: `FATTA e poi TOLTA — decisione nuova dell'operatore`
  Costruita in e96f7134 e 60aec670 (review #921-R2, #922-R2), sostituita dal salvavita in 139e6679.
- **Fetta 4 — Salvavita al 25% della stima settimanale**: `FATTA`
  139e6679, 6d86cc8a, 6e705ae2 (review #924, #925, #926-R2). `GAS_CLAUDE_CLI_TETTO_USD`, default 5,75 $; stop, avviso Telegram una volta al giorno, «Riprende domani».
- **Fetta 5 — V-1 bot e verifica esterna #442 (tetto alzato nel .env ignorato)**: `FATTA` — il numero del `.env` vale sempre.
- **Fetta 6 — V-2 (test dipendenti dall'ora)**: `FATTA` — data bloccata nei test T120 e nel test CRM.
- **Fetta 7 — Merge di main c81f30f2 (#437, #441, #435)**: `FATTA` — 4d4c4da3, regola 3 di `reports/lavoro_parallelo.md` (review #927-R2).
- **Fetta 7bis — Merge di main 94f01b80 (#443)**: `FATTA` — 5a018c59, regola 3. Da main solo report, documenti del CRM e memoria del revisore: nessun file del perimetro, quindi nessuna review (CLAUDE.md §3, gate di review). Decisioni e riserve dei report della #443 già presenti in `reports/stato_progetto.md`.
- **Fetta 8 — Coda che rilancia i lavori al tetto**: `SALTATA — non richiesta dall'operatore`
- **Fetta 9 — Riflessione R9 al tetto**: `DEFERITA — voce a parte della roadmap (R9)`

---

## §2 GIT DIFF --STAT (sessione)

```
 .claude/agents/memoria_revisore.md |  14 ++++++++++++
 gas.py                             | 162 ++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++---------------------------
 reports/diff_sessione.md           |  23 +++++++++----------
 reports/handoff.md                 | n/d
 reports/r2_regole_abbonamento.md   |  40 +++++++++++++++++++++++++++++---
 reports/r2_salvavita_forte.md      |  36 +++++++++++++++++++++++++++++
 reports/roadmap.md                 |  12 +++++-----
 reports/stato_progetto.md          |   7 +++++--
 reports/ultimo_report.md           |  36 +++++++++++++++++++-----------
 tests/test_unit_crm.py             |  33 +++++++++++++++++++++++++++
 tests/test_unit_kernel.py          | 246 +++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++--
```

NB: regola «n/d» — il conteggio di `reports/handoff.md` non è misurabile mentre lo si scrive e la riga di totale è tolta; gli altri conteggi sono presi con i report già in stage. Il diff è contro main `7c5b2700`, mergiato nel ramo il 10 dicembre: non contiene i file arrivati da main.

## §3 GIT LOG --ONELINE (sessione)

```
cb3b81f3 Merge di origin/main (7c5b2700, #439 riallineamento) nel ramo della #442: conflitti solo nei report (regola 3: report di questo ramo tenuti, stato snello di main con la voce della #442 e le note della #435, roadmap unita)
57f62eba docs(fine-task): R2 salvavita — report e handoff dopo il merge di main 94f01b80
5a018c59 Merge di origin/main 94f01b80 (#443) in claude/r2-budget-settimanale
e0dd6881 docs(fine-task): R2 salvavita del forte — report, stato, handoff con i verdetti #921–#927-R2
74a0c278 chore(revisore): memoria review #927 — APPROVATO CON RISERVE
69194297 chore(revisore): memoria review #927 — APPROVATO CON RISERVE
4d4c4da3 Merge di origin/main c81f30f2 (#437, #441, #435) in claude/r2-budget-settimanale
6e705ae2 fix(r2): invio Telegram fuori dal lucchetto provato, doctor col tetto a zero
262b19a4 chore(revisore): memoria review #926 — APPROVATO CON RISERVE
6d86cc8a fix(r2): riserve della review #924-R2 sul salvavita
93c70616 chore(revisore): memoria review #925 — APPROVATO CON RISERVE
139e6679 feat(r2): salvavita del cervello forte al posto del budget settimanale
644cc6b0 chore(revisore): memoria review #924 — APPROVATO CON RISERVE
4a02cf99 docs(fine-task): R2 budget settimanale — report, stato, handoff con i verdetti #921-R2 e #922-R2
60aec670 fix(r2): riserve della review #921-R2 sul budget settimanale
cff92725 chore(revisore): memoria review #922 — APPROVATO CON RISERVE
e96f7134 feat(r2): budget settimanale del cervello forte — tetto della settimana e 20% al giorno
1b72598e chore(revisore): memoria review #921 — APPROVATO CON RISERVE
```

NB: il commit di fine-task che contiene questo file non compare in questo log, per costruzione. Il suo hash è nel `git log` del branch dopo il push.

## §4 VERDETTO DEL REVISORE (per commit motore)

Sei review sul diff staged prima del commit: #921-R2 (e96f7134) e #922-R2 (60aec670) sul budget settimanale poi tolto; #924-R2 (139e6679), #925-R2 (6d86cc8a), #926-R2 (6e705ae2) sul salvavita; #927-R2 sul merge di main (4d4c4da3). Il numero #923-R2 non esiste: il revisore l'ha saltato perché su main c'era già #923-CRM. Il secondo merge di main (5a018c59, 94f01b80) non tocca file del perimetro: nessuna review richiesta.

**#921-R2 e #922-R2 sono RIEMESSI per il gate B** (regola del fine-task «Gate B rosso su un verdetto»): citavano `reports/r2_budget_settimanale.md`, poi rinominato in `reports/r2_salvavita_forte.md` e riscritto. Il revisore ha cambiato solo quelle 4 citazioni nella forma `<commit>:<path>` riga N; esito e testo identici. Gli originali integrali sono nel §4 di `reports/handoff.md` al commit 4a02cf99 di questo ramo. Le righe di `gas.py` citate da #921/#922 si riferiscono al codice di quei commit, poi riscritto dal salvavita.

### Review #921-R2 (commit e96f7134), riemesso

## VERDETTO: APPROVATO CON RISERVE

Riemissione del verdetto #921-R2 per il gate B: cambiate solo le citazioni del file rinominato.

Review #921-R2. Ho revisionato il diff staged su `claude/r2-budget-settimanale`, sopra 078a32af: 8 file, +524/−79, sha256 del diff `b6d76a7b…`. Lo sha è identico prima e dopo il commit della memoria.

**Esito sui punti che chiedevi**
- **Finestra mobile**: è corretta. Il conto e la data di ripresa usano la stessa finestra. La ripresa trova sempre una data entro 7 giorni se il tetto è sopra zero.
- **Compatibilità con il codice vecchio**: in lettura regge, in scrittura no (riserva 1).
- **Lavori importanti ai gratuiti al tetto**: nessun percorso li manda lì.
- **Tipi e §9 (mai eccezioni)**: tutto a posto tranne un punto latente, la classe `TettoForte` (riserva 3).

**Elementi del diff esaminati**
1. `gas.py:1484` — tiene nel conto solo i giorni con `(oggi - giorno).days < 7`. Rischio: finestra sfasata di un giorno rispetto alla ripresa. La finestra combacia con `0 <= (g-d).days < 7` di `gas.py:1579`. Il mutante `<=` muore su T120c. — ok
2. `gas.py:1579` — la ripresa prova i giorni da oggi a +7 contro entrambi i tetti. Rischio: data sbagliata o ciclo che non trova niente. Sonde:
   - quota 100% e 30 $ spesi oggi → ripresa a +7;
   - 4,60 oggi e 23 ieri → «il 12/12»;
   - tetto a 0 → nessuna data.

   Il mutante che toglie il tetto del giorno muore su T120e3. — ok
3. `gas.py:1677` — scrive `giorni` più `giorno`/`usd` di oggi. Rischio: compatibilità all'indietro. Il codice di HEAD legge il file nuovo correttamente (sonda: 1.25). Se però il codice vecchio SCRIVE, riscrive il formato vecchio e la settimana si perde (riserva 1). Il mutante «giorni non scritto» muore su T120b. — riserva
4. `gas.py:5984` più il contesto in `gas.py:6209` — al tetto il turno si ferma dichiarato. Il controllo del tetto c'è solo sul rung `claude-cli` e l'instradamento non è cambiato. Rischio: un lavoro importante che finisce ai gratuiti. Esiti:
   - T120h: `/forte` al tetto della settimana non chiama nessun modello;
   - sonda col conto a 23 e `GAS_SOLO_OPUS=0`: il lavoro semplice va a flash-lite, il forte non viene chiamato;
   - riflessione (`gas.py:5019`), `in_sottofondo` (`gas.py:5621`), piano (`gas.py:5561`, il mutante muore su T120j) e CRM (`modules/crm/scrittore.py:222`, test in `tests/test_unit_crm.py:2356`) si fermano tutti.

   — ok
5. `modules/notte/notte.py:955` (contesto, non toccato) — riconosce gli errori esterni dal prefisso «Cervello forte fermo», che resta uguale. Un fermo settimanale dura al massimo 7 giorni, sotto la soglia di pausa di 14 errori esterni di fila. — ok
6. `gas.py:1537` — `TettoForte` è una sottoclasse di tuple con `periodo`. Spacchettamento, `==` con una tupla e json funzionano. Copia e serializzazione no (riserva 3). — riserva

**Riserve, tutte BASSE**
1. **R-921R2-1**: il codice vecchio che scrive sul conto cancella la storia della settimana. Sonda: 11,75 $ diventano 1,75 $. Il caso reale è dopo il merge: bot Telegram, voce, CRM (`com.gas.crm`) e sottofondo restano in memoria col `gas.py` vecchio finché non si riavviano. Lo stesso vale per un rollback. Il tetto del giorno resta intatto, quello della settimana conta meno del vero.
   - La frase «il codice vecchio lo legge ancora» di `e96f7134:reports/r2_budget_settimanale.md` riga 9 è vera solo in lettura.
   - Da fare: dichiararlo nei Limiti del documento e mettere nel §0 dell'handoff «dopo il merge riavvia bot, voce e CRM».
2. **R-921R2-2**: T120g (`tests/test_unit_kernel.py:14329`) usa `kernel_tmp()` senza conto, quindi non mette il kernel al tetto. Ho provato un mutante che al tetto ferma anche i lavori semplici: sopravvive.
   - Il codice staged è giusto (sonda), ma la voce ✅ della roadmap «al tetto i lavori semplici passano ai gratuiti» non è fissata da nessun test.
   - Da fare: scrivere `_conto120(k, {_g120(1): 23.0})` nel kernel di T120g.
3. **R-921R2-3**: `TettoForte` non si copia né si serializza. `copy.copy`, `deepcopy` e `pickle` danno tutti `TypeError` (`__new__() missing … 'tetto'`).
   - Oggi nessun chiamante lo copia (controllati run_turn, riflessione, in_sottofondo, CRM): è una trappola latente per §9.
   - Da fare: `def __getnewargs__(self): return (self[0], self[1], self.periodo)`.
4. **R-921R2-4**: il documento non rende esplicita una conseguenza della scelta 20% × 7 = 140%.
   - Con i default, 5 giorni al tetto del giorno esauriscono la settimana; poi il forte resta fermo circa 2 giorni.
   - Con `GAS_SOLO_OPUS` acceso (default) in quei giorni Gas non risponde a niente.
   - Va scritto nelle «Decisioni per l'operatore» di `reports/r2_budget_settimanale.md`.

**Note COSMETICHE**: `gas.py:6603` (il doctor dice «fermo fino a domani» mentre la riga della settimana dice «riprende il 12/12», sonda); `gas.py:1630` («fino ad allora» senza nessuna data quando il conto è illeggibile); `gas.py:1471` (quando c'è `giorni`, `giorno`/`usd` non vengono validati: un file corretto a mano dà 9,0 col codice vecchio e 1,0 col nuovo); la frase «della settimana» della riflessione (`gas.py:5019`) non ha test; il test CRM è finito sotto il commento della sezione «Decisione 18» (`tests/test_unit_crm.py:2353`).

**Esecuzioni**
- Suite del kernel: 1239 PASS, 0 FAIL (riprodotto).
- pytest crm, sottofondo, notte, voice_server, claude_cli: 1016 passed.
- 4 mutanti sulla suite vera in copie dell'indice, tutti uccisi. T79a fallisce solo nelle copie, per il `git init` vuoto: non dipende dal diff.

**Non verificato**
- Il comportamento sul Mac (processi lunghi di launchd, riavvii): qui non si riproduce. Per questo R-921R2-1 è dedotta dalla sonda del codice vecchio, non osservata sul Mac.
- `claude -p` vero e il costo reale riportato dalla CLI.
- Cambi di fuso o d'ora con giorni «futuri» nel conto: il fail-closed è quello di prima, non l'ho risondato.
- Le citazioni delle pagine Anthropic in `reports/r2_regole_abbonamento.md`: non le ho rilette online.

**Memoria del revisore**: riga contatore `#921-R2` e due lezioni nuove (scrittura del codice vecchio su un formato nuovo; sottoclassi di tuple con `__new__` a più argomenti). Sono committate con `scripts/commit_memoria_revisore.sh` nel commit `1b72598` su `claude/r2-budget-settimanale`, quindi HEAD si è spostato di un commit. Il resto dello staged è intatto (stesso sha256).

File:
- /home/user/Gas/.claude/agents/memoria_revisore.md
- /home/user/Gas/gas.py
- /home/user/Gas/tests/test_unit_kernel.py
- /home/user/Gas/reports/r2_budget_settimanale.md
- le sonde in /tmp/claude-0/s/018909214455/scratchpad/sonde/

### Review #922-R2 (commit 60aec670), riemesso

## VERDETTO: APPROVATO CON RISERVE

Riemissione del verdetto #922-R2 per il gate B: cambiate solo le citazioni del file rinominato.

Review #922-R2. Ho guardato il diff staged su `claude/r2-budget-settimanale`, sopra e96f713: 5 file, +98/−19. L'impronta sha256 del diff è 9928625d e non è cambiata durante la review. Il diff chiude le quattro riserve BASSE della #921-R2 e quasi tutte le cosmetiche. Il fail-closed non si riapre. Resta una riserva BASSA di processo.

**Elementi del diff esaminati**

- `gas.py:1478` — se c'è `giorni`, la copia `giorno`/`usd` entra nell'elenco `voci` e si valida. Rischio: che il fail-closed si riapra o che quel giorno si conti due volte. Ho provato a mano 10 file limite:
  - diventano illeggibili (None, forte fermo): file con solo `giorno`, solo `usd`, `usd` null o booleano, `giorno` null, giorno nel futuro;
  - una copia più bassa del valore in `giorni`, o più vecchia di 7 giorni, non cambia niente;
  - con `giorni` vuoto e una copia valida, vale la copia.

  La copia può solo alzare il conto o renderlo illeggibile, mai abbassarlo. **ok**
- `gas.py:1492` — per la copia (ultimo elemento di `voci`) si prende il più alto invece della somma. Rischio: doppio conteggio, o un valore più basso che vince. Mutanti uccisi: «max diventa somma» (8 test falliti), «max diventa min», «copia non letta», «copia riconosciuta come primo elemento». Una scrittura dopo una copia più alta lascia il file coerente (`giorno`/`usd` 9.5 = `giorni` di oggi 9.5). **ok**, con una nota cosmetica sotto.
- `gas.py:1559` — `TettoForte.__getnewargs__` restituisce (usato, tetto, periodo). Rischio: copia e salvataggio (copy, deepcopy, pickle) che perdono `periodo` o danno errore. T120l passa; togliendo il metodo esce il TypeError. **ok**, R-921R2-3 chiusa.
- `gas.py:6620` — la riga «conto di oggi» del doctor dice la ripresa vera e non solleva eccezioni (`quando_riprende_claude_cli` intercetta tutto). Con un tetto a zero non scrive più «fino a domani». Il mutante che rimette «fino a domani» è ucciso da T120k2. **ok**
- `tests/test_unit_kernel.py:14330` — T120g ora mette il kernel al tetto e controlla che lo sia davvero. Il mutante «il controllo del tetto vale per tutti i modelli» ora muore. **ok**, R-921R2-2 chiusa.
- `tests/test_unit_kernel.py:14451` — T120n copre tre casi: vale il più alto, copia rovinata dà illeggibile, copia di ieri contata una volta sola. **ok**
- `tests/test_unit_crm.py:2352` — il test del CRM è solo spostato sopra l'intestazione della sezione «Gas usa il CRM» (`tests/test_unit_crm.py:2374`), accanto a `test_scrittore_opus`. **ok**
- `60aec670:reports/r2_budget_settimanale.md` righe 26 e 27 — R-921R2-1 e R-921R2-4 sono dichiarate nei limiti. Ho rifatto il conto: 5 × 4,60 = 23,00, poi circa 2 giorni di fermo. **ok**, ma vedi R-922R2-1.

**Esecuzioni rifatte da me**
- Suite del kernel: **1243 passati, 0 falliti** (con `HF_HUB_OFFLINE=1`).
- Pytest crm, sottofondo, claude_cli, notte: **767 passati**.
- Mutanti: **8 su 9 uccisi**. Sopravvive solo il cambio `or` → `and` sul controllo delle due chiavi della copia (gas.py:1478).
- Nessun problema di spazi (`--check` pulito), nessun carattere invisibile, compilazione ok.
- Wall of Shame: nessun taglio della storia (l'indice usato lavora su `voci`, non sulla storia), nessuna simulazione di tool, limite di 10 giri intatto, regola §9 rispettata.

**Finding**

1. **R-922R2-1 (BASSA, processo)**: R-921R2-1 è chiusa solo a metà. Il riavvio di bot, voce e CRM dopo il merge è scritto solo nel documento di disegno, che l'operatore difficilmente legge. Va messo nel §0 dell'handoff e in `reports/stato_progetto.md` al fine-task, insieme alle riserve #921-R2 segnate come chiuse. Oggi lo stato non ha nessuna voce R-921R2. Senza il riavvio, al primo uso del forte il codice vecchio cancella la storia della settimana.
2. **COSMETICA**: nessun test per un conto con `giorni` e una sola delle due chiavi della copia. Per questo il mutante `or`→`and` sopravvive. Il codice attuale fa già la cosa giusta (dà illeggibile, l'ho provato a mano).
3. **COSMETICA**: `60aec670:reports/r2_budget_settimanale.md` riga 18 dice ancora che la coda automatica è «da decidere (vedi sotto)». La decisione 3 ora la esclude.
4. **COSMETICA**: il titolo di T120m (`tests/test_unit_kernel.py:14434`) promette «dati di clienti» e «mai i gratuiti». Però il test non ha contatti salvati né chiavi dei modelli gratuiti, quindi quella parte non prova niente. La parte «della settimana» invece è provata (il mutante «di oggi» muore).
5. **COSMETICA**: la copia si riconosce dalla posizione (`gas.py:1492`, ultimo elemento di `voci`). Unirla in un passo dopo il ciclo sarebbe più leggibile. Il comportamento è corretto.

**Rischi esclusi (non verificati)**
- Non ho verificato che l'operatore abbia davvero deciso 23,00 $, 20% e niente coda. La decisione arriva tramite M1 e nella bacheca non c'è traccia. Nel codice i valori di default non cambiano, quindi il rischio è solo sulla documentazione.
- Non ho provato sul Mac un bot, una voce o un CRM con il codice vecchio che scrivono sul file nuovo: non lo posso riprodurre qui. Il comportamento è stato provato con la sonda della #921-R2.
- Non ho provato i test vicino alla mezzanotte locale: i giorni si calcolano una volta all'inizio del blocco T120.

**Memoria**: riga #922-R2 e una lezione nuova (lettore che unisce la copia di compatibilità e il campo nuovo: si prende il massimo, e il file con una chiave sola deve restare illeggibile). Committata con `scripts/commit_memoria_revisore.sh` in cff9272; il diff staged è rimasto intatto (stesso sha256).

File toccati dalla review: /home/user/Gas/.claude/agents/memoria_revisore.md

### Review #924-R2 (commit 139e6679)

## VERDETTO: APPROVATO CON RISERVE

Review #924-R2. Diff staged su `claude/r2-budget-settimanale` sopra 4a02cf99: 9 file, +397/−527, sha256 del diff fde5571a…, identico prima e dopo il commit della memoria. Rispetto alla base 078a32af, gas.py cambia solo in 5 punti; `modules/crm/scrittore.py` e `reports/crm/guida.md` tornano uguali alla base. Letture fatte: CLAUDE.md sez. 5, stato_progetto (riga R2), memoria del revisore.

**Elementi del diff esaminati**
- `gas.py:1488` — tetto di default 5,75 (23,00 × 0,25); il valore del .env vale anche se alza il tetto (limite massimo 1000). Rischio cercato: abbassamento silenzioso (V-1). Esito: ok, T120a lo prova con 10, 2 e «abc».
- `gas.py:1532` — `registra_uso_claude_cli` conserva il segno `avvisato` sotto lo stesso lucchetto. Rischio cercato: una scrittura successiva cancella il segno e l'avviso parte due volte. Esito: ok. Sonda con 8 processi × 3 registrazioni: conto 17,0 esatto (nessun aggiornamento perso) e 1 solo avviso.
- `gas.py:1541` — l'avviso viene chiamato fuori dal `with` di registra. Rischio cercato: lo stesso processo che si blocca da solo su flock aprendo il lucchetto due volte. Esito: ok.
- `gas.py:1599` / `gas.py:1602` — il segno si scrive sotto lucchetto prima dell'invio; l'invio parte a lucchetto già rilasciato; tutto è dentro try e in caso di errore torna False. Rischio cercato: Telegram che solleva un'eccezione o blocca il turno. Esito: ok. `invia_notifica` non solleva, invia in parallelo con timeout di 15 s, e il segno impone un solo tentativo al giorno (T120j). Riserva sui test (R-924R2-1).
- `gas.py:2363` — il kernel avvisa solo con conto leggibile (`t[0]` non None). Il doctor (`gas.py:6533`) legge e basta, senza effetti. Esito: ok.
- `gas.py:1611` — `messaggio_tetto_forte`: il prefisso «Cervello forte fermo» resta intatto per la notte. Il controllo GAS_SOLO_OPUS e «Riprende domani.» non compaiono nel ramo «conto illeggibile». Esito: ok.
- Instradamento al tetto: nessun blocco del diff tocca la scelta del modello. Al tetto i lavori importanti non vanno ai gratuiti (T120c e T120f), quelli semplici sì solo con GAS_SOLO_OPUS=0 (T120e). Esito: ok.
- `tests/test_unit_kernel.py:14235` — `gas.datetime` bloccato al 2026-03-10 e ripristinato nel finally (`tests/test_unit_kernel.py:14414`); T120 è l'ultimo blocco della suite. In gas.py non c'è nessun `isinstance(…, datetime)`. Esito: ok, V-2 chiusa.
- `tests/test_unit_crm.py:2366` — data bloccata con monkeypatch e `invia_notifica` finta. Esito: ok.
- Compatibilità del conto: il codice vecchio ignora `avvisato` in lettura. In scrittura lo cancella: al massimo un avviso doppio, e i processi vecchi si fermano già a 4,60. Esito: ok.

**Esecuzioni**
- Suite kernel su una copia dell'indice: 1237 PASS, 0 FAIL.
- Suite ridotta T115+T120: 43/0.
- pytest completo nel repo: 4996 passati, 2 saltati, 34 falliti, tutti in `tests/test_unit_web_browser.py`. Causa: «bwrap non funziona» in questo ambiente; il modulo non è toccato dal diff.
- Spia su pytest: l'unico test che arriva all'avviso è quello CRM nuovo, con la funzione finta. Nessun test raggiunge l'`invia_notifica` vera.
- Mutanti: 8 uccisi su 10.

**Riserve**
1. **R-924R2-1 BASSA**: nessun test fissa l'ordine «segno prima dell'invio», che è proprio la difesa contro l'avviso doppio tra processi. Ho provato il mutante «segno scritto dopo l'invio, fuori dal lucchetto»: passa tutti i T120 e il test CRM, ma con 8 processi manda 4-5 avvisi invece di 1. Correzione: in `_invia120` (`tests/test_unit_kernel.py:14242`) leggere il conto al momento dell'invio e verificare che `avvisato` sia già quello di oggi.
2. COSMETICA: nessun test prova il caso `usato == tetto` (il mutante `<` → `<=` in `gas.py:1595` sopravvive).
3. COSMETICA: con `GAS_CLAUDE_CLI_TETTO_USD=0` le frasi «Riprende domani.» (`gas.py:1626`) e «fino a domani» sono false.
4. COSMETICA: quando il CRM si ferma col tetto abbassato, l'avviso non parte (`modules/crm/scrittore.py:219` usa la funzione senza avviso). `reports/r2_salvavita_forte.md:14` invece dice «al primo stop».
5. COSMETICA: nell'avviso c'è una finestra di microsecondi a mezzanotte tra la lettura del conto e il calcolo di `oggi` (stesso schema già presente in registra nella base).
6. COSMETICA: `_td120` non è usato (`tests/test_unit_kernel.py:14226`); il titolo di T120j dice «il turno va avanti» ma il test non esegue nessun turno.

**Note di processo** (da fare al fine-task, non nel diff):
- `reports/stato_progetto.md:9`, handoff, ultimo_report e diff_sessione descrivono ancora il budget settimanale. R-921R2-1…4, R-922R2-1 e le cosmetiche #922-R2 non valgono più, perché il codice che le riguardava è stato tolto.
- Il riavvio di bot, voce e CRM dopo il merge serve ancora, con un motivo diverso: finché non riavviati, quei processi si fermano a 4,60 e non mandano l'avviso.

**Cosa NON ho verificato**
- L'invio Telegram vero: qui non c'è nessun token.
- Il comportamento sul Mac con processi vecchi ancora attivi: non riproducibile qui.
- Un blocco della risoluzione DNS oltre il timeout di urlopen: non provato.
- `test_unit_web_browser`: fallisce per l'ambiente (bwrap), non per il diff.

Memoria aggiornata con la riga #924-R2 e una lezione nuova (prima #923 libera su main, dove c'è #923-CRM), committata da sola nel commit 644cc6b0. Il resto dell'indice è intatto.

File: /home/user/Gas/.claude/agents/memoria_revisore.md, /home/user/Gas/gas.py, /home/user/Gas/tests/test_unit_kernel.py, /home/user/Gas/tests/test_unit_crm.py, /home/user/Gas/reports/r2_salvavita_forte.md

### Review #925-R2 (commit 6d86cc8a)

## VERDETTO: APPROVATO CON RISERVE

Review #925-R2. Diff staged su claude/r2-budget-settimanale sopra 139e6679: 3 file, +43/−10. L'impronta sha256 del diff comincia per 874d69de, uguale prima e dopo il commit della memoria. Lette CLAUDE.md sez. 5, stato_progetto e la memoria. Nel diff non c'è slicing della history: `_avvisi120[-1:]` taglia una lista del test, non la cronologia. Nessuna simulazione di output dei tool, nessun guardrail indebolito, 0 caratteri Cf/CR, `--check` pulito.

**Elementi esaminati**
1. `tests/test_unit_kernel.py:14244` — il finto `_invia120` legge il conto nel momento dell'invio. T120b controlla `_segno_al_invio120 == [_oggi120]` (`tests/test_unit_kernel.py:14284`).
   - Rischio: che il mutante «segno dopo l'invio» sopravviva.
   - Esito **ok**. Ho scritto il segno dopo `invia_notifica`, fuori dal `with`: T120b fallisce, mutante ucciso.
   - Il test regge anche se il conto manca al momento dell'invio: l'eccezione del finto la prende `avvisa` (§9), la lista resta vuota e il test fallisce.
   - Il `clear()` a `tests/test_unit_kernel.py:14280` impedisce che gli invii dei test successivi registrino segni. R-924R2-1 è **chiusa**.
2. `gas.py:1570` — `_quando_riparte_forte` è usata dall'avviso (`gas.py:1581`) e dal messaggio nel turno (`gas.py:1633`).
   - Rischio: un tetto negativo o NaN nel `.env`. `_env_float` lo porta a 0 (`max(0.0, nan)` = 0.0), quindi il messaggio dice «torna sopra zero», coerente col forte fermo (usato ≥ 0).
   - Esito **ok**. Mutanti `tetto >= 0.0`, «Riprende domani.» e «riparte domani» uccisi da T120m.
3. `tests/test_unit_kernel.py:14397` — T120l prova il consumo esattamente uguale al tetto.
   - Esito **ok**. Uccisi i mutanti `usato <= tetto` in `avvisa` e `usato > tetto` in `tetto_claude_cli_superato`; il secondo fa fallire anche T99h, T99i e T120i.
4. `reports/r2_salvavita_forte.md:14` — frase sul CRM.
   - Verificata su `modules/crm/scrittore.py:219`: lì c'è la funzione di modulo, che non avvisa. L'avviso parte solo da registra (`gas.py:1541`) o dal metodo del kernel (`gas.py:2370`).
   - Elenco degli stop verificato: run_turn (`gas.py:6155`), riflessione (`gas.py:4969`), in_sottofondo (`gas.py:5567`). Notte e sottofondo passano dal GasKernel (`modules/notte/notte.py:1171`). Esito **ok**.

**Esecuzioni** (su una copia dell'indice): suite kernel 1239 PASS / 0 FAIL; pytest crm 227 + sottofondo 215 = 442 passati. Coincidono con quanto dichiarato. Mutanti uccisi: 6 su 7.

**Riserve**
- **R-925R2-1 BASSA**: nessun test garantisce che l'invio Telegram resti FUORI dal lucchetto (`gas.py:1609`).
  - Ho spostato `invia_notifica` dentro il `with`: la suite passa 1239/0, il mutante sopravvive.
  - Il codice di oggi è corretto. Ma `INVIO_TIMEOUT_SECS` vale 15 s per destinatario (`modules/telegram/bot.py:349`) e il lucchetto si aspetta 5 s. Con l'invio dentro, una registrazione in parallelo andrebbe in TimeoutError e il forte resterebbe senza conto fino al riavvio.
  - Correzione: nel finto, un `flock(LOCK_EX|LOCK_NB)` su un nuovo `open` del `.lock`, registrando se riesce.
- **R-925R2-2 COSMETICA**: la cosmetica 3 è chiusa solo a metà. Con tetto 0 il doctor dice ancora «tetto raggiunto, forte fermo fino a domani» (`gas.py:6547`).
  - Provato con una sonda: «$0.00 su $0.00: …fino a domani» e «$0.40 su $0.00: …fino a domani».
  - Contraddice `reports/r2_salvavita_forte.md:14` («i messaggi non dicono domani»). Basta usare `_quando_riparte_forte(tetto)` anche lì.
- **COSMETICA**: `reports/r2_salvavita_forte.md:13` dice ancora «Riprende domani.» senza l'eccezione del tetto a zero, che sta nel punto successivo.
- **Cosmetica 5** (finestra di mezzanotte): lasciata, accettabile, è lo stesso schema della base.

**Non verificato**
- Invio Telegram vero e flock fra processi su macOS e sulla VPS: non riproducibili qui, il test usa il finto.
- La riscrittura del conto da parte di processi ancora col codice vecchio (perderebbero il segno `avvisato` fino al riavvio): è fuori da questo delta e ricade sotto R-922R2-1 (riavvio di bot, voce e CRM nel §0).
- Il mutante «riga in env invece di t[1]» in `messaggio_tetto_forte`: equivalente in produzione, perché t viene dallo stesso env subito prima.

**Memoria**
- Riga `#925-R2 — 2026-12-06 — APPROVATO CON RISERVE — …` più una lezione nuova: un effetto esterno lento da tenere fuori da un lucchetto si prova con un finto che tenta `flock LOCK_NB`.
- Committata da sola con `scripts/commit_memoria_revisore.sh` (commit 93c70616), senza toccare l'indice del diff sotto review.

File:
- /home/user/Gas/gas.py
- /home/user/Gas/tests/test_unit_kernel.py
- /home/user/Gas/reports/r2_salvavita_forte.md
- /home/user/Gas/.claude/agents/memoria_revisore.md

### Review #926-R2 (commit 6e705ae2)

## VERDETTO: APPROVATO CON RISERVE

Review #926-R2. Ho esaminato il diff staged su `claude/r2-budget-settimanale` sopra 6d86cc8a: 3 file, +21/−7, sha256 del diff 960123c9, uguale prima e dopo la review. Prima della review ho letto CLAUDE.md (sezione 5), `reports/stato_progetto.md` (la parte su R2) e la mia memoria.

**Elementi del diff esaminati**
1. `tests/test_unit_kernel.py:14249` — al momento dell'invio Telegram, il finto `_invia120` apre di nuovo il file `.lock` del conto e prova a bloccarlo senza attendere (`flock` con LOCK_EX e LOCK_NB). Rischio esaminato: un blocco dello stesso processo su un altro open potrebbe non essere visto. Su Linux e Mac `flock` lavora per file aperto: un secondo open viene negato anche nello stesso processo. Il percorso del file coincide con quello del codice (`p.with_name(p.name + ".lock")`). Esito: ok.
2. `tests/test_unit_kernel.py:14294` — T120b pretende `_lucchetto_libero120 == [True]`. Rischio esaminato: il mutante «invio dentro il with» potrebbe sopravvivere. Ho spostato l'invio di `gas.py:1609` dentro il `with`: la suite fa 1238 PASS e 1 FAIL (T120b). Una prova diretta sul mutante dà esiti `[False]`. **R-925R2-1 chiusa.** Esito: ok.
3. `gas.py:6548` — il doctor al tetto ora dice «forte fermo, riparte » + `_quando_riparte_forte(tetto)`. Rischio esaminato: eccezioni o un testo sbagliato col tetto sopra zero. La funzione non ha effetti collaterali e riceve un float già limitato da `_env_float`. Una prova a mano con conto 7,00 e tetto 5,75 dà «tetto raggiunto, forte fermo, riparte domani». Esito: ok.
4. `tests/test_unit_kernel.py:14433` — T120k prova anche il tetto "0" e controlla «su $0.00», «torna sopra zero» e l'assenza di «domani» (`tests/test_unit_kernel.py:14446`). Ho provato 3 mutanti del doctor e sono morti tutti in T120k: ritorno a «fino a domani», `_quando_riparte_forte(1.0)`, suffisso tolto. **R-925R2-2 chiusa.** Esito: ok.
5. `reports/r2_salvavita_forte.md:13` — la riga del messaggio nel turno ora riporta l'eccezione del tetto a zero, che corrisponde a `messaggio_tetto_forte`. La riga 14 ripete la stessa eccezione: ridondante ma non sbagliato. Esito: ok.

**Esecuzione**
- Suite del kernel su una copia dell'indice (HF_HUB_OFFLINE=1): 1239 PASS, 0 FAIL, come dichiarato.
- Mutanti: 4 su 4 uccisi.
- Nessuno slicing della history, nessuna simulazione dell'output dei tool. Il finto sostituisce solo Telegram, un servizio esterno, dentro il test.
- Il fallback e la regola «mai eccezioni» di `avvisa_tetto_claude_cli` sono invariati.

**Finding** (solo cosmetici, nessuno bloccante)
- **R-926R2-1 COSMETICA**: se T120b fallisce, il messaggio stampa solo `(_avvisi120, _f120b)`. Non mostra `_lucchetto_libero120` né `_segno_al_invio120`, quindi non dice quale condizione è caduta.
- **R-926R2-2 COSMETICA**: nessun test fa passare il doctor dal caso «tetto raggiunto» con un tetto sopra zero. In T120k il conto è $2.00, quindi le righe con 5,75 e 10 risultano OK e senza suffisso. Il mutante `_quando_riparte_forte(0.0)` nel doctor sopravvivrebbe: l'ho dedotto dal codice, non l'ho eseguito. Il codice reale dice «riparte domani» (prova a mano).

**Rischi esplicitamente esclusi**
- Corsa tra più processi sul segno anti-doppione: non l'ho ripetuta. È già stata provata in #924-R2 con 8 processi, e questo diff non tocca quel codice.
- Comportamento su Mac e sul VPS non verificato: ho provato solo su Linux di sviluppo. Il ragionamento sul `flock` per file aperto vale anche per macOS (BSD), ma non l'ho eseguito lì.
- Piattaforme senza `fcntl` (Windows): il test importa `fcntl` e lì fallirebbe. Gas non gira su Windows, quindi non l'ho verificato.

**Memoria**
- Riga contatore #926-R2 aggiunta, più 1 lezione: un chiamante che passa a un helper a due rami va provato su entrambi i rami.
- File: `/home/user/Gas/.claude/agents/memoria_revisore.md`, già committato da `scripts/commit_memoria_revisore.sh` (commit 262b19a4).
- Il diff staged è rimasto intatto (3 file).
- Le riserve R-926R2-1 e R-926R2-2 vanno tracciate in `reports/stato_progetto.md` al fine-task.

### Review #927-R2 (commit di merge 4d4c4da3)

## VERDETTO: APPROVATO CON RISERVE

Revisione del merge staged di origin/main c81f30f2 (PR #435, #437, #441) nel ramo `claude/r2-budget-settimanale`, PR #442. HEAD 6e705ae2, base del merge 078a32af. Il diff è di 28 file (+2881/−204); lo sha256 di `git diff --cached` è f362366d prima e dopo la review.

Letture fatte: CLAUDE.md (sez. 1, 5, 8, 10), `reports/stato_progetto.md` (righe del merge), `.claude/agents/memoria_revisore.md` e la regola 3 di `reports/lavoro_parallelo.md`.

### Cosa ho verificato
- **Contenuto del diff**: ho confrontato ogni file toccato da uno dei due lati sulle tre versioni (base, ramo, main).
  - 23 file cambiano solo su main e la versione staged è identica a quella di main.
  - I file cambiati solo sul ramo (documenti r2, roadmap) sono uguali a HEAD.
  - `reports/handoff.md`, `reports/ultimo_report.md` e `reports/diff_sessione.md` sono uguali a HEAD, come dichiarato.
  - `gas.py`, `tests/test_unit_kernel.py` e `tests/test_unit_crm.py` sono identici al risultato di `git merge-file`, senza conflitti.
  - Nel diff staged non c'è altro oltre a main e alla risoluzione dichiarata.
- **`gas.py:1608`**: è l'import di `invia_notifica` nel salvavita (`avvisa_tetto_claude_cli`). Ho guardato se il merge lo rompe. `modules/telegram/bot.py` importa cassetta solo dentro le funzioni, mai in cima al file. Prova sull'albero staged con `cryptography` bloccato:
  - l'import di bot funziona e firma non viene caricata;
  - al primo superamento parte 1 avviso (True), al secondo nessuno (False), con il segno `avvisato` scritto nel conto.
  - Esito: ok.
- **`modules/telegram/bot.py:1121`**: main cambia una sola parte, `merge_a_voce` al posto di `rispondi_merge` dentro il try/except §9 di `_gestisci_parlato`. `invia_notifica` (`modules/telegram/bot.py:413`) non cambia. Esito: ok.
- **`gas.py:2633`**: main aggiunge i prefissi `.gas_richieste_esiti`, `.gas_richieste_comandi` e `.gas_richieste_letti_voce` accanto a `.gas_claude_cli_uso` (`gas.py:2628`), che resta intatto. Rischio esaminato: che il merge togliesse la protezione del conto del forte. Esito: ok.
- **`gas.py:7640`**: il comando `firma-chiavi` importa firma solo quando lo si lancia. Non tocca né il doctor né il salvavita. Esito: ok.
- **`tests/test_unit_kernel.py:11868`**: T100 di main cambia `invia_notifica` e la rimette com'era nel finally (`tests/test_unit_kernel.py:11945`), quindi il finto `_invia120` di T120 (`tests/test_unit_kernel.py:14263`) non viene disturbato. Il test CRM del salvavita (`tests/test_unit_crm.py:2368`) è rimasto dopo il merge. Esito: ok.
- **Conflitti risolti a mano**: ho confrontato le righe di base, ramo e main con quelle staged, contando anche le righe ripetute.
  - `reports/stato_progetto.md`: nessuna riga persa. Rispetto a main cambiano solo 3 punti: la data in cima, la riga R2 e la riga nuova della riserva bot #435 V-2. Ho controllato che la fonte esista: è la riga 983 dell'handoff di main.
  - `.claude/agents/memoria_revisore.md`: è l'unione esatta dei due lati, nessuna riga persa, prima le righe di main poi #921–#926-R2. Esito: ok.

### Test che ho lanciato
- Suite del kernel sull'indice esportato (`HF_HUB_OFFLINE=1`): 1239 PASS, 0 FAIL.
- Pytest di cassetta, esecutore, gate, crm e claude_cli nel repo (working tree uguale all'indice): 1489 passati.

### Riserve
1. **R-927R2-1, BASSA**: la regola 3 non è applicata del tutto. Nel §7 dell'handoff di main ci sono tre voci che non stanno in `reports/stato_progetto.md` né nel piano:
   - due note basse della quarta revisione: «NO riscritto dopo un ESITO arrivato nel frattempo (sicuro, confonde)» e «`_rispondi_una` non ricontrolla PR e quando (innocuo)»;
   - «G1(4) facoltativo (Gas che ricorda l'ultimo ESITO dopo un MERGIA) non fatto».

   Quando il fine-task riscrive l'handoff, resterebbero solo nella storia git. Basta una riga in stato_progetto (nel merge o al fine-task). Non blocca.
2. **Fuori dal diff, BASSA (contatore)**: nel numeratore del ramo manca #923-R2. Si passa da #922-R2 (cff92725) a #924-R2 (644cc6b0) e non ne trovo traccia né nei report né nel log. Va dichiarato al fine-task come numero saltato.
3. **Fuori dal diff, promemoria**: la riga 9 di `reports/stato_progetto.md` descrive ancora il budget settimanale, che la #924-R2 ha tolto, e cita `reports/r2_budget_settimanale.md`, che a HEAD non esiste più. Va riscritta al fine-task, come già detto nelle riserve della #924-R2.

### Cosa non ho verificato
- Il comportamento reale sul Mac: Telegram vero, bot, voce e CRM in esecuzione col codice vecchio. Qui non si può riprodurre.
- La pytest completa: ho lanciato solo i 5 moduli più vicini al merge, più il kernel. Gli altri moduli della lista del chiamante (sottofondo, notte, dotenv, esiti, richieste, telegram_voce, verifica_bot) non li ho rilanciati.
- Non ho rivisto nel merito il codice della #435, #437 e #441: è già stato revisionato su main (#911–#938-MV, #921–#923-CRM). Ho guardato solo come si incastra con R2.

### Memoria (cosa devi fare tu)
1. La riga #927-R2 e una lezione nuova sono scritte in `/home/user/Gas/.claude/agents/memoria_revisore.md`, ma **non sono committate**. `scripts/commit_memoria_revisore.sh` è fallito in modo sicuro, perché durante un merge git non permette di committare un file solo («cannot do a partial commit during a merge»). Il warning è in `/home/user/Gas/gas_debug.log`.
2. Le due righe sono solo nel working tree, quindi lo sha del diff staged resta f362366d e il marcatore della review vale ancora.
3. Fai il commit del merge, poi rilancia:
   ```bash
   bash scripts/commit_memoria_revisore.sh
   ```

## §5 DELTA TEST DEL MOTORE

Suite del kernel (`python tests/test_unit_kernel.py`, con `HF_HUB_OFFLINE=1` perché nel container il download del modello di embedding si blocca): main `078a32af` al fork 1225 PASS, 0 FAIL → ramo dopo il merge di main `c81f30f2`: 1239 PASS, 0 FAIL (T120a–m nuovi; T99o/T99q col default nuovo). Blocco reale sul merge:

```
=== RIEPILOGO: 1239 PASS, 0 FAIL ===
```

Pytest sul merge (`tests/test_unit_crm.py tests/test_unit_sottofondo.py tests/test_unit_claude_cli.py tests/test_unit_notte.py tests/test_unit_gate.py tests/test_unit_dotenv.py tests/test_unit_cassetta.py tests/test_unit_esecutore.py tests/test_unit_esiti.py tests/test_unit_richieste.py tests/test_unit_telegram_voce.py tests/test_unit_verifica_bot.py`): `2979 passed in 88.43s`. Nessun FAIL fuori scope.

## §6 STATO CI

Output reale di `gh api repos/Gasss23/Gas/actions/runs?branch=claude/r2-budget-settimanale` (id, workflow, SHA, stato, esito, evento) alla scrittura dell'handoff (`gh run list` non è disponibile in questo ambiente):

```
48438813461	verifica-bot	57f62eba	completed	success	pull_request_target
48438810904	CI	57f62eba	completed	success	push
47717824293	verifica-bot	e0dd6881	completed	success	pull_request_target
47717823008	CI	e0dd6881	completed	success	push
47714848518	verifica-bot	139e6679	completed	success	pull_request_target
47714846197	CI	139e6679	completed	failure	push
47710666323	verifica-bot	4a02cf99	completed	success	pull_request_target
47710659370	verifica-bot	4a02cf99	completed	skipped	pull_request_target
47710657585	CI	4a02cf99	completed	success	push
47710450782	CI	60aec670	completed	failure	push
47710452688	verifica-bot	60aec670	completed	skipped	pull_request_target
47709167804	CI	e96f7134	completed	failure	push
```

Mappatura commit → run (una run per push, testa solo il commit di testa):
- `1b72598e`, `cff92725`: nessuna run su questi SHA (pushati insieme al commit dopo).
- `e96f7134`: CI 47709167804 — `unit-suite` success, `handoff-check` failure (handoff della sessione precedente).
- `60aec670`: CI 47710450782 — `unit-suite` success, `handoff-check` failure (handoff non ancora riscritto).
- `4a02cf99`: CI 47710657585 — `unit-suite`, `handoff-check` e `verifica-bot` success.
- `644cc6b0`: nessuna run su questo SHA (pushato insieme a 139e6679).
- `139e6679`: CI 47714846197 — `unit-suite` success, `handoff-check` failure (report ancora del budget settimanale); `verifica-bot` 47714848518: check failure, verdetto BOCCIATO per V-1 ALTA (report e handoff descrivevano il design tolto, handoff-check rosso), V-2 BASSA (motivo del riavvio nel §0), V-3 COSMETICA (GEMINI_API_KEY in T120f: in realtà la rimette `_ripristina115()` nel finally). V-1 e V-2 le chiude questo commit di fine task (report riscritti, §0 col motivo nuovo); titolo e descrizione della PR aggiornati dopo il push.
- `93c70616`, `6d86cc8a`, `262b19a4`, `6e705ae2`, `4d4c4da3`, `69194297`, `74a0c278`: pushati insieme a e0dd6881, nessuna run sui loro SHA.
- `e0dd6881` (primo fine task del salvavita): CI 47717823008 — `unit-suite` e `handoff-check` success; `verifica-bot` 47717824293: check cancelled (non concluso), nessun verdetto.
- `5a018c59` (merge di main 94f01b80): pushato insieme al commit di fine task, nessuna run sul suo SHA.
- `57f62eba` (fine task dopo il merge di 94f01b80): CI 48438810904 e `verifica-bot` 48438813461, tutte e due success.
- `cb3b81f3` (merge di main 7c5b2700): pushato insieme al commit di fine task, nessuna run sul suo SHA.
- Commit di fine task: run non ancora disponibile alla scrittura dell'handoff.

## §7 RISERVE APERTE

- R-926R2-1 COSMETICA: se T120b fallisce, il messaggio non dice quale condizione è caduta.
- R-926R2-2 COSMETICA: nessun test del doctor al tetto con un tetto sopra zero.
- Cosmetica 5 di #924-R2: finestra di microsecondi a mezzanotte in `avvisa_tetto_claude_cli` (stesso schema di `registra_uso_claude_cli`). Accettata.
- Limite dichiarato: un solo tentativo di avviso Telegram al giorno; con Telegram giù resta il messaggio nel turno.
- R-927R2-1 BASSA: chiusa con la riga nuova in `reports/stato_progetto.md` (note della #435). R-927R2-2 (numero #923-R2 saltato): dichiarato nel §4. R-927R2-3 (riga R2 dello stato): riscritta.
- Chiuse: R-924R2-1 (#925-R2), R-925R2-1 e R-925R2-2 (#926-R2), cosmetiche 2, 3, 4, 6 di #924-R2.
- Non valgono più (codice tolto con 139e6679): R-921R2-1…4, R-922R2-1 e le cosmetiche #922-R2; le riserve V-1…V-5 del bot e della verifica esterna sul budget settimanale (V-1 e V-2 chiuse nel salvavita).

# HANDOFF — Dossier di fine sessione

**Sessione:** 2026-12-06 — R2 budget settimanale del cervello forte (sotto-chat di M1, ramo `claude/r2-budget-settimanale`, ripartito da main `078a32af`).

---

## §0 DECISIONI UMANE RICHIESTE

1. Merge della PR #442 (https://github.com/Gasss23/Gas/pull/442). Lo fa M1. `verifica-bot` dal 4 dicembre finisce in startup_failure su tutte le PR (problema dell'account, in mano a M1): la PR aspetta il bot.
2. **Dopo il merge, sul Mac: riavviare bot Telegram, server voce e CRM** (R-921R2-1, R-922R2-1). Un processo partito col `gas.py` di prima, alla prima chiamata al forte, riscrive il conto nel formato vecchio e la storia della settimana si perde (il tetto di oggi regge).
3. Main è andato avanti dopo il fork (PR #437, CRM: `tests/test_unit_crm.py`, `reports/crm/guida.md`, report e memoria del revisore): al merge probabili conflitti nei report e forse in `reports/crm/guida.md` e nella memoria del revisore, da risolvere come dice `reports/lavoro_parallelo.md` (regola 3).

Decisioni sui numeri già prese dall'operatore il 6 dicembre (riportate da M1): 23,00 $ a settimana, 20% al giorno, niente coda automatica. Sono i default, modificabili via env.

---

## §1 SCOPE & ESITO FETTE

- **Fetta 1 — Riverifica delle regole dell'abbonamento**: `FATTA`
  Pagine ufficiali rilette il 6 dicembre: nessun cambiamento per la via B. Esito in `reports/r2_regole_abbonamento.md`.
- **Fetta 2 — Dubbio aperto: come legge Gas il limite residuo**: `FATTA`
  Le letture ufficiali (`/usage` sperimentale, barra di stato, `rate_limit_event`) danno l'uso di tutto l'account e non vanno col token del server: Gas conta da solo il proprio consumo.
- **Fetta 3 — Budget al 20% del limite settimanale al giorno, solo consumo di Gas**: `FATTA`
  Conto per giorno degli ultimi 7 giorni; tetto della settimana mobile (23,00 $) e di oggi (20% → 4,60 $); doctor con «conto della settimana». Commit e96f713.
- **Fetta 4 — Al tetto: semplici ai gratuiti, importanti in attesa, `GAS_SOLO_OPUS`**: `FATTA`
  Con `GAS_SOLO_OPUS` acceso Gas si ferma e dice quando riparte; mai ai gratuiti. Commit e96f713.
- **Fetta 5 — Riserve della review #921-R2**: `FATTA`
  Commit 60aec67 (review #922-R2).
- **Fetta 6 — Coda che rilancia da sola i lavori importanti**: `SALTATA — l'operatore ha deciso «niente coda automatica per ora» (6 dicembre, via M1)`
- **Fetta 7 — Riflessione R9 al tetto**: `DEFERITA — voce a parte della roadmap (R9), fuori da questo compito`

---

## §2 GIT DIFF --STAT (sessione)

```
 .claude/agents/memoria_revisore.md |   5 +++++
 gas.py                             | 312 +++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++---------------------------------------------------------------------
 modules/crm/scrittore.py           |   8 +++++---
 reports/crm/guida.md               |   2 +-
 reports/diff_sessione.md           |  20 ++++++++++++--------
 reports/handoff.md                 | n/d
 reports/r2_budget_settimanale.md   |  35 +++++++++++++++++++++++++++++++++++
 reports/r2_regole_abbonamento.md   |  38 ++++++++++++++++++++++++++++++++++++--
 reports/roadmap.md                 |  10 +++++-----
 reports/stato_progetto.md          |   3 ++-
 reports/ultimo_report.md           |  39 ++++++++++++++++++++++++---------------
 tests/test_unit_crm.py             |  22 ++++++++++++++++++++++
 tests/test_unit_kernel.py          | 257 +++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++
```

NB: regola «n/d» — il conteggio di `reports/handoff.md` non è misurabile mentre lo si scrive (conta se stesso) e la riga di totale è tolta; gli altri conteggi sono presi con i report già in stage.

## §3 GIT LOG --ONELINE (sessione)

```
60aec670 fix(r2): riserve della review #921-R2 sul budget settimanale
cff92725 chore(revisore): memoria review #922 — APPROVATO CON RISERVE
e96f7134 feat(r2): budget settimanale del cervello forte — tetto della settimana e 20% al giorno
1b72598e chore(revisore): memoria review #921 — APPROVATO CON RISERVE
```

NB: il commit di fine-task che contiene questo file non compare in questo log, per costruzione. Il suo hash è nel `git log` del branch dopo il push.

## §4 VERDETTO DEL REVISORE (per commit motore)

Due review sul diff staged prima del commit: #921-R2 sul commit e96f713 (fetta completa), #922-R2 sul commit 60aec67 (riserve). Verdetti integrali:

### Review #921-R2 (commit e96f713)

## VERDETTO: APPROVATO CON RISERVE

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
   - La frase «il codice vecchio lo legge ancora» di `reports/r2_budget_settimanale.md:9` è vera solo in lettura.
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

### Review #922-R2 (commit 60aec67)

## VERDETTO: APPROVATO CON RISERVE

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
- `reports/r2_budget_settimanale.md:26` e `reports/r2_budget_settimanale.md:27` — R-921R2-1 e R-921R2-4 sono dichiarate nei limiti. Ho rifatto il conto: 5 × 4,60 = 23,00, poi circa 2 giorni di fermo. **ok**, ma vedi R-922R2-1.

**Esecuzioni rifatte da me**
- Suite del kernel: **1243 passati, 0 falliti** (con `HF_HUB_OFFLINE=1`).
- Pytest crm, sottofondo, claude_cli, notte: **767 passati**.
- Mutanti: **8 su 9 uccisi**. Sopravvive solo il cambio `or` → `and` sul controllo delle due chiavi della copia (gas.py:1478).
- Nessun problema di spazi (`--check` pulito), nessun carattere invisibile, compilazione ok.
- Wall of Shame: nessun taglio della storia (l'indice usato lavora su `voci`, non sulla storia), nessuna simulazione di tool, limite di 10 giri intatto, regola §9 rispettata.

**Finding**

1. **R-922R2-1 (BASSA, processo)**: R-921R2-1 è chiusa solo a metà. Il riavvio di bot, voce e CRM dopo il merge è scritto solo nel documento di disegno, che l'operatore difficilmente legge. Va messo nel §0 dell'handoff e in `reports/stato_progetto.md` al fine-task, insieme alle riserve #921-R2 segnate come chiuse. Oggi lo stato non ha nessuna voce R-921R2. Senza il riavvio, al primo uso del forte il codice vecchio cancella la storia della settimana.
2. **COSMETICA**: nessun test per un conto con `giorni` e una sola delle due chiavi della copia. Per questo il mutante `or`→`and` sopravvive. Il codice attuale fa già la cosa giusta (dà illeggibile, l'ho provato a mano).
3. **COSMETICA**: `reports/r2_budget_settimanale.md:18` dice ancora che la coda automatica è «da decidere (vedi sotto)». La decisione 3 ora la esclude.
4. **COSMETICA**: il titolo di T120m (`tests/test_unit_kernel.py:14434`) promette «dati di clienti» e «mai i gratuiti». Però il test non ha contatti salvati né chiavi dei modelli gratuiti, quindi quella parte non prova niente. La parte «della settimana» invece è provata (il mutante «di oggi» muore).
5. **COSMETICA**: la copia si riconosce dalla posizione (`gas.py:1492`, ultimo elemento di `voci`). Unirla in un passo dopo il ciclo sarebbe più leggibile. Il comportamento è corretto.

**Rischi esclusi (non verificati)**
- Non ho verificato che l'operatore abbia davvero deciso 23,00 $, 20% e niente coda. La decisione arriva tramite M1 e nella bacheca non c'è traccia. Nel codice i valori di default non cambiano, quindi il rischio è solo sulla documentazione.
- Non ho provato sul Mac un bot, una voce o un CRM con il codice vecchio che scrivono sul file nuovo: non lo posso riprodurre qui. Il comportamento è stato provato con la sonda della #921-R2.
- Non ho provato i test vicino alla mezzanotte locale: i giorni si calcolano una volta all'inizio del blocco T120.

**Memoria**: riga #922-R2 e una lezione nuova (lettore che unisce la copia di compatibilità e il campo nuovo: si prende il massimo, e il file con una chiave sola deve restare illeggibile). Committata con `scripts/commit_memoria_revisore.sh` in cff9272; il diff staged è rimasto intatto (stesso sha256).

File toccati dalla review: /home/user/Gas/.claude/agents/memoria_revisore.md

## §5 DELTA TEST DEL MOTORE

Suite del kernel (`python tests/test_unit_kernel.py`, con `HF_HUB_OFFLINE=1` perché nel container il download del modello di embedding si blocca): main `078a32af` 1225 PASS, 0 FAIL → ramo 1243 PASS, 0 FAIL (+18: T120a–n). Blocco reale del ramo:

```
=== RIEPILOGO: 1243 PASS, 0 FAIL ===
```

Pytest `tests/test_unit_crm.py tests/test_unit_sottofondo.py tests/test_unit_claude_cli.py tests/test_unit_notte.py`: `767 passed in 72.99s` (un test CRM nuovo). Nessun FAIL fuori scope.

## §6 STATO CI

Output reale di `gh api repos/Gasss23/Gas/actions/runs?branch=claude/r2-budget-settimanale` (id, workflow, SHA, stato, esito, evento) alla scrittura dell'handoff (`gh run list` non è disponibile in questo ambiente: solo `gh api` REST):

```
47710452688	verifica-bot	60aec67	completed	skipped	pull_request_target
47710450782	CI	60aec67	in_progress	-	push
47709167804	CI	e96f713	completed	failure	push
```

Mappatura commit → run:
- `1b72598e` (memoria #921): nessuna run su questo SHA (pushato insieme a e96f713, la run testa solo la testa).
- `e96f7134`: run CI 47709167804 — `unit-suite` success, `handoff-check` failure (l'handoff era ancora quello della sessione precedente; lo aggiorna il commit di fine task).
- `cff92725` (memoria #922): nessuna run su questo SHA (pushato insieme a 60aec67).
- `60aec670`: run CI 47710450782 in corso alla scrittura dell'handoff; `verifica-bot` 47710452688 skipped (PR senza etichetta `verifica` a quel momento).
- Commit di fine task: run non ancora disponibile alla scrittura dell'handoff.

`verifica-bot`: dal 4 dicembre finisce in startup_failure su tutte le PR (problema dell'account, in mano a M1): nessun rilancio fatto.

## §7 RISERVE APERTE

- R-921R2-1 BASSA: il codice vecchio che scrive sul conto cancella la settimana. Dichiarata; si chiude col riavvio di bot, voce e CRM dopo il merge (§0 punto 2).
- R-921R2-4 BASSA: 20% × 7 = 140%, dopo 5 giorni pieni il forte resta fermo circa 2 giorni. Dichiarata in `reports/r2_budget_settimanale.md`.
- R-922R2-1 BASSA (processo): chiusa con il §0 di questo handoff e la voce in `reports/stato_progetto.md`.
- Cosmetiche #922-R2 aperte: nessun test per `giorni` con una sola chiave della copia `giorno`/`usd`; titolo di T120m più largo di quel che prova; copia riconosciuta dalla posizione in `voci`. La cosmetica 3 (frase sulla coda in `reports/r2_budget_settimanale.md`) è corretta in questo commit di fine task.
- R-921R2-2 e R-921R2-3: chiuse (review #922-R2).

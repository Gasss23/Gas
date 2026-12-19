# HANDOFF — Dossier di fine sessione

**Sessione:** 2026-12-19 (aggiornamento con main per il «Mergia tutte») e 2026-12-18 — /togli e ritardo massimo dei compiti a orario (decisione 15 di M1), impilata sulla #518 (compiti a orario); sotto-chat di M1

---

## §0 DECISIONI UMANE RICHIESTE

0. 19-12: l'operatore ha detto «Mergia tutte»; la PR è aggiornata con main (merge deb23a58, review #1062; poi dopo la #503, merge a4926571, review #1063) e la mergia M1 con la CI verde.
1. Merge della PR #519 (https://github.com/Gasss23/Gas/pull/519) secondo CLAUDE.md §10 (numero e URL dalla risposta di `gh api repos/Gasss23/Gas/pulls`, POST del 18-12). Contiene la #518 (https://github.com/Gasss23/Gas/pull/518, neutral perché tocca `scripts/`: serve il «mergia» dell'operatore): mergiare prima la #518, poi la #519 (o la sola #519 al suo posto).
2. Dopo il merge, sul Mac: `git pull` in `~/Gas`, SUBITO il riavvio di bot Telegram e server voce, e i passi della #518 per il servizio `com.gas.sottofondo` se non già fatti.

---

## §1 SCOPE & ESITO FETTE

- **Fetta 1 — ritardo massimo di 6 ore dei compiti a orario (decisione 15a)**: `FATTA`
- **Fetta 2 — /togli <numero> (decisione 15b)**: `FATTA`
- **Fetta 3 — bot #518 V-1 (pulizia silenziosa dei compiti a orario bloccati) e riserve della review #1044**: `FATTA`
- **Compiti a orario (#518, commit inclusi in questa PR)**: `FATTA` nella #518, qui solo per impilamento
- **Fetta 4 — merge di main (#520-#527) nella PR (19-12, «Mergia tutte»)**: `FATTA` (review #1062).
- **Fetta 5 — merge di main (#503) nella PR**: `FATTA` (review #1063); R-1063-2/3 sistemate nello stato, R-1063-1 cosmetica nello stato.
- **R-1062-1** (stato vecchio preso da main): `FATTA` in questo fine-task. **R-1062-2/3**: `DEFERITA — cosmetiche, nello stato`.
- **R-1045-1/2/3/4, riserve del secondo passaggio di M1 e di bot e verifica esterna sulla #518**: `DEFERITA — basse e cosmetiche, nello stato`

---

## §2 GIT DIFF --STAT (sessione)

BASE = 61c650b3 (main dopo il merge della #503, entrata col merge a4926571; prima la #527 col merge deb23a58). Il diff contiene anche i commit della #518, su cui questa PR è impilata.

```
 .claude/agents/memoria_revisore.md          |  21 +++++++++++++
 gas.py                                      |  84 +++++++++++++++++++++++++++++++++++++++++++------
 modules/notte/notte.py                      |  11 ++++---
 modules/sottofondo/__init__.py              | 284 ++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++---------------------
 modules/telegram/bot.py                     |  36 +++++++++++++++++++++
 reports/bacheca.md                          |   2 ++
 reports/diff_sessione.md                    |  24 +++++++-------
 reports/handoff.md                          | n/d
 reports/stato_progetto.md                   |  23 +++++++++-----
 reports/ultimo_report.md                    |  40 ++++++++++--------------
 scripts/sottofondo/com.gas.sottofondo.plist |  15 ++++++++-
 tests/test_unit_kernel.py                   | 127 ++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++
 tests/test_unit_notte.py                    |  22 +++++++++++--
 tests/test_unit_sottofondo.py               | 261 +++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++
 tests/test_unit_telegram_voce.py            |  47 ++++++++++++++++++++++++++++
```

NB: la riga di `reports/handoff.md` porta `n/d` (il suo conteggio non è misurabile mentre si scrive) e la riga di totale è tolta (regola «n/d», decisione dell'operatore del 2026-10-24); le barre delle righe lunghe sono accorciate, i numeri sono quelli di `git diff --cached --stat`.

## §3 GIT LOG --ONELINE (sessione)

```
a4926571 Merge di main (#503) nella #519
d5f92b57 docs(fine-task): report della #519 dopo il merge di main
deb23a58 Merge di main (#520-#527) nella #519
0784b7bc docs(fine-task): report di /togli e del ritardo massimo dei compiti a orario, PR #519
007b62a4 sottofondo: /togli e ritardo, riserve della review e pulizia dei compiti a orario bloccati
cce2b9ab chore(revisore): memoria review #1045 — APPROVATO CON RISERVE
14400220 sottofondo: /togli e ritardo massimo dei compiti a orario (decisione 15)
fe95c084 chore(revisore): memoria review #1044 — APPROVATO CON RISERVE
66241072 docs(fine-task): report dei compiti a orario, PR #518
1ef3ac0d sottofondo: compiti a orario, tetto del forte per oggi e test senza falso rosso notturno
2e349096 chore(revisore): memoria review #1043 — APPROVATO CON RISERVE
7cdb1d7d sottofondo: compiti a orario, notifiche all'accodamento e test mancanti
6949183f chore(revisore): memoria review #1042 — APPROVATO CON RISERVE
0a2ae941 sottofondo: compiti a orario («domani alle 8 fai X»)
18f45b41 chore(revisore): memoria review #1041 — APPROVATO CON RISERVE
```

NB: il commit di fine-task che contiene questo file non compare in questo log, per costruzione. I commit fino a 66241072 sono quelli della #518 (i verdetti #1041-#1043 citano gli SHA di prima del suo riallineamento: 5ea9c5bf = 0a2ae941, ec01bc94 = 7cdb1d7d). Le righe citate valgono al commit revisionato: i commit dopo hanno spostato di qualche riga il codice di `modules/sottofondo/__init__.py`.

## §4 VERDETTO DEL REVISORE (per commit motore)

Commit 0a2ae941 (compiti a orario, #518): review #1041, verdetto integrale:

## VERDETTO: APPROVATO CON RISERVE

Review #1041 del diff staged sul ramo `claude/sottofondo-a-orario`, impilato su 953cd281: 7 file, +467/−39. Lo sha256 del diff è 51d4a067, uguale prima e dopo la review, e il worktree coincide con l'indice. Ho letto CLAUDE.md (sezioni 5, 8, 9, 10), le sezioni R7 e sottofondo di reports/stato_progetto.md e le lezioni della memoria su sottofondo, firma e launchd.

Guardrail: nessuno slicing della storia (gli unici `[:400]` del diff tagliano messaggi di test), `_get_window` non toccato, tetto delle 10 chiamate non toccato, cancello e classe di `in_sottofondo` non toccati, nessuna simulazione degli strumenti. Tutti i finding sono BASSI o COSMETICI, nessuno blocca. Però la fetta tocca la firma del compito (campi firmati) e l'autonomia: per il merge autonomo esteso va trattata come fetta di sicurezza, quindi serve il secondo passaggio di M1.

### Elementi esaminati
- gas.py:6283 — `_orario_sottofondo` più il ramo con `alle`, che manda sempre in coda e non controlla il tetto del forte né le notifiche — rischio: promesse che non si possono mantenere — **riserva** (R-1041-1).
- gas.py:6318 — `fila_pronta` al posto di `in_fila` nel «mai scavalcare la fila» — rischio: un compito nuovo scavalca un compito a orario già arrivato. Esito: **ok**. Un compito arrivato conta come pronto. Uno non valido viene chiuso da `_fila_valida` e il compito nuovo parte (T132b, sonda).
- gas.py:3434 — nel diario solo «a orario», mai l'ora né il testo — **ok** (T132e).
- gas.py:6976 (contesto, riga non cambiata) — la contaminazione quando il compito gira resta in OR con la finestra ricaricata. Un compito pulito all'accodamento ma eseguito giorni dopo vede comunque i dati di terzi arrivati nel frattempo — **ok**.
- modules/sottofondo/__init__.py:1368 — `alle` firmato solo se c'è. I compiti firmati prima restano validi; aggiungere, togliere o cambiare l'ora rompe la firma — **ok**. Sonda col modulo di HEAD: il codice vecchio chiude il compito a orario come «compito in coda non firmato dal kernel». È il lato sicuro (fail-closed), vedi R-1041-8.
- modules/sottofondo/__init__.py:1515 — rifiuta un orario passato o fra meno di 60 s, oltre l'orizzonte, e oltre i tetti separati sotto il lock — **ok**. Mutanti «orizzonte tolto» e «_alle accetta bool» uccisi.
- modules/sottofondo/__init__.py:1650 — dentro il lock, filtro dei compiti pronti dopo `_fila_valida` — codice **ok**, test **riserva** (R-1041-2).
- modules/sottofondo/__init__.py:520 — il giro al boot e ogni 15 minuti aspetta rete e forte solo se c'è un compito pronto — **ok**. Mutante ucciso. Con la coda vuota il comando dura 1,2 s e non scrive righe in gas_debug.log.
- modules/sottofondo/__init__.py:2286 — `in_pausa` del resoconto ora calcolato su tutti i compiti firmati — **riserva**: il produttore non è provato (R-1041-3a).
- modules/notte/notte.py:581 — riga «Adesso … · a orario: N», solo il numero (lista bianca rispettata) — **ok**.
- scripts/sottofondo/com.gas.sottofondo.plist:39 — `StartInterval` 900 — **riserva** (R-1041-4, R-1041-7).
- gas.py:1804 (contesto) — alla partenza le notifiche si controllano con `in_piu=0`.
- scripts/server/systemd/gas-sottofondo-riprendi.service.in:14 (contesto) — `RemainAfterExit=yes`, oneshot senza timer (R-1041-6).

Test rilanciati sull'indice esportato:
- sottofondo + notte: 650 passed;
- server + gate + telegram_voce + claude_cli + avvisa_operatore: 1218 passed, 2 skipped;
- kernel: 1444 PASS, 0 FAIL (T132a-f, con round-trip agentico).

Le righe [agent-proxy] su cas-server.xethub.hf.co sono il rumore noto della sandbox, non vengono dal diff.

### Finding
- **R-1041-1 BASSA** — Con `alle` non si controllano le notifiche all'accodamento, nemmeno le cause che non dipendono dal giorno. Sonda: con Telegram non configurato, e poi con `GAS_NOTIFICHE_GIORNO=0`, il compito viene accettato («Compito messo in coda per le …»). Senza `alle` invece arriva «Operazione negata: non potrei avvisare». Alla partenza `motivo_coda_ferma` lo bloccherà per sempre: il compito non parte mai, in silenzio, dopo che al modello è stato detto «parte da solo a quell'ora». Stesso schema col tetto di oggi: un compito per oggi con le notifiche finite slitta al primo giro dopo mezzanotte. Correzione minima: con `alle` controllare almeno `avviso._max_giorno() <= 0` e `avviso._manca_configurazione()`, e il conto di oggi se l'ora cade oggi; oppure dichiararlo.
- **R-1041-2 BASSA** — Il mutante «partenza senza guardare l'ora» in `avvia_prossimo` NON è equivalente. Sonda: un compito normale manomesso (l'unico pronto, che passa il controllo fuori dal lock e poi viene chiuso da `_fila_valida`) più un compito a orario fra un'ora. L'indice non avvia niente; il mutante avvia il compito futuro con un'ora di anticipo. Il codice è giusto, manca il test.
- **R-1041-3 BASSA** — Altri mutanti vivi su rami veri, tutti senza test:
  - (a) resoconto `in_pausa`/`pausa_registro` calcolato solo sui compiti normali: il test della notte passa il dizionario a mano, quindi una regressione farebbe dire al mattino «a orario: 1» senza la pausa;
  - (b) tetti separati in `_fila_valida` (modules/sottofondo/__init__.py:1592): con `GAS_SOTTOFONDO_A_ORARIO=10` e coda 4, il mutante «len(buoni) >= CODA_TETTO» chiuderebbe compiti legittimi;
  - (c) limite basso della guardia di `_pulisci_vecchi` (modules/sottofondo/__init__.py:1078): senza, un compito a orario scaduto e mai partito resterebbe per sempre, con dentro dati dell'operatore.
- **R-1041-4 BASSA** — Il giro ogni 15 minuti allarga anche rami che non c'entrano con i compiti a orario:
  - un compito in corso col processo morto ora riparte entro 15 minuti senza interazione; ogni ripresa manda un avviso e consuma il tetto delle notifiche (bot #364 V-1);
  - un compito normale in fila fermato dal tetto del forte o delle notifiche riparte da solo dopo mezzanotte.

  È coerente coi guardrail (controllo `pronto`, pausa, firma, numero massimo di riprese), ma non è dichiarato: va scritto nel plist e nel report e detto a M1.
- **R-1041-5 BASSA** — Due limiti non dichiarati:
  - (a) nessun tetto al ritardo. Un compito parte ore o giorni dopo la sua ora (computer spento, pausa tolta da un messaggio qualsiasi, notifiche finite) e nessuno avverte che è in ritardo. Lo ferma solo la pulizia: 7 giorni di conservazione del file e un giorno dopo l'ora;
  - (b) non si può togliere un solo compito a orario: serve /ferma, che ferma anche il compito in corso e svuota la coda normale.

  Da dichiarare o da decidere con M1, per esempio «ko» con avviso oltre N ore di ritardo.
- **R-1041-6 BASSA** — Sul server (systemd) il servizio di ripresa è un oneshot al boot con `RemainAfterExit=yes`, senza timer: lì i compiti a orario partirebbero solo con un messaggio o dopo un altro compito. Il server non è ancora comprato, quindi va solo scritto come lavoro da fare. Attenzione al modo:
  - un timer sullo stesso servizio non lo rilancia, per via di `RemainAfterExit=yes`;
  - un servizio senza `RemainAfterExit` uccide il compito staccato (lezione del 10-12).
- **R-1041-7 BASSA** — Sul Mac, `com.gas.sottofondo` non compare tra i servizi in «Fatti sul Mac» (la fetta 2 lo lasciava «da installare a mano»). Prima di dare la funzione per attiva, far lanciare `launchctl list | grep com.gas.sottofondo`.
  - Se manca, è un'installazione completa. `TUO_UTENTE` va sostituito nella copia dentro ~/Library/LaunchAgents, non nel repo: altrimenti il prossimo `git pull` va in conflitto proprio su questo file, che la PR cambia.
  - Se c'è: unload, copia, load.

  Senza il servizio, la risposta al modello «parte da solo a quell'ora» è falsa.
- **R-1041-8 BASSA** — Versioni miste dopo il pull: un bot Telegram o un server voce non riavviati chiudono i compiti a orario come «ko, non firmato», con avviso. È il lato sicuro, ma il compito è perso. Nel riepilogo: riavviare bot e server voce SUBITO dopo il pull, prima di usare «alle».
- **R-1041-9 COSMETICA** — Varie:
  - la docstring di `riprendi_al_boot` dice «lanciato all'avvio», ora gira anche ogni 15 minuti;
  - la descrizione dello strumento scrive «7 giorni» fisso, anche se `GAS_SOTTOFONDO_ORIZZONTE_GIORNI` cambia;
  - il ritardo fino a 15 minuti (più 120 s di attesa della rete) non è detto nella risposta al modello;
  - gas_sottofondo.log cresce di una riga ogni 15 minuti e non ruota;
  - la docstring di `test_a_orario_parte_alla_sua_ora_e_in_ordine` promette «nessun lock» senza verificarlo (mutante del controllo iniziale con `in_fila` vivo);
  - /coda non ordinata per ora: mutante vivo;
  - mutanti equivalenti o quasi: limite alto della guardia di pulizia, ora illeggibile in `compiti_aperti`, `except` di `fila_pronta` (`in_fila` non solleva mai).

### Rischi esclusi
- Comportamento vero di launchd sul Mac non verificato (non riproducibile qui): `StartInterval` col Mac addormentato, `AbandonProcessGroup` al giro periodico, ambiente del `.env`.
- Cambio dell'ora legale: non ho provato un orario nell'ora che salta o in quella che si ripete.
- I mutanti li ho lanciati solo contro sottofondo e notte. T132 non chiama le funzioni dei mutanti vivi (`resoconto`, tetti di `_fila_valida`, `_pulisci_vecchi`, `elenco_coda`, ramo interno di `avvia_prossimo`).
- Non ho rilanciato le suite voce, ascolto, web e hook: il diff non le tocca.

---
Memoria: riga contatore #1041 e due lezioni (mutante «equivalente» da riprovare con la rivalida dentro il lock; un timer su un comando nato per il boot allarga tutti i suoi rami) aggiunte in fondo a /home/user/Gas/.claude/agents/memoria_revisore.md e committate con lo script come 71253538. Attenzione: la HEAD del ramo è passata da 953cd281 a 71253538, un commit con il solo file della memoria; l'indice staged è intatto (sha256 del diff sempre 51d4a067).

Sonde e mutanti (scratchpad):
- /tmp/claude-0/s/503663808920/scratchpad/probe/p1.py (notifiche non configurate)
- /tmp/claude-0/s/503663808920/scratchpad/probe/p2.py (mutante della partenza)
- /tmp/claude-0/s/503663808920/scratchpad/probe/p3.py (codice vecchio contro compito a orario)
- /tmp/claude-0/s/503663808920/scratchpad/probe/mut.py (15 mutanti)

---

Commit 7cdb1d7d (riserve #1041, #518): review #1042, verdetto integrale:

## VERDETTO: APPROVATO CON RISERVE

Review #1042. Diff STAGED su `claude/sottofondo-a-orario`: 6 file, +117/−10. Lo sha256 del diff è b8c6ae26, uguale prima e dopo la review, e il worktree coincide con l'indice. Ho fatto i test e i mutanti su una copia esportata dell'indice nello scratchpad, mai nel repo.

**Elementi del diff esaminati**
- `gas.py:6291` — per un compito a orario sceglie fra «oggi» e «altro giorno» con `_fine_di_oggi()`. Rischi esaminati: il confine del giorno, l'ora legale, le eccezioni. Esito ok: `mktime` usa isdst −1 e tutto sta dentro il try §9, quindi un errore diventa un rifiuto dichiarato.
- `gas.py:6293` — il ramo «oggi» chiama `notifica_possibile(in_piu=aperti)`, come i compiti normali. Rischio esaminato: il conto degli avvisi già promessi. Esito: riserva R-1042-3.
- `gas.py:6296` — un compito per un altro giorno controlla solo `notifiche_configurate`. Esito ok: il mutante K2 (che qui usa `notifica_possibile`) è ucciso da T132g.
- `modules/sottofondo/__init__.py:1133` — la nuova `notifiche_configurate`. Rischi esaminati: testi diversi da quelli di prima, eccezione che si propaga. Esito ok: i testi sono identici, un errore diventa un motivo di rifiuto, e `modules/sottofondo/__init__.py:1149` la richiama (il mutante M5 è ucciso da `test_notifica_possibile`).
- `tests/test_unit_sottofondo.py:4133` — R-1041-2. Esito ok: il mutante M6 (filtro dell'ora tolto dentro il lock) è ucciso.
- `tests/test_unit_sottofondo.py:4145` — R-1041-3b. Il mutante M7 (tetto unico) è ucciso; M8 resta vivo (R-1042-5).
- `tests/test_unit_sottofondo.py:4157` — R-1041-3c. Esito ok: il mutante M9 (pulizia che non cancella mai) è ucciso.
- `tests/test_unit_notte.py:3749` — R-1041-3a. Esito ok: il mutante M10 (pausa contata solo coi compiti normali) è ucciso.
- `scripts/sottofondo/com.gas.sottofondo.plist:16` — le frasi nuove del commento. Esito ok, sono vere contro il codice: `gas.py:8890` fa una sola print a giro, con `pronto=motivo_coda_ferma`. Anche «systemd per ora solo all'avvio» è vero: `scripts/server/systemd/gas-sottofondo-riprendi.service.in:13` è un oneshot con RemainAfterExit.
- `tests/test_unit_kernel.py:17142` — T132g. Esito: riserva R-1042-1 (falso rosso provato).

**Finding**
- **R-1042-1 BASSA** — T132g dà un falso rosso se gira fra le 23:55 e la mezzanotte, ora locale. Il compito «fra 5 minuti» cade domani, viene accodato e la fila sale a 3. Il controllo `len(...) == 2` (`tests/test_unit_kernel.py:17142`) non dipende da `_vicino132`, che per di più si calcola dopo la chiamata (`tests/test_unit_kernel.py:17139`). L'ho provato con una sonda che rifà il blocco, con TZ fissata: alle 23:57 FAIL (fila 3); alle 12:00 e alle 23:54:30 PASS. In CI, che gira in UTC, capita circa una volta ogni 290 giri e blocca `unit-suite`. Correzione: calcolare «oggi» prima della chiamata e saltare la chiamata, o il conteggio, quando non è oggi.
- **R-1042-2 BASSA** — un compito a orario di OGGI viene accettato anche col tetto del forte già raggiunto. Il ramo «alle» (`gas.py:6288`–`gas.py:6305`) ritorna prima del controllo del tetto (`gas.py:6306`), che i compiti normali invece fanno. Nella giornata il consumo può solo crescere, quindi chi ha il tetto raggiunto lo tiene fino a mezzanotte. La risposta «parte da solo a quell'ora» è una promessa falsa: il compito parte al primo giro dopo mezzanotte. È la stessa ragione di R-1041-1: va aggiunto il controllo per i compiti di oggi, oppure va dichiarato.
- **R-1042-3 BASSA** — il mutante K1, che toglie `in_piu` nel ramo «oggi» (`gas.py:6293`), resta vivo anche sulla suite vera del kernel: 1445 PASS, 0 FAIL col mutante. T132g controlla `len(_oggi132) == 1` ma non il valore, che dovrebbe essere `[1]` per via del compito attivo lasciato da T132b. Correzione: scrivere `_oggi132 == [1]`.
- **R-1042-4 COSMETICA** —
  - la docstring di `_in_sottofondo` (`gas.py:6271`) dice ancora «tetto del forte e notifiche si controllano alla partenza, non oggi», ormai falso per le notifiche;
  - `scripts/sottofondo/com.gas.sottofondo.plist:4` dice ancora «lancia UNA volta», contro lo StartInterval di 900 secondi;
  - la riga di docstring `modules/sottofondo/__init__.py:497` è lunga 158 caratteri;
  - il kernel usa `sottofondo._fine_di_oggi`, una funzione privata del modulo: è il primo uso di questo tipo da `gas.py`.
- **R-1042-5 COSMETICA** — tre mutanti vivi, di poco peso:
  - M8, tetto dei compiti a orario tolto nella rivalida (`modules/sottofondo/__init__.py:1608`): un undicesimo compito a orario firmato può nascere solo dal kernel, che si ferma a 10;
  - M11, ramo d'errore di `notifiche_configurate`: chiude comunque dal lato sicuro, ma non è testato;
  - M13, limite superiore della guardia di pulizia: c'era già prima di questo diff.

**Verificato inoltre**
- Nessuno slicing della history, nessuna simulazione dell'output dei tool. I guardrail (10 iterazioni, `_get_window`, tetto di output) non sono toccati.
- Test sull'indice esportato:
  - sottofondo + notte: 655 passed;
  - notte + sottofondo + telegram_voce + gate: 1722 passed, uguale al numero del chiamante;
  - kernel: 1445 PASS, 0 FAIL.
- Le righe [agent-proxy] verso cas-server.xethub.hf.co non vengono dal diff (lezione del 18-12).

**Rischi esclusi**
- Il comportamento reale di launchd sul Mac (giro ogni 15 minuti, crescita del log) non è verificato: qui non c'è macOS.
- T132g alle 23:57 sulla suite intera non è stato provato: il giro con TZ è stato più lento (331 secondi contro 163) e ha mancato la finestra. Il falso rosso è provato con la sonda che ricopia lo stesso blocco e lo stesso controllo.
- Il consumo reale delle notifiche Telegram non è provato: le funzioni che le contano sono finte nei test.

**Memoria**: riga #1042 e due lezioni aggiunte a `/home/user/Gas/.claude/agents/memoria_revisore.md`, committata da sola come bf99d140 con `scripts/commit_memoria_revisore.sh`. HEAD ora è bf99d140, ma il diff staged è intatto (sha b8c6ae26). Sonde e script dei mutanti sono in `/tmp/claude-0/s/503663808920/scratchpad/sonde/`.

---

Commit 1ef3ac0d (riserve #1042, #518): review #1043, verdetto integrale:

## VERDETTO: APPROVATO CON RISERVE

Review #1043. Diff staged su `claude/sottofondo-a-orario`, preso su ec01bc94: 5 file, +40/−19. Lo sha256 di `git diff --cached` è 5b03b55d…25cb4, uguale prima e dopo la review; il worktree coincide con l'indice. Ho letto CLAUDE.md (sez. 5, 8, 9, 10), `reports/stato_progetto.md` (le parti sul sottofondo) e la mia memoria.

**Elementi del diff esaminati**
1. `gas.py:6292` — calcola `oggi = alle < sottofondo.fine_di_oggi()` una sola volta, prima di tutti i controlli. Rischio: che la decisione su «oggi» del kernel e quella del test non coincidano. Esito: ok. L'orario passato al kernel è il minuto intero di `_fra5`, quindi non supera mai il valore che il test confronta con la mezzanotte.
2. `gas.py:6295` — per un compito di oggi controlla il tetto del forte di oggi e, se è raggiunto, rifiuta (R-1042-2). Rischi: un'eccezione propagata, e la frase «dura fino a mezzanotte» falsa. Esito: ok.
   - Il controllo sta dentro il try §9: un'eccezione diventa un rifiuto e finisce nel log.
   - Usa lo stesso metodo del ramo normale, compreso l'avviso su Telegram una volta al giorno.
   - Il conto è per giorno locale (`gas.py:1745`, `_leggi_uso_claude_cli`), quindi la frase è vera.
   - Il rifiuto va nella direzione sicura anche alle 23:58, quando con il ritardo del timer il compito partirebbe forse dopo mezzanotte.
   - Nel caso «senza conto» (R-502-2) il compito di domani gira in un processo nuovo, quindi «per domani si può» regge.
3. `tests/test_unit_kernel.py:17138` — `_vicino132` decide «oggi» prima delle chiamate, con 30 s di margine; il conteggio della fila dipende da lì (R-1042-1). Rischio: il falso rosso vicino alla mezzanotte. Esito: ok. Ho fatto girare una sonda (solo il preambolo e il blocco T132, con TZ POSIX a offset in secondi). Risultato 7/7 PASS a ciascuno di questi orari:
   - 12:00, 23:53:59, 23:54:23, 23:54:28: parte «oggi» eseguita, fila 3;
   - 23:55:30, 23:57, 23:59:50: parte «oggi» saltata, fila 2;
   - 00:01: parte «oggi» eseguita, fila 3.
4. `tests/test_unit_kernel.py:17145` — prova il compito per domani accettato col tetto raggiunto; poi `del` riporta il metodo della classe (R-1042-2 e R-1042-3). Rischi: mutanti sopravvissuti e l'istanza lasciata sporca. Esito: ok. Mutanti provati sulla sonda:
   - UCCISI: K1 (`in_piu` tolto, ora `_oggi132 == [1]`), K4 (tetto per ogni giorno), K5 (tetto di oggi tolto), K7 (oggi controllato con `notifiche_configurate`), K8 (oggi sempre), K9 (oggi mai);
   - VIVO: K6 (`<=` al posto di `<`, vedi R-1043-2).
5. `modules/sottofondo/__init__.py:1290` — `_fine_di_oggi` diventa la pubblica `fine_di_oggi`, con docstring. Rischio: un chiamante col vecchio nome che si rompe. Esito: ok. `git grep _fine_di_oggi` non trova più niente nel codice (solo la mia memoria); anche `tests/test_unit_sottofondo.py:4094` è aggiornato.
6. `scripts/sottofondo/com.gas.sottofondo.plist:4` — la frase «All'accesso al Mac (e poi ogni 15 minuti, vedi sotto)». Rischio: una frase falsa rispetto alla configurazione. Esito: ok. Il plist ha `RunAtLoad` true e `StartInterval` 900.

**Test sull'indice esportato:** notte + sottofondo 655 passed; kernel 1445 PASS, 0 FAIL (exit 0). Nessuno slicing della storia e nessun output di tool simulato (gli unici `[:300]`/`[:400]` tagliano stringhe di diagnostica). Cap e `_get_window` non toccati.

**Riserve di #1042:** R-1042-1, 2, 3 e 4 sono chiuse.

**Finding**
- **R-1043-1 COSMETICA**: proprio la correzione che spezza la riga lunga ne aggiunge due nuove oltre i 100 caratteri: `gas.py:6274` (docstring di `_in_sottofondo`, 107 caratteri) e `scripts/sottofondo/com.gas.sottofondo.plist:4` (126 caratteri).
- **R-1043-2 COSMETICA**: il confine della mezzanotte esatta (compito «domani alle 00:00») non è provato: il mutante K6 sopravvive in T132. Inoltre `_o132g4` non compare nel dettaglio del check di T132g (`tests/test_unit_kernel.py:17153`), quindi un fallimento lì non si diagnostica dal messaggio.

**Nota di processo (non è un finding):** restano aperte R-1042-5 (COSMETICA: mutanti M8, M11 e M13 sopravvissuti) e le riserve R-1041 non ancora chiuse. Oggi `reports/stato_progetto.md` non ha nessuna riga R-1041 o R-1042: vanno tracciate prima del merge, insieme a R-1043-1 e R-1043-2.

**Rischi esclusi**
- Il comportamento reale di launchd sul Mac non è verificato: qui c'è solo Linux.
- I cambi d'ora legale non sono provati.
- Resta un falso rosso possibile se la mezzanotte cade dentro il blocco T132, fra T132a e T132g: la finestra è sotto il secondo al giorno, non l'ho riprodotta.
- K6 risulta vivo solo sulla sonda, non sulla suite intera: la sonda può dire «ucciso», non «vivo».

**Memoria:** riga #1043 e due lezioni aggiunte in `/home/user/Gas/.claude/agents/memoria_revisore.md`, committate con `scripts/commit_memoria_revisore.sh` (c7453d92). Il diff staged è rimasto intatto (stesso sha256), ma ora HEAD è c7453d92 e non più ec01bc94.

---

Commit 14400220 (/togli e ritardo, decisione 15): review #1044, verdetto integrale:

## VERDETTO: APPROVATO CON RISERVE

Review #1044. Diff staged su `claude/sottofondo-togli`, sopra 66241072: 4 file, +190/−5. Lo sha256 del diff è 67a3b812, uguale prima e dopo la review, e worktree e indice coincidono. Ho letto CLAUDE.md (sez. 1, 5, 8, 9, 10), `reports/stato_progetto.md` (riserve R-1041/1042/1043 e decisione 15, che nello stato è ancora «Da decidere») e la memoria. I test li ho rilanciati su una copia dell'indice esportata in una cartella nuova (`/tmp/claude-0/s/503663808920/scratchpad/rev1044_idx`), senza toccare gli altri worktree:
- notte + cancello + sottofondo + telegram_voce: **1742 passed**;
- kernel: **1445 PASS, 0 FAIL**.

Le due decisioni di M1 sono rispettate. Il cap delle 10 iterazioni e `_get_window` non sono toccati. Non c'è slicing della history né simulazione di tool. Ogni nuova funzione è in un try §9 con log.

### Elementi del diff esaminati
- `modules/sottofondo/__init__.py:1610` — compito a orario con l'ora passata da più di `RITARDO_MAX_ORE` → «ko» con il motivo «saltato…». È dentro `_fila_valida`, quindi sotto il lock: è l'unico punto da cui parte un compito a orario (le riprese di un compito già partito restano fuori, ed è giusto). Viene dopo il controllo «orario non valido», quindi `_alle` non è mai None. Coda in pausa o `pronto` con un motivo → il compito si chiude solo quando la coda ripartirebbe, che è quello che dice la decisione. L'avviso è quello unico fuori dal lock. — ok
- `modules/sottofondo/__init__.py:1630` — `logging.warning` col motivo, che ora contiene il titolo. — riserva (R-1044-2)
- `modules/sottofondo/__init__.py:1744` — `togli`. Prende lo stesso lock di metti_in_fila, avvia_prossimo e ferma. Legge `in_fila`, che garantisce id = nome del file, quindi scrive sul file giusto. Rifirma solo un «ko», che non torna mai avviabile. Un bool non vale come numero (mutante ucciso). Numeri −1, 10^30 e 1.0 danno risposte corrette (sonda). Con fila vuota toglie la pausa; con altri compiti la pausa resta (sonda). — ok
- `modules/sottofondo/__init__.py:1736` — `_ordine_coda` ripete l'ordine di `elenco_coda` (`modules/sottofondo/__init__.py:1805`, numerazione continua). — riserva (R-1044-4)
- `modules/sottofondo/__init__.py:2339` — il resoconto del mattino esclude i compiti tolti. Il segno TOLTO conta solo su file firmati, quindi non si falsifica da fuori. — ok, ma vedi R-1044-1
- `modules/telegram/bot.py:1191` — ramo /togli: solo da un messaggio nuovo dell'operatore (`_comandi_dal_mittente`), titoli solo con chat «private», `return` prima del turno del modello (mutante ucciso). È nella stessa posizione di /coda. — ok
- `modules/telegram/bot.py:807` — la regex accetta un solo argomento `\S+`. — riserva (R-1044-5)
- `tests/test_unit_sottofondo.py:4206` e `tests/test_unit_telegram_voce.py:1560` — coprono la numerazione fra le due sezioni, la pausa, il resoconto, il gruppo e i casi non dall'operatore (inoltro, altro membro, messaggio modificato). — ok, con mutanti vivi (R-1044-6)

Contesto, file non toccati dal diff:
- `modules/voice/server.py:1422` chiama `da_leggere`;
- `modules/sottofondo/__init__.py:2300` è `frase_finiti`;
- `modules/sottofondo/__init__.py:503` è la docstring di `riprendi_al_boot`.

### Finding
1. **R-1044-1 BASSA** — Un compito nato a voce e tolto con /togli viene poi detto a voce come «Il compito in sottofondo «…» non è riuscito.». Il percorso è `da_leggere` + `frase_finiti`, chiamati dal server voce; l'ho provato con una sonda. Contraddice il «senza avviso» della docstring e l'esclusione dal resoconto fatta nella stessa fetta. Correzione: escludere TOLTO anche in `da_leggere`.
2. **R-1044-2 BASSA** — Il motivo «saltato» col titolo finisce in `logging.warning`. Quindi va in gas_debug.log e su stderr, perché la console scrive da WARNING in su. Nel giro launchd ogni 15 minuti (il caso tipico: Mac rimasto spento) stderr è `~/Library/Logs/gas_sottofondo.log`; l'ho provato con una sonda. Va contro «mai il testo del compito» nel log di launchd e contro la regola dei test del kernel (T132e: nel diario mai il testo del compito). Correzione: titolo solo nell'avviso; nel log e in `errore` bastano l'id e «saltato: ora passata da N ore».
3. **R-1044-3 BASSA** — I numeri scalano più di quanto dice il limite dichiarato.
   - La numerazione è continua, quindi quando parte un compito normale scalano anche i compiti a orario.
   - Anche un compito nuovo arrivato fra /coda e /togli sposta i numeri. Sonda: /coda mostra «2. a orario B», arriva un compito normale C, `/togli 2` toglie C.
   - Nei gruppi la risposta non dice nemmeno quale compito ha tolto.
   Va dichiarato in modo preciso. Possibile correzione: nella risposta del gruppo dire almeno «in coda» oppure «alle HH:MM».
4. **R-1044-4 BASSA** — L'ordine che /togli deve rispettare è definito due volte (`elenco_coda` e `_ordine_coda`). Nessun test ha due compiti a orario messi in fila fuori ordine: il mutante «`_ordine_coda` senza ordinare per ora» è vivo (601/0). Oggi i due ordini coincidono (sonda), ma se divergono si toglie il compito sbagliato. È la stessa lacuna di R-1041-9. Correzione: `elenco_coda` usa `_ordine_coda`, più un test.
5. **R-1044-5 BASSA** — «/togli 2 3» o «/togli 2 e 3» vanno al modello come turno normale. Il modello non ha uno strumento per togliere compiti e potrebbe dire di averlo fatto. Meglio rispondere con l'uso per qualunque testo dopo /togli.
6. **R-1044-6 COSMETICA** — Note minori:
   - mutanti vivi: «vuota» sempre vera (la pausa sparirebbe anche con altri compiti), lock preso e lasciato subito, `<=` sul confine delle 6 ore, `togli` senza `fine`;
   - il `logging.info` di `togli` va perso, perché il logger radice è a WARNING;
   - tre righe vuote prima delle nuove sezioni nei due file di test, e cinque righe di test fra 101 e 105 caratteri;
   - la docstring di `_fila_valida` non nomina il ritardo;
   - /ferma conta i suoi annullati tra i «non riusciti» del mattino, /togli no;
   - la decisione 15 in `reports/stato_progetto.md` è ancora «Da decidere»: va registrato il testo di M1 del 18-12.

### Rischi esplicitamente esclusi
- Comportamento vero sul Mac (bot Telegram e launchd reali, log di launchd effettivo, chat di gruppo vera con `_BOT_USERNAME` letto da Telegram): non riproducibile qui. Per il log ho provato solo che il WARNING va al console handler, quindi su stderr.
- Non ho verificato il comportamento con `fcntl` assente (lock None): è lo stesso schema degli altri punti che prendono il lock.
- La domanda «sì» di un annullo a voce non viene consumata da /togli. Vale già per /coda e /ferma, è fuori dal diff e non l'ho valutata.

### Memoria
Riga #1044 e due lezioni aggiunte in coda a `/home/user/Gas/.claude/agents/memoria_revisore.md`, committate con `scripts/commit_memoria_revisore.sh` (commit fe95c084 su `claude/sottofondo-togli`: HEAD ora è fe95c084, non più 66241072). Il diff staged è intatto (sha256 67a3b812). Sonde e mutanti sono in `/tmp/claude-0/s/503663808920/scratchpad/rev1044_sonde`.

---

Commit 007b62a4 (riserve #1044, bot #518 V-1): review #1045, verdetto integrale:

## VERDETTO: APPROVATO CON RISERVE

Review #1045. Il diff staged sul ramo `claude/sottofondo-togli` (base 14400220, 4 file, +67/−27) ha sha256 e4c7a6d7…, uguale prima e dopo la review. Cartella di lavoro uguale all'indice. Prima della review ho letto CLAUDE.md (sez. 1, 5, 8, 9, 10), `reports/stato_progetto.md` (righe 1-172, intestazione, PR aperte, decisione 15) e la memoria del revisore. I diff li ho applicati solo su una copia dell'indice esportata nella scratchpad, nessun altro worktree.

**Elementi del diff esaminati**
- `modules/sottofondo/__init__.py:1629`: il titolo va solo nella voce di `chiusi`. L'errore e il `logging.warning` portano solo «saltato: ora passata da N ore…» (riga 1616 e seguenti). Rischio esaminato: il titolo che finisce comunque nel log per un'altra strada. Né `_avvisa` (`modules/sottofondo/__init__.py:1876`) né `modules/telegram/avviso.py:179` (contesto) loggano il testo dell'avviso. Il titolo si calcola solo dopo che il compito è stato controllato come testo valido. Esito: ok, R-1044-2 chiusa.
- `modules/sottofondo/__init__.py:2280`: `da_leggere` esclude `errore == TOLTO`. Rischio esaminato: un altro lettore di «ko» che dice ancora «non riuscito». Ho ricontrollato tutti i lettori: il resoconto lo escludeva già (`modules/sottofondo/__init__.py:2349`), `togli` non manda avvisi, la ripresa al boot non riguarda i compiti in attesa. Esito: ok, R-1044-1 chiusa.
- `modules/sottofondo/__init__.py:1804`: `elenco_coda` usa `_ordine_coda`. Rischio esaminato: un ordine diverso fra /coda e /togli. Il sort è stabile, l'uscita è uguale a prima e la fonte ora è unica. Il test `tests/test_unit_sottofondo.py:4241` mette i due compiti a orario fuori ordine. Esito: ok, R-1044-4 chiusa.
- `modules/sottofondo/__init__.py:1781`: nei gruppi la risposta dice «(in coda)» oppure «(a orario, alle …)». Rischio esaminato: esporre qualcosa in più nel gruppo. L'ora la mostrava già /coda nel gruppo. Esito: ok, salvo R-1045-3.
- `modules/sottofondo/__init__.py:1082`: un compito a orario in attesa resta fino a 30 giorni dopo la sua ora. Rischio esaminato: che il compito non venga mai chiuso. In `controlla`, `avvia_prossimo` gira prima di `_pulisci_vecchi`, quindi alla ripartenza il controllo del ritardo lo chiude «ko» con avviso. Il test `tests/test_unit_sottofondo.py:4159` prova i due casi: 31 giorni → cancellato, 2 giorni → resta. Esito: ok, salvo R-1045-1. La V-1 del bot sulla #518 è chiusa.
- `modules/telegram/bot.py:807` e `modules/telegram/bot.py:822`: la regex del comando con `(.*)` e `re.S`, più lo `strip` dell'argomento. Rischio esaminato: un messaggio di un non operatore che ora prende un'altra strada. Il ramo del bot (`modules/telegram/bot.py:1194`) risponde `_COMANDO_SOLO_TUO` invece di passare al modello: è più stretto di prima. Esito: ok, R-1044-5 chiusa, salvo R-1045-2.

**Test sulla copia dell'indice esportata**
- sottofondo + telegram_voce + notte + gate: 1745 passed.
- kernel: 1445 PASS, 0 FAIL.

**Mutanti**
- Uccisi 8 su 9:
  - esclusione di TOLTO tolta da `da_leggere`;
  - `_ordine_coda` senza ordinamento;
  - `elenco_coda` di nuovo con `in_fila`;
  - pulizia a 1 giorno;
  - pulizia senza il limite basso;
  - avviso senza il titolo;
  - gruppo che risponde sempre «(in coda)»;
  - regex di nuovo con `\S+`.
- Vivo: `re.S` tolto (vedi R-1045-2).

**Finding**
1. **R-1045-1 BASSA, da dichiarare nello stato (nessuna modifica al codice richiesta).** Dopo 30 giorni dalla sua ora un compito a orario fermo si cancella ancora in silenzio. Succede se la coda resta in pausa o col registro illeggibile per un mese, oppure col Mac spento per più di 30 giorni e la coda in pausa. Per la coda normale resta aperta R-1030-6 (cancellazione in silenzio dopo `GAS_SOTTOFONDO_GIORNI`).
2. **R-1045-2 COSMETICA.** «/togli» seguito da un a capo o da uno spazio non separabile («/togli\n2», «/togli<NBSP>2») va ancora al modello: la promessa «qualunque testo risponde con l'uso» non è piena. Nessun test su più righe: il mutante «`re.S` tolto» sopravvive.
3. **R-1045-3 COSMETICA.**
   - La docstring di `togli` elenca come cause dei numeri che si spostano «partito» e «nuovo», ma non la chiusura in rivalida tra /coda e /togli.
   - Nei gruppi «(in coda)» non dice quale compito, fra più compiti normali, è stato tolto.
   - Un file manomesso con un'ora fuori scala viene già segnato «ko», ma la risposta dice «Compito non tolto dalla coda». L'ho provato: `time.localtime` va in overflow nella risposta, che si costruisce dopo la scrittura dentro lo stesso try.
4. **R-1045-4 COSMETICA.**
   - Due righe aggiunte superano i 100 caratteri: `modules/sottofondo/__init__.py:1754` (154) e `tests/test_unit_sottofondo.py:4249` (106), proprio nella correzione che toccava R-1044-6.
   - Riga vuota in più a fine di `tests/test_unit_sottofondo.py`.
   - La docstring di `_pulisci_vecchi` non nomina l'eccezione dei compiti a orario.
   - `ORIZZONTE_GIORNI_TETTO` è riusata con un altro significato: conservazione dopo l'ora, non più orizzonte in avanti.

Restano da R-1044-6 le parti non toccate: `logging.info` di `togli` perso (radice a WARNING), /ferma contato tra i «non riusciti» del mattino, decisione 15 ancora «Da decidere» nello stato (riga 125, da aggiornare).

**Rischi esclusi (non verificati)**
- Comportamento vero sul Mac: Telegram reale, launchd ogni 15 minuti, coda in pausa per giorni. Non riproducibile qui: ho usato solo test e prove con l'orologio vero.
- Corse fra /togli e una partenza concorrente: il lock è invariato rispetto alla #1044, dove l'avevo verificato. Nessuno stress test multiprocesso nuovo.

**Memoria:** riga #1045 e una lezione nuova aggiunte in `/home/user/Gas/.claude/agents/memoria_revisore.md`, committate con `scripts/commit_memoria_revisore.sh` (cce2b9ab). L'indice staged è rimasto intatto, stesso sha256. Attenzione: HEAD ora è cce2b9ab, non più 14400220.

Commit deb23a58 — merge di main (#520-#527), review #1062 (verdetto integrale):

## VERDETTO: APPROVATO CON RISERVE

Review #1062: merge staged di origin/main e1388d9b (main dopo la #527) dentro `claude/sottofondo-togli` 0784b7bc (PR #519, che contiene la #518).

Prima della review ho letto CLAUDE.md, `reports/stato_progetto.md` e la memoria (le lezioni sui merge alle righe 2246, 2273, 2501, 2575). Ho controllato via API: main e il ramo sono fermi a e1388d9b e 0784b7bc; #518 e #519 sono aperte; #524 (1bec0e71) e #527 (e1388d9b) sono mergiate; #526 è aperta.

**Motore: l'unione è giusta**
- Nessun file del motore è stato toccato da tutti e due i lati.
- I file arrivati da main sono uguali, byte per byte, a quelli di e1388d9b: `modules/voice/`, `modules/crm/scrittore.py`, `tools/ingest_knowledge.py`, `tests/conftest.py`, i test di crm, ingest e voice_server.
- I file del ramo sono uguali a HEAD: `gas.py`, `modules/sottofondo/`, `modules/notte/notte.py`, `modules/telegram/bot.py`, il plist, i 4 test.
- Il codice del ramo è proprio il diff approvato nella review #1045: sha256 e4c7a6d7 di `git diff cce2b9ab 007b62a4`. Il commit 0784b7bc tocca solo `reports/`.
- Nessun marcatore di conflitto (`git grep` sull'indice). Tutti i file Python compilano.
- Le due righe vuote in fondo segnalate da `--check` arrivano da main, non dal merge.

**Elementi esaminati**
- `modules/voice/buongiorno.py:81` — legge `sottofondo.resoconto()` — rischio: la #518/#519 ne cambia le chiavi (`in_fila` senza i compiti a orario, `a_orario` nuova, `in_pausa` su tutti i compiti firmati, `ko` senza i compiti tolti con /togli) — ok. Prova sull'indice esportato:
  - con un compito a orario: «Buongiorno. A orario: 1.»;
  - più uno in coda: «Buongiorno. In coda: 1. A orario: 1.»;
  - dopo /togli: il compito non è contato e non è da leggere a voce.
- `modules/voice/buongiorno.py:131` — riga «A orario: N», scritta su main prima della #518 (lì era codice morto) — rischio: senso diverso da quello della notte, oppure conto doppio con la coda — ok. Ora i due conti sono separati, come nella notte (`modules/sottofondo/__init__.py:2365`, contesto).
- `modules/voice/server.py:1443` — passa al buongiorno, come `annunciati`, i compiti di `da_leggere` — rischio: togliere dal conto un compito tolto con /togli che il conto non comprende — ok. Quel compito è escluso in tutti e due i punti (`modules/sottofondo/__init__.py:2280` e `modules/sottofondo/__init__.py:2349`, contesto). Prova: un ko annunciato dà frase vuota; senza annunciati la frase dice «1 non riuscito».
- `tests/test_unit_voice_server.py:4390` — test di «A orario» con un `resoconto` finto — rischio: dopo il merge nessun test prova i due lati insieme — riserva R-1062-3.
- `reports/stato_progetto.md:4`, `reports/stato_progetto.md:103`, `reports/stato_progetto.md:105`, `reports/stato_progetto.md:252` — riserve R-1062-1 e R-1062-2.

**Report: nessuna riga persa, salvo l'intestazione**
- Memoria: 2538 + 16 + 28 = 2582 righe. #1062 non è usato su nessun ramo remoto.
- Bacheca: 71 + 2 + 1 righe.
- Stato: ogni #N e ogni R-xxx dei due lati c'è ancora, sezione per sezione.
- La riga «Pull e riavvii» è quella di main con in coda le frasi del ramo: verificato parola per parola.

**Test**
- Suite della voce (server e contesto) sull'indice esportato: 345 passed.
- Dal tuo log: kernel 1445 PASS e 0 FAIL, pytest 2040 passed.

**Riserve**
- **R-1062-1 BASSA.** Lo stato preso da main è vecchio:
  - la #524 (1bec0e71) è ancora tra le PR aperte (riga 105);
  - la #527 (e1388d9b) è segnata «PR aperta» (riga 252); è proprio la V-1 BASSA del bot sulla #527, che resta aperta;
  - mancano i finding del bot sulla #527 (pullrequestreview-6419741769, V-1..V-4), della verifica esterna sulla #527 (issuecomment-7856441490, V-1..V-6) e del bot sulla #524 su 54b1a305 (pullrequestreview-6419070721, V-1 e V-2 cosmetiche);
  - la #526 aperta non è elencata.
  
  Da sistemare nel fine-task. La #524 e la #527 toccano solo `tools/` e `knowledge/`: basta il pull, nessun riavvio.
- **R-1062-2 COSMETICA.** L'intestazione (riga 4) ha perso due voci del ramo: «PR #519, /togli e ritardo massimo… decisione 15» e «#517 mergiata…; PR #518, compiti a orario». Inoltre la riga della #518 tra le PR aperte (riga 103), presa dal ramo, dice ancora «serve il secondo passaggio di M1», che è già fatto con esito OK. La riga corta di main diceva invece «serve il mergia dell'operatore»: va aggiornata col «Mergia tutte».
- **R-1062-3 COSMETICA.** Manca un test che porti un compito a orario vero e uno tolto con /togli fino a `buongiorno.frase`. La sonda dice che funziona; un test lo fisserebbe.

**Cosa non ho verificato**
- I servizi sul Mac (pull e riavvii): da qui non sono raggiungibili.
- La suite del kernel e le altre suite non le ho rilanciate io: mi fido del tuo log, che è solo la coda dell'uscita.
- Non ho rifatto la review del contenuto delle PR #520-#527: già rivisto nelle review #1046-#1061, e i file sono uguali a main.
- Le citazioni `file:riga` vecchie dello stato (es. `gas.py:7959`) erano già nella base, quindi non vengono da questo merge.

**Memoria**
Ho aggiunto in coda a `/home/user/Gas/.claude/agents/memoria_revisore.md` la riga #1062 e 2 lezioni (3 righe). Non è committata e non è nell'indice. Se la metti nell'indice prima di `segna_review_ok.sh`, l'hash del diff cambia: lancia lo script sull'indice di adesso, oppure includila sapendolo.

Lo script della sonda è in `/tmp/claude-0/s/503663808920/scratchpad/rev1062_sonde/sonda_bg.py`; la copia esportata dell'indice l'ho cancellata.

Commit a4926571 — merge di main (#503), review #1063 (verdetto integrale):

## VERDETTO: APPROVATO CON RISERVE

Review #1063: merge staged di origin/main 61c650b3 (la #503) in claude/sottofondo-togli d5f92b57 (la #519, che contiene la #518). Il punto da cui partono i due lati è e1388d9b.

L'impronta sha256 del diff staged è 2c1b4d0b contro HEAD e 89da5ff3 contro MERGE_HEAD. Era la stessa prima e dopo la review, e i file sul disco erano uguali all'indice. Ho letto prima CLAUDE.md, lo stato del progetto e la mia memoria.

**Elementi del diff esaminati**

1. `modules/telegram/bot.py:906`: `comando_togli` del ramo. Il rischio era che l'unione automatica ne perdesse dei pezzi o li mettesse in mezzo al codice della #503. Ho rifatto l'unione a tre (`git merge-file`) e il risultato è identico byte per byte all'indice. I cambi di main (righe 32, 635-760 e il docstring a 1848) e quelli del ramo (900-922 e 1288-1298) stanno in zone diverse. Sono applicati identici: il diff dell'indice contro HEAD coincide con il diff di main, e quello contro MERGE_HEAD coincide con il diff del ramo. **ok**
2. `modules/telegram/bot.py:1288`: il ramo `/togli` nel gestore degli update. Il rischio era un ordine sbagliato dei rami o un controllo sul mittente perso. L'ordine è quello di HEAD: giro, /clear, /coda, /togli, /fida, poi annulla e merge. Il ramo vale solo per un messaggio nuovo dell'operatore (`_COMANDO_SOLO_TUO`, riga 1445). Il messaggio d'uso sta in `modules/sottofondo/__init__.py:1748`, uguale a HEAD. La #503 non tocca né `_handle_update` né l'elenco dei comandi, e nel codice non esiste un elenco `setMyCommands`. **ok**
3. `modules/telegram/bot.py:700`: `run_bot` della #503, che prende il lucchetto e tratta il SIGTERM come un Ctrl-C. Il rischio era che il codice nuovo del ramo catturasse `BaseException` e così inghiottisse l'interruzione al SIGTERM. Nelle aggiunte del ramo a gas.py e a modules/ non c'è nessun `except BaseException`, `except:` nudo o gestione di segnali. `sottofondo.togli` cattura solo `Exception` e libera il lucchetto della coda in un `finally`. Il lucchetto del bot (`.gas_telegram.lock`, riga 637) è un file diverso da quello della coda (`.lock` dentro la cartella della coda). `gas.py:8917` passa ancora il codice d'uscita con `sys.exit(run_bot())`, quindi l'uscita 3 resta. **ok**
4. `.claude/perimetro_review.txt:40`, `.github/workflows/ci.yml:139`, `.gitignore:84`, i file `scripts/telegram/*` e `tests/test_unit_telegram_servizio.py`. Il rischio era una differenza da main. `git diff --cached --quiet MERGE_HEAD` non trova differenze su tutti e otto i file, e anche i permessi dei file sono uguali. Il motore di main è uguale alla testa della #503 (adf232b4), già revisionata nelle review #1035-S-merge e #1036-S. I file che tocca solo il ramo (gas.py, notte, sottofondo, il plist della coda, i test, bacheca, handoff, ultimo_report, diff_sessione) sono uguali a HEAD. **ok**
5. `.claude/agents/memoria_revisore.md:2493`: la memoria del revisore. Il rischio era perdere righe di uno dei due lati. Mancano 0 righe di HEAD e 0 di MERGE_HEAD, e non c'è nessuna riga estranea. Niente marcatori di conflitto, né qui né nello stato. **ok**
6. `reports/stato_progetto.md:4`: l'intestazione. Il rischio era perdere le voci «prima: …» del ramo. C'è una sola riga «Ultimo aggiornamento»: 50 voci di HEAD, tutte presenti, più la voce della #503. Il paragrafo «Elenco controllato su GitHub…» tolto da main era identico tra il punto di partenza e HEAD: toglierlo è corretto. La riga `claude/voce-tls-riprova` è tolta, e #518, #519 e #524 (mergiata) restano del ramo. **ok**
7. `reports/stato_progetto.md:143`: c'è una riga vecchia, «Il ramo `claude/voce-sigterm-client` (aperto, PR #504) chiude…». Accanto, alla riga 144, c'è la versione nuova, «La #504 … mergiata il 18-12 … ha chiuso». Ci sono anche due righe sulla #504 con testo diverso (142 e 145). Le ha portate dentro main stesso il merge della #503, non questa risoluzione. **riserva**

**Riserve**
- **R-1063-1 COSMETICA**: a `reports/stato_progetto.md:143` va tolta la riga vecchia della #499/#501. Va deciso se le righe 142 e 145 sulla #504 servono tutte e due. C'è anche una doppia riga vuota sotto «## PR aperte», presa da main. Da sistemare nel fine-task.
- **R-1063-2 BASSA**: a `reports/stato_progetto.md:100` la #503 è ancora tra le «PR aperte», ma è mergiata (61c650b3). Il fine-task deve spostarla tra le mergiate con lo SHA e con i finding presi dall'API. Vale lo stesso controllo per #510 e #526.
- **R-1063-3 COSMETICA**: le righe corte di main su #518 e #519 dicevano «verifica-bot neutral (tocca `scripts/`)». Le righe dettagliate del ramo, che sono state tenute, non lo dicono. Il «Mergia tutte» dell'operatore copre la decisione, ma il fatto si è perso.

**Test**
- Ho rilanciato servizio, voce, sottofondo e notte sull'indice: 928 passati.
- Il file `/tmp/claude-0/s/503663808920/scratchpad/test519b.txt` riporta per il kernel 1445 PASS e 0 FAIL, più gli stessi 928 passati.

**Rischio escluso (non verificato)**
- Il comportamento di launchd sul Mac vero (lucchetto, SIGTERM, uscita 3 con KeepAlive) e di `/togli` con il bot come servizio: non si può riprodurre qui.
- La CI sul commit di merge: il commit non esiste ancora.
- Il kernel non l'ho rilanciato io: ho preso l'esito dal tuo file.
- Lo stato vero su GitHub delle PR elencate come aperte: non l'ho controllato con l'API.

**Memoria**: ho scritto in coda a `/home/user/Gas/.claude/agents/memoria_revisore.md` la riga `#1063 — 2026-12-19 — APPROVATO CON RISERVE — …` e una lezione nuova: cercare le voci doppie con lo stesso numero di PR nello stato. NON l'ho committata e NON ho lanciato `commit_memoria_revisore.sh`, perché il merge è in corso. Il file è modificato solo sul disco, non nell'indice. Se fai `git add`, l'impronta del diff staged non sarà più 2c1b4d0b, quindi rigenera il marcatore con `segna_review_ok.sh` sul diff finale.

## §5 DELTA TEST DEL MOTORE

- Dopo il merge della #503 (19-12): kernel `=== RIEPILOGO: 1445 PASS, 0 FAIL ===`; voce Telegram + servizio Telegram + sottofondo + notte `928 passed in 14.97s`.
- Dopo il merge di main fino alla #527 (19-12), sul codice unito: suite del kernel `=== RIEPILOGO: 1445 PASS, 0 FAIL ===`; sottofondo + notte + voce Telegram + CRM + ingest + cancello `2040 passed in 80.53s`; voce server + contesto 345 passed (revisore #1062).

- Kernel (`tests/test_unit_kernel.py`, script): 1438 → 1445 PASS, 0 FAIL (T132a-g della #518; questa fetta non tocca `gas.py`, rilanciato a ogni commit).
- `tests/test_unit_sottofondo.py`: test dei compiti a orario (#518) e 6 nuovi di questa fetta (ritardo, /togli, lock, ordine, voce, pulizia aggiornata).
- `tests/test_unit_telegram_voce.py`: comando /togli (riconoscimento, solo dall'operatore, gruppi).
- sottofondo + Telegram voce + notte + cancello: 1722 (testa della #518) → 1745 passed.
- Nessun FAIL.

## §6 STATO CI

Run del branch `claude/sottofondo-togli` alla scrittura (`gh api …/actions/runs?branch=claude/sottofondo-togli`):

```
50417426460 verifica-bot d5f92b57 completed success
50417424196 CI d5f92b57 completed success
50368351240 verifica-bot 007b62a4 completed success
```

Mappatura commit→run:
- d5f92b57 (fine-task del primo aggiornamento): CI e bot completati (check `verifica-bot` neutral, la PR tocca `scripts/`); superata dal merge della #503.
- a4926571 (merge della #503), deb23a58 (merge fino alla #527) e il commit di fine-task di questo giro: run non ancora disponibile alla scrittura dell'handoff.
- Commit precedenti della #518/#519: testati sulle teste dei loro giri (vedi la storia degli handoff).

## §7 RISERVE APERTE

- R-1063-1 COSMETICA: righe doppie su #499/#501/#504 nello stato, portate da main col merge della #503.
- Bot su d5f92b57 V-1 BASSA: `riprendi_al_boot` gira ogni 15 minuti e, con la coda in pausa e un compito a orario scaduto, controlla forte e rete a ogni giro (fino a 30 giorni); fix proposto: `fila = not aperto and not _in_pausa(root) and any(...)`, con un test.

- R-1062-2 COSMETICA: intestazione dello stato e riga della #518 (sistemate in questo fine-task); R-1062-3 COSMETICA: manca un test che porti un compito a orario vero e uno tolto con /togli fino a `buongiorno.frase` (la sonda del revisore dice che funziona).

- R-1045-1 BASSA: dopo 30 giorni dalla sua ora un compito a orario fermo si cancella ancora in silenzio.
- R-1045-2/3/4 COSMETICHE: «/togli» con a capo, docstring e risposte di `togli`, righe lunghe.
- Secondo passaggio di M1 sulla #518: (2) BASSA conservazione fino a 30 giorni, (3) BASSA tetto del forte di un altro giorno non controllato all'accodamento, (4)/(5) COSMETICHE.
- Bot #518 V-2 COSMETICA: frasi «all'avvio» nel giro ogni 15 minuti.
- Dalla #518: R-1041-6/7/8/9, R-1042-5, R-1043-1/2 (vedi l'handoff della #518 e lo stato).
- Chiuse qui: decisione 15 (a, b), bot #518 V-1, R-1044-1/2/3/4/5, (1) del secondo passaggio di M1 sulla #518.

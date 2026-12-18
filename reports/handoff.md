# HANDOFF — Dossier di fine sessione

**Sessione:** 2026-12-18 — compiti a orario («domani alle 8 fai X»; prossimo passo di autonomia approvato da M1; sotto-chat di M1)

---

## §0 DECISIONI UMANE RICHIESTE

1. Merge della PR #518 (https://github.com/Gasss23/Gas/pull/518) secondo CLAUDE.md §10 (numero e URL dalla risposta di `gh api repos/Gasss23/Gas/pulls`, POST del 18-12). Tocca la firma del compito in coda: serve il secondo passaggio di M1.
2. Dopo il merge, sul Mac: `git pull` in `~/Gas`, SUBITO il riavvio di bot Telegram e server voce, poi `launchctl list | grep com.gas.sottofondo`: installare (se non c'è) o ricaricare il servizio della coda col giro ogni 15 minuti, come nel commento del plist.
3. Da decidere (M1 o operatore): tetto al ritardo di un compito a orario e rimozione di un solo compito (decisione 15 in reports/stato_progetto.md).

---

## §1 SCOPE & ESITO FETTE

- **Fetta 1 — compiti a orario: «alle» in `in_sottofondo`, ora firmata, contaminazione all'accodamento, tetto e orizzonte, /coda con l'ora, conteggio nel mattino**: `FATTA`
- **Fetta 2 — partenza senza messaggi: giro ogni 15 minuti del servizio launchd della coda**: `FATTA`
- **Fetta 3 — riserve #1041 (notifiche all'accodamento, test, dichiarazioni) e #1042 (falso rosso notturno, tetto del forte per oggi, valore degli avvisi promessi, cosmetiche)**: `FATTA`
- **R-1041-5/6/7/8/9, R-1042-5, R-1043-1/2**: `DEFERITA — basse e cosmetiche o decisioni (decisione 15, server, Mac), nello stato`

---

## §2 GIT DIFF --STAT (sessione)

BASE = 87a7faab (main dopo il merge della #517; il ramo nasceva sulla #517 ed è stato riallineato con rebase).

```
 .claude/agents/memoria_revisore.md          |  11 +++++++++++
 gas.py                                      |  84 ++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++----------
 modules/notte/notte.py                      |  11 +++++++----
 modules/sottofondo/__init__.py              | 208 ++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++------------------------------
 reports/bacheca.md                          |   1 +
 reports/diff_sessione.md                    |  17 ++++++++++-------
 reports/handoff.md                          | n/d
 reports/stato_progetto.md                   |  10 +++++++---
 reports/ultimo_report.md                    |  23 ++++++++++-------------
 scripts/sottofondo/com.gas.sottofondo.plist |  15 ++++++++++++++-
 tests/test_unit_kernel.py                   | 127 +++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++
 tests/test_unit_notte.py                    |  22 ++++++++++++++++++++--
 tests/test_unit_sottofondo.py               | 183 +++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++
```

NB: la riga di `reports/handoff.md` porta `n/d` (il suo conteggio non è misurabile mentre si scrive) e la riga di totale è tolta (regola «n/d», decisione dell'operatore del 2026-10-24).

## §3 GIT LOG --ONELINE (sessione)

```
1ef3ac0d sottofondo: compiti a orario, tetto del forte per oggi e test senza falso rosso notturno
2e349096 chore(revisore): memoria review #1043 — APPROVATO CON RISERVE
7cdb1d7d sottofondo: compiti a orario, notifiche all'accodamento e test mancanti
6949183f chore(revisore): memoria review #1042 — APPROVATO CON RISERVE
0a2ae941 sottofondo: compiti a orario («domani alle 8 fai X»)
18f45b41 chore(revisore): memoria review #1041 — APPROVATO CON RISERVE
```

NB: il commit di fine-task che contiene questo file non compare in questo log, per costruzione. Prima del rebase su 87a7faab (merge della #517, senza conflitti) i commit erano 5ea9c5bf (= 0a2ae941), ec01bc94 (= 7cdb1d7d), 3° commit di codice (= 1ef3ac0d) e le memorie 71253538, bf99d140, c7453d92: i verdetti citano quegli SHA. Le righe citate valgono al commit revisionato: i due commit di correzione hanno spostato di qualche riga il codice di `gas.py` e di `modules/sottofondo/__init__.py`.

## §4 VERDETTO DEL REVISORE (per commit motore)

Commit 0a2ae941 (= 5ea9c5bf, compiti a orario): review #1041, verdetto integrale:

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

Commit 7cdb1d7d (= ec01bc94, riserve #1041): review #1042, verdetto integrale:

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

Commit 1ef3ac0d (riserve #1042): review #1043, verdetto integrale:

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

## §5 DELTA TEST DEL MOTORE

- Kernel (`tests/test_unit_kernel.py`, script): 1438 → 1445 PASS, 0 FAIL (T132a-g nuovi, con round-trip agentico T132f).
- `tests/test_unit_sottofondo.py`: 13 test nuovi dei compiti a orario (firma, limiti, partenza e ordine, ora rovinata, /coda, avvisi promessi, pulizia, timer, filtro dentro il lock, tetti separati, scaduto, notifiche, plist).
- `tests/test_unit_notte.py`: conteggio `a_orario`, righe del mattino, pausa con soli compiti a orario.
- notte + sottofondo + Telegram voce + cancello: 1708 → 1722 passed; con la suite degli hook 1932 passed (primo commit).
- Mutanti miei: 10 su 11 fermati sul primo commit, poi il test dell'ordine rafforzato (11 su 11 con quello equivalente segnalato dal revisore come non equivalente, coperto nel secondo commit).
- Nessun FAIL.

## §6 STATO CI

- 18f45b41 … 1ef3ac0d: pushati insieme per aprire la PR; run del push non ancora disponibile alla scrittura dell'handoff; i commit intermedi non avranno una run propria.
- Commit di fine-task che contiene questo file: run non ancora disponibile alla scrittura dell'handoff.
- verifica-bot: parte con l'etichetta `verifica`, messa dopo questo commit.

## §7 RISERVE APERTE

- R-1041-5 BASSA: nessun tetto al ritardo; non si toglie un solo compito a orario (decisione 15).
- R-1041-6 BASSA: sul server il servizio systemd è solo all'avvio (da fare all'acquisto, con attenzione a `RemainAfterExit`).
- R-1041-7 BASSA: `com.gas.sottofondo` da verificare o installare sul Mac (senza, un compito a orario parte solo al primo messaggio dopo la sua ora).
- R-1041-8 BASSA: dopo il pull riavviare SUBITO bot e server voce (un processo vecchio chiude i compiti a orario come «non firmato»).
- R-1041-9 COSMETICA: orizzonte fisso nella descrizione dello strumento, ritardo fino a 15 minuti non detto, log che non ruota, /coda non ordinata per ora (mutante vivo), mutanti equivalenti.
- R-1042-5 COSMETICA: mutanti vivi minori.
- R-1043-1 COSMETICA: due righe oltre i 100 caratteri.
- R-1043-2 COSMETICA: mezzanotte esatta non provata; `_o132g4` assente dal dettaglio di T132g.
- Chiuse: R-1041-1/2/3/4, R-1042-1/2/3/4.

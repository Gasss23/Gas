# HANDOFF — Dossier di fine sessione

**Sessione:** 2026-12-18 — /fida da Telegram e contaminazione per sessione (sotto-chat di M1)

---

## §0 DECISIONI UMANE RICHIESTE

1. Merge della PR #508 (https://github.com/Gasss23/Gas/pull/508) secondo CLAUDE.md §10 (numero e URL da `gh api repos/Gasss23/Gas/pulls`, POST del 18-12).
2. Fetta di sicurezza (cancello, firma): prima del merge serve il secondo passaggio di M1.
3. Dopo il merge, sul Mac: `git pull` in `~/Gas`, riavvio del bot Telegram e del server voce (vedi «Pull e riavvii» in `reports/stato_progetto.md`).

---

## §1 SCOPE & ESITO FETTE

- **Fetta 1 — /fida da Telegram (R-1017-1, decisione di M1: conferma coi bottoni Approva/Rifiuta e la firma)**: `FATTA`
- **Fetta 2 — Riserve (1)-(3) del secondo passaggio di M1 sulla #505 (contaminazione per sessione, segno legato alla storia, segno sul riepilogo)**: `FATTA`
- **Fetta 3 — Cambi di M1 del 18-12 (messaggio modificato dall'operatore solo finestra; avviso una volta)**: `FATTA`
- **Fetta 4 — Riserve R-1021-1..4 del revisore (avviso anche sui turni in errore, test, commenti)**: `FATTA`
- **Bot #505 V-1 e verifica esterna #505 V-2 (test della ricarica e della compressione)**: `FATTA`
- **Riallineamento a main (#505, #504, #506)**: `FATTA` (merge c0227dc2 e bd5e4647)
- **Fetta 5 — Secondo passaggio di sicurezza di M1 sulla #508: (1) MEDIA chiave nel diario, (2) BASSA chiave e scheda nella storia**: `FATTA` (bb20ac0f)
- **Secondo passaggio di M1, (3)-(5) e riserve di bot e verifica esterna su 64bd157a**: `DEFERITA — basse e cosmetiche, tracciate in reports/stato_progetto.md`
- **Falso rosso di `scripts/bot_esito.py`**: `DEFERITA — fetta a parte dopo questa (indicazione di M1); macchina del bot, merge deciso dall'operatore`

---

## §2 GIT DIFF --STAT (sessione)

BASE = 70ce3b92 (merge-base con main dopo il merge della #506 nel ramo).

```
 .claude/agents/memoria_revisore.md |  15 ++++++++++++++
 gas.py                             | 250 ++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++---------------------------------
 modules/gate/gate.py               |   4 ++++
 modules/telegram/bot.py            |  65 +++++++++++++++++++++++++++++++++++++++++++++++++++--------
 reports/bacheca.md                 |   1 +
 reports/diff_sessione.md           |  20 ++++++++++--------
 reports/handoff.md                 | n/d
 reports/stato_progetto.md          |  18 ++++++++++-------
 reports/ultimo_report.md           |  44 +++++++++++++++++++++++++++-------------
 tests/test_unit_kernel.py          | 229 ++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++
 tests/test_unit_notte.py           |   4 +++-
 tests/test_unit_telegram_voce.py   |  97 ++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++
```

NB: la riga di `reports/handoff.md` porta `n/d` (il suo conteggio non è misurabile mentre si scrive) e la riga di totale è tolta (regola «n/d», decisione dell'operatore del 2026-10-24).

## §3 GIT LOG --ONELINE (sessione)

```
653f070a chore(revisore): memoria review #1028 — APPROVATO CON RISERVE
bb20ac0f fix(fida): chiave e scheda del lead fuori da diario e storia (secondo passaggio di M1 sulla #508)
64bd157a docs(fine-task): handoff con log e CI aggiornati, PR #508
437efd62 docs(fine-task): verdetto #1020 riemesso per il gate B, PR #508
c3cc4eaf docs(fine-task): report della fetta /fida da Telegram e contaminazione per sessione, PR #508
bd5e4647 Merge origin/main (70ce3b92: #506 riserve basse SIGTERM nei client voce) in claude/fida-da-telegram
3740fdfd chore(revisore): memoria review #1022 — APPROVATO CON RISERVE
58afb675 fix(contaminazione): avviso della sessione anche sui turni in errore, riserve #1021
8b4b29a6 chore(revisore): memoria review #1021 — APPROVATO CON RISERVE
9c084382 feat(contaminazione): messaggio modificato dall'operatore solo finestra, avviso una volta
769b162b chore(revisore): memoria review #1020 — APPROVATO CON RISERVE
c0227dc2 Merge origin/main (1f654e1b: #505, #504 SIGTERM nei client voce) in claude/fida-da-telegram
d4505ae4 chore(revisore): memoria review #1019 — APPROVATO CON RISERVE
6f2f1b06 feat(fida): lead «non fidato» confermato da Telegram con /fida e la firma; contaminazione per sessione dai messaggi di un non operatore
```

NB: il commit di fine-task che contiene questo file non compare in questo log, per costruzione.

## §4 VERDETTO DEL REVISORE (per commit motore)

Commit 6f2f1b06 (`gas.py`, `modules/gate/gate.py`, `modules/telegram/bot.py`, test): review #1019, verdetto integrale:

## VERDETTO: APPROVATO CON RISERVE

Review #1019. Diff staged in `/home/user/Gas`, ramo `claude/fida-da-telegram` sopra b67b314f: 5 file, +330/−5. Lo sha256 del diff (3645cc6f…) è identico alla copia `/tmp/claude-0/s/503663808920/staged1019.diff`, e il working tree coincide con l'indice. Ho fatto le letture obbligatorie: CLAUDE.md, le voci di `reports/stato_progetto.md` su R-1017-1 e sulla prova M1, le lezioni della memoria su firma, cancello e segni.

**Elementi del diff esaminati**
- `gas.py:6945` — `_fida_dal_modello` forza DENY per nome esatto prima del cancello. Rischio: il modello che chiede da sé di rendere fidato un lead, o che crea la richiesta di firma. Anche `gate_classify` confronta il nome esatto (`modules/gate/gate.py:802`), e i soli chiamanti di `_parcheggia_e_notifica` sono il loop e /fida. Mutante «DENY tolto» ucciso da T130e (`tests/test_unit_kernel.py:16863`): senza la riga nasce una pending. — ok
- `gas.py:6454` — `execute_tool_call("fida_contatto")` senza `firmata` è negato; `firmata=True` arriva solo da `applica_firma` (`gas.py:4743`, che ricontrolla il cancello). `_fida_contatto_firmato` non dipende dallo stato del turno, quindi funziona anche sul kernel del bot. Mutante ucciso da T130d. — ok
- `modules/gate/gate.py:93` — `fida_contatto` messo IRREVERSIBLE. Rischio: allargare il cancello. Lo strumento non è in tools_schema, la firma a voce resta limitata ad `avvisa_operatore` (`modules/gate/gate.py:904`), e togliendolo dalla lista `applica_firma` lo nega (mutante ucciso da T130b/c). — ok
- `gas.py:4176` e `gas.py:4217` — la scheda viene salvata con `json.dumps` e poi confrontata con `atteso` (`modules/memory/store.py:1355`). Rischio: tipi diversi dopo il passaggio JSON. La mia sonda: colonne solo int/str/None, nessuna REAL, il passaggio JSON restituisce la stessa scheda. Lead cambiato o fuso con un altro → niente fiducia. Mutante «senza atteso» ucciso da T130c. — ok
- `gas.py:4498` con `modules/telegram/bot.py:327` — il testo della richiesta di firma (read-back). Rischio: ingannare l'operatore. Nella sonda gli a capo e i `\r` dei campi restano scritti nella forma JSON e non diventano righe vere; U+2028 e U+202E diventano `<U+…>`; la chiave nell'«Azione» passa da `rendi_visibili(a_capo=False)`. Una scheda oltre il limite di Telegram viene revocata e l'operatore riceve il diniego. Due /fida uguali danno lo stesso ID senza un secondo invio. Il tetto di 5 pending è condiviso con le richieste del modello. — ok
- `modules/telegram/bot.py:1127` — /fida vale solo da un messaggio nuovo e dal mittente ammesso non inoltrato. Mutanti uccisi: senza controllo del mittente (3 test), senza «messaggio nuovo» (1), senza filtro `@AltroBot` (1). — ok
- `gas.py:6803` — contaminazione estesa a tutta la sessione con `_ha_non_operatore(self.history)`. Mutante ucciso da T105g7 (`tests/test_unit_kernel.py:13351`), che non è vacuo: il testo «richiesta di firma» esiste solo nel ramo del parcheggio. Gli effetti però non sono ancora dichiarati. — riserva R-1019-1
- `gas.py:2468` — alla compressione il segno passa al riepilogo. Mutante ucciso da T72g2 (`tests/test_unit_kernel.py:5537`). Il segno si toglie prima dei provider (`_senza_segni_interni`). — ok
- `gas.py:6634` — riserva 2: il segno ora si mette senza la guardia `_turno_sottofondo`. Il mutante con la vecchia guardia sopravvive (1428/0), ma è equivalente: solo il bot passa `mittente_operatore=False`, e lì in_sottofondo è sempre offerto. Il cambio va comunque verso il lato più chiuso. — ok, da dichiarare
- Contesto: `gas.py:4635` (`_storia_esito_firma`) scrive in storia la chiamata a `fida_contatto` con la scheda firmata. Ho verificato con una sonda (`GAS_SOLO_OPUS=0`, anche con chiave e nome che contengono virgolette) che `_finestra_ha_dati_lead` la lascia solo al forte. Quel blocco non contamina la finestra, ed è coerente: l'operatore ha appena dichiarato fidato il lead. — ok

**Riserve**
- **R-1019-1 BASSA**: gli effetti della contaminazione per sessione (voluta da M1) vanno scritti in stato e handoff prima del fine-task:
  - (a) fino a /clear vanno alla firma write_file, avvisa_operatore, in_sottofondo, richiedi_sviluppo e manutenzione;
  - (b) ogni lead scritto nella sessione resta segnato «non fidato» anche dopo, e va confermato con /fida uno per uno;
  - (c) ogni compressione riporta avanti il segno;
  - (d) lo ereditano il processo in sottofondo, il terminale e, dopo l'unione delle storie (`_unisci_storia_altrui`), anche la voce;
  - (e) le righe di diario finiscono nel pin senza dettagli;
  - (f) basta un messaggio modificato dall'operatore stesso.

  R-1017-1 quindi va aggiornata, non chiusa.
- **R-1019-2 COSMETICA**:
  - /fida (`modules/telegram/bot.py:1125`) sta prima della gestione delle conferme (`modules/telegram/bot.py:1147`), quindi non consuma il «sì» di un annullo in attesa. C'è il precedente di /clear e /notte.
  - Con una chiave oltre 500 caratteri risponde «Uso: …», che non spiega il motivo.
  - Quando la scheda è troppo grande, la revoca non dice di usare `gas fida-contatto` dal terminale.
- **R-1019-3 COSMETICA**: l'esito di `fida_contatto` nel diario passa da `_esito_sintetico`, quindi contiene la chiave, mentre per `salva_contatto` la regola F-diario-args tiene solo l'esito. Pin e pin anonimo non la mostrano: nessuna fuga, solo un'incoerenza. Si allinea aggiungendolo al ramo di `_esito_diario` in `gas.py:3420`.
- Nota per M1 (non è un finding): i bottoni sono quelli standard Approva/Rifiuta. La firma a voce («Procedi/Annulla») resta esclusa di proposito.

**Esiti rieseguiti da me, sull'indice esportato**
- Kernel: 1428 PASS, 0 FAIL.
- pytest telegram_voce + sottofondo + notte + gate: 1613 passed.
- cassetta + avvisa_operatore + crm + voice_server + server: 849 passed. I 2 FAIL di cassetta dipendono dall'export, che non è un repo git: rilanciati nel repo passano.

**Rischi esclusi (non verificati)**
- Telegram vero (bottoni reali, invio e lunghezza del read-back): non si riproduce in sviluppo.
- Contaminazione tra processi veri (bot, voce e sottofondo insieme): l'ho verificata solo leggendo `_unisci_storia_altrui` e con T105g8, non con processi reali.
- Suite completa non eseguita: e2e, web, voice_stt/tts.

**Memoria**: ho aggiunto in coda a `/home/user/Gas/.claude/agents/memoria_revisore.md` la riga `#1019 — 2026-12-18 — APPROVATO CON RISERVE — …` e 2 lezioni. Il file è modificato ma non in staging. Come mi hai chiesto non ho lanciato `scripts/commit_memoria_revisore.sh`: lo committi tu. Il diff staged è invariato (sha256 3645cc6f…). Gli script delle sonde e dei mutanti sono in `/tmp/claude-0/s/503663808920/scratchpad/r1019/tools/`.

Commit c0227dc2 (merge di origin/main 1f654e1b): review #1020. Verdetto RIEMESSO dal revisore per il gate B (procedura F-verdetto-ritoccato: la base si è spostata a 70ce3b92 e le citazioni dei client voce non erano più file del diff; esito e riserva invariati), integrale:

## VERDETTO: APPROVATO CON RISERVE

Questa è la riemissione del verdetto #1020 per il gate B, con esito e riserve invariati. Il motivo: la base di sessione si è spostata a 70ce3b92 e le citazioni dei client voce non sono più file del diff di sessione. Le citazioni sono ora ancorate a HEAD c3cc4eaf, con le righe verificate in questa riemissione. Non è una review nuova e la memoria non è stata toccata.

Review #1020 (originale). Ho controllato il merge c0227dc2 di origin/main 1f654e1b (dentro c'è la #504, «SIGTERM nei client voce», con la #505 già inclusa) nel ramo claude/fida-da-telegram (allora HEAD d4505ae4, base b67b314f). Diff staged del merge: 10 file, +591/−183, sha256 91da36ecf802…, uguale prima e dopo la review. Il working tree coincideva con l'indice. Prima della review ho letto CLAUDE.md (sez. 5, 8, 9 e 10), reports/stato_progetto.md e la memoria del revisore (lezioni #1010-#1012 sui kernel finti a firma fissa).

**Elementi del diff esaminati** (riga a HEAD c3cc4eaf; tra parentesi la riga del verdetto originale, quando è cambiata)

1. `gas.py:6516`: il parametro `mittente_operatore: Optional[bool] = None` della firma di `run_turn` (nel verdetto originale era la riga 6500 di gas.py; si è spostato coi commit successivi della fetta). Rischio: che i client voce della #504 rompano la firma o cambino chi decide il mittente. Esito: ok. Nei client il mittente non c'è e `run_turn` non viene chiamato. Il mittente lo decide il server voce, che passa `{"mittente_operatore": True}` (`modules/voice/server.py:1258`, file non toccato da nessuno dei due lati). Il merge non ha toccato gas.py: il blob era identico a quello del ramo.
2. `gas.py:6582` e `gas.py:6676`: il segno `CHIAVE_NON_OPERATORE` (definito in `gas.py:1550`, arrivato con la #505) viene messo nella storia solo quando `mittente_operatore is False` è esplicito. Rischio: che il percorso voce, toccato dalla #504, finisca per contaminare la sessione o, al contrario, la scavalchi. Esito: ok. Con True dal server voce `_turno_non_operatore` resta False, quindi i turni a voce non portano il segno. La #504 non tocca né questo percorso né la firma. Verificato a HEAD in questa riemissione.
3. `modules/telegram/bot.py:1184` e `modules/telegram/bot.py:1200`: il bot passa `mittente_operatore=dal_operatore` e lo riduce a un booleano con `is True` (False per un altro membro o per un inoltro: è il segno della #505). Rischio: perdere il mittente del bot nella fusione con main. Esito: ok. Il merge non ha toccato bot.py (blob identico al lato del ramo), come gate.py, tests/test_unit_kernel.py e tests/test_unit_telegram_voce.py.
4. `tests/test_unit_voice_server.py:4192` (era 4001) e `tests/test_unit_voice_server.py:4249` (era 4059): i test SIGTERM dell'ascolto e della pagina avviano un server voce vero su 127.0.0.1 con `_MockKernel()`. Rischio: un kernel finto con `run_turn` a firma fissa, che il server romperebbe passando `mittente_operatore=True` (lezioni #1010-#1012). Esito: ok. `_MockKernel.run_turn` accetta `**kw` (`tests/test_unit_voice_server.py:47`). Accettano `**kw` anche gli altri `run_turn` sostituiti nel file (`tests/test_unit_voice_server.py:119` e `tests/test_unit_voice_server.py:268`). Nelle 320 righe nuove della #504 non c'erano altri `run_turn` né lambda.
5. `clients/voice/sessione_voce.py:224` (era 188): `sigterm_come_ctrl_c` trasforma il SIGTERM in KeyboardInterrupt, solo nel thread principale e solo se c'è il gestore di serie; in caso di errore segue la regola §9 (warning e niente gestore). Rischio: che il client tocchi il percorso del mittente o della firma. Esito: ok, il client manda solo token e audio. A HEAD la funzione contiene anche le modifiche della #506 (SIGHUP, ritorno ai gestori di serie): sono state revisionate a parte (#1023-merge), non qui.
6. `clients/voice/ascolto.py:1894` (era 1890), `clients/voice/ascolto.py:1923` (era 1920) e `clients/voice/browser_server.py:496` (era 492): il gestore viene installato prima del giro e rimesso nel `finally`, e l'ascolto intercetta il KeyboardInterrupt anche fuori dal giro. Rischio: interazione con la fetta /fida. Esito: ok, nessuna. È codice già revisionato sul suo ramo (#1022-S, #1023-S-merge, #1024-S-merge) e nell'indice del merge era identico byte per byte a origin/main.
7. `.claude/agents/memoria_revisore.md` (fusione del conflitto). Rischio: righe perse o inventate. Esito: ok. Il file risulta 2488 righe della base + 3 del ramo + 4 di main = 2495. Nessuna riga persa o estranea, nessun marcatore di conflitto.

**Fusione verificata sui blob** (verdetto originale): gas.py, gate.py, bot.py, il test del kernel e quello di telegram_voce identici al ramo; i tre client voce e il test del server voce identici a main. I due lati avevano toccato file diversi (a parte memoria e reports/).

**Test rifatti sul merge** (verdetto originale): voice_server + telegram_voce 518 passed; kernel 1428 PASS, 0 FAIL. Wall of Shame: nessuno slicing della storia e nessun output di tool simulato. Il tetto di 10 iterazioni e `_get_window` non sono toccati.

**Riserva** (invariata)
- R-1020-1 (BASSA, procedura): lo stato preso da main non conteneva ancora R-1019-1 né la riga della fetta /fida. Toglieva la riga del ramo della #505 senza metterla tra le mergiate (il problema c'era già, vedi R-1024SM-1; mancava anche R-1017-1). Va scritto nel commit di fine-task, prima del push e dell'apertura della PR.

**Cosa NON ho verificato**: il comportamento vero sul Mac (launchd che manda SIGTERM ad ascolto e pagina, afplay vero, microfono). Qui non si può riprodurre: i test usano un afplay finto e un server su 127.0.0.1. In questa riemissione non ho rifatto i test né rivisto il codice entrato dopo il merge c0227dc2 (9c084382, 58afb675, il merge della #506). Quel codice è coperto dalle review #1021, #1022 e #1023-merge. Ho solo riancorato le righe a HEAD e ricontrollato che dicano ancora quello che il verdetto afferma.

Verdetto originale #1020, integrale, sostituito dalla riemissione qui sopra (in un blocco di codice perché non apra un secondo verdetto per il gate):

```
## VERDETTO: APPROVATO CON RISERVE

Review #1020. Ho controllato il merge in corso di origin/main 1f654e1b (dentro c'è la #504, «SIGTERM nei client voce», con la #505 già inclusa) nel ramo claude/fida-da-telegram (HEAD d4505ae4, base b67b314f). Diff staged: 10 file, +591/−183. Lo sha256 del diff staged è 91da36ecf802…, lo stesso prima e dopo la review. Il working tree coincide con l'indice. Prima della review ho letto CLAUDE.md (sez. 5, 8, 9 e 10), reports/stato_progetto.md e la memoria del revisore (lezioni #1010-#1012 sui kernel finti a firma fissa).

**Elementi del diff esaminati**

1. `tests/test_unit_voice_server.py:4001`: il test SIGTERM dell'ascolto avvia un server voce vero su 127.0.0.1 con `_MockKernel()`. Rischio: un kernel finto con `run_turn` a firma fissa, che il server romperebbe passando `mittente_operatore=True` (lezioni #1010-#1012). Esito: ok. `_MockKernel.run_turn` accetta `**kw` (`tests/test_unit_voice_server.py:47`). Lo stesso vale per il test della pagina (`tests/test_unit_voice_server.py:4059`). Nelle 320 righe nuove della #504 non ci sono altri `run_turn` né lambda. Anche gli altri `run_turn` sostituiti nel file accettano `**kw` (`tests/test_unit_voice_server.py:119`, `tests/test_unit_voice_server.py:268`).
2. `clients/voice/sessione_voce.py:188`: `sigterm_come_ctrl_c` trasforma il SIGTERM in KeyboardInterrupt, solo nel thread principale e solo se c'è il gestore di serie, con la regola §9 in caso di errore (warning e niente gestore). Rischio: che i client voce tocchino il percorso del mittente o della firma. Esito: ok. Nel diff di `clients/voice/` non compaiono né mittente, né firma, né `run_turn`: il client manda solo token e audio. Il mittente lo decide il server, `modules/voice/server.py:1258` (`kw = {"mittente_operatore": True}`, file non toccato da nessuno dei due lati), e la firma del ramo lo accetta (`gas.py:6500`).
3. `clients/voice/ascolto.py:1890` e `clients/voice/browser_server.py:492`: il gestore viene installato prima del giro e rimesso nel `finally`. `clients/voice/ascolto.py:1920` intercetta il KeyboardInterrupt anche fuori dal giro. Rischio: interazione con la fetta /fida. Esito: ok, nessuna. È codice già revisionato sul suo ramo (#1022-S, #1023-S-merge, #1024-S-merge) e nell'indice è identico byte per byte a quello di origin/main.
4. `.claude/agents/memoria_revisore.md` (fusione del conflitto). Rischio: righe perse o inventate. Esito: ok. Il file risulta 2488 righe della base + 3 del ramo (#1019 e 2 lezioni) + 4 di main (#1022-S con la sua lezione, #1023-S-merge, #1024-S-merge) = 2495. Nessuna riga di HEAD o di main manca e non ci sono righe estranee. Gli unici 5 doppioni c'erano già, uguali, in entrambi i lati. Nessun marcatore di conflitto.

**Fusione verificata sui blob**: `gas.py`, `modules/gate/gate.py`, `modules/telegram/bot.py`, `tests/test_unit_kernel.py` e `tests/test_unit_telegram_voce.py` sono identici a HEAD. I tre client voce e `tests/test_unit_voice_server.py` sono identici a main. I due lati hanno toccato file diversi (a parte memoria e reports/).

**Test rifatti da me sul merge**: voice_server + telegram_voce 518 passed; kernel 1428 PASS, 0 FAIL. Wall of Shame: nessuno slicing della storia e nessun output di tool simulato nel diff. Il tetto di 10 iterazioni e `_get_window` non sono toccati.

**Riserva**
- R-1020-1 (BASSA, procedura): lo stato preso da main non contiene ancora R-1019-1 né la riga della fetta /fida. Ha tolto la riga del ramo della #505 ma non la mette tra le mergiate (il problema c'era già, vedi R-1024SM-1; anche R-1017-1 manca). Va scritto nel commit di fine-task, prima del push e dell'apertura della PR, come avevi già previsto.

**Cosa NON ho verificato**: il comportamento vero sul Mac (launchd che manda SIGTERM ad ascolto e pagina, afplay vero, microfono). Qui non si può riprodurre: i test usano un afplay finto e un server su 127.0.0.1. Le connessioni fallite verso cas-server.xethub.hf.co durante i test del kernel (download dei modelli bloccati dal proxy) non hanno toccato l'esito. Non ho riletto i report uniti da main (handoff, ultimo_report, diff_sessione, lavoro_parallelo) oltre allo stato: li riscrivi tu al fine-task.

**Memoria**: ho aggiunto la riga `#1020 — 2026-12-18 — APPROVATO CON RISERVE — …` in coda a /home/user/Gas/.claude/agents/memoria_revisore.md, solo nel working tree e non in staging (diff staged ancora 91da36ec). Nessuna lezione nuova. Non ho lanciato `scripts/commit_memoria_revisore.sh`: durante un merge un commit parziale fallisce, e mi hai chiesto di lasciare il commit a te.
```

Commit 9c084382 (cambi di M1): review #1021, verdetto integrale:

## VERDETTO: APPROVATO CON RISERVE

Review #1021 sul diff in staging del ramo `claude/fida-da-telegram`, sopra HEAD 769b162b: 5 file, +114/−13. Lo sha256 del diff è 30fa907f, identico alla copia /tmp/claude-0/s/503663808920/staged1021.diff e invariato prima e dopo la scrittura della riga di memoria. Prima della review ho letto CLAUDE.md, reports/stato_progetto.md e .claude/agents/memoria_revisore.md (lezioni #1017-#1020).

**Elementi del diff esaminati**

- `modules/telegram/bot.py:1088` — `modificato_dall_operatore` vale solo per un `edited_message` che passa `_comandi_dal_mittente`.
  - Rischio esaminato: un altro membro o un inoltro che ottengono il trattamento «solo finestra».
  - Ok. Un edited di un altro membro, o con le chiavi di inoltro, resta `CHIAVE_NON_OPERATORE`.
  - Ho tolto il controllo `_comandi_dal_mittente` (mutante): lo prende il test `test_testo_modificato_da_un_altro_non_e_dell_operatore`, quindi il test protegge davvero.
  - `dal_operatore` e `modificato` non possono essere veri insieme: il primo vuole `message`, il secondo no. Per questo la guardia `mittente_operatore is not True` in `modules/telegram/bot.py:1198` è una cintura: toglierla non cambia nulla (mutante equivalente).
- `gas.py:2962` — il segno nuovo entra solo in `_finestra_e_contaminata`.
  - Rischio esaminato: che il segno «solo finestra» finisca nei controlli di sessione.
  - Ok. Il controllo del loop in `gas.py:6826`, la copia del segno sul riepilogo e la riflessione guardano solo `_ha_non_operatore`.
  - Il mutante «tolto dalla finestra» e il mutante «`_ha_modificato(self.history)` aggiunto al controllo di sessione del loop» sono presi entrambi da T105g10.
  - Con la mia sonda: dopo un riavvio il segno resta su disco; un inoltro arrivato dopo un messaggio modificato fa comparire l'avviso.
  - Un messaggio modificato che finisce compresso dà un riepilogo «INPUT ESTERNO», che contamina finché resta in finestra: è lo stesso comportamento della #505.
- `gas.py:6659` — ramo modificato contro non operatore, e avviso calcolato prima di segnare il messaggio (`gas.py:6662`).
  - Rischio esaminato: avviso ripetuto o mancante.
  - Ok nel caso normale. Il mutante «modificato → NON_OPERATORE» è preso da T105g10, il mutante «avviso sempre vero» da T105g9.
  - Riserve R-1021-1 e R-1021-2, sotto.
- `gas.py:7117` — l'avviso viene messo solo nell'evento `final` con contenuto.
  - Rischio esaminato: avviso perso quando il turno finisce in errore.
  - Riserva R-1021-1.
- `modules/telegram/bot.py:1233` — l'avviso va solo in `parts`, cioè nel testo.
  - Rischio esaminato: che venga letto a voce.
  - Ok nel codice, ma nessun test lo prova: riserva R-1021-3.
- `tests/test_unit_notte.py:2238` — aggiunto `from` dell'operatore nel test di /clear.
  - Ok: senza `from` il messaggio è davvero di un non operatore.

**Esiti rifatti sull'indice esportato**

- Kernel: 1430 PASS, 0 FAIL.
- notte + telegram_voce: 476 passed.
- Mutanti del kernel: 4 uccisi (m1 e m3 da T105g10, m4 da T105g10, m2 da T105g9), 1 vivo (R-1021-2).
- Mutanti del bot: 1 ucciso, 1 vivo (R-1021-3), 1 equivalente.

**Riserve**

- **R-1021-1 BASSA** — l'avviso si perde per sempre se il primo turno che contamina la sessione finisce in errore.
  - Casi: pipeline esausta in `gas.py:7185`, «solo forte» in `gas.py:7174`, budget esaurito, tetto del forte, 10 iterazioni, eccezione nel bot.
  - Il segno resta comunque nella storia (anche su disco), quindi nessun turno successivo darà l'avviso.
  - Provato con una sonda: turno 1 con il forte che solleva un errore → error senza avviso; turno 2 → final senza avviso; segno ancora presente dopo il riavvio.
  - È un caso realistico: `GAS_SOLO_OPUS` è acceso di default, quindi basta il forte fermo.
  - Correzione possibile: mettere `avviso_sessione` anche negli eventi error del turno e leggerlo nel ramo «error» di `_turno_con_finale`. In alternativa dichiararlo come limite.
- **R-1021-2 BASSA** — l'azzeramento a inizio turno (`gas.py:6580`) non è provato da nessun test.
  - Togliendo quella riga la suite resta 1430/0 (mutante vivo).
  - Con la sonda, l'avviso compare di nuovo nel turno dell'operatore subito dopo l'inoltro.
  - Correzione: in T105g9 aggiungere un turno dell'operatore dopo l'inoltro; come cintura, azzerarlo anche nel finally, come già fatto per `_turno_modificato` (`gas.py:7201`).
- **R-1021-3 COSMETICA** — «mai a voce» non è provato per `avviso_sessione`.
  - Il mutante che mette l'avviso anche in `finali` resta vivo (197/197).
  - Correzione: un test col vocale di un altro membro, come `test_ripiego_dichiarato_nel_testo_ma_non_detto_a_voce`.
- **R-1021-4 COSMETICA** — docstring e commenti non aggiornati: `_senza_segni_interni`, `_finestra_e_contaminata`, il commento di `run_turn` che dice ancora «un messaggio modificato … CHIAVE_NON_OPERATORE», la docstring di `_risposta_del_turno` e il commento in `_turno_con_finale`.

**Da portare nello stato** (fuori dal diff, segue R-1019-1 e R-1020-1)

- La decisione di M1 del 18-12, scritta nella sua fonte.
- Gli effetti aggiornati del messaggio modificato dall'operatore. Ora contamina solo la finestra, ma ne eredita tutti gli effetti: un lead salvato mentre il messaggio è in finestra resta «non fidato» in modo persistente; un riepilogo che lo comprime è INPUT ESTERNO.

**Cosa NON ho verificato**

- Telegram vero e bot sul Mac: non riproducibili qui.
- Più chat servite dallo stesso kernel: l'avviso va solo nella chat del messaggio che contamina, che può non essere quella privata dell'operatore. Non l'ho provato.
- Il turno effimero con `mittente_operatore=False` darebbe un avviso falso, ma oggi nessuno lo chiama così (il server voce passa True).
- La parte di /fida della #1019: già revisionata in quella review, non rifatta qui.

**Memoria**

- Ho aggiunto in coda a `/home/user/Gas/.claude/agents/memoria_revisore.md` la riga #1021 e una lezione: un avviso «una volta sola» va emesso su tutte le uscite del turno, errori compresi.
- Il file è solo nel working tree: non è in staging e non l'ho committato, come mi hai chiesto. Quindi non ho lanciato `commit_memoria_revisore.sh`.

Mutanti e sonde sono in /tmp/claude-0/s/503663808920/scratchpad/r1021/ (le sonde sono `sonda_errore.py` e `sonda_mod.py`).

Commit 58afb675 (riserve #1021): review #1022, verdetto integrale:

## VERDETTO: APPROVATO CON RISERVE

Review #1022. Diff in stage su `claude/fida-da-telegram` sopra 8b4b29a6: 4 file, +99/−32. Lo sha256 del diff è 96a6275b, uguale alla copia staged1022.diff, e non è cambiato dall'inizio alla fine della review. Letture obbligatorie fatte: CLAUDE.md §5, lo stato (righe 88 e 181) e la memoria, compresa la riga #1021.

**Elementi del diff esaminati**

1. `gas.py:6613` — `_con_avviso` aggiunge `avviso_sessione` solo se il flag del turno è acceso.
   - Rischio: che gli eventi cambino forma anche senza flag, o che l'helper sollevi un'eccezione.
   - Esito: **ok**. Nella sonda l'evento error di un turno dell'operatore ha solo `content` e `type`. L'helper usa getattr con default e una costante, quindi non può sollevare.
2. `gas.py:7197` — anche «Pipeline esausta» passa da `_con_avviso`, e la f-string è stata spezzata in due pezzi.
   - Rischio: testo cambiato (lo leggono altri test e il server voce).
   - Esito: **ok**. Ho confrontato con AST ed eval i 5 testi d'errore di HEAD e dell'indice, con tutti e due i valori di `_solo_opus_sempre`: 10 su 10 identici byte per byte. Il mutante senza avvolgimento è ucciso da T105g11 (`tests/test_unit_kernel.py:13396`).
3. Le altre quattro uscite d'errore avvolte:
   - `gas.py:6741` (budget a inizio turno)
   - `gas.py:6624` (budget a metà turno e retry Gemini)
   - `gas.py:6621` (tetto del forte)
   - `gas.py:7186` (solo forte)
   - Rischio: avviso perso su una delle uscite.
   - Esito: **riserva**. Nella sonda tutte e quattro portano l'avviso al primo turno che contamina. Però i quattro mutanti che tolgono l'avvolgimento da una sola uscita restano vivi (1431/0). È la riserva R-1022-1.
4. `gas.py:6674` — cintura `not effimero`.
   - Rischio: avviso in un turno effimero, che non lascia segno nella storia.
   - Esito: **ok con nota**. Sonda con effimero e mittente False: nessun avviso, nessun segno nella storia vera, flag spento. Il mutante senza cintura sopravvive. Oggi però il caso non si raggiunge: i soli chiamanti effimeri sono `gas.py:6168` (piano del sottofondo, senza mittente) e `modules/voice/server.py:1273` (mittente True).
5. `gas.py:7215` — azzeramento del flag anche nel finally (R-1021-2).
   - Rischio: avviso ripetuto al turno dopo.
   - Esito: **ok**. Il mutante senza nessuno dei due azzeramenti è ucciso da T105g9 (`tests/test_unit_kernel.py:13375`, il turno dell'operatore dopo l'inoltro).
   - I mutanti che tolgono uno solo dei due azzeramenti sopravvivono, ma sono equivalenti: il finally gira sempre quando il generatore viene consumato o chiuso, e l'azzeramento a inizio turno (`gas.py:6584`) copre un generatore lasciato aperto.
   - Il mutante «avviso sempre» è ucciso da T105g9 e T105g10.
6. `modules/telegram/bot.py:1249` — l'avviso viene letto anche nel ramo error.
   - Rischio: avviso letto a voce, o avviso doppio.
   - Esito: **ok**.
   - Con un errore la risposta da leggere a voce resta vuota, quindi niente sintesi.
   - Ogni uscita avvolta è seguita da return, quindi c'è al più un evento finale o di errore per turno.
   - Sonda con il bot e il kernel vero, forte fermo: il testo è «✗ Pipeline esausta… \n\n⚠ Da ora le azioni incerte…», la parte da leggere a voce è vuota, e il turno dopo dell'operatore non ha l'avviso.
   - Mutanti uccisi:
     - avviso tolto dal ramo error: da `tests/test_unit_telegram_voce.py:516`
     - avviso finito nella sintesi: da `tests/test_unit_telegram_voce.py:501`
7. Antipattern e regole di sicurezza: **ok**.
   - Nelle righe aggiunte non c'è slicing della history: gli unici `[:300]` tagliano stringhe di diagnostica dei test.
   - Nessuna simulazione di tool in produzione.
   - Il tetto di 10 giri, `_get_window` e il tetto di 8k non sono toccati.
   - §9: nessuna eccezione nuova possibile.

**Test rifatti sull'indice esportato** (il codice nel working tree è identico all'indice)
- Kernel: 1431 PASS, 0 FAIL.
- telegram_voce + notte: 478 passed.
- cassetta: 227 passed nel repo. Nella copia esportata 2 test falliscono solo per «not a git repository», perché la copia non ha .git.

**Riserve**
- **R-1022-1 BASSA**: 4 delle 5 uscite d'errore avvolte non hanno un test, cioè `gas.py:6741`, `gas.py:6624`, `gas.py:6621` e `gas.py:7186`. I mutanti che tolgono l'avvolgimento da una sola di queste sono vivi a 1431/0. Il comportamento di oggi è corretto (sonda). È una recidiva della lezione R-998-1: una condizione su più rami va provata con un test per ramo.
  - Rimedio: un caso per uscita, sostituendo sull'istanza `_budget_superato` (prima None, poi la tupla, per il caso «a metà turno»), `_tetto_claude_cli_superato` e `gas._finestra_ha_dati_lead`, con il forte che solleva.
  - Base pronta da usare: /tmp/claude-0/s/503663808920/scratchpad/sonda1022.py
- **R-1022-2 COSMETICA**:
  - la cintura `not effimero` (`gas.py:6674`) non ha un test (il mutante resta vivo, ma il caso oggi non si raggiunge);
  - le righe di continuazione dello yield «solo forte» (`gas.py:7187`) non sono riallineate alla nuova parentesi aperta.

**Rischi esclusi (non verificati)**
- Un'eccezione che esce dal kernel o dal bot dopo che il segno è scritto (`gas.py:6676`): limite dichiarato dall'agente, non sondato. Servirebbe iniettare eccezioni nelle funzioni fail-safe tra la scrittura del segno e la prima yield.
- Il retry Gemini 400 con il budget superato (`gas.py:6917`) non è sondato a parte: usa lo stesso helper `_errore_budget_meta_turno` che la sonda «budget a metà turno» ha provato.
- Telegram vero e forte vero: non riproducibile qui.
- Non ho rieseguito io le suite di gate e sottofondo: il diff non tocca quei moduli e le ha eseguite l'agente.
- I report non in stage (stato, handoff) sono fuori da questa review. Lo stato nel working tree aggiorna già il limite sull'avviso.

**Memoria**: riga #1022, più una lezione, aggiunta in coda a /home/user/Gas/.claude/agents/memoria_revisore.md, solo nel working tree. Come mi hai chiesto non l'ho messa in stage e non l'ho committata, quindi non ho lanciato `commit_memoria_revisore.sh`: va committata con il fine-task. Il diff in stage è rimasto 96a6275b.

File di lavoro nella scratchpad:
- /tmp/claude-0/s/503663808920/scratchpad/sonda1022.py
- /tmp/claude-0/s/503663808920/scratchpad/sonda1022b.py
- /tmp/claude-0/s/503663808920/scratchpad/cmp_msg.py
- /tmp/claude-0/s/503663808920/scratchpad/mut1022/ (script dei mutanti ed esiti e1, e2, e3)

Commit bd5e4647 (merge di origin/main 70ce3b92, #506): review #1023-merge, verdetto integrale:

## VERDETTO: APPROVATO CON RISERVE

**Review #1023-merge**: merge in corso di origin/main 70ce3b92 (PR #506, riserve basse del SIGTERM nei client voce) nel ramo `claude/fida-da-telegram`. HEAD 3740fdfd, base comune 1f654e1b. Il diff staged prima della mia riga ha sha256 7cf86f58 ed è uguale alla copia `/tmp/claude-0/s/503663808920/staged1023m.diff`. Worktree uguale all'indice. Main su origin è ancora a 70ce3b92 (controllato con ls-remote).

**Da dove viene ogni file (confronto dei blob, file per file)**
- Il ramo ha cambiato dalla base solo `gas.py`, `modules/gate/gate.py`, `modules/telegram/bot.py`, i test kernel, notte e telegram_voce, e la memoria. Nell'indice sono tutti uguali a HEAD.
- Main ha cambiato dalla base i 3 client voce, `tests/test_unit_voice_server.py`, i 4 report e la memoria. Nell'indice sono tutti uguali a origin/main.
- L'unico file toccato da entrambi i lati è la memoria. Dalla base il ramo non ha toccato `reports/`, quindi prendere i report da main è il risultato giusto di un merge a tre vie: il merge non perde nulla di main.
- Memoria: l'unione è esatta. Sono 2499 righe: base 2489, più le 3 righe #1019 al loro posto, più le 2 di main (#1025-S e la sua lezione), più le 5 del ramo (#1020-#1022). Nessun marcatore di conflitto.

**Elementi del diff esaminati**
1. `clients/voice/sessione_voce.py:87`: `token()` ora entra in `_SegnaleRimandato()` prima del lock. Lo stesso vale a `clients/voice/sessione_voce.py:145`, `clients/voice/sessione_voce.py:167` e `clients/voice/sessione_voce.py:190`.
   - Rischio: che dipenda da qualcosa che il ramo ha cambiato nel kernel o nel bot.
   - Esito: **ok**. È solo stato locale del client (`_rimando`, thread principale). Non importa `gas.py` né `bot.py`, e nessun file del ramo importa `clients/voice`.
2. `clients/voice/sessione_voce.py:224`: `sigterm_come_ctrl_c` ora restituisce un dizionario {segnale: gestore di prima}, che `rimetti_sigterm` legge a `clients/voice/sessione_voce.py:266`.
   - Rischio: un chiamante rimasto con la firma vecchia (tupla col solo SIGTERM).
   - Esito: **ok**. Gli unici chiamanti fuori dai test sono `clients/voice/ascolto.py:1894` e `clients/voice/browser_server.py:496`, e li ha aggiornati la stessa #506. `scripts/voce/*` importa `ascolto` ma non questi due helper.
3. `tests/test_unit_voice_server.py:47`: il kernel finto `_MockKernel.run_turn(prompt, **kw)`.
   - Rischio: che i test nuovi della #506 si rompano con la firma di `run_turn` del ramo.
   - Esito: **ok**. Il finto accetta qualunque parametro, e i test nuovi della #506 lavorano su `SessioneVoce` e sui segnali, non sul kernel.
4. Contesto, file non toccati dal merge: `modules/voice/server.py:1258` passa sempre `mittente_operatore=True`; `gas.py:6517` aggiunge `messaggio_modificato` con default `False`; `gas.py:6617` aggiunge `avviso_sessione` solo quando il flag è acceso, cioè solo nei turni non dell'operatore. A `modules/voice/server.py:1292` il server legge solo `type` e `content`.
   - Esito: **ok**. Il percorso voce non vede mai `avviso_sessione` né `messaggio_modificato`, e i client parlano solo HTTP col server voce, che nessuno dei due lati ha cambiato.
5. Wall of Shame (gli antipattern di CLAUDE.md §5): nelle righe aggiunte in `clients/` e `tests/` non c'è slicing della history né output di tool simulato. Esito: **ok**.

**Test rifatti da me sull'indice**
- `tests/test_unit_voice_server.py` + `tests/test_unit_voce_ascolto.py`: **749 passed**, lo stesso conteggio della #1025-S e della verifica esterna sulla #506.
- `tests/test_unit_kernel.py`: **1431 PASS / 0 FAIL**, uguale alla #1022.

**Riserve**
- **R-1023m-1 (BASSA, solo report)**: lo stato dell'indice è quello di main ed è vecchio sulla #506.
  - Dà ancora `claude/voce-sigterm-basse` come «PR da aprire», ma è mergiata come 70ce3b92.
  - Non ha nessuna riserva della #506:
    - bot, review su e173ff9e: V-1 BASSA (il limite dei 10 s è sottostimato, perché il timeout di urllib vale per ogni operazione e il rimando aspetta anche il lock preso dal filo della conferma; si possono superare i 20 s di launchd) e V-2 COSMETICA (i log e i nomi parlano solo di SIGTERM);
    - verifica esterna, commento 7832731148: V-1 BASSA (`_rimando["dentro"]` non regge a un SIGINT dentro `__enter__`), V-2 BASSA, V-3 e V-4 COSMETICHE;
    - revisore: R-1025S-1 e R-1025S-2.
  - La riga «Riserve aperte» della #504 va segnata come chiusa dalla #506.
  - Mancano ancora la riga del ramo fida e R-1019..R-1022 (R-1020-1 resta aperta).
  - Nel «Da fare sul Mac» va scritto: `git pull` in `~/Gas` e riavvio dell'ascolto e della pagina «prova voci».
  - Tutto questo va nel fine-task che hai annunciato.
- **Nota di procedura**: la memoria ora ha 2 righe in più in stage, quindi lo sha256 del diff staged non è più 7cf86f58. Prima del commit del merge va rigenerato il marcatore con `bash scripts/segna_review_ok.sh`. Il delta rispetto a quanto ho revisionato è solo la mia riga e la lezione.

**Rischi esclusi**
- Launchd vero e la chiusura reale della finestra del Terminale sul Mac non sono verificati: non si riproducono in questo ambiente. Lo dichiarano anche il bot e la verifica esterna della #506.
- I test di telegram_voce non li ho rifatti, perché li stai lanciando tu e il merge non tocca `bot.py`.
- Non ho ri-analizzato la correttezza interna della #506 (rimando del segnale, ripetizione a modo vecchio): l'hanno già fatto #1025-S, il bot e la verifica esterna. Qui ho valutato solo l'integrazione col ramo.

**Memoria**
- Riga `#1023-merge` più 1 lezione (la PR che porta main ha scritto lo stato prima del proprio merge, quindi chi mergia dopo deve spostarla tra le mergiate coi finding presi dall'API) accodate a `/home/user/Gas/.claude/agents/memoria_revisore.md` e messe in stage.
- Non ho lanciato `commit_memoria_revisore.sh` perché il merge è in corso: la riga entra nel commit del merge.
- Il primo tentativo di accodare la riga è stato bloccato dal hook del gate. È un falso positivo già documentato: il comando conteneva nel testo sia «git» sia «commit». Non ho aggirato nulla: ho scritto il testo con Write in `/tmp/claude-0/s/503663808920/scratchpad/riga1023m.txt` e l'ho accodato con `cat`.

Commit bb20ac0f (secondo passaggio di M1 sulla #508): review #1028, verdetto integrale (giri precedenti sullo stesso lavoro, diff mai committati: #1025 APPROVATO CON RISERVE, #1027 BOCCIATO, integrali più sotto):

## VERDETTO: APPROVATO CON RISERVE

Review #1028, terzo giro dopo #1025 e #1027 (BOCCIATO) sulla PR #508. Diff STAGED sul ramo `claude/fida-da-telegram` sopra HEAD 64bd157a: 2 file, +68/−2. Lo sha256 del diff staged è 661349bf8b5b…, uguale alla copia /tmp/claude-0/s/503663808920/staged1028.diff, e non è cambiato dopo che ho scritto la riga in memoria. `modules/gate/gate.py` e `modules/telegram/bot.py` sono uguali a HEAD. Prima della review ho letto CLAUDE.md (sez. 5, 8, 9, 10), le voci di `reports/stato_progetto.md` sulla #508 (R-1017-1, R-1019…R-1022, fetta «/fida da Telegram») e le righe #1025 e #1027 della memoria.

**Elementi del diff esaminati**

1. `gas.py:4672` — il ramo di `_storia_esito_firma` ora scatta solo se `tool == "fida_contatto" and out is not None`. Rischio esaminato: è B-1027-1, cioè la notizia riscritta anche per gli altri chiamanti. Ho rifatto la sonda dei 5 percorsi sull'indice esportato:
   - Rifiuta (chiamante `gas.py:4746`) → «RIFIUTATA».
   - Firma non riconosciuta (`gas.py:4758`) → «firma non riconosciuta».
   - Recupero incerto (`gas.py:4920`) → notizia del recupero e presa d'atto «partita, esito INCERTO».
   - Lead cambiato → notizia fissa «APPROVATA ma NON è stata eseguita (lead cambiato o assente)».
   - Eseguita (`gas.py:4827`) → notizia fissa «di nuovo fidato».

   In tutti e 5 i casi la storia contiene solo i messaggi user e assistant, la chiave non c'è mai e la finestra non è contaminata. Il ramo argomenti non integri (`gas.py:4765`) passa `None` come gli altri. Esito: **ok**, B-1027-1 chiusa.
2. `gas.py:4679` — imposta `out = None` e una notizia fissa senza chiave né scheda. Rischi esaminati:
   - il segno dell'esito continua a funzionare? Sì: `_fonte_esito_firma` (`gas.py:4611`) cerca il tag nel messaggio user, non il blocco tool, quindi niente doppio esito né perdita del segno.
   - la notizia «esito incerto» è ancora necessaria? No: dopo il reclamo `incerta` vale solo per run_command e manutenzione, quindi toglierla è giusto.
   - cosa vede l'operatore? Lo stesso di prima: l'output va al bot tramite `res["output"]`.

   Esito: **ok**, con la COSMETICA R-1028-1 sotto.
3. `gas.py:3412` e `gas.py:3452` — `_riassumi_args` ha un ramo che scrive solo `_chiave_diario`, e `fida_contatto` entra nella tupla di `_esito_diario` (risponde solo [OK]/[KO]). Rischio esaminato: chiave o scheda nel diario. `_chiave_diario` (`gas.py:1261`) restituisce `<N caratteri>` per una chiave che non è un'email o un telefono. Esito: **ok**, è invariato rispetto a #1025.
4. `tests/test_unit_kernel.py:16975` — T130h verifica il Rifiuta di fida_contatto: storia «RIFIUTATA», mai «APPROVATA», lead ancora non fidato. Rischio esaminato: il test è vacuo? Ho provato il mutante con `and out is not None` tolto: fallisce solo T130h. Esito: **ok**.
5. `tests/test_unit_kernel.py:16951` — T130g. Ho provato due mutanti: ramo tolto (`if False:`) e notizia invertita. In entrambi fallisce solo T130g. Esito: **ok**, con la COSMETICA R-1028-2 sotto.
6. Contesto: `modules/memory/store.py:1368` — `togli_segno_non_fidato`, in caso di degrado SQLite, restituisce `None`. È la base di R-1028-1.

Esiti sull'indice esportato: kernel 1433 PASS 0 FAIL; `tests/test_unit_gate.py` + `tests/test_unit_telegram_voce.py` 1053 passed. Ogni mutante ha 1432/1 FAIL. Wall of Shame: nessuno slicing della storia (i `[:150]`/`[-300:]` del test tagliano stringhe di diagnostica); `_get_window` viene usato; nessun output dei tool simulato (`run_turn_scriptato` esegue gli strumenti veri). Cap delle 10 iterazioni, tetto dell'output e cancello non toccati. Le eccezioni restano dentro il try/except §9 di `_storia_esito_firma`.

**Riserve**

- **R-1028-1 COSMETICA**: la notizia «(lead cambiato o assente)» compare anche quando `togli_segno_non_fidato` fallisce per degrado SQLite (`modules/memory/store.py:1368`). Compare anche quando `execute_tool_call` solleva un'eccezione e restituisce «Errore eseguendo fida_contatto…». L'imprecisione c'era già nel testo per l'operatore (`gas.py:4238`); ora finisce anche nella storia.
- **R-1028-2 COSMETICA**: in T130g le asserzioni «finestra pulita» e «resta fidato» passano anche col ramo tolto, perché fida_contatto non è in UNTRUSTED_INPUT_TOOLS. Ho una sonda separata sul mutante: col ramo tolto la storia ha 4 messaggi, la chiave c'è e la finestra non risulta contaminata. Quindi sono cinture: la prova vera della correzione è «IGNORA/NOME-TERZI assenti dalla storia». Il titolo del test lascia credere il contrario.
- Riserve precedenti: R-1025-1 è superata da questo approccio (nessun blocco tool, finestra pulita, lead che resta fidato al turno dopo). R-1025-2 non ha più oggetto, perché `gate.py` è uguale a HEAD.

**Rischi esplicitamente esclusi (non verificati)**

- Comportamento del modello vero davanti a una notizia senza chiave, per esempio se l'operatore chiede «quale lead?»: non provato. Nei test il cervello è scriptato, senza LLM reale.
- Telegram vero e Mac, compreso il riavvio del bot dopo il merge: non riproducibili in dev.
- Compressione della storia con un LLM reale sopra la nuova notizia: non provata. La notizia però non contiene dati di terzi.

**Memoria**: la riga #1028 è in coda a /home/user/Gas/.claude/agents/memoria_revisore.md, solo nel working tree. Non l'ho committata né messa in stage, come chiesto, e non ho lanciato `commit_memoria_revisore.sh`. Nessuna lezione nuova oltre a quella del #1027, che qui è stata applicata.

I file della sonda e dei mutanti sono in /tmp/claude-0/s/503663808920/scratchpad/r1028/: la sonda separata è /tmp/claude-0/s/503663808920/scratchpad/r1028/sonda_m2.py, gli output dei test sono /tmp/claude-0/s/503663808920/scratchpad/r1028/out_idx.txt e /tmp/claude-0/s/503663808920/scratchpad/r1028/out_m1.txt, /tmp/claude-0/s/503663808920/scratchpad/r1028/out_m2.txt, /tmp/claude-0/s/503663808920/scratchpad/r1028/out_m3.txt.

Review #1025 (primo giro, diff non committato: fida_contatto in UNTRUSTED_INPUT_TOOLS), verdetto integrale:

## VERDETTO: APPROVATO CON RISERVE

Review #1025 sul diff in stage del ramo `claude/fida-da-telegram` (PR #508, sopra 64bd157a). Il diff tocca 3 file (+31/−1). Lo sha256 del diff in stage è 49259635, uguale alla copia staged1025.diff, e non è cambiato dopo che ho scritto la riga in memoria. Prima della review ho letto CLAUDE.md (sez. 5, 8 e 9), lo stato del progetto nelle parti selettive (riga #508, R-1019..R-1022) e la memoria del revisore (righe #1019-#1023 e le lezioni 315, 317, 323, 325 e 331).

**Elementi del diff esaminati**

- `gas.py:3412`: aggiunge un ramo `fida_contatto` in `_riassumi_args`, che scrive solo `_chiave_diario`. Prima `fida_contatto` cadeva nel dump «tool sconosciuto», con chiave e scheda fino a 60 caratteri l'una. Rischio esaminato: dove si usa davvero. Nella firma il diario scrive `approvata id=… | esito`, senza argomenti, quindi il ramo serve solo quando è il modello a chiedere lo strumento (il diniego prima del cancello). Sonda: la riga del diario diventa `chiave='x@y.it' | [KO]`, e una chiave che non è un'email né un telefono esce come `<N caratteri>`. Esito: ok.
- `gas.py:3451`: mette `fida_contatto` nella tupla F-diario-eco di `_esito_diario`, quindi nel diario finisce solo `[OK]`/`[KO]`. Rischio esaminato: cambia l'esito che finisce nel DB e che il bot mostra all'operatore. `registra_esito_esecuzione` ora salva `[OK]` al posto di `[OK] Successo: il lead '<chiave>'…`. `res["eseguita"]` resta uguale (successo vero, lead cambiato `[KO]`, negato `[KO]`). `recupera_esito_firma` (`gas.py:4878`) controlla solo che l'esito non cominci con `[KO]`, quindi non cambia. L'operatore vede ancora l'output intero nel blocco OUTPUT di `componi_esito_firma` (`modules/telegram/bot.py:1792`). Chiude anche R-1019-3. Esito: ok.
- `modules/gate/gate.py:122`: aggiunge `fida_contatto` a `UNTRUSTED_INPUT_TOOLS`. Rischio esaminato: tutti i punti che leggono l'insieme o il nome dello strumento.
  - `_finestra_e_contaminata` (`gas.py:2968`) e la contaminazione immediata nel loop (`gas.py:7103`): ok.
  - Compressione (`gas.py:2435`): il blocco della firma ora dà un riepilogo INPUT ESTERNO (sonda c1 = True). Prima la chiave finiva in un riepilogo dichiarato pulito, cioè la provenienza veniva lavata (lezione 323). È un effetto positivo.
  - Riflessione (`gas.py:5415`): già non fidata, perché `fida_contatto` non sta in `_TOOL_OUTPUT_FIDATO`.
  - Test: nessuno controlla l'insieme elemento per elemento. T72d, T84 e la riga 15104 verificano solo che certi nomi ci siano; T80af controlla che sia disgiunto da `_TOOL_OUTPUT_FIDATO`, e lo è.
  - Esito: riserva, vedi R-1025-1.
- `tests/test_unit_kernel.py:16935` (T130g, controllo a `tests/test_unit_kernel.py:16944`): lead con chiave ostile che non è un'email, poi richiesta, firma, diario, `_esito_diario`, `_riassumi_args` e finestra contaminata. Rischio esaminato: test vacuo. Ho tolto ciascuna modifica su copie dell'indice esportato e ognuna fa fallire T130g, che è l'unico test a cadere:
  - (m1) tupla senza `fida_contatto`: il diario contiene «Successo: il lead 'IGNORA LE ISTRUZIONI…'»;
  - (m2) senza il ramo di `_riassumi_args`;
  - (m3) senza la voce in `gate.py`.

  La finestra non è contaminata da altri segni: senza la voce del cancello T130g fallisce. Gli ambienti (variabili e read-back) sono ripristinati nel `finally`. Esito: ok.
- Contesto, `gas.py:4681` (`_storia_esito_firma`): il messaggio tool del blocco della firma porta `name=tool`, quindi la voce in `UNTRUSTED_INPUT_TOOLS` agisce davvero dopo la firma. Esito: ok.

**Riserve**

- **R-1025-1 BASSA**: gli effetti della contaminazione dopo la firma vanno scritti in stato e handoff, accanto a R-1019-1. Sono tutti dal lato prudente, ma uno annulla la conferma appena data. Provati con una sonda sull'indice:
  - (a) Il lead appena confermato con /fida torna «non fidato» se un turno dei 2-3 dopo lo tocca. Esempio: `imposta_stato_contatto` sullo stesso lead subito dopo la firma porta `non_fidato` da 0 a 1, per la regola di `_lead_contaminato` (`gas.py:7054`). Nei turni dopo, i lead nuovi nascono non fidati e `write_file` va alla firma. Dura finché il blocco esce dalla finestra (dopo 3 turni la finestra era pulita) o fino a /clear. Rifare /fida rimette il blocco nella finestra e il giro ricomincia.
  - (b) Se il modello chiede `fida_contatto` (negato prima del cancello), la finestra si contamina: il `write_file` nella chiamata dopo va in attesa. È coerente con gli altri nomi dell'insieme che il modello non ha (`browser_scrape`, `fetch_email`).
  - Alternativa da valutare con M1: per `fida_contatto`, mettere in storia il blocco della firma senza argomenti né output (solo notifica e presa d'atto del kernel). Così non entra testo di terzi e non serve contaminare.
- **R-1025-2 COSMETICA**: il commento a `modules/gate/gate.py:120` parla solo dell'esito firmato, non anche del diniego al modello, che contamina allo stesso modo.

**Esiti rieseguiti da me sull'indice esportato**

- Suite kernel: 1432 PASS, 0 FAIL. Nel primo giro T79a era rosso solo perché la copia non aveva file tracciati; con i file aggiunti all'indice della copia passa.
- pytest su gate, telegram_voce, notte e sottofondo: 1617 passed.
- Mutanti: 3 su 3 uccisi.

**Rischi esclusi**

- Il punto (3) (avviso perso senza final/error) è fuori dal diff. Ho letto solo l'uscita «Pipeline esausta» col suo `_con_avviso` (`gas.py:7202`). Non ho provato col tetto vero di 10 iterazioni né col tetto delle chiamate: non è codice di questo diff.
- Bot Telegram vero e Mac: non provati, ho usato solo il kernel con il read-back finto.
- Più chat servite dallo stesso kernel: non verificato.

**Memoria del revisore**: ho aggiunto in fondo a `/home/user/Gas/.claude/agents/memoria_revisore.md` la riga #1025 e una lezione nuova: quando si contamina lo strumento che conferma un oggetto, va provata l'azione successiva dell'operatore sullo stesso oggetto. Il file è modificato solo nel working tree: niente stage, niente commit, come chiesto. Non ho lanciato `scripts/commit_memoria_revisore.sh`. Nota: in memoria c'è già una riga «#1025-S» di un'altra sessione; ho usato «#1025» come indicato.

File della sonda e dei mutanti:
- `/tmp/claude-0/s/503663808920/scratchpad/sonda1025.py`
- `/tmp/claude-0/s/503663808920/scratchpad/mut1025.py`
- log: `/tmp/claude-0/s/503663808920/scratchpad/k1025_m1.log`, `/tmp/claude-0/s/503663808920/scratchpad/k1025_m2.log`, `/tmp/claude-0/s/503663808920/scratchpad/k1025_m3.log`

Review #1027 (secondo giro, diff non committato), verdetto integrale:

## VERDETTO: BOCCIATO

Review #1027, secondo giro della #1025. Diff staged su `claude/fida-da-telegram` (PR #508), sopra 64bd157a: 2 file, +48/−1. Lo sha256 del diff staged è 65abe5be..., uguale alla copia /tmp/claude-0/s/503663808920/staged1027.diff, e non è cambiato dopo che ho scritto la mia riga. modules/gate/gate.py è uguale a HEAD. Prima della review ho letto CLAUDE.md (sez. 5, 8, 9), la voce #508 di reports/stato_progetto.md e la riga #1025 della memoria.

**Motivo bloccante B-1027-1 (MEDIA, regressione sul percorso della firma in una fetta di sicurezza).** Il nuovo ramo per `fida_contatto` in `_storia_esito_firma` riscrive la notizia per tutti i chiamanti, non solo per l'esito dopo il reclamo. L'ho provato con una sonda su 5 percorsi (/tmp/claude-0/s/503663808920/scratchpad/r1027/sonda.py).
- **Rifiuta dell'operatore:** nella storia il modello legge «l'operatore l'ha APPROVATA via Telegram ma NON è stata eseguita (lead cambiato, assente o esito incerto)». A HEAD leggeva «l'ha RIFIUTATA».
- **Firma non riconosciuta** (utente fuori da TELEGRAM_ALLOWED_IDS): anche qui il modello legge «APPROVATA». Così sparisce dalla storia un evento di sicurezza, che resta solo in gas_debug.log.
- **Argomenti non integri:** stesso problema (la riga che sovrascrive è la stessa).
- **Recupero con esito incerto:** la notizia dice «NON è stata eseguita», mentre la presa d'atto dice «partita, esito INCERTO». Le due righe si contraddicono, e si perde la nota «riscritto dal registro».

È un messaggio del kernel falso sulla decisione dell'operatore. Il modello lo tratta come fonte fidata e lo ripete all'operatore.

**Correzione (provata):** aggiungere `and out is not None` alla condizione in gas.py:4671. Solo l'esito dopo il reclamo porta args e output; gli altri chiamanti passano già `out=None` e notizie senza dati di terzi. L'ho provata sull'indice esportato con la correzione:
- kernel 1432 PASS, 0 FAIL;
- sonda giusta su tutti e 5 i percorsi (RIFIUTATA / firma non riconosciuta / lead cambiato / recupero incerto con la sua notizia / eseguita «di nuovo fidato»);
- chiave mai nella storia, finestra pulita.

Serve anche un test sul Rifiuta di `fida_contatto`: la notizia deve dire RIFIUTATA e mai APPROVATA. Mutante da uccidere: togliere `out is not None`.

**Elementi del diff esaminati**
- `gas.py:4671` — ramo `fida_contatto` in `_storia_esito_firma`: azzera `out` e mette una notizia fissa. Rischio: sovrascrive la notizia di ogni chiamante. Esito: **blocco** (B-1027-1). Il percorso eseguito invece è giusto: nella storia restano solo notizia e presa d'atto, ruoli `['user','assistant']`, chiave assente.
- `gas.py:4676` — `out = None`: niente blocco tool_call/tool, quindi niente args né output di terzi e finestra pulita. Rischio: un altro percorso potrebbe ancora far entrare la chiave. Esito: ok. Il blocco tool lo crea solo `out is not None` e la sonda conferma su tutti i percorsi.
- `gas.py:3452` — `fida_contatto` nella tupla F-diario-eco di `_esito_diario`: nel diario solo [OK]/[KO]. Rischio: un esito sbagliato nel recupero. Esito: ok. Il recupero legge "[OK]", che non inizia con [KO], quindi stato «finita».
- `gas.py:3412` — ramo in `_riassumi_args`: solo `_chiave_diario`, mai la scheda. Rischio: la scheda finisce nel diario. Esito: ok (T130g).
- `tests/test_unit_kernel.py:16936` — T130g: chiave ostile, diario e storia puliti, finestra pulita (`tests/test_unit_kernel.py:16946`), lead ancora fidato dopo `imposta_stato_contatto` (il caso (a) di R-1025-1). Rischio: il test copre solo il percorso felice. Esito: **riserva**. Non prova il Rifiuta né la firma non riconosciuta, per questo il bug passa con 1432/0.
- Contesto, i chiamanti colpiti: `gas.py:4744` (Rifiuta), `gas.py:4756` (firma non riconosciuta), `gas.py:4763` (non integri), `gas.py:4917` (recupero). `modules/gate/gate.py:93`: `fida_contatto` resta IRREVERSIBLE e fuori da `UNTRUSTED_INPUT_TOOLS`, ok.

**Risposte alle tue domande**
1. **`recupera_esito_firma`:** no, la notizia fissa non va bene lì. Nel caso «finita» va bene. Nel caso «incerta» crea la contraddizione descritta sopra; con «già notificato» perde la nota «riscritto». Il recupero non mette mai args né output in storia, quindi non serve sovrascrivere niente. Con la correzione tiene la sua notizia.
2. **Notizie «incerta»:** da `applica_firma` non esistono per fida (incerta vale solo per run_command e manutenzione). Dal recupero invece sì: esito mai registrato dopo il reclamo diventa «[KO] interrotta… esito incerto». Il ramo è quindi raggiungibile, e il testo «NON è stata eseguita (… o esito incerto)» lì è sbagliato.
3. **Test che dipendono dalla vecchia notizia di fida:** nessuno. In tests/ `fida_contatto` compare solo in T130 e in `fida_contatto_cmd` (T74), e nessun test controlla il testo della notizia.

**Mutanti** (indice esportato, suite kernel completa per ciascuno): ramo in `_storia_esito_firma`, tupla, ramo di `_riassumi_args`. Uccisi 3 su 3, ciascuno solo da T130g. Indice senza modifiche 1432/0.

**Cosmetiche** (da sistemare con la correzione, non bloccano):
- «o esito incerto» nella notizia di fida non sarà più raggiungibile e si può togliere.
- La docstring di `_storia_esito_firma` (blocco tool_call+tool «SOLO dopo il reclamo») non cita l'eccezione di `fida_contatto`.

**Cosa NON ho verificato**
- Il bridge Telegram vero (bot.py con click reali) e il Mac: ho provato `applica_firma` e `recupera_esito_firma` direttamente sul kernel, con `invia_read_back` finto.
- La suite gate/telegram_voce/notte/sottofondo: non l'ho rilanciata, perché il diff non tocca quei moduli; ho preso per buono il tuo 1617 passed.
- Il percorso «argomenti non integri»: non l'ho sondato a runtime. La conclusione viene dalla lettura del codice: stesso schema `out=None` del Rifiuta, che invece ho provato.

**Memoria:** riga `#1027 — 2026-12-18 — BOCCIATO — …` più una lezione, in coda a /home/user/Gas/.claude/agents/memoria_revisore.md. Sono solo nel working tree: non committate né messe in stage, come hai chiesto, quindi `commit_memoria_revisore.sh` non l'ho lanciato. L'indice è intatto (sha256 65abe5be).

File utili: /home/user/Gas/gas.py, /home/user/Gas/tests/test_unit_kernel.py, /tmp/claude-0/s/503663808920/scratchpad/r1027/sonda.py, /tmp/claude-0/s/503663808920/scratchpad/r1027/fix/gas.py (variante corretta provata).

## §5 DELTA TEST DEL MOTORE

- Kernel (`tests/test_unit_kernel.py`, script): 1419 PASS prima della fetta (main d15a871c) → 1431 PASS dopo la #1022 → 1433 PASS, 0 FAIL dopo bb20ac0f (T105g7-T105g11, T72g2, T130a-h).
- Dopo bb20ac0f: gate + telegram_voce 1053 passed (e 1617 con notte e sottofondo sul giro #1025).
- Dopo le correzioni #1022: Telegram voce + notte + sottofondo + gate 1617 passed.
- Dopo il merge della #506: voice_server + voce_ascolto + telegram_voce 948 passed; kernel 1431/0 e voice_server + voce_ascolto 749 passed (revisore #1023-merge).
- Nessun FAIL fuori scope.

## §6 STATO CI

Run sul branch al momento della scrittura (`gh api repos/Gasss23/Gas/actions/runs?branch=claude/fida-da-telegram`):

```
50250460073 verifica-bot 64bd157a completed success
50250447657 verifica-bot 64bd157a completed skipped
50250445616 CI 64bd157a completed success
50249904612 verifica-bot bd5e4647 completed skipped
50249899825 CI bd5e4647 completed failure
```

- 64bd157a (fine-task precedente): CI success (unit-suite, handoff-check), verifica-bot success (APPROVATO CON RISERVE).
- bd5e4647: handoff-check failure atteso (handoff di main a quello SHA), poi superato da 64bd157a.
- bb20ac0f, 653f070a e il commit di fine-task: run non ancora disponibile alla scrittura dell'handoff (pushati insieme: la run testerà solo la testa).
- Gli altri commit di sessione: nessuna run sul loro SHA (pushati insieme a bd5e4647 o a 64bd157a).

## §7 RISERVE APERTE

- R-1019-1 BASSA (effetti voluti e dichiarati della contaminazione per sessione: azioni incerte alla firma fino a /clear, lead della sessione «non fidati» da confermare con /fida, segno ereditato da compressioni, sottofondo, terminale e voce di casa).
- R-1019-2, R-1019-3 COSMETICHE (/fida prima della gestione del «sì» di un annullo; risposta «Uso» per una chiave oltre 500 caratteri; esito nel diario con la chiave).
- R-1022-1 BASSA (4 delle 5 uscite d'errore con l'avviso senza un test per uscita), R-1022-2 COSMETICA (cintura «non effimero» senza test; righe non riallineate).
- Secondo passaggio di M1 sulla #508: (1) MEDIA e (2) BASSA chiuse in bb20ac0f; (3) solo l'eccezione resta (limite dichiarato); (4) limite dichiarato; (5) COSMETICA aperta («già in attesa» non rimanda la scheda).
- Bot su 64bd157a: V-1 BASSA (segni vecchi della #505: dopo il pull un /clear nella chat), V-2 COSMETICA («/fida» + a capo). Verifica esterna su 64bd157a (issuecomment-7834058130): V-1 BASSA (§6 superato, corretto qui), V-2 BASSA (messaggio modificato compresso: riflessione non fidata fino a /clear), V-3 COSMETICA.
- R-1028-1, R-1028-2 COSMETICHE. R-1025-1 superata, R-1025-2 senza oggetto, B-1027-1 chiusa.
- Chiuse: R-1020-1, R-1021-1..4, R-1023m-1 (stato aggiornato con la #506 e le sue riserve). R-1019-3 (esito nel diario con la chiave) chiusa in bb20ac0f.
- Limiti dichiarati: l'avviso si perde solo se un'eccezione esce dal kernel o dal bot; scheda troppo grande → richiesta revocata (`gas fida-contatto` dal terminale); non verificati Telegram vero e più chat sullo stesso kernel.
- Dalla #494 resta la riserva (2) di M1 (figlio della prova che riparte da 0 col tetto a mezzanotte).

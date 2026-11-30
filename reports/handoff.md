# HANDOFF — Dossier di fine sessione

**Sessione:** 2026-11-30 — Mani alla voce: note cosmetiche dei revisori (ramo `claude/mani-voce-cosmetiche`, sopra #420 … #415, non mergiate: ne contiene i commit)

---

## §0 DECISIONI UMANE RICHIESTE

1. Regola della notte del 29/11 (M1): niente merge da parte dell'agente e niente attivazione; domattina l'operatore legge e dà l'ok.
2. Merge, in ordine: #415 (F4), #416 (conferma dell'annullo a voce), #417 (F5 fantasma), #418 (note basse), #419 (correzioni dei verificatori), #420 (richieste bloccate, #905-MV), poi la PR di questo ramo (cosmetiche, #906-MV APPROVATO).
2bis. **Verifica esterna #419 V-1, gravità media, aperta:** `.claude/esecutore_richieste.md` va aggiunto a `MACCHINA_BOT` in `scripts/bot_esito.py` prima di attivare F5. Il bot ha BOCCIATO la #419 per questo (6daa889d). Via (a) di M1: la corregge la sotto-chat del bot in una PR separata; dopo il suo merge si porta main in #419/#420 e si rilancia il bot. Revisore: #897-MV e #898-MV APPROVATO.
3. **Prerequisito di F5 (R-896MV-2):** Gas sul Mac e l'esecutore cloud devono scrivere su GitHub con due login DIVERSI. Con lo stesso login il codice non mergia mai. Serve un account o una GitHub App separata: decisione dell'operatore.
4. Attivazione di F5: passi esatti nel piano §7 (add_repo del repo delle richieste, ambiente con `GAS_RICHIESTE_REPO`/`GAS_LOGIN`/`GAS_LOGIN_ESECUTORE`, prova a mano con `fire_trigger`, poi create_trigger `CRON_TZ=Europe/Rome 17 8-21 * * *`). Li esegue M1 solo dopo l'ok.
5. Sul Mac, dopo i merge: `GAS_RICHIESTE_AUTORI` nel `.env` (anche il login dell'esecutore), poi riavvio del bot Telegram e del server voce.

---

## §1 SCOPE & ESITO FETTE

- **F2-bis (PR #411)**: `FATTA` — 887fcc0d, 93f7650f, 80d1e2b5; revisore #873-MV … #878-MV.
- **F3 (PR #412)**: `FATTA` — 6fce9e43, 9f4650d6; revisore #879-MV … #883-MV.
- **F3b — esiti a voce e annullo a voce**: `FATTA` — 28947ffc; revisore #884-MV → #885-MV APPROVATO.
- **F4 — «mergia N» / «no N»**: `FATTA` — 2863bf4c; revisore #888-MV → #889-MV APPROVATO CON RISERVE (chiude R-883MV-1).
- **Conferma dell'annullo a voce + titolo nel merge (decisioni del 29/11)**: `FATTA` — baf4b0a6; revisore #894-MV → #895-MV APPROVATO.
- **F5 — esecutore nel cloud, versione fantasma**: `FATTA` — dc93f942; revisore #896-MV → #897-MV APPROVATO. NON attivo (nessun trigger, add_repo o credenziale).
- **Correzione del bot #416 V-1** (turno «mergia N» che fa cadere la conferma sul Mac): `FATTA` — ad289dcf; revisore #898-MV APPROVATO.
- **Note basse vecchie** (R-881MV-1, «no N» senza domanda, domande nello stato): `FATTA` — e1813f1e; revisore #899-MV → #900-MV APPROVATO.
- **Correzioni dei verificatori su #417 e #418**: `FATTA` — 469be83a (richieste bloccate, SHA fullmatch; #901-MV → #902-MV), e3e5c322 (potatura che salva le domande vive; #903-MV), aa4700aa (prompt dell'esecutore nel perimetro, check per app; #904-MV).
- **Note cosmetiche dei revisori**: `FATTA` — 8c8eb166; revisore #906-MV APPROVATO.
- **Verifica esterna #419 V-2 e V-4**: `FATTA` — try per issue in `prese_bloccate`, avviso dal primo PRESA; revisore #905-MV APPROVATO.

---

## §2 GIT DIFF --STAT (sessione)

```
 .claude/agents/memoria_revisore.md |  29 ++
 .claude/esecutore_richieste.md     |  56 ++++
 .claude/perimetro_review.txt       |   1 +
 .github/workflows/ci.yml           |   8 +
 .gitignore                         |   2 +
 gas.py                             |   4 +
 modules/sviluppo/cassetta.py       | 331 ++++++++++++++++++++-
 modules/sviluppo/esecutore.py      | 410 ++++++++++++++++++++++++++
 modules/sviluppo/esiti.py          |  22 +-
 modules/telegram/bot.py            |  71 ++++-
 modules/voice/server.py            |  60 +++-
 reports/diff_sessione.md           |  26 +-
 reports/handoff.md                 | n/d
 reports/mani_voce_piano.md         |  56 +++-
 reports/stato_progetto.md          |   4 +-
 reports/ultimo_report.md           |  46 ++-
 tests/test_unit_cassetta.py        | 568 ++++++++++++++++++++++++++++++++++++-
 tests/test_unit_esecutore.py       | 407 ++++++++++++++++++++++++++
```

NB: dal merge di main (c00eb3e8) §2 e §3 sono calcolati da `origin/main`: i file e i commit di #411, #412 e #414 sono già su main. Regola «n/d» — il conteggio di `reports/handoff.md` non è misurabile mentre lo si scrive; tolta la riga di totale.

## §3 GIT LOG --ONELINE (sessione)

```
15c10e06 docs(fine-task): report — note cosmetiche dei revisori
8c8eb166 chore(sviluppo): cosmetiche dei revisori — nome della variabile, log della issue saltata, tetto letto dalla funzione vera
c9dc5692 chore(revisore): memoria review #906 — APPROVATO
49ce5430 docs(fine-task): handoff — richieste bloccate più robuste (verdetto #905-MV)
3f70c5d0 docs(fine-task): report — richieste bloccate più robuste (verifica esterna #419)
9d8a48b7 fix(sviluppo): una issue strana non azzera le richieste bloccate, l'avviso parte dal primo PRESA (verifica esterna #419 V-2, V-4)
71e65ef9 chore(revisore): memoria review #905 — APPROVATO
6daa889d docs(fine-task): handoff — correzioni dei verificatori (verdetti #901-MV … #904-MV)
947dfef6 docs(fine-task): report — correzioni dei verificatori su #417 e #418
aa4700aa fix(sviluppo): prompt dell'esecutore nel perimetro di review, check contati solo dall'app giusta (verifica esterna #418 V-2, V-3)
e7a2599c chore(revisore): memoria review #904 — APPROVATO
e3e5c322 fix(sviluppo): la potatura non tocca mai una domanda di merge viva, le altre per data più recente (bot #418 V-1)
efce8274 chore(revisore): memoria review #903 — APPROVATO
469be83a fix(sviluppo): richieste prese e mai finite segnalate dopo 6 ore, due PRESA senza avvisi doppi, SHA senza a capo finale (bot e verifica esterna #417)
2580ecc3 chore(revisore): memoria review #902 — APPROVATO
1a58e3d8 chore(revisore): memoria review #901 — APPROVATO CON RISERVE
23d60745 docs(fine-task): handoff — note basse (verdetti #899-MV, #900-MV)
acfdfff7 docs(fine-task): report — note basse chiuse
e1813f1e fix(sviluppo): note basse — pagina precedente riletta (R-881MV-1), domande potate oltre 1000, suggerimento su «no N» senza domanda
bb4a3eb4 chore(revisore): memoria review #900 — APPROVATO
ddd5713a chore(revisore): memoria review #899 — APPROVATO CON RISERVE
9634e40c docs(fine-task): handoff — F5 fantasma (verdetti #896-MV … #898-MV)
038cd7ca docs(fine-task): report — F5 fantasma e correzione del bot #416
ad289dcf fix(voce): sul Mac anche il turno «mergia N» fa cadere la domanda di annullo in attesa (bot #416 V-1)
af9d63b9 chore(revisore): memoria review #898 — APPROVATO
dc93f942 feat(sviluppo): mani alla voce F5 in versione fantasma — regole deterministiche dell'esecutore, prompt fisso, ESITO mergiata con SHA (niente trigger)
f02be9bc chore(revisore): memoria review #897 — APPROVATO
38a5e231 chore(revisore): memoria review #896 — APPROVATO CON RISERVE
1f0d8538 docs(fine-task): report e handoff — annullo a voce con conferma (decisioni del 29/11)
baf4b0a6 feat(voce): annullo a voce con conferma («sì» nel turno dopo, entro 60 s, stesso mittente); titolo della richiesta nella risposta al merge (decisioni del 29/11)
36bc6d48 chore(revisore): memoria review #895 — APPROVATO
ec6bf272 chore(revisore): memoria review #894 — APPROVATO CON RISERVE
5284e098 docs(fine-task): handoff della #415 dopo il merge di main (#411, #412, #414 su main)
c00eb3e8 Merge di origin/main (PR #411, #412, #414 mergiate) nel ramo della #415: nessuna differenza di contenuto
34430330 docs(fine-task): report e handoff dopo la correzione della risposta persa (bot #415)
a9af5afa fix(sviluppo): risposta persa o 5xx di GitHub sul comando: la prenotazione resta, niente secondo comando opposto (bot #415 su 99b50bc9, R-889MV-1, R-892MV-1)
08356205 chore(revisore): memoria review #893 — APPROVATO
b0c87fed chore(revisore): memoria review #892 — APPROVATO CON RISERVE
99b50bc9 docs(fine-task): report e handoff dopo la correzione del mittente (bot #415)
005f87c6 fix(telegram): annullo e merge solo dal mittente ammesso e mai da messaggi inoltrati; domanda di merge su disco subito dopo l'avviso (bot #415 V-1, V-4)
1d85d669 chore(revisore): memoria review #891 — APPROVATO
4991d780 docs(fine-task): report e handoff dopo la correzione del bot sulla #415
c247aba7 fix(sviluppo): domanda di merge che scade dopo 7 giorni, «mergia N» mai al modello sul Mac (seguito e testo scritto), test sulla regola nel prompt (bot #415)
fa7454d4 chore(revisore): memoria review #890 — APPROVATO
c3af7792 docs(fine-task): report e handoff — mani alla voce F4 («mergia N» / «no N»)
2863bf4c feat(sviluppo): mani alla voce F4 — «mergia N» / «no N» dall'operatore su Telegram, solo per la PR della domanda vera
a0a88e87 chore(revisore): memoria review #889 — APPROVATO CON RISERVE
e8ce313f chore(revisore): memoria review #888 — APPROVATO CON RISERVE
```

NB: il commit di fine-task che contiene questo file non compare in questo log, per costruzione.

## §4 VERDETTO DEL REVISORE (per commit motore)

I verdetti delle PR #411, #412 e #414 (#873-MV … #887-MV) sono nei loro handoff, ormai su main (git log). Qui restano quelli dei commit motore della #415:
- 2863bf4c (F4): #888-MV e #889-MV (secondo giro sullo stesso diff staged).
- c247aba7 (dopo il bot e la verifica esterna sulla #415): #890-MV.
- 005f87c6 (dopo il bot sulla #415 su 4991d780, BOCCIATO per V-1): #891-MV.
- a9af5afa (dopo il bot sulla #415 su 99b50bc9): #892-MV e #893-MV (secondo giro sullo stesso diff staged).
- baf4b0a6 (conferma dell'annullo a voce, ramo `claude/mani-voce-conferma`): #894-MV e #895-MV (secondo giro sullo stesso diff staged).
- dc93f942 (F5 fantasma, ramo `claude/mani-voce-f5`): #896-MV e #897-MV (secondo giro sullo stesso diff staged).
- ad289dcf (bot #416 V-1): #898-MV.
- e1813f1e (note basse, ramo `claude/mani-voce-basse`): #899-MV e #900-MV (secondo giro sullo stesso diff staged).
- 469be83a (ramo `claude/mani-voce-presa`): #901-MV e #902-MV (secondo giro sullo stesso diff staged).
- e3e5c322: #903-MV.
- aa4700aa: #904-MV.
- 9d8a48b7 (ramo `claude/mani-voce-bloccate`): #905-MV.
- 8c8eb166 (ramo `claude/mani-voce-cosmetiche`): #906-MV.

## VERDETTO: APPROVATO CON RISERVE

Review #888-MV. Ho esaminato il diff staged sul ramo claude/mani-voce-f4 (+259/−11, 6 file).

**Elementi del diff esaminati**
- `modules/sviluppo/cassetta.py:398` — prima dell'invio nello stato va solo la lapide (pr None). Rischio: che resti una domanda fantasma se l'avviso non parte. Esito: ok. Sull'invio fallito si torna a `domande_prima`. Se la scrittura finale fallisce resta la lapide, quindi il «mergia» viene rifiutato (il test modificato in tests/test_unit_cassetta.py:588 lo prova).
- `modules/sviluppo/cassetta.py:425` — la PR viene ricordata solo dopo `inviati += 1`, sullo stesso dizionario `domande` che finisce in `stato["domande"]` nella scrittura finale. Rischio: perdita della PR per un `return` anticipato al giro dopo. Esito: ok, e si perde in modo sicuro (domanda rifiutata, mai inventata).
- `modules/sviluppo/cassetta.py:663` — `richiesta_della_pr` confronta la PR con le domande vere e scarta le coppie (richiesta, quando) che hanno già una risposta. Rischio: merge di una PR mai proposta, oppure di una domanda superata da un esito più recente. Esito: ok. Una lapide (pr None) non corrisponde mai e un esito nuovo cambia «quando», quindi riapre la domanda in modo corretto. Riserva R-888MV-1 qui sotto.
- `modules/sviluppo/cassetta.py:682` — il comando viene ricordato in locale solo dopo il POST 201; se la scrittura fallisce resta solo un warning nel log. Rischio: comando ripetuto. Esito: riserva R-888MV-2.
- `modules/sviluppo/cassetta.py:608` — `_comandi` legge un file illeggibile come lista vuota. Rischio: è fail-open rispetto al vincolo «una volta sola». Esito: riserva R-888MV-2.
- `modules/telegram/bot.py:988` — annullo e merge passano prima del modello, e un messaggio modificato viene rifiutato prima di qualsiasi azione. Rischio: che un messaggio modificato faccia scattare il comando. Esito: ok. Su un messaggio modificato `annulla_parlato` arriva solo al ramo senza numero, che dà la risposta fissa e non fa niente.
- `modules/telegram/bot.py:1072` — il merge vale anche nei vocali Telegram, che passano dopo il controllo della chat ammessa. Esito: ok. Il comando si usa una volta sola, quindi un vocale rielaborato riceve «già risposto».
- `modules/voice/server.py:1172` — al microfono del Mac «mergia/no N» riceve RISPOSTA_SOLO_TELEGRAM prima di `annulla_parlato` e non fa nessuna chiamata HTTP né scrittura. Esito: ok.
- `gas.py:436` — la regola nel prompt di base. Il prompt di base si aggiunge sempre, anche quando gas_identity.md c'è. Rischio: rompere i test del kernel. Esito: ok, `import gas` funziona e l'unico test che legge il prompt (tests/test_unit_kernel.py:8818) cerca altre stringhe.
- Concorrenza: `rispondi_merge` legge lo stato del bot, che il thread di controllo scrive con `os.replace` atomico, quindi non può leggere un file a metà. Il file dei comandi lo scrive solo il thread principale del bot, perché anche i vocali passano da `_handle_update`. Il server voce non lo tocca. Esito: ok.

Prove: 117 passed in tests/test_unit_cassetta.py, 74 passed in tests/test_unit_telegram_voce.py, 0 caratteri invisibili nel diff.

**Riserve**
1. **R-888MV-1 BASSA** — `rispondi_merge` non controlla che la issue sia ancora aperta, con l'etichetta da-gas e senza `annullata`. Dopo «annulla richiesta 7», un «mergia 412» scrive comunque il comando MERGIA sulla issue chiusa: GitHub accetta commenti sulle issue chiuse. In più le domande non scadono mai: una domanda di mesi fa resta valida finché non arriva un esito più recente. La protezione oggi c'è solo in F5 (l'esecutore salta le annullate e ricontrolla §10). Basterebbe la stessa GET che fa `annulla` (stato open, etichette) prima del POST.
2. **R-888MV-2 BASSA** — il vincolo «una volta sola» vive solo in `.gas_richieste_comandi.json`. Se il file è corrotto viene letto come vuoto e tutte le domande aperte tornano rispondibili; se la scrittura fallisce dopo il POST, la stessa domanda accetta un secondo comando, anche un NO dopo un MERGIA, cioè due comandi contraddittori sulla issue. Correzione possibile: rifiutare quando il file c'è ma non si legge (solo FileNotFoundError vale come vuoto). Regola per F5: vale solo il primo COMANDO dopo l'ultimo ESITO.

**Note cosmetiche**: un «mergia N» mandato subito dopo l'avviso viene rifiutato finché il thread di controllo non fa la scrittura finale (si perde in modo sicuro, basta riprovare). «no 3» scritto come risposta qualunque viene intercettato con «Non ti ho chiesto il merge della PR #3». Un `pr: true` scritto a mano nello stato corrisponderebbe a «mergia 1», perché a differenza di `domanda_aperta` qui non c'è la guardia sul bool.

**Rischi esclusi**: non ho lanciato le suite complete del kernel e del server voce, perché sono già in corso in background dall'agente principale; della regola nel prompt ho verificato solo l'import e il test che legge il prompt. Il comportamento vero con GitHub, cioè un POST su una issue chiusa o bloccata e la lettura dei COMANDO da parte dell'esecutore, non l'ho verificato: senza rete e senza repo delle richieste qui non si può riprodurre, e quella parte è di F5.

La memoria è aggiornata (riga #888-MV più una lezione) e committata in e8ce313f.

## VERDETTO: APPROVATO CON RISERVE

Review #889-MV, secondo giro di F4: diff staged completo sul ramo claude/mani-voce-f4 (+311/−11, 6 file). R-888MV-1 e R-888MV-2 sono chiuse e la guardia sul bool c'è. Resta un caso raro e una riserva BASSA, sotto.

Risultati: 195 test passati (tests/test_unit_cassetta.py e tests/test_unit_telegram_voce.py), 0 caratteri invisibili nel diff.

**Punti del diff controllati**
- `modules/sviluppo/cassetta.py:682` — prima del POST ora c'è una GET sulla issue: deve essere aperta, con l'etichetta da-gas, senza `annullata` e non una PR. Se la GET fallisce o la issue non va bene, non parte niente. Il rischio era il «mergia» dopo un «annulla richiesta». Esito: ok, R-888MV-1 chiusa, la prova il nuovo test della richiesta annullata o chiusa.
- `modules/sviluppo/cassetta.py:691` — il comando si prenota in locale prima del POST; se la prenotazione non si scrive non si fa niente. Un file c'è ma non si legge dà None, e allora nessun comando nuovo (`modules/sviluppo/cassetta.py:646` in `richiesta_della_pr`, ripetuto a :694). Il rischio era il doppio comando con il file corrotto o non scritto. Esito: ok, R-888MV-2 chiusa.
- `modules/sviluppo/cassetta.py:702` — se il POST non risponde 201 la prenotazione si toglie, così l'operatore può riprovare. Il rischio è che non si sappia se il commento è stato scritto davvero. `_http` (modules/sviluppo/richieste.py:58) non solleva mai eccezioni e dà 0 su rete giù o timeout. Esito: riserva R-889MV-1.
- `modules/sviluppo/cassetta.py:650` — un `pr` booleano nello stato non corrisponde più a «mergia 1». Esito: ok.
- Le parti non cambiate dal giro #888 restano ok: niente merge al microfono del Mac (`modules/voice/server.py:1172`), il bot che intercetta merge e annullo prima del modello e rifiuta i messaggi modificati (`modules/telegram/bot.py:988`), la regola nel prompt (`gas.py:436`).
- Concorrenza: invariata. Il file dei comandi lo scrive solo il thread principale del bot; lo stato del bot qui si legge soltanto, e la scrittura è atomica con `os.replace`. Esito: ok.

**Riserve**
1. R-889MV-1 BASSA: se il POST va a buon fine ma la risposta si perde (timeout, codice 0), la prenotazione viene tolta. La stessa domanda può allora ricevere un secondo comando, anche opposto (un NO dopo un MERGIA già scritto). Due rimedi possibili:
   - regola per F5: vale solo il primo COMANDO dopo l'ultimo ESITO sulla issue;
   - oppure tenere la prenotazione quando il codice è 0.

**Note cosmetiche**: con il file dei comandi illeggibile l'operatore riceve «non ti ho chiesto / già risposto» invece di «elenco illeggibile», perché `richiesta_della_pr` esce prima. Oltre COMANDI_MAX (200) le risposte più vecchie si dimenticano, cosa irrilevante in pratica. La scelta di non dare una scadenza alle domande è accettabile: ogni esito nuovo le riapre o le chiude, e F5 ricontrolla §10.

**Rischio escluso**: non ho lanciato le suite complete del kernel e del server voce, che l'agente principale ha in corso in background. Non ho verificato il comportamento reale di GitHub (commenti su issue bloccate, lettura dei COMANDO da parte dell'esecutore) perché qui non c'è il repo delle richieste: è materia di F5.

Memoria aggiornata (riga #889-MV più una lezione) e committata in a0a88e87.

## VERDETTO: APPROVATO

Review #890-MV. È il terzo giro di F4 dopo il bot della PR #415. Ho esaminato il diff staged (`git diff --cached`, +103/−14) sul ramo claude/mani-voce-f4.

Elementi del diff esaminati:
- modules/sviluppo/cassetta.py:427 — scrive il campo «chiesto» (`_iso(ora)`) solo dopo che l'invio dell'avviso è riuscito, accanto a pr/quando. Rischio esaminato: `ora` non definita nel ramo. In realtà è definita all'inizio di controlla_esiti (modules/sviluppo/cassetta.py:290). Esito: ok.
- modules/sviluppo/cassetta.py:643 — `_domanda_fresca`, la scadenza di 7 giorni. Rischio esaminato: che sia davvero fail-closed. `str(None)` = "None" dà ValueError e quindi False. Una data oltre 5 minuti nel futuro dà False. Un `adesso` senza fuso dà TypeError, che il try esterno di richiesta_della_pr trasforma in None. Le domande già salvate da F3 senza «chiesto» non valgono più: è la scelta giusta (fail-closed), vanno rifatte da un esito nuovo. Esito: ok.
- modules/voice/server.py:990 — nel seguito, «mergia N» / «no N» riceve la risposta fissa RISPOSTA_SOLO_TELEGRAM e non arriva al modello; l'annullo nel seguito resta vietato. Rischio esaminato: che un errore faccia crashare. `_merge_dal_mac` (modules/voice/server.py:1176) intercetta l'eccezione, la logga e dà False. Effetto collaterale: un «no 12» detto nella stanza riceve una frase fissa invece del modello. È innocuo. Esito: ok.
- modules/voice/server.py:1017 — il testo scritto dal client del Mac (ramo JSON) ora passa da `_annulla_richiesta` prima di `cervello_voce`. Rischio esaminato: l'annullo si allarga a un canale nuovo. È accettabile per tre motivi:
  - il ramo arriva dopo l'autenticazione Bearer (modules/voice/server.py:799) e il server nasce su 127.0.0.1;
  - un testo digitato è una prova più forte del parlato del microfono, per cui l'annullo vale già da F3b;
  - il merge resta rifiutato anche qui.
  Esito: ok.
- tests/test_unit_cassetta.py:770 — guardia AST R-884MV-2 portata a 2 chiamate. Controlla che le chiamate siano esattamente 2, che una stia nel ramo else dell'`if` che contiene `_seguito` (cioè il ramo JSON) e che una resti dentro `if not self._seguito()`. Se qualcuno spostasse la chiamata del parlato nell'elif del seguito, `any(trovate)` diventerebbe False: la guardia regge. Esito: ok.
- tests/test_unit_cassetta.py:1002 — test sulla scadenza: un minuto oltre i 7 giorni la PR viene rifiutata senza scrivere niente; al sesto giorno passa; senza data o con data nel futuro, None. I test di cassetta ora usano datetime.now. Esito: ok.

Controlli fatti: tests/test_unit_cassetta.py dà 125 passed (rilanciato da me). Nel diff ci sono 0 caratteri Cf e nessuna parola di gravità maiuscola.

Note cosmetiche, nessuna bloccante:
1. Le domande scadute restano nello stato e nessuno le pulisce.
2. Un «no 12» scritto dal client del Mac per un altro motivo riceve la risposta fissa.
3. Il test di tests/test_unit_cassetta.py:1020 taglia il sorgente a stringhe ed è fragile ai cambi di testo; la guardia AST copre comunque lo stesso punto.

Rischi esclusi, cioè non verificati:
- Non ho rilanciato tests/test_unit_telegram_voce.py, voice_server, esiti e richieste: me l'hai chiesto tu (sono lunghi o già in corso in background).
- Non ho provato end-to-end il server voce sul Mac: non si riproduce in dev.
- Non ho verificato la regola per F5 in reports/mani_voce_piano.md: è fuori dal diff staged.

Memoria aggiornata: ho aggiunto la riga contatore #890-MV e una lezione (un campo nuovo usato per la scadenza deve rifiutare anche i dati scritti dalla versione precedente) in /home/user/Gas/.claude/agents/memoria_revisore.md. Ho lanciato scripts/commit_memoria_revisore.sh, che non ha stampato niente: il commit non l'ho controllato, verificalo con `git log -1`.

## VERDETTO: APPROVATO

Review #891-MV. Ho esaminato il diff staged su claude/mani-voce-f4 (PR #415): 3 file, +110/−8. Prima ho letto CLAUDE.md, stato_progetto.md (in modo mirato) e la mia memoria.

**Cosa ho esaminato nel diff**
1. `modules/telegram/bot.py:1062` — `_comandi_dal_mittente` dà il via solo se `from.id` è un intero vero (`_id_intero` scarta i booleani) ed è in `allowed`, e se il messaggio non ha nessuna chiave di inoltro (basta che la chiave ci sia). Qualunque eccezione dà False. Rischio esaminato: messaggi inviati a nome di un canale o di un amministratore anonimo. Lì `from` è un bot di sistema che non sta in `allowed`, quindi il comando viene rifiutato. Esito: ok.
2. `modules/telegram/bot.py:988` — a testo il controllo del mittente arriva dopo quello del messaggio modificato e prima di `annulla_parlato` / `rispondi_merge`. Rischio esaminato: un percorso che arrivi ad annullo o merge senza passare dal filtro. Il filtro usa gli stessi parser degli esecutori (`comando_annulla`, `e_comando_merge`, che è `esiti.comando_operatore`). Quindi ogni frase che `rispondi_merge` o `annulla` eseguirebbero passa prima dal controllo. Resta fuori solo l'aiuto «annulla richiesta» senza numero, che dà un testo fisso e non fa nessuna azione. `callback_query` va solo alla firma, e `allowed_updates` è limitato a message, edited_message e callback_query. Esito: ok.
3. `modules/telegram/bot.py:1095` — sul vocale, con `comandi_ok=False`, un comando riconosciuto riceve la risposta fissa `_COMANDO_SOLO_TUO` e il modello non parte. Rischio esaminato: che il nuovo default rompa altri chiamanti. L'unico chiamante fuori dai test è `modules/telegram/bot.py:941`, che passa il risultato di `_comandi_dal_mittente`. `modules/voice/server.py` non chiama `_gestisci_parlato`. I test esistenti sono stati aggiornati con `comandi_ok=True`. Esito: ok.
4. `modules/sviluppo/cassetta.py:428` — la domanda di merge va su disco subito dopo `inviati += 1`. Rischio esaminato: coerenza col ripristino a `domande_prima`. Il ripristino avviene solo nei due rami di fallimento, cioè quando lo stato non si scrive o l'avviso non parte, e tutti e due vengono prima di questo punto. Dopo un invio riuscito non si ripristina niente, quindi non c'è conflitto. Se la scrittura anticipata fallisce, la domanda resta in memoria e la scrittura finale ci riprova. Se fallisce anche quella, la domanda si perde e il merge viene rifiutato: è il comportamento fail-closed giusto. In quella scrittura il commento compare ancora tra i sospesi, ma è già tra i visti, quindi al giro dopo viene saltato e non riparte un secondo avviso (stesso comportamento della scrittura prima dell'invio). Esito: ok.
5. `tests/test_unit_cassetta.py:1042` — test su 5 casi (altro membro, mittente assente, id booleano, `forward_origin`, `forward_date`) × 2 comandi, sul vocale senza il via e sul caso buono. `tests/test_unit_cassetta.py:1095` verifica 3 scritture e la domanda che resta su disco anche quando la scrittura finale fallisce. Ho rilanciato `tests/test_unit_cassetta.py`: 128 passed. Esito: ok.

Controlli richiesti:
- nessun carattere invisibile (categoria Cf) nel diff;
- nessuna parola di gravità maiuscola nelle righe aggiunte;
- niente slicing della history e niente simulazione di tool;
- il cap di 10 iterazioni e `_get_window` non sono toccati.

V-2 e V-3, bot, basse, che restano aperte: le accetto come scelte da documentare in stato_progetto.md. Per V-2 la risposta fissa è più sicura del modello. Per V-3 la guardia AST copre lo stesso punto.

**Note cosmetiche, non bloccanti**
- In una chat di gruppo ammessa, l'operatore deve avere anche il proprio user id in `allowed`, altrimenti i suoi comandi vengono rifiutati. È fail-closed, va solo detto nella documentazione.
- Il type hint è `allowed: set` invece di `Set[int]`.

**Cosa NON ho verificato**
- Il comportamento reale di Telegram sui campi `from` e `forward_*` in gruppi, supergruppi e topic: non si riproduce in dev, mi sono basato sulla forma documentata dell'API.
- La suite del kernel, perché è già in esecuzione in background, e le suite telegram_voce e notte: ho preso per buoni i risultati dichiarati (202 e 238 passed).

**Memoria**
Ho aggiunto in `/home/user/Gas/.claude/agents/memoria_revisore.md` la riga contatore #891-MV e una lezione: il controllo d'autorizzazione va messo davanti agli stessi parser che eseguono il comando. È committata da `scripts/commit_memoria_revisore.sh` (1d85d669).

## VERDETTO: APPROVATO CON RISERVE

Review #892-MV, diff staged sul ramo claude/mani-voce-f4 (PR #415): cassetta.py e il test, +20 righe.

**Cosa ho controllato nel diff**
- `modules/sviluppo/cassetta.py:727`: con codice 0 la funzione esce senza togliere la prenotazione e senza scrivere un secondo POST. La risposta dice «Non so se la risposta è arrivata… controlla la issue». Rischio esaminato: un «no N» dopo un MERGIA forse scritto. Esito ok: il «no» successivo trova la domanda già risposta e viene rifiutato. Questo chiude R-889MV-1 lato Mac.
- `modules/sviluppo/richieste.py:75` (contesto, file non toccato): `_http` restituisce 0 per errori di rete, timeout e anche per un JSON illeggibile dopo un 201. Esito ok: anche un commento creato con il corpo della risposta guasto tiene la prenotazione. Il caso è coperto.
- Codici 4xx: per le POST i redirect diventano un HTTPError 3xx, che non scrive nulla (`_NoRedirect`). 403, 404, 410, 422 e 429 sono rifiuti che non creano il commento. Esito ok: togliere la prenotazione è giusto.
- Codici 5xx: con 502 o 504 del gateway di GitHub il commento può già essere stato creato. Il codice però toglie la prenotazione e risponde «risposta non scritta… Riprova». Esito riserva (R-892MV-1, sotto).
- `tests/test_unit_cassetta.py:1109`: con codice 0 controlla il messaggio, poi controlla che il «no 412» successivo riceva «già risposto» e che sulla issue ci sia un solo commento, MERGIA 412. Esito ok: i tre aspetti sono provati.
- Risultati: 129 passed in tests/test_unit_cassetta.py (rilanciato da me). Nel diff non ci sono caratteri Cf (cercati con `\p{Cf}`) né parole di gravità maiuscole.

**Riserve**
- R-892MV-1 BASSA: con un 5xx, e il commento magari già scritto, l'operatore riceve un'informazione forse falsa («non scritta») e la prenotazione cade. Il merge contro la volontà resta escluso solo grazie alla regola F5 «comandi discordanti o un NO = niente merge»:
  - MERGIA scritto, poi un «no» → niente merge, che è l'ultima volontà.
  - NO scritto, poi un «mergia» → niente merge, scelta prudente.
  - Due MERGIA → nessun danno.

  Oggi però quella regola sta solo nel piano, non nel codice né nel prompt fisso dell'esecutore. Correzione suggerita: trattare `codice >= 500` come lo 0, oppure scrivere la regola esplicitamente in `.claude/esecutore_richieste.md` quando si fa F5. Il 5xx va tracciato in stato_progetto.md.
- COSMETICA (piano, fuori dal diff staged): nel piano le frasi «vale solo il PRIMO COMANDO» e «un NO qualsiasi = niente merge» si sovrappongono. Meglio una regola sola: si mergia solo se tutti i comandi dopo l'ultimo ESITO sono MERGIA per la stessa PR.
- Nota: dopo uno 0 l'operatore non può più correggere da Telegram. Se il MERGIA era arrivato e cambia idea, gli restano «annulla richiesta N» o la issue a mano. Il messaggio lo indirizza alla issue.

**Cosa non ho verificato**
- Il comportamento reale di GitHub sui 5xx (se un 502 lascia davvero il commento): non è riproducibile in dev, quindi l'ho valutato come possibile.
- L'esecutore F5: non esiste ancora, quindi la regola dei comandi discordanti non è verificabile nel codice.

Memoria aggiornata in /home/user/Gas/.claude/agents/memoria_revisore.md: riga #892-MV più una lezione, cioè che un 5xx non prova che la scrittura non sia avvenuta e che solo i 4xx sono fallimenti certi. Ho lanciato `bash scripts/commit_memoria_revisore.sh`: non ha stampato nulla e non ho controllato con `git log` che il commit ci sia.

## VERDETTO: APPROVATO

Review #893-MV, secondo giro sul diff staged del ramo claude/mani-voce-f4 (PR #415), 22 righe aggiunte.

**Elementi del diff esaminati**
- `modules/sviluppo/cassetta.py:727`: `if codice == 0 or codice >= 500:` lascia la prenotazione e non scrive un secondo commento. Ho controllato che i codici sotto 500 diversi da 201 tolgano ancora la prenotazione: i 4xx (403, 404, 410, 422, 429) e i 3xx, che `_NoRedirect` trasforma in errore. Sono rifiuti senza scrittura, quindi toglierla è corretto. `codice` è sempre un intero (`modules/sviluppo/richieste.py:75` dà 0, `e.code` dà il codice HTTP). Esito ok: R-892MV-1 chiusa.
- `tests/test_unit_cassetta.py:1109`: test parametrizzato su 0/500/502/504. Per ciascun codice controlla il messaggio, che il «no 412» successivo venga rifiutato con «già risposto», e che sulla issue ci sia un solo commento (MERGIA 412). Esito ok.
- Piano `reports/mani_voce_piano.md` (fuori dal diff staged): ora c'è una regola sola. Si mergia SOLO se tutti i COMANDO dopo l'ultimo ESITO sono MERGIA per la stessa PR; un NO o comandi discordanti = niente merge. Il piano dice anche di scriverla nel prompt fisso `.claude/esecutore_richieste.md`. Esito ok: la cosmetica del #892 è chiusa.
- Ho rilanciato io i test: 132 passed in tests/test_unit_cassetta.py. Nel diff non ci sono caratteri Cf né parole di gravità maiuscole.

**Note cosmetiche (2)**
- Con un 5xx il messaggio dice «nessuna risposta da GitHub», ma una risposta c'è.
- La docstring del test cita solo il codice 0.

**Cosa non ho verificato**
- Il comportamento reale di GitHub sui 5xx: non è riproducibile in dev.
- La regola nel prompt dell'esecutore: F5 e `.claude/esecutore_richieste.md` non esistono ancora. Va controllata quando si fa F5.

**Memoria**: ho aggiunto la riga #893-MV a /home/user/Gas/.claude/agents/memoria_revisore.md e l'ho committata. Il git log conferma entrambi i commit: 08356205 (#893) e b0c87fed (#892). Il file non ha modifiche residue.

## VERDETTO: APPROVATO CON RISERVE

Review #894-MV sul diff staged `claude/mani-voce-conferma` (+299/−17: cassetta.py, telegram/bot.py, voice/server.py, test). Prima della review ho letto CLAUDE.md (sezioni 5, 8, 9), lo stato del progetto (voce «Mani alla voce») e la mia memoria (fino alla #893-MV).

**Elementi del diff esaminati**
- `modules/sviluppo/cassetta.py:635`. `Conferme.togli` toglie la domanda sotto lock e solo dopo controlla la scadenza. Rischio esaminato: due «sì» in parallelo, oppure un «sì» arrivato fuori tempo. Esito: ok. Il pop è atomico, quindi un solo turno riceve il numero. Una domanda scaduta viene comunque tolta (fail-closed), e un riavvio la dimentica.
- `modules/sviluppo/cassetta.py:619`. `_SI_RE` con `e_si` (al massimo 30 caratteri), letto insieme a `conferma_annullo` (`modules/sviluppo/cassetta.py:656`). Rischio esaminato: una frase che contiene «sì» conferma per sbaglio, oppure l'eco dell'altoparlante del Mac ripete la domanda. Esito: ok. Vale solo un «sì» / «confermo» intero. La domanda di Gas («Dimmi «sì» entro un minuto; …») non passa il controllo. `annulla()` ricontrolla al momento della conferma che il repo sia privato e che la issue sia aperta e di Gas. Ogni eccezione viene loggata e restituisce un testo di diniego (§9).
- `modules/sviluppo/cassetta.py:694`. `annulla_a_voce` registra la domanda (`metti`) solo dopo `_privato` e `_issue_annullabile` (`modules/sviluppo/cassetta.py:146`). Senza numero richiama `annulla_parlato`, che con `comando_annulla` a None non annulla mai, quindi dà solo l'aiuto. Rischio esaminato: un percorso a voce che annulla senza conferma. Esito: ok. Con grep, `annulla_parlato` resta chiamato solo da `modules/telegram/bot.py:1002` (Telegram scritto, immediato come deciso) e dall'interno di `annulla_a_voce` senza numero. Il refactor di `annulla()` mantiene gli stessi tre controlli.
- `modules/voice/server.py:978`. Nel seguito, `_conferma_nel_seguito` viene prima di `seguito_da_scartare`, agisce solo se c'è una domanda in attesa e non apre mai un annullo nuovo (`modules/voice/server.py:1213`). Fuori dal seguito, `_annulla_richiesta` prima consuma la domanda e poi può aprirne un'altra. Rischio esaminato: un «sì» detto nella stanza entro 60 secondi. Esito: ok, rischio accettabile. Serve un annullo chiesto prima con la parola di attivazione, Gas ripete ad alta voce numero e titolo, la finestra è di 60 secondi e conta solo un «sì» intero. L'annullo è reversibile (la issue si riapre a mano) e il limite è già dichiarato in stato_progetto. I canali «mac» e «tg:<chat>» sono separati (c'è un test).
- `modules/telegram/bot.py:986`. Con una domanda in attesa: un messaggio nuovo del mittente ammesso (`_comandi_dal_mittente`, cioè from.id ammesso e nessun inoltro) può confermare; un messaggio modificato o un mittente non ammesso la fanno cadere. Nel vocale non fidato (`modules/telegram/bot.py:1108`) la domanda cade e il vocale va al turno. Esito: riserva R-894MV-1 (sotto).
- `modules/sviluppo/cassetta.py:837`. Nella risposta a «mergia N» / «no N» compare il titolo della richiesta, preso dalla issue già letta con il GET del giro precedente e passato da `_citato`. Esito: ok.

**Riserve**
- R-894MV-1 (bassa): la domanda è legata alla chat, non al mittente. In una chat di gruppo con due user id in TELEGRAM_ALLOWED, il «sì» del secondo conferma l'annullo chiesto dal primo. In chat privata chat e mittente coincidono, quindi la richiesta «stesso canale e mittente» è rispettata solo lì. Correzione: salvare l'id del mittente con la domanda e confrontarlo alla conferma.
- Note cosmetiche:
  - I turni che escono prima del punto di consumo non fanno cadere la domanda: su Telegram `/clear`, `/notte` e `/compito`; sul Mac «pausa», la sola parola di attivazione, la trascrizione fallita e il tetto orario. Un «sì» subito dopo, entro 60 secondi, conferma ancora.
  - «sí» con l'accento acuto non viene riconosciuto (fail-closed).

**Controlli eseguiti**
- `tests/test_unit_cassetta.py`: 144 passed (voice_server e notte non rilanciati, come chiesto).
- Nessun carattere Cf nel diff.
- Nessuna parola di gravità maiuscola nelle righe aggiunte.
- Nessuno slicing della history e nessuna simulazione dell'output dei tool.

**Rischio escluso**
- Non ho verificato il comportamento reale sul Mac (durata della finestra del seguito, eco del TTS sul microfono, come Whisper trascrive «sì») né la presenza nel processo vero di Telegram di un thread separato per i vocali: non si riproduce in questo ambiente. Mi baso sul lock e sui test unitari.
- Non ho letto il diff non staged di `reports/mani_voce_piano.md` (non fa parte del perimetro staged).

**Memoria**
- Ho scritto la riga #894-MV e una lezione (la conferma va consumata in tutti i ritorni anticipati; il mittente va salvato con la domanda) in /home/user/Gas/.claude/agents/memoria_revisore.md.
- Commit `ec6bf272` («chore(revisore): memoria review #894 — APPROVATO CON RISERVE»), verificato con `git log`: tocca solo la memoria, l'index staged del motore è rimasto intatto.

## VERDETTO: APPROVATO

Review #895-MV, secondo giro sullo stesso diff staged (`claude/mani-voce-conferma`). La riserva bassa R-894MV-1 è chiusa: nel gruppo il «sì» di un altro mittente ammesso non conferma più l'annullo.

**Elementi del diff esaminati**
- `modules/sviluppo/cassetta.py:634`. `Conferme.metti` salva la domanda come (numero, scadenza, mittente). Rischio esaminato: una domanda aperta da un mittente e confermata da un altro. Esito: ok.
- `modules/sviluppo/cassetta.py:644`. `togli` toglie sempre la domanda e restituisce il numero solo se non è scaduta e se il mittente coincide. Rischio esaminato: il messaggio di un altro membro che lascia viva la domanda. Esito: ok, fail-closed. Anche quel messaggio consuma la domanda, che cade.
- `modules/telegram/bot.py:943` e `modules/telegram/bot.py:990`. Il from.id passa al vocale (con `mittente=`) e al ramo scritto. Il ramo del vocale non fidato (`modules/telegram/bot.py:1110`) chiama `togli(canale)` senza mittente: la domanda cade comunque. Una domanda con mittente None su Telegram non può nascere, perché senza from.id `comandi_ok` è False. Esito: ok.
- Sul Mac il mittente è None da entrambe le parti, e il canale «mac» non si raggiunge da Telegram. Esito: ok.
- `modules/sviluppo/cassetta.py:619`. `_SI_RE` ora accetta anche «sí» con l'accento acuto. Esito: ok.
- `tests/test_unit_cassetta.py:1262`. Gruppo con due ammessi: il «sì» del secondo non annulla e la domanda cade.

**Controlli eseguiti**
- `tests/test_unit_cassetta.py`: 145 passed.
- 0 caratteri Cf nel diff.

**Nota cosmetica**
- Il test del gruppo controlla solo il caso negativo. Il caso positivo (stesso mittente) è coperto solo in chat privata.
- I ritorni anticipati (/clear, /notte, pausa, ecc.) restano come cosmetica, documentata nel piano secondo quanto dichiarato. Non ho letto il piano.

**Rischio escluso**
- Non ho verificato il comportamento reale sul Mac e su Telegram (eco del TTS, durata del seguito, from.id nei gruppi veri): non si riproduce in questo ambiente.
- Non ho rilanciato telegram_voce né voice_server: per i 219 passed mi fido di quanto dichiarato.

**Memoria**
- Ho aggiunto la riga #895-MV in /home/user/Gas/.claude/agents/memoria_revisore.md.
- Commit `36bc6d48` («chore(revisore): memoria review #895 — APPROVATO»), verificato con `git log`.

## VERDETTO: APPROVATO CON RISERVE

Review #896-MV. Ho esaminato il diff staged (`git diff --cached`) sul ramo claude/mani-voce-f5: 6 file, +703/−3. Ho letto prima CLAUDE.md (sez. 5), lo stato di mani-voce in reports/stato_progetto.md e la memoria del revisore.

**Elementi del diff esaminati**
- `modules/sviluppo/esecutore.py:164-197` — `decidi_merge` prende l'ultimo ESITO scritto dal login dell'esecutore e chiede che proponga il merge (`propone_merge`, che vale solo per «pronta»). Poi raccoglie i COMANDO successivi del solo login di Gas (riga 189). Ne serve almeno uno, e tutti devono essere `("MERGIA", pr)` (riga 194).
  - Rischio esaminato: merge senza un MERGIA di Gas dopo l'ultimo ESITO, oppure merge doppio.
  - Esito: ok. Un NO o comandi discordanti bloccano. I COMANDO di altri login vengono scartati. L'ESITO «mergiata» diventa l'ultimo e chiude la domanda. Una PR già mergiata non passa i controlli.
- `modules/sviluppo/esecutore.py:209` — richiede `mergeable is True` e `mergeable_state == "clean"`. `mergeable` null, draft, blocked e unstable fermano tutti.
  - Rischio esaminato: stato di mergiabilità ambiguo.
  - Esito: ok. Il ruleset `main-lock` resta la barriera vera per un check `verifica-bot` falso pubblicato da un'altra app: «clean» richiede i check obbligatori dell'app giusta.
- `modules/sviluppo/esecutore.py:220` — legge solo i check del head. Con nomi doppi servono tutti success. `conclusion` null (check in corso) ferma.
  - Rischio esaminato: check doppi, rilanciati o di un altro SHA.
  - Esito: ok. L'endpoint dei check per commit dà di default solo l'ultimo run per nome, quindi un check rilanciato non lascia il vecchio fallito.
- `modules/sviluppo/esecutore.py:216` — «nessun commit dopo l'ESITO» confronta la data del committer con l'ora dell'ESITO.
  - Rischio esaminato: la PR mergiata non è quella approvata.
  - Esito: **riserva R-896MV-1**, sotto.
- `modules/sviluppo/esecutore.py:282` e `modules/sviluppo/esecutore.py:107` — il tetto conta i PRESA di tutto il repo con `since` = adesso − 24 h (`since` filtra su updated_at, che è sempre ≥ created_at) e li conta per giorno di Roma.
  - Rischio esaminato: un PRESA del giorno che resta fuori dalla finestra di lettura.
  - Esito: ok. Dentro la finestra 8-22 la mezzanotte di Roma è al massimo 23 ore indietro, anche col cambio d'ora. Più di 10 pagine danno «niente lavoro».
- `.claude/esecutore_richieste.md:16` e `.claude/esecutore_richieste.md:21` — il testo della issue è trattato come richiesta da valutare, non come ordine. Sono esclusi credenziali, gate, macchina del bot, CLAUDE.md e il prompt stesso. È vietato scrivere COMANDO. Il merge si fa con `sha=` fissato.
  - Rischio esaminato: margini dell'esecutore.
  - Esito: ok, a parte R-896MV-2 e le note sotto.
- `modules/sviluppo/esiti.py:35` e `modules/sviluppo/cassetta.py:546` — nuovo valore «mergiata», con frase scritta e frase a voce.
  - Rischio esaminato: che «mergiata» faccia nascere una domanda di merge.
  - Esito: ok. `propone_merge` richiede ancora «pronta».
- `.github/workflows/ci.yml:223` — nuovo step con `if: always()` e `pipefail`, come gli altri.
  - Esito: ok.

Test: 297 passati (esecutore, esiti, cassetta). Nel diff nessun carattere Cf e nessuna parola di gravità maiuscola.

**Riserve**
- **R-896MV-1 BASSA** — la data del committer la sceglie chi committa (`modules/sviluppo/esecutore.py:216`). Un force-push a uno SHA più vecchio, con CI verde, passa il controllo, e si mergerebbe un contenuto diverso da quello per cui l'operatore ha detto MERGIA. Soluzione: scrivere lo SHA del head nell'ESITO e confrontarlo col head vivo. Da fare prima dell'attivazione.
- **R-896MV-2 BASSA** — se `GAS_LOGIN` e `GAS_LOGIN_ESECUTORE` sono uguali, un COMANDO scritto per errore dall'esecutore autorizza il merge (`modules/sviluppo/esecutore.py:189`). Oggi lo ferma solo il prompt. Soluzione: rifiutare in codice i login uguali, oppure scrivere «due login diversi» come prerequisito nel piano §7.

**Note cosmetiche**
- `main` non ha un try. Un head null alla riga 315, o un numero di issue oltre PR_MAX in `scrivi_presa`, finiscono con un traceback invece del JSON (comunque non mergia).
- La base della PR (main) non viene controllata.
- Al passo 2b il prompt non ricontrolla un PRESA doppio scritto da due sessioni contemporanee.
- Se la scrittura dell'ESITO «mergiata» fallisce dopo un merge riuscito, la issue resta aperta in `non_ora` per sempre e l'operatore non viene avvisato.
- In `comando_merge` manca il controllo che il numero della issue non sia un bool.

**Rischio escluso**
- Non ho verificato il comportamento reale di GitHub: il filtro `since` su `issues/comments`, il default `filter=latest` dei check-runs, i valori di `mergeable_state` sul ruleset `main-lock`. Sono stati verificati solo contro la documentazione e i test con gh finto, perché in versione fantasma non c'è un repo delle richieste da interrogare.
- Non ho letto la modifica non staged di reports/mani_voce_piano.md (§7), perché è fuori dal diff sotto review.

**Memoria**
- Ho aggiunto la riga #896-MV e una lezione (la data di un commit non prova l'ordine degli eventi; serve lo SHA) in /home/user/Gas/.claude/agents/memoria_revisore.md.
- Commit della memoria verificato col git log: 38a5e231 «chore(revisore): memoria review #896 — APPROVATO CON RISERVE».
- Il diff staged del motore è rimasto intatto.

## VERDETTO: APPROVATO

Review #897-MV, secondo giro sul diff staged del ramo claude/mani-voce-f5 (8 file, +769/−9). Le due riserve della #896-MV sono chiuse. Resta una sola nota cosmetica.

**Elementi del diff esaminati**
- `modules/sviluppo/esiti.py:55` e `modules/sviluppo/esiti.py:163` — lo SHA nell'ESITO: 40 cifre esadecimali minuscole, una sola chiave per commento. `scrivi_esito` dà ValueError se lo SHA non va bene.
  - Rischio esaminato: SHA falso o fuori formato.
  - Esito: ok.
  - Lo SHA, già validato, finisce nel percorso dei check-runs: nessuna iniezione possibile nell'URL.
  - Gli ESITO senza SHA si leggono ancora, quindi cassetta non si rompe.
- `modules/sviluppo/esecutore.py:190` e `modules/sviluppo/esecutore.py:223` — un ESITO senza SHA non autorizza il merge. Il head vivo deve essere uguale allo SHA dell'ESITO, la base deve essere main (`modules/sviluppo/esecutore.py:220`) e i check si leggono su quello SHA.
  - Rischio esaminato: R-896MV-1 (force-push a un commit più vecchio, commit arrivati dopo l'ESITO).
  - Esito: ok, R-896MV-1 chiusa.
  - Nel prompt il merge si fa con `sha=` fissato, quindi un push arrivato dopo i controlli viene rifiutato da GitHub.
- `modules/sviluppo/esecutore.py:175` — con login di Gas e login dell'esecutore uguali (anche con maiuscole diverse) il merge è sempre negato.
  - Rischio esaminato: R-896MV-2.
  - Esito: ok, chiusa.
  - Nota: se i login sono uguali, `scegli` lavora comunque ma il merge non parte mai. È una scelta fail-closed coerente con il prerequisito scritto nel piano §7.
- `modules/sviluppo/esecutore.py:340` — `main` ha un try e risponde con un JSON di diniego (`da_mergiare` vuoto). Il numero della issue non può essere un bool.
  - Esito: ok.
- `.claude/esecutore_richieste.md:39` — al passo 2b, se c'è un secondo PRESA, la sessione si ferma.
  - Esito: ok.
- `modules/voice/server.py:1197` — «mergia N» al microfono del Mac viene rifiutato prima del controllo su root None (nota V-2 del bot #415).
  - Esito: ok. Il test nuovo in `tests/test_unit_cassetta.py` copre sia il rifiuto del merge sia l'annullo che resta None senza root.

Test rilanciati da me: esecutore, esiti, cassetta e telegram_voce, 377 passed. Nel diff nessun carattere Cf e nessuna parola di gravità maiuscola.

**Nota cosmetica**
- Se l'operatore manda MERGIA su un ESITO «pronta» senza SHA, `comando_merge` lo salta in silenzio: non finisce in `non_ora`. L'operatore non sa perché il merge non parte. Il prompt impone lo SHA, quindi è un caso residuo.

**Rischio escluso**
- Non ho verificato su GitHub vero il rifiuto del merge con `sha=` diverso dal head, né il filtro `latest` dei check-runs. In versione fantasma non c'è un repo delle richieste: li ho controllati solo sulla documentazione e sui test con gh finto.
- Non ho riletto il piano §7: è fuori dal diff staged.

**Memoria**
- Ho aggiunto la riga #897-MV in /home/user/Gas/.claude/agents/memoria_revisore.md (nessuna lezione nuova oltre la cosmetica).
- Il commit della memoria, f02be9bc «chore(revisore): memoria review #897 — APPROVATO», compare nel git log.
- Il diff staged del motore è rimasto intatto.

## VERDETTO: APPROVATO

Review #898-MV: diff staged sul ramo claude/mani-voce-f5, 2 file, +18/−2. La correzione chiude la nota V-1 del bot sulla #416: sul Mac un «sì» detto dopo un «mergia N» non conferma più un annullo in attesa.

**Elementi del diff esaminati**
- `modules/voice/server.py:1201`: nel ramo «mergia N», `CONFERME.togli("mac")` toglie la domanda di annullo prima di dare `RISPOSTA_SOLO_TELEGRAM`. Rischio esaminato: un «sì» nel turno dopo conferma ancora l'annullo. Esito: ok. La chiamata sta dentro il try, quindi un errore non fa crashare. `togli` con mittente None sul canale «mac» tira via la voce in ogni caso.
- `modules/voice/server.py:1226`: nel seguito, con root None, la domanda in attesa viene consumata e la funzione restituisce None. Rischio esaminato: una domanda che sopravvive al turno quando root manca. Esito: ok. Senza domanda in attesa il comportamento resta quello di prima, e nel seguito non si apre mai un annullo nuovo.
- `tests/test_unit_cassetta.py:1293`: il test nuovo fa annulla, poi mergia, poi «sì» sia al microfono sia nel seguito, e controlla che la issue 7 resti aperta. Esito: ok, copre il caso segnalato dal bot.
- Contesto, `modules/sviluppo/cassetta.py:638`: `togli` fa il pop sotto lock, quindi la doppia chiamata è idempotente. Esito: ok.

Test rilanciati da me: cassetta + telegram_voce, 221 passed. 0 caratteri Cf nel diff.

**Rischio escluso**
- Non ho verificato sul Mac vero il flusso audio reale, cioè la sequenza di turni del server voce con la parola di attivazione: non si riproduce in dev.
- Non ho riletto il percorso Telegram. Lì l'ordine (conferma_annullo prima di rispondi_merge) è dichiarato dal coordinatore e non è toccato da questo diff.

**Memoria**
- Ho aggiunto la riga #898-MV in /home/user/Gas/.claude/agents/memoria_revisore.md: conferma la lezione del 29/11 sui ritorni anticipati, nessuna lezione nuova.
- Il commit della memoria è af9d63b9 («chore(revisore): memoria review #898 — APPROVATO»), controllato col git log.
- Il diff staged del motore è rimasto intatto.

## VERDETTO: APPROVATO CON RISERVE

Review #899-MV. Ho esaminato il diff staged sul ramo claude/mani-voce-basse (+87/−2: cassetta.py e test). Prima ho letto CLAUDE.md (sez. 5), stato_progetto.md e memoria_revisore.md.

**Elementi del diff esaminati**
- `modules/sviluppo/cassetta.py:325`: con pagina > 1 rilegge anche la pagina N-1, con lo stesso since, e la mette davanti a `commenti`.
  - Ordine: resta crescente per created_at.
  - `pagina_piena` si calcola sulla sola pagina N prima di unire le due liste, quindi l'avanzamento di pagina resta corretto.
  - `ultimo` si calcola con max, quindi i doppioni non lo cambiano.
  - I doppioni li scarta `gia`/`visti`: VISTI_MAX è 1000, più di 2×PAGINA (200).
  - Copre fino a PAGINA cancellazioni fra due letture.
  - Costo: una GET in più per controllo, solo quando pagina > 1.
  - Esito: ok.
- `modules/sviluppo/cassetta.py:331`: se la N-1 non si legge, ritorna 0 senza scrivere lo stato, quindi pagina e since non avanzano. Esito: ok.
- `modules/sviluppo/cassetta.py:494`: `_domande_potate` tiene le 500 più recenti per «quando». Le voci int vecchie e quelle senza «quando» finiscono in testa e vengono potate per prime. La potatura avviene solo nella scrittura finale; le scritture dentro il ciclo non potano. Esito: riserva (R-899MV-1).
- `modules/sviluppo/cassetta.py:827`: nuova frase fissa di suggerimento. Non c'è dentro testo dell'utente. Esito: ok.
- `tests/test_unit_cassetta.py:1306`: test della cancellazione fra due pagine. Ho provato a disattivare la correzione (`if pagina > 1` diventa `if False`): questo test e quello della N-1 non letta falliscono. Poi ho ripristinato il file dall'index e controllato che il working tree fosse pulito. Esito: ok, i test servono davvero.

**Riserve**
- R-899MV-1 (BASSA): DOMANDE_MAX (500) è minore del massimo che si può produrre mentre una domanda è viva. Il tetto massimo è 100 esiti al giorno (`GAS_RICHIESTE_ESITI_GIORNO`) per DOMANDA_GIORNI (7), cioè 700. In teoria quindi si può potare una domanda ancora attiva, o una lapide, se in meno di 7 giorni arrivano esiti su più di 500 issue diverse. Oggi è irrealistico. Correzione: DOMANDE_MAX ≥ 700, oppure potare solo le voci scadute.
- COSMETICHE:
  - la variabile `prima` (pagina precedente) viene riusata nel ciclo con un altro significato (il backup dello stato); per ora non fa danni;
  - più di PAGINA cancellazioni fra due letture restano scoperte (limite accettabile).

**Controlli fatti**
- Test: 151 passed in cassetta; 281 passed su cassetta + esecutore + telegram_voce.
- Nessun carattere Cf nel diff.
- Nessuna parola di gravità maiuscola nelle righe aggiunte.
- Nessuno slicing della history e nessuna simulazione di tool. La sezione 9 è intatta: tutto resta dentro il try/except di `controlla_esiti`.

**Rischio escluso**: non ho verificato sull'API reale di GitHub la stabilità della paginazione con `since` e `sort=created` mentre si cancellano commenti. Il test usa un finto Http che ricalcola le pagine da una lista ordinata.

**Memoria**: aggiunta la riga #899-MV e una lezione sui tetti in /home/user/Gas/.claude/agents/memoria_revisore.md. Il commit della memoria c'è nel git log: ddd5713a «chore(revisore): memoria review #899 — APPROVATO CON RISERVE». Il diff staged del motore è rimasto intatto (2 file, +87/−2).

## VERDETTO: APPROVATO

Review #900-MV, secondo giro sul diff staged di claude/mani-voce-basse (+92/−2, cassetta.py e test). R-899MV-1 è chiusa e la nota cosmetica è sistemata; resta solo una nota cosmetica nuova.

**Elementi del diff esaminati**
- `modules/sviluppo/cassetta.py:491`: DOMANDE_MAX passa a 1000.
  - Rischio esaminato: potare una domanda ancora viva o una lapide.
  - Il tetto giornaliero massimo è 100 (`_tetto_giorno`, `modules/sviluppo/cassetta.py:260`). Con DOMANDA_GIORNI 7 il massimo vivo è 700.
  - Il conteggio va per giorno di calendario UTC, quindi in 7×24 ore i giorni toccati possono essere 8: 800, sempre meno di 1000.
  - Esito: ok, R-899MV-1 chiusa.
- `modules/sviluppo/cassetta.py:329`: la pagina precedente ora si chiama `pagina_prima`.
  - Rischio esaminato: confusione con `prima`, il backup dello stato dentro il ciclo.
  - Resta usata solo per unire le pagine (`modules/sviluppo/cassetta.py:335`).
  - Esito: ok.
- `tests/test_unit_cassetta.py:1360`: il test fissa `DOMANDE_MAX >= 100 * DOMANDA_GIORNI`.
  - Esito: ok, con una nota cosmetica: il 100 è scritto a mano e non letto dal tetto di `_tetto_giorno`. Se il tetto cambia, il test non se ne accorge.

**Controlli fatti**
- Test: 282 passed su cassetta, esecutore e telegram_voce.
- Nessun carattere Cf nel diff.
- Nessuna parola di gravità maiuscola nelle righe aggiunte.
- Nessuno slicing della history e nessuna simulazione di tool.
- Il resto del diff è uguale al giro #899, verificato allora anche con la prova di mutazione.

**Rischio escluso**: la paginazione dell'API reale di GitHub mentre si cancellano commenti non è verificata. Il test usa un Http finto.

**Memoria**: aggiunta la riga #900-MV in /home/user/Gas/.claude/agents/memoria_revisore.md. Il commit c'è nel git log: bb4a3eb4 «chore(revisore): memoria review #900 — APPROVATO». Il diff staged è intatto (2 file, +92/−2).

## VERDETTO: APPROVATO CON RISERVE

Review #901-MV. Diff staged su claude/mani-voce-presa: 3 file, +73/−4 (esecutore.py, test_unit_esecutore.py, .claude/esecutore_richieste.md). Prima della review ho letto CLAUDE.md (sez. 5, 8, 9, 10), le sezioni utili di reports/stato_progetto.md e la coda di .claude/agents/memoria_revisore.md.

**Elementi del diff esaminati**
- `modules/sviluppo/esecutore.py:167` — `prese_bloccate`: prende l'ultimo PRESA dell'esecutore (login già passato in minuscolo da `_login`) e lo segnala se è più vecchio di 6 ore e non ha nessun ESITO dopo di sé. Rischio esaminato: un ESITO «ferma» scritto su una sessione lenta ma ancora viva. Dopo il ferma, `decidi_merge` (`modules/sviluppo/esecutore.py:197`) guarda solo l'ULTIMO ESITO. Un ferma ha `propone_merge` False, quindi niente merge. Se poi la sessione lenta scrive un `pronta`, serve comunque un MERGIA dell'operatore scritto dopo quell'esito. La cassetta avvisa sul ferma (`modules/sviluppo/cassetta.py:576`), e una richiesta con un ESITO non viene più ripresa da `scegli_richiesta`. Esito: **ok**.
- `modules/sviluppo/esecutore.py:186` — un ESITO dopo l'ultimo PRESA toglie la issue dalle bloccate. Rischio esaminato: ESITO ripetuti a ogni scatto. Il ferma scritto al giro prima viene dopo il PRESA, quindi la issue esce da `bloccate` e non si ripete. Esito: **ok**. Nota cosmetica: conta l'ESITO di qualunque autore, non solo quello dell'esecutore. La cassetta invece filtra per `GAS_RICHIESTE_AUTORI`, quindi un ESITO di un estraneo spegne l'avviso senza che Gas dica nulla (il repo è privato, rischio basso).
- `modules/sviluppo/esecutore.py:175` — i filtri sulle issue: tiene solo state open e number int non bool. Rischio esaminato: toccare richieste annullate. A differenza di `scegli_richiesta` (`modules/sviluppo/esecutore.py:137`), qui l'etichetta `annullata` non viene esclusa. Di solito l'annullo chiude la issue, ma se la PATCH di chiusura fallisce la issue resta aperta con l'etichetta (`modules/sviluppo/cassetta.py:183`). Al passo 2b la sessione vede `annullata`, si ferma senza ESITO, e dopo 6 ore la issue finisce in `bloccate`. A quel punto l'esecutore ci scrive un ferma e Gas dice «serve te» per una richiesta che l'operatore ha già annullato. Non fa danni (niente merge), ma va contro la regola «l'esecutore non tocca issue annullata». Esito: **riserva R-901MV-1 BASSA**.
- `.claude/esecutore_richieste.md:42` — al passo 2b, con due PRESA, la sessione scrive un ESITO ferma. Rischio esaminato: ESITO doppi. Le due sessioni rileggono la issue tutte e due e vedono entrambe due PRESA, quindi ciascuna scrive un ferma: due ESITO e due avvisi all'operatore. È un rumore che non fa danni, e una protezione senza corse fra le due sessioni qui non è facile. Se invece una sessione rilegge prima che compaia il PRESA dell'altra, va avanti, l'altra scrive il ferma, e poi un eventuale `pronta` torna a essere l'ultimo ESITO, quindi resta corretto. Esito: **riserva R-901MV-2 BASSA**.
- `modules/sviluppo/esecutore.py:324` — `comando_scegli` calcola le bloccate solo se il login dell'esecutore è valido, anche fuori dall'orario o col tetto giornaliero raggiunto, cosa coerente col prompt («prima di tutto»). Esito: **ok**.
- Comportamento in caso di errore (§9): tutta `prese_bloccate` è dentro un try che, in caso di errore, restituisce una lista vuota. Commenti illeggibili (`None`) danno lista vuota e la issue viene saltata. `_data(ultima[...])` non può essere None perché `_ordinati` tiene solo i commenti con una data valida. `e_bloccata()` non è nel try, ma è un testo fisso validato dal test `tests/test_unit_esecutore.py:330`. Esito: **ok**.
- `tests/test_unit_esecutore.py:342` — il test controlla `bloccate` uguale a [5], `esito_bloccate` presente e `richiesta` None, cioè che la issue già presa non venga ripresa. Esito: **ok**.

**Riserve (da tracciare in stato_progetto.md)**
- R-901MV-1 BASSA: escludere l'etichetta `annullata` in `prese_bloccate`, riusando gli stessi filtri di `scegli_richiesta` (annullata, autore uguale al login di Gas, niente PR).
- R-901MV-2 BASSA: al passo 2b ogni sessione scrive il suo ferma, quindi arrivano due avvisi. Va accettato e dichiarato, oppure va scelta una regola, per esempio «scrive il ferma solo la sessione col PRESA più recente».
- COSMETICA: l'ESITO che sblocca la issue andrebbe contato solo se scritto dall'esecutore.

**Verifiche**: test di esecutore e cassetta: 211 passed. 0 caratteri Cf nel diff. Nessuna parola di gravità maiuscola nelle righe aggiunte. Nessuno slicing della history e nessun output dei tool simulato: il diff non tocca il kernel.

**Rischio escluso**: non ho verificato il comportamento reale con GitHub (una sessione dell'esecutore oltre le 6 ore, la corsa fra due PRESA veri), perché non si riproduce in dev e F5 non è attivo. Non ho rilanciato la suite completa, solo i due file di test che riguardano il diff.

**Memoria**: riga #901-MV e una lezione sui filtri da riusare quando si scansionano le stesse issue una seconda volta, aggiunte in /home/user/Gas/.claude/agents/memoria_revisore.md. Commit 1a58e3d8 «chore(revisore): memoria review #901 — APPROVATO CON RISERVE», controllato con git log. Il diff staged è rimasto intatto (3 file, +73/−4).

## VERDETTO: APPROVATO

Review #902-MV, secondo giro sul diff staged del ramo claude/mani-voce-presa: 4 file, +104/−6. Le correzioni chiudono le due riserve basse del primo giro e la nota della verifica esterna #417.

**Elementi del diff esaminati**
- `modules/sviluppo/esecutore.py:182`: `prese_bloccate` ora scarta le issue con l'etichetta `annullata`, le PR, quelle senza `da-gas` e quelle aperte da un autore diverso dal login di Gas, come fa `scegli_richiesta` (`modules/sviluppo/esecutore.py:137`). Rischio esaminato: un ESITO ferma scritto su una richiesta annullata ma rimasta aperta. Il test `tests/test_unit_esecutore.py:356` copre i quattro casi. Esito: **ok**, R-901MV-1 chiusa.
- `modules/sviluppo/esecutore.py:191`: un ESITO toglie la issue dalle bloccate solo se l'ha scritto l'esecutore. Rischio esaminato: un estraneo che spegne l'avviso. Il test `tests/test_unit_esecutore.py:364`, con l'ESITO di un intruso, la lascia bloccata. Esito: **ok**, la cosmetica è chiusa.
- `.claude/esecutore_richieste.md:43`: con due PRESA va avanti solo la sessione con l'id di commento più basso, l'altra si ferma senza ESITO. Rischio esaminato: ESITO doppi o due sessioni ferme insieme. Gli id dei commenti sono unici e crescenti, quindi le due sessioni arrivano alla stessa conclusione: una va avanti, una si ferma. Se la prima muore, `prese_bloccate` guarda l'ultimo PRESA (quello della seconda) e dopo 6 ore la richiesta finisce in `bloccate`. Se la prima finisce, il suo ESITO viene dopo entrambi i PRESA e la richiesta si sblocca. Esito: **ok**, R-901MV-2 chiusa.
- `modules/sviluppo/esiti.py:196`: in scrittura lo SHA si controlla con `_SHA.fullmatch`, perché `match` con `$` accettava un a capo finale. Rischio esaminato: uno SHA con «\n» finale che finisce nell'ESITO. Ho provato a rimettere `match`: il test `tests/test_unit_esecutore.py:370` fallisce, quindi il test protegge davvero. Anche la lettura (`modules/sviluppo/esiti.py:164`) usa `fullmatch`. Esito: **ok**.
- `modules/sviluppo/esecutore.py:330`: le bloccate si calcolano solo se il login di Gas e quello dell'esecutore sono validi. Se manca la configurazione, la lista è vuota e il turno prosegue. In caso di errore la funzione restituisce sempre una lista vuota (§9). Esito: **ok**.

**Verifiche**
- Test di esecutore, esiti e cassetta: 315 passed.
- 0 caratteri Cf nel diff e nessuna parola di gravità maiuscola nelle righe aggiunte.
- Nessuno slicing della history e nessun output dei tool simulato: il kernel non è toccato.
- Dopo la prova di mutazione esiti.py è stato ripristinato e non ci sono modifiche fuori dallo staged.

**Nota cosmetica**: il `fullmatch` in lettura non ha un test suo. Il corpo è già diviso in righe, quindi un «\n» lì non può arrivare.

**Rischio escluso**: non ho verificato la corsa vera tra due sessioni su GitHub, cioè che gli id dei commenti crescano nell'ordine di scrittura anche quando due commenti arrivano quasi insieme. In dev non si riproduce e F5 non è attivo.

**Memoria**: ho aggiunto la riga #902-MV in /home/user/Gas/.claude/agents/memoria_revisore.md. Commit 2580ecc3 «chore(revisore): memoria review #902 — APPROVATO», controllato con git log. Il diff staged è intatto (4 file, +104/−6).

## VERDETTO: APPROVATO

Review #903-MV: diff staged sul ramo claude/mani-voce-presa, 2 file, +34/−3. Corregge la V-1 bassa del bot sulla #418: una domanda viva non viene più potata.

**Elementi del diff esaminati**
- `modules/sviluppo/cassetta.py:503`: `viva` considera viva una domanda con pr intero (non bool) e `_domanda_fresca` vero, e queste non si potano mai. Rischio esaminato: un esito vecchio recuperato dai sospesi, con una domanda appena fatta, che viene potato e fa rifiutare un «mergia N» valido. `_domanda_fresca` guarda la data «chiesto», non «quando». Il test `tests/test_unit_cassetta.py:1364` tiene la viva con un «quando» di gennaio. Esito: **ok**.
- `modules/sviluppo/cassetta.py:518`: le domande non vive (lapidi e scadute) si ordinano per max(quando, chiesto) e si tengono le più recenti nei posti che restano. Se `posto` è 0 la lista è vuota, quindi niente taglio sbagliato con `[-0:]`. Rischio esaminato: lo stato che cresce senza limite. Le vive vengono da domande fatte negli ultimi 7 giorni, con un tetto di 100 al giorno, quindi al massimo circa 700-800, e lo stato resta limitato. Esito: **ok**.
- `modules/sviluppo/cassetta.py:514`: la data per l'ordinamento è il massimo tra le stringhe ISO presenti, oppure "" se non ce ne sono. Una stringa malformata si confronta come testo e non manda in crash. Esito: **ok**.
- `modules/sviluppo/cassetta.py:482`: la chiamata sta dentro il try di `controlla_esiti`, che in caso di errore scrive un warning e restituisce 0 (§9). Esito: **ok**.
- `tests/test_unit_cassetta.py:1375`: il test controlla che conti la data più recente fra «quando» e «chiesto». Esito: **ok**.

**Potatura delle lapidi (il punto che hai chiesto)**: una lapide potata non impedisce più a un esito vecchio riletto di riaprire una domanda. Il danno resta limitato a una domanda di troppo all'operatore. Il merge lo decide `decidi_merge`, che legge l'ultimo ESITO della issue, e l'esecutore controlla anche lo SHA di testa, CI e bot. Inoltre serve che l'esito non sia tra i visti (VISTI_MAX 1000) e che le issue distinte siano più di 1000. Lo accetto come residuo raro, non come riserva.

**Verifiche**: test della cassetta 154 passed, 0 caratteri Cf nel diff, nessuna parola di gravità maiuscola nelle righe aggiunte. Nessuno slicing della history e nessun output di tool simulato.

**Rischio escluso**: non ho verificato lo stato reale `.gas_richieste_esiti.json` con centinaia di voci né i tempi della potatura su VPS, perché qui non si riproduce. Non ho fatto prove di mutazione su questa fetta.

**Memoria**: ho aggiunto la riga #903-MV in /home/user/Gas/.claude/agents/memoria_revisore.md. Commit efce8274 «chore(revisore): memoria review #903 — APPROVATO», controllato con git log. Il diff staged è intatto (2 file, +34/−3).

## VERDETTO: APPROVATO

Review #904-MV sul diff staged del ramo claude/mani-voce-presa (3 file, +34/−4). Le due correzioni della verifica esterna #418 sono a posto: il prompt dell'esecutore ora passa dal revisore (V-2) e un check vale solo se lo pubblica l'app giusta (V-3).

**Elementi del diff esaminati**
- `.claude/perimetro_review.txt:17`: aggiunge `.claude/esecutore_richieste.md` come percorso esatto, nello stesso formato delle righe vicine. Rischio esaminato: che una riga in più rompa chi legge il file (`.claude/hooks/review_gate.sh`, `scripts/check_verdetto.py`, `scripts/check_handoff.py`, `scripts/gasmerge.sh`). La riga allarga solo il perimetro. `gasmerge` usa l'unione della versione di main e di quella della PR, quindi non toglie protezione a nessun file. Test passati: gate 832, esecutore + gasmerge 179. Effetto atteso: la PR tocca `.claude/perimetro_review.txt`, che sta nell'elenco della macchina del bot (`scripts/bot_esito.py:69`). Quindi il check `verifica-bot` darà neutral e il merge spetta all'operatore. Esito: **ok**.
- `modules/sviluppo/esecutore.py:270`: `controlli_pr` conta un check solo se `app.slug` coincide con lo slug atteso, `gas-verificatore` per verifica-bot e `github-actions` per unit-suite e handoff-check. Rischio esaminato: lo slug sbagliato o il campo sbagliato. `.app.slug` è lo stesso campo che usa già `scripts/bot_esito.py:562` per filtrare i check-run, e tu dici di averlo confermato sui check veri della #415. Comportamento in caso di errore (§9): se `app` manca, lo slug è None e il check viene scartato. Se `app` non è un dizionario, l'eccezione viene presa dal try di `controlli_pr` e il risultato è False. In tutti e due i casi il merge non parte. I check con altri nomi ricevono lo slug atteso `APP_CI` ma non vengono letti, quindi sono innocui. Esito: **ok**.
- `tests/test_unit_esecutore.py:378`: il test fa pubblicare un verifica-bot e poi un unit-suite da un'app impostore, e in entrambi i casi il merge non parte. Il test `tests/test_unit_esecutore.py:389` controlla che la riga sia nel perimetro. Esito: **ok**.

**Verifiche**: 0 caratteri Cf nel diff. Nessuna parola di gravità maiuscola nelle righe aggiunte. Nessuno slicing della history e nessun output di tool simulato.

**Rischio escluso**: non ho interrogato l'API GitHub per vedere gli slug veri dei check-run, quindi su questo mi fido della tua verifica sulla #415 e dell'uso già presente in bot_esito.py. Non ho rilanciato `test_unit_hooks.py`, `test_unit_handoff_check.py` e `test_unit_verifica_bot.py`: risultano passati solo dal tuo messaggio.

**Memoria**: ho aggiunto la riga #904-MV in /home/user/Gas/.claude/agents/memoria_revisore.md. Il commit è e7a2599c «chore(revisore): memoria review #904 — APPROVATO», controllato con git log. Il diff staged è rimasto intatto (3 file, +34/−4).

## VERDETTO: APPROVATO

Review #905-MV. Ho controllato il diff staged sul ramo claude/mani-voce-bloccate: 2 file, 22 righe aggiunte e 7 tolte. Prima della review ho letto CLAUDE.md (sezione 5), la parte mani-voce di reports/stato_progetto.md e la coda di .claude/agents/memoria_revisore.md.

Elementi del diff esaminati:
- `modules/sviluppo/esecutore.py:176` — il ciclo ora parte solo se `issues` è una lista e ogni issue ha il suo try. Rischio esaminato: un'eccezione su una issue che azzera tutta la lista, oppure un tipo d'ingresso inatteso. Prima `issues or []` accettava anche una tupla. Il chiamante a `modules/sviluppo/esecutore.py:326` passa sempre la lista restituita da `_pagine`, oppure si ferma prima se `_pagine` dà None. — ok
- `modules/sviluppo/esecutore.py:205` — l'eccezione su una issue fa `continue` e alla fine esce `bloccate`. Rischio esaminato: §9 e fail-closed. La funzione non lancia mai eccezioni. Una issue illeggibile non entra in `bloccate`, quindi su quella issue non si scrive nessun ESITO «ferma». È la scelta sicura, perché non si scrive niente su dati che non si capiscono, ed è comunque meglio di prima, quando la lista intera diventava vuota. Anche con `commenti_per_issue` non dict ogni issue va in eccezione e il risultato è [], quindi nessun crash. — ok
- `modules/sviluppo/esecutore.py:193` — ora conta il primo PRESA (`prese[0]`), non l'ultimo. Rischio esaminato: falsi bloccati.
  - Una richiesta finita con un ESITO dell'esecutore dopo il primo PRESA resta sbloccata: `dopo` comprende tutto quello che segue il primo PRESA, quindi anche un ESITO arrivato dopo un secondo PRESA.
  - Il rischio contrario sarebbe un ESITO vecchio che nasconde un blocco nuovo: richiesta finita e poi ripresa. Non può succedere, perché `scegli_richiesta` scarta ogni issue che ha già un PRESA o un ESITO (`modules/sviluppo/esecutore.py:155`). Un secondo PRESA nasce quindi solo dalla corsa fra due sessioni del passo 2b.
  - L'ordine (created_at, id) di `_ordinati` (`modules/sviluppo/esecutore.py:86`) corrisponde alla regola del prompt, «va avanti il PRESA con id più basso» (`.claude/esecutore_richieste.md:43`).
  - Dopo il «ferma» la issue non ricompare fra le bloccate, perché c'è un ESITO dopo il primo PRESA.
  - esito: ok
- `tests/test_unit_esecutore.py:396` — un test con commenti illeggibili (12345) sulla issue 6 mentre la 5 resta bloccata, più il caso `issues` stringa → []. Rischio esaminato: che il test passi anche col codice vecchio. Col try esterno di prima il TypeError su `_ordinati(12345)` dava [] e il test sarebbe fallito, quindi il test è discriminante. — ok
- `tests/test_unit_esecutore.py:404` — due PRESA, il primo di 7 ore fa e il secondo di 1 ora fa: risulta bloccata. Con `prese[-1]` il risultato sarebbe [] e il test fallirebbe. — ok

Prove eseguite:
- `tests/test_unit_esecutore.py`: 66 passed.
- Nessun carattere Cf nel diff.
- Nessuna parola di gravità in maiuscolo nel diff.
- Nessuno slicing della storia, nessuna simulazione di tool, guardrail non toccati.

Note cosmetiche, non bloccano:
- la variabile si chiama ancora `ultima` ma ora è il primo PRESA;
- una issue scartata per eccezione non lascia traccia nel log.

Rischi esclusi, cioè cose che non ho verificato:
- Come si comporta GitHub dal vivo con due PRESA nello stesso secondo: l'ordine si basa sugli id dei commenti, che presumo crescenti. Non è riproducibile qui perché F5 non è attivo.
- Il caso pre-esistente, fuori da questo diff, dei commenti di una issue non letti (`_pagine` restituisce None): la issue non compare fra le bloccate, quindi l'avviso salta per quel giro.
- Non ho rilanciato la suite completa, solo il file dell'esecutore.

Memoria aggiornata in /home/user/Gas/.claude/agents/memoria_revisore.md: riga #905-MV più una lezione su «primo evento contro ultimo evento». Committata da sola come 71e65ef9; il diff staged è intatto. Resta modificato e non staged reports/mani_voce_piano.md, che non fa parte di questa review.

## VERDETTO: APPROVATO

Review #906-MV: diff staged sul ramo claude/mani-voce-cosmetiche, 3 file, 14 righe aggiunte e 7 tolte. È il seguito della review #905-MV (sul ramo claude/mani-voce-bloccate, APPROVATO, memoria committata in 71e65ef9). Le letture obbligatorie (CLAUDE.md sezione 5, stato_progetto.md, la mia memoria) le avevo fatte per la #905, nella stessa sessione.

Elementi del diff esaminati:
- `modules/sviluppo/esecutore.py:196` — `ultima` diventa `prima_presa`. Rischio esaminato: un'occorrenza non rinominata che rompe il codice. Le due occorrenze sono cambiate entrambe e il comportamento resta quello della #905. — ok
- `modules/sviluppo/esecutore.py:203` — una issue saltata per eccezione ora scrive un `log.warning` nel registro del modulo (`modules/sviluppo/esecutore.py:47`, lo stesso schema di `modules/sviluppo/cassetta.py:45`). Rischio esaminato: §9 e fuga di dati. Il messaggio contiene solo il tipo dell'eccezione, nessun dato della issue. Il `continue` resta e la funzione non lancia mai eccezioni. — ok, con nota cosmetica (vedi sotto)
- `tests/test_unit_esecutore.py:396` — il test aggiunge `caplog` e controlla che nel log ci sia «issue saltata». Rischio esaminato: un test che passa anche senza log. Il warning passa il livello di default e arriva a caplog; togliere il log fa fallire il test. — ok
- `tests/test_unit_cassetta.py:1360` — il test del tetto mette `GAS_RICHIESTE_ESITI_GIORNO=100000` e legge `_tetto_giorno()`, che lo riduce a 100 (`modules/sviluppo/cassetta.py:260`). Rischio esaminato: che il test non leghi davvero il clamp a `DOMANDE_MAX`. Con `DOMANDE_MAX=1000` e `DOMANDA_GIORNI=7`, un clamp portato oltre 142 fa fallire il test, quindi il legame regge. L'env è ripulita da monkeypatch. — ok

Prove eseguite:
- esecutore + cassetta: 220 passed.
- Nessun carattere Cf nel diff.
- Nessuna parola di gravità in maiuscolo nel diff.
- Nessuno slicing della storia e nessuna simulazione di tool.

Nota cosmetica, non blocca:
- il log non dice il numero della issue saltata;
- `python -m modules.sviluppo.esecutore` non configura il logging, quindi lanciato da riga di comando il warning finisce su stderr e non in gas_debug.log.

Rischi esclusi, cioè cose che non ho verificato:
- Dove va davvero il log quando gira l'esecutore della sessione F5: non riproducibile qui, perché F5 non è attivo.
- La suite completa non l'ho rilanciata, solo esecutore e cassetta.

Memoria aggiornata in /home/user/Gas/.claude/agents/memoria_revisore.md con la riga #906-MV, committata da sola come c9dc5692. Il diff staged è intatto (3 file).

## §5 DELTA TEST DEL MOTORE

- `tests/test_unit_esiti.py`: 63 → 101 test (PR #411 e F3; verifica esterna #414 V-1: prima avevo scritto 103).
- `tests/test_unit_cassetta.py`: nuovo, 71 (6fce9e43) → 80 (9f4650d6) → 95 (28947ffc) → 105 (0338ed09) → 121 (2863bf4c) → 125 (c247aba7) → 128 (005f87c6) → 132 (a9af5afa) → 147 (baf4b0a6) → 149 (ad289dcf) → 152 (e1813f1e) → 154 (e3e5c322); esecutore 64 (aa4700aa) → 66 (9d8a48b7); gasmerge 115, handoff_check + verifica_bot + hooks 891 passed su aa4700aa; cassetta + esecutore + telegram_voce su e1813f1e: `282 passed` (revisore); `tests/test_unit_esecutore.py` nuovo: 57; esecutore + esiti + cassetta + telegram_voce su dc93f942: `377 passed` (revisore); voice_server + notte + esiti + richieste su 1f0d8538: `613 passed`; cassetta + telegram_voce su baf4b0a6: `219 passed`; cassetta + telegram_voce su 005f87c6: `202 passed`; `tests/test_unit_notte.py`: `238 passed`; voice_server + esiti + richieste su c247aba7: `375 passed`.
- voice_server + telegram_voce + cassetta + esiti + richieste sul commit 28947ffc: `544 passed in 293.19s`.
- `tests/test_unit_kernel.py` (script): `=== RIEPILOGO: 1210 PASS, 0 FAIL ===` su 28947ffc e su 005f87c6.
- Su 2863bf4c (F4): voice_server + telegram_voce + cassetta + esiti + richieste `566 passed in 301.01s`; kernel `=== RIEPILOGO: 1210 PASS, 0 FAIL ===`.

## §6 STATO CI

- 34430330 (#415): unit-suite, handoff-check success, verifica-bot neutral (APPROVATO CON RISERVE). c00eb3e8 e 5284e098 (merge di main e handoff): run della #415.
- 1f0d8538 (#416): handoff-check e verifica-bot success (APPROVATO CON RISERVE, solo note basse); unit-suite in corso alla scrittura.
- 5284e098 (#415): unit-suite, handoff-check, verifica-bot success; mergeable clean.
- #417 (`claude/mani-voce-f5`, head 9634e40c): run in corso alla scrittura (la PR tocca ci.yml: il bot darà neutral).
- #418 (head 23d60745): bot neutral (APPROVATO CON RISERVE, solo note basse), handoff-check success.
- #417 (head 9634e40c): bot neutral (APPROVATO CON RISERVE, solo note basse).
- #416: unit-suite, handoff-check, verifica-bot success; clean. #417: CI success, verifica-bot neutral; clean.
- #418: unit-suite, handoff-check success, verifica-bot neutral.
- #419 (head 6daa889d): verifica-bot failure (BOCCIATO per V-1, vedi §0).
- #420 e ramo `claude/mani-voce-cosmetiche`: run non concluse alla scrittura.

- Commit della PR #411 (fino a 5af3680e): sul head 5af3680e unit-suite, handoff-check e verifica-bot success.
- Commit della PR #412 (fino a 179cde04): sul head 179cde04 unit-suite e handoff-check success, verifica-bot neutral (la PR tocca ci.yml).
- 2edfc3fb, cb31b806, 28947ffc: nessuna run su questi SHA (pushati insieme a 8f6787a6).
- 8f6787a6: handoff-check success; verifica-bot failure (BOCCIATO: test dipendenti dalla data, gravità media vera, corretta in 0338ed09).
- 46422736, d99f9ad4, 0338ed09, 10bd0bd6: run della PR #414 (head 10bd0bd6).
- c3af7792 (PR #415): handoff-check success, verifica-bot neutral (contiene ci.yml della #412; verdetto APPROVATO CON RISERVE, solo note basse), unit-suite in corso alla scrittura.
- 4991d780 (PR #415): verifica-bot failure (BOCCIATO: V-1 di gravità media, mittente non controllato; corretto in 005f87c6).
- 99b50bc9 (PR #415): handoff-check success; verifica-bot neutral (APPROVATO CON RISERVE, una nota bassa: risposta persa del POST, corretta in a9af5afa).
- b0c87fed, 08356205, a9af5afa e il commit di fine-task: run non ancora disponibile alla scrittura dell'handoff (`gh run list` non è disponibile qui; si legge con `gh api`).

## §7 RISERVE APERTE

- **Verifica esterna #419 V-1 (gravità media), APERTA:** il prompt dell'esecutore non è in `MACCHINA_BOT` (`scripts/bot_esito.py`): una PR che lo cambia avrebbe `success` dal bot invece di `neutral`. Da chiudere prima di attivare F5; fuori da questa chat.
- ve #419 V-2 e V-4 CHIUSE; V-3 (vive oltre il tetto tenute tutte) dichiarata nel piano.
- Cosmetiche #905-MV CHIUSE in 8c8eb166. Cosmetiche #906-MV: il log non dice il numero della issue; da riga di comando il warning va su stderr.

- CHIUSE in questo ramo: bot #417 V-1, R-901MV-1/2, ve #417 V-1 (SHA fullmatch), bot #418 V-1 e ve #418 V-1 (potatura), ve #418 V-2 (perimetro, gravità media), ve #418 V-3 (app dei check).
- Aperte, basse: ve #417 V-2 (l'esecutore si fida del campo BOT dell'ESITO: da riprovare con F5 attiva); ve #417 V-3 (un PRESA di chiunque fa saltare la issue: prudente, lasciato); ve #418 V-4 (due login diversi: decisione dell'operatore).

- R-899MV-1 CHIUSA in e1813f1e (DOMANDE_MAX 1000). R-881MV-1 CHIUSA (pagina precedente riletta; oltre PAGINA cancellazioni fra due letture resta scoperto, limite accettato).
- Cosmetica #900-MV: nel test il 100 del tetto giornaliero è scritto a mano.

- R-896MV-1 e R-896MV-2 CHIUSE in dc93f942 (SHA nell'ESITO; login uguali = niente merge, prerequisito nel piano §7).
- Cosmetica #897-MV: un MERGIA su un ESITO senza SHA viene saltato in silenzio da `comando_merge` (il prompt impone lo SHA).
- Cosmetiche #896-MV ancora aperte: se l'ESITO «mergiata» non si scrive dopo un merge riuscito la issue resta aperta e l'operatore non viene avvisato.
- Bot #416 su 1f0d8538: V-1 CHIUSA in ad289dcf; V-2/V-3 cosmetiche sui report (aggiornati qui).
- Verifica esterna #416: V-2 BASSA (sul Mac il «sì» non riconosce chi parla, e anche il testo scritto del client chiede conferma: dichiarato nel piano §6); V-3 BASSA (la #416 va mergiata dopo la #415).
- Bot #415 su 5284e098: V-1 e V-3 cosmetiche sull'handoff della #415; V-2 CHIUSA in dc93f942.

- Cosmetiche #894/#895-MV: i turni che escono prima del controllo non fanno cadere la domanda di conferma; il test del gruppo prova solo il caso negativo; sul Mac un «sì» detto nella stanza entro 60 s conferma (rischio accettato, nel piano §6).
- R-894MV-1 CHIUSA in baf4b0a6 (la conferma vale solo dallo stesso mittente).
- Bot #415 su 34430330 (note basse, in F5): COMANDO solo dal login di Gas; «no N» senza domanda; «una volta sola» per domanda e non per PR; kernel.root None sul testo del Mac.

- Bot #415 su 4991d780: V-1 (mittente non controllato, gravità media) CHIUSA in 005f87c6 (from.id ammesso, niente inoltri, vocali rifiutati di default); V-4 BASSA chiusa (domanda su disco subito). Aperte per scelta: V-2 BASSA («no 3» riceve la risposta fissa anche senza domanda: più sicuro del modello), V-3 BASSA (test che legge il sorgente; la guardia AST copre lo stesso punto).
- Nota #891-MV: in una chat di gruppo ammessa anche lo user id dell'operatore deve stare in TELEGRAM_ALLOWED_IDS, altrimenti i suoi comandi vengono rifiutati (fail-closed).

- Verifica esterna #415 V-1 BASSA — «mergia N» vale anche da vocale Telegram trascritto (decide l'operatore: escludere i vocali o chiedere conferma scritta). V-2 BASSA: la #415 contiene #411/#412/#414, si mergia dopo di loro. V-3 BASSA: il merge vero dipende da F5.
- Chiuse dal bot #415: V-1 (scadenza di 7 giorni; lo stato della PR lo ricontrolla F5, regola nel piano), V-2 (merge mai al modello sul Mac, anche nel seguito e da testo scritto), V-3 (test sulla regola nel prompt).
- Cosmetiche #890-MV: domande scadute non pulite; «no 12» scritto dal Mac riceve la frase fissa; test che taglia il sorgente a stringhe.

- R-889MV-1 e R-892MV-1 CHIUSE in a9af5afa: con codice 0 o 5xx la prenotazione resta (niente secondo comando opposto). Regola per F5 nel piano: si mergia solo se tutti i COMANDO dopo l'ultimo ESITO sono MERGIA per la stessa PR (da scrivere nel prompt dell'esecutore).
- Cosmetiche #893-MV: con un 5xx il messaggio dice «nessuna risposta»; docstring del test cita solo lo 0.
- Cosmetiche #888/#889-MV: «mergia» subito dopo l'avviso rifiutato finché il controllo non scrive lo stato (basta riprovare); «no 3» intercettato; file dei comandi illeggibile → «non ti ho chiesto / già risposto»; COMANDI_MAX 200.
- Chiuse da F4: R-883MV-1 (PR ricordata solo dopo l'avviso), R-873MV-1 (merge solo per la PR della domanda), R-888MV-1/2.

- Limite dichiarato (verifica esterna #414 V-2): un numero sentito male a voce annulla la richiesta sbagliata, senza conferma (si riapre a mano togliendo `annullata`).
- Verifica esterna #414 V-4 COSMETICA: gli esiti si credono sulla parola dell'autore ammesso; il merge vero lo decide §10 (F4/F5).
- Note minori #887-MV: «annulla la richiesta numero dodici per favore» va al modello; «annulla la richiesta di.» riceve la risposta fissa.
- Chiuse da F3b: R-873MV-1 per la voce (frase solo con parti fisse), R-884MV-1 (file dei letti a voce con un solo scrittore), R-884MV-2 (test), ve #412 V-2 (avviso «scrivimi o dimmi», annullo dai vocali), bot #412 V-1 (sospesi scartati tolti).
- Cosmetiche #885-MV: due richieste a voce in parallelo possono ridire un esito una volta; file dei letti illeggibile → si ridicono al massimo 5 esiti.

- Verifica esterna #412 V-1 BASSA del bot (commento modificato non riletto): regola per F5, un ESITO è sempre un commento nuovo (nel docstring).
- R-881MV-2 COSMETICA — rilettura inutile con commenti multipli esatti di 100; ⪡⪢ ⋘⋙ non coperte nelle citazioni.
- R-877MV-2 COSMETICA — virgolette simili non tutte coperte (in parte chiusa da F3).
- Bot della #411: V-1 BASSA (§0 del suo handoff fermo a #874-MV), V-2 COSMETICA (descrizione, aggiornata).
- Classificatore del bot (`scripts/bot_esito.py` `_gravita_nel_testo`): falso rosso sulla #411 per una parola di gravità dentro una citazione; macchina del bot, decide l'operatore.
- R-870M-1 BASSA — numeri di review doppi fra chat (da qui suffisso -MV).
- Cosmetica U+200D — emoji composte spezzate.

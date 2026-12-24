# HANDOFF — Dossier di fine sessione

**Sessione:** 2026-12-20/21 — V1 fetta 1: dalla conversazione a voce al compito in coda (PR #542), con le correzioni del bot su 1d047e8d, 8de18abb e 6bd38d67

---

## §0 DECISIONI UMANE RICHIESTE

1. Decisione di M1 per delega (22-12), che l'operatore può bocciare: un «sì» nel seguito subito dopo un «Vado?» detto a voce avvierà il compito anche senza «Hey Jarvis» (solo piani V1, azioni gravi alla firma, via che scade alla chiusura del seguito). Da costruire in una fetta dopo la #542.
2. Merge della PR #542 secondo CLAUDE.md §10 (M1, con secondo passaggio se lo ritiene fetta di sicurezza: tocca il consenso al via).
3. Dopo il merge, sul Mac: `git pull` in `~/Gas`, riavvio del server voce e del bot Telegram.

Decisione presa (M1 su delega dell'operatore, 21-12): a voce anche i compiti a orario passano dal «Vado?» (già così nel codice).

---

## §1 SCOPE & ESITO FETTE

- **Conversazione guidata a voce e «Vado?»**: `FATTA`
- **Via solo da un sì vero dell'operatore, firme invariate**: `FATTA`
- **«A che punto sei?» e passi in /coda**: `FATTA`
- **Avviso a fine lavoro**: `C'ERA GIÀ`
- **Riga priorità V1-V5 nello stato (bot #540 V-2)**: `FATTA`
- **Bot #542 V-1 MEDIA (piano cambiato nel seguito)**: `NON RIPRODOTTA` nella forma descritta (il seguito entra nella storia, T105V1f); residuo `CHIUSO` con `annulla_via`
- **Bot #542 V-2 BASSA («Vado?» scritto a testo)**: `FATTA` (`CHIAVE_DETTO_A_VOCE`)
- **Bot #542 su 8de18abb V-1 MEDIA («a che punto sei?» nel seguito saltava il filtro della stanza)**: `FATTA` (solo con l'attivazione)
- **Bot #542 su 8de18abb V-2 BASSA («ok grazie», «bene» come sì)**: `FATTA`
- **Conflitti con main (verifica esterna su 8de18abb V-3)**: `FATTA` (merge di main, solo reports)
- **Bot su 6bd38d67 V-1 BASSA («Sì?», «Sì, 2», «perfetto»/«esatto» da soli) e V-3 BASSA («Vado?» come ultima domanda)**: `FATTA` (b713d354, chiesto da M1)
- **Verifica esterna su 0d2454f8, V-1 MEDIA («Vado?» tagliato dal parlato) e V-2 MEDIA («pausa»/«basta» ed errore del seguito non chiudevano il via)**: `FATTA` (commit di questo push; review #1055-S e #1056-S)
- **Bot su 2c3a11da V-1 MEDIA e verifica esterna su 2c3a11da V-1/V-2 MEDIA (senza schermo il «Vado?» non era l'ultima frase; il sì nel seguito prometteva un avvio diretto che va alla firma)**: `FATTA` (524030df, review #1057-S)
- **Verifica esterna su 25924cc8 V-1 MEDIA («a che punto siamo con il cliente Rossi?» prendeva la risposta fissa) e V-2 BASSA (piano detto due volte con l'anticipo)**: `FATTA` (2129aaf2, review #1058-S)
- **Merge di main dopo #545 e #546 (codice in brains/claude_cli.py e clients/voice/ascolto.py)**: `FATTA` (41d9e7f3, review di merge #1054-S APPROVATO)

---

## §2 GIT DIFF --STAT (sessione)

BASE = c22b2f40 (main dopo l'ultimo merge di main nel ramo, #554).

```
 .claude/agents/memoria_revisore.md |   25 +++++++
 gas.py                             |   91 ++++++++++++++++++++++-
 modules/sottofondo/__init__.py     |   91 ++++++++++++++++++++++-
 modules/voice/server.py            |  216 +++++++++++++++++++++++++++++++++++++++++++++++++++--
 reports/diff_sessione.md           |   24 +++---
 reports/handoff.md                 | n/d
 reports/roadmap.md                 |    2 +-
 reports/stato_progetto.md          |    2 +
 reports/ultimo_report.md           |   53 ++++++-------
 tests/test_unit_kernel.py          |  228 +++++++++++++++++++++++++++++++++++++++++++++++++++++++-
 tests/test_unit_voice_server.py    |  307 ++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++-
```

NB: la riga di `reports/handoff.md` porta `n/d` (il suo conteggio non è misurabile mentre si scrive) e la riga di totale è tolta (regola «n/d», decisione dell'operatore del 2026-10-24).

## §3 GIT LOG --ONELINE (sessione)

```
d8dc9718 merge: main nel ramo (#554, codice CRM; review di merge #1070-S APPROVATO)
117305f1 docs(fine-task): handoff della #542 dopo il merge di main
ea3d7da7 merge: main nel ramo della V1 fetta 1 (dopo #551-#553, solo reports)
e2cd717b docs(fine-task): report della #542 dopo la verifica esterna su 25924cc8
2129aaf2 fix(voce): V1 — «a che punto sei?» solo con complementi sui compiti; niente anticipo sulla frase col «Vado?» (verifica esterna #542 su 25924cc8 V-1/V-2)
8a333bb6 chore(revisore): memoria review #1058 — APPROVATO CON RISERVE
25924cc8 docs(fine-task): report della #542 dopo le MEDIE su 2c3a11da
524030df fix(voce): V1 — senza schermo il «Vado?» è sempre l'ultima frase; il sì nel seguito annuncia la firma quando serve (bot #542 su 2c3a11da V-1, verifica esterna V-1/V-2/V-5)
9cd7fc62 chore(revisore): memoria review #1057 — APPROVATO CON RISERVE
2c3a11da docs(fine-task): verdetto #1055-S riemesso con i path completi (gate B)
67371236 docs(fine-task): report della #542 dopo le MEDIE della verifica esterna su 0d2454f8
4b4f779b fix(voce): V1 — il «Vado?» tagliato dal parlato si dice in coda; «pausa»/«basta» ed errore del seguito chiudono il via (verifica esterna #542 V-1/V-2)
5e49a325 chore(revisore): memoria review #1056 — APPROVATO CON RISERVE
d58f5daf chore(revisore): memoria review #1055 — APPROVATO CON RISERVE
e3132d2b docs(fine-task): handoff della #542 dopo il merge di main (#550)
3b4b4e39 merge: main nel ramo della V1 fetta 1 (dopo la #550, solo reports)
1d63206f docs(fine-task): handoff della #542 dopo il merge di main (#549)
e59233d4 merge: main nel ramo della V1 fetta 1 (dopo la #549, solo reports e memoria del revisore)
0d2454f8 docs(fine-task): report della #542 dopo le BASSE del via e il merge di #545/#546
41d9e7f3 merge: main nel ramo della V1 fetta 1 (#545, #546; review di merge #1054-S APPROVATO)
b713d354 fix(voce): V1 — «Sì?», «Sì, 2», «perfetto» da solo non sono un via; «Vado?» deve chiudere la parte detta (bot #542 su 6bd38d67 V-1/V-3)
512975da chore(revisore): memoria review #1053 — APPROVATO CON RISERVE
6bd38d67 docs(fine-task): decisione di M1 sul sì nel seguito nei report della #542
96a7803c merge: main nel ramo della V1 fetta 1 (dopo la #543; decisione di M1 sul sì nel seguito nello stato)
291b390f docs(fine-task): report della V1 fetta 1 dopo il secondo giro del bot (#542)
4ed5872b merge: main nel ramo della V1 fetta 1 (solo reports e memoria del revisore)
8f3a12e0 fix(voce): V1 — «a che punto sei?» dal codice solo con l'attivazione; «grazie» e «bene» da solo non sono un sì (bot #542 su 8de18abb)
6133ff85 chore(revisore): memoria review #1052 — APPROVATO CON RISERVE
8de18abb docs(fine-task): report della V1 fetta 1 dopo le correzioni del bot (#542)
bfd6f0e6 fix(voce): V1 — solo un «Vado?» detto a voce apre il via; seguito non salvato annulla il via (bot #542 V-1/V-2)
b5bbd460 chore(revisore): memoria review #1051 — APPROVATO
49886727 chore(revisore): memoria review #1050 — APPROVATO CON RISERVE
5d7bbb74 chore(revisore): memoria review #1049 — APPROVATO CON RISERVE
1d047e8d merge: main nel ramo della V1 fetta 1 (solo reports: stato di main + riga priorità V1-V5)
acb811f5 docs(stato): #542 decisione compiti a orario col «Vado?», riserve del bot e della verifica esterna
c0df3e28 docs(fine-task): report della V1 fetta 1
ec45ac28 fix(voce): «Vado?» contato solo nella parte detta a voce (R-1047S-1)
423c7f55 feat(voce): V1 fetta 1, dalla conversazione a voce al compito in coda
```

NB: log completo dei commit della PR, merge di main e commit della memoria del revisore compresi (V-4 del bot su 6bd38d67).

NB: il commit di fine-task che contiene questo file non compare in questo log, per costruzione.

## §4 VERDETTO DEL REVISORE (per commit motore)

Commit 423c7f55 (`gas.py`, `modules/voice/server.py`, `modules/sottofondo/__init__.py`, test): review #1047-S, verdetto integrale:

## VERDETTO: APPROVATO CON RISERVE

Review #1047-S. Diff staged di claude/voce-v1-progetto, partito da main a92a932a: 7 file, +454/−8. Lo sha256 del diff staged è b9521f6d, uguale prima e dopo la review e uguale alla copia in /tmp/claude-0/-home-user-Gas/bbb95bff-21f7-5fb1-9612-e74ec6e464ca/scratchpad/dv1.diff. Il worktree coincide con l'indice. Prima della review ho letto CLAUDE.md (§2, §5, §7, §8, §9), stato_progetto, roadmap §0 e la memoria del revisore.

**Test lanciati da me**
- tests/test_unit_kernel.py lanciato come script: 1450 PASS, 0 FAIL. Comprende T105V1a–e e il T105a adattato, con il round-trip §7 a più turni.
- tests/test_unit_voice_server.py: 368 passed (qui girano anche gli 11 test che all'esecutore risultavano saltati), compresi i 7 test V1.
- test_unit_sottofondo più test_unit_telegram_voce: 604 passed.

**Elementi del diff esaminati**
- `gas.py:1594` — `e_si_al_via` riconosce il sì con una lista bianca, sulla frase intera, al massimo 6 parole. Rischio: un «sì, ma…» o una negazione presi per un sì. Prove dirette: «va bene ma» → False, «certo che no» → False, «sì sì no» → False, «non vai» → False. «bene» da solo e «ok ok ok» → True, accettabile. Esito: ok.
- `gas.py:1607` — `chiede_il_via` scorre la storia con `reversed()`, senza slicing (§5 ok), salta i messaggi dei tool e vuole come ultimo messaggio una risposta di Gas col testo. Rischio: si fida di un «Vado?» che l'operatore non ha sentito. Esito: riserva R-1047S-1 (sotto).
- `gas.py:6781` — `_via_voce` è calcolato su `user_prompt` PRIMA che il messaggio entri nella storia (`gas.py:6855`), solo se il turno è a voce, non effimero e con `in_sottofondo` offerto. Rischi esclusi:
  - un sì scritto a testo: lì `_turno_voce` è falso e non c'è nessun cambio;
  - il turno effimero: `_turno_voce` è falso e lo strumento non è offerto;
  - i compiti in sottofondo: la richiesta è negata prima;
  - un testo iniettato nel piano: non può fabbricare il sì, che viene solo da `user_prompt`.

  Esito: ok.
- `gas.py:6326` — nel turno a voce senza firma, se manca il via torna `VIA_VOCE_MANCANTE`. Il via vale per un solo compito: viene consumato prima dei controlli su forte, tetto e notifiche, una scelta prudente. Il percorso a orario (`alle`) passa dallo stesso controllo. Con la finestra contaminata il cancello (`gas.py:7231`) parcheggia la chiamata per la firma prima di eseguirla; la firma poi esegue con `firmata=True`, che è più forte del sì. Cancello e firme non sono toccati. Esito: ok.
- `modules/voice/server.py:1299` — «a che punto sei?» ha una risposta fissa senza cervello, preceduta dai compiti finiti solo fuori dal seguito. `_finiti_jobs` si azzera a ogni richiesta (`modules/voice/server.py:1194`). I log non contengono testo dell'utente: solo `type(exc).__name__` o frasi fisse. Esito: ok. Riserva R-1047S-4 per il seguito.
- `modules/voice/server.py:1560` — `_via_nel_seguito`: nel seguito il «sì» dopo «Vado?» dà `RISPOSTA_VIA_SEGUITO` e non avvia niente. Fail-safe §9 rispettato (False sull'eccezione). Esito: ok.
- `modules/sottofondo/__init__.py:1854` — `avanzamento` dice il titolo del compito (80 caratteri), i minuti, i passi solo come numeri (il testo dei passi non c'è mai) e la percentuale. Il denominatore è sempre maggiore di zero perché `_leggi_piano` restituisce [] oppure da 1 a PIANO_PASSI_MAX passi validi. Tutto in try, con un warning senza testo. Esito: ok.
- `modules/voice/server.py:346` — `_PROGETTO_VOCE` è accodata sia a ISTRUZIONE_VOCE sia a ISTRUZIONE_VOCE_SCHERMO. Esito: riserva R-1047S-3.

**Riserve, tutte BASSE (da tracciare in stato_progetto.md)**
- R-1047S-1: `chiede_il_via` cerca «Vado?» in tutto il messaggio, anche nella parte dopo la riga vuota, che va a schermo e non viene detta. Prova: «Ti leggo i risultati?\n\nDettaglio… Vado?» → True. In questo caso l'operatore risponde «sì» a un'altra domanda e il via si apre. Correzione: cercare solo nella parte detta (prima di `_PARAGRAFO`) o nell'ultima frase.
- R-1047S-2: il «Vado?» non scade, e la storia resta su disco tra un riavvio e l'altro. Le risposte fisse che non entrano nella storia («a che punto sei?», via nel seguito, annullo) non lo chiudono. Quindi un «Hey Jarvis, ok» detto ore dopo, o subito dopo «a che punto sei?», vale come via.
- R-1047S-3: anche i vocali Telegram ricevono `_PROGETTO_VOCE`, tramite `istruzione_turno_voce(True)` in `modules/telegram/bot.py:1998`, ma il kernel lì non è a voce (manca `voce=True`). Il flusso «Vado?» quindi è chiesto solo dall'istruzione al modello, senza controllo del codice. Non è un indebolimento (prima non c'era nessun controllo), ma è un cambio di comportamento su Telegram non dichiarato e non provato. Va dichiarato, oppure applicato anche lì.
- R-1047S-4: nel seguito, «come va il lavoro …» detto dalla TV fa dire a voce il titolo del compito in corso. Il dato è dello stesso tipo che già escono da /coda e dalla frase dei compiti finiti.

**Cosa non ho verificato**
- Il comportamento reale sul Mac (microfono, trascrizione Groq, seguito con audio vero): non si riproduce in dev.
- I 7 mutanti dichiarati dall'esecutore non li ho rilanciati uno per uno. Ho controllato a lettura che T105V1a/b/d coprono la rimozione del controllo, del consumo del via e di `chiede_il_via`.
- La concorrenza tra una lettura di `kernel.history` dal thread HTTP e un turno in corso nello stesso server: dipende dal lock del server voce, che non ho analizzato. È comunque protetto dal try, con False in caso di errore.

**Memoria**
Ho aggiunto in coda a .claude/agents/memoria_revisore.md la riga contatore #1047-S e una lezione. Il file è nel worktree /tmp/claude-0/-home-user-Gas/bbb95bff-21f7-5fb1-9612-e74ec6e464ca/scratchpad/wtv1, NON in staging. Come chiesto non ho lanciato commit_memoria_revisore.sh: va committata dall'agente principale.

Commit ec45ac28 (`gas.py`, `tests/test_unit_kernel.py`): review #1048-S, verdetto integrale:

## VERDETTO: APPROVATO CON RISERVE

Review #1048-S. Diff staged di claude/voce-v1-progetto: 2 file, +9/−1; lo sha256 di ../dv1b.diff inizia con cd123f95.

Elementi esaminati:
- `gas.py:1620` — la parte detta ora si ricava con `re.split(r"\n[ \t]*\n", testo, maxsplit=1)[0]` e «Vado?» si cerca solo lì. Rischio esaminato: il separatore deve essere lo stesso del server. Esito: ok. È identico a `_PARAGRAFO` (`modules/voice/server.py:382`), usato da `parte_parlata` (`modules/voice/server.py:588`) e dall'anticipo della prima frase (`modules/voice/server.py:519`). Anche il caso `\r\n\r\n` è coerente: nessuno dei due lo divide (sonda fatta). R-1047S-1 è chiusa.
- `gas.py:1621` — i falsi negativi vanno nella direzione sicura: il sì viene negato con `VIA_VOCE_MANCANTE`, mai un via senza consenso. Due casi in cui la parte detta e quella controllata non coincidono:
  - **R-1048S-1 BASSA.** Il kernel non toglie le righe vuote iniziali, mentre `parte_parlata` e `frasi_voce` sì. La sonda `"\n\nPasso 1, passo 2. Vado?"` dà False, ma il server dice tutto il piano. Rimedio da una riga: `testo.strip()` prima dello split.
  - **R-1048S-2 BASSA (la domanda che mi hai fatto).** Senza schermo (formato `audio+pezzi`, `ISTRUZIONE_VOCE`, client H24 del Mac), `frasi_voce` (`modules/voice/server.py:428`) dice TUTTA la risposta, anche dopo la riga vuota. Sonda: `"Piano breve.\n\nPasso 1 e 2. Vado?"` viene detta per intero, compreso «Vado?», ma `chiede_il_via` dà False. Il sì viene negato e il modello rifà il piano: possibile giro a vuoto se ripete la stessa forma. Il caso è poco probabile, perché `ISTRUZIONE_VOCE` chiede 1-2 frasi senza formattazione. Un'eccezione nel kernel non conviene: il kernel non sa se c'è uno schermo, quindi bisognerebbe passargli quell'informazione. Rimedio economico: chiedere in `_PROGETTO_VOCE` e in `VIA_VOCE_MANCANTE` di mettere il piano e «Vado?» senza righe vuote prima.
- `tests/test_unit_kernel.py:13559` — caso «Vado?» solo nel dettaglio → False. Rischio: mutante «cerca in tutto il testo». Esito: ok, il caso lo prende (come dichiarato).
- `tests/test_unit_kernel.py:13561` — caso «Vado?» nella parte detta con dettaglio dopo → True. Rischio: una correzione troppo stretta che non trova più il «Vado?» legittimo. Esito: ok.

Cosa non ho verificato: non ho rilanciato la suite completa da 1450 PASS, né il mutante (mi fido del dato dichiarato). Ho fatto solo sonde dirette su `chiede_il_via`, `parte_parlata` e `frasi_voce`. Il comportamento reale del modello (se a voce mette davvero righe vuote) non si riproduce senza il cervello vivo.

Memoria: ho aggiunto la riga contatore #1048-S e una lezione in coda a `/tmp/claude-0/-home-user-Gas/bbb95bff-21f7-5fb1-9612-e74ec6e464ca/scratchpad/wtv1/.claude/agents/memoria_revisore.md`. Non l'ho messa in stage e non ho lanciato `scripts/commit_memoria_revisore.sh`, come mi hai chiesto: il commit della memoria resta a te. Il diff è in `/tmp/claude-0/-home-user-Gas/bbb95bff-21f7-5fb1-9612-e74ec6e464ca/scratchpad/dv1b.diff`.

Commit bfd6f0e6 (`gas.py`, `modules/voice/server.py`, test): review #1049-S → #1050-S → #1051-S sullo stesso diff cresciuto.

Review #1049-S (T105V1f (prima versione, solo test)), verdetto integrale:

## VERDETTO: APPROVATO CON RISERVE

Diff revisionato: tutto lo staged di `claude/voce-v1-progetto` nel worktree wtv1. È identico a /tmp/claude-0/-home-user-Gas/bbb95bff-21f7-5fb1-9612-e74ec6e464ca/scratchpad/d1049.diff (sha256 21d328f8…). File toccati: gas.py (+17/−2), tests/test_unit_kernel.py (+65), tests/test_unit_voice_server.py (+4), reports/stato_progetto.md. Prima di cominciare ho letto CLAUDE.md §5, lo stato del progetto e la memoria del revisore. Nel diff non c'è slicing della storia né simulazione dell'output dei tool.

**Elementi esaminati**
- `gas.py:1558` — nuova chiave `CHIAVE_DETTO_A_VOCE`, aggiunta ai segni interni (`_SEGNI_INTERNI`) che vengono tolti prima di mandare i messaggi ai provider. Rischio esaminato: la chiave arriva ai provider in formato chat e una richiesta finisce in 400. Il payload principale passa da `_senza_segni_interni` (gas.py:7071) e la riflessione manda solo una trascrizione testuale. Esito: ok nel codice, ma il test non lo prova (vedi R-1049S-1).
- `gas.py:1622` — `chiede_il_via` vuole il segno sull'ultimo messaggio assistant non-tool. Rischio esaminato: comportamento quando il segno manca. È fail-closed in tutti i casi che ho controllato:
  - il riepilogo di compressione (gas.py:2564) è senza segno, quindi via negato;
  - un messaggio con `tool_calls` (gas.py:7170) non ha segno, quindi via negato;
  - una risposta finale vuota non viene aggiunta, quindi via negato;
  - le storie già su disco, senza segno, perdono il via una volta sola.
  
  I messaggi recenti conservati dopo la compressione mantengono i loro dict, segno compreso. Esito: ok.
- `gas.py:7337` — segno messo sulla risposta finale solo se `_turno_voce` vale true. `_turno_voce` si ricalcola a ogni turno (gas.py:6779: voce e non effimero), quindi i turni a testo e i vocali Telegram restano senza segno, coerente con R-1047S-3. L'unico altro punto che aggiunge un assistant finale nella storia è il blocco del kernel dopo la firma (gas.py:4790): è senza segno, quindi fail-closed. Esito: ok.
- `gas.py:2777` — `registra_seguito` mette il segno sulla risposta del seguito. Ho verificato la tua lettura: il server registra ogni seguito rivolto a Gas (`modules/voice/server.py:1485`), dopo la chiusura del generatore. Il V-1 MEDIA del bot, nella forma descritta, non si riproduce: dopo il seguito l'ultimo «Vado?» è quello del piano cambiato e, con un seguito in finestra, `in_sottofondo` passa dalla firma (T105V1f lo conferma). Se `registra_seguito` fallisce prima dell'append, resta il «Vado?» vecchio (stesso caso di R-1049S-2). Esito: ok, con la riserva R-1049S-2.
- `tests/test_unit_kernel.py:13593` (T105V1f) e `tests/test_unit_kernel.py:13610` (T105V1g). Mutanti provati sul kernel:
  1. tolto il controllo del segno in `chiede_il_via`: preso (fallisce T105V1e/g);
  2. tolto il segno in `registra_seguito`: preso (T105V1f);
  3. tolto il segno nella risposta finale: preso (T105V1b e il blocco T105V1);
  4. seguito non registrato: preso (T103g/h, T105V1f);
  5. tolta la chiave da `_SEGNI_INTERNI`: **sopravvive**.
  
  Esito: riserva R-1049S-1.
- `tests/test_unit_voice_server.py:4939` — la fixture del seguito porta il segno, così il test resta significativo. Esito: ok.

**Riserve (tutte BASSE)**
- **R-1049S-1 BASSA**: l'asserzione di T105V1g «il segno non va ai provider» non prova niente. Il fake di claude-cli registra lo stdin (tests/test_unit_kernel.py:13460), che contiene solo il testo, quindi il mutante 5 passa. La pulizia conta per i provider gratuiti in formato chat (dict grezzi), dove una chiave sconosciuta può dare un 400. Rimedio: verificare l'assenza della chiave nei `messages` passati a un client in formato chat finto, come già fa T103h per la chiave del seguito.
- **R-1049S-2 BASSA** (variante residua del V-1 del bot): un seguito che cambia il piano ma non viene registrato lascia in storia il «Vado?» vecchio, con il segno. Succede in due casi:
  - il modello chiede uno strumento e il server risponde «Per farlo ripetimelo dicendo prima Hey Jarvis.» (`modules/voice/server.py:1470`, ritorna prima di `registra_seguito`);
  - il seguito viene giudicato «non per me».
  
  Se poi l'operatore dice un «Hey Jarvis, vai» corto, parte il piano vecchio. Non passa dalla firma, perché senza seguito registrato in finestra la firma non scatta. Serve un errore del modello oppure un sì corto subito dopo l'invito a ripetere. Una ripetizione lunga («fai Milano e vai») non è un sì per `e_si_al_via`, quindi è sicura.

**Test**
- Kernel: 1452 PASS, 0 FAIL, lanciato da solo. In una prima run ho visto 1450/1 (T113f) e in un'altra 1437/15 (tutti T105*): girava in parallelo con un'altra esecuzione della suite (pgrep l'ha confermato) e le due condividono stato. Non dipende dal diff.
- `pytest tests/test_unit_voice_server.py tests/test_unit_telegram_voce.py`: 599 passed.

**Non verificato**
- Comportamento reale sul Mac (server voce, seguito con TV, Telegram che firma): non riproducibile qui.
- Rifiuto concreto di Groq/OpenRouter per una chiave extra: non ho fatto chiamate di rete.

Memoria aggiornata e committata nel worktree: riga #1049-S più 2 lezioni (commit 5d7bbb74), in /tmp/claude-0/-home-user-Gas/bbb95bff-21f7-5fb1-9612-e74ec6e464ca/scratchpad/wtv1/.claude/agents/memoria_revisore.md.


Review #1050-S (T105V1f/g/h, CHIAVE_DETTO_A_VOCE, annulla_via), verdetto integrale:

## VERDETTO: APPROVATO CON RISERVE

Ho revisionato l'intero diff staged del worktree wtv1 (branch `claude/voce-v1-progetto`, HEAD 5d7bbb74): è identico a /tmp/claude-0/-home-user-Gas/bbb95bff-21f7-5fb1-9612-e74ec6e464ca/scratchpad/d1050.diff (sha256 435a33c8…, 5 file, +152/−15) e contiene anche le parti già approvate nella #1049-S. Prima della review ho letto CLAUDE.md §5, lo stato del progetto e la memoria del revisore. Nel diff non c'è slicing della storia né simulazione dell'output dei tool.

**Elementi esaminati**
- `gas.py:2777` — `annulla_via()` mette `_via_annullato` a True. Rischio esaminato: un'eccezione nel server. È una semplice assegnazione, e in più il chiamante la avvolge in try/except con log.warning (§9). Esito: ok.
- `gas.py:6803` — anche `_via_voce` richiede che il flag sia spento, letto con getattr e default False. Rischio esaminato: un «Hey Jarvis, vai» che avvia il piano vecchio dopo un seguito non salvato. Il caso è chiuso: il mutante che ignora il flag fa fallire T105V1h. Esito: ok.
- `gas.py:7348` e `gas.py:2801` — il flag torna False quando c'è una nuova risposta finale a voce (quella che riceve il segno) e dentro `registra_seguito`. Rischio esaminato: un reset mancante. Il mutante sul reset della risposta finale viene preso da T105V1h. Il mutante sul reset in `registra_seguito` invece SOPRAVVIVE. È la direzione sicura: il sì viene negato e il modello rifà il piano. Esito: riserva R-1050S-1.
- `modules/voice/server.py:1473` — sul ramo serve_attivazione del seguito (`strumento_negato`) il server chiama `annulla_via` con try/except §9. Il mutante che non lo chiama viene preso da `test_v1_seguito_che_chiede_strumento_annulla_il_via` (`tests/test_unit_voice_server.py:4940`). Esito: ok.
- `modules/voice/server.py:1574` — anche `_via_nel_seguito` rispetta il flag. Il mutante che lo ignora viene preso dallo stesso test (seconda parte: niente RISPOSTA_VIA_SEGUITO). Esito: ok.
- R-1049S-1: ora T105V1g verifica `_senza_segni_interni` direttamente (`tests/test_unit_kernel.py:13610`). Il mutante che toglie la chiave dai segni interni (`_SEGNI_INTERNI`), che nella #1049 sopravviveva, adesso fa fallire T105V1g. Esito: ok, riserva chiusa.
- La scelta «un seguito "non per me" non annulla il via» la condivido. Quel parlato era della stanza, quindi il piano detto all'operatore resta valido. Se un cambio di piano viene scambiato per «non per me», Gas non risponde e l'operatore se ne accorge. Il flag vive solo in memoria e un riavvio lo dimentica: è dichiarato nel docstring ed è accettabile come BASSA, perché serve un riavvio proprio tra il seguito e il sì.

**Riserve (tutte BASSE)**
- **R-1050S-1 BASSA**: il reset del flag in `registra_seguito` (`gas.py:2801`) non è coperto da nessun test, perché il mutante passa. Rimedio: in T105V1h, dopo `annulla_via()`, chiamare `registra_seguito(…, "… Vado?")` e verificare che `chiede_il_via` sia vero e il flag spento.
- **R-1050S-2 BASSA**: se `registra_seguito` fallisce prima di scrivere nella storia (ritorna False o il server prende un'eccezione, `modules/voice/server.py:1485`), il via non viene annullato. Il seguito ha avuto risposta ma non sta nella storia, quindi resta valido il «Vado?» vecchio: è lo stesso scenario di R-1049S-2, ma sul ramo d'errore. Rimedio semplice: chiamare `annulla_via()` anche quando la registrazione non riesce.

**Test (lanciati uno alla volta, mai in parallelo)**
- Kernel: 1453 PASS, 0 FAIL.
- `pytest tests/test_unit_voice_server.py tests/test_unit_telegram_voce.py`: 600 passed.
- Mutanti: 7 provati, 6 presi, 1 sopravvissuto (il reset in `registra_seguito`, vedi R-1050S-1).

**Non verificato**
- Comportamento reale sul Mac (server voce, seguito con la TV, riavvio del servizio tra seguito e sì): non riproducibile qui.
- Concorrenza tra il thread del server che scrive il flag e un turno in corso: non l'ho analizzata. Se scatta, al peggio nega il via, cioè la direzione sicura.

Ho aggiornato e committato la memoria del revisore nel worktree: riga #1050-S più una lezione, commit 49886727, file /tmp/claude-0/-home-user-Gas/bbb95bff-21f7-5fb1-9612-e74ec6e464ca/scratchpad/wtv1/.claude/agents/memoria_revisore.md.


Review #1051-S (commit bfd6f0e6 (diff finale)), verdetto integrale:

## VERDETTO: APPROVATO

Ho revisionato l'intero diff staged del worktree wtv1 (branch `claude/voce-v1-progetto`, HEAD 49886727). È identico a /tmp/claude-0/-home-user-Gas/bbb95bff-21f7-5fb1-9612-e74ec6e464ca/scratchpad/d1051.diff (sha256 a5158c19…, 5 file, +181/−16). Comprende tutto quello già approvato nelle #1049-S e #1050-S. Prima ho letto CLAUDE.md §5, lo stato e la memoria del revisore. Nel diff non ci sono slicing della storia né simulazione dei tool.

**Elementi esaminati**
- `modules/voice/server.py:1497` — `salvato = bool(registra(prompt, result_content))` dentro try/except §9; un'eccezione lascia `salvato` a False. Rischio esaminato: un seguito che ha avuto risposta ma non è entrato nella storia senza che il via venga annullato. Esito: ok.
- `modules/voice/server.py:1502` — se il seguito non è salvato, il server chiama `annulla_via()` (anche questa in try/except con log.warning, §9). Questo copre tre casi: registra ritorna False, registra solleva un'eccezione, il kernel non ha registra_seguito. Mutante «if False» (con la riga di commento come contesto, per colpire proprio questa riga): preso da `test_v1_seguito_non_salvato_annulla_il_via` (`tests/test_unit_voice_server.py:4964`). Mutante «salvato = True fisso»: preso dallo stesso test. Esito: ok.
- `tests/test_unit_kernel.py:13632` (T105V1h) — dopo `annulla_via`, un `registra_seguito` con un nuovo «Vado?» deve spegnere il flag e riaprire il via. Il mutante senza il reset in `registra_seguito` (`gas.py:2801`), che nella #1050 sopravviveva, adesso è preso. Esito: ok, R-1050S-1 chiusa.
- Nota non bloccante, direzione sicura: se `registra_seguito` ritorna False solo perché il salvataggio su disco è fallito, la storia in memoria è già aggiornata ma il via resta annullato. In quel caso il sì viene negato e il modello rifà il piano fino alla prossima risposta a voce. Non apre mai un via senza consenso.

**Test (lanciati in sequenza, niente in parallelo)**
- Kernel: 1453 PASS, 0 FAIL.
- `pytest tests/test_unit_voice_server.py tests/test_unit_telegram_voce.py`: 601 passed.
- Mutanti: i 3 richiesti sono tutti presi. Un primo tentativo del mutante del server era finito per errore sulla riga del warning interno (`if not salvato:` più indentato) e quindi «sopravviveva». L'ho rifatto con il contesto e il diff del mutante conferma che è stata cambiata la riga 1502.

**Non verificato**
- Il comportamento reale sul Mac (server voce, disco che fallisce durante un seguito): non riproducibile qui.
- Il ramo «registra solleva un'eccezione» non ha un test dedicato. Passa però dallo stesso `if not salvato`, che il test del kernel finto senza registra_seguito copre.

La memoria del revisore è aggiornata e committata nel worktree: riga #1051-S più 1 lezione, commit b5bbd460. Il file è /tmp/claude-0/-home-user-Gas/bbb95bff-21f7-5fb1-9612-e74ec6e464ca/scratchpad/wtv1/.claude/agents/memoria_revisore.md.


Commit 8f3a12e0 (`gas.py`, `modules/voice/server.py`, test): review #1052-S, verdetto integrale:

## VERDETTO: APPROVATO CON RISERVE

Diff revisionato: tutto lo staged del worktree wtv1 (branch `claude/voce-v1-progetto`, HEAD 8de18abb), identico a /tmp/claude-0/-home-user-Gas/bbb95bff-21f7-5fb1-9612-e74ec6e464ca/scratchpad/d1052.diff (sha256 f73a9454…, 5 file +32/−7). Prima della review ho letto CLAUDE.md §5, lo stato e la memoria del revisore. Nel diff non c'è slicing della storia né simulazione dei tool.

**Elementi esaminati**
- `modules/voice/server.py:1302` — `chiede_avanzamento` viene intercettato solo se `not self._seguito()`. Nel seguito la frase va al turno effimero e passa dal filtro della stanza.
  - Rischio esaminato: lo stato dei compiti detto a chi parla nella stanza. Chiuso.
  - Il mutante che toglie la guardia è preso da `test_v1_a_che_punto_sei_nel_seguito_passa_dal_filtro` (`tests/test_unit_voice_server.py:4914`).
  - `_compiti_finiti` resta chiamato prima di `_avanzamento` sul ramo di attivazione, quindi l'ordine per l'antiduplicato di «L'ultimo» non cambia.
  - Chiude anche R-1047S-4.
  - Esito: ok, con la riserva R-1052S-1.
- `gas.py:1588` — «grazie» tolto da `_PAROLE_CONTORNO`. Il mutante che lo rimette fa fallire T105V1e, perché «ok grazie», «perfetto, grazie» e «allora va bene grazie» tornano a valere come sì. Esito: ok, con la riserva R-1052S-2.
- `gas.py:1600` — in `e_si_al_via` «bene» vale come assenso solo insieme a «va». Il mutante che riporta «bene» da solo fa fallire T105V1e. Ho sondato a mano:
  - «ok, va bene» e «bene, vai» → sì;
  - «va» e «pure» da soli → no;
  - «va bene grazie» → no.
  - Esito: ok.
- `tests/test_unit_kernel.py:13552` — T105V1e: i casi negativi e positivi nuovi corrispondono a quanto dichiarato. Esito: ok.
- Chi usa `e_si_al_via`: solo `run_turn` (`gas.py:6805`) e `_via_nel_seguito` (`modules/voice/server.py:1586`). Nessun test e nessun flusso dipendeva da «grazie» o da «bene» da solo come sì (grep sui test kernel, voce e telegram_voce). Esito: ok.

**Riserve (tutte BASSE)**
- **R-1052S-1 BASSA**: nel seguito «a che punto sei?» arriva a un turno effimero che non ha lo stato dei compiti nel prompt (a gas.py:6950 c'è solo l'istruzione del turno). Il modello può rispondere a vuoto o inventarsi un avanzamento, mentre prima riceveva lo stato vero dal codice. Rimedio economico: nel seguito, a `chiede_avanzamento`, rispondere con una frase fissa che non rivela niente, tipo «Per lo stato dei compiti dimmi prima Hey Jarvis».
- **R-1052S-2 BASSA**: «sì grazie» e «sì, grazie» non contano più come sì (sondato: False). La direzione è sicura: il sì viene negato e Gas rifà il piano. Però è una risposta naturale dell'operatore e allunga il giro. Se si vuole accettarla, si può ammettere «grazie» solo quando c'è anche una parola di assenso forte («sì», «vai», «procedi»), non con «ok» o «perfetto».

**Test (lanciati uno dopo l'altro, mai in parallelo)**
- Kernel: 1453 PASS, 0 FAIL.
- `pytest tests/test_unit_voice_server.py tests/test_unit_telegram_voce.py`: 602 passed.
- Mutanti: i 3 richiesti sono tutti presi.
  - Guardia del seguito: test del server.
  - «grazie» rimesso: T105V1e, kernel 1452/1.
  - «bene» da solo: T105V1e, kernel 1452/1.

**Non verificato**
- Cosa risponde davvero il modello forte nel seguito a «a che punto sei?»: serve una chiamata reale, non riproducibile qui senza rete verso il provider.
- Comportamento sul Mac con la TV accesa.

Memoria del revisore aggiornata e committata nel worktree (riga #1052-S più 1 lezione, commit 6133ff85): /tmp/claude-0/-home-user-Gas/bbb95bff-21f7-5fb1-9612-e74ec6e464ca/scratchpad/wtv1/.claude/agents/memoria_revisore.md

Commit b713d354 (`gas.py`, test): review #1053-S, verdetto integrale:

## VERDETTO: APPROVATO CON RISERVE

Diff esaminato: tutto lo staged del worktree wtv1 (branch `claude/voce-v1-progetto`, HEAD 6bd38d67). È identico a /tmp/claude-0/-home-user-Gas/bbb95bff-21f7-5fb1-9612-e74ec6e464ca/scratchpad/d1053.diff (sha256 6230aacc…): gas.py più tests/test_unit_kernel.py, +26/−8. Prima ho letto CLAUDE.md §5, lo stato del progetto e la memoria del revisore. Nel diff non ci sono slicing della storia né simulazione dei tool.

**Elementi esaminati**
- `gas.py:1610` — `e_si_al_via` respinge ogni testo che contiene «?» o una cifra.
  - Rischio esaminato: un «Sì?» (domanda) o un «Sì, 2» (scelta) presi per un via. Sonde: «sì, alle 3» → False; «Sì.», «sì!», «vai…», «Sì, vai pure.» → True.
  - Il mutante che toglie la guardia è preso da T105V1e (kernel 1452/1).
  - Esito: ok.
- `gas.py:1593` — «perfetto» ed «esatto» spostati da `_PAROLE_SI` a `_PAROLE_CONTORNO`. Da soli non valgono come sì; «perfetto, vai» ed «esatto, procedi» sì.
  - Il mutante che rimette «perfetto» tra le parole di assenso è preso da T105V1e.
  - Esito: riserva R-1053S-1.
- `gas.py:1590` e `gas.py:1639` — `_DOMANDA_VIA` ora è ancorato in fondo, con le virgolette e la parentesi finali ammesse, e si applica a `detta.strip()`.
  - Rischio esaminato: un sì che risponde a una domanda fatta dopo il «Vado?». Il caso «Faccio X. Vado? O prima ti mando la lista?» dà False.
  - Il mutante senza ancora è preso da T105V1e.
  - `_DOMANDA_VIA` lo usa solo `chiede_il_via`.
  - Esito: riserva R-1053S-2.
- `tests/test_unit_kernel.py:13555` — T105V1e ha i nuovi casi negativi e positivi e il caso con due domande. Corrispondono a quanto dichiarato. Esito: ok.

**Riserve (tutte BASSE)**
- **R-1053S-1 BASSA**: «ok, perfetto» resta un sì, perché «ok» da solo lo è per scelta di progetto. È però la stessa presa d'atto di «ok grazie», che ora viene negata: incoerenza minore, da decidere se vale la pena.
- **R-1053S-2 BASSA**: se la parte detta chiude con un emoji («Vado? 🙂»), con «Vado?!», con «Vado?.» o col markdown «**Vado?**», il via non si apre: tutti questi casi danno False nelle sonde. Il risultato è sicuro (il sì viene negato e il modello rifà il piano), ma può far girare a vuoto. Passano invece «Vado ?», «"Vado?"», «Vado?» seguito da a capo e lo spazio non separabile in coda. Lo `.strip()` aggiunto è ridondante, perché `\s*$` copre già lo spazio finale: innocuo.

**Test (lanciati in sequenza, mai in parallelo)**
- Kernel: 1453 PASS, 0 FAIL.
- `pytest tests/test_unit_voice_server.py tests/test_unit_telegram_voce.py`: 602 passed.
- Mutanti: i 3 richiesti sono tutti presi.

**Non verificato**
- Con che frequenza il modello forte chiude davvero con emoji o markdown nelle risposte a voce: servirebbero chiamate reali, che qui non posso fare.
- Il merge di main (brains/claude_cli.py, clients/voice/ascolto.py da #545/#546) è fuori da questa review: lo vedo nella review di merge separata.

Memoria aggiornata e committata nel worktree: riga #1053-S più una lezione, commit 512975da. Il file è /tmp/claude-0/-home-user-Gas/bbb95bff-21f7-5fb1-9612-e74ec6e464ca/scratchpad/wtv1/.claude/agents/memoria_revisore.md.

Merge 41d9e7f3 (main con #545 e #546 nel ramo): review di merge #1054-S, verdetto integrale:

## VERDETTO: APPROVATO

La merge di origin/main in `claude/voce-v1-progetto` (PR #545 «claude -p pronto prima della chiamata» e #546 «suono locale ho sentito») non tocca il percorso V1 né la gestione del seguito. Kernel 1453 PASS, 0 FAIL; le quattro suite pytest richieste danno 1147 passed. Nessuna riserva.

Ho esaminato tutto lo staged del worktree wtv1 durante la merge (MERGE_HEAD cb8b424f, HEAD b713d354, sha256 8660b07f…). Coincide con /tmp/claude-0/-home-user-Gas/bbb95bff-21f7-5fb1-9612-e74ec6e464ca/scratchpad/d1054.diff. Prima ho letto CLAUDE.md §5, lo stato e la memoria del revisore.

Controlli preliminari:
- brains/claude_cli.py, clients/voice/ascolto.py e i loro due test nell'indice sono identici a MERGE_HEAD.
- gas.py e modules/ non cambiano rispetto a HEAD.
- Nessuno slicing della storia, nessuna simulazione dei tool.

**Elementi esaminati**
- `gas.py:7090` — il payload per i provider passa da `_senza_segni_interni(_window)` prima di arrivare a `ClaudeCliClient`. Rischio: che il processo pronto di main riceva i segni interni (`CHIAVE_DETTO_A_VOCE`) o storia non filtrata. Non succede: la trascrizione di claude_cli (`_trascrizione`, brains/claude_cli.py:185) usa solo role e content, e il processo pronto riceve la stessa riga di ingresso di un avvio a freddo. Esito: ok.
- `gas.py:6813` e `gas.py:5485` — il via (`_via_voce`, con `_via_annullato`) e l'offerta di `in_sottofondo` si decidono nel kernel prima della chiamata, e il consumo del via avviene quando il kernel esegue lo strumento. Il pre-avvio non c'entra. Rischio: che un processo pronto nato in un turno di attivazione, con `in_sottofondo` tra gli strumenti, venga riusato in un seguito effimero senza strumenti, o il contrario. Non succede, per due motivi:
  - `_prendi_pronto` (brains/claude_cli.py:871) confronta il file di sistema, che contiene la descrizione degli strumenti, e il comando: se sono diversi butta il processo e parte a freddo.
  - Il system prompt di Gas e l'istruzione del turno (`_PROGETTO_VOCE`, istruzioni del seguito) viaggiano nell'ingresso di ogni chiamata (`_blocco_sistema`), non nel file congelato del processo, quindi un processo pronto non porta mai un'istruzione vecchia.
  
  Esito: ok.
- `modules/voice/server.py:1302`, `modules/voice/server.py:1476`, `modules/voice/server.py:1508` — la guardia di `chiede_avanzamento` fuori dal seguito e i due `annulla_via` (seguito che chiede uno strumento, seguito non salvato) stanno nel server, a valle dell'evento finale del kernel. Main non tocca né il server né il formato degli eventi. Esito: ok.
- clients/voice/ascolto.py — il suono «ho sentito» parte in `turno()` prima dell'invio, sia con la parola di attivazione sia nel seguito. Non cambia quale funzione d'invio si usa (`invia_seguito` con `X-Gas-Seguito: 1`), né le durate della finestra o la chiusura della conversazione, e un errore del suono è intercettato (§9). Il via, che ora dipende dal seguito, non cambia. Nota preesistente di main, non della merge: il Pop suona anche per il parlato della stanza che poi il server scarta come «non per me». È solo un cenno sonoro, non rivela niente. Esito: ok.

**Test (eseguiti in sequenza)**
- `python3 tests/test_unit_kernel.py`: 1453 PASS, 0 FAIL.
- `pytest tests/test_unit_voice_server.py tests/test_unit_telegram_voce.py tests/test_unit_claude_cli.py tests/test_unit_voce_ascolto.py`: 1147 passed.

**Non verificato**
- Il processo pronto vero con la CLI `claude` e la riproduzione di `afplay` sul Mac: qui non si possono riprodurre (i test usano runner finti e il pre-avvio con runner finto resta spento).
- I report risolti nella merge (log di sessione, stato, bacheca, sonde): non li ho controllati riga per riga, sono fuori dal perimetro del motore.

Come chiesto, ho aggiunto in coda a /tmp/claude-0/-home-user-Gas/bbb95bff-21f7-5fb1-9612-e74ec6e464ca/scratchpad/wtv1/.claude/agents/memoria_revisore.md la riga #1054-S e una lezione. Il file NON è committato e la modifica NON è in staging (stato `MM`): includila tu nella chiusura della merge.

Commit 4b4f779b (`modules/voice/server.py`, test): review #1055-S, verdetto integrale (riemesso dal revisore con i path completi, richiesti dal gate B; sostanza invariata):

## VERDETTO: APPROVATO CON RISERVE

Ho riemesso il verdetto #1055-S con la stessa sostanza: ogni citazione ora riporta il path completo. I numeri di riga sono quelli del diff d1055 (/tmp/claude-0/-home-user-Gas/bbb95bff-21f7-5fb1-9612-e74ec6e464ca/scratchpad/d1055.diff, HEAD e3132d2b). Dopo le modifiche della #1056-S alcune righe di `modules/voice/server.py` si sono spostate, quindi a HEAD possono non coincidere.

Esito: V-2 è chiusa. V-1 resta aperta in un solo caso: percorso senza schermo con primo paragrafo oltre 800 caratteri (R-1055S-1, MEDIA). La correzione è di una riga e conviene farla prima del commit.

Diff esaminato: tutto lo staged del worktree wtv1 (branch `claude/voce-v1-progetto`, HEAD e3132d2b, nessuna merge in corso), identico a d1055 (sha256 64a53257…, server.py + test voce + stato, +96/−15). Prima della review ho letto CLAUDE.md §5, lo stato e la memoria del revisore. Nel diff non c'è slicing della storia né simulazione dei tool.

**Elementi esaminati**
- `modules/voice/server.py:389` — `_con_vado`: `_DOMANDA_VIA` importato dentro la funzione, ogni eccezione dà False (§9). La regola è la stessa del kernel, ma qui si fa `strip()` prima di dividere in paragrafi. Così con righe vuote in testa il server ridice «Vado?» mentre il kernel dà False (sonda «\n\nPiano. Vado?»). L'errore va nella direzione sicura ed è già noto come R-1048S-1. Esito: ok.
- `modules/voice/server.py:471` e `modules/voice/server.py:452` — `frasi_voce` aggiunge «Vado?» dopo `_PARLATO_VOCE_RESTO`. Però riceve il testo già normalizzato a riga 452 (`" ".join(testo.split())`): le righe vuote spariscono e `_con_vado` vede un solo «paragrafo», cioè tutto il testo. Il mutante che toglie l'aggiunta è preso da `test_v1_vado_tagliato_si_dice_lo_stesso` (`tests/test_unit_voice_server.py:4992`), ma il caso con più paragrafi resta scoperto. Esito: **riserva R-1055S-1**.
- `modules/voice/server.py:609` — guardia anti-doppio nel ramo a paragrafi di `parte_parlata`. Sopravvivono due mutanti: quello che toglie la guardia e quello che toglie l'aggiunta nel ramo a paragrafi (`primo + " " + _VADO`). Quell'aggiunta scatta quasi mai: o il taglio interno ha già aggiunto il «Vado?», o la guardia restituisce subito. Effetto collaterale della guardia: nel caso più comune (piano breve più dettaglio a schermo) il parlato diventa «Cerco fornitori a Milano. Vado?» senza «Il resto è a schermo.». Prima era «… Vado? Il resto è a schermo.». Esito: **riserva R-1055S-2**.
- `modules/voice/server.py:620` (ramo a frasi di `parte_parlata`, aggiunta dopo `_PARLATO_RESTO`) — il mutante che toglie l'aggiunta è preso da `test_v1_vado_tagliato_si_dice_lo_stesso`. Ho verificato a mano l'invariante «frasi_parlate unite == parte_parlata» su 5 casi: breve con schermo, lungo su un paragrafo, lungo con schermo, 4 frasi, righe vuote in testa. Vale sempre, perché «Vado?» viene aggiunto come frase a sé dopo un punto. Esito: ok.
- `modules/voice/server.py:1300` e `modules/voice/server.py:1601` — `_annulla_via` è ora un metodo unico con try/except §9. Viene chiamato su «pausa»/«basta» (con attivazione e nel seguito) e sull'evento `error` del kernel in un turno di seguito. I due blocchi che c'erano prima sono stati sostituiti da questo metodo senza cambiare comportamento. Mutanti presi:
  - niente annullo su pausa: preso da `test_v1_pausa_annulla_il_via` (`tests/test_unit_voice_server.py:5012`);
  - niente annullo su errore: preso da `test_v1_seguito_con_errore_annulla_il_via` (`tests/test_unit_voice_server.py:5027`).
  
  Esito: ok.
- `modules/voice/server.py:588` (in `sintesi`, il controllo su `_FRASI_FISSE`) — «Vado?» non è tra le frasi fisse, quindi va alla sintesi normale. È corretto e costa solo una sintesi breve. Esito: ok.

**Riserve**
- **R-1055S-1 MEDIA**: nel percorso senza schermo (`frasi_voce`, il client H24 del Mac secondo R-1048S-2) il «Vado?» non viene ridetto quando tre condizioni valgono insieme:
  - il primo paragrafo detto supera 800 caratteri;
  - il primo paragrafo chiude con «Vado?»;
  - segue un secondo paragrafo.
  
  Nella sonda «lungo + schermo» il kernel dà True e non viene detto nessun «Vado?». L'ultima cosa che l'operatore sente è «C'è altro, chiedimi se vuoi il resto.»: un «sì» detto a quella frase apre il via e avvia il compito. È proprio il caso che V-1 doveva chiudere. La probabilità è bassa, perché `_PROGETTO_VOCE` chiede al massimo 4 passi in due frasi. Rimedio (una riga): salvare `originale = testo` prima della normalizzazione e chiamare `_con_vado(originale, " ".join(frasi))`, più un caso con due paragrafi nel test.
- **R-1055S-2 BASSA**: la guardia a `modules/voice/server.py:609` fa sparire «Il resto è a schermo.» quando il primo paragrafo chiude con « Vado?», e l'operatore non sa che c'è un dettaglio a schermo. Proposta: dire «… Il resto è a schermo. Vado?», oppure accettarlo come scelta.

**Test (eseguiti in sequenza)**
- Kernel: 1453 PASS, 0 FAIL.
- `pytest tests/test_unit_voice_server.py tests/test_unit_telegram_voce.py`: 605 passed.
- Mutanti richiesti: 4 su 4 presi. In più ne sopravvivono due (ramo a paragrafi e guardia, vedi sopra).

**Non verificato**
- La sintesi vocale vera di «Vado?» con ElevenLabs e il formato che il client del Mac usa davvero: qui non si possono riprodurre.
- La scadenza del via alla chiusura del seguito: per decisione di M1 è rimandata alla fetta «sì nel seguito».

Memoria: riga #1055-S già committata in d58f5daf, nessuna modifica in questa riemissione.

Stesso commit, dopo le correzioni di R-1055S-1/2: review #1056-S, verdetto integrale:

## VERDETTO: APPROVATO CON RISERVE

Le due correzioni (R-1055S-1 e R-1055S-2) funzionano e le suite sono verdi. Resta solo una riserva cosmetica sulle virgolette.

Ho esaminato tutto lo staged del worktree wtv1 (branch `claude/voce-v1-progetto`, HEAD d58f5daf). È identico a /tmp/claude-0/-home-user-Gas/bbb95bff-21f7-5fb1-9612-e74ec6e464ca/scratchpad/d1056.diff (sha256 579847b4…, server.py + test voce + stato, +109/−14). Prima ho letto CLAUDE.md §5, lo stato del progetto e la memoria del revisore. Nel diff non c'è slicing della storia né simulazione dei tool.

**Elementi esaminati**
- **`modules/voice/server.py:452`** — `frasi_voce` salva `originale` prima di normalizzare gli spazi e passa quello a `_con_vado`.
  - Rischio esaminato: con un primo paragrafo lungo più di 800 caratteri seguito dal dettaglio, il «Vado?» non veniva detto. Ora la sonda «lungo+schermo» finisce con «C'è altro, chiedimi se vuoi il resto. Vado?».
  - Il mutante che rimette il testo normalizzato è preso da `test_v1_vado_tagliato_si_dice_lo_stesso`.
  - Esito: ok, R-1055S-1 chiusa.
- **`modules/voice/server.py:609`** — ramo a paragrafi di `parte_parlata`: se il primo paragrafo chiude con «Vado?», toglie quel «Vado?», taglia il resto, garantisce «Il resto è a schermo.» e rimette « Vado?» in fondo. La sonda «Cerco fornitori a Milano. Vado?\n\nDettaglio a schermo.» dà «Cerco fornitori a Milano. Il resto è a schermo. Vado?». La guardia morta è stata tolta. Mutanti presi tutti dallo stesso test:
  - ramo nuovo spento (`if False`);
  - «Vado?» non riaggiunto;
  - avviso dello schermo non garantito.
  
  Esito: ok, R-1055S-2 chiusa.
- **`modules/voice/server.py:612`** — `from gas import _DOMANDA_VIA` sta fuori dal try di `_con_vado`.
  - Rischio esaminato: un ImportError non catturato.
  - Il ramo si raggiunge solo se `_con_vado(testo, "")` ha dato True, e questo richiede che lo stesso import (`modules/voice/server.py:393`) sia già riuscito. A quel punto il modulo `gas` è in `sys.modules` e il secondo import non può fallire.
  - Esito: ok.
- **Invariante «frasi_parlate unite == parte_parlata»** — vero su 10 sonde:
  - breve con schermo;
  - solo «Vado?»;
  - «Vado?» tra virgolette, caporali e dritte;
  - lungo su un paragrafo e lungo con schermo;
  - 4 frasi con schermo;
  - senza «Vado?»;
  - «Vado?» in mezzo;
  - breve senza schermo.
  
  Esito: ok.
- **Casi limite**:
  - Paragrafo fatto solo di «Vado?»: «Il resto è a schermo. Vado?», ok.
  - «Vado? O prima la lista?»: kernel False e nessun «Vado?» aggiunto, coerente.
  - «Vado?» tra virgolette: vedi R-1056S-1.

**Riserva**
- **R-1056S-1 COSMETICA**: se «Vado?» è tra virgolette, `_DOMANDA_VIA.sub` toglie solo la virgoletta di chiusura e quella d'apertura resta sola. Esempio: «Faccio X. « Il resto è a schermo. Vado?» (lo stesso con le virgolette dritte). La sintesi vocale probabilmente la ignora, ma il testo a schermo e le frasi risultano sporchi. Rimedio: togliere anche una virgoletta d'apertura rimasta in coda a `base` (per esempio `base.rstrip(" «\"'“(")`).

**Test (eseguiti in sequenza)**
- Kernel: 1453 PASS, 0 FAIL.
- `pytest tests/test_unit_voice_server.py tests/test_unit_telegram_voce.py`: 605 passed.
- Mutanti: 4 provati, 4 presi.

**Non verificato**
- Pronuncia reale con ElevenLabs di una virgoletta orfana e di «Vado?» detto come frase a sé: non riproducibile qui.
- Senza schermo, con testo breve su più paragrafi, `frasi_voce` dice anche il dettaglio dopo «Vado?» («Vado? Dettaglio.»): il «Vado?» si sente ma non è l'ultima cosa detta. È il comportamento preesistente di R-1048S-2, non introdotto da questo diff.

Memoria del revisore aggiornata e committata nel worktree (riga #1056-S più una lezione, commit 5e49a325): /tmp/claude-0/-home-user-Gas/bbb95bff-21f7-5fb1-9612-e74ec6e464ca/scratchpad/wtv1/.claude/agents/memoria_revisore.md

Commit 524030df (`modules/voice/server.py`, test): review #1057-S, verdetto integrale:

## VERDETTO: APPROVATO CON RISERVE

Diff esaminato: tutto lo staged del worktree wtv1 (branch `claude/voce-v1-progetto`, HEAD 2c3a11da). Coincide con /tmp/claude-0/-home-user-Gas/bbb95bff-21f7-5fb1-9612-e74ec6e464ca/scratchpad/d1058.diff, che contiene d1057 (sha256 ea75e922…; modules/voice/server.py, tests/test_unit_voice_server.py, stato). Prima della review ho letto CLAUDE.md §5, lo stato e la memoria del revisore. Nel diff non c'è slicing della storia né simulazione dei tool.

**Elementi esaminati**
- **`modules/voice/server.py:459`, `modules/voice/server.py:494`** (`_piano_col_vado`, `frasi_voce`)
  - Senza schermo, se il primo paragrafo chiude con «Vado?», Gas dice solo quel paragrafo, aggiunge `_PARLATO_VOCE_RESTO` se resta fuori qualcosa (una volta sola) e chiude sempre con «Vado?».
  - Rischio esaminato: un sì detto a una domanda arrivata dopo il «Vado?».
  - Mutanti presi:
    - `frasi_voce` senza piano: falliscono `test_v1_vado_tagliato_si_dice_lo_stesso` e `test_v1_senza_schermo_il_vado_e_sempre_l_ultima_frase` (`tests/test_unit_voice_server.py:5020`).
    - avviso RESTO mancante: preso.
  - Esito: ok.
- **`modules/voice/server.py:475` e `modules/voice/server.py:1597`** (`testo_tts_col_vado` sulla risposta audio intera)
  - Il prefisso dei compiti finiti viene sempre prima.
  - Mutanti presi: chiamata senza `testo_tts_col_vado`; RESTO tolto da `testo_tts_col_vado`.
  - Esito: ok.
- **`modules/voice/server.py:395`** (`_senza_vado`)
  - Toglie «Vado?», poi virgola, due punti e virgoletta d'apertura rimasti in coda, e aggiunge il punto se manca. Sonde:
    - «Cerco a Milano, Vado?» → «Cerco a Milano. …»
    - «Faccio X. «Vado?»» → «Faccio X. …»
    - «Vado?» da solo → «Il resto è a schermo. Vado?»
    - «Davvero?! Vado?» → nessun punto in più
  - L'invariante «frasi_parlate unite == parte_parlata» regge su 6 sonde.
  - L'import di gas fuori dal try è raggiungibile solo dopo che `_con_vado` o `_piano_col_vado` hanno già importato gas (che sta dentro un try), quindi è sicuro.
  - Mutanti presi da `test_v1_parlato_senza_virgola_ne_virgoletta_orfana`: senza rstrip, senza punto finale. R-1056S-1 chiusa.
  - Esito: ok.
- **`modules/voice/server.py:1378` e `modules/voice/server.py:1659`** (`RISPOSTA_VIA_SEGUITO_FIRMA` con `_seguito_in_finestra`)
  - Il mutante che spegne l'annuncio è preso da `test_v1_si_nel_seguito_con_seguito_in_finestra_annuncia_la_firma`.
  - Il mutante che in caso di eccezione restituisce False sopravvive.
  - Sicurezza del filo: il server è un `HTTPServer` a un solo filo (`modules/voice/server.py:2325`), quindi le richieste sono in serie. `_get_window` (gas.py:2799) legge solo e non assegna niente. Chiamarlo dal gestore è sicuro.
  - Esito: riserve R-1057S-1 e R-1057S-2.
- **Tutti i percorsi in cui la voce dice testo del modello**, controllati uno per uno:
  - pezzi con schermo: `frasi_parlate`, «Vado?» per ultimo dalla #1056;
  - pezzi senza schermo: `modules/voice/server.py:1858`, `frasi_voce`;
  - MP3 con schermo: `parte_parlata`;
  - MP3 intero: `testo_tts_col_vado`;
  - prefisso dei finiti: sempre in testa (`prima + …`);
  - ramo solo testo: non viene detto (il client browser parla solo le frasi d'attesa, prima della risposta).
  
  L'anticipo della prima frase (`AnticipoVoce`, avvio a `modules/voice/server.py:1512`, solo senza schermo e senza finiti) suona sempre PRIMA della risposta finale. Se coincide con la prima frase della risposta non viene ripetuto. In ogni caso la risposta finale chiude con «Vado?», quindi l'ultima cosa detta resta il «Vado?». Nessun buco.
  - Esito: ok.

**Riserve (tutte BASSE)**
- **R-1057S-1 BASSA**: l'annuncio della firma è una previsione e può non coincidere con quello che il kernel fa davvero.
  - `_seguito_in_finestra` usa `_get_window()` con n=10 e guarda la storia PRIMA che entri il nuovo messaggio.
  - Il kernel a voce usa `GAS_VOCE_FINESTRA` (default 6) e guarda la finestra DOPO aver aggiunto il messaggio. Inoltre manda alla firma anche per altre ragioni (letture esterne, messaggi di non operatori).
  - Ai bordi della finestra Gas può annunciare la conferma su Telegram e poi partire senza, o viceversa. Non si arriva mai a un avvio senza il «vai» detto dall'operatore.
  - Rimedio: usare la stessa n della voce (`GAS_VOCE_FINESTRA`/`VOCE_FINESTRA_N`) e lo stesso predicato della firma (`_finestra_e_contaminata`), oppure dichiarare nell'annuncio che la conferma «potrebbe» servire.
- **R-1057S-2 BASSA**: nessun test copre il ramo di eccezione di `_seguito_in_finestra` (fail-safe True, cioè annunciare la firma). Lo conferma il mutante sopravvissuto.

**Test (eseguiti in sequenza, dopo aver aspettato che finisse un probe del kernel di un'altra sessione)**
- Kernel: 1453 PASS, 0 FAIL.
- `pytest tests/test_unit_voice_server.py tests/test_unit_telegram_voce.py`: 608 passed.
- Mutanti: 9 provati, 8 presi.

**Non verificato**
- Sintesi vera con ElevenLabs e tempi reali dell'anticipo sul Mac: non riproducibili qui.
- Comportamento della firma su Telegram vera dopo l'annuncio: nei test il token manca e la firma viene negata.

Memoria aggiornata e committata nel worktree: riga #1057-S più una lezione, commit 9cd7fc62. File: /tmp/claude-0/-home-user-Gas/bbb95bff-21f7-5fb1-9612-e74ec6e464ca/scratchpad/wtv1/.claude/agents/memoria_revisore.md

Commit 2129aaf2 (`modules/voice/server.py`, test): review #1058-S, verdetto integrale:

## VERDETTO: APPROVATO CON RISERVE

Diff esaminato: tutto lo staged del worktree wtv1 (branch `claude/voce-v1-progetto`, HEAD 25924cc8). È identico a /tmp/claude-0/-home-user-Gas/bbb95bff-21f7-5fb1-9612-e74ec6e464ca/scratchpad/d1058b.diff (sha256 a2a19362…, server.py + test voce + stato, +40/−4). Prima della review ho letto CLAUDE.md §5, lo stato e la memoria del revisore. Nel diff non c'è slicing della storia né simulazione dei tool.

**Elementi esaminati**
- `modules/voice/server.py:207` e `modules/voice/server.py:213` — `_CHIEDE_AVANZAMENTO` non accetta più parole libere: ammette solo «col/coi/con il/i/la/le» + compito/lavoro/progetto/ricerca, con «in sottofondo» facoltativo. Inoltre «arrivat[oaie]».
  - Rischio esaminato: domande di lavoro normali («con il cliente Rossi», «del sito di Marco») che ricevono la risposta fissa del sottofondo. Il problema è chiuso.
  - Il mutante che ripristina la vecchia regex a parole libere fa fallire i 5 casi negativi nuovi di `test_v1_chiede_avanzamento` (`tests/test_unit_voice_server.py:4912`).
  - Sonde riconosciute (True): «a che punto sei con il lavoro/la ricerca?», «come sta andando il compito?», «come va col lavoro?», «come procede il lavoro?», «a che punto siamo?», «Gas, a che punto sei?», «Hey Jarvis, a che punto sei?», «a che punto sei arrivata?», «come va il compito in sottofondo?».
  - Esito: ok, con le riserve R-1058S-1 e R-1058S-2.
- `modules/voice/server.py:398` e `modules/voice/server.py:611` — `_vado_nella_frase` blocca l'anticipo della prima frase quando quella frase chiude con «Vado?».
  - Rischio esaminato: il piano detto due volte, una dall'anticipo e una riscritto da `_senza_vado`.
  - Il mutante che toglie la guardia fa fallire `test_anticipo_mai_sulla_frase_col_vado` (`tests/test_unit_voice_server.py:2627`).
  - In caso di eccezione la funzione restituisce False e l'anticipo resta possibile (§9). Il caso peggiore è un doppione cosmetico, non un rischio.
  - Esito: ok.

**Riserve (tutte BASSE)**
- **R-1058S-1 BASSA**: `ricerc[ae]` non prende il plurale «ricerche»: «a che punto sei con le ricerche?» dà False. Rimedio: `ricerc(?:a|he)`.
- **R-1058S-2 BASSA**: alcune domande naturali sui compiti ora vanno al cervello invece che allo stato vero dal codice:
  - «a che punto è il compito/lavoro?»
  - «come va la ricerca?»
  - «come procede?»
  - «a che punto sei col compito dei fornitori?» (questa prima era presa: piccola regressione)
  - «a che punto sei con quella ricerca?»
  
  La direzione è sicura: a sproposito non viene mai detto nessuno stato. Però il cervello non ha lo stato dei compiti nel prompt e rischia di rispondere a vuoto. Rimedi da valutare:
  - ammettere «a che punto (è|sono)» + articolo + compito/lavoro/ricerca;
  - ammettere «come va la ricerca»;
  - ammettere un complemento breve dopo il nome del compito («dei/sui <una parola>»).

**Test (eseguiti uno dopo l'altro, dopo aver controllato che non girassero altre run)**
- Kernel: 1453 PASS, 0 FAIL.
- `pytest tests/test_unit_voice_server.py tests/test_unit_telegram_voce.py`: 616 passed.
- Mutanti: i 2 richiesti sono stati presi entrambi.

**Non verificato**
- Come trascrive davvero Whisper/Groq queste domande dette a voce (punteggiatura, «a che punto 6»): non riproducibile qui.
- Cosa risponde il cervello forte alle domande che ora gli arrivano senza stato dei compiti: servirebbe una chiamata reale.

Memoria aggiornata e committata nel worktree (riga #1058-S più una lezione, commit 8a333bb6): /tmp/claude-0/-home-user-Gas/bbb95bff-21f7-5fb1-9612-e74ec6e464ca/scratchpad/wtv1/.claude/agents/memoria_revisore.md

Merge d8dc9718 (main con #554, codice CRM): review di merge #1070-S (una per #542, #555, #556), verdetto integrale:

## VERDETTO: APPROVATO

Review #1070-S: merge staged di origin/main c22b2f40 (#554, invio del CRM) in tre rami voce. Base comune 2fa5eee3. Gli head sono: wttra (#556) 5b74d462, wtasc (#555) 62d12095, wtv1 (#542) 117305f1. In tutti e tre i worktree `git ls-files -u` è vuoto e non ci sono marcatori di conflitto.

**Cosa arriva da main e con cosa si tocca (1)**
- Dalla base, main cambia solo questi file: .gitignore, modules/crm/*, tests/test_unit_crm.py, reports/crm/*, report e memoria. Non tocca gas.py, modules/voice, clients, brains né i test della voce. I rami non toccano modules/crm. Quindi i file modificati dalle due parti non si sovrappongono.
- In tutti e tre i worktree il codice CRM nell'indice (`__main__`, invio, messaggi, motore, store), il suo test e reports/crm/* sono blob identici a MERGE_HEAD.
- `.gitignore` aggiunge solo `.gas_crm_invio*`. Le voci `.gas_voce/`, `.gas_voce_buongiorno*` e `.gas_voce_uso.json*` restano intatte. Le trascrizioni di #556 vanno in `~/.gas_trascrizioni/`, fuori dal repo.
- `messaggi.componi` cambia firma (si aggiunge `modello_di`), ma l'unico chiamante è modules/crm/motore.py, che arriva anch'esso da main. In gas.py c'è solo un `_componi` locale, non collegato. gas.py importa dal CRM solo `percorso_db`, `CRMStore`, `ErroreCRM`, `identita_clienti` e `agente`, e nessuno di questi viene tolto.

**Citazioni per worktree**

wtv1 (#542):
- gas.py:1603 — `e_si_al_via`, che riconosce il «sì» al «Vado?». Rischio esaminato: un helper condiviso modificato da main. Main non tocca gas.py, kernel 1453/0 — ok.
- gas.py:2787 — `annulla_via`, che azzera lo stato del via. Rischio esaminato: un'interazione con i tool CRM del kernel. Nessuna (righe 2201-2208 invariate rispetto a HEAD) — ok.
- modules/voice/server.py:217 — `chiede_avanzamento`. Rischio esaminato: il server cambiato dal merge. Il file è uguale a HEAD — ok.
- modules/voice/server.py:487 — `testo_tts_col_vado`. Rischio esaminato: lo stesso. voice_server + crm 701 passati — ok.

wttra (#556):
- modules/voice/server.py:127 — `percorso_trascrizioni`, in `~/.gas_trascrizioni`. Rischio esaminato: il .gitignore di main che riguarda `.gas_voce` o le trascrizioni. Il percorso è fuori dal repo e le voci `.gas_voce` sono intatte — ok.
- modules/voice/server.py:139 — `scrivi_trascrizione`, chiamata alle righe 1900, 1913 e 1935. Rischio esaminato: il server cambiato dal merge. Il file è uguale a HEAD, 689 passati — ok.

wtasc (#555):
- clients/voice/ascolto.py:259 — `MUTO_ATTESA_MAX_S`. Rischio esaminato: un'interazione col CRM. Nessuna, il client non importa nulla dal CRM — ok.
- clients/voice/ascolto.py:801 — `_motivo_perso`. Rischio esaminato: il file cambiato dal merge. Il file è uguale a HEAD, voce_ascolto + crm 775 passati — ok.

**Report risolti (2)**
- Stato: l'indice è uguale a main più la riga del proprio ramo. In wtv1 c'è in più la riga «Priorità V1-V5», che sta in HEAD e non in base né in main. Non si perde nessuna riga di HEAD né di main. Le 4 righe di base che mancano le ha tolte main stesso.
- Memoria e bacheca: nessuna riga persa né da HEAD né da main.
- Log di sessione (handoff, ultimo_report, diff_sessione): uguali a HEAD, come deciso.

**Test**, sull'export dell'indice (checkout-index), uno dopo l'altro:
- wtv1: test_unit_kernel 1453 PASS, 0 FAIL; voice_server + crm 701 passati.
- wttra: voice_server + crm 689 passati.
- wtasc: voce_ascolto + crm 775 passati.

**Cosa non ho verificato**: il comportamento sul Mac (LaunchAgent della voce e invio reale del CRM con WhatsApp) e la CI a merge concluso. Il primo non è riproducibile qui; la seconda arriva solo dopo il commit. Non ho rifatto la review del contenuto di #554, che ha avuto già la sua review su main: ho controllato solo che arrivi identico.

**Memoria**: riga `#1070-S` aggiunta in coda a /tmp/claude-0/-home-user-Gas/bbb95bff-21f7-5fb1-9612-e74ec6e464ca/scratchpad/wtasc/.claude/agents/memoria_revisore.md. Non è in staging (lo stato è MM) e non ho committato nulla. Nessuna lezione nuova.

Gli export usati per i test sono in /tmp/claude-0/-home-user-Gas/bbb95bff-21f7-5fb1-9612-e74ec6e464ca/scratchpad/exp1070_wtv1, /tmp/claude-0/-home-user-Gas/bbb95bff-21f7-5fb1-9612-e74ec6e464ca/scratchpad/exp1070_wttra e /tmp/claude-0/-home-user-Gas/bbb95bff-21f7-5fb1-9612-e74ec6e464ca/scratchpad/exp1070_wtasc.

## §5 DELTA TEST DEL MOTORE

- `tests/test_unit_kernel.py` (come script, in sequenza): 1453 PASS, 0 FAIL dopo bfd6f0e6, 8f3a12e0, b713d354 e dopo il merge 41d9e7f3 (prima 1450): nuovi T105V1f, T105V1g, T105V1h; T105V1e con i negativi «ok grazie», «bene».
- `tests/test_unit_voice_server.py` + `tests/test_unit_telegram_voce.py`: 616 passed dopo 2129aaf2; 608 passed dopo 524030df; 605 passed dopo 4b4f779b; 602 passed dopo 8f3a12e0 (test nuovi del server: seguito che chiede uno strumento, seguito non salvato, «a che punto sei?» nel seguito).
- Prima di bfd6f0e6: `test_unit_sottofondo` + `test_unit_telegram_voce` + `test_unit_voice_stt` 803 passed (esecutore).
- Mutanti (revisore): #1049-S 4 presi su 5, #1050-S 6 su 7, #1051-S i 3 richiesti tutti presi (i sopravvissuti di prima ora coperti), #1052-S 3 su 3.
- Dopo il merge 41d9e7f3 (revisore #1054-S): voice_server + telegram_voce + claude_cli + voce_ascolto 1147 passed.
- Verifica esterna su 8de18abb: kernel 1453 PASS e voce + telegram + sottofondo 974 passed, riprodotti.

## §6 STATO CI

Su 1d047e8d e 8de18abb: verifica-bot failure (MEDIA), corrette in bfd6f0e6 e 8f3a12e0. Su 291b390f e 6bd38d67: unit-suite, handoff-check e verifica-bot success (bot APPROVATO CON RISERVE, solo BASSE/COSMETICHE; verifica esterna su 291b390f APPROVATO CON RISERVE, https://github.com/Gasss23/Gas/pull/542#issuecomment-7901113955). Poi la PR è tornata in conflitto con main (#545, #546): merge 41d9e7f3 e BASSE V-1/V-3 chiuse in b713d354. Su 0d2454f8 il bot ha dato failure solo per il conflitto con main dopo la #549 (V-1 MEDIA, processo): risolto col merge e59233d4 (solo reports e memoria del revisore, nessun codice). Su 1d63206f tutto verde (bot APPROVATO CON RISERVE: V-1 BASSA rami di avanzamento() senza test, V-2 COSMETICA R-1047S-4 qui sotto già chiusa), poi di nuovo in conflitto dopo la #550: merge solo reports. Su e3132d2b: bot success (BASSE: via letto dalla sola storia del processo voce; «il 0/8/80 per cento»); verifica esterna su 0d2454f8 (https://github.com/Gasss23/Gas/pull/542#issuecomment-7963890716): V-1 e V-2 MEDIA, corrette in 4b4f779b. Sul nuovo head la CI riparte col push di fine-task. Su 2c3a11da: verifica-bot failure (V-1 MEDIA, «Vado?» non ultimo senza schermo) → 524030df. Su 25924cc8: unit-suite, handoff-check, verifica-bot success (bot APPROVATO CON RISERVE, solo BASSA/COSMETICA); verifica esterna (https://github.com/Gasss23/Gas/pull/542#issuecomment-7968094825) APPROVATO CON RISERVE con V-1 MEDIA → 2129aaf2. Su e2cd717b: unit-suite, handoff-check, verifica-bot success; verifica esterna APPROVATO CON RISERVE senza bloccanti (https://github.com/Gasss23/Gas/pull/542#issuecomment-7969433399). Poi di nuovo in conflitto con main (#551-#553): merge solo reports. Poi main è avanzato con la #554 (codice CRM): merge d8dc9718 con review di merge #1070-S APPROVATO.

## §7 RISERVE APERTE

- R-1047S-2 BASSA: il «Vado?» non scade e resta su disco; le risposte fisse fuori dalla storia non lo chiudono.
- R-1047S-3 BASSA: i vocali Telegram ricevono l'istruzione del «Vado?» senza controllo del sì nel codice.
- R-1047S-4: CHIUSA su 8de18abb (8f3a12e0).
- R-1048S-1 BASSA: righe vuote iniziali → «Vado?» detto ma non riconosciuto (sì negato).
- R-1048S-2 BASSA: senza schermo si dice tutto; un «Vado?» dopo la riga vuota non apre il via (direzione sicura).
- Non verificato: microfono e Groq veri sul Mac.
- Bot #542 su c0df3e28: V-1 BASSA (via consumato prima dei controlli su forte, orario e tetto), V-2 BASSA (complementi liberi in «come va il lavoro»); verifica esterna V-2 BASSA (`_via_voce` senza `_turno_dal_operatore`).
- `_via_annullato` vive solo in memoria: un riavvio tra il seguito e il sì lo dimentica (BASSA, dichiarata nel docstring).
- R-1052S-1 BASSA: nel seguito «a che punto sei?» va al turno effimero, che non ha lo stato dei compiti (può rispondere a vuoto).
- R-1052S-2 BASSA: «sì grazie» non vale più come sì (direzione sicura, allunga il giro).
- R-1053S-1 BASSA: «ok, perfetto» resta un sì («ok» da solo lo è per scelta).
- R-1053S-2 BASSA: «Vado?!», «Vado? 🙂», «**Vado?**» non aprono il via (direzione sicura, può far ripetere il piano).
- Da costruire (decisione di M1 per delega, 22-12): il sì nel seguito dopo un «Vado?» detto a voce avvia il compito.
- Bot su e3132d2b V-1 BASSA: chiede_il_via legge la storia del solo processo voce (un turno Telegram dopo il «Vado?» non lo chiude).
- Bot su 2c3a11da: V-1 MEDIA chiusa in 524030df. Verifica esterna su 2c3a11da (https://github.com/Gasss23/Gas/pull/542#issuecomment-7966573449): V-1/V-2 MEDIA chiuse in 524030df; V-3 BASSA («a che punto sei e poi manda la mail» perde il secondo comando).
- R-1057S-1 BASSA: l'annuncio della firma nel seguito è una previsione (finestra n=10 contro 6 della voce, altre ragioni di firma).
- R-1057S-2 BASSA: ramo di eccezione di `_seguito_in_finestra` senza test.
- Verifica esterna su 25924cc8 V-3 BASSA: un rifiuto di una parola nel seguito («Fermati.») è scartato come frammento e non chiude il via (fetta del sì nel seguito).
- R-1058S-1 BASSA: «ricerche» (plurale) non riconosciuto in «a che punto sei?».
- R-1058S-2 BASSA: alcune domande sui compiti («a che punto è il compito?», «come va la ricerca?») vanno al cervello, che non ha lo stato dei compiti.

# HANDOFF — Dossier di fine sessione

**Sessione:** 2026-12-18 — Prova M1, catena intera nella #494: `in_sottofondo` da Telegram e terminale (#490), robustezza e comando `prova-m1` (#491), rubrica pulita e conteggio della prova (#494), mittente di `in_sottofondo`; riallineata a main 90134ecf

Sotto-chat di M1, priorità dell'operatore del 17-12 «autonomia di lavoro»: far riuscire da sola la prova M1 della roadmap («trova 10 potenziali clienti di tipo X e salvali in rubrica con la fonte», zero domande). Decisione di M1 del 18-12: la catena #490 → #491 → #494 si mergia con la sola PR #494 (ramo `claude/rubrica-campi-puliti`), che contiene la #490 (testa 2316ef00) e la #491 (726ad52d): al merge risultano mergiate anche loro. Questo dossier copre tutto il diff della catena rispetto a main 90134ecf. Fetta di sicurezza (comandi senza firma): M1 fa il secondo passaggio.

## §0 DECISIONI UMANE RICHIESTE

1. Merge della PR #494 (https://github.com/Gasss23/Gas/pull/494) dopo CI, bot, verifica esterna e secondo passaggio di sicurezza di M1. Chiude anche #490 e #491.
2. Decisione 12 (`in_sottofondo` a testo senza firma a finestra pulita): decisa da M1 su delega, 17-12; l'operatore può cambiarla. Il limite del mittente (R-1006R7M-2) è chiuso qui: senza firma solo da un messaggio nuovo e non inoltrato dell'operatore.
3. Lettura del web per la prova M1 (domanda passata a M1 il 17-12): ancora aperta.
4. Dopo il merge, sul Mac: `git pull` in `~/Gas`, riavvio di voce, ascolto e bot Telegram (riga «Pull e riavvii» dello stato), poi la prova `python3 gas.py prova-m1 reports/prova_m1/fonti_esempio.csv palestre`.

## §1 SCOPE & ESITO FETTE

- **#490, `in_sottofondo` da Telegram e terminale**: `FATTA` (review #994-R7, #995-R7; riallineamenti #1004, #1006, #1009).
- **#491, robustezza della prova M1 e comando `prova-m1`**: `FATTA` (review #998-R7, #999-R7, #1000-R7; riallineamenti #1005, #1007).
- **#494, rubrica pulita e conteggio della prova**: `FATTA` (review #1001-R7, #1002-R7).
- **#494, V-1/V-2/V-3 della verifica esterna su 1eabb704**: `FATTA` nel merge 8bbf9ebf (review #1008-R7-merge): `carattere_vietato_lezione` (fonte unica con le lezioni), clienti contati come righe del file, `imposta_stato_contatto` senza controllo della chiave.
- **R-1006R7M-2 (mittente di `in_sottofondo`), mezzanotte della prova (verifica esterna #491 V-1), R-1000R7-1 (SIGTERM/SIGHUP)**: `FATTA`, commit 16854cc2 (review #1010-R7, #1011-R7, #1012-R7 BOCCIATO per test della notte e della voce da aggiornare e un test di sicurezza della voce reso vacuo; #1013-R7 APPROVATO CON RISERVE).
- **Testa della #490 dentro la #494**: `FATTA`, merge 1bbd72b6 (review #1014-R7-merge).
- **Riallineamento a main 37ed8587 e 90134ecf** (#497, #493, #500, #498, #499, #501, #502): `FATTA`, merge b94f7eac (#1015-R7-merge) e 42c790b1 (#1016-R7-merge); codice unito da git, conflitti solo nei report.
- **Strumento web per la prova M1**: `DEFERITA — decisione dell'operatore`.
- **Prova dal vero sul Mac**: `DEFERITA — dopo il merge, comando in §0`.

## §2 GIT DIFF --STAT (sessione)

```
 .claude/agents/memoria_revisore.md |   46 +++++++++++++
 gas.py                             |  407 ++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++-----
 modules/gate/gate.py               |    5 +-
 modules/sottofondo/__init__.py     |  148 +++++++++++++++++++++++++++++++++++-------
 modules/telegram/bot.py            |   21 ++++--
 modules/voice/server.py            |    3 +-
 reports/bacheca.md                 |    3 +
 reports/diff_sessione.md           |   26 +++++---
 reports/handoff.md                 | n/d
 reports/prova_m1/fonti_esempio.csv |   13 ++++
 reports/roadmap.md                 |    4 +-
 reports/stato_progetto.md          |   35 +++++-----
 reports/ultimo_report.md           |   33 +++++-----
 tests/test_unit_kernel.py          |  276 ++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++------
 tests/test_unit_notte.py           |    5 +-
 tests/test_unit_sottofondo.py      |  782 ++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++--
 tests/test_unit_telegram_voce.py   |   43 ++++++++++++-
 tests/test_unit_voice_server.py    |   22 ++++---
 tests/test_unit_voice_stt.py       |   12 ++--
 tests/test_unit_voice_tts.py       |    4 +-
```

NB: regola «n/d»: il conteggio di `reports/handoff.md` non è misurabile mentre lo si scrive, e la riga di totale è tolta. Base: `git merge-base origin/main HEAD` = 90134ecf; il diff comprende tutta la catena (#490, #491, #494).

## §3 GIT LOG --ONELINE (sessione)

```
0b2315b3 docs(fine-task): prova M1, catena intera nella #494 riallineata a main 90134ecf — handoff con le review #994…#1016, stato e bacheca
0d077769 chore(revisore): memoria review #1016 — APPROVATO CON RISERVE
42c790b1 Merge origin/main (90134ecf, #502 firme a voce) in claude/rubrica-campi-puliti (#494)
4b64aeab chore(revisore): memoria review #1015 — APPROVATO CON RISERVE
b94f7eac Merge origin/main (37ed8587: #497, #493, #500, #498, #499, #501) in claude/rubrica-campi-puliti (#494)
eb973a82 chore(revisore): memoria review #1014 — APPROVATO CON RISERVE
1bbd72b6 Merge claude/sottofondo-da-telegram (#490, 2316ef00: main 1ec9cf8e con la #496) in claude/rubrica-campi-puliti (#494)
0d0fd074 chore(revisore): memoria review #1013 — APPROVATO CON RISERVE
16854cc2 feat(sottofondo): in_sottofondo senza firma solo da un messaggio dell'operatore (R-1006R7M-2), costo della prova a mezzanotte, SIGTERM/SIGHUP come Ctrl-C
2316ef00 docs(fine-task): #490 riallineata a main 1ec9cf8e (#496) — handoff con #1009-R7-merge, riserve della #496 e dell'head 70157977 nello stato
4630f835 chore(revisore): memoria review #1009 — APPROVATO CON RISERVE
dbafa1f3 Merge origin/main (1ec9cf8e, #496 server voce) in claude/sottofondo-da-telegram (#490)
d620b1ea chore(revisore): memoria review #1008 — APPROVATO CON RISERVE
8bbf9ebf Merge claude/prova-m1-robustezza (#491 riallineata a main 83df60eb) in claude/rubrica-campi-puliti (#494) + V-1/V-2/V-3 della verifica esterna #494
726ad52d docs(fine-task): #491 riallineata sulla #490 riallineata a main 83df60eb — handoff con #1005/#1007-R7-merge, verdetti sull'head a443e1ca nello stato, prova sul Mac dopo la #494
aed7325d chore(revisore): memoria review #1007 — APPROVATO CON RISERVE
2afa4288 Merge claude/sottofondo-da-telegram (#490 riallineata a main 83df60eb) in claude/prova-m1-robustezza (#491)
70157977 docs(fine-task): #490 riallineata a main 83df60eb dopo il merge della #488 — handoff con #1006-R7-merge, decisione 12 decisa da M1, verdetti sull'head nello stato
47ef1b65 Merge origin/main (83df60eb, #488 mergiata) in claude/sottofondo-da-telegram (#490)
e47e9439 chore(revisore): memoria review #1006 — APPROVATO CON RISERVE
4af3831d Merge origin/claude/prova-m1-autonomia (#488 riallineata a main 3cd44faf: #492, #495) in claude/sottofondo-da-telegram (#490)
90cac976 chore(revisore): memoria review #1005 — APPROVATO CON RISERVE
62709c8d Merge claude/sottofondo-da-telegram (#490 riallineata a main 57bb9871) in claude/prova-m1-robustezza (#491)
ef046378 docs(fine-task): #490 riallineata sulla #488 riallineata (main 57bb9871) — handoff con #1003/#1004-R7-merge, verdetti sull'head e decisione 12 nello stato
1592d11a chore(revisore): memoria review #1004 — APPROVATO CON RISERVE
7ec8ec4c merge: claude/prova-m1-autonomia (#488 riallineata a main 57bb9871) in claude/sottofondo-da-telegram
1eabb704 docs(fine-task): prova M1 — PR #494 impilata sulla #491, handoff con le review #991-R7…#1002-R7, #483 su main
8f7fb368 feat(memoria): rubrica pulita — salva_contatto rifiuta invisibili e campi oltre i tetti; prova-m1 conta solo i contatti presi dal file
66ad1994 chore(revisore): memoria review #1002 — APPROVATO CON RISERVE
d4b3e854 chore(revisore): memoria review #1001 — APPROVATO CON RISERVE
a443e1ca docs(fine-task): prova M1 — PR #491 impilata sulla #490, handoff con le review #991-R7…#1000-R7
a5f947cd feat(sottofondo): prova M1 robusta — nessuna domanda senza risposta, comando prova-m1 per il Mac
ed0fe32e chore(revisore): memoria review #1000 — APPROVATO CON RISERVE
b8e5b32d chore(revisore): memoria review #999 — APPROVATO CON RISERVE
750c58cc chore(revisore): memoria review #998 — APPROVATO CON RISERVE
4940abc0 docs(fine-task): prova M1 — PR #490 impilata sulla #488, handoff con le review #991-R7…#995-R7, riserve di bot e verifica esterna della #488
a2b41a73 feat(sottofondo): in_sottofondo anche da Telegram e terminale (prova M1), continuazioni contate per il compito
1ee1dee6 chore(revisore): memoria review #995 — APPROVATO CON RISERVE
a00e115f chore(revisore): memoria review #994 — APPROVATO CON RISERVE
```

NB: qui ci sono tutti i commit della catena dalla base (main 90134ecf); manca solo il commit di fine-task che contiene questo file, per costruzione.

## §4 VERDETTO DEL REVISORE (per commit motore)

Review di tutti i commit della catena che toccano il perimetro: #490 (a2b41a73 e i merge 7ec8ec4c, 4af3831d, dbafa1f3), #491 (a5f947cd e i merge 62709c8d, 2afa4288), #494 (8f7fb368 e i merge e la patch di questa sessione). Le review della #488 stanno nel suo handoff, ora in main.

### Review #994-R7 (primo giro sul diff del commit a2b41a73, prima delle correzioni)

## VERDETTO: APPROVATO CON RISERVE

Review #994-R7. Diff staged su `claude/sottofondo-da-telegram` sopra 71e2d7a7: 4 file, +221/−33. Lo sha256 del diff staged è 17126c1d, uguale prima e dopo la review; indice e working tree coincidono. Letti CLAUDE.md (sez. 5, 8, 9), `reports/stato_progetto.md` e la memoria. Applicata la lezione #695-M2 («la firma gira in un altro kernel: provare `execute_tool_call(..., firmata=True)` su un kernel nuovo»).

**Esiti sull'indice esportato**
- Suite del sottofondo: 250 passed.
- Suite del kernel: 1389 PASS più T79a. T79a fallisce solo nell'esportazione, perché lì `git ls-files` non trova file tracciati; ho rifatto il controllo a mano: 134 file compilano puliti. Il totale è quindi 1390, come dichiarato.
- Suite notte, telegram_voce, voice_server, voice_contesto, gate e manutenzione: 1520 passed.
- `test_unit_server` (server Netcup) non l'ho lanciata.

**Elementi esaminati**
- `gas.py:5208` — `_sottofondo_offerto`: offre lo strumento se il turno non è effimero, il kernel ha la storia e non siamo nel processo in sottofondo. Rischi esaminati: il giro notturno (i kernel hanno `carica_storia=False`, gas.py:8126 e modules/notte/notte.py:1367) e i turni effimeri. Esito: ok, coperti da T105b2 e T105b3. Riserva COSMETICA: il mutante G2, cioè la clausola `nel_sottofondo` tolta, sopravvive a tutte e due le suite. Nel sottofondo l'offerta la ricostruisce `gas.py:6403`, e `accoda` rifiuta comunque perché il posto è occupato; quindi è quasi equivalente, ma `tests/test_unit_sottofondo.py:2486` non lo prova.
- `gas.py:6008` — diniego senza firma se il flag del turno è falso. Rischio esaminato: il percorso firmato R-695-1-M2. Esito: ok. Con `firmata=True` il controllo si salta e T105d lo avvia su un kernel nuovo.
- `gas.py:6353` — il flag si calcola a inizio `run_turn` e non si azzera mai. Esito: riserva BASSA (domanda a, sotto).
- `gas.py:6396` — l'offerta del turno. Esito: ok. Il round-trip §7 vero a testo è in T105b (`tests/test_unit_kernel.py:13028`) e nella prova da Telegram (`tests/test_unit_sottofondo.py:2537`). Quest'ultima usa il kernel vero, fa 10 contatti con la fonte, nessuna firma e un solo avviso, e chiama la fabbrica vera `per_sottofondo`.
- `modules/sottofondo/__init__.py:277` — `_leggi_continuazioni`. Rischi esaminati: file assente, file alterato, eccezioni. Esito: ok. File assente vale 0; file alterato, negativo, booleano o non JSON vale il tetto; nessuna eccezione esce.
- `modules/sottofondo/__init__.py:1329` — il file `.turni` si scrive dopo l'incremento e prima del turno nuovo, con `_scrivi_privato` (0600, nome temporaneo e `os.replace`, che non segue i collegamenti). Esito: ok.
- `modules/sottofondo/__init__.py:942` — il file `.turni` si pulisce insieme a `.passi`, salvo quello del compito attivo. Esito: ok.
- Mutanti: 12, ne muoiono 11. Il mutante «lettura sempre 0» fa fallire 7 test, come dichiarato. Muoiono anche: salvataggio tolto, salvataggio prima dell'incremento, pulizia senza `.turni`, errore di lettura che dà 0, booleano accettato, negativi accettati, file assente che dà il tetto (23 test), `carica_storia` tolta, `effimero` tolto, `_turno_voce` al posto del flag. Resta vivo solo G2.
- `modules/sottofondo/__init__.py:61` — il prefisso del turno cambia. Rischio esaminato: qualcuno che legge il testo vecchio. Esito: ok, nessun altro lettore nel codice.
- Wall of Shame: nessuno slicing della history. L'unico `[-300:]` del diff taglia una stringa nel messaggio di un test. Nessuna simulazione di output: è finto solo il modello, gli strumenti girano davvero. Il tetto §8 non è toccato.

**Risposte alle domande**
- **(a) Flag rimasto vero dopo il turno: rischio latente, oggi non raggiungibile. R-994R7-2 BASSA.**
  - Sonda sull'indice: dopo un turno a testo, `execute_tool_call("in_sottofondo")` senza firma risponde «Compito avviato».
  - Oggi fuori da `run_turn` lo chiama solo `applica_firma` (`gas.py:4623`, sempre con `firmata=True`), e i turni non si sovrappongono: il server voce usa un `HTTPServer` a un thread solo, Telegram un solo ciclo.
  - Il raggio però si allarga: prima era vero solo nel kernel della voce dopo un turno parlato, ora nel kernel di Telegram e del terminale dopo quasi ogni turno.
  - Fix proposto: azzerare `_turno_sottofondo` nel `finally` di `run_turn`, con un test «dopo il turno, senza firma: negato».
- **(b) Sì, è un difetto. R-994R7-1 MEDIA: correggerlo prima del commit, oppure portarlo all'operatore come decisione.**
  - Il job non registra da quale canale è partito, quindi `modules/sottofondo/__init__.py:1417` (letto da `modules/voice/server.py:1243`, contesto) restituisce anche i compiti scritti su Telegram.
  - Sonda: un job nato da un turno a testo, una volta finito, finisce in `da_leggere`. La frase prodotta è «Ho finito il compito… : Mario Rossi, mario@esempio.it, …».
  - Quindi 80 caratteri del compito e 250 della risposta (per la prova M1: nomi ed email dei contatti) vanno a ElevenLabs e si dicono ad alta voce nella stanza.
  - Va contro CLAUDE.md §2: ciò che l'operatore SCRIVE lo legge solo Opus, e il limite con ElevenLabs è dichiarato solo per la voce. Ed è un doppione dell'avviso già arrivato su Telegram.
  - Fix: `_in_sottofondo` mette `"voce": bool(self._turno_voce)` nel job (nuovo argomento facoltativo di `accoda`). `da_leggere` salta i job con `voce` falso; i job vecchi senza il campo valgono come voce, perché nascevano tutti a voce. Più un test.

**Altre riserve**
- **R-994R7-3 BASSA (preesistente, è la R-696-1-M2 ristretta).** Nel giro notturno e nel processo in sottofondo, un `in_sottofondo` non offerto chiamato a finestra contaminata passa dal cancello (`gas.py:6740`) prima del diniego. Sonda: kernel con `carica_storia=False`, prima `read_file` poi `in_sottofondo` → parcheggiato «in_attesa». Una volta firmato, parte. Fix: negarlo prima del cancello, come la manutenzione (`gas.py:6710`), quando `_turno_sottofondo` è falso. La voce R-696-1-M2 dello storico va aggiornata: su Telegram ora è chiusa.
- **COSMETICHE:**
  - il mutante G2 vivo (detto sopra);
  - «(in N turni)» a `modules/sottofondo/__init__.py:1387` vale 1 + continuazioni: dopo una ripresa conta meno turni di quelli fatti davvero, e il commento di `tests/test_unit_sottofondo.py:2604` dice «i turni del compito»;
  - la docstring di `_in_sottofondo` (`gas.py:6004`) dice ancora «solo nei turni parlati»;
  - 4 righe di test oltre 100 caratteri;
  - nello stato, «Prossimi passi 3(a)» va aggiornato.

**Rischi esclusi**
- Prova dal vero sul Mac (Telegram vero, `claude -p` vero, ElevenLabs): non riproducibile qui, provata solo col forte finto.
- Sopravvivenza del processo figlio quando il terminale esce o riceve Ctrl-C: verificata solo leggendo il codice (`start_new_session=True` in `avvia`), non lanciata.
- Suite `test_unit_server` non lanciata.

**Memoria**: riga #994-R7 e 3 lezioni aggiunte; memoria del revisore salvata con lo script (commit a00e115f, solo quel file). Il diff staged del motore è intatto, sha256 ancora 17126c1d.

File utili:
- /home/user/Gas/gas.py
- /home/user/Gas/modules/sottofondo/__init__.py
- /home/user/Gas/modules/voice/server.py
- /home/user/Gas/.claude/agents/memoria_revisore.md
- Sonde: /tmp/claude-0/s/503663808920/scratchpad/sonda.py e /tmp/claude-0/s/503663808920/scratchpad/sonda2.py

### Review #995-R7 (commit a2b41a73)

## VERDETTO: APPROVATO CON RISERVE

Review #995-R7, secondo giro sul diff STAGED del ramo `claude/sottofondo-da-telegram`, sopra a00e115f. Il diff tocca 4 file (+323/−46). Lo sha256 del diff staged è 5b78dc18, uguale prima e dopo la review, e l'indice coincide col working tree su tutti e 4 i file. Prima della review ho letto CLAUDE.md (§5, §2, §8, §9), lo stato del progetto (sezioni R7 e Prossimi passi 3) e la memoria del revisore (#991-R7…#994-R7).

**Elementi del diff esaminati**
- `gas.py:6028`: `_in_sottofondo` passa `voce=bool(_turno_voce)` ad `accoda`. Rischio esaminato: un compito scritto che viene letto a voce. **ok** per i turni a testo. Il mutante K1 (`voce=True`) viene ucciso da T105b e dal round-trip Telegram. Vedi però R-995R7-1 per il percorso firmato.
- `modules/sottofondo/__init__.py:1040`: `accoda` scrive `"voce": bool(voce)` nel compito. Rischio esaminato: il campo che si perde quando il compito viene riscritto (ripresa, in_corso, ok/ko, annulla, letto_a_voce). **ok**: tutte le riscritture leggono il compito, lo modificano e lo riscrivono intero, quindi il campo resta. Il mutante S4 (campo non scritto) viene ucciso.
- `modules/sottofondo/__init__.py:1445`: `da_leggere` salta i compiti con `voce` diverso da True; quelli vecchi senza il campo valgono come voce. **ok**: i mutanti S1 (clausola tolta) e S2 (default False) vengono uccisi. Riserva di test R-995R7-2.
- `gas.py:6940`: `_turno_sottofondo = False` nel finally di `run_turn` (R-994R7-2). **ok**: il mutante K2 viene ucciso da T105b1. Ho controllato che `run_turn` non venga mai chiamato dentro un turno già aperto: l'unico turno effimero, `piano_sottofondo` (`gas.py:5963`), parte prima del turno del compito.
- `gas.py:6722`: `_sottofondo_fuori` nega in_sottofondo prima del cancello, come già fa la manutenzione (R-994R7-3). **ok**: K3 (DENY tolto) viene ucciso da T105b2bis. K4 (messaggio tolto) viene ucciso da T105b2 e T105b2bis. Il percorso firmato (R-695-1-M2, `gas.py:6009`) resta intatto: T105d passa.
- `gas.py:5208`: `_sottofondo_offerto`, con la clausola `nel_sottofondo` (G2). **ok**: `per_sottofondo` crea il kernel con la storia caricata, quindi l'unica cosa che esclude il sottofondo è quella clausola. Il mutante K5 ora viene ucciso da `tests/test_unit_sottofondo.py:2491`.
- `modules/sottofondo/__init__.py:856`: `_nota_continuazione` elenca gli strumenti già usati (V-2 della verifica esterna #488). Rischio esaminato: testo di terzi che entra nel prompt. **ok**: passano solo i nomi presi da `.passi`, controllati con `_NOME_STRUMENTO` e con gli strumenti registrati, mai argomenti; la lista viene da `passi`, aggiornata a ogni turno. Il mutante S5 viene ucciso.
- Citazione di contesto `modules/telegram/bot.py:1130`: il turno Telegram, vocali compresi, non passa mai `voce`, e `applica_firma` si chiama solo dal bot.

**Esiti sull'indice esportato**
- Sottofondo: 252 passed.
- Kernel: 1392 PASS, 0 FAIL, rc 0.
- voice_server + voice_contesto + notte + telegram_voce: 615 passed.
- cassetta + voce_ascolto + gate + manutenzione: 1550 passed.
- Nessuna riga aggiunta supera i 100 caratteri.
- Wall of Shame pulito: nessuno slicing della storia, `_get_window` e il ciclo da 10 iterazioni non sono toccati, nessun output di strumento simulato. I test del round-trip usano il kernel vero e il forte finto.

**Mutanti: 11, di cui 10 uccisi.** Resta VIVO S3, che sostituisce `is not True` con `is False` in `da_leggere`.

**Riserve**
- **R-995R7-1 BASSA (da dichiarare nello stato e nell'handoff).** Un compito chiesto a voce che passa dalla firma (finestra contaminata, T105g) nasce con `voce` False, perché la firma viene applicata solo nel kernel del bot Telegram. Sonda: `execute_tool_call(..., firmata=True)` su un kernel nuovo, e il compito risulta con voce False. Effetto: alla fine non viene più letto a voce, resta solo l'avviso Telegram. È il lato prudente, ma il cambiamento non è dichiarato. Va accettato come limite (nella firma non c'è l'origine della richiesta) e scritto.
- **R-995R7-2 COSMETICA (test).** `tests/test_unit_sottofondo.py:2660`: con un mutante permissivo i compiti ammessi diventano 3, ma `LETTI_MAX=2` (`modules/sottofondo/__init__.py:1419`). Per questo il caso «alterato» non è davvero provato: S3 resta vivo e l'esito dipende dall'ordine dei file. Correzione provata in copia: `monkeypatch.setattr(sf, "LETTI_MAX", 10)` nel test, e S3 viene ucciso.
- **R-995R7-3 COSMETICA (test).** In T105b2bis (`tests/test_unit_kernel.py:13073`) la lettura di `pagina.txt` è negata («esce dalla root di Gas»), perché `GAS_CWD` della suite non è `_tmp105n`. La finestra risulta contaminata solo per il nome dello strumento `read_file`. Il test uccide K3 lo stesso, ma il commento «testo letto da fuori» non è vero: va corretto il commento oppure va fatta riuscire la lettura.

**Rischio escluso.** Non ho verificato il comportamento vero sul Mac: compito lanciato da Telegram col forte vero, avviso reale, server voce acceso che salta i compiti scritti, costo reale fino a 31 chiamate per compito. In questo ambiente non si riproduce: niente `claude -p`, niente Telegram, niente ElevenLabs. Non ho rilanciato nemmeno la suite completa del repo: solo le 9 suite che usano i nomi toccati, trovate con grep su in_sottofondo, da_leggere, _turno_voce e PREFISSO_TURNO.

**Memoria.** La riga contatore #995-R7 e due lezioni nuove sono in `/home/user/Gas/.claude/agents/memoria_revisore.md`, già committate da `scripts/commit_memoria_revisore.sh` (commit 1ee1dee6). L'indice è intatto: il diff staged ha ancora sha256 5b78dc18. Le prove sono in `/tmp/claude-0/s/503663808920/scratchpad/r995/`.

### Review #998-R7 (primo giro sul diff del commit a5f947cd, prima delle correzioni)

## VERDETTO: APPROVATO CON RISERVE

Review #998-R7, 2026-12-17. Diff staged sul ramo `claude/prova-m1-robustezza`, impilato su 4940abc0 (#490). 4 file, +357/−13. Lo sha256 del diff staged è 753d83b9… e resta lo stesso prima e dopo la review; indice e working tree coincidono. Ho usato il numero #998 perché #996 e #997 sono già presi su altri rami remoti.

Letture fatte: CLAUDE.md (sez. 5, 8, 9, 10), `reports/stato_progetto.md`, le lezioni della memoria (sottofondo, tetti, ambiente).

**Prove eseguite**
- Suite del sottofondo: 264 passed.
- Sull'indice esportato:
  - kernel: 1392 PASS, 0 FAIL;
  - telegram_voce, notte e claude_cli: 441 passed;
  - cassetta, gate, manutenzione, server, voce_ascolto e voice_server: 1816 passed, 17 skipped.
- Mutanti: 6 uccisi su 10. Sopravvivono: costo senza sottrazione, conto vero non copiato, `con_fonte`→`contatti`, controllo delle firme tolto.
- Sonde nello scratchpad: `/tmp/claude-0/s/503663808920/scratchpad/r996/sonda_tetto.py` e `/tmp/claude-0/s/503663808920/scratchpad/r996/sonda_risposta.py`.

**Wall of Shame e guardrail: niente da segnalare**
- Nessuno slicing della history: `piano[:-1]` taglia il piano, non la cronologia.
- Nessuna simulazione dei tool: il forte finto esiste solo nei test.
- Tetto di 10 iterazioni, `_get_window` e tetto di 8k non toccati.
- Il §9 è rispettato nelle funzioni nuove.

**Elementi esaminati**
- `modules/sottofondo/__init__.py:859` — `_da_sollecitare`: un sollecito solo se resta da fare un passo prima dell'ultimo, dopo un sollecito serve un avanzamento, il tetto è lo stesso delle continuazioni. Rischi esaminati: giri a vuoto e costo. I mutanti `piano[:-1]`→`piano`, guardia tolta, tetto tolto e `sollecitato` sempre falso sono tutti uccisi. — ok
- `modules/sottofondo/__init__.py:1381` — `sollecitato = sollecito`: si azzera solo dopo una continuazione al tetto, che richiede già un avanzamento, quindi un secondo sollecito senza avanzamento non può esserci. — ok
- `modules/sottofondo/__init__.py:851` — `NOTA_AUTONOMIA` in ogni turno. Rischio esaminato: che spinga il modello ad agire. Il confine resta il cancello nel codice: le azioni verso l'esterno vanno alla firma. Il mutante «nota solo nel primo turno» è ucciso. — ok
- `modules/sottofondo/__init__.py:876` — `_nota_sollecito` (contesto: `modules/sottofondo/__init__.py:1427`, il job salva solo la risposta dell'ultimo turno). — **riserva R-998R7-1 MEDIA**
- `gas.py:6993` — `sf.esegui` eseguito in primo piano (contesto: `modules/sottofondo/__init__.py:1207`, `os._exit` di `_termina_processo`). — **riserva R-998R7-2 BASSA**
- `gas.py:6982` e `gas.py:7002` — token tolto, poi `registra_uso_claude_cli` sul conto vero (contesto: `gas.py:1844`, `avvisa_tetto_claude_cli`). — **riserva R-998R7-3 BASSA**
- `gas.py:7001` — `costo = max(0.0, usato_fine - usato_inizio)`: il codice è giusto, ma `tests/test_unit_sottofondo.py:2805` parte da un conto vero vuoto, quindi il mutante senza sottrazione (doppio conteggio del conto vero) sopravvive. — **riserva R-998R7-4 BASSA**
- `gas.py:7008` — `con_fonte`. — **riserva R-998R7-5 BASSA**
- `tests/test_unit_sottofondo.py:2692` — round-trip §7 col kernel vero: lettura della fonte, domanda, sollecito, 10 contatti, nessuna firma. — ok
- `tests/test_unit_sottofondo.py:2732` — un sollecito senza avanzamento non si ripete. — ok

**Riserve**
1. **R-998R7-1 MEDIA (da chiudere in questa fetta, prima della PR).** Dopo un sollecito, la risposta del primo turno non arriva all'operatore. Il job, l'avviso e la lettura a voce tengono solo l'ultima risposta. Vale per TUTTI i compiti in sottofondo in cui il modello risponde senza segnare un passo intermedio.
   - Sonda: primo turno «RIASSUNTO UTILE: 3 mail importanti…» con il passo 2 non segnato; secondo turno «Ho segnato i passi.». L'avviso finisce con «Ho segnato i passi.» e il riassunto è perso.
   - Correzione minima: in `_nota_sollecito` scrivere che la risposta di prima non arriva all'operatore e che la risposta finale deve contenere tutto il risultato, con un test sulla frase.
2. **R-998R7-2 BASSA.** Se il compito supera la durata massima, il tetto duro ferma tutto il processo della prova: SIGTERM al gruppo in primo piano, poi `os._exit`. I `finally` di `prova_m1` non girano, quindi:
   - nessun esito stampato;
   - il consumo resta solo nel conto della cartella temporanea e non entra nel conto vero.

   Sonda con `setsid` e durata finta di 4 s: «Terminated», uscita 143, conto vero assente, 0.075 $ solo nel conto della prova. Inoltre, con il conto copiato, durante la prova il salvavita non vede il consumo del Gas vero: nel giorno si può arrivare fino a circa 2× il tetto. Correzione proposta: eseguire il compito in un processo figlio (`gas.py sottofondo <id>` con cwd uguale alla cartella) e fare l'unione del conto nel padre in ogni caso. In alternativa, dichiararlo.
3. **R-998R7-3 BASSA.** `registra_uso_claude_cli(root_vero)` chiama `avvisa_tetto_claude_cli`, che scrive «avvisato» nel conto vero PRIMA dell'invio. Senza token l'invio fallisce, quindi l'avviso Telegram del salvavita di quel giorno si perde. Sonda: conto vero con `"avvisato": "2026-12-17"` e nel log «avviso su Telegram non partito (TELEGRAM_BOT_TOKEN mancante)». Correzione: salvare il token quando lo si toglie, rimetterlo nel `finally` prima di registrare sul conto vero, e stampare una riga se il tetto vero è raggiunto.
4. **R-998R7-4 BASSA (test).** Quattro mutanti vivi in `prova_m1`. Servono tre casi:
   - conto vero già non vuoto all'avvio, con la somma finale esatta (uccide «senza sottrazione» e «non copiato»);
   - contatti senza «fonte» nelle note;
   - una firma in attesa.
5. **R-998R7-5 BASSA (misura).** «fonte» cercata come sottostringa nelle note:
   - contatti inventati con «fonte: internet» contano;
   - «fonti/x.csv» non contiene «fonte».

   Proposta: contare solo i contatti la cui chiave o il cui nome compare nel testo del file copiato in `fonti/`.

**Cosmetiche**
- `gas.py:6955`: l'import di `modules.sottofondo` sta fuori dal try.
- `gas.py:7028`: «?» dentro un URL dà un falso «non riuscita» (errore dal lato prudente).
- `GAS_CWD` non viene forzato sulla cartella della prova (oggi non è impostata sul Mac, quindi non succede niente).
- `NOTA_AUTONOMIA` manca nel prompt del piano (`modules/sottofondo/__init__.py:688`): il piano può contenere un passo «chiedi conferma».
- `gas.py:8307`: `python gas.py prova-m1` senza file apre la chat.
- La cartella temporanea della prova resta su disco, con la copia delle fonti e la rubrica: va detto nella guida.
- Se la prova passa la mezzanotte, il costo viene sottostimato.

**Risposte alle domande**
- **(a) Togliere `TELEGRAM_BOT_TOKEN`: sì come meccanismo.**
  - Il `.env` si carica una sola volta, prima dei comandi (`_carica_dotenv` in `main`), e gli invii leggono l'ambiente a ogni chiamata (`modules/telegram/bot.py:470`, `modules/telegram/avviso.py:98`).
  - Condizione: il token va rimesso prima di toccare il conto vero (R-998R7-3).
  - Se in futuro la prova passa a un processo figlio, toglierlo non basta: il figlio lo ricaricherebbe dal `.env`, che salta solo le variabili già presenti. Serve `TELEGRAM_BOT_TOKEN=""`.
- **(b) Costo del sollecito: proporzionato.** Usa lo stesso tetto della decisione 11 (al più 1 + 2 turni da 10 chiamate) e non può girare a vuoto. Però usa quel margine più spesso di quanto l'operatore ha approvato (prima solo al tetto delle chiamate): va scritto accanto alla decisione 11 nello stato. Il prezzo vero è R-998R7-1, non le chiamate.
- **(c) Campi sporchi in rubrica: in un'altra fetta** (modulo `modules/memory/`, area R6), ma da registrare subito nello stato come riserva.
  - I contatti presi da un file sono già marcati `non_fidato` e gli avvisi rendono visibili gli invisibili.
  - Proposta per quella fetta: rifiutare Cf/bidi nel nome, come le lezioni §5.4, e mettere un tetto alle note con un messaggio esplicito al modello, mai un taglio muto.

**Non verificato**
- Comportamento col forte vero (`claude -p`) e con Telegram vero sul Mac, e il costo reale di un sollecito: non riproducibili qui.
- Comandi di escape del terminale dentro il testo del modello stampato dalla prova: non provati. È coerente con la chat da terminale, che stampa già il testo grezzo.

Memoria aggiornata: riga contatore #998-R7 e tre lezioni in `/home/user/Gas/.claude/agents/memoria_revisore.md`, salvate nel commit 750c58cc. L'indice del diff sotto review è rimasto intatto (sha 753d83b9… invariato).

Le riserve R-998R7-1…5 vanno scritte in `reports/stato_progetto.md`. Se chiudi R-998R7-1 nella fetta (consigliato), serve una ri-review del delta prima del commit, perché il marcatore dipende dallo sha del diff.

### Review #999-R7 (secondo giro sul diff del commit a5f947cd)

## VERDETTO: APPROVATO CON RISERVE

Review #999-R7. Secondo giro della prova M1 robustezza. Diff staged sul ramo `claude/prova-m1-robustezza`: 6 file, +540/−21. HEAD era 750c58cc, ora è b8e5b32d dopo la registrazione della memoria. Lo sha256 del diff staged è 0beccb86, uguale prima e dopo la review. Indice = working tree.

Letture obbligatorie fatte: CLAUDE.md (sezioni 1, 5, 8, 9, 10), reports/stato_progetto.md, coda di .claude/agents/memoria_revisore.md.

**Prove sull'indice esportato**
- Suite del sottofondo: 268 passed.
- Suite del kernel: 1393 PASS, 0 FAIL, rc 0; T105g2 passa.
- Suite del gate: 854 passed.
- `python gas.py prova-m1` senza file stampa l'uso e esce con rc 2.

**Elementi del diff esaminati**
- `gas.py:6948` — `_esegui_compito_prova` lancia il figlio vero `gas.py sottofondo <id>`, in sessione propria (`gas.py:6958`) e con cwd = cartella. Rischio: il tetto duro del figlio ferma anche il comando (R-998R7-2). Sonda dal vero con `GAS_SOTTOFONDO_MAX_MIN=1` e un forte finto che resta appeso:
  - il padre resta vivo e stampa «compito non riuscito (oltre la durata massima, fermato)», rc 1;
  - il consumo finto di 0.5 entra nel conto vero (1.0 → 1.5);
  - nessun processo residuo.
  
  Esito: ok, R-998R7-2 chiusa.
- `gas.py:6954` — ambiente del figlio con `TELEGRAM_BOT_TOKEN=""` e `GAS_CWD` = cartella; il padre tiene il suo token. Rischio: il .env potrebbe riempire di nuovo il token. Controllato: `_carica_dotenv` salta le chiavi già presenti con `chiave in os.environ` (`gas.py:1127`), quindi la stringa vuota resta. La somma nel conto vero passa da `registra_uso_claude_cli`, che chiama l'avviso vero (`gas.py:1800`). Esito: ok, R-998R7-3 chiusa.
- `gas.py:6960` — `proc.wait` senza gestione di KeyboardInterrupt. Esito: **riserva R-999R7-1** (sotto).
- `gas.py:7030` e `gas.py:7042` — costo = fine − inizio, e contano solo i contatti presi dal file e con la fonte nelle note. Mutanti uccisi: costo senza sottrazione, conto vero non copiato, `_dal_file` sempre vero, `_con_fonte` sempre vero. Esito: ok, R-998R7-4 e R-998R7-5 chiuse.
- `gas.py:7073` — i «?» dentro gli URL non contano come domanda. Mutante ucciso. Esito: ok.
- `gas.py:8352` — comando `prova-m1` nel main, con l'uso e rc 2 se manca il file. Esito: ok.
- `modules/sottofondo/__init__.py:860` e `modules/sottofondo/__init__.py:870` — `_da_sollecitare`. Rischio: giri a vuoto e costo. Il sollecito parte solo se resta da fare un passo prima dell'ultimo, mai due volte di fila senza avanzamento, e sta dentro il tetto delle continuazioni. Mutanti uccisi: ultimo passo incluso, ripetizione senza avanzamento, oltre il tetto, `sollecitato` mai aggiornato. Esito: ok. Il comportamento vale per TUTTI i compiti in sottofondo, non solo per la prova: va scritto nello stato.
- `modules/sottofondo/__init__.py:877` — `_nota_sollecito` usa solo gli indici dei passi; nessun testo del modello va nel prompt (giusto: niente eco di testo letto in role user). Esito: **riserva R-999R7-2** (sotto).
- `modules/sottofondo/__init__.py:1044` — `accoda(voce=False)` di default (bot #490 V-1). L'unico chiamante del kernel passa `voce` esplicito (`gas.py:6027`). Mutante ucciso da `tests/test_unit_sottofondo.py:2680`. Esito: ok.
- `modules/sottofondo/__init__.py:1345` e `modules/sottofondo/__init__.py:1390` — `NOTA_AUTONOMIA` nel primo turno, nelle continuazioni e nei solleciti. Mutante ucciso. Il gate non cambia: le azioni verso l'esterno vanno comunque alla firma. Esito: ok.
- `modules/gate/gate.py:73` — solo il commento di `in_sottofondo` aggiornato (bot #490 V-2); la classe resta UNCERTAIN. Esito: ok.
- `tests/test_unit_kernel.py:13157` — T105g2 (verifica esterna #490 V-1), con una lettura vera che riesce: «testo letto da fuori» compare nell'output. `in_sottofondo` va alla firma, che viene revocata perché senza Telegram non si può avvisare. Nessun job, nessun processo. Esito: ok.
- `tests/test_unit_sottofondo.py:2694` — round-trip §7 col kernel vero: sollecito con la frase di R-998R7-1, 10 contatti salvati, avviso finale. Esito: ok.
- `tests/test_unit_sottofondo.py:2954` — figlio vero con un binario del forte inesistente: compito «ko», esito stampato. Esito: ok.

**Mutanti:** 19 in tutto, 16 uccisi. Vivi:
- M4: il `finally` di `prova_m1` trasformato in codice in sequenza; nessun test fa fallire `esegui_compito`.
- M10: tolta la riga «ATTENZIONE … tetto» dopo la prova.
- M16: equivalente (con un errore la risposta è già vuota).

**Wall of Shame:** nessuno slicing della history. Nessuna simulazione dell'output dei tool: i test fingono solo il provider, i tool girano davvero. Tetto di 10 iterazioni, `_get_window` e cap di output non toccati.

**Riserve**
- **R-999R7-1 BASSA (consigliata prima del merge): un Ctrl-C durante la prova lascia il figlio orfano.**
  - Cosa succede: Ctrl-C mentre aspetta il compito (`gas.py:6960`) solleva KeyboardInterrupt, che non è preso da `except Exception`. Il padre esce con un traceback.
  - Perché il figlio sopravvive: è in una sessione propria (`gas.py:6958`), quindi il Ctrl-C del terminale non gli arriva. Continua fino al suo tetto duro e consuma il forte.
  - Effetto sul conto: quel consumo va solo nel conto della cartella, mai nel conto vero, perché il `finally` ha già sommato prima.
  - Prima del passaggio al figlio, Ctrl-C fermava tutto.
  - Sonda: padre lanciato con setsid, SIGINT al suo gruppo → traceback; `gas.py sottofondo <id>` e il forte finto ancora vivi. Li ho fermati a mano.
  - Correzione: in `_esegui_compito_prova`, `except BaseException`, poi killpg + wait, poi raise. In `prova_m1`, `except KeyboardInterrupt` dopo la somma → «STOP: prova interrotta», rc 2. Più un test con Popen finto la cui `wait` solleva KeyboardInterrupt.
- **R-999R7-2 BASSA (residuo di R-998R7-1): la correzione sta solo nel prompt.**
  - Se il turno di sollecito risponde solo coi passi segnati, il risultato del primo turno resta perso.
  - La scelta di non rimettere la risposta di prima nel prompt è giusta.
  - Non è discussa l'alternativa: conservarla nel job o nell'avviso, non nel prompt, così non diventa role user. Da dichiarare nello stato come rischio residuo.
- **COSMETICHE**
  - M4 e M10 vivi (mancano i test).
  - `_dal_file` confronta per sottostringa: nomi o chiavi generici («Palestra», «info») contano come presi dal file.
  - «fino a un'ora» è scritto fisso anche con `GAS_SOTTOFONDO_MAX_MIN` diverso.
  - 6 righe aggiunte superano i 100 caratteri (`NOTA_AUTONOMIA` e test).
  - `prova_m1` usa funzioni private di `sf`.

**Rischi esplicitamente esclusi**
- Comportamento del vero `claude -p` sul Mac: se Opus rispetta `NOTA_AUTONOMIA` e il sollecito non si riproduce qui, si vede solo con la prova vera.
- Semantica di start_new_session e killpg su macOS: provata solo su Linux.
- Quale modello usa il forte nel sottofondo con i dati di clienti nelle fonti: codice preesistente, fuori dal diff.
- Prova a cavallo della mezzanotte: già dichiarata dall'agente, non provata.

**Memoria:** riga #999-R7 e una lezione (start_new_session toglie il Ctrl-C al figlio) scritte in `/home/user/Gas/.claude/agents/memoria_revisore.md` e registrate con lo script (b8e5b32d). Il diff staged del motore resta intatto (sha256 0beccb86).

### Review #1000-R7 (commit a5f947cd, delta dopo #999-R7)

## VERDETTO: APPROVATO CON RISERVE

Review #1000-R7, terzo giro della prova M1 sul ramo `claude/prova-m1-robustezza`. Ho controllato solo il delta rispetto al giro #999-R7. Il diff staged poggia su b8e5b32d: 6 file, +622/−21, sha256 08047a32, identico all'inizio e alla fine della review. Per i file del diff l'indice coincide con il working tree. Le uniche modifiche non in staging sono quelle di reports/, che non fanno parte del diff. Ho letto CLAUDE.md (sez. 5, 8, 9), reports/stato_progetto.md e la memoria del revisore.

**Elementi del diff esaminati**
- `gas.py:6959`: `_ferma()` manda SIGTERM al gruppo del figlio e lo aspetta al massimo 10 s, senza mai propagare eccezioni. Rischio esaminato: un figlio che sopravvive o resta orfano. Il figlio non installa gestori di segnali, quindi il SIGTERM lo termina subito. Sul percorso a testo `claude -p` parte con `subprocess.run` nello stesso gruppo (contesto: `brains/claude_cli.py:297`) e muore insieme al figlio. Esito: ok.
- `gas.py:6973`: con `except BaseException` il figlio viene fermato e l'eccezione rilanciata. Rischio esaminato: un secondo Ctrl-C mentre `_ferma` aspetta. In quel caso il KeyboardInterrupt esce dal gestore e lo prende il chiamante, ma il SIGTERM è già partito. Esito: ok.
- `gas.py:7031`: `prova_m1` intercetta KeyboardInterrupt, il `finally` somma il consumo e la funzione stampa «STOP» con rc 2. Ho fatto una sonda dal vero sulla copia dell'indice. Forte finto: al primo turno (il piano) risponde con costo 0.5 $, poi si blocca. Il padre girava con setsid e gli ho mandato SIGINT al gruppo. Risultato: figlio `gas.py sottofondo` e forte finto morti, rc 2, riga STOP stampata, conto vero passato da 1.0 a 1.5. Esito: ok, R-999R7-1 chiusa.
- `gas.py:7045`: la riga «STOP: … consumo aggiunto al conto vero.» viene stampata sempre, anche dopo «ATTENZIONE: consumo della prova illeggibile, non aggiunto…» (`gas.py:7038`). Esito: riserva cosmetica, i messaggi si contraddicono nel caso raro.
- `gas.py:7025`: la riga «Lavoro in corso» mostra i minuti presi da `_durata_max_s()`, che non scende sotto 60 s (`modules/sottofondo/__init__.py:143`). Quindi non può mai comparire «0 minuti». Esito: ok.
- `tests/test_unit_sottofondo.py:2978`: Popen finto la cui prima `wait` alza KeyboardInterrupt; il test controlla il killpg e il rilancio. Esito: ok.
- `tests/test_unit_sottofondo.py:3001`: col Ctrl-C il conto vero viene sommato e l'uscita è rc 2. Esito: ok, con una riserva cosmetica (sotto).
- `tests/test_unit_sottofondo.py:2795`: `TELEGRAM_ALLOWED_IDS` viene tolto dall'ambiente. Senza quella variabile `invia_notifica` rinuncia prima della rete (contesto: `modules/telegram/bot.py:509`), quindi anche il test del tetto a `tests/test_unit_sottofondo.py:3021`, che fa scattare l'avviso, non manda niente. Esito: ok.
- `modules/sottofondo/__init__.py:852`: `NOTA_AUTONOMIA` è stata solo spezzata su più righe, il testo non cambia. Nessuna riga aggiunta supera i 100 caratteri. Esito: ok.

**Esiti**
- Suite del sottofondo: 271 passed.
- Suite del kernel sulla copia esportata: 1392 PASS, più un FAIL su T79a. È un falso: la copia non aveva file tracciati («0 file»). Ho rifatto il controllo dopo `git add` e i 134 file .py compilano senza warning. La suite completa del kernel non l'ho rilanciata con i file tracciati.
- Mutanti sul delta: 8 in tutto. Uno ne è sopravvissuto e quel mutante è equivalente.
  - Uccisi con un fallimento pulito: MA (tolto `except BaseException`), MB (tolto `raise`), ME (tolto `return 2`), MF (il vecchio M10), MG (tolto killpg), MH (`Exception` al posto di `BaseException`).
  - MC (tolto `except KeyboardInterrupt` in `prova_m1`) è ucciso solo perché interrompe tutta la sessione pytest (rc 2, i test successivi non girano).
  - MD (il vecchio M4, `finally` trasformato in sequenza) sul codice attuale sopravvive ed è equivalente. Con l'`except KeyboardInterrupt` il `finally` non serve più al Ctrl-C. Quindi la frase «il test uccide anche M4» è vera solo sul codice di prima.

**Riserve**
- R-1000R7-1 BASSA: SIGHUP (terminale chiuso) o SIGTERM al padre usano l'azione di default. Non c'è eccezione Python e il `finally` non gira. L'ho provato con `kill -HUP` al gruppo del padre:
  - padre uscito con 129;
  - `gas.py sottofondo` e il forte finto ancora vivi;
  - conto vero rimasto a 1.0;
  - nessuna riga di esito stampata.

  Il figlio resta orfano fino al suo tetto (60 minuti di default) e consuma il forte fuori dal conto vero, al massimo un altro tetto nel giorno. Correzione proposta: in `prova_m1`, durante l'attesa, gestori temporanei di SIGHUP e SIGTERM che alzano KeyboardInterrupt (solo nel thread principale, ripristinati dopo), più un test. Consigliata, non blocca il commit. Va tracciata in stato_progetto.md.
- COSMETICA: in `gas.py:7045` il messaggio STOP va reso condizionale (`costo` non None e registrazione riuscita).
- COSMETICA: in `tests/test_unit_sottofondo.py:3012`, se la cattura del Ctrl-C regredisce, pytest si interrompe invece di fallire. Va avvolta la chiamata in `try/except KeyboardInterrupt` → `pytest.fail`.
- COSMETICA: la frase del report «uccide M4» va corretta in «M4 è equivalente sul codice nuovo».
- Su R-999R7-2 e sulle altre cosmetiche: nel working tree di `reports/stato_progetto.md` (riga 148) ci sono, ma reports/ non è in staging.

Nessun antipattern del Wall of Shame: il delta non tocca la history, non affetta la cronologia e non simula output dei tool. Il cap delle 10 iterazioni, `_get_window` e i guardrail non sono toccati. `prova_m1` resta sotto `except Exception` con log in gas_debug.log (§9), e il KeyboardInterrupt è gestito di proposito.

**Rischio escluso**: il comportamento sul Mac non l'ho verificato. Le sonde sono girate solo su Linux; non ho provato su macOS né il SIGINT dal Terminale né killpg con `start_new_session`. Non ho riesaminato R-999R7-2 (dichiarata dal chiamante) né il resto del diff già approvato in #999-R7.

**Memoria**: ho aggiunto la riga contatore #1000-R7 e 2 lezioni (SIGHUP/SIGTERM che rendono orfano il figlio; test con KeyboardInterrupt che interrompe pytest invece di fallire). Commit ed0fe32e fatto con `scripts/commit_memoria_revisore.sh`; il diff staged è rimasto 08047a32. Il numero #1000 non è usato su nessun ramo remoto.

File:
- /home/user/Gas/gas.py
- /home/user/Gas/tests/test_unit_sottofondo.py
- /home/user/Gas/.claude/agents/memoria_revisore.md

### Review #1001-R7 (primo giro sul diff del commit 8f7fb368, prima delle correzioni)

## VERDETTO: APPROVATO CON RISERVE

Review #1001-R7. Ramo `claude/rubrica-campi-puliti`, diff staged sopra a443e1ca: 3 file, +228/−19, sha256 del diff staged 7d72208b…, uguale prima e dopo la review. Prima della review ho letto CLAUDE.md (sez. 5, 8, 9), `reports/stato_progetto.md` (righe del R7 con la fetta 6 e la #491, #472, R6 pin-campi) e `.claude/agents/memoria_revisore.md`.

**Esiti verificati da me sull'indice esportato** (cartella a parte con `checkout-index`, poi `git init` e `git add -A`, ambiente vuoto con `env -i`):
- kernel: 1398 PASS, 0 FAIL (compresi T128a-e e T74b6);
- pytest di sottofondo, gate e notte: 1407 passed.

**Elementi del diff esaminati**

- `gas.py:5828` — `_campo_contatto_rifiutato` rifiuta i campi con caratteri delle categorie Zl, Zp, Cc, Cf e Cs, e quelli oltre il tetto. Ho provato questi casi: U+2029, NEL, U+00AD, tag U+E0041, surrogato isolato, ZWNJ, `\r\n` nelle note, nome e note entrambi cattivi, prossima_azione di 301 caratteri, chiave di 501. Tutti rifiutati con il codice del carattere e nessun testo grezzo nel messaggio. Un valore lista non rompe nulla. Il surrogato isolato prima arrivava fino a sqlite: ora è fermato prima. — **ok**
- `gas.py:5839` — nelle note sono ammessi solo `\n` e `\t`, quindi un `\r` (righe CRLF) viene rifiutato. È prudente e il modello riceve U+000D, sa cosa riscrivere. — ok, cosmetica in R-1001R7-4
- `gas.py:5825` — `_CATEGORIE_VIETATE_CONTATTO` è una copia identica di `CATEGORIE_VIETATE_LEZIONE`, che `gas.py:31` importa già. Rompe la fonte unica delle categorie voluta dalla #475. — **riserva** (R-1001R7-3)
- `gas.py:5869` e `gas.py:5897` — il controllo è chiamato prima della scrittura in `_salva_contatto` (tutti e 5 i campi) e in `_imposta_stato_contatto` (chiave e prossima_azione). Una chiave fatta solo di U+200B supera la `strip` e viene poi rifiutata. — **ok**
- `gas.py:6850` (contesto) — a turno contaminato `_marca_contatto_non_fidato` gira anche quando la scrittura è rifiutata. Così un lead esistente viene segnato «non fidato» senza essere cambiato. È il lato prudente e succedeva già con uno stato non valido. `_avvisa_lead_dopo_lettura` e `_lead_nuovi` reggono, come prova T74b6. — ok, nessuna riserva
- `gas.py:2058` — la descrizione dello strumento riporta limiti e tetti uguali al codice. — **ok**
- `gas.py:7111` e `gas.py:7114` (verifica esterna V-1) — il codice è giusto, ma i test non fissano le due metà della correzione. Ho provato due mutanti:
  - `_dal_file` rimesso al vecchio confronto per sottostringa: **VIVO**, `-k prova_m1` dà 18 passed;
  - `_con_fonte` rimesso a «"fonte" nelle note»: **VIVO**, 18 passed.

  La sonda della verifica, `tests/test_unit_sottofondo.py:3038`, mette insieme chiavi-parola e note senza il nome del file, e ciascuno dei due difetti basta da solo a dare 0. Lo stesso vale per `tests/test_unit_sottofondo.py:2873`. — **riserva** (R-1001R7-1)
- `gas.py:7161` — `_recapiti_del_file` ha funzionato sulla mia sonda, ma solo per file a tabella. Ho trovato quattro limiti:
  - una riga di testo libero («Palestra Due — info@due.it — Torino») diventa una sola cella, quindi quel contatto non conta;
  - il BOM all'inizio della prima cella resta (lettura `utf-8`, non `utf-8-sig`);
  - «+393331234567» non corrisponde a «+39 333 123 4567»;
  - una data come «2026-12-17» conta come recapito (6 o più cifre).

  I primi tre danno una falsa NON RIUSCITA, cioè il lato prudente. Il file d'esempio ha una sola email per riga e non ne è toccato. — **riserva** (R-1001R7-2)
- `gas.py:7010` (V-3) — il ciclo manda prima SIGTERM, poi SIGKILL, con `return` appena il processo è raccolto. I due mutanti «solo SIGTERM» e «senza return» sono uccisi, il secondo dal test del Ctrl-C che vuole `[4343]`. — **ok**
- `tests/test_unit_kernel.py:6387` — T74b6 ora controlla il rifiuto alla fonte. La resa `<U+…>` dei valori già in rubrica resta coperta in parte dal test R-382-2 (taglio). — **ok**
- `tests/test_unit_kernel.py:16442` — in T128c mancano tre cose: un caso di lunghezza per prossima_azione (300) e per la chiave (500), e Zp e Cs. Ho verificato con le sonde che vengono rifiutati, ma un mutante che li toglie sopravvive. — cosmetica (R-1001R7-4)

**Riserve**
- R-1001R7-1 BASSA: la chiusura di V-1 (MEDIA) non è fissata metà per metà. Servono due sonde separate, da aggiungere in questa fetta prima di dichiarare chiusa V-1 nello stato:
  - (a) chiavi-parola come «milano» con le note che contengono `fonti_esempio.csv` → 0;
  - (b) chiavi vere del file con la nota «fonte: elenco inventato per la prova M1» → 0.
- R-1001R7-2 COSMETICA: il conteggio di `prova_m1` funziona solo con file a tabella (i quattro limiti sopra). Proposta:
  - scrivere «file a tabella (CSV/TSV)» nell'uso del comando;
  - leggere con `utf-8-sig`;
  - in più, cercare con una regex email e indirizzi web dentro le celle, e confrontare i telefoni sulle sole cifre.
- R-1001R7-3 COSMETICA: riusare `_CATEGORIE_VIETATE_LEZIONE` (o dargli un nome comune) invece della copia a `gas.py:5825`.
- R-1001R7-4 COSMETICA:
  - mancano i test di lunghezza per prossima_azione e chiave, e i casi Zp e Cs;
  - il messaggio segnala un campo cattivo alla volta: un contatto con nome e note cattivi costa due giri dei 10;
  - `\r` nelle note è rifiutato;
  - il tipo restituito `-> set` a `gas.py:7161` andrebbe scritto `set[str]`.

**ZWJ nel nome**: d'accordo, è accettabile per una rubrica di lead, purché sia scritto nello stato come limite dichiarato, come per le lezioni (#472). Dalle mie sonde, oltre alle emoji composte vengono rifiutati anche lo ZWNJ (persiano, scritture indiane) e il trattino morbido U+00AD, frequente nei testi copiati dal web. Il modello riceve il codice del carattere e può riscrivere: nessun dato si rovina, perché il campo è rifiutato e non tagliato. NBSP, U+3164 e U+2800 passano: sono gli stessi limiti delle lezioni.

**Rischio escluso**: non ho verificato sul Mac col forte vero (`claude -p`) come reagisce un modello reale al rifiuto (riscrive o rinuncia), perché qui non si riproduce. Non ho lanciato le suite voce, web e telegram: secondo grep non chiamano `salva_contatto` né `imposta_stato_contatto`. I mutanti su T128 li ho valutati con le sonde e ragionando, senza rilanciare il kernel per ciascuno.

**Memoria**: aggiunte in `/home/user/Gas/.claude/agents/memoria_revisore.md` la riga #1001-R7 e una lezione (una sonda che combina due difetti non fissa nessuna delle due correzioni). Salvate con `scripts/commit_memoria_revisore.sh` (d4b3e854). L'indice staged non è cambiato: sha256 7d72208b.

### Review #1002-R7 (commit 8f7fb368, delta dopo #1001-R7)

## VERDETTO: APPROVATO CON RISERVE

Secondo giro, solo sul delta rispetto a #1001-R7. Ramo `claude/rubrica-campi-puliti`, base d4b3e854, 4 file, +362/−24. Lo sha256 del diff staged è 268baa03 sia prima sia dopo la review.

Prima della review ho letto CLAUDE.md (sez. 1, 5, 8, 10), `reports/stato_progetto.md` e le lezioni recenti di `.claude/agents/memoria_revisore.md`.

**Esiti, rifatti da me sull'indice esportato:**
- kernel: 1399 PASS, 0 FAIL
- sottofondo: 279 passed
- notte + gate: 1133 passed (sono le uniche altre suite che usano `salva_contatto` o il sottofondo)

**Elementi del diff esaminati:**
- `tests/test_unit_sottofondo.py:3111` — sonda (a): le chiavi sono parole del file e le note contengono il nome del file. Rischio: chiusura di R-1001R7-1 solo a metà. Il mutante «`_dal_file` torna alla sottostringa» muore solo qui → **ok**.
- `tests/test_unit_sottofondo.py:3126` — sonda (b): chiavi vere del file, ma la nota dice «fonte» senza il nome del file. Il mutante «`_con_fonte` accetta "fonte"» muore solo qui. Con `gas.py:7120` ogni metà ora è fissata da un test diverso. R-1001R7-1 **chiusa**.
- `gas.py:7113` — il file si legge in `utf-8-sig`. Il mutante «utf-8» muore su `tests/test_unit_sottofondo.py:3151` (rc 1 invece di 0) → **ok**.
- `gas.py:7173` e `gas.py:7190` — `_recapiti_del_file` cerca anche nel testo libero. I mutanti «niente findall» e «niente rstrip della punteggiatura» muoiono su `tests/test_unit_sottofondo.py:3139` → **ok**.
  - Lo strip delle virgolette è un mutante vivo ma in pratica equivalente: email e siti tra virgolette li prende già la regex, i telefoni il confronto sulle cifre.
  - Sonda sulla regex `gas.py:7158` (`_EMAIL_PROVA`): è quadratica su un token lungo senza separatori. 2k caratteri 0,01 s, 8k 0,11 s, 32k 1,7 s → **riserva R-1002R7-3**.
- `gas.py:7163` e `gas.py:7195` — confronto dei telefoni sulle cifre e controllo delle date. I mutanti «senza tel:cifre» e «senza `_DATA_PROVA`» muoiono → **ok**.
  - Sonda 1, date e orari: la cella «aperta dal 2026-12-17» diventa `tel:20261217` e «09:00-21:00» diventa `tel:09002100`. Le chiavi «20261217», «2026 12 17» e «0900-2100» contano come prese dal file. La docstring dice «mai una data» e il test prova solo la chiave a forma di data → **riserva R-1002R7-2**.
  - Sonda 2, normalizzazioni: file «02 1234 5678» con chiave «+390212345678» dà False. File «https://www.x.example/» con chiave «https://www.x.example» dà False. Lo schema a `gas.py:2058` chiede proprio «telefono normalizzato» → **riserva R-1002R7-1**.
- `gas.py:5843` — usa `_CATEGORIE_VIETATE_LEZIONE` importato a `gas.py:31` (contesto: `modules/memory/store.py:78`, Zl/Zp/Cc/Cf/Cs). Non c'è più nessuna copia. R-1001R7-3 **chiusa**.
- `gas.py:5841` — `\r` ammesso nelle note. Il mutante «`\n\t`» muore su T128d (`tests/test_unit_kernel.py:16460`). Ho verificato che le note di Gas le legge solo il modello (via `ricorda`), non il terminale dell'operatore → **ok**.
- `gas.py:5848` e `gas.py:5858` — tutti i campi sbagliati in un solo messaggio, che non ripete mai il valore (solo codici U+). Il mutante «break al primo campo» muore su T128c2 (`tests/test_unit_kernel.py:16455`). I casi U+D800 e U+2029 sono a `tests/test_unit_kernel.py:16444`, e i tetti 300 e 500 hanno ciascuno il suo caso. R-1001R7-4 **chiusa**.
- `modules/sottofondo/__init__.py:877` — `_nota_sollecito` riporta solo nomi di strumenti già registrati (`_segna_passo` filtra con `noti` e `_NOME_STRUMENTO`), mai testo di terzi. Il chiamante a `modules/sottofondo/__init__.py:1401` passa i `passi` del compito.
  - Mutanti uccisi: «senza firme» (su `tests/test_unit_sottofondo.py:3096`), «senza usati» (sul round-trip col kernel vero a `tests/test_unit_sottofondo.py:2731`), «chiamante passa []» (su tutti e due).
  - Bot #491 V-1 **chiusa**.
- `gas.py:8469` — il messaggio d'uso ora dice «CSV/TSV» → **ok**.

Antipattern: nessuno slicing della storia (`strani[:8]` è una lista di codici, non messaggi) e nessuna simulazione di output dei tool fuori dai test. Il tetto di 10 iterazioni e `_get_window` non sono toccati.

**Riserve (da tracciare in stato_progetto.md):**
- **R-1002R7-1 (BASSA)** — Il controllo della prova confronta i recapiti nella forma esatta del file, ma lo schema di `salva_contatto` chiede al modello «telefono normalizzato».
  - Effetto: se il modello aggiunge o toglie il +39, o scrive il sito con o senza barra finale o schema, la prova dice falsamente «NON RIUSCITA».
  - Il test `tests/test_unit_sottofondo.py:3139` fissa «333-1234567» come comportamento voluto («altro numero»), cioè trasforma il limite in regola.
  - Proposta: telefoni uguali quando una stringa di cifre finisce con l'altra e la più corta ne ha almeno 9 (oppure togliere il prefisso 39/0039); siti confrontati senza schema, senza «www.» e senza «/» finale.
- **R-1002R7-2 (COSMETICA)** — `_cifre_telefono` considera telefono qualsiasi cella con almeno 6 cifre, quindi anche date e orari dentro il testo libero.
  - Proposta: telefono solo se la cella contiene soltanto cifre, spazi e i caratteri `+()-./`. In alternativa, correggere la docstring.
- **R-1002R7-3 (COSMETICA)** — `_EMAIL_PROVA` è quadratica sui token lunghi.
  - Proposta: applicare `findall` solo alle righe che contengono «@», oppure dividere la riga in token e fare `fullmatch` su ciascuno.

**Rischi esclusi (non verificati):**
- Comportamento sul Mac con il file vero dell'operatore: un export UTF-16 di Excel letto in `utf-8-sig` darebbe zero recapiti. Qui non è riproducibile senza il file.
- Suite crm, telegram_voce, voice_server e manutenzione non rilanciate sul delta: nessuna usa le funzioni toccate (verificato con grep).
- Comportamento del modello vero al sollecito: si prova solo con il forte reale.

**Memoria:** riga #1002-R7 e 2 lezioni aggiunte a `/home/user/Gas/.claude/agents/memoria_revisore.md`, salvate nel repo con `scripts/commit_memoria_revisore.sh` (commit 66ad1994, solo quel file). Il diff staged è rimasto intatto (sha 268baa03).

### Review #1004-R7-merge (merge della #488 riallineata nel ramo della #490, commit 7ec8ec4c)

## VERDETTO: APPROVATO CON RISERVE

Review #1004-R7-merge. Riguarda il merge in corso di `claude/prova-m1-autonomia` (PR #488, a2f52889, cioè la #488 riallineata a main 57bb9871) dentro `claude/sottofondo-da-telegram` (PR #490, HEAD 4940abc0). La base comune è 71e2d7a7. Il diff in stage è di 11 file, +952/−92, con sha256 5ef4b5e1. Non restano voci da risolvere e non ci sono modifiche fuori stage nell'indice.

Il codice non perde niente da nessuno dei due lati. Le riserve riguardano solo lo stato: mancano i verdetti di bot e verifica esterna arrivati sulla testa della #490 dopo il suo fine-task.

**Elementi del diff esaminati**

- `gas.py:5221`: `_sottofondo_offerto` della #490. Rischio esaminato: che il merge con le modifiche di main a gas.py (lezioni, `gas.py:112` con Cn) tocchi l'offerta di `in_sottofondo`. Ho rifatto la fusione a tre vie con git merge-file: è pulita e uguale byte per byte all'indice. I due lati non si toccano. Esito **ok**.
- `gas.py:6735`: `_sottofondo_fuori`, cioè il diniego prima del cancello. A questo si aggiungono l'azzeramento del flag a `gas.py:6953` e l'offerta a inizio turno a `gas.py:6369`. Rischio esaminato: che una riga della #490 sia caduta nel merge. Sono tutte presenti. T105b1 e T105b2bis passano. Esito **ok**.
- `tests/test_unit_kernel.py:13111`: T105b1 (con T105b, b2, b2bis, b3 e T105d), cioè il riscritto della #490. Rischio esaminato: la perdita di T105 sotto il blocco di main. L'unione è esatta in tutte e due le direzioni: indice contro MERGE_HEAD dà solo gli hunk di T105, indice contro HEAD dà solo gli hunk di main e della #488. Esito **ok**.
- `tests/test_unit_kernel.py:16346` (T127 di main, firme a voce) e `tests/test_unit_kernel.py:16433` (T129 della #488). Rischio esaminato: un doppio «T127», o un riferimento della #490 al vecchio T127 della #488. Nei test e nel codice non c'è nessun riferimento. T127a-c e T129a-d sono PASS. Esito **ok**. Restano i nomi vecchi nei report, vedi le cosmetiche.
- Interazione tra #489 (main) e #490, contesto: `modules/gate/gate.py:899`. `FIRMABILI_A_VOCE` contiene solo `avvisa_operatore`, quindi `in_sottofondo` alla firma si firma solo coi bottoni. Inoltre `modules/telegram/bot.py:1161` non passa `voce=True` neanche per i vocali, quindi un compito chiesto con un vocale nasce «scritto». Esito **ok**.
- File di un solo lato, controllati con i blob:
  - gate.py, store.py, bot.py, conftest, test_unit_telegram_voce e design_cancello sono uguali a MERGE_HEAD.
  - Sottofondo, il suo test, bacheca, ultimo_report, diff_sessione e handoff sono uguali a HEAD.
  - Memoria: indice meno le 7 righe del ramo è uguale a MERGE_HEAD, e indice meno le 19 righe di main è uguale a HEAD. Il conteggio delle righe è esatto (HEAD + main − base) e U+2028 resta a 3.
  - Stato: ogni #N di base, HEAD e MERGE_HEAD è presente nell'indice. La voce R7 (`reports/stato_progetto.md:152`) è quella della #490 e contiene per intero quella della #488. Le riserve della #490 (R-995R7-1/2/3) ci sono.

**Test sull'indice esportato** (checkout-index in una cartella a parte)
- Kernel: 1404 PASS, 0 FAIL, rc 0.
- Sottofondo + telegram_voce + gate: 1233 passed.
- voice_server + voice_contesto + notte: 530 passed.

Slicing della storia o simulazione degli strumenti: niente nel diff.

**R-1004R7M-1 MEDIA (regola 3; ricaduta nelle lezioni #1940 e #1947)**

I verdetti arrivati sull'head 4940abc0 della #490 dopo il suo handoff non sono nello stato.

- **Bot** (review 6399927432, 20:47Z):
  - V-1 BASSA: `accoda(..., voce=True)` ha il default dal lato non prudente, in `modules/sottofondo/__init__.py:1004`.
  - V-2 COSMETICA: il commento «offerto solo a voce» in `modules/gate/gate.py:73`.
- **Verifica esterna** (https://github.com/Gasss23/Gas/pull/490#issuecomment-7820651717):
  - V-1 MEDIA: «`in_sottofondo` da testo senza firma». Va scritta tra le decisioni dell'operatore.
  - V-2 BASSA: il flag si azzera solo nel finally.
  - V-3 è uguale alla V-1 del bot.

Correzione: aggiungere queste voci in «Riserve aperte» e la V-1 della verifica esterna in «Decisioni che spettano all'operatore», prima del push.

Una nota alla V-1 della verifica esterna: il bot osserva che `in_sottofondo` resta UNCERTAIN, quindi con la finestra contaminata va comunque alla firma anche a testo. Il rischio vale quindi per le finestre pulite o per i buchi nel riconoscimento della contaminazione. La decisione resta comunque da registrare.

**Cosmetiche**
- `reports/stato_progetto.md:74` dice «#490 … Da riallineare dopo la #488», ma questo merge la riallinea.
- Il nome T127 della #488 (ora T129) è rimasto in tre punti:
  - `reports/stato_progetto.md:152`, nella V-3 della verifica esterna della #488;
  - `reports/diff_sessione.md:10`, «#488: T127a-d»;
  - `reports/bacheca.md:23`, «blocco T127 in coda».
- «PR aperte» non ha la #495 e la #496, aperte via API alle 22:48 e alle 23:13.
- `reports/stato_progetto.md:109` non attribuisce il verdetto del bot sull'head finale 56856e21 della #489: la V-3 lì è BASSA ed è la cosmetica #995/#996. È un'eredità della #488.
- I verdetti #994 e #995 incollati nell'handoff citano righe di gas.py che col merge si spostano di +13: il gate B passa, ma puntano ad altro codice.
- Preesistente da main: «Da fare sul Mac» non dice «git pull + riavvio del bot» per #483 e #489.

**Rischio escluso**
Non ho rifatto i mutanti né le sonde sul codice della #490 (già fatti in #994-R7 e #995-R7): con il codice identico byte per byte a HEAD bastava provare che il merge non lo cambi. Non ho verificato con una sonda la lettura della V-1 della verifica esterna sulle finestre contaminate. Non ho verificato il comportamento sul Mac con il forte vero. Non ho lanciato le suite web_browser e cassetta, che il merge non tocca.

**Memoria**
Ho scritto la riga #1004-R7-merge e una lezione nuova in coda a `/home/user/Gas/.claude/agents/memoria_revisore.md`, con lo strumento di modifica. NON ho lanciato commit_memoria_revisore.sh, perché con il merge in corso il commit parziale viene rifiutato. La riga è nel working tree e fuori dallo stage: mettila in stage prima di `segna_review_ok.sh`, altrimenti lo SHA del marcatore non corrisponde. Lo sha256 5ef4b5e1 è quello del diff in stage prima della riga.

Il numero #1004 è libero su tutti i rami remoti: il massimo trovato è #1003-R7-merge.

### Review #1006-R7-merge (merge di origin/claude/prova-m1-autonomia 83d16430 nel ramo della #490, commit 4af3831d)

Nota fuori dal verdetto: il revisore ha scritto la riga di memoria come `#1005-R7-merge` e le riserve come R-1005R7M-1/2; il numero #1005 era già usato dalla review del merge della #491 (ramo `claude/prova-m1-robustezza`, non ancora pushato quando il revisore ha cercato sui rami remoti), quindi nella memoria e nello stato sono diventati #1006-R7-merge e R-1006R7M-1/2. Il verdetto qui sotto è incollato com'è.

## VERDETTO: APPROVATO CON RISERVE

Ho esaminato il merge in corso di `origin/claude/prova-m1-autonomia` (83d16430) in `claude/sottofondo-da-telegram` (HEAD ef046378, base a2f52889). Diff staged: 8 file, +177/−47, sha256 ffb6c42f…, identico prima e dopo la review. Indice = working tree, 0 voci non risolte, nessun marcatore di conflitto. Letture obbligatorie fatte (CLAUDE.md §5/§8/§9/§10, stato_progetto, memoria).

**Elementi del diff esaminati**
- `modules/telegram/bot.py:1350`: rilettura a voce solo per la lista bianca (`firmabile_a_voce`). Rischio esaminato: che un `in_sottofondo` messo in attesa di firma da un turno a voce si possa firmare a voce. Esito **ok**: `FIRMABILI_A_VOCE` contiene solo `avvisa_operatore` (modules/gate/gate.py:899), quindi resta «azione delicata» (modules/telegram/bot.py:1354) e il secondo controllo a modules/telegram/bot.py:1435 regge.
- `modules/telegram/bot.py:1406`: nuovo ritorno anticipato della #495 quando non ci sono firma né richieste. Rischio esaminato: che un «Procedi» con un `in_sottofondo` in coda finisca al modello. Esito **ok**: con richieste in attesa non si esce, risponde «usa i bottoni» e la richiesta resta pending. Lo prova tests/test_unit_telegram_voce.py:996 (`in_sottofondo` nel parametrize delle azioni fuori lista).
- `modules/telegram/bot.py:1253` (`prendi_di`/`togli_di`, la firma la chiude solo chi l'ha aperta), confrontato con gas.py:6022 e gas.py:6041 (contesto: `_turno_sottofondo`, `accoda(voce=…)`). Rischio esaminato: stato condiviso tra la firma a voce e il flag di sottofondo. Esito **ok sul codice**: `applica_firma` non è toccata dalla #490 e il flag si azzera nel finally a gas.py:6953. Resta un'osservazione di progetto: vedi R-1005R7M-2.
- `tests/test_unit_telegram_voce.py:1089`: il test sulla lista bianca esclude `in_sottofondo`. Esito **ok**.
- File di un solo lato: CLAUDE.md, modules/telegram/bot.py, tests/test_unit_telegram_voce.py e reports/design_cancello.md sono identici byte per byte a MERGE_HEAD e quindi a main 3cd44faf. gas.py, modules/sottofondo/__init__.py, i test di kernel e sottofondo, handoff, ultimo_report e diff_sessione sono identici a HEAD. La roadmap coincide con un `git merge-file` pulito. Memoria e bacheca sono un'unione esatta delle righe dei due lati (indice − HEAD = MERGE_HEAD − base e viceversa); U+2028 3/3.
- Stato: nessun riferimento dei due lati va perso. Gli unici token che spariscono vengono da main (riga #489 riscritta dalla #495) o dalla riga «PR aperte» della #483, ormai mergiata, che non conteneva riserve aperte. Il rinvio della #485 (orfano) resta a reports/stato_progetto.md:167. Ho verificato via API gli SHA #492 = 3004caf0 e #495 = 3cd44faf e il commento issuecomment-7824778790, riassunto in modo fedele.

**Test, rilanciati da me sull'indice esportato**
- Kernel: 1404 PASS, 0 FAIL, rc 0.
- sottofondo + telegram_voce + gate: 1253 passed.
- voice_server/stt/tts/contesto/prova_voci + notte: 806 passed.

**Riserve**
- **R-1005R7M-1 BASSA** (recidiva della lezione #1004, conviene chiuderla prima del commit del merge). Nello stato manca il verdetto del bot sull'head ef046378 della #490 (check delle 23:39:30Z, APPROVATO CON RISERVE):
  - V-1 BASSA = R-995R7-1;
  - V-2 BASSA = default `voce=True` di `accoda`, chiusa nella #491;
  - V-3 COSMETICA nuova: «(in N turni)» a modules/sottofondo/__init__.py:1398 mostra CONTINUAZIONI_TETTO+1 («in 6 turni») se il file `.turni` è alterato, e non limita un intero grande.

  La riga R7 (reports/stato_progetto.md:155) riporta solo la verifica esterna. Mancano anche, ma toccano la #488 e quindi M1: la verifica esterna #488 su a2f52889 (issuecomment-7824689972, ripete V-1/V-2/V-3 già noti) e il bot #488 su 83d16430 (V-1 BASSA: merge 83d16430 senza review registrata; V-2 BASSA: «PR aperte» della #488). Il contenuto di 83d16430 (bot.py e test voce = main) l'ho verificato qui, ma la review sul ramo #488 resta di M1. Con la #492 i finding di tutti i verificatori sull'head decidono il merge autonomo: per questo vanno nello stato.
- **R-1005R7M-2 BASSA** (da scrivere nel testo della decisione 12, reports/stato_progetto.md:104). Il turno a testo del bot non guarda il mittente (modules/telegram/bot.py:1162). I comandi invece sì (`_comandi_dal_mittente`, modules/telegram/bot.py:1195), e la firma a voce ora pure (#495). Quindi, a finestra pulita, un altro membro di un gruppo ammesso o un messaggio inoltrato può avviare `in_sottofondo` senza firma: fino a 31 chiamate al forte e un'ora di durata. Questo comportamento c'era già nella #490, non lo introduce il merge. La V-2 della verifica esterna copre solo il testo incollato o inoltrato dall'operatore.
- **COSMETICHE**:
  - in «PR aperte» manca la #497 (`claude/voce-firme-basse2`, aperta alle 23:59:07Z, tocca bot.py) e l'introduzione (reports/stato_progetto.md:73) elenca le mergiate solo fino alla #485;
  - la V-4 della verifica esterna #490 («CI non conclusa») oggi è superata: unit-suite, handoff-check e verifica-bot sono success su ef046378;
  - la premessa della richiesta («la roadmap non ha più "ElevenLabs a pagamento: non scelto"») è inesatta: la frase resta a reports/roadmap.md:252, ma con la correzione «Oggi però la risposta a voce… la sintetizza ElevenLabs», quindi R-1003R7M-1 è chiusa davvero. Non va ripetuta così nell'handoff.

**Rischi esclusi (non verificati)**
- Comportamento col Telegram vero e col `claude -p` vero sul Mac: non riproducibile qui, i test usano kernel e forte finti.
- Quali chat ammesse ci sono davvero sul Mac (gruppi o solo la chat privata): sta nella configurazione del Mac, che il repo non vede. Da questo dipende quanto pesa R-1005R7M-2.
- Suite web_browser e cassetta: non rilanciate, i file non sono toccati dal merge.
- Mutanti: non eseguiti sul codice della #495, già coperto dalle review #998-#1000 su main. Qui il codice arriva identico byte per byte.

**Nota per il chiamante**
- Ho scritto in coda a /home/user/Gas/.claude/agents/memoria_revisore.md la riga `#1005-R7-merge` e due lezioni (3 righe, solo nel working tree, NON in staging). #1005 è libero su tutti i rami remoti; #1000-#1004 sono già usati da #491, #494, #497 e dal CRM. La salvi tu dopo il merge con `bash scripts/commit_memoria_revisore.sh`.
- Se correggi lo stato per R-1005R7M-1, R-1005R7M-2 o le cosmetiche, il diff staged cambia hash (ora ffb6c42f…). Il marcatore va rigenerato su quel diff secondo il gate.

### Review #1009-R7-merge (merge di origin/main 1ec9cf8e nel ramo della #490, commit dbafa1f3)

Nota fuori dal verdetto: il primo testo di questa review (stesso esito e stesse riserve) aveva una sola citazione `path:riga` di file del diff di sessione e il gate B (`scripts/check_verdetto.py`) lo ha rifiutato; su richiesta il revisore lo ha RIEMESSO con le citazioni del codice della #490 (righe dell'HEAD 4630f835). Qui sotto il verdetto riemesso, incollato com'è; il primo resta nella trascrizione della sessione.

## VERDETTO: APPROVATO CON RISERVE

Riemetto la review #1009-R7-merge con lo stesso esito, le stesse riserve e lo stesso contenuto. Aggiungo solo le citazioni del codice della #490, che è nel diff di sessione (worktree rispetto a origin/main 1ec9cf8e), con le righe dell'HEAD attuale 4630f835. Le citazioni di `modules/voice/server.py` e di `reports/` restano come contesto e le ho controllate a quello stesso HEAD. Non ho modificato nessun file e non ho toccato la memoria.

Il lavoro rivisto è il merge di origin/main 1ec9cf8e (#496, token di sessione del server voce) in `claude/sottofondo-da-telegram` (PR #490, HEAD di allora 70157977, base 83df60eb). Il diff staged era di 6 file, +275/−9, con sha256 5840b8b7: uguale prima e dopo la review, e nessuna voce era rimasta da risolvere.

**Elementi esaminati**
1. `gas.py:6367`: `run_turn` mette `_turno_voce = bool(voce and not effimero)` a partire dal parametro `voce` della firma (`gas.py:6315`). Rischio esaminato: la #496 cambia chi arriva a `run_turn` con `voce=True`. Esito ok. Il server voce passa ancora `kw["voce"] = True` per l'audio (`modules/voice/server.py:1220`, contesto, riga non toccata dalla #496). Un client entrato con un token di sessione segue la stessa strada di chi usa il token lungo. Le due rotte nuove di sessione rispondono prima del kernel (`modules/voice/server.py:1014`, contesto), quindi non aprono un turno e non toccano `_turno_voce`.
2. `gas.py:6041`: `in_sottofondo` chiama `sottofondo.accoda(..., voce=bool(getattr(self, "_turno_voce", False)))`. Rischio esaminato: un compito nato a voce dal server voce dopo il merge. Esito ok: il flag arriva intatto dal punto 1. La strada della firma resta il limite già noto, R-995R7-1, che non cambia con la #496.
3. `modules/sottofondo/__init__.py:1004` e `modules/sottofondo/__init__.py:1040`: `accoda` scrive il campo `"voce"` nel compito. Rischio esaminato: un conflitto con la #496. Esito ok: il file è identico a HEAD e main non lo tocca.
4. `modules/sottofondo/__init__.py:1445`: `da_leggere` salta i compiti con `voce` diverso da True. Lo usa il server voce in `_compiti_finiti` (`modules/voice/server.py:1366`, contesto), che la #496 non tocca. Rischio esaminato: il filtro della #490 perso o aggirato nel server dopo il merge. Esito ok. `tests/test_unit_sottofondo.py:2660` (`test_da_leggere_solo_i_compiti_nati_a_voce`) è nei 513 passed sull'indice esportato. Resta valida la cosmetica R-995R7-2 sul tetto LETTI_MAX, già tracciata.
5. Il server voce, il suo test e `reports/proposta_voce_sicura.md` (toccati solo da main) sono identici a main byte per byte. Handoff, ultimo_report, diff_sessione, bacheca, `gas.py` e sottofondo sono uguali a HEAD. Roadmap e memoria sono un `git merge-file` pulito uguale all'indice; la memoria torna anche come multiinsieme esatto, con U+2028 a 3. Esito ok.
6. Le righe della #496 nello stato, controllate come richiesto. Esito ok: le 4 righe che main aggiunge sono tutte nell'indice.
   - La voce d'intestazione è intatta.
   - La riga «PR aperte» è diventata la riga delle mergiate (`reports/stato_progetto.md:60`). Si perdono solo il nome del ramo, la data del secondo passaggio e il grassetto.
   - Le riserve (`reports/stato_progetto.md:110`) sono identiche a main, salvo «(aperta)» → «(mergiata il 18-12, 1ec9cf8e)».
   - «PR aperte» (`reports/stato_progetto.md:77`) coincide con l'API: #497, #494, #493, #491, #490, #413.
   - Gli SHA e le ore di merge di #492, #495, #488 e #496 sono verificati via API.
7. Wall of Shame: nelle righe aggiunte a `modules/` e `tests/` non c'è slicing della storia né uso di history. Esito ok.

Test sull'indice esportato:
- kernel: 1404 PASS, 0 FAIL, rc 0
- `test_unit_voice_server` + `test_unit_sottofondo`: 513 passed

**Riserve**
- **R-1009R7M-1 BASSA** (lezioni del 2026-12-12 e del 2026-12-14, ricaduta). Il verdetto del bot sull'head finale della #496 (91e76beb, 00:15Z, APPROVATO CON RISERVE) è arrivato dopo l'ultimo commit della PR e non è né su main né nell'indice. Contiene:
  - V-1 BASSA: chiudere una sola sessione cancella il token (`modules/voice/server.py:987`, contesto). È un quarto caso di R-999S-2 che non è scritto.
  - V-4 COSMETICA: `_check_auth` azzera lo stato solo dopo il controllo dell'header (`modules/voice/server.py:845`, contesto).

  Le due voci vanno aggiunte alla riga delle riserve della #496.
- **R-1009R7M-2 BASSA** (lezioni #1004 e #1006, ricaduta). Al fine-task vanno messi nello stato i verdetti arrivati su 70157977:
  - Bot: V-1 = R-995R7-1; V-2 COSMETICA, la descrizione della PR è ferma alla #488.
  - Verifica esterna (issuecomment-7825580065):
    - **V-1 MEDIA**: la decisione 12 va confermata dall'operatore prima del merge. Con questa MEDIA aperta il merge autonomo esteso non vale: serve il «mergia» dell'operatore.
    - V-2: chiusa, la unit-suite è success dalle 00:27Z.
    - V-3 COSMETICA: `modules/gate/gate.py:73`, contesto.
- **COSMETICA**: la scelta delle 12 ore della #496, delegata a M1, sta solo nella riga delle mergiate, non tra le «Decisioni» come la 12. Il buco c'è già su main.
- **COSMETICA**: «Da fare sul Mac» non nomina la #496. Il pull e il riavvio del server voce non sono urgenti, perché con i client di oggi non cambia niente. Il riepilogo finale deve comunque dire `git pull`.

**Rischi esclusi**
- Il comportamento reale sul Mac (server voce coi client veri, proxy della pagina, sospensione con `time.monotonic`): non si può riprodurre qui.
- I mutanti della #496: non li ho rifatti, perché il codice è byte per byte quello revisionato in #998 e #999-S.
- Le suite gate, telegram_voce e notte: non rilanciate, perché quei file sono identici a HEAD o a main e nessuno dei due lati li tocca.

Il testo sopra sostituisce quello di prima, che il gate B aveva rifiutato. La riga della memoria resta quella già salvata: `#1009-R7-merge`, commit 4630f835.

### Review #1005-R7-merge (merge della #490 a ef046378 nel ramo della #491, commit 62709c8d)

## VERDETTO: APPROVATO CON RISERVE

Review #1005-R7-merge. È il merge in corso di `claude/sottofondo-da-telegram` (PR #490, ef046378) dentro `claude/prova-m1-robustezza` (PR #491, HEAD a443e1ca, base comune 4940abc0).
- Diff staged: 12 file, +960/−96, sha256 da0e940cce9b…, uguale prima e dopo la review.
- Indice = working tree.
- Nessuna voce rimasta da risolvere.

Letture obbligatorie fatte: CLAUDE.md (sez. 5, 8, 9, 10), `reports/stato_progetto.md`, la coda di `.claude/agents/memoria_revisore.md` con le lezioni sui merge #993, #1003 e #1004.

**Origine di ogni file del merge (controllo meccanico)**
- `modules/memory/store.py`, `modules/telegram/bot.py`, `tests/conftest.py`, `tests/test_unit_telegram_voce.py`, `reports/design_cancello.md`: identici byte per byte a MERGE_HEAD (cambiati solo dalla #490 e da main).
- `modules/sottofondo/__init__.py`, `tests/test_unit_sottofondo.py`, `reports/prova_m1/fonti_esempio.csv`, `reports/handoff.md`, `reports/ultimo_report.md`, `reports/diff_sessione.md`: identici a HEAD (cambiati solo dal ramo, o tenuti dal ramo per la regola 3).
- `gas.py`, `modules/gate/gate.py`, `reports/roadmap.md`, `tests/test_unit_kernel.py`: `git merge-file` a tre vie esce pulito (rc 0) ed è byte per byte uguale all'indice.

**Elementi del diff esaminati**
- `gas.py:112` — le lezioni di main (#483, `_VIA_DALLA_RIGA_LEZIONE` con Cn) arrivano nel ramo. Rischio esaminato: contatto con il codice della #491 (`prova_m1` e `_esegui_compito_prova`, nel blocco aggiunto a `gas.py:6955` e seguenti). Main tocca le righe 31-140, la #491 il blocco dopo `run_turn` e `main()`, nessun simbolo in comune. — **ok**
- `gas.py:6040` e `gas.py:7034` — gli unici chiamanti di `accoda` nel codice dopo il merge. Il primo passa `voce` esplicito (da `_turno_voce`), il secondo `voce=False`. Rischio esaminato: il nuovo default `voce=False` di `accoda` (in `modules/sottofondo/__init__.py:1044`, contesto) contro i chiamanti di main #489. La #489 non chiama `accoda`. `modules/telegram/bot.py:1317` usa solo `firmabile_a_voce`. — **ok**
- Mutante «default `voce=True`» sull'indice esportato: ucciso da `test_accoda_segna_il_canale` (1 FAIL, 397 passed). Prova in più per il punto `accoda`. — **ok**
- `modules/gate/gate.py:73` (commento della #491, «offerto nei turni dell'operatore») e `modules/gate/gate.py:900` (`FIRMABILI_A_VOCE = {"avvisa_operatore"}` di main). Rischio esaminato: incoerenza tra i due pezzi sulla firma di `in_sottofondo`. `in_sottofondo` resta fuori dalla lista bianca delle firme a voce, e il commento di main a `modules/gate/gate.py:896` ne spiega il motivo. Coerente con la nota «le azioni verso l'esterno vanno da sole alla firma» di NOTA_AUTONOMIA. — **ok**
- `tests/test_unit_kernel.py:13216` (T105g2 della #491), `tests/test_unit_kernel.py:16406` (T127a, firme a voce di main), `tests/test_unit_kernel.py:16462` (T129a, blocco R7). Rischio esaminato: blocchi doppi o ID in conflitto dopo l'unione automatica.
  - I tre blocchi sono uno per tipo.
  - Le variabili `_k105g2`, `_ev105g2` e `_res105g2` sono uniche e restano dentro il try di T105.
  - Gli ID doppi «storici» sono gli stessi 155 di MERGE_HEAD: nessuno nuovo.
  - I check passano da 1405 su MERGE_HEAD a 1406 nell'indice: +1, cioè T105g2. — **ok**
- `reports/stato_progetto.md:155` — riga R7 delle riserve. È la versione della #490 (bot e verifica esterna su 4940abc0, «T127a (ora T129a)»), con dentro il pezzo #491 copiato byte per byte da HEAD: 1782 caratteri, uguali. La riga «#993-R7-merge» compare una volta sola. Il testo della #491 per la verifica esterna #490 perde solo «V-4 COSMETICA». Nel commento integrale, letto via API, V-4 è solo una conferma senza contenuto: nessuna perdita. — **ok**
- `reports/stato_progetto.md:102` (decisione 11 con la frase sul sollecito) e `reports/stato_progetto.md:74` («#491 sulla #490 riallineata»). La decisione 12 è presente. — **ok**
- `reports/bacheca.md:23` — unione corretta: la riga di MERGE_HEAD con «ora T129» più l'aggiunta della #491 su `voce=False` e «lavori da solo». — **ok** (una cosmetica sotto)
- `.claude/agents/memoria_revisore.md`: indice = HEAD + (MERGE_HEAD − base) come multiinsieme esatto. Le righe di base restano intatte e in ordine. U+2028 3 su tutti e quattro i lati. — **ok**

**Test sull'indice esportato (copia con git add, quindi niente falso T79a)**
- `tests/test_unit_kernel.py`: 1405 PASS, 0 FAIL, rc 0.
- sottofondo + telegram_voce + gate: 1252 passed.
- Tutte le altre suite: 3686 passed e 2 skipped fino a `test_unit_web_browser.py`, che fallisce perché qui bwrap non c'è (file non toccati).

**Riserve**
- **R-1005R7M-1 BASSA.** Durante il merge main si è mossa: `git ls-remote` dice main = 3cd44faf, con #492 e #495 mergiate. La #488 è già a 83d16430, riallineata a 3cd44faf. Le PR aperte via REST sono: #496, #494, #493, #491, #490, #488, #413.
  - Lo stato a `reports/stato_progetto.md:74` e dintorni dà ancora #492 e #495 aperte e la #488 «riallineata a main 57bb9871».
  - Da correggere al fine-task: #492 e #495 tra le mergiate con lo SHA; #488 a 3cd44faf.
  - La catena #490 → #491 andrà riallineata di nuovo. La #495 tocca `modules/telegram/bot.py` e `tests/test_unit_telegram_voce.py`, che qui sono la versione di main 57bb9871.
  - Non blocca questo merge, che è coerente con ef046378.
- **COSMETICA.** Il blocco R7 si chiama ancora T127 nei report tenuti per la regola 3: `reports/handoff.md:92`, `reports/handoff.md:154`, `reports/diff_sessione.md:11` (lo hai già segnalato). Nei verdetti incollati integralmente (#991/#992) i nomi e le righe di `tests/test_unit_kernel.py` restano storici: aggiungi una nota fuori dal verdetto, non modificarli.
- **COSMETICA** (viene da HEAD). A `reports/stato_progetto.md:229` manca la «e» prima di «`in_sottofondo` da Telegram». Il punto (b) dice «dopo il merge di #488 e #490», mentre `reports/stato_progetto.md:209` dice «#488, #490 e #491».
- **COSMETICA** (viene da MERGE_HEAD). La frase a `reports/bacheca.md:23` «aggiungono il blocco del segnale in coda, ora T129 a `tests/test_unit_kernel.py`» è zoppa.

**Rischio escluso esplicitamente**
- Non ho rifatto i mutanti della #491 (NOTA_AUTONOMIA, sollecito, Ctrl-C): codice identico a HEAD, già coperto dalle review #998, #999 e #1000-R7. Ho provato solo il mutante legato al punto d'interazione chiesto (default di `accoda`).
- Non ho verificato la prova M1 dal vero (forte vero, Telegram, Mac) né le suite web (bwrap assente qui).
- Non ho verificato la compatibilità con le modifiche della #495 a `bot.py`: arrivano solo col prossimo riallineamento.

**Memoria del revisore**
- Ho aggiunto in coda a `/home/user/Gas/.claude/agents/memoria_revisore.md`, solo nel working tree, la riga contatore `#1005-R7-merge — 2026-12-17 — APPROVATO CON RISERVE — …` e una lezione: in una catena impilata controllare con ls-remote main e la madre prima del verdetto.
- #1005 è libero: il numero più alto sui rami remoti è #1004.
- Non ho lanciato `scripts/commit_memoria_revisore.sh`: con il merge in corso git rifiuta il commit parziale. La riga va salvata da te dopo il merge, come concordato.
- Il diff staged resta da0e940c: la riga non è in staging, quindi il marcatore di `segna_review_ok.sh` corrisponde a questa review.

File rilevanti:
- /home/user/Gas/reports/stato_progetto.md
- /home/user/Gas/reports/bacheca.md
- /home/user/Gas/.claude/agents/memoria_revisore.md
- /home/user/Gas/gas.py
- /home/user/Gas/modules/gate/gate.py
- /home/user/Gas/tests/test_unit_kernel.py

### Review #1007-R7-merge (merge della #490 a 70157977 nel ramo della #491, commit 2afa4288)

## VERDETTO: APPROVATO CON RISERVE

Review #1007-R7-merge. È il merge in corso di `claude/sottofondo-da-telegram` (PR #490, 70157977) in `claude/prova-m1-robustezza` (PR #491, HEAD 90cac976), con base ef046378.
- Diff staged: 8 file, +183/−49. Lo sha256 del diff staged è 5785b71a… sia prima sia dopo la review; indice uguale al working tree, nessuna voce non risolta.
- Con ls-remote alle 00:2x UTC main era ancora 83df60eb e la #490 ancora 70157977.
- Letture fatte: CLAUDE.md (sez. 5, 8, 10), `reports/stato_progetto.md` e `.claude/agents/memoria_revisore.md`, comprese le lezioni #1004 e #1006 sulle catene impilate.

**Elementi del diff esaminati**
- `modules/telegram/bot.py:1401`: con la #495 la firma a voce si prende solo per mittente (`prendi_di`). Rischio esaminato: un compito in sottofondo della #491 accoda richieste nello stesso DB. Esito: ok.
- `modules/telegram/bot.py:1342`: la rilettura parte solo se `nuove == {id}`. Ho fatto una sonda: una richiesta del sottofondo accodata durante il turno vocale porta a «solo bottoni (richiesta non verificabile)», e il «Procedi» successivo rimanda ai bottoni senza firmare nulla. Esito: ok, lato prudente.
- `modules/telegram/bot.py:1406`: ritorno anticipato quando non c'è firma né richieste. Seconda sonda: una richiesta del sottofondo arrivata dopo la rilettura non viene firmata dal «Procedi», che firma solo quella riletta; l'altra resta pending. Esito: ok.
- `modules/telegram/bot.py:1452`: il ripiego dopo `resolve_approval` non manda mai il «Procedi» al modello. Esito: ok.
- Nessun contatto con le funzioni di bot.py che usano sottofondo e gas.py (`rendi_visibili`, `tronca_visibile`, `invia_notifica`): la #495 non le cambia. Contesto: il comando `prova-m1` avvia il figlio con il token Telegram vuoto (`gas.py:6967`) e accoda con `voce=False` (`gas.py:7034`); sono la sua cartella e il suo DB, il bot non li vede. Esito: ok.
- `tests/test_unit_telegram_voce.py:996`: `in_sottofondo` è fuori dalla lista bianca e si firma solo coi bottoni. Esito: ok.
- CLAUDE.md, bot.py, test voce e design_cancello sono identici byte per byte a MERGE_HEAD e a main; dal lato #491 sono uguali alla base. Esito: ok.
- `reports/roadmap.md:234`: è il risultato di un `git merge-file` pulito, uguale all'indice. Esito: ok.
- `.claude/agents/memoria_revisore.md:2417`: l'unione è esatta come multiinsieme (indice − HEAD = MERGE_HEAD − base e viceversa), con 3 caratteri U+2028 da entrambi i lati. Esito: ok.
- `reports/bacheca.md:23`: la riga #492 del lato #490 più `reports/bacheca.md:24` nella versione della #491; nessuna riga di main persa. Esito: ok.
- `reports/stato_progetto.md:76`, `reports/stato_progetto.md:104`, `reports/stato_progetto.md:105` e `reports/stato_progetto.md:156`:
  - le righe scritte a mano sono solo 3: intestazione, «PR aperte» e riga R7, quest'ultima unione esatta dei due lati;
  - la decisione 11 è quella della #491, la 12 quella della #490;
  - nessuna riga di main tenuta dalla #490 è andata persa;
  - «PR aperte» coincide con l'API (REST) alle 00:16Z: #497, #496, #494, #493, #491, #490, #413.
  - Esito: ok.

**Test sull'indice esportato**
- Kernel: 1405 PASS, 0 FAIL, rc 0.
- sottofondo + telegram_voce + gate: 1272 passed.
- voice server/contesto/stt/tts/prova_voci + notte + cassetta: 1033 passed.

**Riserve**
- **R-1007R7M-1 MEDIA** (stessa svista già segnata nelle review #1004 e #1006; solo report, da sistemare nel fine-task prima del push):
  - Bot sull'head della #491 (a443e1ca), APPROVATO CON RISERVE: V-1 BASSA, il sollecito non dice gli strumenti già usati né le firme già chieste; V-2 COSMETICA, criterio RIUSCITA debole.
  - Verifica esterna su a443e1ca (issuecomment-7821960153): V-1 MEDIA, falsa «RIUSCITA» con contatti inventati; V-2 BASSA, R-998R7-5 dichiarata chiusa troppo presto; V-3 BASSA, `_ferma` senza SIGKILL.
  - Nessuno di questi verdetti è nello stato della #491: stanno solo nel ramo della #494.
  - In più `reports/stato_progetto.md:210` dice di fare la prova sul Mac «dopo il merge di #488, #490 e #491», mentre la #494 dice «dopo questa PR». Se la #491 arriva su main prima della #494, l'operatore riceve un'istruzione che può dare un falso «RIUSCITA».
  - Correzione: aggiungere i due verdetti alla riga R7 (`reports/stato_progetto.md:156`) e scrivere «dopo #491 e #494» nella voce di `reports/stato_progetto.md:210`.
- **COSMETICHE**:
  - `reports/stato_progetto.md:230`: dice «dopo il merge di #488 e #490», ma la #488 è già mergiata e mancano #491 e #494.
  - `reports/roadmap.md:29`: dice «fetta 6 in PR #488 e #490», ma la #488 è mergiata.
  - L'intestazione dello stato ha le date fuori ordine (18 → 17 → 18 → 17).
  - L'introduzione di «PR aperte» è ferma al «17-12 sera».

**Rischi esplicitamente esclusi**
- Bot e CI sull'head della #490 (70157977) erano ancora in corso alle 00:16Z, quindi non li ho letti: vanno letti prima del fine-task (lezione #1006).
- Non ho ri-revisionato il codice della #495: è identico a main e già esaminato nelle review #998-VOCE → #1000-VOCE.
- Comportamento sul Mac e con la trascrizione vera di Groq non verificabile qui.
- Suite web_browser non eseguita (manca bwrap; file non toccati).

**Memoria del revisore**
- Ho aggiunto in coda a `/home/user/Gas/.claude/agents/memoria_revisore.md`, NON in staging, la riga `#1007-R7-merge — 2026-12-18 — APPROVATO CON RISERVE — …` e una lezione: i finding sull'head della figlia possono stare solo nel ramo della nipote; cercare l'issuecomment-N nello stato della figlia.
- Non ho lanciato `scripts/commit_memoria_revisore.sh`, come mi hai chiesto: con il merge in corso un `git commit -o` non si può fare. Lancialo tu dopo il commit del merge.
- Lo sha256 del diff staged resta 5785b71a…, quindi `segna_review_ok.sh` vale sul diff revisionato.

### Review #1008-R7-merge (merge della #491 a 726ad52d in questo ramo, con V-1/V-2/V-3 della verifica esterna #494, commit 8bbf9ebf)

## VERDETTO: APPROVATO CON RISERVE

Review #1008-R7-merge. Oggetto: il merge in corso di `claude/prova-m1-robustezza` (PR #491, 726ad52d) in `claude/rubrica-campi-puliti` (PR #494, HEAD 1eabb704, base a443e1ca), con dentro le correzioni V-1, V-2 e V-3 della verifica esterna #494. Lo sha256 del diff staged è 47ae5f7a, uguale prima e dopo la review. Indice e working tree coincidono e non ci sono voci non risolte. Ho fatto le letture obbligatorie: CLAUDE.md §5, §8 e §10, lo stato del progetto e la memoria (lezioni #1003-#1007).

**Merge verificato file per file (3 vie su a443e1ca)**
- CLAUDE.md, `modules/gate/gate.py`, `modules/memory/store.py`, `modules/telegram/bot.py`, `tests/conftest.py`, test della voce, `design_cancello` e bacheca sono uguali byte per byte alla #491. La #494 non li aveva toccati.
- La roadmap è il merge-file pulito.
- handoff, ultimo_report e diff_sessione sono uguali a HEAD (regola 3).
- La memoria è l'unione esatta dei due lati (conteggio riga per riga), con 3 U+2028.
- gas.py e i test del kernel e del sottofondo sono il merge-file pulito più i soli blocchi delle correzioni.

**Elementi del diff esaminati**
- `gas.py:5859` — `_carattere_vietato_lezione(c, testo[i - 1] if i else "")`, la stessa forma di `modules/memory/store.py:1730` (contesto: la funzione è a `modules/memory/store.py:117`). Rischio esaminato: la fonte unica è usata solo a metà, oppure il selettore di emoji si comporta diversamente dalle lezioni. 14 sonde danno lo stesso esito di rubrica e lezioni: accettati «⚠️», «Palestra 💪\ufe0f», NBSP, U+3000 e U+1D159 (quest'ultimo è una BASSA nota della #483); rifiutati «1️⃣», «‼️», selettore in testa, selettore dopo una lettera, doppio selettore, U+E0001, U+00AD, U+2800 e U+0378. Selettore dopo «\n» nelle note: rifiutato. — ok
- `gas.py:5920` — `imposta_stato_contatto` ora controlla solo `prossima_azione`. Rischio: il mutante che rimette `chiave` nel controllo. Lo uccide T128g (`tests/test_unit_kernel.py:16639`). Il comportamento sulla chiave torna quello di main prima della #494: la chiave sporca arriva al modello solo nel risultato dello strumento e non si scrive. — ok
- `gas.py:7146` — conta i clienti come righe distinte. Contesto collegato: `elif` a `gas.py:7168`, `setdefault` a `gas.py:7217`, `_riga_dal_file` a `gas.py:7225`. Rischio: contare i contatti invece dei clienti, o sbagliare la riga 0. Mutanti uccisi: `len(buoni)`, setdefault trasformato in assegnazione, `bool(riga)` (che fa saltare la riga 0), `elif` tolto, ricerca solo per telefono. `fonti_esempio.csv` ha 12 righe con recapiti distinti, quindi la prova può ancora riuscire. — ok
- `tests/test_unit_kernel.py:16625` — casi di T128f. Rischio: che non distinguano il ritorno al controllo per sola categoria. Il mutante «solo categoria» è ucciso da U+3164, U+2800, U+115F e dal selettore dopo una lettera. U+2065 invece non lo distingue: dopo la #483 Cn è già nelle categorie. — riserva cosmetica
- `tests/test_unit_sottofondo.py:3151` e `tests/test_unit_sottofondo.py:3177` — 10 contatti da 4 righe danno «NON RIUSCITA … 4 su 10»; un telefono ripetuto viene assegnato alla prima riga. — ok
- `reports/stato_progetto.md:157` — la riga R7 è la versione della #491 più i pezzi della #494. Nessuna riga persa, salvo le voci vecchie della #494 già assorbite nella voce unica di «PR aperte». — riserva R-1008R7M-1

**Test sull'indice esportato**
- Kernel: 1413 PASS, 0 FAIL, rc 0. Va lanciato con `HF_HUB_OFFLINE=1`: senza, il download del modello di embedding resta appeso al proxy.
- Sottofondo da solo: 281 passed.
- Sottofondo + telegram_voce + gate: 1282 passed.

**Mutanti: 10 provati, 8 uccisi, 2 vivi** (dettaglio nelle cosmetiche)
- Uccisi: solo categoria (T128f); senza carattere precedente (T128d, «Palestra 💪\ufe0f»); chiave rimessa nel controllo (T128g); più i 5 del conteggio dei clienti.
- Vivo: «`testo[i - 1]` senza `if i`».
- Vivo: «riga del testo libero sempre 0».

**Riserve**
- **R-1008R7M-1 BASSA** (recidiva delle lezioni #1004, #1006 e #1007; da sistemare al fine-task). Nello stato mancano tre verdetti:
  - la verifica esterna #494 su 1eabb704 per intero (issuecomment-7823128775). Ci sono solo l'intestazione e la V-1 dentro la riga R7; mancano V-2 e V-3 chiuse e la V-4 COSMETICA (CI dell'handoff, da fare al fine-task);
  - il bot su 1eabb704 (failure, stessi finding);
  - il bot su 726ad52d, failure alle 00:31:58Z, arrivato mentre il merge veniva preparato: V-1 MEDIA = la V-1 della verifica esterna su a443e1ca, chiusa solo nella #494; V-2 BASSA SIGKILL, chiusa nella #494; V-3 BASSA = R-1000R7-1, ancora aperta; V-4 COSMETICA nuova: la «domanda nella risposta finale» si riconosce solo dal «?» e il sollecito non scatta sull'ultimo passo, va dichiarato tra i limiti.

  Conseguenza: `verifica-bot` è failure definitivo sull'head della #491, che quindi così non si può mergiare. La #494 ha base main e contiene la #491: la strada di merge della catena la decidono il coordinatore o l'operatore.
- **R-1008R7M-2 BASSA** (lezione #1005). Durante la review main è passata a 1ec9cf8e: la #496 è stata mergiata alle 00:33:13Z. Effetti:
  - `reports/stato_progetto.md:80` dà ancora la #496 come aperta;
  - la catena #490, #491, #494 va riallineata di nuovo. La #496 tocca `modules/voice/server.py` e il suo test (nessun contatto col codice della catena), ma anche stato, roadmap, memoria e log di sessione;
  - la #494 risulta `mergeable=false`.
- **COSMETICHE**:
  - la #483 compare due volte tra le mergiate (`reports/stato_progetto.md:53` e `reports/stato_progetto.md:55`); la prima dice ancora «stesse categorie», mentre ora la rubrica usa la stessa funzione delle lezioni;
  - l'etichetta di T128f su U+2065: rispetto al codice dopo il merge, il caso non aggiunge niente;
  - mutante vivo «senza `if i`»: «\ufe0f…💪» verrebbe accettato. Manca un caso «selettore in testa, emoji in fondo»;
  - mutante vivo «riga del testo libero = 0»: manca un test sui clienti con recapiti scritti solo nel testo libero;
  - la voce prova M1 in «Da fare sul Mac» (`reports/stato_progetto.md:211`) non dice «non chiudere il terminale durante la prova» (R-1000R7-1, raccomandazione del bot su 726ad52d).

**Rischi esclusi** (cosa NON ho verificato e perché)
- `prova-m1` col forte vero sul Mac e la reazione del forte vero al rifiuto dei campi: qui c'è solo il forte finto.
- Le suite voice server, notte e cassetta: file identici alla #491 o a main e non toccati dalla #494, quindi non rieseguite.
- Il prossimo riallineamento con main 1ec9cf8e: non costruito.
- La CI unit-suite su 726ad52d: era ancora in corso alle 00:33Z.

**Memoria**
- Ho scritto in coda a `/home/user/Gas/.claude/agents/memoria_revisore.md` la riga #1008-R7-merge e 2 lezioni (HF_HUB_OFFLINE nella suite; mutante «senza guardia `if i`»). Il numero #1008 è libero su tutti i rami remoti.
- Le ho scritte solo nel working tree, non in staging: lo sha256 del diff staged resta 47ae5f7a. Non ho lanciato `commit_memoria_revisore.sh` perché il merge è in corso: lo lanci tu dopo il commit del merge, come mi hai chiesto.

File di appoggio nello scratchpad: `/tmp/claude-0/s/503663808920/scratchpad/kernel_idx.log` (kernel sull'indice) e `/tmp/claude-0/s/503663808920/scratchpad/km_a.log` … `/tmp/claude-0/s/503663808920/scratchpad/km_d.log` (i 4 mutanti del kernel).

### Review #1010-R7 (primo giro sulla patch del mittente, BOCCIATO; commit 16854cc2)

## VERDETTO: BOCCIATO

Diff esaminato: lo staged di `claude/rubrica-campi-puliti` sopra d620b1ea. Sono 5 file, +204/−15, sha256 adf90fa7e8e3ac4b, identico prima e dopo la review; l'indice coincide con il working tree. Prima della review ho letto CLAUDE.md, `reports/stato_progetto.md` e la memoria. Nel diff non ci sono né slicing della history né output simulati di tool, e il cap di 10 iterazioni e `_get_window` restano intatti.

**Motivo bloccante, R-1010R7-1: la CI va rossa.** Falliscono due test che stanno fuori dal diff, `tests/test_unit_notte.py:2376` e `tests/test_unit_notte.py:2482` (test di `/forte` da Telegram). I loro kernel finti registrano i kwargs del turno, e ora il bot aggiunge sempre `mittente_operatore`, che vale False sui loro messaggi perché non hanno `from`. La suite notte fa parte della unit-suite di `ci.yml`, che lavora con `pipefail`. Riprodotto sull'indice esportato e anche nel repo vero. Su HEAD invece passano.
- Correzione: aggiornare i due assert. Diventano `("analizza i lead", {"cervello": "forte", "mittente_operatore": False})` e `("ciao", {"mittente_operatore": False})`, e lo stesso a :2482.
- Il diff cambia, quindi serve un nuovo giro di review. Può essere un giro sul solo delta, perché il resto è già controllato qui sotto.

**Citazioni (file del diff e contesto)**
- `gas.py:6809`: in_sottofondo di classe UNCERTAIN senza `_turno_dal_operatore` diventa IRREVERSIBLE. Rischio esaminato: che il controllo si possa aggirare. Esito ok.
  - Il controllo arriva dopo `_sottofondo_fuori`, quindi notte, sottofondo ed effimero sono negati prima.
  - Con la firma il compito parte. `applica_firma` riclassifica in modo statico come UNCERTAIN (non DENY) e chiama `execute_tool_call(firmata=True)` (`gas.py:4637`), che finisce in `_in_sottofondo(firmata=True)` (`gas.py:6291`), dove `_turno_dal_operatore` non conta.
  - I bottoni richiedono un from.id ammesso.
  - in_sottofondo non è in FIRMABILI_A_VOCE.
- `gas.py:6433` e `gas.py:7025`: il segno si mette all'inizio del turno e si toglie nel finally. Rischio: che resti attivo tra un turno e l'altro. Esito ok: i mutanti «sempre True» e «reset tolto» vengono uccisi da T105g3 e T105g4.
- `modules/telegram/bot.py:1057`, `modules/telegram/bot.py:1523`, `modules/telegram/bot.py:1168`: il turno a testo, quello vocale e la normalizzazione usano lo stesso controllo dei comandi (`modules/telegram/bot.py:1204`). Esito ok. Sonde fatte:
  - un `edited_message` dell'operatore vale True: solo l'autore può modificare un messaggio, quindi non è un modo per aggirare il controllo;
  - un vocale passa solo da un messaggio nuovo;
  - in un gruppo dove `allowed` contiene solo l'ID del gruppo il valore è False, che è il lato prudente.
- `gas.py:6376`: default True nel kernel. Rischio: aprire un varco. Esito: **riserva** (sotto). Ho controllato tutti i chiamanti di run_turn, e oggi non c'è nessun varco:
  - bot: passa sempre il valore esplicito;
  - server voce: `modules/voice/server.py:1110`, protetto dal token; la #496 su main tocca il server ma non questa chiamata;
  - terminale: `gas.py:8583`;
  - sottofondo, notte e piano effimero: negati prima del controllo.
- `gas.py:7148` e `gas.py:7155`: i gestori dei segnali si installano prima del try e si ripristinano come prima cosa del finally. Rischio: gestori che restano installati, o il Ctrl-C che smette di funzionare. Esito ok: SIGINT non viene toccato, e il mutante «ripristino tolto» viene ucciso. È aperto un caso di nohup, in COSMETICA.
- `gas.py:7166`: il costo a cavallo della mezzanotte. Rischio: sottostima o sovrastima. Esito ok per il conto del giorno nuovo:
  - `_leggi_uso_claude_cli` legge 0.0 se il file è di un giorno passato, quindi se dopo mezzanotte il figlio non spende niente il costo è 0, che è giusto;
  - la parte di ieri non serve più a nessun tetto;
  - restano due letture separate dell'orologio, con una finestra di microsecondi (COSMETICA).
- Test del diff: `tests/test_unit_kernel.py:13232`, `tests/test_unit_sottofondo.py:3192`, `tests/test_unit_sottofondo.py:3228`, `tests/test_unit_telegram_voce.py:462`. Esito ok, tranne quanto detto sui test dei segnali.

**Esecuzioni sull'indice esportato**
- Kernel: 1415 PASS, 0 FAIL, rc 0 (con HF_HUB_OFFLINE=1).
- Sottofondo + telegram_voce + gate + voice server/contesto/tts/stt: 1764 passed.
- Notte + cassetta: 2 FAIL veri, quelli sopra. Altri 2 fallimenti di cassetta dipendono dall'ambiente: sono verdi nel repo vero e anche su HEAD.

**Mutanti: 15 in tutto**
- 12 uccisi: controllo tolto, segno sempre True, reset tolto, default False (uccide T105a/b/d/f), T128f senza `if i`, i due mutanti della mezzanotte, ripristino dei gestori tolto, riga del testo libero = 0, bot sempre True su testo, vocale e `_risposta_del_turno`.
- 2 uccisi solo uccidendo pytest, senza nessuna riga FAILED: gestori non installati (rc 143) e solo SIGTERM (rc 129).
- 1 vivo ma equivalente: la cintura `is True` in `_turno_con_finale`.

**Riserve per il prossimo giro (non bloccanti)**
- R-1010R7-2 BASSA: il default `mittente_operatore=True` sta dal lato non prudente. Un chiamante nuovo che si dimentica il parametro darebbe in_sottofondo senza firma. È lo stesso schema del bot #490 V-1 su `accoda(voce=True)`. Due strade:
  - default False, con True esplicito dal server voce e dal terminale, e aggiornare i T105;
  - oppure dichiararlo come limite nello stato.
- COSMETICA: `gas.py:7077` sovrascrive un SIG_IGN ereditato. Sonda: con SIGHUP ignorato prima (come fa nohup), raise_signal dà KeyboardInterrupt, quindi `nohup … prova-m1` si ferma quando si chiude il terminale. È il lato prudente. Guardia proposta: se `getsignal(s) is SIG_IGN`, non toccare quel segnale.
- COSMETICA: i test dei segnali, se il codice regredisce, uccidono la sessione pytest (recidiva della lezione #1000). Rimedio: nel test, installare prima un gestore sentinella in Python e rimetterlo nel finally.
- COSMETICA:
  - a cavallo della mezzanotte il «Costo» stampato è solo quello del giorno nuovo;
  - un messaggio modificato dall'operatore può avviare in_sottofondo senza firma, mentre `/notte` e `/compito` valgono solo da messaggi nuovi;
  - `tests/test_unit_sottofondo.py:3018` è lunga 106 caratteri.
- Fine-task: nello stato vanno aggiornati la decisione 12 (R-1006R7M-2 chiusa), R-1000R7-1, la VE #491 V-1 BASSA e le cosmetiche del #1008. Main è a 1ec9cf8e (#496), come già scritto in R-1008R7M-2.

**Non verificato**
- Il giro completo bottone → avvio con il bot Telegram vero, controllato solo leggendo `applica_firma` e con T105d: in dev Telegram non è riproducibile.
- Il comportamento di SIGHUP alla chiusura reale di Terminal.app sul Mac: va provato sul Mac.
- I mutanti sul resto del kernel fuori da questo diff.

Riga #1010-R7 e due lezioni aggiunte in coda a `/home/user/Gas/.claude/agents/memoria_revisore.md`. Il file non è in staging, quindi tocca a te committarlo con `bash scripts/commit_memoria_revisore.sh`. Il worktree della #490 non l'ho toccato.

### Review #1011-R7 (secondo giro sul delta, BOCCIATO; commit 16854cc2)

## VERDETTO: BOCCIATO

Review #1011-R7: secondo giro, cioè il delta sulla #1010-R7. Riguarda il diff staged di `/home/user/Gas`, ramo `claude/rubrica-campi-puliti` (PR #494), sopra d620b1ea: 7 file, +262/−22. Lo sha256 del diff staged è 12265320, uguale prima e dopo la review. Per i 7 file indice e working tree coincidono.

Letture obbligatorie fatte: CLAUDE.md (sezioni 5, 8, 9), `reports/stato_progetto.md` (parte attiva e PR aperte), `.claude/agents/memoria_revisore.md` (coda, riga #1010-R7 e le sue lezioni).

**Motivo bloccante, R-1011R7-1 (la CI diventerebbe rossa).** `modules/voice/server.py:1080` ora passa sempre `mittente_operatore=True` a `run_turn`. Con questo cambiano gli argomenti che ricevono i kernel finti delle suite voce, che girano nella unit-suite (passo «voice suite», `.github/workflows/ci.yml:138`). Risultato: **34 test falliti** in tests/test_unit_voice_server.py (20), tests/test_unit_voice_stt.py (5) e tests/test_unit_voice_tts.py (9). Sull'albero di HEAD esportato, senza il diff, le stesse 5 suite danno 527 passed: la regressione viene dal diff. È la stessa classe di errore di R-1010R7-1, stavolta su un altro chiamante. I fallimenti sono di due tipi:
- **Kernel finti a firma fissa.** `tests/test_unit_voice_server.py:46` e `tests/test_unit_voice_tts.py:43` definiscono `def run_turn(self, prompt: str)`. Arriva un TypeError («unexpected keyword argument 'mittente_operatore'»), il server lo intercetta (fail-safe corretto) e risponde 500 dove i test si aspettano 200/503/502.
- **Assert esatti sugli argomenti.** Esempi: `tests/test_unit_voice_server.py:399` si aspetta `{"cervello": "forte"}` e `{}`; `tests/test_unit_voice_stt.py:515` si aspetta l'insieme `{'istruzione_turno', 'voce'}`.
- **Correzione suggerita, solo nei test:**
  - i kernel finti accettano `**kw`;
  - gli assert includono `"mittente_operatore": True`.
  - Il server resta com'è: mettere True nel server è la scelta giusta.
  - Dopo, lanciare tutte le suite che hanno un `def run_turn` finto (`grep -rln "def run_turn" tests/`).

**Elementi del diff esaminati:**
1. `gas.py:6376` — default di `mittente_operatore` passato a False (R-1010R7-2). Rischio esaminato: un canale dell'operatore che perde in_sottofondo senza firma. Ho controllato tutti i chiamanti di `run_turn` fuori dai test:
   - terminale (`gas.py:8588`): True;
   - server voce (`modules/voice/server.py:1080`): True;
   - bot: sempre esplicito;
   - notte (`modules/notte/notte.py:398`), sottofondo (`modules/sottofondo/__init__.py:1360`) e turno effimero (`gas.py:6035`): negati prima dal controllo `_sottofondo_fuori`.
   - Esito: ok.
2. `gas.py:6810` — controllo che porta in_sottofondo da UNCERTAIN alla firma se il messaggio non è dell'operatore; il segno si azzera nel finally (`gas.py:7026`). Rischio: un DENY che diventa firma. No: agisce solo se `_gc == UNCERTAIN`. Coperto da T105g3 (default, va alla firma) e T105g4 (True esplicito, parte); kernel 1415 PASS 0 FAIL. Esito: ok.
3. `gas.py:7084` — guardia: un segnale già ignorato (SIG_IGN, il caso di `nohup`) non viene toccato. Rischio: con nohup, chiudere il terminale fermerebbe il lavoro. Il mutante «guardia tolta» è ucciso da `tests/test_unit_sottofondo.py:3263`. Esito: ok.
4. `tests/test_unit_sottofondo.py:3229` — test SIGTERM/SIGHUP con la sentinella. Rischio: una regressione che uccide pytest (lezione #1000). Il mutante «gestori non installati» ora dà 2 failed puliti e pytest resta vivo. Esito: ok.
5. `gas.py:7170` — costo a cavallo della mezzanotte. Rischio: test che non distingue dal vecchio codice. `_leggi_uso_claude_cli` usa l'orologio di gas che il test sostituisce, quindi l'inizio vale 0.5; il mutante «mezzanotte ignorata» è ucciso. Esito: ok. Resta la COSMETICA già dichiarata: il costo stampato è solo quello del giorno nuovo.
6. `modules/telegram/bot.py:1058` — `dal_operatore` vale solo per un messaggio nuovo. Il mutante «senza `bool(upd.get("message"))`» è ucciso da `tests/test_unit_telegram_voce.py:471`. Per i vocali il controllo è già a monte: si accettano solo da messaggi nuovi. Esito: ok.
7. `modules/telegram/bot.py:1169` e `modules/telegram/bot.py:1524` — il turno del bot dice sempre il mittente, False se non detto. `tests/test_unit_notte.py:2376` è aggiornato e la suite notte è verde. Esito: ok, R-1010R7-1 chiusa.
8. `modules/voice/server.py:1080` — kw del server con `mittente_operatore: True`. Nel caso «seguito» (parlato della stanza) il turno è effimero, quindi in_sottofondo resta negato. Esito sul codice: ok. Esito sui test: **blocco** (vedi sopra).

**Esecuzioni:**
- Kernel: 1415 PASS, 0 FAIL, rc 0.
- Suite verdi: sottofondo, telegram_voce, gate, notte, manutenzione, cassetta, voce_ascolto.
- Suite voce (server, stt, tts, contesto, prova_voci): 34 failed, 493 passed.
- Mutanti: 4 su 4 uccisi.

**Conflitti col prossimo riallineamento (#490 → #496/#497):** ho fatto una fusione a tre vie in sola lettura (`git merge-file`) dei 7 file del diff. Contro 2316ef00 (#490 riallineata, che contiene la #496) e contro origin/main 6fe062ed (#496 e #497): **0 conflitti testuali**, anche su server.py vicino alla riga 1080. main non aggiunge kernel finti nuovi della voce. I tre assert di telegram_voce di main con `{}` sono gli stessi che il diff già aggiorna.

**Rischi esplicitamente esclusi:**
- Non ho fatto un merge vero del ramo, solo la fusione testuale file per file: il gate blocca anche un commit temporaneo in un worktree e non l'ho aggirato. Quindi le suite non sono state eseguite sull'albero fuso con la #496.
- Comportamento sul Mac (bot vero, server voce col token, prova M1 con nohup reale) non verificato: non riproducibile qui.
- Non ho rifatto i 15 mutanti del giro #1010 sul codice non cambiato nel delta.

**Riserve residue, COSMETICHE già dichiarate:** «Costo» a cavallo della mezzanotte solo del giorno nuovo; due letture separate dell'orologio.

**Memoria:**
- Ho aggiunto in coda a `/home/user/Gas/.claude/agents/memoria_revisore.md`, sotto la #1010-R7, la riga contatore #1011-R7 e una lezione (recidiva su un altro chiamante: lanciare tutte le suite con un `def run_turn` finto).
- Il file NON è in staging: lo sha del diff staged resta 12265320.
- Come mi hai chiesto, NON ho lanciato `scripts/commit_memoria_revisore.sh`: la #1010-R7 e la #1011-R7 restano da committare insieme a te.
- Ho rimosso le mie copie temporanee dalla scratchpad.

**Verdetti precedenti di questa PR, per lo storico:**
- verdetto precedente: «BOCCIATO» (#1010-R7, sha adf90fa7) — chiuso da questo giro per R-1010R7-1/2 e per le cosmetiche indicate.

### Review #1012-R7 (terzo giro sul delta, BOCCIATO; commit 16854cc2)

## VERDETTO: BOCCIATO

Review #1012-R7: terzo giro (solo le modifiche rispetto a #1011-R7) sul diff staged di `/home/user/Gas`, ramo `claude/rubrica-campi-puliti` (PR #494), sopra d620b1ea. Il diff staged è di 10 file, +282/−38, con sha256 87fffa57, identico prima e dopo la review. Rispetto alla versione 12265320 cambiano solo righe aggiunte nei 3 test della voce: il codice è identico byte per byte. Ho letto CLAUDE.md (sezioni 5, 8, 9), `reports/stato_progetto.md` e la memoria del revisore, applicando le lezioni #1010 e #1011: ho cercato con grep tutti i `def run_turn` e i `run_turn =` finti in tests/ e ho lanciato tutte le suite di chi chiama `run_turn`.

**Motivo bloccante, R-1012R7-1.** Il test di sicurezza «senza token il kernel non viene chiamato» è diventato vacuo: resta verde ma non può più fallire.
- È rimasto un kernel finto a firma fissa: `tests/test_unit_voice_server.py:118` è ancora `self.kernel.run_turn = lambda p: called.append(p) or iter([])`.
- Ora il server passa sempre `mittente_operatore=True`. Se per errore chiamasse il kernel, la lambda solleverebbe TypeError prima di `called.append`.
- Quell'errore viene assorbito da `modules/voice/server.py:1131`, che risponde 500, e `called` resta `[]`. Il test passa qualunque cosa faccia il server.
- L'ho provato con un mutante: nel ramo senza «Bearer», `modules/voice/server.py:867` restituisce `True` invece di `False` (il 401 parte, ma il return è stato dimenticato).
  - A HEAD il mutante viene ucciso.
  - Col diff staged più `lambda p, **kw:` viene ucciso.
  - Col diff staged così com'è sopravvive. Nessun altro test lo uccide: voice_server + contesto + tts con il mutante danno 291 passed.
- Il diff sotto review spegne quindi in silenzio l'unica rete di regressione sul controllo d'accesso del server voce (R8).
- La correzione è una riga a `tests/test_unit_voice_server.py:118`:
```
self.kernel.run_turn = lambda p, **kw: called.append(p) or iter([])
```

**Elementi esaminati**
1. `modules/voice/server.py:1080`: i kwargs del turno partono da `{"mittente_operatore": True}`. Rischio esaminato: mutanti che omettono il flag o lo passano `False`. Esito: ok. Il primo è ucciso da 8 test, il secondo da 7; `test_v4` controlla solo l'insieme delle chiavi, quindi non vede il `False`, ed è giusto così. Il codice non cambia in questo giro.
2. `tests/test_unit_voice_server.py:402`: gli assert esatti su `visti` (anche `tests/test_unit_voice_server.py:488` e `tests/test_unit_voice_server.py:507`) ora contengono `"mittente_operatore": True`. Rischio esaminato: perdere forza. Esito: ok, uccidono entrambi i mutanti del server.
3. `tests/test_unit_voice_stt.py:521`: `self.kernel.kw == {"mittente_operatore": True}`, insieme a `tests/test_unit_voice_stt.py:1005`, `tests/test_unit_voice_stt.py:1012` e `tests/test_unit_voice_stt.py:1019`. Gli insiemi di chiavi sono a `tests/test_unit_voice_stt.py:515` e `tests/test_unit_voice_stt.py:535`. Rischio esaminato: un confronto esatto troppo stretto o troppo largo. Esito: ok.
4. `tests/test_unit_voice_server.py:267` (TV6) e `tests/test_unit_voice_server.py:2202` / `tests/test_unit_voice_server.py:2246` (R8): inoltrano `**kw` al kernel originale. Rischio esaminato: kwargs persi nel passaggio. Esito: ok.
5. `tests/test_unit_voice_tts.py:43` e `tests/test_unit_voice_server.py:46`: firma dei kernel finti con `**kw: Any`, e `Any` è importato in entrambi. Esito: ok. Una COSMETICA: `self.kw = kw` a `tests/test_unit_voice_server.py:48` viene scritto ma mai letto.
6. `tests/test_unit_voice_server.py:118`: è il blocco descritto sopra.
7. Contesto, canale del bot: `tests/test_unit_notte.py:1451` ha un finto `run_turn(self, t)` a firma fissa dentro `_handle_update`. Esito: ok. Lì a distinguere sono gli assert su `lanci` e `inviati`, non la chiamata al kernel, quindi il test non è vacuo. Gli altri finti a firma fissa di notte servono il chiamante `modules/notte/notte.py:398`, che `mittente_operatore` non lo passa.

**Test eseguiti sull'indice esportato.** Suite: voice_server, voice_stt, voice_tts, voice_contesto, voice_prova_voci, telegram_voce, voce_ascolto, gate, notte, cassetta, sottofondo, manutenzione, avvisa_operatore, server. Risultato: 2868 passed, 2 skipped, 2 failed. I 2 falliti sono solo d'ambiente: test di cassetta che vogliono `.git`, già noti da #1010, e nel repo vero passano.

**Cosa NON ho verificato**
- Suite del kernel non rilanciata: `gas.py` e `tests/test_unit_kernel.py` sono identici a 12265320, dove a #1011 aveva dato 1415 PASS.
- Il mutante M3 non l'ho fatto girare su stt e prova_voci: lì le richieste sono tutte con token, quindi non arrivano al ramo senza «Bearer».
- Comportamento sul Mac non verificato: non riproducibile qui.
- Le altre suite della CI (web, crm, backup, ecc.) non le ho lanciate: questo giro tocca solo i test della voce.

**Memoria.** Ho aggiunto la riga contatore #1012-R7 e una lezione in coda a `/home/user/Gas/.claude/agents/memoria_revisore.md` (righe 2435-2436), sotto la #1011-R7. Non è in staging e non l'ho committata, come mi hai chiesto: lo script `scripts/commit_memoria_revisore.sh` non l'ho lanciato. Il diff staged resta 87fffa57.

**Per il prossimo giro.** Basta la correzione di una riga a `tests/test_unit_voice_server.py:118`. Poi ri-eseguire `TestTV2NoAuth`: il mutante pronto è in `/tmp/claude-0/s/503663808920/scratchpad/mut1012/M3fix`, e lì il test giusto fallisce come deve.

### Review #1013-R7 (quarto giro sul delta; commit 16854cc2)

## VERDETTO: APPROVATO CON RISERVE

Revisione #1013-R7, quarto giro: controllo solo delle modifiche rispetto a #1012-R7. Ramo `claude/rubrica-campi-puliti` (PR #494), sopra d620b1ea. Il diff in staging (10 file, +283/−39, sha256 7a1791c6) è rimasto uguale prima e dopo la review, e l'indice coincide con il working tree per i 10 file. Ho letto prima, come previsto: CLAUDE.md (in particolare sez. 5, 8 e 10), `reports/stato_progetto.md` (le parti sulla #494 e sulla prova M1) e la coda di `.claude/agents/memoria_revisore.md` con le lezioni #1010–#1012 sui test vacui.

**Cosa è cambiato rispetto a 87fffa57**: ho confrontato le due copie del diff (staged494e.diff e staged494f.diff). Cambia solo `tests/test_unit_voice_server.py`: `lambda p, **kw` in TestTV2NoAuth, e tolto `self.kw = kw`. Il codice di produzione è identico.

**Elementi del diff esaminati**
- `tests/test_unit_voice_server.py:118` — il kernel finto del test «senza autenticazione» ora accetta i parametri extra (`**kw`). Rischio esaminato: test vacuo. Prima, un kernel chiamato per errore dava TypeError prima di registrare la chiamata; l'errore veniva assorbito dal server (risposta 500) e il test passava lo stesso. Ho rifatto il mutante M3 su una copia nuova dell'indice (`/tmp/claude-0/s/503663808920/scratchpad/mut1013/M3`): ora il test lo uccide. Esito: ok, R-1012R7-1 chiusa.
- `tests/test_unit_voice_server.py:120` — il controllo `called == []`. Con M3 fallisce con `['ciao'] == []`. Sull'intera suite voice_server: 1 failed, 248 passed, quindi questo test è l'unico che uccide M3. Rischio esaminato: un solo test a protezione del ramo «401 senza Bearer». Esito: ok, basta. Un secondo test sarebbe più solido, ma non è una riserva.
- `modules/voice/server.py:867` — il `return False` dopo il 401 (`modules/voice/server.py:866`). È il punto mutato in M3 (diventa `return True`). Esito: ok, la mutazione ora viene rilevata.
- `modules/voice/server.py:1080` — il server passa sempre `mittente_operatore=True`. Rischio esaminato: altri kernel finti a firma fissa resi vacui o rotti. Ho cercato con grep le forme `def run_turn(self, prompt)`, `run_turn = lambda x:` e `setattr(...run_turn`. Restano 21 finti solo in `tests/test_unit_notte.py`. Li ho mappati tutti (analisi AST su chi li usa): sono del giro notturno, che non passa il parametro, e nessuno passa da `_handle_update` né dal server voce. Esito: ok.
- `tests/test_unit_voice_server.py:46` — la firma di `_MockKernel.run_turn` con `**kw: Any`; `self.kw` non letto è stato tolto. Esito: ok, la COSMETICA di #1012 è chiusa.
- Contesto, file non toccato da questo giro: `modules/voice/server.py:1131` — il blocco `except` che trasforma l'eccezione del kernel in 500 e che rendeva vacuo il vecchio finto. Esito: comportamento corretto, ed è il motivo per cui serviva il fix.

**Esecuzioni** (sulla copia esportata dell'indice, `/tmp/claude-0/s/503663808920/scratchpad/mut1013/idx`)
- voice_server + voice_stt + voice_tts: 470 passed.
- Mutante M3, solo TV2: 1 failed, 1 passed.
- Mutante M3 su tutta voice_server: 1 failed, 248 passed.

**Riserve (tutte COSMETICHE, portate da #1010-R7, il codice non è cambiato in questo giro; vanno tracciate in `reports/stato_progetto.md`)**
1. «Costo» a cavallo della mezzanotte: conta solo la parte del giorno nuovo, e legge l'orologio due volte separatamente.
2. Il mutante «cintura `is True`» in `_turno_con_finale` resta vivo. È equivalente.

Nota non bloccante: in `tests/test_unit_voice_stt.py` alcune righe di assert modificate superano i 100 caratteri (fino a 156). Il file ne aveva già 59 a HEAD, quindi lo stile è coerente con il file.

**Cosa NON ho verificato e perché**
- Suite del kernel e altre suite (sottofondo, telegram_voce, notte, cassetta, gate, contesto, ecc.) non rilanciate: il loro codice e i loro test sono identici a 87fffa57 (2868 passed a #1012) e, per il kernel, a 12265320 (1415 PASS a #1011).
- Fusione con l'attuale origin/main non rifatta: è stata controllata a #1011 su 6fe062ed, e main può essersi mosso.
- Comportamento sul Mac e con il server voce vero non verificato: non si riproduce in questo ambiente.

**Memoria**: aggiunta in coda a `/home/user/Gas/.claude/agents/memoria_revisore.md` la riga `#1013-R7 — 2026-12-18 — APPROVATO CON RISERVE — … Nessuna lezione nuova.` Non è in staging e non è committata, come mi hai chiesto: non ho lanciato `scripts/commit_memoria_revisore.sh`. Le righe #1010, #1011, #1012 e #1013 sono quindi ancora solo nel working tree e andrebbero perse se la sessione si interrompe: committale presto (con `bash scripts/commit_memoria_revisore.sh` oppure insieme agli altri file).

**Ricordati**: dopo questo verdetto il marcatore va creato con `bash scripts/segna_review_ok.sh` sul diff in staging (sha256 7a1791c6). Le riserve COSMETICHE vanno in `reports/stato_progetto.md`.

### Review #1014-R7-merge (merge della #490 a 2316ef00 in questo ramo, commit 1bbd72b6)

## VERDETTO: APPROVATO CON RISERVE

Review #1014 del merge in corso di `claude/sottofondo-da-telegram` (PR #490, 2316ef00) in `claude/rubrica-campi-puliti` (PR #494, HEAD 0d0fd074, base 70157977). Ho letto prima CLAUDE.md (sezioni 5, 8 e 9), lo stato del progetto (letto a pezzi) e la mia memoria. Fatti controllati: 6 file, +279/−11. Lo sha256 del diff staged comincia con a53c68c8 ed è lo stesso prima e dopo la review. Indice = working tree, 0 voci non risolte, 0 marcatori.

**Fusione meccanica (verificata con gli hash dei delta)**
- In `modules/voice/server.py`, `tests/test_unit_voice_server.py`, `reports/roadmap.md` e nella memoria:
  - indice − MERGE_HEAD = esattamente il delta della #494;
  - indice − HEAD = esattamente il delta della #490.
  Quindi è l'unione esatta dei due lati e non si perde niente.
- `reports/proposta_voce_sicura.md` è uguale a MERGE_HEAD.
- handoff, ultimo_report e diff_sessione sono uguali a HEAD (regola 3).

**Elementi del diff esaminati**
1. `modules/voice/server.py:1203`: i kw del turno `{"mittente_operatore": True}` della #494 sono rimasti dentro la fusione con la #496. Rischio: che il token di sessione apra una seconda strada verso il kernel senza il kw. Esito: ok. L'unica chiamata al kernel resta `modules/voice/server.py:1234`, e il token di sessione nasce dal token lungo, quindi «operatore» è coerente.
2. `modules/voice/server.py:1014`: rotte `/voce/sessione` e `/voce/sessione/chiudi` della #496. Rischio: un turno avviato senza autorizzazione o senza i kw. Esito: ok. Le rotte autorizzano e poi rispondono prima del kernel. `_check_auth` azzera lo stato della richiesta (`modules/voice/server.py:845`) ed è identico a MERGE_HEAD.
3. `tests/test_unit_voice_server.py:46`: `_MockKernel.run_turn(self, prompt, **kw)` della #494. Rischio: test vacui (lezioni #1010-#1012). Esito: ok.
   - I 12 test nuovi della #496 (`tests/test_unit_voice_server.py:2890`) usano solo `_MockKernel()`: nessun finto a firma fissa e nessuna lambda nuova.
   - Il TV2 resta con `**kw` (`tests/test_unit_voice_server.py:118`); tutti gli 11 `def run_turn` e le 3 lambda hanno `**kw`.
   - Prova col mutante a firma fissa sull'indice esportato: 5 dei 12 test della #496 falliscono (`tests/test_unit_voice_server.py:2904`, `tests/test_unit_voice_server.py:2965`, `tests/test_unit_voice_server.py:2974` e altri due), quindi non sono vacui. Gli altri 7 controllano solo l'autenticazione (401/403/429 e tabella delle sessioni) e non dipendono dal kernel.
   - Sull'indice esportato `test_unit_voice_server.py` dà 261 passed.
4. `reports/stato_progetto.md:158` (riga R7, risolta a mano): **riserva** R-1014R7M-1 COSMETICA.
   - Il pezzo nuovo sulla seconda patch ha preso il posto dell'etichetta «Review del merge di main #993-R7-merge», invece di andarle accanto.
   - Il testo ora dice «…cintura `is True` in `_turno_con_finale` equivalente.: due COSMETICHE nei report (R-993R7M-1…»: R-993R7M-1 e R-993R7M-2 restano senza fonte.
   - I pezzi della #490 (verdetti su 70157977, issuecomment-7825580065, #1009) ci sono tutti: confronto frase per frase.
5. `reports/stato_progetto.md:4` (intestazione): **riserva** R-1014R7M-2 COSMETICA. Manca la voce della #494 «2026-12-17 (prova M1, quarta fetta: rubrica pulita e conteggio della prova più stretto, PR #494 impilata sulla #491; #491 con bot e verifica esterna)». Tutte le altre voci di entrambi i lati ci sono.
6. Altre righe risolte a mano: ok.
   - `reports/stato_progetto.md:76`: la versione della #490 contiene già tutto quello della #494.
   - `reports/stato_progetto.md:78`: 726ad52d è nella storia di HEAD, 2316ef00 = MERGE_HEAD.
   - `reports/stato_progetto.md:106`: il testo della decisione 12 corrisponde al codice della #494 (`modules/telegram/bot.py:1524`).
   - Ci sono la riga della #496 tra le mergiate (`reports/stato_progetto.md:61`), tra le riserve (`reports/stato_progetto.md:111`) e in «Da fare sul Mac» (`reports/stato_progetto.md:204`).
   - La riga della roadmap (`reports/roadmap.md:253`) è uguale a quella della #490.

**Note per il fine-task (non bloccanti)**
- Main è già a 7a95201d, con #497, #493, #500, #498 e #499 mergiate. Lo stato dà ancora aperte #493 e #497, e la #498 e la #499 come future: ricontrollare via API.
- «Da fare sul Mac» non dice di riavviare il bot Telegram e il server voce dopo la #494 (la chiusura di R-1006R7M-2 vive nel bot). Il problema c'era già in HEAD, non l'ha portato il merge.
- Al prossimo riallineamento a main ho fatto una prova (merge-tree): il codice si fonde da solo, ma la #497 (inoltri e firma) e la #494 (mittente, vocali inoltrati) toccano la stessa logica in `modules/telegram/bot.py`. Va rivista la semantica, non solo i conflitti.
- I test nuovi di main nella voce (#498, #499) usano solo `_MockKernel()`: la versione con `**kw` della #494 li copre.

**Rischi esclusi**
- Suite del kernel e altre suite non rilanciate da me: vale la tua prova (1415 PASS, 2112 passed). Il merge non tocca codice fuori dai due file della voce, che restano identici a HEAD già approvato in #1013-R7.
- Comportamento sul Mac (launchd, client reali con sessioni) non verificato: non si può riprodurre qui.
- Non ho rivisto la logica della #496 in sé: è già approvata in #998/#999-S e #1009-R7-merge.

**Memoria**
Riga #1014, più una lezione sul confronto frase per frase delle righe risolte a mano, aggiunte in coda a `/home/user/Gas/.claude/agents/memoria_revisore.md` SOLO nel working tree (non in staging, lo staged resta a53c68c8). La committi tu con `bash scripts/commit_memoria_revisore.sh` dopo il merge. Le due COSMETICHE vanno corrette al fine-task, oppure prima del commit: in quel caso lo SHA del diff staged cambia e va rifatto il marcatore della review.

L'indice esportato per le prove è in `/tmp/claude-0/s/503663808920/scratchpad/tree` e si può cancellare.

### Review #1015-R7-merge (merge di origin/main 37ed8587 in questo ramo, commit b94f7eac)

## VERDETTO: APPROVATO CON RISERVE

Review #1015. Oggetto: il merge in corso di origin/main 37ed8587 (#497, #493, #500, #498, #499, #501) in `claude/rubrica-campi-puliti` (PR #494, HEAD eb973a82, base 1ec9cf8e). 13 file, +1418/−111. L'hash sha256 del diff in staging è 72af7520 sia prima sia dopo la review. Indice e working tree coincidono, nessuna voce non risolta, nessun marcatore di conflitto. Il primo giro su 7a95201d (hash 0cdeb9a1) è superato dal rifacimento.

Letture obbligatorie fatte: CLAUDE.md §5, stato_progetto, memoria (lezioni #1010-#1014).

**Struttura del merge (verificata con `git merge-file` per ogni file)**
- Codice e test sono l'unione automatica esatta: il risultato di merge-file coincide con l'indice per `modules/telegram/bot.py`, `modules/voice/server.py`, `tests/test_unit_voice_server.py` e `tests/test_unit_telegram_voce.py`.
- `clients/voice/*`, design_cancello, lavoro_parallelo e proposta_voce_sicura sono uguali a main.
- gas.py, gate, sottofondo e i test kernel/notte/stt/tts sono uguali a HEAD: main non li tocca.
- Memoria e roadmap: unione esatta come multinsieme di righe (U+2028 = 3).
- handoff, ultimo_report e diff_sessione sono uguali a HEAD (regola 3), da riscrivere al fine-task.

**Elementi del diff esaminati**
- `modules/telegram/bot.py:1061` — `dal_operatore` a testo: messaggio nuovo e mittente ammesso non inoltrato. Rischio esaminato: che la #497 (chiusura della firma a voce solo da `_comandi_dal_mittente`, riga 1066) cambi chi vale come operatore. Esito: **ok**. Le due cose sono indipendenti. I mutanti «modificato vale» e «sempre True» vengono uccisi.
- `modules/telegram/bot.py:1556` — vocale: `extra = {"mittente_operatore": comandi_ok is True}`, e `_turno_con_finale` lo passa sempre (`modules/telegram/bot.py:1174`). Rischio: un inoltro o un altro membro che avvia `in_sottofondo` senza firma. Esito: **ok**. Il mutante «sempre True» viene ucciso dal test di `tests/test_unit_telegram_voce.py:483`.
- `modules/telegram/bot.py:1440` — #497: un vocale con `comandi_ok` falso guarda la firma senza prenderla. Rischio: che un «Procedi» inoltrato firmi, o arrivi al turno come operatore. Esito: **ok**.
  - Risponde `_COMANDO_SOLO_TUO` e non apre nessun turno.
  - I mutanti «vede nessuna firma» e «prende la firma» vengono uccisi da `tests/test_unit_telegram_voce.py:1245`.
  - `in_sottofondo` chiesto da chi non è l'operatore diventa IRREVERSIBLE (contesto: `gas.py:6808`) e non è mai firmabile a voce: la lista bianca contiene solo `avvisa_operatore` (contesto: `modules/gate/gate.py:900`). Quindi le firme a voce non cambiano il percorso di `in_sottofondo`.
- `modules/voice/server.py:1258` — `mittente_operatore=True` della #494 sopra le sessioni di #498/#501. Rischio: che un token di sessione valga come operatore senza esserlo. Esito: **ok**. Le sessioni si aprono solo col token lungo. La #501 cambia solo l'uscita dalla memoria piena (`modules/voice/server.py:1016`), senza contatto col turno.
- `tests/test_unit_voice_server.py:47` e `tests/test_unit_voice_server.py:119` — finti di `run_turn` (lezioni #1010-#1012). Esito: **ok**. Tutti i finti del file fuso accettano `**kw`, compresi i test nuovi di #498/#499/#501 (usano `_MockKernel`). Nessun `lambda p:` a firma fissa.
- `reports/stato_progetto.md:65` — riga della #499 tra le mergiate: «riserve in «Riserve aperte»». Esito: **riserva** (R-1015-1, sotto).

**Test (indice esportato)**
- Kernel: 1415 PASS, 0 FAIL, rc 0.
- voice_server, stt, tts, contesto, prova_voci, telegram_voce, voce_ascolto, sottofondo, notte, gate, cassetta: 2819 passed, più 2 fallimenti d'ambiente di cassetta (manca `.git`). Nel repo vero quei 2 passano. Totale 2821, come dichiarato.
- Mutanti su bot.py: 6 uccisi su 8. I 2 vivi stanno su codice fuori dal delta del merge:
  - `mittente if comandi_ok else None` (`modules/telegram/bot.py:1575`): è difesa in profondità, perché la firma richiede comunque `comandi_ok`;
  - la cintura `is True` (`modules/telegram/bot.py:1174`): equivalente, già nota.

**Riserve**
- **R-1015-1 BASSA** (recidiva delle lezioni 2026-12-10 e 2026-12-17, e della regola 3 in bacheca). Con la riga #499 tolta da «PR aperte» spariscono dallo stato R-1008S-3, R-1010S-1, R-1011SM-1, la V-4 della verifica esterna #499 (lock tenuto fino a 10 s) e i verdetti del bot su e0b1b3dc. Inoltre la riga #499 tra le mergiate (`reports/stato_progetto.md:65`) rimanda a «Riserve aperte», dove la #499 non c'è. La riga #501 (`reports/stato_progetto.md:66`) ha perso anche «limiti R-1010S-1, R-1011SM-1, lock e sonda scritti». Correzione al fine-task: una riga «#499 (mergiata il 18-12, 7a95201d), riserve BASSE» in «Riserve aperte», con le riserve che la #501 non chiude.
- **R-1015-2 BASSA**. La #502 (Firme a voce, tocca `modules/telegram/bot.py`) è stata mergiata alle 04:13Z durante la review: main ora è 90134ecf. Questo merge quindi non è più il riallineamento finale, e «PR aperte» (`reports/stato_progetto.md:84`) la dà ancora aperta. Prova in sola lettura sul merge successivo:
  - bot.py e `tests/test_unit_telegram_voce.py` si fondono senza conflitti;
  - telegram_voce + notte col file fuso: 466 passed;
  - la #502 aggiunge `_togli_conferma` e toglie un ramo morto, senza effetto su `dal_operatore` né su `extra`;
  - lo stato avrà 3 conflitti.
  Va rifatto il giro con 90134ecf, con review.
- **COSMETICHE**:
  - in `reports/stato_progetto.md:81` manca la virgola in «#498 (e18f85d8) #499»;
  - nella riga della catena si è perso «da Telegram e terminale» di main (è anche il titolo della #490);
  - 4 voci di storia della catena (#490/#488) tolte dall'intestazione (la decisione 12 resta nelle riserve);
  - persi «secondo passaggio di M1 OK» della #496 e «chiude R-1003R7M-1» della #495;
  - «Pull e riavvii» (`reports/stato_progetto.md:221`) non nomina #498/#501 né `clients/voice/`. I passi voce e ascolto li coprono comunque.
- **Chiuse**: R-1014R7M-1 (etichetta #993-R7-merge rimessa, nessuna frase orfana «.:») e R-1014R7M-2 (voce «quarta fetta» rimessa).

**PR verificate via API**
- Merge confermati: #497 6fe062ed, #493 0cae26ae, #500 254ad878, #498 e18f85d8, #499 7a95201d, #501 37ed8587, #502 90134ecf.
- Aperte ora: #494, #491, #490, #413.

**Rischi esclusi (non verificati)**
- Comportamento sul Mac (launchd, client voce e proxy della pagina veri, bot Telegram dal vivo): non riproducibile qui.
- Suite fuori dal merge (web, hooks, handoff_check, gasmerge, verifica_bot): non lanciate, nessun file loro toccato.
- Della fusione con 90134ecf ho provato solo codice e test Telegram, non i report.
- Fetta di sicurezza: il secondo passaggio spetta a M1. Bot e verifica esterna sull'head non ancora girati.

**Memoria**: la riga #1015 è scritta in `/home/user/Gas/.claude/agents/memoria_revisore.md`, solo nel working tree (stato MM, hash dello staging invariato 72af7520). Non ho lanciato `scripts/commit_memoria_revisore.sh`: durante un merge non si può fare un commit parziale, e la committi tu. Nessuna lezione nuova: sono recidive di lezioni già in memoria.

### Review #1016-R7-merge (merge di origin/main 90134ecf in questo ramo, commit 42c790b1)

## VERDETTO: APPROVATO CON RISERVE

Review #1016: merge in corso di origin/main 90134ecf (porta la #502) in claude/rubrica-campi-puliti (PR #494, HEAD 4b64aeab, base del merge 37ed8587). Diff staged: 5 file, +101/−22. Lo sha256 del diff è 8c81b068 sia prima sia dopo la review, e indice e working tree coincidevano (poi ho aggiunto solo la mia riga alla memoria, fuori dallo staging). Letti CLAUDE.md, stato e memoria.

**Cosa ho provato**
- **Codice unito come da git.** Per bot.py, i test Telegram voce e design_cancello ho rifatto la fusione a tre vie con `git merge-file`: il risultato è identico all'indice. Rispetto a HEAD il diff di bot.py è esattamente quello portato dalla #502.
- **Memoria.** È HEAD più le 4 righe di main, e la differenza è identica a quella di main.
- **Log di sessione.** handoff, ultimo_report e diff_sessione sono rimasti quelli di HEAD (regola 3).
- **Test sull'albero unito, rilanciati da me:**
  - kernel: 1415 PASS, 0 FAIL;
  - telegram_voce + notte + sottofondo + gate: 1605 passed;
  - cassetta + voice_server: 536 passed.
- **Mutanti sull'indice esportato: 6 su 6 uccisi.**
  - 3 sulla #502: niente `_togli_conferma` nel ramo foto; niente `_togli_conferma` nel vocale non capito; tolto il controllo `upd.get("message")`.
  - 2 sulla #494: `extra` del vocale sempre True; `dal_operatore` senza il controllo sul messaggio nuovo.
  - 1 su `prendi_di` senza `comandi_ok`.

**Elementi del diff esaminati**
- `modules/telegram/bot.py:1037` — fa cadere la domanda «sì» per foto, sticker o vocale modificato, solo nella chat ammessa e solo per messaggi nuovi. Rischio: che tocchi il mittente di `in_sottofondo`. Esito: ok. Il ramo esce con `return` prima che venga calcolato `modules/telegram/bot.py:1064` (`dal_operatore`) e prima di qualsiasi turno.
- `modules/telegram/bot.py:1209` — `_togli_conferma`. Rischio: un'eccezione che si propaga. Esito: ok. Ha try/except con `log.warning` (regola §9). Viene chiamata anche nel vocale non capito, che esce prima di `_gestisci_parlato`, quindi non c'è turno e il mittente non c'entra.
- `modules/telegram/bot.py:1494` — tolto il ramo `not comandi_ok`. Rischio: un inoltro che riesce a firmare. Esito: ok. `attesa` è diversa da None solo nel ramo `if comandi_ok` (`prendi_di`), quindi il ramo era davvero morto. Il mittente del turno resta `modules/telegram/bot.py:1580` (`comandi_ok is True`), che la #502 non tocca. Anche `modules/telegram/bot.py:1177` è intatto.
- `tests/test_unit_telegram_voce.py:1346` — test nuovo della #502: foto o vocale non capito, anche inoltrati, fanno cadere il «sì». Rischio: test vacuo. Esito: ok, i mutanti M1 e M2 lo fanno fallire. Il finto `KernelFirma.run_turn` accetta `**kw`.
- `tests/test_unit_telegram_voce.py:482` — test della #494: il vocale dice al kernel se il messaggio è dell'operatore. Rischio: che si rompa dopo la #502. Esito: ok, passa e uccide il mutante M4. Contesto, non toccato: `gas.py:6434` (`_turno_dal_operatore = mittente_operatore is True`).
- `reports/stato_progetto.md:82` — elenco «PR aperte». Esito: ok, verificato alla fonte. `git ls-remote` dà main ancora a 90134ecf; l'API dà aperte #494, #491, #490, #413. La virgola è giusta. Nella riga della catena c'è di nuovo «da Telegram e terminale» e la #494 risulta «riallineata a main 90134ecf».
- `reports/stato_progetto.md:115` — riga «#499 e #501» portata da main (R-1015-1). Esito: chiusa nella sostanza.
  - La riga contiene R-1010S-1, R-1011SM-1 e R-1013S-1, cioè il limite del lock.
  - R-1008S-3 e la V-2 della verifica esterna #499 sono chiuse nel codice dalla #501 (`clients/voice/sessione_voce.py:106`, `VECCHIO_S`).
  - La V-4 della verifica esterna #499 (lock fino a 10 s) è dichiarata nel docstring del modulo.
  - I verdetti del bot su e0b1b3dc (V-1, V-2, V-3) sono chiusi dalla #501.
- `reports/stato_progetto.md:117` — riga delle riserve della #502, passata da «(aperta)» a «(mergiata il 18-12, 90134ecf)». Esito: riserva R-1016-1, vedi sotto.

**Riserve chiuse:** R-1015-1, R-1015-2 (questo è davvero il riallineamento finale) e le cosmetiche della #1015. Fa eccezione l'intestazione (R-1016-3).

**Riserve nuove**
- **R-1016-1 BASSA** (stesso errore già fatto altre volte: lezioni del 2026-11-24 e del 2026-12-02). Il verdetto finale del bot sull'head 50e4d164 della #502 (review 6404526110, pubblicata dopo che lo stato della #502 era stato scritto) non è nello stato.
  - Contiene una V-1 BASSA: un host che finisce con una cifra passa il filtro del testo detto a voce. L'ho sondato: «server1:8080», «db01:5432» e «gas2:80» non sono presi da nessuna alternativa; il limite non è dichiarato.
  - Correzione: aggiungerla alla riga `reports/stato_progetto.md:117`. La sua V-2 (riga lunga) è già coperta.
- **R-1016-2 COSMETICA.** Testi rimasti vecchi:
  - `reports/stato_progetto.md:118`: la riga #497 dice ancora «(da chiudere nella fetta dopo…)» e «Chiuse dalla #502 (aperta)». Il secondo «(aperta)» non è stato aggiornato.
  - `reports/stato_progetto.md:223`: c'è ancora «e, dopo il merge, #502».
  - In più, la R-1017VM-3 dell'altra chat (riga #502 senza le etichette V-n) non è tracciata da nessuna parte.
- **R-1016-3 COSMETICA.** `reports/stato_progetto.md:4`: rispetto a HEAD mancano due voci della #494 nell'intestazione: «#491 riallineata sulla #490… prova sul Mac dopo la #494» e «prova M1, quarta fetta… 17-12». La storia resta in git.

**Cosa NON ho verificato**
- Il comportamento vero sul Mac: Telegram reale, voce ElevenLabs, bot riavviato. Non si può riprodurre qui.
- La regex della #502 è stata esaminata solo per l'interazione con la #494 e per la sonda R-1016-1. Non l'ho rifatta da zero: l'avevano già vista #1015-VOCE, il bot e la verifica esterna.
- Le frasi di «Su main» che la #1015 aveva già confrontato non le ho riconfrontate, salvo #495, #496, #501 e #502.

**Memoria:** riga `#1016` aggiunta in coda a `/home/user/Gas/.claude/agents/memoria_revisore.md`, fuori dallo staging. Nessuna lezione nuova (R-1016-1 è un errore già registrato in memoria). Come mi hai chiesto non ho lanciato `commit_memoria_revisore.sh`: il merge è in corso e quel file resta modificato nel working tree, da committare tu.

## §5 DELTA TEST DEL MOTORE

`python tests/test_unit_kernel.py` con `HF_HUB_OFFLINE=1` (nel container il modello di embedding non si scarica: T30e in SKIP):

```
main 83df60eb (#488 mergiata):       === RIEPILOGO: 1400 PASS, 0 FAIL ===
#490 2316ef00:                       === RIEPILOGO: 1404 PASS, 0 FAIL ===
#491 726ad52d:                       === RIEPILOGO: 1405 PASS, 0 FAIL ===
#494 merge 8bbf9ebf:                 === RIEPILOGO: 1413 PASS, 0 FAIL ===
#494 16854cc2 e merge successivi:    === RIEPILOGO: 1415 PASS, 0 FAIL ===
```

+4 nella #490 (T105b1, T105b2, T105b2bis, T105b3), +1 nella #491 (T105g2), +8 nella #494 (T128a-e, T128c2, T128f, T128g), +2 per il mittente (T105g3, T105g4). Pytest sul merge con main 37ed8587: voice_server, voice_stt, voice_tts, voice_contesto, voice_prova_voci, telegram_voce, sottofondo, notte, gate, voce_ascolto, cassetta → 2821 passed; sul merge con 90134ecf: telegram_voce, notte, sottofondo, gate → 1605 passed. Nessun FAIL.

## §6 STATO CI

- `1eabb704` (head precedente della #494): verifica-bot failure (stessi tre finding della verifica esterna, chiusi nel merge 8bbf9ebf); verifica esterna APPROVATO CON RISERVE (issuecomment-7823128775).
- `726ad52d` (head della #491, contenuta qui): verifica-bot failure definitivo (V-1 MEDIA falsa «RIUSCITA», chiusa nella #494); verifica esterna APPROVATO CON RISERVE (issuecomment-7825904871).
- `2316ef00` (head della #490, contenuta qui): unit-suite, handoff-check e verifica-bot success; verifica esterna APPROVATO CON RISERVE (issuecomment-7826734831: V-1 MEDIA = decisione 12).
- `0b2315b3` (fine-task precedente, primo push di questa catena nella #494): unit-suite, handoff-check, smista, verifica ed esito success; verifica-bot failure per un falso rosso (verdetto APPROVATO CON RISERVE con sole riserve basse; `scripts/bot_esito.py` ha letto come gravità una parola maiuscola nel corpo della V-2); verifica esterna APPROVATO CON RISERVE (issuecomment-7830603422); secondo passaggio di sicurezza di M1 OK.
- Commit di questa sessione sulla #494 fino a 42c790b1: nessuna run su questi SHA (pushati insieme al commit di fine-task).
- Commit di fine-task: run non ancora disponibile alla scrittura dell'handoff.

## §7 RISERVE APERTE

- Secondo passaggio di M1 e verifica esterna su 0b2315b3 (tutte basse o cosmetiche, nello stato): messaggio di un non operatore che resta nella finestra di un turno successivo (bassa, prossima fetta con priorità); figlio della prova che riparte da 0 col tetto a mezzanotte (bassa); CR isolato ammesso nelle note (bassa); fonte della delega a M1 per la decisione 12 non scritta nel repo (bassa); test del kernel come script; parlato ambientale con parola di attivazione come operatore (limite noto).
- #494: R-1002R7-1 BASSA (la prova confronta i recapiti nella forma del file: telefono col prefisso aggiunto o tolto, sito con o senza schema o barra → falsa «NON RIUSCITA», lato prudente); R-1002R7-2 COSMETICA (date e orari con 6+ cifre nel testo libero contano come telefoni); R-1002R7-3 COSMETICA (regex delle email lenta su token molto lunghi); limite dichiarato: ZWJ, ZWNJ e U+00AD rifiutati nel nome.
- Patch del mittente (#1013-R7): COSMETICHE — il «Costo» stampato a cavallo della mezzanotte è solo quello del giorno nuovo; due letture dell'orologio; cintura `is True` in `_turno_con_finale` equivalente.
- Merge (#1014, #1015, #1016): riserve dei report corrette al fine-task (vedi stato).
- R-999R7-2 BASSA: se il turno di sollecito risponde male, il risultato del primo turno resta perso.
- R-995R7-1 BASSA: un compito chiesto a voce che passa dalla firma nasce «scritto» (non letto a voce).
- R-995R7-2/3 COSMETICHE (test di `da_leggere` e commento di T105b2bis); bot #490 V-3 COSMETICA («(in N turni)» con `.turni` alterato); verifica esterna #490 V-5 COSMETICA (`_turno_sottofondo` non inizializzato in `__init__`).
- Decisione 12 (verifica esterna #490 V-1 MEDIA su 2316ef00): decisa da M1 su delega; il limite del mittente è chiuso qui.

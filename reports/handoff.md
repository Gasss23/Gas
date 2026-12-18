# HANDOFF — Dossier di fine sessione

**Sessione:** 2026-12-18 — Prova M1: `in_sottofondo` da Telegram e terminale (#490), riallineata a main 1ec9cf8e (#488 e #496 mergiate)

Sotto-chat di M1, priorità dell'operatore del 17-12 «autonomia di lavoro»: far riuscire da sola la prova M1 della roadmap («trova 10 potenziali clienti di tipo X e salvali in rubrica con la fonte», zero domande). PR #490 (ramo `claude/sottofondo-da-telegram`), seconda fetta della catena #488 → #490 → #491 → #494. La #488 (83df60eb) e la #496 (1ec9cf8e) sono mergiate: questo dossier copre il diff della sola #490 rispetto a main 1ec9cf8e. Giri di riallineamento: merge della #488 riallineata da M1 a main 3cd44faf (porta #492 e #495), merge di main 83df60eb (nessuna modifica di contenuto), merge di main 1ec9cf8e (porta la #496, server voce; review #1009-R7-merge).

## §0 DECISIONI UMANE RICHIESTE

1. Merge della PR #490 (https://github.com/Gasss23/Gas/pull/490) dopo CI e bot sull'head nuovo. M1 il 18-12: la MEDIA della verifica esterna (V-1 su 70157977) è la decisione 12, confermata da M1 su delega, quindi non blocca; il merge lo fa M1.
2. Decisione 12 (`in_sottofondo` a testo senza firma a finestra pulita): decisa da M1 su delega, 17-12; l'operatore può cambiarla. Il limite R-1006R7M-2 (chat ammesse con più persone o messaggi inoltrati) si chiude nella #494 (solo da un messaggio dell'operatore).

## §1 SCOPE & ESITO FETTE

- **#490, `in_sottofondo` da Telegram e terminale**: `FATTA` (sessioni precedenti). Offerto in ogni turno dell'operatore (voce, Telegram, terminale), mai nei turni effimeri, nel giro notturno né dentro il compito; negato prima del cancello dove non è offerto; flag azzerato a fine turno; a voce si leggono solo i compiti nati a voce. Review #994-R7 e #995-R7.
- **#490, riserve della #488**: `FATTA` (sessioni precedenti). Continuazioni contate per il compito (`<id>.turni`); nota della continuazione con gli strumenti già usati.
- **Riallineamento a main 57bb9871** (attraverso la #488): `FATTA` (sessione precedente), review #1004-R7-merge.
- **Riallineamento a main 3cd44faf e poi 83df60eb** (#492, #495, #488 mergiata): `FATTA`. Merge della #488 riallineata da M1 (83d16430), review #1006-R7-merge APPROVATO CON RISERVE (codice tutto da main; conflitti solo nei report). Poi merge di main 83df60eb senza modifiche di contenuto.
- **Stato**: `FATTA`. #488, #492 e #495 tra le mergiate; PR aperte ricontrollate via API (#497 aggiunta); decisione 12 «decisa da M1 su delega»; verdetti di bot e verifica esterna su ef046378 e del bot #488 su 83d16430 nelle riserve R7 (R-1006R7M-1).
- **Riallineamento a main 1ec9cf8e** (#496, server voce): `FATTA`, merge dbafa1f3, review #1009-R7-merge APPROVATO CON RISERVE (codice tutto da main; conflitti solo nello stato, nessuna riga della #496 persa). Nello stato: #496 tra le mergiate, il verdetto del bot sull'head finale della #496 (R-1009R7M-1), i verdetti su 70157977 (R-1009R7M-2), la #496 in «Da fare sul Mac».
- **Verifica esterna sull'head nuovo**: `DEFERITA — si lancia dopo il push di questo commit`.
- **Strumento web per la prova M1**: `DEFERITA — accendere il browser sul server è una decisione dell'operatore (roadmap R6)`.
- **Prova dal vero sul Mac**: `DEFERITA — dopo il merge della catena`.

## §2 GIT DIFF --STAT (sessione)

```
 .claude/agents/memoria_revisore.md |  13 +++++++++++++
 gas.py                             |  54 ++++++++++++++++++++++++++++++++++++++++-------------
 modules/sottofondo/__init__.py     |  72 ++++++++++++++++++++++++++++++++++++++++++++++++++++++++--------------
 reports/bacheca.md                 |   1 +
 reports/diff_sessione.md           |  24 +++++++++++-------------
 reports/handoff.md                 | n/d
 reports/roadmap.md                 |   4 ++--
 reports/stato_progetto.md          |  32 +++++++++++++++++---------------
 reports/ultimo_report.md           |  35 ++++++++++++++++------------------
 tests/test_unit_kernel.py          |  91 +++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++------------------
 tests/test_unit_sottofondo.py      | 152 +++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++-
```

NB: regola «n/d»: il conteggio di `reports/handoff.md` non è misurabile mentre lo si scrive, e la riga di totale è tolta. Base: `git merge-base origin/main HEAD` = 1ec9cf8e.

## §3 GIT LOG --ONELINE (sessione)

```
4630f835 chore(revisore): memoria review #1009 — APPROVATO CON RISERVE
dbafa1f3 Merge origin/main (1ec9cf8e, #496 server voce) in claude/sottofondo-da-telegram (#490)
70157977 docs(fine-task): #490 riallineata a main 83df60eb dopo il merge della #488 — handoff con #1006-R7-merge, decisione 12 decisa da M1, verdetti sull'head nello stato
47ef1b65 Merge origin/main (83df60eb, #488 mergiata) in claude/sottofondo-da-telegram (#490)
e47e9439 chore(revisore): memoria review #1006 — APPROVATO CON RISERVE
4af3831d Merge origin/claude/prova-m1-autonomia (#488 riallineata a main 3cd44faf: #492, #495) in claude/sottofondo-da-telegram (#490)
ef046378 docs(fine-task): #490 riallineata sulla #488 riallineata (main 57bb9871) — handoff con #1003/#1004-R7-merge, verdetti sull'head e decisione 12 nello stato
1592d11a chore(revisore): memoria review #1004 — APPROVATO CON RISERVE
7ec8ec4c merge: claude/prova-m1-autonomia (#488 riallineata a main 57bb9871) in claude/sottofondo-da-telegram
4940abc0 docs(fine-task): prova M1 — PR #490 impilata sulla #488, handoff con le review #991-R7…#995-R7, riserve di bot e verifica esterna della #488
a2b41a73 feat(sottofondo): in_sottofondo anche da Telegram e terminale (prova M1), continuazioni contate per il compito
1ee1dee6 chore(revisore): memoria review #995 — APPROVATO CON RISERVE
a00e115f chore(revisore): memoria review #994 — APPROVATO CON RISERVE
```

NB: il commit di fine-task che contiene questo file non compare in questo log, per costruzione. Il suo hash è nel `git log` del branch dopo il push.

## §4 VERDETTO DEL REVISORE (per commit motore)

Le review della #488 (#991-R7, #992-R7, #993-R7-merge, #1003-R7-merge) stanno nell'handoff della #488, ora in main: i loro commit non sono più nel diff di questa PR.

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

### Review #1004-R7-merge (merge della #488 riallineata in questo ramo, commit 7ec8ec4c)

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

### Review #1006-R7-merge (merge di origin/claude/prova-m1-autonomia 83d16430 in questo ramo, commit 4af3831d)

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

### Review #1009-R7-merge (merge di origin/main 1ec9cf8e in questo ramo, commit dbafa1f3)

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

## §5 DELTA TEST DEL MOTORE

`python tests/test_unit_kernel.py` con `HF_HUB_OFFLINE=1` (nel container il modello di embedding non si scarica: T30e in SKIP):

```
main 57bb9871:                       === RIEPILOGO: 1396 PASS, 0 FAIL ===
#488 a2f52889:                       === RIEPILOGO: 1400 PASS, 0 FAIL ===
#490 7ec8ec4c (su 57bb9871):         === RIEPILOGO: 1404 PASS, 0 FAIL ===
#490 indice del merge 4af3831d:      === RIEPILOGO: 1404 PASS, 0 FAIL ===
#490 indice del merge dbafa1f3:      === RIEPILOGO: 1404 PASS, 0 FAIL ===
```

La #495 non tocca il kernel: stessi 1404 controlli. +4 nella #490 rispetto alla #488 (T105b1, T105b2, T105b2bis, T105b3; T105b riscritto). `pytest tests/test_unit_sottofondo.py tests/test_unit_telegram_voce.py tests/test_unit_gate.py` sul merge: 1253 passed (+20 test di telegram_voce dalla #495). Il revisore #1006 sull'indice esportato: kernel 1404 PASS, le stesse suite 1253 passed, voice_server/stt/tts/contesto/prova_voci e notte 806 passed. Nessun FAIL. Sul merge dbafa1f3 (main 1ec9cf8e, #496): kernel 1404 PASS; `pytest tests/test_unit_voice_server.py tests/test_unit_sottofondo.py` 513 passed (revisore #1009 sull'indice: gli stessi numeri).

## §6 STATO CI

- `70157977` (head precedente della #490): unit-suite, handoff-check e verifica-bot success (bot APPROVATO CON RISERVE: V-1 = R-995R7-1, V-2 COSMETICA descrizione della PR, corretta); verifica esterna APPROVATO CON RISERVE (issuecomment-7825580065: V-1 MEDIA = decisione 12, confermata da M1).
- `dbafa1f3`, `4630f835`: nessuna run su questi SHA (pushati insieme al commit di fine-task).
- Commit di fine-task: run non ancora disponibile alla scrittura dell'handoff.

## §7 RISERVE APERTE

- #1009-R7-merge: R-1009R7M-1 BASSA (bot sull'head finale 91e76beb della #496 assente dallo stato: V-1 BASSA chiudere una sola sessione cancella il token, V-4 COSMETICA): aggiunto nella riga della #496. R-1009R7M-2 BASSA (verdetti su 70157977 della #490 assenti): aggiunti nella riga R7. Cosmetiche: 12 ore della #496 solo tra le mergiate; #496 in «Da fare sul Mac» (aggiunta).
- #490, verifica esterna su 70157977: V-1 MEDIA = decisione 12 (confermata da M1 su delega il 18-12; limite R-1006R7M-2 chiuso nella #494); V-2 BASSA superata (unit-suite success); V-3 COSMETICA commento di `modules/gate/gate.py:73` (corretto nella #491); V-4 COSMETICA.
- #1006-R7-merge: R-1006R7M-1 BASSA (verdetti del bot su ef046378 e del bot #488 su 83d16430 mancanti nello stato): chiusa in questo commit. R-1006R7M-2 BASSA (il turno a testo del bot non guarda il mittente: in una chat ammessa con più persone, o con un messaggio inoltrato, un altro può avviare `in_sottofondo` senza firma a finestra pulita): scritta nella decisione 12. Cosmetiche: #497 tra le aperte (aggiunta), V-4 della verifica esterna superata (CI verde su ef046378).
- #490, verifica esterna su ef046378: V-1 MEDIA chiusa da questo riallineamento; V-2 MEDIA = decisione 12 (decisa da M1 su delega); V-3 BASSA chiusa nella #491; V-4 BASSA superata; V-5 COSMETICA = R-995R7-2/3.
- #490, bot su ef046378: V-1 BASSA = R-995R7-1; V-2 BASSA chiusa nella #491 (default `voce=False`); V-3 COSMETICA «(in N turni)» con un file `.turni` alterato.
- R-995R7-1 BASSA: un compito chiesto a voce che passa dalla firma nasce «scritto» (la firma non porta il canale): non si legge a voce, resta l'avviso Telegram (lato prudente).
- R-995R7-2 COSMETICA: nel test di `da_leggere` il caso «alterato» non è provato davvero con `LETTI_MAX=2`.
- R-995R7-3 COSMETICA: in T105b2bis la lettura di `pagina.txt` è negata (fuori da `GAS_CWD`); la finestra è contaminata solo dal nome dello strumento; il commento del test va corretto.
- #488 (mergiata): bot su 83d16430 V-1 BASSA (merge di main senza review registrata: il contenuto è esaminato nella #1006) e V-2 BASSA («PR aperte» sbagliate: corrette qui); le altre riserve della #488 nello stato (voce «R7»).

# HANDOFF — Dossier di fine sessione

**Sessione:** 2026-12-18 — Prova M1: robustezza e comando `prova-m1` (#491), riallineata sulla #490 riallineata a main 83df60eb

Sotto-chat di M1, priorità dell'operatore del 17-12 «autonomia di lavoro»: far riuscire da sola la prova M1 della roadmap («trova 10 potenziali clienti di tipo X e salvali in rubrica con la fonte», zero domande). Catena #490 → #491 → #494; la #488 è mergiata (83df60eb). PR #491 (ramo `claude/prova-m1-robustezza`), **impilata sulla #490**: finché la #490 non è mergiata, il diff rispetto a main contiene anche la #490. Questo giro: due merge della #490 (a ef046378, review #1005-R7-merge; a 70157977, review #1007-R7-merge), che portano main 3cd44faf/83df60eb (#492, #495, #488).

## §0 DECISIONI UMANE RICHIESTE

1. Merge, in quest'ordine, della PR #490 (https://github.com/Gasss23/Gas/pull/490) e della PR #491 (https://github.com/Gasss23/Gas/pull/491), secondo la regola di CLAUDE.md §10. La #491 ha una MEDIA chiusa solo nella #494 (verifica esterna su a443e1ca V-1: falsa «RIUSCITA» del comando `prova-m1` con contatti inventati): la prova sul Mac va fatta dopo la #494.
2. Lettura del web per la prova M1 (domanda passata a M1 il 17-12): dopo una pagina già letta, le letture successive (a) sempre alla firma, (b) libere solo verso una lista di siti scelti dall'operatore, (c) sempre libere?
3. Decisione 12 (`in_sottofondo` a testo senza firma a finestra pulita, #490): decisa da M1 su delega, 17-12; l'operatore può cambiarla.

## §1 SCOPE & ESITO FETTE

- **#491, varianti cattive della prova M1 col forte finto**: `FATTA` (sessione precedente). Crash e ripresa, tetto del giorno, contatti doppi, file enorme reggono; corretto il modello che chiude con una domanda (nota «lavori da solo» e turno di sollecito). Review #998-R7, #999-R7, #1000-R7.
- **#491, comando `python gas.py prova-m1 <file-fonti> [tipo]`**: `FATTA` (sessione precedente).
- **#491, riserve della #490**: `FATTA` (`accoda(voce=False)`, commento del cancello, T105g2).
- **Riallineamento sulla #490 a ef046378** (main 57bb9871): `FATTA`, merge 62709c8d, review #1005-R7-merge APPROVATO CON RISERVE.
- **Riallineamento sulla #490 a 70157977** (main 83df60eb, #488 mergiata; #492 e #495): `FATTA`, merge 2afa4288, review #1007-R7-merge APPROVATO CON RISERVE (codice tutto da main, conflitti solo nei report).
- **Stato**: `FATTA`. Verdetti di bot e verifica esterna sull'head a443e1ca della #491 nelle riserve R7 (R-1007R7M-1); prova sul Mac «dopo #490, #491 e #494»; roadmap R7, PR aperte e date dell'intestazione corrette.
- **Campi sporchi in rubrica e conteggio della prova**: `DEFERITA — nella #494 (impilata su questa)`.
- **Strumento web**: `DEFERITA — decisione dell'operatore (§0 punto 2)`.
- **Prova dal vero sul Mac**: `DEFERITA — dopo il merge di #490, #491 e #494`.

## §2 GIT DIFF --STAT (sessione)

```
 .claude/agents/memoria_revisore.md |  25 +++++++++++++
 gas.py                             | 221 ++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++-------
 modules/gate/gate.py               |   5 ++-
 modules/sottofondo/__init__.py     | 139 +++++++++++++++++++++++++++++++++++++++++++++++++++++++++------------
 reports/bacheca.md                 |   1 +
 reports/diff_sessione.md           |  19 +++++-----
 reports/handoff.md                 | n/d
 reports/prova_m1/fonti_esempio.csv |  13 +++++++
 reports/roadmap.md                 |   4 +-
 reports/stato_progetto.md          |  28 ++++++++------
 reports/ultimo_report.md           |  38 ++++++++-----------
 tests/test_unit_kernel.py          | 110 +++++++++++++++++++++++++++++++++++++++++++++---------
 tests/test_unit_sottofondo.py      | 514 ++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++---
```

NB: regola «n/d»: il conteggio di `reports/handoff.md` non è misurabile mentre lo si scrive, e la riga di totale è tolta. Base: `git merge-base origin/main HEAD` = 83df60eb (main dopo il merge della #488); il diff comprende la #490, su cui la #491 è impilata.

## §3 GIT LOG --ONELINE (sessione)

```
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

NB: qui ci sono tutti i commit dalla base (main 83df60eb), compresi quelli della #490 su cui la #491 è impilata; manca solo il commit di fine-task che contiene questo file, per costruzione.

## §4 VERDETTO DEL REVISORE (per commit motore)

Commit della #490 (a2b41a73: #994-R7, #995-R7; merge 7ec8ec4c: #1004-R7-merge; merge 4af3831d: #1006-R7-merge), commit della #491 (a5f947cd: #998-R7, #999-R7, #1000-R7) e merge della #490 in questo ramo (62709c8d: #1005-R7-merge; 2afa4288: #1007-R7-merge). Le review della #488 (#991-R7, #992-R7, #993-R7-merge, #1003-R7-merge) stanno nell'handoff della #488, ora in main.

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

### Review #1005-R7-merge (merge della #490 a ef046378 in questo ramo, commit 62709c8d)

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

### Review #1007-R7-merge (merge della #490 a 70157977 in questo ramo, commit 2afa4288)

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

## §5 DELTA TEST DEL MOTORE

`python tests/test_unit_kernel.py` con `HF_HUB_OFFLINE=1` (nel container il modello di embedding non si scarica: T30e in SKIP):

```
main 83df60eb (#488 mergiata):       === RIEPILOGO: 1400 PASS, 0 FAIL ===
#490 70157977:                       === RIEPILOGO: 1404 PASS, 0 FAIL ===
#491 indice del merge 2afa4288:      === RIEPILOGO: 1405 PASS, 0 FAIL ===
```

+4 nella #490 (T105b1, T105b2, T105b2bis, T105b3; T105b riscritto), +1 nella #491 (T105g2). `pytest tests/test_unit_sottofondo.py` su questo ramo: 271 passed (main 239, #490 252). `pytest tests/test_unit_sottofondo.py tests/test_unit_telegram_voce.py tests/test_unit_gate.py` sul merge: 1272 passed. Il revisore #1007 sull'indice esportato: kernel 1405 PASS, le stesse suite 1272 passed, voice server/contesto/stt/tts/prova_voci + notte + cassetta 1033 passed. Nessun FAIL.

## §6 STATO CI

- `a443e1ca` (head precedente della #491): CI e verifica-bot success (bot APPROVATO CON RISERVE: V-1 BASSA, V-2 COSMETICA); verifica esterna APPROVATO CON RISERVE (issuecomment-7821960153: V-1 MEDIA, V-2 e V-3 BASSE, chiuse nella #494).
- `70157977` (head della #490 che questo ramo contiene): handoff-check e verifica-bot success (bot APPROVATO CON RISERVE: V-1 BASSA, V-2 COSMETICA corretta nella descrizione della PR); unit-suite in corso alla scrittura; verifica esterna APPROVATO CON RISERVE (issuecomment-7825580065).
- `62709c8d`, `90cac976`, `2afa4288`, `aed7325d`: nessuna run su questi SHA (pushati insieme al commit di fine-task).
- Commit di fine-task: run non ancora disponibile alla scrittura dell'handoff.

## §7 RISERVE APERTE

- #1007-R7-merge: R-1007R7M-1 MEDIA (verdetti di bot e verifica esterna sull'head a443e1ca della #491 assenti dallo stato; prova sul Mac indicata «dopo la #491»): chiusa in questo commit (riga R7 dello stato e «Da fare sul Mac»). Cosmetiche: roadmap R7, date dell'intestazione, introduzione di «PR aperte», prossimi passi (corrette).
- #1005-R7-merge: R-1005R7M-1 BASSA (main mosso durante il merge): chiusa dal riallineamento a 83df60eb. Cosmetiche: T127 nei report di sessione (riscritti), «e» mancante nei prossimi passi (corretta), frase della bacheca.
- #491, verifica esterna su a443e1ca: V-1 MEDIA falsa «RIUSCITA» del comando `prova-m1` con contatti inventati, V-2 BASSA, V-3 BASSA: chiuse nella #494 (da mergiare subito dopo questa; prima, niente prova sul Mac).
- #491, bot su a443e1ca: V-1 BASSA (il sollecito non dice strumenti usati e firme chieste) e V-2 COSMETICA: chiuse nella #494.
- R-1000R7-1 BASSA: terminale chiuso o SIGTERM al comando durante la prova → il compito figlio resta vivo fino al suo tetto e il suo consumo non entra nel conto vero.
- R-999R7-2 BASSA: se il turno di sollecito risponde male, il risultato del primo turno resta perso.
- #490 (riserve nel suo handoff e nello stato): decisione 12 (verifica esterna V-1 MEDIA su 70157977, decisa da M1 su delega), R-1006R7M-2 BASSA, R-995R7-1 BASSA, R-995R7-2/3 COSMETICHE, bot V-3 COSMETICA.

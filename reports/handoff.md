# HANDOFF — Dossier di fine sessione

**Sessione:** 2026-12-18 — coda dei compiti in sottofondo (R7, autonomia; sotto-chat di M1)

---

## §0 DECISIONI UMANE RICHIESTE

1. Merge della PR #513 (https://github.com/Gasss23/Gas/pull/513) secondo CLAUDE.md §10 (numero e URL da `gh api repos/Gasss23/Gas/pulls`, POST del 18-12). Fetta di sicurezza (contaminazione legata al compito): serve il secondo passaggio di M1.
2. Dopo il merge, sul Mac: `git pull` in `~/Gas`, riavvio del bot Telegram e del server voce (vedi «Pull e riavvii» in `reports/stato_progetto.md`).

---

## §1 SCOPE & ESITO FETTE

- **Fetta 1 — Coda dei compiti in sottofondo (richiesta di M1, autonomia)**: `FATTA`
- **Fetta 2 — /coda e /ferma su Telegram**: `FATTA`
- **Fetta 3 — Regola della firma per i compiti in coda, contaminazione legata al compito (decisione di M1)**: `FATTA`
- **Fetta 4 — Riserve #1030 (due MEDIA) e #1031**: `FATTA`
- **Riserve basse della #508 (bot su ddf897d6) e della #510 (verifica esterna) nello stato**: `FATTA`
- **Riserve basse aperte della coda (R-1031-6/7, R-1032-1/2/3, R-1030-6)**: `DEFERITA — basse e cosmetiche, tracciate in reports/stato_progetto.md`

---

## §2 GIT DIFF --STAT (sessione)

BASE = 0fe890b6 (main dopo #511 e #512; ramo riallineato con rebase).

```
 .claude/agents/memoria_revisore.md |   8 ++++++++
 gas.py                             |  77 ++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++-------
 modules/sottofondo/__init__.py     | 369 +++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++----------------------------
 modules/telegram/bot.py            |  37 ++++++++++++++++++++++++++++++++++++
 reports/bacheca.md                 |   1 +
 reports/diff_sessione.md           |  17 +++++++++++------
 reports/handoff.md                 | n/d
 reports/stato_progetto.md          |  17 +++++++++--------
 reports/ultimo_report.md           |  30 +++++++++++++++++++++--------
 tests/test_unit_kernel.py          |  92 +++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++--
 tests/test_unit_sottofondo.py      | 361 +++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++
 tests/test_unit_telegram_voce.py   |  41 ++++++++++++++++++++++++++++++++++++++++
```

NB: la riga di `reports/handoff.md` porta `n/d` (il suo conteggio non è misurabile mentre si scrive) e la riga di totale è tolta (regola «n/d», decisione dell'operatore del 2026-10-24).

## §3 GIT LOG --ONELINE (sessione)

```
2071895e chore(revisore): memoria review #1032 — APPROVATO CON RISERVE
3a0667e4 fix(sottofondo): coda, pausa scritta prima di liberare il posto e controllo all'avvio
6b9bc283 chore(revisore): memoria review #1031 — APPROVATO CON RISERVE
f1db08c0 fix(sottofondo): coda, avvisi promessi nel tetto e fila in pausa dopo un fallimento
ef5bb8a6 chore(revisore): memoria review #1030 — APPROVATO CON RISERVE
aad4212b feat(sottofondo): coda dei compiti, il nuovo aspetta in fila invece di essere rifiutato
```

NB: il commit di fine-task che contiene questo file non compare in questo log, per costruzione. I commit sono stati riapplicati sopra main 0fe890b6 (rebase del ramo non ancora pushato): gli SHA citati nei verdetti come HEAD (7fea8147, b7fcb100) sono quelli di prima del rebase; il contenuto dei commit di codice è invariato (main toccava solo la voce, conflitto solo nella memoria del revisore).

## §4 VERDETTO DEL REVISORE (per commit motore)

Commit aad4212b (coda dei compiti; prima del rebase 985c7208): review #1030, verdetto integrale:

## VERDETTO: APPROVATO CON RISERVE

Review #1030: coda dei compiti in sottofondo, sul ramo `claude/sottofondo-coda` partito da 90523ad1. Il diff staged tocca 6 file (+588/−26). Lo sha256 è 7d72d156…, uguale alla copia staged1030.diff, prima e dopo la scrittura della memoria. Letture fatte: CLAUDE.md (sez. 5, 8, 9), stato_progetto (R7 e sottofondo), memoria del revisore (lezioni su sottofondo, lock e avvisi «una volta»).

Si può committare. Le due MEDIA è meglio chiuderle in questa PR prima del merge; con una MEDIA aperta il merge lo decide comunque l'operatore.

### Elementi del diff esaminati

- `gas.py:6254` — `contaminato = bool(firmata)`. Rischio esaminato: l'equivalenza «senza firma ⇔ messaggio dell'operatore a finestra pulita» potrebbe non reggere. Esito: **ok**.
  - `execute_tool_call` ha due soli chiamanti: `gas.py:4783` (applica_firma, `firmata=True`) e `gas.py:7115` (dopo il cancello).
  - Un turno che non viene dall'operatore diventa IRREVERSIBLE (`gas.py:7044`). Con finestra contaminata, UNCERTAIN va alla firma (`gas.py:7075`). `in_sottofondo` non è in `modules/gate/gate.py:616` (azioni libere dopo una lettura). Una lettura non fidata nella stessa risposta contamina subito (`gas.py:7155`).
  - Quindi `firmata=False` implica turno dell'operatore, finestra pulita e nessun non operatore nella storia. Il contrario è prudente per eccesso: è contaminato anche un compito firmato solo perché veniva da un altro membro della chat, a finestra pulita. Va dichiarato nel report.
  - Mutante `contaminato=False`: fallisce solo T131a.
- `gas.py:6896` — `compito_contaminato` entra nel calcolo della finestra contaminata. Rischio: il segno potrebbe non arrivare al turno del compito. Esito: **ok**. Mutante che lo toglie: fallisce solo T131c.
  - Effetti da dichiarare (lezione 2026-12-18): nel compito ogni azione UNCERTAIN va alla firma, i lead nascono «non fidati» e il diario viene marcato. Vale anche per i compiti scritti prima del rilascio (senza il campo), quando vengono ripresi.
- `modules/sottofondo/__init__.py:1556` — `is not False`: un compito senza il campo vale contaminato. Esito: **ok**. Mutante `is True`: 1 test fallito.
- `modules/sottofondo/__init__.py:1217` — `avvia_prossimo`: lock, `os.link` e aggiornamento del compito, tutti sotto lo stesso lock. Rischi: compito avviato due volte, flock annidato (deadlock), posto lasciato bloccato. Esito: **ok**, con una riserva sui test.
  - Stress con 8 processi × 30 giri × 9 compiti: 0 avvii doppi; senza lock gli avvii doppi sono 106. Il mutante «lock tolto» passa però tutta la suite (521 passed): vedi R-1030-4.
  - Nessun flock annidato. Chi tiene il lock chiama solo `in_fila`, `_leggi`, `_scrivi_privato`, `annulla`, `_identita`. `_avvia_dalla_fila`, l'`annulla` dopo un errore e `_avvisa` stanno fuori dal lock.
  - Sonda con posto scaduto e fila, con e senza riprese: nessun blocco. Con le riprese riparte il compito vecchio e la fila aspetta; senza, il vecchio va «ko» con avviso e parte il primo della fila.
  - Scrittura fallita dopo il link: il posto si libera da solo in 120 s (`_ripulisci`, poi `_riprendi` restituisce False e `annulla`), e il compito resta in fila.
- `modules/sottofondo/__init__.py:377` — `ferma` svuota la fila sotto lo stesso lock e solo dopo legge il compito in corso. Rischio: killpg contro un compito appena partito dalla fila. Esito: **ok**.
  - Con pid ancora None non uccide niente: chiude il compito «ko»; il figlio trova lo stato ≠ in_coda ed esce, oppure trova il segno `.ferma` (R-743-1).
  - Con pid già scritto, killpg solo dopo `_identita`: capogruppo e riga di comando con l'id.
  - Mutante che toglie lo svuotamento: 2 test falliti.
- `modules/sottofondo/__init__.py:1390` — dopo un compito riuscito parte il prossimo. Esito: **ok**. Mutante «sempre»: 1 test fallito.
- `modules/sottofondo/__init__.py:1063` — `controlla` avvia il prossimo. Esito: **riserva** (R-1030-2, R-1030-3). Mutante che lo toglie: 2 test falliti.
- `gas.py:6256` — la fila non viene mai scavalcata. Esito: **ok**. Mutante: fallisce solo T131b.
- `modules/telegram/bot.py:1155` — la radice è `kernel.root`, la stessa di `_in_sottofondo` e di `controlla`. Esito: **ok**. Rischio esaminato: processi avviati nel posto sbagliato. `controlla` e `avvia_prossimo` non creano mai la cartella (controllo `is_dir`) e `avvia` lancia con `cwd=root`. Comandi solo nudi, solo dall'operatore, solo da un messaggio nuovo (stesso controllo di /fida). `modules/telegram/bot.py:1159`: riserva R-1030-5.

### Riserve

- **R-1030-1 MEDIA** — avviso promesso che può non arrivare.
  - `modules/sottofondo/__init__.py:1088`: `notifica_possibile` conta solo le notifiche già inviate oggi, non quelle promesse ai compiti in corso e in fila. Il tetto è di 5 al giorno (`modules/telegram/avviso.py:36`).
  - Sonda: con 1 notifica già partita, accetta 1 compito in corso + 4 in fila, cioè 5 promesse con 4 posti. L'ultimo «Ho finito» viene rifiutato e resta solo nel log. È proprio la promessa che Bot #345 V-1 voleva garantire. Con `GAS_SOTTOFONDO_CODA=9` le promesse sono 10 su 5 posti.
  - Correzione: all'accodamento rifiutare (o dire «non potrò avvisarti») se notifiche fatte + compiti aperti + 1 supera il tetto.
- **R-1030-2 MEDIA** — non è vero che «dopo un fallimento la fila aspetta la prima interazione».
  - `controlla` gira all'inizio di OGNI run_turn fuori dal sottofondo (`gas.py:6641`): anche nei turni effimeri della voce (parlato della stanza) e in quelli del giro di notte.
  - `avvia_prossimo` non ricontrolla forte disponibile, tetto del forte e notifiche, come invece fanno `_in_sottofondo` all'accodamento e `riprendi_al_boot` (forte trovabile).
  - Sonda: col forte giù, 4 turni qualsiasi bruciano 4 compiti con 4 avvisi «non riuscito». Quegli avvisi consumano anche il tetto delle notifiche e aggravano R-1030-1.
  - Correzione: un predicato passato dal kernel (`_rung_disponibile("claude-cli")`, `_tetto_claude_cli_superato() is None`, `notifica_possibile`), possibilmente solo nei turni non effimeri, e lo stesso controllo in `esegui` prima di avviare il successivo.
- **R-1030-3 BASSA** — `modules/sottofondo/__init__.py:1227`: LOCK_EX bloccante a ogni inizio turno, anche a fila vuota.
  - Sonda: con il lock tenuto da un altro processo, `controlla` resta fermo; su HEAD ritorna subito. Lezione 2026-10-24.
  - Correzione: controllare `in_fila` senza lock prima di prendere il lock, oppure LOCK_NB con tentativi limitati.
- **R-1030-4 BASSA** — nessun test copre il lock di `avvia_prossimo`: il mutante «lock tolto» passa tutta la suite. Serve un test a più processi, come la sonda.
- **R-1030-5 BASSA** — `modules/telegram/bot.py:1159`: `ferma` viene chiamato senza `avvisa`, quindi parte anche l'avviso Telegram oltre alla risposta del bot. Due messaggi nella stessa chat e un posto del tetto consumato. Correzione: passare un `avvisa` che non fa niente.
- **R-1030-6 BASSA** — `modules/sottofondo/__init__.py:1031`: un compito rimasto in fila oltre GAS_SOTTOFONDO_GIORNI viene cancellato in silenzio, anche se gli era stato promesso un avviso. Caso raro.
- **R-1030-7 COSMETICA** — l'avviso di ripresa cita ancora solo `python gas.py sottofondo-ferma`; ora c'è anche /ferma.

### Esiti miei, su una copia dell'indice

- Kernel: 1436 PASS, 0 FAIL.
- `tests/test_unit_sottofondo.py` + `tests/test_unit_telegram_voce.py`: 521 passed.
- 10 mutanti: 9 uccisi; sopravvive solo «lock tolto» (R-1030-4).
- Sonde e script in /tmp/claude-0/s/503663808920/scratchpad/r1030/ (sonda1.py, sonda2.py, sonda3.py, stress.py).

### Non verificato

- Processi veri su macOS e launchd: compito lanciato dal processo di un compito che poi esce, avvio al boot dentro la sessione di launchd. Non riproducibile qui; i test sostituiscono `_avvia_dalla_fila`.
- Telegram reale e il numero reale di richieste di firma di un compito contaminato.
- Non ho rilanciato notte, gate e cassetta (i 1360 dichiarati dal chiamante).

### Memoria

Ho aggiunto in coda a `/home/user/Gas/.claude/agents/memoria_revisore.md` la riga #1030 e 2 lezioni nuove: promesse pendenti contro il tetto delle notifiche; verificare tutti i chiamanti del punto di aggancio e sondare i lock presi a ogni inizio turno. La memoria è solo nel working tree: non è in stage e non è committata, quindi `commit_memoria_revisore.sh` non è stato lanciato, come chiesto. Il diff staged è invariato (7d72d156).

Commit f1db08c0 (riserve #1030; prima del rebase 3c521724): review #1031, verdetto integrale:

## VERDETTO: APPROVATO CON RISERVE

Review #1031, secondo giro della #1030. Diff STAGED su `claude/sottofondo-coda` (HEAD 7fea8147): 6 file, +281/−34. Lo sha256 del diff inizia con 9fd6e78e, uguale alla copia staged1031.diff, prima e dopo la review. Ho letto CLAUDE.md (sezioni 5, 8, 9), le sezioni sul sottofondo di reports/stato_progetto.md e la memoria. Le prove le ho fatte su una copia dell'indice, il repo non l'ho toccato.

Le riserve della #1030 sono chiuse nel codice: R-1030-1, R-1030-2, R-1030-5 e R-1030-7. Nessun antipattern del Wall of Shame: niente slicing della storia, niente output dei tool simulato. I tetti non sono stati indeboliti: 10 iterazioni, 8k di output, `_get_window` restano come prima. Le funzioni nuove non sollevano mai eccezioni: loggano e restano ferme nel dubbio (§9).

**Elementi del diff esaminati**
- `gas.py:6246`. Cosa fa: conta i compiti aperti (quello in corso più quelli in fila) e li passa come `in_piu` a `notifica_possibile`. Rischio esaminato: più avvisi promessi di quanti il tetto del giorno ne permetta. Esito: ok. Sonda dal kernel con tetto 5 e 1 notifica già fatta: 4 aperti, il quinto viene negato con «servono già». Riserva R-1031-3: il mutante che non passa `aperti` sopravvive alla suite del kernel.
- `modules/sottofondo/__init__.py:1105`. Cosa fa: la regola `fatte + in_piu >= tetto` dà un motivo per negare. Rischio esaminato: errore di uno nel conto. Esito: ok. 1 + 3 + il nuovo = 5 passa, 1 + 4 viene negato. Il mutante che toglie la riga è ucciso da `test_notifiche_contano_i_compiti_promessi`.
- `gas.py:6280`. Cosa fa: `motivo_sottofondo_fermo` controlla forte, tetto del forte e notifiche, e non solleva mai. Rischio esaminato: un controllo che passa anche col forte spento. Esito: ok, T131d copre i tre casi.
- `gas.py:6663`. Cosa fa: `controlla` riceve il controllo del kernel; `operatore` vale solo per un turno dell'operatore non effimero. Rischio esaminato: che i turni effimeri della voce o il giro di notte tolgano la pausa. Esito: ok a lettura. La notte non passa `mittente_operatore` (verificato in modules/notte). Riserva R-1031-3: il mutante che toglie «and not effimero» sopravvive.
- `gas.py:6304`. Cosa fa: un compito nuovo dell'operatore toglie la pausa e prova la partenza con `pronto`. Rischio esaminato: un compito di altri che toglie la pausa. Esito: ok. Senza firma ci si arriva solo da un turno dell'operatore a finestra pulita, con la firma solo dall'operatore. Riserva R-1031-3: i mutanti che tolgono `riprendi_coda` o `pronto` sopravvivono.
- `modules/sottofondo/__init__.py:1279`. Cosa fa: con la fila vuota esce senza prendere il lock. Rischio esaminato: il lock bloccante a ogni turno (R-1030-3). Esito: codice ok. Riserva R-1031-4: il test che dovrebbe provarlo non prova niente.
- `modules/sottofondo/__init__.py:1282`. Cosa fa: chiede `pronto()` prima del lock, solo se c'è un compito pronto a partire. Rischio esaminato: una fila che parte col forte fermo. Esito: ok, mutante ucciso.
- `modules/sottofondo/__init__.py:1458`. Cosa fa: dopo un compito fallito mette in pausa la fila. Rischio esaminato: un guasto che brucia tutta la fila. Esito: ok, mutante ucciso. Però insieme a `modules/sottofondo/__init__.py:1741` (il posto viene liberato prima dell'avviso) c'è la riserva R-1031-1.
- `modules/sottofondo/__init__.py:1618`. Cosa fa: pausa al tetto duro di durata, scritta dopo annulla e dopo l'avviso. Rischio esaminato: la finestra in cui un altro processo fa partire il prossimo. Esito: riserva (R-1031-1, R-1031-3).
- `modules/sottofondo/__init__.py:515`. Cosa fa: all'avvio `pronto` guarda solo le notifiche. Rischio esaminato: una fila che parte col forte spento. Esito: riserva R-1031-2. Il controllo del «forte» all'avvio è `modules/sottofondo/__init__.py:446` (`_forte_trovabile`, cerca solo il programma `claude`).
- `modules/sottofondo/__init__.py:384`. Cosa fa: `ferma` toglie la pausa dentro il lock. Esito: ok, mutante ucciso.
- `modules/telegram/bot.py:1160`. Cosa fa: /ferma passa un `avvisa` che non fa niente. Rischio esaminato: doppio messaggio. Esito: ok, il mutante senza avvisa è ucciso. Cosmetica in R-1031-8.
- `tests/test_unit_sottofondo.py:3584`. Cosa fa: 6 processi e 9 compiti, ogni compito deve partire una volta sola. Esito: ok. Il mutante «lock tolto» è ucciso 3 volte su 3; sul codice in esame il test passa 5 volte su 5. R-1030-4 chiusa.

**Prove fatte**
- Suite sulla copia dell'indice: kernel 1437 PASS, 0 FAIL. `tests/test_unit_sottofondo.py` 322 passed. `tests/test_unit_telegram_voce.py` 209 passed.
- Mutanti del modulo uccisi: in_piu tolto, controllo della pausa tolto, pronto ignorato, pausa in esegui tolta, pausa all'avvio fallito tolta, `riprendi_coda` in ferma tolto, operatore sempre vero, pronto tolto in esegui, lock tolto, compiti_aperti senza il compito in corso, /ferma senza avvisa.

**Riserve**
- **R-1031-1 (BASSA).** La pausa si scrive dopo aver liberato il posto e dopo l'avviso di rete. Succede in tre punti: in `_esegui` il posto si libera a `modules/sottofondo/__init__.py:1741`, poi parte l'avviso, poi la pausa a `modules/sottofondo/__init__.py:1458`; in `_scaduto` (`modules/sottofondo/__init__.py:1618`); nell'avvio fallito (`modules/sottofondo/__init__.py:1318`).
  - Sonda: un `avvisa` finto che chiama `controlla(operatore=False)` durante l'avviso, e il prossimo compito parte. Si perde un compito per ogni fallimento, solo se un turno parte proprio mentre l'avviso viene inviato.
  - Rimedio: scrivere la pausa prima di liberare il posto.
- **R-1031-2 (BASSA).** All'avvio `pronto` controlla solo le notifiche. Il «forte già controllato» è solo il programma trovato, non il flag `GAS_CLAUDE_CLI` né il tetto del giorno.
  - Sonda: con `GAS_CLAUDE_CLI` tolto, `riprendi_al_boot` fa partire un compito della fila.
  - La pausa successiva limita il danno a un compito. Il commento va corretto, oppure il comando di avvio in gas.py deve passare un `pronto` completo.
- **R-1031-3 (BASSA).** Mutanti sopravvissuti. Il codice è giusto a lettura e alla sonda, ma una regressione non verrebbe vista.
  - Kernel, 4 su 4: `aperti` non passato (riapre in silenzio R-1030-1, che era MEDIA); `riprendi_coda` tolto da `gas.py:6304`; `pronto` tolto lì; «and not effimero» tolto da `gas.py:6663`.
  - Modulo, 4: pausa nell'except di esegui (`modules/sottofondo/__init__.py:1462`), pausa al tetto duro (`modules/sottofondo/__init__.py:1618`), pausa in `_ripulisci` (`modules/sottofondo/__init__.py:273`), `pronto` all'avvio (`modules/sottofondo/__init__.py:515`).
- **R-1031-4 (BASSA).** `tests/test_unit_sottofondo.py:3521` (`test_fila_vuota_niente_lock_ne_pronto`) non prova niente. Il `1/0` di `pronto` e l'AssertionError del lock finto vengono inghiottiti dall'`except Exception` §9 di `avvia_prossimo` e di `controlla`.
  - Col mutante che toglie la guardia di `modules/sottofondo/__init__.py:1279` la suite fa comunque 322 passed.
  - Rimedio: registrare le chiamate in una lista e controllare che resti vuota.
- **R-1031-5 (BASSA).** La pausa è invisibile all'operatore. Né l'avviso di fallimento né /coda (`elenco_coda`) dicono che la fila è ferma e ripartirà al suo prossimo messaggio. Chi guarda solo /coda vede compiti «in fila» e aspetta.
- **R-1031-6 (BASSA).** Il conto delle notifiche promesse vale un avviso per compito. Restano fuori l'avviso di ripresa (`modules/sottofondo/__init__.py:603`) e due accodamenti nello stesso istante (`compiti_aperti` letto senza lock). Superamento possibile di uno o due avvisi; è un limite da dichiarare.
- **R-1031-7 (BASSA, da dichiarare).** Se il forte si guasta mentre gira ma flag e tetto sono a posto (CLI non autenticata, limite del piano), `motivo_sottofondo_fermo` non lo vede. Ogni messaggio dell'operatore toglie la pausa e brucia un compito e una notifica, finché si esaurisce il tetto delle notifiche. È il comportamento voluto («fino al primo turno dell'operatore»), ma va scritto in stato_progetto.md.
- **R-1031-8 (COSMETICA).** Quattro piccole cose:
  - la risposta di /ferma su Telegram (`modules/sottofondo/__init__.py:415`) non ha più il titolo né i passi che portava l'avviso tolto;
  - finché la fila è ferma, ogni inizio turno, effimeri compresi, scrive in gas_debug.log un WARNING «coda ferma: …»;
  - la riga `modules/sottofondo/__init__.py:531` è lunga 118 caratteri;
  - nella docstring del modulo c'è un a capo spezzato (righe 40-41).
- R-1030-6 (BASSA, non toccata, come dichiarato dal chiamante): un compito in fila viene cancellato dopo 7 giorni senza avviso. Resta da registrare.

**Rischi esclusi**
- La suite voice_server non l'ho lanciata: gira ancora dal chiamante.
- Il test con fork a più processi l'ho verificato solo su Linux, non su macOS.
- Non ho misurato la durata vera dell'invio Telegram (l'ampiezza reale della finestra di R-1031-1): in dev non c'è rete verso Telegram.
- La CI della PR non l'ho vista: il diff non è ancora committato.

Ho aggiunto la riga #1031 e due lezioni nuove in coda a /home/user/Gas/.claude/agents/memoria_revisore.md, solo nel working tree: niente stage e niente commit, come chiesto. Il diff staged è rimasto invariato (9fd6e78e). Le sonde e lo script dei mutanti sono in /tmp/claude-0/s/503663808920/scratchpad/sonde/ (p1.py, p2.py, p3.py, mut.py, kmut.sh).

Commit 3a0667e4 (riserve #1031; prima del rebase f36a3223): review #1032, verdetto integrale:

## VERDETTO: APPROVATO CON RISERVE

Review #1032. È il terzo giro sulla coda dei compiti in sottofondo. Ho esaminato il diff staged su `claude/sottofondo-coda` (HEAD b7fcb100): 4 file, +111/−19. Lo sha256 del diff è 325540dd, uguale alla copia staged1032.diff, e non è cambiato prima né dopo la mia riga di memoria. Ho letto CLAUDE.md (sezioni 5, 8, 9), stato_progetto.md (ricerca mirata sulla coda in sottofondo) e la memoria con le righe #1030 e #1031.

Nessun blocco. Il diff non taglia la cronologia a mano e non simula l'uscita dei tool. Non tocca il tetto delle 10 iterazioni, il tetto di 8k in uscita né `_get_window`. Ogni nuova chiamata a `_metti_in_pausa` resta dentro una funzione che non solleva mai eccezioni.

**Elementi esaminati**

- `modules/sottofondo/__init__.py:1752` — a fine `_esegui`, con esito non riuscito, la pausa si scrive dopo l'esito e prima di liberare il posto. Rischio: che un altro processo faccia partire il prossimo mentre parte l'avviso. Ho fatto girare il test nuovo `tests/test_unit_sottofondo.py:3606` col modulo di HEAD: fallisce. Col diff passa. Esito: ok.
- `modules/sottofondo/__init__.py:1473` — `esegui` non mette più in pausa dopo ogni esito 1; resta la pausa nell'`except`. Rischio: perdere un fallimento vero. Ho controllato tutte le uscite con 1 di `_esegui`: compito assente o già fatto, posto di un altro, fermato, chiuso dal timer (la pausa la scrive `_scaduto`), già chiuso da un altro processo. Nessuna è un fallimento che richieda la pausa. Esito: ok.
- `modules/sottofondo/__init__.py:272` — `_ripulisci` mette in pausa prima di `annulla`. La condizione ora guarda lo stato letto prima, non il ritorno di `annulla`. Rischio: una pausa di troppo se il compito è stato chiuso nel frattempo. È solo prudente (la fila aspetta) e la finestra è minima. Il mutante che toglie la pausa muore con `tests/test_unit_sottofondo.py:3626`. Esito: ok.
- `modules/sottofondo/__init__.py:1596` e `modules/sottofondo/__init__.py:1626` — pausa prima di `annulla` sia col tempo già finito alla partenza sia quando scatta il timer del tetto duro. Il mutante che la toglie da `_scaduto` muore con `tests/test_unit_sottofondo.py:3638`. Quello che la toglie dal ramo «tempo già finito» sopravvive. Esito: ok nel codice, riserva per il test (R-1032-2).
- `modules/sottofondo/__init__.py:1322` — avvio dalla fila fallito: pausa prima di `annulla`. Esito: ok. Se però la si sposta dopo l'avviso, nessun test se ne accorge (R-1032-2).
- `gas.py:8823` — il comando `gas.py sottofondo-riprendi` passa un controllo che dice di no col cervello forte spento (`GAS_CLAUDE_CLI`) e altrimenti chiede alle notifiche. L'interruttore si legge giusto anche dal `.env`, che `main()` carica per primo. Rischio: una lambda sbagliata. L'ho provata chiamando davvero `gas.main()` con l'avvio finto:
  - `GAS_CLAUDE_CLI` assente o «0»: non parte niente;
  - «1»: parte il primo della fila;
  - forte acceso ma notifiche esaurite: non parte niente.

  Esito: ok.
- `modules/sottofondo/__init__.py:521` — `riprendi_al_boot` usa il controllo che gli passa il comando, e senza ricade sulle sole notifiche. Il mutante che lo ignora muore con `tests/test_unit_sottofondo.py:3650`. Esito: ok.
- `modules/sottofondo/__init__.py:1365` — /coda dice quando la coda è in pausa (`tests/test_unit_sottofondo.py:3659`, mutante ucciso). La frase «riparte col tuo prossimo messaggio» è vera: l'unico turno «effimero» è quello del piano, dentro il processo del compito. Esito: ok.
- `tests/test_unit_sottofondo.py:3521` — R-1031-4: ora il test registra le chiamate. Se tolgo la guardia della fila vuota, il test fallisce (prima passava comunque). Esito: ok.
- `tests/test_unit_kernel.py:17038` — T131e. Muoiono sia il mutante che non passa gli avvisi promessi (`in_piu`) sia quello che toglie `riprendi_coda`. Il finto di `notifica_possibile` viene rimesso a posto nel `finally`. Esito: ok.
- Contesto, `modules/sottofondo/__init__.py:618` (file del diff, riga non toccata) — in `_riprendi`, quando la ripresa non parte, si chiama `annulla` e il posto si libera senza pausa. Esito: riserva R-1032-1.

**Riserve**

- **R-1032-1 BASSA**: «la pausa in tutti i fallimenti» non è ancora vero. Quando la ripresa di un compito non parte, `modules/sottofondo/__init__.py:618` libera il posto senza pausa.
  - Sonda (riprese 2, ripresa che solleva OSError, un compito in fila): il primo diventa «ko» con «ripresa non avviata (OSError)», la coda non va in pausa e il secondo parte nello stesso controllo. Le riprese di default sono 2, quindi il percorso è vivo in produzione.
  - Il difetto c'era già prima di questo diff. Il danno resta limitato: se la causa è la stessa (avvio del processo), anche l'avvio dalla fila fallisce e allora la coda va in pausa, con un avviso «non è partito» in più.
  - Rimedio: chiamare `_metti_in_pausa(root)` prima di quell'`annulla`, più un test.
- **R-1032-2 BASSA**: buchi di test. Il codice è giusto (verificato leggendolo e con le sonde), ma questi mutanti sopravvivono:
  - pausa tolta nel ramo del tempo già finito alla partenza (`modules/sottofondo/__init__.py:1596`);
  - pausa spostata dopo l'avviso in `_scaduto`, nell'avvio dalla fila e in `_ripulisci`;
  - a fine `_esegui`, pausa spostata dopo aver liberato il posto ma prima dell'avviso (il test d'ordine prova solo «prima dell'avviso»);
  - controllo `pronto` tolto dall'avvio in `_in_fila_sottofondo` (`gas.py:6305`): la suite del kernel resta 1438/0. Non era dichiarato: era dichiarato solo «and not effimero».

  Inoltre la lambda di `gas.py:8823` è provata solo dalla mia sonda: `test_comando_gas_sottofondo_riprendi` copre solo il nome dell'argomento. Va dichiarato nello stato o coperto con test.
- **R-1032-3 COSMETICA**:
  - all'avvio, col forte spento e un compito in fila, la frase per il log è «Nessun compito in sottofondo da riprendere.» (exit 0): non dice che la coda aspetta il forte;
  - il testo «cervello forte spento (GAS_CLAUDE_CLI)» è duplicato in `gas.py:6285` e `gas.py:8825`;
  - `avvia_prossimo` non ricontrolla la pausa dopo aver preso il lock. La finestra è trascurabile: servirebbe l'intero ciclo di un compito tra il controllo senza lock e la presa del lock.

**Da scrivere in stato_progetto.md** (non toccate da questo diff, come annunciato):
- R-1031-6, avvisi di ripresa e accodamenti simultanei fuori dal conto delle promesse;
- R-1031-7, forte guasto ma acceso: ogni messaggio dell'operatore brucia un compito;
- R-1030-6, compito in fila cancellato dopo 7 giorni;
- la risposta di /ferma senza titolo né passi;
- il tetto del forte non controllato all'avvio (al più un compito fallito, poi pausa);
- «and not effimero» senza test;
- R-1032-1, R-1032-2 e R-1032-3.

**Esiti** sulla copia dell'indice (`git checkout-index`, worktree uguale all'indice):
- kernel 1438 PASS, 0 FAIL;
- sottofondo da solo 328 passed (322 + 6 nuovi);
- sottofondo + telegram_voce 537 passed;
- 11 mutanti sul modulo e 3 sul kernel, esiti come sopra.

**Rischi esclusi**:
- non ho rifatto la suite completa (notte, cancello, cassetta, server voce): il diff non tocca quei moduli e mi fido del tuo 2222 di prima del delta;
- non ho verificato l'avvio vero con launchd o systemd né un processo reale che parte (`avvia` è sempre finto): non si riproduce in questo ambiente;
- la gara tra processi l'ho ragionata sul codice e coperta col test che chiama `avvia_prossimo` dentro l'avviso, non con più processi veri.

Memoria: ho aggiunto in coda a `/home/user/Gas/.claude/agents/memoria_revisore.md` la riga #1032 più una lezione (fare grep di ogni `annulla`/unlink del posto quando si chiude «in tutti i fallimenti»; un test d'ordine «prima dell'avviso» non prova «prima di liberare il posto»). Sta solo nel working tree, non in stage e non committata: come chiedevi, non ho lanciato `scripts/commit_memoria_revisore.sh`. L'indice non è cambiato (sha256 325540dd).

File utili:
- `/home/user/Gas/modules/sottofondo/__init__.py`
- `/home/user/Gas/gas.py`
- `/home/user/Gas/tests/test_unit_sottofondo.py`
- `/home/user/Gas/tests/test_unit_kernel.py`
- sonde: `/tmp/claude-0/s/503663808920/scratchpad/probe1032/boot.py`, `/tmp/claude-0/s/503663808920/scratchpad/probe1032/riprendi.py`
- mutanti: `/tmp/claude-0/s/503663808920/scratchpad/mut1032.py`

## §5 DELTA TEST DEL MOTORE

- Kernel (`tests/test_unit_kernel.py`, script): 1433 PASS su main → 1438 PASS, 0 FAIL (T131a-e).
- `tests/test_unit_sottofondo.py`: 285 → 328 passed.
- Dopo il rebase: sottofondo + Telegram voce + notte + cancello + trascrizione 1868 passed. Prima del terzo giro: sottofondo + Telegram + notte + cancello + cassetta + server voce 2222 passed.
- Nessun FAIL fuori scope.

## §6 STATO CI

Run sul branch al momento della scrittura (`gh api repos/Gasss23/Gas/actions/runs?branch=claude/sottofondo-coda`):

```
50312695178 verifica-bot 2071895e completed skipped
50312657748 CI 2071895e in_progress null
```

- 2071895e (testa del primo push, fatto per aprire la PR): CI in corso alla scrittura; verifica-bot saltato (PR ancora senza etichetta `verifica`); handoff-check atteso rosso a quello SHA (handoff di main).
- aad4212b, ef5bb8a6, f1db08c0, 6b9bc283, 3a0667e4: nessuna run su questi SHA (pushati insieme a 2071895e).
- Commit di fine-task: run non ancora disponibile alla scrittura dell'handoff.

## §7 RISERVE APERTE

- Un compito firmato solo perché veniva da un altro membro (a finestra pulita) resta contaminato; i compiti scritti prima della fetta, se ripresi, valgono contaminati (lato prudente).
- R-1031-6 BASSA (avviso di ripresa e accodamenti simultanei fuori dal conto delle promesse), R-1031-7 BASSA (forte guasto ma acceso: ogni messaggio dell'operatore brucia un compito), tetto del forte non controllato all'avvio, R-1030-6 BASSA (compito in fila cancellato dopo 7 giorni senza avviso), risposta di /ferma senza titolo né passi.
- R-1032-1 BASSA (preesistente: ripresa non partita senza pausa), R-1032-2 BASSA (mutanti vivi elencati nel verdetto #1032), R-1032-3 COSMETICA.
- Chiuse: R-1030-1, R-1030-2 (MEDIE), R-1030-3/4/5/7, R-1031-1/2/4/5/8.
- Dalla #508 (bot su ddf897d6): V-1 e V-2 BASSE, nello stato. Dalla #510 (verifica esterna): V-1 e V-2 BASSE, nello stato.

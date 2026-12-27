# HANDOFF — Dossier di fine sessione

**Sessione:** 2026-12-27 — comandi sul Mac, fetta 3: Gas lavora sul proprio codice nella gabbia (sotto-chat di M1; `reports/proposta_comandi_mac.md` §8, decisioni 4, 5 e 9)

---

## §0 DECISIONI UMANE RICHIESTE

1. Merge della PR #561 (https://github.com/Gasss23/Gas/pull/561), dopo la #560 su cui è costruita (la #544 è su main dal 26-12), e con la #562 subito dopo. È una fetta di sicurezza e tocca `scripts/` e `.github/`: `verifica-bot` sarà neutral, quindi il merge lo decide l'operatore (CLAUDE.md §10), dopo il secondo passaggio di M1.
2. Tetto di un lavoro: oggi è quello del cervello forte (`GAS_CLAUDE_CLI_TETTO_USD`, 5,75 $ equivalenti se non impostato). Un lavoro medio ne usa circa 2,3 (stima del revisore): in un giorno ce ne stanno due, poi si ferma anche la chat di Gas fino al giorno dopo. Raccomandazione: alzarlo all'accensione, dal 20% settimanale della decisione 4 calcolato sull'uso vero.
3. Token di Claude per la gabbia: lo crea l'operatore (`scripts/gabbia/LEGGIMI.md`), dopo aver visto nelle impostazioni dell'account come si revoca un singolo token (la documentazione ufficiale non lo dice).

---

## §1 SCOPE & ESITO FETTE

- **Gas lancia `claude -p` nella copia, dentro la gabbia** (decisione 9): `FATTA`. `modules/gabbia/lavoro.py`, comandi `/lavora` e `python3 gas.py lavora`. Le modifiche restano sul Mac con la loro impronta; il codice vero non cambia.
- **Arresto** (decisione 5): `FATTA` da Telegram (`/ferma`, `/blocca`, `/sblocca`) e dal terminale (`python3 gas.py ferma`, `blocca`, `sblocca`; Ctrl-C su `lavora` vale come `ferma`). «Fermati» a voce: `DEFERITA — fetta 4`.
- **Tetti** (decisione 4): `FATTA`. Un'ora senza output, e il tetto di oggi del cervello forte controllato mentre il lavoro va avanti.
- **Riserve basse della review #1105-G sulla sonda** (#560): `FATTE`.
- **Verifica esterna su c026c037: BOCCIATO** (https://github.com/Gasss23/Gas/pull/561#issuecomment-8085286939): `CORRETTA`. V-1 ALTA (CI rossa per un test che passava solo da root) in be30754b; V-2 MEDIA (`gas.py ferma` non esisteva, i report lo lasciavano intendere) e V-3..V-6 in 3bf8a073.
- **Verifica esterna su 076748e4: APPROVATO CON RISERVE** (https://github.com/Gasss23/Gas/pull/561#issuecomment-8085836405). V-1 MEDIA, solo in questo file: al posto del verdetto #1106-G c'era una seconda copia del #1107-G; corretto qui sotto col testo vero. V-2..V-4 BASSE e V-6 COSMETICA nel §7.
- **Riallineamento a main** (#544, #542, #555) attraverso la #560: `FATTA` in 73169589. Conflitti solo nei report e nella memoria del revisore (review #1121-G).
- **Note del bot e della verifica esterna sulla #560** (https://github.com/Gasss23/Gas/pull/560#pullrequestreview-6515966882, https://github.com/Gasss23/Gas/pull/560#issuecomment-8099143323), nessuna ALTA o MEDIA: `FATTE` in 06c28e2c (review #1122-G). Il proxy della gabbia tiene la porta anche su `::1`; il log dei rifiuti del browser torna come prima; testi sulle attese; test sull'elenco esatto dei siti e sull'attesa degli invii.
- **Secondo riallineamento a main** (#556, #558) attraverso la #560: `FATTA` in 0217f2de (review #1128-G, diff A).
- **Note del bot sulla #560**, nessuna ALTA o MEDIA: `FATTE` in 9115e473 (review #1128-G, diff B). Su 9c6c9317 (https://github.com/Gasss23/Gas/pull/560#pullrequestreview-6518737055): la sonda prova anche `/private/var/folders` e le cartelle vietate dal percorso del volume dati (V-1 BASSA), e il testo sul lanciatore di root è chiaro (V-2 COSMETICA). Su 45f260da (https://github.com/Gasss23/Gas/pull/560#pullrequestreview-6518804112): i file che una gabbia bucata lascia fuori sono scritti come limite, col comando per toglierli (V-1 BASSA), e una frase del LEGGIMI è corretta (V-2 COSMETICA). `gabbia.sb` e `lancia.sh` non cambiano: la gabbia installata con la #560 non va reinstallata.
- **Verifica esterna su 1f44cfef: APPROVATO CON RISERVE** (https://github.com/Gasss23/Gas/pull/561#issuecomment-8100282328). V-1 MEDIA, già nota (base del confronto falsificabile), V-2 e V-3 BASSE: corrette nella #562, nel §7.
- **Invio delle modifiche all'operatore**: `DEFERITA — fetta 4, PR #562`. **PR aperta da Gas col suo token**: `DEFERITA — fetta 5`.

---

## §2 GIT DIFF --STAT (sessione)

BASE = 8d0f7764 (merge-base con main; il diff comprende la #560).

```
 .claude/agents/memoria_revisore.md |  37 ++++++++++++++
 .github/workflows/ci.yml           |   2 +-
 .gitignore                         |   2 +
 gas.py                             |  90 ++++++++++++++++++++++++++++-----
 modules/gabbia/__init__.py         | 495 +++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++----------------------------------------------------
 modules/gabbia/lavoro.py           | 762 +++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++
 modules/gabbia/rete.py             |  52 ++++++++++++++++++++
 modules/gate/gate.py               |   1 +
 modules/telegram/bot.py            |  48 ++++++++++++++++++
 modules/web/proxy.py               | 184 ++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++------
 reports/diff_sessione.md           |  24 +++++----
 reports/handoff.md                 | n/d
 reports/proposta_comandi_mac.md    |  58 ++++++++++++++--------
 reports/roadmap.md                 |   2 +-
 reports/stato_progetto.md          |  74 ++++++++++++++++++----------
 reports/stato_storico.md           |  24 +++++++++
 reports/ultimo_report.md           |  76 ++++++++++++++++------------
 scripts/gabbia/LEGGIMI.md          | 122 +++++++++++++++++++++++++++++++++++++--------
 scripts/gabbia/gabbia.sb           |  33 +++++++++++--
 scripts/gabbia/installa.sh         |  26 ++++++----
 scripts/gabbia/lancia.sh           |  44 +++++++++++++++++
 tests/test_unit_gabbia.py          | 675 ++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++-----------------------------
 tests/test_unit_gabbia_lavoro.py   | 974 +++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++
 tests/test_unit_gate.py            |   1 +
 tests/test_unit_web_proxy.py       | 332 ++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++
```

NB: la riga di `reports/handoff.md` porta `n/d` (il suo conteggio non è misurabile mentre si scrive) e la riga di totale è tolta (regola «n/d», decisione dell'operatore del 2026-10-24).

## §3 GIT LOG --ONELINE (sessione)

```
9115e473 fix(gabbia): la sonda prova anche le cartelle temporanee degli utenti e il volume dati
0217f2de Merge della #560 riallineata a main (#556, #558) in claude/mac-gabbia-fetta3
45f260da docs(fine-task): #560 riallineata a main dopo la #558, note del bot su 9c6c9317, stato e report
2e4eb153 Merge origin/main (#558, solo documenti) in claude/mac-gabbia-fetta2b
9c6c9317 docs(fine-task): verdetto #1127-G riemesso dal revisore con citazioni di file del diff (gate B)
756f20e5 docs(fine-task): #560 riallineata a main dopo la #556, verdetto #1127-G, stato e report
5d5b1f8d Merge origin/main (#556) in claude/mac-gabbia-fetta2b
1f44cfef docs(fine-task): #561 riallineata, note sulla #560 chiuse, verdetti #1121-G e #1122-G, stato e report
06c28e2c fix(gabbia): il proxy tiene la porta anche su ::1; note di bot e verifica esterna sulla #560
73169589 Merge della #560 riallineata a main (#544, #542, #555) in claude/mac-gabbia-fetta3
caa6886e docs(fine-task): #560 riallineata a main dopo la #544, verdetto #1120-G, stato e report
d2ec3d89 Merge origin/main (#544, #542, #555) in claude/mac-gabbia-fetta2b
eb7fce35 docs(fine-task): #561, data del segno di arresto, verdetto #1115-G, stato e report
245f1821 fix(gabbia): la data del segno di arresto la scrive Gas, non il file system
45dd288c docs(fine-task): #561, verdetto #1106-G vero al posto della copia del #1107-G, esito del secondo giro di verifica esterna
076748e4 docs(fine-task): #561 dopo la verifica esterna, verdetti #1110-G e #1111-G, stato e report
3bf8a073 fix(gabbia): punti della verifica esterna #561 — ferma dal terminale, Ctrl-C, cartella unica
be30754b test(gabbia): la copia vecchia del test è già passata al gruppo (CI rossa da utente normale)
c026c037 docs(fine-task): fetta 3 dei comandi sul Mac (#561), verdetti da #1103-G a #1108-G, stato e report
54834d70 feat(gabbia): fetta 3 dei comandi sul Mac — Gas lavora sul proprio codice in una copia dentro la gabbia
a6be0dfd docs(fine-task): #560, punti di M1 del 26-12 chiusi, verdetti #1104-G e #1105-G, stato e report
66f5a072 fix(gabbia): punti di M1 del 26-12 — terminale, Homebrew, nome utente, sonda che distingue bucata e non provata
c86f6d00 docs(fine-task): report della fetta 2b dei comandi sul Mac (#560), verdetti #1101-G e #1102-G, stato ricostruito da main
7cc267ec feat(gabbia): fetta 2b dei comandi sul Mac — rete filtrata per elenco, lanciatore di root, sonda a tempo
```

NB: il commit di fine-task che contiene questo file non compare in questo log, per costruzione.

## §4 VERDETTO DEL REVISORE (per commit motore)

Commit 54834d70 (fetta 3): review #1103-G BOCCIATO sul primo diff, mai committato; #1106-G, #1107-G e #1108-G APPROVATO CON RISERVE dopo la riscrittura. Commit be30754b (test della CI): #1110-G. Commit 3bf8a073 (punti della verifica esterna): #1111-G. Commit 245f1821 (data del segno di arresto): #1115-G. Merge 73169589: #1121-G; dopo il verdetto sono cambiate solo righe di `reports/stato_progetto.md` (R-1121G-1, R-1121G-2, R-1121G-3) e la memoria del revisore. Commit 06c28e2c (note sulla #560): #1122-G. Merge 0217f2de e commit 9115e473 (note del bot sulla #560): #1128-G, un verdetto solo per i due diff in fila. La #1109-G è della fetta 4, in un'altra PR. Verdetti integrali; tolte solo le note per chi committa, che il revisore ha messo fuori dal verdetto. Le citazioni di riga si riferiscono al diff di ciascun giro.

I commit della #560 compresi nel ramo hanno i loro verdetti nell'handoff di quella PR (`git show 45f260da:reports/handoff.md`, §4).

Review #1103-G:

## VERDETTO: BOCCIATO

Review #1103-G, 2026-12-26. Oggetto: fetta 3 dei comandi sul Mac, diff staged su c86f6d00, 13 file, +1069/−19. Lo sha256 del diff staged è e5a6ed2a026dca7aeeb947024849c75f73f7dae9ef00c5aaae17e45347159788, uguale prima e dopo la review; il codice nell'indice coincide col worktree.

L'impianto è buono:
- la copia si prepara chiusa e il passaggio al gruppo è l'ultimo passo;
- il token arriva dall'ingresso;
- un turno solo alla volta;
- `.gas_gabbia` è negata al modello in lettura e in scrittura.

Boccio perché la chiave di arresto, che è il cuore di questa fetta, in due casi provati dice «fermato» e il codice va avanti. Altri due difetti medi toccano la memoria del kernel e l'unico tetto deciso dall'operatore. Le correzioni sono piccole.

### Motivi bloccanti

**R-1103G-1 MEDIA — dopo STOP, /ferma, tetto o silenzio il codice della gabbia riparte.**
- `modules/gabbia/lavoro.py:433` — la raccolta del diff si fa anche dopo un arresto e lancia lo script di `modules/gabbia/lavoro.py:84` — rischio esaminato: codice che gira dopo lo STOP — esito: blocco.
- `git add` legge la configurazione della copia, che è in mano alla gabbia, e ne esegue i filtri. In questa fase nessuno guarda più STOP o tetto: vale solo il limite di 120 s.
- Prova con utente separato vero, git vero e `kill -9 -1` vero: un filtro lasciato nel `.git` della copia ha girato per altri 90 s dopo la risposta di `modules/gabbia/lavoro.py:157` («Gabbia bloccata: fermato quello che girava, non parte più niente»).
- Il proxy in quel momento è ancora acceso. Se il codice della gabbia si è salvato il token, può consumare fuori dal conto anche a tetto raggiunto. La proposta (§4) promette un secondo.
- Correzione provata: all'inizio della raccolta riscrivere `gas/.git/config` minimo, togliere `.git/hooks` e `.git/info`, e impostare `GIT_CONFIG_GLOBAL=/dev/null GIT_CONFIG_NOSYSTEM=1`. Il lavoro finisce 0,1 s dopo /blocca e il filtro non parte. In più, durante la raccolta va controllato lo STOP.

**R-1103G-2 MEDIA — un /ferma confermato si perde.**
- `modules/gabbia/lavoro.py:393` — il segno «ferma» si toglie dopo la sonda — rischio esaminato: arresto ignorato — esito: blocco.
- La sonda tiene la stessa porta che `modules/gabbia/lavoro.py:168` usa per dire se c'è un lavoro. Un /ferma mandato durante la sonda riceve da `modules/telegram/bot.py:1498` «Fermo anche il lavoro nella gabbia»; poi il segno viene cancellato, il lavoro parte e arriva a «finito» (provato).
- Prima che la porta sia presa, /ferma non dice niente del lavoro già lanciato, che va avanti.
- Col solo doctor in corso risponde che ferma un lavoro che non c'è.
- /blocca seguito da /sblocca durante la copia non ferma niente. /blocca durante la copia lascia comunque partire claude, col token, per circa un secondo.
- Correzione: togliere il segno come primissima cosa in `_esegui` (o in `avvia`), ricontrollare STOP e ferma dopo la sonda e dopo la copia, e far riconoscere un lavoro in partenza.

**R-1103G-3 MEDIA — la gabbia può riempire la memoria del kernel.**
- `modules/gabbia/lavoro.py:323` — l'uscita normale della raccolta è tagliata da `head -c`, quella degli errori no, e si tiene tutta in memoria — rischio esaminato: memoria del kernel — esito: blocco.
- Prova: un filtro che scrive 1,5 GB sugli errori a ogni passaggio porta il processo a 8636 MB in 5 s (22 MB prima).
- Il commento sopra lo script («il kernel non tiene mai in memoria quello che la gabbia vuole mandargli») è falso.
- Vale anche per la pulizia con `find`, che scrive una riga per ogni file che non riesce a togliere.
- Correzione provata: `exec 2>/dev/null` in testa allo script, picco a 23 MB. Lo stesso serve per la pulizia.

**R-1103G-4 MEDIA — il conto non vede i token in uscita finché il lavoro non finisce.**
- `modules/gabbia/lavoro.py:244` — stima il costo dai messaggi dello stream — rischio esaminato: costo mai contato, tetto aggirato — esito: blocco.
- Prova col programma claude vero (2.1.358) e un servizio finto locale: ogni messaggio arriva con `output_tokens` 1, mentre ne aveva usati 5000. Il numero vero arriva solo con la riga finale.
- Un lavoro fermato con /ferma conta 0,022 $ invece di 0,132 $, e la differenza non entra mai nel conto. Durante il lavoro il tetto, l'unico deciso dall'operatore (decisione 4), confronta un numero troppo basso.
- Il commento di `modules/gabbia/lavoro.py:248` («può solo far spendere prima il tetto, mai dopo») è falso.
- Strada verificata: con `--include-partial-messages` arrivano gli eventi `message_delta` col numero vero (5000). `brains/claude_cli.py` usa già quell'opzione.

### Riserve basse

**R-1103G-5 BASSA — numeri assurdi nel costo dichiarato.** `modules/gabbia/lavoro.py:252` non limita `total_cost_usd`, mentre `brains/claude_cli.py:246` lo fa da tempo.
- Infinito: il conto resta a zero per tutto il lavoro (6 messaggi da 3,75 $ col tetto a 5 $, lavoro «finito», conto 0).
- 1e10: il conto del forte diventa illeggibile anche nei giorni dopo e, con `GAS_SOLO_OPUS`, Gas resta fermo finché non lo si corregge a mano.
- Un intero enorme fa cadere il lavoro con `OverflowError`.
- È bassa perché il codice nella gabbia non riesce a scrivere nell'uscita di claude: la pipe è dell'operatore e il tentativo dà «Permission denied» (provato). Va usata la stessa funzione del cervello forte.
- Non dichiarato: un secondo `claude -p` lanciato nella gabbia col token letto dall'ambiente del primo non entra nel conto.

**R-1103G-6 BASSA — il token può uscire nella risposta e nel diff.** `modules/gabbia/lavoro.py:473` riporta il testo di claude così com'è. Provato: il token finisce nel messaggio Telegram, nel diario e nel diff. Il kernel lo conosce, quindi può coprirlo nella risposta e rifiutare un diff che lo contiene. Requisito da scrivere per le fette 4 e 5, dove il diff andrà su Telegram e in una PR pubblica.

**R-1103G-7 BASSA — resti su disco.** `modules/gabbia/lavoro.py:332`: basta una cartella con permessi 000 (utente non root) e la copia, con dentro il programma claude (326 MB qui), non si toglie più, nemmeno col lavoro dopo; all'operatore non lo dice nessuno. Serve un `chmod -R u+rwX` prima di `find`. I diari, fino a 200 MB l'uno, non li toglie nessuno.

**R-1103G-8 BASSA — /blocca può rassicurare a torto.**
- `gas.py:8976` usa la cartella da cui si lancia: da un'altra cartella lo STOP finisce lì, il messaggio dice «Gabbia bloccata» e il codice d'uscita è 0. Lo stesso difetto era già stato chiuso per `sottofondo-ferma`.
- Se sudo rifiuta il kill, il messaggio dice comunque «fermato quello che girava». Se lo STOP non si scrive, il codice d'uscita resta 0.
- Il bot gestisce un messaggio alla volta: con un turno di Gas in corso /blocca aspetta che finisca, anche minuti. Va dichiarato in LEGGIMI, con il comando da terminale come alternativa.

**R-1103G-9 BASSA — messaggi e avvio.**
- `gas.py:8889` stampa sul terminale il testo della gabbia con le sequenze di controllo (provato con una che scrive negli appunti); la versione per Telegram invece è filtrata.
- Con una risposta di circa 4000 caratteri, o piena di caratteri invisibili, il taglio del messaggio toglie le righe scritte da Gas: siti rifiutati e, nel secondo caso, anche dove sta il diff. Vanno messe prima della risposta.
- `modules/gabbia/lavoro.py:189` ignora `GAS_CLAUDE_BIN`, che invece `brains/claude_cli.py:726` usa. Col PATH ridotto di launchd /lavora può dire che claude non si trova.

**R-1103G-10 BASSA — test che non provano quello che conta.** 39 mutanti, 14 uccisi, 25 vivi (alcuni equivalenti). I vivi importanti:
- togliere insieme i kill di `modules/gabbia/lavoro.py:298` e `modules/gabbia/lavoro.py:446` a lavoro finito;
- avviso Telegram mai mandato, o mandato senza filtro;
- impostazioni e server MCP della copia caricati;
- `api.anthropic.com` tolto dall'elenco del lavoro;
- ambiente del kernel passato a sudo;
- tetti di diario e riga tolti;
- comando «blocca» del terminale tolto;
- siti rifiutati persi.

Il finto claude dei test scrive uno stream inventato, e per questo R-1103G-4 non si vedeva.

COSMETICA: `modules/gabbia/lavoro.py:92` ha 148 colonne. «non riuscito: finito; diff non raccolto» si contraddice.

### Altri elementi esaminati

- `modules/telegram/bot.py:1505` — chi può lanciare o sbloccare — rischio esaminato: altro membro, inoltro, messaggio modificato, vocale, modello — ok. Valgono solo messaggi nuovi e scritti dell'operatore; i vocali seguono un'altra strada e il modello non ha strumenti per arrivarci.
- `gas.py:2976` e `modules/gate/gate.py:348` — `.gas_gabbia` negata in lettura e scrittura — ok.
- `modules/gabbia/lavoro.py:264` — avvio di claude — rischio esaminato: token in argomenti o ambiente di sudo — ok. claude vero toglie il token dall'ambiente dei comandi che lancia; resta leggibile dal processo padre, rischio già dichiarato.
- `modules/gabbia/__init__.py:408` e `modules/gabbia/__init__.py:412` — R-1102G-1 — chiusa: motivo giusto e kill finale; i due mutanti sono uccisi e i tempi restano sotto i 120 s del doctor.
- Regole 1-6 del §5: dopo il passaggio al gruppo il kernel fa solo `lstat`, `resolve` e `rmdir`; nessun file della copia aperto o scritto. Un collegamento simbolico finisce nel diff come collegamento. Ok.
- `modules/gabbia/lavoro.py:393` seguito dalla pulizia delle copie vecchie: si fa col turno in mano e solo su nomi del formato fisso; un'altra cartella resta. Ok.
- R-1101G-2 (kill di un sudo appeso): resta un limite dichiarato, d'accordo.

### Prove fatte

- Kernel: 1445 PASS, 0 FAIL.
- Suite gabbia, gabbia_lavoro, web_proxy, gate, sottofondo, telegram_voce, cassetta e manutenzione: verdi. Due test della cassetta falliscono solo fuori dal repo git e passano nel repo.
- Giro con claude vero come utente non root, con `bypassPermissions`, contro un servizio finto locale: opzioni, token, uscita e pulizia funzionano.

### Rischio escluso

Non ho verificato macOS, Seatbelt e `sudo` veri, bash 3.2, `git` e `python3` di Apple dentro il profilo, né l'abbonamento vero col token di `claude setup-token`: niente di questo si riproduce in questo ambiente. La durata reale della sonda sul Mac, che è la finestra di R-1103G-2, è quindi una stima e non una misura.

Review #1106-G:

## VERDETTO: APPROVATO CON RISERVE

Review #1106-G, 2026-12-26. Oggetto: fetta 3 dei comandi sul Mac (Gas lancia claude in una copia del repo dentro la gabbia), secondo giro dopo #1103-G. Diff staged su a6be0dfd, 13 file, +1676/−20. Lo sha256 è 2496a8f8a3d0fd53a97eaafb69510390287756947dd71ba25c518b435a49fa15, uguale prima e dopo la review; il codice nell'indice coincide col worktree.

I quattro motivi che bloccavano #1103-G sono chiusi nei casi segnalati. `/blocca` ora mantiene la promessa in ogni fase provata: con un filtro lasciato apposta nella copia, il lavoro finisce 0,1 s dopo e non parte altro codice. Restano una riserva media, che sbaglia nella direzione sicura, e sei basse. Nessuna apre un buco nella gabbia.

### Le dieci riserve di #1103-G

| Riserva | Stato | Prova |
|---|---|---|
| R-1103G-1 | chiusa per `/blocca` e per la configurazione della copia; restano due vie dopo `/ferma` (R-1106G-2) | utente separato vero, kill vero, git vero: 0 battiti dopo `/blocca` |
| R-1103G-2 | chiusa | `/ferma` e `/blocca`+`/sblocca` mandati durante i controlli e durante la copia: claude non parte. Col solo doctor in corso `/ferma` non promette niente |
| R-1103G-3 | chiusa | 1,5 GB sugli errori: picco del kernel 26 MB (prima 8636) |
| R-1103G-4 | chiusa per il filo principale; aperta per i sotto-agenti (R-1106G-3) | claude vero 2.1.358: le 5000 unità in uscita entrano nel conto appena arrivano |
| R-1103G-5 | chiusa | infinito, 1e10 e intero enorme: conto a 1.000.000, il lavoro si ferma, il giorno dopo il conto torna leggibile |
| R-1103G-6 | chiusa per risposta, diario e testo del diff; aperta per i file binari (R-1106G-4) | token cercato in tutti i file salvati |
| R-1103G-7 | chiusa per la cartella senza permessi e per i diari; resta un caso (R-1106G-5) | rifatta con utente separato vero |
| R-1103G-8 | chiusa | da un'altra cartella lo STOP va in quella giusta; kill rifiutato detto, codice d'uscita 1 |
| R-1103G-9 | chiusa | niente sequenze di controllo sul terminale; siti rifiutati e diff prima della risposta; `GAS_CLAUDE_BIN` usato |
| R-1103G-10 | chiusa salvo tre difese (R-1106G-7) | 80 mutanti, 71 uccisi, 9 vivi (4 equivalenti o doppia difesa) |

Le tre riserve basse di #1105-G:
- La prima è coperta per il proxy. Per la lettura riuscita seguita da silenzio ora è dichiarata nel testo: accettabile, la gabbia risulta comunque assente.
- Nella seconda resta il caso di `curl` che finisce da sé i suoi 5 s e dà ancora FAIL (cosmetica).
- La terza è chiusa: i mutanti del profilo muoiono.

### Riserve nuove

**R-1106G-1 MEDIA — il conto del lavoro vale da 4 a 7 volte quello vero.**
- `modules/gabbia/lavoro.py:624` prende il prezzo prudente di riserva di `brains/claude_cli.py:241` (15 e 75 dollari al milione) e lo usa come prezzo principale.
- Claude vero, per il modello che Gas usa, dichiara 4 in ingresso, 20 in uscita, 5 per la memoria scritta e 0,20 per quella riletta. L'ho misurato una voce alla volta. Il conto segna 15, 75, 18,75 e 1,50.
- Un lavoro di prova dichiarato da claude a 0,21 $ entra nel conto a 0,79 $.
- Un lavoro tipico (60 richieste con 60.000 token riletti) costa 2,34 $ e ne segna 11,48 (calcolo sui listini misurati). Col tetto di default di 5,75 $ si ferma circa a metà.
- Il conto è lo stesso della chat, che invece usa il costo dichiarato. Dopo quel lavoro Gas tace fino al giorno dopo, e il messaggio all'operatore riporta una cifra falsa.
- Non è bloccante perché ferma prima e mai dopo. Va corretta prima del primo uso vero.

**R-1106G-2 BASSA — dopo `/ferma` codice lasciato nella copia può ancora girare.**
- `modules/gabbia/lavoro.py:103` rifà la configurazione dentro un `.git` che resta in mano alla gabbia. Due vie la aggirano: un file `.git/commondir`, che fa leggere la configurazione da un'altra cartella, e un sotto-repo già nell'indice con un suo `fsmonitor`.
- Provato: dopo «Fermo anche il lavoro nella gabbia» il codice gira per altri 120 s (il tempo massimo della raccolta), e il diff si perde.
- È bassa perché la rete è già chiusa (il proxy risponde 403), quindi non può consumare token, e `/blocca` lo interrompe subito (provato).
- Il testo in testa al modulo («non parte niente che ci abbia lasciato il lavoro») oggi è falso.
- Correzione provata su una copia, 89 test su 89 verdi: una cartella git nuova con gli oggetti presi in prestito.

**R-1106G-3 BASSA — l'uscita dei sotto-agenti non si vede finché il lavoro non finisce.** `modules/gabbia/lavoro.py:309` legge il numero vero dagli eventi parziali, che claude manda solo per il filo principale. I messaggi dei sotto-agenti arrivano con uscita 1. Provato con claude vero: di un lavoro fermato si perde l'uscita del sotto-agente. Oggi la compensa il prezzo gonfiato di R-1106G-1: corretto quello, conta di più.

**R-1106G-4 BASSA — il token in un file binario passa.** `modules/gabbia/lavoro.py:601` cerca il token nel testo del diff, ma i file binari ci stanno compressi. Provato: diff salvato con esito «finito», e applicandolo il token ricompare. Va chiusa prima della fetta 5, quando il diff finirà in una PR pubblica.

**R-1106G-5 BASSA — una copia interrotta durante la preparazione resta per sempre.** `modules/gabbia/lavoro.py:435` fa svuotare le copie vecchie all'utente separato, che non può entrare in una copia non ancora passata al gruppo (Mac spento durante il clone). Provato: resta dopo due lavori, con dentro il programma claude (oltre 300 MB), e all'operatore non lo dice nessuno.

**R-1106G-6 BASSA — un dettaglio nella copia può far perdere tutto il lavoro.**
- `modules/gabbia/lavoro.py:104`: se nella copia c'è una cartella creata con `git init` senza salvataggi, o un file senza permesso di lettura, la raccolta fallisce e la copia viene cancellata. Il motivo parla solo di modifiche troppo grandi o di git non partito.
- Un sotto-repo con un salvataggio sparisce dal diff mentre il messaggio dice «Modifiche salvate».
- La correzione di R-1106G-2, togliendo anche i `.git` annidati, chiude i casi del sotto-repo (provato). Per il file senza permessi serve un `chmod` prima.

**R-1106G-7 BASSA — tre difese senza test.** Mutanti vivi:
- il conto che non si può scrivere non ferma il lavoro in corso (`modules/gabbia/lavoro.py:551`); `tests/test_unit_gabbia_lavoro.py:401` passa lo stesso, solo 30 s dopo;
- `/ferma` mentre il lavoro aspetta la fine di un doctor (`modules/gabbia/lavoro.py:490`);
- sessione nuova per i comandi del lavoro, cioè niente terminale (`modules/gabbia/lavoro.py:346`).

**R-1106G-8 COSMETICA — testi imprecisi.**
- `/blocca` nell'istante in cui claude finisce dà «Lavoro finito. Nessuna modifica salvata» (`modules/gabbia/lavoro.py:592`).
- `/blocca` durante la raccolta dà «troppo grandi, o git non è partito» (`modules/gabbia/lavoro.py:598`).
- Un lavoro fallito che parla di «oauth token» viene detto «token scaduto» (`modules/gabbia/lavoro.py:588`).
- `modules/gabbia/__init__.py:155` dice che il kill lo lancia solo chi ha il turno: ora anche `/blocca`.
- `reports/proposta_comandi_mac.md:161` dice che dopo lo STOP non parte più niente: parte la pulizia della copia, che usa solo programmi di sistema.
- Con gli eventi parziali il token può stare a pezzi nel diario, che legge solo l'operatore.

### Altri elementi esaminati

- `modules/gabbia/lavoro.py:517` e `modules/gabbia/lavoro.py:581` — rete chiusa a lavoro finito — rischio esaminato: un elenco vuoto letto come «tutto permesso» — ok, il proxy distingue l'elenco vuoto dall'assente (provato, 403).
- `modules/gabbia/lavoro.py:159` — lucchetto del lavoro — rischio esaminato: ereditato dai processi figli o mai liberato — ok; i mutanti relativi muoiono.
- `modules/gabbia/lavoro.py:139` — segno di arresto con la data — rischio esaminato: un `/ferma` vecchio che ferma un lavoro nuovo, o uno nuovo ignorato — ok. Un orologio spostato indietro farebbe ignorare `/ferma`; `/blocca` non ne dipende.
- `gas.py:8912` e `gas.py:8899` — comandi da terminale: cartella giusta e testo filtrato — ok. I siti rifiutati non passano dal filtro, ma il proxy accetta solo nomi validi (provato con sequenze di controllo e caratteri invertiti).
- `modules/telegram/bot.py:1503` — chi può lanciare, bloccare e sbloccare — rischio esaminato: altro membro, inoltro, messaggio modificato — ok, i mutanti muoiono.
- `gas.py:2976` e `modules/gate/gate.py:348` — cartella dei lavori negata al modello — ok.
- `modules/gabbia/__init__.py:373` — disco pieno detto «non provata» — rischio esaminato: nascondere un difetto vero — ok, la gabbia resta comunque non disponibile.
- Scelta «`/ferma` tiene le modifiche, `/blocca` no» — coerente con la chiave di arresto e scritta in LEGGIMI e nella proposta — ok.
- Limiti dichiarati — accettabili per questa fetta: token leggibile nella gabbia, secondo claude fuori dal conto, bot che gestisce un messaggio alla volta con il terminale come alternativa.

### Prove fatte

- Kernel: 1445 PASS, 0 FAIL.
- gabbia, gabbia_lavoro, web_proxy e gate: 1197 passati, 2 saltati.
- telegram, manutenzione, sottofondo e claude_cli: 818 passati.
- Tutte le sonde di #1103-G rilanciate con utente separato vero, kill vero e git vero, più undici script di prova nuovi.
- claude vero 2.1.358 contro un servizio finto locale: opzioni accettate, conto, sotto-agente, lavoro fermato, listino.

### Rischio escluso

Non ho verificato macOS: Seatbelt e `sudo` veri, bash 3.2, `git` di Apple dentro il profilo, file resi immutabili con `chflags`, l'abbonamento vero col token di `claude setup-token`. Niente di questo si riproduce qui. In particolare l'ingresso di claude è un file già cancellato nella cartella temporanea dell'operatore, che il profilo vieta: se Seatbelt ne bloccasse la lettura, il lavoro si fermerebbe subito senza danni, e si vedrebbe alla prima prova di M1.

Review #1107-G:

## VERDETTO: APPROVATO CON RISERVE

Review #1107-G, 2026-12-26. Oggetto: fetta 3 dei comandi sul Mac (Gas lancia claude in una copia del repo dentro la gabbia), terzo giro dopo #1103-G (bocciata) e #1106-G. Diff staged su a6be0dfd, 13 file, +1846/−21. Lo sha256 è 4da666cf45c812036c31b0cd1d6b6e5aa8296830465a10b1994cbaad13709c73, uguale prima e dopo la review; il codice nell'indice coincide col worktree.

Sette delle otto riserve di #1106-G sono chiuse, compresa l'unica media (il conto). La R-1106G-2 è chiusa per le due vie segnalate, ma ne ho costruita una terza: nuova riserva bassa R-1107G-1. `/blocca` ha fermato tutto in ogni prova.

### Le otto riserve di #1106-G

| Riserva | Stato | Prova |
|---|---|---|
| R-1106G-1 MEDIA, conto gonfiato | chiusa | claude vero 2.1.358, una voce alla volta: 4, 20, 5, 8 (memoria da un'ora) e 0,20 dollari al milione, uguali nel conto |
| R-1106G-2, codice dopo `/ferma` | chiusa per `commondir` e sotto-repo: 0 esecuzioni in 12 prove. Resta R-1107G-1 | utente separato, kill e git veri |
| R-1106G-3, sotto-agenti | chiusa | lavoro finito con un sotto-agente: conto 0,5272 $, identico al dichiarato da claude. Per un lavoro fermato resta una stima dal testo, dichiarata |
| R-1106G-4, token nei file binari | chiusa | token scartato in un file binario, con attributi `-diff` e `binary`, in codifica UTF-16, nel nome di un file, in un collegamento, in un sotto-repo |
| R-1106G-5, copia interrotta | chiusa | con utente separato vero la toglie il lavoro dopo |
| R-1106G-6, lavoro perso | chiusa | `git init` senza salvataggi, sotto-repo salvato e file senza permessi: diff completo in tutti i casi |
| R-1106G-7, difese senza test | chiusa | i mutanti su conto non scritto e attesa del doctor ora muoiono; test nuovo per la sessione nuova |
| R-1106G-8, testi | chiusa | `/blocca` appena finito e durante la raccolta: motivo giusto. Token rifiutato (401) all'avvio: «scaduto»; a metà lavoro: errore con il motivo vero |

### Riserve nuove

**R-1107G-1 BASSA — la cartella git nuova si può preparare prima.**
- `modules/gabbia/lavoro.py:109` usa un nome fisso, `pulito.git`, nella cartella temporanea della copia, dove il codice che lavora può scrivere.
- `modules/gabbia/lavoro.py:112` prova a cancellarla, ma se è stata resa non scrivibile (`chmod 555`) la cancellazione fallisce. Se contiene un `commondir`, git legge la configurazione di chi l'ha preparata.
- Provato con utente separato e git veri: dopo `/ferma` il filtro gira fino al tempo massimo della raccolta (120 s; nella prova l'ho accorciato a 12 s) e il diff si perde.
- È bassa: serve un attacco scritto apposta contro questo codice, la rete è già chiusa e `/blocca` lo interrompe subito (provato).
- La frase in testa al modulo («non parte niente che ci abbia lasciato») resta falsa per questo caso.
- Correzione provata su una copia: nome casuale con `mktemp -d`. 0 esecuzioni e 97 test su 97 verdi.

**R-1107G-2 COSMETICA — permesso di esecuzione.** Nella gabbia `chmod +x` su un file già presente nel repo fallisce («Operation not permitted»), perché il file è dell'operatore; sui file nuovi funziona. Le istruzioni date a claude (`modules/gabbia/lavoro.py:121`) non lo dicono.

**R-1107G-3 COSMETICA — casi minori.**
- Se chi lavora cancella o rifà la cartella `.git`, le modifiche si perdono e il motivo dice solo «git si è fermato, codice 67» (`modules/gabbia/lavoro.py:110`).
- Il token codificato, per esempio in base64, passa: il controllo ferma le fughe accidentali, non quelle volute. Va scritto come requisito della fetta 5, quando il diff finirà in una PR pubblica.
- Il `chmod` della raccolta non ha un test. Da root il caso non si vede; con l'utente separato vero funziona.

### Altri elementi esaminati

- `modules/gabbia/lavoro.py:115` — raccolta con oggetti in prestito — rischio esaminato: un diff infedele — ok. File tolti, spostati, binari, vuoti, collegamenti, righe a capo miste e nomi strani: applicato al repo dà gli stessi file della copia. Sul repo vero di Gas il lavoro finto dura 2,2 s in tutto, la raccolta 0,08 s.
- `modules/gabbia/lavoro.py:381` — ingresso di claude scritto da un thread — rischio esaminato: blocco se nessuno legge, avvisi dal thread — ok. I 97 test passano anche con quegli avvisi trattati come errori. Il rischio Seatbelt del giro prima (file nella cartella temporanea dell'operatore) non c'è più.
- `modules/gabbia/lavoro.py:483` — copia mai aperta al gruppo tolta dal kernel — rischio esaminato: il kernel che cancella roba in mano alla gabbia — ok, solo l'operatore può rimettere a 0700 una copia già aperta, e i collegamenti non vengono seguiti.
- `modules/gabbia/lavoro.py:673` — listino — rischio esaminato: modello cambiato senza aggiornarlo — ok, un test pretende che il modello di Gas ci sia; uno sconosciuto usa il prezzo prudente, quindi si ferma prima.
- `modules/gabbia/lavoro.py:336` — uscita dei sotto-agenti stimata dal testo — rischio esaminato: conteggio doppio con il filo principale — ok.
- `modules/gabbia/lavoro.py:653` — dopo lo STOP l'esito non è mai «finito» — ok.
- `modules/gabbia/lavoro.py:643` — «token scaduto» solo se claude non ha scritto niente — ok.
- `gas.py:8912`, `modules/telegram/bot.py:1503`, `modules/gate/gate.py:348` — invariati rispetto a #1106-G, dove erano ok.
- `tests/test_unit_gabbia_lavoro.py:401` e i test vicini — la prova sul conto non scritto ora misura anche il tempo — ok.
- Limiti dichiarati (token leggibile nella gabbia, secondo claude fuori dal conto, bot che gestisce un messaggio alla volta) — accettabili per questa fetta.

### Prove fatte

- Kernel: 1445 PASS, 0 FAIL.
- Insieme largo (gabbia, lavoro, proxy, cancello, telegram, sottofondo, manutenzione, claude_cli): 2023 passati, 2 saltati.
- Sonde di #1103-G e #1106-G rilanciate, più sei script nuovi. Memoria del kernel a 26 MB con 1,5 GB di errori; `/blocca` chiude il lavoro in 0,1 s.
- 26 mutanti miei: 11 uccisi, 15 vivi, quasi tutti equivalenti o doppia difesa. Quello che toglie la cancellazione di `pulito.git` mi ha portato a R-1107G-1.
- 21 dei 94 mutanti dell'autore rifatti: 20 uccisi, vivo solo quello che lui dichiara equivalente. Gli altri 73 non li ho rifatti.

### Rischio escluso

Non ho verificato macOS: Seatbelt e `sudo` veri, bash 3.2, `git` e `grep` di Apple dentro il profilo, file resi immutabili con `chflags`, l'abbonamento vero col token di `claude setup-token`. Niente di questo si riproduce qui. Il listino l'ho confrontato con quello che dichiara claude, non con la pagina ufficiale dei prezzi.

Review #1108-G:

## VERDETTO: APPROVATO CON RISERVE

Review #1108-G, 2026-12-26. Oggetto: fetta 3 dei comandi sul Mac (Gas lancia claude in una copia del repo dentro la gabbia), quarto giro, limitato alla raccolta delle modifiche. Diff staged su a6be0dfd, 13 file, +1877/−22. Lo sha256 è 168034ef6e6cb97e3e05c779ce81c29d587fc399ce34770bb90882a1f9213275, uguale prima e dopo la review; il codice nell'indice coincide col worktree.

**Esito complessivo della fetta.** Ho confrontato file per file questo indice con quello di #1107-G. Sono cambiati solo `modules/gabbia/lavoro.py`, i suoi test, la proposta e la memoria del revisore; tutto il resto è identico. Il giudizio sulle parti non cambiate è quello di #1106-G e #1107-G, e qui vale per tutta la fetta. Nessuna riserva media o alta è aperta, e nessuna delle riserve basse sul codice. Resta una nota cosmetica.

### Le riserve di #1107-G

| Riserva | Stato | Prova |
|---|---|---|
| R-1107G-1 BASSA, cartella git preparata prima | chiusa | con la cartella preparata e resa non cancellabile il codice non parte più: 0 esecuzioni, sia a lavoro finito sia dopo `/ferma`; prima girava fino al tempo massimo |
| R-1107G-2 COSMETICA, permesso di esecuzione | chiusa | le istruzioni a claude lo dicono; il comportamento è quello descritto (`chmod` rifiutato sui file già presenti, riuscito sui nuovi) |
| R-1107G-3 COSMETICA, casi minori | chiusa nella parte principale | `.git` tolta, collegata o rifatta: motivo vero e nessun diff inventato. Il token codificato è scritto come requisito della fetta 5. Il `chmod` della raccolta resta senza test: da root il caso non si vede, con l'utente separato vero funziona |

### Riserve nuove

**R-1108G-1 COSMETICA — testi.**
- `modules/gabbia/lavoro.py:127` ha 184 colonne.
- Se la cartella temporanea della copia non è scrivibile, il messaggio dice «git si è fermato, codice 66»: la causa vera non si capisce (`modules/gabbia/lavoro.py:114`).
- Il motivo «la cartella .git manca» vale anche quando `git add` fallisce per altro, per esempio a disco pieno (`modules/gabbia/lavoro.py:117`, letto nel codice, non provato).

### Elementi esaminati

- `modules/gabbia/lavoro.py:114` — cartella nuova dal nome casuale per git, token e diff — rischio esaminato: chi lavora la prepara prima — ok. A quel punto i suoi processi sono già stati uccisi, quindi non può nemmeno inseguire il nome.
- `modules/gabbia/lavoro.py:115` e `modules/gabbia/lavoro.py:117` — cartella git nuova con gli oggetti in prestito — rischio esaminato: configurazione, filtri, `commondir` o sotto-repo di chi ha lavorato — ok, 0 esecuzioni in 12 prove.
- `modules/gabbia/lavoro.py:114` — cartella temporanea alterata — rischio esaminato: token nel diff o lavoro perso in silenzio — ok. In 8 varianti (cancellata, non scrivibile, sostituita da un file o da un collegamento, cartella di lavoro collegata, oggetti dirottati, file illeggibili) nessun codice eseguito e nessun token nel diff. Quando la raccolta non riesce, viene detto.
- `modules/gabbia/lavoro.py:660` — motivo proprio per l'uscita 67 — ok, il mutante che lo toglie muore.
- `modules/gabbia/lavoro.py:655` — dopo `/blocca` niente raccolta e niente «finito» — invariato; riprovato, il lavoro si chiude in 0,1 s senza altro codice.
- `modules/gabbia/lavoro.py:638` — rete chiusa prima della raccolta — invariato, ok.
- `modules/gabbia/lavoro.py:677` — listino — invariato; con claude vero il conto è identico al dichiarato (0,21088 $ per un lavoro semplice, 0,5272 $ con un sotto-agente).
- `tests/test_unit_gabbia_lavoro.py:306` — test sul nome casuale — rischio esaminato: un test che passa anche col difetto — ok, tornare a `pulito.git` lo fa fallire.
- `tests/test_unit_gabbia_lavoro.py:323` — test sulla `.git` tolta, collegata o rifatta — ok.
- `reports/proposta_comandi_mac.md:260` — requisito della fetta 5 sul token codificato — ok.
- `gas.py:8912`, `modules/telegram/bot.py:1503`, `modules/gate/gate.py:348` e `modules/gabbia/__init__.py:373` — identici a #1107-G, dove erano ok.
- Limiti dichiarati (token leggibile nella gabbia, secondo claude fuori dal conto, bot che gestisce un messaggio alla volta) — accettabili per questa fetta.

### Prove fatte

- Kernel: 1445 PASS, 0 FAIL.
- Insieme largo (gabbia, lavoro, proxy, cancello, telegram, sottofondo, manutenzione, claude_cli): 2027 passati, 2 saltati.
- Banco con utente separato, `kill -9 -1` e git veri: diff applicato al repo uguale alla copia; token trovato in file binari, UTF-16, nomi, collegamenti e sotto-repo; memoria del kernel a 26 MB con 1,5 GB di errori. Sul repo vero di Gas la raccolta dura 0,08 s.
- claude vero 2.1.358 contro un servizio finto locale: lavoro semplice e lavoro con sotto-agente, entrambi finiti.
- 9 mutanti sulla parte cambiata: 6 uccisi, 3 vivi. I vivi sono un nome fisso con la stessa forma di quello casuale, il `mkdir` di riserva (che ho provato a parte) e un controllo sulla cartella degli oggetti, che git ripete da sé.

### Rischio escluso

Non ho verificato macOS: Seatbelt e `sudo` veri, bash 3.2, `git`, `grep` e `mktemp` di Apple dentro il profilo, file resi immutabili con `chflags`, l'abbonamento vero col token di `claude setup-token`. Niente di questo si riproduce qui: lo mostrerà solo la prova di M1 sul Mac.

Review #1110-G:

## VERDETTO: APPROVATO

Review #1110-G, 2026-12-26. Oggetto: correzione della CI rossa sulla PR #561 (fetta 3 dei comandi sul Mac). Diff staged su c026c037: 1 file, 1 riga aggiunta. Lo sha256 è eec6c72f5ee1d54f27c4fb81f4a2ebce210c58652d33775f61fe72a92e43dc73, uguale prima e dopo la review. Il codice del motore è identico a quello approvato in #1108-G (confronto file per file).

### Elementi esaminati

- `tests/test_unit_gabbia_lavoro.py:681` — la copia vecchia viene messa a 2770, cioè già passata al gruppo — rischio esaminato: una correzione che fa solo tacere il test — ok. È il caso vero: una cartella senza permessi la può creare solo l'utente separato, che entra nella copia solo dopo il passaggio al gruppo. Con 0700 il test descriveva una situazione impossibile.
- `tests/test_unit_gabbia_lavoro.py:680` e `tests/test_unit_gabbia_lavoro.py:695` — cartella a 000 e controllo sul `chmod` della pulizia — rischio esaminato: un test che non prova niente — ok, anzi migliora. Da utente normale, tolto il `chmod` dalla pulizia (e tolto anche il controllo sul testo), il test ora fallisce davvero.
- `tests/test_unit_gabbia_lavoro.py:700` — il caso della copia mai aperta al gruppo resta coperto a parte, con `_svuota` che non viene chiamata — ok.
- `modules/gabbia/lavoro.py:483` (contesto, non toccato) — la copia mai aperta la toglie il kernel — ok, vedi la risposta sotto.

### Risposta alla domanda

Una copia mai aperta al gruppo può contenere qualcosa che `rmtree` lanciato dall'operatore non toglie? No, nelle prove fatte.
- Ho lanciato la preparazione vera (clone del repo di Gas più un programma finto da 30 MB) da utente normale e l'ho uccisa in 16 momenti diversi, dall'inizio fino a dopo il passaggio al gruppo.
- Nessuna cartella era senza permesso di scrittura, e tutte le copie sono state tolte.
- I file di sola lettura di git e del programma non sono un ostacolo: per cancellarli conta la cartella che li contiene.

### Prove fatte

- Da utente normale (uid 65534), su un albero copiato: prima della correzione il test fallisce, dopo passa.
- `tests/test_unit_gabbia_lavoro.py` e `tests/test_unit_gabbia.py`, da utente normale: 243 passati, 2 saltati. I due saltati sono per `shellcheck` e `visudo`, che qui mancano.
- Gli stessi due file da root: 243 passati, 2 saltati.
- La suite del kernel non l'ho rilanciata: nessun file del motore è cambiato da #1108-G, dove dava 1445 PASS e 0 FAIL.

### Rischio escluso

Non ho verificato la CI vera su questo diff: la dirà la run dopo il push. Non ho verificato macOS, dove un file reso immutabile o una regola di accesso particolare potrebbero fermare la cancellazione. In quel caso la copia rimasta viene detta all'operatore.

Review #1111-G:

## VERDETTO: APPROVATO CON RISERVE

Review #1111-G, 2026-12-26. Oggetto: correzioni dei punti V-2..V-6 della verifica esterna sulla PR #561 (fetta 3 dei comandi sul Mac). Diff staged su be30754b, 6 file, +93/−23. Lo sha256 è 4c0f73b8a74d5edb22fb8f67b0f068639148c4d9e1a830d074e69223c6b3d1fd, uguale prima e dopo la review; il codice nell'indice coincide col worktree.

I cinque punti sono chiusi. Restano due riserve basse e una cosmetica: nessuna fa perdere un lavoro fatto o indebolisce la gabbia.

### I punti della verifica esterna

| Punto | Stato | Prova |
|---|---|---|
| V-2 MEDIA, `ferma` dal terminale | chiusa | comando vero lanciato da un'altra cartella: senza lavori lo dice; con un lavoro in corso mette il segno nella cartella giusta. Codice 1 se non riesce a scrivere |
| V-3 BASSA, lavoro perso | chiusa | Ctrl-C vero in un terminale finto: a lavoro in corso le modifiche restano. Oltre 5 MB il motivo dice «perse», come la LEGGIMI |
| V-4 BASSA, due cartelle | chiusa | bot e processo del lavoro usano la cartella di gas.py; i mutanti che tornano a quella del kernel muoiono |
| V-5 COSMETICA, file esclusi | chiusa | scritto nelle istruzioni a claude e nella LEGGIMI |
| V-6 COSMETICA, token tagliato | chiusa | 27 casi col token spezzato fra due letture e a cavallo dei tagli: nessun pezzo uscito, né nella risposta né nel diario |

R-1108G-1 è chiusa per la riga lunga delle istruzioni; gli altri due motivi restano per la fetta 4, come dichiarato.

### Ctrl-C, fase per fase

Provato con utente separato, kill e git veri, mandando il tasto da un terminale finto:

| Fase | Cosa succede |
|---|---|
| controlli | si ferma alla fine del controllo in corso |
| copia (`git clone`) | il clone muore, la copia viene tolta, niente si perde; il motivo è impreciso (R-1111G-3) |
| lavoro | si ferma in circa un secondo e salva le modifiche |
| raccolta | finisce la raccolta e salva |
| pulizia finale | finisce la pulizia; le modifiche erano già salve |
| secondo Ctrl-C (raccolta o pulizia) | esce subito, nessun processo resta vivo. In pulizia può restare la copia, che toglie il lavoro dopo |
| prima del lucchetto | R-1111G-1 |

### Riserve nuove

**R-1111G-1 BASSA — Ctrl-C prima che il lavoro abbia il lucchetto.**
- `gas.py:8899` ignora la risposta di `lavoro.ferma`. Se il lucchetto non è ancora preso, il segno non viene scritto: il terminale dice «Fermo il lavoro», ma il lavoro parte e arriva in fondo (provato allargando apposta la finestra).
- Se un altro lavoro ha il lucchetto, per esempio uno lanciato da Telegram, nel secondo di attesa Ctrl-C mette il segno di arresto per quello (provato). Le sue modifiche si salvano.
- È bassa: la finestra vera, letta nel codice, è molto breve, e un secondo Ctrl-C esce.
- Correzione provata per il primo caso, 105 test su 105 verdi: se `ferma` risponde di no, uscire subito.

**R-1111G-2 BASSA — un test arriva alla cartella vera.**
- `modules/telegram/bot.py:1498` ora usa una cartella fissa. Il test `test_coda_e_ferma_dall_operatore` di `tests/test_unit_telegram_voce.py:1473` manda `/ferma` senza fingere quella parte.
- Provato: se la suite gira nella cartella dove c'è un lavoro in corso, il lavoro riceve il segno di arresto e il test fallisce. Può succedere sul Mac, in `~/Gas`.
- Basta che quel test finga `lavoro.ferma` o la cartella.

**R-1111G-3 COSMETICA — motivo sbagliato durante la copia.** Con Ctrl-C durante il clone il messaggio dice «copia non preparata (CalledProcessError)» (`modules/gabbia/lavoro.py:576`). Guardando prima l'arresto dice «fermato dall'operatore» (provato).

### Altri elementi esaminati

- `gas.py:8900` e `gas.py:8907` — gestore di Ctrl-C messo e rimesso a posto — rischio esaminato: gestore lasciato, o il secondo Ctrl-C ingoiato — ok, i mutanti relativi muoiono. Il processo lanciato da Telegram ha una sessione sua, quindi il tasto non lo raggiunge.
- `modules/gabbia/lavoro.py:643` — errori coperti prima del taglio — rischio esaminato: token spezzato fra due letture — ok nelle prove. Il test non copre quel caso (un mutante resta vivo).
- `modules/gabbia/lavoro.py:239` — `ferma` dal terminale — rischio esaminato: rassicurare a torto — ok; se non può scrivere lo dice e indica `blocca`.
- `modules/telegram/bot.py:1510` — cartella per `/lavora`, `/blocca` e `/sblocca` — ok; chi può mandarli non è cambiato.
- `tests/test_unit_gabbia_lavoro.py:935` — test su Ctrl-C — ok: usa un segnale vero e controlla anche il ripristino.
- `scripts/gabbia/LEGGIMI.md:67` — comando `ferma` in un blocco a sé — ok.

### Prove fatte

- Kernel: 1445 PASS, 0 FAIL.
- Insieme largo (gabbia, lavoro, proxy, cancello, telegram, sottofondo, manutenzione, claude_cli): 2031 passati, 2 saltati.
- I due file della gabbia da utente normale (uid 65534): 247 passati, 2 saltati, perché qui mancano `shellcheck` e `visudo`.
- 12 mutanti sulla parte cambiata: 10 uccisi, 1 fa cadere la suite, 1 vivo (quello del token fra due letture).

### Rischio escluso

Non ho verificato macOS: `sudo` e Seatbelt veri, il Terminale di Apple, la chiusura della finestra durante un lavoro. Non ho verificato la CI su questo diff: la dirà la run dopo il push.

Review #1115-G:

## VERDETTO: APPROVATO

Review #1115-G, 2026-12-26. Oggetto: la data dei segni di arresto della gabbia, scritta dal codice invece che dal file system. Diff staged su 45dd288c (ramo `claude/mac-gabbia-fetta3`), 2 file, +13/−1. Lo sha256 è 396451120056a0fb5a7208cba4686ae7fd034b8588d8ae45739429f507c69307, uguale prima e dopo la review.

La causa è confermata. Nel log della CI della #562 il lavoro finisce anche se `/ferma` è arrivato dopo la richiesta. Qui la data messa dal file system risultava fino a 5 ms più vecchia dell'orologio. Con la correzione il difetto non si ripresenta.

### Elementi esaminati

- `modules/gabbia/lavoro.py:170` — la data ora è l'orologio del codice, lo stesso di `time.time()` — rischio esaminato: un `/ferma` ancora più vecchio della richiesta — ok, 0 persi su 20.000 tentativi.
- `modules/gabbia/lavoro.py:156` — confronto fra la data del file e l'ora della richiesta — rischio esaminato: precisione fra float e nanosecondi — ok. A parità di nanosecondo l'arrotondamento può sbagliare di 238 ns al massimo. Fra la richiesta e il segno passano almeno 13 microsecondi, circa cinquanta volte tanto.
- `modules/gabbia/lavoro.py:198` — confronto su `PARTENZA` — rischio esaminato: lo stesso difetto — ok. Ha una tolleranza di 30 secondi, quindi pochi millisecondi non contano: a 29 s il lavoro risulta in corso, a 31 s no.
- `modules/gabbia/lavoro.py:214` — `STOP` — ok, conta solo che il file esista, non la sua data.
- `modules/gabbia/lavoro.py:508` — diari vecchi — ok, si misura in giorni.
- `tests/test_unit_gabbia_lavoro.py:240` — test nuovo — rischio esaminato: un test che passa anche col difetto — ok, senza la correzione fallisce 5 volte su 5.

### Prove fatte

- I due test sul segno, lanciati 60 volte: sempre verdi.
- I due file della gabbia da utente normale (uid 65534): 248 passati, 2 saltati.
- Gabbia, telegram, sottofondo e cancello da root: 1767 passati, 2 saltati.
- La suite del kernel non l'ho rilanciata: `gas.py` non cambia in questo diff.

### Rischio escluso

- **File system con date a secondo intero:** l'ho solo simulato. Un `/ferma` mandato nello stesso secondo di `/lavora` si perderebbe; un secondo `/ferma` funzionerebbe. APFS, quello del Mac, registra i nanosecondi, quindi il caso non lo riguarda.
- **Orologio del computer spostato indietro:** resta il limite già noto da #1106-G. `/blocca` non ne dipende.
- **macOS e CI su questo diff:** non verificati. La CI la dirà la run dopo il push.

Review #1121-G:

## VERDETTO: APPROVATO CON RISERVE

Review #1121-G — 2026-12-26 — merge non ancora committato di `claude/mac-gabbia-fetta2b` (caa6886e, PR #560, già riallineata a main f02bf36f) in `claude/mac-gabbia-fetta3` (eb7fce35, PR #561). 12 file, +1431/−43. sha256 del diff staged (`scripts/hash_diff_staged.sh`): `cb672bf738ef61dabc3dd7370a470458a31d9aab0bd2d6cdc12ec4fe42d71649`, uguale prima e dopo la review; il codice nell'indice è uguale a quello del worktree.

Il merge è fedele e i due pezzi di codice convivono. Le tre riserve sono BASSE e non fermano il commit: due riguardano righe di `reports/stato_progetto.md`, una un testo della voce.

**Fedeltà**
- Fuori dai report e da questa memoria, l'indice è identico all'unione automatica di git (`git merge-tree` fra eb7fce35 e caa6886e), `gas.py` compreso. Ogni altro file del perimetro è uguale alla #560 o al ramo.
- Memoria del revisore: nessuna riga persa dai due lati, nessuna inventata, nessun marcatore di conflitto rimasto.
- `reports/roadmap.md` e `reports/stato_progetto.md`: versione della #560 più le righe della #561. Tolte a ragione la riga «#542 aperta su GitHub» e la nota doppia della verifica esterna su a6be0dfd, che resta nella forma della #560. I commenti citati nelle righe della #560 e della #561 esistono su GitHub, coi commit indicati.

**Elementi esaminati**
- `gas.py:6812` — a voce `in_sottofondo` parte solo se il messaggio è un sì al «Vado?» — rischio: blocco della V1 perso o spezzato dal merge, o via consumato da un comando della gabbia mandato in mezzo — esito: ok. Con un lavoro vero nella gabbia in corso: piano, `/sblocca` da Telegram, sì; parte un solo compito.
- `gas.py:9091` — comandi `lavora`, `ferma`, `blocca` e `sblocca` del terminale — rischio: ramo perso o coperto da un comando arrivato da main — esito: ok. Con il `gas.py` della #560 diventano rossi 15 test della fetta 3; con quello del ramo, 10 test della V1.
- `modules/telegram/bot.py:1498` — `/ferma` ferma il compito in sottofondo e poi il lavoro nella gabbia — rischio: con tutti e due in corso ne resta vivo uno — esito: ok. Si fermano entrambi, la risposta li nomina, le modifiche del lavoro restano salvate e nella gabbia non rimane nessun processo.
- `modules/gabbia/lavoro.py:616` — il lavoro somma il consumo al conto del cervello forte usato anche da voce e sottofondo — rischio: aggiornamenti persi fra processi — esito: ok. 4 processi, 600 aggiornamenti, totale esatto.
- `gas.py:3051` e `modules/gate/gate.py:348` — `.gas_gabbia` negata al modello — rischio: una strada nuova arrivata da main la rende visibile — esito: ok col codice nuovo. Main non porta strumenti nuovi; 7 chiamate del modello in un turno a voce e 7 in uno a testo (lettura, righe, conteggio, ricerca, elenco, scrittura) sono negate o non mostrano quei file. Riserva sui riavvii: R-1121G-1.
- `modules/sottofondo/__init__.py:1879` — la risposta a «a che punto sei?» arrivata da main — rischio: dice che Gas è fermo mentre lavora nella gabbia — esito: riserva R-1121G-2.
- `modules/gabbia/lavoro.py:116` — la raccolta delle modifiche non guarda l'esito di `chmod` e `find` — rischio: modifiche perse in silenzio — esito: codice non toccato dal merge; riserva R-1121G-3 su come è scritto nello stato.
- `gas.py:8963` — `lavora` cambia il gestore di Ctrl-C e poi lo rimette — rischio: conflitto col segnale SIGUSR1 della #555 — esito: ok. Quello sta nel processo dell'ascolto, questo nel processo del lavoro.

**Test**
- Lanciati dalla chat su questo worktree, letti dal suo file: insieme largo 2939 passed, 2 skipped; kernel 1453 PASS, 0 FAIL.
- Rilanciati da me da un'estrazione dell'indice: `test_unit_gabbia_lavoro.py` e `test_unit_gate.py` 965 passed; voce, ascolto e gabbia 986 passed, 2 skipped. Nessuno ha scritto nella cartella `.gas_gabbia` vera.

**Riserve**
- **R-1121G-1 (BASSA)** — `reports/stato_progetto.md:340` dice di riavviare solo il bot Telegram. Anche il server voce tiene in memoria `gas.py` e il cancello: finché non riparte usa la lista vecchia. Provato col codice di main: il modello legge, cerca ed elenca i file di `.gas_gabbia` (la scrittura va alla firma). Lì ci sono testi scritti da chi ha lavorato nella gabbia. Correzione: aggiungere il server voce ai riavvii, prima del primo lavoro.
- **R-1121G-2 (BASSA)** — Con un lavoro nella gabbia in corso, «a che punto sei?» a voce risponde «Non sto lavorando a nessun compito in sottofondo.» e `/coda` «Nessun compito in sottofondo in corso.». È vero alla lettera, ma l'operatore capisce che Gas è fermo. Nasce dall'incontro delle due PR. Basta una frase in più quando il lavoro è in corso, insieme a «fermati» a voce; intanto va scritta fra le cose che restano.
- **R-1121G-3 (BASSA)** — `reports/stato_progetto.md:157` nomina solo la prima MEDIA della verifica esterna sulla #562 (base falsificabile). La seconda (issuecomment-8087536672, V-1: una cartella che non si apre fa sparire modifiche e il lavoro risulta riuscito) vale anche per la raccolta di questa PR, ed è corretta solo nella #562 (5ed98b27). Va aggiunta alla riga.

**Merge della #561**: le due MEDIE qui sopra sono note e corrette solo nella #562. Finché sono aperte su questo head non c'è merge autonomo: serve il «mergia» dell'operatore, con la #562 subito dopo, come già scritto nello stato.

**Rischio escluso (non verificato)**: macOS, Seatbelt, sudo e abbonamento veri (qui sono finti, come nei test); suite da utente non root (il codice della fetta 3 è quello già provato così in #1115-G); la cartella che non si apre l'ho riscontrata leggendo il codice, non riprodotta; CI sull'albero unito, che partirà col push; handoff, ultimo_report e diff_sessione, ancora quelli di prima del merge.

Review #1122-G:

## VERDETTO: APPROVATO CON RISERVE

Review #1122-G — 2026-12-26 — correzione, nella PR #561, delle note del bot (pullrequestreview-6515966882) e della verifica esterna (issuecomment-8099143323) sulla #560. Diff staged su `claude/mac-gabbia-fetta3` (73169589), 5 file, +144/−18. sha256 del diff staged (`scripts/hash_diff_staged.sh`): `dd5a543738addd5b71d0522f519d3f61eae6ca5d08b7d9cadeb62f72b4e8e97e`, uguale prima e dopo; il codice nell'indice è uguale a quello del worktree. Il primo diff che mi hai dato era 87cd0683: dopo sono entrati solo i due test nuovi, i file di `modules/` e `scripts/` sono identici.

Le correzioni fanno quello che dicono e non indeboliscono niente. Il proxy del browser torna com'era prima della #560 per le righe di rifiuto nel log. Le due riserve non fermano il commit.

**Elementi esaminati**
- `modules/web/proxy.py:230` — con la porta fissa il proxy ascolta anche sul loopback IPv6 — rischio: due server che non condividono tetti e filtri — esito: ok. Gestore, semaforo, lucchetto ed elenco sono dello stesso oggetto. Con 4 posti pieni, due per indirizzo, la quinta connessione prende 503 da tutti e due.
- `modules/web/proxy.py:234` — senza IPv6 si parte lo stesso, ogni altro errore toglie il turno — rischio: porta presa da un altro e lavoro che parte uguale, o primo indirizzo rimasto occupato — esito: ok. Secondo indirizzo occupato per tre avvii di fila: sempre OSError, primo libero, nessun filo rimasto; `ferma()` dopo l'avvio a metà non fa danni e poi l'avvio riesce.
- `modules/web/proxy.py:251` — `ferma()` chiude prima il secondo ascolto, poi il primo — rischio: chi aspetta il turno prende il primo indirizzo e trova il secondo ancora occupato — esito: ok. 4 processi in gara per 12 secondi: 120 turni presi, mai due insieme, nessun rifiuto falso. Con l'ordine invertito i rifiuti falsi sono 2020. Con connessioni aperte su tutti e due gli indirizzi si ferma in 0,1 s.
- `modules/web/proxy.py:213` — riuso dell'indirizzo sui due ascolti — rischio: un altro programma in ascolto su tutti gli indirizzi alla stessa porta — esito: ok su Linux, dove il turno viene rifiutato. Su macOS i due ascolti possono convivere e dovrebbe vincere l'indirizzo preciso, cioè il proxy: lo so dalle regole di BSD, non l'ho provato (R-1122G-1).
- `modules/web/proxy.py:551` — il tetto alle righe di rifiuto vale solo con l'elenco — rischio: log del browser cambiato, o log della gabbia senza tetto — esito: ok. Senza elenco è la regola di main prima della #560; con l'elenco il tetto resta.
- `modules/gabbia/__init__.py:421` e `modules/gabbia/lavoro.py:571` — sonda e lavoro prendono il turno — rischio: i due non sono più coerenti — esito: ok. Sono gli unici a usare la porta fissa, passano dalla stessa funzione e trattano OSError come prima. Il browser usa un socket Unix, ramo non toccato.
- `tests/test_unit_gabbia.py:1197` — insieme esatto dei siti — rischio: test che non se ne accorge — esito: ok. Un sito in più e uno in meno lo fanno diventare rosso.
- `tests/test_unit_web_proxy.py:385` — attesa degli invii decisa da chi crea il proxy — rischio: test vuoto — esito: ok. Rimettendo i 10 secondi diventa rosso.

**Test** (da un'estrazione dell'indice)
- `test_unit_web_proxy.py` e `test_unit_gabbia.py`: 254 passed, 3 skipped. I test della porta fissa rifatti sei volte di fila: sempre verdi.
- `test_unit_gabbia.py` e `test_unit_gabbia_lavoro.py` col secondo ascolto acceso davvero, su un altro indirizzo locale al posto di quello IPv6 che qui manca: 248 passed, 2 skipped. Sonda e lavoro funzionano quindi con due server.
- 12 mutanti miei: 9 uccisi, 3 vivi. Uno (errore EADDRNOTAVAIL non tollerato) è vivo solo qui, perché senza IPv6 il socket fallisce prima; dove IPv6 c'è, come di solito in CI, il test lo vede. Gli altri due sono in R-1122G-2.

**Riserve**
- **R-1122G-1 (BASSA)** — Su macOS non è provato niente di questa parte, e la sonda non prova il loopback IPv6, che era la seconda metà della nota del bot. Da scrivere fra le prove sul Mac, al primo giro: dalla gabbia, con un programma in ascolto su tutti gli indirizzi alla porta 47821, si deve arrivare solo al proxy, dai due indirizzi e anche dall'indirizzo di rete del Mac. Se «localhost» in Seatbelt comprende altri indirizzi, lì il proxy non ascolta. Rischio basso: serve un altro programma proprio su quella porta.
- **R-1122G-2 (COSMETICA)** — Due comportamenti giusti senza test: l'ordine di chiusura dei due ascolti, e i fili demoni del secondo (senza, `ferma()` aspetterebbe le connessioni aperte lì). Testi: riga di 144 colonne in `modules/gabbia/rete.py:5`; `modules/web/proxy.py:7` dice ancora che il proxy ascolta solo sul loopback IPv4.

**Rischio escluso (non verificato)**: il loopback IPv6 vero (in questo container non c'è, il test gira in CI); macOS e Seatbelt; i 34 rossi di `test_unit_web_browser.py`, che non ho rilanciato (qui manca bwrap); kernel e insieme largo, non rilanciati su questo diff.

Review #1128-G:

## VERDETTO: APPROVATO CON RISERVE

Review #1128-G — 2026-12-27 — due diff in fila sulla PR #561 (`claude/mac-gabbia-fetta3`, HEAD 1f44cfef). Il verdetto vale per tutti e due.
- **Diff A**, in stage: merge non committato di `claude/mac-gabbia-fetta2b` (45f260da, PR #560 riallineata a main 8d0f7764). 10 file, +327/−21. sha256 (`scripts/hash_diff_staged.sh`): `8a0dca534bce9a5f71d8b0bd6475b5c42d0d300914a9904a91eec519053a8ff4`, uguale prima e dopo.
- **Diff B**, patch da applicare dopo il commit di A: `sonda_cartelle.patch`, sha256 del file `a85c197098bb925fab122a7b40049e3d02338cf7dda02c70dc96c81796ea390b`, 3 file. Provata in una copia dello scratchpad, dove si applica senza scarti. Le righe citate qui sotto sono quelle dopo A e B.

Le riserve sono tre, tutte COSMETICHE, e non fermano nessuno dei due commit.

**Diff A: fedeltà**
- Ogni file tranne `reports/stato_progetto.md` e questa memoria è identico sia a main sia alla #560. Il codice della fetta 3 non cambia.
- Memoria del revisore: nessuna riga persa dai due lati, nessuna inventata.
- `reports/stato_progetto.md`: è la versione della #560 più le righe della #561. Le 7 righe della #560 che non ci sono più sono tutte sostituite da una versione aggiornata. Nessuna riga doppia. Le PR aperte dell'elenco corrispondono a quelle su GitHub.
- Dalla voce arriva il file delle trascrizioni, spento di default e fuori dalla cartella di Gas. Nella gabbia non si legge, perché sta sotto `/Users`.

**Diff B: elementi esaminati**
- `modules/gabbia/__init__.py:504` — la sonda prova ogni cartella vietata anche dal percorso del volume dati — rischio: falso FAIL su un Mac vero per i collegamenti fissi fra volume dati e radice — esito: ok. Il profilo vieta tutte e due le forme, quindi l'accesso è negato comunque macOS risolva il percorso. Una cartella che l'utente di Gas non riesce a elencare si salta. Per avere FAIL serve un `ls` riuscito, cioè un buco vero, o ucciso da un segnale.
- `modules/gabbia/__init__.py:72` — aggiunta `/private/var/folders` — rischio: cartella nell'elenco ma non nel profilo — esito: ok. Il profilo la vieta già, da tutti e due i percorsi, e `tests/test_unit_gabbia.py:128` ora lo controlla per ogni cartella.
- `modules/gabbia/__init__.py:85` — le prove durano al massimo 45 secondi — rischio: sonda troppo lenta — esito: ok. Con tutte e otto le cartelle presenti i comandi passano da 35 a 44, e la media permessa per comando da 1,29 a 1,02 secondi. A 0,35 secondi l'uno la sonda finisce in 14,9 secondi. Se il tempo non basta il doctor dice «non provata», non FAIL. Il limite di 80 secondi per tutto non cambia, quindi i 120 di `stato_gas` reggono.
- `modules/gabbia/__init__.py:615` — i file scritti fuori da una gabbia bucata restano, col comando per toglierli nel LEGGIMI — rischio: `sudo find … -delete` che cancella altro — esito: ok. Le due cartelle sono proprio quelle dove la sonda scrive (`modules/gabbia/__init__.py:460`). Provato con collegamenti a file e cartelle, una cartella piena, nomi con spazi e a capo: toglie solo le voci con quel nome, mai il bersaglio di un collegamento, non scende nelle sottocartelle e non svuota una cartella piena.
- `tests/test_unit_gabbia.py:801` — caso «si elenca solo dal volume dati» — rischio: test che non prova la strada nuova — esito: ok. Togliendo il volume dati, o lasciando solo quello, la suite diventa rossa.

**Test**
- Su A e B insieme: kernel 1453 PASS, 0 FAIL; gabbia e gabbia_lavoro 249 passed, 2 skipped.
- Su A: gabbia, web_proxy e gate 1113 passed, 3 skipped; trascrizioni e «Vado?» della voce 107 passed.
- 6 mutanti miei su B, tutti uccisi.

**Riserve**
- **R-1128G-1 (COSMETICA)** — Il LEGGIMI dice che i file rimasti «contengono solo un codice di prova»: sono vuoti, il codice sta nel nome. E la docstring di `sonda` (`modules/gabbia/__init__.py:364`) dice ancora che i resti li toglie la sonda dopo, senza l'eccezione: è uno dei due punti che il bot aveva citato.
- **R-1128G-2 (COSMETICA)** — La durata vera della sonda non la conosce nessuno. Al primo giro sul Mac va misurata con `time python3 gas.py doctor` e scritta nello stato: se si avvicina ai 45 secondi il margine va allargato.
- **R-1128G-3 (COSMETICA)** — Nello stato la riga di R-1121G-2 dice «serve una frase in più», ma la #562 l'ha già aggiunta (bff5214f). Basta «corretta nella #562», come per le altre.

**Merge della #561**: restano aperte su questo head le due MEDIE della verifica esterna sulla #562, corrette solo lì e già scritte nello stato. Serve il «mergia» dell'operatore, con la #562 subito dopo.

**Rischio escluso (non verificato)**: macOS, Seatbelt e sudo veri; il `find` di macOS (qui c'è quello GNU: per l'altro so dalle sue regole che cancella solo dentro la cartella in cui si trova e non segue i collegamenti); l'insieme largo, non rilanciato intero; la CI su A e B; handoff, ultimo_report e diff_sessione, che rigeneri dopo.

## §5 DELTA TEST DEL MOTORE

- `tests/test_unit_gabbia_lavoro.py` (nuovo): `106 passed`, da root e da utente normale.
- `tests/test_unit_gabbia.py`: `140 passed, 2 skipped` (#560) → `143 passed, 2 skipped`.
- `tests/test_unit_web_proxy.py`: `107 passed` (#560) → `112 passed, 1 skipped` (`::1` non esiste in questo container; il caso gira in CI).
- gabbia + gabbia_lavoro + web_proxy da utente senza privilegi (uid 65534) su 06c28e2c: `361 passed, 2 skipped`.
- Kernel: `=== RIEPILOGO: 1453 PASS, 0 FAIL ===`, rilanciato sull'albero di 9115e473, uguale alla #560.
- gabbia + gabbia_lavoro + web_proxy + telegram + sottofondo + claude_cli + gate + voice_server + voce_ascolto + manutenzione + dotenv + handoff_check sull'albero di 73169589: `2939 passed, 2 skipped`. Su 9115e473: telegram + sottofondo + claude_cli + gate + voice_server + voce_ascolto + manutenzione + dotenv `2559 passed`, più gabbia, gabbia_lavoro e web_proxy coi numeri qui sopra.
- 94 mutanti miei sul codice nuovo: 93 uccisi, vivo solo `--no-ext-diff` (equivalente); altri del revisore nei verdetti. Sul proxy: 8 su 8 uccisi.
- Giro intero col programma `claude` vero e un token finto: errore di login detto bene, niente lasciato in giro.

## §6 STATO CI

Run sul ramo al momento della scrittura (`gh api repos/Gasss23/Gas/actions/runs?branch=claude/mac-gabbia-fetta3`):

```
51984550385 verifica-bot 1f44cfef completed skipped
51984548514 CI 1f44cfef completed success
51909751456 verifica-bot eb7fce35 completed skipped
51909749278 CI eb7fce35 completed success
51905142292 verifica-bot 45dd288c completed skipped
51905140690 CI 45dd288c completed success
51903194488 verifica-bot 076748e4 completed skipped
51903191005 CI 076748e4 completed success
51901968324 verifica-bot be30754b completed skipped
51901966288 CI be30754b completed success
51899784172 verifica-bot c026c037 completed skipped
51899782694 CI c026c037 completed failure
51899699484 verifica-bot 54834d70 completed skipped
51899696145 CI 54834d70 completed failure
```

- 54834d70 (fetta 3) e c026c037 (report): `unit-suite` rossa per un test che falliva solo da utente normale (qui i test giravano da root).
- be30754b (correzione del test): run propria, verde.
- 3bf8a073 (punti della verifica esterna): nessuna run su questo SHA; il suo albero lo prova la run di 076748e4, dello stesso push.
- 076748e4 e 45dd288c (report): run proprie, come nell'elenco.
- 245f1821 (data del segno di arresto): nessuna run su questo SHA; il suo albero lo prova la run di eb7fce35, dello stesso push.
- eb7fce35 (report): run propria, verde.
- 73169589 (riallineamento) e 06c28e2c (note sulla #560): nessuna run su questi SHA; il loro albero lo prova la run di 1f44cfef, dello stesso push.
- 1f44cfef (report): run propria, verde.
- 0217f2de (secondo riallineamento) e 9115e473 (note del bot sulla #560): nessuna run su questi SHA; viaggiano nello stesso push di questo commit di report, la cui run ne prova l'albero.
- Commit di questo giro: run non ancora disponibile alla scrittura dell'handoff.
- Bot: non ancora lanciato alla scrittura dell'handoff; parte con l'etichetta `verifica`, messa dopo questo push (richiesta di M1 del 27-12).

## §7 RISERVE APERTE

- V-1 MEDIA della verifica esterna sulla #562 (https://github.com/Gasss23/Gas/pull/562#issuecomment-8086573718), sulla raccolta di questa fetta: chi lavora nella gabbia può falsificare la base del confronto e far sparire proprie modifiche dal diff. Quello che nasconde non arriva al codice vero, ma l'operatore non lo vede. Corretta nella #562: la base la manda Gas. È anche la V-1 MEDIA della verifica esterna su 1f44cfef (https://github.com/Gasss23/Gas/pull/561#issuecomment-8100282328).
- V-1 MEDIA del secondo giro della verifica esterna sulla #562 (https://github.com/Gasss23/Gas/pull/562#issuecomment-8087536672), sulla stessa raccolta: una cartella che non si apre fa sparire modifiche e il lavoro risulta riuscito. Corretta nella #562, da mergiare subito dopo questa.
- V-2 BASSA della verifica esterna su 1f44cfef: un `.gitattributes` nella copia rende illeggibile il diff di un file di testo senza dirlo. V-3 BASSA: il LEGGIMI dice che non c'è nessun servizio da riavviare, invece dopo il pull vanno riavviati il bot Telegram e il server della voce. Corrette nella #562.
- R-1121G-2 BASSA: con un lavoro nella gabbia in corso, «a che punto sei?» a voce e `/coda` dicono che non c'è nessun compito. Corretta nella #562.
- R-1128G-1 COSMETICA: due testi sui file di prova che restano (sono vuoti, il codice sta nel nome). Nella #562.
- R-1128G-2 COSMETICA: la durata vera della sonda non è mai stata misurata; prova scritta in «Da fare sul Mac».
- R-1122G-1 BASSA (e V-4 della verifica esterna sulla #560): su macOS non è provato che dalla gabbia si arrivi solo al proxy sulla porta 47821; prova scritta in «Da fare sul Mac».
- R-1122G-2 COSMETICA: ordine di chiusura dei due ascolti e fili demoni senza test; due testi. Nella #562.
- V-2 BASSA della verifica esterna su 076748e4: se il processo che segue il lavoro muore (finestra del Terminale chiusa, spegnimento), quello che gira nella gabbia continua, senza rete, e `ferma` dice che non c'è nessun lavoro; le sue modifiche le toglie il lavoro dopo, senza dirlo. `blocca` lo uccide. Fetta 4.
- V-6 COSMETICA: su Telegram «/sblocca non ancora» sblocca lo stesso. Fetta 4.
- R-1111G-1 BASSA: Ctrl-C nell'istante prima che il lavoro prenda il lucchetto dice «fermo» ma non ferma (un secondo Ctrl-C esce). R-1111G-2 BASSA: un test di Telegram può mandare l'arresto a un lavoro vero, se la suite gira in `~/Gas` mentre ce n'è uno. R-1111G-3 COSMETICA: motivo impreciso con Ctrl-C durante la copia. Fetta 4.
- R-1108G-1 COSMETICA: due motivi poco chiari quando la raccolta delle modifiche fallisce (cartella temporanea non scrivibile, disco pieno). Fetta 4.
- R-1107G-3, resto: il `chmod` della raccolta non ha un test (fetta 4). Requisito della fetta 5: un token codificato apposta passa il controllo sulle modifiche.
- R-1105G-2, resto COSMETICA: `curl` che finisce da sé il suo tempo dà FAIL invece di un avviso (verso sicuro).
- R-1101G-2 BASSA: un `sudo` appeso può lanciare il kill dopo che il turno è passato ad altri. Limite dichiarato nel codice.
- Limiti dichiarati:
  - il token di Claude è leggibile dal codice che gira nella gabbia (per questo è dedicato), e un secondo `claude` lanciato lì dentro non entra nel conto;
  - di un lavoro fermato a metà l'uscita dei sotto-agenti nel conto è una stima dal testo;
  - il bot Telegram gestisce un messaggio alla volta: con una risposta in corso `/ferma` e `/blocca` aspettano; dal terminale no;
  - niente prova reale su macOS da qui.

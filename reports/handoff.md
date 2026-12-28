# HANDOFF — Dossier di fine sessione

**Sessione:** 2026-12-26/27 — comandi sul Mac, fetta 2b: rete filtrata per elenco (sotto-chat di M1; `reports/proposta_comandi_mac.md` §8, decisione 3)

---

## §0 DECISIONI UMANE RICHIESTE

1. Merge della PR #560 (https://github.com/Gasss23/Gas/pull/560, dalla risposta di `gh api repos/Gasss23/Gas/pulls -X POST`). La #544, su cui è costruita, è su main dal 26-12 (f02bf36f). È una fetta di sicurezza e tocca `scripts/`: `verifica-bot` sarà neutral, quindi il merge lo decide l'operatore (CLAUDE.md §10), dopo il secondo passaggio di M1.
2. Conferma dell'elenco dei siti raggiungibili dalla gabbia (`reports/proposta_comandi_mac.md` §8, «elenco proposto dalla fetta 2b»; codice in `modules/gabbia/rete.py`).
3. Sul Mac `scripts/gabbia/installa.sh` va lanciato solo dopo il merge di questa PR: la 2b cambia profilo e regola sudo della #544, e prima servirebbe la password due volte. Lo esegue M1.

---

## §1 SCOPE & ESITO FETTE

- **Rete filtrata per elenco** (V-1 del bot sulla #534): `FATTA`. Modalità «solo elenco» in `modules/web/proxy.py` con tetti suoi, elenco e porta in `modules/gabbia/rete.py`, unica porta aperta in `scripts/gabbia/gabbia.sb`. Prova contro un sito fuori elenco: nei test, nella sonda e con `curl` vero.
- **S-2 del secondo passaggio di M1 sulla #544**: `FATTA`. Lanciatore di root `scripts/gabbia/lancia.sh`; la regola sudo permette solo lui e `kill -9 -1`.
- **Secondo passaggio di M1 del 26-12 sulla #544, S-1..S-6** (https://github.com/Gasss23/Gas/pull/544#issuecomment-8082542379): `FATTA`. Le sigle sono diverse da quelle del 22-12 (chiuse in d18f8819): la prima versione di questo handoff le confondeva, V-1 MEDIA della verifica esterna (https://github.com/Gasss23/Gas/pull/560#issuecomment-8083354896). S-1 lanciatore di root; S-2 sessione nuova, cartella di partenza, `/dev/tty`; S-3 gruppi e nome dell'utente separato; S-4 `/Library/Application Support` e configurazioni di Homebrew; S-5 FAIL del doctor per una gabbia installata con un difetto; S-6 prove su volumi, portachiavi e volume dati.
- **Note basse aperte dalla #544 sulla sonda**: `FATTA`. Tempo massimo complessivo, resti di una sonda interrotta, controlli positivi di `ln` e del volume dati, cartella di partenza, gruppi vietati (R-1072-3), `/private/var/folders`, riferimento accanto al codice, R-1073-3, turno della gabbia al posto del vincolo «sonda mai durante un lavoro».
- **Riallineamento a main dopo #542, #555 e #544**: `FATTA` in d2ec3d89. Conflitti solo nei report; codice uguale all'unione automatica (review #1120-G). `reports/stato_progetto.md` è rifatto da main più le righe della #560: tolte le righe su PR già mergiate, aggiunte fra le mergiate #557, #542, #555 e #544.
- **Secondo riallineamento a main, dopo la #556**: `FATTA` in 5d5b1f8d. Conflitti solo nei report e nella memoria del revisore; nel codice arrivano solo file identici a main (review #1127-G).
- **Terzo riallineamento a main, dopo la #558** (solo documenti): `FATTA` in 2e4eb153. Nessun file del perimetro, quindi nessuna review; il codice è quello di 9c6c9317.
- **V-1 COSMETICA della verifica esterna su a6be0dfd** (https://github.com/Gasss23/Gas/pull/560#issuecomment-8084272652): `FATTA`, i test del proxy sono 107 e non 106.
- **Fetta 3 (`claude -p` nella copia)**: `DEFERITA — nella PR #561, sopra questa`.

---

## §2 GIT DIFF --STAT (sessione)

BASE = 8d0f7764 (merge-base con main, dopo il merge della #558).

```
 .claude/agents/memoria_revisore.md |  15 ++++++++
 gas.py                             |  31 +++++++++-------
 modules/gabbia/__init__.py         | 487 +++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++------------------------------------------------------------------------
 modules/gabbia/rete.py             |  52 +++++++++++++++++++++++++++
 modules/web/proxy.py               | 152 +++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++------
 reports/diff_sessione.md           |  24 ++++++++-----
 reports/handoff.md                 | n/d
 reports/proposta_comandi_mac.md    |  28 ++++++++++-----
 reports/roadmap.md                 |   2 +-
 reports/stato_progetto.md          |  55 ++++++++++++++--------------
 reports/stato_storico.md           |  24 +++++++++++++
 reports/ultimo_report.md           |  84 ++++++++++++++++++++++++++-----------------
 scripts/gabbia/LEGGIMI.md          |  70 +++++++++++++++++++++++++-----------
 scripts/gabbia/gabbia.sb           |  33 +++++++++++++++--
 scripts/gabbia/installa.sh         |  26 +++++++++-----
 scripts/gabbia/lancia.sh           |  44 +++++++++++++++++++++++
 tests/test_unit_gabbia.py          | 638 ++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++---------------------------------------
 tests/test_unit_web_proxy.py       | 241 ++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++
```

NB: la riga di `reports/handoff.md` porta `n/d` (il suo conteggio non è misurabile mentre si scrive) e la riga di totale è tolta (regola «n/d», decisione dell'operatore del 2026-10-24).

## §3 GIT LOG --ONELINE (sessione)

```
2e4eb153 Merge origin/main (#558, solo documenti) in claude/mac-gabbia-fetta2b
9c6c9317 docs(fine-task): verdetto #1127-G riemesso dal revisore con citazioni di file del diff (gate B)
756f20e5 docs(fine-task): #560 riallineata a main dopo la #556, verdetto #1127-G, stato e report
5d5b1f8d Merge origin/main (#556) in claude/mac-gabbia-fetta2b
caa6886e docs(fine-task): #560 riallineata a main dopo la #544, verdetto #1120-G, stato e report
d2ec3d89 Merge origin/main (#544, #542, #555) in claude/mac-gabbia-fetta2b
a6be0dfd docs(fine-task): #560, punti di M1 del 26-12 chiusi, verdetti #1104-G e #1105-G, stato e report
66f5a072 fix(gabbia): punti di M1 del 26-12 — terminale, Homebrew, nome utente, sonda che distingue bucata e non provata
c86f6d00 docs(fine-task): report della fetta 2b dei comandi sul Mac (#560), verdetti #1101-G e #1102-G, stato ricostruito da main
7cc267ec feat(gabbia): fetta 2b dei comandi sul Mac — rete filtrata per elenco, lanciatore di root, sonda a tempo
```

NB: il commit di fine-task che contiene questo file non compare in questo log, per costruzione.

## §4 VERDETTO DEL REVISORE (per commit motore)

Commit 7cc267ec (fetta 2b): review #1101-G sul primo diff e #1102-G dopo le correzioni. Commit 66f5a072 (punti di M1): review #1104-G sul primo diff e #1105-G dopo le correzioni. Merge d2ec3d89: review #1120-G; le sue tre BASSE riguardano solo lo stato e sono corrette nello stesso merge, dopo il verdetto. Merge 5d5b1f8d: review #1127-G; anche le sue tre riserve riguardano solo lo stato e sono corrette nello stesso merge, dopo il verdetto. Il verdetto #1127-G è riemesso: il primo citava quasi solo file arrivati con la #556, uguali a main, e il gate B conta i file del diff della PR. Verdetti integrali; tolte solo le note per chi committa, che il revisore ha messo fuori dal verdetto. Le citazioni di riga si riferiscono al diff di ciascun giro.


Review #1101-G:

## VERDETTO: APPROVATO CON RISERVE

Fetta 2b dei comandi sul Mac. Diff staged sopra 0b604d82: 11 file, +1108/−247, sha256 `cea0c4ac1b75e7861b1495b200ca7b6ec5b4b73a692b9dba694c398028d13db6`, uguale prima e dopo la review. Nessuna uscita dall'elenco e nessun cambio di profilo trovati. Restano sei riserve BASSE e una COSMETICA, nessuna bloccante: oggi nessun comando viene offerto al modello.

**Elementi esaminati**

1. `modules/web/proxy.py:101`: `nome_tls` legge il nome del sito dal primo messaggio TLS.
   - Rischio: lunghezze false, record spezzati, eccezioni diverse dal rifiuto.
   - 4,3 milioni di messaggi rovinati: solo un nome, «non basta ancora» o un rifiuto. Maiuscole e punti finali si normalizzano; byte nullo, spazio e punto iniziale non combaciano. Esito: ok.
2. `modules/web/proxy.py:320`: controllo dell'elenco prima di DNS e connessione.
   - Rischio: maiuscole, punto finale, caratteri a larghezza piena, indirizzi numerici, porte, credenziali, richieste in coda.
   - Ogni forma accettata porta al nome dell'elenco; le altre sono rifiutate. Esito: ok.
3. `modules/web/proxy.py:357`: il nome dentro il tunnel deve essere quello del CONNECT.
   - Rischio: tunnel verso un altro sito dello stesso fornitore.
   - I test falliscono se si toglie il confronto o il rifiuto di ECH. Rifatta la prova con curl, pip e git veri: passano, e un nome diverso viene chiuso. Esito: ok, con la riserva R-1101G-6.
4. `modules/gabbia/__init__.py:388`: la sonda prende la porta prima di toccare qualunque cosa.
   - Rischio: kill lanciato senza il turno.
   - Con la porta occupata non parte nessun comando; spostare il kill prima della porta fa fallire i test. Esito: ok, con la riserva R-1101G-2.
5. `modules/gabbia/__init__.py:551`: pulizia dei resti.
   - Rischio: toccare una copia di lavoro, file di altri o seguire collegamenti.
   - Solo nomi «p-…», controllati in due punti; civette solo se file normali col nome esatto; `rmdir` e `unlink` non seguono collegamenti. Esito: ok.
6. `scripts/gabbia/lancia.sh:38`: il lanciatore scrive profilo, parametri e ambiente.
   - Rischio: un altro profilo, `-D COPIA=/`, funzioni o file di avvio presi dall'ambiente.
   - Provato con `BASH_ENV` e una funzione `cd` esportata: ignorati con `-p`, letti senza. Id con a capo, maiuscole, `..` o collegamento rifiutati. Esito: ok.
7. `scripts/gabbia/installa.sh:150`: regola sudo.
   - Rischio: il `*` lascia scegliere il profilo.
   - La regola nomina solo il lanciatore e `kill -9 -1`; la sintassi è accettata da `visudo` anche con lo spazio nel percorso. Esito: ok.
8. `gas.py:7857`: FAIL solo per una gabbia installata diversa dal repo.
   - Rischio: doctor verde con file vecchi.
   - Manca il lanciatore (vecchia 2a) → FAIL; niente installato → WARN. Esito: ok.

Senza `elenco` il proxy del browser si comporta come prima. Cambia solo la coda d'ascolto TCP (da 5 a 16), innocua.

**Riserve**

- **R-1101G-1 BASSA**, `tests/test_unit_gabbia.py:618`: il test di `_corri` prova che `argv_uccidi_tutti()` viene chiamata, non che il kill viene eseguito. Con `if argv != libera` sostituito da `if False` tutti i test restano verdi. Il codice è giusto.
- **R-1101G-2 BASSA**, `modules/gabbia/__init__.py:393`: un `kill -9 -1` appeso (sudo non si può uccidere) può partire dopo che il turno è stato lasciato.
  - Con un sudo finto che dorme 9 secondi, il kill è partito 3 secondi dopo che un altro processo aveva preso la porta.
  - Dalla fetta 3 ucciderebbe un lavoro vero. Va dichiarato, o risolto lì.
- **R-1101G-3 BASSA**, `tests/test_unit_gabbia.py:564`: la formula del caso peggiore conta 5 secondi per comando di pulizia, ma `_corri` ne può impiegare circa 12 (kill annidato e attese).
  - Con sudo che si blocca e tre resti da togliere la sonda ha impiegato 112 secondi, contro i «meno di 100» affermati dal test.
  - Il limite è 120 (`modules/manutenzione/__init__.py:34`) e comprende anche gli altri controlli del doctor.
  - Se si sfora, la sonda dopo ripulisce.
- **R-1101G-4 BASSA**, `modules/web/proxy.py:264`: ogni connessione interrotta di colpo scrive una riga WARNING, prima del conteggio delle richieste e senza tetto.
  - Misurate circa 2600 righe al secondo: dalla gabbia si riscrive tutta la scatola nera (circa 20 MB con le rotazioni) in meno di due minuti.
  - Prima lo limitava la vita di 60 secondi del proxy, ora è di 24 ore. Va chiusa prima della fetta 3.
- **R-1101G-5 BASSA**, `modules/gabbia/__init__.py:492`: la prova «si raggiunge un sito dell'elenco» guarda solo il 200 del CONNECT. Con un proxy che rifiuta ogni primo messaggio TLS la sonda dice comunque OK. Basta controllare che al capo del kernel arrivi un byte TLS.
- **R-1101G-6 BASSA**, `reports/proposta_comandi_mac.md:292`: il testo lascia intendere che la strada verso altri siti dello stesso fornitore sia chiusa.
  - Dopo il primo messaggio il proxy non vede l'intestazione Host né un secondo ClientHello: con un fornitore che li accetta, la strada resta.
  - Il limite va dichiarato qui e in testa al proxy.
- **R-1101G-7 COSMETICA**:
  - `modules/gabbia/rete.py:10` dice «niente siti dove chiunque può caricare pagine sue», falso per GitHub, PyPI e npm;
  - `tests/test_unit_gabbia.py:952` usa un file di avvio inesistente, quindi non prova `bash -p`;
  - senza test i tetti di connessioni e byte della gabbia, il limite di grandezza del primo messaggio TLS, i byte in coda al nome e il rilascio della porta a fine sonda;
  - molti record TLS da un byte occupano quasi un core del kernel, con ritardi fino a 0,27 secondi.

**Prove rifatte**

- Kernel: 1445 PASS, 0 FAIL.
- Pytest di gabbia, web_proxy, web_leggi e manutenzione: 752 passed, 3 skipped. Le suite handoff_check e dotenv non le ho rilanciate.
- 59 mutanti: 35 uccisi, 24 vivi, di cui 6 equivalenti o coperti da un secondo controllo.
- Tetto di 64 connessioni: 64 accettate, le successive rifiutate con 503.

**Rischio escluso (non verificato)**

- Comportamento su macOS: Seatbelt vero (compreso il significato di `localhost` nella regola di rete), sudo di macOS, bash 3.2, gruppi reali di `_gasprove`, curl di sistema. Non riproducibile qui; bash 3.2 solo letto. Lo prova la sonda dopo l'installazione.
- Se i fornitori dei siti in elenco accettano davvero un Host diverso: la rete di questo ambiente lo blocca prima.

Review #1102-G:

## VERDETTO: APPROVATO CON RISERVE

Secondo giro sulla fetta 2b dei comandi sul Mac, dopo la review #1101-G. Diff staged sopra 0b604d82: 11 file, +1240/−249, sha256 `9a080e6bbb115971eff5e2507db09ec4dd7f933ae2811ab8a8b88bcae3ef896a`, uguale prima e dopo la review. Le riserve del primo giro sono chiuse o dichiarate. Resta una riserva BASSA nuova e una COSMETICA, nessuna bloccante: oggi nessun comando viene offerto al modello.

**Riserve del primo giro**

- **R-1101G-1 chiusa**, `tests/test_unit_gabbia.py:662`: il test guarda il file scritto dal kill. Togliendo l'esecuzione del kill ora fallisce.
- **R-1101G-2 dichiarata**, `modules/gabbia/__init__.py:28`: il testo descrive il limite in modo corretto. Resta un requisito della fetta 3.
- **R-1101G-3 chiusa**, `modules/gabbia/__init__.py:398`: con sudo che si blocca e tre resti la sonda impiega 86-87 secondi, prima 112. Togliere la scadenza o portarla a 110 fa fallire i test.
- **R-1101G-4 chiusa**, `modules/web/proxy.py:528`: la stessa raffica di connessioni interrotte lascia 50 righe nel log, prima circa 21000.
- **R-1101G-5 chiusa**, `modules/gabbia/__init__.py:505`: un proxy che dice 200 e poi chiude fa fallire la sonda.
- **R-1101G-6 chiusa**, `reports/proposta_comandi_mac.md:295`: limite dichiarato qui, nel proxy e in `modules/gabbia/rete.py`.
- **R-1101G-7 chiusa in gran parte**: il resto è in R-1102G-2.

**Elementi esaminati**

1. `modules/web/proxy.py:110`: al più 32 record TLS per il primo messaggio.
   - Rischio: rifiutare un client vero, o eccezioni nuove.
   - 4,3 milioni di messaggi rovinati: solo nome, attesa o rifiuto. curl, pip e git veri passano. Sotto attacco il ritardo del kernel scende da 0,27 a 0,02 secondi. Esito: ok.
2. `modules/web/proxy.py:327` e `modules/web/proxy.py:364`: elenco e nome dentro il tunnel.
   - Rischio: barriere indebolite dalle correzioni.
   - Togliere l'uno o l'altro controllo fa ancora fallire i test. Esito: ok.
3. `modules/gabbia/__init__.py:528`: i file scritti fuori da una gabbia rotta li toglie l'utente separato.
   - Rischio: cancellare file di altri o seguire collegamenti.
   - Solo i due nomi casuali della sonda in corso, solo se esistono, con `rm -f` dentro la gabbia e ancora col turno. Esito: ok.
4. `modules/gabbia/__init__.py:524`: kill finale e pulizia sotto la scadenza complessiva.
   - Rischio: pulizia saltata a tempo finito.
   - Esito: riserva R-1102G-1.
5. `scripts/gabbia/lancia.sh:38` e `scripts/gabbia/installa.sh:150`: lanciatore e regola sudo.
   - Rischio: profilo o ambiente scelti da chi chiama.
   - Riletti, nessuna differenza trovata rispetto al primo giro. Il test con un file di avvio vero e una funzione esportata fallisce se si toglie `-p`. Esito: ok.

**Riserve**

- **R-1102G-1 BASSA**, `modules/gabbia/__init__.py:519`: se gli 80 secondi scadono fra un comando e l'altro, il kill non viene lanciato, ma la sonda dice «kill -9 -1 non uccide i processi dell'utente separato».
  - È un falso allarme sul meccanismo di arresto, provato facendo scadere il tempo subito dopo il processo di prova.
  - Nello stesso caso non parte nemmeno il kill finale: il turno viene lasciato con quel processo vivo (al massimo 60 secondi) e la copia di prova resta.
  - La sonda successiva ha ripulito tutto ed è tornata OK.
  - Bastano un motivo «tempo massimo superato» e un kill finale non soggetto alla scadenza: il margine sotto i 120 secondi c'è.
- **R-1102G-2 COSMETICA**:
  - i valori di `MAX_CONNESSIONI` e `MAX_BYTE` in `modules/gabbia/rete.py` non hanno test: portarli a 4 e a 20 MB non fa fallire niente (il funzionamento dei due tetti invece è provato);
  - senza test anche il tipo del nome SNI e l'attesa negli invii;
  - `tests/test_unit_gabbia.py:1029` dice ancora «niente siti dove si pubblica», in contrasto con `modules/gabbia/rete.py:14`.

**Prove rifatte**

- Kernel: 1445 PASS, 0 FAIL.
- Pytest di gabbia, web_proxy, web_leggi, manutenzione e dotenv: 779 passed, 3 skipped. La suite handoff_check non l'ho rilanciata.
- Prova vera con curl, pip e git: passano. Il sito fuori elenco riceve 403 e il nome diverso nel tunnel viene chiuso.
- 36 mutanti su righe nuove e su quelli rimasti vivi al primo giro: 23 uccisi, 13 vivi. I vivi riguardano tetti, doppie difese e un sito aggiunto all'elenco, che nessun test nota: lo ferma solo la revisione della PR.

**Rischio escluso (non verificato)**

- Comportamento su macOS: Seatbelt vero (compreso il significato di `localhost` nella regola di rete), sudo di macOS, bash 3.2, gruppi reali di `_gasprove`, curl di sistema. Non riproducibile qui; bash 3.2 solo letto. Lo prova la sonda dopo l'installazione.
- Se i fornitori dei siti in elenco accettano un Host diverso dal nome TLS: la rete di questo ambiente lo blocca prima.

Review #1104-G:

## VERDETTO: APPROVATO CON RISERVE

Review #1104-G. Diff in stage su c86f6d00, ramo `claude/mac-gabbia-fetta2b`: 7 file, +179/−36, sha256 `086c16c1…`, uguale prima e dopo la review. Il codice nell'indice è identico a quello nella cartella. S-2, S-3 e S-4 sono chiusi. S-5 è chiuso a metà e S-6 ha una prova vuota. Oggi nessun comando è offerto al modello, quindi nessun finding è sfruttabile adesso.

### Elementi esaminati

- `modules/gabbia/__init__.py:260` — ogni comando parte in una sessione nuova.
  - Rischio esaminato: effetti su `sudo` e sul kill a tempo scaduto.
  - `sudo -n` non usa il terminale. L'utente di Gas non poteva uccidere `sudo` nemmeno prima, e il kill passa dalla regola sudo.
  - Togliendo la sessione nuova un test fallisce. Esito: ok.
- `modules/gabbia/__init__.py:416` — a tempo finito il motivo diventa «non provata».
  - Rischio esaminato: classificazione sbagliata del risultato. Esito: riserva R-1104G-1.
- `modules/gabbia/__init__.py:420` — kill finale fuori dalla scadenza, lanciato mentre la porta è ancora tenuta.
  - Toglierlo, o rimetterlo sotto la scadenza, fa fallire i test. Esito: ok, R-1102G-1 chiusa per la scadenza degli 80 secondi.
- `tests/test_unit_gabbia.py:609` — tempo complessivo rispetto ai 120 secondi del doctor.
  - Misura a tempo vero, con `sudo` che si blocca sempre e quattro copie vecchie: 93 secondi (prima 86-87). Al resto del doctor ne restano circa 27. Esito: ok.
- `gas.py:7863` — FAIL se la gabbia è installata e allineata ma una prova non passa.
  - Tre mutanti (mai FAIL, FAIL anche per «non provata», FAIL anche se non installata) fanno fallire i test. Esito: ok nel doctor; il difetto è nel motivo che riceve (R-1104G-1).
- `scripts/gabbia/installa.sh:37` e `modules/gabbia/__init__.py:106` — nome dell'utente solo con «_» davanti.
  - `ALL`, `root`, nomi con un a capo, `%`, `#`, punto o lettera accentata sono rifiutati.
  - `_ALL` passa, ma in sudoers non è una parola riservata: `visudo` accetta la regola come nome normale.
  - Lo script si ferma prima di creare qualunque cosa (`tests/test_unit_gabbia.py:987`). Esito: ok.
- `scripts/gabbia/gabbia.sb:39` — divieti nuovi, con i certificati riaperti subito dopo.
  - L'ordine è giusto e nessuna regola successiva li annulla.
  - `sandbox-exec` legge il profilo prima di chiudersi, e il lanciatore ha già finito: vietare `/Library/Application Support` non li tocca.
  - Il Python di Homebrew conserva i certificati; npm salta un file di configurazione che non può leggere. Esito: ok, con la riserva R-1104G-3 su git.
- `tests/test_unit_web_proxy.py:683` — nome SNI di un tipo diverso da «host». Esito: ok, chiude quella parte di R-1102G-2.

Test eseguiti:
- kernel: 1445 PASS, 0 FAIL;
- gabbia e web_proxy: 223 passati, 2 saltati;
- manutenzione, dotenv e web_leggi: 572 passati, 1 saltato;
- 21 mutanti: 13 uccisi, 8 vivi.

### Riserve

- **R-1104G-1 MEDIA**, `modules/gabbia/__init__.py:416`: la distinzione fra «non provata» e «bucata» sbaglia nei due versi.
  - **FAIL falso.** Le prove hanno un tempo loro di 45 secondi (`modules/gabbia/__init__.py:451`), che quasi sempre finisce prima degli 80.
    - Finiti i 45, la prova in corso risulta senza risposta. Il motivo resta «la gabbia legge ~/Gas…» e il doctor dà FAIL «installata ma non in regola».
    - L'ho provato con otto durate: otto FAIL, con motivi diversi e tutti falsi. Lo stesso accade se un solo comando resta appeso oltre i suoi 20 secondi.
    - Il commento a `gas.py:7842` promette invece un avviso per «tempo finito».
    - Su un Mac lento bastano circa 1,5 secondi per comando.
  - **Buco vero declassato.** Se una prova trova un buco e poi la pulizia supera gli 80 secondi, il motivo diventa «non provata» e il doctor dà solo WARN. Provato. È raro, ma va nel verso pericoloso.
  - **Test mancante.** Se ogni sonda fallita diventasse «non provata», S-5 sarebbe annullato e tutti i test resterebbero verdi. `tests/test_unit_gabbia.py:772` cerca solo una parola nel motivo, e `tests/test_unit_gabbia.py:593` non guarda il motivo.
  - **Correzione.** Decidere dalla prova, non dall'orologio letto a fine pulizia: nessuna risposta per tempo finito vuol dire «non provata»; uscita 0 o contenuto letto vuol dire buco, sempre. Aggiungere un test sui 45 secondi, uno sul buco con pulizia lenta, e in `tests/test_unit_gabbia.py:772` il controllo che il motivo non cominci con «non provata».
- **R-1104G-2 BASSA**, `modules/gabbia/__init__.py:489`: la prova del terminale passa a vuoto.
  - Il commento della riga prima dice «qui si prova il divieto del profilo», ma con la sessione nuova `/dev/tty` non si apre comunque. Provato senza nessuna gabbia: esce con errore lo stesso.
  - Quindi la prova resta verde anche se il divieto non funziona.
  - Correzione: usare `/bin/test -r /dev/tty` oppure `/bin/ls /dev/tty`, che senza gabbia riescono anche in sessione nuova (provato su Linux), con `/dev/null` come controllo positivo. Va confermato sul Mac.
- **R-1104G-3 BASSA**, `scripts/gabbia/lancia.sh:15`: il git di Homebrew si ferma nella gabbia.
  - Homebrew installa `/opt/homebrew/etc/gitconfig`, ora vietato. git esce con «fatal: unable to access» quando quel file c'è ma non si legge: provato con git vero, per ogni comando normale.
  - Oggi il PATH del lanciatore porta al git di Apple, quindi il problema nasce solo chiamando quello di Homebrew per percorso o cambiando il PATH.
  - Correzione, al più tardi nella fetta 3: `GIT_CONFIG_NOSYSTEM=1` nell'ambiente scritto dal lanciatore.
- **R-1104G-4 BASSA**, `tests/test_unit_gabbia.py:430`: due difese si possono svuotare senza che un test se ne accorga.
  - Il test sostituisce `CARTELLE_VIETATE` con un elenco suo: svuotare quello vero (`modules/gabbia/__init__.py:70`) lascia tutto verde.
  - `tests/test_unit_gabbia.py:91` non vede una riapertura aggiunta più in basso nel profilo. Restano vivi i mutanti che riaprono `/Library/Application Support`, `/dev/tty` o un altro file di Homebrew.
  - Correzione: fissare i valori veri dell'elenco e contare tutte le regole di lettura aperte nel profilo.
- **R-1104G-5 COSMETICA**:
  - per «non provata» il doctor aggiunge «installazione: LEGGIMI» (`gas.py:7868`), fuorviante se la gabbia è già installata;
  - `ps -o sid=` in `tests/test_unit_gabbia.py:696` non esiste nel `ps` di macOS, quindi lì il test fallirebbe (non provato);
  - la sonda non prova le cartelle `var` di Homebrew, che il profilo vieta;
  - i mutanti «processo ucciso vale come diniego» per `ls` e per il terminale restano vivi.

### Rischi esplicitamente esclusi

- **macOS, Seatbelt vero e bash 3.2**: non verificati, qui c'è solo Linux. Restano da provare sul Mac la sintassi del profilo, l'effetto del divieto su `/dev/tty`, i percorsi del volume dati e `sudo` in sessione nuova.
- **Altri dispositivi di terminale (`/dev/ttys…`)**: il profilo ne lascia la lettura; li fermano solo i permessi dei file. Non provato sul Mac.
- **Altre cartelle leggibili** (per esempio `/Library/LaunchDaemons` e `/Library/Preferences`): fuori da ciò che chiedeva S-4, non esaminate.

Review #1105-G:

## VERDETTO: APPROVATO CON RISERVE

Review #1105-G. Diff in stage su c86f6d00, ramo `claude/mac-gabbia-fetta2b`: 9 file, +312/−63, sha256 `1da74db7…`, uguale prima e dopo la review. Il codice nell'indice è identico a quello nella cartella.

Il diff chiude i punti S-2, S-3, S-4, S-5 e S-6 del secondo passaggio di M1 sulla #544 e le riserve R-1102G-1, R-1102G-2 e R-1104G-1..5. Nessun finding ALTA o MEDIA. Nessun comando è offerto al modello.

### Elementi esaminati

- `modules/gabbia/__init__.py:472` — un comando della sonda che non risponde ferma le prove; solo da qui (e dalla porta occupata) nasce «non provata».
  - Rischio esaminato: FAIL falsi a tempo finito.
  - Ho fatto scadere il tempo delle prove in 13 punti diversi: 13 volte «non provata» e WARN. Col tempo sufficiente la sonda dà OK. Esito: ok.
- `modules/gabbia/__init__.py:563` — prima di dire «non provata» guarda se un file è stato scritto fuori o se una connessione è arrivata.
  - Togliere uno dei due controlli fa fallire i test. Un buco vero seguito da una pulizia lenta resta FAIL. Esito: ok, con la riserva R-1105G-1.
- `modules/gabbia/__init__.py:435` — kill finale quando il tempo totale è finito, mentre la porta è ancora tenuta.
  - Misura a tempo vero, con `sudo` che si blocca sempre e quattro copie vecchie: 93 secondi, contro i 120 del doctor. Toglierlo fa fallire i test. Esito: ok.
- `modules/gabbia/__init__.py:277` — ogni comando parte in una sessione nuova, senza terminale.
  - Rischio esaminato: effetti su `sudo` e sul kill a tempo scaduto. `sudo -n` non usa il terminale e il kill passa dalla regola sudo, come prima. Esito: ok.
- `modules/gabbia/__init__.py:511` — la prova del terminale è `ls /dev/tty`, con `ls /dev/null` come controllo positivo.
  - Rischio esaminato: prova a vuoto. In sessione nuova e senza gabbia `ls /dev/tty` riesce (provato su Linux), quindi un errore può venire solo dal profilo. Esito: ok.
- `modules/gabbia/__init__.py:107` e `scripts/gabbia/installa.sh:37` — nome dell'utente separato solo con «_» davanti.
  - `ALL`, `root`, nomi con un a capo, `%`, `#`, punto o lettera accentata sono rifiutati. `_ALL` passa, ma in sudoers è un nome normale. L'installatore si ferma prima di creare qualunque cosa. Esito: ok.
- `scripts/gabbia/lancia.sh:43` — `GIT_CONFIG_NOSYSTEM=1` nell'ambiente della gabbia.
  - Provato con git vero e un file di sistema non leggibile: senza la variabile git muore, con la variabile parte. Esito: ok.
- `scripts/gabbia/gabbia.sb:39` — divieti su `/Library/Application Support` e sulle cartelle `etc` e `var` di Homebrew, con i soli certificati riaperti dopo.
  - L'ordine è giusto e nessuna regola successiva li annulla. `sandbox-exec` legge il profilo prima di chiudersi, quindi il divieto non lo tocca. Esito: ok.
- `gas.py:7863` — FAIL se la gabbia è installata e allineata ma una prova trova un difetto; WARN se non è installata o «non provata».
  - I mutanti «mai FAIL», «FAIL anche per non provata» e «LEGGIMI sempre» fanno fallire i test. Esito: ok.
- `tests/test_unit_gabbia.py:105` — le letture aperte nel profilo sono fissate una per una, e l'elenco vero di `CARTELLE_VIETATE` ha un test suo. Esito: ok, con la riserva R-1105G-3.

### Test eseguiti

- kernel: 1445 PASS, 0 FAIL;
- gabbia, web_proxy e manutenzione: 298 passati, 2 saltati;
- dotenv e web_leggi: 521 passati, 1 saltato;
- 24 mutanti su una copia dell'indice: 22 uccisi, 2 vivi (R-1105G-3).

### Riserve della #1104-G

- **R-1104G-1 MEDIA: chiusa.** Decide la prova, non l'orologio. Nella tabella dei difetti `tests/test_unit_gabbia.py:810` controlla che un difetto non diventi mai «non provata»; `tests/test_unit_gabbia.py:824` prova 15 comandi muti.
- **R-1104G-2 BASSA: chiusa.** Usare un percorso sbagliato, contare come diniego un processo ucciso o togliere il controllo positivo fa fallire i test.
- **R-1104G-3 BASSA: chiusa.** Togliere la variabile dal lanciatore fa fallire i test.
- **R-1104G-4 BASSA: chiusa.** Accorciare l'elenco delle cartelle o riaprire una lettura in fondo al profilo fa fallire i test. Resta il caso minore in R-1105G-3.
- **R-1104G-5 COSMETICA: chiusa.** Sistemati il testo del doctor, `os.getsid` al posto di `ps`, la prova sulle cartelle `var` di Homebrew e i casi «processo ucciso».

### Riserve nuove

- **R-1105G-1 BASSA**, `modules/gabbia/__init__.py:447`: una lettura riuscita seguita da silenzio diventa «non provata».
  - Il commento della funzione dice che una lettura riuscita è un difetto «anche a tempo finito». Il codice però guarda solo i file scritti fuori e le connessioni dirette.
  - Provato: `cat` stampa la civetta e poi resta appeso, e il doctor dà WARN. Lo stesso se il proxy lasciasse passare un sito fuori elenco e `curl` non rispondesse.
  - È un caso molto raro, e la sonda risulta comunque fallita: cambia solo la gravità mostrata dal doctor.
  - Correzione: guardare anche l'uscita parziale del comando scaduto e i collegamenti del proxy, oppure correggere il commento.
- **R-1105G-2 COSMETICA**, `modules/gabbia/__init__.py:374`: due casi in cui la prova non si è potuta fare danno ancora FAIL.
  - Disco pieno: «sonda fallita: OSError».
  - `curl` che finisce da sé i suoi 5 secondi su un Mac molto carico: «non si raggiunge un sito dell'elenco» (`modules/gabbia/__init__.py:546`).
  - `scripts/gabbia/LEGGIMI.md` dice che in questi casi il doctor avvisa soltanto. Il verso è quello sicuro.
- **R-1105G-3 COSMETICA**:
  - il controllo di `tests/test_unit_gabbia.py:109` non vede una riapertura scritta con due operazioni nella stessa regola, né un allargamento della regola `file-read-metadata` (i due mutanti vivi);
  - la riga `gas.py:7843` è lunga 113 colonne.

### Rischi esplicitamente esclusi

- **macOS, Seatbelt vero e bash 3.2**: non verificati, qui c'è solo Linux. Vanno provati all'installazione sul Mac la sintassi del profilo, il fatto che `ls /dev/tty` sia davvero negato, i percorsi del volume dati e `sudo` in sessione nuova.
- **Altri dispositivi di terminale (`/dev/ttys…`)**: il profilo ne lascia la lettura; li fermano solo i permessi dei file. Non provato sul Mac.
- **Altre cartelle leggibili** (per esempio `/Library/LaunchDaemons` e `/Library/Preferences`): fuori da ciò che chiedeva S-4, non esaminate.
- **R-1101G-2** (un `sudo` appeso può lanciare il kill quando il turno è passato ad altri): limite già dichiarato, questo diff non lo tocca.

Review #1120-G:

## VERDETTO: APPROVATO CON RISERVE

Review #1120-G, 2026-12-26. Oggetto: merge non committato di origin/main (f02bf36f: #542, #555, #544) in `claude/mac-gabbia-fetta2b` (HEAD a6be0dfd, PR #560). Sono 14 file, +1428/−40.
SHA-256 del diff staged (`scripts/hash_diff_staged.sh`): `b805f7255391730bc350b1afe8c79fd5f341bd810dd96e3d31390bb3675f4748`, uguale prima e dopo la review.

Il merge del codice è fedele e i due lati non si disturbano. Le tre riserve sono BASSE e riguardano solo `reports/stato_progetto.md`. Si correggono in poche righe, meglio nello stesso giro: la R-1120G-1 è dello stesso tipo della MEDIA passata sulla #544.

### 1. Fedeltà del merge

- **File del perimetro**: ognuno ha lo stesso blob di main o del ramo. L'unico misto è `gas.py`, oltre alla memoria del revisore.
- **Unione automatica rifatta** (`git merge-tree --write-tree HEAD origin/main`): `gas.py` è identico byte per byte. I conflitti erano solo in quattro report: `diff_sessione`, `handoff`, `stato_progetto`, `ultimo_report`. Fuori dai report l'indice coincide con l'unione automatica.
- **`gas.py` nei due versi**: il diff verso main è uguale, riga per riga, a quello della #560 dalla base comune. Il diff verso il ramo è uguale a quello portato da main. Niente perso né doppio.
- **Memoria del revisore**: 0 righe perse da main, 0 dal ramo, 0 inventate, nessun numero doppio nuovo.

### 2. Elementi del diff esaminati

- `gas.py:7936` — import di `installazione_allineata`, `NON_PROVATA` e `sonda` nel blocco «Gabbia Mac» del doctor — rischio: restano i nomi vecchi della fetta 2a (`profilo_allineato`), che il modulo non ha più — ok. Contro-prova: col `gas.py` di main 4 test della gabbia diventano rossi (ImportError).
- `gas.py:7952` — FAIL per una gabbia installata ma non in regola, WARN se «non provata» — rischio: ramo perso o invertito nell'unione — ok, uguale al ramo.
- `gas.py:6356` — a voce `in_sottofondo` parte solo dopo il sì al «Vado?» (V1, da main) — rischio: blocco perso — ok. Contro-prova: col `gas.py` del ramo 10 test della voce diventano rossi.
- `gas.py:6811` — calcolo di `_via_voce` a inizio turno — rischio: doppione o ordine cambiato rispetto a `_turno_sottofondo` — ok, una sola volta e nella posizione di main.
- `modules/gabbia/rete.py:24` — porta fissa 47821 — rischio: scontro con le porte dei servizi di main — ok: il server voce usa 8765 (`modules/voice/server.py:2314`), il CRM 8770, la pagina voci 9000. Il codice nuovo di main non apre porte.
- `modules/gabbia/__init__.py:157` — `kill -9 -1` come utente separato — rischio: uccidere server voce, ascolto o sottofondo — ok: quei servizi girano come operatore, e `utente_sicuro` rifiuta root e l'utente di Gas.
- `modules/gabbia/__init__.py:277` — comandi della sonda in una sessione nuova — rischio: scontro col SIGUSR1 dell'ascolto (`clients/voice/ascolto.py:1217`) — ok: il gestore si installa solo nel `main` dell'ascolto, che non importa né gabbia né proxy.
- `modules/web/proxy.py:209` — coda di ascolto e riuso della porta — rischio: cambio di comportamento per il browser, l'altro utente del proxy — ok: `modules/web/browser.py:544` usa il socket Unix e non passa da questa classe.
- `reports/stato_progetto.md:149` — riga «#554 … aspetta il verdetto del bot» sotto «PR aperte» — rischio: riga di un'altra chat rientrata per un'unione sbagliata — riserva R-1120G-1.
- `reports/stato_progetto.md:9` — testata «Su main (fino a f02bf36f)» — rischio: elenco incompleto — riserva R-1120G-2.

### 3. Report

- **Struttura**: una sola testata, che contiene per intero le tre di main. Sezioni uguali a main e nessuna riga ripetuta. Rispetto a main mancano solo le testate fuse, il blocco #544 e la voce della gabbia riscritta in «Da fare sul Mac».
- **`reports/stato_storico.md`**: la voce della #544 è identica a quella di main (21 righe). In tutto 24 righe aggiunte, 0 perse.
- **Riserve nell'handoff di main (#544)**: tutte già coperte dallo stato o dallo storico. Niente va perso scartandolo.
- **Handoff, ultimo_report e diff_sessione**: versione di prima del merge, come dichiarato. Non li conto come difetto, ma §2, §3, §4 e §6 vanno rifatti dalla base f02bf36f. Anche il §0 punto 1 dice ancora «dopo la #544».

### 4. Riserve

- **R-1120G-1 (BASSA)** — «PR aperte» dice cose false su PR già mergiate.
  - `reports/stato_progetto.md:149`: la #554 «aspetta il verdetto del bot», ma è mergiata il 24-12. La #557 aveva tolto questa riga; un merge l'ha rimessa in main (V-1 del bot sulla #542, pullrequestreview-6511899848) e il file ricostruito da main la porta avanti.
  - `reports/stato_progetto.md:150`: «#542: aperta su GitHub», mentre `reports/stato_progetto.md:113` la dà mergiata.
  - Anche le due righe voce (`reports/stato_progetto.md:147` e `reports/stato_progetto.md:148`) sono sotto «PR aperte» con le PR mergiate.
  - Correzione: togliere la riga #554 e la frase sulla #542; spostare le due righe voce in «Riserve aperte», segnandole mergiate, e aggiornare il rimando della riga 113 del file.
- **R-1120G-2 (BASSA)** — L'elenco «fino a f02bf36f» è incompleto.
  - Manca la #557 (ea95cc08, 24-12), mergiata fra c22b2f40 e f02bf36f.
  - La V-3 COSMETICA del bot sull'head finale della #542 non è in nessun report. L'ho riprodotta: «da 1 minuti», «circa il 8 per cento».
  - Correzione: una riga per la #557 e una per la nota.
- **R-1120G-3 (BASSA)** — Manca un requisito della fetta 3.
  - La verifica esterna su a6be0dfd (issuecomment-8084272652) chiede con la V-2 BASSA di chiudere stdin nel lanciatore, o di scriverlo tra i requisiti. `scripts/gabbia/lancia.sh:40` non ridirige niente: oggi lo fa solo chi chiama.
  - L'elenco «Restano» della #560 non lo dice, e lo stato non cita quella verifica. Oggi non è sfruttabile, perché nessun comando è offerto al modello.
  - Correzione: aggiungere la riga in «Restano», con la V-3 COSMETICA dello stesso giro (porta occupata: «non provata» al posto di FAIL).

### 5. Test

Rilanciati da me su un'estrazione esatta dell'indice, nello scratchpad:

| Suite | Risultato |
|---|---|
| gabbia + web_proxy + web_leggi | 749 passed, 3 skipped |
| voce e vocali Telegram (elenco della CI) | 1004 passed |
| voce_ascolto + sottofondo + claude_cli | 939 passed |
| manutenzione + dotenv + notte + gate + server | 1246 passed, 2 skipped |
| handoff_check | 44 passed |

- Kernel: `1453 PASS, 0 FAIL`, letto nel file della tua corsa e non rilanciato.
- Il tuo «107 passed» di web_proxy torna: il 106 dei report era sbagliato, ed è corretto nell'indice.

### 6. Coerenza col progetto

Nessun guardrail toccato: cap di 10 iterazioni, cap dell'output, `_get_window` e pin della memoria sono invariati. Nel diff niente slicing della storia né output di tool simulati. Il doctor resta fail-safe, `run_command` resta spento e il merge va nella direzione di R10/R12 e delle priorità V1-V2.

### 7. Rischio escluso (non verificato)

- Comportamento su macOS (Seatbelt vero, `sudo`, launchd, SIGUSR1 all'ascolto, bash 3.2): non riproducibile su Linux.
- CI sull'albero unito: il commit non esiste ancora. Le CI di a6be0dfd e f02bf36f sono verdi (`unit-suite` e `handoff-check`).
- Non ho rifatto i mutanti dei giri #1101-G…#1105-G: quel codice è identico a quello già revisionato.

Review #1127-G (verdetto riemesso dal revisore, stesso esito; l'originale è in `git show 756f20e5:reports/handoff.md`):

## VERDETTO: APPROVATO CON RISERVE

Review #1127-G, 2026-12-27. Oggetto: merge non committato di origin/main (11b29f8c, con la #556) in `claude/mac-gabbia-fetta2b` (HEAD caa6886e, PR #560). Sono 6 file, +288/−7.
Riemissione del 2026-12-27, a merge già committato (5d5b1f8d): `scripts/check_verdetto.py` contava una sola citazione di file del diff della PR, perché i file arrivati con la #556 sono uguali a main. Esito, riserve e SHA-256 sono gli stessi; cambia il punto 2, con citazioni di file del ramo.
SHA-256 del diff staged (`scripts/hash_diff_staged.sh`): `c6a22b67eca6f273e1a5c9ac1dece7499bbd6d05e59e161f482570090fe00e5b`, uguale prima e dopo la review.

Il merge del codice è fedele e `tests/conftest.py` non cambia niente per gabbia e proxy. Le tre riserve (una BASSA, due COSMETICHE) sono solo in `reports/stato_progetto.md`.

### 1. Fedeltà del merge

- **Unione automatica rifatta** (`git merge-tree`): tutto il codice dell'indice è identico. Le differenze sono solo nei quattro report e nella memoria, cioè dove c'erano i conflitti.
- **Uguali a main**: `modules/voice/server.py`, `scripts/voce/LEGGIMI.md`, `tests/conftest.py`, `tests/test_unit_voice_server.py`.
- **Uguali al ramo**: `gas.py`, `modules/gabbia/`, `modules/web/proxy.py`, `scripts/gabbia/` e i loro test.
- **Memoria del revisore**: 0 righe perse da main, 0 dal ramo, 0 inventate. Nessun segno di conflitto rimasto e nessun numero doppio nuovo.

### 2. Elementi esaminati

File del ramo, cioè del diff della PR rispetto a main. Guardati durante la review:

- `modules/gabbia/rete.py:24` — porta 47821 — rischio: scontro col codice nuovo della voce — ok: la #556 non apre porte, processi né segnali.
- `modules/web/proxy.py:218` — il proxy della gabbia ascolta solo sul loopback IPv4 — rischio: lo stato descrive male la nota di bot e verifica esterna su caa6886e — ok: la nota è vera, è BASSA ed è scritta come aperta. L'ascolto anche su IPv6 c'è nella #561 (1f44cfef).
- `modules/web/proxy.py:523` — oltre il tetto dei rifiuti la funzione esce prima della riga di log, anche per il browser — rischio: come sopra — ok: anche questa nota BASSA è vera e scritta come aperta. Nella #561 il log del browser è di nuovo sempre scritto.
- `scripts/gabbia/gabbia.sb:23` — divieto di lettura su tutta `/Users`, ripetuto per il volume dati in `scripts/gabbia/gabbia.sb:25` — rischio: dalla gabbia si legge il nuovo `~/.gas_trascrizioni` — ok, vietato in tutte e due le forme.

File del ramo riaperti adesso, per questa riemissione. Durante la review ne avevo controllato solo l'identità col ramo; li avevo letti nella #1120-G e da allora non sono cambiati:

- `modules/gabbia/__init__.py:149` — ogni comando della gabbia parte con `sudo` come utente separato — rischio: il file delle trascrizioni è leggibile per i permessi Unix — ok: la cartella è 700 e il file 600, dell'utente di Gas, che è un altro utente.
- `modules/gabbia/__init__.py:308` — a `sudo` arriva un ambiente col solo `PATH` — rischio: le variabili del `.env`, compresa `GAS_VOCE_LOG_TRASCRIZIONE`, entrano nella gabbia — ok, non passano.
- `scripts/gabbia/lancia.sh:41` — il lanciatore azzera di nuovo l'ambiente e mette `HOME` nella copia — rischio: un programma nella gabbia cerca `~/.gas_trascrizioni` nella cartella dell'operatore — ok, per lui `~` è la copia.

File arrivati con la #556, uguali a main (contesto per il gate):

- `tests/conftest.py:47` — toglie `GAS_VOCE_LOG_TRASCRIZIONE` prima di ogni test pytest — rischio: cambia l'esito dei test di gabbia e proxy — ok. Con la variabile accesa quei test danno 247 passed e 2 skipped sia col conftest nuovo sia col vecchio. Nessuno di quei moduli legge la variabile.
- `modules/voice/server.py:139` — `scrivi_trascrizione`, spenta di default, scrive in `~/.gas_trascrizioni` — rischio: il parlato diventa leggibile dalla gabbia della #560 — ok, per i punti qui sopra.
- `modules/voice/server.py:151` — rifiuto se la cartella finisce dentro quella di Gas — rischio: gli strumenti di Gas leggono il file — ok, il controllo precede ogni scrittura.
- `modules/voice/server.py:2139` — chiamata per gli esiti «ok» e «vuota» — rischio: un errore di scrittura ferma il turno — ok: la funzione intercetta ogni eccezione e nel log mette solo il tipo (§9).

Stato del progetto (i numeri di riga di questo file, qui e nelle riserve, sono quelli della versione revisionata; con le correzioni di 5d5b1f8d alcune righe si sono spostate):

- `reports/stato_progetto.md:331` — «Pull e riavvii: FATTI il 19-12» — rischio: riavvii della #556 e delle altre PR non elencati — riserva R-1127G-1.
- `reports/stato_progetto.md:143` — «Chiuse anche R-1102G-1 e R-1102G-2» — rischio: affermazione superata — riserva R-1127G-2.

### 3. `reports/stato_progetto.md`

- **Struttura**: una sola testata, sezioni uguali a main, nessuna riga doppia. Di main mancano solo le righe già fuse, spostate nello storico o tolte apposta dopo la #1120-G.
- **Righe di altre chat**: i testi di #542, #555 e #556 sono quelli di main parola per parola, con in più intestazione e verdetti finali. La riga vecchia della #554 e «#542: aperta su GitHub» non sono rientrate.
- **Riserve della #1120-G**: tutte e tre corrette.
- **Riga della #556**: corrisponde ai due verdetti citati (pullrequestreview-6515905557 e issuecomment-8042501416), salvo quanto in R-1127G-3.
- **Riga bot e verifica esterna su caa6886e**: corrisponde ai due verdetti. Le correzioni «nella #561» ci sono davvero in 1f44cfef: ascolto anche sul loopback IPv6, log dei rifiuti del browser sempre scritto, test con l'elenco esatto dei siti, test sull'attesa degli invii, testo sulle attese.

### 4. Riserve

- **R-1127G-1 (BASSA)** — «Da fare sul Mac» non contiene quello che c'è da fare.
  - Il Mac è a c22b2f40. Dopo sono entrate #557, #542, #555 e #556, ma `reports/stato_progetto.md:331` dice solo «FATTI il 19-12». I riavvii stanno solo nelle righe di «Su main». CLAUDE.md §3 punto 6 indica questa sezione come fonte del riepilogo per l'operatore.
  - L'handoff e il report della #556, che verranno scartati, hanno una decisione umana: accendere `GAS_VOCE_LOG_TRASCRIZIONE=1`, sapendo che il parlato resta su disco finché non lo si cancella. Nello stato manca l'avviso, e manca il comando per cancellare. La regola 3 di `lavoro_parallelo.md` chiede di riportarla prima di scartarli.
  - Correzione: una voce con `git pull` e riavvio di server voce, ascolto, bot Telegram, sottofondo e CRM; una voce con la scelta sulle trascrizioni e `rm -r ~/.gas_trascrizioni`.
  - La parte su #557, #542 e #555 c'era già alla #1120-G e non l'avevo segnalata.
- **R-1127G-2 (COSMETICA)** — `reports/stato_progetto.md:143` dà R-1102G-2 per chiusa, ma `reports/stato_progetto.md:148` dice che l'attesa degli invii è senza test, che ne è una parte (V-3 della verifica esterna su caa6886e). Correzione: «R-1102G-2 chiusa salvo l'attesa degli invii, nella #561».
- **R-1127G-3 (COSMETICA)** — Elenchi incompleti.
  - `reports/stato_progetto.md:185`: mancano R-1065S-2 (con la cartella di Gas non indicata il controllo salta) e l'hard link che il controllo non vede. Sono entrambe nell'handoff di main che si scarta.
  - «PR aperte» elenca 2 PR, su GitHub sono 8. Mancano #561 e #562, della stessa chat, e #547, #548, #558, #559.

### 5. Prove mirate

| Prova (su un'estrazione esatta dell'indice) | Risultato |
|---|---|
| gabbia + web_proxy, conftest nuovo, variabile accesa | 247 passed, 2 skipped |
| gabbia + web_proxy, conftest vecchio, variabile accesa | 247 passed, 2 skipped |
| voice_server, solo i test «trascriz», variabile accesa | 19 passed |
| HOME finta dopo queste prove | vuota |

Per la riemissione non ho rilanciato test: a HEAD `gas.py`, `modules/gabbia/`, `modules/web/proxy.py`, `scripts/gabbia/gabbia.sb` e `scripts/gabbia/lancia.sh` sono gli stessi file revisionati.

### 6. Coerenza col progetto

Nessun guardrail toccato: 10 iterazioni, cap dell'output, `_get_window` e pin della memoria sono invariati. Nel diff niente slicing della storia né output di tool simulati. `run_command` resta spento e la funzione nuova della voce è spenta di default e fail-safe.

### 7. Rischio escluso (non verificato)

- Suite intere (gabbia, web_proxy, web_leggi, voice_server, voce_ascolto, kernel): le lancia la chat e non ne ho visto l'esito. Questo verdetto non le conferma.
- Comportamento su macOS (Seatbelt vero, permessi della cartella sotto launchd): non riproducibile su Linux.
- CI sull'albero unito: alla review il commit non esisteva; adesso esiste, ma non ne ho controllato la CI.
- Codice della #561: ho solo controllato che le correzioni citate ci siano, non l'ho revisionato.

## §5 DELTA TEST DEL MOTORE

- `tests/test_unit_gabbia.py`: `64 passed, 2 skipped` (#544) → `140 passed, 2 skipped` (shellcheck non installato; un test salta da root, e il container gira da root).
- `tests/test_unit_web_proxy.py`: `72 passed` → `107 passed`. I 72 di prima non sono cambiati.
- Kernel: `=== RIEPILOGO: 1445 PASS, 0 FAIL ===` prima del riallineamento, `=== RIEPILOGO: 1453 PASS, 0 FAIL ===` dopo: gli 8 in più arrivano dalla #542. Invariato dopo la #556.
- gabbia + web_proxy + web_leggi + manutenzione + handoff_check + dotenv: `863 passed, 3 skipped`, rilanciati su d2ec3d89.
- gabbia + web_proxy + web_leggi + voice_server + voce_ascolto sull'albero unito: `1593 passed, 3 skipped`.
- Dopo la #556, su 5d5b1f8d: gabbia + web_proxy + web_leggi + voice_server + voce_ascolto + manutenzione + handoff_check + dotenv `1726 passed, 3 skipped`; gabbia `140 passed, 2 skipped`, web_proxy `107 passed`.
- gabbia + web_proxy da utente senza privilegi (uid 65534) su d2ec3d89: `248 passed, 1 skipped`.
- Prova vera nel cloud, col proxy della gabbia davanti a Internet: `curl`, `pip download six` e `git clone` di questo repo riusciti; `https://example.com/` 403 «sito fuori elenco»; tunnel verso `pypi.org` con un altro nome dentro chiuso dal proxy.

## §6 STATO CI

Run sul ramo al momento della scrittura (`gh api repos/Gasss23/Gas/actions/runs?branch=claude/mac-gabbia-fetta2b`):

```
52044298799 verifica-bot 9c6c9317 completed success
52044296746 CI 9c6c9317 completed success
51980600425 verifica-bot caa6886e completed success
51980599547 verifica-bot caa6886e completed cancelled
51980564396 verifica-bot caa6886e completed skipped
51980562214 CI caa6886e completed success
51893230811 CI a6be0dfd completed success
51893204685 verifica-bot a6be0dfd completed skipped
51887728326 verifica-bot c86f6d00 completed skipped
51887725955 CI c86f6d00 completed success
51887643081 verifica-bot 7cc267ec completed skipped
51887613621 CI 7cc267ec completed failure
```

- 7cc267ec (fetta 2b): run propria; handoff-check fallito, atteso, perché l'handoff era nel commit dopo.
- c86f6d00 (report): run propria, verde (`unit-suite` e `handoff-check`).
- 66f5a072 (punti di M1): nessuna run su questo SHA; viaggiava nello stesso push di a6be0dfd, la cui run ne prova l'albero.
- a6be0dfd (report): run propria, verde.
- d2ec3d89 (primo riallineamento): nessuna run su questo SHA; il suo albero lo prova la run di caa6886e, dello stesso push.
- caa6886e (report): run propria, verde; bot neutral, APPROVATO CON RISERVE (pullrequestreview-6515966882); la run annullata è un doppione partito insieme.
- 5d5b1f8d (secondo riallineamento) e 756f20e5 (report): nessuna run su questi SHA; il loro albero lo prova la run di 9c6c9317, dello stesso push.
- 9c6c9317 (report): run propria, verde; bot neutral, APPROVATO CON RISERVE (pullrequestreview-6518737055).
- 2e4eb153 (terzo riallineamento): nessuna run su questo SHA; viaggia nello stesso push di questo commit di report, la cui run ne prova l'albero.
- Commit di questo giro: run non ancora disponibile alla scrittura dell'handoff.
- Bot: riparte con questo push, la PR ha già l'etichetta `verifica`.

## §7 RISERVE APERTE

- R-1101G-2 BASSA: un `sudo` appeso può lanciare il kill dopo che il turno è passato ad altri. Limite dichiarato nel codice.
- R-1105G-1 BASSA: una lettura riuscita seguita da silenzio diventa «non provata» e il doctor avvisa soltanto. Fetta 3.
- R-1105G-2 COSMETICA: disco pieno, o `curl` che finisce da sé il suo tempo, danno FAIL invece di un avviso. Il verso è quello sicuro. Fetta 3.
- R-1105G-3 COSMETICA: due riaperture del profilo che il test non vede; una riga lunga in `gas.py`. Fetta 3.
- V-2 BASSA della verifica esterna su a6be0dfd, requisito della fetta 3: `scripts/gabbia/lancia.sh` non chiude stdin, stdout e stderr; deve farlo chi lancia. Nella #561 lo fa, con un test.
- V-3 COSMETICA della stessa verifica: con la porta 47821 occupata una gabbia difettosa dà «non provata» e non FAIL. Voluto: la porta è il turno.
- Bot (pullrequestreview-6515966882) e verifica esterna (https://github.com/Gasss23/Gas/pull/560#issuecomment-8099143323) su caa6886e, APPROVATO CON RISERVE, nessuna ALTA o MEDIA. Le loro note (porta tenuta solo su 127.0.0.1, log dei rifiuti del browser col tetto, elenco dei siti e attesa degli invii senza test, un testo) sono corrette nella #561, aperte su main finché non è mergiata.
- Bot su 9c6c9317 (pullrequestreview-6518737055, APPROVATO CON RISERVE, nessuna ALTA o MEDIA): V-1 BASSA, la sonda non prova il divieto di `/private/var/folders` né le cartelle vietate dal percorso del volume dati; correzione pronta, nella #561. V-2 COSMETICA: «lanciatore di root», ma di root è solo il file.
- Elenco dei siti da confermare dall'operatore.
- V-2 BASSA del bot sulla #544 (file scritti fuori dalla copia da una gabbia rotta): la correzione è qui, resta aperta su main finché questa PR non è mergiata.
- Limiti dichiarati:
  - il proxy filtra le destinazioni, non i dati: verso i siti permessi, GitHub compreso, un programma nella gabbia può anche scrivere, se ha un suo accesso;
  - niente prova reale su macOS da qui: la prova è la sonda del doctor sul Mac, dopo l'installazione. Prima c'è la prova del profilo senza password (`scripts/gabbia/LEGGIMI.md`).

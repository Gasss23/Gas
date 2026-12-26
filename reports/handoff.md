# HANDOFF — Dossier di fine sessione

**Sessione:** 2026-12-26 — comandi sul Mac, fetta 2b: rete filtrata per elenco (sotto-chat di M1; `reports/proposta_comandi_mac.md` §8, decisione 3)

---

## §0 DECISIONI UMANE RICHIESTE

1. Merge della PR #560 (https://github.com/Gasss23/Gas/pull/560, dalla risposta di `gh api repos/Gasss23/Gas/pulls -X POST`), dopo la #544 su cui è costruita. È una fetta di sicurezza e tocca `scripts/`: `verifica-bot` sarà neutral, quindi il merge lo decide l'operatore (CLAUDE.md §10), dopo il secondo passaggio di M1.
2. Conferma dell'elenco dei siti raggiungibili dalla gabbia (`reports/proposta_comandi_mac.md` §8, «elenco proposto dalla fetta 2b»; codice in `modules/gabbia/rete.py`).
3. Sul Mac `scripts/gabbia/installa.sh` va lanciato solo dopo il merge di questa PR: la 2b cambia profilo e regola sudo della #544, e prima servirebbe la password due volte. Lo esegue M1.

---

## §1 SCOPE & ESITO FETTE

- **Rete filtrata per elenco** (V-1 del bot sulla #534): `FATTA`. Modalità «solo elenco» in `modules/web/proxy.py` con tetti suoi, elenco e porta in `modules/gabbia/rete.py`, unica porta aperta in `scripts/gabbia/gabbia.sb`. Prova contro un sito fuori elenco: nei test, nella sonda e con `curl` vero.
- **S-2 del secondo passaggio di M1 sulla #544**: `FATTA`. Lanciatore di root `scripts/gabbia/lancia.sh`; la regola sudo permette solo lui e `kill -9 -1`.
- **Secondo passaggio di M1 del 26-12 sulla #544, S-1..S-6** (https://github.com/Gasss23/Gas/pull/544#issuecomment-8082542379): `FATTA`. Le sigle sono diverse da quelle del 22-12 (chiuse in d18f8819): la prima versione di questo handoff le confondeva, V-1 MEDIA della verifica esterna (https://github.com/Gasss23/Gas/pull/560#issuecomment-8083354896). S-1 lanciatore di root; S-2 sessione nuova, cartella di partenza, `/dev/tty`; S-3 gruppi e nome dell'utente separato; S-4 `/Library/Application Support` e configurazioni di Homebrew; S-5 FAIL del doctor per una gabbia installata con un difetto; S-6 prove su volumi, portachiavi e volume dati.
- **Note basse aperte dalla #544 sulla sonda**: `FATTA`. Tempo massimo complessivo, resti di una sonda interrotta, controlli positivi di `ln` e del volume dati, cartella di partenza, gruppi vietati (R-1072-3), `/private/var/folders`, riferimento accanto al codice, R-1073-3, turno della gabbia al posto del vincolo «sonda mai durante un lavoro».
- **Fetta 3 (`claude -p` nella copia)**: `DEFERITA — prossima fetta, in preparazione`.

---

## §2 GIT DIFF --STAT (sessione)

BASE = ea95cc08 (merge-base con main).

```
 .claude/agents/memoria_revisore.md |   22 +++++++
 .claude/perimetro_review.txt       |    1 +
 .github/workflows/ci.yml           |    8 +++
 .gitignore                         |    3 +
 gas.py                             |   32 ++++++++++
 modules/gabbia/__init__.py         |  643 +++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++
 modules/gabbia/rete.py             |   52 +++++++++++++++
 modules/web/proxy.py               |  152 ++++++++++++++++++++++++++++++++++++++++----
 reports/diff_sessione.md           |   23 ++++---
 reports/handoff.md                 | n/d
 reports/proposta_comandi_mac.md    |   50 ++++++++++-----
 reports/roadmap.md                 |    2 +-
 reports/stato_progetto.md          |   35 ++++++++++-
 reports/ultimo_report.md           |   70 +++++++++++++--------
 scripts/gabbia/LEGGIMI.md          |  127 +++++++++++++++++++++++++++++++++++++
 scripts/gabbia/gabbia.sb           |   80 +++++++++++++++++++++++
 scripts/gabbia/installa.sh         |  163 +++++++++++++++++++++++++++++++++++++++++++++++
 scripts/gabbia/lancia.sh           |   44 +++++++++++++
 tests/test_unit_gabbia.py          | 1236 ++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++
 tests/test_unit_web_proxy.py       |  241 ++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++
```

NB: la riga di `reports/handoff.md` porta `n/d` (il suo conteggio non è misurabile mentre si scrive) e la riga di totale è tolta (regola «n/d», decisione dell'operatore del 2026-10-24).

## §3 GIT LOG --ONELINE (sessione)

```
66f5a072 fix(gabbia): punti di M1 del 26-12 — terminale, Homebrew, nome utente, sonda che distingue bucata e non provata
c86f6d00 docs(fine-task): report della fetta 2b dei comandi sul Mac (#560), verdetti #1101-G e #1102-G, stato ricostruito da main
7cc267ec feat(gabbia): fetta 2b dei comandi sul Mac — rete filtrata per elenco, lanciatore di root, sonda a tempo
0b604d82 Merge origin/main in claude/mac-gabbia-fetta2 (conflitti solo in report e memorie, risolti da M1)
994f7575 docs(fine-task): secondo merge di main (#549) nella #544, nota del bot su 078e3c34, report
8c644853 Merge origin/main (#549, solo documenti) in claude/mac-gabbia-fetta2
078e3c34 docs(fine-task): merge di main nella #544, verdetto #1085, stato e report
6284db32 Merge origin/main (#543, #545, #546) in claude/mac-gabbia-fetta2
64c0cae1 docs(fine-task): correzioni del secondo passaggio di M1 sulla #544, verdetti #1074 e #1075, stato e report
d18f8819 fix(gabbia): secondo passaggio di M1 sulla #544 — profilo installato allineato, kill provato, installatore più stretto
481f35f4 docs(fine-task): verdetti di bot e verifica esterna sulla #544 nello stato e nell'handoff
bd46f09a docs(fine-task): verdetto #1071 riemesso con l'indirizzo oscurato (gate IP), report della #544
dc01825f docs(fine-task): report della fetta 2a della gabbia (PR #544)
a7fafba8 gabbia: fetta 2a dei comandi sul Mac (profilo Seatbelt, sonda, installatore)
```

NB: il commit di fine-task che contiene questo file non compare in questo log, per costruzione.

## §4 VERDETTO DEL REVISORE (per commit motore)

Commit 7cc267ec (fetta 2b): review #1101-G sul primo diff e #1102-G dopo le correzioni. Commit 66f5a072 (punti di M1): review #1104-G sul primo diff e #1105-G dopo le correzioni. Verdetti integrali; tolte solo le note per chi committa, che il revisore ha messo fuori dal verdetto. Le citazioni di riga si riferiscono al diff di ciascun giro.

I commit della #544 compresi nel ramo (fino a 0b604d82) hanno i loro verdetti nell'handoff di quella PR (`git show 994f7575:reports/handoff.md`, §4); 0b604d82 è il riallineamento a main fatto da M1.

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

## §5 DELTA TEST DEL MOTORE

- `tests/test_unit_gabbia.py`: `64 passed, 2 skipped` (#544) → `140 passed, 2 skipped` (shellcheck non installato; un test salta da root, e il container gira da root).
- `tests/test_unit_web_proxy.py`: `72 passed` → `106 passed`. I 72 di prima non sono cambiati.
- Kernel: `=== RIEPILOGO: 1445 PASS, 0 FAIL ===`, invariato.
- gabbia + web_proxy + web_leggi + manutenzione + handoff_check + dotenv: `863 passed, 3 skipped`.
- Prova vera nel cloud, col proxy della gabbia davanti a Internet: `curl`, `pip download six` e `git clone` di questo repo riusciti; `https://example.com/` 403 «sito fuori elenco»; tunnel verso `pypi.org` con un altro nome dentro chiuso dal proxy.

## §6 STATO CI

Run sul ramo al momento della scrittura (`gh api repos/Gasss23/Gas/actions/runs?branch=claude/mac-gabbia-fetta2b`):

```
51887728326 verifica-bot c86f6d00 completed skipped
51887725955 CI c86f6d00 completed success
51887643081 verifica-bot 7cc267ec completed skipped
51887613621 CI 7cc267ec completed failure
```

- 7cc267ec (fetta 2b): run propria; handoff-check fallito, atteso, perché l'handoff era nel commit dopo.
- c86f6d00 (report): run propria, verde (`unit-suite` e `handoff-check`).
- 66f5a072 (punti di M1): nessuna run su questo SHA, viaggia nello stesso push di questo commit di report, la cui run ne prova l'albero.
- Commit di questo giro: run non ancora disponibile alla scrittura dell'handoff.
- Bot: non ancora lanciato. La PR è in bozza e senza etichetta `verifica` finché la #544 non è mergiata.

## §7 RISERVE APERTE

- R-1101G-2 BASSA: un `sudo` appeso può lanciare il kill dopo che il turno è passato ad altri. Limite dichiarato nel codice.
- R-1105G-1 BASSA: una lettura riuscita seguita da silenzio diventa «non provata» e il doctor avvisa soltanto. Fetta 3.
- R-1105G-2 COSMETICA: disco pieno, o `curl` che finisce da sé il suo tempo, danno FAIL invece di un avviso. Il verso è quello sicuro. Fetta 3.
- R-1105G-3 COSMETICA: due riaperture del profilo che il test non vede; una riga lunga in `gas.py`. Fetta 3.
- Elenco dei siti da confermare dall'operatore.
- V-2 BASSA del bot sulla #544 (file scritti fuori dalla copia da una gabbia rotta): la correzione è qui, resta aperta su main finché questa PR non è mergiata.
- Limiti dichiarati:
  - il proxy filtra le destinazioni, non i dati: verso i siti permessi, GitHub compreso, un programma nella gabbia può anche scrivere, se ha un suo accesso;
  - niente prova reale su macOS da qui: la prova è la sonda del doctor sul Mac, dopo l'installazione. Prima c'è la prova del profilo senza password (`scripts/gabbia/LEGGIMI.md`).

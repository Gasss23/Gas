# HANDOFF — Dossier di fine sessione

**Sessione:** 2026-12-28 — comandi sul Mac, fetta 4: le modifiche fatte da Gas arrivano su Telegram (sotto-chat di M1; `reports/proposta_comandi_mac.md` §5 punto 4, §7)

---

## §0 DECISIONI UMANE RICHIESTE

1. Merge della PR #562 (https://github.com/Gasss23/Gas/pull/562). La #560 è su main dal 28-12 (39a7086d); questa contiene per intero la #561, che da sola non si può mergiare (`verifica-bot` rosso, due MEDIE corrette solo qui): basta mergiare questa. È una fetta di sicurezza e tocca `scripts/`: `verifica-bot` sarà neutral, quindi il merge lo decide l'operatore (CLAUDE.md §10). Il secondo passaggio di M1 è sulla testa 26f0c55a; dopo sono entrate **due modifiche al codice**: 9115e473, dalla #561 (la sonda prova anche le cartelle temporanee degli utenti e il volume dati, `modules/gabbia/__init__.py`), e cb4246de (`_innocuo` in `modules/gabbia/lavoro.py`, la lamentela di git tagliata non lascia un pezzo del token). Se riguardarle lo decide M1.
2. «Fermati» a voce (decisione 5) tocca `modules/voice/`, zona della chat Voce (`reports/lavoro_parallelo.md`): M1 deve assegnarlo.

---

## §1 SCOPE & ESITO FETTE

- **Diff ed esito all'operatore**: `FATTA`. Allegato su Telegram con i byte esatti dell'impronta, base del confronto ed elenco dei file di Gas, avvisi per caratteri invisibili, file binari e file nuovi esclusi. Solo per i lavori chiesti da Telegram.
- **Note basse di #1108-G, #1111-G e della verifica esterna su 076748e4 della #561** (V-2: processo del lavoro morto, finestra chiusa, spegnimento; V-3: test sulla cartella vera; V-6: «/sblocca» con altro testo): `FATTE`.
- **Verifica esterna su 0a4f4f38: APPROVATO CON RISERVE** (https://github.com/Gasss23/Gas/pull/562#issuecomment-8086573718): V-1 MEDIA (base del confronto falsificabile) e V-2 MEDIA (test instabile, CI rossa): `CORRETTE` in 1330db70.
- **Verifica esterna su bb6fe6db, secondo giro: APPROVATO CON RISERVE** (https://github.com/Gasss23/Gas/pull/562#issuecomment-8087536672): V-1 MEDIA (una cartella che non si apre fa sparire modifiche in silenzio) e V-2 COSMETICA: `CORRETTE` in 5ed98b27. V-3 COSMETICA (tetto al 20% della decisione 4, oggi 25%): nel §7.
- **Riallineamento a main** (#544, #542, #555) attraverso #560 e #561: `FATTA` in af18b5fd. Conflitti solo nei report e nella memoria del revisore (review #1123-G).
- **Ultime note di #1121-G e #1122-G**: `FATTE` in bff5214f (review #1124-G e #1125-G). `/coda` e «a che punto sei?» dicono anche se c'è un lavoro nella gabbia; test sulla chiusura dei due ascolti del proxy; le suite non vedono e non fermano un lavoro vero; porte dei test fuori da quelle in uscita.
- **Verifica esterna su c93a274a, terzo giro: APPROVATO CON RISERVE** (https://github.com/Gasss23/Gas/pull/562#issuecomment-8100194906), nessuna ALTA o MEDIA: `CORRETTE` in 4373020a (review #1126-G). V-1 BASSA: un avviso innocuo di git faceva perdere tutto il lavoro; ora si raccoglie quello che si legge e Gas dice «da controllare». V-2 BASSA: le modifiche andavano a tutti gli ID ammessi; ora vanno in privato solo a chi le ha chieste. V-3 e V-4 COSMETICHE.
- **Verifica esterna sulla #561 su 1f44cfef: APPROVATO CON RISERVE** (https://github.com/Gasss23/Gas/pull/561#issuecomment-8100282328): V-1 MEDIA (base falsificabile) e V-2 BASSA (`.gitattributes` che rende illeggibile il diff) erano già corrette in questa PR; V-3 BASSA (riavvii nel LEGGIMI) `CORRETTA` in 4373020a.
- **Secondo riallineamento a main** (#556, #558) attraverso #560 e #561: `FATTA` in 0d655f7e (review #1129-G, diff A).
- **R-1126G-1 e R-1128G-1 COSMETICHE**: `FATTE` in cb4246de (review #1129-G, diff B). La lamentela di git tagliata non può più lasciare un pezzo del token; due testi sui file che una gabbia bucata lascia fuori.
- **Secondo passaggio di sicurezza di M1**, un agente nuovo per PR, tutti APPROVATO CON RISERVE senza ALTA o MEDIA: #562 su 26f0c55a (https://github.com/Gasss23/Gas/pull/562#issuecomment-8119660142), #561 su 1f44cfef (https://github.com/Gasss23/Gas/pull/561#issuecomment-8119668972), #560 su 45f260da (https://github.com/Gasss23/Gas/pull/560#issuecomment-8119724444). Rilievi nel §7: quelli di questa PR `DEFERITI — fetta 5`, che li chiude prima di poter aprire una PR.
- **Terzo riallineamento a main**, dopo il merge della #560: `FATTA` in 5cfa8af8. Nessuna differenza nei file: il ramo conteneva già tutta la #560. In questo giro cambiano solo i report.
- **Quarto riallineamento a main**, dopo la #559 (regole del secondo passaggio, solo documenti di controllo): `FATTA` in ea625449 (review #1133-G, APPROVATO CON RISERVE). Conflitto solo in questo file. Nel codice nessuna differenza.
- **Bot su 6c6f63c2** (https://github.com/Gasss23/Gas/pull/562#pullrequestreview-6536464281): APPROVATO CON RISERVE, una sola COSMETICA (lo stato è lungo): le voci della #561 e della #562 vanno nello storico dopo il merge.
- **Giri su 7879f1da**, nessuna ALTA o MEDIA. Bot (https://github.com/Gasss23/Gas/pull/562#pullrequestreview-6521197010): V-1 BASSA (il §0 taceva due modifiche al codice) `CORRETTA` qui; V-2 COSMETICA nella #564. Verifica esterna (https://github.com/Gasss23/Gas/pull/562#issuecomment-8120395509): V-1 BASSA (`/blocca!` non riconosciuto) e V-4 COSMETICA nella #564; V-2 BASSA (lo stesso §0) `CORRETTA` qui; V-3 COSMETICA (i controlli ripartono a ogni merge) è quello che è successo con questo giro.
- **«Fermati» a voce**: `DEFERITA — zona della chat Voce, da assegnare`.
- **PR aperta da Gas col suo token**: `DEFERITA — fetta 5`.

---

## §2 GIT DIFF --STAT (sessione)

BASE = db9f6b12 (merge-base con main; il diff comprende la #561).

```
 .claude/agents/memoria_revisore.md |   52 ++++++++++++++
 .github/workflows/ci.yml           |    2 +-
 .gitignore                         |    2 +
 gas.py                             |   95 +++++++++++++++++++++++-
 modules/gabbia/__init__.py         |   27 ++++---
 modules/gabbia/lavoro.py           |  914 +++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++
 modules/gabbia/rete.py             |    9 +--
 modules/gate/gate.py               |    1 +
 modules/sottofondo/__init__.py     |   18 ++++-
 modules/telegram/bot.py            |   84 +++++++++++++++++++++-
 modules/web/proxy.py               |   53 ++++++++++----
 reports/bacheca.md                 |    1 +
 reports/diff_sessione.md           |   25 +++----
 reports/handoff.md                 | n/d
 reports/proposta_comandi_mac.md    |   36 ++++++----
 reports/roadmap.md                 |    4 +-
 reports/stato_progetto.md          |   74 ++++++++++++-------
 reports/stato_storico.md           |   25 +++++++
 reports/ultimo_report.md           |   99 +++++++++++++------------
 scripts/gabbia/LEGGIMI.md          |   89 +++++++++++++++++++----
 tests/conftest.py                  |   12 ++++
 tests/test_unit_gabbia.py          |   66 ++++++++++++++---
 tests/test_unit_gabbia_lavoro.py   | 1406 ++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++
 tests/test_unit_gate.py            |    1 +
 tests/test_unit_kernel.py          |    4 ++
 tests/test_unit_sottofondo.py      |   20 ++++++
 tests/test_unit_telegram_voce.py   |    2 +
 tests/test_unit_web_proxy.py       |  113 +++++++++++++++++++++++++++++
```

NB: la riga di `reports/handoff.md` porta `n/d` (il suo conteggio non è misurabile mentre si scrive) e la riga di totale è tolta (regola «n/d», decisione dell'operatore del 2026-10-24).

## §3 GIT LOG --ONELINE (sessione)

```
ea625449 Merge origin/main (#559, regole del secondo passaggio) in claude/mac-gabbia-fetta4
6c6f63c2 docs(fine-task): #562 riallineata a main dopo la #560, giri del bot e della verifica esterna, stato e report
5cfa8af8 Merge origin/main (#560) in claude/mac-gabbia-fetta4
7879f1da docs(fine-task): #562 riallineata a main dopo #556 e #558, verdetto #1129-G, secondi passaggi di M1, stato e report
cb4246de fix(gabbia): niente pezzi di token nella lamentela di git tagliata; due testi
0d655f7e Merge della #561 riallineata a main (#556, #558) in claude/mac-gabbia-fetta4
44b21dc1 docs(fine-task): #561 riallineata a main dopo #556 e #558, verdetto #1128-G, stato e report
9115e473 fix(gabbia): la sonda prova anche le cartelle temporanee degli utenti e il volume dati
0217f2de Merge della #560 riallineata a main (#556, #558) in claude/mac-gabbia-fetta3
26f0c55a docs(fine-task): #562 dopo le verifiche esterne su c93a274a e 1f44cfef, verdetto #1126-G, stato e report
4373020a fix(gabbia): un avviso di git non butta più il lavoro; le modifiche vanno solo a chi le ha chieste
c93a274a docs(fine-task): #562 riallineata, ultime note chiuse, verdetti da #1123-G a #1125-G, stato e report
bff5214f fix(gabbia): /coda e «a che punto sei?» nominano il lavoro nella gabbia; suite isolate dai lavori veri
af18b5fd Merge della #561 riallineata (main con #544, #542, #555; #560) in claude/mac-gabbia-fetta4
1f44cfef docs(fine-task): #561 riallineata, note sulla #560 chiuse, verdetti #1121-G e #1122-G, stato e report
06c28e2c fix(gabbia): il proxy tiene la porta anche su ::1; note di bot e verifica esterna sulla #560
73169589 Merge della #560 riallineata a main (#544, #542, #555) in claude/mac-gabbia-fetta3
129ada9e docs(fine-task): #562 dopo il secondo giro di verifica esterna, verdetti #1118-G e #1119-G, stato e report
5ed98b27 fix(gabbia): la raccolta si ferma se non vede tutto, e dice perché
bb6fe6db docs(fine-task): #562 dopo la verifica esterna, verdetti #1116-G e #1117-G, stato e report
e13b1812 Merge claude/mac-gabbia-fetta3 (eb7fce35) in claude/mac-gabbia-fetta4: codice già portato in 1330db70, conflitti solo nei report
312cc9eb chore(revisore): memoria review #1117-G
1330db70 fix(gabbia): la base del confronto la manda Gas, chi lavora non può più nascondere modifiche
eb7fce35 docs(fine-task): #561, data del segno di arresto, verdetto #1115-G, stato e report
245f1821 fix(gabbia): la data del segno di arresto la scrive Gas, non il file system
0a4f4f38 docs(fine-task): fetta 4 dei comandi sul Mac (#562), verdetti #1109-G, #1112-G, #1113-G e #1114-G, stato e report
d55caf43 Merge claude/mac-gabbia-fetta3 (solo report) in claude/mac-gabbia-fetta4
b9174131 chore(revisore): memoria review #1114-G
f426baa9 fix(gabbia): arresto anche se muore chi segue il lavoro, finestra chiusa e spegnimento come «ferma»
94e7c9af feat(gabbia): fetta 4 dei comandi sul Mac — le modifiche fatte da Gas arrivano su Telegram
45dd288c docs(fine-task): #561, verdetto #1106-G vero al posto della copia del #1107-G, esito del secondo giro di verifica esterna
076748e4 docs(fine-task): #561 dopo la verifica esterna, verdetti #1110-G e #1111-G, stato e report
3bf8a073 fix(gabbia): punti della verifica esterna #561 — ferma dal terminale, Ctrl-C, cartella unica
be30754b test(gabbia): la copia vecchia del test è già passata al gruppo (CI rossa da utente normale)
c026c037 docs(fine-task): fetta 3 dei comandi sul Mac (#561), verdetti da #1103-G a #1108-G, stato e report
54834d70 feat(gabbia): fetta 3 dei comandi sul Mac — Gas lavora sul proprio codice in una copia dentro la gabbia
```

NB: il commit di fine-task che contiene questo file non compare in questo log, per costruzione.

## §4 VERDETTO DEL REVISORE (per commit motore)

Commit 94e7c9af (fetta 4): review #1109-G, #1112-G e #1113-G. Commit f426baa9 (ultime basse e punti della verifica esterna #561): review #1114-G. Commit 1330db70 (verifica esterna della PR e basse di #1114-G): review #1116-G e #1117-G. Commit 5ed98b27 (secondo giro di verifica esterna): review #1118-G e #1119-G. Merge af18b5fd: review #1123-G; dopo il verdetto sono cambiati solo i report (R-1123G-1, R-1123G-2) e la memoria del revisore. Commit bff5214f (ultime note): review #1124-G sul primo diff e #1125-G dopo le correzioni. Commit 4373020a (note delle verifiche esterne su c93a274a e 1f44cfef): review #1126-G. Merge 0d655f7e e commit cb4246de (due note cosmetiche): review #1129-G, un verdetto solo per i due diff in fila; dopo il verdetto sono cambiate solo righe di `reports/stato_progetto.md` (R-1129G-1, R-1129G-2) e la memoria del revisore. Merge 5cfa8af8 (#560 da main): nessuna differenza nei file, nessuna review. Merge ea625449 (#559 da main): #1133-G. La scelta di fermare la raccolta alla prima lamentela, approvata in #1118-G e #1119-G, è cambiata qui e il revisore la riesamina nella #1126-G. La data del segno di arresto è la #1115-G, nell'handoff della #561. Il verdetto #1113-G dice che l'elenco dei file «non si riesce a falsare»: era sbagliato, lo corregge il revisore stesso nella #1116-G. Verdetti integrali; tolte solo le note per chi committa, che il revisore ha messo fuori dal verdetto. Le citazioni di riga si riferiscono al diff di ciascun giro.

I commit di #560 e #561 compresi nel ramo hanno i loro verdetti negli handoff di quelle PR (`git show 45f260da:reports/handoff.md`, `git show 44b21dc1:reports/handoff.md`, §4).

Review #1109-G:

## VERDETTO: APPROVATO CON RISERVE

**Review #1109-G**, fetta 4 dei comandi sul Mac: le modifiche fatte da Gas nella gabbia arrivano all'operatore su Telegram.
- Diff in stage del ramo `claude/mac-gabbia-fetta4`, base c026c037: 6 file, +168/−21.
- sha256 di `git diff --staged`: `5cbd93642f9662de3d7136b5684eb9cf68c40aacb2b6556852af5fa0c1007bd3`.
- Con `scripts/hash_diff_staged.sh`: `b94d8dbe37c84b645a8fc64266678e62e0c570f79faf488d65db2cbadfb7f522`.
- Gli hash sono uguali prima e dopo la review, e il codice nell'indice è uguale a quello nel worktree.

La strada scelta è giusta e segue la proposta §5:
- il diff arriva intero e dal codice di Gas, senza aprire file della copia;
- l'elenco dei file lo legge Gas e non si riesce a falsare;
- niente crash e niente token nei log.

Restano due riserve MEDIE sullo stesso punto: chi lavora nella gabbia può spegnere l'avviso «caratteri invisibili», cioè la difesa pensata contro di lui. Le correzioni sono di poche righe e le ho provate. Vanno chiuse prima del merge.

### Elementi esaminati
- `modules/gabbia/lavoro.py:686`: `file_del_diff` legge l'elenco dei file dal diff. Rischio: un contenuto o un nome che falsi l'elenco. Provati con git vero:
  - un finto «diff --git» nel contenuto;
  - nomi con « b/», virgolette, barra rovesciata, tabulazione, a capo, ritorno a capo, byte non UTF-8, spazi in testa e in coda.

  Esito: ok, i nomi sono sempre giusti. Unica imprecisione in R-1109G-5.
- `modules/gabbia/lavoro.py:738`: l'elenco nel messaggio viene prima dell'avviso di `modules/gabbia/lavoro.py:739`. Rischio: nomi lunghi. Esito: riserva R-1109G-1.
- `modules/gabbia/lavoro.py:676`: l'avviso si calcola sul diff salvato. Rischio: testo che nel diff non si legge. Esito: riserva R-1109G-2.
- `modules/gabbia/lavoro.py:682`: l'elenco dei caratteri che ingannano. Rischio: caratteri mancanti, tempi con una riga da 5 MB. Esito: tempi ok (al massimo 0,6 s), copertura riserva R-1109G-3.
- `modules/gabbia/lavoro.py:118`: uscite distinte della raccolta (66, 67, 69, 70). Rischio: motivi falsi. Esito: R-1108G-1 chiusa, resta un caso in R-1109G-5.
- `modules/telegram/bot.py:2148`: controllo del nome del file prima dell'intestazione. Rischio: intestazione iniettata. Rifiutati a capo finale, virgolette, spazi, cifre non latine, nome oltre 64 caratteri, valori non di testo. Esito: ok.
- `modules/telegram/bot.py:2158`: conta come consegnato solo un `ok` vero. Provate contro un server locale le risposte 413, 429, pagina non JSON, `ok: false`, rinvio, server lento e server spento: sempre «non riuscito», mai eccezioni, mai il token nel log. Esito: ok.
- `gas.py:8911`: invio dell'allegato solo per i lavori chiesti da Telegram. Se il file è sparito o l'invio fallisce, lo dice. Esito: ok nel codice (provato anche col diff presente), ma il test non lo dimostra (R-1109G-4).
- `tests/test_unit_gabbia_lavoro.py:307`: file senza permessi. Senza privilegi di root il test passa, e cade se si toglie il `chmod` della raccolta. Esito: ok.
- `reports/proposta_comandi_mac.md:259` e `scripts/gabbia/LEGGIMI.md:61`: testi coerenti col codice. «Fermati» a voce è dichiarato come ancora da fare. Esito: ok.

### Prove fatte
- **Suite**: kernel 1445 PASS, 0 FAIL. Insieme largo 2033 passati e 2 saltati (come dichiarato).
- **Invio**: byte ricevuti uguali al diff, anche con 5 MB su una riga sola e con un finto confine nel contenuto. Una richiesta per ogni destinatario.
- **Tempi e memoria con 5 MB**: undici diff costruiti per essere lenti, al massimo 0,6 s per l'avviso e 0,7 s per i nomi. Memoria del processo circa 110 MB.
- **Senza token Telegram**: nessun crash, due righe di avviso nel log, codice 0.
- **Mutanti**: 26, di cui 21 uccisi e 5 vivi.

### Riserve
- **R-1109G-1 (MEDIA)**: i nomi dei file fanno sparire l'avviso.
  - Con 15 file vuoti dal nome lungo (circa 350 caratteri di percorso) il messaggio arriva a 4096 e il taglio toglie l'avviso, i siti rifiutati e la risposta. Provato da capo a fondo con un lavoro vero nel banco. Bastano 8 nomi fatti di caratteri invisibili, perché ognuno diventa `<U+200B>`.
  - Riapre R-1103G-9 (siti rifiutati tagliati dal messaggio). Con 15 nomi da 120 caratteri invece ci sta tutto (2380).
  - Correzione provata: avviso prima dell'elenco, e in `lavora_cmd` `tronca_visibile(f, 100)` al posto di `rendi_visibili`. Lo stesso caso scende a 1978 caratteri con tutto dentro, 107 test verdi.
- **R-1109G-2 (MEDIA)**: un `.gitattributes` rende illeggibile il diff e spegne l'avviso.
  - Con `*.py -diff` un file di testo arriva come «GIT binary patch»: l'operatore non lo può leggere e il messaggio non dice niente.
  - Se accanto c'è un `.gitignore` che nasconde sé stesso e gli attributi, nell'elenco non compare nemmeno il `.gitattributes`.
  - Correzione provata: nella cartella git nuova della raccolta, scrivere in `info/attributes` la riga `* !diff !text !eol !crlf !ident !filter !working-tree-encoding`. L'avviso torna, 107 test verdi.
  - Resta il file con un byte zero, che per git è binario: conviene dire nel messaggio quanti file nelle modifiche non si possono leggere.
- **R-1109G-3 (BASSA)**: l'elenco dei caratteri è più corto di quello che il bot già usa per i nomi. Mancano:
  - il ritorno a capo da solo. Provato: `+# nota`, ritorno a capo, ` print(...)`. Python esegue la seconda parte, che in un lettore può sembrare una riga già esistente, e l'avviso non scatta;
  - ESC, U+200E, U+200F, U+061C, U+3164 e i caratteri «tag» U+E00xx.
- **R-1109G-4 (BASSA)**: cinque mutanti vivi.
  - Invio anche dal terminale: `tests/test_unit_gabbia_lavoro.py:960` e la riga subito dopo provano il caso col diff già cancellato, quindi «dal terminale non esce niente» non è dimostrato.
  - `git add` fallito senza uscita propria (70).
  - Isolamenti bidi tolti dall'elenco.
  - BOM e U+2060 tolti dall'elenco.
  - Dettaglio dell'errore scritto nel log di `invia_documento`: il test guarda il motivo, non il log.
- **R-1109G-5 (COSMETICA)**:
  - Un file diventato collegamento è contato due volte («File cambiati (2): a.py, a.py»).
  - Un nome con virgole o con 120 spazi può sembrare più file o una riga in più.
  - L'uscita 66 dice «cartella temporanea» anche quando manca la cartella `gas`.
  - I byte mandati si rileggono dal disco senza confrontarli con l'impronta. La cartella è solo dell'operatore, quindi il rischio è basso.

### Rischi esplicitamente esclusi (non verificati)
- macOS, Seatbelt, sudo e bash 3.2: non riproducibili qui. La gabbia nei test è finta; git, processi e file sono veri.
- Telegram vero: nessun invio fatto. Come l'app mostra il file e i suoi limiti reali non sono provati.
- Stato della CI sulla PR #561: non letto, il gate locale ha fermato il comando.
- Token di Claude codificato apposta dentro il diff (per esempio in base64): non fermato, ed è già requisito della fetta 5. Qui il diff va solo alle chat dell'operatore.

Review #1112-G:

## VERDETTO: APPROVATO CON RISERVE

**Review #1112-G**, fetta 4 dei comandi sul Mac, secondo giro dopo #1109-G: le modifiche fatte da Gas nella gabbia arrivano all'operatore su Telegram.
- Diff in stage del ramo `claude/mac-gabbia-fetta4`, base 076748e4: 8 file, +242/−24.
- sha256 di `git diff --staged`: `000587fdcaa8e45899766533a1f192c1a87a68391fd6598ff8ceffd1c38f1313`.
- Con `scripts/hash_diff_staged.sh`: `d0594a4534f8cdef5d13fedafadf605e530c297faae4399de0d02bae488079d1`.
- Gli hash sono uguali prima e dopo la review, e il codice nell'indice è uguale a quello nel worktree.

Le due riserve MEDIE di #1109-G sono chiuse, provate rilanciando le stesse sonde. Chi lavora nella gabbia non può più spegnere l'avviso allungando i nomi dei file o con un `.gitattributes`. Restano tre riserve BASSE e una COSMETICA. Non ho trovato crash, token nei log o slicing della cronologia.

### Stato delle riserve precedenti
| Riserva | Stato | Prova |
|---|---|---|
| R-1109G-1 (nomi che tagliano l'avviso) | chiusa | Lavoro da capo a fondo con 15 nomi da circa 350 caratteri: 2014 caratteri, con avviso, siti e risposta. Con 40 nomi di emoji il taglio toglie solo la fine dell'elenco e la risposta |
| R-1109G-2 (`.gitattributes` che nasconde il testo) | chiusa | Attributi visibili, nascosti da un `.gitignore` e in `.git/info`: il testo si legge e l'avviso scatta. Un file con un byte zero è contato fra i binari |
| R-1109G-3 (caratteri mancanti) | chiusa per quelli segnalati | Ritorno a capo a metà riga, ESC e «tag» ora danno l'avviso. Resto in R-1112G-1 |
| R-1109G-4 (test mancanti) | chiusa | I cinque mutanti vivi del primo giro ora cadono |
| R-1109G-5 (doppioni, motivi, impronta) | chiusa | Un file diventato collegamento è contato una volta. Motivi corretti senza la cartella `gas`. Diff cambiato dopo: non mandato e detto |
| R-1111G-1 (Ctrl-C prima del lucchetto) | chiusa per il primo caso | Segnale vero a un processo vero: esce in 0,1 s. Il secondo caso resta, in R-1112G-3 |
| R-1111G-2 (test sulla cartella vera) | chiusa | Quattro suite (Telegram, sottofondo, manutenzione) col lucchetto in mano a un altro processo: 711 passati, nessun segno «ferma» lasciato |
| R-1111G-3 (motivo durante il clone) | chiusa | Il motivo è l'arresto; rimettendo l'ordine di prima il test cade |

### Elementi esaminati
- `modules/gabbia/lavoro.py:125`: annulla gli attributi della copia nella cartella git nuova. Rischio: un'altra strada per rendere illeggibile il testo. Provati attributi nella radice, in una sottocartella e in `.git/info`, `* binary`, fine riga forzata. Esito: ok.
- `modules/gabbia/lavoro.py:705`: l'espressione dei caratteri che ingannano. Rischio: tempi con 5 MB, falsi allarmi, buchi. Al massimo 0,2 s su undici diff costruiti apposta; nessun falso allarme su emoji, tabulazioni e file di Windows. Esito: riserva R-1112G-1.
- `modules/gabbia/lavoro.py:697`: cerca sul testo decodificato con sostituzione. Rischio: un file non UTF-8 che faccia fallire il lavoro. Provato: nessun errore, e l'avviso scatta anche lì. Esito: ok.
- `modules/gabbia/lavoro.py:698`: conta i file che non si leggono. Rischio: un contenuto che falsi il conto. Le righe di contenuto cominciano sempre con «+», «-» o spazio. Esito: ok.
- `modules/gabbia/lavoro.py:774`: elenco dei file dopo gli avvisi, uno per riga. Esito: ok.
- `modules/gabbia/lavoro.py:769`: siti rifiutati tagliati a 80 caratteri. Esito: riserva R-1112G-2.
- `modules/gabbia/lavoro.py:585`: l'arresto dell'operatore vince sul motivo della copia. Rischio: nascondere un errore vero. Succede solo se l'operatore ha davvero fermato. Esito: ok.
- `gas.py:8901`: Ctrl-C prima della partenza esce subito. Esito: ok nel caso segnalato, riserva R-1112G-3 nell'altro.
- `gas.py:8924`: confronta i byte da mandare con l'impronta (§5, regola 4 della proposta). Esito: ok.
- `modules/telegram/bot.py:2148` e `modules/telegram/bot.py:2158`: nome del file e consegna. Riprovati contro un server locale, con risposte di errore, server lento e server spento: mai eccezioni, mai il token nel log. Esito: ok.
- `tests/test_unit_gabbia_lavoro.py:1005`: prova dal terminale col diff presente. Il mutante che manda anche dal terminale ora cade. Esito: ok.
- `tests/test_unit_telegram_voce.py:1478`: il test non tocca più la cartella vera. Esito: ok.
- `reports/proposta_comandi_mac.md:259` e `scripts/gabbia/LEGGIMI.md:61`: coerenti col codice. Esito: ok.

### Prove fatte
- **Suite**: kernel 1445 PASS, 0 FAIL. Insieme largo 2070 passati e 2 saltati, come dichiarato. `test_unit_gabbia.py` e `test_unit_gabbia_lavoro.py` senza privilegi di root: 286 passati e 2 saltati.
- **Ctrl-C vero** in tre momenti: prima del lucchetto, durante il lavoro, con un altro lavoro in corso.
- **Senza token Telegram**: nessun crash, due avvisi nel log, codice 0.
- **Mutanti**: 26, di cui 22 uccisi e 4 vivi.

### Riserve nuove
- **R-1112G-1 (BASSA)**: due variabili diverse possono sembrare uguali, senza avviso.
  - U+FE0F e U+200D sono esclusi per le emoji, ma Python li accetta dentro un nome. Eseguito davvero: `tetto = 5` e `tetto` + U+FE0F `= 500` stampano `5 500`. Vale anche per U+E0100, che non è nell'elenco.
  - Correzione provata solo sull'espressione, non sulla suite: segnalare U+200D e U+FE0F quando vengono subito dopo una lettera (`[^\W\d][\u200d\ufe0f]`). Le emoji restano fuori. U+E0100-U+E01EF si possono segnalare sempre.
- **R-1112G-2 (BASSA)**: il taglio dei siti rifiutati toglie la parte che conta.
  - Un nome come `api.github.com.aaa….bbb….ladro.example` si legge «api.github.com.aaa….bbbb», senza il dominio vero e senza segno di taglio. Prima di questo diff si vedeva intero.
  - Correzione (non provata): tenere la fine, per esempio `s if len(s) <= 80 else "…" + s[-79:]`.
- **R-1112G-3 (BASSA)**: Ctrl-C ferma il lavoro di un altro.
  - È il secondo caso di R-1111G-1. Se dal terminale si lancia un lavoro mentre ce n'è già uno, Ctrl-C nel secondo di attesa mette il segno «ferma» e chiude l'altro. Le modifiche di quello restano salve.
  - Correzione (non provata): chiamare `ferma` solo se il lucchetto è di questo processo.
- **R-1112G-4 (COSMETICA)**:
  - Quattro mutanti vivi: nomi non tagliati in `lavora_cmd` (il test li taglia da sé), solo `!diff` negli attributi, «GIT binary patch» senza inizio riga, decodifica severa. Il codice in questi casi è giusto, manca il test.
  - Con Ctrl-C prima della partenza si legge «tengo le modifiche» e poi una traccia di errore di Python.
  - Una riga del test dei caratteri è lunga 124 colonne.

### Rischi esplicitamente esclusi (non verificati)
- macOS, Seatbelt, sudo e bash 3.2: non riproducibili qui. La gabbia nei test è finta; git, processi, file e segnali sono veri.
- Telegram vero: nessun invio fatto. Come l'app mostra il file non è provato.
- Stato della CI: non letto.
- Trucchi visibili ma facili da non notare (codice spinto a destra con molti spazi, lettere simili di altri alfabeti): fuori dallo scopo dell'avviso, li ferma solo chi legge.
- Token di Claude codificato apposta nel diff: già requisito della fetta 5.

Review #1113-G:

## VERDETTO: APPROVATO CON RISERVE

**Review #1113-G**, fetta 4 dei comandi sul Mac, terzo giro: le modifiche fatte da Gas nella gabbia arrivano all'operatore su Telegram.
- Diff in stage del ramo `claude/mac-gabbia-fetta4`, base 076748e4: 8 file, +267/−27.
- sha256 di `git diff --staged`: `03433087c67661830f60c110c8a29b564c548f9b6e3460bd2b13287f9bef5b92`.
- Con `scripts/hash_diff_staged.sh`: `979e134ed3cb2b6a22a4f951eee9685fad6b1dd2b086ecd3ab476d62f8b66563`.
- Gli hash sono uguali prima e dopo la review, e il codice nell'indice è uguale a quello nel worktree.

**Esito complessivo della fetta**: si può salvare. Restano due riserve BASSE, nessuna MEDIA o ALTA.
- Il diff arriva intero all'operatore, confrontato con la sua impronta.
- L'elenco dei file lo legge Gas e non si riesce a falsare.
- Gli avvisi restano nel messaggio anche se chi lavora nella gabbia prova a spingerli fuori.
- Non ho trovato crash, token nei log o slicing della cronologia.

**Ambito**: ho confrontato file per file con l'indice di #1112-G. Sono cambiati solo `gas.py`, `modules/gabbia/lavoro.py`, i suoi test e la memoria del revisore. Il resto vale come esaminato in #1109-G e #1112-G, e le suite sono state rilanciate su tutto.

### Stato delle riserve di #1112-G
| Riserva | Stato | Prova |
|---|---|---|
| R-1112G-1 (variabili uguali a vedersi) | chiusa per i caratteri segnalati | `tetto` + U+FE0F, U+200D o U+E0100 ora danno l'avviso. Nessun falso allarme su emoji composte, tasti «1️⃣», «ℹ️», «™️». Resto in R-1113G-2 |
| R-1112G-2 (dominio vero tagliato) | chiusa | Dei siti lunghi resta la fine, con «…» davanti. Rimettendo la testa il test cade |
| R-1112G-3 (Ctrl-C ferma il lavoro di un altro) | chiusa | Segnale vero a un processo vero con un altro lavoro in corso: esce, e l'altro non riceve il segno «ferma» |
| R-1112G-4 (test, traccia di Python, riga lunga) | chiusa | I quattro mutanti vivi ora cadono, niente traccia di Python, nessuna riga oltre 120 colonne |

Le riserve di #1109-G e #1111-G, chiuse in #1112-G, restano chiuse: le sonde rilanciate danno gli stessi esiti.

### Elementi esaminati
- `gas.py:8900`: Ctrl-C ferma solo se il lucchetto è di questo processo. Rischio: fermare un altro lavoro, o non fermare il proprio. Provato in tre casi con segnali veri. Esito: ok.
- `gas.py:8910`: messaggio di uscita, con codice 130. Rischio: dire una cosa falsa. Esito: riserva R-1113G-1.
- `modules/gabbia/lavoro.py:538` e `modules/gabbia/lavoro.py:545`: accendono e spengono `in_mano`. Rischio: segno rimasto acceso o mai acceso. Togliendo l'una o l'altra riga i test cadono. Esito: ok.
- `modules/gabbia/lavoro.py:714`: la regola «dopo una lettera o una cifra». Rischio: tempi con 5 MB, falsi allarmi, buchi. Al massimo 0,27 s. Esito: riserva R-1113G-2.
- `modules/gabbia/lavoro.py:777`: siti rifiutati, resta la fine. Esito: ok.
- `modules/gabbia/lavoro.py:125`: attributi della copia annullati, compresi quelli di fine riga. Esito: ok, ora coperto anche dal test di `tests/test_unit_gabbia_lavoro.py:353`.
- `tests/test_unit_gabbia_lavoro.py:1007`: i nomi lunghi si tagliano davvero in `lavora_cmd`. Esito: ok.
- `tests/test_unit_gabbia_lavoro.py:1081`: uscita prima della partenza, senza fermare nessuno. Esito: ok.

### Prove fatte
- **Suite**: kernel 1445 PASS, 0 FAIL. Insieme largo 2074 passati e 2 saltati. `test_unit_gabbia.py` e `test_unit_gabbia_lavoro.py` senza privilegi di root: 290 passati e 2 saltati.
- **Ctrl-C vero**: prima della partenza e con un lavoro altrui esce subito con codice 130. Durante il proprio lavoro lo ferma e lo racconta.
- **Sonde dei giri precedenti**: 15 nomi lunghi, `.gitattributes` nascosto, file non UTF-8, motivi della raccolta. Tutte come attese.
- **Mutanti**: 16 sulle righe nuove e sui quattro vivi di prima, tutti uccisi.

### Riserve nuove
- **R-1113G-1 (BASSA)**: il secondo Ctrl-C può dire il falso.
  - Se arriva durante la pulizia finale, a modifiche già salvate, si legge «Fermo il lavoro e tengo le modifiche» e poi «Uscito: nessuna modifica salvata». Provato: il file `.diff` invece c'è. Niente va perso, ma l'operatore può credere di sì.
  - Correzione (non provata): un testo che non afferma il fatto, per esempio «Uscito. Se le modifiche erano già state raccolte, sono in .gas_gabbia/».
- **R-1113G-2 (BASSA)**: restano 22 caratteri invisibili che Python accetta in un nome senza avviso.
  - Sono U+FE00-U+FE0E, U+034F, U+17B4, U+17B5, U+180B-U+180D e U+180F. Eseguito davvero: `tetto` e `tetto` + U+FE00 valgono 5 e 500.
  - Correzione provata su una copia: U+FE0E insieme a U+200D e U+FE0F nella regola «dopo una lettera», gli altri sempre segnalati. Restano zero caratteri scoperti di questo tipo, 148 test verdi.
  - Caso estremo che resta anche dopo: U+FE0F messo dopo un accento scritto come carattere separato.

### Rischi esplicitamente esclusi (non verificati)
- macOS, Seatbelt, sudo e bash 3.2: non riproducibili qui. La gabbia nei test è finta; git, processi, file e segnali sono veri.
- Telegram vero: nessun invio fatto. Come l'app mostra il file non è provato.
- Stato della CI: non letto.
- Trucchi visibili ma facili da non notare (codice spinto a destra con molti spazi, lettere simili di altri alfabeti): fuori dallo scopo dell'avviso, li ferma solo chi legge.
- Token di Claude codificato apposta nel diff: già requisito della fetta 5.

Review #1114-G:

## VERDETTO: APPROVATO CON RISERVE

**Review #1114-G**, fetta 4 dei comandi sul Mac, secondo passo: chiude due punti della verifica esterna #561 (V-2, V-6) e le due riserve rimaste di #1113-G.
- Diff in stage del ramo `claude/mac-gabbia-fetta4`, base 94e7c9af: 7 file, +122/−58.
- sha256 di `git diff --staged`: `c4fdf778c394c6b98b32d253ce837b523576f4461eece24024561b89ca922b38`.
- Con `scripts/hash_diff_staged.sh`: `d44da3df0466f0eb5948e3ec2e58ee42d8fa25ae5fc3a2a6e49e7a6c41f48343`.
- Gli hash sono uguali prima e dopo la review, e il codice nell'indice è uguale a quello nel worktree.

**Esito**: si può salvare. Restano tre riserve BASSE e una COSMETICA, nessuna MEDIA o ALTA. Con la finestra chiusa, SIGTERM (il segnale dello spegnimento) o Ctrl-C le modifiche già fatte non si perdono più e nella gabbia non resta niente acceso. Non ho trovato crash, token nei log o slicing della cronologia.

### Stato dei punti
| Punto | Stato | Prova |
|---|---|---|
| V-2 (finestra chiusa o SIGTERM lasciano girare la gabbia) | chiusa | 24 prove con segnali veri a un processo vero, tutte bene. Se il processo del lavoro è morto, `ferma` uccide quello che gira ancora. Il lavoro dopo lo dice |
| V-6 («/sblocca non ancora» riapre) | chiusa | Con altro testo dopo non riapre e spiega come fare, anche con a capo o col nome del bot. «/blocca subito» blocca comunque |
| R-1113G-1 (messaggio di uscita falso) | chiusa | Ora dice dove guardare, senza affermare che non c'è niente |
| R-1113G-2 (caratteri mancanti) | chiusa | Zero caratteri invisibili di quel tipo accettati da Python senza avviso, nessun falso allarme sulle emoji provate |

### Elementi esaminati
- `gas.py:8911`: SIGTERM e SIGHUP trattati come Ctrl-C. Rischio: modifiche perse, processi vivi, segnali ripetuti. Provato in sei fasi (prima della partenza, controlli, copia, lavoro, raccolta, pulizia) per SIGTERM, SIGHUP, Ctrl-C e terminale finto chiuso davvero. Tre SIGTERM di fila vanno bene. Esito: ok, con riserva R-1114G-1.
- `gas.py:8908`: ferma solo il proprio lavoro. Rischio: la nuova risposta a due valori letta come sempre vera. Prende il primo valore. Esito: ok.
- `gas.py:8928`: stampa finale protetta se la finestra non c'è più. Senza la protezione il test cade. Esito: ok.
- `gas.py:8918`: messaggio di uscita. Esito: ok.
- `modules/gabbia/lavoro.py:242`: `ferma` risponde (riuscito, testo). Rischio: uccidere quando non deve. Con la sola copia `p-…` del doctor, cartelle estranee o un collegamento chiamato `g-…` non uccide niente. Esito: ok nel codice, riserve R-1114G-2 e R-1114G-3.
- `modules/gabbia/lavoro.py:254`: uccide se c'è una copia rimasta. Rischio: colpire un lavoro che sta partendo. Tre `ferma` di fila durante la partenza, con una copia vecchia: nessuna uccisione, il lavoro si ferma nel modo normale. Esito: ok, nota in R-1114G-4.
- `modules/gabbia/lavoro.py:597`: conta i lavori interrotti prima di toglierli. Contandoli dopo, il test cade. Esito: riserva R-1114G-2 sul significato.
- `modules/gabbia/lavoro.py:726`: caratteri aggiunti all'espressione. Al massimo 0,2 s con 5 MB. Esito: ok.
- `modules/telegram/bot.py:1498`: `/ferma` mostra la risposta della gabbia solo se c'è. Esito: ok.
- `modules/telegram/bot.py:1513`: `/sblocca` solo se scritto da solo. Esito: ok.
- `tests/test_unit_telegram_voce.py:1478`: il test continua a non toccare la cartella vera. Esito: ok.
- `scripts/gabbia/LEGGIMI.md:66`: dice che la finestra chiusa vale come Ctrl-C. Coerente col codice. Esito: ok.

### Prove fatte
- **Suite**: kernel 1445 PASS, 0 FAIL. Insieme largo 2086 passati e 2 saltati. `test_unit_gabbia.py` e `test_unit_gabbia_lavoro.py` senza privilegi di root: 302 passati e 2 saltati.
- **Segnali**: in tutte le 24 prove zero processi vivi, zero copie rimaste e lucchetto libero. Il diff è salvato in tutte quelle dalla fase «lavoro» in poi.
- **Mutanti**: 20, di cui 16 uccisi e 4 vivi.

### Riserve nuove
- **R-1114G-1 (BASSA)**: `nohup` non protegge più.
  - Chi lancia `nohup python3 gas.py lavora …` chiede che il lavoro continui a finestra chiusa. Il codice riattiva SIGHUP anche se era ignorato, quindi il lavoro si ferma. Provato. Le modifiche fatte fin lì restano.
  - Correzione provata: non toccare i segnali già ignorati (`if signal.getsignal(s) is not signal.SIG_IGN`). Con questa il lavoro arriva in fondo.
- **R-1114G-2 (BASSA)**: una copia rimasta non vuol dire lavoro perso.
  - Se un lavoro finisce bene ma la sua copia non si riesce a togliere, ogni `/ferma` dice «si era interrotto… Le sue modifiche sono perse», e il lavoro dopo dice «interrotti a metà, con le modifiche perse: 1». È falso: il diff è salvato. Provato.
  - La frase si ripete a ogni `/ferma`, anche quando non girava più niente, finché non parte un altro lavoro.
  - Correzione provata: contare solo le copie senza il loro `.diff` in `.gas_gabbia/`. I messaggi falsi spariscono, 160 test verdi. La ripetizione per un lavoro davvero interrotto resta.
- **R-1114G-3 (BASSA)**: nessun test prova che `ferma` lasci stare un doctor in corso. Il mutante che guarda anche le copie `p-…` resta vivo, perché il test del doctor non crea la sua copia. Il codice è giusto; manca la prova su un punto importante.
- **R-1114G-4 (COSMETICA)**:
  - Fra il controllo «c'è un lavoro?» e l'uccisione c'è una finestra brevissima. Con una copia vecchia rimasta, un lavoro che parte proprio lì verrebbe ucciso. È successo solo allargandola apposta a un secondo. Tenere il lucchetto durante l'uccisione la chiuderebbe (non provato).
  - Altri tre mutanti vivi: stampa di uscita non protetta, stampa finale senza `flush`, copia non controllata.

### Rischi esplicitamente esclusi (non verificati)
- macOS, Seatbelt, sudo e bash 3.2: non riproducibili qui. La gabbia nei test è finta; git, processi, file, segnali e terminale sono veri.
- Spegnimento vero del Mac: il sistema concede pochi secondi, e se la raccolta non finisce in tempo le modifiche si perdono. Non misurato.
- Telegram vero: nessun invio fatto.
- Stato della CI: non letto.
- V-1, V-4 e V-5 della verifica esterna riguardano i report: fuori da questo diff. V-3 è chiusa in 94e7c9af.
- Token di Claude codificato apposta nel diff: già requisito della fetta 5.

Review #1116-G:

## VERDETTO: APPROVATO CON RISERVE

**Review #1116-G**, fetta 4 dei comandi sul Mac, terzo passo: chiude la V-1 MEDIA della verifica esterna #562 (la base del confronto si poteva falsificare) e le quattro riserve di #1114-G.
- Diff in stage del ramo `claude/mac-gabbia-fetta4`, base 0a4f4f38: 5 file, +218/−85.
- sha256 di `git diff --staged`: `d5e85f6e471253da1291102e1cf3222b31e56af3be2d0ab097e1f976ee523bea`.
- Con `scripts/hash_diff_staged.sh`: `0df3ff5d3709b458a594315938bdf9a91b47e94d3e9260873515325858942e05`.
- Gli hash sono uguali prima e dopo la review, e il codice nell'indice è uguale a quello nel worktree.

**Esito**: la correzione è giusta e regge. Resta una riserva MEDIA dello stesso tipo della V-1, solo sui file nuovi e solo dove il disco non distingue le maiuscole, come di norma sul Mac. Si chiude con una parola, provata. Va chiusa prima del merge.

**Correzione mia**: la V-1 era sfuggita a tutti i miei giri. In #1113-G avevo scritto che l'elenco dei file «non si riesce a falsare»: era sbagliato.

### Stato dei punti
| Punto | Stato | Prova |
|---|---|---|
| V-1 #562 (base falsificabile) | chiusa | Il blob della base riscritto non nasconde più niente. Altri attacchi alla base (indice, `replace`, sparse, alternates, configurazione): la modifica si vede sempre |
| V-2 #562 (test instabile) | chiusa | Il segno prende l'ora dell'orologio. Rimettendo l'ora del file system il test nuovo cade. Test di arresto ripetuti sei volte, sempre verdi |
| R-1114G-1 (`nohup`) | chiusa | Con SIGHUP ignorato il lavoro arriva in fondo, provato con un segnale vero |
| R-1114G-2 (lavoro finito detto perso) | chiusa | Copia non tolta di un lavoro riuscito: `/ferma` non dice niente, il lavoro dopo non lo conta |
| R-1114G-3 (test sul doctor) | chiusa | Il test nuovo crea la copia di prova del doctor e cade se `ferma` uccide |
| R-1114G-4 (finestra durante l'uccisione) | chiusa | Allargandola a un secondo, il lavoro nuovo non viene più ucciso: si ferma nel modo normale e tiene le modifiche |

### Elementi esaminati
- `modules/gabbia/lavoro.py:346`: il pacchetto della base si prende dal clone, prima che la gabbia ci possa entrare. Rischio: repo di forma diversa, memoria, tempi. Provato col repo vero in cinque forme: completo, superficiale, con oggetti sciolti, con HEAD staccato, con più pacchetti. Pacchetto da 4,6 MB, memoria del processo circa 50 MB. Esito: ok.
- `modules/gabbia/lavoro.py:121` e le righe seguenti: `read` prende il token, `index-pack` il resto. Rischio: byte persi fra i due. Provato con dash, bash e bash in modo POSIX: diff sempre giusto e applicabile al repo. Raccolta in 0,2 s. Esito: ok.
- `modules/gabbia/lavoro.py:120`: toglie ogni `.git` lasciato dal lavoro. Esito: riserva R-1116G-1.
- `modules/gabbia/lavoro.py:129`: cartelle di servizio che non entrano nel conto. Esito: riserva R-1116G-2.
- `modules/gabbia/lavoro.py:730`: separa la prima riga (il conto) dal diff. Rischio: diff rovinato. Esito: riserva R-1116G-3.
- `modules/gabbia/lavoro.py:731`: tetto a 5 MB sul solo diff. 4,9 MB passano, 5,1 MB si perdono e viene detto. Esito: ok.
- `modules/gabbia/lavoro.py:641`: scrive `[fine]` in fondo al diario. Esito: ok, con nota in R-1116G-3.
- `modules/gabbia/lavoro.py:257`: tiene il lucchetto mentre uccide, e lo ridà sempre. Esito: ok.
- `modules/gabbia/lavoro.py:184`: data del segno di arresto. Esito: ok.
- `gas.py:8912`: non tocca i segnali già ignorati. Esito: ok.
- `tests/test_unit_gabbia_lavoro.py:405`: riproduce la falsificazione della V-1. Esito: ok.
- `reports/proposta_comandi_mac.md:259`: coerente col codice. `scripts/gabbia/LEGGIMI.md:82`: vedi R-1116G-2.

### Prove fatte
- **Suite**: kernel 1445 PASS, 0 FAIL. Insieme largo 2094 passati e 2 saltati. `test_unit_gabbia.py` e `test_unit_gabbia_lavoro.py` senza privilegi di root: 310 passati e 2 saltati.
- **28 attacchi alla raccolta**: `.gitattributes`, `.gitignore`, `.gitmodules`, sotto-repo di vari tipi, `gas` sostituito da un collegamento, code speciali al posto dei file, un processo rimasto acceso che riscrive la cartella della raccolta. Nessuno nasconde modifiche ai file di partenza dentro `gas`. Quello che viene spostato fuori da `gas` risulta cancellato.
- **`/blocca` con i 4,6 MB non letti**: si ferma subito, niente processi né copie rimasti.
- **Sonde dei giri precedenti**: 47 su 47 come attese, comprese le 24 sui segnali veri.
- **Mutanti**: 18, di cui 15 uccisi e 3 vivi.

### Riserve nuove
- **R-1116G-1 (MEDIA)**: una cartella `.GIT` maiuscola fa sparire file nuovi.
  - La raccolta cerca `.git` alla lettera. Dove il disco non distingue le maiuscole, git apre `.GIT` come se fosse `.git` e tratta la cartella come un sotto-repo. I file nuovi lì dentro non compaiono né nel diff, né nell'elenco, né nel conto degli esclusi, senza avviso.
  - Provato per simulazione, perché qui il disco le distingue: ho fatto saltare la rimozione e il file nuovo è sparito, mentre il messaggio diceva solo «a.py». Non provato su macOS.
  - C'era già prima di questo diff. Limiti: serve farlo apposta, vale solo per file nuovi in cartelle nuove, e quello che sparisce non entra nelle modifiche.
  - Correzione provata: `find . -iname .git`. Il caso `.GIT` si vede, 168 test verdi.
- **R-1116G-2 (BASSA)**: il conto dei file esclusi ha dei buchi non detti.
  - Un file nuovo messo in `venv/`, `.x_cache/` o `*.egg-info/` con un `.gitignore` accanto non è né nel diff né nel conto. Provato: il messaggio dice solo «Nessuna modifica salvata».
  - È una scelta scritta nel codice, ma `scripts/gabbia/LEGGIMI.md:82` dice che Gas dice quanti sono, senza eccezioni. Basta scriverlo lì o nel messaggio.
- **R-1116G-3 (BASSA)**: due errori interni danno un esito sbagliato. Non ho trovato un modo di provocarli dalla gabbia; li ho simulati.
  - Se il conto non esce, la prima riga del diff viene presa per il conto: il primo file sparisce dall'elenco, il diff è rovinato e il lavoro risulta riuscito. Meglio rifiutare quando la prima riga non è un numero.
  - Se `[fine]` non si riesce a scrivere (disco pieno), l'esito diventa «errore interno» e il diff già salvato non viene detto né mandato. Basta proteggere quella scrittura.
- **R-1116G-4 (COSMETICA)**:
  - `_salva_diff` dichiara di non restituire niente ma finisce con `return esito` (`modules/gabbia/lavoro.py:760`).
  - Tre mutanti vivi: uno equivalente, uno sulla corsa fra `~/Gas` e il clone, uno sull'errore di lettura in `ferma`.
  - Il codice della gabbia può scrivere `[fine]` sugli errori. Conta solo se Gas muore proprio durante la raccolta.
  - Una riga di test è lunga 125 colonne.

### Rischi esplicitamente esclusi (non verificati)
- macOS, Seatbelt, sudo e bash 3.2: non riproducibili qui. La gabbia nei test è finta; git, processi, file e segnali sono veri.
- Uccisione dei processi su macOS: qui «uccidi tutto» funziona. Se sul Mac un processo sopravvivesse, potrebbe riscrivere la cartella della raccolta.
- Telegram vero: nessun invio fatto.
- Stato della CI: non letto. La V-2 è chiusa per ragionamento e test locali, non per una CI verde.
- Token di Claude codificato apposta nel diff: già requisito della fetta 5.

Review #1117-G:

## VERDETTO: APPROVATO CON RISERVE

**Review #1117-G**, fetta 4 dei comandi sul Mac, terzo passo, secondo giro: chiude le riserve di #1116-G, nate dalla V-1 MEDIA della verifica esterna #562.
- Diff in stage del ramo `claude/mac-gabbia-fetta4`, base 0a4f4f38: 6 file, +285/−86.
- sha256 di `git diff --staged`: `63947101df2d9f5ecb6250179a4ad1d1852af809ea0be92f1ef7b935dfc56e2e`.
- Con `scripts/hash_diff_staged.sh`: `936247f8f4628ba047d318a5cce8af3283bc854557ebc43a97a605907255233c`.
- Gli hash sono uguali prima e dopo la review, e il codice nell'indice è uguale a quello nel worktree.

**Esito complessivo della fetta**: si può salvare. Resta una sola riserva COSMETICA.
- La base del confronto la manda Gas e chi lavora nella gabbia non la può toccare. In 28 attacchi nessuno ha nascosto modifiche ai file di partenza dentro `gas`.
- I file nuovi si vedono nel diff o sono contati fra gli esclusi. L'eccezione sono le cache e gli ambienti Python, dichiarata in LEGGIMI.
- Non ho trovato crash, token nei log o slicing della cronologia.

**Ambito**: ho confrontato file per file con l'indice di #1116-G. Sono cambiati `modules/gabbia/lavoro.py`, i suoi test, LEGGIMI e la memoria del revisore. Le parti non cambiate valgono come esaminate in #1116-G; suite, attacchi e sonde sono stati rilanciati su tutto, il repo vero in due forme su cinque.

**Correzione che resta valida**: in #1113-G avevo scritto che l'elenco dei file «non si riesce a falsare». Era sbagliato, come ha mostrato la V-1.

### Stato dei punti
| Punto | Stato | Prova |
|---|---|---|
| V-1 #562, MEDIA (base falsificabile) | chiusa | Il blob della base riscritto non nasconde più niente. Rimettendo in prestito gli oggetti della copia i test cadono |
| R-1116G-1, MEDIA (`.GIT` maiuscolo) | chiusa | `.GIT` e `.Git` vengono tolti e i file nuovi si vedono. Il test cade senza la correzione. Su un disco vero del Mac non è provato |
| R-1116G-2, BASSA (conto con buchi non detti) | chiusa | LEGGIMI elenca le cartelle non contate, e il messaggio lo dice quando c'è un conto. Resto in R-1117G-1 |
| R-1116G-3, BASSA (errori interni) | chiusa | Senza il conto la raccolta si rifiuta. Se `[fine]` non si scrive, l'esito e il diff restano |
| R-1116G-4, COSMETICA | chiusa, salvo una nota | `return` tolto, test aggiunti, righe a posto. La nota su `[fine]` è in R-1117G-1 |

La V-2 #562 (test instabile) e le R-1114G-1..4, chiuse in #1116-G, restano chiuse.

### Elementi esaminati
- `modules/gabbia/lavoro.py:122`: toglie `.git` anche scritto con le maiuscole. Rischio: togliere altro, o lasciare sotto-repo. Provati sotto-repo come cartella, file, collegamento e maiuscolo: i file nuovi si vedono sempre. Esito: ok.
- `modules/gabbia/lavoro.py:736`: rifiuta se la prima riga non è un numero. Rischio: rifiutare un lavoro buono. Col repo vero e senza modifiche passa. Esito: ok.
- `modules/gabbia/lavoro.py:738`: tetto a 5 MB. 4,9 MB passano, 5,1 MB si perdono e viene detto. Esito: ok.
- `modules/gabbia/lavoro.py:646`: la scrittura di `[fine]` fallita lascia un avviso nel log e non perde l'esito. Esito: ok.
- `modules/gabbia/lavoro.py:839`: messaggio sui file esclusi. Esito: ok, nota in R-1117G-1.
- `modules/gabbia/lavoro.py:348`: il pacchetto della base si prende dal clone ancora chiuso. Un cambio in `~/Gas` durante il clone non entra nel confronto, e ora c'è il test. Esito: ok.
- `tests/test_unit_gabbia_lavoro.py:420`, `tests/test_unit_gabbia_lavoro.py:428`, `tests/test_unit_gabbia_lavoro.py:444`, `tests/test_unit_gabbia_lavoro.py:451` e `tests/test_unit_gabbia_lavoro.py:1153`: i cinque test nuovi. Ognuno cade se si toglie la sua correzione. Esito: ok.
- `scripts/gabbia/LEGGIMI.md:83`: coerente col codice. Esito: ok.

### Prove fatte
- **Suite**: kernel 1445 PASS, 0 FAIL. Insieme largo 2099 passati e 2 saltati. `test_unit_gabbia.py` e `test_unit_gabbia_lavoro.py` senza privilegi di root: 315 passati e 2 saltati.
- **28 attacchi alla raccolta**: esiti come in #1116-G, più il caso `.GIT`, che prima veniva rifiutato e ora si vede.
- **Repo vero**: completo e superficiale, con dash, bash e bash in modo POSIX. Diff giusto e applicabile, raccolta in circa 0,25 s.
- **`/blocca` con la base non ancora letta**: si ferma subito, niente processi né copie rimasti.
- **Sonde dei giri precedenti**: 47 su 47, comprese le 24 sui segnali veri.
- **Mutanti**: 7 sulle righe nuove, tutti uccisi.

### Riserve nuove
- **R-1117G-1 (COSMETICA)**:
  - Se l'unico file nuovo sta in `venv/` o in una cache nascosta, il messaggio dice solo «Nessuna modifica salvata»: la frase sulle cache esce solo quando c'è altro da contare. È scritto in LEGGIMI, e quel file non entra nel diff.
  - Il codice della gabbia può ancora scrivere `[fine]` nel diario passando dagli errori. Conta solo se Gas muore proprio durante la raccolta: il lavoro interrotto sembrerebbe finito.

### Rischi esplicitamente esclusi (non verificati)
- macOS, Seatbelt, sudo e bash 3.2: non riproducibili qui, compreso il caso `.GIT` su un disco che non distingue le maiuscole. La gabbia nei test è finta; git, processi, file e segnali sono veri.
- Uccisione dei processi su macOS: se uno sopravvivesse, potrebbe riscrivere la cartella della raccolta.
- Telegram vero: nessun invio fatto.
- Stato della CI: non letto.
- Token di Claude codificato apposta nel diff: già requisito della fetta 5.

Review #1118-G:

## VERDETTO: APPROVATO CON RISERVE

**Review #1118-G**, fetta 4 dei comandi sul Mac: chiude la V-1 MEDIA e la V-2 COSMETICA del secondo giro di verifica esterna #562 (una cartella che non si apre faceva sparire modifiche).
- Diff in stage del ramo `claude/mac-gabbia-fetta4`, base bb6fe6db: 2 file, +29/−8.
- sha256 di `git diff --staged`: `9fb6ba3d6c28bc656c8d31f18d3bac764e25088da1158ad774581b10119a92d8`.
- Con `scripts/hash_diff_staged.sh`: `4a97368b1aa8ef245acb4ea631d8a90909a6152801e2b75cbb87344ea9e64e7e`.
- Gli hash sono uguali prima e dopo la review, e il codice nell'indice è uguale a quello nel worktree.

**Esito complessivo**: si può salvare. Il buco è chiuso: quello che la raccolta non riesce a leggere non sparisce più in silenzio. Resta una riserva MEDIA nel verso opposto. Sul Mac `git` potrebbe scrivere avvisi innocui a ogni comando, e allora ogni lavoro verrebbe rifiutato e le sue modifiche perse. Non è provato su macOS: va corretto, o escluso con una prova sul Mac, prima del merge.

### Stato dei punti del secondo giro
| Punto | Stato | Prova |
|---|---|---|
| V-1, MEDIA (cartella che non si apre) | chiusa | Cartelle 000, 444 e 111 non riapribili: raccolta rifiutata, col motivo. Togliendo i due controlli i test cadono, compreso quello con una cartella chiusa davvero |
| V-2, COSMETICA (caratteri di formato) | chiusa | I quattro gruppi segnalati danno l'avviso, nessun falso allarme sulle emoji provate |

La V-3 (tetto al 20%) riguarda i documenti ed è fuori da questo diff.

### Elementi esaminati
- `modules/gabbia/lavoro.py:124`: si ferma se `find` non riesce a leggere o a togliere qualcosa. Rischio: `rm` che fallisce sui file dell'operatore e fa perdere lavori buoni. Provato con un utente separato vero in tre lavori (semplice, con git e sotto-repo, con file e cartelle 000): passano tutti. Esito: ok.
- `modules/gabbia/lavoro.py:131`: si ferma se `git add` fallisce o scrive qualcosa. Rischio: falsi rifiuti. Esito: ok su Linux, riserve R-1118G-1 e R-1118G-2.
- `modules/gabbia/lavoro.py:751`: motivo detto all'operatore. Esito: riserva R-1118G-2.
- `modules/gabbia/lavoro.py:779`: caratteri aggiunti all'espressione. Al massimo 0,28 s con 5 MB. Esito: ok.
- `tests/test_unit_gabbia_lavoro.py:323`: tre modi in cui la raccolta non vede tutto. Ognuno cade se si toglie il suo controllo. Esito: ok.
- `tests/test_unit_gabbia_lavoro.py:334`: cartella chiusa davvero. Da root è saltato; l'ho fatto girare senza privilegi e passa. Esito: ok.

### Casi provati per i falsi rifiuti
- **Passano**: cartelle vuote, code speciali, collegamenti rotti o in cerchio, nomi strani (spazi, virgolette, a capo, byte non UTF-8, `-n`, `*`), nomi di 255 caratteri, sotto-repo con e senza `.gitmodules`, un file da 60 MB, `venv`, file di Windows, attributi per file binari, file 000 propri, repo vero di Gas.
- **Rifiutati a ragione**: percorso oltre il limite del sistema. Prima di questo diff quel file sarebbe sparito in silenzio.
- **Rifiutati senza che manchi niente**: `.gitattributes` scritto male o con una riga lunghissima, `.gitignore` o `.gitattributes` che sono collegamenti. Casi rari, vedi R-1118G-2.

### Prove fatte
- **Suite**: kernel 1445 PASS, 0 FAIL. Insieme largo 2105 passati e 3 saltati. `test_unit_gabbia.py` e `test_unit_gabbia_lavoro.py` senza privilegi di root: 321 passati e 3 saltati.
- **28 attacchi alla raccolta e 42 sonde dei giri precedenti**: come attesi.
- **Repo vero**: completo e con oggetti sciolti, con tre shell. Diff giusto e applicabile, raccolta in 0,23 s.
- **Mutanti**: 6, tutti uccisi.

### Riserve nuove
- **R-1118G-1 (MEDIA, non provata su macOS)**: un `git` rumoroso fa perdere ogni lavoro. Due fonti possibili sul Mac:
  - Il `git` di Apple passa da `xcrun`. Dentro `sandbox-exec`, per quanto ricordo da casi noti, scrive a ogni comando righe come «git: warning: confstr() failed…» e «git: error: couldn't create cache file…», e poi lavora normalmente. Ho simulato quelle righe: anche il lavoro più semplice viene rifiutato. Se sul Mac c'è il `git` di Homebrew, che il codice cerca per primo, questo caso non si presenta. Nel repo non ho trovato quale dei due ci sia.
  - Il `git` di Homebrew legge un file di attributi di sistema nella cartella che `scripts/gabbia/gabbia.sb:39` vieta. Se quel file esiste ma non si può leggere, git lo scrive sugli errori. Riprodotto su Linux con un file di sistema illeggibile.
  - Correzioni provate: ignorare le righe che cominciano con «git: warning:» o «git: error:» (le lamentele vere continuano a fermare la raccolta), e aggiungere `GIT_ATTR_NOSYSTEM=1` all'ambiente.
- **R-1118G-2 (BASSA)**: il motivo vero si perde.
  - La lamentela di `git` viene buttata insieme alla copia. L'operatore legge sempre «non si riesce a leggere tutti i file della copia, o il disco è pieno», anche quando il problema è un `.gitattributes` scritto male. Se sul Mac succedesse il caso di R-1118G-1 non si capirebbe perché.
  - Correzione (non provata): riportare la prima riga nel log, o nel messaggio, resa visibile e tagliata.

### Rischi esplicitamente esclusi (non verificati)
- macOS: Seatbelt, sudo, bash 3.2, `chflags uchg`, regole di accesso (ACL), quale `git` c'è e cosa scrive. La gabbia nei test è finta; git, processi, file e permessi sono veri.
- Telegram vero: nessun invio fatto.
- Stato della CI: non letto.
- Token di Claude codificato apposta nel diff: già requisito della fetta 5.
- Restano come dichiarato in #1117-G: un file nuovo nascosto solo in `venv` o in una cache non compare nel messaggio, lo dice LEGGIMI.

Review #1119-G:

## VERDETTO: APPROVATO CON RISERVE

**Review #1119-G**, fetta 4 dei comandi sul Mac: chiude la V-1 MEDIA e la V-2 COSMETICA del secondo giro di verifica esterna #562, e le riserve di #1118-G.
- Diff in stage del ramo `claude/mac-gabbia-fetta4`, base bb6fe6db: 3 file, +64/−12.
- sha256 di `git diff --staged`: `aa300cec86535a4d66c1be9a1d025c855107bd761f7bb2c15636867c5eff9e5f`.
- Con `scripts/hash_diff_staged.sh`: `7d20080337aa9e020a6c93af903978337a32de880f5bae7b4fbfbd6b432196b5`.
- Gli hash sono uguali prima e dopo la review, e il codice nell'indice è uguale a quello nel worktree.

**Esito complessivo della fetta**: si può salvare. Resta una sola riserva COSMETICA.
- Quello che la raccolta non riesce a leggere non sparisce più in silenzio: il lavoro viene rifiutato e il messaggio dice perché.
- Un `git` che scrive avvisi per conto suo, come quello di Apple nella gabbia, non fa più rifiutare i lavori buoni.
- Non ho trovato crash, token nei log o slicing della cronologia.

**Ambito**: ho confrontato file per file con l'indice di #1118-G. Sono cambiati `modules/gabbia/lavoro.py`, i suoi test e la memoria del revisore. Suite, attacchi e sonde li ho rilanciati su tutto.

### Stato dei punti
| Punto | Stato | Prova |
|---|---|---|
| V-1 secondo giro, MEDIA (cartella che non si apre) | chiusa | Cartelle 000, 444 e 111 non riapribili, sia nuove sia già tracciate: rifiutate, col motivo. Sul Mac non è provato |
| V-2 secondo giro, COSMETICA (caratteri di formato) | chiusa | Codice non cambiato da #1118-G, i test passano |
| R-1118G-1, MEDIA (`git` rumoroso) | chiusa | Un `git` finto che scrive le righe di Apple e poi lancia quello vero: il lavoro passa. Le lamentele vere fermano ancora la raccolta. Il file di attributi di sistema non si legge più |
| R-1118G-2, BASSA (motivo perso) | chiusa | Il messaggio riporta la lamentela di `find` o di `git`, tagliata, solo con caratteri visibili e col token coperto |

La V-1 del primo giro (base del confronto falsificabile) resta chiusa: gli attacchi danno gli stessi esiti.

### Elementi esaminati
- `modules/gabbia/lavoro.py:135`: quali righe di `git` fermano la raccolta. Rischio: una lamentela vera che non sta nell'elenco. Al posto di una cartella tracciata ho messo un collegamento in cerchio e uno a un nome troppo lungo: `git` scrive altre frasi e la raccolta non si ferma, ma la modifica compare nel diff. Niente di nascosto. Esito: ok.
- `modules/gabbia/lavoro.py:128`: anche gli errori di `find` finiscono nel motivo. Esito: ok.
- `modules/gabbia/lavoro.py:127`: la cartella della raccolta si crea prima di `find`. Rischio: che `find` ci passi dentro. Sta fuori da `gas`, e se `gas` viene sostituito da un collegamento il lavoro è rifiutato. Esito: ok.
- `modules/gabbia/lavoro.py:90`: attributi di sistema ignorati, per claude e per la raccolta. Esito: ok, senza test (R-1119G-1).
- `modules/gabbia/lavoro.py:125`: messaggi in inglese, necessari per riconoscere le righe. Nomi con accenti e byte strani restano giusti. Esito: ok, senza test (R-1119G-1).
- `modules/gabbia/lavoro.py:757`: pulizia del testo che viene dalla gabbia. Rischio: comandi per il terminale o token nel messaggio. Togliendo l'una o l'altra difesa i test cadono. Esito: ok.
- `tests/test_unit_gabbia_lavoro.py:324`, `tests/test_unit_gabbia_lavoro.py:334` e `tests/test_unit_gabbia_lavoro.py:345`: quello che ferma la raccolta, il motivo detto, il `git` rumoroso. Esito: ok.

### Prove fatte
- **Suite**: kernel 1445 PASS, 0 FAIL. Insieme largo 2108 passati e 3 saltati. `test_unit_gabbia.py` e `test_unit_gabbia_lavoro.py` senza privilegi di root: 324 passati e 3 saltati.
- **19 casi normali e strani**: 14 passano. Uno è rifiutato a ragione (percorso oltre il limite del sistema), quattro senza che manchi niente, ora col motivo vero.
- **Utente separato vero**: 3 lavori su 3 passano.
- **28 attacchi alla raccolta e 42 sonde dei giri precedenti**: come attesi.
- **Repo vero**: diff giusto e applicabile con tre shell, raccolta in circa 0,3 s.
- **Mutanti**: 12, di cui 8 uccisi e 4 vivi (uno equivalente).

### Riserve nuove
- **R-1119G-1 (COSMETICA)**:
  - Tre difese senza test: il taglio della lamentela a 200 caratteri, gli attributi di sistema ignorati, la lingua fissata. Il codice è giusto.
  - Un `.gitattributes` scritto male, o un `.gitignore` che è un collegamento, fanno ancora perdere tutte le modifiche. Sono casi rari, e ora il messaggio dice qual è il problema.

### Rischi esplicitamente esclusi (non verificati)
- macOS: Seatbelt, sudo, bash 3.2, `chflags uchg`, regole di accesso (ACL). Le righe del `git` di Apple le ho riprodotte a memoria: se sul Mac fossero scritte in modo diverso, il lavoro potrebbe essere rifiutato, col motivo nel messaggio.
- La gabbia nei test è finta; git, processi, file e permessi sono veri.
- Telegram vero: nessun invio fatto.
- Stato della CI: non letto.
- Token di Claude codificato apposta nel diff: già requisito della fetta 5.
- Come dichiarato in #1117-G, un file nuovo nascosto solo in `venv` o in una cache non compare nel messaggio: lo dice LEGGIMI.

Review #1123-G:

## VERDETTO: APPROVATO CON RISERVE

Review #1123-G — 2026-12-26 — merge non ancora committato di `claude/mac-gabbia-fetta3` (1f44cfef, PR #561) in `claude/mac-gabbia-fetta4` (129ada9e, PR #562). 17 file, +1587/−66. Sha256 del diff staged: `1ccd7a91f9a0a979d44fe3538282a597e06945d61b1f5cb83e40e5f824ed049e` (`scripts/hash_diff_staged.sh`, uguale prima e dopo). Il codice nell'indice è uguale al worktree.

Nessun finding ALTA o MEDIA. Una riserva BASSA e una COSMETICA, tutte e due solo nei report.

**1. Fedeltà**
- Fuori da report e memoria, l'indice è identico all'unione automatica dei due rami (`git merge-tree`).
- I file diversi da tutti e due i genitori sono cinque: `gas.py`, il LEGGIMI della gabbia, la memoria del revisore, stato e roadmap.
- `gas.py` e il LEGGIMI contengono interi i due diff, confrontati riga per riga con la base comune eb7fce35.
- Nella memoria del revisore non si perde nessuna riga dei due rami e non restano segni di conflitto.
- `handoff`, `ultimo_report` e `diff_sessione` sono ancora quelli di prima del merge, come dichiarato.

**2. Elementi esaminati**
- `modules/gabbia/lavoro.py:257` — `ferma` prende il lucchetto e uccide un lavoro rimasto senza chi lo segue — rischio: col proxy su due indirizzi la porta resta presa, oppure `ferma` colpisce un lavoro nuovo.
  - Ho ucciso il processo di Gas con due tunnel aperti: i due indirizzi si liberano subito, `ferma` uccide l'orfano, il lavoro dopo parte in 0,2 s e dice che quello prima era interrotto.
  - Sei gare fra `ferma` e un lavoro nuovo: nessun processo rimasto. Esito: ok.
- `modules/web/proxy.py:230` — secondo ascolto della porta fissa — rischio: secondo indirizzo occupato con il turno preso a metà. Il lavoro dice «occupata», il primo indirizzo si libera, non resta nessuna copia, e il lavoro dopo parte. Esito: ok.
- `gas.py:8993` — SIGINT, SIGTERM e SIGHUP valgono come `ferma` — rischio: segnale a rete aperta sui due indirizzi. Provati tutti e tre con `lavora_cmd` vero: modifiche tenute, gestori rimessi com'erano, porte libere, nessun processo vivo. Contro-prova: con il `gas.py` della #561 il test dei segnali uccide pytest. Esito: ok.
- `modules/gabbia/lavoro.py:132` — la base del confronto arriva da Gas — rischio: con il repo vero il pacchetto è grande, o git scrive avvisi che fanno rifiutare il lavoro.
  - Provato sul repo di Gas a 1f44cfef (base di 4,5 MB, 3,4 s), con gli oggetti di `.git` svuotati e `.git` rifatto da chi lavora: 8 file cambiati su 8 nell'elenco, avvisi per caratteri invisibili e binari, e il diff si applica.
  - Un lavoro senza modifiche dà un elenco vuoto. Esito: ok.
- `modules/telegram/bot.py:1498` — `/ferma` ferma il compito in sottofondo e il lavoro nella gabbia — rischio: incrocio con il «Vado?» della voce. Provato col kernel vero:
  - `/ferma` con un «Vado?» in sospeso e un orfano nella gabbia non tocca la storia;
  - il «sì» dopo avvia un solo compito, e un secondo «sì» viene negato;
  - `/coda` mostra il compito;
  - `/ferma` ferma tutti e due e le modifiche restano;
  - `/ferma` da un messaggio modificato viene negato. Esito: ok.
- `modules/telegram/bot.py:2145` — invio del diff come allegato — rischio: conflitto con quello che arriva da main. Il merge non tocca questo file; i test sull'invio passano dentro l'insieme della gabbia. Esito: ok.
- `gas.py:1622` — riconoscimento del «Vado?» arrivato da main — rischio: perso o alterato nell'unione. È intero, e il giro a voce funziona insieme ai comandi della gabbia. Esito: ok.
- `reports/stato_progetto.md:352` — passo «Lavori nella gabbia» in «Da fare sul Mac» — rischio: istruzione che porta a usare i lavori troppo presto. Esito: riserva R-1123G-1.

Nessuno slicing della cronologia e nessun output di tool simulato. Tetti e guardrail non toccati da questo merge.

**Prove lanciate** (da un'estrazione dell'indice, col secondo ascolto acceso su un altro indirizzo locale, perché qui manca IPv6):
- gabbia e gabbia_lavoro: 324 passed, 3 skipped, sia da root sia senza privilegi di root;
- Telegram e cancello, solo i test sui comandi e sulla cartella negata: 24 passed;
- i banchi descritti sopra: tutti passati.

**3. Riserve**
- **R-1123G-1 (BASSA)** — `reports/stato_progetto.md:352` dice di fare i lavori «dopo il merge della #561».
  - `reports/stato_progetto.md:157` dice invece che la #561 e la #562 vanno mergiate una dopo l'altra, prima di usare i lavori. Chi segue solo «Da fare sul Mac» userebbe la raccolta con le due MEDIE ancora aperte.
  - Manca anche il riavvio del bot dopo la #562. Provato: col bot della #561 in memoria e il modulo nuovo caricato dopo il pull, `/ferma` senza nessun lavoro risponde «Fermo anche il lavoro nella gabbia». Dal codice, la stessa frase esce anche se l'arresto non riesce, perché `ferma` ora restituisce una coppia, sempre vera per il vecchio controllo.
  - Le tre prove di `reports/stato_progetto.md:173` non sono in «Da fare sul Mac», dove M1 le cercherebbe.
  - Rimedio: scrivere «dopo il merge della #562», con il riavvio del bot e il rimando alle prove.
- **R-1123G-2 (COSMETICA)** — due righe non vere oggi.
  - `reports/stato_progetto.md:158` dà R-1122G-2 «nella #562», ma il codice qui non c'è (`modules/web/proxy.py:7` e `modules/gabbia/rete.py:5` sono invariati) e la voce della #562 non la elenca fra ciò che resta.
  - `reports/roadmap.md:19` dice ancora «fetta 1 in corso, PR #542», mergiata il 26-12. La riga arriva da main.

**Rischio esplicitamente escluso (non verificato)**
- macOS, Seatbelt e l'utente separato vero: non riproducibili qui.
- Telegram vero.
- Il secondo ascolto su un indirizzo IPv6 vero: lo prova la CI. Sulla #561 (1f44cfef) `unit-suite` era ancora in corso all'ultima lettura.
- La CI su questo albero unito: il commit non esiste ancora.
- La suite larga e quella del kernel: le sta facendo girare chi coordina, non le ho rilanciate né lette.

Review #1124-G:

## VERDETTO: APPROVATO CON RISERVE

Review #1124-G — 2026-12-26 — ultime note della PR #562, sopra il merge af18b5fd, ramo `claude/mac-gabbia-fetta4`. 8 file, +103/−13. Sha256 del diff staged: `684d5a935d4fa3d0a50e2ed96617a5f4de1ac5be3f825832d8235a79b8602d01` (`scripts/hash_diff_staged.sh`, uguale prima e dopo). Il codice nell'indice è uguale al worktree.

Nessun finding ALTA o MEDIA. Due riserve BASSE, tutte e due nei test. Il codice che gira sul Mac non ha riserve.

**1. Elementi esaminati**
- `modules/sottofondo/__init__.py:1856` — `_nella_gabbia` chiede se c'è un lavoro nella gabbia — rischio: costo, eccezioni, import pesante nel server voce.
  - Una chiamata costa circa 40 microsecondi. Il primo import nel server voce circa 46 ms, una volta sola.
  - Se non c'è mai stato un lavoro non crea la cartella. Un errore non ferma la risposta: c'è un test. Esito: ok.
- `modules/gabbia/lavoro.py:224` — `in_corso` prende per un istante il lucchetto — rischio: far perdere la partenza a un lavoro, o dare un «sì» falso.
  - Con due processi che chiedono a raffica, 300 partenze su 300 riuscite, attesa peggiore 0,05 s.
  - Due domande nello stesso istante possono vedersi a vicenda: circa l'1-3% di «sì» falsi, solo a raffica continua. Con una domanda dell'operatore ogni tanto è trascurabile. Esito: ok.
- `modules/sottofondo/__init__.py:1795` — la frase esce anche nelle chat di gruppo — rischio: far vedere agli altri membri cosa si sta facendo. Non c'è il testo del compito, dice solo che un lavoro è in corso. `/coda` e `/ferma` rispondono solo all'operatore. Un mutante che la dice solo in privato viene ucciso. Esito: ok.
- `modules/sottofondo/__init__.py:1874` — la stessa notizia a voce, prima dello stato dei compiti — rischio: rompere la risposta fissa o il «Vado?». I test della voce su avanzamento, via e compiti passano, e così il blocco della V1 nella suite del kernel. Esito: ok.
- `modules/web/proxy.py:251` — ordine di chiusura dei due ascolti, ora con commento e test — rischio: test che non prova niente. Controlla l'ordine vero delle chiusure e i fili di tutti e due. Il codice non cambia. Esito: ok.
- `tests/conftest.py:61` — ogni test guarda una cartella della gabbia finta — rischio: nascondere un errore che prima si vedeva, o non proteggere il lavoro vero.
  - Con un lavoro tenuto in corso nella cartella vera, 985 test passano e la cartella resta intatta. Senza la fixture un test diventa rosso.
  - Non nasconde l'uso della cartella sbagliata: `/blocca`, `/ferma` e `in_corso` spostati sulla cartella del kernel, e `RADICE` cambiata, fanno tutti fallire un test.
  - La suite del kernel però resta fuori. Esito: riserva R-1124G-1.
- `tests/test_unit_gabbia.py:439` — porta dei test scelta fuori da quelle in uscita — rischio: ciclo senza fine. L'intervallo è giusto: qui il sistema usa da 32768 a 60999. Esito: riserva R-1124G-2.

Nessuno slicing della cronologia, nessun output di tool simulato, guardrail non toccati.

**2. Prove lanciate** (da un'estrazione dell'indice)
- gabbia, gabbia_lavoro, sottofondo e i due file di Telegram, con un lavoro «vero» in corso: 985 passed, 3 skipped.
- web_proxy: 113 passed, 1 skipped. Voce, solo avanzamento, via e compiti: 33 passed.
- Blocco della V1 nella suite del kernel: 8 PASS senza lavoro in corso; 7 PASS e 1 FAIL con un lavoro in corso.
- 6 mutanti miei, tutti uccisi.
- CI della #561 (run 51984548514 su 1f44cfef) letta: success, e il test sull'indirizzo IPv6 vero è passato.

**3. Riserve**
- **R-1124G-1 (BASSA)** — `tests/test_unit_kernel.py:13518` non è protetto dalla fixture nuova, perché quella suite è uno script e non legge `tests/conftest.py`.
  - Lanciata in `~/Gas` sul Mac con un lavoro vero in corso, T105V1c diventa rosso (provato). La suite legge soltanto: non ferma il lavoro.
  - Il difetto nasce con questo diff, perché prima `avanzamento` ed `elenco_coda` non guardavano la gabbia. Il testo della fixture dice «le suite lanciate in ~/Gas», quindi promette di più.
  - Rimedio: spostare anche `lavoro.RADICE` su una cartella finta accanto a `tests/test_unit_kernel.py:66`.
- **R-1124G-2 (BASSA)** — `_porta_libera` riprova su qualunque errore, senza limite, in `tests/test_unit_gabbia.py:447` e `tests/test_unit_gabbia_lavoro.py:51`.
  - Dove l'ascolto è vietato non finisce mai. Il profilo della gabbia vieta tutta la rete tranne l'uscita verso il proxy (`scripts/gabbia/gabbia.sb:79`), quindi il caso è Gas che prova lì dentro le proprie modifiche.
  - Provato con l'ascolto negato: prima il test dava errore in circa 1 s, ora gira a vuoto finché qualcuno lo ferma.
  - Rimedio: riprovare solo se la porta è occupata, oppure fermarsi dopo un numero massimo di tentativi.

**Rischio esplicitamente escluso (non verificato)**
- macOS e Seatbelt: il blocco di R-1124G-2 è provato con un ascolto negato in modo finto, non nella gabbia vera.
- La suite del kernel intera su questo diff: ho lanciato solo il blocco della V1.
- La CI su questo diff, Telegram vero e la voce vera sul Mac.

Review #1125-G:

## VERDETTO: APPROVATO

Review #1125-G — 2026-12-26 — ultime note della PR #562 con le correzioni di R-1124G-1 e R-1124G-2, sopra il merge af18b5fd, ramo `claude/mac-gabbia-fetta4`. 9 file, +113/−13. Sha256 del diff staged: `18991e76dfecc2e8b064584ab31020aaa7abcb2e74deac458768896c1bdb52a7` (`scripts/hash_diff_staged.sh`, uguale prima e dopo). Il codice nell'indice è uguale al worktree.

Nessun finding aperto. Le due riserve BASSE della #1124-G sono chiuse. Il verdetto copre tutto il diff staged: i tre file di `modules/`, `tests/conftest.py` e i test di sottofondo e proxy sono identici a quelli esaminati nella #1124-G (confronto delle impronte di git).

**1. Correzioni riprovate**
- `tests/test_unit_kernel.py:70` — la suite del kernel guarda una cartella della gabbia finta — rischio: T105V1c rosso sul Mac con un lavoro vero in corso (R-1124G-1). Con il lucchetto vero tenuto da un altro processo, il blocco della V1 dà 8 PASS e 0 FAIL; prima ne falliva uno. Esito: ok, chiusa.
- `tests/test_unit_gabbia.py:440` — porta dei test, al più 50 tentativi — rischio: ciclo senza fine dove l'ascolto è vietato (R-1124G-2). Provati i due casi con errori finti:
  - ascolto vietato: l'errore esce al primo tentativo;
  - porte tutte occupate: errore chiaro dopo 50 tentativi. Esito: ok, chiusa.
- `tests/test_unit_gabbia_lavoro.py:45` — stessa funzione nel secondo file — rischio: copia diversa dall'altra. Il codice è lo stesso, e i due casi danno lo stesso risultato. Esito: ok.

**2. Resto del diff, invariato dalla #1124-G**
- `modules/sottofondo/__init__.py:1856` — `/coda` e «a che punto sei?» dicono se c'è un lavoro nella gabbia — rischio: costo, eccezioni, partenza di un lavoro persa. Circa 40 microsecondi a chiamata, 300 partenze su 300 riuscite con domande a raffica, e un errore non ferma la risposta. Esito: ok.
- `modules/sottofondo/__init__.py:1795` — la frase esce anche nei gruppi — rischio: far vedere il compito agli altri membri. Non c'è il testo del compito, e `/coda` risponde solo all'operatore. Esito: ok.
- `modules/web/proxy.py:251` — ordine di chiusura dei due ascolti, col test in `tests/test_unit_web_proxy.py:854` — rischio: test che non prova niente. Controlla l'ordine vero e i fili di tutti e due. Esito: ok.
- `tests/conftest.py:61` — ogni test di pytest guarda una cartella finta — rischio: nascondere l'uso della cartella sbagliata. I mutanti che la cambiano fanno fallire un test. Esito: ok.

Nessuno slicing della cronologia, nessun output di tool simulato, guardrail non toccati.

**3. Prove lanciate** (da un'estrazione dell'indice, con un lavoro tenuto in corso nella cartella vera)
- gabbia, gabbia_lavoro e web_proxy: 437 passed, 4 skipped. La cartella del lavoro resta intatta.
- Blocco della V1 nella suite del kernel: 8 PASS, 0 FAIL.

**Rischio esplicitamente escluso (non verificato)**
- macOS e Seatbelt: l'ascolto vietato è provato con un errore finto, non nella gabbia vera.
- La suite del kernel intera (1453 PASS, 0 FAIL dichiarati da chi coordina) e l'insieme di Telegram, voce e cancello (1531 passed dichiarati): non le ho rilanciate.
- La CI su questo diff, Telegram vero e la voce vera sul Mac.

Review #1126-G:

## VERDETTO: APPROVATO CON RISERVE

Review #1126-G — 2026-12-26 — note delle verifiche esterne sulla PR #562 (issuecomment-8100194906) e sulla PR #561 (issuecomment-8100282328), sopra c93a274a, ramo `claude/mac-gabbia-fetta4`. 7 file, +197/−89. Sha256 del diff staged: `16c68d89530cfce43c07eb191961f8dd29525a7370e18b11da57123f0cd427d7` (`scripts/hash_diff_staged.sh`, uguale prima e dopo). Il codice nell'indice è uguale al worktree.

Nessun finding ALTA o MEDIA. Una riserva BASSA in un report e una COSMETICA nel codice. Non ho trovato modi per far sparire una modifica in silenzio. Il cambio rispetto a #1118-G e #1119-G (raccogliere e dirlo, invece di fermarsi) è giusto.

**1. Elementi esaminati**
- `modules/gabbia/lavoro.py:137` — `git add` raccoglie quello che si legge e Gas dice se qualcosa manca — rischio: modifica sparita senza dirlo.
  - Batteria di 50 stati ostili sullo script vero, senza privilegi e senza il `chmod` che riaprirebbe tutto, come con una cartella bloccata sul Mac. Ci sono cartelle e file chiusi, sotto-repo rimasti, nomi che git rifiuta, collegamenti in cerchio, percorsi lunghissimi, `.gitignore` e `.gitattributes` strani.
  - Ogni modifica finisce nel diff, nel conto dei file esclusi o nella lamentela. Con `dash` e con `bash` in modalità posix le uscite sono uguali. Una fifo nuova non viene detta, ma non ha contenuto.
  - Limite: con un errore «fatal» git si ferma lì e può non raccogliere nient'altro. Gas lo dice, quindi non è una perdita silenziosa. Esito: ok.
- `modules/gabbia/lavoro.py:131` — `.git` non toglibili e file `$D/cerca` — rischio: errore di `find` perso, o disco pieno.
  - Provate 114 misure di disco quasi pieno: mai un file mancante senza lamentela o errore.
  - Un `.git` rimasto in cima non nasconde file del progetto. Un sotto-repo rimasto viene segnalato. Esito: ok.
- `modules/gabbia/lavoro.py:140` — la lamentela sta in una riga sola — rischio: spezzare il formato o far passare un pezzo di diff per testo di Gas. Provato con a capo, simboli di `printf`, comandi e intestazioni di diff finte nei nomi: resta una riga, niente viene eseguito, il diff è intero. Esito: ok, con R-1126G-1.
- `modules/gabbia/lavoro.py:881` — la lamentela in fondo, con la sua etichetta — rischio: imitare una frase di Gas. Non è più nella prima riga ed è al più di 200 caratteri. Esito: ok.
- `modules/telegram/bot.py:1525` — l'esito va all'ID di chi ha scritto, non alla chat — rischio: codice nel gruppo.
  - Provato con le funzioni vere e un trasporto finto che registra i destinatari, da chat privata e da gruppo, con la chat privata aperta e chiusa. Codice, risposta e nomi di file vanno solo a chi ha chiesto.
  - Mittente non ammesso, anonimo o assente: rifiutato. Esito: ok.
- `modules/telegram/bot.py:2160` — il file parte solo verso un ID ammesso — rischio: destinatario fuori elenco. Rifiutato. Esito: ok.
- `modules/telegram/bot.py:532` — nuovo parametro `solo` di `invia_notifica` — rischio: vecchi chiamanti cambiati. È facoltativo. I chiamanti in `gas.py`, notte, CRM, sviluppo e avvisi passano solo il testo e restano come prima. Esito: ok.
- `gas.py:9023` — ripiego se la chat privata non si apre — rischio: dire agli altri più del dovuto. Arriva solo «è finito» e dove sono le modifiche. Esito: ok.
- `modules/sottofondo/__init__.py:1894` — «Nessun altro compito in corso.» a voce, solo col lavoro nella gabbia. Senza lavoro la frase è quella di prima. Esito: ok.
- `scripts/gabbia/LEGGIMI.md:31` — riavvio di server voce e bot — rischio: nomi dei servizi sbagliati. Sono quelli degli installatori. Esito: ok.

Nessuno slicing della cronologia, nessun output di tool simulato, guardrail non toccati.

**2. Prove lanciate** (da un'estrazione dell'indice)
- gabbia_lavoro, sottofondo e i due file di Telegram: 852 passed, 1 skipped. gabbia_lavoro senza privilegi: 191 passed, 1 skipped.
- 13 mutanti miei su raccolta, invii e frase a voce: tutti uccisi.

**3. Riserve**
- **R-1126G-1 (COSMETICA)** — la lamentela si taglia a 2000 byte (`modules/gabbia/lavoro.py:140`) prima di coprire il token (`modules/gabbia/lavoro.py:779`).
  - Un file chiuso, col percorso costruito apposta, mette il token a cavallo del taglio. I byte strani si comprimono e un pezzo arriva nel messaggio: 22 caratteri su 23 passano da `_innocuo`, 20 dallo script intero.
  - Serve codice ostile nella gabbia, e il messaggio va solo a chi ha chiesto. Un token codificato passa comunque, limite già dichiarato.
  - Rimedio: dopo la copertura, togliere dalla coda del testo tagliato tanti byte quanti ne ha il token.
- **R-1126G-2 (BASSA)** — `reports/stato_progetto.md:352`, punto 4, chiede a M1 di controllare che con una cartella chiusa «la raccolta si deve fermare e dire perché». Con questo diff non si ferma più: la prova giusta è il messaggio «da controllare», con le altre modifiche salvate. Va corretta nel commit di fine task, altrimenti la prova sul Mac sembrerebbe fallita.

**Rischio esplicitamente escluso (non verificato)**
- macOS, Seatbelt, `chflags`, regole di accesso e git di Apple: non riproducibili qui.
- La bash 3.2 del Mac: volevo provarci lo script, ma la rete di questa sessione non permette di scaricarla.
- Telegram vero, la CI su questo diff e la suite del kernel intera (1453 PASS dichiarati da chi coordina).

Review #1129-G:

## VERDETTO: APPROVATO CON RISERVE

Review #1129-G — 2026-12-27 — PR #562, ramo `claude/mac-gabbia-fetta4`, due diff in fila sopra 26f0c55a, un verdetto solo.
- **Diff A** (in stage): merge di `claude/mac-gabbia-fetta3` 44b21dc1 (PR #561, già con main 8d0f7764, che contiene #556 e #558). 13 file, +353/−33. Sha256 del diff staged: `ded000b4a5154e360dd51c09a13b1fb63068ede366d16bd4ba05b9a71489732b` (`scripts/hash_diff_staged.sh`, uguale prima e dopo).
- **Diff B** (da applicare dopo A): `cosmetiche562.patch`, sha256 `8fe5704f7b30f00367cee6da21fa040ed5724d7a56f17eee15a9f953917fd4af`, 4 file. Si applica pulito sopra A, e il risultato è uguale alla copia preparata da chi coordina.

Nessun finding ALTA o MEDIA. Una riserva BASSA e una COSMETICA, tutte e due solo in `reports/stato_progetto.md`. Il codice non ha riserve.

**1. Fedeltà del merge (A)**
- Fuori da report e memoria, l'indice è identico all'unione automatica dei due rami.
- CLAUDE.md, bacheca, `lavoro_parallelo.md`, decisioni del CRM, server voce, il suo LEGGIMI e i suoi test sono uguali a main.
- Memoria del revisore: nessuna riga persa, nessun doppione nuovo.
- Stato: nessuna riga persa, doppia o inventata. Le righe della #561 che non ci sono più riguardano difetti corretti qui, o sono riassunte in un'altra riga.

**2. Elementi esaminati** (righe dopo A e B)
- `modules/gabbia/lavoro.py:783` — la lamentela di git arrivata al tetto perde una coda lunga quanto il token — rischio: un pezzo di token nel messaggio (R-1126G-1).
  - 2412 combinazioni di token, punto di taglio e testo attorno: nessun pezzo di token rimasto.
  - Un file vero col percorso a cavallo dei 2000 byte, in 14 posizioni, col lavoro intero: niente token nel messaggio.
  - Le lamentele corte restano intere. Esito: ok, R-1126G-1 chiusa.
- `modules/gabbia/lavoro.py:141` — il tetto dello script e quello del codice Python sono la stessa costante — rischio: due numeri diversi nel tempo. Un mutante che abbassa solo quello dello script viene ucciso. Esito: ok.
- `tests/test_unit_gabbia_lavoro.py:397` — test nuovo su tre punti di taglio — rischio: test che passa anche senza la correzione. Senza, tutti e tre rossi. Uccisi anche i mutanti «maggiore stretto», «taglio sempre» e «taglio più corto». Esito: ok.
- `modules/gabbia/__init__.py:366` — la docstring della sonda dice che i file scritti fuori da una gabbia bucata restano — rischio: testo falso. Corrisponde al codice. Quei file li crea `touch`, quindi sono vuoti e il codice sta nel nome, come dice ora `scripts/gabbia/LEGGIMI.md:162`. Esito: ok, R-1128G-1 chiusa.
- `modules/voice/server.py:135` — trascrizioni locali arrivate da main — rischio: conflitto con «a che punto sei?» e col lavoro nella gabbia. Il file è quello di main; i test della voce su trascrizioni, avanzamento e via passano. Esito: ok.
- `modules/gabbia/lavoro.py:882` — elenco dei file cambiati, al più 15 — rischio: è il rilievo S-1 del secondo passaggio di sicurezza sulla #562. Riprodotto: con 23 file un collegamento a `.env` finisce in «e altri 8». Nel file allegato si vede. Non nasce da questi diff. Esito: riserva R-1129G-1, perché nello stato non c'è.

Nessuno slicing della cronologia, nessun output di tool simulato, guardrail non toccati.

**3. Prove lanciate** (in una copia con A e B)
- gabbia, gabbia_lavoro e sottofondo senza privilegi: 711 passed, 3 skipped.
- Voce, solo trascrizioni, avanzamento e via: 37 passed.
- 5 mutanti sulla correzione: tutti uccisi.

**4. Riserve**
- **R-1129G-1 (BASSA)** — lo stato non cita i secondi passaggi di sicurezza usciti oggi, fra le 11:53 e le 11:57 UTC, sulle tre PR della catena. Tutti e tre sono APPROVATO CON RISERVE, senza ALTA o MEDIA.
  - **#562** (issuecomment-8119660142), quattro BASSE:
    - S-1: file delicati e collegamenti nascosti in «e altri N», da chiudere prima di qualsiasi «applica»;
    - S-2: il testo della gabbia può imitare le righe di Gas, con comandi toccabili su Telegram;
    - S-3: il file parte anche se il messaggio con gli avvisi non è arrivato;
    - S-4: token codificato o spezzato, e nomi dei siti rifiutati non coperti.
  - **#561** (issuecomment-8119668972), quattro BASSE. La S-1 diventa MEDIA se il token della gabbia non si può revocare. Della S-2 (file nascosti da un `.gitignore`) la #562 dice già il numero, non i nomi.
  - **#560** (issuecomment-8119724444), tre BASSE e tre COSMETICHE. La S-1 (secondo indirizzo della porta) è già corretta nella #561.
  - Vanno scritte in «Restano», e la S-1 della #562 fra i requisiti della fetta 5.
- **R-1129G-2 (COSMETICA)** — due righe da sistemare.
  - `reports/stato_progetto.md:175` elenca ancora R-1126G-1 fra ciò che resta: col diff B è chiusa.
  - `reports/stato_progetto.md:361` mette al punto 5 il controllo della shell del Mac, che va fatto prima dei lavori dei punti 3 e 4.

**Rischio esplicitamente escluso (non verificato)**
- macOS, Seatbelt, bash 3.2 e git di Apple: non riproducibili qui.
- La CI sull'albero unito: il commit non esiste ancora. Quella della #561 (44b21dc1) aveva `unit-suite` in corso all'ultima lettura.
- La suite del kernel e l'insieme largo su A e B: le sta facendo girare chi coordina, non le ho viste.
- Dei secondi passaggi ho riprodotto solo la S-1 della #562; gli altri rilievi li riporto come scritti.

Review #1133-G:

## VERDETTO: APPROVATO CON RISERVE

Review #1133-G — 2026-12-28 — merge non committato di origin/main db9f6b12 (PR #559, solo documenti di controllo) nella PR #562, ramo `claude/mac-gabbia-fetta4`, HEAD 6c6f63c2. 3 file, +10/−6. Sha256 del diff staged: `edffd70419a7d630367278b0d698c9f6379a6d8fe41637aff53a4c0ad7246fb9` (`scripts/hash_diff_staged.sh`, uguale prima e dopo).

Nessun finding ALTA, MEDIA o BASSA. Una riserva COSMETICA in un documento. Il merge si può fare.

**1. Fedeltà**
- CLAUDE.md e `.claude/commands/fine-task.md` sono identici a origin/main, che adesso è proprio db9f6b12.
- L'indice è uguale all'unione automatica, tranne `reports/handoff.md`, tenuto dal ramo come dichiarato.
- Memoria del revisore: nessuna riga persa, nessun doppione, nessun segno di conflitto. Sono entrate le due righe della #559 (la #1101 senza lettera, diversa dalla #1101-G).
- Nessun file di codice cambia.

**2. Elementi esaminati**
- `CLAUDE.md:26` — il secondo passaggio di sicurezza lo lancia M1 con un agente nuovo — rischio: contraddire quello che dice la PR.
  - Non la contraddice. Sulla #562 l'ha lanciato M1 su 26f0c55a (issuecomment-8119660142), con lo SHA scritto nel commento e solo rilievi BASSI, già elencati nello stato.
  - L'autrice è una sotto-chat di M1, non M1, quindi il ripiego per M1 autrice non serve. Esito: ok.
- `.claude/commands/fine-task.md:306` — la chat autrice manda a M1 link e head, e non chiede all'operatore — rischio: elenco delle fette di sicurezza diverso da quello di CLAUDE.md. Le voci sono le stesse, e questa PR ci rientra (sandbox, gate, token). Esito: ok.
- `modules/gabbia/lavoro.py:780` — `_innocuo`, cambiato dopo il secondo passaggio — rischio: codice di sicurezza che il merge altera. Il merge non lo tocca, ed è quello approvato nella #1129-G. Esito: ok.
- `modules/telegram/bot.py:2148` — invio delle modifiche solo a chi ha chiesto — rischio: perso nell'unione. Invariato. Esito: ok.
- `reports/proposta_comandi_mac.md:239` — la macchina di sicurezza cambia solo dopo «il secondo passaggio nella chat claude.ai» — rischio: regola vecchia accanto a quella nuova. Esito: riserva R-1133G-1.

Nessuno slicing della cronologia, nessun output di tool simulato, guardrail non toccati.

**3. Prove lanciate** (da un'estrazione dell'indice)
- verifica_bot, handoff_check e gabbia_lavoro: 1280 passed, 1 skipped.

**4. Riserve**
- **R-1133G-1 (COSMETICA)** — `reports/proposta_comandi_mac.md:239` manda ancora il secondo passaggio alla chat claude.ai. Dal 26-12 lo lancia M1, e la chat claude.ai resta possibile su richiesta dell'operatore. Basta cambiare la frase, anche nel commit di fine task.

**Rischio esplicitamente escluso (non verificato)**
- La CI sul merge: il commit non esiste ancora. Su 6c6f63c2 `handoff-check` è verde e `unit-suite` era in corso all'ultima lettura.
- La suite del kernel e le altre: non rilanciate, perché il merge non cambia codice.
- macOS e Telegram vero, come nelle review precedenti.

## §5 DELTA TEST DEL MOTORE

- `tests/test_unit_gabbia_lavoro.py`: `106 passed` (#561) → `194 passed, 1 skipped`, da root (salta il test della cartella chiusa davvero) e da utente normale (dove quel test gira).
- `tests/test_unit_gabbia.py`: `143 passed, 2 skipped`, come nella #561.
- `tests/test_unit_web_proxy.py`: `112 passed, 1 skipped` (#561) → `113 passed, 1 skipped`.
- gabbia + gabbia_lavoro + web_proxy da utente senza privilegi (uid 65534) su cb4246de: `452 passed, 2 skipped`.
- Kernel: `=== RIEPILOGO: 1453 PASS, 0 FAIL ===`, rilanciato sull'albero di cb4246de, uguale alla #561.
- gabbia + gabbia_lavoro + web_proxy + telegram + sottofondo + claude_cli + gate + voice_server + voce_ascolto + manutenzione + dotenv + handoff_check sull'albero di af18b5fd: `3020 passed, 4 skipped`.
- Dopo le ultime note: gabbia + gabbia_lavoro + web_proxy + sottofondo `811 passed, 4 skipped`; telegram_voce + telegram_servizio + voice_server + gate `1531 passed`.
- Su 4373020a: telegram_voce + telegram_servizio + voice_server + gate + notte + sottofondo + claude_cli `2299 passed`; 18 mutanti miei su 18 uccisi.
- Su cb4246de: telegram_servizio + telegram_voce + sottofondo + claude_cli + gate + voice_server + voce_ascolto + manutenzione + dotenv `2560 passed`. Senza la correzione di R-1126G-1 i tre casi nuovi sono rossi.

## §6 STATO CI

Run sul ramo al momento della scrittura (`gh api repos/Gasss23/Gas/actions/runs?branch=claude/mac-gabbia-fetta4`):

```
52384652467 verifica-bot 6c6f63c2 completed success
52384647514 CI 6c6f63c2 completed failure
52106609333 verifica-bot 7879f1da completed success
52106607232 verifica-bot 7879f1da completed skipped
52106580369 verifica-bot 7879f1da completed skipped
52106578358 CI 7879f1da completed success
51992498681 verifica-bot 26f0c55a completed skipped
51992496695 CI 26f0c55a completed success
51988073141 verifica-bot c93a274a completed skipped
51988071180 CI c93a274a completed success
51917973576 CI 129ada9e completed success
51917975159 verifica-bot 129ada9e completed skipped
51912772034 verifica-bot bb6fe6db completed skipped
51912770329 CI bb6fe6db completed success
51907668723 verifica-bot 0a4f4f38 completed skipped
51907666583 CI 0a4f4f38 completed failure
51907592533 verifica-bot d55caf43 completed skipped
51907588954 CI d55caf43 completed failure
```

- 94e7c9af, f426baa9, b9174131 e d55caf43: pushati insieme per aprire la PR; la run di d55caf43 è rossa solo per `handoff-check`, atteso (l'handoff era nel commit dopo).
- 0a4f4f38 (report): `unit-suite` rossa per `test_ferma_mandato_prima_del_lucchetto`, instabile: V-2, corretta.
- 1330db70, 312cc9eb (memoria del revisore) e e13b1812 (merge della #561): nessuna run propria; il loro albero lo prova la run di bb6fe6db, dello stesso push.
- bb6fe6db (report): run propria, verde.
- 5ed98b27 (secondo giro di verifica esterna): nessuna run propria; il suo albero lo prova la run di 129ada9e, dello stesso push.
- 129ada9e (report): run propria, verde.
- af18b5fd (riallineamento) e bff5214f (ultime note): nessuna run su questi SHA; il loro albero lo prova la run di c93a274a, dello stesso push.
- c93a274a (report): run propria, verde.
- 4373020a (note delle verifiche esterne): nessuna run su questo SHA; il suo albero lo prova la run di 26f0c55a, dello stesso push.
- 26f0c55a (report): run propria, verde.
- 0d655f7e (secondo riallineamento) e cb4246de (note cosmetiche): nessuna run su questi SHA; il loro albero lo prova la run di 7879f1da, dello stesso push.
- 7879f1da (report): run propria, verde; `verifica-bot` neutral.
- 5cfa8af8 (terzo riallineamento, nessuna differenza nei file): nessuna run su questo SHA; il suo albero lo prova la run di 6c6f63c2, dello stesso push.
- 6c6f63c2 (report): run propria, ROSSA (run 52384647514): un solo test della voce, `test_registra_salva_i_file_nelle_cartelle_giuste`, che la PR non tocca. Dà per scontato che due registrazioni cadano nello stesso secondo; in quella run è scattato il secondo in mezzo. Le altre suite verdi. Causa e correzione in `reports/bacheca.md`; `verifica-bot` neutral.
- ea625449 (quarto riallineamento): nessuna run su questo SHA; viaggia nello stesso push di questo commit di report.
- Commit di questo giro: run non ancora disponibile alla scrittura dell'handoff.
- Bot: APPROVATO CON RISERVE su 7879f1da e 6c6f63c2; riparte da solo su questo push.

## §7 RISERVE APERTE

- Verifica esterna su 7879f1da: V-1 BASSA (`/blocca!` con la punteggiatura attaccata non ferma) e V-4 COSMETICA (una pipe con nome ferma la raccolta), corrette nella #564, in bozza.
- Secondo passaggio di M1 su questa PR (https://github.com/Gasss23/Gas/pull/562#issuecomment-8119660142), quattro BASSE, corrette nella fetta 5 (#564, in bozza):
  - S-1: con più di 15 file il resto diventa «e altri N» senza avviso, collegamenti e cambi di permessi non sono segnalati (nel file allegato si vedono). Da chiudere prima di qualsiasi «applica»;
  - S-2: il testo che viene dalla gabbia può imitare le righe di Gas e i suoi comandi toccabili;
  - S-3: se il messaggio con gli avvisi non parte, il file parte lo stesso;
  - S-4: il token è cercato solo com'è (codificato o spezzato passa) e i nomi dei siti rifiutati non sono coperti.
- Secondo passaggio di M1 sulla #561 (https://github.com/Gasss23/Gas/pull/561#issuecomment-8119668972), quattro BASSE: S-1 un testo ostile può far uscire il token di Claude della gabbia da un sito permesso (MEDIA se il token non si può revocare: è il primo passo dell'operatore in «Da fare sul Mac»); S-2 dei file nuovi nascosti da un `.gitignore` il messaggio dice il numero, non i nomi (fetta 5); S-3 nessun tetto di disco; S-4 l'isolamento vero si prova solo sul Mac.
- Secondo passaggio di M1 sulla #560 (https://github.com/Gasss23/Gas/pull/560#issuecomment-8119724444), tre BASSE e tre COSMETICHE: S-1 (porta anche su `::1`) già corretta nella #561; S-2 prove in più nella sonda, S-3 porta occupata da altri, S-4 testo su un limite del proxy, S-5 cartella madre collegamento nel lanciatore, S-6 resti non rimovibili: in una fetta a parte sulla sonda, dopo la 5.
- R-1119G-1 COSMETICA, resto: gli attributi di sistema ignorati e la lingua fissata non hanno un test. Il `.gitattributes` scritto male non fa più perdere il lavoro.
- R-1117G-1 COSMETICA: se i soli file nuovi stanno in una cache o in un ambiente Python, il messaggio dice «Nessuna modifica salvata» (scritto in LEGGIMI). Il codice della gabbia può scrivere `[fine]` nel diario: conta solo se Gas muore durante la raccolta.
- V-3 COSMETICA della verifica esterna: la decisione 4 dice tetto al 20% del limite settimanale, il salvavita di oggi è al 25% (#442). È la fetta 7 della proposta, da confermare se vale per tutto Gas.
- R-1122G-1 BASSA: su macOS non è provato che dalla gabbia si arrivi solo al proxy sulla porta 47821; prova scritta in «Da fare sul Mac».
- Da provare sul Mac: i passi 3 e 4 di «Lavori nella gabbia» in `reports/stato_progetto.md`, «Da fare sul Mac».
- R-1105G-2, resto COSMETICA: `curl` che finisce da sé il suo tempo dà FAIL invece di un avviso (verso sicuro).
- R-1101G-2 BASSA: un `sudo` appeso può lanciare il kill dopo che il turno è passato ad altri. Limite dichiarato nel codice.
- Requisito della fetta 5: un token di Claude codificato apposta passa il controllo sulle modifiche.
- Limiti dichiarati: quelli della #561, più i trucchi visibili nel testo (molti spazi, lettere simili di altri alfabeti), che li ferma solo chi legge. Telegram vero e macOS non provati da qui.

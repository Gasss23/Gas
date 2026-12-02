# HANDOFF — Dossier di fine sessione

**Sessione:** 2026-12-02 — Mani alla voce: firma Ed25519 dei COMANDO (PR #435), riallineata con main 3c720957 dopo il merge di #419, #420 e #421

---

## §0 DECISIONI UMANE RICHIESTE

1. Merge della PR #435 (https://github.com/Gasss23/Gas/pull/435): la porta M1 all'operatore con i verdetti; tocca la macchina del bot (neutral), decide l'operatore.
2. Dopo il merge, sul Mac, una volta: `python gas.py firma-chiavi`, poi PR con la chiave pubblica in `modules/sviluppo/chiave_comandi.pub` (aggiornando il test che oggi la vuole assente). Finché manca, «mergia N» risponde «Operazione negata» e l'esecutore non mergia niente.
3. Domande di merge nate prima del deploy: senza SHA, serve un ESITO nuovo.
4. R-908MV-1 (bassa): bacheca fuori da MACCHINA_BOT: decide l'operatore.

---

## §1 SCOPE & ESITO FETTE

- **Firma Ed25519 dei COMANDO (decisione del 2/12)**: `FATTA` — 5b58f6b7 (#911-MV → #912-MV → #913-MV APPROVATO).
- **Chiave privata fuori dalla portata del modello (richiesta di M1)**: `FATTA` — fbfba968 (#914-MV APPROVATO).
- **Riserve di #435 (bot V-1/V-2, verifica esterna V-2)**: `FATTA` — 605ff7e5 (#915-MV APPROVATO CON RISERVE).
- **Merge di main 3c720957 (#419–#421 mergiate)**: `FATTA` — e9481b20 (#919-MV APPROVATO CON RISERVE; R-919MV-1 chiusa nello stato con il commit di fine-task).

---

## §2 GIT DIFF --STAT (sessione)

```
 .claude/agents/memoria_revisore.md  |  10 ++++++++++
 .claude/esecutore_richieste.md      |   4 +++-
 gas.py                              |   3 +++
 modules/sviluppo/cassetta.py        |  27 +++++++++++++++++++++++++--
 modules/sviluppo/chiave_comandi.pub |   3 +++
 modules/sviluppo/esecutore.py       |  89 +++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++----------------------------
 modules/sviluppo/esiti.py           |  39 +++++++++++++++++++++++++++++++++++++++
 modules/sviluppo/firma.py           | 224 ++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++
 reports/diff_sessione.md            |  20 +++++++++++++-------
 reports/handoff.md                  | n/d
 reports/mani_voce_piano.md          |   5 +++--
 reports/stato_progetto.md           |   2 ++
 reports/ultimo_report.md            |  21 ++++++++++++---------
 tests/test_unit_cassetta.py         | 119 ++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++-----
 tests/test_unit_esecutore.py        | 262 ++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++----------------
```

NB: regola «n/d» — il conteggio di `reports/handoff.md` non è misurabile mentre lo si scrive; tolta la riga di totale. Base: merge-base con origin/main (3c720957).

## §3 GIT LOG --ONELINE (sessione)

```
8aa05a56 chore(revisore): memoria review #919 — APPROVATO CON RISERVE
e9481b20 Merge di origin/main (3c720957, #419–#421 mergiate) nel ramo della firma (#435); verdetti finali della #421 portati in stato_progetto (review #919-MV)
c2e0b592 docs(fine-task): report e handoff — riserve di #435 chiuse (verdetto #915-MV)
605ff7e5 fix(sviluppo): la cassetta non dice «Fatto» se l'esecutore ignorerebbe il comando (bot #435 V-1/V-2, verifica esterna #435 V-2, #915-MV)
713719f6 chore(revisore): memoria review #915 — APPROVATO CON RISERVE
63e4e0cd docs(fine-task): handoff — verdetto #914-MV
d6540321 docs(fine-task): report — chiave privata fuori dalla portata del modello
fbfba968 test(sviluppo): la chiave privata dei COMANDO è fuori dalla portata del modello anche senza sandbox (richiesta di M1, #914-MV)
eb6dd8d1 chore(revisore): memoria review #914 — APPROVATO
6b0fe026 docs(fine-task): handoff — firma Ed25519 dei COMANDO (verdetti #901–#913-MV)
098ed239 docs(fine-task): report — firma Ed25519 dei COMANDO e riallineamento #419–#421
5b58f6b7 feat(sviluppo): firma Ed25519 dei COMANDO dell'operatore al posto dei due login diversi; python gas.py firma-chiavi (decisione del 2/12)
840eca40 chore(revisore): memoria review #913 — APPROVATO
b722e6bc chore(revisore): memoria review #912 — APPROVATO CON RISERVE
95dfbe69 chore(revisore): memoria review #911 — APPROVATO CON RISERVE
```

NB: il commit di fine-task che contiene questo file non compare in questo log, per costruzione.

## §4 VERDETTO DEL REVISORE (per commit motore)

- 5b58f6b7: #911-MV, #912-MV e #913-MV (giri sullo stesso diff staged).
- fbfba968: #914-MV. 605ff7e5: #915-MV. e9481b20 (merge di main 3c720957): #919-MV.

## VERDETTO: APPROVATO CON RISERVE

Review #911-MV. Diff staged sul ramo claude/mani-voce-firma: 9 file, +540/−52. Ho letto CLAUDE.md §5, stato_progetto e la memoria. Ho eseguito i test di esecutore, cassetta, esiti, verifica_bot e telegram_voce: 1070 verdi, compresa la guardia sugli import della #428.

**Elementi del diff esaminati**
- `modules/sviluppo/firma.py:133` — `verifica` lega la firma a repo (in minuscolo), issue, comando, PR, SHA dell'ultimo ESITO, `quando` e nonce. Tutto è dentro un try e risponde sempre (False, motivo). Rischio esaminato: riuso su un'altra issue, su un'altra PR con lo stesso SHA o su un altro repo. Esito: ok, coperto da tests/test_unit_esecutore.py:479 e seguenti.
- `modules/sviluppo/firma.py:149` — il nonce si registra prima della verify. Rischio esaminato: una copia dello stesso comando conta due volte, oppure un nonce viene «bruciato» da un comando falso. Esito: ok. Per bruciare un nonce l'attaccante dovrebbe postare prima di un nonce che non può ancora conoscere (generato con `secrets`); una copia postata dopo viene scartata.
- `modules/sviluppo/firma.py:155` — finestra di tempo: dopo l'ESITO, al massimo 5 minuti nel futuro, entro 7 giorni. Rischio esaminato: un comando firmato prima dell'ESITO e incollato dopo. Esito: ok, testato.
- `modules/sviluppo/esecutore.py:228` — senza chiave pubblica non si mergia niente. Oggi `modules/sviluppo/chiave_comandi.pub` ha solo commenti, quindi nessun merge. Il file sta nel perimetro (`modules/`) e in MACCHINA_BOT (test dedicato). Esito: ok, fail-closed.
- `modules/sviluppo/esecutore.py:248` — vengono scartati i v1 non firmati, i comandi di un login diverso (solo con login diversi) e le firme non valide; il motivo resta in `motivo`. Un NO firmato ferma il MERGIA. Rischio esaminato: con login uguali un comando scritto dall'esecutore vale. Esito: ok, senza la chiave privata non può firmare.
- `modules/sviluppo/cassetta.py:871` — prima firma, poi prenota: senza SHA o senza chiave risponde «Operazione negata», senza prenotare né scrivere. Nel log va solo il tipo dell'eccezione, quindi niente chiave nei log. Esito: ok. Il repo firmato (cassetta) e quello verificato (esecutore) vengono dalla stessa variabile `GAS_RICHIESTE_REPO`.
- `modules/sviluppo/esiti.py:338` — `leggi_comando_firmato` vuole il formato esatto: ogni campo una volta e nessuna riga in più. Un commento modificato dopo la firma viene rifiutato (testato). Esito: ok.
- `gas.py:7362` — il sottocomando `firma-chiavi` si lancia solo da riga di comando: nessun tool del modello lo raggiunge. Esito: ok.
- Nel diff non ci sono caratteri Cf (controllo con unicodedata) né parole di gravità maiuscole.

**Riserve (tutte basse, da tracciare in stato_progetto.md)**
1. I nonce si raccolgono solo dai COMANDO dopo l'ultimo ESITO. Se l'esecutore riscrive un ESITO con lo stesso sha e ricopia dopo di esso un MERGIA firmato prima, l'unica difesa è `quando ≥ created_at` del nuovo ESITO, cioè l'orologio del Mac contro quello di GitHub. Il danno è basso: è la stessa issue, PR e sha che l'operatore aveva già autorizzato. Rinforzo economico: riempire `nonce_visti` con i nonce di tutti i COMANDO v2 della issue.
2. In `modules/sviluppo/firma.py:82`, `genera_chiavi` fa `chmod 700` su qualsiasi cartella indicata da `GAS_FIRMA_CHIAVE` (es. `/tmp/k` porta a chmod di `/tmp`, oppure a un traceback se non è tua). Non controlla nemmeno che il percorso sia fuori dal repo. `main` non intercetta le eccezioni, quindi il comando umano può finire con un traceback. Correzione: fare chmod solo sulla cartella appena creata, rifiutare i percorsi dentro il repo, mettere un try in `main`.
3. Il test tests/test_unit_cassetta.py:1428 verifica che la chiave pubblica sia assente: diventerà rosso nella PR che aggiunge la chiave vera, e va aggiornato lì (scriverlo nel piano §7).

**Rischi esclusi (non verificati)**
- Se la sessione dell'esecutore sostituisce `chiave_comandi.pub` nel proprio checkout locale, la firma non lo copre. È lo stesso livello di fiducia di una modifica locale a esecutore.py: la firma impedisce all'esecutore di scrivere un COMANDO valido, non lo protegge da chi riscrive i file locali. Va dichiarato come limite.
- Non ho verificato se `run_command`/bwrap sul Mac riesce a leggere `~/.config/gas/comandi_ed25519`. Ho controllato solo che `read_file` è confinato da `_safe_path`. Il sandbox reale si vede solo sul Mac.
- Il comportamento reale sul Mac (umask, Telegram, chiave vera) non è riproducibile qui.

La memoria è aggiornata (riga #911-MV più una lezione sugli insiemi di nonce) e committata in 95dfbe69 con `scripts/commit_memoria_revisore.sh`. Il diff staged del motore non l'ho toccato.

## VERDETTO: APPROVATO CON RISERVE

Review #912-MV, secondo giro sul diff staged di claude/mani-voce-firma. Il verdetto #911-MV (APPROVATO CON RISERVE) è già stato consegnato e resta valido per il primo giro. I test di esecutore, cassetta, esiti, verifica_bot e telegram_voce passano (1073). Nel diff non ci sono caratteri Cf né parole di gravità maiuscole.

**Elementi del diff esaminati**
- `modules/sviluppo/esecutore.py:249` — R-911MV-1: i nonce dei COMANDO v2 scritti prima dell'ultimo ESITO finiscono in `nonce_visti`. Ho controllato se una copia di un comando vecchio vale ancora dopo un ESITO nuovo con lo stesso SHA quando l'orologio del Mac è avanti. Ho scritto una sonda temporanea, poi rimossa: comando con `quando` dopo il nuovo ESITO e postato prima di esso, poi ricopiato dopo. Col fix viene rifiutato con «nonce già usato»; senza il fix la sonda fallisce, cioè il merge passa. Esito: ok, la correzione funziona.
- `tests/test_unit_esecutore.py:594` — è il test di regressione di R-911MV-1. Ho controllato se fallisce senza il fix: con le righe del fix neutralizzate passa lo stesso. Il comando vecchio ha `quando` 30 minuti fa, prima del nuovo ESITO (20 minuti fa), quindi lo ferma già il controllo sul tempo, e l'asserzione accetta anche «fuori tempo». Esito: riserva bassa.
- `modules/sviluppo/firma.py:79` — R-911MV-2: il percorso viene risolto con `resolve()` (quindi anche i symlink) e rifiutato se sta dentro il repo, prima di scrivere qualsiasi cosa. Esito: ok, testato in `tests/test_unit_esecutore.py:603`.
- `modules/sviluppo/firma.py:85` — mkdir e chmod 700 si fanno solo se la cartella non esisteva, quindi una cartella che c'era già (es. /tmp) non viene toccata. Esito: ok, il test controlla che i permessi 755 restino.
- `modules/sviluppo/firma.py:176` — `main` ha un try e stampa un messaggio invece del traceback. Il testo dell'eccezione contiene al più il percorso, mai i byte della chiave. Esito: ok, testato in `tests/test_unit_esecutore.py:613`.
- `gas.py:2701` (contesto, non toccato) — conferma che il bwrap di `run_command` monta tmpfs su /home e /root su Linux. Il limite sul Mac resta dichiarato nel piano §7.

**Riserva (bassa)**
- R-912MV-1: rafforzare il test a `tests/test_unit_esecutore.py:594`. Firmare il comando vecchio con `minuti_fa=10` e metterne il `created_at` prima del nuovo ESITO (caso «orologio del Mac avanti»), poi asserire solo `"nonce già usato" in motivo`. Così il test fallisce se si toglie il fix.

**Rischi esclusi**
- La sezione §7 del piano (`reports/mani_voce_piano.md`, fuori dal diff staged) non l'ho riletta. Mi fido della descrizione: è un report, non motore.
- Comportamento del sandbox e della chiave sul Mac reale: non riproducibile qui.

Memoria aggiornata (riga #912-MV più una lezione sui test con asserzioni in OR) e committata in b722e6bc. Il diff staged e il working tree non sono stati toccati: il file di sonda è stato rimosso e la mutazione su esecutore.py ripristinata dal backup.

## VERDETTO: APPROVATO

Review #913-MV, terzo giro sul diff staged di claude/mani-voce-firma. R-912MV-1 è chiusa: il test ora va rosso senza il fix.

**Elementi del diff esaminati**
- `tests/test_unit_esecutore.py:594`: il comando vecchio è firmato «10 minuti fa» ma postato 30 minuti fa, prima del nuovo ESITO (20 minuti fa). La copia sta dopo il nuovo ESITO e l'asserzione (riga 603) accetta solo «nonce già usato». Ho controllato che il test non passi grazie al vecchio controllo sul tempo: il `quando` del comando viene dopo il nuovo ESITO, quindi quel controllo non lo ferma. Esito: ok.
- `modules/sviluppo/esecutore.py:249`: il fix che mette in `nonce_visti` i nonce dei comandi scritti prima dell'ultimo ESITO. Mutazione: ho sostituito l'`add` con `pass`, il test di R-911MV-1 è andato rosso (1 failed), poi ho ripristinato il file dal backup. Col fix tests/test_unit_esecutore.py dà 89 passed. Tu scrivi 90: forse li hai contati in un'altra esecuzione, comunque nessun test fallisce. Esito: ok.

**Rischio escluso**: in questo giro ho rieseguito solo tests/test_unit_esecutore.py. Il resto del diff staged è invariato rispetto a #912, dove i test di esecutore, cassetta, esiti, verifica_bot e telegram_voce davano 1073 verdi. Restano i limiti dichiarati nel piano §7: il checkout dell'esecutore si può riscrivere, e sul Mac la chiave privata va tenuta illeggibile ai comandi del modello.

Memoria aggiornata (riga #913-MV) e committata in 840eca40. Lo stato del diff staged e del working tree è lo stesso di prima della mutazione.

## VERDETTO: APPROVATO

Review #914-MV. Diff staged su claude/mani-voce-firma (PR #435): un solo test nuovo, +17 righe. Il test passa e nel diff non ci sono caratteri Cf. Non va aperta la riserva media che M1 temeva: oggi il codice garantisce che il modello non legge `~/.config/gas/`.

**Elementi esaminati**
- `tests/test_unit_cassetta.py:1433`: il test fissa che l'allowlist della shell è vuota e che `_safe_path` rifiuta il percorso della chiave in tre forme: assoluto, con `../` ripetuti, relpath. Ho controllato se fissa il controllo giusto: sì, perché tutte le letture e le scritture passano da lì (punto sotto). Esito: ok.
- `gas.py:2518`: `_safe_path` fa `resolve` (symlink compresi), confina alla root prima della denylist ed è fail-closed sulle eccezioni. Ho seguito chi lo usa: `read_file` e i quattro strumenti nativi passano da `_risolvi_lettura` (gas.py:3100), che usa `_file_rel_root` e quindi `_safe_path`. `cerca_testo` ricontrolla ogni file visitato (gas.py:3226). `write_file` passa da `_file_rel_root`. Esito: ok.
- `gas.py:1704`: con l'allowlist vuota `run_command` viene tolto dallo schema degli strumenti e il kernel lo nega. Esito: ok.
- `brains/claude_cli.py:572` (contesto): `claude -p` gira con `--tools ""`. Esito: ok.

**Altri strumenti controllati, come chiedevi**
- CRM e scrittore: nessuno ha strumenti propri o un'altra invocazione di `claude` con strumenti.
- Sottofondo: lancia un kernel figlio con gli stessi strumenti, quindi lo stesso recinto.
- Notte: usa il cervello forte con `--tools ""`; nessuna invocazione di `claude` con strumenti attivi.
- `modules/web`: non è collegato ai tool del kernel (nessun riferimento da gas.py) e `_valida_url` accetta solo http e https, niente `file://`.
- `manutenzione`: azioni fisse a enum, nessun percorso dal modello; quelle che cambiano Gas passano dalla firma.

**Rischi esclusi**
- `aggiorna_gas` (git pull + pip install) potrebbe eseguire codice arrivato su main. Non l'ho esaminato: richiede un merge su main e la firma dell'operatore, quindi esce dal perimetro della chiave.
- Un hard link alla chiave creato dentro il repo da un umano non è coperto dal test. Il modello non può crearlo: `write_file` crea solo file normali.
- Il Mac reale (sandbox assente, permessi) non è verificabile qui.

Memoria aggiornata (riga #914-MV) e committata in eb6dd8d1.

## VERDETTO: APPROVATO CON RISERVE

Review #915-MV del diff staged su claude/mani-voce-firma (PR #435). Sono 5 file del motore (cassetta, esecutore, firma e i due test), con 126 righe aggiunte e 7 tolte. Ho letto CLAUDE.md, stato_progetto.md (sezione mani-voce e firma) e la memoria. Nel diff non ci sono slicing della history né output dei tool simulati. Il cap delle 10 iterazioni e `_get_window` non sono toccati.

Elementi esaminati:

- `modules/sviluppo/cassetta.py:872` — `problema_chiavi()` viene chiamata prima di prenotare e di firmare. Se c'è un problema la cassetta risponde «Operazione negata» e la domanda resta viva. Nel log finisce solo il motivo, tagliato a 60 caratteri, senza percorsi. Rischio esaminato: la domanda viene consumata in silenzio. Il test che vuole la `.pub` assente torna rosso col mutante senza il controllo (`h.scritti` non vuoto), e lo stesso test verifica che la domanda resti viva. — ok
- `modules/sviluppo/firma.py:132` — `problema_chiavi`: tre blocchi distinti (la libreria mancante con ImportError, la privata, il confronto delle chiavi pubbliche in Raw). Restituisce sempre un testo o None, quindi è fail-closed: in ogni caso diverso dal «tutto a posto» la risposta è un diniego. Rischio esaminato: un'eccezione che scappa. Il primo import intercetta solo ImportError: un errore di altro tipo durante l'import (libreria nativa rotta) uscirebbe dalla funzione. Lo prende comunque il try/except Exception esterno di `rispondi_merge` (`modules/sviluppo/cassetta.py:917`), quindi non c'è crash. Il «Mai eccezioni» del docstring è un po' troppo forte. — riserva cosmetica
- `modules/sviluppo/firma.py:199` — tolleranza `t < dopo - ANTICIPO_MAX` verso il passato. Rischio esaminato: un comando firmato prima dell'ESITO e incollato dopo. Ogni COMANDO v2 già pubblicato prima dell'ultimo ESITO ha il nonce in `nonce_visti` (`modules/sviluppo/esecutore.py:249`), quindi una copia la ferma il nonce, come garantisce il test della #913. Nella finestra di 5 minuti entrano solo le firme mai pubblicate, e quelle esistono solo nella memoria della cassetta sul Mac, che prenota un solo comando per domanda. Gli altri casi:
  - un NO entrato così blocca il merge, cioè sbaglia dalla parte sicura;
  - un MERGIA vale solo per lo stesso repo, issue, PR e SHA;
  - se l'ESITO nuovo ha righe RISERVA, `propone_merge` è falso e non si mergia.

  Il residuo è accettabile: lo stesso SHA può essere mergiato anche se il testo dell'ESITO nuovo è diverso. Il mutante senza `- ANTICIPO_MAX` fa diventare rosso `test_tolleranza_orologio_anche_verso_il_passato_bot_435_v1`. — ok
- `modules/sviluppo/firma.py:108` — `_privata` fa resolve() e rifiuta un file dentro il repo anche in lettura. Il mutante con `if False` fa diventare rosso il test. Il file temporaneo creato dal test in `modules/sviluppo/` viene tolto nel `finally`, e dopo l'esecuzione non ne è rimasto nessuno. — ok
- `modules/sviluppo/esecutore.py:414` — la traccia «chiave pubblica» in `non_ora`. Non è ridondante: `decidi_merge` esce prima (`modules/sviluppo/esecutore.py:229`) senza la parola «ignorato». Il mutante senza la condizione fa diventare rosso il test nuovo. — ok
- `tests/test_unit_cassetta.py:34` — la fixture `env` sostituisce `firma.CHIAVE_PUBBLICA` col monkeypatch. Rischio esaminato: nasconde il test che vuole la `.pub` del repo assente. Non lo nasconde: `test_chiave_pubblica_del_repo_oggi_assente_quindi_niente_merge` (`tests/test_unit_cassetta.py:1471`) non usa `env`, e in conftest nessuna fixture autouse tocca `CHIAVE_PUBBLICA`. C'è anche `tests/test_unit_esecutore.py:605`, che fissa il percorso reale. — ok
- `tests/test_unit_cassetta.py:1461` — il test senza cryptography controlla bene la cassetta, ma per `main` asserisce solo il codice di uscita 1. Un mutante senza il ramo `except ImportError` di `main` (`modules/sviluppo/firma.py:214`) passerebbe lo stesso, perché il ramo generico restituisce anch'esso 1. Manca un controllo con capsys sul testo «cryptography». — riserva cosmetica

Esecuzione: `tests/test_unit_esecutore.py` più `tests/test_unit_cassetta.py` danno 254 test verdi. I tre mutanti fatti a mano sono tutti rossi e dopo ho ripristinato i file: il diff staged è invariato.

Riserve (entrambe cosmetiche, da tracciare in stato_progetto.md):
1. R-915MV-1: il test di `main` senza cryptography non controlla il messaggio, quindi il ramo ImportError di `main` non è coperto da un test che morde.
2. R-915MV-2: il docstring «Mai eccezioni» di `problema_chiavi` è troppo forte. Un errore all'import che non sia ImportError esce dalla funzione; oggi lo prende il try esterno di `rispondi_merge`.

Rischio escluso: non ho verificato il comportamento reale sul Mac con cryptography davvero assente o rotta, né con orologi sfasati davvero tra il Mac e il runner dell'esecutore. In dev non si riproduce: l'ho simulato solo con `sys.modules` e con i timestamp dei test. Non ho rilanciato le suite `esiti`, `verifica_bot` e `telegram_voce` (il dato dei 1080 test verdi è dell'agente).

Memoria: ho scritto la riga contatore #915-MV e una lezione, poi ho committato con `scripts/commit_memoria_revisore.sh` (713719f6). File: /home/user/Gas/.claude/agents/memoria_revisore.md

## VERDETTO: APPROVATO CON RISERVE

Review #919-MV: merge in corso di origin/main 3c720957 (con #419, #420 e #421 mergiate) nel ramo claude/mani-voce-firma (PR #435, HEAD c2e0b592). Il merge-base è 0fc98ea5, cioè la head vecchia della #421.

**Elementi esaminati**
- `modules/sviluppo/esecutore.py:195` — `prima_presa` e, a `modules/sviluppo/esecutore.py:203`, il `log.warning` della issue saltata, dentro il try per issue. Rischio: che il merge abbia perso le cosmetiche della #421 o il try della #420. Esito: ok. Il blob nell'indice è uguale a HEAD (0e6c0fd2). Main ha questo file uguale alla base (149ca6c2), quindi non c'è stato nessun merge automatico del contenuto: la tua frase «merge automatici di esecutore.py» non è precisa, ma il risultato è giusto. Lo stesso vale per firma.py, la .pub, esiti.py, cassetta.py, `.claude/esecutore_richieste.md` e i due test: tutti uguali a HEAD, e main non li tocca dalla base.
- `gas.py:7540` — il ramo `firma-chiavi`. Rischio: un merge automatico sbagliato in un file che main ha cambiato molto. Esito: ok. `git diff --cached origin/main -- gas.py` mostra solo le 3 righe della firma.
- `tests/test_unit_esecutore.py:461` (con caplog, assert «issue saltata» a :466) e `tests/test_unit_cassetta.py:1379` (tetto letto da `_tetto_giorno()`). Rischio: test della #421 persi. Esito: ok, ci sono tutti e due. Sui 3 file esecutore, cassetta ed esiti ho 355 passed; il working tree è uguale all'indice.
- `reports/mani_voce_piano.md:219` — «V-1: CHIUSA dalla #428» al posto del vecchio «aperta e fuori da questa chat». Esito: ok. Il blocco della firma a :191 e il passo 1bis non contraddicono il resto. Il test citato esiste (`tests/test_unit_cassetta.py:1471`). Restano frasi datate già presenti su main, non portate da questo merge: «M1 domattina» (:195, :174) e il passo 1 «Mergiare in ordine #415…» (:196). Sono cosmetiche, da ripulire in una fetta futura.
- `reports/stato_progetto.md:30` — la riga nuova con i verdetti finali della #421. L'ho confrontata con `gh api …/pulls/421/reviews` (bot su 5a52e2fc, 04:42:09Z) e `…/issues/421/comments` (verifica esterna su 5a52e2fc, 04:43:06Z).
  - Bot V-1, V-2 e V-3: giuste, compresa la nota #906-MV su stderr.
  - Verifica esterna V-1, V-2 e V-3: giuste.
  - CI su 5a52e2fc: unit-suite, handoff-check e verifica success, verifica-bot neutral. Quindi «poi verde» è vero.
  - Esito: riserva, vedi R-919MV-1 sotto.
- `.claude/agents/memoria_revisore.md` — l'unione è senza perdite: nessuna riga di main o di HEAD manca dall'indice. Diff contro main: solo #911…#915-MV con le loro lezioni.
- Riserve della #421 (contesto, handoff di main §0 e §7): R-908MV-1 c'è (stato :27); la parte «ingresso solo list» della bot #420 V-2 c'è (stato :29); bot #419 V-2 c'è (stato :28); ve #417 V-2 e V-3 restano nella riga :407 di main, che il merge non tocca. Nessuna riserva persa.

**Riserve**
- **R-919MV-1 (bassa)**: `reports/stato_progetto.md:30` dice che nella copia della verifica esterna «la suite completa dà 34 falliti, gli stessi di `tests/test_unit_web_browser.py`». Questa frase non sta in nessun commento né review della #421: sul 5a52e2fc la verifica esterna ha rilanciato solo esecutore e cassetta (221 passed). La verifica su fc693d14 parla di 1 fallito in voice_server e di una suite completa non conclusa. Correzione: togliere la frase, oppure citarne la fonte vera.
- **Cosmetica**: frasi datate del piano già presenti su main (:174, :195, :196), vedi sopra.

**Rischio escluso**: non ho rilanciato la suite completa né telegram_voce e verifica_bot. Per i 1237 passed mi fido del tuo dato; io ho rifatto solo esecutore, cassetta ed esiti. La logica della firma non l'ho rivista nel merito: è uguale a HEAD, già passata da #911–#915-MV. Il comportamento reale dell'esecutore su GitHub e sul Mac non è verificabile da qui.

**Memoria**: riga #919-MV e una lezione aggiunte in coda a `/home/user/Gas/.claude/agents/memoria_revisore.md`. Come chiesto, NON sono in stage (stato `MM`: l'indice tiene la versione del merge). Non ho lanciato `commit_memoria_revisore.sh` perché il merge è in corso e mi hai chiesto di lasciarla fuori dallo stage.

## §5 DELTA TEST DEL MOTORE

- `tests/test_unit_esecutore.py` e `tests/test_unit_cassetta.py`: test della firma (altra PR, SHA, repo, issue, riuso del nonce, scaduta, prima dell'ESITO, nel futuro, chiave sbagliata, senza firma, commento modificato, copia dopo un ESITO nuovo, permessi, chiavi che non combaciano, `cryptography` mancante, tolleranza dell'orologio, chiave privata fuori dalla portata del modello).
- Su e9481b20: esecutore + cassetta + esiti + verifica_bot + telegram_voce `1237 passed`; revisore #919-MV: esecutore + cassetta + esiti `355 passed`.

## §6 STATO CI

- c2e0b592 (head remoto precedente): unit-suite e handoff-check success, verifica-bot neutral (APPROVATO CON RISERVE, sole note basse).
- e9481b20, 8aa05a56 e il commit di fine-task: run non ancora disponibile alla scrittura dell'handoff (pushati insieme ora).

## §7 RISERVE APERTE

- Bot #435 su c2e0b592: V-1 bassa (la cassetta controlla le chiavi ma non l'orologio né un ESITO nuovo con un altro SHA: in quei casi l'operatore sente «Fatto» e il comando viene scartato, fail-closed), V-2 bassa (il test sulla chiave fuori portata non copre ogni strumento che legge file, solo `_safe_path` e l'allowlist). Da una fetta successiva.
- Verifica esterna #435 su c2e0b592: V-1 (ramo impilato e in conflitto con main) CHIUSA da questo riallineamento; V-2 (§7 stantio) CHIUSA con questo handoff; V-3 bassa (domande di prima del deploy senza SHA: §0 punto 3); V-4 bassa (limite dichiarato: fiducia nel checkout dell'esecutore e nella chiave pubblica del repo); V-5 cosmetica (§6) superata.
- R-915MV-1 e R-915MV-2 cosmetiche (test di `main` senza `cryptography` guarda solo l'uscita; docstring di `problema_chiavi` troppo forte).
- R-911MV-3: il test che vuole la chiave pubblica assente va aggiornato nella PR della chiave vera.
- R-919MV-1 CHIUSA nello stato. Cosmetica #919-MV: frasi datate del piano già su main («M1 domattina», passo 1 «Mergiare in ordine #415…»), da ripulire in una fetta futura.
- R-908MV-1 bassa (decide l'operatore).

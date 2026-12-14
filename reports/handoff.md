# HANDOFF — Dossier di fine sessione

**Sessione:** 2026-12-11 — `gas_regole.md` nel backup cifrato, R-948R6M-2 (sotto-chat di M1). Ramo `claude/backup-gas-regole`, da main d9816b6a, riallineato a main 8a107ed3, PR #470.

---

## §0 DECISIONI UMANE RICHIESTE

1. Merge della PR #470 (https://github.com/Gasss23/Gas/pull/470): fetta di sicurezza, M1 fa il secondo passaggio e poi decide il merge.

La PR è stata creata con `gh api repos/Gasss23/Gas/pulls -X POST`, che ha risposto `470` e `https://github.com/Gasss23/Gas/pull/470`. Etichetta `verifica` aggiunta via REST.

---

## §1 SCOPE & ESITO FETTE

- **Fetta 1 — `gas_regole.md` nel backup cifrato**: `FATTA` — 55c08804. Va in `FILE_SALVATI` come file facoltativo:
  - se manca, non è tra i mancanti;
  - se non si legge, la copia a metà viene tolta e il resto prosegue;
  - il ripristino segue la regola degli altri file (cartella nuova, 0600, collegamenti rifiutati).
- **Correzione V-1 della verifica esterna**: `FATTA` — f5f72c9e. Le sole regole, senza memoria, `.env` e cronologia, non fanno un backup: «nessun file da salvare», come prima della #470.
- **Correzione BASSA 2 del secondo passaggio di M1**: `FATTA` — 08dcd267. La chmod del file facoltativo sta dentro il try (`_copia_facoltativo`): se fallisce, si salta solo quel file.
- **Fetta 2 — Backup in chiaro (`gas backup`)**: `SALTATA — voluto`. Il backup in chiaro è solo del database della memoria; i file (`.env`, cronologia, regole) stanno solo nell'immagine cifrata. È il motivo indicato dal revisore al #958-R4.

---

## §2 GIT DIFF --STAT (sessione)

```
 .claude/agents/memoria_revisore.md |  12 +++++++++
 modules/backup/cifrato.py          |  41 +++++++++++++++++++++++++-----
 reports/diff_sessione.md           |  26 +++++++++----------
 reports/handoff.md                 | n/d
 reports/setup_backup_cifrato.md    |  17 +++++++++----
 reports/stato_progetto.md          |  40 +++++++++++++++++++----------
 reports/ultimo_report.md           |  68 +++++++++++++++++++++++++++++++++-----------------
 tests/test_unit_backup_cifrato.py  |  89 +++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++
```

Diff contro main 8a107ed3 (ultimo merge di main nel ramo). NB: regola «n/d» — il conteggio di `reports/handoff.md` non è misurabile mentre lo si scrive e la riga di totale è tolta; gli altri conteggi sono presi con i report già in stage.

## §3 GIT LOG --ONELINE (sessione)

```
a3a79674 Merge di origin/main 8a107ed3 (#474, #473) nel ramo della #470: memoria unita, stato con #473 e #474 tra le mergiate e PR aperte da GitHub, report del ramo (regola 3, review #975-R4-merge)
abc750ad docs(fine-task): #470, report dopo il merge di main 6486c86c (review #971-R4-merge); righe dello stato su #466 allineate alla #471, #471 e #472 tra le aperte
99d21e91 Merge di origin/main 6486c86c (#466) nel ramo della #470: memoria unita, stato con #466 tra le mergiate e le riserve dei due lati, report del ramo (regola 3, review #971-R4-merge)
eaa8e810 docs(fine-task): #470, report dopo il merge di main 9fa54d9e (review #963-R4-merge), riserve R-963R4M-1/2 nello stato
4bf854a9 Merge di origin/main 9fa54d9e (#465, #467) nel ramo della #470: memoria unita, stato con #467 tra le mergiate e #470 tra le aperte, report del ramo (regola 3, review #963-R4-merge)
bbdd529e docs(fine-task): #470, report dopo la correzione della BASSA 2 del secondo passaggio di M1 (review #962-R4), riserve nello stato
08dcd267 fix(r4): chmod del file facoltativo dentro il try (secondo passaggio di M1 su #470, BASSA 2)
e46e02e5 chore(revisore): memoria review #962 — APPROVATO CON RISERVE
4e5a42ce docs(fine-task): #470, report dopo la correzione della V-1 della verifica esterna (review #961-R4)
f5f72c9e fix(r4): le sole regole fisse non bastano per un backup cifrato (verifica esterna #470 V-1)
7514bd21 chore(revisore): memoria review #961 — APPROVATO
43d7010d docs(fine-task): gas_regole.md nel backup cifrato — report, handoff con i verdetti #958-R4, #959-R4 e #960-R4
55c08804 feat(r4): gas_regole.md nel backup cifrato, facoltativo (R-948R6M-2, decisione di M1)
165e7e89 chore(revisore): memoria review #960 — APPROVATO
a2b96c05 chore(revisore): memoria review #959 — APPROVATO CON RISERVE
66dc3955 chore(revisore): memoria review #958 — APPROVATO CON RISERVE
```

NB: il commit di fine-task che contiene questo file non compare in questo log, per costruzione. Il suo hash è nel `git log` del branch dopo il push.

## §4 VERDETTO DEL REVISORE (per commit motore)

Tre review sul diff staged prima del commit 55c08804 (le prime due chiuse con correzioni prima del commit); poi #961-R4 sul diff staged del commit f5f72c9e (V-1 della verifica esterna) e #962-R4 su quello del commit 08dcd267 (BASSA 2 di M1), in fondo a questa sezione.

### Review #958-R4

## VERDETTO: APPROVATO CON RISERVE

Review #958-R4: chiude R-948R6M-2 (`gas_regole.md` entra nel backup cifrato, decisione di M1 dell'11-12). Diff staged su `claude/backup-gas-regole` sopra d9816b6a: 4 file, +53/−7. Lo sha256 del diff (8ade11ea…) è uguale prima e dopo la review.

**Elementi esaminati**

- `modules/backup/cifrato.py:58` — `gas_regole.md` aggiunto a `FILE_SALVATI`. Rischio: che il ripristino non sia coperto. Esito: **ok**.
  - Il ripristino passa da `FILE_SALVATI`, quindi copia il file con 0600 in una cartella nuova.
  - Il controllo dei collegamenti nell'immagine (`modules/backup/cifrato.py:511`) ora vale anche per questo file.
- `modules/backup/cifrato.py:60` e `modules/backup/cifrato.py:140` — `FILE_FACOLTATIVI`: se il file manca si salta senza finire in «mancavano». Esito: **ok**.
- `tests/test_unit_backup_cifrato.py:860`, `tests/test_unit_backup_cifrato.py:877` e `tests/test_unit_backup_cifrato.py:883` (salvato e ripristinato con 0600; assente e non mancante; collegamento che ferma il ripristino). Esito: **ok**.
  - Suite: 62 passed, uguale al dichiarato.
  - Mutante «tolto da `FILE_SALVATI`»: 2 FAIL.
  - Mutante «tolto il salto dei facoltativi»: 2 FAIL.
- `reports/setup_backup_cifrato.md`: elenco dei file e comando `cp` facoltativo, in un blocco a sé. È coerente col codice.

**Riserva**

- **R-958R4-1 BASSA: un errore sul file facoltativo fa fallire tutto il backup.** In `_prepara` la copia di tutti i file sta nello stesso try di `_crea_con_cartella`. Ho fatto una sonda con `copyfile` che solleva `PermissionError` solo su `gas_regole.md`: il risultato è «backup cifrato non riuscito (PermissionError)», e memoria, `.env` e cronologia non vengono salvati. Prima di questa modifica lo stesso backup riusciva.

  Basta un file di regole illeggibile, o un collegamento verso un file illeggibile, per perdere la copia di tutto. L'errore si vede (KO), quindi non è silenzioso. Correzione: per i `FILE_FACOLTATIVI`, intercettare l'`OSError` della copia, scriverlo nel log, aggiungere al messaggio «gas_regole.md non salvato» e andare avanti.

**Note**
- Se `gas_regole.md` è una cartella, viene saltata in silenzio (sonda). Il doctor ha già la sua voce (R-944R6-3).
- Se è un collegamento, viene seguito e il contenuto del bersaglio finisce nell'immagine (sonda). È lo stesso comportamento di `.env`, già prima: l'immagine è cifrata, quindi non esce in chiaro.
- COSMETICHE: le docstring di `_prepara` (`modules/backup/cifrato.py:135`, «solleva solo se il DB…») e di `backup_cifrato_cmd` (`gas.py:7185`, «memoria, .env e cronologia») non citano le regole.

**La tua scelta di non metterlo nel backup in chiaro è coerente**, ma con un motivo diverso da quello scritto. Il backup in chiaro di `gas backup` è solo del database della memoria (`MemoryStore.backup`, locale e off-site), e il database contiene già dati di persone anche nella copia off-site in chiaro. Quindi «dati di persone» non è ciò che distingue i due backup. Il motivo giusto da scrivere: il backup in chiaro è solo della memoria; i file (`.env`, cronologia, regole) stanno solo nell'immagine cifrata.

**Coerenza col progetto**

Va nella direzione giusta: un file scritto solo dall'operatore e fuori da git ora ha una copia di sicurezza, cifrata e mai in chiaro fuori dal Mac. Il ripristino resta in una cartella nuova e rifiuta i collegamenti. La riserva sopra va però contro «robustezza > potenza»: un dato facoltativo non deve mettere a rischio quelli essenziali.

**Rischio escluso**

Non ho provato `hdiutil` vero né il Portachiavi: servono il Mac, e qui i test usano un `_Mac` finto. Non ho fatto il secondo passaggio di sicurezza, che spetta a M1. Il caso del file illeggibile l'ho riprodotto con un `copyfile` finto, perché da root `chmod 0` non blocca la lettura.

**Memoria**

Riga #958-R4 e una lezione aggiunte a `/home/user/Gas/.claude/agents/memoria_revisore.md`, committate da sole col commit 66dc3955 (non c'era un merge in corso). L'indice è rimasto intatto.

La sonda è in `/tmp/claude-0/s/018909214455/scratchpad/r958/tests/test_sonda_958.py`.

### Review #959-R4

## VERDETTO: APPROVATO CON RISERVE

Review #959-R4: delta sul #958, stesso ramo `claude/backup-gas-regole`. Diff staged: 4 file, +85/−8. Lo sha256 del diff (81345694…) è uguale prima e dopo la review.

**Elementi esaminati**

- `modules/backup/cifrato.py:151` — per i `FILE_FACOLTATIVI` la copia sta in un try su `OSError`. Rischio: un errore sulle regole che fa perdere il resto del backup. Esito: **ok, R-958R4-1 chiusa**.
  - In caso di errore: log col solo tipo, file a metà tolto (`modules/backup/cifrato.py:157`), «gas_regole.md non leggibile» fra i mancanti, e il backup prosegue.
  - `shutil.Error` e `SpecialFileError` sono sottoclassi di `OSError`, quindi sono coperti anche loro, come il disco pieno.
  - La docstring di `_prepara` ora è esatta.
- `tests/test_unit_backup_cifrato.py:894` — `test_regole_fisse_illeggibili_non_fanno_perdere_il_resto`. Esito: **ok**.
  - Suite: 63 passed, uguale al dichiarato.
  - Mutante «senza il try sui facoltativi» (si torna al comportamento di prima): 1 FAIL.
- Sonda sull'indice: una copia che scrive metà file e poi solleva un errore di I/O. L'immagine contiene solo `.env`, `.gas_history.json` e `.gas_memory.db`, e il messaggio dice «mancavano: gas_regole.md non leggibile». Il codice fa la cosa giusta.

**Riserva**

- **R-959R4-1 BASSA (test): la rimozione del file a metà non è provata.** Il `copyfile` finto del test solleva prima di scrivere. Col mutante che toglie `dest.unlink()` la suite resta 63/63, ma con la mia sonda l'immagine contiene un `gas_regole.md` troncato mentre il messaggio dice «non leggibile». Al ripristino tornerebbero regole tagliate a metà, per esempio una lista «chi non contattare» incompleta. Correzione: nel finto, scrivere metà file in `dst` prima di sollevare, e controllare che `gas_regole.md` non sia in `mac.visto_in_sorgente`.

**Sulle scelte dichiarate**

- Non toccare la docstring di `backup_cifrato_cmd` in `gas.py` per una cosmetica è ragionevole: si eviterebbe di portare `gas.py` nel diff.
- Scrivere nell'handoff il motivo vero per cui il file non sta nel backup in chiaro (quel backup è solo della memoria) va bene.

**Coerenza col progetto**

Ora il file facoltativo non può più far perdere quelli essenziali, quindi «robustezza > potenza» è rispettata. Niente in chiaro fuori dal Mac, ripristino in una cartella nuova, collegamenti rifiutati.

**Rischio escluso**

Non ho provato `hdiutil` vero né il Portachiavi: servono il Mac. Non ho fatto il secondo passaggio di sicurezza, che spetta a M1.

**Memoria**

Riga #959-R4 aggiunta a `/home/user/Gas/.claude/agents/memoria_revisore.md`, committata da sola col commit a2b96c05. L'indice è rimasto intatto.

La sonda è in `/tmp/claude-0/s/018909214455/scratchpad/r959/tests/test_sonda_959.py`.

### Review #960-R4

## VERDETTO: APPROVATO

Review #960-R4: delta di soli test sul #959, ramo `claude/backup-gas-regole`. Lo sha256 del diff staged (77cbd753…) è uguale prima e dopo la review.

**Elementi esaminati**

- `tests/test_unit_backup_cifrato.py:903` — nel test di `tests/test_unit_backup_cifrato.py:894` il `copyfile` finto ora scrive metà file («## Chi non con») e poi solleva `OSError`. Rischio: che il test non provi la rimozione del file a metà. Esito: **ok, R-959R4-1 chiusa**.
  - Suite sull'indice esportato: 63 passed.
  - Ho rifatto io il mutante «senza `dest.unlink()`»: 1 FAIL.
- `modules/backup/cifrato.py:157` (la rimozione del file a metà): il file nell'indice è identico, blob per blob, a quello revisionato al #959. Non ci sono modifiche non staged.

**Coerenza col progetto**

Solo test. Il comportamento resta quello del #959: un file delle regole illeggibile, o copiato a metà, non finisce nell'immagine e non fa perdere memoria, chiavi e cronologia.

**Rischio escluso**

Non ho provato `hdiutil` vero né il Portachiavi: servono il Mac. Non ho fatto il secondo passaggio di sicurezza, che spetta a M1.

**Memoria**

Riga #960-R4 aggiunta a `/home/user/Gas/.claude/agents/memoria_revisore.md`, committata da sola col commit 165e7e89. L'indice è rimasto intatto.


### Review #961-R4

## VERDETTO: APPROVATO

Review #961-R4: delta sul #960-R4, ramo `claude/backup-gas-regole` (PR #470). Chiude la V-1 BASSA della verifica esterna #470. Il diff staged tocca 2 file (+16/−1); il suo sha256 (77940450f25316cc…) è uguale prima e dopo il commit della memoria. Ho letto CLAUDE.md (sez. 5), `reports/stato_progetto.md` e la mia memoria.

**Elementi del diff esaminati**

1. `modules/backup/cifrato.py:348` — il controllo «niente da salvare» ora è `not any(n not in FILE_FACOLTATIVI for n in salvati)`, cioè conta solo i file non facoltativi. Esito: **ok**. Rischi esaminati:
   - `salvati` vuoto: `any` dà False, quindi il messaggio resta quello di prima;
   - solo le regole fisse in `salvati`: KO prima di `hdiutil create`;
   - la copia in chiaro di `gas_regole.md` in `tmp_dir/dati` viene comunque tolta dal `finally`/`rmtree` (provato con una sonda: la cartella di lavoro resta vuota);
   - regole presenti ma illeggibili, con memoria, `.env` e cronologia assenti: stesso KO;
   - regole più il solo `.env`: il backup si fa, e il messaggio dice «salvati .env, gas_regole.md (mancavano: .gas_memory.db, .gas_history.json)».
2. `tests/test_unit_backup_cifrato.py:883` — `test_solo_regole_fisse_non_fanno_un_backup`: tupla esatta del KO, nessuna chiamata a `hdiutil create`, destinazione assente o vuota. Rischio esaminato: un test che non distingue il vecchio codice. Esito: **ok**. Mutanti sull'indice esportato:
   - «torna a `if not salvati:`»: 1 FAIL (proprio questo test);
   - «`n in FILE_FACOLTATIVI`» (condizione rovesciata): 47 FAIL.
3. Contesto, file non toccato: `gas.py:7197` (`backup_cifrato_cmd`). Con `dest` a None stampa `[KO]` ed esce con codice 1. Rischio esaminato: un codice d'uscita diverso dal caso «nessun file» di prima. Esito: **ok**, il codice resta uguale.

**Altri controlli**

- Suite `tests/test_unit_backup_cifrato.py` sull'indice esportato: 64 passed.
- L'albero di lavoro non ha modifiche fuori dall'indice, quindi il mutante dell'agente è stato davvero tolto.
- Wall of Shame: niente slicing della storia, niente simulazione degli strumenti, provider e guardrail non toccati.
- §9: il percorso passa dal KO pulito e resta dentro il `try`.

**Note cosmetiche (non riserve)**

- «nessun file da salvare» compare anche quando `gas_regole.md` c'è; la parentesi lo spiega.
- Il nuovo test non controlla la cartella di lavoro, che scarta con `_`; l'ho controllata io con la sonda.

**Non verificato**

- `hdiutil` vero e iCloud Drive vero su un Mac: qui non si possono riprodurre, e questa correzione esce prima di ogni chiamata a `hdiutil`.
- Il secondo passaggio di sicurezza: spetta a M1.

**Memoria**

Riga `#961-R4 — 2026-12-11 — APPROVATO — …` aggiunta in coda a `/home/user/Gas/.claude/agents/memoria_revisore.md` e committata da sola con `scripts/commit_memoria_revisore.sh` (commit 7514bd21). Il diff staged sotto review è rimasto intatto. Nessuna lezione nuova.

### Review #962-R4

## VERDETTO: APPROVATO CON RISERVE

Review #962-R4: delta sul #961-R4, ramo `claude/backup-gas-regole` (PR #470). Diff staged: 2 file, +41/−9; sha256 282ca810…, uguale prima e dopo la review. Prima di revisionare ho letto CLAUDE.md (sez. 5), `reports/stato_progetto.md` e la memoria (ultima riga #961-R4).

**Elementi del diff esaminati**

- `modules/backup/cifrato.py:164` — nuovo helper `_copia_facoltativo(src: Path, dest: Path) -> bool`, con i type hints. Rischio: un `OSError` del facoltativo che arriva a `_prepara` e fa perdere il backup. Esito: **ok**, copia e chmod stanno nello stesso try.
- `modules/backup/cifrato.py:170` — la `os.chmod(dest, 0o600)` ora è dentro il try. Rischio: la BASSA 2 di M1 (chmod che fallisce fuori dal try). Esito: **ok**; rifatto il mutante «chmod fuori dal try» sull'indice esportato: 1 FAIL.
- `modules/backup/cifrato.py:175` — in caso di errore il file a metà si toglie (`unlink` con suppress) e il log riporta solo il tipo dell'eccezione (§9: warning, niente crash). Rischio: un file con i permessi dell'umask che finisce nell'immagine. Esito: **ok**; mutante «senza unlink»: 2 FAIL; mutante «l'except torna True»: 2 FAIL.
- `modules/backup/cifrato.py:146` — in `_prepara` il ramo dei facoltativi va in testa e fa `continue`; DB e obbligatori non cambiano. Rischio: una regressione sui file obbligatori. Esito: **ok** per i file di oggi; vedi R-962R4-2 per un futuro facoltativo `.db`.
- `modules/backup/cifrato.py:159` — la chmod degli obbligatori resta fuori dal try. Rischio: allargare per sbaglio il fail-safe a memoria, `.env` e cronologia. Esito: **ok**, è voluto: senza i file obbligatori il backup deve fallire.
- `tests/test_unit_backup_cifrato.py:929` — test nuovo. La chmod finta (`tests/test_unit_backup_cifrato.py:937`) solleva solo su `gas_regole.md`; il test controlla backup riuscito coi tre file, «non leggibile» nel messaggio e file assente dall'immagine. Rischio: la patch globale di `os.chmod` che rompe altre chiamate (chmod della cartella di lavoro, `modules/backup/cifrato.py:460`). Esito: **ok**, lì il nome non coincide e la chiamata passa alla chmod vera.
- Contesto: `modules/backup/cifrato.py:360` — il «nessun file da salvare» del #961 conta solo i non facoltativi. Con le sole regole e la loro chmod fallita `salvati` resta vuoto, quindi KO. Corretto.

**Prove rifatte da me** (sull'indice esportato con `git checkout-index`)

- Suite: 65 passed.
- Mutanti: chmod fuori dal try → 1 FAIL; senza unlink → 2 FAIL; senza chmod nel facoltativo → 1 FAIL; except che torna True → 2 FAIL. Dopo ogni mutante il file è ripristinato (controllato con `cmp`).
- Antipattern sez. 5: nel diff non c'è slicing né simulazione di tool. Il monkeypatch di `os.chmod` è una finta di sistema dentro un test, non output simulato per il modello.
- Perimetro: entrambi i file ci stanno (`modules/`, `tests/`).

**Riserve** (da tracciare in `reports/stato_progetto.md`)

- **R-962R4-1 COSMETICA**: se falliscono sia la chmod sia l'`unlink`, il file resta nella cartella `dati` e finisce nell'immagine cifrata, mentre il messaggio dice «gas_regole.md non leggibile». Verificato con una sonda: `_prepara` restituisce «non leggibile» e la cartella contiene `gas_regole.md`. Il caso è estremo: la cartella è 0700 e l'ha appena creata Gas. Lo stesso schema c'era già dal #959 per la copia fallita.
- **R-962R4-2 COSMETICA**: il ramo dei facoltativi ora viene prima di quello dei `.db`. Un futuro facoltativo `.db` verrebbe copiato con `copyfile` invece che con l'API di backup di SQLite, e la copia di un DB vivo può risultare incoerente. Proposta: un commento o un assert «mai .db» accanto a `FILE_FACOLTATIVI`.
- Le altre tre BASSE di M1 sulla #470 sono già nella copia di lavoro dello stato (non in stage): S470-1 (collegamento seguito), S470-3 (ripristino che accetta un'immagine con le sole regole), S470-4 («non leggibile» sotto «mancavano»).

**Rischi esclusi**

- Non verificato su un Mac vero: chmod che fallisce davvero su APFS con ACL o flag, volume di sola lettura. Qui `hdiutil` è il finto `_Mac` e il guasto della chmod è simulato.
- Segnali durante la copia del facoltativo: tema già aperto per la #462, che questo diff non tocca.
- I test girano con Python 3.13, non con il 3.11 del progetto.

**Memoria**

- Scritte la riga contatore #962-R4 e una lezione nuova (autocritica): quando un finding chiede di rendere fail-safe un'operazione con un try, vanno seguite tutte le chiamate sullo stesso oggetto fino all'append del risultato. Al #959 la chmod subito dopo la copia era rimasta fuori dal try e la review non l'aveva vista.
- Committata con `scripts/commit_memoria_revisore.sh` nel commit e46e02e5, solo la memoria. Indice staged intatto (sha256 invariato, 282ca810…).

### Review #963-R4-merge

## VERDETTO: APPROVATO CON RISERVE

Review #963-R4-merge: merge in corso di origin/main 9fa54d9e (#465, #467) in `claude/backup-gas-regole` (PR #470), HEAD bbdd529e, base d9816b6a. Lo sha256 del diff staged (2a5952cb contro HEAD, 6f13b2ba contro main) è uguale prima e dopo la review. Ho letto CLAUDE.md (sez. 5, 8, 10 e §3 punto (6) di main), `reports/stato_progetto.md` (indice), `reports/lavoro_parallelo.md` (regola 3) e `.claude/agents/memoria_revisore.md`.

**Controllo a tre vie per blob** sui 13 file toccati da almeno un lato: 0 voci non risolte, nessun marcatore, working tree uguale all'indice.
- File solo di main — gas.py, modules/memory/store.py, tests/test_unit_kernel.py, CLAUDE.md, bacheca: uguali a main (bf370ad1, 93e5028f, 0f4575d0, ff6467b2, d9fddd3d).
- File del ramo — cifrato.py, test del backup, setup_backup_cifrato: uguali a HEAD (803b0ff0, 81559371, 569d7a4d); main non li tocca (stesso blob alla base).
- Log di sessione — handoff, ultimo_report, diff_sessione: uguali a HEAD (regola 3).
- Memoria — indice = base (2220 righe) + le 7 righe di main (#965-CN…#969-CN) + le 7 del ramo (#958-R4…#962-R4), esatto (cmp).
- Stato — indice−main contiene solo le modifiche del ramo:
  - intestazione «Su main (9fa54d9e, 11 dicembre)» e «Ultimo aggiornamento» con la #470;
  - #467 (9fa54d9e) fra le mergiate e tolta dalle aperte;
  - #470 fra le aperte;
  - riserve R-948R6M-2, S470-1/3/4 e R-962R4-1/2.
  Ci sono anche le riserve della #467 che dall'handoff di main dovevano restare (R-957CN-1, R-932CN-3, le 5 BASSE di M1, la decisione 9).

**Elementi esaminati**
- `modules/backup/cifrato.py:60` — FILE_FACOLTATIVI = {gas_regole.md}. Rischio: che il merge cambi i file salvati. Blob = HEAD, main non lo tocca: **ok**.
- `modules/backup/cifrato.py:146` — in `_prepara` i facoltativi passano da `_copia_facoltativo` (`modules/backup/cifrato.py:164`). Rischio: interazione con le scritture della memoria della #467. Esito **ok**:
  - il DB si copia con l'API di backup di SQLite;
  - la #467 non cambia lo schema (la colonna non_fidato c'era già);
  - cifrato.py non importa né store né gas.
- `tests/test_unit_backup_cifrato.py:929` — test della chmod fallita sul facoltativo. Rischio: regressione dopo il merge. 65 passed sull'indice esportato: **ok**.
- `tests/test_unit_backup_cifrato.py:860` — salvataggio e ripristino delle regole fisse. Blob = HEAD: **ok**.
- `gas.py:633` (contesto, da main) — `leggi_regole_fisse` legge soltanto gas_regole.md, che il backup copia e basta. Nessuna interazione: **ok**.
- `modules/memory/store.py:867` (contesto, da main) — segno «non fidato» nella transazione dell'upsert: è un UPDATE su una colonna già esistente, nessuna migrazione da salvare. **ok**.
- Suite sull'indice esportato:
  - kernel (`HF_HUB_OFFLINE=1 python tests/test_unit_kernel.py`): 1353 PASS, 0 FAIL, rc 0, cioè main col kernel della #467 (il ramo non lo tocca);
  - backup: 65 passed.

**Riserve**
- R-963R4M-1 BASSA (stato, ereditata da main; lezione R-924CRM-1 applicata). I verdetti del bot sugli head finali delle PR arrivate non sono nello stato:
  - #465 su 2ecd02f3 (neutral, APPROVATO CON RISERVE):
    - V-2 BASSA, ancora aperta: la riga «Dopo il merge della #442: riavviare bot, voce e CRM sul Mac.» (`reports/stato_progetto.md:35`) ripete «Da fare sul Mac» senza il `git pull`;
    - V-3 BASSA, ancora aperta: la regola (6) di CLAUDE.md non rimanda all'eccezione del punto (4).
  - #467 su 6742d4dc (success, APPROVATO CON RISERVE):
    - V-1 BASSA (report non allineati): superata, perché a main arriveranno i log della #470;
    - V-2 COSMETICA: l'intestazione è sistemata da questo merge; lo stato resta a 160 righe, contro un tetto di 100.
  Va aggiunta una riga nelle riserve.
- R-963R4M-2 BASSA (stato): la #467 cambia gas.py e modules/memory/store.py, che girano sul Mac, ma non compare in «Da fare sul Mac» (`reports/stato_progetto.md:132`: git pull e riavvii; CLAUDE.md §3 punto (6)). Va aggiunta all'elenco.
- COSMETICA: l'ordine della memoria è base + main + ramo, non «in ordine di numero» come dice la regola 3. È lo stesso ordine dei merge precedenti ed è quello che mi è stato chiesto.

**Non verificato**
- Le altre suite che usano store.py (CRM, memoria): il ramo non tocca store.py né i suoi chiamanti, il blob è quello di main, e la #467 era già provata con 228 passed alla review #965-CN.
- Il comportamento sul Mac (hdiutil, Portachiavi): qui non si può riprodurre; la suite del backup usa dei finti.
- La CI su questo merge, che non è ancora partita.

**Memoria**

In coda a `/home/user/Gas/.claude/agents/memoria_revisore.md` ho aggiunto la riga contatore #963-R4-merge e una lezione nuova: al merge di main, una PR arrivata con codice che gira sul Mac va messa anche in «Da fare sul Mac». Righe solo nel working tree, non in staging e non committate (merge in corso).

### Review #971-R4-merge

## VERDETTO: APPROVATO CON RISERVE

Review #971-R4-merge (il #965 era già usato da #965-CRM e #965-CN: preso il primo numero libero in tutta la memoria). Merge in corso di origin/main 6486c86c (#466 CRM, deal per broker) in `claude/backup-gas-regole` (PR #470), HEAD eaa8e810, base 9fa54d9e. Sha256 del diff staged: 1cea59e5 contro HEAD (16 file, +1688/−32) e 40f8cb47 contro main (8 file, +474/−610), ricalcolati dopo i test e invariati.

Ho letto CLAUDE.md §5/§8/§10, `reports/stato_progetto.md` (tutto, perché è sotto review) e le lezioni sui merge di `memoria_revisore.md`. Ho applicato quelle del #963-R4-merge (Mac), del #970 (controllo per numero di PR) e di R-924CRM-1 (bot sull'head finale).

**Controllo a tre vie per blob**
1. File solo di main — .gitignore, i 7 `modules/crm/*`, `modules/crm/web/app.js`, `tests/test_unit_crm.py`, `reports/crm/decisioni.md`, `reports/crm/guida.md`, roadmap, bacheca: tutti = blob di main.
2. File del ramo — `modules/backup/cifrato.py` (803b0ff0), `tests/test_unit_backup_cifrato.py` (81559371), `reports/setup_backup_cifrato.md` (569d7a4d): = HEAD.
3. Log di sessione — `handoff.md`, `ultimo_report.md`, `diff_sessione.md`: = HEAD.
4. Memoria: indice = «main + le righe aggiunte dal ramo in coda» (cmp esatto). Main inserisce righe in mezzo, non solo in coda, ma nessuna riga della base si perde.
5. Marcatori di conflitto: 0, sia nel diff sia nell'indice.
6. Stato coerente con la risoluzione descritta:
   - intestazione 6486c86c / 12-12 e «Ultimo aggiornamento» del 12-12;
   - #466 tra le mergiate e tolta dalle aperte;
   - la riga R-948R6M-2 del ramo sostituisce quella di main;
   - blocco #470 (S470-1/3/4, R-962R4-1/2);
   - bot #465 V-2/V-3 senza la sotto-riga della #467, che main ha già;
   - presenti R-968MC-1, #467, #464 e CRM #466 di main.
   Controllo per numero di PR, sezione per sezione, su base, HEAD e main: l'unica cosa persa è l'elenco delle review (#961–#970) nella riga «aperta» della #466, che non sono riserve.

**Elementi esaminati**
- `.gitignore:79` — regola `deal*.json` portata da main. Rischio: che tocchi il backup cifrato. FILE_SALVATI è un elenco per nome e nessuno corrisponde; `gas_regole.md` resta ignorato (`.gitignore:82`, verificato con check-ignore). **ok**
- `modules/backup/cifrato.py:58` — FILE_SALVATI del ramo (blob di HEAD). Rischio: un file nuovo della #466 da salvare. La #466 non aggiunge file: i deal stanno nel DB del CRM (`modules/crm/store.py:41`, `.gas_memory_crm.db`, tabella a `modules/crm/store.py:279`), che R4 non salva perché ha già la sua copia cifrata giornaliera. `cifrato.py` importa solo la libreria standard. **ok**, nessuna interazione.
- `modules/crm/__main__.py:468` e `modules/crm/analisi.py:455` — `descrivi_deal` e `vista_broker`, oggetto di V-2/V-3 del bot sull'head finale della #466. Rischio: riserve perse col cambio dei log. Esito: R-971R4M-1.
- `tests/test_unit_backup_cifrato.py:929` — test della chmod fallita, invariato. **ok**
- Suite sull'indice esportato (checkout-index nello scratchpad):
  - `HF_HUB_OFFLINE=1 python tests/test_unit_kernel.py`: 1353 PASS, 0 FAIL, rc 0 — uguale al #963; `test_unit_kernel.py` non cambia in nessuno dei tre lati;
  - pytest: backup 65 passed, CRM 241 passed (306 in tutto).

**Bot sulle PR arrivate (lezione R-924CRM-1)**

La #466 è mergiata sull'head 9021d848 (API). Check `verifica-bot` success, verdetto APPROVATO CON RISERVE, nessuna ALTA o MEDIA.
- V-1 BASSA (CI non finita quando il bot ha letto): superata, unit-suite success su 9021d848 (API, 16:50:43).
- V-2 COSMETICA: la docstring di `descrivi_deal` dice «stessa forma», ma `descriviDeal` in app.js scrive «deposito min.», « · » e «USD». **Manca** nello stato.
- V-3 COSMETICA: `vista_broker` conta i clienti «perso» con un periodo aperto. **Manca** nello stato.

**Riserve** (tutte sullo stato, nessuna sul codice)
- R-971R4M-1 BASSA: lo stato non ha V-2 e V-3 del bot sull'head finale della #466, e tiene tre frasi da «#466 aperta»:
  - la riga CRM a `reports/stato_progetto.md:42` («nella PR #466 (aperta…»);
  - `reports/stato_progetto.md:140` («Dopo il merge della #466»);
  - il prossimo passo 6 a `reports/stato_progetto.md:164` («merge della #466»).
  La PR #471 aperta dalla chat CRM («Stato: #466 mergiata, verdetto finale del bot nelle riserve», solo documenti) corregge proprio queste righe, aggiunge la voce del bot su 9021d848 e corregge il punto della #467. Consiglio: adottare qui i suoi hunk dello stato, così #470 e #471 non si contendono le stesse righe; in alternativa riconciliare al merge della seconda.
- R-971R4M-2 BASSA: «PR aperte» non elenca #471 e #472, aperte su GitHub (`gh api …/pulls?state=open` del 12-12: #472, #471, #470, #469, #468, #413). Sono nate dopo 6486c86c, quindi main non poteva averle.
- COSMETICA: `reports/stato_progetto.md:34`, la riga della #467 finisce con «.» ma sotto c'è ancora la #466.

**Non verificato**
- Il comportamento sul Mac (riavvio del CRM con `installa.sh` dopo la #466, copia cifrata del DB CRM con le tabelle nuove): qui non si può riprodurre.
- Mutanti sul codice CRM: non rifatti. Il codice è il blob di main già revisionato in #961–#970-CRM e il merge non lo cambia.
- Commenti della verifica esterna #466 oltre 8b360d64: non letti. Per l'handoff di main le sue V-1/V-2 sono superate o «per regola».

**Memoria**

In coda a `/home/user/Gas/.claude/agents/memoria_revisore.md`, solo nel working tree (niente commit, niente `git add`): la riga contatore `#971-R4-merge — 2026-12-12 — APPROVATO CON RISERVE — …` e una lezione datata 2026-12-12. La lezione dice: al merge di main subito dopo una PR, cercare una PR di follow-up dello stato e adottarne le righe.

### Review #975-R4-merge

## VERDETTO: APPROVATO CON RISERVE

Review #975-R4-merge. Merge in corso di origin/main 8a107ed3 nel ramo `claude/backup-gas-regole` (PR #470, HEAD 4bbd30c8, base 6486c86c). Main porta la #474 (bot Telegram, avvisi di rete) e la #473 (prompt del bot). Sha256 dei diff staged: 9310a41b contro HEAD, 699bfeae contro main.

**Letture:** CLAUDE.md §5 (dal promemoria di sistema), tutto `reports/stato_progetto.md`, e le lezioni della memoria su merge e stato (R-924CRM-1 e successive, 2026-12-02, 2026-12-10/11/12).

**Controllo a tre vie per blob**
- File solo di main, tutti = MAIN: `modules/telegram/bot.py` 3a7f83c6, `tests/test_unit_telegram_voce.py`, `.github/workflows/verifica-bot.yml`, `tests/test_unit_verifica_bot.py`, `tests/dati_verifica_bot/verdetto_466_8b360d64.txt`, roadmap, bacheca.
- File del ramo, tutti = HEAD: `modules/backup/cifrato.py` 803b0ff0, `tests/test_unit_backup_cifrato.py` 81559371, `reports/setup_backup_cifrato.md`.
- Log di sessione: = HEAD.
- Indice pulito: `git ls-files -u` vuoto, nessun marcatore, `--check` pulito.
- Memoria: l'indice è il merge a tre vie, con la parte di main prima della coda del ramo. 2270 righe = HEAD + main − base. I 3 doppioni vengono dalla base e non cambiano.

**Elementi esaminati**
- `modules/backup/cifrato.py:164` — `_copia_facoltativo` (copia e chmod 0600 nello stesso try). Rischio: alterato dal merge, o interazione con main. Blob = HEAD; cifrato.py importa solo la libreria standard. **ok**
- `modules/backup/cifrato.py:58` — `FILE_SALVATI` con `gas_regole.md`. Rischio: interazione con la #474. bot.py non nomina né importa il backup. **ok**
- `tests/test_unit_backup_cifrato.py:929` — test della chmod fallita sul facoltativo. Rischio: test rotti dal merge. 65/65 sull'indice esportato. **ok**
- Contesto `modules/telegram/bot.py:105` — `_FiltroRete` tace solo le ripetizioni di `getUpdates`; `_rete_tornata()` è chiamata a `modules/telegram/bot.py:668`, dopo la risposta ok. Blob = main, nessuna interazione col ramo. **ok**
- Contesto `tests/test_unit_telegram_voce.py:700` — il test del giro controlla solo il testo del sorgente (`inspect.getsource`): confermata la V-1 del bot sulla #474. → riserva R-975R4M-1.
- `reports/stato_progetto.md:107` — dice «chiusa dopo» la V-1 del bot su abc750ad, ma `reports/setup_backup_cifrato.md:43` e `reports/setup_backup_cifrato.md:59` elencano ancora solo tre file. → riserva R-975R4M-2.

**Stato: i punti chiesti ci sono tutti**
- Intestazione «Su main (8a107ed3, 14 dicembre)» e «Ultimo aggiornamento» del 14-12.
- #474 (b3bb7b13) e #473 (8a107ed3) fra le mergiate.
- «PR aperte» uguale a GitHub (API REST, 14-12): #472, #471, #470, #469, #468, #413.
- La cosmetica #967 della #474 è nelle riserve (`reports/stato_progetto.md:124`).
- #474 in «Subito, una volta».
- Riserve del ramo: #470, S470-1/3/4, R-962R4-1/2, V-2 del bot su abc750ad.

Nel controllo sezione per sezione, per numero di PR, si perdono solo i numeri delle review che stavano nella riga «aperta» della #466, già accettati al #971.

**Suite sull'indice esportato** (checkout-index in una cartella a parte)
- Kernel: 1353 PASS, 0 FAIL, rc 0.
- pytest: backup 65 + voce Telegram 80 + bot 877 = 1022 passed.
- CI via API: verde su 35314194 (#474), d14180ae (#473) e 4bbd30c8 (#470).

**Verdetti del bot e della verifica esterna sugli head finali**

| PR | Finding | Nello stato |
|---|---|---|
| #474, bot su 35314194 (success, CON RISERVE) | V-1 BASSA: il test del giro controlla solo il sorgente | **manca** |
| | V-2 BASSA: `_avvisi_rete` è globale e lo azzera solo la fixture `rete`, quindi conta l'ordine dei test | **manca** |
| | V-3 COSMETICA: 1353 contro 1359 della CI | **manca** |
| #474, verifica esterna su 35314194 (commento 7663536854) | V-1 BASSA: §6 dell'handoff | superata (i log della #474 sono stati sostituiti) |
| | V-2 COSMETICA: al tetto di 50 voci `clear()` azzera anche i conteggi dei taciuti | **manca** |
| | V-3 COSMETICA: filtro senza try | presente (`reports/stato_progetto.md:124`) |
| | V-4 COSMETICA: vengono taciuti anche i timeout del long-poll | **manca** |
| #473, bot su d14180ae (neutral, CON RISERVE) | V-1 BASSA: log non riallineati, #474 fra le aperte | superata da questo merge |
| | V-2 BASSA: incentivo a tacere i finding minori | presente (= V-2 della verifica esterna su 558e1d85, `reports/stato_progetto.md:125`) |
| #470, bot su 4bbd30c8 (success, CON RISERVE) | V-1 BASSA: la chiusura della V-1 su abc750ad è parziale | **manca** (lo stato la dà per chiusa) |
| | V-2 BASSA: CI non ancora finita quando ha letto | superata (CI success, run 48912888779) |

**Riserve**
- **R-975R4M-1 BASSA (stato)** — quarta recidiva di R-924CRM-1. Mancano nello stato:
  - V-1 e V-2 BASSE e V-3 COSMETICA del bot sulla #474;
  - V-2 e V-4 COSMETICHE della verifica esterna #474.

  Non sono nemmeno nella roadmap (riga §5.5: «Resta: registro che cresce, rotazione»), nessuna PR di follow-up le porta, e l'handoff della #474 è stato sostituito da quello della #470: se non le scrivi tu, si perdono. Fix: aggiungerle alla riga «Bot Telegram, avvisi di rete (#474, mergiata)».
- **R-975R4M-2 BASSA (stato e guida del ramo)** — la V-1 del bot su 4bbd30c8 è vera: le righe 43 e 59 della guida elencano solo `.gas_memory.db`, `.env` e `.gas_history.json`. Fix: in quelle due righe aggiungere «e gas_regole.md, se hai le regole fisse», oppure scrivere nello stato che la V-1 su abc750ad è chiusa solo in parte.
- **COSMETICA** — nel «Da fare sul Mac», la parentesi «merge del 10-11 dicembre, controllati su GitHub l'11-12» contiene ora anche la #474, mergiata il 14-12.

Le due BASSE si sistemano con un commit di soli reports/, dopo il merge e fuori dal perimetro di review. Se invece entrano nell'indice prima del marcatore, l'impronta 9310a41b cambia e serve un nuovo giro del revisore sul delta.

**Rischi esclusi**
- CI su main 8a107ed3: ancora in corso quando ho letto.
- Comportamento del bot Telegram vero con la rete staccata sul Mac: non riproducibile qui.
- Effetto reale del prompt della #473 sul modello del bot: solo a un giro vero.
- Mutanti delle review #965–#967-RETE e #972–#974-BOT: non rifatti, perché i blob sono identici a quelli rivisti.

**Memoria**

Riga #975-R4-merge in coda a `/home/user/Gas/.claude/agents/memoria_revisore.md`, solo nel working tree: non in staging, non committata. Nessuna lezione nuova.

## §5 DELTA TEST DEL MOTORE

Dopo il merge di main 8a107ed3 (#474, #473), sull'indice del merge (review #975-R4-merge): kernel `1353 PASS, 0 FAIL`; backup cifrato + voce Telegram + bot `1022 passed`.

Dopo il merge di main 6486c86c (#466), sull'indice del merge (review #971-R4-merge): kernel `1353 PASS, 0 FAIL`; backup cifrato `65 passed`, CRM `241 passed`.

Dopo il merge di main 9fa54d9e (#467 porta 14 test del kernel), sull'indice del merge (review #963-R4-merge): kernel `1353 PASS, 0 FAIL`, backup cifrato `65 passed`.

Suite del kernel (`python tests/test_unit_kernel.py`, con `HF_HUB_OFFLINE=1` perché nel container il download del modello di embedding si blocca): main d9816b6a e ramo uguali, perché il kernel non è toccato. Blocco reale sul ramo:

```
=== RIEPILOGO: 1339 PASS, 0 FAIL ===
```

- `python -m pytest -q tests/test_unit_notte.py` (usa la cronologia e il backup notturno): `279 passed`.

- `python -m pytest -q tests/test_unit_backup_cifrato.py`: main d9816b6a 59 passed → 55c08804 `63 passed` (+4) → f5f72c9e `64 passed` (+1, `test_solo_regole_fisse_non_fanno_un_backup`) → 08dcd267 `65 passed` (+1, `test_regole_fisse_chmod_fallita_non_fa_perdere_il_resto`).
- Mutanti uccisi:
  - tolto da `FILE_SALVATI`: 2 FAIL;
  - senza il salto dei facoltativi: 2 FAIL;
  - senza il try: 1 FAIL;
  - senza `dest.unlink()`: 1 FAIL;
  - di nuovo `if not salvati:` al posto del controllo sui soli facoltativi: 1 FAIL;
  - chmod del facoltativo fuori dal try: 1 FAIL.

Nessun FAIL fuori scope.

## §6 STATO CI

Output reale (`gh api repos/Gasss23/Gas/actions/runs?branch=claude/backup-gas-regole`) alla scrittura dell'handoff, dopo il riallineamento a main 8a107ed3:

```
48912889135	verifica-bot	pull_request_target	4bbd30c8	completed	success
48912888779	CI	push	4bbd30c8	completed	success
48910225406	CI	push	abc750ad	completed	success
48910225622	verifica-bot	pull_request_target	abc750ad	completed	success
```

Mappatura commit → run:
- 4bbd30c8 e i commit prima: le run elencate sopra e nei giri prima. Su 4bbd30c8 il bot dà APPROVATO CON RISERVE (V-1 BASSA chiusa in questo fine task) e la CI è success.
- a3a79674 (merge di main 8a107ed3) e il commit di fine task sono stati pushati insieme: alla scrittura dell'handoff la run non è ancora disponibile.

## §7 RISERVE APERTE

- Merge con main 8a107ed3 (#975-R4-merge):
  - R-975R4M-1 (verdetti finali della #474 mancanti nello stato): chiusa in questo fine task, nella riga «Bot Telegram, avvisi di rete (#474, mergiata)».
  - R-975R4M-2 (la guida elencava ancora tre file nella risposta attesa e nella prova di apertura): chiusa in questo fine task.
  - COSMETICA della parentesi «merge del 10-11 dicembre»: chiusa («10-14 dicembre»).
- Bot su 4bbd30c8: V-1 BASSA (chiusura parziale della V-1 su abc750ad) chiusa con R-975R4M-2; V-2 BASSA (CI non finita) superata, la CI è success.

- Bot su abc750ad, APPROVATO CON RISERVE:
  - V-1 BASSA: la guida del ripristino sullo stesso Mac diceva «i tre file». Chiusa in questo fine task: ora dice anche `gas_regole.md`.
  - V-2 COSMETICA: la docstring di `backup_cifrato_cmd` non cita le regole. È nello stato.

- Merge con main 6486c86c (#971-R4-merge):
  - R-971R4M-1: chiusa in questo fine task. Le righe dello stato su #466 sono quelle della PR #471 della chat CRM: #466 mergiata, bot su 9021d848 con V-2/V-3 COSMETICHE.
  - R-971R4M-2: chiusa in questo fine task, #471 e #472 tra le aperte.
  - La COSMETICA (riga della #467 che finiva con «.») è chiusa dalle stesse righe della #471.

- Terza verifica esterna su bbdd529e: APPROVATO CON RISERVE (https://github.com/Gasss23/Gas/pull/470#issuecomment-7627170832).
  - V-1 MEDIA (PR in conflitto con main 9fa54d9e): chiusa dal merge 4bf854a9.
  - V-2 BASSA (collegamento seguito) = S470-1; V-3 BASSA = S470-3 e S470-4: già nello stato.
  - V-4 COSMETICA: §6 con le run di commit vecchi (per costruzione), docstring di `backup_cifrato_cmd` (già dichiarata).
- Merge con main 9fa54d9e (#963-R4-merge): R-963R4M-1 e R-963R4M-2 portate nello stato in questo fine task.

- Secondo passaggio di sicurezza di M1 (11-12): OK con 4 BASSE.
  - La 2 (chmod fuori dal try) è chiusa in 08dcd267 (#962-R4).
  - S470-1 BASSA: un collegamento su `gas_regole.md` viene seguito. Aperta, nello stato.
  - S470-3 BASSA: il ripristino accetta un'immagine con le sole regole. Aperta, nello stato.
  - S470-4 BASSA: «non leggibile» finisce sotto «mancavano». Aperta, nello stato.
- R-962R4-1 COSMETICA (chmod e unlink falliti insieme: il file finisce nell'immagine col messaggio «non leggibile») e R-962R4-2 COSMETICA (un facoltativo `.db` futuro): aperte, nello stato.
- Seconda verifica esterna su 4e5a42ce: APPROVATO CON RISERVE (https://github.com/Gasss23/Gas/pull/470#issuecomment-7627023479). Solo BASSE e COSMETICHE già dichiarate; base d9816b6a contro la base reale 4e741caf (main avanzato con la #465, nessun file in comune).

- Verifica esterna su 43d7010d: APPROVATO CON RISERVE (https://github.com/Gasss23/Gas/pull/470#issuecomment-7626902198).
  - V-1 BASSA (le sole regole facevano un backup con esito OK): chiusa in f5f72c9e (#961-R4).
  - V-2 COSMETICA: la docstring di `backup_cifrato_cmd` non cita le regole. È la stessa cosmetica già sotto.
  - V-3 COSMETICA: un errore di lettura delle regole si vede solo nel messaggio, con esito OK. È voluto (fail-safe); il doctor non guarda dentro l'immagine (R-944R6-3).

- R-958R4-1 BASSA (file facoltativo illeggibile faceva fallire tutto il backup): chiusa prima del commit (#959-R4).
- R-959R4-1 BASSA (test non provava la rimozione del file a metà): chiusa prima del commit (#960-R4).
- Note del #958-R4, non riserve:
  - una cartella al posto del file viene saltata in silenzio; il doctor ha già la sua voce, R-944R6-3;
  - un collegamento viene seguito al salvataggio, come per `.env`, e l'immagine resta cifrata.
- COSMETICA ancora aperta: la docstring di `backup_cifrato_cmd` (`gas.py:7185`, «memoria, .env e cronologia») non cita le regole. Lasciata per non portare `gas.py` nel diff; si sistema la prossima volta che si tocca quel punto.
- R-948R6M-2: si chiude al merge di questa PR (`reports/stato_progetto.md`).

# HANDOFF — Dossier di fine sessione

**Sessione:** 2026-12-10 — R4: backup cifrato su iCloud Drive (sotto-chat di M1). Ramo `claude/r4-backup-cifrato` da main 7c5b2700.

---

## §0 DECISIONI UMANE RICHIESTE

1. Merge della PR #452 (https://github.com/Gasss23/Gas/pull/452). Numero e URL presi dalla risposta JSON di `gh api -X POST repos/Gasss23/Gas/pulls`, perché GraphQL non è disponibile in questa sessione. Il merge lo fa M1, secondo la regola di CLAUDE.md §10. È una fetta di sicurezza: c'è anche il secondo passaggio nella chat claude.ai.
2. Sul Mac, una volta, con la guida `reports/setup_backup_cifrato.md`:
   - scegliere una password solo ASCII, diversa dalle altre;
   - salvarla nel gestore e nel Portachiavi;
   - fare il primo `python gas.py backup cifrato`;
   - fare la prova obbligatoria: doppio clic sul `.dmg` con la password presa dal gestore.
3. Il timer resta spento. Si accende solo se l'operatore lo decide: l'esempio di LaunchAgent nella guida non è installato.

---

## §1 SCOPE & ESITO FETTE

- **Fetta 1 — Backup cifrato** (`modules/backup/cifrato.py`, `gas.py backup cifrato`): `FATTA`.
  - Cosa salva: memoria (copia coerente con l'API di SQLite), `.env` e cronologia, in un'immagine `hdiutil` AES-256 su iCloud Drive (o `GAS_BACKUP_CIFRATO_DIR`). Tiene le ultime 14 copie, con una rotazione che segue la regola del CRM. Rifiuta le password non ASCII.
  - Password: la legge dal Portachiavi (`security`, servizio `gas-backup-cifrato`) e la passa solo su stdin.
  - Il comando di copia esterna di giugno (`backup_offsite` / `gas backup`) non cifra: l'ho riusato come modello (copia del DB con l'API di backup di SQLite, rotazione per nome) ed è rimasto com'era.
- **Fetta 2 — Ripristino** (`gas.py backup ripristina IMMAGINE [CARTELLA]`): `FATTA`. Apre l'immagine in sola lettura e copia i file in una cartella nuova, mai sopra i file vivi.
- **Fetta 3 — Test offline**: `FATTA`. `tests/test_unit_backup_cifrato.py` ha 24 test, con `security` e `hdiutil` finti. In CI c'è un passo nuovo.
- **Fetta 4 — Istruzioni per l'operatore** (`reports/setup_backup_cifrato.md`): `FATTA`. Il timer è documentato come spento.
- **Fetta 6 — Riserve del bot e della verifica esterna della PR #452** (chiesta da M1): `FATTA` in `9e77e4bf`, review #932-R4 APPROVATO.
  - Password non ASCII rifiutata dal codice, anche nella forma esadecimale di `security -w` (bot V-1, ve V-2).
  - Test sul margine «+1 giorno» (R-931R4-1, ve V-1).
  - Radice di default = cartella di gas.py; ripristino di default nella cartella Inizio (bot V-3).
  - Provvisori `.tmp` tolti al giro dopo (bot V-2).
- **Fetta 5 — Prova su un Mac vero**: `DEFERITA — qui non c'è macOS`. La fa l'operatore con la «Prova obbligatoria» della guida.

---

## §2 GIT DIFF --STAT (sessione)

```
 .claude/agents/memoria_revisore.md |   8 ++++++++
 .github/workflows/ci.yml           |   7 +++++++
 gas.py                             |  30 ++++++++++++++++++++++++++++++
 modules/backup/__init__.py         |   3 +++
 modules/backup/cifrato.py          | 284 ++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++
 reports/diff_sessione.md           |  16 ++++++++--------
 reports/handoff.md                 |  n/d
 reports/roadmap.md                 |   2 +-
 reports/setup_backup_cifrato.md    | 108 ++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++
 reports/stato_progetto.md          |   3 +++
 reports/ultimo_report.md           |  35 ++++++++++++++++++++++-------------
 tests/test_unit_backup_cifrato.py  | 333 +++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++
```

NB: regola «n/d»: il conteggio di `reports/handoff.md` non si può misurare mentre il file si sta scrivendo. Per questo la sua riga dice `n/d` e la riga del totale è tolta. Gli altri conteggi vengono da `git -c core.quotePath=false diff --cached --stat=400 7c5b270090bafb307b1f85891a9dc59e45c84438`, lanciato coi report in stage.

## §3 GIT LOG --ONELINE (sessione)

```
9e77e4bf fix(backup): riserve bot e verifica esterna #452 — password non ASCII rifiutata, margine testato, radice di gas.py, provvisori tolti
453f92e8 chore(revisore): memoria review #932 — APPROVATO
4e7ebde9 docs(fine-task): report di fine task della R4 backup cifrato (PR #452)
c75795d0 fix(backup): riserve #930-R4 — rotazione come il CRM, copia bloccata non ferma le altre, test sul keep di default
855f4d5c chore(revisore): memoria review #931 — APPROVATO CON RISERVE
4d5e5c02 fix(backup): riserve #929-R4 — rotazione non cancella la copia nuova, provvisorio rimosso, guida
fe7dd7cc chore(revisore): memoria review #930 — APPROVATO CON RISERVE
09e7719a R4: backup cifrato su iCloud Drive (gas backup cifrato / ripristina, hdiutil AES-256, password dal Portachiavi, timer spento); review #929-R4 APPROVATO CON RISERVE
e605ad06 chore(revisore): memoria review #929 — APPROVATO CON RISERVE
```

NB: il commit di fine-task che contiene questo file non compare in questo log, per costruzione.

## §4 VERDETTO DEL REVISORE (per commit motore)

Quattro verdetti, incollati integrali (`.claude/agents/revisore.md`), uno per commit del motore: `09e7719a` (#929-R4), `4d5e5c02` (#930-R4), `c75795d0` (#931-R4), `9e77e4bf` (#932-R4).

### Review #929-R4 (commit 09e7719a)

## VERDETTO: APPROVATO CON RISERVE

Review #929-R4, fetta di sicurezza R4: backup cifrato. Ramo `claude/r4-backup-cifrato` sopra 7c5b2700, diff staged di 7 file (+544/−1). Lo sha256 del diff staged è 6af40e97…8a85 ed è rimasto uguale dopo le prove (il file di lavoro coincide con lo staged).

Letture obbligatorie fatte: CLAUDE.md (§5, §8, §9 e §10), reports/stato_progetto.md e la memoria del revisore. Ho applicato le lezioni del 2026-11-24 (rotazione per nome-data con orologio sbagliato) e del 2026-11-25 (password riusata tra file cifrati).

**Prove eseguite da me**
- tests/test_unit_backup_cifrato.py: 12 passed.
- tests/test_unit_kernel.py: 1225 PASS, 0 FAIL. Il round-trip del §7 è rieseguito.
- 9 mutanti: 8 uccisi. Resta vivo solo «niente chmod 0600 sui file dello staging», che però è già coperto dalla cartella 0700.
- CLI vera su Linux: `backup cifrato`, `ripristina` e uso sbagliato danno tutti exit 1, senza creare cartelle né copie in chiaro.
- Sonde nello scratchpad, in /tmp/claude-0/s/783638956785/scratchpad/r929/sonda.py.

**Elementi del diff esaminati**
- `modules/backup/cifrato.py:149`. Cosa fa: `hdiutil create -encryption AES-256 -stdinpass -srcfolder dati -format UDZO`, con la password su stdin chiusa da NUL. Rischi esaminati: password negli argomenti, terminatore, file nella radice del volume. Secondo `man hdiutil`, `-stdinpass` «legge una passphrase terminata da NUL». `-srcfolder` copia il CONTENUTO della cartella, file nascosti compresi, nella radice del volume, quindi il ripristino su `punto/nome` è coerente. Il mutante «senza NUL» è ucciso. Esito: ok, ma non provato su un Mac.
- `modules/backup/cifrato.py:82`. Cosa fa: `security find-generic-password -a <utente> -s gas-backup-cifrato -w`, con stdout catturato e mai loggato. Rischio esaminato: forma della password letta. Esito: riserva R-929R4-1, sotto.
- `modules/backup/cifrato.py:108`. Cosa fa: copia del DB con l'API di backup di SQLite da un URI `mode=ro`. Rischi esaminati:
  - un percorso con caratteri speciali. Sonda con «Gas 100% #1 ?x»: ok, perché `as_uri` codifica.
  - un DB rovinato: dà DatabaseError, gestito, e il backup intero fallisce dicendolo.
  - la modalità WAL: la memoria non la usa (contesto `modules/memory/store.py:6`).

  Esito: ok.
- `modules/backup/cifrato.py:166`. Cosa fa: il finally cancella la cartella di lavoro. Rischio esaminato: copie in chiaro che restano. Il mutante è ucciso (5 test falliti). Esito: ok. Nota cosmetica sotto.
- `modules/backup/cifrato.py:187`. Cosa fa: `attach -readonly -nobrowse -noautoopen -stdinpass -mountpoint <mkdtemp>`, e il punto di montaggio esiste già, come chiede `-mountpoint`. Rischio esaminato: cancellare dentro un'immagine montata. Il controllo `staccata` a `modules/backup/cifrato.py:215` regge, e il mutante è ucciso. Se scade il tempo durante l'attach, `montata` resta False e si cancella un volume forse montato, ma `-readonly` impedisce di cancellare qualcosa. Esito: ok.
- `modules/backup/cifrato.py:119`. Cosa fa: la rotazione per nome. Rischio esaminato: un orologio sbagliato. Esito: riserva R-929R4-2.
- `gas.py:6801` e `gas.py:7536`. Cosa fanno: `backup_cifrato_cmd` e il dispatcher, che devia solo `cifrato` e `ripristina`; `gas backup` resta invariato. Rischio esaminato: che il modello possa arrivarci. Esito: ok.
  - Il comando è solo da terminale: in tools_schema non c'è nessun «backup» (c'è un test).
  - `run_command` non è offerto al modello: l'allowlist è vuota (contesto `gas.py:2703`).
  - La radice è la cartella corrente, come in `backup_cmd` (contesto `gas.py:6767`). La guida fa `cd ~/Gas` e il plist d'esempio imposta WorkingDirectory.
- `.github/workflows/ci.yml:259`. Cosa fa: aggiunge un solo passo, con `if: always()`, pipefail e tee, senza `paths-ignore`. Esito: ok.
- `tests/test_unit_backup_cifrato.py:85` e `tests/test_unit_backup_cifrato.py:189`. Cosa fanno: fissano il NUL su stdin e il «detach fallito → niente cancellazione». Esito: ok.

**Riserve**
- **R-929R4-1 MEDIA**: da chiudere in questa PR prima del merge; basta correggere la guida, che sta fuori dal perimetro. Due problemi:
  - La prova di ripristino consigliata (`reports/setup_backup_cifrato.md:52`) usa `gas backup ripristina`, che rilegge la password dal Portachiavi. Così non prova la password salvata nel gestore, che è l'unica che resta se il Mac va perso: un elemento creato con `security add-generic-password` finisce nel Portachiavi di login, che non si sincronizza.
  - Dal sorgente pubblico di `security` (keychain_find.c; non provato qui), con `-w`, se un solo byte della password non è stampabile (è, à, ù, €, °, § sulla tastiera italiana, oppure un tab) la stampa in ESADECIMALE. hdiutil cifrerebbe quindi con l'esadecimale: `gas backup ripristina` funziona, ma il doppio clic su un Mac nuovo con la password vera fallisce. Il controllo dei 12 caratteri non se ne accorge, perché l'esadecimale è lungo il doppio.

  Correzioni nella guida:
  1. Password di soli caratteri ASCII, senza accenti né €.
  2. Subito dopo il primo backup, aprire l'immagine con doppio clic nel Finder, incollando la password presa DAL GESTORE.
  3. Una sezione breve «Mac perso: come ripristinare».
- **R-929R4-2 BASSA**: `modules/backup/cifrato.py:119` non protegge la copia appena fatta. Se nella cartella ci sono almeno `keep` copie con una data futura nel nome, la rotazione cancella proprio la nuova e la CLI stampa comunque [OK] con un percorso che non esiste più. Sonda: con keep=1 basta una copia «2099»; con keep=14 ne servono 14. Correzione: escludere `finale` dalla rotazione, oppure controllare `finale.exists()` dopo.
- **R-929R4-3 BASSA**: due errori a copia già riuscita.
  - Se la rotazione fallisce dopo la copia (iterdir dà PermissionError), il comando dice «non riuscito» ma la copia c'è (sonda 2).
  - Se `os.replace` o la copia falliscono, in iCloud resta `.gas-….dmg.tmp-PID`: è cifrato, ma la regex della rotazione non lo vede e non viene mai tolto (sonda 3).

  Correzione: mettere `_ruota` in un try suo, che logga solo un avviso, e cancellare il file provvisorio nell'except.
- **R-929R4-4 BASSA**: la guida non chiede una password propria, diversa dalle altre. Se fosse uguale a `GAS_CRM_SCHEDA_PASSWORD`, la copia col KDF più debole abbasserebbe il costo dell'attacco offline anche dell'immagine (lezione del 2026-11-25).

**Note cosmetiche**
- `reports/setup_backup_cifrato.md:81` dice «poi si cancella». Dopo un kill -9 o un blackout i file in chiaro restano in $TMPDIR (/var/folders, privata dell'utente, esclusa da Time Machine) finché macOS non la pulisce: aggiungere «salvo un'interruzione brusca».
- Se il detach fallisce, la CLI stampa [OK] e l'avviso «ancora montata» finisce solo nel log.
- Due backup nello stesso secondo si sovrascrivono (sonda 4), senza danni.
- «Consenti sempre» (`reports/setup_backup_cifrato.md:43`) probabilmente non comparirà, perché `security` è già nell'ACL della voce che ha creato.

**Cosa NON ho verificato**
- Il comportamento reale su macOS di `hdiutil` (create con `-srcfolder` più `-encryption`, `-mountpoint` in /var/folders da utente normale, eventuali immagini intermedie in chiaro durante create) e la stampa esadecimale di `security -w`: qui non c'è un Mac, e ho ragionato su man page e sorgente pubblico.
- Il comportamento di iCloud Drive (file nascosti o `.tmp`, file scaricati solo su richiesta, cestino di 30 giorni): non riproducibile qui.
- La robustezza del KDF delle immagini cifrate di hdiutil.

**Memoria del revisore**: riga #929-R4 e una lezione nuova aggiunte in /home/user/Gas/.claude/agents/memoria_revisore.md, committate da sole con `scripts/commit_memoria_revisore.sh` (commit e605ad06). Lo staging del diff sotto review è intatto, con lo stesso sha256.

### Review #930-R4 (commit 4d5e5c02)

## VERDETTO: APPROVATO CON RISERVE

Review #930-R4: secondo giro sulla R4 (backup cifrato). Diff staged del ramo `claude/r4-backup-cifrato` sopra 09e7719a: 3 file, +74/−16, sha256 del diff f90edcc7. L'impronta non è cambiata dopo i mutanti né dopo il commit della memoria. Ho fatto le tre letture obbligatorie: CLAUDE.md, reports/stato_progetto.md e la mia memoria, in particolare le lezioni del 2026-11-24 sulla rotazione per nome e data e quella del 2026-12-04 sul confronto parola per parola della guida.

Sul codice esportato dall'indice ho rieseguito i test: tests/test_unit_backup_cifrato.py 14 passed, tests/test_unit_kernel.py 1225 PASS 0 FAIL. Il working tree coincide con l'indice. Dei 7 mutanti, 6 vengono uccisi: senza il filtro della copia nuova, keep−1 cambiato in keep, keep−1 cambiato in keep−2, try di `_ruota` tolto, unlink del provvisorio tolto, raise tolto. Ne resta vivo 1: «senza max(0)».

### Riserve #929 chiuse
- `modules/backup/cifrato.py:125` — la copia nuova viene esclusa dalle «altre» e conta in `keep`. Rischio esaminato: che la copia appena fatta venga cancellata quando ci sono copie dal nome nel futuro o quando l'orologio va indietro. Sonde: con la copia nuova nel 2020 e keep=2 restano la nuova e la più recente vera. Due backup nello stesso secondo non vengono contati due volte. Con la cartella sparita non esce nessuna eccezione. Esito: ok, **R-929R4-2 chiusa**.
- `modules/backup/cifrato.py:160` — copia, chmod e os.replace stanno in un try: se falliscono, il provvisorio si cancella e l'errore risale al `except Exception` esterno. `_ruota` ora non solleva mai. Rischio esaminato: un .tmp che resta su iCloud, oppure un errore dell'unlink stesso. Un errore dell'unlink viene comunque preso dal try esterno, quindi niente crash (§9). Esito: ok, **R-929R4-3 chiusa**.
- `reports/setup_backup_cifrato.md:19` — la password deve essere solo ASCII (vieta è, à, ù, €, °, §), diversa dalle altre password di Gas, e la guida dice che la voce del Portachiavi resta solo su quel Mac. Confronto parola per parola col testo vecchio: «almeno 12, meglio 20» e «salvala prima nel gestore» ci sono ancora, non si è perso nulla. Esito: ok, **R-929R4-1 (parte password) e R-929R4-4 chiuse**.
- `reports/setup_backup_cifrato.md:52` — «Prova obbligatoria»: doppio clic sul .dmg, password incollata dal gestore, senza «Ricorda la password», con l'indicazione dei file nascosti (Cmd+Maiusc+punto). Rischio esaminato: che la prova rilegga la password dal Portachiavi. Non succede, perché `hdiutil -stdinpass` non salva nulla nel Portachiavi. Insieme a `reports/setup_backup_cifrato.md:74` (Mac nuovo) e `reports/setup_backup_cifrato.md:105` (interruzione brusca) chiude **R-929R4-1**.

### Riserve nuove (tutte BASSE)
- **R-930R4-1 BASSA (passo indietro rispetto a 09e7719a)**, `modules/backup/cifrato.py:123`. Il try è stato spostato da dentro il ciclo a fuori: ora la prima copia vecchia che non si cancella ferma TUTTA la rotazione. Sonda con unlink che dà EPERM, come una copia segnata «Bloccata» nel Finder: con keep=2 restano 6 copie, mentre HEAD 09e7719a ne lascia 3. La copia resta lì, quindi ogni backup successivo si ferma sulla stessa. Le copie su iCloud crescono senza limite e la CLI dice comunque [OK]; l'avviso c'è solo nel log. Correzione: un try per ogni file dentro il ciclo, più quello esterno solo per `iterdir`.
- **R-930R4-2 BASSA**, `modules/backup/cifrato.py:126`. Le copie col nome nel futuro contano tra le `keep` e non escono mai, perché nell'ordine risultano le più recenti. Sonda: keep=3, 2 copie del 2099 e 3 backup veri, alla fine resta 1 sola copia vera. La copia nuova non si perde più, ma lo storico si accorcia senza che nessuno lo dica. La rotazione del CRM (`modules/crm/copia_cifrata.py:269`) invece le esclude dal conteggio. Due strade: allinearla a quella, oppure scriverlo nei limiti della guida.
- **R-930R4-3 BASSA (test)**. Il mutante «senza max(0)» sopravvive (14 passed). Il max(0) nel codice è giusto ma nessun test lo prova, e senza di esso la rotazione cancella copie: col keep di default 14 e da 7 a 12 altre copie, cioè nelle prime due settimane. Serve un test col keep di default e circa 8 copie (lezione del 2026-11-24: un margine va fissato da un test vicino al bordo).
- **COSMETICHE**: `tests/test_unit_backup_cifrato.py:209` non verifica l'avviso nel log di `_ruota` (non c'è caplog), e il messaggio del log è proprio quello che la R-929R4-3 prometteva. `reports/setup_backup_cifrato.md:85` dice «rimetti la password nel Portachiavi» e rimanda a una sezione il cui passo 1 dice «Scegli una password»: va scritto «la stessa del gestore, passo 2».

### Test nuovi
- `tests/test_unit_backup_cifrato.py:209` — con keep=1 e una copia del 2099 resta solo la nuova. Poi un `iterdir` che dà PermissionError solo sulla cartella di destinazione: il backup risulta riuscito con «salvati». Rischio esaminato: un patch globale di `Path.iterdir` che tocchi altro. `rmtree` usa scandir, quindi non lo tocca, e monkeypatch ripristina. Esito: ok.
- `tests/test_unit_backup_cifrato.py:227` — se `os.replace` fallisce, il backup risulta non riuscito e la destinazione resta vuota. Rischio esaminato: il patch del modulo `os` globale. Nel percorso nessun altro chiama `os.replace`. Esito: ok.

### Cosa NON ho verificato
- Il comportamento su un Mac vero: `security -w` che stampa in esadecimale i byte non stampabili (lo so dal sorgente keychain_find.c, non l'ho provato), la finestra del Finder per i .dmg cifrati, EPERM sui file bloccati in iCloud Drive. Qui non c'è macOS: le sonde usano `security`, `hdiutil` e unlink finti.
- `gas.py`: non è toccato dal delta.

Wall of Shame: nessuno slicing della cronologia (lo slice di `cifrato.py` è sulla lista dei file), nessuna simulazione di tool, guardrail invariati.

Memoria: riga `#930-R4` e una lezione nuova (try spostato fuori dal ciclo) aggiunte a /home/user/Gas/.claude/agents/memoria_revisore.md e committate da sole (fe7dd7cc). L'indice del motore non è stato toccato.

Sonde e mutanti, da rilanciare se serve:
- /tmp/claude-0/s/783638956785/scratchpad/mut930.py
- /tmp/claude-0/s/783638956785/scratchpad/sonda930.py
- /tmp/claude-0/s/783638956785/scratchpad/sonda930_head.py

### Review #931-R4 (commit c75795d0)

## VERDETTO: APPROVATO CON RISERVE

Review #931-R4. Ho esaminato il diff staged sul ramo `claude/r4-backup-cifrato`, sopra 4d5e5c02: 3 file, +73/−16, sha256 45b22a5d. Lo sha256 è lo stesso prima e dopo i mutanti. Letture obbligatorie fatte: CLAUDE.md, reports/stato_progetto.md e la coda di memoria_revisore.md, comprese le lezioni del 2026-11-24 sulla rotazione del CRM.

Elementi del diff esaminati:
- `modules/backup/cifrato.py:129`: il try esterno ora copre solo `iterdir` e ha un `return`. Rischio esaminato: che la rotazione si fermi alla prima copia non cancellabile. Esito ok. R-930R4-1 è chiusa.
- `modules/backup/cifrato.py:145`: c'è di nuovo un try per ogni `unlink`, con un avviso che nomina la copia. Rischio esaminato: le copie crescono senza limite se una resta bloccata. La sonda (copia bloccata, keep=2, 6 giri) dà sempre 3 copie: quella bloccata più 2 vere. Esito ok.
- `modules/backup/cifrato.py:137`: le copie con data oltre domani non contano e non si cancellano, e lasciano un avviso nel log. Rischio esaminato: differenze con `modules/crm/copia_cifrata.py:256` (`_ruota` del CRM, R-858-1). Ho confrontato: stessa regola, stesso limite `<=` domani, stesso avviso. La sonda keep=3 con 2 copie del 2099 e 3 vere lascia 3 copie vere, contando la copia di domani come fa il CRM. Un nome non standard della copia nuova non solleva eccezioni. Esito ok. R-930R4-2 è chiusa.
- `modules/backup/cifrato.py:133`: margine «+1 giorno». Rischio esaminato: il margine non è fissato da nessun test. Esito: riserva (R-931R4-1, sotto).
- `tests/test_unit_backup_cifrato.py:234`: test col keep di default (14) e 8 copie vecchie. Il mutante «senza max(0)» ora muore. Esito ok. R-930R4-3 è chiusa.
- `tests/test_unit_backup_cifrato.py:245`: test sulla copia bloccata, con caplog sull'avviso. Uccide il mutante che toglie il try da dentro il ciclo. Esito ok.
- `reports/setup_backup_cifrato.md:85`: il passo 5 ora dice «la STESSA password salvata nel gestore». Il rimando al passo 2 è giusto: è il comando che mette la password nel Portachiavi. Esito ok, cosmetica chiusa. Anche `reports/setup_backup_cifrato.md:107` è ok: la riga nuova nei Limiti dice il vero, cioè [OK] a terminale e avviso solo nel log.

Verifiche eseguite:
- 16 passed su una copia dell'indice, fatta con checkout-index in `/tmp/claude-0/s/783638956785/scratchpad/mut931/base`.
- Mutanti (`/tmp/claude-0/s/783638956785/scratchpad/mut931.py`): 6 uccisi su 10, cioè filtro del futuro, try dell'unlink, max(0), sort, filtro della copia nuova e avviso del futuro. 1 è equivalente (il return dopo iterdir). 3 sono vivi: `>` cambiato in `>=`, `days=0` e `days=2`.
- Sonde: `/tmp/claude-0/s/783638956785/scratchpad/sonda931.py`.
- Wall of Shame: nessuno slicing della history e nessuna simulazione dei tool. Il modulo è solo da riga di comando e non tocca il ciclo né `_get_window`.

Riserve:
- **R-931R4-1 BASSA**: il margine «+1 giorno» in `modules/backup/cifrato.py:133` non è fissato da nessun test. Tre mutanti restano vivi: il confronto `>` cambiato in `>=`, `days=0` e `days=2`. Manca un test con keep stretto, una copia datata domani (deve contare e spingere fuori una vera) e una datata dopodomani (non deve contare). È la lezione del 2026-11-24. L'effetto pratico è minimo, ma il margine oggi non è legato a nessun test.

Rischi esclusi:
- Comportamento sul Mac vero non verificato, perché qui non ci sono `hdiutil`, `security`, iCloud né il flag «Bloccata» del Finder (simulato con PermissionError su `unlink`).
- Suite del kernel non rieseguita: il diff non tocca gas.py né altri moduli. Ho eseguito solo il file di test del backup.

Memoria: riga #931-R4 scritta e committata con `scripts/commit_memoria_revisore.sh` (commit 855f4d5c, solo `/home/user/Gas/.claude/agents/memoria_revisore.md`). Nessuna lezione nuova oltre a quella già presente del 2026-11-24.

### Review #932-R4 (commit 9e77e4bf)

## VERDETTO: APPROVATO

Review #932-R4: diff staged su `claude/r4-backup-cifrato` sopra 4e7ebde9 (PR #452). 4 file, +115/−8. Lo sha256 del diff è 2792945d, uguale a quello dichiarato e invariato dopo la review. Le letture obbligatorie sono fatte: CLAUDE.md, stato_progetto (righe R4), memoria #929–#931.

Elementi del diff esaminati:
- `modules/backup/cifrato.py:105`: `leggi_password` controlla i byte grezzi e accetta solo 0x20–0x7E. Una stringa esadecimale di lunghezza pari che, decodificata, non è stampabile viene rifiutata. Rischio esaminato: che passi la forma esadecimale di `security -w`, anche quella con segno esteso «ffffffc3» di `printf("%02x", char)`. Viene rifiutata in entrambe le forme. Rischio opposto: rifiutare password buone. Una stringa esadecimale che decodifica in caratteri stampabili è accettata, ed è giusto, perché `security` non produrrebbe mai quella forma. La password vuota cade sul controllo «più corta». Il messaggio non contiene mai la password. Esito: ok.
- `modules/backup/cifrato.py:180`: il confine vero della rotazione è il filtro `<= domani`. R-931R4-1 è chiusa da `tests/test_unit_backup_cifrato.py:277`: copie del 1208, 1209, 1211 e 1212, keep=2, restano la nuova, la 1211 e la 1212. I mutanti days=0, days=2 e `<=`→`<` sono uccisi. Esito: ok.
- `modules/backup/cifrato.py:140`: `_pulisci_provvisori` toglie solo i `.gas-…dmg.tmp-PID` di un altro PID con mtime più vecchio di un'ora. Rischi esaminati:
  - un backup concorrente in corso: il suo mtime è recente, quindi non viene toccato;
  - un PID riusato: il file resta fino al giro dopo;
  - una cartella o un symlink rotto: un OSError finisce nel log;
  - nessuna eccezione esce da `_ruota`.
  Esito: ok.
- `gas.py:6810` e `gas.py:6817`: la radice di default ora è la cartella di gas.py, la stessa di `_carica_dotenv` (`gas.py:978`), e il ripristino di default va in `Path.home()`. Rischio esaminato: incoerenza con il kernel, che usa la cartella corrente (`gas.py:1565`). Nell'uso normale le due cartelle coincidono, perché gasclaude fa `cd ~/Gas` e il plist del timer ha `WorkingDirectory`. La guida (`reports/setup_backup_cifrato.md:71`) dice già `~/Gas-ripristino-…`, quindi resta vera. Esito: ok (nota cosmetica sotto).

Prove:
- `test_unit_backup_cifrato`: 24 passed sulla copia dell'indice.
- Suite del kernel (file del chiamante, non rilanciata): `=== RIEPILOGO: 1225 PASS, 0 FAIL ===`, `exit=0`.
- Mutanti: 13 uccisi su 16, tra cui il controllo stampabile tolto, l'esadecimale tolto o invertito, la soglia larga 0x00–0x80, il PID, l'età, la pulizia tolta, la soglia a 100 h, la cartella corrente e `root.parent`.

Note cosmetiche, nessuna bloccante:
1. Il mutante `>`→`>=` a `modules/backup/cifrato.py:176` sopravvive: quella condizione conta solo per il messaggio di avviso, il filtro vero è a :180. Basterebbe asserire il conteggio nel log, oppure ricavare `altre` come complemento di `futuro`.
2. Il mutante che ammette DEL (0x7F) sopravvive: manca un caso di test.
3. `tests/test_unit_backup_cifrato.py:302` usa la data fissa 2026-12-09 contro l'orologio vero. Fallirebbe solo con un orologio più indietro di quella data.
4. Il backup cifrato usa la cartella di gas.py, mentre il kernel e `gas backup` in chiaro usano la cartella corrente.

Rischio escluso: il comportamento reale di `security -w` e di `hdiutil` su macOS non è verificato, perché qui non c'è macOS. La forma esadecimale l'ho dedotta dal sorgente di keychain_find.c, come nella #929. Non ho verificato neppure la pulizia dei provvisori sui file «non scaricati» di iCloud.

Memoria: ho aggiunto la riga #932-R4 più 2 lezioni (ancorare l'attesa con «^exit=»; mutare la condizione che filtra, non quella dell'avviso). Il commit è 453f92e8 (`chore(revisore): memoria review #932 — APPROVATO`). HEAD ora è 453f92e8 e non più 4e7ebde9. L'indice staged è intatto (sha 2792945d), quindi il marcatore va creato su quel diff con `bash scripts/segna_review_ok.sh`.

File: /home/user/Gas/modules/backup/cifrato.py, /home/user/Gas/gas.py, /home/user/Gas/tests/test_unit_backup_cifrato.py, /home/user/Gas/reports/setup_backup_cifrato.md, /home/user/Gas/.claude/agents/memoria_revisore.md

## §5 DELTA TEST DEL MOTORE

- `tests/test_unit_backup_cifrato.py`: nuova, da 0 a 24 test, `24 passed`.
- `tests/test_unit_kernel.py`: da 1225 a 1225 (nessun test nuovo nel kernel; in `gas.py` ci sono solo `backup_cifrato_cmd` e il dispatcher, coperti dalla suite del backup). Riepilogo reale, rieseguito sul diff di `9e77e4bf`:

```
=== RIEPILOGO: 1225 PASS, 0 FAIL ===
```

Nessun FAIL.

## §6 STATO CI

Run del ramo al momento della scrittura (`gh api …/actions/runs?branch=claude/r4-backup-cifrato`):

```
48498176294	verifica-bot	completed/success	4e7ebde9
48498171816	verifica-bot	completed/skipped	4e7ebde9
48498168667	CI	completed/success	4e7ebde9
48497297968	verifica-bot	completed/skipped	c75795d0
48497270944	CI	completed/failure	c75795d0
```

Mappatura commit → run:
- `4e7ebde9` (fine-task del primo giro): run elencate qui sopra. CI `success`, `verifica-bot` `neutral` perché la PR tocca `ci.yml`: il merge lo decide l'operatore.
- `c75795d0` (testa del primo push, fatto per aprire la PR prima dei report): CI `failure`. Il job fallito è `handoff-check`, perché l'handoff non era ancora nel diff; `unit-suite` è `success`. `verifica-bot` era `skipped` perché la PR non aveva ancora l'etichetta.
- `e605ad06`, `09e7719a`, `fe7dd7cc`, `4d5e5c02`, `855f4d5c`: nessuna run su questi SHA, perché sono stati pushati insieme a `c75795d0`.
- `453f92e8`, `9e77e4bf`: nessuna run su questi SHA, perché si pushano insieme al commit di fine-task.
- commit di fine-task (questo file): run non ancora disponibile alla scrittura dell'handoff.

## §7 RISERVE APERTE

- **Cosmetiche #932-R4**:
  - il mutante `>`→`>=` sopravvive su `modules/backup/cifrato.py:176`, che decide solo l'avviso;
  - il mutante che ammette DEL (0x7F) sopravvive;
  - un test usa una data fissa contro l'orologio vero;
  - il backup cifrato usa la cartella di gas.py, mentre `gas backup` in chiaro usa quella corrente.
- **Cosmetiche #929-R4 ancora aperte**:
  - con un detach fallito la CLI dice [OK] e l'avviso finisce solo nel log;
  - due backup nello stesso secondo si sovrascrivono, senza danni;
  - «Consenti sempre» nella guida probabilmente non comparirà.
- **Ve #452 V-3 e V-4 COSMETICHE**:
  - [OK] a terminale con gli avvisi solo nel log (dichiarato nei Limiti della guida);
  - CI non ancora conclusa alla scrittura dell'handoff precedente.
- **Non verificato da nessuno**: il comportamento su un Mac vero, cioè `hdiutil` con `-srcfolder` e `-encryption`, la forma esadecimale di `security -w`, il flag «Bloccata» e i file «non scaricati» di iCloud Drive, il KDF delle immagini di `hdiutil`.
- **Chiuse**:
  - le riserve #929-R4 (R-929R4-1 MEDIA, R-929R4-2/3/4), #930-R4 (R-930R4-1/2/3) e #931-R4 (R-931R4-1);
  - le BASSE del bot #452 (V-1, V-2, V-3) e della verifica esterna #452 (V-1, V-2), chiuse in `9e77e4bf` e verificate dalla review #932-R4.

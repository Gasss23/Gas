# HANDOFF — Dossier di fine sessione

**Sessione:** 2026-12-10 — PR #452 (R4 backup cifrato): seconda verifica di sicurezza nella chat claude.ai, correzione del ripristino, merge di main nel ramo. Ramo `claude/r4-backup-cifrato`, nato da main 7c5b2700 nelle sessioni R4 precedenti; dopo il merge di origin/main 564788b8 la BASE dei blocchi git è 564788b8, quindi §2 e §3 coprono tutto il ramo (anche le sessioni R4 di prima).

---

## §0 DECISIONI UMANE RICHIESTE

1. Merge della PR #452 (https://github.com/Gasss23/Gas/pull/452). Numero e URL presi da `gh pr list --head claude/r4-backup-cifrato --base main --json number,url,state` (PR aperta). Il merge lo decide l'operatore, secondo la regola di CLAUDE.md §10: le review di oggi sono APPROVATO CON RISERVE (#933-R4, #934-R4) e APPROVATO (#935-R4), e la PR tocca `ci.yml`, quindi il bot dà `neutral`. Prima servono CI verde, bot e verifica esterna sulla nuova testa. La seconda verifica di sicurezza nella chat claude.ai è FATTA (§1, fetta A).
2. Sul Mac, una volta, con la guida `reports/setup_backup_cifrato.md`:
   - scegliere una password solo ASCII, diversa dalle altre;
   - salvarla nel gestore e nel Portachiavi;
   - fare il primo `python gas.py backup cifrato`;
   - fare la prova obbligatoria: doppio clic sul `.dmg` con la password presa dal gestore.
3. Il timer resta spento. Si accende solo se l'operatore lo decide: l'esempio di LaunchAgent nella guida non è installato.

---

## §1 SCOPE & ESITO FETTE

Sessione di oggi:
- **Fetta A — Secondo passaggio di sicurezza nella chat claude.ai** (richiesta dell'operatore): `FATTA`. Chat «Revisione di sicurezza PR 452» nel progetto claude.ai «Gas — Agente Autonomo», messaggio dell'operatore: link della PR e «Fai una revisione di sicurezza di questa PR.». Verdetto: PR sicura, una correzione consigliata prima del merge.
  - MEDIA: il ripristino non controllava che l'immagine fosse cifrata.
  - BASSA: il ripristino seguiva i collegamenti simbolici.
  - BASSA: copie in chiaro nella cartella temporanea dopo un'interruzione brusca (già nei Limiti della guida).
  - Nota: la cartella di ripristino non va messa in iCloud.
- **Fetta B — Correzione del ripristino** (via dell'operatore: «Sì, correggi»): `FATTA` in `2fef2df5`, review #933-R4 e #934-R4 APPROVATO CON RISERVE.
  - Prova con `hdiutil` vero: un'immagine NON cifrata si monta con qualunque password su stdin. Il finding MEDIA era reale.
  - Il ripristino copia l'immagine in una cartella temporanea 0700. Su quella copia fa `hdiutil isencrypted` (vuole codice 0 e la riga «encrypted: YES») e poi `attach`. Così chiude anche la finestra controllo→montaggio che il revisore aveva dimostrato (R-933R4-1).
  - Collegamenti simbolici al posto dei file → copia rifiutata tutta, prima di creare la cartella (R-933R4-2).
  - Guida: ripristino mai in iCloud, Scrivania o Documenti; doppio clic senza password = copia sostituita.
- **Fetta C — Guida dopo R-934R4-1**: `FATTA` in `396c73f9`, solo documento. Con collegamenti in una copia: cambiare le chiavi del `.env` e la password dell'ID Apple, considerare esposti memoria e dati dei clienti, password nuova e backup nuovo; Limiti col `security` finto.
- **Fetta D — Merge di origin/main 564788b8 (#440, #450) nel ramo** (la PR era in conflitto): `FATTA`. Conflitti solo nei report e nella memoria del revisore, risolti con la regola 3 di `reports/lavoro_parallelo.md`:
  - report della sessione dal ramo;
  - memoria con entrambi i lati in ordine di numero;
  - stato unito a mano, con #440 e #450 segnate mergiate.
  - Le decisioni dell'handoff di main riguardavano il merge della #440, ormai mergiata.

Sessioni R4 precedenti (stesso ramo, già nell'handoff di prima):
- **Fetta 1 — Backup cifrato** (`modules/backup/cifrato.py`, `gas.py backup cifrato`): `FATTA`. Memoria (copia coerente con l'API di SQLite), `.env` e cronologia in un'immagine `hdiutil` AES-256 su iCloud Drive (o `GAS_BACKUP_CIFRATO_DIR`); ultime 14 copie con rotazione come il CRM. Password dal Portachiavi (`security`, servizio `gas-backup-cifrato`) solo su stdin; password non ASCII rifiutate.
- **Fetta 2 — Ripristino** (`gas.py backup ripristina IMMAGINE [CARTELLA]`): `FATTA`, in sola lettura, in una cartella nuova; oggi rafforzato (fetta B).
- **Fetta 3 — Test offline**: `FATTA`, `tests/test_unit_backup_cifrato.py` e un passo nuovo in CI.
- **Fetta 4 — Istruzioni per l'operatore** (`reports/setup_backup_cifrato.md`): `FATTA`, timer documentato come spento.
- **Fetta 5 — Prova su un Mac vero**: in parte. Oggi è stato provato il ripristino con `hdiutil` vero (`security` finto, password di prova, Portachiavi non toccato). Il backup vero e la prova col Portachiavi restano all'operatore: `DEFERITA — la «Prova obbligatoria» della guida la fa l'operatore`.
- **Fetta 6 — Riserve del bot e della verifica esterna #452**: `FATTA` in `9e77e4bf`, review #932-R4 APPROVATO.

---

## §2 GIT DIFF --STAT (sessione)

```
 .claude/agents/memoria_revisore.md |  14 ++++++++++
 .github/workflows/ci.yml           |   7 +++++
 gas.py                             |  30 +++++++++++++++++++++
 modules/backup/__init__.py         |   3 +++
 modules/backup/cifrato.py          | 319 ++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++
 reports/diff_sessione.md           |  22 +++++++--------
 reports/handoff.md                 |  n/d
 reports/roadmap.md                 |   2 +-
 reports/setup_backup_cifrato.md    | 114 +++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++
 reports/stato_progetto.md          |   7 +++--
 reports/ultimo_report.md           |  65 ++++++++++++++++++++++++++++----------------
 tests/test_unit_backup_cifrato.py  | 422 +++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++
```

NB: regola «n/d»: il conteggio di `reports/handoff.md` non si può misurare mentre il file si sta scrivendo. Per questo la sua riga dice `n/d` e la riga del totale è tolta. Gli altri conteggi vengono da `git -c core.quotePath=false diff --cached --stat=400 564788b825fbedca99e0c398410def9f9af7fa50`, lanciato coi report in stage. BASE = 564788b8 (origin/main dopo il merge nel ramo), quindi il blocco copre tutto il ramo R4, non solo la sessione di oggi.

## §3 GIT LOG --ONELINE (sessione)

```
8f03f7f9 chore(revisore): memoria review #935 — APPROVATO
2ecf8819 Merge di origin/main (564788b8: #440, #450) nel ramo R4 backup cifrato (#452)
396c73f9 docs(backup): guida — con collegamenti in una copia cambiare le chiavi del .env, dati esposti (R-934R4-1); limiti col security finto
2fef2df5 fix(backup): ripristino solo da copia cifrata e senza collegamenti — seconda verifica claude.ai #452
864c05fd chore(revisore): memoria review #934 — APPROVATO CON RISERVE
d1bab837 chore(revisore): memoria review #933 — APPROVATO CON RISERVE
a98fb620 docs(fine-task): report di fine task dopo le riserve del bot e della verifica esterna (PR #452)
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

NB: il commit di fine-task che contiene questo file non compare in questo log, per costruzione. I commit di oggi sono i primi sei (da `d1bab837` a `8f03f7f9`); gli altri sono delle sessioni R4 precedenti.

## §4 VERDETTO DEL REVISORE (per commit motore)

Verdetti incollati integrali (`.claude/agents/revisore.md`), uno per commit del motore. Sessioni R4 precedenti: `09e7719a` (#929-R4), `4d5e5c02` (#930-R4), `c75795d0` (#931-R4), `9e77e4bf` (#932-R4). Oggi: `2fef2df5` (#933-R4 primo giro e #934-R4 sul diff committato) e il commit di merge di origin/main (`2ecf8819`, #935-R4 APPROVATO).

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

### Review #933-R4 (diff staged di 2fef2df5, primo giro)

## VERDETTO: APPROVATO CON RISERVE

Review #933-R4. Ho esaminato il diff staged nel worktree /Users/gas/Gas/.claude/worktrees/r4-fix: 3 file, +98/−10. **sha256 del diff staged: df7c570f57f0dd4fb7b6aaabb8a9e496987e1ed3308d9fd91befcf36ee894c88**, uguale prima e dopo la review. La memoria è committata in d1bab837: HEAD ora è d1bab837 e non più a98fb620, ma l'indice non è cambiato.

Il finding MEDIA è chiuso per il caso reale: una copia sostituita in iCloud e lasciata lì. Il finding BASSO dei collegamenti è chiuso. Resta aperta la finestra tra il controllo e il montaggio. L'ho provata con hdiutil vero; è bassa e non è dichiarata nella guida.

**Elementi del diff esaminati**
1. modules/backup/cifrato.py:238 (_immagine_cifrata). Cosa fa: chiede a `hdiutil isencrypted` se l'immagine è cifrata. Rischio esaminato: leggere l'uscita sbagliata o tradotta in italiano. Ho rifatto la prova sul Mac con hdiutil vero: «encrypted: YES/NO» esce su stdout, le righe dell'intestazione su stderr. Su un file che non è un'immagine dà «encrypted: NO» con codice 0. Con LANG italiano il testo non cambia. Il codice legge stdout e vuole codice 0. Gli errori finiscono nel log col solo tipo di eccezione e il ripristino si rifiuta (regola §9). **Esito: ok.**
2. modules/backup/cifrato.py:264. Cosa fa: controlla la cifratura prima di leggere la password (riga 267) e prima di montare (riga 273). Rischio esaminato: un'immagine in chiaro che viene montata comunque. Prova end-to-end con hdiutil vero e `security` finto: l'immagine in chiaro è rifiutata, la cartella non viene creata e l'unica chiamata è `isencrypted`. **Esito: ok, con la riserva R-933R4-1.**
3. modules/backup/cifrato.py:286. Cosa fa: salta i collegamenti prima di is_file(). Rischio esaminato: un collegamento che porta fuori un file qualsiasi del Mac. Prova vera con un .env che punta a /etc/hosts: viene ripristinato solo .gas_history.json, il .env è saltato e il messaggio lo dice. **Esito: ok.**
4. modules/backup/cifrato.py:289. Cosa fa: copyfile(..., follow_symlinks=False) seguito da os.chmod alla riga 290. Rischio esaminato: è davvero una seconda barriera? No. L'ho provato: con un collegamento come sorgente copyfile crea un collegamento nella cartella, e os.chmod cambia i permessi del file a cui punta (è diventato 0600). Il caso non si raggiunge dopo la riga 286, perché il disco è montato in sola lettura e il contenuto è cifrato con la password dell'operatore. **Esito: cosmetica.**
5. tests/test_unit_backup_cifrato.py:216 e tests/test_unit_backup_cifrato.py:244. Cosa fanno: provano tre guasti (non cifrata, codice di errore, eccezione) e i collegamenti, singoli e tutti insieme. Rischio esaminato: test che non distinguono il codice giusto da quello sbagliato. Risultati:
   - 28 passed sull'indice esportato.
   - Mutanti: 8 su 10 uccisi (tolto il controllo, controllo dopo la password, niente codice 0, eccezione trattata come «cifrata», niente ramo collegamenti, 'encrypted' in, lettura di stderr, nota tolta).
   - Vivi follow_symlinks=False (equivalente) e 'YES' in uscita (quasi equivalente con l'uscita vera).
   - Il finto isencrypted alla riga 40 mette l'intestazione su stdout, il vero su stderr: è cosmetico e non cambia l'esito.

   **Esito: ok.**
6. reports/setup_backup_cifrato.md:65, reports/setup_backup_cifrato.md:67 e reports/setup_backup_cifrato.md:80. Cosa fanno: vietano di ripristinare dentro iCloud, Scrivania o Documenti, e dicono di fermarsi se il doppio clic apre la copia senza chiedere la password. Rischio esaminato: falsi allarmi pericolosi. Il caso di «Ricorda la password» dà un falso allarme che ferma e basta, ed è comunque già escluso alla riga 57. **Esito: ok, con la riserva R-933R4-2.**
7. Contesto (file non toccato): gas.py:6818 chiama il ripristino con il comando di default, quindi senza password visibili. **Esito: ok.**

**Finding**
- **R-933R4-1 (BASSA): la finestra tra controllo e montaggio è reale e non è dichiarata.**
  - Prova con hdiutil vero: dentro il comando iniettato, durante la lettura del Portachiavi, ho sostituito il file con uno in chiaro (os.replace). Gas ha ripristinato «ATTACCANTE=1» e non è rimasto nessun montaggio.
  - L'ordine «controllo → password» allarga la finestra: dentro c'è la lettura del Portachiavi, compreso il dialogo «Consenti» del primo uso (guida, riga 43).
  - Né i Limiti della guida (reports/setup_backup_cifrato.md:104) né la docstring la dichiarano.
  - È sfruttabile poco nella pratica: serve accesso a iCloud e un tempismo preciso.
  - Chiusura economica: copiare l'immagine nella cartella temporanea privata (0700) e fare isencrypted e attach sulla copia. In alternativa, dopo il montaggio, controllare `image-encrypted` in `hdiutil info -plist`: l'ho provato, vale False sull'immagine in chiaro e True su quella cifrata. Se non si chiude, va scritta nei Limiti.
- **R-933R4-2 (BASSA): un collegamento in una copia che si apre con la password dell'operatore vuol dire che la copia non l'ha fatta Gas.** _prepara copia sempre i contenuti, mai i collegamenti. Quindi qualcuno conosce la password. Oggi la CLI risponde [OK] con una nota, e la guida dice solo «li salta». Dovrebbe dire di cambiare la password e di non usare quella copia.
- **COSMETICHE:** la riga 289 descritta sopra; il finto isencrypted diverso dal vero su stdout/stderr; i Limiti alla riga 106 dicono ancora «non provato su un Mac vero», mentre isencrypted e attach ora sono stati provati.

**Note dell'agente**
- Nota (1): la confermo ed è la R-933R4-1.
- Nota (2): il vantaggio di non leggere il Portachiavi è piccolo, perché la password va comunque solo sullo stdin di hdiutil. Il costo è una finestra più larga. Con la copia nella cartella temporanea l'ordine non conta più.

**Wall of Shame e regole del progetto:** nessun taglio della cronologia, nessun output dei tool simulato verso il modello (i finti sono doppioni dei test). Il limite di 10 iterazioni e _get_window non sono toccati: il modulo è solo da terminale, fuori dal ciclo agentico.

**Cosa NON ho verificato:**
- La suite completa e il runner del kernel: gas.py non è nel diff e il chiamante non cambia. Ho eseguito solo tests/test_unit_backup_cifrato.py.
- Immagini cifrate con certificato (chiave pubblica), cioè se `attach -stdinpass` provi da solo le identità del Portachiavi: per provarlo dovrei toccare il Portachiavi dell'operatore.
- La modifica dei dati cifrati di una copia vera (la cifratura di hdiutil non è autenticata).
- Il comportamento di isencrypted su un file iCloud non ancora scaricato.

**Altro:** la sola riga di memoria (#933-R4) è committata in d1bab837 (/Users/gas/Gas/.claude/worktrees/r4-fix/.claude/agents/memoria_revisore.md). Le cartelle di prova restano nello scratchpad, in /private/tmp/claude-501/s/485032838928/scratchpad/rev933; nessuna immagine è rimasta montata.

NB dell'agente: le righe citate in questo verdetto si riferiscono al diff del primo giro; il secondo giro (#934-R4) ha cambiato `modules/backup/cifrato.py` prima del commit `2fef2df5`, che contiene il diff approvato da #934-R4.

### Review #934-R4 (diff staged di 2fef2df5, secondo giro — è il diff committato)

## VERDETTO: APPROVATO CON RISERVE

Review #934-R4. Ho esaminato il diff staged nel worktree /Users/gas/Gas/.claude/worktrees/r4-fix, sopra d1bab837: 3 file, +145/−19. **sha256 del diff staged: e45a078e32132f353a0bc3270b5279c48d27ceffcf756568b4d0f485b243b325**, uguale prima e dopo la review. La riga di memoria è committata in 864c05fd: HEAD ora è 864c05fd e non più d1bab837, ma l'indice non è cambiato.

Le due riserve della #933-R4 sono chiuse: l'ho provato con hdiutil vero. Resta una riserva bassa solo sulla guida: in caso di password nota a qualcuno, mancano le chiavi da cambiare.

**Elementi del diff esaminati**
1. modules/backup/cifrato.py:272. Cosa fa: copia l'immagine nella cartella temporanea privata (0700) e su QUELLA copia fa isencrypted (riga 273) e attach (riga 281). Rischio esaminato: la finestra tra controllo e montaggio (R-933R4-1). Prova con hdiutil vero e `security` finto: durante la lettura della password ho sostituito il file in iCloud con uno in chiaro. Gas ha ripristinato quello vero (.env=BUONA=1) e il montaggio è avvenuto sulla copia privata. Alla fine la cartella temporanea è vuota e non resta nessun montaggio. **Esito: ok.**
2. modules/backup/cifrato.py:273. Cosa fa: controlla la cifratura dentro il try, prima della password. Rischio esaminato: un'immagine in chiaro che viene montata, o che fa leggere il Portachiavi. Prova vera: l'immagine in chiaro è rifiutata, l'unica chiamata è isencrypted, la cartella di destinazione non viene creata e la cartella temporanea viene pulita. **Esito: ok.**
3. modules/backup/cifrato.py:290. Cosa fa: se c'è un collegamento al posto di uno dei tre file, rifiuta TUTTA la copia prima di creare la cartella di destinazione, poi stacca il disco. Rischio esaminato: un collegamento che porta fuori un file del Mac (R-933R4-2). Prova vera con .env → /etc/hosts: la copia è rifiutata col messaggio che rimanda alla guida, nessuna cartella creata, nessun montaggio rimasto. **Esito: ok.**
4. modules/backup/cifrato.py:316. Cosa fa: cancella tutta la cartella temporanea (copia dell'immagine e punto di montaggio) solo se il disco è staccato. Rischio esaminato: cancellare dentro un disco ancora montato. Il test del distacco fallito lascia una sola cartella. Il mutante «cancella sempre» è ucciso. **Esito: ok.**
5. tests/test_unit_backup_cifrato.py:42 e i test nuovi. Il finto hdiutil ora riconosce i dischi dal contenuto del file, e il finto isencrypted mette l'intestazione su stderr come il vero. Rischio esaminato: test che non distinguono la copia privata dall'originale. Risultati:
   - 30 passed sull'indice esportato.
   - Mutanti: 11 su 12 uccisi. Tra quelli uccisi: attach sull'originale, isencrypted sull'originale, copia e controllo dopo la password, controllo dopo la password, niente controllo dei collegamenti, controllo solo sul primo file, cartella creata prima del rifiuto, cancellazione del solo punto di montaggio, cancellazione anche col disco montato, collegamento che finisce solo nel log.
   - Vivo solo «punto senza 0700», equivalente: sta già dentro la cartella 0700.

   **Esito: ok.**
6. reports/setup_backup_cifrato.md:67. Cosa fa: in caso di collegamenti dice di non usare la copia, di fare una password nuova tenendo la vecchia nel gestore, e un backup subito. Rischio esaminato: una risposta all'incidente incompleta. **Esito: riserva R-934R4-1.**
7. Contesto (file non toccato): gas.py:7540 chiama backup_cifrato_cmd senza try. È rilevante solo per la nota sul mkdtemp, che c'era già prima. **Esito: ok.**

**Finding**
- **R-934R4-1 (BASSA, solo guida): completa la mia R-933R4-2, che era incompleta.**
  - Chi conosce la password e ha accesso a iCloud apre anche TUTTE le copie vecchie. Lì dentro ci sono il .env (token di Telegram, chiavi delle API) e la memoria con i dati dei clienti.
  - La guida (reports/setup_backup_cifrato.md:67) deve dire anche di cambiare le chiavi del .env e di considerare esposti memoria e dati dei clienti, non solo «password nuova e backup nuovo».
- **COSMETICHE:**
  - La riga 106 dei Limiti dice «con hdiutil vero e password di prova», ma `security` era finto: va detto.
  - Un'immagine che si chiama esattamente «punto» dà un FileExistsError pulito, perché la copia finisce su base/punto. Provato: nessun residuo. Basterebbe un nome fisso per la copia.
  - Ora la copia avviene prima del controllo: un file enorme messo in iCloud riempie il disco del Mac fino all'errore di spazio, poi viene pulito.
  - Il mkdtemp fuori dal try in entrambe le funzioni c'era già prima e non è nel diff.

**Wall of Shame e regole del progetto:** nessun taglio della cronologia (gli unici slicing sono sulla lista delle chiamate finte nei test). Nessun output dei tool simulato verso il modello. Il limite di 10 iterazioni e _get_window non sono toccati: il modulo è solo da terminale. Ogni eccezione finisce nel log e il ripristino si rifiuta.

**Cosa NON ho verificato:**
- La suite completa e il runner del kernel: gas.py non è nel diff.
- Le immagini cifrate con certificato.
- La modifica dei dati cifrati di una copia vera.
- isencrypted e la copia su un file iCloud non ancora scaricato.
- Il Portachiavi vero: `security` è finto anche nelle mie prove.

**Altro:** le cartelle di prova restano nello scratchpad, in /private/tmp/claude-501/s/485032838928/scratchpad/rev934; non resta nessuna immagine montata. La memoria è /Users/gas/Gas/.claude/worktrees/r4-fix/.claude/agents/memoria_revisore.md, committata in 864c05fd.

### Review #935-R4 (merge di origin/main 564788b8 nel ramo, commit 2ecf8819)

## VERDETTO: APPROVATO

Review #935-R4 del merge di origin/main (564788b8: PR #440 e #450) nel ramo claude/r4-backup-cifrato. HEAD del ramo 396c73f9, base comune 7c5b2700. Lavoro nel worktree /Users/gas/Gas/.claude/worktrees/r4-fix. **sha256 del diff staged: 7394adf6921cbf8f967c9f10bf7897b9b608e52514185fe7c05d2911f59a4ede**, uguale prima e dopo la review.

L'unione è corretta: nessuna riga di main o del ramo persa, nessun marcatore, nessun conflitto rimasto. Una correzione a quanto mi hai scritto: ci.yml e gas.py non arrivano solo da main, perché le ha toccate anche il ramo. L'unione resta giusta, però (punto 1).

**Elementi esaminati**
1. **.github/workflows/ci.yml:265 e gas.py:6818 / gas.py:7557** (righe dell'indice unito, che diventano HEAD col commit del merge). Il ramo porta il passo della suite del backup cifrato in CI, la funzione backup_cifrato_cmd e il suo aggancio in main(). Rischio esaminato: un'unione automatica che mescola male le modifiche. Per entrambi i file l'indice è identico byte per byte a git merge-file a tre vie (base, main, ramo), che chiude senza conflitti. Le parti non si toccano: main cambia il kernel tra le righe 4025 e 4307 e il fissaggio di runs-on: ubuntu-24.04, il ramo aggiunge in coda. **Esito: ok.**
2. **modules/backup/cifrato.py:272 e modules/backup/cifrato.py:290**: copia privata dell'immagine e rifiuto dei collegamenti. Rischio esaminato: che il codice approvato sia cambiato prima del merge. Il diff 864c05fd..2fef2df5 ha sha256 e45a078e…, lo stesso che ho approvato nella #934. Il commit 396c73f9 tocca solo la guida e chiude la mia R-934R4-1: chiavi del .env e password dell'ID Apple da cambiare, dati dei clienti da considerare esposti. **Esito: ok.**
3. **Controllo a tre vie su tutti i file**:
   - Solo da main: tests/test_unit_kernel.py, reports/bacheca.md e reports/coda_notte.md sono identici a main.
   - Solo dal ramo: codice R4, test, guida e roadmap sono identici a HEAD.
   - handoff, ultimo_report e diff_sessione sono la versione del ramo, come dichiarato.
   - Nessuna voce non risolta e nessun marcatore di conflitto nei file uniti.

   **Esito: ok.**
4. **Memoria del revisore**: confrontata a multiinsieme, cioè contando ogni riga uguale, tra base, main, ramo e indice. È l'unione esatta: 2036 righe attese e trovate, nessuna mancante, nessuna in più. **Esito: ok.**
5. **reports/stato_progetto.md**: cambiano solo le 4 righe che hai dichiarato, controllate parola per parola.
   - #440 segnata MERGIATA, 564788b8.
   - #450 segnata MERGIATA, 069284a2. Ho controllato entrambi gli SHA sulla storia di main.
   - Riga R4 portata a #934-R4 con la seconda verifica claude.ai.
   - Cosmetiche #934 e «provato solo il ripristino, con security finto».

   **Esito: ok.**
6. **Test sull'indice unito**:
   - tests/test_unit_backup_cifrato.py: 30 passed.
   - Runner del kernel: 1240 PASS e 2 FAIL (T9d e T74b5). Su origin/main puro, nello stesso ambiente, i FAIL sono gli stessi due con lo stesso conteggio: dipendono dall'ambiente locale, non dal merge.

   **Esito: ok.**

**Cosa NON ho verificato:**
- La causa dei 2 FAIL locali (T9d sulla cascata dei modelli, T74b5 sui nomi lunghi): sono identici su main e decide la CI.
- La CI di GitHub sul commit del merge: il commit non esiste ancora.
- Il contenuto delle modifiche NON in staging a handoff, ultimo_report e diff_sessione che stanno nella copia di lavoro: sono il /fine-task in corso e sono fuori dal diff revisionato.

**Memoria:** la riga #935-R4 (più una lezione) è scritta in /Users/gas/Gas/.claude/worktrees/r4-fix/.claude/agents/memoria_revisore.md ma **non è in staging né committata**, come hai chiesto. Lo stato del file è «MM» e il diff staged non cambia. Dopo il commit del merge lancia `bash scripts/commit_memoria_revisore.sh`.

Riga contatore scritta:
#935-R4 — 2026-12-10 — APPROVATO — merge staged di origin/main 564788b8 (#440, #450) in claude/r4-backup-cifrato (HEAD 396c73f9, base 7c5b2700; sha256 del diff staged 7394adf6, uguale prima e dopo): controllo a tre vie per blob, 0 voci non risolte, 0 marcatori; solo main = test_unit_kernel.py, bacheca, coda_notte identici a main; solo ramo = codice R4, test e guida identici a HEAD; ci.yml e gas.py NON «solo da main» come detto dal chiamante (il ramo li tocca: step suite backup .github/workflows/ci.yml:265, gas.py:6818 e gas.py:7557) ma uguali byte per byte al git merge-file pulito, hunk lontani (main 4025-4307 nel kernel, ramo in coda); memoria = unione esatta a multiinsieme; stato: solo le 4 righe dichiarate (#440 e #450 MERGIATE con SHA verificati 564788b8/069284a2, R4 #934, cosmetiche #934); 2fef2df5 = diff approvato #934 (sha256 e45a078e), 396c73f9 solo guida e chiude R-934R4-1. 30 passed backup sull'indice unito; runner kernel 1240 PASS 2 FAIL (T9d, T74b5) IDENTICI su origin/main puro nello stesso ambiente: non del merge. Riga scritta NON in staging (merge in corso, richiesta del chiamante).
- 2026-12-10 — In un merge, un file che il chiamante dice «arrivato da main» va comunque controllato con la lista base→HEAD: se il ramo l'ha toccato non è identico a main, e la prova giusta è git merge-file a tre vie uguale all'indice. I FAIL del runner sull'indice unito si attribuiscono solo dopo averlo rilanciato su main puro nello stesso ambiente.

Le prove (export dell'indice, export di main, uscite del runner) stanno in /private/tmp/claude-501/s/485032838928/scratchpad/merge935.

NB dell'agente: la memoria è stata committata dopo il merge in `8f03f7f9` con `scripts/commit_memoria_revisore.sh`.

## §5 DELTA TEST DEL MOTORE

- `tests/test_unit_backup_cifrato.py`: da 24 a 30 test, `30 passed`. I test nuovi falliscono sul codice di prima: 6 failed sul codice di `a98fb620`, 3 failed sulla prima versione della correzione (collegamenti ×2, scambio del file).
- `tests/test_unit_kernel.py` (runner) sull'albero del merge, sul Mac: da 1225 a 1240 PASS (i 15 test in più arrivano da main, #440). 2 FAIL, T9d e T74b5, IDENTICI su origin/main puro 564788b8 nello stesso Mac: dipendono dall'ambiente locale, non da questa PR. Riepilogo reale:

```
[FAIL] T9d openrouter free in coda alla cascata 'semplice' — modelli interpellati: ['gemini-2.5-flash-lite']
[FAIL] T74b5 R-386-1 avviso file delicati sotto il limite Telegram anche con nomi lunghi
=== RIEPILOGO: 1240 PASS, 2 FAIL ===
```

e su origin/main puro (worktree a parte sullo stesso Mac):

```
[FAIL] T9d openrouter free in coda alla cascata 'semplice' — modelli interpellati: ['gemini-2.5-flash-lite']
[FAIL] T74b5 R-386-1 avviso file delicati sotto il limite Telegram anche con nomi lunghi
=== RIEPILOGO: 1240 PASS, 2 FAIL ===
```

- Suite pytest completa sul Mac (`pytest -q tests`, lanciata sulla prima versione della correzione e finita durante il merge): `124 failed, 5000 passed, 24 skipped`. I falliti stanno tutti fuori dal backup e dal kernel:

```
  89 tests/test_unit_web_lexbor.py
  19 tests/test_unit_voice_server.py
   9 tests/test_unit_voice_tts.py
   3 tests/test_unit_web_proxy.py
   3 tests/test_unit_voice_stt.py
   1 tests/test_unit_notte.py
```

  Gli stessi 6 file rilanciati su origin/main puro e sul ramo dopo il merge, sullo stesso Mac, danno lo stesso risultato. Sono test di web e voce che sul Mac falliscono comunque:

```
origin/main 564788b8: 124 failed, 785 passed, 16 skipped in 157.10s (0:02:37)
ramo (albero del merge): 124 failed, 785 passed, 16 skipped in 153.50s (0:02:33)
```
- In CI (`unit-suite`, Ubuntu) fa fede l'esito del §6.

## §6 STATO CI

Output reale di `gh run list -L 3 --branch claude/r4-backup-cifrato` alla scrittura:

```
completed	success	R4: backup cifrato su iCloud Drive (gas backup cifrato / ripristina)	verifica-bot	claude/r4-backup-cifrato	pull_request_target	48501477827	4m10s	2026-12-10T08:06:15Z
completed	success	docs(fine-task): report di fine task dopo le riserve del bot e della …	CI	claude/r4-backup-cifrato	push	48501475737	12m57s	2026-12-10T08:06:14Z
completed	success	R4: backup cifrato su iCloud Drive (gas backup cifrato / ripristina)	verifica-bot	claude/r4-backup-cifrato	pull_request_target	48498176294	3m38s	2026-12-10T07:44:01Z
```

Mappatura commit → run:
- `a98fb620` (fine-task del giro precedente, testa della PR prima di oggi): CI run 48501475737 `success` (`unit-suite` e `handoff-check` verdi); `verifica-bot` run 48501477827 `success`.
- `d1bab837`, `864c05fd`, `2fef2df5`, `396c73f9`, `2ecf8819`, `8f03f7f9` (oggi): nessuna run su questi SHA, perché si pushano tutti insieme al commit di fine-task. La run del push testerà solo l'albero del commit di testa.
- commit di fine-task (questo file): run non ancora disponibile alla scrittura dell'handoff.

## §7 RISERVE APERTE

- **Cosmetiche #934-R4** (oggi, non corrette: toccano il codice e richiederebbero un altro giro di review):
  - un'immagine che si chiama esattamente «punto» dà un errore pulito (la copia finisce sul punto di montaggio), senza residui;
  - la copia privata si fa prima del controllo, quindi un file enorme messo in iCloud riempie il disco del Mac fino all'errore di spazio, poi viene pulito;
  - `mkdtemp` fuori dal try in tutte e due le funzioni (c'era già).
- **Cosmetiche #933-R4**: chiuse in `2fef2df5` (`follow_symlinks=False` tolto, finto isencrypted con intestazione su stderr) e in `396c73f9` (Limiti della guida).
- **Seconda verifica claude.ai, BASSA «copie in chiaro dopo un'interruzione brusca»**: è un limite accettato, già scritto nei Limiti della guida (cartella temporanea 0700, pulita da macOS).
- **Cosmetiche #932-R4**:
  - il mutante `>`→`>=` sopravvive sulla condizione che decide solo l'avviso della rotazione;
  - il mutante che ammette DEL (0x7F) sopravvive;
  - un test usa una data fissa contro l'orologio vero;
  - il backup cifrato usa la cartella di gas.py, mentre `gas backup` in chiaro usa quella corrente.
- **Cosmetiche #929-R4 ancora aperte**:
  - con un detach fallito la CLI dice [OK] e l'avviso finisce solo nel log;
  - due backup nello stesso secondo si sovrascrivono, senza danni;
  - «Consenti sempre» nella guida probabilmente non comparirà.
- **Ve #452 V-3 e V-4 COSMETICHE**: [OK] a terminale con gli avvisi solo nel log (dichiarato nei Limiti della guida); CI non ancora conclusa alla scrittura dell'handoff precedente.
- **Non verificato da nessuno**:
  - il backup su un Mac vero col Portachiavi vero (`security` sempre finto);
  - la forma esadecimale di `security -w`;
  - il flag «Bloccata» e i file iCloud «non scaricati»;
  - le immagini cifrate con certificato;
  - la modifica dei dati cifrati di una copia vera (la cifratura di `hdiutil` non è autenticata);
  - il KDF delle immagini di `hdiutil`.
  - Il ripristino invece è stato provato oggi con `hdiutil` vero.
- **Chiuse**:
  - seconda verifica claude.ai: MEDIA (immagine non cifrata) e BASSA (collegamenti), in `2fef2df5`;
  - R-933R4-1 e R-933R4-2 in `2fef2df5`; R-934R4-1 in `396c73f9`;
  - le riserve #929-R4, #930-R4 e #931-R4;
  - le BASSE del bot #452 (V-1, V-2, V-3) e della verifica esterna #452 (V-1, V-2), in `9e77e4bf`.

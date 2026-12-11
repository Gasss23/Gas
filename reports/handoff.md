# HANDOFF — Dossier di fine sessione

**Sessione:** 2026-12-10 — Backup cifrato: riserve dei due passaggi di sicurezza sulla #452 e sulla #462 (sotto-chat di M1)

---

## §0 DECISIONI UMANE RICHIESTE

1. Merge della PR #462 (https://github.com/Gasss23/Gas/pull/462): revisore APPROVATO CON RISERVE (solo BASSE), serve il sì dell'operatore via M1.
2. Secondo passaggio di sicurezza claude.ai su 9c0e3ce5 (via M1): OK, nessuna ALTA o MEDIA; 3 BASSE per una fetta successiva (§7). Manca solo il «mergia» dell'operatore.

---

## §1 SCOPE & ESITO FETTE

- **Fetta 1 — cartelle temporanee rimaste se il processo viene ucciso (secondo passaggio #452, BASSA 1)**: `FATTA`
  Pulizia all'avvio di quelle più vecchie di 1 ora; SIGTERM/SIGHUP → `SystemExit` (solo sopra SIG_DFL).
- **Fetta 2 — provvisorio in iCloud che seguiva i collegamenti (BASSA 2)**: `FATTA`
  `os.open(O_CREAT|O_EXCL|O_NOFOLLOW, 0o600)` + copia dei byte; tolto se la copia fallisce.
- **Fetta 3 — ripristino fallito a metà, superiori 0700, rifiuto di Documenti/Scrivania/iCloud (BASSA 3, bot #452 V-1)**: `FATTA`
- **Fetta 4 — secondo passaggio claude.ai sulla #462 (cf33e2cd): MEDIA pulizia di cartelle non di Gas**: `FATTA`
  Cartelle di lavoro in `gettempdir()/gas-lavoro-<uid>` (0700, lstat), pulizia solo lì e solo sui nomi di mkdtemp.
- **Fetta 5 — stessa verifica, BASSA secondo SIGTERM durante la pulizia**: `FATTA` (SIG_IGN dal primo segnale).
- **Fetta 6 — stessa verifica, BASSA segnale durante l'attach già montato**: `FATTA` (controllo `ismount` prima di cancellare).
- **Fetta 9 — terzo riallineamento a main 28332bce** (#460 mergiata, solo documenti; richiesta di M1): `FATTA`. Il merge non porta file del perimetro (solo report, CRM e memoria), quindi non serve review. Lo stato resta quello di main con la sola riga «Backup cifrato R4 (#452)» del ramo.
- **Fetta 8 — secondo riallineamento a main 5ff8b57e** (richiesta di M1, PR in conflitto): `FATTA` (merge `8f423493`, review #962-merge APPROVATO). Stato di main più la riga «Backup cifrato R4 (#452)» del ramo.
- **Fetta 7 — riallineamento a main (#447)**: `FATTA` (merge 80b129be, review #955).
- **Bot su cb784fc4, V-1 MEDIA (report fermi a 2082bc10)**: `FATTA` con questo /fine-task. V-2 e V-3 BASSE: `DEFERITA` — tracciate in `reports/stato_progetto.md`.

---

## §2 GIT DIFF --STAT (sessione)

```
 .claude/agents/memoria_revisore.md |  12 ++++++++++
 modules/backup/cifrato.py          | 240 +++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++-----
 reports/diff_sessione.md           |  17 +++++++-------
 reports/handoff.md                 | n/d
 reports/setup_backup_cifrato.md    |   4 ++--
 reports/stato_progetto.md          |   2 +-
 reports/ultimo_report.md           |  37 +++++++++++++++++-------------
 tests/test_unit_backup_cifrato.py  | 441 +++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++---
```

NB: regola «n/d» (operatore, 2026-10-24): il conteggio di `reports/handoff.md` non è misurabile mentre lo si scrive, e la riga di totale è tolta.

## §3 GIT LOG --ONELINE (sessione)

```
655d3672 Merge origin/main 28332bce (#460, solo documenti) in claude/backup-cifrato-riserve (PR #462)
106a5ac0 docs(fine-task): #462 riallineata a main 5ff8b57e, review #962
43808e79 chore(revisore): memoria review #962 — APPROVATO
8f423493 Merge origin/main 5ff8b57e in claude/backup-cifrato-riserve (PR #462)
78140ea4 docs(fine-task): secondo passaggio di sicurezza #462 OK, 3 BASSE tracciate
9c0e3ce5 docs(fine-task): report e handoff della PR #462 sul commit di testa (V-1 bot cb784fc4), riserve tracciate
a3a1a56c chore(revisore): memoria review #955 — APPROVATO CON RISERVE
80b129be Merge origin/main (#447) in claude/backup-cifrato-riserve
eda38afa docs(backup): cartella di lavoro privata nella guida, riserve #954 in stato_progetto
cb784fc4 fix(backup): secondo passaggio di sicurezza #462 — cartella di lavoro privata, segnali, detach
257147fa chore(revisore): memoria review #954 — APPROVATO CON RISERVE
2082bc10 docs(fine-task): conteggio dei test corretto (V-1 verifica esterna #462), V-2/V-3 tracciate
cf33e2cd docs(fine-task): report e handoff della PR #462, backup cifrato riserve #452
e5bdfa90 Merge remote-tracking branch 'origin/main' into claude/backup-cifrato-riserve
564d40b0 docs(backup): ripristino rifiuta cartelle sincronizzate, pulizia dopo interruzione
de3818cd fix(backup): riserve BASSE della seconda verifica #452 sul backup cifrato
fb2d4dbd chore(revisore): memoria review #953 — APPROVATO CON RISERVE
1e34d3a7 chore(revisore): memoria review #952 — APPROVATO CON RISERVE
c86add50 chore(revisore): memoria review #951 — BOCCIATO
```

NB: il commit di fine-task che contiene questo file non compare in questo log, per costruzione. Il suo hash è nel `git log` del branch dopo il push.

## §4 VERDETTO DEL REVISORE (per commit motore)

Commit nel perimetro: de3818cd e cb784fc4 (modules/backup/cifrato.py, tests/test_unit_backup_cifrato.py), 80b129be (merge di main: porta gas.py e tests/test_unit_kernel.py della #447), 8f423493 (merge di main 5ff8b57e). Verdetti integrali in ordine:

### Review #951-R4 (BOCCIATO, diff precedente a de3818cd, sha256 9ace585f)

## VERDETTO: BOCCIATO

Review #951-R4. Il diff è quello atteso (2 file, +292/−4, sha256 9ace585f) e resta uguale dall'inizio alla fine della review. Ho fatto le tre letture obbligatorie (CLAUDE.md, reports/stato_progetto.md, .claude/agents/memoria_revisore.md con le voci R4 #929–#935).

**Prove eseguite**
- I test passano sull'indice esportato: 40 passed.
- Suite del kernel: 1271 PASS, 0 FAIL («^exit=0» nel tuo output).
- Ho eseguito delle sonde su `/tmp/claude-0/s/783638956785/scratchpad/sonde951/` e 11 mutanti: 6 vengono uccisi, 5 restano vivi.

**Elementi esaminati**
- `modules/backup/cifrato.py:352` — `_crea_cartelle_0700` crea solo le cartelle che mancano. Rischio: `dest` nasce durante la finestra di lavoro. Esito: **blocco, B-951R4-1 MEDIA (regressione: prima il codice si fermava, ora no)**.
  - Se `dest` esiste già al momento della copia, la funzione ritorna `[]`. `modules/backup/cifrato.py:437` allora copia dentro una cartella che non è nostra.
  - HEAD invece (`mkdir(parents=True)` senza exist_ok) dava FileExistsError.
  - Sonda: durante l'attach (iniettato) creo `dest` come collegamento verso una cartella «viva». Con l'indice il `.env` vivo viene sovrascritto e il messaggio dice «in una cartella nuova». A HEAD il ripristino è rifiutato e il file resta intatto.
  - Con una cartella vera di altri nata nel frattempo succede lo stesso: i file finiscono accanto a `suo.txt`.
  - La finestra comprende la lettura di `security`, quindi anche un eventuale dialogo «Consenti».
  - Correzione: la `mkdir` di `dest` deve essere sempre esclusiva, così fallisce anche se c'è un collegamento. Serve anche un test con lo scambio dentro l'esegui iniettato. `_togli_create` non deve mai fare rmtree di una cartella superiore che contiene la `dest` di altri.
- `modules/backup/cifrato.py:329` — `_percorso_reale` fa abspath prima di risolvere i collegamenti. Rischio: `..` dopo un collegamento. Esito: **riserva R-951R4-2 BASSA**.
  - Caso provato: `casa/link/../rip`, con `link` che punta a `Documents/sub`. Il controllo vede `casa/rip`, ma il sistema scrive in `Documents/rip`.
  - `Path(dest).resolve()` non stretto dà il percorso giusto (verificato nella sonda).
- `modules/backup/cifrato.py:340` — `_in_sincronizzata` confronta i percorsi come stringhe. Esito: **riserva R-951R4-3 BASSA**, ragionata e non provata (qui il disco distingue le maiuscole).
  - Sul Mac (APFS, di default non distingue maiuscole e minuscole) `~/documents/rip` passa, perché `realpath` di Python non corregge le maiuscole. Precedente: #823-CRM.
  - Correzione: confrontare st_dev/st_ino degli antenati con quelli delle cartelle sincronizzate.
- `modules/backup/cifrato.py:223` — `_sigterm_come_eccezione`. Rischio: interazione con `subprocess.run`. Esito: **ok**.
  - Provato con un `sleep 30` vero, sia in crea sia in ripristina: SystemExit(143) dopo 0,5 s. `run` uccide il figlio (`except: process.kill()`), il `finally` gira, la cartella temporanea si svuota e il gestore di prima torna al suo posto.
  - Solo nel thread principale. L'unico chiamante è la CLI (`gas.py:6927`, `gas.py:6933`).
- `modules/backup/cifrato.py:452` — ordine nel `finally`: prima `dest`, poi il distacco dell'immagine. Esito: **ok**.
  - `dest` sta fuori da `base`, quindi le copie in chiaro spariscono per prime.
  - Un secondo SIGTERM durante il detach interrompe il `finally`: SystemExit non è preso da `except Exception`. `base` resta montata, che è la direzione sicura (niente rmtree dentro il montaggio), e la pulizia del giro dopo la salta grazie a ismount. In quel caso però non c'è riga di log.
- `modules/backup/cifrato.py:196` — `_pulisci_temporanee_vecchie`. Esito: **ok**.
  - Salta collegamenti, file, cartelle di altri utenti, cartelle con meno di un'ora e `punto` montato.
  - Nessun altro codice usa i prefissi `gas-backup-`/`gas-ripristino-` (grep vuoto).
  - Anche senza `is_symlink`, rmtree si rifiuta da solo sui collegamenti (mutante equivalente).
- `modules/backup/cifrato.py:242` — `_copia_provvisorio`. Esito: **ok nel codice, riserva sui test (R-951R4-4 BASSA)**.
  - Mutanti vivi:
    - «O_EXCL tolto» (con O_NOFOLLOW rimasto). Contro un file normale o un hardlink già presente al nome del provvisorio è O_EXCL che ferma, non O_NOFOLLOW: la tua nota sulla ridondanza vale solo per i collegamenti simbolici.
    - «unlink del provvisorio tolto»: nessun test fa fallire copyfileobj. `test_copia_fallita_niente_provvisori` (`tests/test_unit_backup_cifrato.py:420`) fa fallire os.replace.
    - «pulizia tolta dal ripristino»: `tests/test_unit_backup_cifrato.py:435` prova la pulizia solo dal lato crea.
- `tests/test_unit_backup_cifrato.py:514` e `tests/test_unit_backup_cifrato.py:553` — test 3 e V-1. Esito: **ok**. Uccidono «guardia riuscito tolta», «superiori non tolte» e «sincronizzata spenta». Ma nessuno prova la nascita di `dest` durante l'attach, cioè B-951R4-1.

**Cosmetiche**
- `modules/backup/cifrato.py:363`: il commento dice che la umask «non deve allargare» i permessi, ma la umask può solo restringerli. Il chmod serve a rimettere i bit del proprietario (mutante equivalente con umask 022).
- `modules/backup/cifrato.py:25`: la docstring del modulo dice «non sollevano mai» e non cita l'eccezione voluta di SystemExit su SIGTERM.
- SIGHUP (chiusura della finestra del Terminale) non viene convertito: la cartella viene tolta solo al giro dopo l'ora.
- Se `_crea_cartelle_0700` fallisce a metà, le cartelle superiori create restano, vuote.
- `_togli_create` usa ignore_errors e non scrive nel log se una `dest` in chiaro non si riesce a togliere.

**Rischi esplicitamente esclusi (non verificati)**
- Sul Mac vero un `hdiutil attach` ucciso (dopo SystemExit o timeout) potrebbe finire il montaggio tramite l'helper, con `montata=False`. In quel caso rmtree entrerebbe in un montaggio di sola lettura: errori ignorati, nulla perso. Non riproducibile qui, ed è un problema che c'era già per TimeoutExpired.
- La pulizia basata sull'età (mtime, senza PID) potrebbe togliere la cartella di un backup sospeso più di un'ora (Mac in stop) e ripartito insieme a un altro. Non provato; il timer è spento.
- Il controllo sull'uid non è provato: servirebbe un secondo utente.

**Per approvare**: chiudere B-951R4-1 col test di scambio (meglio anche R-951R4-2, con `Path.resolve()` non stretto al posto di `_percorso_reale`), poi una nuova review.

Memoria: riga #951-R4 e 2 lezioni aggiunte in `/home/user/Gas/.claude/agents/memoria_revisore.md`, committate da sole (c86add50). L'indice sotto review non è stato toccato.

### Review #952-R4 (APPROVATO CON RISERVE, diff sha256 40bb048c)

## VERDETTO: APPROVATO CON RISERVE

Review #952-R4, cioè la seconda revisione dopo il BOCCIATO #951-R4.
- Diff staged: 2 file, +433/−4. Lo sha256 è 40bb048c, uguale all'inizio e alla fine della review.
- Letture obbligatorie rifatte: CLAUDE.md, la parte iniziale di reports/stato_progetto.md (invariato rispetto a HEAD) e la coda della memoria.
- Test sull'indice esportato: 48 passed.
- Sonde in `/tmp/claude-0/s/783638956785/scratchpad/sonde951/` (sonda.py, sigterm.py, sonda952.py, mutanti952.py).

**Elementi esaminati**
- `modules/backup/cifrato.py:466` — `dest` si crea sempre con mkdir esclusiva. Rischio: B-951R4-1, cioè `dest` che nasce durante l'attach. Esito: **ok, chiusa**. Ho rifatto le sonde della #951:
  - `dest` creata come collegamento verso i file vivi: FileExistsError, il `.env` vivo resta «VIVO».
  - `dest` creata come cartella di altri: il ripristino si rifiuta e `suo.txt` resta intatto.
  - Mutanti «exist_ok» e «dest_creata sempre vera»: uccisi da `tests/test_unit_backup_cifrato.py:587`.
- `modules/backup/cifrato.py:389` — `_togli_create`: rmtree solo su una `dest` creata da noi, sulle superiori solo rmdir. Rischio: togliere roba di altri. Esito: **ok nel codice, riserva sui test**.
  - Sonda A: superiori create da noi, poi `dest` di altri che nasce prima della mkdir. La rmdir fallisce e nulla viene tolto.
  - Sonda B: la mkdir di una superiore fallisce a metà. La superiore già creata viene tolta.
  - Riserva sui test qui sotto (R-952R4-2).
- `modules/backup/cifrato.py:342` e `modules/backup/cifrato.py:334` — `_in_sincronizzata` con realpath, casefold e st_dev/st_ino. Rischio: R-951R4-2 e R-951R4-3. Esito: **ok, chiuse**.
  - `..` dopo un collegamento: rifiutato (`tests/test_unit_backup_cifrato.py:608`).
  - Il mutante che toglie realpath nei due livelli insieme viene ucciso; i mutanti su un livello solo sopravvivono, perché i due livelli si coprono a vicenda.
  - Il mutante «casefold tolto» viene ucciso da `tests/test_unit_backup_cifrato.py:624`.
- `modules/backup/cifrato.py:238` — SIGHUP aggiunto a SIGTERM. Rischio: interazione col gestore ereditato. Esito: **riserva R-952R4-1**.
  - SIGTERM con un `subprocess.run` vero, sia in crea sia in ripristina: SystemExit(143) in 0,5 s, figlio ucciso, cartella temporanea vuota, gestore rimesso.
  - Mutanti chiusi qui: O_EXCL (`tests/test_unit_backup_cifrato.py:636`), unlink del provvisorio (`tests/test_unit_backup_cifrato.py:648`), pulizia lato ripristino (`tests/test_unit_backup_cifrato.py:658`) e gestori non rimessi: tutti uccisi. R-951R4-4 è chiusa.

**Riserve (da tracciare in stato_progetto.md)**
- **R-952R4-1 BASSA**: il gestore si installa anche sopra un SIG_IGN ereditato. Con `nohup python gas.py backup cifrato`, prima un SIGHUP veniva ignorato, ora ferma il backup (sonda: SystemExit 129). Correzione: installarlo solo se `signal.getsignal(sg) is signal.SIG_DFL`.
- **R-952R4-2 BASSA (test)**: due mutanti restano vivi.
  - «superiori con rmtree»: il test parametrico fa creare le superiori all'iniettore, non a noi, quindi la sua docstring promette più di quanto prova. Va aggiunta una variante che avvolge `_crea_superiori_0700` e crea `dest` dopo, come nella sonda A.
  - «append prima di mkdir»: manca un test con la mkdir di una superiore che fallisce, come nella sonda B.
- **COSMETICHE**:
  - `_in_sincronizzata` prende solo OSError (`modules/backup/cifrato.py:367`): un NUL nel percorso fa uscire una ValueError da `ripristina_backup_cifrato`. Dalla CLI non può succedere; HEAD la prendeva dentro il try. Aggiungere ValueError.
  - Sopravvivono «nel dubbio False» e il livello st_dev/st_ino preso da solo.
  - casefold rifiuta `~/documents` anche su Linux: direzione sicura.

**Rischi esplicitamente esclusi (non verificati)**
- Suite del kernel di questo giro: non l'ho vista finire (`kernel_bk3.txt` è in corso). Il commit va fatto solo con la riga «^exit=0» e 0 FAIL. Il diff non tocca gas.py; il giro #951 dava 1271/0.
- Comportamento su APFS vero (maiuscole, normalizzazione Unicode, livello inode): qui non è riproducibile, perché il disco distingue le maiuscole.
- hdiutil vero ucciso durante l'attach: già escluso nella #951.

Memoria: riga #952-R4 e 1 lezione aggiunte in `/home/user/Gas/.claude/agents/memoria_revisore.md`, committate da sole (1e34d3a7). L'indice sotto review non è stato toccato.

### Review #953-R4 (APPROVATO CON RISERVE, diff di de3818cd, sha256 232e56ab)

## VERDETTO: APPROVATO CON RISERVE

Review #953-R4: chiusura delle riserve della #952.
- Diff staged: 2 file, +500/−4. Lo sha256 è 232e56ab, uguale all'inizio e alla fine della review.
- Letture obbligatorie: lo stato è invariato rispetto a HEAD. Ho riletto la coda della memoria.
- Test sull'indice esportato: 52 passed.
- Sonde rifatte sull'indice (`/tmp/claude-0/s/783638956785/scratchpad/sonde951/`):
  - SIGTERM con un `subprocess.run` vero, in crea e in ripristina: SystemExit(143), figlio ucciso, cartella temporanea vuota.
  - Sonda A, `dest` di altri nata dopo le nostre superiori: il suo file resta.
  - Sonda B, mkdir di una superiore che fallisce a metà: la superiore già creata viene tolta.
- Mutanti: 12 uccisi su 19.

**Elementi esaminati**
- `modules/backup/cifrato.py:242` — il gestore si installa solo sopra SIG_DFL. Rischio: R-952R4-1 (`nohup`). Esito: **ok, chiusa**.
  - Sonda con SIGHUP già ignorato: resta ignorato, niente SystemExit, e dopo c'è di nuovo SIG_IGN.
  - Il mutante «filtro tolto» viene ucciso da `tests/test_unit_backup_cifrato.py:722`.
- `tests/test_unit_backup_cifrato.py:679` e `tests/test_unit_backup_cifrato.py:700` — i test delle sonde A e B. Rischio: R-952R4-2. Esito: **ok, chiusa**. Uccidono «superiori con rmtree» e «append prima di mkdir».
- `modules/backup/cifrato.py:370` — `except (OSError, ValueError)`. Esito: **ok**. Con un NUL nel percorso la funzione non solleva più (`tests/test_unit_backup_cifrato.py:734`); il mutante «ValueError tolto» viene ucciso.
- `modules/backup/cifrato.py:225` — ripristino del gestore di prima. Rischio: test che dipendono dall'ordine. Esito: **riserva R-953R4-1**.
  - Il codice rimette il gestore (sonda: «gestore rimesso: True»).
  - Però il mutante «gestori non rimessi», ucciso alla #952, ora sopravvive sul file intero (52 passed). Muore solo lanciando da soli `tests/test_unit_backup_cifrato.py:473` o `tests/test_unit_backup_cifrato.py:671` con `-k`.
  - Causa: col filtro SIG_DFL, il gestore lasciato da un test precedente non viene reinstallato, e `vecchio` letto dal processo è proprio quel gestore lasciato.

**Riserve (da tracciare in stato_progetto.md)**
- **R-953R4-1 BASSA (test, indebolimento portato dal filtro)**: nei due test di ripristino del gestore va messo SIG_DFL esplicito all'inizio (try/finally), poi va controllato `is signal.SIG_DFL` dopo la chiamata. Così il test SIGHUP non dipende più da un runner che ignora SIGHUP.
- **COSMETICHE**:
  - Il mutante «is not SIG_IGN» sopravvive: il commento «gestito da chi ci chiama resta com'era» non è provato da nessun test.
  - Un percorso con NUL riceve il messaggio «sincronizzata con iCloud», che è fuorviante. Dalla CLI non può succedere.
  - Sopravvivono come prima il livello st_dev/st_ino preso da solo, «nel dubbio False» e il chmod delle superiori.

**Rischi esplicitamente esclusi (non verificati)**
- La suite del kernel in `kernel_bk3.txt` risulta finita con `exit=0` e 1271 PASS, 0 FAIL. È partita alle 16:41, quindi probabilmente sul codice della #952 e non su questo indice (16:46). Il delta della #953 tocca solo `modules/backup` e il suo test, non gas.py.
- Comportamento su APFS vero (maiuscole, normalizzazione) e hdiutil vero ucciso durante l'attach: non riproducibili qui, come nella #951 e nella #952.

Memoria: riga #953-R4 e 1 lezione aggiunte in `/home/user/Gas/.claude/agents/memoria_revisore.md`, committate da sole (fb2d4dbd). L'indice sotto review non è stato toccato.

### Review #954-R4 (APPROVATO CON RISERVE, diff di cb784fc4, sha256 2a02ced6)

## VERDETTO: APPROVATO CON RISERVE

Review #954-R4 sulla PR #462: la MEDIA e le 2 BASSE del secondo passaggio di sicurezza, più la mia R-953R4-1.
- Diff staged: 2 file, +205/−38, sopra 2082bc10. Lo sha256 è 2a02ced6, uguale all'inizio e alla fine della review.
- Letture obbligatorie: lo stato è invariato rispetto a HEAD (riga #462); ho riletto la coda della memoria.
- Test sull'indice esportato: 59 passed. Nessun altro chiamante delle funzioni cambiate.
- Mutanti nuovi: 11 uccisi su 14. Rifatti anche tutti quelli dei giri #951–#953.
- Sonde in `/tmp/claude-0/s/783638956785/scratchpad/sonde951/` (secondo.py, lavoro_link.py, sigterm.py, mutanti954.py).

**Elementi esaminati**
- `modules/backup/cifrato.py:201` — `_cartella_lavoro`: mkdir 0700, poi lstat, che rifiuta collegamento, non-cartella, uid diverso e bit 077. Rischio: la MEDIA, cioè cancellare `gas-backup-*` di altri programmi. Esito: **ok, chiusa**.
  - La pulizia guarda solo dentro la cartella di lavoro e solo i nomi fatti da mkdtemp (`modules/backup/cifrato.py:66`).
  - Uccisi i mutanti: startswith, pulizia nella tmp di sistema, controllo uid tolto, bit 077 tolti, cartella di lavoro non controllata nel ripristino.
  - «ISLNK tolto» è equivalente: lo stesso caso lo ferma `!S_ISDIR` su lstat.
- `modules/backup/cifrato.py:214` — il controllo usa lstat. Rischio: un collegamento seguito. Esito: **riserva R-954R4-1**.
  - Il mutante «lstat→stat» sopravvive: il caso «link» di `tests/test_unit_backup_cifrato.py:771` punta ad `altrove` con permessi 0755, quindi lo ferma il controllo dei bit e non lstat.
  - Sonda: un collegamento verso una cartella nostra 0700 viene rifiutato dal codice e accettato dal mutante.
- `modules/backup/cifrato.py:326` — mkdtemp del backup con `dir=lavoro`. Rischio: le copie in chiaro del backup restano fuori dalla pulizia. Esito: **riserva R-954R4-2**.
  - Il mutante «mkdtemp senza dir» nel backup sopravvive. Lo stesso mutante sul ripristino (`modules/backup/cifrato.py:478`) invece viene ucciso.
  - Se il backup tornasse a lavorare nella tmp di sistema, i suoi resti (il `.env` in chiaro) non verrebbero mai tolti, perché la pulizia guarda solo in gas-lavoro.
- `modules/backup/cifrato.py:261` — dal primo segnale il gestore passa a SIG_IGN. Rischio: la BASSA 2. Esito: **ok, chiusa**.
  - Sonda vera: SIGTERM durante un attach (sleep 30), poi un secondo SIGTERM durante un detach vero (sleep 1). Il secondo viene ignorato e il detach finisce. Risultato: SystemExit(143) in 1,3 s, cartella di lavoro vuota, SIG_DFL rimesso.
  - Mutante ucciso da `tests/test_unit_backup_cifrato.py:801`.
- `modules/backup/cifrato.py:536` — ismount prima di scegliere tra detach e rmtree. Rischio: la BASSA 3. Esito: **ok, chiusa**. Il mutante viene ucciso da `tests/test_unit_backup_cifrato.py:820`.
- `tests/test_unit_backup_cifrato.py:477` e `tests/test_unit_backup_cifrato.py:678` — SIG_DFL forzato all'inizio dei test. Rischio: R-953R4-1. Esito: **ok, chiusa**. «gestori non rimessi» ora viene ucciso sul file intero (3 failed).

**Riserve (da tracciare in stato_progetto.md)**
- **R-954R4-1 BASSA (test)**: nel caso «link» di `test_cartella_di_lavoro_non_sicura_rifiutata` mettere `altrove` a 0700. Così il bersaglio passerebbe tutti gli altri controlli e solo lstat lo può fermare.
- **R-954R4-2 BASSA (test)**: legare la cartella di lavoro del backup a gas-lavoro. Per esempio, nel finto `create` controllare che `-srcfolder` stia sotto `temp`.
- **COSMETICHE**:
  - `prima: dict` senza tipi (`modules/backup/cifrato.py:256`, §4).
  - Il SIG_IGN messo da `_esci` passa anche a `hdiutil detach` lanciato nel finally, perché `restore_signals` rimette solo SIGPIPE e XFSZ. Innocuo: resta il timeout.
  - Eventuali resti della versione #452 nella tmp di sistema non vengono più puliti. Probabilmente non ce ne sono: secondo lo stato il primo backup vero non è ancora stato fatto.
  - Sopravvive ancora «is not SIG_IGN»: il commento «gestito da chi ci chiama» non è provato. Restano vivi anche gli equivalenti già noti.

**Rischi esplicitamente esclusi (non verificati)**
- Sul Mac un montaggio che si completa DOPO il controllo ismount (helper di hdiutil asincrono) resta una corsa possibile. In quel caso rmtree con ignore_errors entra in un montaggio di sola lettura e la pulizia del giro dopo lo salta. Non riproducibile qui.
- APFS vero: non riproducibile qui.
- La suite del kernel in `kernel_bk4.txt` è ancora in corso: committare solo con «^exit=0» e 0 FAIL.

Memoria: riga #954-R4 e 1 lezione aggiunte in `/home/user/Gas/.claude/agents/memoria_revisore.md`, committate da sole (257147fa). L'indice sotto review non è stato toccato.

### Review #962-merge (merge 8f423493, main 5ff8b57e)

## VERDETTO: APPROVATO

Review #962-merge: merge in corso di origin/main 5ff8b57e dentro claude/backup-cifrato-riserve.
- PR #462, HEAD 78140ea4, base 355cd0dc.
- Lo sha256 del diff staged è c6ead4fa, uguale all'inizio e alla fine della review.
- Letture obbligatorie: CLAUDE.md in contesto; stato e memoria letti nell'indice.

**Elementi esaminati**
- `modules/backup/cifrato.py:1` e `tests/test_unit_backup_cifrato.py:1` — il codice della fetta. Rischio: codice cambiato dal merge, o modifiche di main perse. Esito: **ok**.
  - Identici a HEAD, cioè al codice delle review #951–#954.
  - Main non li tocca dalla base (diff 355cd0dc..5ff8b57e vuota), quindi tenere la versione del ramo non perde nulla. Vale lo stesso per `reports/setup_backup_cifrato.md`.
  - I report di sessione sono quelli di HEAD (regola 3).
- `gas.py:6989` — `backup_cifrato_cmd`, il chiamante. Esito: **ok**. gas.py è identico a main e non è nel diff verso main.
- Indice confrontato con main: differiscono solo gli 8 file attesi. 0 voci non risolte.
- `reports/stato_progetto.md:1` — stato. Esito: **ok**. Rispetto a main cambia SOLO la riga «Backup cifrato R4 (#452)», identica byte per byte a quella di HEAD.
- `.claude/agents/memoria_revisore.md:1` — memoria. Esito: **ok**.
  - Rispetto a main: +11/−0, cioè le righe #951–#955 con le loro 6 lezioni.
  - I 3 caratteri U+2028 di main restano.

**Rischi esplicitamente esclusi (non verificati)**
- La suite del kernel sul merge (`kernel_462b.txt`) è in corso: va chiuso solo con «^exit=0» e 0 FAIL.
- I 59 passed dei test del backup sul merge sono un tuo dato: non li ho rilanciati, i file sono identici a quelli già provati nella #955.
- Il «verdetto incoerente» del bot non l'ho visto: riguarda il bot, non questo merge.

Memoria: riga #962-merge aggiunta al working tree di `/home/user/Gas/.claude/agents/memoria_revisore.md` (+1/−0, aperto con `newline=""`). NON è in staging e NON è salvata in git (merge in corso): va salvata dopo la chiusura del merge. L'indice sotto review non è stato toccato.

### Review #955-R4-merge (APPROVATO CON RISERVE, merge 80b129be, sha256 942c799b)

## VERDETTO: APPROVATO CON RISERVE

Review #955-R4-merge: merge in corso di origin/main 355cd0dc (#447 R6 C-pin) dentro claude/backup-cifrato-riserve.
- PR #462, HEAD eda38afa, base 23d7b1e5.
- Diff staged: 6 file, +180/−38. Lo sha256 è 942c799b, uguale all'inizio e alla fine della review.
- Letture obbligatorie fatte: CLAUDE.md in contesto, stato (riga #462 e riserve R4), coda della memoria.

**Elementi esaminati**
- `gas.py:1` e `tests/test_unit_kernel.py:1` — i file arrivati solo da main. Rischio: una risoluzione che li altera. Esito: **ok**.
  - Il blob nell'indice è identico a 355cd0dc. Il ramo non li tocca da base a HEAD (lista verificata).
  - Il delta di main su gas.py (+27) non tocca il backup (grep «backup|cifrat» vuoto).
  - Identici a main anche `reports/bacheca.md` e `reports/roadmap.md`.
- `modules/backup/cifrato.py:201` e `tests/test_unit_backup_cifrato.py:752` — i file del solo ramo. Rischio: codice della fetta cambiato dal merge. Esito: **ok**.
  - Blob identici a HEAD, cioè al codice revisionato nella #954. Identica a HEAD anche la guida.
  - Sull'indice unito esportato: 59 passed.
  - `reports/handoff.md`, `reports/ultimo_report.md` e `reports/diff_sessione.md` sono la versione del ramo (regola 3).
- Controlli generali: 0 voci non risolte (`ls-files -u` vuoto), 0 marcatori di conflitto nell'indice.
- `.claude/agents/memoria_revisore.md:2088` — unione a mano della memoria. Rischio: unione non esatta. Esito: **riserva R-955-1**.
- `reports/stato_progetto.md:33` e la riga «Backup cifrato R4 (#452)» delle riserve. Rischio: lo stato dice cose non vere. Esito: **riserve R-955-2 e R-955-3**.

**Riserve**
- **R-955-1 BASSA (memoria)**: l'indice non è l'unione esatta dei due lati.
  - Ha 2103 righe contro le 2101 attese (HEAD + main − base): la riga #935-R4 e la sua lezione ci sono due volte. Main le aveva spostate, il ramo no, e l'unione le ha tenute entrambe.
  - Ho tolto la seconda copia SOLO nel working tree, insieme alla mia riga #955. Ho verificato: working tree meno le righe #955 = esattamente HEAD + main − base, con una sola #935-R4.
  - Due strade:
    - (a) committare il merge con l'indice approvato (hash 942c799b), poi committare la memoria del working tree con `bash scripts/commit_memoria_revisore.sh`. La memoria non è nel perimetro, quindi non serve un'altra review.
    - (b) rimettere in staging la memoria prima del merge: l'hash cambia, quindi serve un nuovo `segna_review_ok`, cioè un'altra review.
- **R-955-2 BASSA (stato)**: la V-2 del bot #452 è scritta come «chiusa dalla #462», ma lo è solo in parte.
  - Il codice rifiuta Documenti, Scrivania e iCloud Drive, ma non la cartella delle copie quando `GAS_BACKUP_CIFRATO_DIR` punta fuori da iCloud (es. `~/Library/CloudStorage` di Dropbox o Google Drive, anche quella sincronizzata).
  - La riga poi ripete «oggi il divieto è solo nella guida», che contraddice la chiusura.
  - Scrivere «chiusa in parte: resta la cartella delle copie fuori da iCloud» e tracciare il resto: un rifiuto di `dest` dentro `cartella()` in una fetta futura.
- **R-955-3 BASSA (stato, ereditata da main)**: il titolo dice «Su main (23d7b1e5)», la #447 risulta ancora tra le «PR aperte» (`reports/stato_progetto.md:33`) e manca dalle mergiate del 10-12. Il file è a 110 righe. Da sistemare a /fine-task.

**Rischi esplicitamente esclusi (non verificati)**
- La suite del kernel sull'indice unito (`kernel_bk5.txt`) è in corso: va committato solo con «^exit=0» e 0 FAIL. Il giro bk4 sul ramo prima del merge dava 1271 PASS, 0 FAIL, exit=0. Non ho rilanciato main puro.
- Il contenuto di #447 (gas.py, T del pin) non è rivisto qui: è stato revisionato nella sua PR (#930-CN, #931-CN). Ho verificato solo che arriva identico.

Memoria: riga #955-R4-merge e 1 lezione aggiunte al working tree di `/home/user/Gas/.claude/agents/memoria_revisore.md` (insieme alla rimozione del doppione). NON sono in staging e NON sono committate: col merge in corso il commit parziale non è possibile. Vanno committate dopo il commit del merge con `bash scripts/commit_memoria_revisore.sh`. L'indice sotto review non è stato toccato.

## §5 DELTA TEST DEL MOTORE

- `tests/test_unit_backup_cifrato.py`: 30 → 59 test, `59 passed in 1.33s` (anche sull'albero del merge).
- `tests/test_unit_kernel.py` sull'albero del merge con main 5ff8b57e:

```
=== RIEPILOGO: 1304 PASS, 0 FAIL ===
exit=0
```

Sul merge con la #447 era `=== RIEPILOGO: 1280 PASS, 0 FAIL ===`.

Prima del merge, su cb784fc4: `=== RIEPILOGO: 1271 PASS, 0 FAIL ===`, `exit=0`.

## §6 STATO CI

Run sul branch `claude/backup-cifrato-riserve` al momento della scrittura:

```
48687521973	verifica-bot	completed/success	106a5ac0
48687520167	CI	completed/success	106a5ac0
48600885683	verifica-bot	completed/success	78140ea4
```

Mappatura commit→run:
- `78140ea4` (fine-task del secondo passaggio): CI 48600882724 e verifica-bot 48600885683, success (il check del bot su quello SHA, secondo M1, dava «verdetto incoerente»: si rilancia sulla nuova testa).
- `9c0e3ce5`: CI 48600659207 success, verifica-bot 48600660867 annullato.
- i commit precedenti: run nell'handoff a `78140ea4`, non fra le ultime 4 elencate.
- il merge `8f423493` e la memoria `43808e79`: pushati con `106a5ac0`, nessuna run propria.
- `106a5ac0` (fine-task del secondo riallineamento): le run su quello SHA elencate qui sopra.
- il merge con main 28332bce: nessuna run su questo SHA, perché si pusha insieme al commit di fine-task.
- commit di fine-task (questo file): run non ancora disponibile alla scrittura dell'handoff.

## §7 RISERVE APERTE

- **R-954R4-1 BASSA (test)**: nel caso «link» di `test_cartella_di_lavoro_non_sicura_rifiutata` il bersaglio deve essere 0700, così solo lstat lo ferma.
- **R-954R4-2 BASSA (test)**: legare la cartella di lavoro del backup a `gas-lavoro` (mutante «mkdtemp senza dir» nel backup vivo).
- **R-955-2 BASSA**: la destinazione del ripristino dentro la cartella delle copie non è rifiutata quando `GAS_BACKUP_CIFRATO_DIR` punta fuori da iCloud (Dropbox, Google Drive).
- **Bot cb784fc4 V-2 BASSA**: un primo segnale durante un `finally` di pulizia già in corso interrompe `rmtree`.
- **Bot cb784fc4 V-3 BASSA**: resti delle versioni precedenti nella cartella temporanea non più puliti (nota nella guida); `gas-lavoro-<uid>` occupabile da un altro utente su /tmp condivisa.
- **Verifica esterna cf33e2cd V-2/V-3 BASSE**: cartella vuota 0700 se il segnale arriva tra una mkdir e la sua registrazione; pulizia solo per mtime (backup fermo oltre un'ora).
- **Secondo passaggio claude.ai su 9c0e3ce5 (OK, via M1), 3 BASSE per una fetta successiva**: (1) `_esci` itera su `prima`, che al primo segnale può essere ancora vuoto, deve iterare su `segnali`; (2) `gas-lavoro-<uid>` dell'utente con permessi più larghi di 0700 blocca il backup per sempre, chmod 0700 dopo il lstat; (3) segnale durante il `rmtree` nel `finally` di `_crea_con_cartella`, residuo accettato.
- Cosmetiche #953/#954 in `reports/stato_progetto.md`. Non provato: APFS vero, `hdiutil` vero ucciso durante l'attach, montaggio asincrono dopo `ismount`.

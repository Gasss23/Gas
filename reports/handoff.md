# HANDOFF — Dossier di fine sessione

**Sessione:** 2026-12-10 — Backup cifrato: riserve BASSE del secondo passaggio di sicurezza #452 (sotto-chat di M1)

---

## §0 DECISIONI UMANE RICHIESTE

1. Merge della PR #462 (https://github.com/Gasss23/Gas/pull/462): revisore APPROVATO CON RISERVE (solo BASSE), serve il sì dell'operatore via M1.
2. Fetta di sicurezza: secondo passaggio indipendente nella chat claude.ai col link della PR #462.

---

## §1 SCOPE & ESITO FETTE

- **Fetta 1 — cartelle temporanee rimaste se il processo viene ucciso (cifrato.py:205-209 e 235)**: `FATTA`
  Pulizia all'avvio di quelle più vecchie di 1 ora; SIGTERM/SIGHUP → `SystemExit` (solo sopra SIG_DFL).
- **Fetta 2 — provvisorio `.gas-<data>.dmg.tmp-<pid>` in iCloud che seguiva i collegamenti (cifrato.py:219-224)**: `FATTA`
  `os.open(O_CREAT|O_EXCL|O_NOFOLLOW, 0o600)` + copia dei byte; tolto se la copia fallisce.
- **Fetta 3 — ripristino fallito a metà, superiori 0700, rifiuto di Documenti/Scrivania/iCloud (cifrato.py:261-305, bot #452 V-1)**: `FATTA`
  `dest` con mkdir esclusiva, rmtree solo su `dest` creata da questa chiamata, superiori create una alla volta e tolte solo con rmdir.

---

## §2 GIT DIFF --STAT (sessione)

```
 .claude/agents/memoria_revisore.md |   7 +++++++
 modules/backup/cifrato.py          | 187 +++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++----
 reports/diff_sessione.md           |  15 ++++++++-------
 reports/handoff.md                 | n/d
 reports/setup_backup_cifrato.md    |   4 ++--
 reports/stato_progetto.md          |   3 ++-
 reports/ultimo_report.md           |  32 ++++++++++++--------------------
 tests/test_unit_backup_cifrato.py  | 317 +++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++
```

NB: regola «n/d» (operatore, 2026-10-24): il conteggio di `reports/handoff.md` non è misurabile mentre lo si scrive, e la riga di totale è tolta.

## §3 GIT LOG --ONELINE (sessione)

```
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

Commit nel perimetro: de3818cd (modules/backup/cifrato.py, tests/test_unit_backup_cifrato.py). Tre giri sullo stesso lavoro: #951-R4 (BOCCIATO, diff precedente), #952-R4 e #953-R4 (quest'ultimo sul diff committato, sha256 232e56ab). Verdetti integrali:

### Review #951-R4 (BOCCIATO, diff precedente sha256 9ace585f)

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

### Review #953-R4 (APPROVATO CON RISERVE, diff committato sha256 232e56ab)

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

## §5 DELTA TEST DEL MOTORE

- `tests/test_unit_backup_cifrato.py`: 30 → 52 test (22 nuovi; corretto dopo la V-1 della verifica esterna, che aveva trovato «31 → 52, 21 nuovi»), `52 passed in 1.32s`.
- `tests/test_unit_kernel.py` (gas.py non toccato), run sul diff della #952:

```
=== RIEPILOGO: 1271 PASS, 0 FAIL ===
exit=0
```

Il delta della #953 tocca solo `modules/backup/cifrato.py` e il suo test.

## §6 STATO CI

Run sul branch `claude/backup-cifrato-riserve` (via `gh api .../actions/runs?branch=...`) al momento della scrittura:

```
48597675032 verifica-bot cf33e2cd in_progress null pull_request_target
48597664348 CI cf33e2cd in_progress null push
48597388547 verifica-bot 564d40b0 completed cancelled pull_request_target
48597375870 verifica-bot 564d40b0 completed skipped pull_request_target
48597301354 CI 564d40b0 in_progress null push
```

Mappatura commit→run:
- c86add50, 1e34d3a7, fb2d4dbd, de3818cd: nessuna run su questo SHA (pushati insieme a 564d40b0, la run testa solo l'albero di testa).
- 564d40b0: CI 48597301354 (in corso alla scrittura); verifica-bot 48597388547 annullato (superato dal push successivo).
- e5bdfa90 (merge di main): nessuna run su questo SHA (pushato insieme a cf33e2cd).
- cf33e2cd: CI 48597664348 (in corso alla scrittura; la verifica esterna ha visto handoff-check success), verifica-bot 48597675032 (in corso).
- Commit di fine-task che corregge il conteggio dei test: run non ancora disponibile alla scrittura dell'handoff.

## §7 RISERVE APERTE

- **R-953R4-1 BASSA (test)**: i due test sul ripristino del gestore di segnale devono forzare SIG_DFL all'inizio (try/finally) e controllare `is signal.SIG_DFL` dopo; oggi il mutante «gestori non rimessi» sopravvive sul file intero. Tracciata in `reports/stato_progetto.md`.
- Cosmetiche #953: il caso «gestito da chi ci chiama» non ha test (mutante «is not SIG_IGN» vivo); un percorso con NUL riceve il messaggio «sincronizzata con iCloud»; vivi il livello st_dev/st_ino da solo, «nel dubbio False» e il chmod delle superiori.
- Verifica esterna (https://github.com/Gasss23/Gas/pull/462#issuecomment-7593522422), APPROVATO CON RISERVE, solo BASSE: V-1 conteggio test (corretta in §5); **V-2 BASSA** un `SystemExit` da segnale tra `c.mkdir()` e `create.append(c)`, o tra `dest.mkdir()` e `dest_creata = True`, lascia una cartella vuota 0700 (nessun file in chiaro); **V-3 BASSA** `_pulisci_temporanee_vecchie` guarda solo l'mtime: un backup fermo oltre un'ora (Mac in stop) può perdere la sua cartella `gas-backup-*` per mano di un secondo processo, backup fallito senza perdita di dati vivi; V-4 = R-953R4-1.
- Non provato: APFS vero (maiuscole, normalizzazione Unicode) e `hdiutil` vero ucciso durante l'attach.

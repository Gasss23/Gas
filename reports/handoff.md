# HANDOFF — Dossier di fine sessione

**Sessione:** 2026-12-15 — R4: riserve minori del backup cifrato (PR #482, sotto-chat di M1)

---

## §0 DECISIONI UMANE RICHIESTE

1. Merge della PR #482 (https://github.com/Gasss23/Gas/pull/482). Numero e URL vengono dall'API (`gh api repos/Gasss23/Gas/pulls`, POST dello stesso giro). Tocca il motore (`modules/backup/cifrato.py`), quindi il merge lo decide l'operatore, tramite M1, secondo la regola di CLAUDE.md §10.

---

## §1 SCOPE & ESITO FETTE

- **Fetta 1 — secondo passaggio di M1 sulla #477 (4 BASSE)**: `FATTA`. Contiene:
  - avviso se la cartella di lavoro resta, anche dopo un segnale;
  - S470-1 documentata;
  - «nessun file da salvare» cita le regole illeggibili;
  - test di unlink e `rmtree` che falliscono insieme, e del ripristino con le sole regole come collegamento.
- **Fetta 2 — S470-1**: `FATTA`. Un commento in `_prepara`. Un test prova che nell'immagine finisce un file vero 0600, che il bersaglio resta 0644 e che il ripristino rimette un file 0600.
- **Fetta 3 — R-983R4-1**: `FATTA`. Finto `os.lstat` e `caplog`.
- **Fetta 4 — R-954R4-1 e R-954R4-2**: `FATTA`.
- **Fetta 5 — secondo passaggio claude.ai sulla #462, 3 BASSE**: `FATTA`.
  - `_esci` guarda i gestori installati.
  - Riparazione a 0700 con fstat e fchmod.
  - Avviso del residuo dopo un segnale.
- **Fetta 6 — bot #462 V-2, provvisorio orfano**: `FATTA` in parte. Si toglie un orfano col mio PID, file vero, mio e più vecchio di un'ora. La premessa del bot era vera solo in parte.
- **Fetta 7 — cosmetica #953, «gestito da chi ci chiama»**: `FATTA`. Ha un test.
- **V-2 della #476**: `DEFERITA` — è della macchina del bot e va nella #480.
- **Altri residui**: `DEFERITA` — fuori scope, concordato col revisore #985-R4, tutti in `reports/stato_progetto.md`. Sono:
  - segnali sospesi durante la pulizia;
  - verifica esterna #462 V-2 e V-3;
  - R-955-2;
  - cosmetiche #929, #932, #934 e #954.

---

## §2 GIT DIFF --STAT (sessione)

```
 .claude/agents/memoria_revisore.md |   6 ++++++
 modules/backup/cifrato.py          |  80 +++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++---------
 reports/diff_sessione.md           |  21 +++++++++++++++------
 reports/handoff.md                 | n/d
 reports/stato_progetto.md          |  33 +++++++++++++++++++--------------
 reports/ultimo_report.md           |  48 +++++++++++++++++++++++++++++++++++++-----------
 tests/test_unit_backup_cifrato.py  | 242 ++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++------
```

NB (regola «n/d»): il conteggio di `reports/handoff.md` non si può misurare mentre lo si scrive. Per questo la sua riga dice n/d e la riga di totale è tolta. Gli altri conteggi vengono da `git diff --cached --stat=400 d441e4d4`, con i report già in stage. La base è il merge-base con main dopo il riallineamento.

## §3 GIT LOG --ONELINE (sessione)

```
f560ea84 Merge di origin/main d441e4d4 (#484, solo documenti) nel ramo della #482: stato unito a mano (regola 3), log di sessione del ramo; verdetti su 9121bba6 e secondo passaggio di M1 nello stato
9121bba6 docs(fine-task): riserve minori del backup cifrato (R4) — report, handoff e stato (PR #482)
00d827c5 Merge di origin/main ffa92163 (#468, solo documenti) nel ramo delle riserve minori del backup (PR #482): memoria del revisore unita (regola 3)
3bd83ac9 fix(r4): riserve minori del backup cifrato — avviso se la cartella di lavoro resta, cartella troppo aperta riportata a 0700, provvisorio orfano tolto, segnali durante la registrazione, test sui collegamenti e sul lstat (secondo passaggio di M1 su #477, S470-1, R-983R4-1, R-954R4-1/2, #462)
e0ae79ba chore(revisore): memoria review #986 — APPROVATO CON RISERVE
851c0054 chore(revisore): memoria review #985 — APPROVATO CON RISERVE
```

NB: il commit di fine-task che contiene questo file non compare in questo log, per costruzione. 9121bba6 è il fine-task del primo giro. Due merge, nessuno tocca il perimetro:
- 00d827c5, merge di origin/main ffa92163 (#468, solo documenti): l'unico conflitto era la memoria del revisore, unita (regola 3);
- f560ea84, merge di origin/main d441e4d4 (#484, solo documenti): stato unito, log di sessione del ramo; porta nello stato i verdetti su 9121bba6 e il secondo passaggio di M1.

## §4 VERDETTO DEL REVISORE (per commit motore)

Il commit 3bd83ac9 è nel perimetro. Lo coprono due review: #985-R4 sul diff iniziale e #986-R4 sul delta che chiude le BASSE del #985. Verdetti integrali, incollati:

## VERDETTO: APPROVATO CON RISERVE

Review #985-R4. Diff in staging su `claude/backup-riserve-minori`, sopra d1297918: 2 file, +207/−12. Lo sha256 del diff è 63d9df2f, uguale prima e dopo la review; indice e working tree coincidono e `--check` è pulito. Non ho trovato nulla di bloccante: niente slicing della history, niente output di tool inventati, §9 rispettato (le funzioni nuove non sollevano mai e `_cartella_lavoro` solleva solo OSError, che `_lavoro_o_motivo` intercetta).

**Elementi del diff esaminati**
- `modules/backup/cifrato.py:302` — riporta a 0700 una gas-lavoro-<uid> troppo aperta. Apre la cartella con O_DIRECTORY|O_NOFOLLOW, controlla con fstat che sia la stessa (dev/ino) e dell'utente, poi fa fchmod. Rischio esaminato: cosa resta dentro una cartella che era aperta. — ok (analisi sotto)
- `modules/backup/cifrato.py:215` — `_togli_provvisorio_orfano`: toglie il provvisorio col mio PID se è un file vero, mio e più vecchio di un'ora. Rischio esaminato: la gara tra lstat e unlink. — ok (analisi sotto)
- `modules/backup/cifrato.py:466` — `_avvisa_se_resta` dopo `rmtree(ignore_errors=True)`, nel finally. Rischio esaminato: copre il residuo «segnale durante il rmtree»? — riserva R-985R4-1
- `modules/backup/cifrato.py:365` — `_esci` guarda i gestori installati invece di `prima`. Rischio esaminato: il segnale che arriva durante la registrazione e i gestori di chi ci chiama. — ok, con un test mancante (cosmetica)
- `modules/backup/cifrato.py:437` — la nota sui facoltativi non salvati dentro «nessun file da salvare». Ha un solo lettore, gas.py, che la stampa. — ok
- `tests/test_unit_backup_cifrato.py:1078` — test dell'avviso con il rmtree che non toglie niente. Rischio esaminato: prova davvero «unlink e rmtree che falliscono insieme»? — riserva R-985R4-2
- `tests/test_unit_backup_cifrato.py:1109` — regole messe come collegamento. Rischio esaminato: prova davvero che nell'immagine finiscono come «file vero»? — riserva R-985R4-3
- `tests/test_unit_backup_cifrato.py:779` — R-954R4-1, il bersaglio del caso «link» ora è 0700. — ok: il mutante lstat→stat in `_cartella_lavoro` ora muore sul caso [link]
- `tests/test_unit_backup_cifrato.py:1006` — finto `os.lstat` più caplog (R-983R4-1). — ok: il mutante lexists muore

**Prove eseguite sull'indice esportato**
- Suite del backup: 77 passed, in 4 giri.
- La stessa suite da utente non root, con USER impostato: 77 passed. Senza USER, nel mio ambiente cade [altri]; cade uguale a HEAD (getpass con un uid finto), quindi non dipende dal diff.
- Backup più CRM (-k backup/cifrat): 88 passed.
- I 7 mutanti dichiarati li ho rifatti: muoiono tutti.
- Mutanti che sopravvivono:
  - niente dev/ino;
  - niente controllo fstat;
  - chmod sul percorso;
  - open senza O_NOFOLLOW;
  - orfano senza S_ISREG;
  - orfano senza controllo dell'uid;
  - `_esci` senza `is _esci`;
  - `copyfile(..., follow_symlinks=False)` in `_copia_facoltativo`;
  - avviso con `exists()`.

**Punto 8, BASSA 2 (riparare invece di rifiutare): resta sicura.**
- Dopo la fchmod nessun altro può creare o rinominare voci nella cartella. Il permesso si controlla a ogni operazione: un descrittore o una cwd aperti prima non servono.
- I resti messi da altri mentre la cartella era aperta non vengono mai usati:
  - mkdtemp crea nomi casuali in modo esclusivo, quindi non riusa mai una voce già lì;
  - `_pulisci_temporanee_vecchie` fa rmtree solo su cartelle vere, dell'utente, col nome di mkdtemp, più vecchie di un'ora e non montate;
  - la pulizia gira dopo la riparazione.
- Le vecchie cartelle in chiaro di Gas erano 0700 (mkdtemp), quindi illeggibili anche mentre la cartella sopra era aperta. La riparazione non aggiunge esposizione: la chiude.
- Sonda: cartella 0777 con dentro un collegamento vecchio `gas-backup-abcdefgh` verso una cartella canarino, una cartella dell'uid 4321 con un file e un file `gas-ripristino-*`. Il backup riesce, nulla viene toccato e la cartella torna 0700.
- Se il proprietario non ha il permesso di lettura (es. 0377), l'os.open fallisce e il backup si ferma (chiuso nel dubbio).

**Punto 9, la gara: innocua.**
- unlink lavora sul nome e non segue mai i collegamenti. Una cartella con quel nome fa fallire l'unlink, e il fallimento va nel log.
- Il nome è riservato a questo processo (PID più secondo).
- Qualunque cosa compaia dopo l'unlink la ferma O_CREAT|O_EXCL|O_NOFOLLOW, con un KO come prima.
- Il caso peggiore è un backup KO, senza toccare dati fuori da quel nome.

**Riserve BASSE**
- **R-985R4-1 BASSA** (va dentro; risponde al «dimmi se va dentro»). Un segnale durante il rmtree fa uscire una SystemExit dal rmtree e salta `_avvisa_se_resta` (sonda: nessun avviso, `gas-backup-*` resta). Il residuo «accettato, ora con avviso» quindi non ha l'avviso.
  - Rimedio: `try: shutil.rmtree(...) finally: _avvisa_se_resta(tmp_dir)` a `modules/backup/cifrato.py:465`.
  - Sonda col rimedio: 77 passed, e con un rmtree che solleva SystemExit l'avviso viene scritto.
  - La sospensione dei segnali resta fuori.
- **R-985R4-2 BASSA** (test). `tests/test_unit_backup_cifrato.py:1078` dice «BASSA 4: unlink e rmtree che falliscono insieme», ma l'unlink non fallisce e il backup riesce (`finale is not None`).
  - Test proposto, provato: chmod e `Path.unlink` delle regole che falliscono più un rmtree finto che non fa niente.
  - Risultato atteso: KO, nel log sia «il backup si ferma» sia «non si è tolta del tutto», e `gas-backup-*/dati/gas_regole.md` ancora lì in chiaro.
  - Passa sull'indice.
- **R-985R4-3 BASSA** (test). `tests/test_unit_backup_cifrato.py:1109` non prova «file vero» nell'immagine, perché il finto `_Mac` legge attraverso i collegamenti. Il mutante `copyfile(src, dest, follow_symlinks=False)` passa 77 su 77.
  - Quel mutante fa anche la chmod 0600 sul file vero dell'operatore, e su un Mac vero produrrebbe un'immagine che il ripristino rifiuta.
  - Rimedio: un esegui che, alla chiamata di `hdiutil create`, fa `os.lstat(src/"gas_regole.md")` e controlla S_ISREG e 0600, più il controllo che il bersaglio resti 0644. Sonda: passa sull'indice e uccide il mutante.
  - Il docstring promette «file 0600» nel ripristino ma il test non controlla il modo.

**Cosmetiche**
- (a) La condizione `is _esci` (`modules/backup/cifrato.py:365`) non ha test. Basta un test in cui chi chiama gestisce SIGHUP con un suo gestore, arriva un SIGTERM nel blocco, e dopo il gestore di SIGHUP è ancora il suo. La sonda uccide il mutante e chiude anche la cosmetica #953.
- (b) I controlli fstat della riparazione non hanno test. Un fstat finto che restituisce un'altra cartella uccide i mutanti «niente dev/ino» e «niente controllo fstat» (sonda). Chmod sul percorso e assenza di O_NOFOLLOW contano solo in una gara.
- (c) Il docstring di `modules/backup/cifrato.py:217` («ogni backup per sempre») è falso: il nome contiene data e ora al secondo (`modules/backup/cifrato.py:409`, `modules/backup/cifrato.py:447`). Lo scontro chiede stesso PID e stesso secondo. Nell'unico caso realistico (orologio riportato indietro) la data di modifica dell'orfano è recente, quindi in produzione la funzione quasi non scatta: è innocua, ma la premessa del bot V-2 era solo in parte vera. Così va scritto nello stato. I mutanti S_ISREG e uid sopravvivono, ma sono innocui.
- (d) Il docstring di `modules/backup/cifrato.py:289` dice ancora che una cartella aperta fa sollevare OSError.

**Restano fuori**
- Concordo sul resto: segnali sospesi durante il rmtree, verifica esterna #462 V-2/V-3, R-955-2, cosmetiche #929/#932/#934/#953/#954.
- Entra solo R-985R4-1. La (a) costa poco e chiude #953, se si vuole.

**Rischi non verificati**
- Comportamento sul Mac vero non verificato, perché non è riproducibile su Linux: fchmod su un descrittore di cartella, O_DIRECTORY, liste di permessi aggiuntive (ACL, `chmod +a`), che né il controllo vecchio né quello nuovo guardano, e il rmtree via descrittori su macOS.
- La suite notte (279) non l'ho rilanciata: non è toccata e non importa il modulo.

**Memoria**
- Righe #985-R4 e due lezioni in `/home/user/Gas/.claude/agents/memoria_revisore.md`, committate con `scripts/commit_memoria_revisore.sh` (851c0054). Il diff in staging è intatto (sha256 63d9df2f).

---

## VERDETTO: APPROVATO CON RISERVE

Review #986-R4, delta sul #985-R4. Ramo `claude/backup-riserve-minori`, diff staged sopra 851c0054: 2 file, +307/−15. Lo sha256 del diff staged è e864c0bc e non è cambiato tra prima e dopo la review; l'indice coincide col working tree. Ho letto CLAUDE.md, la sezione backup di `reports/stato_progetto.md` e la memoria del revisore.

**Elementi del diff esaminati**
- `modules/backup/cifrato.py:467` — `try: rmtree finally: _avvisa_se_resta` dentro il finally di `_crea_con_cartella`. Rischio: un segnale durante il rmtree salta l'avviso (R-985R4-1). Ho fatto una sonda con un SIGTERM VERO (`raise_signal`) a metà del rmtree, dopo aver tolto un file: l'avviso viene scritto, esce SystemExit 143 e alla fine SIGTERM torna SIG_DFL. Il mutante «senza finally annidato» fa fallire `tests/test_unit_backup_cifrato.py:1224`. Esito: ok, R-985R4-1 chiusa.
- `tests/test_unit_backup_cifrato.py:1196` — chmod e unlink delle regole falliscono e il rmtree è finto. Il test controlla: esito KO, le due righe di log, `gas_regole.md` che resta in `gas-backup-*/dati`. Il mutante «senza avviso» lo fa fallire (con altri 2 test). Esito: ok, R-985R4-2 chiusa.
- `tests/test_unit_backup_cifrato.py:1109` — `_MacGuardaSorgente` fa `lstat` della sorgente nel momento di `hdiutil create`. Il mutante `copyfile(..., follow_symlinks=False)` fa fallire `tests/test_unit_backup_cifrato.py:1120`, che controlla anche il bersaglio a 0644 e il file ripristinato a 0600 (la chmod è in `_ripristina_con_cartella`). Esito: ok, R-985R4-3 chiusa.
- `modules/backup/cifrato.py:366` e `tests/test_unit_backup_cifrato.py:1237` — la condizione `is _esci`, col SIGHUP che appartiene a chi ci chiama. Il mutante «if True» fallisce. Esito: ok, cosmetica (a) chiusa.
- `modules/backup/cifrato.py:313` e `tests/test_unit_backup_cifrato.py:1257` — controllo dev/ino sul fstat: un inode diverso ferma il backup e la cartella resta 0755. Il mutante «senza dev/ino» fallisce. Esito: ok, cosmetica (b) chiusa.
- `modules/backup/cifrato.py:217` — docstring di `_togli_provvisorio_orfano`. Esito: riserva R-986R4-1 (sotto).
- `modules/backup/cifrato.py:210` — `_esiste_ancora` dentro `_avvisa_se_resta`. Esito: riserva R-986R4-2 (sotto).

**Prove**
- Suite sull'indice esportato: backup 81 passed (4 giri), CRM 241 passed, kernel 1367 PASS 0 FAIL (rc 0).
- Mutanti sulla copia dell'indice; il file è stato ripristinato e controllato con `cmp`.
  - Muoiono tutti: senza finally annidato, senza avviso, copyfile senza seguire i collegamenti, senza `is _esci`, senza dev/ino, orfano senza età, nota vuota nel «nessun file».
  - Restano vivi S_ISDIR e uid sul fstat. Sono quasi equivalenti: `O_DIRECTORY` garantisce una cartella e lo stesso inode aveva già superato i controlli con lstat.
- Wall of Shame: il modulo non tocca la history. I finti di `hdiutil` sono test double, non simulazione di tool del modello. §9: `_avvisa_se_resta` non solleva mai (verificato con la sonda).

**Riserve (tutte COSMETICHE, da tracciare in stato_progetto.md)**
- **R-986R4-1 COSMETICA (doc).** La docstring dell'orfano (`modules/backup/cifrato.py:217`) dà come esempio «l'orologio riportato indietro», ma è proprio il caso in cui la funzione NON scatta. Nome e mtime vengono dallo stesso orologio: se il nome coincide, l'età è circa 0 e il controllo su `PROVVISORIO_VECCHIO_S` lo esclude. Sonda (stesso secondo, mtime = adesso): FileExistsError, backup KO e orfano ancora lì. Il comportamento è sicuro, perché è il KO visibile di prima. Scatta solo con un cambio di fuso orario all'indietro di oltre un'ora: il nome usa l'ora locale, l'mtime l'epoch. Il test di `tests/test_unit_backup_cifrato.py:1159` simula appunto questo.
- **R-986R4-2 COSMETICA (test).** `exists()` al posto di `_esiste_ancora` in `modules/backup/cifrato.py:210` NON è innocuo, come invece dice la richiesta. `Path.exists` (anche in 3.13, quella dell'ambiente) ignora solo ENOENT, ENOTDIR, EBADF ed ELOOP, e su EACCES o EIO solleva. Sonda con lstat e stat negati su `gas-backup-*`: il codice vero scrive l'avviso e chiude il backup; col mutante la PermissionError esce da `crea_backup_cifrato` («mai eccezioni», §9). Il codice di oggi è giusto, manca il test che lo fissi.
- **R-986R4-3 COSMETICA.** La riga della docstring di `_cartella_lavoro` (`modules/backup/cifrato.py:292`) è lunga 141 caratteri e non è stata riformattata.

**Rischi esplicitamente esclusi**
- Comportamento sul Mac vero (hdiutil, iCloud, segnali da launchd o da Terminale chiuso) non verificato: qui c'è Linux e `hdiutil` è finto.
- Mutanti vivi già segnalati nel #985 (fchmod sostituita da chmod sul percorso, open senza O_NOFOLLOW, orfano senza S_ISREG o senza uid) non rifatti: non rientrano in questo delta.
- Bot e verifica esterna non consultati: il diff non è ancora committato.

**Memoria**
- Riga `#986-R4` e 2 lezioni nuove (orologio e mtime nei nomi con data; `Path.exists` contro un helper lstat che nel dubbio dice «c'è») committate con `scripts/commit_memoria_revisore.sh`: commit e0ae79ba. Il diff staged del motore è rimasto intatto (sha256 sempre e864c0bc).
- File: /home/user/Gas/.claude/agents/memoria_revisore.md
- Sonde e harness dei mutanti in /tmp/claude-0/s/018909214455/scratchpad/tools/sonda986.py e /tmp/claude-0/s/018909214455/scratchpad/tools/mut986.py.

## §5 DELTA TEST DEL MOTORE

- `tests/test_unit_backup_cifrato.py`: 70 passed sulla base (d1297918; ffa92163 e d441e4d4 cambiano solo documenti), 81 passed sul ramo (rilanciata alla scrittura: `81 passed in 2.56s`).
- Suite notte: 279 passed. Non è toccata dal diff.
- Kernel (`HF_HUB_OFFLINE=1 python tests/test_unit_kernel.py` sull'head 00d827c5, rc=0; f560ea84 cambia solo documenti):

```
=== RIEPILOGO: 1367 PASS, 0 FAIL ===
```

Nessun FAIL.

## §6 STATO CI

Ultime run del repo alla scrittura (`gh api repos/Gasss23/Gas/actions/runs?per_page=3`; `gh run list` non è disponibile in questo ambiente, solo REST):

```
completed	success	R4: riserve minori del backup cifrato (secondo passaggio di M1 su #477	verifica-bot	claude/backup-riserve-minori	pull_request_target	49606558175	9121bba6
completed	success	docs(fine-task): riserve minori del backup cifrato (R4) — report, han…	CI	claude/backup-riserve-minori	push	49606555285	9121bba6
completed	success	R4: riserve minori del backup cifrato (secondo passaggio di M1 su #477	verifica-bot	claude/backup-riserve-minori	pull_request_target	49605784886	3bd83ac9
```

Mappatura commit → run:
- 851c0054, e0ae79ba: nessuna run su questi SHA. Sono stati pushati insieme a 3bd83ac9, quindi la run 49605512329 testa solo l'albero di 3bd83ac9.
- 3bd83ac9, run CI 49605512329:
  - `handoff-check` failure, perché l'handoff era ancora quello della #477, prima di questo commit di fine-task;
  - `unit-suite` in corso alla scrittura.
- 3bd83ac9, check `verifica-bot`: failure (BOCCIATO).
  - V-1 ALTA e V-2 MEDIA chiedevano il commit di fine-task: le chiude questo commit.
  - V-3 e V-4 sono COSMETICHE (vedi §7).
- 00d827c5: nessuna run su questo SHA (pushato insieme a 9121bba6).
- 9121bba6 (fine-task del primo giro): CI tutta verde (`unit-suite`, `handoff-check`, `smista`). Bot: success, APPROVATO CON RISERVE con V-1 e V-2 COSMETICHE (vedi §7).
- f560ea84 e il commit di fine-task: run non ancora disponibile alla scrittura dell'handoff.

## §7 RISERVE APERTE

- R-986R4-1 COSMETICA: la docstring di `_togli_provvisorio_orfano` porta come esempio «l'orologio riportato indietro», che è proprio il caso in cui la funzione non scatta.
- R-986R4-2 COSMETICA: nessun test fissa `_esiste_ancora` al posto di `Path.exists()` in `_avvisa_se_resta`.
- R-986R4-3 COSMETICA: una riga della docstring di `_cartella_lavoro` è lunga 141 caratteri.
- Bot su 3bd83ac9, V-3 COSMETICA: se un segnale arriva durante la registrazione in `_sigterm_come_eccezione`, SIGTERM resta SIG_IGN invece di tornare SIG_DFL, contro la docstring. Il danno è nullo: il processo sta uscendo.
- Verdetti su 9121bba6:
  - Verifica esterna (commento 7744351510), APPROVATO CON RISERVE:
    - V-1 BASSA: il mutante «orfano senza controllo dell'uid» sopravvive;
    - V-2 COSMETICA = R-986R4-1/2/3;
    - V-3 COSMETICA: l'etichetta della base dei 70 test, corretta in questo §5.
  - Bot (success): V-1 COSMETICA = V-3 del bot su 3bd83ac9; V-2 COSMETICA = R-986R4-1/2/3.
- Secondo passaggio di sicurezza di M1 (15-12): OK con 4 BASSE, per la PR dopo il merge. Sono nello stato.
- Bot su 3bd83ac9, V-4 COSMETICA: la descrizione della PR non citava la memoria del revisore. È chiusa: la descrizione è stata corretta.
- Mutanti vivi, quasi equivalenti (#985-R4 e #986-R4):
  - S_ISDIR e uid sul fstat;
  - fchmod → chmod sul percorso;
  - open senza O_NOFOLLOW;
  - orfano senza S_ISREG o senza uid.
- Non verificato su un Mac vero: fchmod su un descrittore di cartella, O_DIRECTORY, ACL, segnali da launchd.
- Fuori scope, già nello stato:
  - segnali sospesi durante la pulizia;
  - verifica esterna #462 V-2 e V-3;
  - R-955-2;
  - cosmetiche #929, #932, #934 e #954.

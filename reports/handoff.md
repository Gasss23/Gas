# HANDOFF — Dossier di fine sessione

**Sessione:** 2026-12-15 — R4: riserve del backup cifrato dopo la #470 (sotto-chat di M1). Ramo `claude/backup-riserve-s470`, da main 79d2d668, riallineato a main 36049507, PR #477.

---

## §0 DECISIONI UMANE RICHIESTE

1. Merge della PR #477 (https://github.com/Gasss23/Gas/pull/477): lo fa M1 con la regola di merge.

La PR è stata creata con `gh api repos/Gasss23/Gas/pulls -X POST`, che ha risposto `477` e `https://github.com/Gasss23/Gas/pull/477`. Etichetta `verifica` aggiunta via REST.

---

## §1 SCOPE & ESITO FETTE

- **Fetta 1 — S470-4, messaggi separati**: `FATTA` — 33ad88a0. «mancavano» per i file obbligatori assenti; «non salvati perché non leggibili» per i facoltativi.
- **Fetta 2 — S470-3, ripristino delle sole regole rifiutato**: `FATTA` — 33ad88a0.
- **Fetta 3 — R-962R4-1, regole non tolte che fermano il backup**: `FATTA` — 33ad88a0. Usa `_esiste_ancora` (chiuso nel dubbio) e scrive una riga nel log.
- **Fetta 4 — R-962R4-2, mai un `.db` facoltativo**: `FATTA` — 33ad88a0, con commento e test.
- **Fetta 5 — S470-1, collegamento seguito al salvataggio**: `SALTATA — resta aperta nello stato`. Vale lo stesso per `.env`; l'immagine è cifrata.

---

## §2 GIT DIFF --STAT (sessione)

```
 .claude/agents/memoria_revisore.md |   4 ++++
 modules/backup/cifrato.py          |  49 +++++++++++++++++++++++++++++++++++++++----------
 reports/diff_sessione.md           |  29 ++++++++++++++++++-----------
 reports/handoff.md | n/d
 reports/stato_progetto.md          |  33 +++++++++++++++++++++------------
 reports/ultimo_report.md           |  40 ++++++++++++++++++++++++++++------------
 tests/test_unit_backup_cifrato.py  |  98 ++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++--
```

Diff contro main 36049507 (ultimo merge di main nel ramo). NB: regola «n/d» — il conteggio di `reports/handoff.md` non è misurabile mentre lo si scrive e la riga di totale è tolta; gli altri conteggi sono presi con i report già in stage.

## §3 GIT LOG --ONELINE (sessione)

```
0156f05c Merge di origin/main 36049507 (#478) nel ramo della #477: memoria unita, stato con #478 tra le mergiate e le 4 BASSE del secondo passaggio di M1, report del ramo (regola 3, review #984-R4-merge)
8ec5e8a7 docs(fine-task): #477, report, stato e handoff con i verdetti #982-R4 e #983-R4
33ad88a0 fix(r4): riserve del backup cifrato dopo la #470 — messaggi separati, ripristino delle sole regole rifiutato, regole non tolte fermano il backup, mai un facoltativo .db (S470-3, S470-4, R-962R4-1/2)
d66f9d25 chore(revisore): memoria review #983 — APPROVATO CON RISERVE
eac30f6b chore(revisore): memoria review #982 — APPROVATO CON RISERVE
```

NB: il commit di fine-task che contiene questo file non compare in questo log, per costruzione. Il suo hash è nel `git log` del branch dopo il push.

## §4 VERDETTO DEL REVISORE (per commit motore)

Due review sul diff staged prima del commit 33ad88a0: #982-R4 (cosmetiche chiuse prima del commit) e #983-R4 (una cosmetica sui test, nello stato).

### Review #982-R4

## VERDETTO: APPROVATO CON RISERVE

Review #982-R4. Diff staged su `claude/backup-riserve-s470` (nato da 79d2d668): 2 file, +98/−12. Lo sha256 del diff staged (a04a48e6) è uguale prima e dopo la review, e l'indice coincide col working tree. Ho letto CLAUDE.md (sez. 5, 8, 9, 10), le «Riserve aperte» di reports/stato_progetto.md (righe 103-111) e la mia memoria (#958-R4…#962-R4).

**Elementi del diff esaminati**
- `modules/backup/cifrato.py:181` — `if os.path.lexists(dest): raise` dentro `except OSError`, dopo `contextlib.suppress(OSError)`. Rischio: il `raise` nudo potrebbe rilanciare l'errore dell'`unlink` soppresso invece di quello della copia, oppure risalire fino al crash. **ok**:
  - sonda su Python 3.13: risale la PermissionError della copia, con `__context__` None;
  - l'errore lo prende `modules/backup/cifrato.py:389` (`except Exception`) e il comando dà KO;
  - nel caso comune (sorgente illeggibile) il file di destinazione non nasce mai: lexists dà False, il facoltativo va in `non_salvati` e il backup prosegue.
- `modules/backup/cifrato.py:153` — il facoltativo non copiato va in `non_salvati`; `_prepara` ora ritorna 3 valori. Rischio: altri chiamanti rotti. **ok**: il grep su tutto il repo (py e sh) trova un solo chiamante, `modules/backup/cifrato.py:365`, e i test non chiamano `_prepara` direttamente.
- `modules/backup/cifrato.py:385` — messaggio con due note, separate da «; ». Rischio: qualcuno che legge «mancavano» come testo da interpretare. **ok**: lo legge solo `gas.py:7274`, che lo stampa; nessuno script o servizio lancia `gas backup cifrato` (niente in scripts/, nella notte o nei plist).
- `modules/backup/cifrato.py:566` — il ripristino rifiuta un'immagine con le sole regole. Rischio: file in chiaro rimasti in dest, cartelle superiori o di lavoro non tolte, immagine non staccata. **ok**:
  - la pulizia la fa il `finally` di `modules/backup/cifrato.py:575`;
  - sonda mia con dest a/b/rip: superiori create tolte, cartella di lavoro vuota, `hdiutil detach` chiamato;
  - il mutante «`riuscito = True` prima del controllo» fa fallire `tests/test_unit_backup_cifrato.py:980` (`assert not nuova.exists()`);
  - un'immagine legittima con le sole regole non può esistere: le regole sono entrate nel backup con la #470, insieme al rifiuto in creazione.
- `modules/backup/cifrato.py:60` — commento «mai un `.db`», fatto rispettare da `tests/test_unit_backup_cifrato.py:1014`. Nessuna assert all'import, giusto per §9. **ok**
- `tests/test_unit_backup_cifrato.py:1011` — `assert list(temp.iterdir()) == []  # niente copie in chiaro rimaste`. Rischio: il test dimostra più di quanto succede davvero. → riserva R-982R4-1.

**La scelta del punto 3 (KO se l'unlink fallisce)** è coerente e la condivido:
- `_ruota` gira solo a buon fine, quindi le 14 copie precedenti restano;
- il comando si lancia solo da terminale e non è programmato: il KO lo vede subito chi lo lancia;
- il file rimasto può essere troncato (copia interrotta), e non lo si distingue dalla sola chmod fallita.

«Un facoltativo non fa mai perdere il resto» resta vero per le copie esistenti: si perde solo la copia di questo giro, in un caso estremo. Non indebolisce nessuna protezione.

**Suite e mutanti rifatti da me** su una copia dell'indice; l'originale è ripristinato e verificato con `cmp`.
- Suite: 69 passed.
- Mutanti uccisi:
  - senza il controllo nel ripristino → 1 FAIL;
  - `riuscito` prima del controllo → 1 FAIL;
  - messaggio unito → 3 FAIL;
  - senza `raise` → 1 FAIL;
  - `raise` sempre → 3 FAIL;
  - separatore «; » → «, » → 1 FAIL.
- Vivo: `dest.exists()` al posto di `os.path.lexists`. Nei fatti è equivalente, perché dest nasce da copyfile in una cartella 0700 appena creata.

**Riserve, tutte COSMETICHE, da tracciare in stato_progetto.md**
- **R-982R4-1 COSMETICA**:
  - `tests/test_unit_backup_cifrato.py:1011` finge solo `Path.unlink`, mentre `shutil.rmtree` (`modules/backup/cifrato.py:393`) usa `os.unlink`. Con un unlink che fallisce davvero, la copia in chiaro delle regole resta nella cartella di lavoro 0700. È preesistente, non peggiorato, ma il commento del test lo nega.
  - Nel log manca una riga che dica che il backup si ferma perché il file non si toglie: oggi si legge solo «gas_regole.md non salvato» e poi «backup cifrato non riuscito: PermissionError».
  - Proposta: `log.warning` prima del `raise` e un commento onesto nel test, oppure fingere `os.unlink`.
- **R-982R4-2 COSMETICA**: `os.path.lexists` dà False per qualunque errore di lstat, non solo per «file inesistente», quindi un lstat fallito trasforma il blocco in un via libera. Con `os.lstat` più `except FileNotFoundError: return False` sarebbe chiuso davvero. È teorico: la cartella è 0700 e l'ha appena creata Gas.

**Note (non riserve)**
- «non leggibili» compare anche quando fallisce solo la chmod (dicitura preesistente).
- La variabile si chiama ancora `saltati`, mentre la docstring dice «mancanti».
- S470-1 resta aperta: non va tolta dallo stato.

**Wall of Shame e §9**: niente slicing della history; nessuna simulazione dell'output dei tool (`_Mac` finge `hdiutil`/`security`, è il modello dei test esistenti); nessuna eccezione può arrivare al crash.

**Rischi esclusi**
- Un unlink che fallisce davvero su macOS: non verificato, in dev giro come root e i permessi non si riproducono.
- La dicitura «non leggibili» con `hdiutil` vero: non controllata.
- La suite della notte (279 dichiarati): non rieseguita, non tocca questo modulo.

**Memoria**

Riga #982-R4 e una lezione nuova (un `Path.unlink` finto non tocca `rmtree`) in `/home/user/Gas/.claude/agents/memoria_revisore.md`, committate da sole con `scripts/commit_memoria_revisore.sh` (eac30f6b). HEAD è passato da 79d2d668 a eac30f6b; il diff staged è rimasto a04a48e6.

### Review #983-R4

## VERDETTO: APPROVATO CON RISERVE

Review #983-R4, delta sul #982-R4. Ramo `claude/backup-riserve-s470`, diff staged sopra eac30f6b: 2 file, +135/−12. Lo sha256 del diff staged (1c6d3367) è identico prima e dopo la review, e l'indice coincide col working tree. Ho letto CLAUDE.md (sez. 5, 8, 9, 10), le riserve aperte in `reports/stato_progetto.md` (S470-1/3/4, R-962R4-1/2) e la coda di `.claude/agents/memoria_revisore.md` (riga #982-R4 e la lezione su Path.unlink/rmtree).

**Elementi del diff esaminati**
- `modules/backup/cifrato.py:188` — nuovo helper `_esiste_ancora`: `os.lstat`, con `FileNotFoundError` → False e ogni altro `OSError` → True. Rischio: un lstat fallito che torna a dare via libera (era R-982R4-2). **ok**: falliscono tutti i 6 mutanti provati sulla copia dell'indice:
  - «OSError → False»;
  - «senza except OSError»;
  - «lstat → stat»;
  - «FNF → True»;
  - «return finale False»;
  - «senza raise».
- `modules/backup/cifrato.py:181` — chiamata `_esiste_ancora(dest)`, poi `log.warning` e `raise` nudo. Rischi: dopo l'except interno dell'helper il `raise` nudo rilancia l'eccezione sbagliata, oppure il log mostra un percorso. **ok**:
  - sonda con chmod, unlink e lstat (EIO) che falliscono: risale la PermissionError della chmod, con `__context__` None;
  - il log riporta solo il nome del file;
  - se la copia fallisce prima di creare il file, si torna False senza eccezione;
  - l'eccezione la prende l'`except Exception` di `_crea_con_cartella` («non riuscito (PermissionError, dettagli nel log)»), e `gas.py:7274` la stampa come [KO].
- `tests/test_unit_backup_cifrato.py:1011` — commento onesto su `rmtree`/`os.unlink`. Rischio: un commento falso. **ok**: è coerente con `modules/backup/cifrato.py:408` (`rmtree` con `ignore_errors=True`). R-982R4-1 chiusa.
- `tests/test_unit_backup_cifrato.py:1017` — test nuovo `test_esiste_ancora_chiuso_nel_dubbio`: file assente, file presente, collegamento rotto, lstat che solleva PermissionError. **ok**, ferma i mutanti sull'helper; ma lega l'helper, non il punto di chiamata (riserva sotto).
- Contesto, file non toccato: `gas.py:7273` è l'unico chiamante di `crea_backup_cifrato`; [OK]/[KO] e codice d'uscita invariati.

**Suite e numeri**
- Backup cifrato: 70 passed, confermato sulla copia dell'indice; il mutante «OSError → False» dà 1 FAIL, come dichiarato.
- Test CRM `-k backup`: 11 passed. È un altro backup, controllato solo per non regressione.

**Riserve**
- **R-983R4-1 COSMETICA (test)**: il punto di chiamata non è coperto nel caso che distingue il codice vecchio dal nuovo.
  - Se a `modules/backup/cifrato.py:181` si rimette `os.path.lexists(dest)` (il codice del #982) o `dest.exists()`, la suite resta 70/70.
  - Nemmeno la riga di log nuova ha un test, anche se `caplog` è già usato 6 volte nel file.
  - Fix, già provato in una sonda: nel test di `tests/test_unit_backup_cifrato.py:987` fingere anche `os.lstat` che solleva PermissionError per `gas_regole.md` con cartella padre `dati`. Passa sul codice attuale e fallisce col mutante lexists.
  - Facoltativo: `caplog` sulla frase «il backup si ferma».

**Note (non riserve)**: S470-1 resta aperta nello stato, come dichiarato. «non leggibili» anche per la sola chmod fallita e la variabile `saltati` restano come sono, d'accordo.

**Rischi esclusi**
- Un unlink che fallisce davvero: non riprodotto, nel container giro come root e i permessi non bloccano; il caso è provato solo con funzioni finte.
- Il comportamento sul Mac vero (APFS, hdiutil reale, versione di Python del Mac): non verificato. Il `raise` nudo dopo un try/except annidato si comporta così da Python 3.0, quindi il rischio è basso.

**Memoria**

Riga `#983-R4` aggiunta e committata con `scripts/commit_memoria_revisore.sh` (d66f9d25, solo quel file). Diff staged intatto (sha256 1c6d3367; `modules/backup/cifrato.py` e `tests/test_unit_backup_cifrato.py` ancora in staging). Nessuna lezione nuova: vale quella del 2026-12-06 sul chiamante da provare su tutti e due i rami.


### Review #984-R4-merge

## VERDETTO: APPROVATO CON RISERVE

Review #984-R4-merge: merge in corso di origin/main 36049507 (#478, cosmetiche di #474 e #475) in `claude/backup-riserve-s470` (PR #477). HEAD 8ec5e8a7, base 79d2d668. Ho letto CLAUDE.md (sez. 5), `reports/stato_progetto.md` e la memoria. Sha256 del diff staged, uguale all'inizio e alla fine:
- contro HEAD: 463628aac0dcf7b1c24c17e456ad8d823ae5acfa9098fd4e354f4d583ce738f5
- contro main: b0510cd57379a5e9db2344d345cea28097b9f3ae399bf1932d43be85ba1bed4d

**Controllo a tre vie per blob (indice / HEAD / main / base)**
- File solo di main, tutti = MAIN: `gas.py` 0f349797, `modules/telegram/bot.py` d1009e94, `tests/test_unit_kernel.py` 312581c2, `tests/test_unit_telegram_voce.py` 4da814ca. Il ramo non li tocca (HEAD = base).
- File del ramo, tutti = HEAD: `modules/backup/cifrato.py` 58973297, `tests/test_unit_backup_cifrato.py` da177e06. Main non li tocca.
- Log di sessione = HEAD: handoff 7c53f46a, ultimo_report 2922cc09, diff_sessione 56cb653a; ultima_risposta 81609acc, uguale ovunque.
- Integrità: `ls-files -u` vuoto, 0 marcatori nell'indice, `diff --check` pulito.
- Memoria: indice = base + main (#972-RETE-LEZ) + ramo (#982-R4, lezione, #983-R4). Unione esatta riga per riga, nessuna riga persa né doppia.
- Stato: confrontato con `git merge-file` a tre vie. Le uniche differenze sono quelle chieste:
  - «Su main (36049507, 15 dicembre)»;
  - #478 tra le mergiate e nel «Subito, una volta»;
  - una sola riga #477 tra le aperte; tolte la riga corta di main e la #478;
  - «PR aperte» = #477, #468, #413, uguale a GitHub (API);
  - riserve del ramo presenti (S470-3/4 e R-962R4-1/2 chiuse al merge, R-983R4-1 aperta);
  - le 4 BASSE di M1.

  Ci sono anche le righe di main su #472/#474 («chiuse dalla #478»).

**Elementi del diff esaminati**
- `modules/backup/cifrato.py:181` — `_copia_facoltativo` con `_esiste_ancora` e il rilancio dell'errore. Rischio: la logica del ramo alterata dal merge. **ok**: blob = HEAD, e la #478 non tocca il modulo.
- `modules/backup/cifrato.py:383`, il messaggio «nessun file da salvare», insieme a `modules/backup/cifrato.py:408` (`rmtree` con `ignore_errors`) e `modules/backup/cifrato.py:144` (`is_file`). Rischio: le 4 BASSE di M1 scritte nello stato senza riscontro. **ok**: le tre affermazioni corrispondono al codice; la quarta (test mancanti) è plausibile.
- `tests/test_unit_backup_cifrato.py:987` — test «regole non tolte fermano il backup». Rischio: copertura del ramo persa. **ok**: blob = HEAD; con la suite di voce, 152 passed sull'indice esportato.
- `modules/backup/cifrato.py:380` — l'unico chiamante di `_prepara` (che ora restituisce tre valori). Rischio: interazione con il `gas.py` di main. **ok**: `gas.py` importa solo `crea_backup_cifrato` e `ripristina_backup_cifrato`.
- Contesto: `gas.py:7959` (taglio a 80 caratteri prima di `_lezione_visibile`) e `modules/telegram/bot.py:126` (al tetto si toglie solo la voce più vecchia). Rischio: guardrail della sez. 5 (slicing della history) e §9. **ok**: `[:80]` taglia una stringa, non la history; il try di `filter()` lascia passare l'avviso. Kernel 1367 PASS, 0 FAIL sull'indice esportato con `git add -A`.

**Verdetti sull'head finale, per ogni PR (R-924CRM-1)**

| PR | Verificatore | Riserva | Nello stato? |
|---|---|---|---|
| #478 (head 28c7129e) | bot | V-1 COSMETICA: taglio a 80 prima dell'espansione, nessun tetto di lunghezza | **manca** |
| #478 | bot | V-2 COSMETICA: al tetto la voce tolta può avere dei taciuti, quindi la V-2 della #474 è chiusa solo in parte | **manca**; lo stato la dice chiusa |
| #478 | verifica esterna (commento 7719614903) | V-1 = V-1 del bot | **manca** |
| #478 | verifica esterna | V-2 COSMETICA: il try inghiotte l'errore senza log | **manca** |
| #477 (head 8ec5e8a7) | bot | V-1 BASSA = R-983R4-1 | c'è, ma come COSMETICA |
| #477 | verifica esterna (commento 7719568995) | V-1 = R-983R4-1 | c'è |
| #477 | verifica esterna | V-2 BASSA: le regole non rimovibili fermano tutto il backup | **manca** |
| #477 | verifica esterna | V-3 COSMETICA: «non leggibili» anche se fallisce solo la chmod | **manca** |

**Riserve**
- **R-984R4M-1 BASSA** (recidiva di R-924CRM-1): nello stato mancano i verdetti del bot e della verifica esterna sull'head finale della #478. Nessuna PR aperta li porta, quindi col merge si perdono. Va corretta anche la riga della #474, che dice la V-2 «chiusa dalla #478».
- **R-984R4M-2 BASSA**: mancano i verdetti sulla #477 stessa, su 8ec5e8a7: la gravità BASSA della V-1 del bot, e V-2/V-3 della verifica esterna.
- **R-984R4M-3 COSMETICA**: l'intestazione «Subito, una volta (merge del 10-14 dicembre… e il 14-12)» ora contiene anche la #478, mergiata il 15-12.

Consiglio: aggiungerle allo stato nello stesso merge commit, perché lo stato è già risolto a mano. Se lo fai, lo sha256 del diff staged cambia e il marcatore va rigenerato, su un diff che cambia solo in `reports/`.

**Rischi esclusi**
- Le 4 BASSE del secondo passaggio di M1 non hanno una fonte su GitHub (non sono tra i commenti né tra le review della #477): le ho confrontate solo col codice, non col testo originale di M1.
- Il comportamento reale su macOS (hdiutil, unlink che fallisce davvero): non riproducibile nel container.

**Memoria**

Riga #984-R4-merge in coda alla memoria del worktree, solo nel working tree: non all'indice, non committata. L'indice sotto review è invariato (stessi sha256 dopo la scrittura). Nessuna lezione nuova: vale quella del 2026-12-11 su R-924CRM-1.

## §5 DELTA TEST DEL MOTORE

Dopo il merge di main 36049507 (#478), sull'indice del merge (review #984-R4-merge): kernel `1367 PASS, 0 FAIL`; backup cifrato + voce Telegram `152 passed`.

- `python -m pytest -q tests/test_unit_backup_cifrato.py`: main 79d2d668 `65 passed` → ramo `70 passed` (+5).
- `python -m pytest -q tests/test_unit_notte.py`: `279 passed`.
- Mutanti uccisi: controllo nel ripristino tolto (1 FAIL), messaggio unito (3 FAIL), `raise` tolto (1 FAIL), `_esiste_ancora` con OSError → False (1 FAIL).
- Kernel non toccato.

Nessun FAIL fuori scope.

## §6 STATO CI

Output reale (`gh api repos/Gasss23/Gas/actions/runs?branch=claude/backup-riserve-s470`) alla scrittura dell'handoff, dopo il riallineamento a main 36049507:

```
49435533889	verifica-bot	pull_request_target	8ec5e8a7	completed	success
49435531119	CI	push	8ec5e8a7	completed	success
49435317694	verifica-bot	pull_request_target	33ad88a0	completed	success
49435303168	verifica-bot	pull_request_target	33ad88a0	completed	skipped
```

Mappatura commit → run:
- 8ec5e8a7 e i commit prima: le run elencate sopra, con il loro SHA.
- 0156f05c (merge di main 36049507) e il commit di fine task: pushati insieme, quindi run non ancora disponibile alla scrittura dell'handoff.

## §7 RISERVE APERTE

- Verifica esterna #477 su 8ec5e8a7: APPROVATO CON RISERVE (https://github.com/Gasss23/Gas/pull/477#issuecomment-7719568995). V-1 = R-983R4-1; V-2 BASSA = scelta dichiarata del KO; V-3 COSMETICA. Nello stato.
- Secondo passaggio di sicurezza di M1 sulla #477: OK, 4 BASSE, nello stato.
- Merge con main 36049507 (#984-R4-merge): R-984R4M-1, -2 e -3 chiuse in questo fine task, nello stato.

- R-982R4-1 e R-982R4-2 COSMETICHE: chiuse prima del commit (#983-R4).
- R-983R4-1 COSMETICA (test), nello stato: se a `_copia_facoltativo` si rimette `os.path.lexists`, la suite resta verde, e la riga di log non ha un test.
- S470-1 BASSA: resta aperta nello stato.
- Note del #982, non riserve: «non leggibili» anche per la sola chmod fallita; la variabile `saltati`.

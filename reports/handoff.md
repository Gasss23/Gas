# HANDOFF — Dossier di fine sessione

**Sessione:** 2026-12-11 — `gas_regole.md` nel backup cifrato, R-948R6M-2 (sotto-chat di M1). Ramo `claude/backup-gas-regole`, da main d9816b6a, PR #470.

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
- **Fetta 2 — Backup in chiaro (`gas backup`)**: `SALTATA — voluto`. Il backup in chiaro è solo del database della memoria; i file (`.env`, cronologia, regole) stanno solo nell'immagine cifrata. È il motivo indicato dal revisore al #958-R4.

---

## §2 GIT DIFF --STAT (sessione)

```
 .claude/agents/memoria_revisore.md |  4 ++++
 modules/backup/cifrato.py          | 26 +++++++++++++++++++++-----
 reports/diff_sessione.md           | 20 +++++++-------------
 reports/handoff.md                 | n/d
 reports/setup_backup_cifrato.md    | 11 +++++++++--
 reports/stato_progetto.md          |  2 +-
 reports/ultimo_report.md           | 42 +++++++++++++++++++++++-------------------
 tests/test_unit_backup_cifrato.py  | 55 +++++++++++++++++++++++++++++++++++++++++++++++++++++++
```

NB: regola «n/d» — il conteggio di `reports/handoff.md` non è misurabile mentre lo si scrive e la riga di totale è tolta; gli altri conteggi sono presi con i report già in stage.

## §3 GIT LOG --ONELINE (sessione)

```
55c08804 feat(r4): gas_regole.md nel backup cifrato, facoltativo (R-948R6M-2, decisione di M1)
165e7e89 chore(revisore): memoria review #960 — APPROVATO
a2b96c05 chore(revisore): memoria review #959 — APPROVATO CON RISERVE
66dc3955 chore(revisore): memoria review #958 — APPROVATO CON RISERVE
```

NB: il commit di fine-task che contiene questo file non compare in questo log, per costruzione. Il suo hash è nel `git log` del branch dopo il push.

## §4 VERDETTO DEL REVISORE (per commit motore)

Tre review sul diff staged prima del commit 55c08804 (le prime due chiuse con correzioni prima del commit).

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


## §5 DELTA TEST DEL MOTORE

Suite del kernel (`python tests/test_unit_kernel.py`, con `HF_HUB_OFFLINE=1` perché nel container il download del modello di embedding si blocca): main d9816b6a e ramo uguali, perché il kernel non è toccato. Blocco reale sul ramo:

```
=== RIEPILOGO: 1339 PASS, 0 FAIL ===
```

- `python -m pytest -q tests/test_unit_notte.py` (usa la cronologia e il backup notturno): `279 passed`.

- `python -m pytest -q tests/test_unit_backup_cifrato.py`: main d9816b6a 59 passed → ramo `63 passed` (+4).
- Mutanti uccisi:
  - tolto da `FILE_SALVATI`: 2 FAIL;
  - senza il salto dei facoltativi: 2 FAIL;
  - senza il try: 1 FAIL;
  - senza `dest.unlink()`: 1 FAIL.

Nessun FAIL fuori scope.

## §6 STATO CI

Output reale (`gh api repos/Gasss23/Gas/actions/runs?branch=claude/backup-gas-regole`) alla scrittura dell'handoff:

```
48822547901	verifica-bot	pull_request_target	55c08804	queued	-
48822460730	verifica-bot	pull_request_target	55c08804	completed	skipped
48822449738	CI	push	55c08804	in_progress	-
```

Mappatura commit → run:
- 55c08804, pushato insieme ai tre commit di memoria: run CI e verifica-bot sopra (i commit di memoria non hanno una run propria).
- Il commit di fine task: run non ancora disponibile alla scrittura dell'handoff.

## §7 RISERVE APERTE

- R-958R4-1 BASSA (file facoltativo illeggibile faceva fallire tutto il backup): chiusa prima del commit (#959-R4).
- R-959R4-1 BASSA (test non provava la rimozione del file a metà): chiusa prima del commit (#960-R4).
- Note del #958-R4, non riserve:
  - una cartella al posto del file viene saltata in silenzio; il doctor ha già la sua voce, R-944R6-3;
  - un collegamento viene seguito al salvataggio, come per `.env`, e l'immagine resta cifrata.
- COSMETICA ancora aperta: la docstring di `backup_cifrato_cmd` (`gas.py:7185`, «memoria, .env e cronologia») non cita le regole. Lasciata per non portare `gas.py` nel diff; si sistema la prossima volta che si tocca quel punto.
- R-948R6M-2: si chiude al merge di questa PR (`reports/stato_progetto.md`).

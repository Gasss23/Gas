# ULTIMO REPORT — 2026-12-15 — R4: riserve minori del backup cifrato (PR #482)

## DECISIONI UMANE RICHIESTE

1. Merge della PR #482 (https://github.com/Gasss23/Gas/pull/482). Tocca `modules/backup/cifrato.py` e i suoi test, cioè il motore: decide l'operatore, tramite M1.

## Esito

Fetta chiesta da M1: «le riserve minori aperte della tua area», con ramo nuovo da main dopo il merge della #477.

- **Fetta 1 — secondo passaggio di M1 sulla #477 (4 BASSE)**: FATTA.
  1. Se la cartella di lavoro non si toglie del tutto, il log lo dice. Vale anche quando un segnale interrompe il `rmtree` (`try/finally` annidato).
  2. Seguire i collegamenti al salvataggio è voluto (S470-1): lo dice un commento in `_prepara`. Un test prova tre cose: nell'immagine finisce un file vero 0600, il file dell'operatore resta 0644, il ripristino rimette un file.
  3. «nessun file da salvare» cita le regole illeggibili.
  4. Test nuovi:
     - unlink e `rmtree` che falliscono insieme;
     - ripristino di un'immagine che ha le sole regole come collegamento.
- **Fetta 2 — S470-1**: FATTA. Comportamento documentato e test (vedi sopra).
- **Fetta 3 — R-983R4-1**: FATTA. Il test delle regole non tolte finge anche `os.lstat` e controlla la riga di log con `caplog`.
- **Fetta 4 — R-954R4-1 e R-954R4-2 (#462)**: FATTA. Nel caso «link» il bersaglio è 0700; un test lega la cartella di lavoro del backup a `gas-lavoro-<uid>`.
- **Fetta 5 — secondo passaggio claude.ai sulla #462, 3 BASSE**: FATTA.
  1. `_esci` guarda i gestori installati, non `prima`.
  2. Una `gas-lavoro-<uid>` dell'utente con permessi larghi torna a 0700. Si apre con O_DIRECTORY|O_NOFOLLOW e si controllano dev/ino e uid con fstat, poi fchmod.
  3. Il residuo dopo un segnale ora si vede nel log.
- **Fetta 6 — bot #462 V-2 (provvisorio orfano)**: FATTA IN PARTE. Si toglie un orfano col mio PID se è un file vero, è mio e ha più di un'ora. La premessa del bot era vera solo in parte: il nome contiene data e ora al secondo.
- **Fetta 7 — cosmetica #953 («gestito da chi ci chiama» senza test)**: FATTA (`test_segnale_non_tocca_il_gestore_di_chi_ci_chiama`).
- **La V-2 della #476**: DEFERITA. È della macchina del bot e va nella #480, con le altre riserve del bot.
- **Segnali sospesi durante la pulizia, verifica esterna #462 V-2 e V-3, R-955-2, cosmetiche #929, #932, #934, #954**: DEFERITE. Restano fuori scope, come concordato col revisore #985-R4; sono in `reports/stato_progetto.md`.

## Review

- #985-R4: APPROVATO CON RISERVE. R-985R4-1, R-985R4-2 e R-985R4-3 (BASSE) sono chiuse nel delta.
- #986-R4: APPROVATO CON RISERVE, con 3 COSMETICHE aperte (R-986R4-1/2/3, nello stato).

## Test

- Backup cifrato: 70 passed sulla base (d1297918; ffa92163 e d441e4d4 cambiano solo documenti), 81 passed sul ramo.
- Notte: 279 passed.
- Kernel: 1367 PASS, 0 FAIL.

## Anomalie

- Main si è mosso durante la fetta: la #468, solo documenti, è stata mergiata come ffa92163.
  - Il ramo è stato riallineato con un merge (00d827c5).
  - L'unico conflitto era la memoria del revisore, unita (regola 3).
- Poi main si è mosso con la #484 (solo documenti, d441e4d4) e la PR era in conflitto nei report. L'ho riallineata con f560ea84: stato unito, log di sessione del ramo tenuti. Nello stato ho portato anche i verdetti su 9121bba6 e le 4 BASSE del secondo passaggio di M1, che vanno nella PR dopo il merge.

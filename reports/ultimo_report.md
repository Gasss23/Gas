# Ultimo report — 2026-12-10 — R4: backup cifrato su iCloud Drive (sotto-chat di M1)

## DECISIONI UMANE RICHIESTE

1. **Merge della PR #452** (https://github.com/Gasss23/Gas/pull/452): lo fa M1 con CI e bot verdi; è una fetta di sicurezza (backup del file delle chiavi), quindi anche il secondo passaggio nella chat claude.ai.
2. **Sul Mac, una volta** (guida `reports/setup_backup_cifrato.md`): scegliere una password solo ASCII e diversa dalle altre, salvarla nel gestore e nel Portachiavi, fare il primo backup e la **prova obbligatoria**: aprire il `.dmg` col doppio clic incollando la password presa dal gestore.
3. Il timer resta spento: si accende solo se lo decidi (esempio nella guida, non installato).

## Esito per fetta

- **Backup cifrato** — FATTA. `python gas.py backup cifrato`: memoria (copia coerente con l'API di SQLite), `.env` e cronologia in un'immagine `hdiutil` AES-256 nella cartella «Gas (copie cifrate)» di iCloud Drive (o `GAS_BACKUP_CIFRATO_DIR`), ultime 14 copie. Password dal Portachiavi (`security`, servizio `gas-backup-cifrato`), passata su stdin: mai negli argomenti, a schermo o nei log. Senza Mac non parte e non fa copie in chiaro. Il vecchio `python gas.py backup` resta com'era (il comando di copia esterna di giugno, `backup_offsite`, copia la sola memoria in chiaro: lo riuso come modello, non come cifratura).
- **Ripristino** — FATTA. `python gas.py backup ripristina IMMAGINE [CARTELLA]`: apre l'immagine in sola lettura e copia i file in una cartella NUOVA; mai sopra i file vivi.
- **Test offline** — FATTA. `tests/test_unit_backup_cifrato.py` (24 test, `security` e `hdiutil` finti che registrano argomenti e stdin) e un passo nuovo in CI.
- **Istruzioni** — FATTA. `reports/setup_backup_cifrato.md`: password, backup, prova obbligatoria, ripristino, Mac perso, timer spento, limiti.
- **Revisore**: tre giri, tutti APPROVATO CON RISERVE (verdetti integrali nell'handoff §4).
  - #929-R4: una MEDIA sulla guida (la prova deve usare la password del gestore; la password deve essere ASCII) e tre BASSE (rotazione, file provvisori, password riusata). Chiuse in `4d5e5c02`.
  - #930-R4: tre BASSE (copia bloccata che fermava la rotazione, copie con data nel futuro, test del keep di default). Chiuse in `c75795d0`: la rotazione ora segue la regola del CRM.
  - #931-R4: R-931R4-1 BASSA (il margine «+1 giorno» non era fissato da un test).
- **Riserve del bot e della verifica esterna della PR #452** — FATTA, chiesta da M1. Tutte BASSE, chiuse in `9e77e4bf`, review #932-R4 APPROVATO:
  - password con accenti, €, tab o nella forma esadecimale di `security -w` rifiutata dal codice, con un messaggio chiaro;
  - test sul margine «+1 giorno»;
  - la cartella di Gas è quella di `gas.py`, non quella corrente; il ripristino di default va nella cartella Inizio, fuori dalle cartelle sincronizzate;
  - i file `.tmp` lasciati da un'interruzione si tolgono al backup dopo.

## Test

`tests/test_unit_backup_cifrato.py` 24 passed; `tests/test_unit_kernel.py` 1225 PASS, 0 FAIL.

## Anomalie

- Non provato su un Mac vero: `hdiutil` e `security` sono finti nei test. La prima prova la fa l'operatore con la guida.

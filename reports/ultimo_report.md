# Ultimo report — 2026-12-11 — Backup cifrato R4 attivo sul Mac (solo documenti)

## DECISIONI UMANE RICHIESTE

1. Merge di questa PR di soli documenti secondo CLAUDE.md §10: con il bot `APPROVATO` senza finding e la CI verde la mergia l'agente; altrimenti serve il sì dell'operatore.

## Esito per fetta

- **Attivazione del backup cifrato sul Mac** (operatore, guidato in chat) — FATTA.
  - La voce `gas-backup-cifrato` mancava nel Portachiavi. L'operatore l'aveva confusa con la copia cifrata del CRM, che ha la sua cartella «Gas CRM (copie cifrate)». L'operatore l'ha creata e il controllo ha risposto «password presente».
  - Primo backup: `gas-20261211-164658.dmg` in iCloud Drive «Gas (copie cifrate)».
  - Prova di apertura col doppio clic e la password del gestore: riuscita. Il disco sembrava vuoto perché i tre file iniziano col punto e il Finder li nasconde. Con `ls -la` l'agente ha verificato che dentro ci sono `.env` (730 byte), `.gas_history.json` (14189) e `.gas_memory.db` (385024), con le stesse dimensioni degli originali in `~/Gas`.
- **Stato del progetto** — FATTA. Il backup è passato da «Da fare sul Mac» a «Fatti sul Mac» (CLAUDE.md §3: ogni configurazione del Mac va scritta subito).
- **Riserve del bot sulla #468 (su 1a81c9f5, APPROVATO CON RISERVE)** — FATTA.
  - V-1 BASSA: la voce R4 di `reports/roadmap.md` diceva ancora «da fare» per la password e la prima prova. Ora dice fatto il backup vero dell'11-12 e ancora da provare il ripristino col Portachiavi vero.
  - V-2 COSMETICA: `reports/stato_progetto.md` (riserve #452) e `reports/setup_backup_cifrato.md` (Limiti) dicevano «provato solo il ripristino con `security` finto». Ora citano anche il backup vero.
- **Secondo backup** — FATTO dall'operatore: `gas-20261211-165021.dmg`, risposta `[OK]`. Il disco del primo backup è stato espulso.

## Test

Nessuna modifica al codice né ai test.

## Anomalie

- Nessuna. Il contenuto dei file del backup non è stato letto: solo nomi e dimensioni.

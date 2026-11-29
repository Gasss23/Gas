# Ultimo report — 2026-11-29 — Mani alla voce: annullo a voce con conferma

Sotto-chat di M1, ramo `claude/mani-voce-conferma` (sopra la #415, non mergiata). Notte del 29/11: lavoro «fantasma», nessun merge.

## DECISIONI UMANE RICHIESTE

1. Merge della #415, poi della PR di questo ramo (revisore #895-MV APPROVATO): decide l'operatore domattina.
2. Dopo i merge, sul Mac: `GAS_RICHIESTE_AUTORI` nel `.env`, riavvio del bot Telegram e del server voce.

## Esito per fetta

- **#415 tenuta verde**: FATTA. Merge di main (c00eb3e8, dopo #411/#412/#414 mergiate da M1), handoff ricalcolato da main; CI verde, bot neutral (APPROVATO CON RISERVE), nessun conflitto.
- **Annullo a voce con conferma (decisione 1 del 29/11)**: FATTA (baf4b0a6). A voce (Mac e vocali Telegram) «annulla richiesta N» ripete numero e titolo e chiede «sì»; vale solo un «sì» nel turno successivo, entro 60 secondi, dallo stesso mittente. Su Telegram scritto resta immediato. Sul Mac il «sì» vale anche nel seguito (prima del filtro dei frammenti), ma nel seguito non si apre mai un annullo nuovo.
- **Titolo nella risposta al merge (decisione 2)**: FATTA (baf4b0a6). È il titolo della richiesta: quello della PR non si legge col token delle sole issue.
- **F5 fantasma**: DEFERITA — prossima fetta.

## Anomalie

- Nessuna. Revisore #894-MV (APPROVATO CON RISERVE, R-894MV-1 bassa) → #895-MV APPROVATO.

# Ultimo report — 2026-12-24 — Affidabilità dell'ascolto, fetta (d): trascrizioni in un file locale

## DECISIONI UMANE RICHIESTE

1. Merge di questa PR: l'operatore la guarda prima del merge (M1, 24-12).
2. Dopo il merge, sul Mac: `git pull` in `~/Gas`, `GAS_VOCE_LOG_TRASCRIZIONE=1` nel `.env` e riavvio del server voce; le trascrizioni si leggono in `~/Gas/.gas_voce/trascrizioni.log`.

## Esito

- **(d) Trascrizioni di Groq leggibili per capire «non capisce cosa dico»**: `FATTA`. Con `GAS_VOCE_LOG_TRASCRIZIONE=1` ogni trascrizione finisce, col suo esito (ok, vuota, scartata e perché, seguito sì/no), in `.gas_voce/trascrizioni.log`: file solo del proprietario (600, niente symlink), cartella 700, al più 500 caratteri a riga, rotazione a 2 MB. Spento di default; nel log del server resta solo il motivo, mai il parlato.

Review: #1061-S APPROVATO CON RISERVE (R-1061S-1/2/3: permessi di un file già esistente, symlink, cartella larga; tutte corrette), #1064-S APPROVATO CON RISERVE (R-1064S-1 BASSA: se `.gas_voce` stessa fosse un symlink verrebbe seguita; serve un attaccante con lo stesso utente, dichiarata).

Test: tests/test_unit_voice_server.py 362 passed (7 nuovi); voice_server + telegram_voce 592 passed prima delle correzioni.

## Anomalie

- La review #1061-S aveva committato la sua memoria per errore nella cartella principale (ramo vecchio locale, mai pushato): commit tolto da lì e riga riportata in questo ramo.

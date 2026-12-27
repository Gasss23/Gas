# Ultimo report — 2026-12-24 — Affidabilità dell'ascolto, fetta (d): trascrizioni in un file locale

## DECISIONI UMANE RICHIESTE

1. Merge di questa PR: l'operatore la guarda prima del merge (M1, 24-12).
2. Prima di accenderlo: le trascrizioni restano su disco finché non si cancella `~/.gas_trascrizioni`. Dopo il merge, sul Mac: `git pull` in `~/Gas`, `GAS_VOCE_LOG_TRASCRIZIONE=1` nel `.env` e riavvio del server voce; le trascrizioni si leggono in `~/.gas_trascrizioni/trascrizioni.log`.

## Esito

- **(d) Trascrizioni di Groq leggibili per capire «non capisce cosa dico»**: `FATTA`. Con `GAS_VOCE_LOG_TRASCRIZIONE=1` ogni trascrizione finisce, col suo esito (ok, vuota, scartata e perché, seguito sì/no), in `~/.gas_trascrizioni/trascrizioni.log`, FUORI dalla cartella di Gas (V-1 MEDIA del bot su 08bdaf9f: dentro la cartella gli strumenti di Gas lo avrebbero letto): file solo del proprietario (600, niente symlink), cartella 700, al più 500 caratteri a riga, rotazione a 2 MB. Spento di default; nel log del server resta solo il motivo, mai il parlato.

Review: #1061-S APPROVATO CON RISERVE (R-1061S-1/2/3: permessi di un file già esistente, symlink, cartella larga; tutte corrette), #1064-S APPROVATO CON RISERVE (R-1064S-1 BASSA: se la cartella stessa fosse un symlink verrebbe seguita; serve un attaccante con lo stesso utente, dichiarata), #1065-S APPROVATO CON RISERVE (R-1065S-1 BASSA: manca il test del symlink della cartella verso la root; R-1065S-2 COSMETICA: con root None la guardia salta, oggi mai).

Note del bot e delle verifiche esterne su 3c5b58b0 chiuse in beefc24c (cancellazione documentata: `rm -r ~/.gas_trascrizioni`; FIFO; caratteri di controllo; test dal server), review #1068-S (R-1068S-1 BASSA).

Verifica esterna su 5b74d462: V-1 MEDIA (con `GAS_VOCE_LOG_TRASCRIZIONE=1` nella shell, le suite di test avrebbero scritto frasi di prova nel file vero) chiusa in d858850f: il conftest spegne la variabile in ogni test, più un test che lo controlla; LEGGIMI ora dice «nessun audio delle richieste viene salvato». Review #1071-S APPROVATO (prova: 605 passed con la variabile accesa e nessun file scritto; mutante ucciso). Main unito nel ramo: #554 (review di merge #1070-S), poi #557 (merge 8911191b di M1, solo report), poi #542, #555 e #544 (89f0b72, conflitto in tests/test_unit_voice_server.py risolto tenendo i test di tutte e due; review di merge #1072-S APPROVATO: 1094 passed nelle suite voce, kernel 1453 PASS).

Test: tests/test_unit_voice_server.py 374 passed (19 sulle trascrizioni, contati dopo d858850f); voice_server + telegram_voce 602 passed dopo il file fuori dalla cartella.

## Anomalie

- La review #1061-S aveva committato la sua memoria per errore nella cartella principale (ramo vecchio locale, mai pushato): commit tolto da lì e riga riportata in questo ramo.

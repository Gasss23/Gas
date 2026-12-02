# Ultimo report — 2026-12-02 — Mani alla voce: firma Ed25519 dei COMANDO (#435) riallineata con main

Sotto-chat di M1, ramo `claude/mani-voce-firma` (PR #435). Ultima della fila #419 → #420 → #421 → #435: le prime tre sono mergiate, questa contiene ora solo la firma.

## DECISIONI UMANE RICHIESTE

1. Merge della PR #435: la porta M1 all'operatore con i verdetti (tocca la macchina del bot, quindi decide l'operatore).
2. **Dopo il merge, sul Mac, una volta:** nella cartella di Gas `python gas.py firma-chiavi`. La chiave privata va in `~/.config/gas/comandi_ed25519` (permessi 600, non va mai copiata altrove) e la chiave pubblica stampata va messa in `modules/sviluppo/chiave_comandi.pub` con una PR (il bot darà neutral; nella stessa PR va aggiornato il test che oggi vuole la chiave assente). Finché manca, «mergia N» risponde «Operazione negata: la chiave pubblica non è ancora nel repo» e l'esecutore non mergia niente.
3. Le domande di merge nate prima del deploy non hanno lo SHA: serve un ESITO nuovo dell'esecutore.
4. R-908MV-1 (bassa): bacheca fuori da MACCHINA_BOT: decide l'operatore.

## Esito per fetta

- **Firma dei COMANDO** (5b58f6b7, revisore #911 → #912 → #913-MV APPROVATO): FATTA.
- **Chiave privata fuori dalla portata del modello anche sul Mac** (fbfba968, #914-MV APPROVATO): FATTA.
- **Riserve di #435** (605ff7e5, #915-MV): FATTE — la cassetta non dice «Fatto» se le chiavi non combaciano, tolleranza dell'orologio verso il passato, chiave dentro il repo rifiutata, messaggio per `cryptography` mancante.
- **Merge di main 3c720957** (#419–#421 mergiate) — e9481b20, revisore #919-MV APPROVATO CON RISERVE (R-919MV-1 chiusa nello stato con questo commit): FATTO. Verdetti finali della #421 in stato_progetto (regola 3). Descrizione della PR aggiornata.
- Test: esecutore + cassetta + esiti + verifica_bot + telegram_voce `1237 passed`.

## Anomalie

- Durante le prove del 2/12 `python gas.py firma-chiavi` lanciato nel container ha creato una chiave in `/root/.config/gas/`, cancellata subito (mai nel repo, non è quella del Mac).

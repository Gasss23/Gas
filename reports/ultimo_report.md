# Ultimo report — 2026-12-02 — Mani alla voce: firma Ed25519 dei COMANDO

Sotto-chat di M1, ramo `claude/mani-voce-firma`, impilato su `claude/mani-voce-cosmetiche` (#421), che contiene #420 e #419 riallineate in locale con main (#428 compresa). #419–#421 NON pushate: aspettano il turno di M1.

## DECISIONI UMANE RICHIESTE

1. Merge in ordine: #419, #420, #421 (già col «mergia» dell'operatore, in fila dopo le PR di altre chat), poi la PR della firma (revisore #911-MV → #913-MV APPROVATO).
2. **Dopo i merge, sul Mac, una volta:** nella cartella di Gas `python gas.py firma-chiavi`. Scrive la chiave privata in `~/.config/gas/comandi_ed25519` (permessi 600, non va mai copiata altrove) e stampa la chiave pubblica, da mettere in `modules/sviluppo/chiave_comandi.pub` con una PR (il bot darà neutral, decide l'operatore). Finché manca, l'esecutore non mergia niente.
3. R-908MV-1 (bassa): la bacheca resta fuori da MACCHINA_BOT; l'esecutore la legge solo come informazione. Decide l'operatore se metterla nella macchina del bot o togliere la lettura.

## Esito per fetta

- **Riallineamento #419 → #420 → #421 con main** (in locale): FATTO. Merge a35668ab (#907-MV), prompt senza rimando al piano e criterio del primo PRESA (5cb2800a, #908-MV), 69489919 (#909-MV), 331c8980 (#910-MV).
- **Firma dei COMANDO** (5b58f6b7): FATTA.
  - `modules/sviluppo/firma.py`: Ed25519 su un messaggio canonico (repo, issue, comando, PR, SHA dell'esito, ora, nonce).
  - Gas firma ogni «mergia N» / «no N»; senza chiave o senza SHA non scrive niente.
  - L'esecutore accetta solo COMANDO v2 con firma valida, scritti dopo l'ESITO, entro 7 giorni, con nonce nuovo (anche rispetto ai comandi prima dell'ultimo ESITO).
  - Login uguali: basta la firma. Login diversi: filtro sull'autore in più.
  - `python gas.py firma-chiavi`; chiave pubblica in `modules/sviluppo/chiave_comandi.pub` (oggi vuota: niente merge).
  - Test: tutti i casi chiesti da M1, più altro repo/issue, prima dell'ESITO, nel futuro, copia dopo un ESITO nuovo, permessi.
  - Revisore #911-MV (3 riserve basse, chiuse) → #912-MV (1 bassa, chiusa) → #913-MV APPROVATO.
  - Richiesta di M1: la chiave privata è fuori dalla portata del modello anche sul Mac, senza sandbox (run_command non offerto, `_safe_path`, `claude -p` senza strumenti). Test che lo fissa: #914-MV APPROVATO.

- **Riserve di #435** (605ff7e5): FATTE. Bot V-1: la cassetta, prima di prenotare, controlla che la chiave privata del Mac corrisponda alla `.pub` del repo, altrimenti «Operazione negata» e domanda viva (prima diceva «Fatto» e l'esecutore ignorava il comando); l'esecutore traccia «chiave assente»; 5 minuti di tolleranza anche verso il passato. Bot V-2: `_privata` rifiuta una chiave dentro il repo. Verifica esterna V-2: messaggio dedicato se manca `cryptography`. Revisore #915-MV APPROVATO CON RISERVE (due cosmetiche). Test: 1080 verdi.
  - Effetto da sapere: finché la `.pub` vera non è nel repo, «mergia N» risponde «Operazione negata: la chiave pubblica non è ancora nel repo».

## Anomalie

- Durante le prove ho lanciato `python gas.py firma-chiavi` nel container: ha creato una chiave in `/root/.config/gas/`, cancellata subito (non era quella del Mac, mai nel repo).

# Ultimo report — 2026-11-29 — Mani alla voce F5 in versione fantasma

Sotto-chat di M1, ramo `claude/mani-voce-f5`, sopra `claude/mani-voce-conferma` (PR #416), a sua volta sopra la #415. Notte del 29/11: lavoro «fantasma», niente merge, niente attivazione.

## DECISIONI UMANE RICHIESTE

1. Merge, in ordine: #415, #416, poi la PR di questo ramo. Tutte hanno CI verde e verdetti con sole note basse; decide l'operatore.
2. **Prerequisito di F5 (R-896MV-1/2)**: Gas sul Mac (crea le issue, scrive i COMANDO) e l'esecutore cloud (scrive PRESA ed ESITO) devono avere due login GitHub diversi. Con lo stesso login il codice non mergia mai. Oggi probabilmente sono tutti e due l'account dell'operatore: serve un account o una GitHub App per uno dei due lati.
3. Attivazione di F5: i passi esatti sono nel piano §7 (`reports/mani_voce_piano.md`). Li esegue M1 dopo l'ok: add_repo, ambiente, prova a mano, scheduled task.

## Esito per fetta

- **F5 fantasma**: FATTA (dc93f942, ad289dcf). Contenuto:
  - `modules/sviluppo/esecutore.py`: regole dell'esecutore. Finestra 8-22 ora di Roma; tetto di 2 al giorno contato dai commenti PRESA; 30 minuti di attesa; COMANDO accettati solo dal login di Gas; merge solo se tutti i COMANDO dopo l'ultimo ESITO sono MERGIA. Prima del merge, §10 sulla PR viva: aperta verso main, clean, CI e bot a posto, testa uguale allo SHA scritto nell'ESITO.
  - `.claude/esecutore_richieste.md`: il prompt fisso dell'esecutore.
  - In `esiti.py`: `ESITO: mergiata` e la chiave `SHA:`.
  - 57 test nuovi, con il loro step in CI.
  - Revisore: #896-MV APPROVATO CON RISERVE, poi #897-MV APPROVATO.
- **Correzione del bot sulla #416, V-1** (ad289dcf): sul Mac anche il turno «mergia N» fa cadere la domanda di annullo in attesa. Revisore #898-MV APPROVATO.
- **Nota V-2 del bot sulla #415** (dc93f942): sul Mac «mergia N» viene rifiutato anche se manca kernel.root.
- **Note basse vecchie** (R-881MV-1, «no N» senza domanda, pulizia delle domande scadute): NON FATTE stanotte, restano per una fetta successiva.

## Anomalie

- Nessuna. Nessuna scheduled task creata, nessun add_repo, nessuna credenziale chiesta.

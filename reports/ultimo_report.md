# Ultimo report — 6 dicembre 2026: regola dei comandi copiabili

## DECISIONI UMANE RICHIESTE

Nessuna nuova. La PR #441 è solo documentazione: si mergia secondo la regola di CLAUDE.md §10.

## Esito

1. **Regola dei comandi copiabili**: FATTA. In CLAUDE.md §3, «Stile verso l'operatore», c'è il nuovo punto (5): ogni comando che l'operatore deve lanciare va in un blocco di codice a sé, uno per passo, così lo copia col tasto. Richiesta dell'operatore del 6 dicembre.
2. **Bacheca comune**: FATTA. Una notizia in `reports/bacheca.md` per le altre chat.
3. **Stato del progetto**: FATTO. In `reports/stato_progetto.md` c'è la riga della regola. La PR #437 (minimi a 12 caratteri) è segnata come mergiata (51c9828f). C'è anche lo stato del Mac: token nuovo, `installa.sh` rilanciato, CRM acceso.

## Anomalie

- Sul Mac la copia cifrata giornaliera su iCloud è SPENTA: nel `.env` manca `GAS_CRM_BACKUP_PASSWORD`. Non è un errore, la copia si accende solo con la password, e i passi sono già stati dati all'operatore. Finché resta spenta, se il Mac si rompe il CRM va perso.

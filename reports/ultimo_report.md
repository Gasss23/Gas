# Ultimo report — 6 dicembre 2026: comandi copiabili e pulizia dei «16 caratteri»

## DECISIONI UMANE RICHIESTE

1. Merge della PR #441: il check del bot è `neutral` (la PR tocca CLAUDE.md e `.claude/settings.json`), quindi decide l'operatore («mergia»).

## Esito

1. **Regola dei comandi copiabili**: FATTA. CLAUDE.md §3, «Stile verso l'operatore», punto (5): ogni comando che l'operatore deve lanciare va in un blocco di codice a sé, uno per passo, così lo copia col tasto. Lo ha chiesto l'operatore il 6 dicembre. C'è anche una notizia in `reports/bacheca.md`.
2. **Promemoria dopo la compattazione**: FATTO. Il testo di `.claude/settings.json` che riparte dopo la compattazione del contesto ora cita il punto (5). Chiude V-1 del bot sulla #441. Review #923-CRM APPROVATO.
3. **Pulizia dei «16 caratteri»**: FATTA.
   - `modules/crm/__main__.py`: il messaggio «manca GAS_CRM_TOKEN» prende il minimo da `server.TOKEN_MIN`. Test nuovo, fatto con un valore finto di 7.
   - Decisione 22 e `reports/report_notte.md`: rimandano alla decisione 23.
   - Chiude V-2 del bot sulla #437. Review #922-CRM APPROVATO. Suite CRM: 227 passed (prima 226).
4. **Stato del progetto**: FATTO. In `reports/stato_progetto.md` la PR #437 è segnata come mergiata (51c9828f) e c'è lo stato del Mac.
5. **V-2 del bot sulla #441** (frasi diverse tra handoff §0 e questo report): CHIUSA. Ora le due frasi coincidono.

## Anomalie

- **Copia cifrata del CRM SPENTA sul Mac**: nel `.env` manca `GAS_CRM_BACKUP_PASSWORD`. Finché resta spenta, se il Mac si rompe i dati del CRM vanno persi. L'operatore la sta accendendo adesso: i passi sono in chat. Poi va fatta una prova di ripristino.
- `scripts/crm/installa.sh` ha ancora il «12» scritto a mano nel messaggio del token. È una scelta: leggerlo da Python complicherebbe lo script. Nessun test lo lega a `TOKEN_MIN` (nota del revisore #922-CRM).

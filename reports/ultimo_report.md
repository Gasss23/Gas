# Ultimo report — 10 dicembre 2026: copia cifrata del CRM accesa sul Mac

## DECISIONI UMANE RICHIESTE

1. Merge della PR di questa fetta: solo documenti, si mergia secondo la regola di CLAUDE.md §10.

## Esito

1. **Copia cifrata giornaliera del CRM**: ATTIVA dal 10-12. L'operatore ha generato la password, l'ha salvata nell'app Password del Mac e nel `.env` (`GAS_CRM_BACKUP_PASSWORD`, riga già presente, una sola), poi ha rilanciato `installa.sh`. L'uscita dice «ATTIVA in …/Gas CRM (copie cifrate) (prova di scrittura riuscita)».
2. **Rischio accettato dall'operatore**: la password è comparsa in chat, perché l'operatore ha incollato l'uscita del Terminale. L'agente ha consigliato di cambiarla; l'operatore ha deciso di tenerla. Scritto in `reports/stato_progetto.md`, «Fatti sul Mac».
3. **Git sul Mac**: prima del `git pull`, una modifica locale a `.claude/agents/memoria_revisore.md` è stata messa da parte con `git stash` («memoria revisore del Mac, 10-12»). È da guardare.
4. **Password della scheda**: scritta in «Fatti sul Mac» (impostata dall'operatore a inizio dicembre). Chiude V-1 (BASSA) del bot sulla #459.
5. **Stato del progetto**: il passo del token CRM è segnato come fatto.
6. **Prova di ripristino**: FATTA dall'operatore il 10-12. `python -m modules.crm ripristina … --dest /tmp/prova_crm.db` ha detto «Database ripristinato»: la copia si apre con la password ed è integra. La copia di prova è stata cancellata. Tolta da «Da fare sul Mac», scritta in «Fatti sul Mac».
7. **Merge di main (PR #448 dell'altra chat)**: la #459 era in conflitto. Merge 0c6de22f: i conflitti erano solo nei log di sessione e sono stati risolti con la regola 3 di `reports/lavoro_parallelo.md`. Review #947-CRM: APPROVATO CON RISERVE.
8. **Riserve della review #947-CRM**, chiuse nello stato:
   - R-947CRM-1: #455 segnata mergiata, intestazione «Su main (e69bc4b0)», verdetto del bot sull'head 5f007aec nella riga della #448;
   - R-947CRM-2: tolte da «PR aperte» la #446 e il doppione della #440;
   - cosmetica: le note di R6 che vivevano solo nell'handoff di main sono in «Riserve aperte».

## Anomalie

- Nella copia ripristinata risultavano 0 clienti. È giusto solo se l'operatore non ne ha ancora inseriti: da confermare con l'operatore.

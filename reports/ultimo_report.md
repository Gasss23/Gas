# Ultimo report — 10 dicembre 2026: copia cifrata del CRM accesa sul Mac

## DECISIONI UMANE RICHIESTE

1. Merge della PR di questa fetta: solo documenti, si mergia secondo la regola di CLAUDE.md §10.

## Esito

1. **Copia cifrata giornaliera del CRM**: ATTIVA dal 10-12. L'operatore ha generato la password, l'ha salvata nell'app Password del Mac e nel `.env` (`GAS_CRM_BACKUP_PASSWORD`, riga già presente, una sola), poi ha rilanciato `installa.sh`. L'uscita dice «ATTIVA in …/Gas CRM (copie cifrate) (prova di scrittura riuscita)».
2. **Rischio accettato dall'operatore**: la password è comparsa in chat, perché l'operatore ha incollato l'uscita del Terminale. L'agente ha consigliato di cambiarla; l'operatore ha deciso di tenerla. Scritto in `reports/stato_progetto.md`, «Fatti sul Mac».
3. **Git sul Mac**: prima del `git pull`, una modifica locale a `.claude/agents/memoria_revisore.md` è stata messa da parte con `git stash` («memoria revisore del Mac, 10-12»). È da guardare.
4. **Password della scheda**: scritta in «Fatti sul Mac» (impostata dall'operatore a inizio dicembre). Chiude V-1 (BASSA) del bot sulla #459.
5. **Stato del progetto**: in «Da fare sul Mac» la conferma della copia è sostituita dalla prova di ripristino; il passo del token CRM è segnato come fatto.

## Anomalie

- Manca ancora la prova di ripristino della copia cifrata: un backup mai riaperto non è provato.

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
9. **Bot sulla #459 (head eefdc007)**: APPROVATO CON RISERVE, una BASSA e due COSMETICHE, tutte chiuse:
   - V-1 BASSA: «PR aperte» ripulita, cioè #448, #440, #452 (anch'essa mergiata) e #457 spostate in «Su main», e le riserve della #448 portate in «Riserve aperte»;
   - V-2 COSMETICA: tolti due doppioni in «Riserve aperte», ora lo stato ha 104 righe;
   - V-3 COSMETICA: la frase di §4 dell'handoff ora cita anche la memoria del revisore.
10. **Bot sulla #459 (head 138601d9)**: APPROVATO CON RISERVE, una BASSA chiusa: l'handoff ora indica `23d7b1e5` come base del diff (§2 e §5).
   Bot sulla #459 (head e6d22dc9): APPROVATO CON RISERVE, una BASSA chiusa: dopo lo spostamento in «Su main» la riga della #448 aveva perso il verdetto del bot su 5f007aec (R-947CRM-1), ora rimesso.
11. **Secondo merge di main (#457, solo documenti)**: merge e8fcc4ee, con i conflitti risolti con la regola 3. Non tocca il perimetro, quindi non serve il revisore.
12. **Decisioni 26-28 dell'operatore** (scritte in `reports/crm/decisioni.md`, `domande.md`, `guida.md` §7, roadmap e stato):
   - broker attuale più storico, e più deal per broker;
   - le cifre dei deal le dà l'operatore all'agente, mai nel repo;
   - i messaggi ai clienti partono al momento giusto, con frequenza per cliente e dopo un risultato positivo.

## Anomalie

- Nessuna. Nella copia ripristinata c'erano 0 clienti, ed è giusto: l'operatore ha confermato di non averne ancora inseriti.

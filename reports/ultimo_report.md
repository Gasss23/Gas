# Ultimo report — 6 dicembre 2026: deal per broker e obiettivi da rivedere

## DECISIONI UMANE RICHIESTE

1. Merge della PR #443: l'operatore ha detto «mergia» l'8-12. Prima del merge si è dovuto unire main (PR #435 dell'altra chat), quindi si mergia quando la CI è verde sulla nuova testa e il bot non ha finding ALTA/MEDIA.
2. Domanda 2 di `reports/crm/domande.md`: gli obiettivi da decidere insieme prima dei primi messaggi veri ai clienti (quanto guadagnare, ogni quanto scrivere).

## Esito

1. **Deal per broker**: REGISTRATO, da costruire. Decisione 24 di `reports/crm/decisioni.md` e fetta 2 di `reports/crm/guida.md` §7: per ogni broker gli accordi dell'operatore (rebate personale, performance fee, CPA) e il broker su cui sta adesso ogni cliente, con le viste ordinate per broker. Le cifre stanno solo nel CRM sul Mac, mai nel repo, che è pubblico.
2. **Obiettivi da rivedere**: REGISTRATO come domanda 2 di `reports/crm/domande.md`.
3. **Servizi e commissioni**: decisione 25, l'operatore li inserisce direttamente nella scheda «Servizi» del CRM. La domanda 1 resta aperta solo per i servizi fuori dai tre modi di pagamento. Chiude V-1 del bot sulla #443 (verdetto su 44742f55).
4. **Roadmap**: la riga del CRM in `reports/roadmap.md` cita la fetta «deal per broker» e, tra le cose dell'operatore, la domanda 2. Chiude V-1 del bot sulla #443.
5. **Stato del progetto**: c'è la riga delle richieste nuove. La PR #441 è segnata come mergiata (24acdd1a). Chiusa V-1 del bot sulla #441: il passo sul Mac era già fatto.

6. **Merge di main c81f30f2 (#435) nel ramo**: FATTO (56ba27a9). Conflitti solo nei report: handoff, ultimo_report e diff_sessione tenuti dal ramo, stato_progetto unito a mano. Review #924-CRM APPROVATO CON RISERVE. R-924CRM-1 (bassa) chiusa in 9d8d5f03: nello stato la #435 risulta mergiata, con la V-1 aperta del bot sulla regex del comando, e c'è una notizia in bacheca per la chat Voce/Mani.

## Anomalie

- Note aperte della PR #441, ora scritte anche in `reports/stato_progetto.md` (V-1 del bot sulla #443, verdetto su d8111610): il «12» scritto a mano in `scripts/crm/installa.sh`, che nessun test lega a `TOKEN_MIN`; l'hook «compact» non provato dopo una compattazione vera.

- Copia cifrata del CRM: alla scrittura di questo report l'operatore la sta accendendo (`GAS_CRM_BACKUP_PASSWORD`). Non è ancora confermata ATTIVA.

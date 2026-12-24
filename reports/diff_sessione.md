# Diff di sessione — 2026-12-24 sera — note BASSE rimaste sull'invio automatico C, dopo il merge della #554 (chat CRM)

File toccati (`git diff --stat c22b2f40..HEAD`, base = main dopo la #554):

- `modules/crm/invio.py`: script di Invio con un blocco per le istruzioni prima del tasto (errore 7098, sicuro); `premi_invio` riconosce il 7098; nel giro il ripristino della proposta e la riga della lista vanno insieme, e se il ripristino non riesce la nota segue lo stato vero (`_nota_non_ripristinata`); riassunto con «lista #N chiusa»; `invio-prova` con l'invio acceso solo verso `GAS_CRM_NUMERO_PROVA` (`numero_prova`, che nomina l'impostazione se non è valida); testa del modulo con l'unica eccezione alla lista approvata.
- `modules/crm/store.py`: `ripristina_non_inviata(..., riga_lista=)` segna la riga nella stessa transazione.
- `tests/test_unit_crm.py`: 5 test nuovi (ripristino atomico, errori prima del tasto, WhatsApp mancante, nota secondo lo stato, numero di prova sbagliato), 3 aggiornati (prova col numero dell'operatore, riga non segnata, lista chiusa); `GAS_CRM_NUMERO_PROVA` nella fixture che pulisce l'ambiente; pulizia (un `tmp_path`, righe vuote).
- `reports/crm/guida.md`: `GAS_CRM_NUMERO_PROVA` nella tabella delle impostazioni; la prova acceso va solo al numero dell'operatore (per il numero finto lo si mette per un momento in `GAS_CRM_NUMERO_PROVA`); 7098 tra i casi sicuri; caso raro della riga «non tornata da approvare».
- `reports/stato_progetto.md`: #554 in «Su main», riga «Sul Mac il codice è a» (c22b2f40), fatti sul Mac del 24-12 sera, passi per la prova acceso, riserve chiuse e nuove.
- `reports/bacheca.md`: #554 mergiata, Mac a c22b2f40, due servizi di M1 con codice d'uscita 1.
- `.claude/agents/memoria_revisore.md`: riga del revisore per le review #1098-CRM, #1099-CRM e #1100-CRM (commit suoi).
- `reports/ultimo_report.md`, `reports/handoff.md`, `reports/diff_sessione.md`: report di fine task.

Nota: questo file si riscrive a ogni sessione; la storia completa sta in git.

# Diff di sessione — 2026-12-24 notte — lista da approvare e invio automatico C (chat CRM)

File toccati (`git diff --stat 2fa5eee3..HEAD`, base = main dopo la #553):

- `modules/crm/invio.py` (nuovo): lista da approvare (candidate, prepara, testo per l'operatore con solo nome e proposta) e invio canale C (`CanaleWhatsAppMac`, `invia_lista`, `invia_lista_fino_in_fondo`, stop di emergenza, prova), con le sicurezze delle decisioni 29-40.
- `modules/crm/messaggi.py`: testi approvati nel «servizio nuovo» (testo 3 al livello 1, testo 1 al 2, testo 2 al 3), segnaposto `{Periodo}`, `modello_di` e `MODELLI_APPROVATI`; docstring delle regole dei testi.
- `modules/crm/store.py`: colonna `modello` sulle proposte (migrazione), azzerata quando il testo cambia; tabelle `crm_liste` e `crm_liste_righe` coi loro metodi; `transiziona_proposta(..., impronta_attesa=)`.
- `modules/crm/motore.py`: passa il modello del testo alle proposte; il «servizio nuovo» cita il risultato del cliente nel mese (non nomina più un servizio).
- `modules/crm/__main__.py`: comandi `lista-prepara`, `lista-mostra`, `lista-togli`, `lista-approva`, `lista-annulla`, `lista-invia` (`--max`, `--attendi`), `invio-stop`, `invio-riprendi`, `invio-prova`.
- `tests/test_unit_crm.py`: 3 test aggiornati ai testi nuovi, 22 test nuovi (canale WhatsApp sempre finto), fixture che toglie le impostazioni dell'invio dall'ambiente.
- `reports/crm/guida.md`: sezione sulla lista e sull'invio C, condizioni per accenderlo, limiti; impostazioni nuove; prossime fette.
- `reports/crm/proposta_whatsapp_upsell.md`: punti 4 e 5 della sezione 4 in ordine (V-2 della #553), testi in `messaggi.py`, comandi già pronti.
- `reports/crm/decisioni.md`: nota sotto la decisione 40 (codice pronto, interruttore dopo l'accettazione scritta).
- `reports/stato_progetto.md`: intestazione, #553 in «Su main», riserve della #553 e della review #1087-CRM, «Da fare sul Mac» per accendere la C, voce 8.
- `.claude/agents/memoria_revisore.md`: righe del revisore per la review #1087-CRM (commit suo).
- `reports/ultimo_report.md`, `reports/handoff.md`, `reports/diff_sessione.md`: report di fine task.

Nota: questo file si riscrive a ogni sessione; la storia completa sta in git.

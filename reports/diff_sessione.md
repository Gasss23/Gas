# Diff della sessione — 6 dicembre 2026

(Il file si riscrive a ogni sessione. La storia completa sta in git.)

| File | Cosa è cambiato | Perché |
|---|---|---|
| `CLAUDE.md` | punto (5) di «Stile verso l'operatore»: i comandi vanno in blocchi copiabili | richiesta dell'operatore del 6-12 |
| `.claude/settings.json` | il promemoria che riparte dopo la compattazione del contesto cita il punto (5) | V-1 del bot sulla #441; review #923-CRM |
| `modules/crm/__main__.py` | il messaggio «manca GAS_CRM_TOKEN» usa `server.TOKEN_MIN` | V-2 del bot sulla #437; review #922-CRM |
| `tests/test_unit_crm.py` | test `test_serve_senza_token_dice_il_minimo_vero` | prova il punto sopra con un valore diverso da quello reale |
| `reports/crm/decisioni.md`, `reports/report_notte.md` | rimando alla decisione 23 accanto ai vecchi «16 caratteri» | V-2 del bot sulla #437 |
| `reports/bacheca.md` | notizia sulla regola nuova | vale per tutte le chat |
| `reports/stato_progetto.md` | riga della regola e stato del Mac; PR #437 segnata come mergiata | fotografia viva del progetto |
| `.claude/agents/memoria_revisore.md` | righe delle review #922-CRM e #923-CRM | memoria del revisore |
| `reports/ultimo_report.md`, `reports/diff_sessione.md`, `reports/handoff.md` | report di fine task | regola di reporting |

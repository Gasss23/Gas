# Ultimo report — 2026-12-17 — Firme a voce (R8), prima fetta

Sotto-chat di M1, ramo `claude/voce-firme`, PR #489.

## DECISIONI UMANE RICHIESTE

1. Merge della PR #489 (fetta di sicurezza: revisore APPROVATO CON RISERVE, poi verifica esterna, bot e secondo passaggio di M1).
2. (non urgente) Altre azioni nella lista bianca delle firme a voce (oggi solo `avvisa_operatore`): ogni voce nuova la decide l'operatore.
3. (non urgente) Firma a voce anche dal microfono del Mac: non sa chi parla, quindi oggi è esclusa.

## Esito

- **Fetta 1 — Firme a voce sui vocali Telegram**: FATTA.
  - Lista bianca nel cancello: `modules/gate/gate.py` (`FIRMABILI_A_VOCE`, `firmabile_a_voce`), oggi solo `avvisa_operatore`.
  - Bot: `modules/telegram/bot.py`, sezione «firme a voce». Dopo il turno di un vocale che mette in attesa UNA sola azione nuova della lista bianca, Gas rilegge l'azione esatta (testo e voce, scritti dal codice dai dati salvati). Un vocale nuovo dello stesso mittente che dice solo «Procedi»/«Annulla», entro 2 minuti, firma come il bottone. Ogni altro messaggio chiude la firma a voce; i bottoni restano validi.
  - Solo bottoni: ogni azione irreversibile (codice madre di livello 2, CRM, manutenzione, invii), `write_file`, `richiedi_sviluppo`, `browser_scrape`, `in_sottofondo`.
  - Documenti: `reports/design_cancello.md` §4g, `reports/roadmap.md` riga R8 «Firme a voce» (🟡).
  - Test: `tests/test_unit_telegram_voce.py` (126 passed, coda vera), `tests/test_unit_kernel.py` T127 (round-trip col kernel vero; suite 1387 PASS, 0 FAIL).
  - Revisore: #995 APPROVATO CON RISERVE (R-995-1 chiusa nello stesso commit), poi #996 APPROVATO CON RISERVE.
  - Bot sulla prima testa (9b737609): NON approvata per V-1 (un «Annulla» a voce con firme in coda lasciava viva la domanda «sì» di annullo/merge) e V-2 BASSA (scadenza). Chiuse in 23090cbf con test; review #997 APPROVATO.
  - Verifica esterna #489 (commento sulla PR): APPROVATO CON RISERVE, tre BASSE (domini nudi/email nel filtro degli indirizzi, dichiarato in §4g; «Procedi» con richieste in coda va ai bottoni e non al modello, voluto; R-995-2) e una cosmetica.
- **Microfono del Mac**: DEFERITA — non riconosce chi parla; decide l'operatore.
- **Correzione della riga R8 «ElevenLabs a pagamento» (bot V-1 della #487)**: DEFERITA — resta alla PR #487, per non creare conflitti sulla roadmap.

## Anomalie

- La guardia T78p (thread della voce isolato) vietava un parametro nuovo di `_consegna_voce`. Ho tolto il parametro: la rilettura passa per la via normale, e la firma a voce si apre solo se la voce la dice tutta e uguale.
- Riserve aperte: R-995-2 BASSA (firma a voce non distinta nel DB da quella coi bottoni) e cosmetiche, registrate in `reports/stato_progetto.md`.

# Ultimo report — 2026-12-17 — Firme a voce: riserve basse della #489

Sotto-chat di M1, ramo `claude/voce-firme-basse`, PR #495.

## DECISIONI UMANE RICHIESTE

1. Merge della PR #495. Regola di M1 (PR #492): con bot success, CI verde e sole riserve basse o cosmetiche la mergia M1.
2. (non urgente, invariate) Altre azioni nella lista bianca delle firme a voce; firma a voce dal microfono del Mac.

## Esito

- **Fetta 1 — Secondo passaggio di M1 sulla #489**: FATTA. Un messaggio o un vocale di un altro membro della chat non chiude più la firma a voce: il controllo è in `modules/telegram/bot.py`, `prendi_di`/`togli_di`. Senza firma né richieste in coda, «Procedi»/«Annulla» lascia la domanda «sì» a `conferma_annullo`.
- **Fetta 2 — Bot #489 V-1 su d87f285c**: FATTA. Dopo `resolve_approval`, un esito illeggibile dà una risposta di ripiego; il messaggio non va mai al modello.
- **Fetta 3 — Verifica esterna #489 V-1/V-2**: FATTA, con R-998-2 e R-999-1 della revisione.
  - Il testo letto a voce rifiuta domini (anche accentati), email e lettere fuori da ASCII + Latin-1.
  - Restano ammessi «…», gli accenti, € e le virgolette tipografiche.
- **Fetta 4 — Bot #487 V-1**: FATTA. Corretta la riga R8 della roadmap su ElevenLabs.
- **Fetta 5 — R-995-2** (registro della firma a voce uguale a quella coi bottoni): DEFERITA. È un limite dichiarato; un segno nel diario sarebbe una fetta a parte.
- Test:
  - `tests/test_unit_telegram_voce.py`: 147 passed.
  - `tests/test_unit_kernel.py`: 1396 PASS, 0 FAIL, sul primo diff della fetta.
- Revisore: #998 → #999 APPROVATO CON RISERVE, #1000 APPROVATO.

## Anomalie

- La suite del kernel è stata eseguita sul primo diff della fetta. I delta successivi toccano solo il filtro del testo dell'avviso e i suoi test, coperti da `test_unit_telegram_voce.py`.
- Il revisore non ha potuto committare la sua memoria (#998-#1000): l'hook del gate lo bloccava. La memoria entra nel commit di fine-task.

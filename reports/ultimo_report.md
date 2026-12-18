# Ultimo report — 2026-12-18 — Firme a voce: riserve basse dopo la #495

Sotto-chat di M1, ramo `claude/voce-firme-basse2`, PR #497.

## DECISIONI UMANE RICHIESTE

1. Merge della PR #497 secondo CLAUDE.md §10. Il merge autonomo esteso (PR #492) chiede, per le fette di sicurezza, il secondo passaggio OK di M1 su questa PR.
2. Merge della PR #496 (token di sessione del server voce): è aperta, tutti i check sono verdi e aspetta il secondo passaggio di M1.

## Esito

- **Fetta 1 — Inoltri (secondo passaggio di M1 sulla #495)**: FATTA. Un inoltro, anche dell'operatore, non chiude più la firma a voce, in nessun ramo.
- **Fetta 2 — Firma di un altro membro (bot #495 su 8161a4cd, V-2)**: FATTA. La firma non viene più sovrascritta: si usano solo i bottoni.
- **Fetta 3 — Filtro del testo (bot e verifica esterna #495)**: FATTA.
  - Rifiutati anche gli indirizzi IP nudi e «esempio_.it».
  - Fuori da ASCII passano solo le lettere accentate dell'italiano e delle lingue vicine.
- **Fetta 4 — Commenti, test del ripiego, scelta sulla domanda «sì» documentata in design §4g**: FATTA.
- **IPv6 nudi nel filtro**: DEFERITA. È un limite teorico dichiarato (#1001-VOCE).
- **Riserve basse della #496** (`time.time` invece di monotonic, test con un secondo client, tetto di 32 sessioni): DEFERITA. Le faccio dopo il merge della #496, per non creare conflitti.
- Test: `tests/test_unit_telegram_voce.py` 163 passed; `tests/test_unit_kernel.py` 1396 PASS, 0 FAIL.

## Anomalie

- Dopo il merge della #496 la #497 era di nuovo in conflitto con main: secondo merge di origin/main (8f7f7219), conflitti solo nei report, review #1006-VOCE-merge APPROVATO CON RISERVE (cosmetica: stato della #496 «aperta», corretto).
- La #497 era in conflitto con main (#488): merge di origin/main nel ramo (3860c17b), conflitti solo nei report, review #1004-VOCE-merge APPROVATO.
- Nella memoria del revisore, la riga #1001-VOCE diceva «NON salvata» ma era già committata (86ff6563): l'ho annotata.
- Il gate IP di `fine_task_finale.sh` ha fermato il primo push: un esempio di IP nel commento e nel test (sostituito con 127.0.0.1, review #1003-VOCE) e un esempio a quattro numeri nel verdetto #1001-VOCE, che il revisore ha riemesso scrivendolo a parole.

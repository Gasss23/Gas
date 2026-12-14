# Report — 2026-12-11 — Lezioni: caratteri invisibili e a-capo Unicode rifiutati (PR #472, sotto-chat di M1)

## DECISIONI UMANE RICHIESTE

1. Merge della PR #472: revisore APPROVATO (#964-LEZ). Lo decide M1 secondo CLAUDE.md §10, guardando il verdetto del bot.

## Esito

Richiesta di M1: la prossima voce utile della roadmap, senza decisioni dell'operatore e senza toccare i file delle PR aperte (#468-#471). Scelta: §5.4 «Separatori Unicode insoliti non rifiutati nelle lezioni».
- **Secondo riallineamento a main f9650465** (#470; richiesta di M1) — FATTA. Merge `433d46a0`; nello stato, le «PR aperte» sono quelle aperte su GitHub (#468, #469, #471, #472, #413), con #466, #470, #473 e #474 tolte, come chiesto da M1. Review #969-merge APPROVATO. Sul merge: kernel 1359 PASS, 0 FAIL; backup 65 passed.
- **Riallineamento a main 8a107ed3** (#473, #474; richiesta di M1 dopo il via dell'operatore) — FATTA. Merge `19c1fcdc`. Nello stato è cambiata una sola riga: la #474 (mergiata) è uscita dalle PR aperte. Review #968-merge APPROVATO. Sul merge: kernel 1359 PASS, 0 FAIL; telegram_voce più notte 359 passed.
- **Rifiuto in scrittura** — FATTA. `aggiungi_lezione` (`modules/memory/store.py`) rifiuta le categorie Zl, Zp, Cc, Cf e Cs: a-capo Unicode, NEL, tab, VT, FF, controlli bidi, larghezza zero e surrogati. Il messaggio elenca i codici dei caratteri trovati.
- **Lezioni già nel database** — FATTA. Nel prompt (pin e riflessione) ogni lezione passa da `_lezione_una_riga`: niente caratteri di formato e una riga sola.
- **Lista per chi approva** — FATTA. `gas lezioni lista` mostra i caratteri invisibili come ⟨U+XXXX⟩.
- **Test** — FATTA, prima del codice. T68t: 11 caratteri rifiutati, una lezione normale accettata. T68u: una lezione vecchia diventa una riga sola nel prompt. T68v: la lista mostra i codici. Kernel 1359 PASS, 0 FAIL.
- **Revisore** — #963-LEZ APPROVATO CON RISERVE: R-963LEZ-1, il surrogato non aveva un test, chiusa. #964-LEZ APPROVATO, cosmetiche nello stato.

## Anomalie

- Nessuna.

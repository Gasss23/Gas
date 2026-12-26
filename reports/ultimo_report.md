# Ultimo report — 2026-12-26 — comandi sul Mac, fetta 4: le modifiche fatte da Gas arrivano su Telegram (PR #562)

## DECISIONI UMANE RICHIESTE

1. Merge della PR #562, dopo #544, #560 e #561 su cui è costruita. Fetta di sicurezza che tocca `scripts/`: `verifica-bot` sarà neutral, quindi decide l'operatore (CLAUDE.md §10), dopo il secondo passaggio di M1.
2. «Fermati» a voce (decisione 5): tocca `modules/voice/`, zona della chat Voce. M1 deve assegnarlo a quella chat o autorizzare questa.

## Esito

- **Modifiche all'operatore**: `FATTA`. Alla fine di un lavoro chiesto da Telegram arriva il messaggio e, come file allegato, le modifiche. La base del confronto e l'elenco dei file li dà Gas, non chi ha lavorato. Avvisi se ci sono caratteri invisibili, file che non si leggono o file nuovi esclusi da `.gitignore`. Dal terminale non esce niente.
- **Arresto**: `FATTA`. Finestra del Terminale chiusa e spegnimento valgono come `ferma`. Se il processo che seguiva il lavoro è morto, `ferma` uccide quello che girava ancora e lo dice. «/sblocca» vale solo scritto da solo.
- **Note basse** delle review #1108-G e #1111-G e della verifica esterna sulla #561: `FATTE`.
- **«Fermati» a voce**: `DEFERITA — zona di un'altra chat, da assegnare`.
- **Token di Gas e PR aperta da Gas**: `DEFERITA — fetta 5`, serve il token GitHub dedicato e la regola di merge (§8 della proposta).

Review:
- #1109-G: APPROVATO CON RISERVE. Due MEDIE: chi lavorava nella gabbia poteva spegnere l'avviso sui caratteri invisibili, con nomi di file lunghissimi o con un `.gitattributes`. Corrette.
- #1112-G e #1113-G: APPROVATO CON RISERVE, solo basse e una cosmetica. Corrette.
- #1114-G: APPROVATO CON RISERVE, tre basse e una cosmetica. Corrette.
- #1116-G: APPROVATO CON RISERVE. Una MEDIA: sul Mac una cartella `.GIT` maiuscola faceva sparire file nuovi. Corretta.
- #1117-G: APPROVATO CON RISERVE, una cosmetica.
- #1118-G: APPROVATO CON RISERVE. Una MEDIA: il `git` di Apple può scrivere avvisi innocui a ogni comando, e ogni lavoro sarebbe stato rifiutato. Corretta.
- #1119-G: APPROVATO CON RISERVE, una cosmetica.

Verifica esterna su 0a4f4f38 (https://github.com/Gasss23/Gas/pull/562#issuecomment-8086573718): **APPROVATO CON RISERVE**, due MEDIE. V-1: da dentro la gabbia si poteva falsificare la base del confronto e nascondere modifiche; ora la base la manda Gas. V-2: test instabile, CI rossa; la causa era nel codice (data del segno di arresto), corretta anche nella #561.

Secondo giro su bb6fe6db (https://github.com/Gasss23/Gas/pull/562#issuecomment-8087536672): **APPROVATO CON RISERVE**, una MEDIA: una cartella che la raccolta non riesce ad aprire faceva sparire modifiche senza dirlo; ora la raccolta si ferma e dice perché. Il codice dopo questa correzione non ha ancora una verifica esterna sua: si rifà comunque quando la PR viene riallineata a main.

Test:
- `tests/test_unit_gabbia_lavoro.py`: 182 passed, 1 skipped da root (il test saltato gira da utente normale), da root e da utente normale. Prima: 106 passed.
- `tests/test_unit_gabbia.py`: 142 passed, 2 skipped.
- Kernel: 1445 PASS, 0 FAIL.
- Insieme largo (gabbia, lavoro, proxy, cancello, telegram, manutenzione, sottofondo, claude_cli): 2108 passed, 3 skipped.

## Anomalie

- La PR è la quarta di una catena (#544, #560, #561): resta in bozza e senza etichetta `verifica` finché le altre non sono mergiate, poi va riallineata a main.
- Telegram vero e macOS non provati da qui.

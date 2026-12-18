# Ultimo report — 2026-12-18 — Il messaggio di un non operatore contamina la finestra anche nei turni dopo

## DECISIONI UMANE RICHIESTE

1. Merge della PR di questa fetta dopo CI, bot, verifica esterna e secondo passaggio di M1 (fetta di sicurezza).
2. R-1017-1, deciso da M1: il lead da un messaggio inoltrato resta «non fidato»; conferma da Telegram coi bottoni nella prossima fetta.

## Esito

FATTA. Sotto-chat di M1, dopo il merge della #494 (con #490 e #491). Chiude la riserva 1 del secondo passaggio di M1 sulla #494 e le due BASSE di bot e verifica esterna rimaste (CR isolato, fonte della delega).

## Esito per fetta

1. **Messaggio di un non operatore che contamina la finestra**: FATTA (d9ed3b74). Il bot Telegram passa già `mittente_operatore=False` per un altro membro, un inoltro o un messaggio modificato: ora quel messaggio resta segnato nella storia e la finestra è contaminata finché c'è, quindi un «ok» successivo dell'operatore non fa partire `in_sottofondo` senza firma. Review #1017 e #1018 APPROVATO CON RISERVE.
2. **CR isolato nelle note**: FATTA (ammesso solo in CRLF).
3. **Fonte della delega per la decisione 12**: FATTA (testo di M1 nello stato).
4. **Conferma da Telegram dei lead non fidati**: DEFERITA — prossima fetta.
5. **Falso rosso del bot**: DEFERITA — fetta a parte.

## Test

- Kernel: 1419 PASS, 0 FAIL (main: 1415).
- sottofondo, telegram_voce, notte, gate: 1605 passed.

## Anomalie

- Primo tentativo col default False: 25 FAIL nei test del kernel (turni senza parametro segnati come non operatore). Risolto coi tre stati (None non segna).

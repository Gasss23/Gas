# Ultimo report — 2026-12-18 — Bot Telegram come servizio launchd sul Mac

## DECISIONI UMANE RICHIESTE

1. Merge della PR #503 secondo CLAUDE.md §10.
2. Dopo il merge, sul Mac: chiudere il bot acceso a mano in Terminal.app (Ctrl-C), `git pull` in `~/Gas`, poi `bash scripts/telegram/installa.sh`. Da lì il bot riparte da solo a ogni accesso; per riavviarlo dopo un pull `launchctl kickstart -k gui/$(id -u)/com.gas.telegram`.

## Esito

- **Riallineamento a main e1388d9b (19-12, «Mergia tutte» dell'operatore)**: `FATTO` — merge 86c07a2c, conflitti solo in report, memoria e .gitignore; review #1035-S-merge APPROVATO CON RISERVE (R-1035Sm-1 COSMETICA, corretta).
- **Riserve del bot su b6ba1699 (failure per formato del verdetto)**: `FATTE` — LEGGIMI: spegnere il bot del Mac prima di quello del server; commento dell'attesa di installa.sh (b6ac2f61, review #1036-S, R-1036S-1 COSMETICA). Test telegram* 250 passed; telegram* + sottofondo + crm 849 passed (revisore).

- **Plist `com.gas.telegram`**: `FATTA` — avvio con `caffeinate -s -w` e `exec` del python di `.venv` dalla cartella di Gas; RunAtLoad; KeepAlive solo dopo un'uscita anomala, al più ogni 30 s; `ExitTimeOut` 120 s; log in `~/Library/Logs/gas-telegram.log`. Il token NON è nel plist né negli argomenti: `gas.py` lo legge dal `.env`.
- **`installa.sh`, `spegni.sh`, `LEGGIMI.md`**: `FATTA` — controlli del `.env` senza stampare segreti, lista bianca della cartella, stop se c'è un bot acceso a mano, bootout/bootstrap, controllo finale sul log.
- **Un solo bot per cartella**: `FATTA` — lucchetto `flock` su `.gas_telegram.lock`; il secondo bot esce con codice 3 prima di toccare la rete; §9 se `flock` manca.
- **SIGTERM come Ctrl-C**: `FATTA` — uscita in ordine (coda della voce chiusa, codice 0); i SIGTERM successivi si ignorano.
- **CI e perimetro**: `FATTA` — il file di test nuovo nella suite voce della CI; `scripts/telegram/` nel perimetro di review.
- **Prova sul Mac (launchctl vero, caffeinate, ExitTimeOut)**: `DEFERITA — si fa sul Mac dopo il merge`.

Review: #1018-TG, #1019-TG (delta: ExitTimeOut, test del secondo SIGTERM, limiti dichiarati), #1020-TG-merge (merge di main con la #502): tutte APPROVATO CON RISERVE, solo BASSE/COSMETICHE.

Test: Telegram servizio + voce 215 passed; notte 279 passed; kernel 1400 PASS (revisore).

## Dopo bot, verifica esterna e secondo passaggio di M1 (head 9a6d2022)

Bot NEUTRAL (tocca ci.yml: merge dell'operatore), APPROVATO CON RISERVE; verifica esterna APPROVATO CON RISERVE (tutte BASSE); secondo passaggio di M1 OK. Delta 3931bce3: lucchetto nella cartella di Gas anche se il bot si lancia da un'altra cartella (verifica esterna V-1), attesa fino a 130 s dopo bootout (V-2, bot V-1), limiti dichiarati nel LEGGIMI (lucchetto per cartella e fail-open, pgrep, GAS_CLAUDE_BIN nel .env). Review #1021-TG APPROVATO CON RISERVE (R-1021TG-1 BASSA, R-1021TG-2 COSMETICA). Test servizio 37 passed.

## Riallineamento a main (18-12, dopo #494, #505, #504)

Merge di origin/main 1f654e1b nel ramo, commit 58578c87: `modules/telegram/bot.py` unito da git (main: solo `dal_operatore`/`mittente_operatore`, nessuna riga del ramo toccata), conflitti solo nei report (regola 3). Review #1026-TG-merge APPROVATO. Kernel 1419 PASS; notte + Telegram servizio + voce 503 passed (revisore).

## Anomalie

- Il commit 396c8951 è partito con l'handoff vecchio: il file col verdetto #1026-TG-merge era scritto da un comando bloccato dal gate di review (che non era partito). Handoff aggiornato nel commit dopo.

- Il lavoro è stato scritto da un agente esecutore nel worktree; revisore, commit, report e PR fatti da questa sessione.

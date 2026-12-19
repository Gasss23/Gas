# Ultimo report — 2026-12-19 — Mac portato a e1388d9b: fatti sul Mac e riavvii; main unito dopo #503, #519, #507, #509 e #526 (chat CRM, PR #528)

## DECISIONI UMANE RICHIESTE

1. Nessuna decisione nuova. Sul Mac (operatore): i passi di «Pull e riavvii» in «Da fare sul Mac» di `reports/stato_progetto.md`. I riavvii di server voce (`com.gas.voce.server`), ascolto e CRM sul codice e1388d9b sono di questa chat; il pull successivo porta #503, #519, #507, #509 e #526 di altre chat, coi loro passi (servizio Telegram, servizio della coda).

## Esito

- **Fatti sul Mac del 19-12 nello stato** (CLAUDE.md §3 «Fatti sul Mac»): `FATTA` — pull a e1388d9b con la terza stash della memoria del revisore, ascolto riavviato, bot Telegram acceso a mano dopo il pull, etichetta sbagliata data dall'agente per il server voce (`com.gas.voce` invece di `com.gas.voce.server`) e comando corretto.
- **Riga «Pull e riavvii» riscritta**: `FATTA` — un solo pull, poi SUBITO server voce e bot Telegram come servizio (#515, R-1041-8, #503; R-1066CRM-1), poi ascolto, pagina e CRM, servizio della coda (#518), `/clear` e `/coda` (R-1064CRM-4); #509 e #526 già coperti (R-1067-3).
- **Verdetti finali del bot nelle riserve** (regola R-924CRM-1): `FATTA` — #500 (V-1 BASSA chiusa: «cinque» merge nella riga della #493), #503 su adf232b4, #519 su d9126b21, #507 su ae6da342, #509 su 6dccdb92, #526 su acf06eac; più le riserve dei §7 scartati di #503, #519 e #526 (R-1062CRM-1, R-1064CRM-2, R-1067-1, R-1067-2); nella riga della #506 il tetto «15 s dalla #507» (bot #507 V-1).
- **«PR aperte» e «Su main» allineate via API**: `FATTA` — #511, #512, #524, #527, #503, #518, #519, #507, #509 e #526 in «Su main»; #522, #523 e #525 portate da «PR aperte» a «Riserve aperte»; aperte #529, #528, #510, #413.
- **Quattro merge di main nel ramo** (ruleset strict): `FATTA` — 3fb32b40 (61c650b3, #503; review #1062-CRM), 060e6e7e (621226cd, #519 con #518; review #1064-CRM), a6d630f9 (ff2cf804, #507; review #1066-CRM), 16f7779c (4207fd6c, #509 e #526; review #1067), tutte APPROVATO CON RISERVE; tolte le copie vecchie reintrodotte dai merge (#504 due volte, #499/#501) e rimessa la riga di #511/#512; intestazione dello stato senza doppioni.
- **Riavvii sul Mac**: `NON FATTA — li fa l'operatore`.

Review: #1062-CRM, #1064-CRM, #1066-CRM (numeri usati in parallelo anche da #519 e #526, quindi rinominati) e #1067, tutte APPROVATO CON RISERVE, solo BASSE e COSMETICHE, chiuse nei commit dopo ogni merge (solo reports/ e memoria del revisore). Bot sulla #528: d5f3a58b, e165eb9d, f5ebfbd9, 80dca120 e 44019933 APPROVATO CON RISERVE, sole BASSE e COSMETICHE, tutte chiuse nei commit successivi (su 44019933: V-1 conflitto con main, chiuso dal merge 16f7779c; V-2 intestazione senza la #507, corretta).

## Anomalie

- L'agente aveva dato all'operatore un'etichetta launchd sbagliata per il server voce (`com.gas.voce`). Quella giusta è nella lista `SERVIZI` di `scripts/voce/installa.sh` ed era già scritta nello stato: va presa da lì.
- Il merge della #503 su main ha rimesso due righe vecchie nello stato e ne ha tolta una ancora aperta (#511/#512): sistemato qui e scritto in bacheca.
- Numeri di review in collisione con altre chat (#1062, #1064, #1066): le nostre sono diventate -CRM; scritto in bacheca.
- Su main sono entrate PR di altre chat ogni 20-30 minuti (#503, #519, #507, #509, #526): ogni volta la #528 è stata riallineata (ruleset strict) con una review nuova.

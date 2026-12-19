# Ultimo report — 2026-12-19 — Mac portato a e1388d9b: fatti sul Mac e riavvii; main unito dopo #503 e #519 (chat CRM, PR #528)

## DECISIONI UMANE RICHIESTE

1. Nessuna decisione nuova. Sul Mac (operatore): i passi di «Pull e riavvii» in «Da fare sul Mac» di `reports/stato_progetto.md`. I riavvii di server voce (`com.gas.voce.server`), ascolto e CRM sul codice e1388d9b sono di questa chat; il pull successivo porta la #503 e la #519 di altre chat, coi loro passi (servizio Telegram, servizio della coda).

## Esito

- **Fatti sul Mac del 19-12 nello stato** (CLAUDE.md §3 «Fatti sul Mac»): `FATTA` — pull a e1388d9b con la terza stash della memoria del revisore, ascolto riavviato, bot Telegram acceso a mano dopo il pull, etichetta sbagliata data dall'agente per il server voce (`com.gas.voce` invece di `com.gas.voce.server`) e comando corretto.
- **Riga «Pull e riavvii» riscritta**: `FATTA` — un solo pull, poi i riavvii SUBITO (#515, R-1041-8), servizio Telegram (#503), servizio della coda (#518), `/clear` e `/coda` (review #1064 R-1064-4).
- **Verdetti finali del bot nelle riserve**: `FATTA` — #500 (V-1 BASSA chiusa: «cinque» merge nella riga della #493), #503 su adf232b4, #519 su d9126b21 (regola R-924CRM-1), più le riserve dei §7 scartati di #503 e #519 (R-1062CRM-1, R-1064-2).
- **«PR aperte» e «Su main» allineate via API**: `FATTA` — #511, #512, #524, #527, #503, #518 e #519 in «Su main»; #522, #523 e #525 portate da «PR aperte» a «Riserve aperte» (bot su f5ebfbd9 V-1); aperte #528, #526, #510, #509, #507, #413.
- **Due merge di main nel ramo** (ruleset strict): `FATTA` — 3fb32b40 (61c650b3, #503; review #1062-CRM) e 060e6e7e (621226cd, #519 con #518; review #1064), entrambe APPROVATO CON RISERVE; tolte due copie vecchie reintrodotte dal merge della #503 (#504, #499/#501) e rimessa la riga di #511/#512 che quel merge aveva tolto; intestazione dello stato senza doppioni (R-1064-1).
- **Riavvii sul Mac**: `NON FATTA — li fa l'operatore`.

Review: #1062-CRM (rinumerata: il #1062 l'aveva usato in parallelo la review del merge nella #519) e #1064 APPROVATO CON RISERVE, solo BASSE e COSMETICHE, chiuse in questo commit di fine-task (solo reports/ e memoria del revisore). Bot sulla #528: d5f3a58b, e165eb9d e f5ebfbd9 APPROVATO CON RISERVE, sole BASSE e COSMETICHE, tutte chiuse nei commit successivi.

## Anomalie

- L'agente aveva dato all'operatore un'etichetta launchd sbagliata per il server voce (`com.gas.voce`). Quella giusta è nella lista `SERVIZI` di `scripts/voce/installa.sh` ed era già scritta nello stato: va presa da lì.
- Il merge della #503 su main ha rimesso due righe vecchie nello stato e ne ha tolta una ancora aperta (#511/#512): sistemato qui e scritto in bacheca.
- Due review con lo stesso numero #1062 (questa chat e la #519, in parallelo): la nostra è diventata #1062-CRM.

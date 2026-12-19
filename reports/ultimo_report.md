# Ultimo report — 2026-12-19 — Mac portato a e1388d9b: fatti sul Mac e riavvii che restano; main unito dopo la #503 (chat CRM, PR #528)

## DECISIONI UMANE RICHIESTE

1. Nessuna decisione nuova. Sul Mac (operatore), in ordine: riavvio SUBITO del server voce (`com.gas.voce.server`), poi ascolto, poi CRM; `/clear` e `/coda` nella chat di Telegram; poi un altro `git pull` (entra la #503), bot a mano chiuso con Ctrl-C e `bash scripts/telegram/installa.sh`. Tutto in «Da fare sul Mac» di `reports/stato_progetto.md`.

## Esito

- **Fatti sul Mac del 19-12 nello stato** (CLAUDE.md §3 «Fatti sul Mac»): `FATTA` — pull a e1388d9b con la terza stash della memoria del revisore, ascolto riavviato, bot Telegram acceso a mano dopo il pull, etichetta sbagliata data dall'agente per il server voce (`com.gas.voce` invece di `com.gas.voce.server`) e comando corretto.
- **Riga «Pull e riavvii» riscritta corta**: `FATTA` — restano solo i riavvii, in ordine e da fare SUBITO per la #515 (bot #528 V-1 del secondo giro); poi il pull della #503 e l'installazione del servizio Telegram.
- **Verdetto finale del bot sulla #500 nelle riserve** (V-1 BASSA chiusa correggendo «quattro» in «cinque» merge nella riga della #493; V-2 COSMETICA registrata): `FATTA`.
- **«PR aperte» e «Su main» allineate via API**: `FATTA` — #524, #527, #511, #512 e #503 in «Su main»; aperte #528, #526, #519, #518, #510, #509, #507, #413.
- **Merge di main 61c650b3 (#503) nel ramo** (ruleset strict): `FATTA` — review #1062 APPROVATO CON RISERVE; verdetto finale del bot sulla #503 nelle riserve (regola R-924CRM-1); tolte due copie vecchie reintrodotte dal merge della #503 (#504, #499/#501); rimessa la riga di #511/#512 che quel merge aveva tolto (R-1062-2); riserve del §7 dell'handoff della #503 portate nello stato (R-1062-1); titolo di «Su main» aggiornato (R-1062-4); riga in bacheca (R-1062-3).
- **Riavvii sul Mac**: `NON FATTA — li fa l'operatore`.

Review: #1062 APPROVATO CON RISERVE sul merge di main (R-1062-1/2 BASSE, R-1062-3/4 COSMETICHE: chiuse in questo commit di fine-task, solo reports/). Bot sulla #528: su d5f3a58b V-1 e V-2 BASSE, chiuse in e165eb9d; su e165eb9d V-1 BASSA (urgenza dei riavvii) e V-2 COSMETICA (`**` in più), chiuse nel merge 3fb32b40.

## Anomalie

- L'agente aveva dato all'operatore un'etichetta launchd sbagliata per il server voce (`com.gas.voce`). Quella giusta è nella lista `SERVIZI` di `scripts/voce/installa.sh` ed era già scritta nello stato: va presa da lì.
- Il merge della #503 su main ha rimesso due righe vecchie nello stato e ne ha tolta una ancora aperta (#511/#512): sistemato qui e scritto in bacheca.

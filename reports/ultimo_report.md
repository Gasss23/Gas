# Ultimo report — 2026-12-19 — /togli e ritardo massimo dei compiti a orario (decisione 15, PR #519), aggiornata con main

## DECISIONI UMANE RICHIESTE

1. Merge della PR #519: «Mergia tutte» dell'operatore del 19-12, la mergia M1 con la CI verde (la PR è aggiornata con main). È impilata sulla #518 (compiti a orario, neutral perché tocca `scripts/`: serve il «mergia» dell'operatore): va mergiata dopo la #518, poi riallineata.
2. Dopo il merge, sul Mac: `git pull` in `~/Gas` e riavvio di bot Telegram e server voce (cambiano `modules/sottofondo/` e `modules/telegram/bot.py`).

## Aggiornamento del 19-12

- **«Mergia tutte» dell'operatore** (via M1): la PR è aggiornata con main dopo la #527 con un merge (niente rebase né force-push). Il codice si è unito senza conflitti (main ha toccato voce, CRM e ingest; questa PR sottofondo, notte, bot e `gas.py`); conflitti solo nei report, nella bacheca e nella memoria del revisore. Review #1062 APPROVATO CON RISERVE (R-1062-1 bassa: stato preso da main vecchio, sistemato nel fine-task; R-1062-2 e R-1062-3 cosmetiche). Test sul codice unito: kernel 1445 PASS, 0 FAIL; sottofondo, notte, voce Telegram, CRM, ingest, cancello 2040 passed; voce (server, contesto) 345 passed (revisore).
- Secondo aggiornamento con main dopo il merge della #503 (merge a4926571): `modules/telegram/bot.py` unito in automatico, zone diverse; review #1063 APPROVATO CON RISERVE (R-1063-1 cosmetica: righe doppie su #499/#501/#504 nello stato, portate da main; R-1063-2 bassa: #503 tra le aperte, sistemata qui; R-1063-3 cosmetica, sistemata). Test: kernel 1445 PASS, 0 FAIL; voce Telegram, servizio Telegram, sottofondo, notte 928 passed.
- Il merge lo fa M1 con la CI verde.

## Esito

- **Ritardo massimo dei compiti a orario** (decisione 15a di M1): `FATTA` — un compito a orario che partirebbe con più di 6 ore di ritardo diventa «ko» con un avviso ««titolo» saltato: ora passata da N ore, rimettilo se serve».
- **/togli <numero>** (decisione 15b di M1): `FATTA` — toglie un solo compito in attesa (coda o a orario) col numero di /coda (numeri continui fra le due sezioni), solo da un messaggio nuovo dell'operatore; nei gruppi la risposta dice se era in coda o a che ora; un compito tolto non conta come «non riuscito» e non si legge a voce.
- **Bot #518 V-1** (pulizia silenziosa di un compito a orario bloccato): `FATTA` — resta fino a 30 giorni dopo la sua ora; lo chiude il controllo del ritardo, con avviso.
- **Riserve della review #1044**: `FATTA` (R-1044-1/2/3/4/5, docstring).
- **Riserve del secondo passaggio di M1 sulla #518 e di bot e verifica esterna sulla #518**: `DEFERITA — basse e cosmetiche, nello stato`.

Review: #1044, #1045 APPROVATO CON RISERVE.

Test: sottofondo + Telegram voce + notte + cancello 1745 passed; kernel 1445 PASS, 0 FAIL.

## Anomalie

- Nessuna.

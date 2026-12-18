# Ultimo report — 2026-12-18 — /togli e ritardo massimo dei compiti a orario (decisione 15, PR #519)

## DECISIONI UMANE RICHIESTE

1. Merge della PR #519 secondo CLAUDE.md §10 (la mergia M1). È impilata sulla #518 (compiti a orario, neutral perché tocca `scripts/`: serve il «mergia» dell'operatore): va mergiata dopo la #518, poi riallineata.
2. Dopo il merge, sul Mac: `git pull` in `~/Gas` e riavvio di bot Telegram e server voce (cambiano `modules/sottofondo/` e `modules/telegram/bot.py`).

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

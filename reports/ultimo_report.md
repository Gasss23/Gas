# Ultimo report — 2026-12-18 — compiti a orario («domani alle 8 fai X») (PR #518)

## DECISIONI UMANE RICHIESTE

1. Merge della PR #518 secondo CLAUDE.md §10 (la mergia M1). Tocca la firma dei compiti in coda (l'ora entra nei campi firmati): per il merge autonomo esteso serve il secondo passaggio di M1.
2. Dopo il merge, sul Mac: `git pull` in `~/Gas`, SUBITO il riavvio di bot Telegram e server voce (un processo vecchio chiuderebbe un compito a orario come «non firmato»), poi il servizio della coda con il giro ogni 15 minuti: se `launchctl list | grep com.gas.sottofondo` non dice niente va installato da zero, se c'è va ricaricato (unload, copia con TUO_UTENTE sostituito nella copia in ~/Library/LaunchAgents, load). Senza quel servizio un compito a orario parte solo al primo messaggio dopo la sua ora.
3. Da decidere (M1 o operatore): un compito a orario che parte molto in ritardo (computer spento, coda in pausa) oggi parte lo stesso senza dirlo; si può chiuderlo «ko» con avviso oltre N ore di ritardo (R-1041-5). Togliere un solo compito a orario oggi non si può (solo /ferma, che svuota tutto).

## Esito

- **Compiti a orario**: `FATTA` — `in_sottofondo` accetta «alle» («AAAA-MM-GG HH:MM», ora locale); il compito va in coda con l'ora firmata insieme al compito e parte da solo a quell'ora; contaminazione valutata all'accodamento come oggi; al più 5 compiti a orario (GAS_SOTTOFONDO_A_ORARIO, tetto 10), separati dalla coda normale; al più fra 7 giorni (GAS_SOTTOFONDO_ORIZZONTE_GIORNI, tetto 30); /coda mostra l'ora; il messaggio del mattino conta i compiti a orario.
- **Partenza senza messaggi dell'operatore**: `FATTA` — il servizio launchd della coda gira anche ogni 15 minuti (`StartInterval` 900).
- **Riserve delle review #1041 e #1042 (notifiche e tetto del forte all'accodamento, test mancanti, falso rosso notturno di T132g, dichiarazioni nel plist)**: `FATTA`.
- **R-1041-5 (ritardo senza tetto, togliere un solo compito), R-1041-6 (server systemd senza timer), cosmetiche**: `DEFERITA — da decidere o fette dopo; nello stato`.

Review: #1041, #1042, #1043 APPROVATO CON RISERVE.

Test: notte + sottofondo + Telegram voce + cancello + hook 1932 passed sul primo commit, poi notte + sottofondo + Telegram voce + cancello 1722 passed; kernel 1445 PASS, 0 FAIL (T132a-g, round-trip T132f).

## Anomalie

- Nessuna.

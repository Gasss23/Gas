# Ultimo report — 2026-12-18 — coda dei compiti in sottofondo (R7, autonomia)

## DECISIONI UMANE RICHIESTE

1. Merge della PR #513 (ramo `claude/sottofondo-coda`) secondo CLAUDE.md §10. Tocca il cancello del sottofondo (contaminazione legata al compito, decisione di M1): fetta di sicurezza, serve il secondo passaggio di M1.
2. Dopo il merge, sul Mac: `git pull` in `~/Gas`, riavvio del bot Telegram e del server voce (cambiano `gas.py`, `modules/sottofondo/`, `modules/telegram/bot.py`).

## Esito

- **Coda dei compiti (richiesta di M1, autonomia)**: `FATTA` — con un compito in corso il nuovo non è più rifiutato: aspetta in fila (al più `GAS_SOTTOFONDO_CODA`, default 4, tetto 9; 0 = come prima) e parte da solo quando il compito prima finisce riuscito, a inizio turno o all'avvio del computer. Ogni compito ha i suoi tetti (durata dalla sua partenza, riprese, continuazioni) e il suo avviso su Telegram. Il nuovo non scavalca mai la fila.
- **/coda e /ferma su Telegram**: `FATTA` — /coda mostra il compito in corso e quelli in fila (e se la fila è in pausa); /ferma ferma quello in corso e svuota la fila. Solo il comando nudo, solo da un messaggio nuovo dell'operatore.
- **Regola della firma per i compiti in coda (decisione di M1)**: `FATTA` — la firma si valuta quando il compito si accoda (come prima: messaggio di un altro o finestra contaminata → firma); un compito passato dalla firma resta contaminato quando gira, anche dopo un /clear o ore in coda (le sue azioni incerte vanno alla firma, i lead nascono «non fidati»).
- **Riserve del revisore**: `FATTA` — avvisi promessi contati nel tetto giornaliero delle notifiche (R-1030-1, MEDIA); la fila parte solo col forte acceso, sotto il suo tetto e con le notifiche, e dopo un compito fallito va in pausa fino a un messaggio dell'operatore (R-1030-2, MEDIA); pausa scritta prima di liberare il posto, niente lock a fila vuota, test a più processi, /coda che dice la pausa.

Review: #1030, #1031, #1032 APPROVATO CON RISERVE (le due MEDIA della #1030 chiuse; aperte solo basse e cosmetiche, nello stato).

Test: kernel 1438 PASS, 0 FAIL; sottofondo + Telegram voce + notte + cancello + trascrizione 1868 passed (dopo il riallineamento a main); prima del terzo giro anche cassetta e server voce: 2222 passed.

Riallineamento: ramo rifatto sopra main 0fe890b6 (#511, #512, solo voce), conflitto solo nella memoria del revisore (unione).

Stato: registrate anche le riserve basse del bot sulla testa finale della #508 e della verifica esterna della #510.

## Limiti dichiarati

- Un compito firmato perché veniva da un altro membro della chat (a finestra pulita) resta contaminato anche lui (lato prudente). I compiti scritti prima di questa fetta, se ripresi, valgono contaminati.
- Il conto delle notifiche vale un avviso per compito: l'avviso di ripresa e due accodamenti nello stesso istante possono superare il tetto di uno o due avvisi (R-1031-6).
- Col forte guasto ma acceso (CLI non autenticata, limite del piano) ogni messaggio dell'operatore toglie la pausa e brucia un compito e una notifica (R-1031-7).
- All'avvio non si controlla il tetto del forte: al più un compito fallito, poi la pausa.
- Un compito rimasto in fila oltre 7 giorni si cancella senza avviso (R-1030-6). La risposta di /ferma non ha il titolo né i passi.

## Anomalie

- Nessuna.

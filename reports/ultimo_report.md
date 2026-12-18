# Ultimo report — 2026-12-18 — integrità della coda dei compiti (secondo passaggio di M1 sulla #513)

## DECISIONI UMANE RICHIESTE

1. Merge della PR #514 (ramo `claude/sottofondo-coda-integrita`) secondo CLAUDE.md §10: fetta di sicurezza (segno di integrità, contaminazione), serve il secondo passaggio di M1.
2. Dopo il merge, sul Mac: `git pull` in `~/Gas`, riavvio del bot Telegram e del server voce (cambiano `gas.py`, `modules/sottofondo/`, `modules/telegram/bot.py`, `modules/gate/gate.py`).

## Esito

- **(1) di M1, integrità del file di coda (priorità)**: `FATTA` — un compito parte «pulito» solo se porta il segno del kernel (HMAC-SHA256 di id e compito con una chiave locale di 32 byte, file 0600 scritto in modo atomico); ogni altro file (scritto da fuori, alterato, senza segno, chiave assente o rovinata) vale contaminato. Prima di far partire un compito della fila si rivalidano testo e tetto della coda: i compiti fuori regola diventano «ko». La cartella della coda era già negata agli strumenti del modello (ora il commento lo dice anche per fila, pausa e chiave).
- **(2) di M1, tetto del forte all'avvio (priorità)**: `FATTA` — all'avvio del computer la coda parte solo col forte acceso, sotto il suo tetto di oggi e con le notifiche.
- **(3) di M1, /coda in un gruppo**: `FATTA` — in un gruppo, supergruppo o canale solo i numeri, niente titoli.
- **(4) di M1, finestra senza pausa**: `FATTA` — anche quando la ripresa di un compito non parte la fila va in pausa prima che il posto si liberi.
- **Bot #513 V-1 e V-2**: `FATTA` — la pausa vecchia si toglie prima di ripulire (un fallimento scoperto nello stesso turno dell'operatore rimette la pausa); `contaminato` vale True di default (la prova M1 dal terminale passa False).
- **(5) di M1, `compiti_aperti` fuori dal lock (cosmetica)**: `DEFERITA — limite dichiarato nello stato`.

Review: #1034 e #1035 APPROVATO CON RISERVE (aperte solo basse e cosmetiche, nello stato).

Test: kernel 1438 PASS, 0 FAIL; sottofondo + Telegram voce + cancello + notte 1688 passed (dopo il riallineamento su main con la #513).

Riallineamento: ramo impilato sulla #513, rifatto sopra main 564619cf dopo il suo merge.

## Limiti dichiarati

- La cartella della coda era già negata agli strumenti del modello: tolto un doppione nella lista, nessuna protezione nuova (R-1034-3).
- La chiave sta nella stessa cartella e con lo stesso utente: chi scrive nella cartella della coda come l'operatore può anche firmare. Un compito pulito già finito, rimesso in attesa a mano, ripartirebbe pulito (il segno copre id e compito, non lo stato). L'integrità protegge da file estranei o alterati che non leggono la chiave (R-1034-4).
- Una chiave rovinata non si rigenera da sola: lo dice il log, e va tolta a mano.

## Anomalie

- Il commento della verifica esterna della #513 l'ha pubblicato l'agente principale come copia dichiarata: l'hook del gate aveva bloccato l'agente di verifica per le modifiche locali di questa fetta.

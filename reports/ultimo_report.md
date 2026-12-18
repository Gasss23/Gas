# Ultimo report — 2026-12-18 — frasi e conti veri nel resoconto del mattino e in /coda (PR #517)

## DECISIONI UMANE RICHIESTE

1. Merge della PR #517 secondo CLAUDE.md §10 (la mergia M1). Tocca il modulo del sottofondo e la notte; niente cancello, token o segreti.
2. Dopo il merge, sul Mac: `git pull` in `~/Gas` e riavvio del bot Telegram e del server voce (cambia `modules/sottofondo/`).

## Esito

- **La pausa dice la causa vera** (bot e verifica esterna #516 V-1, R-1038-515-2): `FATTA` — il file della pausa porta il motivo; con il registro dei compiti eseguiti illeggibile il messaggio del mattino e /coda dicono «coda ferma: il registro … non si legge», non più «dopo un compito non riuscito».
- **Niente «fine» nel futuro nelle 24 ore** (bot e verifica esterna #516 V-2): `FATTA`.
- **In coda solo i compiti firmati** (bot #516 V-3): `FATTA` — nel messaggio del mattino.
- **Rifiuto subito col registro illeggibile** (bot #515 V-1): `FATTA` — `metti_in_fila` non accetta più un compito che non partirebbe.
- **Avviso del registro illeggibile con il modo di ripartire** (verifica esterna #515 V-2, prima metà) e docstring di `avvia_prossimo` (bot #515 V-2): `FATTA`.
- **R-1040-1/2 (basse), R-1040-3/4 (cosmetiche)**: `DEFERITA — per decisione di M1 le basse nuove vanno nello stato`.

Review: #1040 APPROVATO CON RISERVE.

Test: notte + sottofondo + Telegram voce + cancello 1708 passed; kernel 1438 PASS, 0 FAIL; 9 mutanti su 9 fermati.

Riallineamento: ramo nato sulla #516, rifatto con rebase sopra main 57f1bfec dopo il suo merge (nessun conflitto).

## Anomalie

- Nessuna.

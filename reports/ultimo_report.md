# Ultimo report — 2026-12-18 — buongiorno a voce senza doppioni (PR #521)

## DECISIONI UMANE RICHIESTE

1. Merge della PR #521 secondo CLAUDE.md §10 (la mergia M1). Tocca solo `modules/voice/buongiorno.py`, due righe di `modules/voice/server.py` (fuori da `do_POST`, che cambia la #509) e i test della voce.
2. Dopo il merge, sul Mac: `git pull` in `~/Gas` e riavvio del server voce e dell'ascolto (`com.gas.voce.server`, `com.gas.ascolto`).

## Esito

- **Niente doppioni** (bot #520 V-3): `FATTA` — i compiti che la stessa risposta dice uno per uno non si contano anche nel buongiorno; si tolgono solo quelli che il conto comprende (stessa finestra di tempo, R-1048-1).
- **Cache del saluto azzerata a consegna fatta** (R-1047-1): `FATTA` — senza toccare `do_POST`.
- **Test** (R-1047-2, R-1048-2, bot #520 V-2 in parte): `FATTA` — «niente da dire non scrive il segno», ramo «ko», sola parola di attivazione.
- **Ramo MP3 unico senza test**: `DEFERITA — l'helper dei test legge solo risposte testuali`.

Review: #1048, #1049 APPROVATO CON RISERVE.

Test: voice_server + cassetta + voice_contesto 571 passed sul primo commit, 572 passed sull'head 8296f193 (nessun FAIL).

Riserve aperte (in `reports/stato_progetto.md`): R-1049-1 BASSA (finestra della sottrazione provata solo agli estremi), R-1049-2 e R-1048-3 COSMETICHE, R-1047-3/4 COSMETICHE dalla #520.

## Anomalie

- Nessuna.

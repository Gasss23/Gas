# Ultimo report — 2026-12-18 — buongiorno a voce (PR #520)

## DECISIONI UMANE RICHIESTE

1. Merge della PR #520 secondo CLAUDE.md §10 (la mergia M1). Non tocca `scripts/` né i file della #518/#519; tocca `modules/voice/server.py` come la #509 aperta, ma in punti diversi (innesto minimo).
2. Dopo il merge, sul Mac: `git pull` in `~/Gas` e riavvio del server voce (e dell'ascolto). Il buongiorno è acceso di default; per spegnerlo `GAS_VOCE_BUONGIORNO=0` nel `.env`.

## Esito

- **Buongiorno a voce**: `FATTA` — alla prima attivazione vocale del giorno, prima della risposta, Gas dice da solo firme in attesa su Telegram e compiti in sottofondo delle ultime 24 ore (riusciti, non riusciti, in corso, in coda, a orario, coda ferma); solo numeri e frasi fisse; detto una volta al giorno, segnato solo dopo la consegna; mai nel seguito.
- **Interruttore** (richiesta di M1): `FATTA` — `GAS_VOCE_BUONGIORNO=0`.
- **Riga in bacheca per la chat voce** (richiesta di M1): `FATTA`.
- **Riserve della review #1046**: `FATTA` (saluto calcolato una volta per richiesta, test di coda e in corso, coda ferma, compiti a orario a parte, file temporaneo, limiti dichiarati).

Review: #1046, #1047 APPROVATO CON RISERVE.

Test: suite della voce 1264 passed sul primo commit; voice_server + cassetta 566 passed dopo le correzioni.

## Anomalie

- Nessuna.

# Ultimo report — 2026-12-18 — Voce: riserve basse di #498 e #499 sui token di sessione

## DECISIONI UMANE RICHIESTE

1. Merge della PR della fetta (ramo `claude/voce-sessione-basse2`) secondo CLAUDE.md §10: fetta di sicurezza (token), serve il secondo passaggio di M1.
2. Dopo il merge, sul Mac: `git pull` in `~/Gas` e riavvio del server voce, dell'ascolto e della pagina (in quest'ordine).

## Esito

Server (`modules/voice/server.py`):
- **Uscita dalla memoria piena (bot #498 V-1)**: `FATTA` — esce chi si dimenticherebbe prima (chiave `_ricordo_fino`), mai una viva anche con l'orologio indietro (R-1012S-1).
- **Test R-1007S-1 (bot #498 V-3)**: `FATTA` — chiusa A, aperta B, il riuso di A resta «scaduta» oltre `GAS_VOICE_MAX_FALLITI`.
- **R-999S-2 ridichiarata col terzo caso (bot #498 V-2)**: `FATTA` (proposta e stato).
- **Testo del 429 «sessioni_piene» (verifica esterna #498 V-3)**: `FATTA`.

Client (`clients/voice/`):
- **«Server vecchio» non per sempre (secondo passaggio di M1 sulla #499)**: `FATTA` — dura 10 minuti, poi si riprova ad aprire; un 401 al lungo in quel modo riapre subito (chiude in pratica R-1008S-3); con server vecchio e lungo sbagliato resta UN tentativo che conta a richiesta (R-1012S-2, R-1013S-3).
- **Bearer vuoto per 60 s (bot #499 V-1 su e0b1b3dc e su 43bde592)**: `FATTA` — dopo un'apertura fallita per la rete il primo 401 col Bearer vuoto riapre subito e ripete (non dopo 401/429 dell'apertura).
- **Ripetizione del proxy dentro il try (bot #499 V-2)**: `FATTA` — fuori dal try, con test (R-1012S-3).
- **Chiusura della sessione all'uscita (bot #499 V-2 su 43bde592)**: `FATTA` — `SessioneVoce.chiudi` best-effort con atexit; non con SIGTERM non gestito o kill.
- **Limiti dichiarati**: `FATTA` — R-1010S-1, R-1011SM-1, lock durante l'apertura (R-1013S-1), filo vivo dopo chiudi (R-1013S-2), sonda `probe_client_4a.py` col token lungo.
- **BASSE della #497 (bot.py)**: `DEFERITA — fetta a parte, per decisione di M1`.
- **«chiudi»/«chiudi tutte» che segnano anche le scadute ricordate, aperture «nel futuro»** (secondo passaggio di M1 sulla #498): `SALTATA — trascurabili, restano dichiarate`.

Review: #1012-S, #1013-S, #1014-S, tutte APPROVATO CON RISERVE; resta R-1014S-1 BASSA (nello stato).

Test: `tests/test_unit_voice_server.py` + `tests/test_unit_voce_ascolto.py` 727 passed, 0 failed.

## Anomalie

- Due esecuzioni complete dei test sono partite mentre modificavo i file e hanno dato errori di import transitori; rifatte sul codice finale: 727/0.

# Ultimo report — 2026-12-18 — Riserve basse della #504 nei client voce

## DECISIONI UMANE RICHIESTE

1. Merge della PR della fetta (ramo `claude/voce-sigterm-basse`) secondo CLAUDE.md §10: tocca i token di sessione, serve il secondo passaggio di M1.
2. Dopo il merge, sul Mac: `git pull` in `~/Gas`, riavvio dell'ascolto (`launchctl kickstart -k gui/$(id -u)/com.gas.ascolto`) e della pagina «prova voci» se è aperta.

## Esito

- **SIGHUP (bot su 818e1682 V-1)**: `FATTA` — pagina e ascolto lanciati da Terminale chiudono la sessione anche quando si chiude la finestra (SIGHUP come SIGTERM, solo sopra il gestore di serie: sotto `nohup` resta ignorato).
- **Secondo segnale (verifica esterna #504 V-1, secondo passaggio di M1)**: `FATTA` — dopo il primo i gestori tornano di serie: un secondo SIGTERM chiude subito (senza atexit, scelta di chi lo manda) e i processi figli (afplay) non ereditano più «ignora».
- **401 al lungo a modo vecchio appena scaduto (bot su e717655b V-2)**: `FATTA` — si ripete e il turno non si perde; resta un solo tentativo che conta a richiesta.
- **Segnale durante l'apertura (bot su 6314090b V-1)**: `FATTA` — nel thread principale il segnale arrivato dentro la sezione col lock si alza dopo il rilascio, col token salvato (atexit lo chiude).
- **Test end-to-end con tetto vero e pid file riletto (R-1022S-1/2)**: `FATTA`.
- **Riserve della #504 nello stato e «~17 s» come stima non misurata (bot su e717655b e 6314090b)**: `FATTA`.
- **Bot #503 V-1/V-2 (offset all'uscita, log senza tetto)**: `DEFERITA — toccano bot.py: dopo il merge della #503 (indicazione di M1)`.
- **Segno consumato dalla token() di un altro filo, SIGINT non rimandato, kill -9**: `SALTATA — limiti dichiarati nel modulo`.

Review: #1025-S APPROVATO CON RISERVE (R-1025S-1 BASSA, R-1025S-2 COSMETICA).

Test: `tests/test_unit_voice_server.py` + `tests/test_unit_voce_ascolto.py` 749 passed, 0 failed.

## Anomalie

- Il codice l'ha scritto un agente esecutore nel worktree; revisore, commit, report e PR fatti da questa sessione.

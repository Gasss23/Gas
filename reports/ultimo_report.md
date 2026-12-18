# Ultimo report — 2026-12-18 — SIGTERM nei client voce e riserve basse del bot #501

## DECISIONI UMANE RICHIESTE

1. Merge della PR della fetta (ramo `claude/voce-sigterm-client`) secondo CLAUDE.md §10: tocca i token di sessione, serve il secondo passaggio di M1.
2. Dopo il merge, sul Mac: `git pull` in `~/Gas`, riavvio dell'ascolto (`launchctl kickstart -k gui/$(id -u)/com.gas.ascolto`) e della pagina «prova voci» se è aperta.

## Esito

- **SIGTERM nei client voce**: `FATTA` — l'ascolto del Mac e la pagina trasformano il SIGTERM di launchd in un Ctrl-C (solo thread principale, solo sopra il gestore di serie, poi SIG_IGN), così passano da atexit e chiudono la sessione sul server. Caso peggiore ~17 s, sotto i 20 di launchd. Il `kill -9` resta non coperto.
- **Bot #501 V-1**: `FATTA` — test di un errore nella ripetizione di `_proxy_voice`.
- **Bot #501 V-2, R-1014S-1, cosmetica di M1 sul 429**: `FATTA` — il segno «lungo rifiutato» vale solo per la `token()` subito dopo e solo col modo «server vecchio» ancora valido. Limite dichiarato: se un altro filo chiama `token()` per primo, la ripetizione parte col lungo (un tentativo in più che conta).
- **Bot #503 V-1 (offset confermato all'uscita) e V-2 (log senza tetto)**: `DEFERITA — toccano modules/telegram/bot.py, in modifica nella #503: PR dopo il suo merge (indicazione di M1)`.

Review: #1022-S APPROVATO CON RISERVE (R-1022S-1, R-1022S-2 BASSE, nei test).

Test: `tests/test_unit_voice_server.py` + `tests/test_unit_voce_ascolto.py` 741 passed, 0 failed.

## Riallineamento a main (18-12)

Merge di origin/main 255c177e (#494, catena della prova M1) nel ramo, commit 0c5f4cb7: `tests/test_unit_voice_server.py` unito da git (aree diverse), conflitti solo nei report (regola 3). Review #1023-S-merge APPROVATO CON RISERVE (R-1023SM-1 BASSA: «PR aperte» dello stato non aggiornata dopo la #494, chiusa qui con l'elenco ricontrollato via API). Test: voice_server + voce_ascolto 741 passed; Telegram voce, stt, tts, ascolto 826 passed (revisore). Verdetti sull'head 818e1682: bot success e verifica esterna APPROVATO CON RISERVE (solo BASSE), secondo passaggio di M1 OK.

Secondo merge di main, d15a871c (#505), commit a48b4e5a: nessun file di codice in comune, conflitti solo nei report. Review #1024-S-merge APPROVATO CON RISERVE (R-1024SM-1 COSMETICA). Kernel 1419 PASS, Telegram voce 187 passed (revisore).

## Anomalie

- Il codice l'ha scritto un agente esecutore nel worktree; revisore, commit, report e PR fatti da questa sessione.

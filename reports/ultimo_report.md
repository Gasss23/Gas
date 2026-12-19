# Ultimo report — 2026-12-19 — Bot Telegram: offset confermato all'uscita e avvisi con tetto

## DECISIONI UMANE RICHIESTE

1. Merge della PR del ramo `claude/telegram-offset-uscita` secondo CLAUDE.md §10 (tocca `scripts/telegram/`: se il bot dà neutral decide l'operatore).
2. Dopo il merge, sul Mac: `git pull` in `~/Gas` e riavvio del servizio del bot con `launchctl kickstart -k gui/$(id -u)/com.gas.telegram`.

## Esito

- **V-1 del bot sulla #503 (update interrotto riconsegnato alla ripartenza)**: `FATTA` — all'uscita ordinata il bot conferma a Telegram l'offset dell'ultimo update preso in carico (getUpdates timeout 0, tetto 5 s, fail-safe); un update interrotto a metà non si ripete e il log ne scrive solo il numero; gli update non presi tornano.
- **V-2 del bot sulla #503 e R-1018TG-4 (log senza tetto)**: `FATTA` — «già acceso» e getMe fallito scritti la prima volta e poi al più una volta l'ora, con il conteggio dei taciuti, in un piccolo file accanto al lucchetto; riga di ritorno alla normalità; su terminale si scrive tutto.
- **V-1 del bot sulla #529 (un 4xx di getMe taciuto un'ora)**: `FATTA` — per decisione di M1 un rifiuto 4xx (chiave revocata) si scrive sempre e non entra nel conto della caduta di rete (70561850, review #1042-S, R-1042S-1/2 BASSE). Le altre riserve di bot e verifica esterna sono nello stato.
- **Riallineamento a main 6022b6da (#530)**: `FATTO` — merge 91765355; stato preso da main più la sola riga della #529, così spariscono le righe doppie (V-1 del bot su c1e3a49d); review #1046-S-merge APPROVATO CON RISERVE (R-1046Sm-1/2 BASSE sullo stato, corrette). Test voice_tempi + telegram_servizio 73 passed.
- **Riallineamento a main 375349cf (#510)**: `FATTO` — merge d131dd80 (workflow e test del bot di verifica da main), review #1044-S-merge APPROVATO CON RISERVE; corrette le riserve del bot su f4c2e20e sullo stato e sulla memoria. Test verifica_bot + telegram_servizio 1098 passed.
- **Riallineamento a main 807090e7 (#528)**: `FATTO` — merge 9e26b1fb con soli report (nessun codice); stato con le riserve del bot su 2e516063.
- **Riallineamento a main 4207fd6c (#526)**: `FATTO` — review #1043-S-merge APPROVATO CON RISERVE (R-1043Sm-1 COSMETICA su un file di main); test telegram_servizio + voice_stt + voice_tts 314 passed.
- **Riallineamento a main (#509)**: `FATTO` — merge 4b38973a, conflitti solo in memoria e stato.

Review: #1040-S APPROVATO CON RISERVE (R-1040S-1/2/3 BASSE); #1041-S-merge APPROVATO CON RISERVE (R-1041Sm-1 BASSA, corretta).

Test: telegram_servizio + telegram_voce 285 passed, notte 279 passed, tests/test_unit_kernel.py 1445 PASS (esecutore); telegram_servizio 54 passed (revisore); dopo il merge telegram_servizio + voice_tempi + telegram_voce 300 passed (questa sessione). 8 mutanti presi (esecutore).

## Anomalie

- Il codice l'ha scritto un agente esecutore nel worktree; revisore, commit, report e PR fatti da questa sessione.
- Non provati: Telegram vero (che getUpdates con timeout 0 confermi davvero l'offset), launchd e systemd veri.

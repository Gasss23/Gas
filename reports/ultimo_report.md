# Ultimo report — 2026-12-18 — Trascrizione Groq con connessione tenuta aperta

## DECISIONI UMANE RICHIESTE

1. Merge della PR del ramo `claude/voce-stt-keepalive` secondo CLAUDE.md §10 (merge autonomo esteso se il bot dà success con sole riserve basse).
2. Dopo il merge, sul Mac: `git pull` in `~/Gas` e riavvio del server voce e del bot Telegram (entrambi trascrivono con Groq).

## Esito

- **Connessione HTTPS verso Groq tenuta aperta tra un turno e l'altro (R8 «risposta più rapida»)**: `FATTA` — stesso schema del TTS: una per thread, scartata se ferma oltre 20 s o chiusa dal server, una sola riapertura solo se la connessione riusata cade durante l'invio (mai dopo: niente doppia trascrizione), `GAS_STT_KEEPALIVE=0` la spegne. Errori e messaggi identici a prima.
- **Limite dichiarato**: il guadagno (il collegamento cifrato non rifatto) si vede solo nei turni a meno di 20 s l'uno dall'altro; sul bot Telegram quasi sempre zero. I numeri veri arriveranno dal campo `stt` della riga TEMPI VOCE (#509).

Review: #1032-S APPROVATO CON RISERVE (R-1032S-1 COSMETICA).

Test: voice_stt + voice_tts 236 passed (esecutore e revisore); voice_server + voice_contesto + telegram_voce 532 passed (esecutore). 5 mutanti dell'esecutore e 5 del revisore presi.

## Anomalie

- Il codice l'ha scritto un agente esecutore nel worktree; revisore, commit, report e PR fatti da questa sessione.
- Non provato contro il vero api.groq.com (tempo di inattività reale, connessione persa in silenzio entro 20 s: si aspettano i 30 s del timeout, stesso rischio già accettato per il TTS).

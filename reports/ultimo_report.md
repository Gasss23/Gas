# Ultimo report — 2026-12-18 — Errori TLS ammessi al nuovo tentativo (V-1 bot #511)

## DECISIONI UMANE RICHIESTE

1. Merge della PR del ramo `claude/voce-tls-riprova` secondo CLAUDE.md §10 (merge autonomo esteso se il bot dà success con sole riserve basse).
2. Dopo il merge, sul Mac: `git pull` in `~/Gas` e riavvio del server voce e del bot Telegram.

## Esito

- **Errori TLS di una connessione riusata chiusa durante l'invio (V-1 BASSA del bot sulla #511, chiesta da M1)**: `FATTA` — `ssl.SSLEOFError` e `ssl.SSLZeroReturnError` fanno il solo nuovo tentativo previsto, in `modules/voice/stt.py` e `modules/voice/tts.py`; mai dopo l'invio.
- **Riserve della #511 nello stato**: `FATTO`.

Review: #1033-S APPROVATO CON RISERVE (R-1033S-1 COSMETICA).

Test: voice_stt + voice_tts 240 passed (questa sessione e revisore). Mutante «errori ssl tolti dalla tupla»: 4 test falliscono (2 col solo STT, revisore).

## Anomalie

- Non verificato quale errore TLS diano davvero Groq ed ElevenLabs col Mac.

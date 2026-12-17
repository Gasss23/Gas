# Ultimo report — 2026-12-17 — Voce via Telegram: già fatta, roadmap riallineata

Sotto-chat di M1, ramo `claude/voce-telegram` da main 56ea462f. Compito di M1 (priorità dell'operatore del 17-12): R8 «Fuori casa: voce via Telegram».

## Esito

- **Già costruita** (fette 1 e 2, 7-9 novembre): `modules/telegram/bot.py`. Un vocale della chat autorizzata si trascrive con Groq Whisper (`testo_da_vocale`, tetti di 60 s, 2 MB e 30 vocali all'ora), va a Gas come messaggio dell'operatore (`_gestisci_parlato` → `run_turn`, quindi vale `GAS_SOLO_OPUS`), la risposta arriva in testo con la trascrizione in cima e poi come vocale ElevenLabs in un thread dedicato (`_invia_risposta_vocale`, `GAS_TELEGRAM_VOCE=0` la spegne). Fail-safe §9: senza trascrizione o sintesi resta il testo, con un avviso breve. Chat non autorizzate: ignorate prima di scaricare.
- Test esistenti: `tests/test_unit_telegram_voce.py`, 61 test, compreso il giro completo vocale → testo → vocale.
- **Fatto oggi**: solo la roadmap (`reports/roadmap.md` R8), che la segnava ancora ⏳. Nessun codice toccato.

## Da fare sul Mac per provarla

1. Nel `.env` di Gas devono esserci `GROQ_API_KEY` ed `ELEVENLABS_API_KEY`.
2. Il bot acceso (`gas telegram`), poi un vocale al bot dalla tua chat.

## Anomalie

- Nessuna.

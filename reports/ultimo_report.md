# Ultimo report — 2026-12-18 — tetto giornaliero di consumo della voce (PR #526)

## DECISIONI UMANE RICHIESTE

1. Merge della PR #526 secondo CLAUDE.md §10 (la mergia M1). Tocca il cancello (`modules/gate/gate.py`, solo un divieto in più): per il merge autonomo esteso serve il secondo passaggio leggero di M1, oppure il «mergia» dell'operatore.
2. Numeri del tetto da scegliere dall'operatore (spento di default): nel `.env` del Mac `GAS_VOCE_TTS_CARATTERI_GIORNO` (caratteri al giorno mandati a ElevenLabs) e `GAS_VOCE_STT_GIORNO` (trascrizioni al giorno a Groq). Dopo il merge: `git pull` in `~/Gas` e riavvio di server voce, ascolto e bot Telegram.

## Esito

- **Riserve della #524 nello stato** (le due note cosmetiche del bot sull'head mergiato): `FATTA`.
- **Tetto giornaliero di consumo della voce** (R8, scelto con M1): `FATTA` — `modules/voice/tetto.py`; `synthesize_speech` e `transcribe_audio` rifiutano senza chiamata (429) a tetto raggiunto, i chiamanti ripiegano sul solo testo; conto protetto dal cancello (livello 3); spento di default.
- **R-1057-1 (media)** (le suite pytest consumavano il conto vero con il tetto esportato dal `.env`): `FATTA` — `tests/conftest.py` spegne i tetti e sposta il conto in una cartella finta.
- **R-1057-5** (ascolto senza schermo, `gas.py` e T68s del kernel senza `.gas_voce_uso`) e il test di concorrenza: `DEFERITA — file della #518/#519 o basse, nello stato`.

Review: #1057 e #1058 APPROVATO CON RISERVE (aperte R-1058-1 bassa, R-1057-2 e R-1057-5 basse, R-1058-2/3 cosmetiche, nello stato).

Test: TTS + STT + cancello + voce Telegram 1323 passed (prima 1307, contati su main).

## Anomalie

- Nel rebase su main dopo il merge della #524 la memoria del revisore era in conflitto (righe in coda allo stesso punto): risolto tenendo le righe dei due lati.

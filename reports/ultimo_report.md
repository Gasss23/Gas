# Ultimo report — 2026-12-19 — Riepilogo dei tempi della voce diviso per anticipo

## DECISIONI UMANE RICHIESTE

1. Merge della PR del ramo `claude/voce-tempi-anticipo` secondo CLAUDE.md §10 (merge autonomo esteso se il bot dà success con sole riserve basse).
2. Dopo il merge, sul Mac: `git pull` in `~/Gas` (basta per il riepilogo, che si lancia a mano; nessun servizio da riavviare).

## Esito

- **V-2 del bot sulla #509 (mediana e p90 della prima frase mescolavano turni con e senza anticipo)**: `FATTA` — `python -m modules.voice.tempi` ripete sotto la tabella le fasi della prima frase divise per anticipo sì/no; tabella principale invariata; senza il campo `anticipo` nessuna sezione in più.

Review: #1045-S APPROVATO CON RISERVE (R-1045S-1, R-1045S-2 COSMETICHE).

Test: tests/test_unit_voice_tempi.py 17 passed (questa sessione e revisore); mutante «non filtrare per anticipo»: 2 test falliscono.

## Anomalie

- Nessuna. Fetta autorizzata da M1 con il limite «solo tempi.py e il suo test».

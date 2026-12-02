# Ultimo report — 2026-12-02 — Mani alla voce: #420 riallineata con main (dopo il merge della #419)

Sotto-chat di M1, ramo `claude/mani-voce-bloccate` (PR #420). Seconda della fila #419 → #420 → #421 → #435.

## DECISIONI UMANE RICHIESTE

1. Merge della PR #420 (l'operatore ha detto «mergia 419 420 421»; mergia M1). Tocca MACCHINA_BOT: il bot darà neutral.
2. R-908MV-1 (bassa): bacheca fuori da MACCHINA_BOT, letta dall'esecutore solo come informazione: decide l'operatore.

## Esito per fetta

- **Richieste bloccate più robuste** (9d8a48b7, verifica esterna #419 V-2 e V-4): FATTA il 30/11 — un try per ogni issue in `prese_bloccate`, l'avviso parte dal primo PRESA; revisore #905-MV APPROVATO.
- **Merge della #419 vecchia** (69489919, #909-MV): FATTO.
- **Merge di main 61a265e6** (la #419 mergiata) — bbb93edb, revisore #917-MV APPROVATO CON RISERVE (cosmetiche, chiuse nello stato con questo commit): FATTO. Verdetti finali di bot e verifica esterna sulla #419 portati in stato_progetto (regola 3), compresa la bot V-2 come limite dichiarato.
- **Bot #420 su 4b6c3df9 (failure)**: FATTA — corretta la riga di `reports/mani_voce_piano.md` che diceva ancora aperta la ve #419 V-1 (chiusa dalla #428); il failure veniva da quella frase citata nel verdetto.
- Test: esecutore + cassetta + esiti + verifica_bot + telegram_voce `1204 passed`.

## Anomalie

- Nessuna.

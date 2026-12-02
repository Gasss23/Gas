# Ultimo report — 2026-12-02 — Mani alla voce: #421 riallineata con main (dopo il merge della #420)

Sotto-chat di M1, ramo `claude/mani-voce-cosmetiche` (PR #421). Terza della fila #419 → #420 → #421 → #435.

## DECISIONI UMANE RICHIESTE

1. Merge della PR #421 (l'operatore ha detto «mergia 419 420 421»; mergia M1). Tocca MACCHINA_BOT: il bot darà neutral.
2. R-908MV-1 (bassa): bacheca fuori da MACCHINA_BOT, letta dall'esecutore solo come informazione: decide l'operatore.

## Esito per fetta

- **Cosmetiche dei revisori** (8c8eb166, revisore #906-MV APPROVATO): FATTA il 30/11 — `prima_presa` al posto di `ultima`, log della issue saltata in `prese_bloccate`, test del tetto letto da `_tetto_giorno()`.
- **Merge della #420 vecchia** (331c8980, #910-MV): FATTO.
- **Merge di main 979caa82** (la #420 mergiata) — 493eb419, revisore #918-MV APPROVATO CON RISERVE (cosmetica R-918MV-1 chiusa nello stato con questo commit): FATTO. Verdetti finali di bot e verifica esterna sulla #420 portati in stato_progetto (regola 3).
- Test: esecutore + cassetta + esiti + verifica_bot + telegram_voce `1204 passed`.

## Anomalie

- Nessuna.

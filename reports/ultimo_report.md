# Ultimo report — 2026-12-02 — Mani alla voce: #419 riallineata con main (turno di M1)

Sotto-chat di M1, ramo `claude/mani-voce-presa` (PR #419). Prima della fila #419 → #420 → #421 → #435: M1 mergia una alla volta e dopo ogni merge si riallinea la successiva.

## DECISIONI UMANE RICHIESTE

1. Merge della PR #419 (l'operatore ha detto «mergia 419 420 421»; mergia M1). Tocca MACCHINA_BOT: il bot darà neutral, decide l'operatore.
2. R-908MV-1 (bassa): la bacheca resta fuori da MACCHINA_BOT e l'esecutore la legge solo come informazione; decide l'operatore se metterla nella macchina del bot o togliere la lettura.

## Esito per fetta

- **Correzioni dei verificatori su #417 e #418** (469be83a, e3e5c322, aa4700aa): FATTE il 30/11, revisore #901-MV … #904-MV.
- **Merge di main ec95ed86** (#415–#418, #422, #428 MACCHINA_BOT) — a35668ab, revisore #907-MV: FATTO.
- **Prompt dell'esecutore** senza rimando al piano, bacheca solo informazione, criterio del primo PRESA come nel codice (bot #428 V-1, bot #420 V-1) — 5cb2800a, revisore #908-MV: FATTO.
- **Merge di main ae4dfddd** (#424–#427, #430, #431) — af63675d, revisore #916-MV APPROVATO CON RISERVE: FATTO. Conflitti solo nei report e nella memoria del revisore; riserve della #430 portate in stato_progetto (regola 3); R-916MV-1 e le due cosmetiche chiuse nello stato.
- Test: esecutore + cassetta + esiti + verifica_bot + telegram_voce `1202 passed`. Suite completa `34 failed, 4990 passed, 2 skipped`: i 34 sono tutti in `tests/test_unit_web_browser.py` (browser e sandbox del container), file che questo ramo non tocca.

## Anomalie

- Nessuna.

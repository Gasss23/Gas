# Diff della sessione — 2026-12-17 — Server voce: token di sessione a scadenza (R8 fetta 3)

Ramo `claude/voce-token-sessione`, base origin/main 57bb9871. Si riscrive a ogni sessione; la storia completa sta in git.

- `modules/voice/server.py`: token di sessione a scadenza.
  - Rotte `/voce/sessione` e `/voce/sessione/chiudi`.
  - Controllo del Bearer anche sulle sessioni, con confronto a tempo costante e scadenza monotona.
  - `GAS_VOICE_SOLO_SESSIONE`; la sessione scaduta non blocca l'IP.
  - Docstring con le variabili nuove.
- `tests/test_unit_voice_server.py`: classe `TestR8TokenDiSessione`, 12 test.
- `reports/proposta_voce_sicura.md`: stato della fetta 3, con la decisione di M1 su delega e il limite R-999S-2.
- `reports/roadmap.md`: R8 «Server voce esposto in modo sicuro» passa da ⏳ a 🟡.
- `reports/stato_progetto.md`: riga della #496 con le riserve.
- `reports/ultimo_report.md`, `reports/handoff.md`, `reports/diff_sessione.md`: report di fine task.
- `.claude/agents/memoria_revisore.md`: righe #998 e #999-S (commit del revisore).

# Diff della sessione — 2026-12-18 — Server voce: riserve basse dei token di sessione

Ramo `claude/voce-sessione-basse`, base origin/main 1ec9cf8e. Si riscrive a ogni sessione; la storia completa sta in git.

- `modules/voice/server.py`:
  - orologio delle sessioni (`_ora_sessioni`);
  - una sessione chiusa ha valore negativo e resta ricordata;
  - con le sessioni vive piene la nuova riceve 429;
  - tetto di 20 aperture all'ora, azzerato da «chiudi tutte»;
  - stato della richiesta azzerato in testa a `_check_auth`;
  - commenti aggiornati.
- `tests/test_unit_voice_server.py`:
  - test nuovi in `TestR8TokenDiSessione` e nella nuova classe `TestR8SessioniOrologio`;
  - test della GET di conferma più stretto;
  - test dell'azzeramento con un header malformato.
- `reports/proposta_voce_sicura.md`: riserve della #496 chiuse, limite dichiarato e piano di passaggio (rollout).
- `reports/stato_progetto.md`: riga della #498 e riserve della #496 aggiornate.
- `reports/ultimo_report.md`, `reports/handoff.md`, `reports/diff_sessione.md`: report di fine task.
- `.claude/agents/memoria_revisore.md`: righe #1005-S e #1007-S (commit del revisore).

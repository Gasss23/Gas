# Diff della sessione — 2026-12-18 — Firme a voce: riserve basse dopo la #495

Ramo `claude/voce-firme-basse2`, base origin/main 3cd44faf. Si riscrive a ogni sessione; la storia completa sta in git.

- `modules/telegram/bot.py`:
  - la firma la chiude solo un messaggio non inoltrato del suo mittente;
  - nuovo `_FirmeVoce.aperta`, che legge senza togliere;
  - l'offerta non sovrascrive la firma di un altro membro;
  - filtro del testo: IP, «esempio_.it», `_ACCENTATE_AMMESSE`;
  - commenti allineati.
- `tests/test_unit_telegram_voce.py`: test nuovi su:
  - inoltri dell'operatore in tutti i rami;
  - firma di B, aperta o scaduta;
  - ripiego «NON registrata»;
  - segni, lettere e IP;
  - accenti e numeri che restano rileggibili.
- `reports/design_cancello.md`: §4g aggiornata.
- `reports/stato_progetto.md`: riga della #497.
- `reports/ultimo_report.md`, `reports/handoff.md`, `reports/diff_sessione.md`: report di fine task.
- `.claude/agents/memoria_revisore.md`: righe #1001-VOCE e #1002-VOCE (commit del revisore) e nota sulla riga #1001.

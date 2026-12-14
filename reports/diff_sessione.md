# Diff della sessione — Bot: più forme di «Nessun finding ALTA o MEDIA.» (14 dicembre 2026)

> Si riscrive a ogni sessione; la storia completa sta in git. Ramo `claude/bot-nessun-finding-forme`, PR #476, rispetto a main a7daa949.

- `scripts/bot_esito.py`:
  - `_RIGA_NESSUN_GRAVE` accetta il numero d'elenco, gli spazi U+00A0 e U+202F, «di gravità», «rilevato/trovato/emerso» e «in questa PR»;
  - `merge_autonomo` dice «no» se trova la frase su una riga intera, ovunque.

  Perché: le due V-1 BASSE del bot sulla #469 (05e31774 e 1141dd2e, R-976BOTM-1).
- `tests/test_unit_verifica_bot.py` — in `TestNessunFindingGrave`: forme nuove, casi bloccanti, tempo lineare, «no» al merge autonomo prima e dopo FINDING.
- `reports/stato_progetto.md` — #476 tra le aperte; #471 tra le mergiate; #475 tra le aperte; voce #469 con le V-1 chiuse dalla #476 e la cosmetica del #980.
- `.claude/agents/memoria_revisore.md` — righe delle review #979-BOT e #980-BOT.
- `reports/ultimo_report.md`, `reports/handoff.md`, `reports/diff_sessione.md` — report di fine task.

Riallineato a main a20f0521 (#475) il 14 dicembre: il diff di sessione è contro quella base.

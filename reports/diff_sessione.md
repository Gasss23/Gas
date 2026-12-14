# Diff della sessione — 2026-12-11 — Bot: falso rosso con «Nessun finding ALTA o MEDIA.» (PR #469)

Si riscrive a ogni sessione; la storia completa sta in git.

| File | Cosa è cambiato e perché |
|---|---|
| `scripts/bot_esito.py` | `_RIGA_NESSUN_GRAVE`: in `_gravita_nel_testo` toglie solo la riga che è per intero «Nessun finding ALTA o MEDIA.» (falso rosso della #464); regex lineare. |
| `tests/test_unit_verifica_bot.py` | `TestNessunFindingGrave`: caso della #464, varianti, casi bloccanti, tempo lineare. |
| `reports/bacheca.md` | Notizia del falso rosso per le altre chat. |
| `reports/stato_progetto.md` | PR aperta del falso rosso. |
| `.claude/agents/memoria_revisore.md` | Righe delle review #956-BOT e #957-BOT. |
| `reports/ultimo_report.md`, `reports/handoff.md`, `reports/diff_sessione.md` | Report di fine task. |

Riallineato a main 4e741caf (#465) l'11 dicembre: il diff di sessione è contro quella base.

Riallineato a main 9fa54d9e (#467) l'11 dicembre: il diff di sessione è contro quella base.

Riallineato a main 6486c86c (#466) il 12 dicembre: il diff di sessione è contro quella base.

Riallineato a main f9650465 (#474, #473, #470) il 14 dicembre: il diff di sessione è contro quella base.

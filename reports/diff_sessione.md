# Diff della sessione — 2026-12-04 (minimo di 12 caratteri)

Ramo `claude/nifty-galileo-3k7kbm`, ripartito da main dopo il merge della PR #436.

- `modules/crm/server.py`: `TOKEN_MIN` da 16 a 12.
- `modules/crm/scheda.py`: `PASSWORD_MIN` da 16 a 12.
- `modules/crm/__main__.py`, `scripts/crm/installa.sh`: messaggi «almeno 12 caratteri».
- `tests/test_unit_crm.py`: confine 11 rifiutato / 12 accettato per token e scheda.
- `reports/crm/guida.md`, `reports/crm/decisioni.md`: minimi a 12, decisione 23 col rischio accettato.

# Diff della sessione — 2026-12-02 (icona del CRM)

Ramo `claude/nifty-galileo-3k7kbm`, ripartito da main dopo il merge della PR #423.

- `scripts/crm/icona_crm.png`, `modules/crm/web/apple-touch-icon.png`: le immagini dell'icona, dal simbolo `favicon.svg`.
- `scripts/crm/installa.sh`: mette l'immagine sul collegamento «CRM Gas» della Scrivania (osascript, JXA); se non riesce avvisa e continua.
- `modules/crm/server.py`: rotta statica `/apple-touch-icon.png`.
- `modules/crm/web/index.html`: link `apple-touch-icon` e titolo «CRM Gas» per la schermata Home.
- `tests/test_unit_crm.py`: finto `osascript`, test dell'installer e della rotta.
- `reports/crm/guida.md`: paragrafo sull'icona.

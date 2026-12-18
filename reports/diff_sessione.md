# Diff di sessione — 2026-12-18 — fonti di studio da indirizzo web (PR #524)

File toccati (`git diff --stat bb484f41..HEAD`, base = main dopo il merge della #525, entrata nel ramo con un merge):

- `tools/ingest_knowledge.py`: tipo di fonte `url` (`ingest_url_source`, `_senza_cornice`, `_ha_corpo`), logica comune in `_ingest_testo`, smistamento in `ingest_fonti`, radice del repo in `sys.path`, docstring con i limiti; `ETICHETTA_WEB` su ogni chunk url e avviso di pagina cambiata (per fonte e a fine ingest).
- `tests/test_unit_ingest_fonti.py`: test delle fonti url (ingest, versioning, errori, cornice, pagina vuota, troncamento, smistamento, ImportError).
- `knowledge/sources.yaml`: commento del campo `tipo` (url e suoi limiti).
- `reports/roadmap.md`: R9, fonti da indirizzo web.
- `.claude/agents/memoria_revisore.md`: righe #1052, #1053, #1055, #1056.
- `reports/stato_progetto.md`: #523 e #525 tra le mergiate con le loro riserve, #524 tra le aperte (voce accorciata) con il secondo passaggio di M1 e le riserve di revisore, bot e verifica esterna.
- `reports/ultimo_report.md`, `reports/handoff.md`, `reports/diff_sessione.md`: report di fine task.

Nota: questo file si riscrive a ogni sessione; la storia completa sta in git.

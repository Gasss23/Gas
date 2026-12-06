# Diff della sessione — 2026-12-06 — note basse dopo il merge della #435

Ramo `claude/mani-voce-note-firma`, rispetto a main c81f30f2.

- `modules/sviluppo/esiti.py`: `CODICE_ALFABETO` e `CODICE_LUNGHEZZA` spostati qui; `_COMANDO_OPERATORE` con due rami (codice solo dopo «mergia», niente dopo «no N»).
- `modules/sviluppo/cassetta.py`: alfabeto preso da `esiti.py`; commento «mergia N <sha7>» corretto.
- `modules/gate/gate.py`: `modules/__init__.*` e `modules/__pycache__/__init__.*` al livello 3.
- `tests/test_unit_cassetta.py`, `tests/test_unit_gate.py`: test nuovi e adattati.
- `reports/stato_progetto.md`: riga della firma con questa PR e R-939MV-2.
- `.claude/agents/memoria_revisore.md`: righe #939–#940-MV.

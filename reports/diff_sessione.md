# Diff della sessione — 2026-12-06 — note basse dopo il merge della #435

Ramo `claude/mani-voce-note-firma`, rispetto a main c81f30f2.

- `modules/sviluppo/esiti.py`: `CODICE_ALFABETO` e `CODICE_LUNGHEZZA` spostati qui; `_COMANDO_OPERATORE` con due rami (codice solo dopo «mergia», niente dopo «no N»).
- `modules/sviluppo/cassetta.py`: alfabeto preso da `esiti.py`; commento «mergia N <sha7>» corretto.
- `modules/gate/gate.py`: `modules/__init__.*` e `modules/__pycache__/__init__.*` al livello 3.
- `tests/test_unit_cassetta.py`, `tests/test_unit_gate.py`: test nuovi e adattati.
- `modules/sviluppo/esiti.py` e `cassetta.py` (bot #445 V-1): `comando_largo`, `_largo_vivo`, forma larga in `rispondi_merge`, `merge_a_voce`, `e_comando_merge(testo, root)`.
- `modules/telegram/bot.py`, `modules/voice/server.py`: passano `root` a `e_comando_merge`.
- `reports/mani_voce_piano.md` §7: comandi dell'operatore dopo la #435.
- `reports/stato_progetto.md`: riga della firma con questa PR, R-939MV-2 e la nota del bot #435 V-1 (merge di main 94f01b80).
- `.claude/agents/memoria_revisore.md`: righe #939–#943-MV.

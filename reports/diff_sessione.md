# Diff della sessione — 2026-12-02 — Mani alla voce: #419 riallineata con main

Ramo `claude/mani-voce-presa` (PR #419), rispetto a main ae4dfddd.

- `modules/sviluppo/esecutore.py`: richieste prese e mai finite segnalate dopo 6 ore, una issue strana non azzera le altre; check contati solo dall'app giusta; SHA con fullmatch.
- `modules/sviluppo/cassetta.py`: la potatura non tocca mai una domanda di merge viva.
- `modules/sviluppo/esiti.py`: SHA senza a capo finale.
- `.claude/esecutore_richieste.md`: prompt senza rimando al piano, bacheca solo informazione, primo PRESA come nel codice.
- `.claude/perimetro_review.txt`: il prompt dell'esecutore nel perimetro di review.
- `tests/test_unit_esecutore.py`, `tests/test_unit_cassetta.py`: test delle correzioni.
- `reports/stato_progetto.md`: riserve della #428 e della #430 portate col merge di main (regola 3).
- `.claude/agents/memoria_revisore.md`: righe #901–#904, #907, #908, #916-MV.
- Merge di main ec95ed86 (a35668ab) e ae4dfddd (af63675d): conflitti solo nei report.

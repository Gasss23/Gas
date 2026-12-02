# Diff della sessione — 2026-12-02 — Mani alla voce: firma Ed25519 dei COMANDO (#435)

Ramo `claude/mani-voce-firma` (PR #435), rispetto a main 3c720957.

- `modules/sviluppo/firma.py` (nuovo): chiavi, firma e verifica Ed25519 dei COMANDO; `problema_chiavi` per la cassetta.
- `modules/sviluppo/chiave_comandi.pub` (nuovo): chiave pubblica dei COMANDO, oggi solo commenti (niente merge).
- `modules/sviluppo/esiti.py`: COMANDO v2 firmato (`scrivi_comando_firmato`, `leggi_comando_firmato`).
- `modules/sviluppo/cassetta.py`: la domanda salva lo SHA; `rispondi_merge` controlla le chiavi e firma prima di prenotare.
- `modules/sviluppo/esecutore.py`: `decidi_merge` accetta solo COMANDO firmati validi; nonce anche dei comandi prima dell'ultimo ESITO; traccia «chiave pubblica assente».
- `gas.py`: sottocomando `firma-chiavi`.
- `.claude/esecutore_richieste.md`: COMANDO validi solo se firmati dal Mac.
- `tests/test_unit_esecutore.py`, `tests/test_unit_cassetta.py`: test della firma.
- `reports/mani_voce_piano.md` §7: firma al posto dei due login, passo `firma-chiavi`, limiti.
- `reports/stato_progetto.md`: riga della firma, verdetti finali della #421 (regola 3).
- `.claude/agents/memoria_revisore.md`: righe #911–#915, #919-MV.

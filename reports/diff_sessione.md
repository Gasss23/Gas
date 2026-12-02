# Diff della sessione — 2026-12-02 — Mani alla voce: riallineamento #419–#421 e firma dei COMANDO

Rami: `claude/mani-voce-presa` (#419) → `claude/mani-voce-bloccate` (#420) → `claude/mani-voce-cosmetiche` (#421) → `claude/mani-voce-firma`. I primi tre riallineati in locale con main (con la #428), non pushati.

- `modules/sviluppo/firma.py` (nuovo): chiavi, firma e verifica Ed25519 dei COMANDO.
- `modules/sviluppo/chiave_comandi.pub` (nuovo): chiave pubblica dei COMANDO, oggi solo commenti.
- `modules/sviluppo/esiti.py`: COMANDO v2 firmato (`scrivi_comando_firmato`, `leggi_comando_firmato`).
- `modules/sviluppo/cassetta.py`: la domanda salva lo SHA dell'esito; `rispondi_merge` firma prima di prenotare.
- `modules/sviluppo/esecutore.py`: `decidi_merge` accetta solo comandi firmati validi; nonce anche dei comandi prima dell'ultimo ESITO; login uguali non più bloccanti.
- `gas.py`: sottocomando `firma-chiavi`.
- `.claude/esecutore_richieste.md`: COMANDO validi solo firmati; niente rimando al piano; bacheca solo informazione; criterio del primo PRESA come nel codice.
- `tests/test_unit_esecutore.py`, `tests/test_unit_cassetta.py`: test della firma.
- `reports/mani_voce_piano.md` §7: firma al posto dei due login, passo `firma-chiavi`, limiti.
- Merge di main (#415–#418, #422, #428) in #419 e poi a cascata in #420 e #421.
- Riserve di #435 (605ff7e5): `firma.problema_chiavi` usata dalla cassetta prima di prenotare; tolleranza dell'orologio verso il passato; `_privata` rifiuta il repo; traccia «chiave assente» in `comando_merge`; test nuovi in esecutore e cassetta.
- `.claude/agents/memoria_revisore.md`: righe #907-MV … #915-MV.

# Diff di sessione — 2026-12-18 — Voce: riserve basse di #498 e #499

File toccati (`git diff --stat 7a95201d..HEAD`):

- `modules/voice/server.py`: uscita dalla memoria piena con chiave (viva, `_ricordo_fino`); testo del 429 «sessioni_piene».
- `clients/voice/sessione_voce.py`: `da_riprovare`, «server vecchio» per 10 minuti, segno «lungo rifiutato», `chiudi`, limiti nel docstring.
- `clients/voice/ascolto.py`: `_da_riprovare` via `da_riprovare`, `chiudi_sessione`, atexit.
- `clients/voice/browser_server.py`: idem, ripetizioni fuori dal try, `chiudi_sessione`, atexit.
- `tests/test_unit_voice_server.py`: test del server (uscita, R-1007S-1, orologio indietro) e dei client (vecchio, Bearer vuoto, ripetizione del proxy, chiusura).
- `.claude/agents/memoria_revisore.md`: righe #1012-S, #1013-S, #1014-S.
- `reports/proposta_voce_sicura.md`: R-999S-2 col terzo caso, riserve della #499 chiuse, sonda.
- `reports/stato_progetto.md`: riga del ramo con review e riserve.
- `reports/ultimo_report.md`, `reports/handoff.md`, `reports/diff_sessione.md`: report di fine task.

Nota: questo file si riscrive a ogni sessione; la storia completa sta in git.

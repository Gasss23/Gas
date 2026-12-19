# Diff di sessione — 2026-12-18 — Riserve basse della #506 e unit systemd del bot

File toccati (`git diff --stat 70ce3b92..HEAD`):

- `clients/voice/sessione_voce.py`: sezione col telaio, eccezione in volo, `_SegnaliTrattenuti` in chiudi(), `_lungo_dato`, apertura con tetto totale (scaduta: codice -1, niente riapertura immediata, V-1 bot #507; tetto a 15 s sopra il connect dei client), nomi «segnali di uscita» (alias dei vecchi).
- `clients/voice/ascolto.py`, `clients/voice/browser_server.py`: nomi nuovi, limite vero dell'apertura nel docstring; timeout di lettura dopo il collegamento = apertura scaduta (CODICE_SCADUTA).
- `tests/test_unit_voice_server.py`: test nuovi e fixture che ripristina i gestori.
- `scripts/server/systemd/gas-telegram.service.in`, `tests/test_unit_server.py`: `TimeoutStopSec=120`, `SuccessExitStatus=3`.
- `.claude/agents/memoria_revisore.md`: righe #1027-S, #1028-S, #1029-S e #1031-S.
- `reports/bacheca.md`: riga sulla unit systemd.
- `reports/stato_progetto.md`: riserve della #506, riga del ramo.
- `reports/ultimo_report.md`, `reports/handoff.md`, `reports/diff_sessione.md`: report di fine task.

Nota: questo file si riscrive a ogni sessione; la storia completa sta in git.

Aggiornamento 19-12: merge di origin/main 61c650b3 (0aaa6c04); test in coda uniti in `tests/test_unit_voice_server.py`; bacheca: falso rosso di formato del bot sulla #503; stato ripulito.
Secondo merge di origin/main 621226cd (446dd95e, dopo la #519); stato: #518/#519 tolte dalle aperte.

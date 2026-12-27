# Diff di sessione — 2026-12-24 — Trascrizioni in un file locale (fetta (d))

File toccati:

- `modules/voice/server.py`: `scrivi_trascrizione`, `percorso_trascrizioni` (~/.gas_trascrizioni, fuori dalla cartella di Gas) e `_log_trascrizioni_acceso` (GAS_VOCE_LOG_TRASCRIZIONE), chiamate ai quattro esiti della trascrizione in `_do_stt`.
- `tests/test_unit_voice_server.py`: 19 test (interruttore, file privato e fuori dalla cartella di Gas, rotazione, errore, dal server, scartate e vuota, permessi e symlink, FIFO, caratteri di controllo).
- `tests/conftest.py`: spegne `GAS_VOCE_LOG_TRASCRIZIONE` in ogni test (verifica esterna V-1 MEDIA).
- `scripts/voce/LEGGIMI.md`: Privacy, le trascrizioni restano finché non si cancella la cartella; nessun audio delle richieste viene salvato.
- `.claude/agents/memoria_revisore.md`: righe #1061-S, #1064-S, #1065-S, #1068-S, #1070-S (merge), #1071-S e #1072-S (merge).
- `reports/stato_progetto.md`: riga del ramo.
- `reports/ultimo_report.md`, `reports/handoff.md`, `reports/diff_sessione.md`: report di fine task.

Nota: questo file si riscrive a ogni sessione; la storia completa sta in git.

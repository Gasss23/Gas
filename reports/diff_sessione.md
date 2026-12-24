# Diff di sessione — 2026-12-24 — Affidabilità dell'ascolto (a) e (c)

File toccati:

- `clients/voice/ascolto.py`: motivo della richiesta persa (`attesa_persa`, `_motivo_perso`), log di chiusura della conversazione, microfono muto che non consuma l'attesa (`MUTO_ATTESA_MAX_S`); tasto SIGUSR1 (`Tasto`, `installa_tasto` per primo in `main`, `Ascolto(tasto=…)`, azzerato all'inizio di `gira`); motivi di chiusura veri (tetto delle interruzioni, finestra spenta, microfono chiuso).
- `scripts/voce/LEGGIMI.md`: paragrafo sul tasto.
- `tests/test_unit_voce_ascolto.py`: test del motivo, del microfono muto, dei log di chiusura e del tasto.
- `.claude/agents/memoria_revisore.md`: righe #1059-S … #1067-S.
- `reports/stato_progetto.md`: riga del ramo e proposta del `.env`.
- `reports/ultimo_report.md`, `reports/handoff.md`, `reports/diff_sessione.md`: report di fine task.

Nota: questo file si riscrive a ogni sessione; la storia completa sta in git.

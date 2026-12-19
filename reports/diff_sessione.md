# Diff di sessione — 2026-12-18 — Voce più rapida, fetta 1: tempi per fase

File toccati (`git diff --stat 70ce3b92..HEAD`):

- `modules/voice/server.py`: `riga_tempi_voce`, `TEMPI_VOCE_PREFISSO`, `FASI_TEMPI_VOCE`, `_segna_primo_audio`, `_scrivi_tempi_voce` (da `_chiudi_tempi`), istanti `t_frase`/`t_audio` in `AnticipoVoce`; flag `_anticipo_primo` (l'anticipo conta solo se è il primo audio), formato json per le richieste a testo.
- `modules/voice/tempi.py` (nuovo): riepilogo mediana/p90/max.
- `tests/test_unit_voice_tempi.py` (nuovo): 15 test.
- `.github/workflows/ci.yml`: il file di test nuovo nel passo della suite voce.
- `.claude/agents/memoria_revisore.md`: righe delle review (#1026-S, #1030-S).
- `reports/stato_progetto.md`: riga del ramo con le riserve, riga in «Da fare sul Mac».
- `reports/ultimo_report.md`, `reports/handoff.md`, `reports/diff_sessione.md`: report di fine task.

Nota: questo file si riscrive a ogni sessione; la storia completa sta in git.

Aggiornamento 19-12: merge di origin/main ff2cf804 (33d9a850); `ci.yml` con entrambi i file di test nel passo della suite voce; stato: #507 tra le mergiate con le sue riserve, riserve di #511/#512, frasi «10 s» corrette, riga #504 doppia tolta.

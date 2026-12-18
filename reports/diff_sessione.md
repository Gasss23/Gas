# Diff di sessione — 2026-12-18 — frasi e conti veri nel resoconto del mattino e in /coda (PR #517)

File toccati (`git diff --stat 57f1bfec..HEAD`, base = main dopo il merge della #516):

- `modules/sottofondo/__init__.py`: motivo nel file della pausa (`_metti_in_pausa(root, motivo)`, `_pausa_per_registro`), frase vera in /coda, rifiuto `REGISTRO_ILLEGGIBILE` in `metti_in_fila`, avviso del registro con il modo di ripartire, `resoconto` senza «fine» nel futuro e con in coda solo i compiti firmati, `pausa_registro`.
- `modules/notte/notte.py`: frase fissa della pausa scelta dalla causa (`pausa_registro`).
- `tests/test_unit_sottofondo.py`, `tests/test_unit_notte.py`: test del rifiuto, della causa della pausa, del tetto sul futuro e del conteggio dei firmati.
- `.claude/agents/memoria_revisore.md`: riga #1040.
- `reports/stato_progetto.md`: #516 tra le mergiate, #517 tra le aperte, riserve chiuse e nuove, passi sul Mac.
- `reports/ultimo_report.md`, `reports/handoff.md`, `reports/diff_sessione.md`: report di fine task.

Nota: questo file si riscrive a ogni sessione; la storia completa sta in git.

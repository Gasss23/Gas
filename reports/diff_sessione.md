# Diff di sessione — 2026-12-18 — buongiorno senza annuncio doppio (PR #521)

File toccati (`git diff --stat 20d24182..HEAD`, base = main dopo il merge della #520):

- `modules/voice/buongiorno.py`: `frase(..., annunciati=)` toglie dal conto i compiti che la stessa risposta dice uno per uno (bot #520 V-3), solo se la loro fine sta nella finestra di `resoconto` (R-1048-1).
- `modules/voice/server.py`: `_compiti_finiti` passa `annunciati=jobs`; `_segna_finiti_letti` azzera `self._saluto` a consegna fatta (R-1047-1), senza toccare `do_POST`.
- `tests/test_unit_voice_server.py`: 4 test nuovi (niente doppioni e niente segno senza saluto, saluto azzerato a consegna fatta, sola parola di attivazione, sottrazione solo dei compiti del conto) e uno aggiornato.
- `.claude/agents/memoria_revisore.md`: righe #1048, #1049.
- `reports/stato_progetto.md`: #520 tra le mergiate, #521 tra le aperte, riserve R-1048/R-1049.
- `reports/ultimo_report.md`, `reports/handoff.md`, `reports/diff_sessione.md`: report di fine task.

Nota: questo file si riscrive a ogni sessione; la storia completa sta in git.

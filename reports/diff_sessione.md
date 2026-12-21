# Diff di sessione — 2026-12-21 — gabbia dei comandi sul Mac, fetta 2a (PR #544)

File toccati (`git diff --stat bb472038..HEAD`):

- `modules/gabbia/__init__.py` (nuovo): argv della gabbia, copia con id casuale passata al gruppo, sonda vera fail-closed.
- `scripts/gabbia/gabbia.sb` (nuovo): profilo Seatbelt. Parte da «tutto vietato», non legge `/Users` né le chiavi, scrive solo nella copia, rete chiusa.
- `scripts/gabbia/installa.sh` (nuovo): gruppo, utente separato, cartella madre, profilo di root, regola sudo controllata.
- `scripts/gabbia/LEGGIMI.md` (nuovo): passi per M1 sul Mac, cosa prova la sonda, come togliere tutto.
- `gas.py`: riga «Gabbia Mac» nel doctor.
- `tests/test_unit_gabbia.py` (nuovo): test della gabbia con sudo, utenti e sandbox-exec finti.
- `.github/workflows/ci.yml`: passo della suite nuova.
- `.claude/perimetro_review.txt`: `scripts/gabbia/` nel perimetro.
- `.gitignore`: file civetta della sonda.
- `.claude/agents/memoria_revisore.md`: righe #1071, #1072, #1073.
- `reports/proposta_comandi_mac.md`: gruppo condiviso, fetta 2 divisa in 2a e 2b, requisito del token GitHub solo nel kernel, frasi corrette.
- `reports/stato_progetto.md`, `reports/roadmap.md`: PR #544, passi sul Mac.
- `reports/ultimo_report.md`, `reports/handoff.md`, `reports/diff_sessione.md`: report di fine task.

Nota: questo file si riscrive a ogni sessione; la storia completa sta in git.

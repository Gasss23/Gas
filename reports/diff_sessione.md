# Diff di sessione — 2026-12-21/22 — gabbia dei comandi sul Mac, fetta 2a (PR #544)

File toccati (`git diff --stat cf130c59..HEAD`, dopo i merge di main con #543, #545, #546 e #549):

- `modules/gabbia/__init__.py` (nuovo): argv della gabbia, copia con id casuale passata al gruppo, sonda vera fail-closed. Il 22-12 (secondo passaggio di M1): confronto del profilo installato con quello del repo, `env -i` e stdin chiuso, prova vera del kill, `.tmp` tolta dal kernel.
- `scripts/gabbia/gabbia.sb` (nuovo): profilo Seatbelt. Parte da «tutto vietato», non legge `/Users` né le chiavi, scrive solo nella copia, rete chiusa. Il 22-12: deny di `/System/Volumes/Data/Volumes` e `/private/var/tmp`.
- `scripts/gabbia/installa.sh` (nuovo): gruppo, utente separato, cartella madre, profilo di root, regola sudo controllata. Il 22-12: gruppo e utente esistenti solo col segno e un id 400-499, segno scritto per primo.
- `scripts/gabbia/LEGGIMI.md` (nuovo): passi per M1 sul Mac, cosa prova la sonda, come togliere tutto. Il 22-12: passo dopo un pull che cambia il profilo.
- `gas.py`: riga «Gabbia Mac» nel doctor; FAIL solo col profilo installato diverso da quello del repo.
- `tests/test_unit_gabbia.py` (nuovo): test della gabbia con sudo, utenti e sandbox-exec finti; test comportamentali dell'installatore con `dscl` finto.
- `.github/workflows/ci.yml`: passo della suite nuova.
- `.claude/perimetro_review.txt`: `scripts/gabbia/` nel perimetro.
- `.gitignore`: file civetta della sonda.
- `.claude/agents/memoria_revisore.md`: righe #1071-#1075 e #1085, lezioni nuove.
- `reports/proposta_comandi_mac.md`: gruppo condiviso, fetta 2 divisa in 2a e 2b, requisito del token GitHub solo nel kernel, frasi corrette.
- `reports/stato_progetto.md`, `reports/roadmap.md`: PR #544, passi sul Mac; il 22-12 esito del secondo passaggio di M1 e requisito S-2 per la fetta 2b; #534, #543, #545 e #546 fra le mergiate con le loro riserve.
- `reports/ultimo_report.md`, `reports/handoff.md`, `reports/diff_sessione.md`: report di fine task.

Nota: questo file si riscrive a ogni sessione; la storia completa sta in git.

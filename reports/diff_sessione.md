# Diff di sessione — 2026-12-27 — comandi sul Mac, fetta 3 (PR #561)

File toccati da questa fetta (il ramo contiene anche la #560, su cui è costruita):

- `modules/gabbia/lavoro.py` (nuovo): un lavoro di sviluppo nella gabbia, dalla copia al diff; arresto, conto dei token, pulizia.
- `modules/gabbia/__init__.py`: tre riserve basse della sonda (#1105-G); la sonda prova anche le cartelle temporanee degli utenti e il volume dati (note del bot sulla #560).
- `modules/web/proxy.py`, `modules/gabbia/rete.py`: porta della gabbia tenuta anche su `::1`; tetto alle righe di rifiuto solo per la gabbia; testi (note sulla #560).
- `gas.py`: comandi `lavora`, `ferma`, `blocca` e `sblocca` dal terminale, Ctrl-C come `ferma`; `.gas_gabbia` negata al modello.
- `modules/gate/gate.py`: `.gas_gabbia` al livello 3 del cancello.
- `modules/telegram/bot.py`: `/lavora`, `/blocca`, `/sblocca`; `/ferma` ferma anche il lavoro nella gabbia.
- `scripts/gabbia/LEGGIMI.md`: token, uso, arresto; file rimasti fuori da una gabbia bucata.
- `.github/workflows/ci.yml`: la suite della gabbia comprende il file nuovo.
- `.gitignore`: `.gas_gabbia/`.
- `tests/test_unit_gabbia_lavoro.py` (nuovo), `tests/test_unit_gabbia.py`, `tests/test_unit_gate.py`, `tests/test_unit_web_proxy.py`: test.
- `reports/proposta_comandi_mac.md`: §4 (file STOP, `/ferma` e `/blocca`), §7 e §8 (token).
- `reports/stato_progetto.md`, `reports/roadmap.md`: stato della fetta.
- `.claude/agents/memoria_revisore.md`: righe delle review della fetta.
- `reports/ultimo_report.md`, `reports/handoff.md`, `reports/diff_sessione.md`: report di fine task.

Nota: questo file si riscrive a ogni sessione; la storia completa sta in git.

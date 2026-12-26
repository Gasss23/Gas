# Diff di sessione — 2026-12-26 — comandi sul Mac, fetta 2b (PR #560)

File toccati da questa fetta (il ramo contiene anche la #544, su cui è costruita):

- `modules/web/proxy.py`: modalità «solo elenco» con controllo del nome TLS, porta fissa, tetti e attese scelti da chi crea il proxy. Senza elenco il proxy del browser resta com'era.
- `modules/gabbia/rete.py` (nuovo): elenco dei siti, porta e tetti della gabbia.
- `modules/gabbia/__init__.py`: comando costruito col lanciatore; sonda con turno, tempo massimo, pulizia dei resti e prova della rete.
- `scripts/gabbia/lancia.sh` (nuovo): lanciatore di root, unico programma permesso dalla regola sudo oltre al kill.
- `scripts/gabbia/gabbia.sb`: rete aperta solo verso la porta del proxy; `/private/var/folders` vietata.
- `scripts/gabbia/installa.sh`: installa il lanciatore, regola sudo nuova.
- `scripts/gabbia/LEGGIMI.md`: prova senza password, rete, elenco delle prove.
- `gas.py`: riga «Gabbia Mac» del doctor, confronto anche del lanciatore.
- `tests/test_unit_gabbia.py`, `tests/test_unit_web_proxy.py`: test nuovi.
- `reports/proposta_comandi_mac.md`: fetta 2b, elenco dei siti da confermare.
- `reports/stato_progetto.md`, `reports/roadmap.md`: stato della fetta.
- `.claude/agents/memoria_revisore.md`: righe delle review della fetta.
- `reports/ultimo_report.md`, `reports/handoff.md`, `reports/diff_sessione.md`: report di fine task.

Nota: questo file si riscrive a ogni sessione; la storia completa sta in git.

# Diff di sessione — 2026-12-26 — comandi sul Mac, fetta 2b (PR #560)

File toccati da questa fetta (`git diff --stat 8d0f7764..HEAD`, dopo il merge della #558):

- `modules/web/proxy.py`: modalità «solo elenco» con controllo del nome TLS, porta fissa, tetti e attese scelti da chi crea il proxy. Senza elenco il proxy del browser filtra come prima; cambiano solo la coda d'ascolto e un tetto alle righe di errore nel log.
- `modules/gabbia/rete.py` (nuovo): elenco dei siti, porta e tetti della gabbia.
- `modules/gabbia/__init__.py`: comando costruito col lanciatore, in una sessione nuova; sonda con turno, tempo massimo, pulizia dei resti, prova della rete, delle cartelle vietate e del terminale; «non provata» solo se un comando non risponde.
- `scripts/gabbia/lancia.sh` (nuovo): lanciatore di root, unico programma permesso dalla regola sudo oltre al kill.
- `scripts/gabbia/gabbia.sb`: rete aperta solo verso la porta del proxy; vietati `/private/var/folders`, `/Library/Application Support`, le configurazioni di Homebrew (tranne i certificati) e `/dev/tty`.
- `scripts/gabbia/installa.sh`: installa il lanciatore, regola sudo nuova, nome dell'utente separato solo con «_» davanti.
- `scripts/gabbia/LEGGIMI.md`: prova senza password, rete, elenco delle prove.
- `gas.py`: riga «Gabbia Mac» del doctor, confronto anche del lanciatore; FAIL per una gabbia installata con un difetto.
- `tests/test_unit_gabbia.py`, `tests/test_unit_web_proxy.py`: test nuovi.
- `reports/proposta_comandi_mac.md`: fetta 2b, elenco dei siti da confermare.
- `reports/stato_progetto.md`, `reports/roadmap.md`: stato della fetta; nello stato #557, #542, #555, #544 e #556 passano fra le mergiate, con i riavvii da fare sul Mac.
- `reports/stato_storico.md`: la voce della #544 com'era al merge.
- `.claude/agents/memoria_revisore.md`: righe delle review della fetta.
- `reports/ultimo_report.md`, `reports/handoff.md`, `reports/diff_sessione.md`: report di fine task.

Nota: questo file si riscrive a ogni sessione; la storia completa sta in git.

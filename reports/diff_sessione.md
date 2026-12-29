# Diff di sessione — 2026-12-29 — comandi sul Mac, fetta 6 (PR #567)

File toccati da questa fetta (il ramo contiene anche la #564, su cui è costruita):

- `modules/gabbia/__init__.py`: la sonda prova `::1`, socket Unix, indirizzo IP, altra porta e nome scambiato nel tunnel, e conta solo il «non connesso» di `curl`; dice chi cercare se la porta è occupata; nomina i resti da togliere a mano.
- `modules/gabbia/lavoro.py`: `ferma` prende il turno prima di uccidere; altri caratteri e spazi che non si vedono; report con regole e decisioni fra i file da guardare.
- `modules/gabbia/proposta.py`: `perche_no`, un solo criterio per Gas e per `proponi`; rifiutati i file sciolti e i pacchetti in `scripts/`; `avvia`, la PR in un processo a parte, una alla volta.
- `modules/telegram/bot.py`: un `/proponi` scritto a metà riceve l'uso.
- `gas.py`: `proponi` con `--chi` manda l'esito in privato; al posto di un comando che sarebbe rifiutato, il perché.
- `modules/web/proxy.py`: limite sul messaggio TLS ripetuto, solo testo.
- `scripts/gabbia/LEGGIMI.md`: cosa prova la sonda, cosa non si propone, porta occupata.
- `tests/test_unit_gabbia.py`, `tests/test_unit_gabbia_lavoro.py`, `tests/test_unit_gabbia_proposta.py`, `tests/conftest.py`: test.
- `reports/stato_progetto.md`: stato della fetta e giri sulla #564.
- `.claude/agents/memoria_revisore.md`: righe delle review della fetta.
- `reports/ultimo_report.md`, `reports/handoff.md`, `reports/diff_sessione.md`: report di fine task.

Nota: questo file si riscrive a ogni sessione; la storia completa sta in git.

# Diff di sessione — 2026-12-28 — comandi sul Mac, fetta 5 (PR #564)

File toccati da questa fetta (il ramo contiene anche #561 e #562, su cui è costruita):

- `modules/gabbia/proposta.py` (nuovo): dalle modifiche salvate alla pull request, col token di un account GitHub che può solo proporre; rifiuta quello che agirebbe da solo appena scaricato il ramo.
- `modules/gabbia/lavoro.py`: scheda del lavoro col commit di partenza; file da guardare per primi; spazi e caratteri che non si vedono; testo della gabbia separato da quello di Gas; nomi dei file esclusi; pipe con nome tolte.
- `modules/telegram/bot.py`: `/proponi_…`, legato all'impronta delle modifiche; `/blocca` e `/ferma` riconosciuti anche con la punteggiatura; notifica con una parte mostrata come codice.
- `gas.py`: comando `proponi`; niente file se il messaggio non è arrivato; invito a proporre solo dopo il file.
- `modules/gabbia/rete.py`: tolto `api.github.com` dall'elenco dei siti.
- `modules/gate/gate.py`: nome del token di Claude della gabbia negato al modello.
- `.github/workflows/ci.yml`: la suite nuova nel passo della gabbia.
- `scripts/gabbia/LEGGIMI.md`, `reports/proposta_comandi_mac.md`: account di Gas, uso, scelte della fetta.
- `tests/test_unit_gabbia_proposta.py` (nuovo), `tests/test_unit_gabbia_lavoro.py`, `tests/test_unit_telegram_voce.py`, `tests/test_unit_gate.py`: test.
- `tests/test_unit_voce_ascolto.py`: ora ferma nel test della registrazione, che ogni tanto falliva.
- `reports/stato_progetto.md`, `reports/roadmap.md`: stato della fetta.
- `.claude/agents/memoria_revisore.md`: righe delle review della fetta.
- `reports/ultimo_report.md`, `reports/handoff.md`, `reports/diff_sessione.md`: report di fine task.

Nota: questo file si riscrive a ogni sessione; la storia completa sta in git.

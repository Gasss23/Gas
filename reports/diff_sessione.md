# Diff di sessione — 2026-12-22 — ricerca sul web per Gas (PR #547)

File toccati (`git diff --stat` dal punto di fork da main, e57012d):

- `reports/proposta_ricerca_web.md` (nuovo): proposta, confronto tra le strade a e b, motore e termini da verificare, disegno, fette, decisioni.
- `modules/web/cerca.py` (nuovo): `cerca_web` su Brave Search API, filtro dei dati personali, tetti, esito NON FIDATO.
- `tests/test_unit_web_cerca.py` (nuovo): 38 test zero rete del modulo.
- `gas.py`: schema di `cerca_web` e `leggi_pagina`, `_ricerca_web` e `_web_entro_tetto`, ramo in `execute_tool_call`, eccezione in `_libero_dopo_lettura` per gli indirizzi dei risultati del turno, `_url_ricerca_turno` azzerato a ogni turno, diario (`_host_diario`, lunghezza della query, esito), letture del web in `DIARIO_NOISE_TIPI`.
- `modules/gate/gate.py`: `cerca_web` e `leggi_pagina` UNCERTAIN con argomenti stretti, in `UNTRUSTED_INPUT_TOOLS`.
- `tests/test_unit_kernel.py`: blocco TWEB (a-k), round-trip §7.
- `reports/stato_progetto.md`: PR #547, decisione 17, riserve, passo sul Mac.
- `.claude/agents/memoria_revisore.md`: righe delle review #1071-#1073-WEB (commit del revisore).
- `reports/ultimo_report.md`, `reports/handoff.md`, `reports/diff_sessione.md`: report di fine task.

Questo file si riscrive a ogni sessione; la storia completa sta in git.

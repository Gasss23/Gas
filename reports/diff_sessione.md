# Diff di sessione — 2026-12-22 → 2026-12-29 — ricerca sul web per Gas (PR #547)

File toccati (`git diff --stat 2291c4be..HEAD`, base = main dopo il merge della #566, unito nel ramo il 29-12):

- `reports/proposta_ricerca_web.md` (nuovo): proposta, confronto tra le strade a e b, motore e termini, disegno (con S-1, S-3, S-4 e la contaminazione della finestra), fette, decisioni.
- `modules/web/cerca.py` (nuovo): `cerca_web` su Brave Search API, filtro dei dati personali, tetti e scadenza complessiva, esito NON FIDATO.
- `tests/test_unit_web_cerca.py` (nuovo): 43 test zero rete.
- `gas.py`: strumenti `cerca_web` e `leggi_pagina`, `_ricerca_web`, `_web_entro_tetto`, `_web_da_firmare` (S-1), eccezione degli URL dei risultati in `_libero_dopo_lettura` (una volta sola, decade dopo una lettura non web), `_per_disco` e `_WEB_NON_CONSERVATO` (risultati non su disco), impronta della storia sulla forma da disco, diario.
- `modules/gate/gate.py`: `cerca_web` e `leggi_pagina` UNCERTAIN con argomenti stretti, in `UNTRUSTED_INPUT_TOOLS`.
- `tests/test_unit_kernel.py`: blocco TWEB (a-r), round-trip §7.
- `reports/stato_progetto.md`: PR #547, decisione 17, riserve, passo sul Mac; «PR aperte» allineate all'API.
- `.claude/agents/memoria_revisore.md`: righe delle review #1071-#1077-WEB.
- `reports/ultimo_report.md`, `reports/handoff.md`, `reports/diff_sessione.md`: report di fine task.

Questo file si riscrive a ogni sessione; la storia completa sta in git.

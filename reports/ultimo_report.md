# Ultimo report — 2026-12-22 → 2026-12-29 — ricerca sul web per Gas: proposta, fette 1-2, correzioni del secondo passaggio di M1 (PR #547)

## DECISIONI UMANE RICHIESTE

1. Merge della PR #547: fetta di sicurezza. M1 rifà il secondo passaggio su questo push, poi la regola di merge di CLAUDE.md §10 (l'operatore ha detto a M1 «mergia quando verdi»).
2. Motore di ricerca (operatore): Brave Search API (proposto) o Tavily. Prezzo e termini vanno controllati sulle pagine ufficiali (link in `reports/proposta_ricerca_web.md`): dal container non si aprono.
3. Chiave `GAS_BRAVE_API_KEY` in `~/Gas/.env`: segreto, la crea l'operatore (passi in `reports/stato_progetto.md`, «Da fare sul Mac»). Senza chiave Gas risponde «ricerca web non configurata».

## Esito

- **Proposta** (`reports/proposta_ricerca_web.md`): `FATTA`. Strada (b), strumenti di Gas dentro cancello e diario.
- **Fetta 1 — `modules/web/cerca.py`** (1fc2b5d0): `FATTA`. Review #1071, #1072-WEB.
- **Fetta 2 — `cerca_web` e `leggi_pagina` in `gas.py` e nel cancello** (734df8c1): `FATTA`. Review #1073, #1074-WEB.
- **Correzioni** (947e24ef): `FATTA`. Secondo passaggio di M1: S-1 MEDIA chiusa (nomi, email, telefoni di rubrica e CRM, o dati personali, in query o URL → firma; contatti illeggibili → firma; test TWEBm, TWEBn, TWEBr), S-2 scadenza complessiva, S-3 URL dei risultati una volta sola e mai dopo una lettura non web, S-4 risultati di cerca_web non su disco (file e compressione; impronta della storia sulla forma da disco, test TWEBq), S-5. Verifica esterna e bot su 27243da1: V-1 (= S-4), V-2 (a capo), V-3 (separatori), V-4 (proposta), V-5 e V-2 del bot (base dei test) chiuse. Review #1075-WEB BOCCIATO (F-1: unione della storia tra processi rotta dall'oscuramento) → corretto; #1076-WEB APPROVATO CON RISERVE (solo cosmetiche).
- **Merge di origin/main 2291c4be** (d4461ecc): `FATTA`. Conflitti solo nei report e nella memoria del revisore; review di merge #1077-WEB APPROVATO CON RISERVE (stato: «PR aperte» corrette). Kernel 1471 PASS, 0 FAIL.
- **Fetta 3 — chiave sul Mac**: `DEFERITA` — decisioni 2 e 3.

## Anomalie

- Riavvii del container tra il 22 e il 29-12: messaggi a M1 non partiti (richiesta di approvazione rimasta aperta); M1 ha sollecitato il 26 e il 29-12.
- `tests/test_unit_web_browser.py::test_testo_scritto_dal_javascript` fallisce solo in questo container (bwrap non funziona qui).

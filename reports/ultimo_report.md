# Ultimo report — 2026-12-18 — fonti di studio da indirizzo web (PR #524)

## DECISIONI UMANE RICHIESTE

1. Merge della PR #524 secondo CLAUDE.md §10 (la mergia M1). Tocca solo `tools/ingest_knowledge.py`, `tests/test_unit_ingest_fonti.py` e documenti; niente `gas.py`, `scripts/` né file della #518/#519.
2. Le fonti vere le sceglie l'operatore: un commit su `knowledge/sources.yaml` (tipo `url`), poi sul Mac `python tools/ingest_knowledge.py`. Dopo il merge sul Mac basta `git pull`.

## Esito

- **Riserve della #523 nello stato**: `FATTA` — bot V-1/V-2 e verifica esterna V-1/V-2/V-3 dell'head mergiato, #523 tra le mergiate.
- **Fonti da indirizzo web nel catalogo della conoscenza** (R9, punto di autonomia scelto su richiesta di M1): `FATTA` — tipo `url`, lettura con `leggi_pagina`, cornice verificata, versioning di sempre; pagina non letta, vuota o con cornice inattesa → i chunk di prima restano.
- **R-1052-1 MEDIA** (pagina vera senza testo che sostituiva i chunk buoni): `FATTA` — corretta prima del commit, con R-1052-2/3/4.
- **R-1053-1 COSMETICA** (testo dell'avviso di troncamento): `DEFERITA — cosmetica, nello stato`.

Review: #1052 e #1053 APPROVATO CON RISERVE.

Test: `tests/test_unit_ingest_fonti.py` 41 passed (prima 17). Il kernel non è toccato.

## Anomalie

- Nel rebase su main dopo il merge della #523 la memoria del revisore era in conflitto (righe #1051 e #1052 in coda allo stesso punto): risolto tenendo le due righe.

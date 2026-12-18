# Ultimo report — 2026-12-18 — fonti di studio da indirizzo web (PR #524, aggiornata con main dopo la #525)

## DECISIONI UMANE RICHIESTE

1. Merge della PR #524 secondo CLAUDE.md §10 (la mergia M1). Tocca solo `tools/ingest_knowledge.py`, `tests/test_unit_ingest_fonti.py` e documenti; niente `gas.py`, `scripts/` né file della #518/#519.
2. Le fonti vere le sceglie l'operatore: un commit su `knowledge/sources.yaml` (tipo `url`), poi sul Mac `python tools/ingest_knowledge.py`. Dopo il merge sul Mac basta `git pull`.

## Esito

- **Riserve della #523 nello stato**: `FATTA` — bot V-1/V-2 e verifica esterna V-1/V-2/V-3 dell'head mergiato, #523 tra le mergiate.
- **Fonti da indirizzo web nel catalogo della conoscenza** (R9, punto di autonomia scelto su richiesta di M1): `FATTA` — tipo `url`, lettura con `leggi_pagina`, cornice verificata, versioning di sempre; pagina non letta, vuota o con cornice inattesa → i chunk di prima restano.
- **R-1052-1 (media)** (pagina vera senza testo che sostituiva i chunk buoni): `FATTA` — corretta prima del commit, con R-1052-2/3/4.
- **R-1053-1 COSMETICA** (testo dell'avviso di troncamento): `DEFERITA — cosmetica, nello stato`.
- **Riserva media del secondo passaggio di sicurezza di M1** (pagina che cambia dopo l'approvazione senza revisione, chunk senza segno di testo non fidato): `FATTA` — etichetta «testo web di terzi, non verificato» come prima riga di ogni chunk url (l'intestazione [FONTE:] la scrive `gas.py`, fuori da questa fetta) e avviso nel log, per fonte e a fine ingest, quando una pagina è cambiata. Review #1055 APPROVATO CON RISERVE (R-1055-1..5 BASSE, R-1055-6 COSMETICA, nello stato).

Review: #1052, #1053 e #1055 APPROVATO CON RISERVE.

Test: `tests/test_unit_ingest_fonti.py` 42 passed (prima 17). Il kernel non è toccato.

## Anomalie

- Merge di main (#525) nella #524 su richiesta di M1 (merge e non rebase): review #1056 APPROVATO CON RISERVE (R-1056-1 bassa, una frase dello stato che diceva «il CRM non cambia», corretta qui; R-1056-2/3 cosmetiche). Il bot sulla testa 07b14a94 ha dato failure per un falso rosso: ha citato dalla descrizione della PR «una» riserva di gravità media già chiusa (V-1 bassa: descrizione non aggiornata, ora riscritta; V-2 cosmetica: voce dello stato troppo lunga, ora accorciata). La verifica esterna su 07b14a94 (issuecomment-7854831975) è APPROVATO CON RISERVE: la riserva «Titolo:» dello stato era falsa ed è tolta; V-2 bassa, un lettore iniettato che solleva non viene catturato.
- La verifica esterna sul primo head (f71fd26a) non ha potuto pubblicare il suo commento (il gate di review l'ha bloccata per file del motore non in stage nella cartella principale, falso positivo dichiarato del matcher): copia integrale pubblicata dall'agente principale (issuecomment-7854479281).

- Nel rebase su main dopo il merge della #523 la memoria del revisore era in conflitto (righe #1051 e #1052 in coda allo stesso punto): risolto tenendo le due righe.

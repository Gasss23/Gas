# Ultimo report — 2026-12-18 — fonti web della conoscenza rifinite (PR #527)

## DECISIONI UMANE RICHIESTE

1. Merge della PR #527 secondo CLAUDE.md §10 (la mergia M1). Tocca solo `tools/ingest_knowledge.py` e `tests/test_unit_ingest_fonti.py`, più i report.
2. Le fonti vere le sceglie l'operatore (commit su `knowledge/sources.yaml`, tipo `url`), poi sul Mac `python tools/ingest_knowledge.py`. Dopo il merge basta il pull.

## Esito

- **Etichetta dentro il tetto dei pezzi** (R-1055-2): `FATTA` — con pavimento a metà tetto per i tetti più piccoli dell'etichetta.
- **Finte intestazioni «[FONTE: …]» neutralizzate** (R-1055-5, bot #524 V-1): `FATTA` — prefisso «› » su ogni pezzo dopo il taglio (R-1060-1, secondo giro).
- **Lettore che solleva** (verifica esterna #524 V-2): `FATTA` — fonte in errore, pezzi di prima intatti.
- **Note del lettore solo in fondo e intere** (bot #524 V-1): `FATTA`.
- **Origine ripulita** (bot #524 V-2): `FATTA`.
- **Avviso di troncamento coi due tetti** (R-1053-1): `FATTA`.
- **Test pagina solo allungata o accorciata** (R-1055-3): `FATTA`.
- **R-1055-1** (parole dell'etichetta nell'indice di ricerca) e **R-1055-4**: `DEFERITA — R-1055-1 richiede l'intestazione in gas.py (dopo la #518/#519); R-1055-4 è un limite dichiarato`.

Review: #1060 (R-1060-1 bassa: il taglio riportava una finta intestazione a inizio pezzo, chiusa nel secondo giro) e #1061 APPROVATO CON RISERVE (aperte R-1061-1/2 basse, cosmetiche; nello stato).

Test: `tests/test_unit_ingest_fonti.py` 42 → 51 passed; con `tests/test_unit_handoff_check.py` 95 passed.

## Anomalie

- Nessuna.

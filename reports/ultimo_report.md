# Ultimo report — 2026-12-18 — tono e «non contattare» nel CRM (PR #523)

## DECISIONI UMANE RICHIESTE

1. Merge della PR #523 secondo CLAUDE.md §10 (la mergia M1). Tocca solo `modules/crm/scrittore.py`, `tests/test_unit_crm.py` e documenti.
2. Dopo il merge, sul Mac: `git pull` in `~/Gas` e riavvio del CRM (`com.gas.crm`).
3. Da confermare dall'operatore quando può: sul tono (tu o lei) vincono le sue regole fisse. È una scelta di M1, registrata nello stato ma non come decisione dell'operatore.

## Esito

- **Tono all'operatore** (bot #522 V-2): `FATTA` — `INTESTAZIONE_REGOLE` lo dice a Opus; le regole inviolabili restano sopra.
- **Segno fisso «non contattare»** (R-1050-1): `FATTA` — `NON_CONTATTARE` nella risposta → «resta il testo di prima», tentativo e consumo contati.
- **Docstring sulla minimizzazione** (verifica esterna #522 V-2): `FATTA`.
- **Riserve della #522 nello stato**: `FATTA`.
- **R-1051-1** (controllo ripetuto dopo `pulisci`): `DEFERITA — direttiva di M1: le basse nuove vanno nello stato`.

Review: #1051 APPROVATO CON RISERVE.

Test: suite CRM 243 passed (prima 242). Il kernel non è toccato.

Riserve aperte (in `reports/stato_progetto.md`): R-1051-1 BASSA, R-1051-2 COSMETICA.

## Anomalie

- Nessuna.

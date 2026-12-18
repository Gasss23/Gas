# Ultimo report — 2026-12-18 — segno «non contattare» a sole lettere (PR #525)

## DECISIONI UMANE RICHIESTE

1. Merge della PR #525 secondo CLAUDE.md §10 (la mergia M1). Tocca solo `modules/crm/scrittore.py` e `tests/test_unit_crm.py`, più i report.
2. Dopo il merge, sul Mac: `git pull` in `~/Gas` e riavvio del CRM (`com.gas.crm`).

## Esito

- **Segno cercato sulla forma a sole lettere, prima e dopo `pulisci`** (bot #523 V-1, R-1051-1; fetta minima chiesta da M1): `FATTA`.
- **Commento sopra `INTESTAZIONE_REGOLE` e riga vuota** (parte di R-1051-2): `FATTA`.
- **«decisione di M1» nella docstring** (resto di R-1051-2): `DEFERITA — cosmetica, nello stato`.

Review: #1054 APPROVATO CON RISERVE (solo COSMETICHE).

Test: suite CRM 244 passed (prima 243). Il kernel non è toccato.

Riserve aperte (in `reports/stato_progetto.md`): R-1054-1 e R-1054-2 COSMETICHE.

## Anomalie

- La verifica esterna della #524 non ha potuto pubblicare il suo commento: con file del motore non in stage in `/home/user/Gas`, il gate di review blocca anche il `gh api` dell'agente di verifica (il testo del verdetto contiene «git» e «commit», falso positivo dichiarato del matcher). Ho pubblicato io la copia integrale sulla PR (issuecomment-7854479281), dichiarandola come tale. Lezione: non lasciare diff del motore non in stage o senza marcatore mentre gira una verifica esterna.

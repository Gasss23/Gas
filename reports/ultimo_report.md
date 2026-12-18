# Ultimo report — 2026-12-18 — regole fisse nelle riscritture del CRM (PR #522)

## DECISIONI UMANE RICHIESTE

1. Merge della PR #522 secondo CLAUDE.md §10 (la mergia M1). Tocca solo `modules/crm/scrittore.py`, `tests/test_unit_crm.py` e documenti; niente `gas.py`, `scripts/` né file della #518/#519.
2. Dopo il merge, sul Mac: `git pull` in `~/Gas` e riavvio del CRM (`com.gas.crm`). Le regole hanno effetto solo quando `gas_regole.md` è scritto (oggi è il modello vuoto); `GAS_CRM_REGOLE=0` le spegne.

## Esito

- **Riserve della #521 nello stato** (richiesta di M1): `FATTA` — bot V-1/V-2 e verifica esterna V-1/V-2/V-3 dell'head mergiato, #521 tra le mergiate.
- **Regole fisse nelle riscritture del CRM** (R6 della roadmap, scelta tra i punti di autonomia fuori dai file della #518/#519): `FATTA` — `sistema(radice)` mette le regole dopo quelle del copywriter, che restano sopra; interruttore `GAS_CRM_REGOLE`; §9.
- **Segno fisso per «non contattare questo cliente»** (R-1050-1): `DEFERITA — direttiva di M1: le basse nuove vanno nello stato; limite scritto nella guida del CRM`.

Review: #1050 APPROVATO CON RISERVE (chiude R-939R6-3).

Test: suite CRM 242 passed (prima 241). Il kernel non è toccato.

Riserve aperte (in `reports/stato_progetto.md`): R-1050-1 BASSA, R-1050-2 COSMETICA.

## Anomalie

- Nessuna.

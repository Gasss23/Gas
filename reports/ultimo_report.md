# Ultimo report — 2026-12-10 — R26: codice d'uscita del backup esterno (sotto-chat di M1)

## DECISIONI UMANE RICHIESTE

1. **Merge della PR #455** (https://github.com/Gasss23/Gas/pull/455): lo fa M1, secondo CLAUDE.md §10. Nessuna decisione di merito.

## Esito per fetta

Scope dato da M1: una voce della roadmap fuori da R6 e R9, senza decisioni dell'operatore e non di sicurezza.
- **R26-1** — FATTA. `python gas.py backup` esce con 1 quando la copia off-site è configurata (`GAS_MEMORY_BACKUP_OFFSITE_DIR`) e fallisce. Prima stampava [KO] ma usciva con 0, e uno script che la lancia non se ne accorgeva. La copia locale resta fatta e dichiarata.
- **R26-2** — FATTA. Il test T33j prova che l'aggancio del kernel (`_memoria_backup_auto`) fa davvero la copia off-site.
- **Due voci della roadmap già chiuse** (verificate nel codice, segnate ✅): il percorso di `gas_debug.log` (oggi accanto a `gas.py`) e i comandi dei vettori che ignoravano `GAS_VECTORS_DB` (oggi c'è un'unica fonte del percorso).
- **Riserve del bot #453** (V-1 test mancante, V-2 una parola nel consiglio) — registrate in `reports/stato_progetto.md` per la prossima fetta che tocca `rifletti`, come chiesto da M1.

## Test

`tests/test_unit_kernel.py`: da 1225 a 1227 PASS, 0 FAIL (T33i e T33j nuovi).

## Anomalie

Nessuna.

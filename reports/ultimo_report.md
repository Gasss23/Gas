# Ultimo report — 2026-12-10 — Test dei comandi dei vettori e voci di roadmap già chiuse (sotto-chat di M1)

## DECISIONI UMANE RICHIESTE

1. **Merge della PR #456** (https://github.com/Gasss23/Gas/pull/456): lo fa M1, secondo CLAUDE.md §10. Nessuna decisione di merito.

## Esito per fetta

Scope dato da M1: una voce della roadmap fuori da R6 e R9, non di sicurezza, senza decisioni dell'operatore.
- **Test dei due comandi dei vettori** (roadmap §5.4) — FATTA. T93c prova `calibrate-vectors` ed `eval-vectors` con un archivio dei vettori finto ma disponibile. Prima c'era solo T93b, che prova il percorso dell'archivio.
- **Tre voci della roadmap §5 già chiuse nel codice** — FATTA, segnate ✅ dopo averle verificate:
  - `setup_notte.md` già riallineato sulla modifica del motore con firma;
  - R-tel-budget-perf: il costo legge solo le righe nuove del registro;
  - la voce dei test dei comandi dei vettori, chiusa da questa fetta.
- **Riserve del bot #455** (exit 2, cartelle temporanee) — registrate in `reports/stato_progetto.md` come prossima fetta R26, come chiesto da M1.

## Test

`tests/test_unit_kernel.py`: da 1225 a 1227 PASS, 0 FAIL (2 controlli T93c nuovi). Revisore: #937-VEC APPROVATO CON RISERVE (R-937VEC-1 BASSA, chiusa nello stesso diff), riemesso #938-VEC APPROVATO.

## Anomalie

- La roadmap §5 contiene altre voci superate dal codice: in questa sessione ne ho trovate cinque, due chiuse nella PR #455 e tre qui. Una revisione completa di §5 contro il codice sarebbe una fetta di sola documentazione, a basso costo.

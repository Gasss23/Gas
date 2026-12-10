# Ultimo report — 2026-12-10 — Roadmap §5 verificata contro il codice (sotto-chat di M1)

## DECISIONI UMANE RICHIESTE

1. **Merge della PR #457** (https://github.com/Gasss23/Gas/pull/457): lo fa M1, secondo CLAUDE.md §10. Solo documenti, nessuna decisione di merito.

## Esito per fetta

- **Verifica di §5 contro il codice** — FATTA. Per ogni voce con un identificativo ho cercato l'identificativo in `gas.py`, `modules/`, `tests/`, `scripts/`, negli hook e nella CI. Ho segnato ✅ solo le voci con un file:riga e un test:
  - C5 (scadenza delle approvazioni);
  - R-c3-1b, R-c4b1-3, R-fts-1, R-136-2, R-138-3, R-147-2.

  R-277-1 è segnata come accettata (compromesso fissato dal test T84l). R-reidx-3 risulta ridotta, non chiusa.
- **Voci senza prove** — lasciate come erano: un identificativo che non compare nel codice non prova né la chiusura né l'apertura.
- **Voci toccate dalle PR #455 e #456** — non modificate qui, per evitare conflitti.

## Test

Nessuna modifica a codice o test.

## Anomalie

- Diverse voci di §5 non hanno un identificativo cercabile (per esempio «il bot ri-esegue i messaggi modificati», ancora vera: `modules/telegram/bot.py:919`). Non le ho verificate una per una.

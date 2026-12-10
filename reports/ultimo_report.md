# Ultimo report — 2026-12-10 — Roadmap §5 verificata contro il codice (sotto-chat di M1)

## DECISIONI UMANE RICHIESTE

1. **Merge della PR #457** (https://github.com/Gasss23/Gas/pull/457): lo fa M1, secondo CLAUDE.md §10. Solo documenti, nessuna decisione di merito.

## Esito per fetta

- **Verifica di §5 contro il codice** — FATTA. Per ogni voce con un identificativo ho cercato l'identificativo in `gas.py`, `modules/`, `tests/`, `scripts/`, negli hook e nella CI, e poi i residui registrati in `reports/stato_storico.md`. Esito:
  - ✅ chiuse con file:riga di codice e test: C5, R-c4b1-3 e R-fts-1. Per le ultime due sono riportate le riserve figlie aperte.
  - Mitigate, non chiuse: R-c3-1b, R-136-2, R-138-3 e R-147-2 (residui dello storico).
  - R-277-1 accettata (compromesso fissato dal test T84l); R-reidx-3 ridotta.
- **Bot, primo giro** — NON approvata, con V-1 MEDIA: avevo segnato chiuse R-136-2 e R-138-3, che lo storico dà come mitigate. Le BASSE e COSMETICHE erano: residui di R-147-2 e R-c3-1b, figlie di R-fts-1. Tutto corretto nel commit successivo.
- **Bot, secondo giro** — APPROVATO CON RISERVE:
  - V-1 BASSA: R-147-2 segnata ✅ nonostante un residuo nello storico;
  - V-2 COSMETICA: citazioni che puntavano a docstring invece che al codice.

  Corrette tutte e due nel commit successivo: R-147-2 ora è «mitigata», e le citazioni puntano alle righe di codice.
- **Voci senza prove** — lasciate come erano: un identificativo che non compare nel codice non prova né la chiusura né l'apertura.
- **Voci toccate dalle PR #455 e #456** — non modificate qui, per evitare conflitti.

## Test

Nessuna modifica a codice o test.

## Anomalie

- Diverse voci di §5 non hanno un identificativo cercabile (per esempio «il bot ri-esegue i messaggi modificati», ancora vera: `modules/telegram/bot.py:919`). Non le ho verificate una per una.

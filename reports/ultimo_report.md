# Ultimo report — 2026-12-10 — Stato del progetto dopo il merge della #452 (solo documenti, PR #460)

## DECISIONI UMANE RICHIESTE

1. Merge della PR #460: l'operatore ha detto «mergia 460». Regola di CLAUDE.md §10: la mergia l'agente con CI verde e senza conflitti.

## Esito per fetta

- **Pulizia dello stato** (`reports/stato_progetto.md`) — FATTA.
  - Tolte tre righe doppie lasciate dai merge automatici di main del 10-12: la #440 due volte, «Firma #435 … legge «no 3 volte»», «Notte #423 … test non scritti».
  - Dopo il merge di main e69bc4b0 (#448), che ha portato l'elenco «Mergiate il 10-12» scritto da M1 in «Su main»: aggiunte all'elenco #452, #455 e #448; in «PR aperte» restano solo le PR ancora aperte che c'erano già (#444, #413).
  - Riserve portate nella sezione «Riserve aperte»: #448 (R-942R6-1 BASSA e la cosmetica di `design_cancello.md`), #440 (verifica esterna e bot), esito del bot sull'head finale della #452 (f7246b00: V-2 BASSA, ripristino dentro iCloud non rifiutato nel codice; V-3 COSMETICA), #455 (bot V-1 e verifica esterna V-3, COSMETICHE).
  - Lo stato scende a 97 righe: il blocco della quarta revisione #435 ora sta su una riga.
- **Merge di origin/main e69bc4b0 nel ramo** — FATTA. Review #937-R4 APPROVATO CON RISERVE: R-937R4-1, -2, -3 BASSE e le cosmetiche, tutte chiuse in questo fine-task (vedi handoff §7).
- **Notizia in `reports/bacheca.md`** — FATTA. Il merge automatico può duplicare una voce dello stato senza conflitto.

## Test

Nessuna modifica al codice né ai test rispetto a main: `tests/test_unit_kernel.py` e la memoria del revisore arrivano da main identici.

## Anomalie

- Main è avanzato tre volte mentre la #460 era aperta. È anche la causa dei doppioni.
- Il ramo locale `backup/r4-secondo-merge-locale` (5d359645) contiene un merge della #452 mai pushato, sostituito da quello di un'altra sessione (f7246b00). La sua review #936-R4 non è su main: per questo lo stato cita #929–#935-R4. Il ramo si può cancellare.

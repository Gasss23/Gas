# Ultimo report — 2026-12-10 — Stato del progetto dopo il merge della #452 (solo documenti)

## DECISIONI UMANE RICHIESTE

1. Merge di questa PR di soli documenti: la regola è quella di CLAUDE.md §10. Con il verdetto del bot `APPROVATO` senza finding e la CI verde la mergia l'agente; altrimenti serve il sì dell'operatore.

## Esito per fetta

- **Pulizia dello stato** (`reports/stato_progetto.md`, richiesta dell'operatore dopo il merge della #452) — FATTA.
  - Tolte tre righe doppie lasciate dai merge automatici di main del 10-12. La #440 compariva due volte, una come aperta e una come mergiata. «Firma #435 … legge «no 3 volte»» stava accanto a «leggeva … Chiusa dalla PR #445». «Notte #423 … test non scritti» stava accanto a «… nella #440».
  - Segnate ✅ MERGIATE il 10-12, con lo SHA del merge preso da `gh pr view`: #442 (8e617466), #445 (5b14b1d7), #446 (d6e348bd), #452 (959060e4), #455 (48457a13).
  - Data dell'ultimo aggiornamento e passo 4 dei prossimi passi aggiornati.
  - Le sezioni non sono state riorganizzate: altre PR aperte toccano lo stesso file (#459 e altre), quindi il diff è tenuto al minimo.
- **Notizia in `reports/bacheca.md`** — FATTA. Il merge automatico di main può duplicare una voce dello stato senza dare conflitto: quando unite lo stato, controllate i doppioni.
- **Riorganizzare lo stato** (spostare le PR mergiate da «PR aperte» a «Su main») — SALTATA: avrebbe fatto confliggere le PR aperte delle altre chat. Si può fare al prossimo riallineamento di M1.
- **Report della #455** (sostituiti da questi): nessuna riserva aperta da riportare; la #455 è già segnata mergiata nello stato.

## Test

Nessuna modifica al codice né ai test.

## Anomalie

- Main è avanzato più volte durante il lavoro sulla #452: quattro merge di PR in un'ora. È anche la causa dei doppioni.

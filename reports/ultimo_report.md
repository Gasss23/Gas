# Ultimo report — 2026-11-30 → 2026-12-02 — R7: riserve BASSE del sottofondo e note della #426

Sotto-chat di M1 (session_01FgYcG4uNEqggobeJsbmE93), ramo `claude/r7-sottofondo-riserve`, PR #431, riallineato a main il 2-12 dopo il merge della PR #426 (R7 fetta 5). Regola della notte (operatore, 29/11): niente attivazioni; il merge lo fa M1 dopo il «mergia» dell'operatore.

## DECISIONI UMANE RICHIESTE

1. Merge della PR #431 (https://github.com/Gasss23/Gas/pull/431): l'operatore ha detto «mergia» (via M1); mergia M1. La #426 è mergiata (2-12); ramo riallineato a main (merge 5b750f67, review #902-MERGE-R7 APPROVATO CON RISERVE, solo documenti).
2. Nessuna attivazione: il piano è acceso di default solo nei compiti in sottofondo; `GAS_SOTTOFONDO_PIANO=0` nel `.env` lo spegne.

## Esito per fetta

- **R7 fetta 5 — piano scritto dal modello (PR #426)**: FATTA e MERGIATA il 2-12 (39bbc0e2).
- **Merge di origin/main (con la #426) nel ramo, 2-12**: FATTA (5b750f67). In `reports/stato_progetto.md` la #426 segnata mergiata e riportati gli ultimi verdetti del bot sulla #426 e quelli sulla #431.
- **Riserve BASSE del sottofondo e note della #426 (PR #431)**: FATTA (5be4d117, 5a3ce194).
  - R7 fetta 4: durata massima al più 30 giorni (R-853R7-1); col timer già partito il turno aspetta il timer invece di uscire (R-853R7-2) e c'è il test della finestra (R-853R7-3); docstring di `_termina_processo` (V-1 bot #402).
  - L'arresto del tetto duro non dipende più dalla rete: timer di sicurezza di 60 s, con una traccia sullo stderr e in gas_debug.log (lo stderr del compito è /dev/null).
  - #426: niente piano con meno del 10% del tetto del forte (bot V-1); stesso massimo del passo in cancello, diario e piano (bot V-2); titolo degli avvisi di 80 caratteri come li vede Telegram (R-892R7-1); U+0338 nel ripiego (R-892R7-2).
  - Revisore: #894-R7 → #897-R7 → #898-R7 APPROVATO CON RISERVE.
- **Riserve BASSE del giro di notte (PR #427)**: FATTA in un'altra PR.
- **R-898R7-2 BASSA (preesistente)**: DEFERITA — fuori dal diff e quasi irraggiungibile, in `reports/stato_progetto.md`.

## Anomalie

- `tests/test_unit_web_browser.py`: 34 rossi in questo container anche su main (bwrap assente): ambiente, non questa fetta.
- Nel gas_debug.log del container sono rimaste 4 righe «avviso del tetto duro appeso» scritte dai test prima della correzione R-897R7-1 (file non versionato, solo in questo container).

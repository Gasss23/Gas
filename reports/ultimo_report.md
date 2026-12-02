# Ultimo report — 2026-11-29/30 — R7 fetta 5: piano scritto dal modello

Sotto-chat di M1 (session_01FgYcG4uNEqggobeJsbmE93), ramo `claude/r7-fetta5-piano`. Regola della notte (operatore, 29/11): lavoro «fantasma», niente merge e niente attivazioni; decide l'operatore al mattino.

## DECISIONI UMANE RICHIESTE

1. Merge della PR #426 (https://github.com/Gasss23/Gas/pull/426): l'operatore ha detto «mergia» (riferito da M1 il 30-11); mergia M1. Ramo riallineato a main due volte (#415–#418 il 30-11, review #899-MERGE-R7; #422, #428, #432–#434, #423, #424 il 2-12, review #901-MERGE-R7), entrambe APPROVATO CON RISERVE (solo documenti, chiuse nei merge).
2. Nessuna attivazione da fare: il piano è acceso di default solo per i compiti in sottofondo; `GAS_SOTTOFONDO_PIANO=0` nel `.env` lo spegne.

## Esito per fetta

- **R7 fetta 5 — piano scritto dal modello**: FATTA (f8df4ea + f0df5f9).
  - Prima del compito in sottofondo il cervello forte scrive un piano da 1 a 6 passi (150 caratteri l'uno) con un turno effimero: solo il forte, nessuno strumento, senza la conversazione salvata. Il piano sta in `.gas_sottofondo/<id>.piano` (0600). Col forte spento niente piano, mai un gratuito.
  - Il modello segna i passi con `segna_passo(passo, esito)`: offerto solo nel processo in sottofondo con un piano, cancello SAFE ad argomenti fissi, nel diario solo numero ed esito.
  - Dopo un crash la ripresa riparte dal primo passo non segnato, col piano e gli esiti nel prompt; il piano salvato non si riscrive.
  - Gli avvisi su Telegram (fine, tetto di tempo, crash, fermato) dicono passi riusciti, non riusciti e non segnati, e restano nei 1000 caratteri misurati come Telegram: prima un avviso con molte emoji poteva essere rifiutato (R-888R7-1 MEDIA, chiusa per tutti gli avvisi del sottofondo).
  - Senza piano tutto come prima. Disegno e limiti: `reports/piano_r7_fetta5.md`.
  - Revisore: #888-R7 APPROVATO CON RISERVE (1 MEDIA) → #890-R7 APPROVATO CON RISERVE → #892-R7 APPROVATO CON RISERVE (aperte R-892R7-1 BASSA preesistente sul titolo dell'avviso, R-892R7-2 COSMETICA: in `reports/stato_progetto.md`).
- **Secondo merge di origin/main (#422, #428, #432–#434, #423, #424) nel ramo, 2-12**: FATTA (9d348907). Conflitti solo nei report, nella bacheca e nella memoria; in `reports/stato_progetto.md` riportate le cosmetiche della verifica esterna #422 e le riserve della #424 rimaste fuori (R-901MR7-1/2).
- **Merge di origin/main (#415–#418) nel ramo**: FATTA (99c38599). Conflitti solo nei report e nella memoria; in `reports/stato_progetto.md` riportate le riserve dell'handoff della #418 e dei verdetti su GitHub delle #417/#418 (tra cui la verifica esterna #418 V-2 MEDIA, prompt dell'esecutore fuori dal perimetro: da decidere prima di attivare F5).
- **Riserve BASSE di R7 fetta 4 bis (giro di notte)**: FATTA in un'altra PR (ramo `claude/r7-notte-riserve`, con il suo report).
- **Riserve BASSE di R7 fetta 4 (sottofondo: join del timer, docstring di `_termina_processo`, test della corsa)**: DEFERITA — stesso file di questa fetta: da fare dopo il merge.

## Anomalie

- `tests/test_unit_web_browser.py`: 34 rossi in questo container anche su main (bwrap assente): ambiente, non questa fetta.

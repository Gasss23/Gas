# Ultimo report — 2026-11-30 → 2026-12-02 — R7: tetto duro del giro di notte indipendente dalla rete

Sotto-chat di M1 (session_01FgYcG4uNEqggobeJsbmE93), ramo `claude/r7-notte-riserve`, PR #427, riallineata a main il 2-12 dopo il merge della #426 e della #431. Regola della notte (operatore, 29/11): niente attivazioni; il merge lo fa M1 dopo il «mergia» dell'operatore.

## DECISIONI UMANE RICHIESTE

1. Merge della PR #427 (https://github.com/Gasss23/Gas/pull/427): l'operatore ha detto «mergia» (via M1); mergia M1. Revisore del codice #896-R7 APPROVATO; merge di main 00b65ea0, review #903-MERGE-R7 APPROVATO CON RISERVE (solo documenti, corrette).

## Esito per fetta

- **Riserve BASSE di R7 fetta 4 bis (giro di notte)**: FATTA (1f75c65 + 501f327).
  - Bot #408 V-2: se l'avviso «INTERROTTO» si appende (DNS), un secondo timer di 60 s ferma lo stesso il processo e lo scrive sullo stderr, senza logging (il lock del log può tenerlo il thread appeso).
  - R-867R7-1: col timer già partito il giro aspetta più del timer di sicurezza: è sempre il timer a chiudere il processo.
  - Bot #408 V-1: docstring del modulo allineata al tetto duro, con i limiti (compiti già finiti non riportati nell'avviso, GIL, ultimo_giro.md); `_termina_giro`: il browser muore col processo.
  - Bot #408 V-3/V-4: test della finestra dopo l'ultimo compito, di os._exit(1), del nome messo dal giro; nome azzerato dopo il ciclo.
  - Revisore: #889-R7 → #891-R7 APPROVATO CON RISERVE → #893-R7 APPROVATO.
- **Note di bot e verifica esterna sulla #427 (secondo giro)**: FATTA (85feb38).
  - Bot V-1 BASSA (doppio guasto): col timer del tetto ancora vivo dopo l'attesa il giro si ferma con una riga sullo stderr col motivo vero («processo fermato a fine giro»), mai un ritorno normale.
  - Bot V-2 COSMETICA: nei test la scrittura è iniettata, niente patch di os.write per tutto il processo.
  - Verifica esterna V-1 BASSA: la costante dei 60 s e la frase della docstring sono provate da un test.
  - Revisore: #895-R7 APPROVATO CON RISERVE → #896-R7 APPROVATO (restano due cosmetiche, in `reports/stato_progetto.md`).
- **R7 fetta 5 e riserve del sottofondo**: in altre PR (#426 e #431), mergiate il 2-12.
- **Merge di origin/main (con la #426 e la #431) nel ramo, 2-12**: FATTA (00b65ea0). In `reports/stato_progetto.md` la #431 segnata mergiata, con gli ultimi verdetti del bot sulla #431 e quelli di bot e verifica esterna sulla testa 21124be8 della #427.

## Anomalie

- Nessuna. Restano solo cosmetiche (tetto del timer troncato a 30 giorni, R-896R7-1/2).

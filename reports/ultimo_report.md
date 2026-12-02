# Ultimo report — 2026-11-30 → 2026-12-02 — Voce: interruzione mentre Gas parla col modello ehi_jarvis_it (fetta 2), riallineata a main

Sotto-chat di M1 (session_01FgYcG4uNEqggobeJsbmE93), ramo `claude/voce-interruzione-italiano`, PR #425. Regola della notte (operatore, 29/11): lavoro «fantasma», niente merge, niente Mac.

## DECISIONI UMANE RICHIESTE

1. Merge della PR #425 (https://github.com/Gasss23/Gas/pull/425): l'operatore ha detto «mergia» (via M1, 30-11); mergia M1 dopo questo riallineamento. Revisore #908-VI APPROVATO; merge di main 3519fc04, review #912-VI APPROVATO CON RISERVE (solo documenti).
2. Soglie dell'interruzione col modello italiano: decide l'operatore dopo la prova sul Mac (proposta in `reports/voce_simulazione_2026-11-23/modello_italiano/interruzione.md`):
   - lasciare 0,8 su 3 (oggi);
   - oppure provare nel `.env` `GAS_ASCOLTO_BLOCCHI_INTERRUZIONE=2` o `1`.

## Esito per fetta

- **Fetta 2 — misura dell'interruzione (R-854-3)**: FATTA (4658cf0a). Simulazione col rilevatore vero e con la regola vera di `_ascolta_mentre_suona`. La griglia e il ciclo vero coincidono su 6 flussi.
  - Con 0,8 su 3 prende 57 chiamate su 360 (16%):
    - nelle pause tra le frasi 27 su 53 (51%, stima alta);
    - sopra la voce di Gas 8 su 207 (4%).
  - Auto-interruzioni:
    - 0 sulle 79 frasi di risposta provate (3 voci × 2 volumi, punteggio massimo 0,015);
    - 34 all'ora nella prova dura, fatta solo di quasi-omofoni: «ehi gianni», «hey jervis», «ehi charlie», «hey jealous».
  - Con 1 blocco: prese 25%, nelle pause 75%, auto-interruzioni nella prova dura 7,7 volte di più.
  - hey_jarvis senza filtro: 1 chiamata presa su 360.
  - Soglie NON cambiate nel codice.
  - Revisore #907-VI APPROVATO CON RISERVE: modello delle pause e campione delle «2 ore», chiusi nello stesso diff. Poi #908-VI APPROVATO, con una nota cosmetica applicata nei riassunti (LEGGIMI, stato).
- **Riallineamento con main (2-12)**: FATTO (3519fc04). Su main erano entrate #415–#418, #422–#424, #426–#428, #431–#434. Conflitti solo nei report e nella memoria del revisore, risolti con la regola 3; il codice è identico a main. Test: 418 passati (ascolto). Revisore #912-VI APPROVATO CON RISERVE: R-912VI-1 BASSA (verdetti di bot e verifica esterna sull'head a119a981 non scritti nel repo; «5 flussi» contro «6») chiusa: verdetti nello stato, il rapporto elenca 6 controlli; R-912VI-2/3 COSMETICHE chiuse (report aggiornati al merge, #427 mergiata nello stato, bacheca della #422 in «Chiuse»).
- **Fetta 1 — riserve BASSE del ripiego**: FATTA in PR #422, mergiata il 30-11 (5c7d741c).
- **Fetta 3 — sha256 del modello nei risultati**: DEFERITA — pronta nello scratchpad, PR a parte.

## Anomalie

- Limiti dichiarati nel rapporto:
  - le voci di Gas sono piper ed espeak, non ElevenLabs;
  - casse e stanza sono simulate;
  - le pause sono un modello: nel client vero il conto riparte a ogni frase e il microfono si legge solo quando parte la frase dopo.
- Le 1034 cartelle temporanee `/tmp/tmp*/.gas_voce` lasciate dalle prime esecuzioni sono state tolte. Lo script ora pulisce da sé.

# Ultimo report — 2026-11-30 — Voce: interruzione mentre Gas parla col modello ehi_jarvis_it (fetta 2 della notte)

Sotto-chat di M1 (session_01FgYcG4uNEqggobeJsbmE93), ramo `claude/voce-interruzione-italiano`, PR #425. Regola della notte (operatore, 29/11): lavoro «fantasma», niente merge, niente Mac.

## DECISIONI UMANE RICHIESTE

1. Merge della PR #425 (https://github.com/Gasss23/Gas/pull/425): decide l'operatore. La PR è solo documentazione. Revisore #908-VI APPROVATO.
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
- **Fetta 1 — riserve BASSE del ripiego**: FATTA in PR #422 (verde). Giro sulle note BASSE di bot e verifica esterna in arrivo.
- **Fetta 3 — sha256 del modello nei risultati**: DEFERITA — pronta nello scratchpad, PR a parte.

## Anomalie

- Limiti dichiarati nel rapporto:
  - le voci di Gas sono piper ed espeak, non ElevenLabs;
  - casse e stanza sono simulate;
  - le pause sono un modello: nel client vero il conto riparte a ogni frase e il microfono si legge solo quando parte la frase dopo.
- Le 1034 cartelle temporanee `/tmp/tmp*/.gas_voce` lasciate dalle prime esecuzioni sono state tolte. Lo script ora pulisce da sé.

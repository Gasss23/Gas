# Ultimo report — 2026-11-30 — Voce, modello italiano: riserve BASSE del ripiego (fetta 1) e note BASSE di bot e verifica esterna

Sotto-chat di M1 (session_01FgYcG4uNEqggobeJsbmE93), ramo `claude/voce-ripiego-modello`, PR #422. Regola della notte (operatore, 29/11): niente merge, niente Mac. Il lavoro si è fermato alle 00:53 UTC per il limite d'uso ed è ripreso nel pomeriggio del 30/11 su indicazione di M1.

## DECISIONI UMANE RICHIESTE

0. L'operatore ha già detto «mergia» (30/11, via M1): il merge lo fa M1. La PR è riallineata con main dopo le #415–#418.
1. Merge della PR #422 (https://github.com/Gasss23/Gas/pull/422): lo decide l'operatore. La PR tocca `scripts/voce/`, quindi il bot dà «neutral». Revisore #893-VI APPROVATO CON RISERVE, con sole note cosmetiche.
2. Dopo il merge, sul Mac: `bash scripts/voce/installa.sh`. Aggiunge `GAS_ASCOLTO_SOGLIA_PER=ehi_jarvis_it` se il `.env` ha il blocco del 25-29/11 intatto. awk e grep di macOS non sono provati qui.

## Esito per fetta

- **Fetta 1 — riserve BASSE del ripiego (a–d)**: FATTA (351d912b). Revisore #888-VI e #889-VI APPROVATO CON RISERVE, poi #890-VI APPROVATO. Cosa chiude:
  - R-ve407-3: il nome chiesto nel log esce con %r e al massimo 60 caratteri.
  - R-405-1: la marca `GAS_ASCOLTO_SOGLIA_PER` fa valere la 0.5 solo con ehi_jarvis_it; col ripiego si torna a 0,7.
  - V-1 bot su f66ab867: col ripiego vale il filtro della voce di hey_jarvis.
  - R-867-1: se il modello non si carica, si ripiega invece di uscire con 1.
- **Note BASSE di bot e verifica esterna sulla #422**: FATTA (e134e0d4). Revisore #891-VI, #892-VI, #893-VI APPROVATO CON RISERVE (dal terzo giro solo cosmetiche).
  - bot V-1: taratura e LEGGIMI ricordano la marca.
  - ve V-1: per un refuso nella marca l'avviso dice cosa scrivere. Mai nel ripiego, e mai se la marca nomina un modello che esiste: un consiglio così farebbe applicare la 0,5 a hey_jarvis.
  - ve V-2: una soglia non numerica non dà più l'avviso fuorviante.
  - 418 test passati (erano 395 prima della fetta 1).
- **Riallineamento con main (PR #415–#418 mergiate)**: FATTO (8fdbb34e). Conflitti solo nei report e nella memoria del revisore, risolti con la regola 3: codice = main + #422. Test dopo il merge: 626 passati (ascolto, esecutore, cassetta); il revisore ne ha lanciati 949 (anche server voce e telegram voce). Revisore #894-VI APPROVATO CON RISERVE: R-894VI-1 BASSA (riavvio del bot Telegram dopo le #415–#418 non scritto) chiusa con una riga in stato_progetto.
- **Fetta 2 — misura dell'interruzione**: FATTA in PR #425 (verde), fuori da questo ramo.
- **Fetta 3 — sha256 del modello nei risultati**: DEFERITA — PR a parte, dopo questa.

## Anomalie

- Aperte COSMETICHE:
  - N-893VI-1: il LEGGIMI non dice che nel ripiego il consiglio per il refuso manca;
  - N-893VI-2: mancano due test (`.gas_voce` non attraversabile; GAS_ASCOLTO_MODELLO sporco con un refuso nella marca). Il codice è provato dalle sonde del revisore;
  - N-890VI-1: marca e commento tolti insieme → la marca torna al rilancio di installa.sh;
  - log «0.5 più facile del predefinito» col modello italiano (c'era già prima);
  - caso limite: `.gas_voce/modelli/hey_jarvis.onnx` rotto.
- Il limite d'uso ha interrotto un giro del revisore (#893 rifatto da capo, senza effetti sul repo).

# Ultimo report — 2026-11-30 — Voce, modello italiano: riserve BASSE del ripiego (fetta 1 della notte)

Sotto-chat di M1 (session_01FgYcG4uNEqggobeJsbmE93), ramo `claude/voce-ripiego-modello`, PR #422. Regola della notte (operatore, 29/11): lavoro «fantasma», niente merge, niente Mac.

## DECISIONI UMANE RICHIESTE

1. Merge della PR #422 (https://github.com/Gasss23/Gas/pull/422): decide l'operatore domattina (regola della notte). Revisore #890-VI APPROVATO.
2. Dopo il merge, sul Mac: `bash scripts/voce/installa.sh`. Se il `.env` ha il blocco del modello italiano scritto il 25-29/11, aggiunge `GAS_ASCOLTO_SOGLIA_PER=ehi_jarvis_it`. Sul Mac vanno provati anche awk e grep di macOS.

## Esito per fetta

- **Fetta 1 — riserve BASSE del ripiego (a–d)**: FATTA (351d912).
  - a. R-ve407-3 / V-1 bot su f8f1f66b: nel log «ascolto pronto» il nome chiesto esce con %r e al massimo 60 caratteri.
  - b. R-405-1 / V-1 bot su 05df3ae7: c'è una marca nuova, `GAS_ASCOLTO_SOGLIA_PER`, che `installa.sh` scrive accanto alla soglia 0.5.
    - Con la marca, la 0.5 vale solo se è in uso ehi_jarvis_it. Col ripiego, o tornando a mano a hey_jarvis, vale 0,7.
    - Una soglia senza marca è scelta a mano e vale con ogni modello.
    - È una variabile e non un commento: i commenti li toglie il caricamento del `.env`, e servirebbe un secondo lettore con regole sue.
    - Migrazione: un `.env` del 25-29/11 riceve la marca al rilancio di `installa.sh`, ma solo se il blocco vecchio è intatto. Una volta sola: una marca tolta a mano non torna.
  - c. V-1 bot su f66ab867: col ripiego, verifica della voce, fasi e soglia si calcolano su hey_jarvis. Prima si calcolavano sul nome chiesto e il filtro dell'operatore si spegneva.
  - d. R-867-1: se openWakeWord non carica un modello (modello pronto non scaricato, file rotto), si ripiega su hey_jarvis invece di uscire con 1. Resta fail-safe §9.
  - Prove: 409 test passati (erano 395). Con openWakeWord vero:
    - «alexa» non scaricato → ripiego;
    - `.onnx` rotto → ripiego e soglia 0,7;
    - file buono → soglia 0,5;
    - file mancante → ripiego e soglia 0,7.
  - Revisore: #888-VI e #889-VI APPROVATO CON RISERVE, con le riserve corrette nello stesso diff; poi #890-VI APPROVATO.
- **Fetta 2 — misura dell'interruzione con ehi_jarvis_it (R-854-3)**: DEFERITA — misura fatta nello scratchpad, va nella sua PR.
- **Fetta 3 — sha256 del modello nei risultati (V-3 2ª verifica esterna #405)**: DEFERITA — in corso, PR a parte.

## Anomalie

- Riserve aperte di questa fetta:
  - N-890VI-1 COSMETICA: chi toglie la marca e anche il commento sopra la ritrova al rilancio di `installa.sh`;
  - caso limite dichiarato: un `.gas_voce/modelli/hey_jarvis.onnx` fidato ma rotto non ripiega;
  - col modello italiano il log di avvio avvisa ancora «GAS_ASCOLTO_SOGLIA=0.5 più facile del predefinito». Era già così, COSMETICA.
- Non verificati qui: awk/grep BSD e bash 3.2 di macOS, e il `.env` vero del Mac.

# Ultimo report — 2026-12-24 — Affidabilità dell'ascolto, fette (a) e (c)

## DECISIONI UMANE RICHIESTE

1. Merge di questa PR: l'operatore la guarda prima del merge (richiesta di M1, 24-12).
2. Configurazione proposta per il `.env` del Mac (fetta (b), la applica M1): vedi sotto.
3. Dopo il merge, sul Mac: `git pull` in `~/Gas`, riavvio di `com.gas.ascolto`, poi la scorciatoia del tasto in Comandi rapidi.

## Esito

- **(a) Richiesta persa dopo la parola: il log dice sempre perché**: `FATTA`. Righe nuove nel log dell'ascolto, solo numeri: «richiesta persa dopo la parola: nessuna voce entro 5 s: … s ascoltati, di cui … s di silenzio assoluto, N blocchi sopra la soglia ma mai 3 di fila, volume max X× la soglia», lo stesso dopo un'interruzione, e «conversazione chiusa: tetto dei turni (GAS_VOICE_MAX_TURNI=…)» / «nessuna voce nella finestra».
- **(a) Causa probabile del caso del 24-12 00:56**: `FATTA come ipotesi`. Il microfono che dà solo zeri (gli avvisi «silenzio assoluto») non consuma più l'attesa della voce (tetto 5 s in più, poi «microfono muto»). I nuovi log diranno se era questo o una voce sotto la soglia.
- **(c) Tasto per parlare senza la parola**: `FATTA`. `launchctl kill SIGUSR1 gui/$(id -u)/com.gas.ascolto` apre una conversazione come se «Hey Jarvis» fosse stato detto; da legare a una scorciatoia di tastiera con Comandi rapidi.
- **(b) Configurazione**: `PROPOSTA` (sotto). **(d) Trascrizioni nel log**: in una PR a parte (`claude/voce-trascrizioni-locali`).

## Proposta per il `.env` del Mac (fetta (b))

- `GAS_ASCOLTO_SOGLIA_VERIFICA=0.45` (oggi 0,6 di default): le «quasi sentite» vere stanno a 0,33-0,57; la verifica della voce dell'operatore resta il secondo filtro. Dopo 1-2 giorni, con `diagnosi_ascolto.py`, eventualmente 0,40.
- `GAS_VOICE_MAX_TURNI=3` (oggi 1): conversazione di 3 turni senza ripetere la parola; restano i filtri del seguito (niente strumenti, «non per me», 15 s).
- Modello italiano `ehi_jarvis_it`: NON ancora. Ha bisogno di una sua verifica della voce (`scripts/voce/registra_voce.py` con `GAS_ASCOLTO_MODELLO=ehi_jarvis_it`); senza, la verifica si spegne e la TV attiverebbe di più. Passo successivo, da provare in A/B.

Review: #1059-S APPROVATO CON RISERVE (R-1059S-1/2 corrette), #1060-S APPROVATO; #1062-S APPROVATO CON RISERVE (R-1062S-1 MEDIA: stallo del gestore del segnale, corretta; R-1062S-2/3/4 corrette o dichiarate), #1063-S APPROVATO.

Test: tests/test_unit_voce_ascolto.py 451 passed (prima 438).

## Anomalie

- Non provato sul Mac (microfono, launchd, Comandi rapidi): i log nuovi servono proprio a misurarlo.

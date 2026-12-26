# Ultimo report — 2026-12-24 — Affidabilità dell'ascolto, fette (a) e (c)

## DECISIONI UMANE RICHIESTE

1. Merge di questa PR: l'operatore la guarda prima del merge (richiesta di M1, 24-12).
2. `.env` del Mac (fetta (b)): proposta corretta qui sotto. NON abbassare la soglia per primo; `GAS_VOICE_MAX_TURNI=3` lo decide l'operatore.
3. Dopo il merge, sul Mac: `git pull` in `~/Gas`, riavvio di `com.gas.ascolto`, poi la scorciatoia del tasto in Comandi rapidi.

## Esito

- **(a) Richiesta persa dopo la parola: il log dice sempre perché**: `FATTA`. Righe nuove nel log dell'ascolto, solo numeri: «richiesta persa dopo la parola: nessuna voce entro 5 s: … s ascoltati, di cui … s di silenzio assoluto, N blocchi sopra la soglia ma mai 3 di fila, volume max X× la soglia», lo stesso dopo un'interruzione, e «conversazione chiusa: tetto dei turni (GAS_VOICE_MAX_TURNI=…)» / «nessuna voce nella finestra».
- **(a) Causa probabile del caso del 24-12 00:56**: `FATTA come ipotesi`. Il microfono che dà solo zeri (gli avvisi «silenzio assoluto») non consuma più l'attesa della voce (tetto 5 s in più, poi «microfono muto»). I nuovi log diranno se era questo o una voce sotto la soglia.
- **(c) Tasto per parlare senza la parola**: `FATTA`. `launchctl kill SIGUSR1 gui/$(id -u)/com.gas.ascolto` apre una conversazione come se «Hey Jarvis» fosse stato detto; da legare a una scorciatoia di tastiera con Comandi rapidi.
- **(b) Configurazione**: `PROPOSTA` (sotto). **(d) Trascrizioni nel log**: in una PR a parte (`claude/voce-trascrizioni-locali`).

## Proposta per il `.env` del Mac (fetta (b)), corretta dopo la verifica esterna (V-1 MEDIA)

Misure del progetto (`reports/voce_simulazione_2026-11-23/risultati/sweep5.txt`, 4 fasi, verifica della voce attiva): soglia 0,6 → 1,3 falsi all'ora col parlato e 4,7 con la TV; 0,5 → 6,6 e 8,7. Abbassare la soglia allenta proprio il filtro della voce (e, se `GAS_ASCOLTO_SOGLIA_INTERRUZIONE` non è nel `.env`, anche la soglia per interrompere Gas).

1. **Per prima cosa, nessuna soglia più bassa**: le «quasi sentite» vere a 0,33-0,57 fanno pensare (interpretazione, non provata) che il filtro non riconosca bene la voce dell'operatore nella stanza vera. Rifare la registrazione della verifica nella stanza e col microfono di tutti i giorni, con l'ascolto in pausa:

```
cd ~/Gas && bash scripts/voce/pausa.sh
```

```
cd ~/Gas && source .venv/bin/activate && python3 scripts/voce/registra_voce.py
```

```
cd ~/Gas && bash scripts/voce/riprendi.sh
```

   Poi `diagnosi_ascolto.py` dopo un giorno.
2. **Intanto c'è il tasto** (fetta (c)): non dipende dalle soglie; funziona solo mentre Gas aspetta la parola; da provare sul Mac prima di contarci. Attenzione: col tasto non c'è la verifica della voce, quindi dopo la pressione qualunque voce nella stanza va al server.
3. **Solo se dopo la nuova registrazione serve ancora**: `GAS_ASCOLTO_SOGLIA_VERIFICA=0.5` per una prova di un giorno, con `GAS_ASCOLTO_SOGLIA_INTERRUZIONE=0.6` scritto esplicitamente, una variabile per volta, accettando più attivazioni false (misura: 6,6/8,7 all'ora).
4. **`GAS_VOICE_MAX_TURNI=3` è una decisione dell'operatore**: riaccende i seguiti spenti il 10-11 per le risposte non richieste; l'audio della stanza torna al server e alla trascrizione di Groq (i filtri del seguito restano: niente strumenti, «non per me», 15 s).
5. Modello italiano `ehi_jarvis_it`: solo dopo averne addestrato una verifica della voce sua.

Review: #1066-S APPROVATO e #1067-S APPROVATO CON RISERVE (R-1067S-1 BASSA: l'ordine «tasto prima di tutto» in main non ha un test) per le note del bot e della verifica esterna su #555. #1059-S APPROVATO CON RISERVE (R-1059S-1/2 corrette), #1060-S APPROVATO; #1062-S APPROVATO CON RISERVE (R-1062S-1 MEDIA: stallo del gestore del segnale, corretta; R-1062S-2/3/4 corrette o dichiarate), #1063-S APPROVATO.

Note del bot e della verifica esterna su d1b02482 chiuse in 6234332a (review #1069-S APPROVATO): tasto scartato scritto nel log, test dell'ordine del tasto in main (chiude R-1067S-1), test del microfono che finisce.

Test: tests/test_unit_voce_ascolto.py 459 passed (prima 438).

## Anomalie

- Non provato sul Mac (microfono, launchd, Comandi rapidi): i log nuovi servono proprio a misurarlo.

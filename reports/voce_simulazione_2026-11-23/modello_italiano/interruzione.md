# Interruzione mentre Gas parla, col modello `ehi_jarvis_it` (R-854-3) — 29-30/11/2026

**Esito in breve**: con le regolazioni di oggi (0,8 su 3 blocchi) il modello italiano interrompe Gas nel 16% delle prove (51% quando la chiamata cade in una pausa tra le frasi, 4% quando cade sopra la voce di Gas). Gas non si è mai interrotto da solo nelle risposte normali provate: il punteggio massimo è 0,015. Si interrompe da solo se pronuncia certi quasi-omofoni come «ehi gianni», «hey jervis» o «ehi charlie». Per confronto, hey_jarvis senza filtro non si fa quasi mai interrompere dall'operatore: 1 chiamata presa su 360. **Nessuna soglia cambiata nel codice**: la scelta tra più prese e più rischio la fa l'operatore, dopo la prova sul Mac (in fondo).

## Come è fatta (`script/interruzione.py`, rifacibile)
- **Rilevatore vero**: `rilevatore_openwakeword` di `clients/voice/ascolto.py`, copia di main (4c6b658), 1 fase, senza filtro della voce. Il modello italiano si carica dal file in `.gas_voce/modelli/` come sul Mac, cioè passando da `modello_della_parola`.
- **Regola vera**: per ogni soglia e numero di blocchi, la griglia conta le interruzioni come `Ascolto._ascolta_mentre_suona`, cioè N blocchi di fila sopra soglia. Ho controllato su 6 flussi che la griglia e il ciclo vero, col rilevatore vero, diano gli stessi scatti negli stessi blocchi (`python interruzione.py vero …`):
  - ehi_jarvis_it 0,8 su 3: 11 = 11, 11 = 11, 0 = 0;
  - hey_jarvis 0,5 su 1: 3 = 3, 3 = 3;
  - ehi_jarvis_it 0,8 su 3 con lo script finale, prova dura (quasi_piper_paola_0dB): 9 = 9.

  Il revisore ne ha rifatti altri 4 (#907-VI: 8 = 8 e 13 = 13; #908-VI: 8 = 8 e 1 = 1). L'audio non è in git: dal repo si rifà la griglia dalle tracce solo rigenerando i flussi (vedi «Rifarlo»).
- **La voce di Gas dalle casse**:
  - le voci: piper it_IT riccardo e paola, neurali, al posto di ElevenLabs che qui non c'è, ed espeak it+m1 come nella simulazione del 23/11;
  - le casse: filtro 180–7000 Hz di un portatile e riverbero della stanza (RT60 0,4 s);
  - il volume al microfono: 0 dB, cioè forte come l'operatore vicino, oppure −6 dB.
- **Cosa dice Gas**: 35 risposte tipiche (orari, mail, appuntamenti, clienti; mai «jarvis», perché con la parola nel testo l'interruzione è già spenta) più le frasi della simulazione del 23/11. Le frasi hanno pause di 0,3–0,8 s, come le risposte a pezzi.
- **Flussi**:
  - **Gas da solo**: 6 flussi da 20 minuti (3 voci × 2 volumi), 2 ore in tutto;
  - **Prova dura**: 6 flussi da 10 minuti di Gas che dice SOLO quasi-omofoni («ehi gianni», «hey jasmine», «ehi charlie», «hey travis»…), 1 ora in tutto;
  - **Chiamate mentre Gas parla**: 360 «ehi jarvis» dell'operatore simulato (espeak it+m3, mai usato in addestramento; 85% «ehi jarvis», 15% «hey jarvis»), un terzo vicino, un terzo a −6 dB e un terzo a −12 dB, dette 2–5 s dopo l'inizio di 8 s di Gas che parla. Per ogni chiamata si misura quanta voce di Gas c'è sotto:
    - «pausa»: meno del 20% (53 chiamate);
    - «a metà»: 100 chiamate;
    - «sopra»: più dell'80% (207 chiamate).
- **Presa**: l'interruzione scatta tra 0,1 s prima dell'inizio della chiamata e 1,2 s dopo la sua fine, come in `script/interr_f4.py` del 23/11.
- **Ambiente**: openwakeword 0.6.0, onnxruntime 1.32.0, piper-tts 1.8.0, espeak-ng 1.51, numpy 2.4.6, scipy 1.17.1.
- **sha256 dei modelli valutati**, salvato in ogni traccia e in `ris/interruzione.json`:
  - ehi_jarvis_it: `88430a5524b7f60c721d5f4beb1ccdefbd07c1155211aa3064b39b2cefa79a86`, lo stesso di `clients/voice/modelli/LEGGIMI.md`;
  - hey_jarvis_v0.1: `94a13cfe60075b132f6a472e7e462e8123ee70861bc3fb58434a73712ee0d2cb`.

## Numeri (`ris/interruzione.json`)
Prese: chiamate che interrompono Gas, su 360. Auto: interruzioni con la voce di Gas da sola, all'ora.

| modello, soglia su blocchi | prese tutte | in pausa | a metà | sopra la voce | auto/ora, risposte normali (2 h) | auto/ora, prova dura (1 h) |
|---|---|---|---|---|---|---|
| **ehi_jarvis_it 0,8 su 3 (oggi)** | **57 (16%)** | 27/53 (51%) | 22/100 | 8/207 (4%) | **0** | 34 |
| ehi_jarvis_it 0,8 su 2 | 73 (20%) | 33/53 (62%) | 30/100 | 10/207 (5%) | 0 | 86 |
| ehi_jarvis_it 0,8 su 1 | 89 (25%) | 40/53 (75%) | 35/100 | 14/207 (7%) | 0 | 263 |
| ehi_jarvis_it 0,5 su 1 | 98 (27%) | 41/53 (77%) | 38/100 | 19/207 (9%) | 0 | 322 |
| hey_jarvis 0,8 su 3 (oggi, senza filtro) | 1 (0%) | 0/53 | 0/100 | 1/207 | 0,5 | 40 |
| hey_jarvis 0,5 su 1 | 13 (4%) | 2/53 | 10/100 | 1/207 | 2,0 | 353 |

- Con ehi_jarvis_it, su 2 ore di risposte normali, il punteggio massimo è 0,015: c'è molto margine sotto ogni soglia. hey_jarvis arriva a 0,99 sulla voce piper riccardo e scatta 1 volta in 20 minuti.
- **Distanza dell'operatore**, a 0,8 su 3. Con Gas a −6 dB: vicino 17/60, −6 dB 14/60, −12 dB 2/60. Con Gas a 0 dB: 10/60, 7/60, 7/60.
- **Soglia contro blocchi**: la soglia cambia poco, perché i punteggi stanno vicino a 0 o a 1. Contano i blocchi di fila: passare da 3 a 1 dà +9 punti di prese (+24 nelle pause) e moltiplica per 7,7 le auto-interruzioni nella prova dura.
- **Quali frasi fanno interrompere Gas da solo** (`ris/interruzione_frasi.json`). Ogni frase è detta 18 volte: 3 voci × 2 volumi × 3 velocità. A 0,8, ehi_jarvis_it:

  | frase | almeno 1 blocco | almeno 3 blocchi di fila |
  |---|---|---|
  | «ehi gianni» | 12 | 7 |
  | «hey jervis» | 7 | 4 |
  | «ehi charlie» | 5 | 2 |
  | «hey jealous» | 4 | 2 |
  | «hey jasmine» | 8 | 0 |
  | «hey chavez» | 5 | 0 |
  | «ehi gianni è arrivato» | 2 | 0 |

  Tutte le altre frasi provate danno 0: «ehi marco…», «ehi giorgio», «ehi gervasio», «hey travis», «ehi, già fatto», «harvey…», «giàrdino». hey_jarvis è peggiore su «hey chavez», 8 volte su 18 per 3 blocchi.
- **Sopra la voce di Gas l'interruzione quasi non funziona**, con qualunque modello e soglia: al massimo il 9%. Il microfono sente Gas e la chiamata insieme, e senza cancellazione dell'eco il rilevatore non separa le due voci. Funziona nelle pause tra le frasi. È lo stesso limite trovato il 23/11 per hey_jarvis col filtro (0 su 180).

## Proposta (decide l'operatore; codice NON cambiato)
1. **Lasciare 0,8 su 3 come oggi.** Con le risposte normali non si interrompe mai da solo, e la metà delle chiamate dette in una pausa passa.
2. **Da provare sul Mac, se l'interruzione risponde poco**: `GAS_ASCOLTO_BLOCCHI_INTERRUZIONE=2` nel `.env`, oppure 1 per il massimo delle prese. In simulazione le prese nelle pause passano dal 51% al 62% (con 2) o al 75% (con 1), sempre con zero auto-interruzioni sulle risposte normali. Il rischio sono le frasi del tipo «ehi gianni» dette da Gas. Se Gas si ferma da solo, togliere la riga. Il log di avvio avvisa che il .env rende l'interruzione più facile del predefinito.
3. **Idea per una fetta futura, non fatta**: allargare `PAROLA_NEL_TESTO`, che spegne l'interruzione quando la risposta contiene la parola, a «ehi/hey + un nome che comincia per gi-, j-, ch-», cioè le frasi che qui fanno scattare il modello. Così 1 blocco sarebbe più sicuro con le frasi provate (28 quasi-omofoni: altri possono esserci).
4. **Per interrompere sopra la voce** non basta una soglia: servirebbe la cancellazione dell'eco del Mac (voice processing di macOS) o abbassare il volume di Gas mentre ascolta. È un lavoro più grande.

## Limiti
- La voce di Gas non è ElevenLabs: sono due voci piper e una espeak. Le casse, la stanza e il microfono sono simulati. La prova vera è sul Mac: l'operatore dice «ehi Jarvis» mentre Gas parla, nelle pause e sopra la voce, e si guarda se Gas si ferma da solo durante risposte lunghe.
- L'operatore simulato è una voce espeak: contano le differenze tra le regolazioni, non i valori assoluti.
- La paola di piper ed espeak it+m1 sono tra le voci usate nei positivi dell'addestramento. Come voci di Gas potrebbero essere un caso sfavorevole, ma nella prova dura paola fa come riccardo, che è tenuta fuori: paola 42–54 all'ora, riccardo 48, espeak 6.
- **Le pause sono un modello, non una misura** (R-907VI-1). In simulazione:
  - le pause tra le frasi durano 0,3–0,8 s;
  - il microfono si legge di continuo;
  - il conto dei blocchi di fila non si azzera tra una frase e l'altra.

  Nel client vero il conto riparte da zero a ogni frase (`_ascolta_mentre_suona`). Fra una frase e l'altra il microfono si legge solo quando parte la frase dopo: l'audio aspetta nel buffer di sounddevice, che può traboccare se il server tarda. Una chiamata a cavallo di due frasi può quindi perdere blocchi del conto, e con 3 blocchi di fila pesa di più che con 1. Il 51% «nelle pause» va preso come una stima alta. La prova sul Mac deve comprendere chiamate dette proprio tra due frasi.
- **Le «2 ore» sono un campione, non un tasso** (R-907VI-2). Sono 79 frasi diverse (35 risposte più le frasi della simulazione del 23/11) ripetute con 3 voci e 2 volumi. Lo «0 all'ora» vale per queste frasi. La prova più forte è il margine: punteggio massimo 0,015 contro soglie da 0,5 in su.
- La prova dura è fatta solo di quasi-omofoni: le «auto/ora» lì sono un caso estremo, non una stima delle risposte vere.
- Non misurato: l'interruzione col filtro della voce, perché col modello italiano il filtro è spento; la CPU sul Mac.

## Rifarlo
In un venv con openwakeword 0.6.0, onnxruntime, piper-tts, scipy, numpy, più espeak-ng e ffmpeg nel sistema. Le voci si scaricano da Hugging Face:
- `rhasspy/piper-voices`, it_IT-riccardo-x_low;
- `rhasspy/piper-voices`, it_IT-paola-medium (vedi `script/scarica.sh`).

Poi, dalla cartella `script/` di una copia del repo:

```
python interruzione.py genera <cartella_piper> <uscita>
python interruzione.py genera_quasi <cartella_piper> <uscita>
python interruzione.py tracce <copia_del_repo> <uscita> ehi_jarvis_it
python interruzione.py tracce <copia_del_repo> <uscita> hey_jarvis
python interruzione.py griglia <uscita> ../ris/interruzione.json
python interruzione.py frasi <cartella_piper> <copia_del_repo> ../ris/interruzione_frasi.json
python interruzione.py vero <copia_del_repo> <uscita> ehi_jarvis_it 0.8 3 sopra_piper_riccardo_0dB
```

L'audio generato resta fuori da git.

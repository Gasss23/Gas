# Legame fra `ehi_jarvis_it.onnx` e le griglie (V-3 della 2ª verifica esterna #405) — 30/11/2026

**Esito**: il file consegnato `clients/voice/modelli/ehi_jarvis_it.onnx` (sha256 `88430a5524b7f60c721d5f4beb1ccdefbd07c1155211aa3064b39b2cefa79a86`) rifà identiche, voce per voce, le griglie pubblicate il 24/11 per il tag `v7_d128_nomi_neg384` sui flussi A e H. Rifà identica anche la riga di v7 della validazione. Da oggi `valuta.py` salva lo sha256 del file valutato in tracce, griglie e validazione. Il legame vale per A, H e la validazione: il resto è sotto, in «Non rifatto».

## Cosa si è rifatto (`script/valuta.py`, rilevatore vero di una copia di main 4c6b658)
1. **Validazione** su `validation_set_features` (10,7 ore di audio generico; sono caratteristiche già pronte, quindi il calcolo è deterministico). Risultato in `validazione_sha256.txt`:
   - ehi_jarvis_it: 0 falsi all'ora a ogni soglia, come la riga di v7 in `validazione_v6_v7.txt`; v6 invece dava 0,84–0,37. Zero eventi in 10,7 ore non provano che non ce ne siano: al 95% il tasso vero sta sotto circa 0,28 all'ora (regola del 3: 3 / 10,7);
   - hey_jarvis: 3,93 / 1,68 / 0,47 / 0,56 / 0,47 / 0,47 / 0,37, identici a `ris_validazione_heyjarvis.txt`.
2. **Flussi rigenerati con gli script e i semi fissi**:
   - A_chiamate: simulazione del 23/11, `script/gen_flussi.py chiamate`, 30,6 minuti, 120 chiamate;
   - H_parlato_vero: MLS test, `mls.py` + `flussi_nuovi.parlato_vero`, 340,4 minuti.
3. **Tracce e griglia** col file consegnato, 1 fase, soglie da 0,3 a 0,9 → `griglia_ehi_jarvis_it_A_H_f1.json`, con dentro lo sha256.
4. **Confronto** con `python valuta.py confronta`:

   | griglie pubblicate | voci uguali | voci diverse |
   |---|---|---|
   | v7 (`griglia_v7_d128_nomi_neg384_f1.json` + `_H_f1.json`) | **14** | 0 |
   | v6 (`griglia_v6_d128_nomi_f1.json` + `_H_f1.json`), controllo | 0 | 14 |

   Le 14 voci sono 2 flussi × 7 soglie. «Uguale» vuol dire: chiamate prese per distanza, falsi, ore e latenza mediana. Le 7 voci di H sono numeri piccoli (2-3 falsi) e da sole distinguono poco. La prova forte sono le 7 latenze mediane di A, uguali entro 1e-9.

Il controllo con v6 mostra che il confronto distingue un modello dall'altro. Quindi i numeri di A e H pubblicati per v7, cioè quelli di `clients/voice/modelli/LEGGIMI.md` per ehi_jarvis_it a 0,5 (A 100/100/87/47%, H 0,35 falsi all'ora), sono di questo file.

Dopo il merge della #422, che cambia `clients/voice/ascolto.py` ma non le parti usate qui, il revisore #913-VI ha rifatto la griglia col rilevatore di main 6dd714da: identica byte per byte, sempre 14 su 14 con v7.

Tracce e flussi non sono nel repo: dal repo si rifà subito solo il confronto delle griglie (`confronta`); per rifare A e H servono i dati (MLS) e gli script di generazione, come in «Rifarlo».

## Non rifatto
- `ris/quasi_v7.txt`, cioè i quasi-omofoni detti da voci tenute fuori. Da lì vengono «ehi, chi è jarvis» 50% contro 12% di `clients/voice/modelli/LEGGIMI.md` e la tabella dei quasi-omofoni del LEGGIMI: servono voci piper e libritts che qui non c'erano.
- Flussi B, C, D (simulazione del 23/11) e G (voci nuove: servono altre voci piper, libritts, vctk, l2arctic, sharvard). Il legame con quei numeri passa dallo stesso tag v7 e dallo stesso addestramento, ma non è riprovato qui.
- Le griglie a 4 fasi.

## Cosa cambia negli script
- `valuta.py tracce`: un modello nostro (`<percorso>.onnx`) ora si carica come sul Mac. Si copia in `.gas_voce/modelli` di una radice temporanea, si chiama per nome e si controlla che l'ascolto usi quel file. Così la valutazione non finisce in silenzio su hey_jarvis. **Prima della correzione** i percorsi non passavano più: dalla #407 `modello_della_parola` li rifiuta e ripiega su hey_jarvis, quindi `valuta.py tracce … modelli/ehi_jarvis_it.onnx` rifatto con main avrebbe misurato hey_jarvis.
- Lo sha256 del file valutato va:
  - in ogni traccia (`.npz`);
  - nella griglia (`"sha256"`), che si ferma se sotto lo stesso tag ci sono tracce di file diversi;
  - in ogni riga della validazione;
  - nel titolo di ogni modello di `quasi_prova.py`.
- `valuta.py confronta`: confronta una griglia nuova con quelle già pubblicate.

## Rifarlo
```
python valuta.py validazione <dati> hey_jarvis <repo>/clients/voice/modelli/ehi_jarvis_it.onnx
python mls.py <dati>/mls_test.npy 100000 <dati>/mls/test-00000-of-00001.parquet
python -c "from pathlib import Path; import flussi_nuovi as F; F.parlato_vero(Path('<dati>'), Path('<flussi>'), 5.3)"
(cd ../../script && python gen_flussi.py chiamate && cp flussi/A_chiamate.* <flussi>/)
python valuta.py tracce <repo> <flussi> <tracce> <repo>/clients/voice/modelli/ehi_jarvis_it.onnx 1 A_chiamate H_parlato_vero
python valuta.py griglia <repo> <flussi> <tracce> ehi_jarvis_it 1 0.3,0.4,0.5,0.6,0.7,0.8,0.9 A_chiamate H_parlato_vero > nuova.json
python valuta.py confronta nuova.json ../ris/griglia_v7_d128_nomi_neg384_f1.json ../ris/griglia_v7_d128_nomi_neg384_H_f1.json
```

Ambiente: openwakeword 0.6.0, onnxruntime 1.32.0, espeak-ng 1.51, ffmpeg di Ubuntu.

Le tracce (`.npz`) rifatte non sono identiche byte per byte: openWakeWord riempie il suo buffer iniziale con valori casuali. Nella prova del revisore #909-VI i primi blocchi (5-14) cambiavano di valori dell'ordine di 1e-4 (6e-5 e 7,7e-5 in due prove), senza che nessuna soglia scattasse diversamente. Il legame quindi si prova sulle griglie (`confronta`), non confrontando i punteggi grezzi. `script/gen_flussi.py` vuole una copia del repo in `../sim`, come spiega il LEGGIMI della simulazione del 23/11.

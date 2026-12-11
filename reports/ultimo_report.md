# Ultimo report — R6: regole fisse dell'operatore, struttura vuota (10 dicembre 2026)

Sotto-chat di M1, ramo `claude/r6-regole-fisse`, PR #449. Compito: la voce ⏳ «Regole fisse» di `reports/roadmap.md` §R6 (chi non contattare, tono, canali, cosa vendi). Solo la struttura vuota e un file d'esempio; i contenuti li scrive l'operatore.

## DECISIONI UMANE RICHIESTE

1. Merge della PR #449 (la fa M1 secondo la regola di merge).
2. Scrivere le regole: sul computer di Gas copiare il modello e riempirlo (comando nella descrizione della PR e nel §0 dell'handoff), poi controllare con il doctor.

## Esito per fetta

1. **File e modello** — FATTA. `gas_regole.md` lo scrive solo l'operatore, fuori da git (può contenere dati di persone); `gas_regole.example.md` è il modello vuoto (solo titoli e commenti: copiato così com'è non attiva nessuna regola).
2. **Uso nel motore** — FATTA. Riletto a ogni turno e aggiunto al messaggio system solo della chiamata Opus; con `GAS_SOLO_OPUS=0`, anche una lettura del file con gli strumenti di Gas manda il turno solo al forte.
3. **Protezione** — FATTA. Il modello non lo cambia da solo: livello 2 del cancello come `gas_identity.md` (firma col diff).
4. **Doctor** — FATTA. Riga sulle regole: OK se lette o assenti, WARN se troncate oltre 4000 caratteri o se al posto del file c'è una cartella.
5. **Controllo nel codice di «chi non contattare»** — SALTATA: non chiesta (solo struttura); oggi la lista è un'istruzione al modello, e gli invii verso l'esterno restano comunque alla firma.
6. **Regole nelle riscritture del CRM e nella riflessione** — SALTATA: fuori dalla struttura chiesta, dichiarata nella roadmap.

## Test

- Suite del kernel: 1231 PASS, 0 FAIL (main 7c5b2700: 1225; blocco T122). Girata con `HF_HUB_OFFLINE=1`.
- Merge di main 5ff8b57e (10-12, su richiesta di M1). T122 va dopo i blocchi di main, la memoria è unita, i report sono quelli del ramo (regola 3). Kernel: 1310 PASS, 0 FAIL. Review #948-R6-merge APPROVATO CON RISERVE:
  - R-948R6M-1 (stato in ritardo) è chiusa qui;
  - R-948R6M-2 (il backup cifrato non salva `gas_regole.md`) è tracciata nello stato.

- Merge di main b7b7c169 (11-12, su richiesta di M1, dopo #461 e #463): T122 dopo T124 e T125 di main; stato di main più le righe del ramo; kernel 1339 PASS, 0 FAIL. Review #951-R6-merge APPROVATO CON RISERVE (stato in ritardo, chiuso qui).

- Merge di main 7e14f177 (11-12, dopo #451 e #464) con la correzione della V-1 MEDIA del bot: R-944R6-1/2/3 portate nello stato (fb9ec914). Review #955-R6-merge APPROVATO.

## Anomalie

- Nessuna oltre all'ambiente (download di Hugging Face bloccato).

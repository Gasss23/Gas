# Ultimo report — 2026-12-11 — R6, riserve basse della #463 (fetta di sicurezza piccola)

## Esito

FATTA, PR #467 (https://github.com/Gasss23/Gas/pull/467), etichetta `verifica`. Ramo `claude/r6-pin-riserve` da main `b7b7c169` (dopo il merge della #463). M1 fa il secondo passaggio di sicurezza; nella coda dei merge ci sono ancora #464 e #449, dopo potrebbe servire un riallineamento.

## Cosa ho fatto

1. **Segno «non fidato» atomico** (secondo passaggio di M1, punto 1): `upsert_contatto` e `update_stato_contatto` di `modules/memory/store.py` accettano `non_fidato=True` e mettono il segno nella STESSA transazione della scrittura (o tutti e due, o nessuno); il segno non si toglie mai lì. Nel kernel `run_turn` passa il flag a `salva_contatto` e `imposta_stato_contatto` quando il turno ha letto testo di terzi; la marcatura separata di prima resta come rete.
2. **`_campo_pin`** (M1 punto 2 e V-3 della verifica esterna su a1deae39): dopo la composizione NFC toglie anche i segni combinanti (Mn, Me), l'uso privato (Co), i non assegnati (Cn) e U+2800; le lettere accentate restano. Limite: i nomi in thai o devanagari perdono i segni nel pin (non in rubrica).
3. **Azione dei lead in attesa di firma** (bot #463 su daa4a976, V-1): nel diario «[IN ATTESA] firma dell'operatore», non più [KO]; non conta come strumento fallito.
4. **`ricorda("#<id>")`** (`_trova_contatto_per_id`): catena di lapidi rotta a metà → lo dice, non «nessun lead» (bot su daa4a976 V-2); id N e chiave «#N» di due lead diversi → nota (bot su 87200ccf V-1); `get_contatto` fallita ma rubrica leggibile → l'id si cerca lì (R-961CN-1); rubrica vuota → «Nessun lead» (R-961CN-2); 10 salti di lapidi seguiti davvero.
5. Test T124i (anche l'atomicità con un errore iniettato dopo l'INSERT, e il round-trip §7 con la marcatura separata che fallisce), T124j, T124k, T124l. Review #965-CN APPROVATO CON RISERVE (BASSE, chiuse) e #966-CN APPROVATO. Kernel 1333 → 1344 PASS, 0 FAIL; CRM 228 passed.

6. **Dopo la PR**: secondo passaggio di sicurezza di M1 OK (nessuna ALTA/MEDIA); su sua richiesta `_campo_pin` toglie anche i surrogati isolati (Cs); bot V-1 BASSA corretta (l'id resta prima della chiave «#N» anche con `get_contatto` guasta); review #967-CN APPROVATO. Verifica esterna V-1 MEDIA (conflitto con main) chiusa col merge di main 7e14f177 (#451, #464; review #968-CN APPROVATO). Le 5 BASSE di M1 e le BASSE della verifica esterna nello stato. Kernel 1347 PASS. Poi merge di main con la #449 (review #969-CN APPROVATO CON RISERVE, BASSE nello stato): kernel 1353 PASS, 0 FAIL.

## Cosa deve fare M1 / l'operatore

1. M1: merge della #467 col sì dell'operatore, coi controlli verdi sull'head finale.
2. Operatore: confermare la decisione 9 dello stato (scelta del pin applicata da M1 il 10-12).

## Anomalie

- Restano BASSE dichiarate nello stato (riga «R6 pin-campi (#463, mergiata)»): R-957CN-1 (tipo di strumento inventato nel pin), R-932CN-3, R-934CN-2, R-935CN-1, contatto_id nel diario; nel cambio di stato il canonico si risolve prima dell'UPDATE.

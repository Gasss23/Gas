# Ultimo report — 2026-12-11 — R6, riserve basse della #463 (fetta di sicurezza piccola)

## Esito

FATTA, PR non ancora aperta: ramo `claude/r6-pin-riserve` da main `b7b7c169` (dopo il merge della #463). Per indicazione di M1 la PR si apre quando la coda dei merge è vuota; poi M1 fa il secondo passaggio di sicurezza.

## Cosa ho fatto

1. **Segno «non fidato» atomico** (secondo passaggio di M1, punto 1): `upsert_contatto` e `update_stato_contatto` di `modules/memory/store.py` accettano `non_fidato=True` e mettono il segno nella STESSA transazione della scrittura (o tutti e due, o nessuno); il segno non si toglie mai lì. Nel kernel `run_turn` passa il flag a `salva_contatto` e `imposta_stato_contatto` quando il turno ha letto testo di terzi; la marcatura separata di prima resta come rete.
2. **`_campo_pin`** (M1 punto 2 e V-3 della verifica esterna su a1deae39): dopo la composizione NFC toglie anche i segni combinanti (Mn, Me), l'uso privato (Co), i non assegnati (Cn) e U+2800; le lettere accentate restano. Limite: i nomi in thai o devanagari perdono i segni nel pin (non in rubrica).
3. **Azione dei lead in attesa di firma** (bot #463 su daa4a976, V-1): nel diario «[IN ATTESA] firma dell'operatore», non più [KO]; non conta come strumento fallito.
4. **`ricorda("#<id>")`** (`_trova_contatto_per_id`): catena di lapidi rotta a metà → lo dice, non «nessun lead» (bot su daa4a976 V-2); id N e chiave «#N» di due lead diversi → nota (bot su 87200ccf V-1); `get_contatto` fallita ma rubrica leggibile → l'id si cerca lì (R-961CN-1); rubrica vuota → «Nessun lead» (R-961CN-2); 10 salti di lapidi seguiti davvero.
5. Test T124i (anche l'atomicità con un errore iniettato dopo l'INSERT, e il round-trip §7 con la marcatura separata che fallisce), T124j, T124k, T124l. Review #965-CN APPROVATO CON RISERVE (BASSE, chiuse) e #966-CN APPROVATO. Kernel 1333 → 1344 PASS, 0 FAIL; CRM 228 passed.

## Cosa deve fare M1 / l'operatore

1. M1: quando la coda dei merge è vuota, dirmelo: apro la PR con l'etichetta `verifica`, poi lancio la verifica esterna; M1 fa il secondo passaggio di sicurezza.
2. Operatore: confermare la decisione 9 dello stato (scelta del pin applicata da M1 il 10-12).

## Anomalie

- Restano BASSE dichiarate nello stato (riga «R6 pin-campi (#463, mergiata)»): R-957CN-1 (tipo di strumento inventato nel pin), R-932CN-3, R-934CN-2, R-935CN-1, contatto_id nel diario; nel cambio di stato il canonico si risolve prima dell'UPDATE.

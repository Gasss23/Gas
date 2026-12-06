# Ultimo report — 2026-12-06 — Notte: resoconto dopo l'arresto duro e messaggio del mattino (sotto-chat di M1, parte 2)

## DECISIONI UMANE RICHIESTE

1. **Merge della PR #444**: lo fa M1. Il bot non parte (`startup_failure` dal 4-12: Actions policy da configurare, vedi bacheca), quindi la PR aspetta il bot.
2. **Conferma nella fonte della regola del riassunto**: il cambio dell'invariante «mai testo del modello nel messaggio del mattino» l'ha deciso l'operatore e me l'ha riferito M1 il 6-12 (riassunto SOLO per compiti non contaminati, filtro deterministico, niente etichetta). È scritto nella docstring di `modules/notte/notte.py`, in `reports/setup_notte.md` e qui; se l'operatore lo vuole anche altrove (CLAUDE.md o un file di decisioni), va aggiunto.
3. Riserve BASSE di #923 (sotto): accettarle per il merge o chiedere una fetta che le chiuda.

## Esito per fetta

- **Resoconto dopo l'arresto duro del giro di notte** (R7, V-3 bot #408) — FATTA. Al tetto duro il timer arma prima il timer di sicurezza, poi scrive un `ultimo_giro.md` minimo coi compiti già finiti (se il giro non ha già scritto il suo), poi manda «INTERROTTO» con l'elenco dei compiti finiti e il compito fermato a metà, poi ferma il processo. Review #921-R7 APPROVATO CON RISERVE, riserve chiuse nel commit dopo.
- **Messaggio del mattino che dice cosa è successo** (richiesta dell'operatore, priorità di M1) — FATTA. Esito a parole (fatto / fallito / in attesa della tua firma), strumenti usati (solo nomi dello schema del kernel), consumo di oggi di Claude (prima la spesa segnava $0.00 con «Sempre Opus»), riassunto di max 300 caratteri solo per compiti riusciti, del cervello forte e non contaminati, con filtro deterministico; «[…]» dove il filtro toglie frasi. Review #922-R7 e #923-R7 APPROVATO CON RISERVE.
- **Altre voci R7/R9** (lista dei lavori ricorrenti, tetti duri) — SALTATE: già fatte su main (#399, #402, #408, #427), come scritto nella roadmap riallineata (PR #439).

## Test

`tests/test_unit_notte.py` 295 passed (erano 248; round-trip agentico col kernel vero per l'arresto e per il messaggio, testi malevoli, stadi del filtro con mutanti uccisi); `tests/test_unit_kernel.py` 1225 PASS 0 FAIL; gate + manutenzione + sottofondo 1098 passed. Venv Python 3.13 in questo container.

## Riserve aperte (tutte BASSE)

R-923R7-1 (sosia latini e segni combinanti invisibili passano il filtro), R-923R7-2 (forme col pronome attaccato come «Pagalo» passano; date con «/» tolte), R-923R7-3 (test mancanti per `_solo_latino` e dominio Unicode da soli), R-923R7-4 (tetto d'ingresso prima di NFKC); cosmetiche #923 e #921 (3, 5). Dettaglio in `reports/stato_progetto.md` e nell'handoff §4.

## Anomalie

- Una prima review #922 è stata interrotta da me prima del verdetto: nel frattempo M1 ha cambiato la regola del riassunto (niente etichetta, filtro vero). Il verdetto #922 valido è quello sulla versione nuova.
- Non provato sul Mac né con Telegram vero: come Telegram rende i caratteri sosia è stimato dal revisore, non misurato.

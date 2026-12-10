# Ultimo report — 2026-12-06 — Notte: resoconto dopo l'arresto duro e messaggio del mattino (sotto-chat di M1, parte 2)

## DECISIONI UMANE RICHIESTE

1. **Merge della PR #444**: lo fa M1 con CI e bot verdi (il bot è ripartito il 6-12).
2. Regola del riassunto: scritta con data e «decisione dell'operatore, 2026-12-06» nella docstring di `modules/notte/notte.py` e in `reports/setup_notte.md`, dove l'ha voluta M1 (V-7 della verifica esterna, chiusa).
3. Riserve BASSE di #923 (sotto): accettarle per il merge o chiedere una fetta che le chiuda.

## Esito per fetta

- **Resoconto dopo l'arresto duro del giro di notte** (R7, V-3 bot #408) — FATTA. Al tetto duro il timer arma prima il timer di sicurezza, poi scrive un `ultimo_giro.md` minimo coi compiti già finiti (se il giro non ha già scritto il suo), poi manda «INTERROTTO» con l'elenco dei compiti finiti e il compito fermato a metà, poi ferma il processo. Review #921-R7 APPROVATO CON RISERVE, riserve chiuse nel commit dopo.
- **Messaggio del mattino che dice cosa è successo** (richiesta dell'operatore, priorità di M1) — FATTA. Esito a parole (fatto / fallito / in attesa della tua firma), strumenti usati (solo nomi dello schema del kernel), consumo di oggi di Claude (prima la spesa segnava $0.00 con «Sempre Opus»), riassunto di max 300 caratteri solo per compiti riusciti, del cervello forte e non contaminati, con filtro deterministico; «[…]» dove il filtro toglie frasi. Review #922-R7 e #923-R7 APPROVATO CON RISERVE.
- **Altre voci R7/R9** (lista dei lavori ricorrenti, tetti duri) — SALTATE: già fatte su main (#399, #402, #408, #427), come scritto nella roadmap riallineata (PR #439).

## Dopo la verifica esterna #444 (10 dicembre)

- Verifica esterna #444: APPROVATO CON RISERVE (https://github.com/Gasss23/Gas/pull/444#issuecomment-7467008275). V-1 MEDIA conflitti con main → CHIUSA con i merge di main c81f30f2 (review #924-MERGE-R7) e 94f01b80 (solo report). V-2 MEDIA CI non finita sull'head → si rivede sull'head nuovo. V-3 MEDIA frase sul denaro che passava intera → CHIUSA (`_RIASS_DENARO`: ogni frase su denaro o pagamenti tolta intera, negazione o no; 14 casi di test). V-7 BASSA regola senza fonte → CHIUSA. V-4…V-6 BASSE = R-923R7-1/2/4, aperte.
- Revisore #925-R7 sul delta V-3/V-7: APPROVATO CON RISERVE, con una MEDIA (la lista del denaro copriva solo poche parole: «deposito», «saldo», «denaro» passavano). Chiusa in tre giri: #926-R7 BOCCIATO (spostando «versa» e «pay» li avevo resi forme chiuse: «ha versato», «payment» passavano), #927-R7 BOCCIATO («prelie?v» perdeva «prelevato»), #928-R7 APPROVATO CON RISERVE (solo BASSE). Lista finale: 63 radici del dominio dell'operatore più i simboli di valuta, una frase di test per radice.
- Merge di main 94f01b80 (#443) e 7c5b2700 (#439): solo report; nello stato snello la #444 in breve, la riga lunga nello storico; sistemate le note BASSE del bot sulla #439 (bacheca, intestazione della roadmap).

## Test

`tests/test_unit_notte.py` 379 passed (erano 248; round-trip agentico col kernel vero per l'arresto e per il messaggio, testi malevoli, stadi del filtro con mutanti uccisi); `tests/test_unit_kernel.py` 1225 PASS 0 FAIL; gate + manutenzione + sottofondo 1098 passed. Venv Python 3.13 in questo container.

## Riserve aperte (tutte BASSE)

R-923R7-1 (sosia latini e segni combinanti invisibili passano il filtro), R-923R7-2 (forme col pronome attaccato come «Pagalo» passano; date con «/» tolte), R-923R7-3 (test mancanti per `_solo_latino` e dominio Unicode da soli), R-923R7-4 (tetto d'ingresso prima di NFKC); R-928R7-1 (forme flesse di parole in lista: «investe», «costato», «salda», «versò»), R-928R7-2 (mutanti di forma vivi: banks, rebates, saldare, saldi, costa, costi, banche, mutui, rate, importi); cosmetiche #923, #921 (3, 5) e #928. Dettaglio in `reports/stato_progetto.md` e nell'handoff §4.

## Anomalie

- Una prima review #922 è stata interrotta da me prima del verdetto: nel frattempo M1 ha cambiato la regola del riassunto (niente etichetta, filtro vero). Il verdetto #922 valido è quello sulla versione nuova.
- Non provato sul Mac né con Telegram vero: come Telegram rende i caratteri sosia è stimato dal revisore, non misurato.

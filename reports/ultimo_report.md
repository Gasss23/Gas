# Ultimo report — 2026-12-06 — Riallineamento di roadmap, stato e coda a main (sotto-chat di M1, parte 1)

## DECISIONI UMANE RICHIESTE

1. **Merge della PR #439** (solo documenti): lo fa M1 quando CI, verifica esterna e bot sono a posto. Il bot oggi non parte (`startup_failure` dal 4-12, lo segue M1): la PR aspetta il bot.
2. **Configurare l'Actions policy del repo** (Settings → Actions, diagnosi di M1): senza, `verifica-bot` non parte e nessuna PR si mergia.
3. Nessun'altra decisione nuova nel merito. Le decisioni aperte dell'operatore sono raccolte in `reports/stato_progetto.md`, sezione «Decisioni che spettano all'operatore».

## Esito per fetta

- **Roadmap riallineata** (`reports/roadmap.md`) — FATTA. R2 («Sempre Opus», #397), R3 (turno automatico fermo), R7 (fette 1-5 tutte su main: #364, #398, #399, #402, #408, #427, #426, #431; «da mergiare» tolto), R8 (modello italiano #405, #407, #422, #425, #430), R10 (Mani alla voce #409-#421 su main, #435 aperta), R11 (CRM e funnel), capitoli 0, 3, 5 e 6.
- **`stato_progetto.md` sotto le 100 righe** — FATTA (74 righe). Il testo di prima (1001 righe, circa 580 KB) è integrale in fondo a `reports/stato_storico.md`; controllato riga per riga con uno script (uguale salvo i titoli, scesi di un livello). Riportate nel file nuovo anche le riserve della #436 prese dall'handoff sostituito (regola 3 di `reports/lavoro_parallelo.md`).
- **Bacheca** (`reports/bacheca.md`) — FATTA. 10 notizie spostate in «Chiuse» (PR mergiate o regola già nella fonte); la decisione sulle parole di gravità del bot riconfermata (aperta da più di 14 giorni); tre notizie nuove: stato_progetto snellito (conflitto sicuro al prossimo merge di main nei rami aperti), `verifica-bot` in startup_failure dal 4-12, turno di notte automatico fermo. Le due righe chiuse più vecchie tolte per il tetto di 10 (la storia sta in git).
- **Coda di notte** (`reports/coda_notte.md`) — FATTA. Il turno automatico (`trig_01MzUH41idDXVU7isDCNaP19`) è partito l'ultima volta il 27-10, poi ACCESS_DENIED ogni notte (ultimo tentativo il 5-12, letto con lo strumento delle attività programmate); oggi è disattivato. Lo sostituisce M1 con le sotto-chat. Voce 9 segnata mergiata (#423), R7 aggiornata, R2 assegnata.
- **Aggiunte chieste da M1** (secondo commit) — FATTA. Bacheca, `stato_progetto.md`, roadmap e coda: causa del blocco di `verifica-bot` secondo M1 (GitHub blocca `pull_request_target` sui repo pubblici finché l'operatore non configura un'Actions policy, Settings → Actions; nessuna PR si mergia fino ad allora) e giro autonomo di M1 ogni 6 ore (`trig_01XgYNqEfWLGa6zuwwJrFMnw`, letto con lo strumento delle attività programmate: acceso, ogni 6 ore).
- **Parte 2 (fetta tecnica R7/R9)** — DEFERITA a una PR separata, ramo `claude/r7-r9-…`, come chiesto da M1.

## Anomalie

- La sintesi delle riserve in `stato_progetto.md` è fatta a mano dalle voci di novembre e dicembre e dalle MEDIA ancora aperte di ottobre: non ho riverificato una per una nel codice le centinaia di riserve vecchie. Il testo completo resta nell'archivio dello storico e, per area, nel capitolo 5 della roadmap.
- `verifica-bot` in `startup_failure` su tutte le PR dal 4-12 (noto, lo segue M1): non ho rilanciato run.

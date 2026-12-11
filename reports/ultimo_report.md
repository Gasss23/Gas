# Ultimo report — 2026-12-11 — Backup cifrato R4 attivo e provato sul Mac; Mac aggiornato a main (solo documenti, PR #468)

## DECISIONI UMANE RICHIESTE

1. Merge della PR #468: l'operatore ha chiesto di mergiarla solo se pulita (bot `APPROVATO` senza note, CI verde, nessun conflitto). Con riserve resta in attesa del suo sì.

## Esito per fetta

- **Attivazione del backup cifrato sul Mac** (operatore, guidato in chat) — FATTA.
  - Mancava la voce `gas-backup-cifrato` nel Portachiavi: era stata confusa con la copia cifrata del CRM, che ha la cartella «Gas CRM (copie cifrate)». L'operatore l'ha creata e il controllo ha risposto «password presente».
  - Due backup: `gas-20261211-164658.dmg` e `gas-20261211-165021.dmg`, risposta `[OK]`.
  - Prova di apertura del primo col doppio clic e la password del gestore: riuscita. Il disco sembrava vuoto perché i file iniziano col punto; `ls -la` mostra le stesse dimensioni degli originali.
- **Prova del ripristino col Portachiavi vero** — FATTA. `python gas.py backup ripristina` sul secondo backup ha creato `~/Gas-ripristino-20261211-171531`.
  - `.env` e `.gas_history.json` sono identici agli originali (sha256).
  - `.gas_memory.db` è integro (quick_check ok) e ha le stesse righe in ogni tabella. Non è identico byte per byte, perché la copia passa dall'API di backup di SQLite.
  - Il contenuto dei file non è stato letto.
- **Stato, roadmap e guida** — FATTA. Il backup è passato da «Da fare sul Mac» a «Fatti sul Mac». La voce R4 della roadmap e la sezione Limiti della guida dicono che backup e ripristino sono provati dal vero. Nuova voce in «Da fare sul Mac»: cancellare la cartella della prova, che contiene il `.env` in chiaro.
- **Riserve del bot** — FATTA.
  - Su 1a81c9f5: V-1 BASSA (la roadmap diceva ancora «da fare») e V-2 COSMETICA (stato e guida dicevano «provato solo con `security` finto»).
  - Su 67949974, dopo il merge di main fatto da un'altra sessione: V-1 BASSA (#465 ancora tra le PR aperte, ora tra le mergiate), V-2 BASSA (handoff con la base vecchia, ora riscritto sulla base 4e741caf) e V-3 COSMETICA (secondo backup solo nel report, ora anche nello stato).
- **Mac aggiornato e servizi riavviati** (richiesta dell'operatore, punti 2-4 del riepilogo) — FATTA.
  - `~/Gas` portato a main 4e741caf con `git pull --ff-only`: era a 959060e4, 261 commit indietro. Le tre righe locali della memoria del revisore (review Trading Office) sono state rimesse in coda e non committate.
  - Riavviati alle 17:24 server voce, ascolto e CRM (`launchctl kickstart -k`), girano tutti.
  - Il bot Telegram era spento: acceso in una scheda del terminale dell'app, risulta connesso.
  - `.env`: la vecchia `GAS_ASCOLTO_SOGLIA_INTERRUZIONE=0.8` non c'era. `GAS_RICHIESTE_AUTORI` NON aggiunta: serve solo all'accensione di F5 (decisione dell'operatore); mancano anche `GAS_RICHIESTE_REPO` e i login.
  - Modello italiano della parola NON attivato: la verifica della voce è registrata per hey_jarvis, il passaggio (`installa.sh --italiano`) resta una scelta dell'operatore.
- **Riserve del bot su 1a9de0f2** (merge di main con la #467, fatto da un'altra sessione) — FATTA. V-1 BASSA: handoff e diff_sessione riscritti sulla base 9fa54d9e. V-2 COSMETICA: riga #467 con SHA e punteggiatura, titolo «Su main» aggiornato.

## Test

Nessuna modifica al codice né ai test.

## Anomalie

- Un'altra sessione ha unito main nel ramo della #468 due volte (67949974 e 1a9de0f2) mentre la PR era aperta. Ogni volta i report sono rimasti indietro e il bot lo ha segnalato. Il ramo locale è stato riallineato con un fast-forward prima dei commit nuovi.

# Ultimo report — 2026-12-14 — Backup cifrato R4 attivo e provato sul Mac; Mac aggiornato (solo documenti, PR #468)

## DECISIONI UMANE RICHIESTE

1. Merge della PR #468: l'operatore ha chiesto di mergiarla solo se pulita (bot `APPROVATO` senza note, CI verde, nessun conflitto). Con riserve resta in attesa del suo sì.
2. Firma dei comandi: la chiave privata sul Mac c'è. Prima della PR con la chiave pubblica serve la decisione 1 di `reports/stato_progetto.md` (regola «Restrict updates» su main).

## Esito per fetta

- **Backup cifrato sul Mac** (operatore, guidato in chat, 11-12) — FATTA. Password nel Portachiavi, due backup `[OK]` (`gas-20261211-164658.dmg` e `gas-20261211-165021.dmg`), il primo aperto col doppio clic e la password del gestore.
- **Prova del ripristino col Portachiavi vero** (11-12) — FATTA. `.env` e `.gas_history.json` identici agli originali (sha256); `.gas_memory.db` integro (quick_check ok) con le stesse righe in ogni tabella. Il contenuto dei file non è stato letto.
- **Mac aggiornato e servizi riavviati** (richiesta dell'operatore) — FATTA.
  - `~/Gas` portato a main l'11-12 alle 17:24 e alle 17:52 (6486c86c, con #466 e #467); il 14-12 è ancora pari a main.
  - Voce, ascolto e CRM riavviati. Il Mac si è riavviato il 12-12: quei tre sono ripartiti da soli, il bot Telegram no. L'agente lo ha riacceso il 14-12 in una scheda del terminale dell'app.
  - `.env`: la vecchia `GAS_ASCOLTO_SOGLIA_INTERRUZIONE=0.8` non c'era. `GAS_RICHIESTE_AUTORI` NON aggiunta: serve solo all'accensione di F5.
  - Modello italiano della parola NON attivato: la verifica della voce è registrata per hey_jarvis (scelta dell'operatore).
- **Merge di main 6486c86c nel ramo** (dfe690eb) — FATTA. Review #971-R4-merge APPROVATO CON RISERVE, tre BASSE sullo stato, chiuse nel commit dopo.
- **Riserve del bot sulla #468** — FATTA.
  - Su 6f5d7dd4, bocciata: V-1 MEDIA, il Mac non aveva la #467 e «Da fare sul Mac» non lo diceva. Chiusa nei fatti (Mac a 6486c86c) e nello stato.
  - Sulle teste prima (1a81c9f5, 67949974, 1a9de0f2): note BASSE e COSMETICHE, chiuse.
- **Stato, roadmap e guida** — FATTA. Le righe sulla #466 sono uguali a quelle della PR #471 della chat CRM, per un merge pulito tra le due. «PR aperte» ricontrollata il 14-12.

## Test

Nessuna modifica al codice né ai test rispetto a main. Suite del CRM rilanciata dal revisore sul merge: 241 passed.

## Anomalie

- Il lavoro si è interrotto dall'11 al 14 dicembre, col merge di main già rivisto ma non committato. Prima del commit l'impronta del diff in stage è stata confrontata con quella del revisore: identica.
- Il bot Telegram non è un servizio launchd: a ogni riavvio del Mac resta spento finché qualcuno non lo riaccende.
- La cartella della prova di ripristino non è più nella home. Il Cestino non è leggibile dall'agente.

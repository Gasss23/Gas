# Ultimo report — 2026-12-14 — Backup cifrato R4 attivo e provato sul Mac; Mac aggiornato (solo documenti, PR #468)

## DECISIONI UMANE RICHIESTE

1. Merge della PR #468: l'operatore ha chiesto di mergiarla solo se pulita (bot `APPROVATO` senza note, CI verde, nessun conflitto). Con riserve resta in attesa del suo sì.
2. Firma dei comandi: la chiave privata sul Mac c'è. Prima della PR con la chiave pubblica serve la decisione 1 di `reports/stato_progetto.md` (regola «Restrict updates» su main).

## Esito per fetta

- **Backup cifrato sul Mac** (operatore, guidato in chat, 11-12) — FATTA. Password nel Portachiavi, due backup `[OK]` (`gas-20261211-164658.dmg` e `gas-20261211-165021.dmg`), il primo aperto col doppio clic e la password del gestore.
- **Prova del ripristino col Portachiavi vero** (11-12) — FATTA. `.env` e `.gas_history.json` identici agli originali (sha256); `.gas_memory.db` integro (quick_check ok) con le stesse righe in ogni tabella. Il contenuto dei file non è stato letto.
- **Mac aggiornato e servizi riavviati** (richiesta dell'operatore) — FATTA.
  - `~/Gas` portato a main l'11-12 (6486c86c, con #466 e #467) e il 14-12 (b3bb7b13, con la #474).
  - Voce, ascolto e CRM riavviati. Il Mac si è riavviato il 12-12: quei tre sono ripartiti da soli, il bot Telegram no. L'agente lo ha riacceso il 14-12, col codice della #474, in una scheda del terminale dell'app.
  - `.env`: la vecchia `GAS_ASCOLTO_SOGLIA_INTERRUZIONE=0.8` non c'era. `GAS_RICHIESTE_AUTORI` NON aggiunta: serve solo all'accensione di F5.
  - Modello italiano della parola NON attivato: la verifica della voce è registrata per hey_jarvis (scelta dell'operatore).
- **Merge di main 6486c86c nel ramo** (dfe690eb) — FATTA. Review #971-R4-merge APPROVATO CON RISERVE, tre BASSE sullo stato, chiuse nel commit dopo.
- **Merge di main b3bb7b13 nel ramo** (0128848d, la #474) — FATTA. Review #972-R4-merge APPROVATO CON RISERVE: due BASSE e una COSMETICA sui documenti, chiuse nel commit dopo; una BASSA preesistente (R-972R4M-4) registrata nello stato.
- **Riserve del bot sulla #468** — FATTA.
  - Su 62925c5f, bocciata: V-1 MEDIA (conflitto con main per la #474, entrata un minuto prima del push) e V-2 BASSA (#474 tra le aperte). Chiuse dal merge 0128848d.
  - Su 6f5d7dd4, bocciata: V-1 MEDIA, il Mac non aveva la #467 e «Da fare sul Mac» non lo diceva. Chiusa nei fatti (Mac a 6486c86c) e nello stato.
  - Sulle teste prima (1a81c9f5, 67949974, 1a9de0f2): note BASSE e COSMETICHE, chiuse.
- **Stato, roadmap e guida** — FATTA. Le righe sulla #466 sono uguali a quelle della PR #471 della chat CRM, per un merge pulito tra le due. «PR aperte» ricontrollata il 14-12.

## Test

Nessuna modifica al codice né ai test rispetto a main. Suite rilanciate dal revisore: CRM 241 passed sul primo merge; bot Telegram a voce e notte 359 passed sul secondo.

## Anomalie

- Il lavoro si è interrotto dall'11 al 14 dicembre, col merge di main già rivisto ma non committato. Prima del commit l'impronta del diff in stage è stata confrontata con quella del revisore: identica.
- Il bot Telegram non è un servizio launchd: a ogni riavvio del Mac resta spento finché qualcuno non lo riaccende.
- Il primo lancio dei test della notte fatto dal revisore ha ereditato le variabili vere di Gas. È partita almeno una chiamata vera a `claude -p` sull'abbonamento (circa 7.700 token in ingresso e 168 in uscita, testo di prova, contatti finti). Causa e correzione: R-972R4M-4 nello stato.
- La cartella della prova di ripristino non è più nella home. Il Cestino non è leggibile dall'agente.

# Ultimo report — 2026-12-14 e 15 — Backup cifrato R4 attivo e provato sul Mac; Mac aggiornato (solo documenti, PR #468)

## DECISIONI UMANE RICHIESTE

1. Merge della PR #468: il 15-12, visto il verdetto con una sola nota cosmetica, l'operatore ha scritto «mergia 468». L'agente la mergia con CI verde, nessun conflitto e nessuna ALTA o MEDIA nel verdetto nuovo; altrimenti torna a chiedere.
2. Firma dei comandi: la chiave privata sul Mac c'è. Prima della PR con la chiave pubblica serve la decisione 1 di `reports/stato_progetto.md` (regola «Restrict updates» su main).

## Esito per fetta

- **Backup cifrato sul Mac** (operatore, guidato in chat, 11-12) — FATTA. Password nel Portachiavi, due backup `[OK]` (`gas-20261211-164658.dmg` e `gas-20261211-165021.dmg`), il primo aperto col doppio clic e la password del gestore.
- **Prova del ripristino col Portachiavi vero** (11-12) — FATTA. `.env` e `.gas_history.json` identici agli originali (sha256); `.gas_memory.db` integro (quick_check ok) con le stesse righe in ogni tabella. Il contenuto dei file non è stato letto.
- **Mac aggiornato e servizi riavviati** (richiesta dell'operatore) — FATTA.
  - `~/Gas` portato a main l'11-12 (6486c86c, con #466 e #467) e il 14-12 (3135c8a9, con #474, #473, #470, #472 e #469).
  - Voce, ascolto e CRM riavviati. Il Mac si è riavviato il 12-12: per launchd quei tre erano in funzione dal 14-12 alle 13:57 (non è provato che siano ripartiti subito dopo il riavvio), il bot Telegram era spento. Il 14-12 alle 15:21 l'agente ha riavviato tutti e quattro col codice della #472; il bot gira in una scheda del terminale dell'app.
  - 15-12: il Mac si è riavviato verso le 13:04, bot Telegram spento. Alle 18:01 `~/Gas` portato a 36049507 (#475, #476, #478), voce e ascolto riavviati; alle 18:13 a d1297918 (#477, nessun riavvio); bot Telegram riacceso dall'agente in una finestra di Terminal.app, che resta aperta anche se si cancella la chat.
  - `.env`: la vecchia `GAS_ASCOLTO_SOGLIA_INTERRUZIONE=0.8` non c'era. `GAS_RICHIESTE_AUTORI` NON aggiunta: serve solo all'accensione di F5.
  - Modello italiano della parola NON attivato: la verifica della voce è registrata per hey_jarvis (scelta dell'operatore).
- **Merge di main 6486c86c nel ramo** (dfe690eb) — FATTA. Review #971-R4-merge APPROVATO CON RISERVE, tre BASSE sullo stato, chiuse nel commit dopo.
- **Merge di main b3bb7b13 nel ramo** (0128848d, la #474) — FATTA. Review #972-R4-merge APPROVATO CON RISERVE: due BASSE e una COSMETICA sui documenti, chiuse nel commit dopo; una BASSA preesistente (R-972R4M-4) registrata nello stato.
- **Merge di main 8a107ed3 nel ramo** (la #473, prompt del bot di verifica; il codice sul Mac non cambia) — FATTA. Review #975-R4-merge (PR #468) APPROVATO CON RISERVE: una COSMETICA, chiusa nel commit dopo.
- **Merge di main f9650465 nel ramo** (la #470, regole fisse nel backup cifrato) — FATTA. Review #977-R4-merge APPROVATO CON RISERVE: due BASSE e due COSMETICHE sui documenti, chiuse o registrate nel commit dopo.
- **Merge di main 3135c8a9 nel ramo** (la #472, lezioni, e la #469, `scripts/bot_esito.py`) — FATTA. Review #978-R4-merge APPROVATO CON RISERVE: una BASSA e quattro COSMETICHE sui documenti, chiuse o registrate nel commit dopo. Il revisore ha controllato anche il merge 3a4eaa77 della #469, che non aveva una review.
- **Merge di main a7daa949 nel ramo** (la #471, solo documenti) — FATTA. Nessun file del perimetro, revisore non richiesto. Le riserve di #469 e #472 portate dalla #471 erano doppie: tenute quelle del ramo, completate con la V-3 COSMETICA del bot su 05e31774.
- **Note del bot sulla #471** (head finale 083f4001, APPROVATO CON RISERVE) — FATTA. V-1 BASSA (verdetti finali di #469 e #472 mancanti), V-3 BASSA (#472 assente da «Da fare sul Mac») e V-4 COSMETICA chiuse dallo stato di questa PR; V-2 BASSA (report della #471 vecchi) superata, i report sono riscritti.
- **Merge di main 36049507 nel ramo** (#475, #476 e #478: lezioni, bot di verifica, bot Telegram) — FATTA. Review #982-R4-merge APPROVATO CON RISERVE; riserve chiuse nel commit dopo (handoff §7). Verdetti finali di #469, #472, #476 e #478 portati nello stato.
- **Merge di main d1297918 nel ramo** (la #477, riserve del backup cifrato) — FATTA. Review #985-R4-merge APPROVATO CON RISERVE; riserve nell'handoff §7.
- **Riserve del bot sulla #468** — FATTA.
  - Su 57fae2d5, check verde, CI verde: V-1 COSMETICA (titolo «Mergiate il 10-12» con PR del 14 e 15-12). Corretta. Poi la #478 è entrata in main: conflitto, risolto col merge qui sopra.
  - Su b92a4894, check verde, CI verde e nessun conflitto: V-1 BASSA (una cosmetica della #469 persa nello stato), V-2 e V-3 COSMETICHE (esempio superato in bacheca, uno SHA mancante nell'handoff). Corrette.
  - Su 1aa284cb, check verde: V-1 COSMETICA (nella cronologia dell'intestazione dello stato si perdeva il merge della #466). Corretta.
  - Su ca3fae3f, BOCCIATO solo per il conflitto: V-1 MEDIA (la #472 mergiata 82 secondi dopo il push) e V-2 BASSA (#472 tra le aperte). Chiuse da questo merge.
  - Su b4d84074: APPROVATO senza note e CI verde, ma la #470 era appena entrata in main e la PR era in conflitto. Non mergiata, main unito di nuovo.
  - Su 323f3fbb, check verde: V-1 BASSA (scritto come fatto che i servizi fossero ripartiti da soli dopo il riavvio del 12-12). Corretta nei tre documenti.
  - Su 62925c5f, bocciata: V-1 MEDIA (conflitto con main per la #474, entrata un minuto prima del push) e V-2 BASSA (#474 tra le aperte). Chiuse dal merge 0128848d.
  - Su 6f5d7dd4, bocciata: V-1 MEDIA, il Mac non aveva la #467 e «Da fare sul Mac» non lo diceva. Chiusa nei fatti (Mac a 6486c86c) e nello stato.
  - Sulle teste prima (1a81c9f5, 67949974, 1a9de0f2): note BASSE e COSMETICHE, chiuse.
- **Stato, roadmap e guida** — FATTA. Le righe sulla #466 sono uguali a quelle della PR #471 della chat CRM, per un merge pulito tra le due. «PR aperte» ricontrollata il 14-12.

## Test

Nessuna modifica al codice né ai test rispetto a main. Suite rilanciate dal revisore: CRM 241 passed sul primo merge; bot Telegram a voce e notte 359 passed sul secondo; suite del bot di verifica e dei gate 1002 e 1146 passed sul terzo; backup cifrato 65 passed sul quarto; kernel 1358 PASS e 1 FAIL (T74b5, solo su macOS: R-978R4M-5), verifica_bot con gasmerge e handoff_check 1063 passed sul quinto.

## Anomalie

- Il backup e il ripristino veri sul Mac sono dell'11-12, prima della #470: il salvataggio di `gas_regole.md` è provato solo dai test. Si prova dal vero col primo backup dopo aver scritto le regole.
- Il lavoro si è interrotto dall'11 al 14 dicembre, col merge di main già rivisto ma non committato. Prima del commit l'impronta del diff in stage è stata confrontata con quella del revisore: identica.
- Il bot Telegram non è un servizio launchd: a ogni riavvio del Mac resta spento finché qualcuno non lo riaccende (successo di nuovo il 15-12). Ora gira in una finestra di Terminal.app.
- Il primo lancio dei test della notte fatto dal revisore ha ereditato le variabili vere di Gas. È partita almeno una chiamata vera a `claude -p` sull'abbonamento (circa 7.700 token in ingresso e 168 in uscita, testo di prova, contatti finti). Causa e correzione: R-972R4M-4 nello stato.
- La cartella della prova di ripristino non è più nella home. Il Cestino non è leggibile dall'agente.

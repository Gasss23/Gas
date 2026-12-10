# Ultimo report — 2026-12-10 — R6 C-pin, seconda fetta: campi del kernel nel pin, prossima azione dei lead, argomenti dei lead nel diario

## Esito

FATTA, PR #463 aperta (https://github.com/Gasss23/Gas/pull/463), etichetta `verifica`. Ramo `claude/r6-pin-campi`, nato sopra la #447: dopo il suo merge (10-12, 355cd0dc) ho unito main nel ramo (review #954-CN) e rinominato i test T121 → T124 e T122 → T125 (T121 su main è della #448, T122 è in uso su `claude/r6-regole-fisse`).

## Cosa ho fatto

1. **Campi del kernel nel pin** (`gas.py`, `_campi_kernel_pin`): oltre a tipo ed esito, solo il nome del file scritto (parte finale del percorso, alfabeto da nome di file, ≤60 caratteri), «passo N → fatto|fallito» e «esito ok|ko» della notte, letti col formato fisso con cui li scrive il kernel. Decisione di M1 del 10-12 (R-930CN-5), da confermare dall'operatore.
2. **Lead nel pin**: la prossima azione non è più testo («prossima azione fissata (dettagli con ricorda)»); l'ultimo contatto solo se è una data. Chiude R-930CN-6.
3. **Test**: T124, già T121 (casi ostili, riga vera della notte col vero `_esegui_compito`, round-trip §7); aggiornati T21a, T65b, T65d (caratteri di controllo ora nel nome del lead), T74b4, T114f/f2/g, T115b2, T120a. Kernel 1234 → 1241 PASS, 0 FAIL.
4. Review #932-CN APPROVATO CON RISERVE (R-932CN-1 MEDIA: la notte scrive la durata coi decimali e l'esito non arrivava mai al pin → corretta prima del commit) e #933-CN APPROVATO CON RISERVE (R-933CN-1 BASSA: la decisione 8 nello stato va scritta come applicata da M1 → fatto qui).
5. `reports/stato_progetto.md` (decisione del pin, ora la 9, ramo aperto, R-930CN-6 chiusa) e `reports/roadmap.md` (R6).
6. **Diario, lato scrittura** (F-diario-args, richiesta di M1 del 10-12): gli argomenti di `salva_contatto`, `imposta_stato_contatto` e `unisci_contatti` entrano nel diario solo come chiave (se email o telefono, altrimenti la lunghezza), numero dei campi e stato valido; dell'output, che ripete chiave e stato, solo [OK]/[KO]; argomenti che non sono un oggetto JSON solo col tipo (vale per tutti gli strumenti). Test T125 (già T122). Review #934-CN APPROVATO CON RISERVE (R-934CN-1 MEDIA, argomenti non oggetto interi nel diario → chiusa; R-934CN-3/4 chiuse) e #935-CN. Kernel 1241 → 1247 PASS; dopo il merge di main 1293 PASS, 0 FAIL (main 1280 + 13).

7. **Secondo passaggio di sicurezza di M1** (10-12): lead non fidati nel pin solo con id e stato, mai nome né chiave (il nome con `ricorda(contatto="#<id>")`, che ora risolve per id e segue i lead fusi); caratteri invisibili fuori dai campi del pin. **V-1 MEDIA del bot** su d8cc2100: il nome del file scritto arrivava anche al pin anonimo dei modelli gratuiti → corretta. Test T124e-h. Review #955-CN, #956-CN, #957-CN APPROVATO CON RISERVE (BASSE). Kernel 1293 → 1308 PASS, 0 FAIL.

8. **Riallineamenti e chiusura**: main unita con #456, #453, #454 (review #958-#960-CN, APPROVATO); V-1 MEDIA del bot e della verifica esterna su a1deae39 (ricorda per «#id» a rubrica illeggibile) corretta con test (#961-CN). Secondo passaggio di sicurezza di M1 su a1deae39: OK, due BASSE per una fetta successiva (nello stato). Kernel 1331 PASS, 0 FAIL.

## Cosa deve fare M1 / l'operatore

1. M1: portare la #463 all'operatore per il merge (secondo passaggio di sicurezza OK), dopo il bot verde sull'head finale.
2. L'operatore conferma o cambia la scelta del pin applicata da M1 (decisione 9 dello stato).

## Anomalie

- Limiti dichiarati: il nome del file nel pin è scelto dal modello (R-932CN-3, «IGNORA_TUTTO.md» passa; solo righe dei turni puliti); una chiave in forma di email può contenere parole e passa intera nel diario (R-934CN-2).
- Per le chiavi che non sono email o telefono, `ricorda` non ritrova più per testo salvataggi e cambi di stato: proposta per dopo, il contatto_id nelle righe del diario.
- Bot sulla #447 (head 4551e4ce) V-1 BASSA: l'etichetta [OK]/[KO] del pin può venire da testo di terzi nelle righe senza esito del kernel (solo l'etichetta); nello stato.

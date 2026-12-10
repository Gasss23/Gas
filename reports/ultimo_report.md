# Ultimo report — 2026-12-10 — R6 C-pin, seconda fetta: campi del kernel nel pin, prossima azione dei lead, argomenti dei lead nel diario

## Esito

FATTA, PR non ancora aperta. Ramo `claude/r6-pin-campi`, sopra la PR #447 (ancora da mergiare): per indicazione di M1 la PR si apre dopo il merge della #447, riallineando il ramo a main.

## Cosa ho fatto

1. **Campi del kernel nel pin** (`gas.py`, `_campi_kernel_pin`): oltre a tipo ed esito, solo il nome del file scritto (parte finale del percorso, alfabeto da nome di file, ≤60 caratteri), «passo N → fatto|fallito» e «esito ok|ko» della notte, letti col formato fisso con cui li scrive il kernel. Decisione di M1 del 10-12 (R-930CN-5), da confermare dall'operatore.
2. **Lead nel pin**: la prossima azione non è più testo («prossima azione fissata (dettagli con ricorda)»); l'ultimo contatto solo se è una data. Chiude R-930CN-6.
3. **Test**: T121 (casi ostili, riga vera della notte col vero `_esegui_compito`, round-trip §7); aggiornati T21a, T65b, T65d (caratteri di controllo ora nel nome del lead), T74b4, T114f/f2/g, T115b2, T120a. Kernel 1234 → 1241 PASS, 0 FAIL.
4. Review #932-CN APPROVATO CON RISERVE (R-932CN-1 MEDIA: la notte scrive la durata coi decimali e l'esito non arrivava mai al pin → corretta prima del commit) e #933-CN APPROVATO CON RISERVE (R-933CN-1 BASSA: la decisione 8 nello stato va scritta come applicata da M1 → fatto qui).
5. `reports/stato_progetto.md` (decisione 8, ramo aperto, R-930CN-6 chiusa) e `reports/roadmap.md` (R6).
6. **Diario, lato scrittura** (F-diario-args, richiesta di M1 del 10-12): gli argomenti di `salva_contatto`, `imposta_stato_contatto` e `unisci_contatti` entrano nel diario solo come chiave (se email o telefono, altrimenti la lunghezza), numero dei campi e stato valido; dell'output, che ripete chiave e stato, solo [OK]/[KO]; argomenti che non sono un oggetto JSON solo col tipo (vale per tutti gli strumenti). Test T122. Review #934-CN APPROVATO CON RISERVE (R-934CN-1 MEDIA, argomenti non oggetto interi nel diario → chiusa; R-934CN-3/4 chiuse) e #935-CN. Kernel 1241 → 1247 PASS.

## Cosa deve fare M1 / l'operatore

1. Mergiare la #447 e avvisarmi: poi riallineo il ramo a main, apro la PR con l'etichetta `verifica` e lancio la verifica esterna.
2. L'operatore conferma o cambia la scelta del pin applicata da M1 (decisione 8 dello stato).

## Anomalie

- Limiti dichiarati: il nome del file nel pin è scelto dal modello (R-932CN-3, «IGNORA_TUTTO.md» passa; solo righe dei turni puliti); una chiave in forma di email può contenere parole e passa intera nel diario (R-934CN-2).
- Per le chiavi che non sono email o telefono, `ricorda` non ritrova più per testo salvataggi e cambi di stato: proposta per dopo, il contatto_id nelle righe del diario.
- I blocchi git dell'handoff partono da main (7c5b2700) e quindi comprendono anche i commit della #447, che il ramo contiene.

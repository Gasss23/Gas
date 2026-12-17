# Ultimo report — 2026-12-17 — CRM: deal rebate del primo broker corretti (forex come l'oro)

## DECISIONI UMANE RICHIESTE

1. Merge della PR #486 (solo `reports/`): se il bot dà APPROVATO senza riserve la mergia l'agente; altrimenti decide l'operatore.
2. Quando ci sono: le cifre del deal CPA e di quello misto rebate + CPA, all'agente in chat.

## Esito

1. **Correzione dei deal rebate**: FATTA. L'operatore ha chiarito che il forex ha lo stesso deal dell'oro (il deal forex separato del 15-12 era un errore). L'agente ha preparato il comando `deal-importa`, provato prima su un database di prova poi cancellato: i due deal dei tipi di conto ora valgono per oro e forex, il deal forex separato è spento (non cancellato, resta traccia). L'operatore l'ha incollato sul Mac: «0 nuovi, 3 aggiornati», e `deal-elenco` mostra il deal sbagliato come SPENTO. Cifre e nome del broker solo nel CRM del Mac (decisione 27).
2. **Stato del progetto**: FATTA. Riga del CRM in «Fatti sul Mac» aggiornata, senza cifre.
3. **Deal CPA e deal misto rebate + CPA**: DEFERITA — in trattativa.

## Anomalie

Nessuna.

# Ultimo report — 2026-12-19 — tolti cognome e profili di un collaboratore dal piano editoriale; pull e CRM riavviato sul Mac (chat CRM, solo documenti)

## DECISIONI UMANE RICHIESTE

1. **Repo privato o no** (operatore): i dati tolti oggi restano nella storia di git del repo pubblico. Solo un repo privato (lo può fare solo l'operatore: il token dell'agente non amministra il repo) o una riscrittura della storia li toglie del tutto. Contro del privato: le regole del ramo `main` e i minuti di Actions dipendono dal piano GitHub, da verificare prima.
2. **Chi corregge i bug delle altre zone** (`reports/analisi_bug_2026-12-19.md`): li assegnano M1 o l'operatore; il messaggio diretto della chat CRM a M1 non è partito.

## Esito

- **Cognome, profilo Instagram e profilo della community del collaboratore tolti** da `reports/funnel/piano_editoriale_luca.md`, `piano_editoriale_luca_per_luca.md`, dal PDF (rigenerato dal `.md` ripulito, 13 pagine, titolo senza cognome) e da `reports/stato_storico.md`: `FATTA`. Controllo: nessuna occorrenza nel testo dei file né nel testo e nei metadati del PDF.
- **Pull e riavvio del CRM sul Mac** (task della #533): `FATTA` dalla chat CRM collegata al Mac via Remote Control — `git pull --ff-only` 5b013e6f→f002cb19, `com.gas.crm` riavviato (running), database 0600. Registrato in «Fatti sul Mac»; tolta la voce da «Da fare sul Mac».
- **Elenco dei bug**: nota 9 aggiornata.

Review: nessun file del perimetro toccato, revisore non richiesto.

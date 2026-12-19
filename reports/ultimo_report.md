# Ultimo report — 2026-12-19 — analisi interna dei bug e correzioni del CRM (chat CRM, PR #533)

## DECISIONI UMANE RICHIESTE

1. **Chi corregge i bug delle altre zone** (`reports/analisi_bug_2026-12-19.md`): 1 ALTA e 3 MEDIE del Motore (risposte Telegram lunghe che si perdono; file `.pkl` dell'ascolto scrivibile senza firma, fetta di sicurezza; /clear annullato da un altro kernel; ID dei modelli letti prima del `.env`), 2 MEDIE della voce, 2 MEDIE della macchina di controllo (`scrivi_rep.sh` che committa tutto l'indice; memoria del revisore troppo grande). La chat CRM non tocca le zone delle altre chat (`reports/lavoro_parallelo.md`): le assegna M1 o l'operatore.
2. **Dati di un collaboratore nel repo pubblico**: `reports/funnel/piano_editoriale_luca.md` e `.pdf` hanno nome, cognome e profilo Instagram di un collaboratore. Da confermare se è voluto.

## Esito

- **Analisi interna dei bug su tutto il repo**: `FATTA` — sei revisori in parallelo, uno per zona, in sola lettura; i bug MEDI e ALTI ricontrollati sul codice. Elenco per zona in `reports/analisi_bug_2026-12-19.md`, riga in `reports/bacheca.md`, voce in «Prossimi passi» dello stato.
- **Correzioni del CRM** (PR #533): `FATTA` — profitto citato solo per il servizio nominato (MEDIA), `posizione --capitale` tutto o niente, copia giornaliera sull'orologio vero, database 0600, POST chunked rifiutato con 411. 8 test nuovi e uno rinforzato; `tests/test_unit_crm.py` 253 passed.

Review: #1068-CRM e #1069-CRM, APPROVATO CON RISERVE (solo BASSE: R-1068CRM-1, R-1069CRM-1, R-1069CRM-2), verdetti integrali nell'handoff §4.
Verifica esterna su f60ba629: APPROVATO CON RISERVE, nessuna ALTA o MEDIA (V-1 e V-2 BASSE = R-1069CRM-1 e R-1068CRM-1, V-3 COSMETICA). Merge di main con la #532 di M1 (solo stato, nessun conflitto).

## Anomalie

- In `tests/test_unit_kernel.py` T93a (posizione di `gas_debug.log` accanto a `gas.py`) fallisce in questo container anche senza le modifiche di questa PR (provato con git stash): dipende dall'ambiente. La CI su main è verde.

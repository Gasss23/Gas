# Ultimo report — 2026-12-26 — riga di CLAUDE.md §3 per la chat CRM, stato dopo la #557, rischio della C accettato e precauzioni sul Mac (chat CRM, solo documenti)

## DECISIONI UMANE RICHIESTE

1. **Merge di questa PR** (tocca CLAUDE.md, macchina del bot: decide l'operatore). La riga è quella approvata il 24-12 (decisione 41).
2. **Dati per il CRM** (servizi, clienti col telefono, servizio e risultato del mese): il CRM è vuoto; la chat CRM li carica col consenso.
3. **Controllo dell'esperto** sulla frase «si sta rivelando veramente molto interessante» del testo 3 (decisione 39).
4. **Backup delle chat di WhatsApp** e **permesso Accessibilità** sul Mac prima delle prove (il numero di prova è già nel `.env`).
5. **`--attendi` sì o no** e **clienti con consenso** segnato nel CRM.

## Esito

- **Rischio della C accettato per iscritto** dall'operatore il 26-12 (decisione 42), con la richiesta di tutte le precauzioni possibili. Nel `.env` del Mac (copia fatta prima e poi tolta: era una seconda copia in chiaro dei segreti, V-1 del bot sulla #558): numero di prova dell'operatore (solo lì), al più 5 messaggi ogni 24 ore, pausa di 2-5 minuti, invii dalle 10 alle 19; CRM riavviato e impostazioni lette; invio ancora spento: `FATTA`.
- **CRM del Mac vuoto** (0 clienti, 0 servizi, 0 posizioni): per i messaggi servono i dati dell'operatore (decisione 43): `DEFERITA` all'operatore.
- **Note del bot sulla #558** (V-1 BASSA: stato e bacheca non nominavano la #558; V-2 COSMETICA sulla «decisione 41»): `FATTA`.
- **#557 mergiata** (ea95cc08) col merge autonomo esteso e il «mergia se tutto verde» dell'operatore: bot (pullrequestreview-6499873121) e verifica esterna (https://github.com/Gasss23/Gas/pull/557#issuecomment-8042982123) APPROVATO CON RISERVE, solo BASSE e COSMETICHE; `verifica-bot`, `unit-suite`, `handoff-check` success; nessun conflitto; token non admin: `FATTA`.
- **Mac**: `git pull --ff-only` a ea95cc08 e CRM riavviato dalla chat CRM; interruttore dell'invio spento: `FATTA`.
- **Riga di CLAUDE.md §3** (decisione 41): «Le sotto-chat chiedono i comandi a M1, non all'operatore, salvo la chat CRM, che lancia da sé i comandi del proprio lavoro (…regola 6 di `reports/lavoro_parallelo.md`).»: `FATTA`, merge all'operatore.
- **Stato e bacheca**: #557 in «Su main», riga «Sul Mac il codice è a» (ea95cc08), fatti sul Mac, riserve della #557: `FATTA`.

## Test

- Nessuna modifica al codice né ai test.

## Limiti dichiarati

- V-1 BASSA della #557 (prima riga dello script di Invio fuori dal blocco degli errori «sicuri») resta aperta: in pratica non capita (Python passa sempre un intero) e la direzione è sicura; da correggere alla prossima fetta sul codice.

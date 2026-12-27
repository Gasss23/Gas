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
- **Note del bot sulla #558 su bf5f000b** (neutral, APPROVATO CON RISERVE): V-1 BASSA (conflitto con main dopo le #542 e #555 delle chat voce): main unito nel ramo, conflitti solo nei 4 report risolti con la regola 3 di `reports/lavoro_parallelo.md`, review di merge #1104-CRM; V-2 BASSA (la regola 6 diceva ancora «va in una PR a parte»): regola 6 aggiornata; V-3 COSMETICA (stato oltre le 100 righe): non toccata, resta come nota: `FATTA`.
- **#557 mergiata** (ea95cc08) col merge autonomo esteso e il «mergia se tutto verde» dell'operatore: bot (pullrequestreview-6499873121) e verifica esterna (https://github.com/Gasss23/Gas/pull/557#issuecomment-8042982123) APPROVATO CON RISERVE, solo BASSE e COSMETICHE; `verifica-bot`, `unit-suite`, `handoff-check` success; nessun conflitto; token non admin: `FATTA`.
- **Mac**: `git pull --ff-only` a ea95cc08 e CRM riavviato dalla chat CRM; interruttore dell'invio spento: `FATTA`.
- **Riga di CLAUDE.md §3** (decisione 41): «Le sotto-chat chiedono i comandi a M1, non all'operatore, salvo la chat CRM, che lancia da sé i comandi del proprio lavoro (…regola 6 di `reports/lavoro_parallelo.md`).»: `FATTA`, merge all'operatore.
- **Stato e bacheca**: #557 in «Su main», riga «Sul Mac il codice è a» (ea95cc08), fatti sul Mac, riserve della #557: `FATTA`.

- **Note della review di merge #1104-CRM** (APPROVATO CON RISERVE, tutte BASSE): R-1104CRM-1 (#542, #554 e #555 date ancora per aperte: tolte da «PR aperte», le righe delle chat voce spostate nelle riserve con l'esito del bot sulla testa), R-1104CRM-2 (pull e riavvii dopo #542/#555 annotati in «Da fare sul Mac» per M1), R-1104CRM-3 (note tarde della #542 riportate nella sua riga), R-1104CRM-4 (handoff e diff di sessione rifatti sulla base 18645e35): `FATTA`.

- **Bot sulla #558 su 6f086074** (neutral, APPROVATO CON RISERVE, pullrequestreview-6515832634): V-1 BASSA (di nuovo in conflitto: intanto su main era entrata la #544 di M1): secondo merge di main (f02bf36f), stessi criteri della regola 3, blocco della #544 spostato da «PR aperte» alle riserve con l'esito del bot sulla sua testa, review di merge #1105-CRM; V-2 COSMETICA (stato oltre le 100 righe, righe lunghe delle chat voce): resta come nota: `FATTA`.

- **Note della review di merge #1105-CRM** (APPROVATO CON RISERVE, tutte BASSE): R-1105CRM-1 (una seconda frase «chiusa nella #560» nel blocco della #544: corretta), R-1105CRM-2 (riserve del §7 dell'handoff della #544 riportate in fondo al suo blocco), R-1105CRM-3 (riga della #558 col secondo merge e il bot su 6f086074; riga per M1 estesa alla #544), R-1105CRM-4 (riga con le altre PR aperte di altre chat): `FATTA`.

- **Terzo merge di main** (11b29f8c, con la #556 della voce, mergiata alle 00:33 del 27-12, dopo il «mergia se verde» dell'operatore): stessi criteri della regola 3, riga della #556 spostata da «PR aperte» alle riserve con l'esito del bot sulla sua testa, review di merge #1106-CRM. Bot sulla #558 su 1c2d3625 (neutral, APPROVATO CON RISERVE, pullrequestreview-6515934119): V-1 COSMETICA (ordine delle fette nell'handoff, giro su 0404da81 senza voce nel §1): corretta; V-2 COSMETICA (stato oltre le 100 righe): nota: `FATTA`.

- **Note della review di merge #1106-CRM** (APPROVATO CON RISERVE): R-1106CRM-1 BASSA (scelta sulle trascrizioni della #556 in «Da fare sul Mac»), R-1106CRM-2 BASSA (Mac già a f02bf36f dal 27-12 00:32 UTC con i riavvii: riga «Sul Mac» e voce per M1 aggiornate, resta il pull della #556), R-1106CRM-3 COSMETICA (riserve del §7 della #556 e riga della #558): `FATTA`.

## Test

- Nessuna modifica al codice né ai test del ramo CRM: il merge porta da main, identici, codice e test della voce (#542, #555), della gabbia (#544) e delle trascrizioni (#556), verificati dalla CI.

## Limiti dichiarati

- V-1 BASSA della #557 (prima riga dello script di Invio fuori dal blocco degli errori «sicuri») resta aperta: in pratica non capita (Python passa sempre un intero) e la direzione è sicura; da correggere alla prossima fetta sul codice.

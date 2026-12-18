# Ultimo report — 2026-12-18 — compiti in sottofondo nel messaggio del mattino (PR #516)

## DECISIONI UMANE RICHIESTE

1. Merge della PR #516 secondo CLAUDE.md §10 (la mergia M1). Tocca solo la notte e il modulo del sottofondo (lettura): niente cancello, firma, token o segreti.
2. Dopo il merge, sul Mac: `git pull` in `~/Gas`; nessun riavvio (il giro di notte parte da solo ogni notte col codice nuovo).
3. Facoltativa, per l'operatore: i titoli dei compiti puliti nel messaggio del mattino sarebbero un'eccezione alla sua regola della lista bianca del 10-12. Oggi non ci sono; se li vuole, è una fetta a parte.

## Esito

- **Sezione «Compiti in sottofondo» nel messaggio del mattino**: `FATTA` — riusciti e non riusciti nelle ultime 24 ore, uno in corso o no, quanti in coda, coda in pausa, «Per vederli: /coda». Solo numeri, a lista bianca; resta anche nella versione coi soli conteggi (messaggio oltre il limite di Telegram).
- **Titoli dei compiti**: `SALTATA — review #1038 R-1038-1 (media): il titolo è testo scritto dal modello, la regola dell'operatore del 10-12 lo vieta nel messaggio del mattino; M1 ha confermato la versione coi soli numeri.`
- **Compito «ricorrente»**: `SALTATA — si sovrappone al catalogo della notte (~/.gas_notte.yaml), che ripete già i lavori ogni notte; scelta presentata a M1.`
- **Riserve #1038 (R-1038-2/3/4)**: `FATTA` — test del ripiego a soli conteggi, niente «/ferma» toccabile ogni mattina, test ripuliti.

Review: #1038 e #1039 APPROVATO CON RISERVE (aperte solo cosmetiche, nello stato).

Test: notte + sottofondo + Telegram voce 841 passed; con la #515 sotto, 853 passed (prova del revisore).

Riallineamento: dopo il merge della #515 il ramo è stato rifatto con rebase sopra main e5734853 (conflitti solo in report, bacheca e memoria del revisore, uniti; codice invariato): notte + sottofondo + Telegram voce + cancello 1707 passed. Nello stato la #515 passa tra le mergiate.

## Anomalie

- Il revisore della #1038 ha applicato per errore il diff su una copia di lavoro della #515 e lo ha tolto subito; controllato: la copia era identica alla patch salvata prima.
- Il numero di review #1038 è usato due volte (notte e correzione della #515, sessioni di revisore diverse): nello stato quella della #515 è «#1038-515».

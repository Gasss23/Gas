# Ultimo report — 2026-12-19 — fatti sul Mac del pomeriggio: riavvii fatti, bot Telegram riacceso (chat CRM)

## DECISIONI UMANE RICHIESTE

1. Nessuna. Sul Mac restano il pull del codice di main dopo e1388d9b e i passi di «Pull e riavvii» in «Da fare sul Mac» di `reports/stato_progetto.md` (servizio Telegram della #503, servizio della coda della #518: passi delle altre chat).

## Esito

- **Fatti sul Mac del 19-12 pomeriggio nello stato** (CLAUDE.md §3 «Fatti sul Mac»): `FATTA` — riavvii di server voce (`com.gas.voce.server`), ascolto e CRM senza errori sul codice e1388d9b; bot Telegram trovato spento, primo riavvio fallito per `Connection reset by peer` (rete), secondo riuscito; `/clear` e `/coda` hanno risposto.
- **«Pull e riavvii» e riga «Sul Mac il codice è a…» aggiornate**: `FATTA` — riavvii del pomeriggio da rifare dopo il pull; nell'elenco di cosa porta il pull anche #529 e #530.
- **#529 segnata tra le mergiate** (V-1 BASSA del bot sulla PR #531): `FATTA` — riga in «Su main» con 5942deaf, tolta da «PR aperte», riserve e verdetto finale del bot su 36e2811a portati in «Riserve aperte»; titolo «Su main» fino a 5942deaf.
- **Tre note COSMETICHE del bot sulla PR #531 su 96d5d01b**: `FATTA` — punteggiatura dell'elenco delle mergiate, riga della #529 in «Riserve aperte» accorciata (senza frasi da PR aperta), rimando dell'handoff a b6c26ce5.

Review: nessun file del perimetro toccato, revisore non richiesto.

## Anomalie

- Il bot Telegram acceso a mano la notte si era spento senza che nessuno lo vedesse; al riavvio la prima connessione a Telegram è caduta per la rete. Col servizio della #503 ripartirebbe da solo dopo un'uscita con errore.

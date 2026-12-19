# Ultimo report — 2026-12-19 — Mac portato a e1388d9b: fatti sul Mac e riavvii che restano (chat CRM)

## DECISIONI UMANE RICHIESTE

1. Nessuna decisione nuova. Restano sul Mac i riavvii scritti in «Da fare sul Mac» → «Pull e riavvii» di `reports/stato_progetto.md`: server voce (`com.gas.voce.server`) PRIMA, poi ascolto, poi CRM; poi `/clear` e `/coda` nella chat di Telegram.

## Esito

- **Fatti sul Mac del 19-12 nello stato** (CLAUDE.md §3 «Fatti sul Mac»): `FATTA` — pull a e1388d9b con la terza stash della memoria del revisore, ascolto riavviato, bot Telegram acceso a mano dopo il pull, etichetta sbagliata data dall'agente per il server voce (`com.gas.voce` invece di `com.gas.voce.server`) e comando corretto.
- **Riga «Pull e riavvii» riscritta corta**: `FATTA` — il codice fino a e1388d9b è già sul Mac; restano solo i riavvii, in ordine. La storia della riga dal 15-12 resta in git.
- **Verdetto finale del bot sulla #500 nelle riserve** (V-1 BASSA, V-2 COSMETICA): `FATTA`.
- **Elenco delle PR aperte ricontrollato via API**: `FATTA` — #526, #519, #518, #510, #509, #507, #503, #413; #524 e #527 portate in «Su main» e le loro riserve in «Riserve aperte» (bot #528 V-1, secondo commit).
- **Riga della #493 in «Su main»**: `FATTA` — «cinque» merge di main, non quattro (bot #500 V-1 e bot #528 V-2, secondo commit).
- **Riavvii sul Mac**: `NON FATTA — li fa l'operatore` (comandi in chat e nello stato).

Review: nessun file del perimetro toccato, revisore non richiesto. Bot sulla #528 su d5f3a58b: APPROVATO CON RISERVE, V-1 e V-2 BASSE sullo stato stesso, chiuse nel secondo commit.

## Anomalie

- L'agente aveva dato all'operatore un'etichetta launchd sbagliata per il server voce (`com.gas.voce`). Quella giusta è nella lista `SERVIZI` di `scripts/voce/installa.sh` ed era già scritta nello stato: va presa da lì.

# Ultimo report — 2026-12-18 — Riserve basse della #506 nei client voce e unit systemd del bot

## DECISIONI UMANE RICHIESTE

1. Merge della PR della fetta (ramo `claude/voce-segnali-basse`) secondo CLAUDE.md §10: tocca i token di sessione, serve il secondo passaggio di M1.
2. Dopo il merge, sul Mac: `git pull` in `~/Gas`, riavvio dell'ascolto e della pagina «prova voci» se è aperta. Sul server (quando c'è): reinstallare la unit del bot.

## Esito

- **Riallineamento a main 61c650b3 (19-12, «Mergia tutte» dell'operatore, dopo il merge della #503)**: `FATTO` — merge 0aaa6c04, conflitti in report, memoria, bacheca e test (aggiunte in coda da entrambi i lati, tenute tutte); review #1037-S-merge APPROVATO CON RISERVE (R-1037Sm-1 COSMETICA, corretta). Test voice_server + voce_ascolto + server 805 passed, 2 skipped. Riga in bacheca sul falso rosso di formato del bot (#503).
- **Secondo riallineamento a main 621226cd (dopo la #519)**: `FATTO` — merge 446dd95e, conflitti solo nei report; review #1038-S-merge APPROVATO CON RISERVE (R-1038Sm-1 BASSA e R-1038Sm-2 COSMETICA sullo stato, corrette). Test telegram_voce + telegram_servizio + server 300 passed, 2 skipped.

- **Sezione che rimanda il segnale a prova di Ctrl-C (verifica esterna #506 V-1)**: `FATTA` — senza contatore: ogni sezione segna il telaio del suo metodo e conta solo finché è sulla pila del thread principale.
- **Eccezione già in volo (M1)**: `FATTA` — Ctrl-C vero e SystemExit passano; un errore normale diventa la causa del KeyboardInterrupt.
- **SIGTERM durante chiudi() (M1)**: `FATTA` — segnali trattenuti e riconsegnati dopo la POST di chiusura, tetto di 5 s.
- **Scadenza della ripetizione del lungo (M1)**: `FATTA` — si ripete solo entro VECCHIO_S da quando token() l'ha dato, una volta.
- **Attesa del segnale durante l'apertura (bot #506 V-1)**: `FATTA` — apertura con tetto totale di 10 s, lock preso prima della sezione; nuovo limite dichiarato: un'apertura servita dopo 10 s lascia una sessione aperta fino alla scadenza.
- **Nomi e log «segnali di uscita», test SIGHUP che ripristinano i gestori, condizione ridondante (bot #506 V-2, R-1025S-1/2)**: `FATTA`.
- **Unit systemd del bot sul server (bot #503 V-1, assegnata da M1)**: `FATTA` — `TimeoutStopSec=120`, `SuccessExitStatus=3`; riga in bacheca.
- **Apertura scaduta senza riapertura immediata (V-1 del bot #507, chiesta da M1 prima del merge)**: `FATTA` — codice interno -1, si aspetta RIPROVA_S invece di riaprire subito (d5c5b0ab).
- **Tetto di apertura a 15 s (V-1 della seconda passata del bot #507)**: `FATTA` — il connect dei client (10 s) scade prima del tetto, così la rete giù riapre subito (e4241786).
- **Server lento ≠ rete giù negli apri dei client (V-1 MEDIA del bot su d7656d07, check failure)**: `FATTA` — un timeout di lettura dopo il collegamento dà «apertura scaduta», lo 0 resta al collegamento fallito; log dedicato (abf3ad5a).
- **Bot #503 V-1/V-2 in `modules/telegram/bot.py` (offset all'uscita, log senza tetto)**: `DEFERITA — dopo il merge della #503`.

Review: #1027-S APPROVATO CON RISERVE (R-1027S-1 BASSA, R-1027S-2/3 COSMETICHE); #1028-S APPROVATO CON RISERVE sulla correzione della V-1 (R-1028S-1 COSMETICA, R-1028S-2 BASSA preesistente); #1029-S APPROVATO CON RISERVE sul tetto a 15 s (R-1029S-1/2 BASSE); #1031-S APPROVATO CON RISERVE sulla correzione della MEDIA (R-1031S-1 COSMETICA, R-1031S-2 BASSA). Il revisore nota che la complessità aggiunta è alta per riserve basse, ma coperta da test e senza rischi peggiori.

Test: voice_server + voce_ascolto 757 passed; con il server 789 passed, 2 skipped (revisore). Dopo la correzione della V-1: voice_server + server 372 passed, 2 skipped. Dopo il tetto a 15 s: voice_server + server + voce_ascolto 791 passed, 2 skipped.

## Anomalie

- Il codice l'ha scritto un agente esecutore nel worktree; revisore, commit, report e PR fatti da questa sessione.

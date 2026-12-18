# Ultimo report — 2026-12-18 — /fida da Telegram e contaminazione per sessione

## DECISIONI UMANE RICHIESTE

1. Merge della PR #508 (ramo `claude/fida-da-telegram`) secondo CLAUDE.md §10: è una fetta di sicurezza (cancello, firma), serve il secondo passaggio di M1.
2. Dopo il merge, sul Mac: `git pull` in `~/Gas` e riavvio del bot Telegram e del server voce (cambiano `gas.py` e `modules/telegram/bot.py`).

## Esito

- **Conferma da Telegram di un lead «non fidato» (R-1017-1, decisione di M1)**: `FATTA` — `/fida` elenca i lead non fidati, `/fida <chiave>` mette in coda la richiesta «fida_contatto» con la scheda del lead nella rilettura e i bottoni Approva/Rifiuta (va bene per M1). Alla firma il segno si toglie solo se il lead è ancora identico alla scheda. Il comando vale solo da un messaggio NUOVO dell'operatore; il modello non può chiederlo (negato prima del cancello). Il lead salvato da un inoltro resta «non fidato» senza eccezioni, come deciso da M1.
- **Riserve (1)-(3) del secondo passaggio di M1 sulla #505**: `FATTA` — (1) contaminazione per SESSIONE (fino a /clear) per inoltri e messaggi di altri membri; (2) segno legato alla scrittura nella storia; (3) segno copiato sul riepilogo della compressione.
- **Cambi di M1 del 18-12**: `FATTA` — un messaggio modificato dall'operatore contamina solo finché resta nella finestra (chiave `modificato_operatore`); alla prima contaminazione della sessione Gas avvisa una volta: «⚠ Da ora le azioni incerte vanno alla firma: nella conversazione c'è un messaggio inoltrato o di un altro membro della chat. /clear per ripulire.»
- **Bot #505 V-1 (test della ricarica) e verifica esterna #505 V-2 (test della compressione)**: `FATTA` (T105g8, T72g2).
- **Falso rosso di `scripts/bot_esito.py`**: `DEFERITA — fetta a parte dopo questa (indicazione di M1); tocca la macchina del bot, merge deciso dall'operatore`.

Review: #1019 APPROVATO CON RISERVE (fida e contaminazione per sessione), #1020 APPROVATO CON RISERVE (merge di main con #505 e #504), #1021 APPROVATO CON RISERVE (cambi di M1; riserve R-1021-1..4 chiuse nel commit dopo), #1022 APPROVATO CON RISERVE (R-1022-1 BASSA: 4 uscite d'errore con l'avviso senza un test ciascuna; R-1022-2 COSMETICA) — verdetti integrali nell'handoff.

Test: kernel 1433 PASS, 0 FAIL dopo bb20ac0f (1431 dopo le correzioni #1022); Telegram voce + notte + sottofondo + gate 1617 passed. Prima: Telegram voce + notte + sottofondo + gate + cassetta 1842 passed.

## Riallineamento a main (18-12)

- Merge di origin/main 1f654e1b (#505, #504) nel ramo, commit c0227dc2: review #1020 APPROVATO CON RISERVE (R-1020-1: stato senza la fetta, chiusa qui).
- Merge di origin/main 70ce3b92 (#506, riserve basse del SIGTERM nei client voce), commit bd5e4647: unico conflitto la memoria del revisore (unione); client voce e loro test da main, codice del ramo invariato. Review #1023-merge APPROVATO CON RISERVE (R-1023m-1 BASSA, solo report: #506 tra le mergiate con le riserve di bot e verifica esterna, riga della #504 chiusa dalla #506, «Da fare sul Mac»; chiusa qui). Test: voice_server + voce_ascolto + telegram_voce 948 passed; kernel 1431 PASS e voice_server + voce_ascolto 749 passed (revisore).

## Secondo passaggio di sicurezza di M1 sulla #508 (18-12)

- (1) MEDIA, chiave del lead nel diario: `FATTA` (bb20ac0f) — per fida_contatto nel diario solo [OK]/[KO] e la chiave solo in forma di email o telefono, mai la scheda (T130g).
- (2) BASSA, chiave e scheda nella storia: `FATTA` — l'esito firmato entra nella storia solo come notizia e presa d'atto del kernel; finestra pulita e lead confermato che resta fidato anche se il turno dopo lo tocca. Rifiuta, firma non riconosciuta e recupero tengono la loro notizia (T130h).
- (3) BASSA, avviso perso senza final/error: verificato che i tetti finiscono in «Pipeline esausta» con l'avviso; resta l'eccezione (limite dichiarato). (4) BASSA e (5) COSMETICA: nello stato.
- Review #1025 APPROVATO CON RISERVE (contaminare la finestra faceva tornare «non fidato» il lead appena confermato: cambiata strada), #1027 BOCCIATO (la notizia fissa copriva anche il Rifiuta: corretto), #1028 APPROVATO CON RISERVE (due cosmetiche).
- Bot e verifica esterna su 64bd157a: APPROVATO CON RISERVE, nessuna alta o media; riserve nello stato (bot V-1: dopo il pull un /clear nella chat).

## Limiti dichiarati

- Dopo un inoltro o un messaggio di un altro membro, fino a /clear vanno alla firma tutte le azioni incerte e ogni lead scritto nella sessione resta «non fidato» (R-1019-1, effetto voluto).
- L'avviso arriva con la risposta finale o con l'errore del turno; si perde (e non si ripete) solo se un'eccezione esce dal kernel o dal bot.
- Scheda troppo grande per Telegram → richiesta revocata; allora `gas fida-contatto` dal terminale.

## Anomalie

- File vagante `/k_main.rc` alla radice del container (fuori dal repo), non tolto per prudenza.

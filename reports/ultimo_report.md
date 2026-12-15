# Report — 2026-12-15 — Riserve minori di lezioni e rete (PR #479, sotto-chat di M1)

## DECISIONI UMANE RICHIESTE

1. Merge della PR #479. Il revisore ha dato APPROVATO tre volte (#982-LEZ-RETE, #983-LEZ-RETE, #985-LEZ-RETE-merge). Lo decide M1 secondo CLAUDE.md §10, guardando il verdetto del bot sull'head nuovo.

## Esito

Richiesta di M1, dopo il merge della #478: le riserve minori aperte nella mia area, cioè lezioni, rete e notte. Cioè la V-1 e la V-2 della #478, più le altre BASSE e COSMETICHE in «Riserve aperte».

- **V-1 della verifica esterna #478 (scartate oltre 80 caratteri)** — FATTA. `_lezione_visibile(testo, tetto)` taglia dopo aver reso visibili i codici, solo tra un pezzo e l'altro, e aggiunge «…». 80 caratteri invisibili diventano 10 codici più «…» (T80lz4).
- **V-2 della verifica esterna #478 (conteggi persi al tetto)** — FATTA. Al tetto si toglie il più vecchio tra gli avvisi senza ripetizioni taciute.
  - Limite dichiarato: se tutti hanno ripetizioni taciute, si toglie il più vecchio in assoluto.
  - Effetto dichiarato nel commento (V-2 della verifica esterna #479): due errori nuovi che si alternano si scrivono ogni volta.
- **V-1 del bot su 9860afa3 (#475): doppioni con caratteri di controllo** — FATTA. `_lezione_una_riga` toglie anche i Cc che non sono spazi e i Cs (T80lz5).
- **V-1 del bot su 35314194 (#474): test del giro che leggeva solo il sorgente** — FATTA. Gira il vero `run_bot`.
- **V-2 del bot su 35314194 (#474): test che dipendevano dall'ordine** — FATTA. Una fixture autouse in `tests/conftest.py` azzera `_avvisi_rete`.
- **V-4 della verifica esterna #474 (timeout del long-poll taciuti)** — FATTA. È una scelta voluta, scritta nel commento.
- **V-1 della verifica esterna #475 (T31g legato all'ambiente)** — FATTA. Ora segue l'ambiente.
- **V-1 del bot su 032a780e (#479): il giro dei test lasciava username e `sys.path` sporchi** — FATTA. La fixture di conftest rimette `_BOT_USERNAME`; i due test che lanciano `run_bot` copiano `sys.path`. Test nuovo che lo controlla.
- **Falso rosso del bot su 032a780e** — SEGNALATO in bacheca e a M1. La macchina del bot non si tocca qui.
  - Il verdetto era «verdetto ambiguo»: righe del verdetto che cominciano con «- Verifica esterna #478 …» vengono lette come titoli.
  - Rimedio: il commit nuovo rifà partire il bot.
- **Merge di main d1297918 (#477) nel ramo** — FATTA. Review #985-LEZ-RETE-merge APPROVATO.
- **Limiti dichiarati della #472 (emoji con ZWJ, uso privato, spazio non separabile)** — SALTATA. Sono limiti dichiarati: cambiarli è una scelta di comportamento.
- **Riserve «Notte #423 e CRM»** — SALTATA. Sono dell'area della chat CRM e non sono piccole. Quelle della notte nella mia area (#444) erano già chiuse.
- **Stato del progetto e bacheca** — FATTA.
  - Stato: #477 e #478 tra le mergiate e nel «Da fare sul Mac»; #479 e #480 in «PR aperte»; verdetti e riserve annotati.
  - Bacheca: il falso rosso.

## Prove

- Kernel: 1369 PASS, 0 FAIL. Lanciato sul primo commit; dopo cambiano solo test di pytest e un commento in bot.py.
- Suite voce della CI: 610 passed sul primo commit.
- telegram_voce: 84 passed.
- Notte: 279 passed.
- Backup + telegram_voce + notte sull'albero unito a main: 433 passed.
- Mutanti:
  - revisore: 11 su 12 (#982) e 3 su 3 (#983);
  - i miei: 4 su 4.
- Verifica esterna su 032a780e: APPROVATO CON RISERVE, 2 BASSE e 2 COSMETICHE (https://github.com/Gasss23/Gas/pull/479#issuecomment-7743098891). Ha riprodotto i numeri e ha visto i test nuovi fallire sul codice di base.

## Anomalie

- Il bot ha dato un falso rosso (vedi sopra e la bacheca).
- La numerazione del revisore: #982 e #983 esistono due volte, coi suffissi -R4 (chat R4) e -LEZ-RETE (questa). I suffissi le distinguono.

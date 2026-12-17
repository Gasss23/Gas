# Report — 2026-12-15 — Riserve minori di lezioni e rete (PR #479, sotto-chat di M1)

## DECISIONI UMANE RICHIESTE

1. Merge della PR #479. Il revisore ha dato APPROVATO cinque volte (#982-LEZ-RETE, #983-LEZ-RETE, #985-LEZ-RETE-merge, #986-LEZ-RETE, #987-LEZ-RETE). Lo decide M1 secondo CLAUDE.md §10, guardando il verdetto del bot sull'head nuovo.

## Esito

Richiesta di M1, dopo il merge della #478: le riserve minori aperte nella mia area, cioè lezioni, rete e notte. Cioè la V-1 e la V-2 della #478, più le altre BASSE e COSMETICHE in «Riserve aperte».

- **V-1 della verifica esterna #478 (scartate oltre 80 caratteri)** — FATTA. `_lezione_visibile(testo, tetto)` taglia dopo aver reso visibili i codici, solo tra un pezzo e l'altro, e aggiunge «…». 80 caratteri invisibili diventano 10 codici più «…» (T80lz4).
- **V-2 della verifica esterna #478 (conteggi persi al tetto)** — FATTA, in due passi.
  - Prima versione (#982): al tetto il più vecchio tra gli avvisi senza ripetizioni taciute.
  - La seconda verifica esterna, su 703db7fe, ha trovato una regressione (V-1 BASSA): con 50 avvisi già ripetuti, due errori nuovi alternati si scrivevano 200 volte invece di 2.
  - Versione finale (#986): al tetto si toglie prima un avviso con l'intervallo scaduto e senza taciuti; altrimenti il più vecchio, e i suoi tentativi passano nel totale di `_rete_tornata`, che resta esatto. Si perde solo il «(altre N volte)» dell'avviso tolto.
  - Test: scaduto senza taciuti tolto prima del più vecchio; i due errori alternati si scrivono una volta e il totale fa «almeno 300».
  - Il contatore era un intero con `global`, e T78p del kernel l'ha rifiutato: nel modulo del bot `global` è ammesso solo per `_voce_in_coda` e `_BOT_USERNAME` (R-730-2). Il test non è stato allargato: il contatore ora è una lista di un elemento (#987).
- **V-1 del bot su 9860afa3 (#475): doppioni con caratteri di controllo** — FATTA. `_lezione_una_riga` toglie anche i Cc che non sono spazi e i Cs (T80lz5).
- **V-1 del bot su 35314194 (#474): test del giro che leggeva solo il sorgente** — FATTA. Gira il vero `run_bot`.
- **V-2 del bot su 35314194 (#474): test che dipendevano dall'ordine** — FATTA. Una fixture autouse in `tests/conftest.py` azzera `_avvisi_rete`.
- **V-4 della verifica esterna #474 (timeout del long-poll taciuti)** — FATTA. È una scelta voluta, scritta nel commento.
- **V-1 della verifica esterna #475 (T31g legato all'ambiente)** — FATTA. Ora segue l'ambiente.
- **V-1 del bot su 032a780e (#479): il giro dei test lasciava username e `sys.path` sporchi** — FATTA.
  - La fixture di conftest rimette `_BOT_USERNAME`.
  - I due test della voce che lanciano `run_bot` copiano `sys.path` e controllano che quello vero resti intatto.
  - Anche i due test della notte copiano `sys.path` (cosmetica #983).
- **Falso rosso del bot su 032a780e** — SEGNALATO in bacheca e a M1. La macchina del bot non si tocca qui.
  - Il verdetto era «verdetto ambiguo»: righe del verdetto che cominciano con «- Verifica esterna #478 …» vengono lette come titoli.
  - Rimedio: il commit nuovo rifà partire il bot.
- **Merge di main nel ramo** — FATTA, tre volte:
  - d1297918 (#477): review #985-LEZ-RETE-merge APPROVATO;
  - ffa92163 (#468): solo documenti, fuori dal perimetro di review;
  - d441e4d4 (#484): solo documenti, fuori dal perimetro di review. La #479 era in conflitto coi report di main; stato unito a mano (#484 tra le mergiate, #485 tra le aperte).
- **Verdetti su 4d41f1ca** (prima del merge della #484): CI verde; bot APPROVATO CON RISERVE con una BASSA (etichetta della riserva sul tetto degli avvisi: era la V-2 del bot su 28c7129e, non della verifica esterna #478), corretta nella #483; terza verifica esterna APPROVATO CON RISERVE, solo una BASSA e tre COSMETICHE già dichiarate (https://github.com/Gasss23/Gas/pull/479#issuecomment-7744535245).
- **Verdetti su eb3d8bb2** (dopo il merge della #484): CI verde; check del bot failure per lo stesso falso rosso «verdetto ambiguo» (bacheca); verdetto testuale APPROVATO CON RISERVE con V-1 BASSA (un avviso scaduto che ricompare riparte da zero e i suoi tentativi di prima non entrano nel totale; c'era già prima della PR; la chiude la #483) e V-2 COSMETICA (test dello username, già #983). Rimedio al falso rosso: questo commit di soli documenti, che dà uno SHA nuovo.
- **Limiti dichiarati della #472 (emoji con ZWJ, uso privato, spazio non separabile)** — SALTATA. Sono limiti dichiarati: cambiarli è una scelta di comportamento.
- **Riserve «Notte #423 e CRM»** — SALTATA. Sono dell'area della chat CRM e non sono piccole. Quelle della notte nella mia area (#444) erano già chiuse.
- **Stato del progetto e bacheca** — FATTA.
  - Stato: #477 e #478 tra le mergiate e nel «Da fare sul Mac»; #479 e #480 in «PR aperte»; verdetti e riserve annotati.
  - Bacheca: il falso rosso.

## Prove

- Kernel: 1369 PASS, 0 FAIL sul codice finale, con T78p verde (1369/0 anche sul primo commit; 1368/1 sul commit col `global`, poi corretto).
- Suite voce della CI: 612 passed su 120db7b8. Dopo cambia solo il tipo del contatore; telegram_voce lo prova.
- telegram_voce: 85 passed.
- Notte + backup + telegram_voce nella stessa sessione: 434 passed.
- Mutanti:
  - revisore: 11 su 12 (#982), 3 su 3 (#983), 9 su 10 (#986) e 3 su 3 (#987);
  - i miei: 12 su 12.
- Verifica esterna su 032a780e: APPROVATO CON RISERVE, 2 BASSE e 2 COSMETICHE (https://github.com/Gasss23/Gas/pull/479#issuecomment-7743098891).
- Verifica esterna su 703db7fe: APPROVATO CON RISERVE, 2 BASSE e 2 COSMETICHE (https://github.com/Gasss23/Gas/pull/479#issuecomment-7743664824). La V-1 era una regressione vera ed è chiusa dalla #986.
- Tutte e due le verifiche hanno riprodotto i numeri e hanno visto i test nuovi fallire sul codice di base.

## Anomalie

- T78p era rosso su 120db7b8: né io né il revisore avevamo lanciato il kernel dopo la modifica a bot.py. Corretto in 228ca4a5; il revisore ha registrato la lezione.
- Main ha aggiunto alla #472 riserve BASSE e COSMETICHE sulle lezioni che prima non erano in «Riserve aperte»: caratteri vuoti di altre categorie, `strip()` prima del controllo, ordine dei codici. Non sono in questa PR: le propongo a M1 come fetta dopo.

- Il bot ha dato un falso rosso (vedi sopra e la bacheca).
- La numerazione del revisore: #982 e #983 esistono due volte, coi suffissi -R4 (chat R4) e -LEZ-RETE (questa). I suffissi le distinguono.

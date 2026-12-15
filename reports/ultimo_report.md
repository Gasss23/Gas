# Report — 2026-12-15 — Riserve minori di lezioni e rete (PR #479, sotto-chat di M1)

## DECISIONI UMANE RICHIESTE

1. Merge della PR #479. Il revisore ha dato APPROVATO (#982-LEZ-RETE). Lo decide M1 secondo CLAUDE.md §10, guardando il verdetto del bot.

## Esito

Richiesta di M1, dopo il merge della #478: riserve minori aperte nella mia area, cioè lezioni, rete e notte. V-1 e V-2 della #478, più le altre BASSE e COSMETICHE in «Riserve aperte».

- **Verifica esterna #478 V-1: le lezioni scartate superavano gli 80 caratteri** — FATTA.
  - `_lezione_visibile(testo, tetto)` taglia dopo aver reso visibili i codici, solo tra un pezzo e l'altro, e aggiunge «…».
  - Un ⟨U+XXXX⟩ non resta mai a metà. 80 caratteri invisibili danno 10 codici più «…», non 640 caratteri.
  - Test: T80lz4.
- **Verifica esterna #478 V-2: al tetto si perdevano i conteggi degli avvisi** — FATTA.
  - Al tetto si toglie l'avviso più vecchio tra quelli senza ripetizioni taciute.
  - Limite dichiarato: se tutti gli avvisi hanno ripetizioni taciute, si toglie il più vecchio in assoluto e il suo conteggio si perde (il totale dice «almeno»).
  - Test nuovo in `tests/test_unit_telegram_voce.py`.
- **Bot su 9860afa3 (#475) V-1: doppioni con caratteri di controllo** — FATTA.
  - `_lezione_una_riga` toglie anche i controlli che non sono spazi (U+0001, U+007F) e i surrogati isolati.
  - Test: T80lz5.
- **Bot su 35314194 (#474) V-1: il test del giro leggeva solo il sorgente** — FATTA.
  - Ora gira il vero `run_bot`, col vero `_tg_post` e il filtro: tre getUpdates falliti, una risposta, poi Ctrl-C.
- **Bot su 35314194 (#474) V-2: l'esito dei test dipendeva dall'ordine** — FATTA.
  - Una fixture autouse in `tests/conftest.py` azzera `_avvisi_rete` per ogni test pytest.
- **Verifica esterna #474 V-4: si tacciono anche i timeout del long-poll** — FATTA.
  - È una scelta voluta, ora scritta nel commento: un timeout di getUpdates (60 s chiesti, 70 s di attesa) vuol dire rete che non risponde.
- **Verifica esterna #475 V-1: T31g dipendeva dall'ambiente** — FATTA.
  - `available` è atteso solo se numpy e fastembed ci sono.
- **Limiti dichiarati della #472 (emoji con ZWJ, uso privato, spazio non separabile)** — SALTATA.
  - Sono limiti dichiarati, non difetti. Cambiarli è una scelta di comportamento.
- **Riserve «Notte #423 e CRM» (R-876-2, bot su 1207b3ef V-1, R-868-3)** — SALTATA.
  - Sono dell'area della chat CRM (tag e notifiche, lock della scheda) e non sono piccole.
  - Le riserve della notte nella mia area (#444) erano già tutte chiuse.
- **Stato del progetto** — FATTA.
  - #478 tra le mergiate e nel «Da fare sul Mac».
  - #479 in «PR aperte».
  - Riserve chiuse annotate.

## Prove

- Kernel: 1369 PASS, 0 FAIL.
- Suite voce della CI: 610 passed.
- Notte: 279 passed.
- telegram_voce: 83 passed.
- Revisore #982-LEZ-RETE: APPROVATO, 11 mutanti uccisi su 12. Quello che sopravvive, «fixture tolta», è igiene contro l'ordine dei test.
- I miei mutanti: `_rete_tornata()` tolta dal giro e tetto che torna al più vecchio in assoluto. Tutti e due fanno fallire un test.

## Anomalie

- Mentre girava la suite del kernel, il proxy ha rifiutato `cas-server.xethub.hf.co` (download del modello di fastembed). È l'ambiente, non è una regressione: T31g è passato.

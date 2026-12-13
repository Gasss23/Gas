# Report — 2026-12-13 — Bot Telegram: avvisi di rete ripetuti del giro taciuti (PR #474, sotto-chat di M1)

## DECISIONI UMANE RICHIESTE

1. Merge della PR #474: revisore APPROVATO (#967-RETE). Lo decide M1 secondo CLAUDE.md §10, guardando il verdetto del bot.

## Esito

Richiesta di M1: la prossima voce utile della roadmap, senza decisioni dell'operatore e senza toccare i file delle PR aperte (#468-#473). La voce scelta all'inizio, R-224-2 (nome del compito con spazio o punto finale), era già chiusa nel codice: `_NOME_RE` accetta solo a-z, 0-9, _ e -. Scelta quindi la §5.5 «avvisi di rete del bot a riposo».
- **Avvisi ripetuti taciuti** — FATTA. Un filtro sul registro del bot (`_FiltroRete`) agisce solo sugli avvisi di `getUpdates` per rete giù o HTTP 5xx: lo stesso avviso si scrive una volta, poi al massimo una ogni 10 minuti col numero di quelli taciuti. Tetto di 50 avvisi ricordati.
- **Rete tornata** — FATTA. Il giro scrive «di nuovo raggiungibile», a WARNING, perché il registro di Gas scrive da WARNING in su.
- **Invariati** — gli HTTP 4xx, gli altri metodi, `_tg_post` e la chiamata del giro. Il thread della voce e i test che pilotano il giro non cambiano.
- **Test** — FATTA, prima del codice: 6 test nuovi in `tests/test_unit_telegram_voce.py`. Kernel 1353 PASS, 0 FAIL; voce 607 passed; notte 279 passed.
- **Revisore** — #965-RETE BOCCIATO: la logica nuova entrava nel thread della voce e faceva fallire il test T78p. #966-RETE BOCCIATO: i test che pilotano il giro non uscivano più. #967-RETE APPROVATO (filtro sul registro, come proposto dal revisore).

## Anomalie

- Il ramo si chiama `claude/notte-nome-compito` per la prima scelta, R-224-2, che era già chiusa.

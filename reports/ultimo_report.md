# Report — 2026-12-15 — Cosmetiche aperte di #474 e #475 (PR #478, sotto-chat di M1)

## DECISIONI UMANE RICHIESTE

1. Merge della PR #478: revisore APPROVATO (#972-RETE-LEZ). Lo decide M1 secondo CLAUDE.md §10, guardando il verdetto del bot.

## Esito

Richiesta di M1: la prossima voce utile della roadmap, senza decisioni dell'operatore e senza toccare la #468.
- La voce §5.5 «registro che cresce: rotazione» — SALTATA. `gas_debug.log` ruota già (`RotatingFileHandler`, 5 MB). Gli altri registri, cioè i log dei servizi launchd e `.gas_tokens.jsonl`, sono più file con scelte di conservazione: non è una fetta senza decisioni.
- **Filtro degli avvisi di rete con try (§9, cosmetica #967)** — FATTA. Se il filtro sbaglia, l'avviso passa com'è.
- **Tetto degli avvisi che toglie solo il più vecchio (verifica esterna #474 V-2)** — FATTA.
- **Taglio delle lezioni scartate prima dei codici (cosmetica #971)** — FATTA.
- **T68w2: `_lezione_visibile` usa le categorie importate (cosmetica #970)** — FATTA. Rafforza solo il test.
- **Test** — due nuovi per il bot (rossi prima del codice), T80lz4 e T68w2. Kernel 1367 PASS, 0 FAIL; voce 609 passed; notte 279 passed.
- **Revisore** — #972-RETE-LEZ APPROVATO, 5 mutanti uccisi su 5.

## Anomalie

- Nessuna.

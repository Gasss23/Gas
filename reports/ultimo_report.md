# Report — 2026-12-14 — Lezioni: riserve della #472 (PR #475, sotto-chat di M1)

## DECISIONI UMANE RICHIESTE

1. Merge della PR #475: revisore APPROVATO (#970-LEZ). Lo decide M1 secondo CLAUDE.md §10, guardando il verdetto del bot.

## Esito

Richiesta di M1: la prossima voce utile della roadmap senza decisioni dell'operatore («il V-1 della #472 su `_stampa_riflessione` va bene»).
- **V-1 della verifica esterna #472** — FATTA.
  - In `rifletti` il controllo dei doppioni passa da `_lezione_una_riga`: una lezione vecchia con caratteri di formato conta come la stessa lezione scritta pulita.
  - `_stampa_riflessione` mostra le lezioni proposte con `_lezione_visibile`.
- **Cosmetiche #964** — FATTA.
  - Fonte unica delle categorie: `CATEGORIE_VIETATE_LEZIONE` pubblica in `modules/memory/store.py`, usata da `gas.py`.
  - Il test della riga della riflessione è T80lz.
  - In T68t un caso che solleva dà un FAIL leggibile.
- **Finding BASSE del bot su 1c715ff7** — FATTA.
  - V-1: anche le lezioni scartate si stampano con `_lezione_visibile` (T80lz3).
  - V-2: `esistenti.add` passa da `_lezione_una_riga`. È equivalente, perché `_analizza_riflessione` unisce già gli spazi; T80lz2 resta come test di non regressione.
  - Review #971-LEZ APPROVATO. Kernel 1365 PASS, 0 FAIL.
- **Test** — T68w (fonte unica) e T80lz (nota della riflessione, doppione, stampa). Kernel 1363 PASS, 0 FAIL; notte 279 passed.
- **Revisore** — #970-LEZ APPROVATO, 4 mutanti su 6 uccisi. Le due cosmetiche sui test sono nello stato.
- **Stato** — le riserve della #472 sono segnate chiuse dalla #475. Le «PR aperte» sono quelle di GitHub: #468, #475, #413.

## Anomalie

- Il primo giro dei test nuovi si è fermato su T68w (attributo ancora assente). Ora T68w usa getattr, così dà un FAIL senza fermare la suite.

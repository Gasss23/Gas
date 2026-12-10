# Ultimo report — 2026-12-10 — R-412-1: parole vuote nella ricerca della memoria (sotto-chat di M1)

## DECISIONI UMANE RICHIESTE

1. **Merge della PR #458** (https://github.com/Gasss23/Gas/pull/458): lo fa M1, secondo CLAUDE.md §10. Nessuna decisione di merito.

## Esito per fetta

Scope dato da M1: una voce della roadmap fuori da R6 e R9, non di sicurezza, senza decisioni dell'operatore. Scelta: R-412-1 BASSA, figlia di R-fts-1 (`reports/stato_storico.md:1422`): «si tengono le prime 12 parole (stopword incluse)».
- **Secondo riallineamento a main 905b1a2f** (#454, #444) — FATTA su richiesta di M1. Merge `8fa648b3`, conflitti nello stato, nella memoria e nei report (regola 3). Review #959-FTS-merge APPROVATO. Test sull'albero unito: notte 279 passed, kernel 1304 PASS, 0 FAIL.
- **Riallineamento a main b522727c** — FATTA su richiesta di M1 (l'operatore ha già detto sì al merge). Merge `c28eae1e`: conflitti nei report, nella memoria del revisore, in `reports/roadmap.md` (riga di R-fts-1: formato di main con R-412-1 chiusa) e in `reports/stato_progetto.md` (PR mergiate tolte dalle aperte, lista delle mergiate estesa). Review #957-FTS-merge APPROVATO CON RISERVE: R-957-1 (doppione ereditato nella memoria) chiusa dal commit della memoria `e0022537`. Suite kernel sul merge: 1289 PASS, 0 FAIL.
- **Parole vuote fuori dalla ricerca** — FATTA. Le parole vuote italiane, cioè articoli, preposizioni, congiunzioni, ausiliari ed elisioni, non entrano più nella ricerca del diario e della conoscenza e non consumano il tetto di 12 parole. Nel diario le parole sono in AND: prima «di» o «il» restringevano i risultati («il contratto di Gialli» passava da 0 a 1 risultato).
- **Sigle maiuscole** — FATTA (R-940-1, R-941-1). Un token di almeno 2 caratteri tutto maiuscolo, uguale a una parola vuota (AI, SUI, DAI), resta nella ricerca se il testo non è tutto in maiuscolo. «È», «L'» o «E» a inizio frase restano parole vuote. Revisore: #940 e #941 APPROVATO CON RISERVE (chiuse nello stesso diff), #942 APPROVATO.
- **Query fatta solo di parole vuote** — si tengono quelle, così la ricerca non resta a vuoto.

## Test

`tests/test_unit_kernel.py`: da 1225 a 1227 PASS, 0 FAIL (T95b, T95c nuovi).

## Anomalie

Nessuna.

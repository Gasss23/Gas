# Ultimo report — 2026-12-17 — Prova M1 come compito lungo (R7 fetta 6)

## DECISIONI UMANE RICHIESTE

1. Merge della PR #488 (https://github.com/Gasss23/Gas/pull/488), riallineata a main 57bb9871, dopo bot e verifica esterna sul nuovo head. Poi riallineo #490, #491, #494 in catena.
2. Decisione 11 di `reports/stato_progetto.md`: col default di 2 continuazioni un compito in sottofondo può costare fino a 31 chiamate al forte invece di 11 (dentro il tetto del giorno e la durata massima di un'ora). Applicata, da confermare; `GAS_SOTTOFONDO_CONTINUAZIONI=0` torna a prima.

## Esito

FATTA. Ramo `claude/prova-m1-autonomia` da main `56ea462f` (dopo il merge della #481), riallineato a main `5c90f36a` (#480, #485) e poi a main `57bb9871` (#483, #487, #489); PR #488 con l'etichetta `verifica`. Compito di M1 del 17-12, priorità dell'operatore «autonomia di lavoro»: far riuscire da sola la prova M1 della roadmap («trova 10 potenziali clienti di tipo X e salvali in rubrica con la fonte», zero domande) come compito lungo del direttore v2 (R7); farla girare in locale con un cervello finto, trovare dove Gas si ferma e correggere il primo ostacolo vero.

## Esito per fetta

1. **Prova M1 in locale**: FATTA. Script nello scratchpad, non nel repo; dati inventati, niente rete. Percorso: richiesta a voce → `in_sottofondo` → piano del forte → turno con gli strumenti → avviso finale. Tre modi di lavorare del modello finto: chiamate raggruppate (6 chiamate, riuscita), medie (9 chiamate, riuscita), un contatto per risposta (al tetto: 7 contatti su 10, compito «non riuscito», passi 4 e 5 non segnati).
2. **Primo ostacolo vero, R7 fetta 6**: FATTA. Il compito in sottofondo era UN turno, quindi al più 10 chiamate al modello (CLAUDE.md §8): al tetto chiudeva «ko» anche se piano e `segna_passo` dicevano a che punto era (la ripresa scatta solo se il processo muore). Ora il kernel segnala `turno_al_tetto_chiamate` (gas.py, tre punti del tetto); se un turno finisce le chiamate e ha segnato almeno un passo, il compito continua in un turno nuovo dal primo passo da fare, o per la sola risposta finale se i passi sono tutti segnati. Al più `GAS_SOTTOFONDO_CONTINUAZIONI` volte (default 2, tetto 5, 0 = come prima). Mai senza piano, senza avanzamento, per altri errori, se fermato dall'operatore o chiuso da altri. La nota della continuazione elenca le azioni già alla firma (solo nomi). Avviso finale con «(in N turni)». Il tetto §8 per turno non cambia.
3. **Test**: FATTA. 24 nuovi in `tests/test_unit_sottofondo.py`, tra cui due round-trip della prova M1 col kernel vero e il forte finto (10 contatti con la fonte, zero firme, avviso «(in 2 turni)»); T129a-d in `tests/test_unit_kernel.py` (erano T127a-d: rinominati nel riallineamento, perché main ha ora il suo T127) (T127c e T127d provano da soli i due controlli del tetto). Controprove: con le continuazioni spente o con la vecchia condizione `0 <` i test relativi falliscono.
4. **Review**: #991-R7 APPROVATO CON RISERVE (R-991R7-1 falso «non riuscito» se l'ultimo passo arriva alla decima chiamata, R-991R7-2 firme già chieste, R-991R7-3 test: chiuse nella fetta; R-991R7-4 COSMETICA dichiarata); #992-R7 APPROVATO; merge di main #993-R7-merge APPROVATO CON RISERVE (due COSMETICHE nei report, corrette o dichiarate).
5. **Merge di origin/main `5c90f36a`** (#480, #485): FATTA. Conflitti solo nei report.
6. **V-1 BASSA del bot sull'head de3bcdaf della #481**: FATTA, registrata nello stato (`ls | grep` resta nel diario come `ls ¦ grep`).
7. **`in_sottofondo` anche da Telegram**: DEFERITA — è il secondo ostacolo, fetta successiva.
8. **Strumento web per la prova M1**: DEFERITA — accendere il browser sul server è una decisione dell'operatore (roadmap R6).
9. **Prova dal vero sul Mac col forte vero**: DEFERITA — si fa sul Mac dopo il merge.

## Cosa blocca ancora la prova M1

1. `in_sottofondo` è offerto solo nei turni a voce: scritta su Telegram la prova è un turno normale di 10 chiamate, senza piano né continuazione.
2. Niente strumento web: le fonti sono file già nella cartella di Gas.
3. Prova dal vero sul Mac col forte vero (`claude -p`): non fatta.

## Test

- Kernel: 1400 PASS, 0 FAIL (main 57bb9871: 1396; prima del riallineamento 1388 su main 56ea462f: 1384).
- Sottofondo: 239 passed (main: 215). Primo giro, con notte, telegram_voce, voice_server, voice_contesto, server e gate: 1734 passed, 2 skipped. Dopo il merge: verifica_bot, gasmerge e sottofondo 1406 passed.

## Anomalie

- Riallineamento a main 57bb9871 (#483, #487, #489): conflitti nella coda di `tests/test_unit_kernel.py` (due blocchi «T127»: il mio è diventato T129), nella memoria del revisore e nei report; review #1003-R7-merge APPROVATO CON RISERVE (solo stato: riserve di #487 e #483 riportate nello stato). Sottofondo, telegram_voce e cancello 1220 passed.
- Main si è mosso due volte durante la fetta (#480, #485): riallineata col merge 4804189b.

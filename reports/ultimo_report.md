# Ultimo report — 2026-12-17 — Prova M1 come compito lungo (R7 fetta 6)

## Esito

FATTA. Ramo `claude/prova-m1-autonomia` da main `56ea462f` (dopo il merge della #481). Compito di M1 del 17-12, priorità dell'operatore «autonomia di lavoro»: far riuscire da sola la prova M1 della roadmap («trova 10 potenziali clienti di tipo X e salvali in rubrica con la fonte», zero domande) come compito lungo del direttore v2 (R7); farla girare in locale con un cervello finto, trovare dove Gas si ferma e correggere il primo ostacolo vero.

## Cosa ho fatto

1. **Prova M1 in locale** (script nello scratchpad, non nel repo; dati inventati, niente rete): richiesta a voce → `in_sottofondo` → piano del forte → turno con gli strumenti → avviso finale. Tre modi di lavorare del modello finto: chiamate raggruppate (6 chiamate, riuscita), medie (9 chiamate, riuscita), un contatto per risposta (al tetto: 7 contatti su 10, compito «non riuscito», passi 4 e 5 non segnati).
2. **Primo ostacolo vero**: il compito in sottofondo è UN turno, quindi al più 10 chiamate al modello (CLAUDE.md §8). Al tetto il compito chiudeva «ko» anche se piano e `segna_passo` dicevano a che punto era; la ripresa (fetta 1) scatta solo se il processo muore.
3. **Correzione (R7 fetta 6)**: il kernel segnala `turno_al_tetto_chiamate` (gas.py, tre punti del tetto). Se un turno del compito finisce le chiamate a metà piano e ha segnato almeno un passo, il compito continua in un turno nuovo dal primo passo da fare, al più `GAS_SOTTOFONDO_CONTINUAZIONI` volte (default 2, tetto 5, 0 = come prima). Non continua senza piano, senza avanzamento, per altri errori, se fermato dall'operatore o chiuso da altri. Avviso finale con «(in N turni)». Il tetto §8 per turno non cambia.
4. **Test**: 18 nuovi in `tests/test_unit_sottofondo.py`, tra cui il round-trip della prova M1 col kernel vero e il forte finto (9 contatti al tetto, il decimo nella continuazione, zero firme, 10 contatti con la fonte); T127a/b in `tests/test_unit_kernel.py`. Controprova: con `GAS_SOTTOFONDO_CONTINUAZIONI=0` i due test di continuazione falliscono.
5. Stato e roadmap aggiornati; registrata nello stato la V-1 BASSA del bot sull'head de3bcdaf della #481 (`ls | grep` resta nel diario come `ls ¦ grep`).

## Cosa blocca ancora la prova M1

1. `in_sottofondo` è offerto solo nei turni a voce: scritta su Telegram la prova è un turno normale di 10 chiamate, senza piano né continuazione.
2. Niente strumento web: le fonti sono file già nella cartella di Gas. Il browser senza schermo è spento; accenderlo sul server è una decisione dell'operatore (roadmap R6).
3. Prova dal vero sul Mac col forte vero (`claude -p`): non fatta.

## Cosa deve fare M1 / l'operatore

1. M1: verifica esterna e merge della PR (etichetta `verifica`).
2. Dopo il merge, sul Mac: `git pull` in `~/Gas` e riavvio del server voce (il compito in sottofondo parte da lì).

## Anomalie

- Nessuna. Limiti dichiarati nello stato (voce «R7»).

# Ultimo report — 2026-12-17 — Prova M1: #488, #490 e robustezza con comando prova-m1 (#491)

## DECISIONI UMANE RICHIESTE

1. Merge, in quest'ordine, delle PR #488 (https://github.com/Gasss23/Gas/pull/488), #490 (https://github.com/Gasss23/Gas/pull/490) e #491 (https://github.com/Gasss23/Gas/pull/491), impilate. Tutte con riserve: il merge lo decide l'operatore.
2. Lettura del web per la prova M1 (domanda passata a M1 per l'operatore): dopo una pagina già letta, le letture successive (a) sempre alla firma, (b) libere solo verso una lista di siti scelti dall'operatore (consigliata), (c) sempre libere? E serve un servizio di ricerca web con chiave?
3. #488: il primo commento di verifica esterna (issuecomment-7817847220) contiene per errore il testo della verifica della #467; quello valido è issuecomment-7818019986. Toglierlo o lasciarlo: decide M1.

## Esito

FATTA. Sotto-chat di M1 sulla prova M1 della roadmap («trova 10 potenziali clienti di tipo X e salvali in rubrica con la fonte», zero domande), priorità dell'operatore del 17-12. Tre fette impilate: #488 (continuazione oltre le 10 chiamate), #490 (`in_sottofondo` da Telegram e terminale), #491 (robustezza e comando `prova-m1`).

## Esito per fetta

1. **#488, R7 fetta 6**: FATTA (CI verde; bot e verifica esterna con riserve, nello stato).
2. **#490, `in_sottofondo` da Telegram e terminale**: FATTA (CI verde; bot e verifica esterna con riserve: chiuse nella #491, salvo quelle dichiarate).
3. **#491, varianti cattive della prova M1 col forte finto**: FATTA. Crash e ripresa, tetto del giorno, contatti doppi, file enorme reggono. Il primo che rompeva lo «zero domande»: il modello che chiude con una domanda → compito «riuscito» con 0 contatti. Corretto: nota «lavori da solo, nessuno risponde» in ogni turno e turno di sollecito se restano passi prima dell'ultimo (stesso tetto delle continuazioni); il piano non contiene passi che chiedono conferme.
4. **#491, comando `python gas.py prova-m1 <file-fonti> [tipo]`**: FATTA. Cartella a parte (la rubrica vera non cambia), compito nel processo vero `gas.py sottofondo <id>` senza Telegram, Ctrl-C ferma anche il compito, consumo sommato al salvavita vero, esito stampato. File d'esempio `reports/prova_m1/fonti_esempio.csv` (palestre inventate).
5. **#491, riserve della #490**: FATTA. `accoda(voce=False)` di default (bot V-1), commento del cancello (bot V-2), test a testo con lettura vera → alla firma (verifica esterna V-1, T105g2).
6. **Review della #491**: #998-R7, #999-R7, #1000-R7 APPROVATO CON RISERVE. Chiuse la MEDIA (risposta del primo turno che non arrivava: ora la nota del sollecito lo dice) e le BASSE del comando (figlio vero, conto vero, token, conteggio dei contatti, Ctrl-C). Aperte nello stato: R-1000R7-1 BASSA (terminale chiuso durante la prova), R-999R7-2 BASSA, cosmetiche.
7. **Campi sporchi in rubrica** (invisibili e bidi nel nome, note senza tetto): DEFERITA — modulo della memoria (R6), altra fetta; nello stato.
8. **Strumento web**: DEFERITA — decisione dell'operatore (punto 2 sopra).
9. **Prova dal vero sul Mac**: DEFERITA — dopo i merge, col comando `prova-m1` (stato, «Da fare sul Mac»).

## Test

- Kernel: 1393 PASS, 0 FAIL (main 5c90f36a: 1384; #488: 1388; #490: 1392).
- Sottofondo: 271 passed (main: 215; #488: 239; #490: 252). Cancello: 854 passed. Notte, telegram_voce, voice_server, voice_contesto, server, gate e manutenzione: 1552 passed, 2 skipped (prima delle ultime correzioni del comando, che non toccano quelle suite).

## Anomalie

- La prima verifica esterna della #488 ha pubblicato il testo di una verifica vecchia (#467), preso da un file rimasto nello scratchpad: file spostati via, verifica rifatta (commento valido issuecomment-7818019986).
- #489 (altra chat) tocca la coda di `tests/test_unit_kernel.py` come #488/#490: conflitto probabile al secondo merge (bacheca).

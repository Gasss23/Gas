# Ultimo report — 2026-12-17 — Prova M1: R7 fetta 6 (#488) e `in_sottofondo` da Telegram (#490)

## DECISIONI UMANE RICHIESTE

1. Merge della PR #488 (https://github.com/Gasss23/Gas/pull/488, verde e pronta), poi della PR #490 (https://github.com/Gasss23/Gas/pull/490), riallineata sulla #488 riallineata a main 57bb9871. La #490 ha una MEDIA della sua verifica esterna (chiusa nella #491): decide l'operatore o si mergia insieme alla catena.
4. Decisione 12 di `reports/stato_progetto.md` (`in_sottofondo` a testo senza firma a finestra pulita): applicata da M1, da confermare dall'operatore.
2. Decisione 11 di `reports/stato_progetto.md` (fino a 31 chiamate al forte per compito invece di 11): M1 il 17-12 l'ha confermata e la scrive all'operatore.
3. #488: il primo commento di verifica esterna (issuecomment-7817847220) contiene per errore il testo della verifica della #467; quello valido è issuecomment-7818019986. Toglierlo o lasciarlo: decide M1.

## Esito

FATTA. Sessione della sotto-chat di M1 sulla prova M1 della roadmap («trova 10 potenziali clienti di tipo X e salvali in rubrica con la fonte», zero domande), priorità dell'operatore del 17-12 «autonomia di lavoro». Due fette: #488 (ramo `claude/prova-m1-autonomia`, da main `56ea462f`, riallineato a `5c90f36a`) e #490 (ramo `claude/sottofondo-da-telegram`, impilato sulla #488).

## Esito per fetta

1. **Prova M1 in locale col forte finto**: FATTA. Script nello scratchpad, non nel repo; dati inventati, niente rete. Col modello che salva un contatto per risposta il compito finiva le 10 chiamate di un turno con 7 contatti su 10 e chiudeva «non riuscito».
2. **#488, R7 fetta 6** (continuazione oltre le 10 chiamate di un turno se il piano avanza): FATTA. Review #991-R7, #992-R7, merge #993-R7-merge. CI verde, bot APPROVATO CON RISERVE (V-1 BASSA decisione 11, V-2 COSMETICA chiusa nella #490), verifica esterna APPROVATO CON RISERVE (V-2 BASSA chiusa in parte nella #490, le altre dichiarate).
3. **#490, `in_sottofondo` da Telegram e terminale**: FATTA. Offerto in ogni turno dell'operatore (voce, Telegram, terminale), mai nei turni effimeri, nel giro notturno né dentro il compito; negato prima del cancello dove non è offerto; flag azzerato a fine turno. Il compito ricorda se è nato a voce: alla fine si leggono a voce solo quelli (i compiti scritti, con i dati dei contatti, restano solo nell'avviso Telegram). Descrizione dello strumento col limite delle 10 risposte.
4. **#490, riserve della #488**: FATTA. Continuazioni contate per il compito anche dopo una ripresa (`<id>.turni`, V-2 del bot e R-991R7-4); la nota della continuazione dice gli strumenti già usati (V-2 della verifica esterna).
5. **Review della #490**: #994-R7 APPROVATO CON RISERVE (R-994R7-1 MEDIA, R-994R7-2 e R-994R7-3 BASSE: chiuse nella fetta), #995-R7 APPROVATO CON RISERVE (R-995R7-1 BASSA, R-995R7-2 e R-995R7-3 COSMETICHE dei test: dichiarate nello stato).
6. **Strumento web per la prova M1**: DEFERITA — accendere il browser sul server è una decisione dell'operatore (roadmap R6).
7. **Prova dal vero sul Mac col forte vero e Telegram vero**: DEFERITA — dopo il merge di #488 e #490.

## Cosa blocca ancora la prova M1

1. Niente strumento web: le fonti sono file già nella cartella di Gas.
2. Prova dal vero sul Mac (forte vero, Telegram vero): non fatta.

## Test

- Kernel: 1392 PASS, 0 FAIL (main 5c90f36a: 1384; #488: 1388).
- Sottofondo: 252 passed (main: 215; #488: 239).
- Con notte, telegram_voce, voice_server, voice_contesto, server, gate e manutenzione: 1552 passed, 2 skipped. Il revisore #995-R7 sull'indice: voice_server, voice_contesto, notte e telegram_voce 615 passed; cassetta, voce_ascolto, gate e manutenzione 1550 passed.

## Anomalie

- Riallineamento: la #488 è stata riallineata a main 57bb9871 (#483, #487, #489; il blocco T127 della #488 è diventato T129) e poi mergiata in questo ramo (review #1004-R7-merge APPROVATO CON RISERVE, solo stato: verdetti di bot e verifica esterna sull'head 4940abc0 della #490 ora nello stato). Kernel 1404 PASS, 0 FAIL (main 57bb9871: 1396); sottofondo, telegram_voce e cancello 1233 passed.
- La prima verifica esterna della #488 ha pubblicato sulla PR il testo di una verifica vecchia (#467), preso da un file rimasto nel mio scratchpad. File spostati via; verifica rifatta con un agente nuovo (commento valido issuecomment-7818019986).
- #489 (altra chat) tocca anche la coda di `tests/test_unit_kernel.py`: conflitto probabile al secondo merge (bacheca).

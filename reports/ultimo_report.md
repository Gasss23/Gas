# Ultimo report — 2026-12-18 — #490 riallineata a main 83df60eb (dopo il merge della #488)

## DECISIONI UMANE RICHIESTE

1. Merge della PR #490 (https://github.com/Gasss23/Gas/pull/490) dopo CI, bot e verifica esterna sull'head nuovo, secondo la regola di CLAUDE.md §10. La V-2 MEDIA della verifica esterna su ef046378 è la decisione 12, decisa da M1 su delega il 17-12; la V-1 MEDIA (conflitto con main) è chiusa da questo riallineamento.
2. Decisione 12 di `reports/stato_progetto.md` (`in_sottofondo` a testo senza firma a finestra pulita): decisa da M1 su delega, 17-12; l'operatore può cambiarla. Il testo dice anche il limite R-1006R7M-2 (chat ammesse con più persone o messaggi inoltrati).

## Esito

FATTA. Sotto-chat di M1, catena della prova M1 (#488 → #490 → #491 → #494). La #488 è mergiata (83df60eb). La #490 è riallineata: merge della #488 riallineata da M1 a main 3cd44faf (porta #492 e #495), poi merge di main 83df60eb senza modifiche di contenuto.

## Esito per fetta

1. **Merge della #488 riallineata (83d16430)**: FATTA. Codice tutto da main (#495: `modules/telegram/bot.py`, `tests/test_unit_telegram_voce.py`; #492: CLAUDE.md); conflitti solo nei report (memoria e bacheca per unione, stato a mano). Review #1006-R7-merge APPROVATO CON RISERVE.
2. **Merge di main 83df60eb**: FATTA. Nessuna modifica di contenuto (main = #488, già nel ramo).
3. **Stato**: FATTA. #488, #492 e #495 tra le mergiate; PR aperte ricontrollate via API (la versione della #488 elencava ancora #483, #485 e #495; aggiunta la #497); R-1003R7M-1 chiusa dalla #495; decisione 12 «decisa da M1 su delega»; nelle riserve R7 i verdetti di bot e verifica esterna su ef046378 e del bot #488 su 83d16430.
4. **Verifica esterna sull'head nuovo**: DEFERITA — si lancia dopo il push.
5. **Strumento web per la prova M1**: DEFERITA — decisione dell'operatore (roadmap R6).
6. **Prova dal vero sul Mac**: DEFERITA — dopo il merge della catena.

## Test

- Kernel: 1404 PASS, 0 FAIL (come prima del riallineamento: la #495 non tocca il kernel).
- Sottofondo, telegram_voce e gate: 1253 passed (+20 test di telegram_voce dalla #495).
- Revisore #1006 sull'indice: in più voice_server/stt/tts/contesto/prova_voci e notte, 806 passed.

## Anomalie

- La review di questo merge è stata scritta dal revisore come #1005-R7-merge; il #1005 era già usato dalla review del merge della #491 (non ancora pushato): rinumerata #1006 nella memoria e nello stato (nota nel §4 dell'handoff, verdetto incollato com'è).
- Main si è mosso due volte durante il lavoro (#492, #495, poi #488): la verifica esterna su ef046378 lo ha segnalato (V-1 MEDIA), chiusa qui.

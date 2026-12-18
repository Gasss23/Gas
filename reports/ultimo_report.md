# Ultimo report — 2026-12-18 — #491 riallineata sulla #490 riallineata a main 83df60eb

## DECISIONI UMANE RICHIESTE

1. Merge, in quest'ordine, della PR #490 (https://github.com/Gasss23/Gas/pull/490) e della PR #491 (https://github.com/Gasss23/Gas/pull/491), secondo la regola di CLAUDE.md §10. La #491 ha una MEDIA chiusa solo nella #494 (verifica esterna su a443e1ca V-1: falsa «RIUSCITA» del comando `prova-m1` con contatti inventati): la prova sul Mac va fatta dopo la #494.
2. Lettura del web per la prova M1 (domanda passata a M1 il 17-12): sempre alla firma, libera solo verso siti scelti, o sempre libera?
3. Decisione 12 (`in_sottofondo` a testo senza firma a finestra pulita, #490): decisa da M1 su delega, 17-12; l'operatore può cambiarla.

## Esito

FATTA. Sotto-chat di M1, catena della prova M1 (#490 → #491 → #494; #488 mergiata il 18-12, 83df60eb). La #491 è riallineata due volte sulla #490: a ef046378 (main 57bb9871) e a 70157977 (main 83df60eb, con #492, #495 e #488).

## Esito per fetta

1. **Merge della #490 a ef046378**: FATTA (62709c8d). Conflitti solo nei report; review #1005-R7-merge APPROVATO CON RISERVE. Kernel 1405 PASS, sottofondo + telegram_voce + gate 1252 passed.
2. **Merge della #490 a 70157977**: FATTA (2afa4288). Codice tutto da main (#495 in `modules/telegram/bot.py` e nei test voce; #492 in CLAUDE.md); conflitti solo nei report; review #1007-R7-merge APPROVATO CON RISERVE con due sonde sull'interazione tra firme a voce della #495 e richieste del sottofondo (lato prudente). Kernel 1405 PASS, le stesse suite 1272 passed.
3. **Stato**: FATTA. Verdetti di bot e verifica esterna sull'head a443e1ca della #491 nelle riserve R7 (R-1007R7M-1 MEDIA della review, chiusa); la prova sul Mac indicata «dopo #490, #491 e #494»; roadmap R7, PR aperte e date corrette.
4. **Verifica esterna sull'head nuovo**: DEFERITA — si lancia dopo il push.
5. **#494 (rubrica pulita, conteggio della prova) con V-1/V-2/V-3 della sua verifica esterna**: DEFERITA — prossima fetta, impilata su questa.

## Test

- Kernel: 1405 PASS, 0 FAIL (main 83df60eb: 1400; #490: 1404).
- Sottofondo: 271 passed (main 239; #490 252). Sottofondo, telegram_voce e gate: 1272 passed.
- Revisore #1007 sull'indice: in più voice server/contesto/stt/tts/prova_voci, notte e cassetta, 1033 passed.

## Anomalie

- Main si è mosso tre volte durante il lavoro (#492, #495, #488): due merge della #490 in questo ramo.
- La review del merge della #490 nel suo ramo è stata scritta come #1005 (già usato qui): rinumerata #1006 (nota nell'handoff).

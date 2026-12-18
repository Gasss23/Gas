# Ultimo report — 2026-12-18 — CRM: #493 mergiata, esito e verdetti del bot nello stato

## DECISIONI UMANE RICHIESTE

1. Merge di questa PR (solo `reports/`): la mergia l'agente col merge autonomo esteso se il bot dà success con sole riserve basse o cosmetiche e la CI è verde.
2. Sul Mac: `git pull` in `~/Gas` e riavvio di server voce, ascolto e bot Telegram (il Mac è fermo a d1297918; da allora main ha cambiato `gas.py`, sottofondo, memoria, bot Telegram, server voce, cancello e backup cifrato). Comandi in «Da fare sul Mac» dello stato.
3. Quando ci sono: le cifre del deal CPA e di quello misto rebate + CPA, all'agente in chat.

## Esito

1. **PR #493 mergiata** (0cae26ae, 18-12) dall'agente col merge autonomo esteso (CLAUDE.md §10): verifica-bot success su f7eaadf1 con APPROVATO CON RISERVE (una BASSA e due COSMETICHE), CI verde, nessun conflitto, token non admin. Prima del merge, quattro riallineamenti a main (#483-#489, #492, #495, #488 e #496, #497) con le review #1004, #1005, #1008 e #1010 del revisore.
2. **Stato del progetto**: FATTA. #493 tra le mergiate; i verdetti del bot sulla #493 (su 0296d288, c25db95e, dedc796e e sull'head finale f7eaadf1) nelle «Riserve aperte»; «PR aperte» dall'API (#490, #491, #494, #498, #499, #413).
3bis. **Falso rosso del bot sulla #500 su 1777ddac**: verdetto testuale APPROVATO CON RISERVE (V-1 BASSA, ora di «PR aperte» nel futuro; V-2 COSMETICA, stato lungo), ma il check è failure perché una gravità citata in maiuscolo nel testo della V-2 è stata letta come finding (caso già in bacheca). Rimedio: un commit nuovo che corregge la V-1 e accorcia la riga della #493 alle sole riserve aperte.
3. **Deal CPA e deal misto rebate + CPA**: DEFERITA — in trattativa.

## Anomalie

- La #493 ha dovuto inseguire main quattro volte: ogni PR che entra tocca gli stessi file di stato e di report, quindi la PR va in conflitto o resta indietro (`main-lock` vuole il ramo aggiornato).

# Ultimo report — 2026-12-18 — Prova M1, catena intera nella #494 riallineata a main 90134ecf

## DECISIONI UMANE RICHIESTE

1. Merge della PR #494 (https://github.com/Gasss23/Gas/pull/494) dopo CI, bot, verifica esterna e secondo passaggio di sicurezza di M1: chiude anche #490 e #491.
2. Decisione 12 (`in_sottofondo` a testo senza firma a finestra pulita): decisa da M1 su delega; l'operatore può cambiarla. Il limite del mittente è chiuso qui.
3. Lettura del web per la prova M1: ancora aperta (domanda passata a M1 il 17-12).
4. Dopo il merge, sul Mac: `git pull`, riavvio di voce, ascolto e bot Telegram, poi `python3 gas.py prova-m1 reports/prova_m1/fonti_esempio.csv palestre`.

## Esito

FATTA. Per decisione di M1 la catena #490 → #491 → #494 si mergia con la sola #494, che contiene le altre due ed è riallineata a main 90134ecf (#497, #493, #500, #498, #499, #501, #502).

## Esito per fetta

1. **Merge della #491 nella #494 + V-1/V-2/V-3 della verifica esterna #494**: FATTA (8bbf9ebf, review #1008-R7-merge). Campi della rubrica con la stessa funzione delle lezioni (`carattere_vietato_lezione`); la prova conta i clienti (righe del file), non i contatti; `imposta_stato_contatto` non controlla più la chiave.
2. **Mittente di `in_sottofondo` (R-1006R7M-2), mezzanotte, SIGTERM/SIGHUP**: FATTA (16854cc2). `run_turn(mittente_operatore=False)` di default; True dal terminale e dal server voce; il bot lo calcola come per i comandi (mittente ammesso, messaggio nuovo, non inoltrato). Review: tre BOCCIATO (#1010, #1011, #1012: due test della notte, 34 test della voce e un test di sicurezza della voce reso vacuo), poi #1013 APPROVATO CON RISERVE.
3. **Testa della #490 (2316ef00) nella #494**: FATTA (1bbd72b6, review #1014-R7-merge).
4. **Riallineamento a main 37ed8587 e 90134ecf**: FATTA (b94f7eac, #1015-R7-merge; merge finale, #1016-R7-merge). La #497 e la #502 in `bot.py` usano lo stesso controllo del mittente della #494.
5. **Verifica esterna e secondo passaggio di M1**: DEFERITA — dopo il push.

## Test

- Kernel: 1415 PASS, 0 FAIL.
- Suite con un `run_turn` finto e altre collegate: 2821 passed sul merge con 37ed8587; 1605 passed (telegram_voce, notte, sottofondo, gate) sul merge con 90134ecf.

## Anomalie

- Check `verifica-bot` failure su 0b2315b3 per un falso rosso (verdetto con sole riserve basse; il parser del bot ha letto come gravità una parola maiuscola nel testo): nuovo commit di soli report (riserve del secondo passaggio di M1 e delle verifiche nello stato, notizia in bacheca) per un nuovo giro del bot.
- Il revisore si è fermato una volta per il limite d'uso di 5 ore (reset 03:50 UTC); intanto main era avanzata e il merge è stato rifatto.
- Il gate della review blocca i commit di un worktree se la cartella principale ha modifiche non in stage nel perimetro: per committare la #490 la patch della #494 è stata salvata in un file e rimessa (identica, controllata con sha256).

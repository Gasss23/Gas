# Report — 2026-12-15 / 2026-12-17 — Lezioni, riserve della #472, e filtro di rete (PR #483, nata impilata sulla #479 e riallineata a main dopo il suo merge, sotto-chat di M1)

## DECISIONI UMANE RICHIESTE

1. Merge della PR #483 (la #479 è già mergiata, e492bfbf). Il revisore ha dato APPROVATO o APPROVATO CON RISERVE poi chiuse (#988-LEZ, #989-LEZ-RETE, #990-LEZ-merge, #991-LEZ, #992-LEZ, #993-LEZ-merge, #994-LEZ, #995-LEZ). Lo decide M1 secondo CLAUDE.md §10, guardando il verdetto del bot e della verifica esterna.

## Esito

Richiesta di M1: l'etichetta della riserva sul tetto, la V-2 della verifica esterna sulla #478 e le riserve della #472.
- **Etichetta (bot su 4d41f1ca V-1)** — FATTA. Nel commento di `modules/telegram/bot.py` e in un test la riserva sul tetto ora è «V-2 del bot su 28c7129e (#478)». Corretta anche la riga dello stato.
- **V-2 della verifica esterna #478 (il try del filtro senza log)** — FATTA. Se il filtro degli avvisi di rete sbaglia, l'errore si scrive una volta, sul registro figlio `modules.telegram.bot.filtro_rete`. I filtri di `log` non valgono per i figli, quindi niente giro; niente `global` (T78p).
- **Bot su bef86f04 V-1 e su 26084e2e V-2 (#472): caratteri vuoti di altre categorie** — FATTA.
  - Rifiutati Cn e gli intervalli Default_Ignorable_Code_Point, più U+2800.
  - `_lezione_visibile` li mostra come codici.
  - Limiti dichiarati: le emoji con ZWJ, i keycap e i selettori dopo punteggiatura o simboli matematici sono rifiutati (le emoji come «⚠️» passano, vedi sotto); NBSP e U+3000 sono accettati.
- **Bot su 26084e2e V-3 (#472): `strip()` prima del controllo, codici ordinati come stringhe** — FATTA. Ora il controllo si fa prima dello strip e i codici sono in ordine di valore.
- **Bot su bef86f04 V-3 (#472): T68v spezzato dentro T68o** — FATTA. Ora sta in un blocco suo.
- **Bot su eb3d8bb2 V-1 (#479): un avviso scaduto che ricompare perdeva i tentativi di prima nel totale** — FATTA. Ora `_filtra` li porta in `_avvisi_rete_persi` prima di ripartire da zero; test nuovo («almeno 7)»). Review #989-LEZ-RETE APPROVATO, kernel 1374/0, telegram_voce 86 passed. Cosmetica: il mutante «`elif` diventa `if`» sopravvive.
- **Riallineamento a main e492bfbf** (#479 mergiata il 17-12, #482, #486) — FATTA. Review #990-LEZ-merge APPROVATO, kernel 1374/0, backup + notte + telegram_voce 446 passed. Stato preso da main con la sola riga della #483 (richiesta di M1, che riallinea le altre PR).
- **Verdetti su 1ebe418b** — FATTA in 702218d7 (review #991-LEZ con riserva, #992-LEZ APPROVATO, kernel 1377/0).
  - Verifica esterna V-1 MEDIA: le emoji come «⚠️» erano rifiutate, una regressione della #483. Ora un selettore di presentazione dopo un simbolo (So) si accetta; dopo una lettera no (R-991LEZ-1: sarebbe un bit nascosto per lettera).
  - Bot V-1 BASSA: caso U+FFF9 in T68t2. Bot V-2 COSMETICA: messaggio dell'errore del filtro.
  - Restano BASSE: «ok\t» ora rifiutata (dichiarata), Cn legato alla versione Unicode del Python.
- **Riallineamento a main 56ea462f** (#481) — FATTA. Review #993-LEZ-merge APPROVATO, kernel 1392/0.
- **Verdetti su 20fda423** — FATTA in 68f1a4a9 (review #994-LEZ con riserva sul test, #995-LEZ APPROVATO, kernel 1393/0). Bot V-1 BASSA: la riga di una lezione toglie anche Cn e i caratteri vuoti, compreso il selettore dell'emoji (doppioni giusti, nessun bit nascosto nel prompt). Bot V-2 COSMETICA: report e descrizione della PR allineati al codice.
- **Riallineamento a main 653de276** (#480) — FATTA. Review #996-LEZ-merge APPROVATO, kernel 1393/0, verifica_bot + telegram_voce + notte + backup 1435 passed. Terza verifica esterna su 1e24d3fd APPROVATO CON RISERVE: la MEDIA era solo il conflitto con main; BASSE dichiarate (U+1D159 ancora accettato, Cn e versione Unicode, un bit per simbolo nel DB).
- **Ultimo riallineamento a main 5c90f36a** (#485) — FATTA. Review #997-LEZ-merge APPROVATO, 1487 passed. Bot su 36e8d8c7: V-1 BASSA (il canale per simbolo So nel DB è di tre stati, circa 1,6 bit, non 1) e V-2 COSMETICA (numeri dei test e data del report) corretti nei documenti.
- **PR** — FATTA. È la #483: dopo il riallineamento la bozza è tolta, l'etichetta `verifica` messa e la verifica esterna lanciata (esiti a M1).

## Prove

- Kernel: 1374 PASS, 0 FAIL su cf48517b (5 check nuovi in T68t2); 1377 su 702218d7; 1393 sull'ultimo codice (68f1a4a9, con la #481 da main) e sul merge con la #480.
- Notte + backup + telegram_voce: 434 passed su cf48517b; 446 sul merge 5d7d31c9 (con la #482). Con anche i test del bot di verifica: 1435 sul merge 9f7ff754 (#480), 1487 sul merge f2c79a93 (#485).
- Mutanti:
  - revisore #988: 9 su 10. Sopravvive «senza U+FFA0», coperto dall'intervallo ma non da un caso: cosmetica.
  - i miei: 6 su 6, dopo aver rinforzato T68t2 (U+0378 fuori dagli intervalli, ordine U+2028 prima di U+1D173).

# Report — 2026-12-15 — Lezioni, riserve della #472, e filtro di rete (PR #483, impilata sulla #479, sotto-chat di M1)

## DECISIONI UMANE RICHIESTE

1. Merge della PR #479 (lo decide l'operatore; il merge lo fa M1).
2. Merge della PR #483, ma solo dopo la #479. La #483 è in bozza: dopo il merge della #479 la riallineo a main, poi tolgo la bozza e metto l'etichetta `verifica`. Il revisore ha dato APPROVATO (#988-LEZ).

## Esito

Richiesta di M1: l'etichetta della riserva sul tetto, la V-2 della verifica esterna sulla #478 e le riserve della #472.
- **Etichetta (bot su 4d41f1ca V-1)** — FATTA. Nel commento di `modules/telegram/bot.py` e in un test la riserva sul tetto ora è «V-2 del bot su 28c7129e (#478)». Corretta anche la riga dello stato.
- **V-2 della verifica esterna #478 (il try del filtro senza log)** — FATTA. Se il filtro degli avvisi di rete sbaglia, l'errore si scrive una volta, sul registro figlio `modules.telegram.bot.filtro_rete`. I filtri di `log` non valgono per i figli, quindi niente giro; niente `global` (T78p).
- **Bot su bef86f04 V-1 e su 26084e2e V-2 (#472): caratteri vuoti di altre categorie** — FATTA.
  - Rifiutati Cn e gli intervalli Default_Ignorable_Code_Point, più U+2800.
  - `_lezione_visibile` li mostra come codici.
  - Limiti dichiarati: le emoji col selettore di variante sono rifiutate; NBSP e U+3000 sono accettati.
- **Bot su 26084e2e V-3 (#472): `strip()` prima del controllo, codici ordinati come stringhe** — FATTA. Ora il controllo si fa prima dello strip e i codici sono in ordine di valore.
- **Bot su bef86f04 V-3 (#472): T68v spezzato dentro T68o** — FATTA. Ora sta in un blocco suo.
- **Bot su eb3d8bb2 V-1 (#479): un avviso scaduto che ricompare perdeva i tentativi di prima nel totale** — FATTA. Ora `_filtra` li porta in `_avvisi_rete_persi` prima di ripartire da zero; test nuovo («almeno 7)»). Review #989-LEZ-RETE APPROVATO, kernel 1374/0, telegram_voce 86 passed. Cosmetica: il mutante «`elif` diventa `if`» sopravvive.
- **PR** — FATTA. È la #483, in bozza e impilata sulla #479, che non è ancora mergiata.
  - DEFERITE all'allineamento con main, perché adesso guarderebbero anche tutta la #479: l'etichetta `verifica` e la verifica esterna.

## Prove

- Kernel: 1374 PASS, 0 FAIL (5 check nuovi in T68t2).
- Notte + backup + telegram_voce: 434 passed.
- Mutanti:
  - revisore #988: 9 su 10. Sopravvive «senza U+FFA0», coperto dall'intervallo ma non da un caso: cosmetica.
  - i miei: 6 su 6, dopo aver rinforzato T68t2 (U+0378 fuori dagli intervalli, ordine U+2028 prima di U+1D173).

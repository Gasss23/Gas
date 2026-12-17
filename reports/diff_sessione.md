# Diff della sessione — 2026-12-15 — Lezioni, riserve della #472, e filtro di rete (PR #483)

> Si riscrive a ogni sessione; la storia completa sta in git. Il ramo è nato impilato sulla #479, mergiata il 17-12: dopo i riallineamenti a main (e492bfbf, 56ea462f, 653de276, 5c90f36a) il diff mostra solo questa fetta.

| File | Cosa è cambiato | Perché |
|---|---|---|
| `modules/memory/store.py` | Cn tra le categorie vietate; `INTERVALLI_VUOTI_LEZIONE`, `carattere_vuoto_lezione`, `carattere_vietato_lezione`; controllo prima dello strip; codici in ordine di valore; `selettore_emoji_ammesso` (emoji come «⚠️» dopo un simbolo) | Bot su bef86f04 V-1, su 26084e2e V-2 e V-3 (#472) |
| `gas.py` | `_lezione_visibile` mostra anche i caratteri vuoti, ma non il selettore di un'emoji ammessa; `_lezione_una_riga` toglie anche Cn e i caratteri vuoti | Bot su bef86f04 V-1; verifica esterna su 1ebe418b V-1; bot su 20fda423 V-1 |
| `modules/telegram/bot.py` | Errore del filtro scritto una volta sul registro figlio; etichetta nel commento del tetto; un avviso scaduto che ricompare porta i tentativi di prima nel totale | V-2 della verifica esterna #478; bot su 4d41f1ca V-1; bot su eb3d8bb2 V-1 |
| `tests/conftest.py` | Azzera il segno «errore del filtro già scritto» | Isolamento dei test |
| `tests/test_unit_telegram_voce.py` | Il test del filtro rotto controlla la riga sul registro figlio; etichetta nel docstring; test del totale con un avviso scaduto che ricompare | V-2 della verifica esterna #478; bot su eb3d8bb2 V-1 |
| `tests/test_unit_kernel.py` | T68t2 nuovo; T68w2 con U+0001; T68v in un blocco suo; T68t3 (emoji); T80lz6 (riga senza Cn e vuoti) | Riserve della #472 |
| `reports/stato_progetto.md` | Solo la riga della #483 in «PR aperte» (il resto da main, richiesta di M1) | Istituzione A |
| `.claude/agents/memoria_revisore.md` | Review da #988-LEZ a #997-LEZ-merge | Memoria del revisore |
| `reports/ultimo_report.md`, `reports/handoff.md`, `reports/diff_sessione.md` | Report di fine task | `/fine-task` |

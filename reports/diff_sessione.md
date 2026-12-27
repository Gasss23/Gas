# Diff di sessione — 2026-12-27 — «resa dei testi» del CRM (chat CRM)

File toccati (`git diff --stat 8d0f7764..HEAD`, base = main dopo la #558):

- `modules/crm/resa.py` (nuovo): resa dei testi, sola lettura (decisione 44); dopo bot e verifica esterna sulla #563, avviso che i testi vanno a gruppi diversi, «N sì su M», «segnati come inviati».
- `modules/crm/__main__.py`: comando `testi-resa` e riga nell'aiuto.
- `tests/test_unit_crm.py`: 9 test della resa (conteggi per testo, silenzi e sì dopo il silenzio, superate, proposte mai inviate, arrotondamento, avvisi nell'uscita, denominatore «N sì su M», nomi dei testi, comando).
- `reports/crm/guida.md`: il comando `testi-resa` e come leggere la percentuale.
- `reports/crm/decisioni.md`: decisione 44, «costruita il 26-12», col limite dei gruppi diversi.
- `.claude/agents/memoria_revisore.md`: righe delle review #1101-#1103-CRM, riportate dal ramo locale in ordine di numero, e delle #1107-#1108-CRM.
- `reports/stato_progetto.md`: #558 in «Su main», PR della resa in «PR aperte», prossimo passo 8 e date corretti (note del bot sulla #558).
- `reports/bacheca.md`: #558 mergiata, PR della resa aperta.
- `reports/ultimo_report.md`, `reports/handoff.md`, `reports/diff_sessione.md`: report di fine task.

Nota: questo file si riscrive a ogni sessione; la storia completa sta in git.

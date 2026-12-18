# Diff di sessione — 2026-12-18 — /fida da Telegram e contaminazione per sessione

File toccati (`git diff --stat 70ce3b92..HEAD`, base = merge-base con main dopo il merge della #506 nel ramo):

- `gas.py`: `elenco_non_fidati`, `richiedi_fiducia_contatto`, `_azione_fida_contatto`, `_fida_contatto_firmato` (richiesta «fida_contatto» con la scheda, segno tolto alla firma solo se il lead è identico); «fida_contatto» negato al modello prima del cancello; contaminazione per sessione (`_ha_non_operatore` sulla storia, segno copiato sul riepilogo della compressione); `CHIAVE_MODIFICATO` (messaggio modificato dall'operatore: solo finestra); `AVVISO_SESSIONE_CONTAMINATA` una volta nell'evento finale.
- `gas.py` (secondo passaggio di M1 sulla #508): fida_contatto nel diario solo [OK]/[KO] e chiave in forma di email o telefono; esito firmato nella storia senza argomenti né output.
- `modules/gate/gate.py`: «fida_contatto» IRREVERSIBLE (sempre alla firma).
- `modules/telegram/bot.py`: comando /fida (solo da un messaggio nuovo dell'operatore); `messaggio_modificato` passato al kernel per i messaggi modificati dall'operatore; avviso della sessione aggiunto alla risposta.
- `tests/test_unit_kernel.py`: T105g7-T105g11, T72g2, T130a-h.
- `tests/test_unit_telegram_voce.py`: test di /fida (operatore e non operatore), messaggio modificato, avviso nella risposta.
- `tests/test_unit_notte.py`: il messaggio del test del /clear con la riflessione vera ha ora il mittente.
- `.claude/agents/memoria_revisore.md`: righe #1019-#1022, #1023-merge, #1025, #1027, #1028.
- `reports/stato_progetto.md`: fetta nel ramo, #505, #504 e #506 su main (con le riserve della #506), riserve, PR aperte, «Da fare sul Mac», prossimi passi.
- `reports/bacheca.md`: riga della fetta.
- `reports/ultimo_report.md`, `reports/handoff.md`, `reports/diff_sessione.md`: report di fine task.

Nota: questo file si riscrive a ogni sessione; la storia completa sta in git.

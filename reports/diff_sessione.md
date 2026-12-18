# Diff di sessione — 2026-12-18 — compiti in sottofondo nel messaggio del mattino (PR #516)

File toccati (`git diff --stat e5734853..HEAD`, base = main dopo il merge della #515; il ramo è stato riallineato con rebase):

- `modules/sottofondo/__init__.py`: `resoconto(root, ore)`, conteggi dei compiti finiti nelle ultime 24 ore, in corso, in coda e pausa, per il messaggio della notte (solo numeri, mai titoli).
- `modules/notte/notte.py`: sezione «Compiti in sottofondo» a lista bianca nel messaggio Telegram del mattino (`righe_sottofondo`, `_resoconto_sottofondo`, parametro `sottofondo` passato da `esegui_notte`).
- `tests/test_unit_notte.py`: 7 test della sezione e del resoconto.
- `.claude/agents/memoria_revisore.md`: righe #1038 e #1039.
- `reports/stato_progetto.md`: #515 tra le mergiate, PR #516 tra le aperte, decisione facoltativa sui titoli, riserve nuove della #515 (bot e verifica esterna su c165af82) e della #516, passi sul Mac.
- `reports/bacheca.md`: riga sul decimo argomento di `_notifica_telegram`.
- `reports/ultimo_report.md`, `reports/handoff.md`, `reports/diff_sessione.md`: report di fine task.

Nota: questo file si riscrive a ogni sessione; la storia completa sta in git.

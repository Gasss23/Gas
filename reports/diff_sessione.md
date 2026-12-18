# Diff di sessione — 2026-12-18 — integrità della coda dei compiti

File toccati (`git diff --stat 564619cf..HEAD`, base = main dopo il merge della #513):

- `modules/sottofondo/__init__.py`: segno «pulito» (HMAC con chiave locale scritta in modo atomico, `compito_pulito`), `contaminato` predefinito True, rivalida della fila in `avvia_prossimo` (`_fila_valida`), pausa quando la ripresa non parte, pausa vecchia tolta prima di ripulire, /coda senza titoli (`elenco_coda(titoli=False)`).
- `gas.py`: `_motivo_coda_avvio` (forte, tetto, notifiche) per `sottofondo-riprendi`; la prova M1 passa `contaminato=False`.
- `modules/telegram/bot.py`: /coda in un gruppo, supergruppo o canale senza titoli.
- `modules/gate/gate.py`: tolto un doppione di `.gas_sottofondo` nella lista negata (la voce c'era già), commento aggiornato.
- `tests/test_unit_sottofondo.py`, `tests/test_unit_telegram_voce.py`: test dell'integrità, della rivalida, della chiave, dell'avvio e di /coda nei gruppi.
- `.claude/agents/memoria_revisore.md`: righe #1034, #1035.
- `reports/stato_progetto.md`: #513 tra le mergiate, ramo nuovo, riserve, «Da fare sul Mac», prossimi passi.
- `reports/bacheca.md`: riga sull'integrità.
- `reports/ultimo_report.md`, `reports/handoff.md`, `reports/diff_sessione.md`: report di fine task.

Nota: questo file si riscrive a ogni sessione; la storia completa sta in git.

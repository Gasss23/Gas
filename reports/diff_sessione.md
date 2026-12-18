# Diff di sessione — 2026-12-18 — coda dei compiti in sottofondo

File toccati (`git diff --stat 0fe890b6..HEAD`, base = main dopo #511 e #512):

- `modules/sottofondo/__init__.py`: compiti in fila («in_attesa»), `metti_in_fila`, `in_fila`, `avvia_prossimo` (posto atomico, lock, controllo `pronto`), pausa dopo un fallimento (`coda_in_pausa`, scritta prima di liberare il posto), `ferma` che svuota la fila, `elenco_coda`, avvisi promessi nel conto delle notifiche, contaminazione legata al compito, avvio dalla fila all'avvio del computer.
- `gas.py`: `in_sottofondo` che mette in fila senza scavalcare, `motivo_sottofondo_fermo` (forte, tetto, notifiche), `controlla` col controllo del kernel e «operatore», segno `compito_contaminato` nel turno del compito, controllo all'avvio nel comando `sottofondo-riprendi`.
- `modules/telegram/bot.py`: comandi /coda e /ferma (solo dall'operatore).
- `tests/test_unit_sottofondo.py`: test della coda (ordine, tetti, avvio, pausa, ferma, elenco, gara a più processi).
- `tests/test_unit_kernel.py`: T131a-e; finti di `controlla` in T106 con `**kw`.
- `tests/test_unit_telegram_voce.py`: test di /coda e /ferma.
- `.claude/agents/memoria_revisore.md`: righe #1030, #1031, #1032.
- `reports/stato_progetto.md`: #508 tra le mergiate, PR aperte, riserve della coda, della #508 e della #510, «Da fare sul Mac», prossimi passi.
- `reports/bacheca.md`: riga sulla coda.
- `reports/ultimo_report.md`, `reports/handoff.md`, `reports/diff_sessione.md`: report di fine task.

Nota: questo file si riscrive a ogni sessione; la storia completa sta in git.

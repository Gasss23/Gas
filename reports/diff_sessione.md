# Diff di sessione — 2026-12-18 — compiti a orario (PR #518)

File toccati (`git diff --stat 87a7faab..HEAD`, base = main dopo il merge della #517):

- `gas.py`: parametro `alle` di `in_sottofondo` (`_orario_sottofondo`), compito a orario sempre in coda con controlli di notifiche e tetto del forte per oggi, `fila_pronta` nel «mai scavalcare la fila», risposta con l'ora, «a orario» nel diario.
- `modules/sottofondo/__init__.py`: campo `alle` firmato quando c'è, `metti_in_fila(alle=)` con orizzonte e tetto separato, partenza solo dei compiti pronti in ordine di ora, `compiti_aperti` con i soli compiti a orario di oggi, pulizia che aspetta l'ora, giro del timer che aspetta rete e forte solo se c'è un compito pronto, /coda con la sezione «A orario», `resoconto` con `a_orario`, `notifiche_configurate`, `fila_pronta`, `fine_di_oggi`.
- `modules/notte/notte.py`: «· a orario: N» nella riga «Adesso» del messaggio del mattino.
- `scripts/sottofondo/com.gas.sottofondo.plist`: `StartInterval` 900 (giro ogni 15 minuti) e commento.
- `tests/test_unit_kernel.py` (T132a-g), `tests/test_unit_sottofondo.py`, `tests/test_unit_notte.py`: test dei compiti a orario.
- `.claude/agents/memoria_revisore.md`: righe #1041, #1042, #1043.
- `reports/stato_progetto.md`: #517 tra le mergiate, #518 tra le aperte, decisione 15, riserve, passi sul Mac.
- `reports/bacheca.md`: riga sui compiti a orario.
- `reports/ultimo_report.md`, `reports/handoff.md`, `reports/diff_sessione.md`: report di fine task.

Nota: questo file si riscrive a ogni sessione; la storia completa sta in git.

# Diff della sessione — 2026-11-30 → 2026-12-02 — R7: tetto duro del giro di notte indipendente dalla rete

> Si riscrive a ogni sessione; la storia completa sta in git. Ramo `claude/r7-notte-riserve`, PR #427, riallineato a main il 2-12 dopo il merge della #426 e della #431: il diff qui sotto è rispetto a main.

- `modules/notte/notte.py` — timer di sicurezza prima dell'avviso del tetto duro (`ATTESA_AVVISO_DURO_S`, `_arresto_di_sicurezza` con scrittura sullo stderr senza logging), attesa più lunga nel finally e arresto se il timer del tetto è ancora vivo (doppio guasto, `ARRESTO_FINE_GIRO`), nome del compito azzerato dopo il ciclo, docstring del modulo e di `_termina_giro`.
- `tests/test_unit_notte.py` — 10 test nuovi (avviso appeso con timer veri, ordine armo/avviso/arresto, attesa del finally, doppio guasto con l'ordine join → is_alive, finestra dopo l'ultimo compito, nome messo dal giro, os._exit, arresto di sicurezza, costante dei 60 s).
- `.claude/agents/memoria_revisore.md` — righe #889-R7, #891-R7, #893-R7, #895-R7, #896-R7, #903-MERGE-R7.
- `reports/stato_progetto.md` — voce R7 fetta 4 bis aggiornata (verdetti sulla testa 21124be8, stato del merge); nella voce R7 fetta 5 la #431 mergiata e i suoi ultimi verdetti del bot (la ve #414 V-4 è già in main).
- `reports/ultimo_report.md`, `reports/handoff.md`, `reports/diff_sessione.md` — report.

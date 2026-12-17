# Diff della sessione — 2026-12-17 — Firme a voce (R8)

Ramo `claude/voce-firme`, base origin/main 5c90f36a. Si riscrive a ogni sessione; la storia completa sta in git.

- `modules/gate/gate.py`: lista bianca `FIRMABILI_A_VOCE` (solo `avvisa_operatore`) e `firmabile_a_voce` (lista + cancello UNCERTAIN, mai eccezioni). Serve a tenere la politica nel cancello.
- `modules/telegram/bot.py`: firme a voce. Contiene lo stato in memoria per chat, la rilettura dopo il turno di un vocale, «Procedi»/«Annulla» nel vocale dopo e la chiusura a ogni altro messaggio (anche foto o trascrizione fallita, R-995-1). Un «Procedi»/«Annulla» fa cadere anche la domanda «sì» di annullo/merge a voce (V-1 bot #489). `_turno_con_finale` raccoglie le azioni messe in attesa dal cancello.
- `tests/test_unit_telegram_voce.py`: 20 funzioni di test nuove sulle firme a voce (più i casi parametrizzati), con la coda vera.
- `tests/test_unit_kernel.py`: T127, round-trip col kernel vero (§7).
- `reports/design_cancello.md`: nuova §4g «Firme a voce».
- `reports/roadmap.md`: riga R8 «Firme a voce» da ⏳ a 🟡, con cosa è fatto e cosa resta da decidere.
- `reports/stato_progetto.md`: PR #489 e #487 tra le aperte, riserve della #489.
- `reports/ultimo_report.md`, `reports/handoff.md`, `reports/diff_sessione.md`: report di fine task.
- `.claude/agents/memoria_revisore.md`: righe #995, #996 e #997, nei commit del revisore.

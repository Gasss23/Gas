# Diff della sessione — 2026-12-06 e 2026-12-10 — Coda notte voce 7a (ramo `claude/coda-notte-voce7a`, PR #446)

> Si riscrive a ogni sessione: la storia completa sta in git.

| File | Cosa è cambiato e perché |
|---|---|
| `scripts/bot_esito.py` | `merge_autonomo()`, `TITOLO_MERGE_AUTONOMO` e le regex della lista nera; il titolo del check e una riga della review dicono se il merge autonomo è consentito (CLAUDE.md §10). |
| `scripts/gasmerge.sh` | `--auto` vuole anche il titolo del merge autonomo sull'ultimo check dell'App. |
| `tests/test_unit_verifica_bot.py` | Classe `TestMergeAutonomo`: casi puliti, riserve, sonde dei revisori, tempi lineari, R-926CN-1. |
| `tests/test_unit_gasmerge.py` | Titolo nel check finto; casi con riserve, senza output, titolo quasi uguale, altra App, rilancio pulito; costante uguale al bot. |
| `.claude/commands/fine-task.md` | §4 e passo 4 rimandano al perimetro di review. |
| `CLAUDE.md` | §10: la frase su `gasmerge --auto` descrive il codice nuovo. |
| `reports/setup_verifica_bot.md`, `reports/roadmap.md` | Righe sul success e sulla regola di merge allineate (V-3 del bot su ca40e7f3). |
| `.claude/agents/memoria_revisore.md` | Review #922-CN–#926-CN, #928-CN, #929-CN e lezioni. |
| `reports/coda_notte.md`, `reports/stato_progetto.md`, `reports/bacheca.md` | Voce 7a in «Fatte», riserve aperte, notizia per le altre chat. |
| `reports/ultimo_report.md`, `reports/handoff.md`, `reports/diff_sessione.md` | Report di fine fetta. |
| merge di origin/main 94f01b80 e 7c5b2700 | I file di main entrano nel ramo (review #929-CN; il secondo merge tocca solo report). |

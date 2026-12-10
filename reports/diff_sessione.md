# Diff della sessione — CI: unit-suite su ubuntu-24.04 (10 dicembre 2026)

> Si riscrive a ogni sessione; la storia completa sta in git. Ramo `claude/ci-runner-fissato`, PR #450, rispetto a main 7c5b2700.

- `.github/workflows/ci.yml` — `unit-suite` da `ubuntu-latest` a `ubuntu-24.04`, con un commento sulla causa (sorgenti apt vuote su alcuni runner 26.04, actions/runner-images#15501) e sulla condizione per tornare indietro. Perché: la CI era rossa a intermittenza su qualsiasi PR.
- `reports/bacheca.md` — notizia per le altre chat.
- `reports/stato_progetto.md` — voce aperta sul runner (R-939CI-2, R-939CI-3).
- `.claude/agents/memoria_revisore.md` — righe delle review #939-CI e #940-CI.
- `reports/ultimo_report.md`, `reports/handoff.md`, `reports/diff_sessione.md` — report di fine task.

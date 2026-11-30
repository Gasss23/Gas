# Diff della sessione — 2026-11-30 — Bot di verifica, via stretta: codice tra backtick nei finding minori

> Si riscrive a ogni sessione; la storia completa sta in git.

- `scripts/bot_esito.py` — `_ETICHETTA_MINORE`, `_CODICE_CITATO`, `_id_minori`, `_senza_codice_nei_minori`: nei finding `V-n (BASSA|COSMETICA)` confermati dal campo strutturato il codice tra backtick non conta come gravità. Perché: falsi rossi del classificatore (#411), via stretta scelta da M1.
- `tests/test_unit_verifica_bot.py` — classe `TestCodiceCitato` (testi veri #411 e #394 come limiti dichiarati, casi che passano, casi che restano NO, gravità vere, tempi). Nessun test esistente toccato.
- `tests/dati_verifica_bot/verdetto_411_e6d30207.txt`, `verdetto_394_73dbff1b.txt` — testi veri dei due verdetti.
- `.claude/agents/memoria_revisore.md` — riga della review di questa PR.
- `reports/stato_progetto.md` — decisione dell'operatore A o B, con pro e contro; `reports/bacheca.md` — notizia per le altre chat.
- `reports/ultimo_report.md`, `reports/handoff.md`, `reports/diff_sessione.md` — report.

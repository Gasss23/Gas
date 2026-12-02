# Diff della sessione — 2026-11-30 → 2026-12-02 — Bot di verifica, «gravità dall'etichetta» (PR #424)

> Si riscrive a ogni sessione; la storia completa sta in git.

- `scripts/bot_esito.py` — `_ETICHETTA_MINORE`, `_id_minori`, `_vista_riga`, `_viste_per_riga`: nelle righe «V-n (BASSA|COSMETICA)» confermate dal campo strutturato decide l'etichetta; nuove regole sulla sezione FINDING (`_GRAVITA_DICHIARATA`, `_ID_CON_GRAVITA`); nella coda del verdetto si legge come su main. Perché: falsi rossi #411, #394, #358, #365, #395 (e il bot su #429). Col merge di main entrano le voci `MACCHINA_BOT` della #428.
- `tests/test_unit_verifica_bot.py` — classe `TestEtichettaDecide` (testi veri, mutanti, 51 forme strane di una gravità vera, tre letture dei 31 casi spostati); nei test originali le stesse righe senza etichetta restano NO. 808 passed dopo il merge di main.
- `tests/dati_verifica_bot/verdetto_411_e6d30207.txt`, `verdetto_394_73dbff1b.txt`, `verdetto_429_ac84b3da.txt` — testi veri dei verdetti.
- Merge di origin/main 79ac26b0 (3457977c, review #914-BOT): #428, #433, #434 entrano senza modifiche. Merge di origin/main a490de73 (5ef69f7e, review #916-BOT): entra la #423 senza modifiche.
- `reports/stato_progetto.md` — riga «Bot di verifica, falsi rossi del classificatore» con le riserve aperte; R-914-2 nella riga della macchina dei merge; nella riga della #423 i suoi passi sul Mac e R-916-1 (regola 3). `reports/bacheca.md` — notizia sulla #424.
- `.claude/agents/memoria_revisore.md` — righe delle review di questa PR (#888…#896-BOT, #914-BOT, #916-BOT).
- `reports/ultimo_report.md`, `reports/handoff.md`, `reports/diff_sessione.md` — report.

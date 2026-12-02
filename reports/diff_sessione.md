# Diff della sessione — 2026-11-30 — Voce: sha256 del modello nei risultati

Ramo `claude/voce-sha256-modello`, PR #430, riallineata a main il 2-12 (merge aeb52047). Questo file si riscrive a ogni sessione; la storia completa sta in git.

| File | Cosa è cambiato e perché |
|---|---|
| `reports/voce_simulazione_2026-11-23/modello_italiano/script/valuta.py` | Salva lo sha256 del file valutato in tracce, griglia (si ferma se ci sono file diversi) e validazione. Nuovo comando `confronta`. Il `.onnx` si carica come sul Mac (cartella `.gas_voce/modelli` temporanea, tolta all'uscita). Per gli errori, messaggi chiari invece di assert. |
| `reports/voce_simulazione_2026-11-23/modello_italiano/script/quasi_prova.py` | Sha256 nel titolo di ogni modello. |
| `reports/voce_simulazione_2026-11-23/modello_italiano/legame_sha256.md` | Nuovo: la prova del legame, i limiti, come rifarla; dopo il merge: legame valido anche col rilevatore di main, dati fuori dal repo. |
| `reports/voce_simulazione_2026-11-23/modello_italiano/ris/griglia_ehi_jarvis_it_A_H_f1.json` | Nuovo: griglia A e H del file consegnato, con lo sha256. |
| `reports/voce_simulazione_2026-11-23/modello_italiano/ris/validazione_sha256.txt` | Nuovo: validazione di ehi_jarvis_it e hey_jarvis, con lo sha256. |
| `reports/voce_simulazione_2026-11-23/modello_italiano/LEGGIMI.md` | Sezione «Legame fra il file e i numeri». |
| `reports/stato_progetto.md` | V-3 della 2ª verifica esterna #405: chiusa per A, H e la validazione; verdetti di bot e verifica esterna sugli head di #430 (7232d6f9) e #425 (92174ae2). |
| `.claude/agents/memoria_revisore.md` | Righe #909-VI, #910-VI, #911-VI e #913-VI, scritte dal revisore. |
| `reports/ultimo_report.md`, `reports/handoff.md`, `reports/diff_sessione.md` | Report di fine fetta. |

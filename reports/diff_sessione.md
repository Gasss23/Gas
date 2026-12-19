# Diff di sessione — 2026-12-19 — proposta: comandi sul Mac in una gabbia (PR #534)

File toccati (`git diff --stat f002cb19..HEAD`, base = main dopo la #535, entrata nel ramo col merge caa3c75d; prima 443b7bb2 e e7a257f8):

- `reports/proposta_comandi_mac.md` (nuovo): proposta della fetta 1. Contiene opzioni della gabbia, raccomandazione, tetti, chiave di arresto, cosa resta a firma, prove nella copia, fette e decisioni; corretta dopo i verdetti del bot (manutenzione, fuga dei processi, notte; poi copia e venv con l'utente separato, regola `sudo`, diff scritto dentro la gabbia; infine regole di sicurezza tra Gas e la copia, impronta del diff alla firma, clone senza collegamenti fisici e cartella madre protetta).
- `reports/stato_progetto.md`: riga della PR #534 tra le aperte, decisione 16, intestazione; dopo il merge di main: #533 tra le mergiate e nelle riserve, #535 aperta, passo sul Mac per la #533.
- `reports/roadmap.md`: voce «Comandi sul Mac in una gabbia» in R10.
- `reports/ultimo_report.md`, `reports/handoff.md`, `reports/diff_sessione.md`: report di fine task.

- Merge di main (dopo la #533) nel ramo (a7e656b0, review #1070): file del CRM solo da main, conflitti solo nei report.
- Merge di main (dopo la #535) nel ramo (caa3c75d): solo report.

Nota: questo file si riscrive a ogni sessione; la storia completa sta in git.

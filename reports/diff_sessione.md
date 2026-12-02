# Diff della sessione — 2026-11-30 — Voce: interruzione col modello ehi_jarvis_it

Ramo `claude/voce-interruzione-italiano`, PR #425, riallineata a main il 2-12 (merge 3519fc04). Questo file si riscrive a ogni sessione; la storia completa sta in git.

| File | Cosa è cambiato e perché |
|---|---|
| `reports/voce_simulazione_2026-11-23/modello_italiano/script/interruzione.py` | Nuovo. Genera i flussi (Gas che parla dalle casse, chiamate sopra, quasi-omofoni), calcola le tracce col rilevatore vero, poi la griglia con la regola di `_ascolta_mentre_suona`, la prova frase per frase e il controllo col ciclo vero. |
| `reports/voce_simulazione_2026-11-23/modello_italiano/interruzione.md` | Nuovo. Metodo, numeri, proposta e limiti (R-854-3); 6 controlli col ciclo vero elencati. |
| `reports/voce_simulazione_2026-11-23/modello_italiano/ris/interruzione.json` | Nuovo. Griglia soglia × blocchi per i due modelli, con lo sha256 dei file valutati. |
| `reports/voce_simulazione_2026-11-23/modello_italiano/ris/interruzione_frasi.json` | Nuovo. Ogni quasi-omofono detto da Gas, 18 volte, con lo sha256. |
| `reports/voce_simulazione_2026-11-23/modello_italiano/LEGGIMI.md` | Tra i limiti, la riga «interruzione non misurata» diventa il riassunto della misura. |
| `reports/stato_progetto.md` | R-854-3: misurata, esito e scelta all'operatore; verdetti di bot e verifica esterna sull'head a119a981; #427 mergiata (R-912VI-3). |
| `reports/bacheca.md` | La notizia della #422 (mergiata) spostata in «Chiuse». |
| `.claude/agents/memoria_revisore.md` | Righe #907-VI, #908-VI e #912-VI, scritte dal revisore. |
| `reports/ultimo_report.md`, `reports/handoff.md`, `reports/diff_sessione.md` | Report di fine fetta. |

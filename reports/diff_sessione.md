# Diff della sessione — 2026-11-30 — Voce, modello italiano: riserve BASSE del ripiego

Ramo `claude/voce-ripiego-modello`, PR #422. Questo file si riscrive a ogni sessione; la storia completa sta in git.

| File | Cosa è cambiato e perché |
|---|---|
| `clients/voice/ascolto.py` | Il log «ascolto pronto» scrive il nome chiesto con %r, tagliato a 60 caratteri (R-ve407-3). `nome_pulito` e `nome_in_uso` scelgono il modello in uso. Col ripiego `main` calcola verifica della voce, fasi e soglia su hey_jarvis (V-1 bot su f66ab867). Se un modello non si carica, ripiega su hey_jarvis (R-867-1). `soglia_della_parola` legge la marca `GAS_ASCOLTO_SOGLIA_PER` (R-405-1). Corretta la docstring di GAS_ASCOLTO_SOGLIA_VERIFICA (0.6). |
| `scripts/voce/installa.sh` | Scrive `GAS_ASCOLTO_SOGLIA_PER=ehi_jarvis_it` accanto alla soglia 0.5. Aggiunge la marca ai `.env` del 25-29/11 che hanno il blocco vecchio intatto, una volta sola. Il blocco nuovo ha un'intestazione sua. |
| `scripts/voce/LEGGIMI.md` | Nella tabella c'è la riga di `GAS_ASCOLTO_SOGLIA_PER`. Il ripiego vale anche per un modello che non si carica, e col filtro di hey_jarvis. |
| `clients/voice/modelli/LEGGIMI.md` | Spiega la marca, come tornare a hey_jarvis, cosa fare se la marca manca e il ripiego con la soglia 0,7. |
| `tests/test_unit_voce_ascolto.py` | Test nuovi: log del nome strano, ripiego col filtro di hey_jarvis, soglia marcata (7 casi), modello che non si carica, nessun ripiego possibile. Per `installa.sh`: marca, migrazione, marca tolta a mano. Totale 409 test, erano 395. |
| `.claude/agents/memoria_revisore.md` | Righe #888-VI, #889-VI, #890-VI e lezioni, scritte dal revisore. |
| `reports/stato_progetto.md` | Voce «Voce, modello italiano»: riserve chiuse e quelle ancora aperte. |
| `reports/bacheca.md` | Notizia: questa PR tocca `ascolto.py` e `installa.sh`. |
| `reports/ultimo_report.md`, `reports/handoff.md`, `reports/diff_sessione.md` | Report di fine fetta. |

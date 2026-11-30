# Diff della sessione — 2026-11-30 — Voce, modello italiano: riserve BASSE del ripiego

Ramo `claude/voce-ripiego-modello`, PR #422. Questo file si riscrive a ogni sessione; la storia completa sta in git.

| File | Cosa è cambiato e perché |
|---|---|
| `clients/voice/ascolto.py` | Il log «ascolto pronto» scrive il nome chiesto con %r, al massimo 60 caratteri (R-ve407-3). `nome_pulito` e `nome_in_uso`: col ripiego verifica della voce, fasi e soglia si calcolano su hey_jarvis (V-1 bot su f66ab867). Un modello che non si carica fa ripiegare (R-867-1). `soglia_della_parola` legge la marca `GAS_ASCOLTO_SOGLIA_PER` (R-405-1); per un refuso nella marca consiglia cosa scrivere, mai nel ripiego (ve V-1, R-891VI-1, N-892VI-1). Una soglia non numerica non dà avvisi fuorvianti (ve V-2). Docstring di GAS_ASCOLTO_SOGLIA_VERIFICA corretta (0.6). |
| `scripts/voce/installa.sh` | Scrive la marca accanto alla soglia 0.5. La aggiunge ai `.env` del 25-29/11 col blocco intatto, una volta sola. Il blocco nuovo ha un'intestazione sua. |
| `scripts/voce/taratura_parola.py` | Il consiglio sulla soglia ricorda la marca (V-1 bot #422). |
| `scripts/voce/LEGGIMI.md` | Riga di `GAS_ASCOLTO_SOGLIA_PER` (anche il caso del refuso); ripiego per un modello che non si carica; la marca nel consiglio «soglia troppo alta». |
| `clients/voice/modelli/LEGGIMI.md` | La marca, come tornare a hey_jarvis, cosa fare se la marca manca, ripiego con soglia 0,7. |
| `tests/test_unit_voce_ascolto.py` | Test del ripiego, della marca, del modello che non si carica, della migrazione di installa.sh, del consiglio solo per i refusi, della soglia non numerica, della taratura. Da 395 a 418 test. |
| `.claude/agents/memoria_revisore.md` | Righe #888-VI … #893-VI e lezioni, scritte dal revisore. |
| `reports/stato_progetto.md`, `reports/bacheca.md` | Riserve chiuse e aperte; notizia sui file toccati. |
| `reports/ultimo_report.md`, `reports/handoff.md`, `reports/diff_sessione.md` | Report di fine fetta. |

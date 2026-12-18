# Ultimo report — 2026-12-18 — Voce più rapida, fetta 1: tempi per fase

## DECISIONI UMANE RICHIESTE

1. Merge della PR (ramo `claude/voce-tempi`): tocca `.github/workflows/ci.yml` (solo il nome del file di test nuovo), quindi il check del bot sarà neutral e il merge lo decide l'operatore.
2. Dopo il merge, sul Mac: `git pull` in `~/Gas` e riavvio del server voce. Dopo qualche giorno d'uso: `python3 -m modules.voice.tempi --ultimi 50` e output all'agente (riga in «Da fare sul Mac»).

## Esito

- **Riga `TEMPI VOCE` per ogni turno parlato nel server voce**: `FATTA` — ms di trascrizione, cervello fino alla prima frase, cervello intero, sintesi della prima frase, primo audio pronto, totale; formato (lista bianca), ingresso, esito, anticipo, provider e modello (nomi ripuliti). Niente testi né token; fail-safe §9; nessuna chiamata di rete in più. La vecchia riga «tempi voce (…)» resta (la leggono manutenzione e i client).
- **Riepilogo `python -m modules.voice.tempi [log] [--ultimi N]`**: `FATTO` — mediana, 90° percentile e massimo per fase dal `gas_debug.log` e dalle rotazioni.
- **Fetta 2 (attaccare la fase più lenta)**: `DA FARE — dopo i numeri veri dal Mac`.

Review: APPROVATO CON RISERVE (R-1026S-1 BASSA, R-1026S-2 COSMETICA; il revisore ha numerato la review #1026-S, numero già usato per la #503 su un altro ramo).

Test: voice_server + voice_tempi + voice_stt + manutenzione 575 passed (esecutore); voice_tempi 12 passed e voice_server 331 passed (revisore). 5 mutanti dell'esecutore presi; 1 mutante del revisore sopravvive (R-1026S-1).

## Anomalie

- Il codice l'ha scritto un agente esecutore nel worktree; revisore, commit, report e PR fatti da questa sessione.
- `primo_audio` è «audio pronto nel server» (o inviato, con l'anticipo), non «arrivato al client»: la rete verso il telefono non è misurata.

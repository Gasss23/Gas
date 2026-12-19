# Ultimo report — 2026-12-18 — Voce più rapida, fetta 1: tempi per fase

## DECISIONI UMANE RICHIESTE

1. Merge della PR (ramo `claude/voce-tempi`): tocca `.github/workflows/ci.yml` (solo il nome del file di test nuovo), quindi il check del bot sarà neutral e il merge lo decide l'operatore.
2. Dopo il merge, sul Mac: `git pull` in `~/Gas` e riavvio del server voce. Dopo qualche giorno d'uso: `python3 -m modules.voice.tempi --ultimi 50` e output all'agente (riga in «Da fare sul Mac»).

## Esito

- **Riallineamento a main ff2cf804 (19-12, «Mergia tutte» dell'operatore, dopo #503 e #507)**: `FATTO` — merge 33d9a850, conflitti in report, memoria e ci.yml (tenuti entrambi i file di test); server.py fuso da solo col buongiorno della #520, controllato dal revisore; review #1039-S-merge APPROVATO CON RISERVE (R-1039Sm-1 BASSA; R-1039Sm-2/3 corrette). Test 605 passed. Nello stato: riserve della #507 (frasi «10 s» corrette, riga #504 doppia tolta) e di #511/#512.

- **Riga `TEMPI VOCE` per ogni turno parlato nel server voce**: `FATTA` — ms di trascrizione, cervello fino alla prima frase, cervello intero, sintesi della prima frase, primo audio pronto, totale; formato (lista bianca), ingresso, esito, anticipo, provider e modello (nomi ripuliti). Niente testi né token; fail-safe §9; nessuna chiamata di rete in più. La vecchia riga «tempi voce (…)» resta (la leggono manutenzione e i client).
- **Riepilogo `python -m modules.voice.tempi [log] [--ultimi N]`**: `FATTO` — mediana, 90° percentile e massimo per fase dal `gas_debug.log` e dalle rotazioni.
- **Correzioni delle riserve (bot #509 V-1/V-2, R-1026S-1/2)**: `FATTE` — l'anticipo conta solo se è il primo audio sentito (con l'annuncio dei compiti finiti davanti no), test del ramo anticipo preso dai pezzi, formato json per le richieste a testo (82aae700).
- **Fetta 2 (attaccare la fase più lenta)**: `DA FARE — dopo i numeri veri dal Mac`.

Review: APPROVATO CON RISERVE (R-1026S-1 BASSA, R-1026S-2 COSMETICA; il revisore ha numerato la review #1026-S, numero già usato per la #503 su un altro ramo). #1030-S APPROVATO CON RISERVE sulle correzioni: R-1026S-1/2 chiuse; resta la V-2 BASSA della verifica esterna (provider e modello «-» su due strade del kernel).

Test: voice_server + voice_tempi + voice_stt + manutenzione 575 passed (esecutore); voice_tempi 12 passed e voice_server 331 passed (revisore). 5 mutanti dell'esecutore presi; 1 mutante del revisore sopravviveva (R-1026S-1), ora ucciso. Dopo le correzioni: voice_server + voice_tempi 346 passed.

## Anomalie

- Il codice l'ha scritto un agente esecutore nel worktree; revisore, commit, report e PR fatti da questa sessione.
- `primo_audio` è «audio pronto nel server» (o inviato, con l'anticipo), non «arrivato al client»: la rete verso il telefono non è misurata.

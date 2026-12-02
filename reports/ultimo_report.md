# Ultimo report — 2026-12-02 — Bot di verifica: «la gravità si legge dall'etichetta» (PR #424), riallineata a main

Sotto-chat di M1 (session_01FgYcG4uNEqggobeJsbmE93), ramo `claude/bot-gravita-etichetta`, PR #424. Il 2/12 l'operatore ha dato l'ok al merge (via M1): ramo riallineato a main due volte (main si è mosso con la #423), il merge lo fa M1.

## DECISIONI UMANE RICHIESTE

1. **Merge della PR #424: lo fa M1** con l'ok dato dall'operatore il 2/12 (la variante è stata scelta il 30/11; la via stretta #429 è scartata). Restano aperte, tracciate in `reports/stato_progetto.md`: R-895-2, R-895-3, R-896-1 (BASSE, solo test mancanti) e R-914-2 (BASSA, preesistente su main: bacheca e piano delle mani alla voce letti dall'esecutore ma fuori da `MACCHINA_BOT`). Bot su e222d635: V-1 BASSA (righe BASSE confermate che chiedono di correggere «prima del merge» passano; decide l'operatore se tenerlo). R-916-1 (BASSA, della #423): finding del bot sulla #423 portati in stato.
2. Il file è nella macchina del bot: check `verifica-bot` neutral, il merge lo decide l'operatore (CLAUDE.md §10).

## Esito per fetta

- **Riallineamento a main (2-12)**: FATTO — 3457977c, merge di origin/main 79ac26b0 (#428, #433, #434). `bot_esito.py` e il test si fondono da soli: 808 passed; sui 401 verdetti veri cambiano solo i 5 falsi rossi attesi. Revisore #914-BOT APPROVATO CON RISERVE: R-914-1 (stato e bacheca da aggiungere all'indice) risolta prima del commit; R-914-2 BASSA preesistente portata nello stato.
- **Secondo riallineamento (2-12, entra la #423)**: FATTO — 5ef69f7e, merge di origin/main a490de73. Codice disgiunto, `bot_esito.py` e test identici (808 passed). Revisore #916-BOT APPROVATO CON RISERVE: R-916-1 (V-1 BASSA e V-2 COSMETICA del bot sulla #423, mai finite in un report) portata in stato; dall'handoff della #423 portati in stato anche i passi sul Mac e la decisione sul `.env` della scheda.
- **B — la gravità di un finding minore si legge dalla sua etichetta**: FATTA come alternativa (f7903de, correzione delle riserve nel commit successivo).
  - Una riga `V-n (BASSA|COSMETICA)` confermata dal campo strutturato: nel corpo non vale più la regola a parole minuscole. Restano bloccanti: seconda etichetta in testa, parentesi con gravità, maiuscole fuori citazione, «gravità X», id con gravità, secondo finding sulla riga (riletto con le regole di prima). Tutte le altre righe: regole di prima.
  - Falsi rossi veri chiusi: #411, #394, #358, #365, #395. Sui 401 verdetti veri del bot (PR #300-#414) cambiano solo questi 5, tutti da NO a sì.
  - 31 casi di test esistenti cambiano esito: spostati in `TestEtichettaDecide` con tre letture (etichetta confermata → sì, etichetta tolta → NO, campo discorde → NO).
  - Revisore #888-BOT (R-888-1/2/3) → 81c9a29 → #889-BOT (R-889-1: citazione tagliata da un'etichetta annidata) → 2022f2e5 (R-889-1 chiusa, più le lezioni R-890-1 e R-891-1 della via stretta) → #894-BOT (R-894-1/2/3/4; la verifica esterna #424 ha portato le prime due a V-1 MEDIA) → ba3460cd (nel dubbio sulle virgolette dritte o sui backtick il corpo si legge come su main) → #895-BOT (R-895-1/2/3) → 3d9834bb (V-1 MEDIA del bot su 56ef6481: nella coda del verdetto l'etichetta non decide più; R-895-1 chiusa) → #896-BOT APPROVATO CON RISERVE: **aperte R-895-2, R-895-3, R-896-1, tutte BASSE** (test mancanti per le regole del dubbio e per metà dell'unione delle coppie; backtick fra righe e id con trattino Unicode), da chiudere prima di un eventuale merge di questa variante.
- **A — via stretta**: PR #429, scartata dall'operatore.
- **C — macchina dei merge in `MACCHINA_BOT`**: PR #428, mergiata da M1 (ec95ed86); entrata qui col riallineamento.

## Anomalie

- Il bot su 56ef6481 ha trovato una V-1 MEDIA vera (esenzione anche nella coda del verdetto), chiusa in 3d9834bb.

- Il bot di main dà failure «finding MEDIA» anche sui verdetti di sole BASSE di questa PR e della #429: i verdetti su un classificatore parlano di parole di gravità. Su #424 (7bab85b9) le frasi «gravità grave» e «alta copertura»; su #429 un «MEDIA» maiuscolo in prosa. Il NO è definitivo per SHA: per il ruleset serve un commit nuovo o la decisione dell'operatore.
- Sesto falso rosso vero (bot su #429, ac84b3da, «come bloccante» in V-2 BASSA): con questa variante passa, con main e #429 no (test con il testo vero).

- Riserva preesistente (non di questa PR): la regola R-159-3 (`_FINDING_GRAVITA`) è quadratica su righe lunghe con tanti id senza parentesi (lentezza, non crash: tetto 1 MB).
- Nota della review #888-BOT: «Nessun finding di priorità alta.» nella sezione FINDING ora blocca (nuovo falso rosso, nel verso sicuro; nel corpus non compare mai).

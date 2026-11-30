# Ultimo report — 2026-11-30 — Bot di verifica: «la gravità si legge dall'etichetta» (PR ALTERNATIVA)

Sotto-chat di M1 (session_01FgYcG4uNEqggobeJsbmE93), ramo `claude/bot-gravita-etichetta`, PR #424. Lavoro «fantasma» della notte del 29/11: niente merge.

## DECISIONI UMANE RICHIESTE

1. **Scegliere fra questa PR (B) e la via stretta #429 (A)**, che M1 ha scelto stanotte: toccano le stesse righe di `scripts/bot_esito.py`, si mergia UNA sola. Il confronto, coi pro e i contro, sta nella #429 e in `reports/stato_progetto.md` (riga «Bot di verifica, falsi rossi del classificatore», sul ramo della #429). Se si sceglie B, prima del merge vanno chiuse R-895-2/3 e R-896-1 (BASSE, test mancanti e casi di confine).
2. Il file è nella macchina del bot: check `verifica-bot` neutral, il merge lo decide l'operatore (CLAUDE.md §10).

## Esito per fetta

- **B — la gravità di un finding minore si legge dalla sua etichetta**: FATTA come alternativa (f7903de, correzione delle riserve nel commit successivo).
  - Una riga `V-n (BASSA|COSMETICA)` confermata dal campo strutturato: nel corpo non vale più la regola a parole minuscole. Restano bloccanti: seconda etichetta in testa, parentesi con gravità, maiuscole fuori citazione, «gravità X», id con gravità, secondo finding sulla riga (riletto con le regole di prima). Tutte le altre righe: regole di prima.
  - Falsi rossi veri chiusi: #411, #394, #358, #365, #395. Sui 401 verdetti veri del bot (PR #300-#414) cambiano solo questi 5, tutti da NO a sì.
  - 31 casi di test esistenti cambiano esito: spostati in `TestEtichettaDecide` con tre letture (etichetta confermata → sì, etichetta tolta → NO, campo discorde → NO).
  - Revisore #888-BOT (R-888-1/2/3) → 81c9a29 → #889-BOT (R-889-1: citazione tagliata da un'etichetta annidata) → 2022f2e5 (R-889-1 chiusa, più le lezioni R-890-1 e R-891-1 della via stretta) → #894-BOT (R-894-1/2/3/4; la verifica esterna #424 ha portato le prime due a V-1 MEDIA) → ba3460cd (nel dubbio sulle virgolette dritte o sui backtick il corpo si legge come su main) → #895-BOT (R-895-1/2/3) → 3d9834bb (V-1 MEDIA del bot su 56ef6481: nella coda del verdetto l'etichetta non decide più; R-895-1 chiusa) → #896-BOT APPROVATO CON RISERVE: **aperte R-895-2, R-895-3, R-896-1, tutte BASSE** (test mancanti per le regole del dubbio e per metà dell'unione delle coppie; backtick fra righe e id con trattino Unicode), da chiudere prima di un eventuale merge di questa variante.
- **A — via stretta**: PR #429 (scelta di M1).
- **C — macchina dei merge in `MACCHINA_BOT`**: PR #428 (compito di M1 dopo la verifica esterna #419).

## Anomalie

- Il bot su 56ef6481 ha trovato una V-1 MEDIA vera (esenzione anche nella coda del verdetto), chiusa in 3d9834bb.

- Il bot di main dà failure «finding MEDIA» anche sui verdetti di sole BASSE di questa PR e della #429: i verdetti su un classificatore parlano di parole di gravità. Su #424 (7bab85b9) le frasi «gravità grave» e «alta copertura»; su #429 un «MEDIA» maiuscolo in prosa. Il NO è definitivo per SHA: per il ruleset serve un commit nuovo o la decisione dell'operatore.
- Sesto falso rosso vero (bot su #429, ac84b3da, «come bloccante» in V-2 BASSA): con questa variante passa, con main e #429 no (test con il testo vero).

- Riserva preesistente (non di questa PR): la regola R-159-3 (`_FINDING_GRAVITA`) è quadratica su righe lunghe con tanti id senza parentesi (lentezza, non crash: tetto 1 MB).
- Nota della review #888-BOT: «Nessun finding di priorità alta.» nella sezione FINDING ora blocca (nuovo falso rosso, nel verso sicuro; nel corpus non compare mai).

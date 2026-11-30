# Ultimo report — 2026-11-30 — Bot di verifica: «la gravità si legge dall'etichetta» (PR ALTERNATIVA)

Sotto-chat di M1 (session_01FgYcG4uNEqggobeJsbmE93), ramo `claude/bot-gravita-etichetta`, PR #424. Lavoro «fantasma» della notte del 29/11: niente merge.

## DECISIONI UMANE RICHIESTE

1. **Scegliere fra questa PR (B) e la via stretta (A)**, che M1 ha scelto stanotte: toccano le stesse righe di `scripts/bot_esito.py`, si mergia UNA sola. Il confronto, coi pro e i contro, sta nella PR A e in `reports/stato_progetto.md` (riga «Bot di verifica, falsi rossi del classificatore», sul ramo della PR A).
2. Il file è nella macchina del bot: check `verifica-bot` neutral, il merge lo decide l'operatore (CLAUDE.md §10).

## Esito per fetta

- **B — la gravità di un finding minore si legge dalla sua etichetta**: FATTA come alternativa (f7903de, correzione delle riserve nel commit successivo).
  - Una riga `V-n (BASSA|COSMETICA)` confermata dal campo strutturato: nel corpo non vale più la regola a parole minuscole. Restano bloccanti: seconda etichetta in testa, parentesi con gravità, maiuscole fuori citazione, «gravità X», id con gravità, secondo finding sulla riga (riletto con le regole di prima). Tutte le altre righe: regole di prima.
  - Falsi rossi veri chiusi: #411, #394, #358, #365, #395. Sui 401 verdetti veri del bot (PR #300-#414) cambiano solo questi 5, tutti da NO a sì.
  - 31 casi di test esistenti cambiano esito: spostati in `TestEtichettaDecide` con tre letture (etichetta confermata → sì, etichetta tolta → NO, campo discorde → NO).
  - Revisore #888-BOT APPROVATO CON RISERVE (R-888-1/2/3 BASSE) → riserve chiuse (81c9a29) → #889-BOT APPROVATO CON RISERVE: **R-889-1 BASSA aperta**, da chiudere prima di un eventuale merge di questa variante (una citazione "…" con dentro un'etichetta minore annidata viene tagliata e la sua chiusura si accoppia con la citazione dopo).
- **A — via stretta**: in un'altra PR (scelta di M1).
- **C — macchina dei merge in `MACCHINA_BOT`**: in un'altra PR (compito di M1 dopo la verifica esterna #419).

## Anomalie

- Riserva preesistente (non di questa PR): la regola R-159-3 (`_FINDING_GRAVITA`) è quadratica su righe lunghe con tanti id senza parentesi (lentezza, non crash: tetto 1 MB).
- Nota della review #888-BOT: «Nessun finding di priorità alta.» nella sezione FINDING ora blocca (nuovo falso rosso, nel verso sicuro; nel corpus non compare mai).

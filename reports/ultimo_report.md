# Ultimo report — 2026-12-10 — Documenti vecchi riallineati (roadmap 5.3 e 5.9)

## DECISIONI UMANE RICHIESTE

1. Merge della PR #464 (https://github.com/Gasss23/Gas/pull/464). Sono solo documenti; l'operatore ha già detto sì e lo fa M1.

## Esito

Fetta unica: **documenti da riallineare** (roadmap 5.3 e 5.9). È una voce fuori da R6 e R9, non di sicurezza, senza decisioni dell'operatore, col minimo di token, scelta come chiesto da M1. **FATTA**.

- `reports/runbook_s1_hardening.md`: in cima la nota «storico». Il server Hetzner non esiste più; il nuovo è Netcup.
- `reports/setup_verifica_bot.md`: il passo F è segnato come fatto. `verifica-bot` è tra i check obbligatori, verificato il 2026-10-08 (CLAUDE.md §10).
- `reports/roadmap.md` §5.9: chiuse le voci già vere nei file:
  - regole operative R1/R2 superate;
  - menzioni di Hetzner;
  - passo F del bot.
  La riga di `setup_notte.md` (5.3) l'aveva già chiusa la #457: ho tenuto la sua versione.

Solo documenti: niente revisore né verifica esterna.

- Merge di main 5ff8b57e (11-12, su richiesta di M1: la PR era in conflitto). Conflitti solo nei report di sessione (regola 3). Il merge porta da main file del perimetro identici, quindi il revisore ha fatto un controllo a tre vie: #950-DOC-merge APPROVATO.
- Merge di main 2b31f496 (98badadb, fatto da M1 sul ramo, non da me): ha portato la #462 e altro.
- Riserve del bot (11-12):
  - su 3ae5d272 e 1ba11e99, APPROVATO CON RISERVE:
    - V-1 BASSA: `roadmap_da_valutare.md` citava ancora Hetzner come server;
    - V-2 COSMETICA: mancava una riga vuota dopo la nota del runbook;
    - V-3 COSMETICA: il titolo del commit 92a0f1af nomina anche `setup_notte`, che la PR non tocca;
  - su 98badadb, BOCCIATO: V-1 MEDIA, quelle riserve non erano tracciate e l'handoff §7 diceva «Nessuna».
- Correzioni (23388ae0):
  - nota Netcup in `roadmap_da_valutare.md` e riga della roadmap corretta;
  - riga vuota nel runbook;
  - riserve tracciate in `reports/stato_progetto.md`;
  - handoff riscritto.
  V-3 resta: un commit pushato non si riscrive.

- Merge di main b7b7c169 (11-12, su richiesta di M1, dopo #461 e #463): conflitti solo nei report e nella memoria (regola 3); stato di main più le riserve del bot sulla #464. Review #953-DOC-merge APPROVATO CON RISERVE (stato in ritardo, chiuso qui).

- Merge di main 927b3abc (11-12, dopo la #451): R-954DOC-1 chiusa, il blocco della #451 è passato dalle PR aperte alle riserve aperte e la riga «Ultimo aggiornamento» è aggiornata. Review #954-DOC-merge APPROVATO CON RISERVE.

- Bot su fd716857: solo BASSE e COSMETICHE, ma check failure per un falso rosso del classificatore (la frase «Nessun finding ALTA o MEDIA»). Corrette V-1, V-2 e V-3; V-4 (stato oltre le 100 righe) resta. Il falso rosso va in una fetta a parte.

## Anomalie

- Il primo ramo (`claude/riallinea-setup-notte`, da main 069284a2) col merge di main avrebbe portato nel diff staged anche il codice arrivato da main, cioè il perimetro di review. Ho ripreso il solo commit dei documenti su un ramo nuovo da main b522727c (`claude/riallinea-documenti`). Il vecchio ramo non ha PR ed è superato.

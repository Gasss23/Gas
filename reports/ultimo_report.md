# Report — 2026-12-10 — Stato del progetto: PR #459 e #460 unite e riallineate a main (sotto-chat di M1)

## DECISIONI UMANE RICHIESTE

1. Merge della PR #460 (solo documenti): la porta M1 all'operatore. La #459 è chiusa, con un commento che rimanda alla #460.

## Esito

Richiesta di M1: unire la #459 (chat CRM) e la #460 in una sola PR riallineata a main, chiudere le V-1 del bot di tutte e due, chiudere l'altra PR.
- **Riallineamento a main 5ff8b57e** — FATTA. Merge `14f2b23b`: per i file in conflitto ho preso la versione di main, poi ho rimesso il contenuto delle due PR. Memoria del revisore unita (righe della #460 e della #459, nessun doppione). Review #960-merge APPROVATO.
- **Contenuto della #459 portato qui** — FATTA:
  - decisioni 26-28 del CRM, domanda 2 con la risposta parziale, guida §7 e riga del CRM nella roadmap (diff della #459 applicata pulita);
  - fatti del CRM sul Mac (copia cifrata attiva dal 10-12, prova di ripristino fatta, `git stash` sul Mac);
  - «Da fare sul Mac» aggiornato e prossimo passo 6 (deal per broker e messaggi al momento giusto).
- **V-1 del bot sulla #460** — FATTA. «PR aperte» elenca esattamente le PR aperte su GitHub dopo questa: #449, #451, #461, #462, #463, #464, #413.
- **V-1 del bot sulla #459** — FATTA. La riga «Firma #435» su main dice già che la #445 è mergiata. Nella riga «Notte #423 e CRM» il residuo della voce 9 è chiuso dalla #440.
- **Stato** — #458 e #444 fra le mergiate; prossimi passi 1 e 4 aggiornati; la notizia della #460 in bacheca è rimessa.
- **#459** — chiusa con un commento che rimanda alla #460.
- **V-1 MEDIA del bot su 4d7d6bae** — FATTA. Tre righe di main nella memoria del revisore (#391, #599, #692-M2) erano state spezzate dalla mia pulizia dei doppioni (`splitlines()` taglia anche su separatori non standard). Ora la memoria è quella di main più le 6 righe nuove.

## Anomalie

- Cosmetiche della #960: «PR aperte» diventa esatta solo dopo il merge della #460 e la chiusura della #459; lo stato è a 128 righe, sopra le ~100 di CLAUDE.md §11.
- I fatti sul Mac del CRM sono dichiarazioni dell'operatore portate dalla #459: il repo non vede il Mac.

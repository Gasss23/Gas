# Ultimo report — 2026-12-18 — Server voce: riserve basse dei token di sessione (#496)

Sotto-chat di M1, ramo `claude/voce-sessione-basse`, PR #498.

## DECISIONI UMANE RICHIESTE

1. Merge della PR #498 secondo CLAUDE.md §10. Il merge autonomo esteso richiede, per le fette di sicurezza come questa (token), il secondo passaggio OK di M1.

## Esito

- **Fetta 1 — Bot #496 V-1 su 05a03a25**: FATTA. La scadenza delle sessioni segue l'orologio (`time.time`).
- **Fetta 2 — Bot #496 V-1 su 91e76beb e R-999S-2**: FATTA. Una sessione chiusa resta ricordata come revocata. Il valore è negativo, quindi non torna valida nemmeno con l'orologio spostato indietro (R-1005S-1).
- **Fetta 3 — Verifica esterna #496**: FATTA. Con 32 sessioni vive la nuova riceve 429.
- **Fetta 4 — Secondo passaggio di M1 sulla #496**: FATTA.
  - Tetto di 20 aperture all'ora; «chiudi tutte» lo azzera.
  - Dichiarati nella proposta il token di sessione valido su ogni endpoint e il piano di passaggio (rollout).
- **Fetta 5 — Bot #496 V-4 e cosmetiche**: FATTA. Lo stato della richiesta si azzera all'inizio; aggiunti i test su conferma, chiuse e giorno di ricordo.
- **Fail-closed fuori da 127.0.0.1 riprovato con le sessioni**: SALTATA. Le sessioni non toccano quel ramo; la riserva è registrata.
- Test: `tests/test_unit_voice_server.py` 271 passed.
- Revisore: #1005-S e #1007-S APPROVATO CON RISERVE.

## Anomalie

- Per committare il merge della #497 in una worktree separata, il gate di review (che guarda `/home/user/Gas`) ha richiesto di committare prima questo ramo. Ho committato il diff della #1005-S con le sue riserve, poi le ho chiuse nel delta della #1007-S.

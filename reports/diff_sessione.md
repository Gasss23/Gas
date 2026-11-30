# Diff della sessione — 2026-11-29 — Mani alla voce: #415 tenuta verde, conferma dell'annullo a voce, F5 fantasma

Rami (impilati, nessuno mergiato stanotte): `claude/mani-voce-f4` (PR #415) → `claude/mani-voce-conferma` (PR #416) → `claude/mani-voce-f5` (PR #417) → `claude/mani-voce-basse` (PR #418) → `claude/mani-voce-presa` (PR #419) → `claude/mani-voce-bloccate` (PR #420) → `claude/mani-voce-cosmetiche`. #411, #412 e #414 sono su main dal 29/11.

- `modules/sviluppo/cassetta.py`: annullo a voce con conferma (`Conferme`, `annulla_a_voce`, `conferma_annullo`, stesso mittente, 60 secondi); titolo nella risposta al merge; frase a voce «è mergiata».
- `modules/sviluppo/esiti.py`: `ESITO: mergiata`, chiave `SHA:` (R-896MV-1).
- `modules/sviluppo/esecutore.py` (nuovo): regole deterministiche dell'esecutore F5, riga di comando `scegli|merge`.
- `.claude/esecutore_richieste.md` (nuovo): prompt fisso dell'esecutore.
- `modules/telegram/bot.py`: conferma dell'annullo dai vocali, «sì» scritto dopo, domanda che cade sui messaggi non fidati.
- `modules/voice/server.py`: conferma sul Mac, anche nel seguito prima del filtro dei frammenti; il turno «mergia N» fa cadere la domanda (bot #416 V-1); merge rifiutato anche senza root (bot #415 V-2).
- `modules/sviluppo/cassetta.py` (note basse): rilettura della pagina precedente (R-881MV-1), `_domande_potate` (DOMANDE_MAX 1000), suggerimento nella risposta a «no N» senza domanda.
- `tests/test_unit_cassetta.py`, `tests/test_unit_esecutore.py` (nuovo); `.github/workflows/ci.yml`: step della suite dell'esecutore.
- `reports/mani_voce_piano.md`: §6 decisioni del 29/11, §7 F5 fantasma e passi di attivazione.
- `modules/sviluppo/esecutore.py` (correzioni): `prese_bloccate`, check filtrati per `app.slug`.
- `.claude/perimetro_review.txt`: aggiunto `.claude/esecutore_richieste.md` (verifica esterna #418 V-2).
- `.claude/agents/memoria_revisore.md`: righe #894-MV … #906-MV.

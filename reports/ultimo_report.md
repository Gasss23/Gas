# Ultimo report — 2026-12-19 — proposta: comandi sul Mac in una gabbia (PR #534)

## DECISIONI UMANE RICHIESTE

1. Le 8 scelte del §8 di `reports/proposta_comandi_mac.md`:
   1. gabbia;
   2. dove lavora Gas;
   3. rete;
   4. numeri dei tetti;
   5. nomi della chiave di arresto;
   6. come il diff diventa PR;
   7. comandi fuori dalla copia;
   8. se vale anche di notte.

   Ognuna ha una raccomandazione. Prima della fetta 2 servono anche `sw_vers`, `uname -m` e `which sandbox-exec` lanciati sul Mac.
2. Merge della PR #534: solo documenti (`reports/`), quindi segue la regola di merge di CLAUDE.md §10. La mergia M1.

## Esito

- **Fetta 1 — proposta scritta, senza codice** (richiesta di M1 per la priorità dell'operatore del 19-12): `FATTA`. Contenuto di `reports/proposta_comandi_mac.md`:
  - com'è oggi;
  - 5 opzioni di gabbia a confronto;
  - raccomandazione: Seatbelt, copia di lavoro, nessuna rete, sonda fail-closed;
  - tetti;
  - chiave di arresto;
  - cosa resta a firma;
  - come Gas prova le modifiche;
  - fette successive;
  - decisioni dell'operatore.
- Letti prima: CLAUDE.md, `reports/roadmap.md` (R7, R10 e Mani alla voce F5), `reports/mani_voce_piano.md`, `reports/recinto_autonomia.md` e il codice di `run_command` in `gas.py` (allowlist vuota, bwrap, ambiente ripulito).
- `reports/stato_progetto.md`: riga della PR #534 e decisione 16. `reports/roadmap.md`: voce in R10.
- **Fette 2-6**: `DEFERITA — aspettano le decisioni dell'operatore`.

Revisore: non richiesto (nessun file del perimetro di review).

## Anomalie

- Nessuna.

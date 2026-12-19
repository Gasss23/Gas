# HANDOFF — Dossier di fine sessione

**Sessione:** 2026-12-19 — proposta: comandi sul Mac in una gabbia, prove nella copia e chiave di arresto (sotto-chat di M1, priorità dell'operatore del 19-12)

---

## §0 DECISIONI UMANE RICHIESTE

1. Merge della PR #534 (https://github.com/Gasss23/Gas/pull/534), numero e URL dalla risposta di `gh api repos/Gasss23/Gas/pulls -X POST`. Solo documenti, quindi vale la regola di merge di CLAUDE.md §10; la mergia M1.
2. Le 8 scelte del §8 di `reports/proposta_comandi_mac.md`, ognuna con una raccomandazione:
   1. gabbia;
   2. copia di lavoro;
   3. rete;
   4. numeri dei tetti;
   5. nomi della chiave di arresto;
   6. come il diff diventa PR;
   7. comandi fuori dalla copia;
   8. se vale anche di notte.

   Prima della fetta 2 servono `sw_vers`, `uname -m` e `which sandbox-exec` lanciati sul Mac.

---

## §1 SCOPE & ESITO FETTE

- **Fetta 1 — proposta scritta, senza codice**: `FATTA` (`reports/proposta_comandi_mac.md`). Copre:
  - lo stato di oggi;
  - 5 opzioni di gabbia, con la raccomandazione Seatbelt;
  - i tetti e la chiave di arresto;
  - cosa resta a firma;
  - le prove in una copia del repo;
  - le fette e le decisioni.
- **Stato e roadmap**: `FATTA` (riga della PR #534, decisione 16, voce in R10).
- **Fette 2-6** (sonda e profilo Seatbelt, `run_command` nella gabbia, scrittura nella copia, diff alla PR, strumenti per lo stato del Mac): `DEFERITA — aspettano le decisioni dell'operatore`.

---

## §2 GIT DIFF --STAT (sessione)

BASE = e7a257f8 (merge-base con main).

```
 reports/diff_sessione.md        |   8 +++++---
 reports/handoff.md              | n/d
 reports/proposta_comandi_mac.md | 182 ++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++
 reports/roadmap.md              |   1 +
 reports/stato_progetto.md       |   4 +++-
 reports/ultimo_report.md        |  36 ++++++++++++++++++++++++++++--------
```

NB: la riga di `reports/handoff.md` porta `n/d` (il suo conteggio non è misurabile mentre si scrive) e la riga di totale è tolta (regola «n/d», decisione dell'operatore del 2026-10-24).

## §3 GIT LOG --ONELINE (sessione)

```
24442480 docs(proposta): comandi sul Mac in una gabbia, prove nella copia e chiave di arresto
```

NB: il commit di fine-task che contiene questo file non compare in questo log, per costruzione.

## §4 VERDETTO DEL REVISORE (per commit motore)

nessun diff motore, revisore non richiesto.

## §5 DELTA TEST DEL MOTORE

Nessuna modifica a gas.py/tests/.

## §6 STATO CI

Run sul branch al momento della scrittura (`gh api repos/Gasss23/Gas/actions/runs?branch=claude/mac-comandi-gabbia`):

```
50521832691 verifica-bot 24442480 queued null
50521820355 verifica-bot 24442480 completed skipped
50521789598 CI 24442480 in_progress null
```

- 24442480 (proposta): CI in corso alla scrittura. Il primo verifica-bot è saltato (PR aperta senza etichetta), il secondo è in coda dopo l'etichetta `verifica`.
- Commit di fine-task: run non ancora disponibile alla scrittura dell'handoff.

## §7 RISERVE APERTE

- Nessuna riserva di revisione (nessun diff motore).
- Limiti dichiarati nella proposta:
  - Seatbelt è deprecato da Apple e va provato sul Mac vero;
  - una «fork bomb» veloce può superare il tetto dei processi tra due misure: la ferma il tetto di CPU, e del tutto un utente separato;
  - la rete locale 127.0.0.1 nella gabbia è una scelta dell'operatore (decisione 3).

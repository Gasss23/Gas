# HANDOFF — Dossier di fine sessione

**Sessione:** 2026-12-19 — proposta: comandi sul Mac in una gabbia, prove nella copia e chiave di arresto (sotto-chat di M1, priorità dell'operatore del 19-12)

---

## §0 DECISIONI UMANE RICHIESTE

1. Merge della PR #534 (https://github.com/Gasss23/Gas/pull/534), numero e URL dalla risposta di `gh api repos/Gasss23/Gas/pulls -X POST`. Solo documenti, quindi vale la regola di merge di CLAUDE.md §10; la mergia M1.
2. Le 9 scelte del §8 di `reports/proposta_comandi_mac.md`, ognuna con una raccomandazione:
   1. gabbia;
   2. copia di lavoro;
   3. rete;
   4. numeri dei tetti;
   5. nomi della chiave di arresto;
   6. come il diff diventa PR;
   7. comandi fuori dalla copia;
   8. se vale anche di notte;
   9. quando fare la strada B (`claude -p` nella copia).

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
- **Correzioni dal bot su ee509cf5** (failure per due riserve medie del documento e una bassa): `FATTA` in 53d15f5b. Correzioni:
  - V-1: `manutenzione` e strada B citate, decisione 7 come conferma della scelta del 9/11;
  - V-2: fuga dal gruppo di processi dichiarata, frase sulla fork bomb corretta, utente separato requisito della fetta 3;
  - V-3: notte collegata alle regole già scritte.
- **Fette 2-7** (sonda e profilo Seatbelt con utente separato, `run_command` nella gabbia, scrittura nella copia, diff alla PR, azioni nuove in `manutenzione`, strada B): `DEFERITA — aspettano le decisioni dell'operatore`.

---

## §2 GIT DIFF --STAT (sessione)

BASE = e7a257f8 (merge-base con main).

```
 reports/diff_sessione.md        |   8 +++++---
 reports/handoff.md              | n/d
 reports/proposta_comandi_mac.md | 219 +++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++
 reports/roadmap.md              |   1 +
 reports/stato_progetto.md       |   4 +++-
 reports/ultimo_report.md        |  41 +++++++++++++++++++++++++++++++++--------
```

NB: la riga di `reports/handoff.md` porta `n/d` (il suo conteggio non è misurabile mentre si scrive) e la riga di totale è tolta (regola «n/d», decisione dell'operatore del 2026-10-24).

## §3 GIT LOG --ONELINE (sessione)

```
53d15f5b docs(proposta): correzioni del bot sulla #534 (manutenzione, fuga dei processi, notte)
ee509cf5 docs(fine-task): report della proposta comandi sul Mac in una gabbia, PR #534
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
50521924777 verifica-bot ee509cf5 completed success
50521923092 CI ee509cf5 in_progress null
50521832691 verifica-bot 24442480 completed cancelled
50521820355 verifica-bot 24442480 completed skipped
```

- ee509cf5 (fine-task del primo giro): il workflow del bot è finito, ma il check `verifica-bot` è failure per V-1 e V-2 del documento, corrette in 53d15f5b. CI in corso alla scrittura.
- 24442480 (proposta): verifica-bot saltato (PR senza etichetta) e poi annullato (head cambiata); nessuna CI completata su questo SHA, testato nell'albero di ee509cf5.
- 53d15f5b (correzioni) e il commit di fine-task di questo giro: run non ancora disponibile alla scrittura dell'handoff.

## §7 RISERVE APERTE

- Nessuna riserva di revisione (nessun diff motore).
- Bot su ee509cf5 (failure): V-1 e V-2 (riserve medie del documento), V-3 (bassa), tutte corrette in 53d15f5b; nota preesistente sulla lunghezza dello stato (riserva della #493, già registrata).
- Limiti dichiarati nella proposta:
  - Seatbelt è deprecato da Apple e va provato sul Mac vero;
  - senza utente separato un processo può uscire dal gruppo e una fork bomb non si ferma in tempo: per questo l'utente separato è requisito della fetta 3;
  - la rete locale 127.0.0.1 nella gabbia è una scelta dell'operatore (decisione 3).

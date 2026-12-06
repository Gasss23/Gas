# HANDOFF — Dossier di fine sessione

**Sessione:** 6 dicembre 2026, deal per broker e obiettivi da rivedere (ramo `claude/nifty-galileo-3k7kbm`, ripartito da main `24acdd1a` dopo il merge della PR #441)

---

## §0 DECISIONI UMANE RICHIESTE

1. Merge della PR #443 (https://github.com/Gasss23/Gas/pull/443): solo documenti, si mergia secondo la regola di CLAUDE.md §10.
2. Domanda 2 di `reports/crm/domande.md`: gli obiettivi da decidere insieme prima dei primi messaggi veri ai clienti (quanto guadagnare, ogni quanto scrivere).

## §1 SCOPE & ESITO FETTE

- **Fetta 1 — Deal per broker**: REGISTRATA, da costruire. Decisione 24 e fetta 2 di `reports/crm/guida.md` §7 (le fette dopo sono rinumerate). Le cifre solo nel CRM, mai nel repo.
- **Fetta 2 — Obiettivi da rivedere**: REGISTRATA come domanda 2 di `reports/crm/domande.md`. La domanda 1 ora dice che i servizi si inseriscono nel CRM.
- **Fetta 3 — Stato**: riga delle richieste nuove; PR #441 mergiata (24acdd1a); V-1 del bot sulla #441 chiusa.

## §2 GIT DIFF --STAT (sessione)

```
 reports/crm/decisioni.md  |   4 ++++
 reports/crm/domande.md    |   3 ++-
 reports/crm/guida.md      |   9 +++++----
 reports/diff_sessione.md  |  14 +++++---------
 reports/handoff.md        | n/d
 reports/stato_progetto.md |   5 +++--
 reports/ultimo_report.md  |  20 ++++++++------------
```

NB: la riga di `reports/handoff.md` dice `n/d` e manca la riga di totale (regola «n/d»): il conteggio dell'handoff non si può misurare mentre lo si scrive.

## §3 GIT LOG --ONELINE (sessione)

```
c8ed02c5 docs(fine-task): handoff §6 con la run vera del primo commit
5f7313cd docs(fine-task): report di deal per broker e obiettivi da rivedere
8b2f4fa0 docs(crm): deal per broker e obiettivi da rivedere prima di scrivere ai clienti
```

NB: il commit di fine-task che contiene questo file non compare in questo log, per costruzione.

## §4 VERDETTO DEL REVISORE (per commit motore)

Nessun diff del motore: revisore non richiesto. Tutti i file toccati sono in `reports/`, fuori da `.claude/perimetro_review.txt`.

## §5 DELTA TEST DEL MOTORE

Nessuna modifica a gas.py/tests/.

## §6 STATO CI

```
queued		CRM: deal per broker e obiettivi da rivedere (richieste del 6 dicembre)	verifica-bot	claude/nifty-galileo-3k7kbm	pull_request_target	47712773791	13s	2026-12-06T22:52:55Z
in_progress		CRM: deal per broker e obiettivi da rivedere (richieste del 6 dicembre)	verifica-bot	claude/nifty-galileo-3k7kbm	pull_request_target	47712773292	14s	2026-12-06T22:52:54Z
in_progress		docs(fine-task): handoff §6 con la run vera del primo commit	CI	claude/nifty-galileo-3k7kbm	push	47712770887	15s	2026-12-06T22:52:53Z
```

- `8b2f4fa0` (documenti del CRM e stato): run CI 47712707705 (push).
- `5f7313cd` (primo commit dei report): run CI 47712750744 (push).
- `c8ed02c5` (§6 corretto): run CI 47712770887 (push).
- Commit di fine-task che contiene questa versione: run non ancora disponibile alla scrittura dell'handoff. Lo stato vero è sulla pagina della PR #443.

## §7 RISERVE APERTE

- Copia cifrata del CRM non ancora confermata ATTIVA sul Mac: l'operatore la sta accendendo.
- Restano le riserve delle PR precedenti in `reports/stato_progetto.md`.

# HANDOFF — Dossier di fine sessione

**Sessione:** 6 dicembre 2026, regola dei comandi copiabili (ramo `claude/nifty-galileo-3k7kbm`, ripartito da main `51c9828f` dopo il merge della PR #437)

---

## §0 DECISIONI UMANE RICHIESTE

1. Merge della PR #441 (https://github.com/Gasss23/Gas/pull/441): solo documenti, si mergia secondo la regola di CLAUDE.md §10.

## §1 SCOPE & ESITO FETTE

- **Fetta 1 — Comandi in blocchi copiabili**: FATTA. CLAUDE.md §3, «Stile verso l'operatore», punto (5): ogni comando da lanciare va in un blocco di codice a sé, uno per passo. Richiesta dell'operatore del 6-12.
- **Fetta 2 — Bacheca e stato**: FATTA. Notizia in `reports/bacheca.md`. In `reports/stato_progetto.md` la riga della regola, lo stato del Mac (token nuovo, CRM acceso, copia cifrata ancora spenta) e la PR #437 segnata come mergiata (51c9828f).

## §2 GIT DIFF --STAT (sessione)

```
 CLAUDE.md                 |   2 +-
 reports/bacheca.md        |   1 +
 reports/diff_sessione.md  |  15 ++++++++-------
 reports/handoff.md        | n/d
 reports/stato_progetto.md |   3 ++-
 reports/ultimo_report.md  |  29 +++++++++--------------------
```

NB: la riga di `reports/handoff.md` dice `n/d` e manca la riga di totale (regola «n/d»): il conteggio dell'handoff non si può misurare mentre lo si scrive.

## §3 GIT LOG --ONELINE (sessione)

```
8d421fb4 docs(stile): comandi da lanciare sempre in un blocco copiabile
```

NB: il commit di fine-task che contiene questo file non compare in questo log, per costruzione.

## §4 VERDETTO DEL REVISORE (per commit motore)

Nessun diff del motore: revisore non richiesto. I file toccati (CLAUDE.md e reports/) sono fuori da `.claude/perimetro_review.txt`.

## §5 DELTA TEST DEL MOTORE

Nessuna modifica a gas.py/tests/.

## §6 STATO CI

```
completed	skipped	Regola: comandi da lanciare sempre in un blocco copiabile	verifica-bot	claude/nifty-galileo-3k7kbm	pull_request_target	47710113925	1s	2026-12-06T22:26:33Z
in_progress		docs(stile): comandi da lanciare sempre in un blocco copiabile	CI	claude/nifty-galileo-3k7kbm	push	47710104033	27s	2026-12-06T22:26:27Z
completed	success	CRM: token e password della scheda da almeno 12 caratteri (decisione 23)	verifica-bot	claude/nifty-galileo-3k7kbm	pull_request_target	47709216972	2m2s	2026-12-06T22:17:53Z
```

- `8d421fb4` (regola, bacheca, stato): run CI 47710104033 (push), in corso alla scrittura dell'handoff. Lo stato vero è sulla pagina della PR #441.
- Commit di fine-task (questo file): run non ancora disponibile alla scrittura dell'handoff.

## §7 RISERVE APERTE

Nessuna nuova. Le riserve delle PR precedenti restano in `reports/stato_progetto.md`.

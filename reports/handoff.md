# HANDOFF — Dossier di fine sessione

**Sessione:** 2026-12-29 — permesso Accessibilità dato e prova a invio spento OK (chat CRM, solo documenti)

---

## §0 DECISIONI UMANE RICHIESTE

1. Merge della PR #569 (https://github.com/Gasss23/Gas/pull/569): solo documenti; la chat CRM la mergia da sola se bot e CI sono verdi con al massimo note BASSE (CLAUDE.md §10).
2. **Accendere l'invio automatico** (`GAS_CRM_WHATSAPP_AUTO=1`) con una prova vera solo al numero dell'operatore: condizioni (1)-(4) fatte (decisioni 42 e 46).
3. **`--attendi`** (parere della chat CRM: per ora no), **idea 2** (parere: sì, da costruire subito) e **confronto dei testi** (parere: testo 3 contro testo 1): sì o no dell'operatore.
4. Dati per il CRM e cifre CPA: quando l'operatore li ha.

---

## §1 SCOPE & ESITO FETTE

- **Fetta 1 — Prova dopo il permesso** (l'operatore: «fatto»): `invio-prova` a invio spento sul suo numero → «Permesso «Accessibilità»: OK»; l'operatore ha visto il testo di prova nella sua chat: `FATTA`.
- **Fetta 2 — Stato e decisione 46**: condizione (4) dell'invio FATTA, riga in «Fatti sul Mac»: `FATTA`.

---

## §2 GIT DIFF --STAT (sessione)

```
 reports/crm/decisioni.md  |  2 +-
 reports/diff_sessione.md  | 10 +++++-----
 reports/handoff.md        | n/d
 reports/stato_progetto.md |  5 +++--
 reports/ultimo_report.md  | 13 ++++++-------
```

NB: regola «n/d» — il conteggio di `reports/handoff.md` non è misurabile al momento della scrittura; riga di totale tolta. Base: 175aea01 (main col merge della #568).

## §3 GIT LOG --ONELINE (sessione)

```
bf3599b6 docs(crm): permesso Accessibilità dato e prova a invio spento OK (condizione 4 dell'invio)
```

NB: il commit di fine-task che contiene questo file non compare in questo log, per costruzione.

## §4 VERDETTO DEL REVISORE (per commit motore)

nessun diff motore, revisore non richiesto.

## §5 DELTA TEST DEL MOTORE

Nessuna modifica a gas.py/tests/.

## §6 STATO CI

Run sul branch alla scrittura (`gh api actions/runs?branch=claude/nifty-galileo-3k7kbm`, le ultime 3):

```
52426753439 verifica-bot bf3599b6 queued null
52426753376 verifica-bot bf3599b6 in_progress null
52426749352 CI bf3599b6 in_progress null
```

Mappatura dei commit: bf3599b6 (primo commit della #569): run appena partite o non ancora disponibili alla scrittura dell'handoff; il commit di fine-task che contiene questo handoff: run non ancora disponibile alla scrittura dell'handoff.

## §7 RISERVE APERTE

- Bot sulla #568 su 5709c8e1 (pullrequestreview-6538291413): V-1 e V-2 COSMETICHE (data della #566 nell'intestazione dello stato; ordine delle righe del 24-12 in «Fatti sul Mac»), note.
- Bot sulla #563 su cb6366de: V-2 BASSA (`_store()` crea un DB vuoto con un percorso sbagliato) aperta, prossima fetta di codice del CRM.
- Restano quelle nello stato.

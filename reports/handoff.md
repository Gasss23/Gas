# HANDOFF — Dossier di fine sessione

**Sessione:** 2026-12-19 sera — tolti cognome e profili di un collaboratore dal piano editoriale; pull e CRM riavviato sul Mac (chat CRM, solo documenti)

---

## §0 DECISIONI UMANE RICHIESTE

1. **Repo privato o no** (operatore): i dati tolti restano nella storia di git del repo pubblico; solo un repo privato (azione dell'operatore: il token dell'agente non amministra il repo, G-3) o una riscrittura della storia li toglie del tutto. Prima di renderlo privato: verificare che regole del ramo `main` e minuti di Actions restino disponibili col piano GitHub in uso.
2. **Chi corregge i bug delle altre zone** (`reports/analisi_bug_2026-12-19.md`): M1 o l'operatore. Il messaggio diretto della chat CRM a M1 non è partito.
3. Merge di questa PR secondo CLAUDE.md §10 (solo documenti).

---

## §1 SCOPE & ESITO FETTE

- **Dati del collaboratore tolti** dai due piani editoriali `.md`, dal `.pdf` (rigenerato) e da `stato_storico.md` (richiesta dell'operatore: «togliamo il tag»): `FATTA`.
- **Pull e riavvio del CRM sul Mac** (task della #533, fatto via Remote Control): `FATTA`, registrato in «Fatti sul Mac».

---

## §2 GIT DIFF --STAT (sessione)

```
 reports/analisi_bug_2026-12-19.md                |   2 +-
 reports/diff_sessione.md                         |  11 +++++++----
 reports/funnel/piano_editoriale_luca.md          |  12 ++++++------
 reports/funnel/piano_editoriale_luca.pdf         | Bin 273961 -> 277966 bytes
 reports/funnel/piano_editoriale_luca_per_luca.md |  12 ++++++------
 reports/handoff.md                               | n/d
 reports/stato_progetto.md                        |   2 +-
 reports/stato_storico.md                         |   2 +-
 reports/ultimo_report.md                         |  13 ++++++-------
```

NB: regola «n/d» — il conteggio di `reports/handoff.md` non è misurabile al momento della scrittura; riga di totale tolta. Base: f002cb19 (main dopo il merge della #535).

## §3 GIT LOG --ONELINE (sessione)

```
f323cd3b report di fine task: dati del collaboratore tolti, fatti sul Mac
62baf645 doc: tolti cognome e profili social di un collaboratore dal piano editoriale; fatti sul Mac del 19-12 sera
```

NB: il commit di fine-task che contiene questo file non compare in questo log, per costruzione.

## §4 VERDETTO DEL REVISORE (per commit motore)

nessun diff motore, revisore non richiesto.

## §5 DELTA TEST DEL MOTORE

Nessuna modifica a gas.py/tests/.

## §6 STATO CI

Nessun run sui commit di questa sessione alla scrittura: il branch è stato ripartito da main f002cb19 e questi commit non sono ancora stati pushati. I run arrivano col push di `fine_task_finale.sh` e con l'etichetta `verifica` sulla PR.

## §7 RISERVE APERTE

- Nessuna nuova di questa sessione. Restano quelle nello stato (tra cui R-1068CRM-1, R-1069CRM-1/2, V-1 BASSA e V-3 COSMETICA del bot sulla #533, V-2 COSMETICA della #493: stato oltre le 100 righe).

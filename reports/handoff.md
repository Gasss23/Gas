# HANDOFF — Dossier di fine sessione

**Sessione:** 2026-12-29 — condizioni dell'invio automatico del CRM: controllo dell'esperto e backup fatti (chat CRM, solo documenti)

---

## §0 DECISIONI UMANE RICHIESTE

1. Merge della PR #568 (https://github.com/Gasss23/Gas/pull/568): solo documenti; la chat CRM la mergia da sola se bot e CI sono verdi con al massimo note BASSE (CLAUDE.md §10).
2. **Permesso Accessibilità** a «Claude» sul Mac (pannello aperto dalla chat CRM il 29-12), poi uno sguardo a WhatsApp sul Mac (testo di prova una volta sola).
3. **Accendere l'invio automatico** dopo il permesso, con una prova vera solo al numero dell'operatore.
4. **`--attendi`** e **idea 2**: sì o no dell'operatore.
5. **Confronto alla pari dei testi** (decisione 45): quali testi.
6. Dati per il CRM e cifre CPA: quando l'operatore li ha.

---

## §1 SCOPE & ESITO FETTE

- **Fetta 1 — Pannello Accessibilità aperto sul Mac** («aprimi tu nella scheda giusta»): `open x-apple.systempreferences:…Privacy_Accessibility`; l'app da abilitare è «Claude» (catena dei processi: zsh ← claude ← `Claude.app`): `FATTA`.
- **Fetta 2 — Controllo dell'esperto e backup segnati come fatti** («gia fatto, segnala come fatto»): decisione 46, condizioni (2) e (3) dell'invio FATTE nello stato: `FATTA`.
- **Fetta 3 — Stato dopo le #565 e #566**: «Su main», «Riserve aperte» col bot sulle loro teste, V-1 del bot sulla #566 corretta, «Fatti sul Mac» in ordine: `FATTA`.

---

## §2 GIT DIFF --STAT (sessione)

```
 reports/crm/decisioni.md  |  1 +
 reports/diff_sessione.md  | 15 +++++++--------
 reports/handoff.md        | n/d
 reports/stato_progetto.md | 20 +++++++++++---------
 reports/ultimo_report.md  | 14 ++++++++------
```

NB: regola «n/d» — il conteggio di `reports/handoff.md` non è misurabile al momento della scrittura; riga di totale tolta. Base: 2291c4be (main col merge della #566).

## §3 GIT LOG --ONELINE (sessione)

```
18527f00 docs(crm): decisione 46, controllo dell'esperto e backup di WhatsApp fatti; stato dopo #565 e #566
```

NB: il commit di fine-task che contiene questo file non compare in questo log, per costruzione.

## §4 VERDETTO DEL REVISORE (per commit motore)

nessun diff motore, revisore non richiesto.

## §5 DELTA TEST DEL MOTORE

Nessuna modifica a gas.py/tests/.

## §6 STATO CI

Run sul branch alla scrittura (`gh api actions/runs?branch=claude/nifty-galileo-3k7kbm`, le ultime 3):

```
52416854807 verifica-bot 18527f00 queued null
52416854865 verifica-bot 18527f00 queued null
52416850084 CI 18527f00 in_progress null
```

Mappatura dei commit: 18527f00 (primo commit della #568): run non ancora disponibile alla scrittura dell'handoff, salvo quelle elencate sopra; il commit di fine-task che contiene questo handoff: run non ancora disponibile alla scrittura dell'handoff.

## §7 RISERVE APERTE

- Bot sulla #566 su 3ee16998 (pullrequestreview-6537372309): V-1 BASSA corretta in questa sessione; V-2 e V-3 COSMETICHE sull'handoff della #566 come note nello stato.
- Bot sulla #565 su ff5d93a5 (pullrequestreview-6537142768): V-1 BASSA (esempi sbagliati nel promemoria della gabbia, zona di M1) nello stato; V-2 COSMETICA corretta.
- Bot sulla #563 su cb6366de: V-2 BASSA (`_store()` crea un DB vuoto con un percorso sbagliato) aperta, prossima fetta di codice del CRM.
- Restano quelle nello stato.

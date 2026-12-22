# HANDOFF — Dossier di fine sessione

**Sessione:** 2026-12-22 — testi di upsell col metodo di Jordan Belfort e invio gratuito con WhatsApp sul Mac (chat CRM, solo documenti)

---

## §0 DECISIONI UMANE RICHIESTE

1. **I tre testi nuovi** (`reports/crm/proposta_whatsapp_upsell.md`, sezione 3): approvarli o dire cosa cambiare.
2. **Invio gratuito** con WhatsApp sul Mac e Invio premuto dall'operatore: confermare. Far premere Invio a Gas va contro i termini di WhatsApp (rischio di blocco del numero di sempre).
3. Merge di questa PR secondo CLAUDE.md §10 (solo documenti).

---

## §1 SCOPE & ESITO FETTE

- **Testi rifatti col metodo di Belfort** (decisione 35): `FATTA`.
- **Invio gratuito con WhatsApp sul Mac** proposto, API di Meta come piano per dopo (decisione 36): `FATTA`.
- **Note BASSE del bot sulla #541** corrette: `FATTA`.
- **Stato e fatti sul Mac del 22-12**: `FATTA`.

---

## §2 GIT DIFF --STAT (sessione)

```
 reports/crm/decisioni.md                |  6 +++++
 reports/crm/domande.md                  |  2 +-
 reports/crm/guida_whatsapp_api.md       |  2 ++
 reports/crm/proposta_whatsapp_upsell.md | 41 ++++++++++++++++-----------------
 reports/diff_sessione.md                | 17 +++++++-------
 reports/handoff.md                      | n/d
 reports/stato_progetto.md               | 10 ++++----
 reports/ultimo_report.md                | 26 ++++++++-------------
```

NB: regola «n/d» — il conteggio di `reports/handoff.md` non è misurabile al momento della scrittura; riga di totale tolta. Base: 5af76b4d (main dopo la #546 di un'altra chat; la #541 è a 475129d0).

## §3 GIT LOG --ONELINE (sessione)

```
d5055877 report di fine task: testi alla Belfort e invio gratuito
d536e4e3 stato: #541 mergiata, decisioni 35-36, fatti sul Mac del 22-12
52bd403e CRM: testi di upsell col metodo di Jordan Belfort, invio gratuito con WhatsApp sul Mac (decisioni 35-36); note del bot sulla #541; fatti sul Mac del 22-12
```

NB: il commit di fine-task che contiene questo file non compare in questo log, per costruzione.

## §4 VERDETTO DEL REVISORE (per commit motore)

nessun diff motore, revisore non richiesto.

## §5 DELTA TEST DEL MOTORE

Nessuna modifica a gas.py/tests/.

## §6 STATO CI

Nessun run sui commit di questa sessione alla scrittura: il branch è ripartito da main e i commit non sono ancora pushati. Ultimo run noto: PR #541 su 6bb2720e — unit-suite success, handoff-check success, verifica-bot success (APPROVATO CON RISERVE: V-1 e V-2 BASSE, corrette in 52bd403e).

## §7 RISERVE APERTE

- Bot sulla #541 su 6bb2720e: V-1 BASSA (testo 3 che cominciava con una variabile), V-2 BASSA (riservatezza dei dati con l'API non detta nella guida) — corrette in 52bd403e.
- Restano quelle nello stato (V-1 BASSA della #539 sull'handoff di allora, R-1068CRM-1, R-1069CRM-1/2, V-1 BASSA e V-3 COSMETICA del bot sulla #533, V-2 COSMETICA della #493: stato oltre le 100 righe).

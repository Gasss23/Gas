# HANDOFF — Dossier di fine sessione

**Sessione:** 2026-12-22 — permesso dei comandi sul Mac nella fonte e stato dopo la #549 (chat CRM, solo documenti)

---

## §0 DECISIONI UMANE RICHIESTE

1. **I tre testi di upsell alla Belfort** (`reports/crm/proposta_whatsapp_upsell.md`, sezione 3): approvarli o dire cosa cambiare.
2. **Invio gratuito** (decisione 36): confermare WhatsApp sul Mac con Invio premuto dall'operatore.
3. Merge di questa PR secondo CLAUDE.md §10 (solo documenti).

---

## §1 SCOPE & ESITO FETTE

- **Permesso dei comandi sul Mac nella fonte** (regola 6 di `reports/lavoro_parallelo.md`, bacheca; V-1 BASSA del bot sulla #549 su ecf7a32b): `FATTA`.
- **Stato dopo il merge della #549** (V-2 COSMETICA del bot sulla #549, R-1085CRM-2): `FATTA`.

---

## §2 GIT DIFF --STAT (sessione)

```
 reports/bacheca.md          |  1 +
 reports/diff_sessione.md    | 10 +++++-----
 reports/handoff.md                      | n/d
 reports/lavoro_parallelo.md |  1 +
 reports/stato_progetto.md   | 12 ++++++------
 reports/ultimo_report.md    | 17 ++++++-----------
```

NB: regola «n/d» — il conteggio di `reports/handoff.md` non è misurabile al momento della scrittura; riga di totale tolta. Base: cf130c59 (main dopo il merge della #549).

## §3 GIT LOG --ONELINE (sessione)

```
1c8895e9 report di fine task: permesso dei comandi sul Mac e stato dopo la #549
8ece57e1 CRM: permesso dei comandi sul Mac nella fonte (regola 6 di lavoro_parallelo, bacheca); stato dopo il merge della #549
```

NB: il commit di fine-task che contiene questo file non compare in questo log, per costruzione.

## §4 VERDETTO DEL REVISORE (per commit motore)

nessun diff motore, revisore non richiesto.

## §5 DELTA TEST DEL MOTORE

Nessuna modifica a gas.py/tests/.

## §6 STATO CI

Nessun run sui commit di questa sessione alla scrittura: il branch è ripartito da main e i commit non sono ancora pushati. Ultimo run noto: PR #549 su ecf7a32b — unit-suite success, handoff-check success, verifica-bot success (APPROVATO CON RISERVE: V-1 BASSA e V-2 COSMETICA, chiuse in questa PR); mergiata in cf130c59.

## §7 RISERVE APERTE

- Bot sulla #549 su ecf7a32b: V-1 BASSA (permesso dei comandi sul Mac non scritto nella fonte) e V-2 COSMETICA (riga #545 senza lo stato di merge) — chiuse in questa PR.
- Review #1085-CRM: R-1085CRM-2 COSMETICA chiusa in questa PR.
- Restano quelle nello stato (V-1 BASSA della #539 sull'handoff di allora, R-1068CRM-1, R-1069CRM-1/2, V-1 BASSA e V-3 COSMETICA del bot sulla #533, V-2 COSMETICA della #493: stato oltre le 100 righe).

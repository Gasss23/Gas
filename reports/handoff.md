# HANDOFF — Dossier di fine sessione

**Sessione:** 2026-12-24 — testo principale, invio gratuito per la prova, CLAUDE.md allineato alla regola 6 (chat CRM, solo documenti)

---

## §0 DECISIONI UMANE RICHIESTE

1. **Backup delle chat di WhatsApp** sull'iPhone attivo prima della prova dell'invio automatico (decisione 40).
2. **Tailscale** su Mac e iPhone per la dashboard dal telefono.
3. Merge di questa PR secondo CLAUDE.md §10 (solo documenti; tocca una riga di CLAUDE.md col sì dell'operatore).

---

## §1 SCOPE & ESITO FETTE

- **Testo 3 principale** (decisione 39): `FATTA`.
- **Canale C per la prova** (decisione 40): `FATTA`.
- **CLAUDE.md §3 allineato alla regola 6** (decisione 41): `FATTA`.
- **Nota COSMETICA del bot sulla #552** e stato dopo la #552: `FATTA`.

---

## §2 GIT DIFF --STAT (sessione)

```
 CLAUDE.md                               |  2 +-
 reports/bacheca.md                      |  1 +
 reports/crm/decisioni.md                |  6 ++++++
 reports/crm/domande.md                  |  2 +-
 reports/crm/proposta_whatsapp_upsell.md |  8 ++++----
 reports/diff_sessione.md                | 12 +++++++-----
 reports/handoff.md                      | n/d
 reports/lavoro_parallelo.md             |  2 +-
 reports/stato_progetto.md               |  9 +++++----
 reports/ultimo_report.md                | 15 ++++++++-------
```

NB: regola «n/d» — il conteggio di `reports/handoff.md` non è misurabile al momento della scrittura; riga di totale tolta. Base: c0446527 (main dopo il merge della #552).

## §3 GIT LOG --ONELINE (sessione)

```
03eb208d report di fine task: testo principale, invio gratuito, CLAUDE.md
062dfe12 CRM: testo 3 principale (decisione 39), invio gratuito per la prova (decisione 40), CLAUDE.md §3 allineato alla regola 6 (decisione 41); stato dopo la #552
```

NB: il commit di fine-task che contiene questo file non compare in questo log, per costruzione.

## §4 VERDETTO DEL REVISORE (per commit motore)

nessun diff motore, revisore non richiesto.

## §5 DELTA TEST DEL MOTORE

Nessuna modifica a gas.py/tests/.

## §6 STATO CI

Nessun run sui commit di questa sessione alla scrittura: il branch è ripartito da main e i commit non sono ancora pushati. Ultimo run noto: PR #552 su cef3b5b2 — unit-suite success, handoff-check success, verifica-bot success (APPROVATO CON RISERVE: V-1 COSMETICA, corretta in questa PR); mergiata in c0446527.

## §7 RISERVE APERTE

- Bot sulla #552 su cef3b5b2: V-1 COSMETICA (§1 punto 2 della proposta) — corretta in questa PR.
- Bot sulla #550: V-1 BASSA (CLAUDE.md §3 non allineato alla regola 6) — chiusa in questa PR (decisione 41).
- Bot sulla #551 su f818029d: V-3 COSMETICA (maiuscola dopo «!» nel testo 1) annotata per la fetta dell'invio.
- Restano quelle nello stato (V-1 BASSA della #539 sull'handoff di allora, R-1068CRM-1, R-1069CRM-1/2, V-1 BASSA e V-3 COSMETICA del bot sulla #533, V-2 COSMETICA della #493: stato oltre le 100 righe).

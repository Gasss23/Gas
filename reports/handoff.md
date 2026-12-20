# HANDOFF — Dossier di fine sessione

**Sessione:** 2026-12-20 — politica di WhatsApp verificata, decisioni 30-31, profili di altri collaboratori tolti, bug assegnati a M1 (chat CRM, solo documenti)

---

## §0 DECISIONI UMANE RICHIESTE

1. **Proposta WhatsApp, sezione 4 di `reports/crm/proposta_whatsapp_upsell.md`** (operatore): testi, link pronti, nomi su Telegram, quando preparare l'accesso API e come raccogliere il consenso dei clienti.
2. **Messaggio a M1 per i bug delle altre zone** (`reports/analisi_bug_2026-12-19.md`): assegnati a M1 dall'operatore; la chat CRM non può scriverle, lo incolla l'operatore.
3. Merge di questa PR secondo CLAUDE.md §10 (solo documenti).

---

## §1 SCOPE & ESITO FETTE

- **Politica di WhatsApp Business verificata** sulla pagina ufficiale e decisioni 30-31: `FATTA`.
- **Profili di altri due collaboratori tolti** (md, PDF rifatto, storico): `FATTA`.
- **Repo privato valutato**: non gratis, resta pubblico (condizione dell'operatore): `FATTA`.
- **Bug delle altre zone assegnati a M1** (stato, analisi, bacheca): `FATTA`.
- **Note BASSE del bot sulla #538 corrette**: `FATTA`.

---

## §2 GIT DIFF --STAT (sessione)

```
 reports/analisi_bug_2026-12-19.md                |   2 +-
 reports/bacheca.md                               |   1 +
 reports/crm/decisioni.md                         |   5 +++++
 reports/crm/domande.md                           |   2 +-
 reports/crm/proposta_whatsapp_upsell.md          |  10 +++++-----
 reports/diff_sessione.md                         |  12 +++++++-----
 reports/funnel/piano_editoriale_luca.md          |   6 +++---
 reports/funnel/piano_editoriale_luca.pdf         | Bin 277966 -> 276447 bytes
 reports/funnel/piano_editoriale_luca_per_luca.md |   8 ++++----
 reports/handoff.md                               | n/d
 reports/stato_progetto.md                        |  10 ++++++----
 reports/stato_storico.md                         |   2 +-
 reports/ultimo_report.md                         |  17 +++++++++--------
```

NB: regola «n/d» — il conteggio di `reports/handoff.md` non è misurabile al momento della scrittura; riga di totale tolta. Base: 97e64615 (main dopo il merge della #538).

## §3 GIT LOG --ONELINE (sessione)

```
4b486f12 report di fine task: politica di WhatsApp verificata, profili tolti, bug a M1
e9eb544d CRM: politica di WhatsApp verificata, decisioni 30-31; tolti i profili di altri due collaboratori; bug delle altre zone assegnati a M1
```

NB: il commit di fine-task che contiene questo file non compare in questo log, per costruzione.

## §4 VERDETTO DEL REVISORE (per commit motore)

nessun diff motore, revisore non richiesto.

## §5 DELTA TEST DEL MOTORE

Nessuna modifica a gas.py/tests/.

## §6 STATO CI

Nessun run sui commit di questa sessione alla scrittura: il branch è ripartito da main 97e64615 e i commit non sono ancora pushati. Ultimo run noto: PR #538 su 39765039 — unit-suite success, handoff-check success, verifica-bot success (APPROVATO CON RISERVE: V-1 e V-2 BASSE, corrette in e9eb544d).

## §7 RISERVE APERTE

- Bot sulla #538 su 39765039: V-1 BASSA («link in fila» nella tabella e nella raccomandazione), V-2 BASSA (domanda 3 non aggiornata) — corrette in e9eb544d.
- V-1 BASSA della #536 (profili di altri collaboratori) — chiusa in e9eb544d.
- Restano quelle nello stato (R-1068CRM-1, R-1069CRM-1/2, V-1 BASSA e V-3 COSMETICA del bot sulla #533, V-2 COSMETICA della #493: stato oltre le 100 righe).

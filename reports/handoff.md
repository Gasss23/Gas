# HANDOFF — Dossier di fine sessione

**Sessione:** 2026-12-19 sera — decisione 29 (WhatsApp in autonomia) e proposta di flusso e testi di upsell; stato dopo la #536 (chat CRM, solo documenti)

---

## §0 DECISIONI UMANE RICHIESTE

1. **Rivedere `reports/crm/proposta_whatsapp_upsell.md`** (operatore, insieme alla chat CRM): tre testi di upsell, partenza con i link pronti dentro il flusso nuovo, chi verifica la politica di WhatsApp Business per l'API.
2. **Blocco da verificare per l'invio automatico ufficiale**: una guida di terzi mette «investment and trading» tra le attività escluse dall'API di WhatsApp Business; la pagina ufficiale (business.whatsapp.com/policy) non è raggiungibile dalla rete di questa sessione.
3. **Profili di altri due collaboratori** ancora nel repo pubblico (V-1 BASSA del bot sulla #536): toglierli o no.
4. Restano: repo privato o no; chi corregge i bug delle altre zone (`reports/analisi_bug_2026-12-19.md`).

---

## §1 SCOPE & ESITO FETTE

- **Decisione 29 registrata** (`reports/crm/decisioni.md`): `FATTA`.
- **Proposta di flusso e testi di upsell** (`reports/crm/proposta_whatsapp_upsell.md`, domanda 3): `FATTA`, da rivedere; niente costruito.
- **Stato dopo la #536** (mergiata, 6d068b82) e V-1 BASSA del bot nelle riserve e nella nota 9: `FATTA`.

---

## §2 GIT DIFF --STAT (sessione)

```
 reports/analisi_bug_2026-12-19.md       |  2 +-
 reports/crm/decisioni.md                |  4 +++
 reports/crm/domande.md                  |  1 +
 reports/crm/proposta_whatsapp_upsell.md | 60 +++++++++++++++++++++++++++++++++
 reports/diff_sessione.md                | 14 ++++----
 reports/handoff.md                      | n/d
 reports/stato_progetto.md               |  8 +++--
 reports/ultimo_report.md                | 15 +++++----
```

NB: regola «n/d» — il conteggio di `reports/handoff.md` non è misurabile al momento della scrittura; riga di totale tolta. Base: 6d068b82 (main dopo il merge della #536).

## §3 GIT LOG --ONELINE (sessione)

```
80b43454 report di fine task: decisione 29 e proposta WhatsApp/upsell
6fecab31 CRM: decisione 29 (WhatsApp in autonomia con la lista da approvare) e proposta di flusso e testi di upsell da rivedere; stato dopo la #536
```

NB: il commit di fine-task che contiene questo file non compare in questo log, per costruzione.

## §4 VERDETTO DEL REVISORE (per commit motore)

nessun diff motore, revisore non richiesto.

## §5 DELTA TEST DEL MOTORE

Nessuna modifica a gas.py/tests/.

## §6 STATO CI

Nessun run sui commit di questa sessione alla scrittura: il branch è ripartito da main 6d068b82 e i commit non sono ancora pushati. Ultimo run noto: PR #536 su 2d9c41bd — unit-suite success, handoff-check success, verifica-bot success (APPROVATO CON RISERVE, V-1 BASSA).

## §7 RISERVE APERTE

- Bot sulla #536 su 2d9c41bd: V-1 BASSA (profili di altri due collaboratori ancora nel repo) — registrata nello stato e nella nota 9; domanda all'operatore.
- Restano quelle già nello stato (R-1068CRM-1, R-1069CRM-1/2, V-1 BASSA e V-3 COSMETICA del bot sulla #533, V-2 COSMETICA della #493: stato oltre le 100 righe).

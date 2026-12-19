# HANDOFF — Dossier di fine sessione

**Sessione:** 2026-12-19 sera — proposta WhatsApp con l'invio a scaglioni; stato dopo la #537 (chat CRM, solo documenti)

---

## §0 DECISIONI UMANE RICHIESTE

1. **Rivedere `reports/crm/proposta_whatsapp_upsell.md`** (operatore, insieme alla chat CRM; sezione 4): testi, link pronti, nomi su Telegram e ritmo degli scaglioni, verifica della politica di WhatsApp Business.
2. **Blocco da verificare per l'invio automatico ufficiale**: una guida di terzi mette «investment and trading» tra le attività escluse dall'API di WhatsApp Business; la pagina ufficiale non è raggiungibile dalla rete di questa sessione.
3. **Profili di altri due collaboratori** ancora nel repo pubblico (V-1 BASSA del bot sulla #536).
4. Restano: repo privato o no; chi corregge i bug delle altre zone (`reports/analisi_bug_2026-12-19.md`).

---

## §1 SCOPE & ESITO FETTE

- **Note del bot sull'head mergiato della #537 (c7d01a7f) corrette** (V-1 BASSA scaglioni; V-2 COSMETICA rimandi): `FATTA`.
- **Stato dopo la #537** (mergiata, bcf8d670): `FATTA`.

---

## §2 GIT DIFF --STAT (sessione)

```
 reports/crm/decisioni.md                |  2 +-
 reports/crm/proposta_whatsapp_upsell.md |  9 +++++----
 reports/diff_sessione.md                | 12 +++++-------
 reports/handoff.md                      | n/d
 reports/stato_progetto.md               |  7 ++++---
 reports/ultimo_report.md                | 21 ++++++++-------------
```

NB: regola «n/d» — il conteggio di `reports/handoff.md` non è misurabile al momento della scrittura; riga di totale tolta. Base: bcf8d670 (main dopo il merge della #537).

## §3 GIT LOG --ONELINE (sessione)

```
2d56cd87 report di fine task: proposta WhatsApp con l'invio a scaglioni, stato dopo la #537
3253465f CRM: proposta WhatsApp con l'invio a scaglioni (decisione 4) e rimandi corretti; stato dopo la #537
```

NB: il commit di fine-task che contiene questo file non compare in questo log, per costruzione.

## §4 VERDETTO DEL REVISORE (per commit motore)

nessun diff motore, revisore non richiesto.

## §5 DELTA TEST DEL MOTORE

Nessuna modifica a gas.py/tests/.

## §6 STATO CI

Nessun run sui commit di questa sessione alla scrittura: il branch è ripartito da main bcf8d670 e i commit non sono ancora pushati. Ultimo run noto: PR #537 su c7d01a7f — unit-suite success, handoff-check success, verifica-bot success (APPROVATO CON RISERVE: V-1 BASSA, V-2 COSMETICA, corrette in 3253465f).

## §7 RISERVE APERTE

- Bot sulla #537 su c7d01a7f: V-1 BASSA (mancava l'invio a scaglioni della decisione 4), V-2 COSMETICA (rimandi alla regola 9 e alla decisione 18) — corrette in 3253465f.
- Restano quelle nello stato (V-1 BASSA della #536 sui profili di altri collaboratori, R-1068CRM-1, R-1069CRM-1/2, V-1 BASSA e V-3 COSMETICA del bot sulla #533, V-2 COSMETICA della #493: stato oltre le 100 righe).

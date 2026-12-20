# HANDOFF — Dossier di fine sessione

**Sessione:** 2026-12-20 — decisioni 32-34 e guida per l'invio automatico con l'API di Meta (chat CRM, solo documenti)

---

## §0 DECISIONI UMANE RICHIESTE

1. **Numero per l'invio automatico** (passo 0 di `reports/crm/guida_whatsapp_api.md`): numero nuovo (consigliato) o lo stesso di oggi tramite un partner di Meta.
2. **I tre testi** di upsell (`reports/crm/proposta_whatsapp_upsell.md`, sezione 3).
3. **Messaggio a M1** sui bug delle altre zone: la piattaforma rifiuta i messaggi da questa sessione (collegata al Mac); assegnazione già in bacheca su main.
4. Merge di questa PR secondo CLAUDE.md §10 (solo documenti).

---

## §1 SCOPE & ESITO FETTE

- **Decisioni 32-34** (bottoni su Telegram, nomi nella lista, API di Meta subito): `FATTA`.
- **Guida passo passo per l'API di Meta**, dalle pagine ufficiali: `FATTA`.
- **Note del bot sulla #539** nello stato: `FATTA`.
- **Messaggio diretto a M1**: `NON FATTA` (rifiuto della piattaforma, «elevated_session_untrusted_device»).

---

## §2 GIT DIFF --STAT (sessione)

```
 reports/crm/decisioni.md                |  3 +++
 reports/crm/domande.md                  |  2 +-
 reports/crm/guida_whatsapp_api.md       | 46 +++++++++++++++++++++++++++++++++
 reports/crm/proposta_whatsapp_upsell.md |  6 ++---
 reports/diff_sessione.md                | 12 ++++-----
 reports/handoff.md                      | n/d
 reports/stato_progetto.md               |  9 ++++---
 reports/ultimo_report.md                | 19 ++++++--------
```

NB: regola «n/d» — il conteggio di `reports/handoff.md` non è misurabile al momento della scrittura; riga di totale tolta. Base: a92a932a (main dopo il merge della #539).

## §3 GIT LOG --ONELINE (sessione)

```
7cb996a0 report di fine task: decisioni 32-34 e guida per l'API di Meta
7f7a0d3a CRM: decisioni 32-34 (bottoni su Telegram, nomi nella lista, invio automatico con l'API di Meta) e guida passo passo; note del bot sulla #539 nello stato
```

NB: il commit di fine-task che contiene questo file non compare in questo log, per costruzione.

## §4 VERDETTO DEL REVISORE (per commit motore)

nessun diff motore, revisore non richiesto.

## §5 DELTA TEST DEL MOTORE

Nessuna modifica a gas.py/tests/.

## §6 STATO CI

Nessun run sui commit di questa sessione alla scrittura: il branch è ripartito da main a92a932a e i commit non sono ancora pushati. Ultimo run noto: PR #539 su e89145e2 — unit-suite success, handoff-check success, verifica-bot success (APPROVATO CON RISERVE: V-1 BASSA, V-2 e V-3 COSMETICHE).

## §7 RISERVE APERTE

- Bot sulla #539 su e89145e2: V-1 BASSA (§7 dell'handoff di allora: note della #538 corrette in e9eb544d e a0db1c85) — registrata nello stato, l'handoff è stato sostituito; V-2 COSMETICA (data dell'intestazione dello stato) e V-3 COSMETICA (#540 in «Su main») — corrette in questa sessione.
- Restano quelle nello stato (R-1068CRM-1, R-1069CRM-1/2, V-1 BASSA e V-3 COSMETICA del bot sulla #533, V-2 COSMETICA della #493: stato oltre le 100 righe).

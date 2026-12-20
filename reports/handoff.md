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
- **Note del bot sulla #541 su 1b70f089 corrette** (V-1 MEDIA, V-2 e V-3 BASSE): `FATTA`.
- **Note del bot sulla #541 su 8800a59d corrette** (V-1 MEDIA, V-2 e V-3 BASSE, V-4 COSMETICA): `FATTA`.
- **Note del bot sulla #539** nello stato: `FATTA`.
- **Messaggio diretto a M1**: `NON FATTA` (rifiuto della piattaforma, «elevated_session_untrusted_device»).

---

## §2 GIT DIFF --STAT (sessione)

```
 reports/crm/decisioni.md                |  3 ++
 reports/crm/domande.md                  |  2 +-
 reports/crm/guida_whatsapp_api.md       | 46 ++++++++++++++++++++++
 reports/crm/proposta_whatsapp_upsell.md | 16 ++++----
 reports/diff_sessione.md                | 12 +++---
 reports/handoff.md                      | n/d
 reports/stato_progetto.md               | 10 +++--
 reports/ultimo_report.md                | 21 +++++-----
```

NB: regola «n/d» — il conteggio di `reports/handoff.md` non è misurabile al momento della scrittura; riga di totale tolta. Base: a92a932a (main dopo il merge della #539).

## §3 GIT LOG --ONELINE (sessione)

```
6b397ec3 CRM: correzioni dal secondo giro del bot sulla #541 (modelli non approvati fuori dalla lista, Modifica solo per togliere, webhook prima del primo invio)
1b70f089 fine-task: handoff aggiornato dopo il bot sulla #541
a34a78a5 CRM: correzioni dal bot sulla #541 (niente cifre su Telegram: in lista solo messaggi da modelli approvati; proposta allineata a bottoni e API; prezzi da ricontrollare)
8800a59d fine-task: handoff della sessione (decisioni 32-34, guida per l'API di Meta)
7cb996a0 report di fine task: decisioni 32-34 e guida per l'API di Meta
7f7a0d3a CRM: decisioni 32-34 (bottoni su Telegram, nomi nella lista, invio automatico con l'API di Meta) e guida passo passo; note del bot sulla #539 nello stato
```

NB: il commit di fine-task che contiene questo file non compare in questo log, per costruzione.

## §4 VERDETTO DEL REVISORE (per commit motore)

nessun diff motore, revisore non richiesto.

## §5 DELTA TEST DEL MOTORE

Nessuna modifica a gas.py/tests/.

## §6 STATO CI

Run del branch `claude/nifty-galileo-3k7kbm` (PR #541) alla scrittura:

- 8800a59d (primo push della PR #541): handoff-check success; verifica-bot failure (verdetto APPROVATO CON RISERVE con V-1 MEDIA, quindi NON approvata; corretta in a34a78a5); unit-suite in corso alla scrittura.
- 1b70f089: handoff-check success; verifica-bot failure (V-1 MEDIA, V-2 e V-3 BASSE; corrette in 6b397ec3); unit-suite in corso alla scrittura.
- 6b397ec3 e commit di fine-task (questo handoff): run non ancora disponibili alla scrittura.

## §7 RISERVE APERTE

- Bot sulla #539 su e89145e2: V-1 BASSA (§7 dell'handoff di allora: note della #538 corrette in e9eb544d e a0db1c85) — registrata nello stato, l'handoff è stato sostituito; V-2 COSMETICA (data dell'intestazione dello stato) e V-3 COSMETICA (#540 in «Su main») — corrette in questa sessione.
- Bot sulla #541 su 8800a59d: V-1 MEDIA (lista su Telegram «niente cifre» contro la regola dei testi per intero), V-2 BASSA (proposta non allineata a bottoni, API e verifica facoltativa), V-3 BASSA (servizio gratuito: pagine di Meta discordanti), V-4 COSMETICA (titolo della voce 8) — corrette in a34a78a5.
- Bot sulla #541 su 1b70f089: V-1 MEDIA (sezione 4 punto 1 rimetteva in lista il testo intero dei modelli non approvati), V-2 BASSA («Modifica» con cambio di testo), V-3 BASSA (risposte e STOP al numero nuovo senza webhook) — corrette in 6b397ec3.
- Restano quelle nello stato (R-1068CRM-1, R-1069CRM-1/2, V-1 BASSA e V-3 COSMETICA del bot sulla #533, V-2 COSMETICA della #493: stato oltre le 100 righe).

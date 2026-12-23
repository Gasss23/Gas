# HANDOFF — Dossier di fine sessione

**Sessione:** 2026-12-23 — testi di upsell approvati e invio tutto automatico (chat CRM, solo documenti)

---

## §0 DECISIONI UMANE RICHIESTE

1. **Canale dell'invio automatico** (decisione 38): C (Gas comanda l'app di WhatsApp sul Mac: gratis, contro i termini di WhatsApp, rischio di blocco del numero, da accettare per scritto) oppure B (API di Meta, a pagamento per messaggio, numero nuovo).
2. **CLAUDE.md §3**: permesso di aggiungere un rimando alla regola 6 di `reports/lavoro_parallelo.md` (V-1 BASSA del bot sulla #550).
3. **Tailscale** su Mac e iPhone per la dashboard dal telefono.
4. Merge di questa PR secondo CLAUDE.md §10 (solo documenti).

---

## §1 SCOPE & ESITO FETTE

- **Testi approvati** (decisione 37): `FATTA`.
- **Invio tutto automatico** (decisione 38), canale da scegliere: `FATTA`.
- **Controlli sul Mac in sola lettura** (commit cb8b424f, Tailscale assente): `FATTA`.
- **Stato dopo la #550**: `FATTA`.

---

## §2 GIT DIFF --STAT (sessione)

```
 reports/crm/decisioni.md                |  5 +++++
 reports/crm/domande.md                  |  2 +-
 reports/crm/guida_whatsapp_api.md       |  2 +-
 reports/crm/proposta_whatsapp_upsell.md | 24 +++++++++++++-----------
 reports/diff_sessione.md                | 10 +++++-----
 reports/handoff.md                      | n/d
 reports/stato_progetto.md               | 14 ++++++++------
 reports/ultimo_report.md                | 15 ++++++++-------
```

NB: regola «n/d» — il conteggio di `reports/handoff.md` non è misurabile al momento della scrittura; riga di totale tolta. Base: 5af81a77 (main dopo il merge della #550).

## §3 GIT LOG --ONELINE (sessione)

```
39930810 report di fine task: testi approvati e invio tutto automatico
d7156bd5 CRM: testi di upsell approvati (decisione 37), invio tutto automatico con canale da scegliere (decisione 38); stato: #550 mergiata, Mac a cb8b424f, Tailscale non installato
```

NB: il commit di fine-task che contiene questo file non compare in questo log, per costruzione.

## §4 VERDETTO DEL REVISORE (per commit motore)

nessun diff motore, revisore non richiesto.

## §5 DELTA TEST DEL MOTORE

Nessuna modifica a gas.py/tests/.

## §6 STATO CI

Nessun run sui commit di questa sessione alla scrittura: il branch è ripartito da main e i commit non sono ancora pushati. Ultimo run noto: PR #550 su 6a1fd908 — unit-suite success, handoff-check success, verifica-bot success (APPROVATO CON RISERVE: V-1, V-2 BASSE, V-3 COSMETICA); mergiata in 5af81a77.

## §7 RISERVE APERTE

- Bot sulla #550 su 6a1fd908: V-1 BASSA (CLAUDE.md §3 non allineato alla regola 6) aperta, decide l'operatore; V-2 BASSA (commit vero del Mac) chiusa in questa PR (cb8b424f); V-3 COSMETICA (colonna del §2 dell'handoff di allora) superata.
- Restano quelle nello stato (V-1 BASSA della #539 sull'handoff di allora, R-1068CRM-1, R-1069CRM-1/2, V-1 BASSA e V-3 COSMETICA del bot sulla #533, V-2 COSMETICA della #493: stato oltre le 100 righe).

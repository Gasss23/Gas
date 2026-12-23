# HANDOFF — Dossier di fine sessione

**Sessione:** 2026-12-23 — proposta allineata alla decisione 38 e stato dopo la #551 (chat CRM, solo documenti)

---

## §0 DECISIONI UMANE RICHIESTE

1. **Canale dell'invio automatico** (decisione 38): C (Gas comanda l'app di WhatsApp sul Mac: gratis, contro i termini di WhatsApp, rischio di blocco del numero di sempre, da accettare per scritto) oppure B (API di Meta, a pagamento per messaggio, numero nuovo; Meta può bloccare anche lì, ma il numero nuovo).
2. **CLAUDE.md §3**: permesso di aggiungere un rimando alla regola 6 di `reports/lavoro_parallelo.md` (V-1 BASSA del bot sulla #550).
3. **Tailscale** su Mac e iPhone per la dashboard dal telefono.
4. Merge di questa PR secondo CLAUDE.md §10 (solo documenti).

---

## §1 SCOPE & ESITO FETTE

- **Note del bot sulla #551 su be7fed72** (V-1, V-2 BASSE): `FATTA`.
- **Stato dopo il merge della #551**: `FATTA`.

---

## §2 GIT DIFF --STAT (sessione)

```
 reports/crm/decisioni.md                |  2 +-
 reports/crm/proposta_whatsapp_upsell.md |  6 +++---
 reports/diff_sessione.md                | 10 +++++-----
 reports/handoff.md                      | n/d
 reports/stato_progetto.md               |  5 +++--
 reports/ultimo_report.md                |  9 +++------
```

NB: regola «n/d» — il conteggio di `reports/handoff.md` non è misurabile al momento della scrittura; riga di totale tolta. Base: 8f3f31db (main dopo il merge della #551).

## §3 GIT LOG --ONELINE (sessione)

```
3f0b1329 report di fine task: proposta allineata alla decisione 38
b41c2080 CRM: proposta allineata alla decisione 38 e modifiche ai testi 1-2 dichiarate (note del bot sulla #551); stato dopo il merge della #551
```

NB: il commit di fine-task che contiene questo file non compare in questo log, per costruzione.

## §4 VERDETTO DEL REVISORE (per commit motore)

nessun diff motore, revisore non richiesto.

## §5 DELTA TEST DEL MOTORE

Nessuna modifica a gas.py/tests/.

## §6 STATO CI

Nessun run sui commit di questa sessione alla scrittura: il branch è ripartito da main e i commit non sono ancora pushati. Ultimo run noto: PR #551 su be7fed72 — unit-suite success, handoff-check success, verifica-bot success (APPROVATO CON RISERVE: V-1, V-2 BASSE, corrette in questa PR); mergiata in 8f3f31db.

## §7 RISERVE APERTE

- Bot sulla #551 su be7fed72: V-1 BASSA (proposta non allineata alla decisione 38) e V-2 BASSA (modifiche ai testi 1 e 2 non dichiarate) — corrette in questa PR.
- Bot sulla #551 su f818029d: V-3 COSMETICA (maiuscola dopo «!» nel testo 1) annotata per la fetta dell'invio.
- Bot sulla #550: V-1 BASSA (CLAUDE.md §3 non allineato alla regola 6) aperta, decide l'operatore.
- Restano quelle nello stato (V-1 BASSA della #539 sull'handoff di allora, R-1068CRM-1, R-1069CRM-1/2, V-1 BASSA e V-3 COSMETICA del bot sulla #533, V-2 COSMETICA della #493: stato oltre le 100 righe).

# HANDOFF — Dossier di fine sessione

**Sessione:** 2026-12-24 — testo principale, invio gratuito per la prova, CLAUDE.md allineato alla regola 6 (chat CRM, solo documenti)

---

## §0 DECISIONI UMANE RICHIESTE

1. **Backup delle chat di WhatsApp** sull'iPhone attivo prima della prova dell'invio automatico (decisione 40).
2. **Tailscale** su Mac e iPhone per la dashboard dal telefono.
3. **Accettazione scritta del rischio della C** prima del primo invio vero (decisione 40).
4. Merge di questa PR secondo CLAUDE.md §10 (solo documenti; la riga di CLAUDE.md è tolta da qui e va in una PR a parte che mergia l'operatore).

---

## §1 SCOPE & ESITO FETTE

- **Testo 3 principale** (decisione 39): `FATTA`.
- **Canale C per la prova** (decisione 40): `FATTA`.
- **Riga per CLAUDE.md §3** (decisione 41): decisa, in una PR a parte (macchina del bot): `FATTA` (decisione).
- **Note del bot sulla #553 su 22b57216** (V-1, V-2 BASSE, V-3 COSMETICA): `FATTA`.
- **Nota COSMETICA del bot sulla #552** e stato dopo la #552: `FATTA`.

---

## §2 GIT DIFF --STAT (sessione)

```
 reports/bacheca.md                      |  1 +
 reports/crm/decisioni.md                |  6 +++++
 reports/crm/domande.md                  |  2 +-
 reports/crm/proposta_whatsapp_upsell.md | 11 +++++----
 reports/diff_sessione.md                | 11 +++++----
 reports/handoff.md                      | n/d
 reports/lavoro_parallelo.md             |  2 +-
 reports/stato_progetto.md               |  9 ++++----
 reports/ultimo_report.md                | 16 ++++++++-----
```

NB: regola «n/d» — il conteggio di `reports/handoff.md` non è misurabile al momento della scrittura; riga di totale tolta. Base: c0446527 (main dopo il merge della #552).

## §3 GIT LOG --ONELINE (sessione)

```
95a7f7ca report di fine task dopo il bot sulla #553
2069b2ba CRM: riga per CLAUDE.md spostata in una PR a parte (macchina del bot); accensione della C solo dopo l'accettazione scritta del rischio; note del bot sulla #553
22b57216 fine-task: handoff della sessione (testo principale, invio gratuito, CLAUDE.md)
03eb208d report di fine task: testo principale, invio gratuito, CLAUDE.md
062dfe12 CRM: testo 3 principale (decisione 39), invio gratuito per la prova (decisione 40), CLAUDE.md §3 allineato alla regola 6 (decisione 41); stato dopo la #552
```

NB: il commit di fine-task che contiene questo file non compare in questo log, per costruzione.

## §4 VERDETTO DEL REVISORE (per commit motore)

nessun diff motore, revisore non richiesto.

## §5 DELTA TEST DEL MOTORE

Nessuna modifica a gas.py/tests/.

## §6 STATO CI

Run del branch `claude/nifty-galileo-3k7kbm` (PR #553) alla scrittura:

- 22b57216 (primo push della PR #553): handoff-check success, verifica-bot neutral (la PR toccava CLAUDE.md, macchina del bot: verdetto APPROVATO CON RISERVE, V-1 e V-2 BASSE, V-3 COSMETICA), unit-suite in corso alla scrittura.
- Commit successivi (CLAUDE.md tolto dalla PR) e commit di fine-task (questo handoff): run non ancora disponibili alla scrittura.
- Prima: PR #552 su cef3b5b2, tutto verde, mergiata in c0446527.

## §7 RISERVE APERTE

- Bot sulla #552 su cef3b5b2: V-1 COSMETICA (§1 punto 2 della proposta) — corretta in questa PR.
- Bot sulla #550: V-1 BASSA (CLAUDE.md §3 non allineato alla regola 6) — sì dell'operatore (decisione 41); la riga va in una PR a parte che mergia l'operatore.
- Bot sulla #553 su 22b57216: V-1 BASSA (accettazione scritta del rischio della C), V-2 BASSA (fonti sulla prova non allineate), V-3 COSMETICA (citazione nella decisione 39) — corrette in questa PR.
- Bot sulla #551 su f818029d: V-3 COSMETICA (maiuscola dopo «!» nel testo 1) annotata per la fetta dell'invio.
- Restano quelle nello stato (V-1 BASSA della #539 sull'handoff di allora, R-1068CRM-1, R-1069CRM-1/2, V-1 BASSA e V-3 COSMETICA del bot sulla #533, V-2 COSMETICA della #493: stato oltre le 100 righe).

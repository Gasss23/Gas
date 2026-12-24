# HANDOFF — Dossier di fine sessione

**Sessione:** 2026-12-24 sera, tardi — riga di CLAUDE.md §3 per la chat CRM (decisione 41) e stato dopo il merge della #557 (chat CRM, solo documenti)

---

## §0 DECISIONI UMANE RICHIESTE

1. **Merge di questa PR**: tocca CLAUDE.md (macchina del bot), quindi il bot lascia decidere l'operatore (decisione 41: la riga l'ha già approvata il 24-12, «va bene assicurati che sia la scelta migliore e la più efficiente»).
2. **Accettazione scritta del rischio della C** prima del primo invio vero (decisione 40): fino ad allora `GAS_CRM_WHATSAPP_AUTO` resta non impostato.
3. **Controllo dell'esperto** sulla frase del testo 3 (decisione 39); backup delle chat di WhatsApp; permesso Accessibilità; `GAS_CRM_NUMERO_PROVA` col numero dell'operatore nel `.env`.
4. **`--attendi` sì o no** e **clienti con consenso** nel CRM.

---

## §1 SCOPE & ESITO FETTE

- **Fetta 1 — Riga di CLAUDE.md §3** (decisione 41): eccezione per la chat CRM con rimando alla regola 6 di `reports/lavoro_parallelo.md`: `FATTA` (merge all'operatore).
- **Fetta 2 — Stato dopo la #557**: #557 in «Su main», Mac a ea95cc08 (pull e riavvio del CRM fatti dalla chat CRM), riserve di bot e verifica esterna sulla #557 tracciate, bacheca: `FATTA`.

---

## §2 GIT DIFF --STAT (sessione)

```
 CLAUDE.md                 |   2 +-
 reports/bacheca.md        |   1 +
 reports/diff_sessione.md  |  14 +++++---------
 reports/handoff.md        | n/d
 reports/stato_progetto.md |  10 ++++++----
 reports/ultimo_report.md  |  33 ++++++++++++---------------------
```

NB: regola «n/d» — il conteggio di `reports/handoff.md` non è misurabile al momento della scrittura; riga di totale tolta. Base: ea95cc08 (main dopo il merge della #557).

## §3 GIT LOG --ONELINE (sessione)

```
(nessun commit oltre a quello di fine-task)
```

NB: il commit di fine-task che contiene questo file non compare in questo log, per costruzione.

## §4 VERDETTO DEL REVISORE (per commit motore)

Nessun commit nel perimetro di review: la sessione tocca solo `CLAUDE.md` e file in `reports/` (fuori dal perimetro, CLAUDE.md §3: «Commit di soli reports/ o doc fuori dal perimetro (CLAUDE.md, *.md) NON richiedono review»). Nessun verdetto del revisore da riportare.

## §5 DELTA TEST DEL MOTORE

- Nessuna modifica al motore né ai test: `gas.py`, `brains/`, `modules/`, `tests/` invariati.

## §6 STATO CI

Run sul branch alla scrittura (`gh api actions/runs?branch=claude/nifty-galileo-3k7kbm`, le ultime 3):

```
51646486088 CI ea95cc08 in_progress null
51644323641 verifica-bot ff5b3d26 completed skipped
51644325940 verifica-bot ff5b3d26 completed success
```

ea95cc08 è la base della sessione (main dopo la #557, branch ripartito da lì): CI in corso alla scrittura.
Check-runs su ff5b3d26 (testa della #557 al merge): `unit-suite`, `handoff-check`, `verifica-bot` success (bot APPROVATO CON RISERVE, pullrequestreview-6499873121).

Mappatura dei commit: l'unico commit della sessione è quello di fine-task che contiene questo handoff; run non ancora disponibile alla scrittura.

## §7 RISERVE APERTE

- #557, bot (pullrequestreview-6499873121) e verifica esterna (https://github.com/Gasss23/Gas/pull/557#issuecomment-8042982123): V-1 BASSA (prima riga dello script fuori dal blocco degli errori «sicuri»; in pratica non capita; direzione sicura), V-2/V-3 COSMETICHE; tracciate in `reports/stato_progetto.md`.
- R-1100CRM-1/2 COSMETICHE, tracciate.
- V-1 BASSA della #550 (CLAUDE.md §3 non allineato alla regola 6): si chiude con il merge di questa PR.
- Restano quelle nello stato.

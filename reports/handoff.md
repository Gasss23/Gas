# HANDOFF — Dossier di fine sessione

**Sessione:** 2026-12-24/26 — riga di CLAUDE.md §3 per la chat CRM (decisione 41), stato dopo il merge della #557, rischio della C accettato e precauzioni sul Mac (chat CRM, solo documenti)

---

## §0 DECISIONI UMANE RICHIESTE

1. **Merge di questa PR**: tocca CLAUDE.md (macchina del bot), quindi il bot lascia decidere l'operatore (decisione 41: la riga l'ha già approvata il 24-12, «va bene assicurati che sia la scelta migliore e la più efficiente»).
2. **Controllo dell'esperto** sulla frase del testo 3 (decisione 39), **backup delle chat di WhatsApp** sull'iPhone, **permesso Accessibilità** e prova `invio-prova`: mancano per accendere la C (il rischio è accettato dal 26-12, decisione 42).
3. **Dati per il CRM**: il CRM del Mac è vuoto (0 clienti, 0 servizi): l'operatore manda servizi, clienti col telefono, servizio e risultato del mese; la chat CRM li carica col consenso (decisione 43).
4. **`--attendi` sì o no**; **Tailscale** solo se vuole il CRM dal telefono.

---

## §1 SCOPE & ESITO FETTE

- **Fetta 1 — Riga di CLAUDE.md §3** (decisione 41): eccezione per la chat CRM con rimando alla regola 6 di `reports/lavoro_parallelo.md`: `FATTA` (merge all'operatore).
- **Fetta 2 — Stato dopo la #557**: #557 in «Su main», Mac a ea95cc08 (pull e riavvio del CRM fatti dalla chat CRM), riserve di bot e verifica esterna sulla #557 tracciate, bacheca: `FATTA`.
- **Fetta 3 — Rischio della C accettato (26-12)**: decisioni 42-44 (accettazione con precauzioni, consenso dei clienti, resa dei testi da costruire); nel `.env` del Mac numero di prova e rodaggio prudente (5 messaggi ogni 24 ore, pausa 2-5 minuti, ore 10-19), CRM riavviato e impostazioni lette; invio ancora spento: `FATTA`.
- **Fetta 4 — Note del bot sulla #558**: V-1 BASSA (stato e bacheca ora nominano la #558 e la chiusura della riserva della #550): `FATTA`; V-2 COSMETICA (la riga di CLAUDE.md non nomina la «decisione 41», solo la data della decisione: la descrizione ora lo dice): `FATTA`.

---

## §2 GIT DIFF --STAT (sessione)

```
 CLAUDE.md                 |   2 +-
 reports/bacheca.md        |   1 +
 reports/crm/decisioni.md  |   3 +++
 reports/diff_sessione.md  |  15 ++++++---------
 reports/handoff.md        | n/d
 reports/stato_progetto.md |  13 ++++++++-----
 reports/ultimo_report.md  |  36 +++++++++++++++---------------------
```

NB: regola «n/d» — il conteggio di `reports/handoff.md` non è misurabile al momento della scrittura; riga di totale tolta. Base: ea95cc08 (main dopo il merge della #557).

## §3 GIT LOG --ONELINE (sessione)

```
(nessun commit oltre a quello di fine-task)
```

NB: i commit di fine-task non compaiono in questo log: be5a0bf0 (fine-task del 24-12, prima testa della #558), 0404da81 (fine-task del 26-12, seconda testa) e quello che contiene questo file, per costruzione. La sessione ha solo commit di fine-task (solo documenti).

## §4 VERDETTO DEL REVISORE (per commit motore)

Nessun commit nel perimetro di review: la sessione tocca solo `CLAUDE.md` e file in `reports/` (fuori dal perimetro, CLAUDE.md §3: «Commit di soli reports/ o doc fuori dal perimetro (CLAUDE.md, *.md) NON richiedono review»). Nessun verdetto del revisore da riportare.

## §5 DELTA TEST DEL MOTORE

- Nessuna modifica al motore né ai test: `gas.py`, `brains/`, `modules/`, `tests/` invariati.

## §6 STATO CI

Run sul branch alla scrittura (`gh api actions/runs?branch=claude/nifty-galileo-3k7kbm`, le ultime 3):

```
51884348393 verifica-bot 0404da81 completed success
51884345636 CI 0404da81 completed success
51646890244 verifica-bot be5a0bf0 completed success
```

Check-runs su 0404da81 (testa precedente della #558, fine-task del 26-12): `unit-suite` success, `handoff-check` success, `verifica-bot` neutral (PR sulla macchina del bot: decide l'operatore; verdetto APPROVATO CON RISERVE, V-1 BASSA e V-2 COSMETICA corrette in questo giro). Su be5a0bf0: `unit-suite`, `handoff-check` success, `verifica-bot` neutral.

Mappatura dei commit: be5a0bf0 e 0404da81 (fine-task) testati come sopra; il commit di fine-task che contiene questo handoff non ha ancora una run alla scrittura.

## §7 RISERVE APERTE

- #557, bot (pullrequestreview-6499873121) e verifica esterna (https://github.com/Gasss23/Gas/pull/557#issuecomment-8042982123): V-1 BASSA (prima riga dello script fuori dal blocco degli errori «sicuri»; in pratica non capita; direzione sicura), V-2/V-3 COSMETICHE; tracciate in `reports/stato_progetto.md`.
- R-1100CRM-1/2 COSMETICHE, tracciate.
- V-1 BASSA della #550 (CLAUDE.md §3 non allineato alla regola 6): si chiude con il merge di questa PR.
- Bot sulla #558 su be5a0bf0 (neutral, APPROVATO CON RISERVE): V-1 BASSA e V-2 COSMETICA corrette nel giro del 26-12.
- Bot sulla #558 su 0404da81 (neutral, APPROVATO CON RISERVE): V-1 BASSA (copia del `.env` sul Mac, seconda copia in chiaro dei segreti senza data di rimozione: tolta dalla chat CRM dopo aver controllato che il `.env` avesse solo righe in più) e V-2 COSMETICA (frase vecchia rimasta nella riserva della #550: tolta), corrette in questo giro.
- Restano quelle nello stato.

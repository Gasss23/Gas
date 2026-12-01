# HANDOFF — Dossier di fine sessione

**Sessione:** 2026-12-01 — Piano editoriale social di Luca Bisignano (bozza 1), PR #432

---

## §0 DECISIONI UMANE RICHIESTE

1. PR #432 (https://github.com/Gasss23/Gas/pull/432): resta aperta finché il §3 del piano (i due format) non è completo; poi merge secondo la regola di CLAUDE.md §10. Etichetta `verifica` non ancora messa, perché il lavoro continua.
2. Collegare il Mac (Claude desktop → Impostazioni → Claude Code → Remote Control, cartella `~/Gas`) con Instagram loggato nel browser, così l'agente guarda i reel di @yassine_remida e @theandreilefter. Scelta dell'operatore del 1/12.
3. Chiedere a Yassine e Andrei i 5 reel che portano più contatti, i testi in DM, i ritmi di pubblicazione e quanti contatti ne ricavano; dare all'agente il link della community di Luca e due righe sulla sua storia.
4. Non urgente: un codice per piattaforma nei link del bot (§8.5 del piano).

---

## §1 SCOPE & ESITO FETTE

- **Fetta 1 — Bozza del piano editoriale** (`reports/funnel/piano_editoriale_luca.md`): `FATTA` — e4267cc8.
- **Fetta 2 — Studio dei reel dei due collaboratori e riempimento dei due format (§3)**: `DEFERITA` — Instagram non è raggiungibile dalla sessione cloud (host bloccato; senza login niente reel) e non c'è nessun computer collegato. Nulla è stato inventato: le celle sono «DA VEDERE».
- **Fetta 3 — Profilo attuale di Luca (§2)**: `DEFERITA` — stesso motivo.

---

## §2 GIT DIFF --STAT (sessione)

```
 reports/diff_sessione.md                |  14 ++++++++------
 reports/funnel/piano_editoriale_luca.md | 227 +++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++
 reports/handoff.md                      | n/d
 reports/stato_progetto.md               |   3 ++-
 reports/ultimo_report.md                |  22 +++++++++++-----------
```

NB: regola «n/d» — il conteggio di `reports/handoff.md` non è misurabile mentre lo si scrive; tolta la riga di totale.

## §3 GIT LOG --ONELINE (sessione)

```
e4267cc8 docs(funnel): bozza 1 del piano editoriale social di Luca (format da completare dopo la visione dei reel)
```

NB: il commit di fine-task che contiene questo file non compare in questo log, per costruzione. Il suo hash è nel `git log` del branch dopo il push.

## §4 VERDETTO DEL REVISORE (per commit motore)

nessun diff motore, revisore non richiesto.

## §5 DELTA TEST DEL MOTORE

Nessuna modifica a gas.py/tests/.

## §6 STATO CI

```
completed	skipped	docs(funnel): piano editoriale social di Luca (bozza 1)	verifica-bot	claude/charming-franklin-yj32q4	pull_request_target	46679801796	2s	2026-12-01T15:30:03Z
in_progress		docs(funnel): bozza 1 del piano editoriale social di Luca (format da …	CI	claude/charming-franklin-yj32q4	push	46679612650	1m31s	2026-12-01T15:29:07Z
completed	success	Merge pull request #428 from Gasss23/claude/bot-macchina-merge	CI	main	push	46482605008	12m24s	2026-11-30T18:17:10Z
```

Mappatura commit→run:
- e4267cc8: CI run 46679612650 (push), in corso alla scrittura dell'handoff; verifica-bot run 46679801796 `skipped` (la PR non ha l'etichetta `verifica`).
- commit di fine-task (questo file): run non ancora disponibile alla scrittura dell'handoff.

## §7 RISERVE APERTE

Nessuna. (Nessuna review in questa sessione; i lavori da completare sono in §0 e §1.)

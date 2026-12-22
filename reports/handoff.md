# HANDOFF — Dossier di fine sessione

**Sessione:** 2026-12-22. FETTA DI SICUREZZA: ingresso di `claude -p` reso inerte (sotto-chat latenza voce di M1, ramo `claude/cli-ingresso-inerte`).

---

## §0 DECISIONI UMANE RICHIESTE

1. **Merge di questa PR: lo decide l'operatore.** È una fetta di sicurezza, quindi serve il secondo passaggio indipendente nella chat claude.ai (CLAUDE.md §3-E) e poi il «mergia».
2. Il problema c'era già su main prima della #545. La #545 aspetta anche lei il «mergia» dell'operatore, perché la sua verifica esterna ha lasciato questa ALTA aperta.

---

## §1 SCOPE & ESITO FETTE

- Verifica esterna sulla #545: ha trovato un comportamento PREESISTENTE di `claude -p`. Una «@» a inizio parola nel testo su stdin viene trattata come un riferimento, anche quando il testo viene da terzi (risultati degli strumenti). Confermato con la CLI vera, sia nel testo scritto sia a voce. Il file di sistema non viene espanso.
- Correzione: «@» a inizio parola → «＠» in tutto il testo su stdin; nelle uscite «＠» → «@».
- Prove con la CLI vera: 16 su 16 senza fuga dopo la correzione; la copia di un file con `@property` resta giusta.

---

## §2 GIT DIFF --STAT (sessione)

`git diff --stat` dalla base su main; per `reports/handoff.md` i conteggi sono «n/d», perché il file cambia nel commit che lo contiene.

```
 .claude/agents/memoria_revisore.md |  3 ++
 brains/claude_cli.py               | 44 ++++++++++++++++++----
 reports/bacheca.md                 |  1 +
 reports/diff_sessione.md           | 24 +++++-------
 reports/handoff.md                 | n/d
 reports/stato_progetto.md          |  1 +
 reports/ultimo_report.md           | 77 +++++++-------------------------------
 tests/test_unit_claude_cli.py      | 65 ++++++++++++++++++++++++++++++++
```

---

## §3 GIT LOG --ONELINE (sessione)

`git log --oneline` dalla base, più il commit che contiene questo handoff.

```
(questo commit) docs(report): riserve della verifica esterna (#548)
afd813d1 docs(report): fetta di sicurezza, ingresso di claude -p reso inerte
9b962b0e fix(cervello): ingresso di claude -p reso inerte («@» a inizio parola)
```

---

## §4 VERDETTO DEL REVISORE (per commit motore)

Review #1080-L (primo giro):

## VERDETTO: APPROVATO CON RISERVE

La correzione chiude il buco che hai descritto. Resta però un effetto collaterale di livello MEDIA, quindi niente merge autonomo: decide l'operatore.

**Elementi del diff esaminati**

- `brains/claude_cli.py:136` — la regex `(?<!\w)@(?=\S)`. Ho controllato tre cose: che sia lineare, i casi di bordo e se la CLI vera espande in casi che la regex lascia passare. Esito **ok**:
  - È lineare: guarda solo un carattere prima e uno dopo, niente rischio di blocchi su testi lunghi.
  - Casi di bordo: a capo, spazio non separabile, spazio di larghezza zero e punteggiatura vengono convertiti. Le email restano intatte. `è@`, `_@` e la `@` da sola restano come sono.
  - Ho fatto una prova con la CLI vera 2.1.355 (modello haiku): un file di circa 1400 parole e il confronto dei token d'ingresso. La CLI espande solo con `@` dopo uno spazio: circa 8070 token contro circa 3560. Con `x@`, `è@`, `_@`, `(@` e `＠` i token restano normali. La regex del diff converte quindi un insieme più largo di quello che la CLI espande davvero.
- `brains/claude_cli.py:143` — `_senza_codice` ora applica `_inerte` dopo aver tolto il codice. Ho controllato se resta qualche testo che arriva su stdin senza passare di qui. Esito **ok**:
  - In `_trascrizione` passano di qui i blocchi dell'utente, del modello (comprese le chiamate agli strumenti, convertite in JSON) e i risultati degli strumenti. L'id e il nome passano da `_attributo`. La frase finale è fissa.
  - Gli unici chiamanti sono il kernel (`gas.py:5557` e `gas.py:6945`) e `modules/crm/scrittore.py:161`, tutti tramite `ClaudeCliClient`. `modules/sottofondo/__init__.py:484` cerca solo dove si trova `claude`, non gli manda testo.
  - Il file di sistema non passa di qui, ed è giusto: la CLI non lo espande (lo hai provato tu).
- `brains/claude_cli.py:151` — `_attributo` ora toglie anche `@`. Esito **ok**: ho provato a togliere la `@` dalla regex e `test_trascrizione_rende_inerti_i_riferimenti_in_ogni_blocco` fallisce (`id="@c1"`).
- `tests/test_unit_claude_cli.py:820` — il test controlla i quattro tipi di blocco con un `@` messo apposta in ciascuno, più il passaggio vero attraverso il client (`stdin` registrato). Esito **ok**: 87 passed.
- Conflitto con la PR #545 (head ae6620a7): Esito **ok**:
  - `_blocco_sistema` usa `_senza_codice`. Dopo il merge `stdin = _blocco_sistema(base, codice) + _trascrizione(...)` è coperto da tutte e due le parti.
  - La conversione avviene sul testo, prima che venga messo nella riga JSON di `--input-format stream-json`. Quindi vale qualunque sia il modo di ingresso.
  - Nota: con la #545 anche il system prompt di Gas (identità e memoria) passa da qui e perde le `@` a inizio parola.
  - Il conflitto testuale è piccolo, perché la #545 tocca le righe vicine a `_attributo`.

**Riserve**

- **R-1080L-1 (MEDIA)**: il modello legge `＠` e può ricopiarlo in uscita. Le risposte non vengono riconvertite e il file di sistema non spiega cosa sia `＠`. Due esempi concreti:
  - una `write_file` su un file Python letto prima, con un decoratore `@property` ricopiato come `＠property`: il file non funziona più;
  - un handle `@nome` ricopiato come `＠nome` in un testo del CRM che va a un cliente.

  Correzione proposta, in una fetta a parte o in questa:
  - una frase in `_ISTRUZIONI_FORMATO`, cioè nel file di sistema, che la CLI non espande: «`＠` nella conversazione è una `@` normale; nelle risposte e negli argomenti scrivi `@`»;
  - in più, a scelta, la riconversione `＠` → `@` su testo e argomenti della risposta. Non riapre il buco, perché al turno dopo la trascrizione li rende di nuovo inerti.

**Cosa non ho verificato**

- Se la CLI espande `@` anche nel modo `--input-format stream-json` della #545: non l'ho provato. La correzione funziona sul testo, quindi copre comunque.
- Il comportamento su macOS con la versione della CLI installata sul Mac: qui non si può riprodurre. Ho provato solo la 2.1.355 del cloud.
- Se una versione futura della CLI cambierà le regole di espansione, per esempio dopo la punteggiatura: oggi la regex le copre già.
- Altri caratteri simili alla `@`, come `﹫` (U+FE6B): non li ho provati.

**Memoria del revisore**: riga `#1080-L` più una lezione, aggiunte a /tmp/claude-0/s/587668410355/scratchpad/wt3/.claude/agents/memoria_revisore.md, non committate come chiesto. Nel repo non ho scritto il dettaglio del problema oltre a quanto c'è già nel diff. La cartella della prova (/tmp/claude-0/s/587668410355/scratchpad/sonda_at) l'ho cancellata.

Review #1083-L (secondo giro):

## VERDETTO: APPROVATO

R-1080L-1 (il modello che ricopia «＠» in uscita) è chiusa in tutte e due le parti. La correzione non riapre il buco dell'ingresso.

**Elementi del diff esaminati**

- `brains/claude_cli.py:115` — la frase su «＠» è stata aggiunta a `_ISTRUZIONI_FORMATO`. Ho controllato due cose:
  - che resti nel file di sistema, che la CLI non espande;
  - che regga con `.format(codice=...)`: non contiene parentesi graffe.

  Con la PR #545 le istruzioni restano nel file di sistema in tutti e due i modi, sia con il processo avviato prima sia a freddo. Solo il system prompt di Gas va su stdin. Esito **ok**.
- `brains/claude_cli.py:144` — `_di_nuovo_chiocciola` è ricorsiva su testi, dizionari (chiavi comprese) e liste. Ho controllato se la riconversione riapre il buco. Non lo riapre: la risposta torna alla CLI solo attraverso la trascrizione del turno dopo, che la rende di nuovo inerte. Due effetti minori, che non sono riserve:
  - un «＠» vero scritto dal modello diventa «@»;
  - due chiavi che dopo la conversione diventano uguali si sovrascrivono.

  Esito **ok**.
- `brains/claude_cli.py:432` — l'anticipo a voce viene riconvertito, e anche il testo finale in `_risposta` (`brains/claude_cli.py:715`). Il server della voce (`modules/voice/server.py:1390`) riceve quindi l'anticipo e il testo finale convertiti allo stesso modo, senza differenze tra i due. Esito **ok**.
- `tests/test_unit_claude_cli.py:840` — i due test nuovi coprono testo, argomenti annidati, chiavi, file di sistema e anticipo. Risultato: 89 passed. Ho provato due modifiche al codice (anticipo senza riconversione, chiavi non riconvertite) e in tutti e due i casi un test fallisce. Esito **ok**.

**Cosa non ho verificato**

- Non ho ripetuto la tua prova con la CLI vera su Opus (`@property`, `@mario_rossi`, email): l'ho presa per buona. Il percorso è coperto dai test con il runner finto.
- Il nome dello strumento (`c["nome"]`) non viene riconvertito. Non ho controllato cosa succede se il modello ci scrive dentro «＠». Un nome così non è comunque uno strumento valido e finisce nel solito diniego.
- Il conflitto testuale con la #545: va risolto al rebase. Dal punto di vista del significato restano coperti sia `_blocco_sistema` sia `_ISTRUZIONI_FORMATO`.

**Memoria del revisore**: riga `#1083-L` aggiunta a /tmp/claude-0/s/587668410355/scratchpad/wt3/.claude/agents/memoria_revisore.md, senza commit come chiesto. Il file risulta già nello staging con le righe del giro #1080-L, quindi lo SHA del diff staged cambia quando aggiungi anche questa riga.

---

## §5 DELTA TEST DEL MOTORE

- `tests/test_unit_claude_cli.py`: da 77 a 89 passed (12 nuovi). Con `tests/test_unit_crm.py`: 342 passed (conteggio della verifica esterna, V-3).
- `python tests/test_unit_kernel.py`: 1445 PASS, 0 FAIL (invariato).

---

## §6 STATO CI

Da leggere sulla PR dopo il push.

---

## §7 RISERVE APERTE

- Verifica esterna su afd813d1 (https://github.com/Gasss23/Gas/pull/548#issuecomment-7952538900, APPROVATO CON RISERVE):
  - V-1 BASSA: in uscita anche una «＠» che c'era già nel dato diventa «@». Limite dichiarato, nello stato;
  - V-2 BASSA: posizione del conflitto con la #545, corretta in bacheca;
  - V-3 COSMETICA: 342 e #548, corretti.

- Nessuna riserva aperta del revisore: R-1080L-1 MEDIA è chiusa in #1083-L.
- Limite: prove fatte solo con la CLI del cloud (2.1.354 e 2.1.355), non con quella del Mac.

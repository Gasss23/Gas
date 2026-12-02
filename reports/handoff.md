# HANDOFF — Dossier di fine sessione

**Sessione:** 2026-12-02 — Mani alla voce: PR #420 riallineata con main 61a265e6 (seconda della fila #419 → #420 → #421 → #435)

---

## §0 DECISIONI UMANE RICHIESTE

1. Merge della PR #420 (https://github.com/Gasss23/Gas/pull/420): l'operatore ha detto «mergia 419 420 421», mergia M1. Tocca MACCHINA_BOT: il bot darà neutral.
2. R-908MV-1 (bassa): bacheca fuori da MACCHINA_BOT: decide l'operatore.

---

## §1 SCOPE & ESITO FETTE

- **Richieste bloccate più robuste (ve #419 V-2, V-4)**: `FATTA` — 9d8a48b7 (#905-MV APPROVATO).
- **Merge della #419 vecchia**: `FATTA` — 69489919 (#909-MV).
- **Merge di main 61a265e6**: `FATTA` — bbb93edb (#917-MV APPROVATO CON RISERVE; cosmetiche chiuse nello stato con 4b6c3df9).
- **Bot #420 su 4b6c3df9 (failure)**: `FATTA` — la riga del piano che diceva ancora aperta la ve #419 V-1 ora la segna CHIUSA dalla #428 (solo `reports/mani_voce_piano.md`, fuori dal perimetro di review). Il failure veniva da quella riga citata nel verdetto del bot; il verdetto in sé era APPROVATO CON RISERVE con V-1/V-2 basse e V-3 cosmetica.

---

## §2 GIT DIFF --STAT (sessione)

```
 .claude/agents/memoria_revisore.md |   4 ++++
 modules/sviluppo/esecutore.py      |  16 +++++++++-------
 reports/bacheca.md                 |   1 +
 reports/diff_sessione.md           |  18 +++++++-----------
 reports/handoff.md                 | n/d
 reports/mani_voce_piano.md         |   6 ++++++
 reports/stato_progetto.md          |   4 +++-
 reports/ultimo_report.md           |  18 +++++++++---------
 tests/test_unit_esecutore.py       |  13 +++++++++++++
```

NB: regola «n/d» — il conteggio di `reports/handoff.md` non è misurabile mentre lo si scrive; tolta la riga di totale. Base: merge-base con origin/main (61a265e6).

## §3 GIT LOG --ONELINE (sessione)

```
28f76cef docs: tolte le frasi stantie sulla ve #419 V-1 che il bot leggeva come gravità (bot #420 su f85f85b3); notizia in bacheca
f85f85b3 docs(fine-task): handoff della #420 dopo la correzione del piano (bot #420 V-1)
1f5c3fcb docs(piano): la verifica esterna #419 V-1 è chiusa dalla #428 (bot #420 V-1)
4b6c3df9 docs(fine-task): report e handoff della #420 riallineata con main 61a265e6 (verdetto #917-MV); cosmetiche chiuse nello stato
ce81736d chore(revisore): memoria review #917 — APPROVATO CON RISERVE
bbb93edb Merge di origin/main (61a265e6, #419 mergiata) nel ramo della #420; verdetti finali della #419 portati in stato_progetto (review #917-MV)
cacf6951 chore(revisore): memoria review #909 — APPROVATO CON RISERVE
69489919 Merge di claude/mani-voce-presa (#419 con main, #428 compresa) nel ramo della #420 (review #909-MV)
49ce5430 docs(fine-task): handoff — richieste bloccate più robuste (verdetto #905-MV)
3f70c5d0 docs(fine-task): report — richieste bloccate più robuste (verifica esterna #419)
9d8a48b7 fix(sviluppo): una issue strana non azzera le richieste bloccate, l'avviso parte dal primo PRESA (verifica esterna #419 V-2, V-4)
71e65ef9 chore(revisore): memoria review #905 — APPROVATO
```

NB: il commit di fine-task che contiene questo file non compare in questo log, per costruzione.

## §4 VERDETTO DEL REVISORE (per commit motore)

- 9d8a48b7: #905-MV. 69489919 (merge della #419 vecchia): #909-MV. bbb93edb (merge di main 61a265e6): #917-MV.

## VERDETTO: APPROVATO

Review #905-MV. Ho controllato il diff staged sul ramo claude/mani-voce-bloccate: 2 file, 22 righe aggiunte e 7 tolte. Prima della review ho letto CLAUDE.md (sezione 5), la parte mani-voce di reports/stato_progetto.md e la coda di .claude/agents/memoria_revisore.md.

Elementi del diff esaminati:
- `modules/sviluppo/esecutore.py:176` — il ciclo ora parte solo se `issues` è una lista e ogni issue ha il suo try. Rischio esaminato: un'eccezione su una issue che azzera tutta la lista, oppure un tipo d'ingresso inatteso. Prima `issues or []` accettava anche una tupla. Il chiamante a `modules/sviluppo/esecutore.py:326` passa sempre la lista restituita da `_pagine`, oppure si ferma prima se `_pagine` dà None. — ok
- `modules/sviluppo/esecutore.py:205` — l'eccezione su una issue fa `continue` e alla fine esce `bloccate`. Rischio esaminato: §9 e fail-closed. La funzione non lancia mai eccezioni. Una issue illeggibile non entra in `bloccate`, quindi su quella issue non si scrive nessun ESITO «ferma». È la scelta sicura, perché non si scrive niente su dati che non si capiscono, ed è comunque meglio di prima, quando la lista intera diventava vuota. Anche con `commenti_per_issue` non dict ogni issue va in eccezione e il risultato è [], quindi nessun crash. — ok
- `modules/sviluppo/esecutore.py:193` — ora conta il primo PRESA (`prese[0]`), non l'ultimo. Rischio esaminato: falsi bloccati.
  - Una richiesta finita con un ESITO dell'esecutore dopo il primo PRESA resta sbloccata: `dopo` comprende tutto quello che segue il primo PRESA, quindi anche un ESITO arrivato dopo un secondo PRESA.
  - Il rischio contrario sarebbe un ESITO vecchio che nasconde un blocco nuovo: richiesta finita e poi ripresa. Non può succedere, perché `scegli_richiesta` scarta ogni issue che ha già un PRESA o un ESITO (`modules/sviluppo/esecutore.py:155`). Un secondo PRESA nasce quindi solo dalla corsa fra due sessioni del passo 2b.
  - L'ordine (created_at, id) di `_ordinati` (`modules/sviluppo/esecutore.py:86`) corrisponde alla regola del prompt, «va avanti il PRESA con id più basso» (`.claude/esecutore_richieste.md:43`).
  - Dopo il «ferma» la issue non ricompare fra le bloccate, perché c'è un ESITO dopo il primo PRESA.
  - esito: ok
- `tests/test_unit_esecutore.py:396` — un test con commenti illeggibili (12345) sulla issue 6 mentre la 5 resta bloccata, più il caso `issues` stringa → []. Rischio esaminato: che il test passi anche col codice vecchio. Col try esterno di prima il TypeError su `_ordinati(12345)` dava [] e il test sarebbe fallito, quindi il test è discriminante. — ok
- `tests/test_unit_esecutore.py:404` — due PRESA, il primo di 7 ore fa e il secondo di 1 ora fa: risulta bloccata. Con `prese[-1]` il risultato sarebbe [] e il test fallirebbe. — ok

Prove eseguite:
- `tests/test_unit_esecutore.py`: 66 passed.
- Nessun carattere Cf nel diff.
- Nessuna parola di gravità in maiuscolo nel diff.
- Nessuno slicing della storia, nessuna simulazione di tool, guardrail non toccati.

Note cosmetiche, non bloccano:
- la variabile si chiama ancora `ultima` ma ora è il primo PRESA;
- una issue scartata per eccezione non lascia traccia nel log.

Rischi esclusi, cioè cose che non ho verificato:
- Come si comporta GitHub dal vivo con due PRESA nello stesso secondo: l'ordine si basa sugli id dei commenti, che presumo crescenti. Non è riproducibile qui perché F5 non è attivo.
- Il caso pre-esistente, fuori da questo diff, dei commenti di una issue non letti (`_pagine` restituisce None): la issue non compare fra le bloccate, quindi l'avviso salta per quel giro.
- Non ho rilanciato la suite completa, solo il file dell'esecutore.

Memoria aggiornata in /home/user/Gas/.claude/agents/memoria_revisore.md: riga #905-MV più una lezione su «primo evento contro ultimo evento». Committata da sola come 71e65ef9; il diff staged è intatto. Resta modificato e non staged reports/mani_voce_piano.md, che non fa parte di questa review.

## VERDETTO: APPROVATO CON RISERVE

Review #909-MV (sotto-chat mani-voce). Oggetto: il merge in corso di claude/mani-voce-presa (5cb2800a, PR #419, con dentro main ec95ed86) nel ramo claude/mani-voce-bloccate (49ce5430, PR #420). Base comune 6daa889d. Ho esaminato `git diff --cached` contro HEAD (13 file).

**Elementi del diff esaminati**
- `modules/sviluppo/esecutore.py:193` — `ultima = prese[0]` dentro il nuovo try per ogni issue (righe 175-202). Rischio: che il merge perda il fix di questo ramo o lo mescoli con la #428. Il blob è uguale a HEAD e l'altro lato non aveva toccato il file dalla base. Il `prese[0]` su `_ordinati` (data, poi id) è coerente col passo 2b del prompt in arrivo. Esito: ok.
- `tests/test_unit_verifica_bot.py:888` — la guardia sugli import della #428. Rischio: che vada rossa con l'esecutore.py di questo ramo. Il blob è uguale a MERGE_HEAD e l'ho fatta girare con l'esecutore del ramo: passa. Il prompt `.claude/esecutore_richieste.md` e `scripts/bot_esito.py` sono uguali a MERGE_HEAD, e questo ramo non li aveva toccati. Esito: ok.
- `tests/test_unit_esecutore.py:409` — il test bot428_v1, unito dopo i due test di questo ramo (righe 396 e 404). Rischio: test persi nell'unione. L'indice è esattamente HEAD più il blocco bot428_v1, e MERGE_HEAD più i due test ve #419 V-2/V-4. Esito: ok.
- `reports/stato_progetto.md:398` — la riga «Mani alla voce» di questo ramo. È un sovrainsieme della versione in arrivo, che sulla riga era uguale alla base. Il resto del file è uguale a MERGE_HEAD, più la riga di R-908MV-1 (riga 22). Rischio: testo superato. La riga dice ancora «**Aperta, gravità media (ve #419 V-1):** il prompt dell'esecutore va in `MACCHINA_BOT` … prima di attivare F5», ma questo l'ha chiuso la #428, che ora entra col merge. Esito: riserva (cosmetica).
- `.claude/agents/memoria_revisore.md:1852` — l'unione della memoria (1880 righe nell'indice). L'indice comincia con la base (1851 righe), poi le 2 righe #905-MV del ramo, poi le 27 in arrivo, nell'ordine. Nessuna riga persa né da HEAD né da MERGE_HEAD, nessuna riga inventata. Esito: ok.

**Fedeltà degli altri file**
- clients/voice/*, scripts/voce/*, tests/test_unit_voce_ascolto.py e reports/bacheca.md sono uguali a MERGE_HEAD, con HEAD uguale alla base.
- reports/mani_voce_piano.md e i 3 report sono uguali a HEAD, con MERGE_HEAD uguale alla base.
- `git ls-files -u` è vuoto, `--check` è pulito, nessun marcatore di conflitto e nessun carattere Cf nelle righe aggiunte.
- Test esecutore, cassetta e verifica_bot: 872 passed.

**Riserve**
- **COSMETICA:** in `reports/stato_progetto.md:398` aggiorna «Aperta, gravità media (ve #419 V-1)» in chiusa dalla #428 (il prompt è in MACCHINA_BOT da `scripts/bot_esito.py:83`).

**Rischi esclusi**
- Non ho rilanciato le suite voce: quei file sono uguali a MERGE_HEAD, già verificato in #907-MV e #913-MB.
- Non ho controllato la regola 3 sui report in arrivo. Il lato in arrivo è il ramo #419 della stessa sotto-chat, e le sue riserve (R-907MV-1, R-908MV-1) sono già nello stato. Ricontrollalo quando rigeneri i report.

**Memoria**
Ho aggiunto la riga #909-MV in coda a `/home/user/Gas/.claude/agents/memoria_revisore.md`. Non l'ho messa in staging e non l'ho committata: `git status` dà `MM`. Committala dopo aver chiuso il merge.

## VERDETTO: APPROVATO CON RISERVE

Review #917-MV. Merge in corso di origin/main 61a265e6 (la #419 mergiata) in claude/mani-voce-bloccate (PR #420). HEAD cacf6951, base del merge 5cb2800a.

**Elementi del diff esaminati**
- `modules/sviluppo/esecutore.py:177`: c'è un try per ogni issue dentro `prese_bloccate`, e la lista parte vuota fuori dal ciclo. Ho controllato che una issue malformata non azzeri le altre e che la funzione non sollevi eccezioni (regola §9). Esito: ok. Il blob è identico a HEAD, e main non ha toccato `modules/sviluppo/` dopo la base 5cb2800a. Il `except Exception: continue` (`modules/sviluppo/esecutore.py:200`) resta dentro il ciclo.
- `modules/sviluppo/esecutore.py:193`: `ultima = prese[0]`, cioè conta il primo PRESA. Ho controllato che l'avviso non si sposti in avanti quando arriva un secondo PRESA. Esito: ok. Ho fatto una prova di mutazione: con `prese[-1]` al posto di `prese[0]` il test fallisce (1 fallito), poi ho rimesso il file com'era.
- `tests/test_unit_esecutore.py:396`: test con un'issue che ha commenti illeggibili (12345) messa prima di una issue bloccata valida. Ho controllato se il test passa davvero dal try per issue. Esito: ok. `_ordinati(12345)` solleva TypeError, quindi il try per issue viene usato. `tests/test_unit_esecutore.py:404` copre il primo PRESA.
- `reports/stato_progetto.md:28`: riga nuova con i verdetti finali sulla #419 (head 0afd0913). L'ho confrontata con la review del bot 6144622729 e con il commento 7334440347 della verifica esterna. Esito: riserva cosmetica. Bot V-1 e V-2 e ve V-1…V-4 sono riportati fedelmente, con gravità e contenuto giusti. Mancano però due cose (vedi riserve).
- `.claude/agents/memoria_revisore.md`: unione corretta. È main (1226 righe contatore) più #905-MV, con la sua lezione, più #909-MV: 1228 in tutto. Nessuna riga tolta. Esito: ok.

**Controlli meccanici**
- `git ls-files -u` è vuoto, 0 marcatori di conflitto, 0 caratteri invisibili (Cf), indice uguale al working tree.
- Contro origin/main ci sono solo 8 file. Esecutore, test, piano e i 3 report sono uguali a HEAD a livello di blob. I 31 file in arrivo da main sono uguali a MERGE_HEAD.
- Riga «Mani alla voce» dello stato: inizia esattamente con la riga di main e aggiunge in coda solo la frase del ramo. La cosmetica della #909-MV («Aperta, gravità media») è sparita.
- Riserve §0 e §7 dell'handoff di main: R-908MV-1, ve #417 V-2/V-3 e ve #418 V-4 sono tutte nello stato (riga 404, già presenti su main). Nessuna persa.
- Test: 322 passed (esecutore, cassetta, esiti).

**Riserve (cosmetiche)**
1. Riga 28 dello stato: per la bot V-1 manca la seconda metà del finding. Il diff_sessione della #419 attribuiva «SHA con fullmatch» a esecutore.py invece che a esiti.py. È un documento di una PR già mergiata, quindi va solo nominato.
2. Riga 28 dello stato: manca la «Nota» della verifica esterna su 0afd0913. Se la scrittura dell'ESITO ferma fallisce, la richiesta torna in `bloccate` a ogni scatto: solo rumore, nessun merge.
3. Nella riga 193 di `modules/sviluppo/esecutore.py` la variabile `ultima` ora contiene il primo PRESA: il nome non corrisponde più.

**Cosa non ho verificato**
- Il comportamento reale dell'esecutore con due sessioni contemporanee e l'ordine degli id dei commenti su GitHub: F5 non è attivo e non si può riprodurre qui.
- I 1204 passed dichiarati per le 5 suite: ne ho rieseguite solo 3 (322 passed); verifica_bot e telegram_voce sono uguali a MERGE_HEAD e non le ho rilanciate.

**Memoria**
- Ho aggiunto la riga #917-MV in coda a `/home/user/Gas/.claude/agents/memoria_revisore.md`. Come chiesto non è in stage: lo stato è `MM`, cioè lo stage contiene l'unione e la riga nuova è solo nel working tree.
- Non ho lanciato `scripts/commit_memoria_revisore.sh`, perché un commit parziale durante un merge non è possibile e perché mi hai chiesto di lasciare la riga fuori dallo stage. Va committata dopo la chiusura del merge.

## §5 DELTA TEST DEL MOTORE

- `tests/test_unit_esecutore.py`: +2 test (issue illeggibile prima di una bloccata valida; primo PRESA).
- Su bbb93edb: esecutore + cassetta + esiti + verifica_bot + telegram_voce `1204 passed`; revisore #917-MV: esecutore + cassetta + esiti `322 passed`, mutazione `prese[-1]` rossa.

## §6 STATO CI

- Head remoto precedente 49ce5430: CI verde, verifica-bot neutral (al 30/11).
- 4b6c3df9 (pushato con 69489919, cacf6951, bbb93edb, ce81736d): handoff-check e smista success; verifica-bot failure (verdetto APPROVATO CON RISERVE con sole note basse; il classificatore ha letto la gravità da una frase stantia del piano citata nel verdetto, corretta in 1f5c3fcb).
- f85f85b3: handoff-check e smista success; verifica-bot failure per la stessa ragione (frase stantia nella descrizione della PR, aggiornata via API); unit-suite in corso alla scrittura.
- Il commit di fine-task di questo giro: run non ancora disponibile alla scrittura dell'handoff.

## §7 RISERVE APERTE

- Bot #420 su f85f85b3: V-1 bassa (CI non finita alla lettura), V-2 bassa CHIUSA (descrizione della PR aggiornata), V-3 cosmetica (ingresso di `prese_bloccate` solo list, issue scartata senza log, nome `ultima`).

- Bot #420 su 4b6c3df9: V-1 bassa CHIUSA (piano corretto); V-2 bassa (CI non finita alla lettura); V-3 cosmetica (`ultima` contiene il primo PRESA, ingresso ora una list: nessun effetto oggi). Verifica esterna #420: V-1 bassa (CI), V-2 bassa (neutral, R-908MV-1), V-3 cosmetica (`ultima`, ordine (created_at, id) contro «id più basso» del prompt).

- R-908MV-1 bassa: bacheca fuori da MACCHINA_BOT (decide l'operatore).
- Bot #419 V-2 bassa: limite dichiarato in stato_progetto (ferma dopo 6 ore anche con lavoro in corso, avvisi doppi con due sessioni: solo rumore).
- Cosmetiche #917-MV: CHIUSE nello stato (seconda metà della bot V-1 e nota della ve sulla #419); resta il nome `ultima` in `prese_bloccate` (cosmetica, fetta futura).
- Bot #419 V-1: chiusa con questo ramo (il try per singola issue è qui).
- Aperte, basse: ve #417 V-2, ve #417 V-3 (nello stato).

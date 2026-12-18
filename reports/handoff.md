# HANDOFF — Dossier di fine sessione

**Sessione:** 2026-12-18 — buongiorno senza annuncio doppio (richiesta di M1: V-3 del bot sulla #520 più R-1047-1/2; sotto-chat di M1)

---

## §0 DECISIONI UMANE RICHIESTE

1. Merge della PR #521 (https://github.com/Gasss23/Gas/pull/521) secondo CLAUDE.md §10 (la mergia M1).
2. Dopo il merge, sul Mac: `git pull` in `~/Gas` e riavvio del server voce e dell'ascolto (`com.gas.voce.server`, `com.gas.ascolto`).

---

## §1 SCOPE & ESITO FETTE

- **Fetta 1 — niente annuncio doppio** (bot #520 V-3): `FATTA`. `buongiorno.frase(..., annunciati=jobs)` toglie dal conto i compiti che la stessa risposta dice uno per uno, solo se la loro fine sta nella finestra di `resoconto` (R-1048-1, secondo commit).
- **Fetta 2 — saluto azzerato a consegna fatta** (R-1047-1): `FATTA`. In `_segna_finiti_letti`, senza toccare `do_POST` (che cambia la #509).
- **Fetta 3 — test** (R-1047-2, R-1048-2): `FATTA`. Niente doppioni e niente segno senza saluto, saluto azzerato a consegna fatta, sola parola di attivazione, sottrazione solo dei compiti del conto (anche il ramo «ko»).
- **Ramo «un solo MP3» con test**: `DEFERITA — l'helper dei test legge solo risposte testuali`.
- **R-1049-1** (test della finestra con un compito dentro ma lontano da «adesso»): `DEFERITA — direttiva di M1: le basse nuove vanno solo nello stato`.

---

## §2 GIT DIFF --STAT (sessione)

```
 .claude/agents/memoria_revisore.md |   4 ++++
 modules/voice/buongiorno.py        |  22 ++++++++++++++++++++--
 modules/voice/server.py            |   7 ++++++-
 reports/diff_sessione.md           |  17 +++++++----------
 reports/handoff.md                 | n/d
 reports/stato_progetto.md          |   7 ++++---
 reports/ultimo_report.md           |  20 +++++++++++---------
 tests/test_unit_voice_server.py    |  63 ++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++-
```

NB: regola «n/d» — il conteggio di `reports/handoff.md` non è misurabile al momento della scrittura; riga di totale tolta.

## §3 GIT LOG --ONELINE (sessione)

```
8296f193 voce: buongiorno, sottrazione solo dei compiti del conto e test del ramo ko
98696c5c chore(revisore): memoria review #1049 — APPROVATO CON RISERVE
09306444 voce: buongiorno senza doppioni e azzerato a consegna fatta
39b3bb25 chore(revisore): memoria review #1048 — APPROVATO CON RISERVE
```

NB: il commit di fine-task che contiene questo file non compare in questo log, per costruzione.

## §4 VERDETTO DEL REVISORE (per commit motore)

Commit 09306444 — review #1048 (verdetto integrale):

## VERDETTO: APPROVATO CON RISERVE

Review #1048. Diff staged su `claude/voce-buongiorno-basse`, base 20d24182: 3 file, +61/−4. Impronta sha256 del diff b0ea1935, identica prima e dopo la review; worktree uguale all'indice. Letture fatte: CLAUDE.md (sez. 5, 8, 9, 10), le sezioni di stato_progetto.md sul buongiorno e sulla #520, e la memoria del revisore fino alla #1047.

**Elementi del diff esaminati**
- `modules/voice/buongiorno.py:107` — toglie dai conti ok/ko i compiti in `annunciati`. Rischi esaminati: input strani (None, stringa, tupla, elementi non dict) e conto sotto zero. Esito: riserva. Gli input strani vanno bene (sonda E). Ma la sottrazione è per numero e non usa lo stesso filtro di `resoconto`, vedi R-1048-1.
- `modules/voice/server.py:1442` — passa `annunciati=jobs`, cioè la lista che la stessa chiamata dice uno per uno subito dopo. Rischio esaminato: in una richiesta col cache, la lista sottratta e quella detta non coincidono. Esito: ok. Il saluto si calcola nella chiamata che ricava anche `jobs`. Un compito finito durante il turno non entra né nel conto né nella sottrazione, ma viene detto. Il mutante `annunciati=None` muore.
- `modules/voice/server.py:1459` — azzera `_saluto` in `_segna_finiti_letti` invece che in do_POST. Rischio esaminato: un azzeramento a metà richiesta riaprirebbe la R-1046-1 (saluto ricalcolato dopo il turno, in mezzo a una risposta già partita). Esito: ok. Tutti i chiamanti stanno nella consegna finale, dopo la seconda chiamata di `_compiti_finiti` (`modules/voice/server.py:1584`, `modules/voice/server.py:1645`, `modules/voice/server.py:1683`). L'anticipo (`modules/voice/server.py:773`) non segna niente. Il mutante «azzeramento tolto» muore.
- `tests/test_unit_voice_server.py:4405` — un solo compito detto uno per uno: niente saluto e niente segno del giorno. Esito: ok. Uccide i mutanti «sottrazione tolta» e `self._buongiorno = True`, quindi chiude la R-1047-2.
- `tests/test_unit_voice_server.py:4418` — R-1047-1: due chiamate sulla stessa istanza con la consegna in mezzo. Esito: ok.
- `tests/test_unit_voice_server.py:4431` — sola parola di attivazione: prima «Buongiorno.», alla fine «Dimmi.», e il segno è scritto. Esito: ok.
- Contesto, file non toccati: `modules/sottofondo/__init__.py:2066` (finestra di `da_leggere`, configurabile con `GAS_SOTTOFONDO_LEGGI_ORE`, senza limite sul futuro) e `modules/sottofondo/__init__.py:2149` (finestra di `resoconto`, 24 ore fisse, esclude le «fine» nel futuro oltre 120 s).

**Test rilanciati**: test_unit_voice_server + test_unit_cassetta + test_unit_voice_contesto, 571 passed. Il numero dichiarato torna.

**Finding**
1. **R-1048-1 BASSA**: la sottrazione è per numero, ma i due elenchi non usano lo stesso filtro. Due sonde:
   - con `GAS_SOTTOFONDO_LEGGI_ORE=48`, un compito a voce finito 30 ore fa e uno a testo finito 2 ore fa danno saluto `''`;
   - con un compito a voce che ha la «fine» nel futuro (orologio indietro) più uno a testo, il saluto è ancora `''`.

   In entrambi i casi il compito a testo sparisce, mentre il saluto giusto è «1 riuscito, 0 non riusciti». Con i valori di default (24 ore, orologio giusto) non succede, e la variabile non risulta usata sul Mac. Correzione semplice, dentro buongiorno.py: prima di sottrarre, scartare i compiti la cui `fine` cade fuori da [ora − `_ore()`·3600, ora + 120]. Il mutante «`max(0, …)` tolto» è equivalente nei test proprio per questo.
2. **R-1048-2 BASSA**: il ramo «ko» della sottrazione non ha test. Restano vivi i mutanti «`elif esito == "ko"` tolto» e «ko contato come ok». La sonda C mostra che il codice oggi fa la cosa giusta.
3. **R-1048-3 COSMETICA**:
   - se la consegna fallisce, `_saluto` e `_buongiorno` restano sull'istanza. È solo latente: il server voce è HTTP/1.0, quindi una richiesta per istanza. L'azzeramento in do_POST si può aggiungere dopo la #509;
   - in fondo a `tests/test_unit_voice_server.py` c'è una riga vuota in più;
   - il ramo MP3 unico (formato «audio») non ha test, come già dichiarato.

Restano aperte, fuori da questa fetta: R-1047-3 e R-1047-4 (COSMETICHE).

**Rischi esclusi**
- Non ho verificato il comportamento sul Mac con il client vero e ElevenLabs: lì non posso riprodurlo. Le prove sono fatte con TTS finto e server in-process.
- Non ho verificato due richieste vocali concorrenti su istanze diverse (doppio buongiorno, oppure un compito segnato letto da un'altra richiesta fra le due chiamate). Il problema c'era già prima di questo diff.
- Non ho verificato il conflitto testuale con la #509: non ho applicato il diff ad altri worktree, come chiesto.

Memoria: riga #1048 e una lezione aggiunte a /home/user/Gas/.claude/agents/memoria_revisore.md e committate da sole (39b3bb25). L'indice staged è intatto: 3 file, impronta b0ea1935.

File rilevanti:
- /home/user/Gas/modules/voice/buongiorno.py
- /home/user/Gas/modules/voice/server.py
- /home/user/Gas/tests/test_unit_voice_server.py
- /home/user/Gas/modules/sottofondo/__init__.py

Sonde (nella scratchpad):
- /tmp/claude-0/s/503663808920/scratchpad/sonda1048.py
- /tmp/claude-0/s/503663808920/scratchpad/mut.py

Commit 8296f193 — review #1049 (verdetto integrale):

## VERDETTO: APPROVATO CON RISERVE

Review #1049, diff staged sul ramo `claude/voce-buongiorno-basse` sopra 09306444. Sono 2 file, +27/−0. Lo sha256 del diff è c8c79f38…, identico prima e dopo la review; worktree uguale all'indice. Prima della review ho letto CLAUDE.md, la sezione buongiorno di reports/stato_progetto.md e la memoria del revisore.

**Elementi del diff esaminati**
- `modules/voice/buongiorno.py:107`: `adesso` e `ore = _ore()` vengono presi una sola volta, prima del ciclo sugli annunciati. Rischio esaminato: una finestra diversa da quella di `resoconto`. `_ore()` restituisce int(RESOCONTO_ORE) = 24, che è il default con cui `_compiti` chiama `resoconto`. Esito: ok (resta una nota cosmetica, R-1049-2).
- `modules/voice/buongiorno.py:112`: `float(job.get("fine"))` dentro il try, con TypeError/ValueError/OverflowError/AttributeError che portano a `continue`. Rischio esaminato: un elemento strano (fine assente, "x", None, stringa, intero enorme) che faccia saltare tutto il saluto nell'except esterno. Esito: ok. Il mutante «fine mancante = adesso» e quello «AttributeError tolto» vengono uccisi.
- `modules/voice/buongiorno.py:116`: il controllo `adesso - ore*3600 <= fine <= adesso + 120`. Rischio esaminato: che non coincida col filtro di `modules/sottofondo/__init__.py:2149` (contesto: `isfinite` più lo stesso doppio limite). NaN e ±inf fanno fallire il confronto e vengono scartati, quindi `isfinite` qui non serve. L'insieme sottratto coincide con l'intersezione tra `da_leggere` (`modules/sottofondo/__init__.py:2082`, contesto: solo il limite basso, con LEGGI_ORE configurabile) e `resoconto`. Ho provato con una sonda su HEAD e sull'indice. Con LEGGI_ORE=48, un compito a voce di 30 ore fa e uno a testo di 2 ore fa: HEAD dà `''`, l'indice dà «1 riuscito, 0 non riusciti». Con un compito a voce con fine nel futuro più uno a testo: stesso risultato. Esito: ok, **R-1048-1 chiusa**.
- `tests/test_unit_voice_server.py:4452`: i casi `vecchio` (30 ore fa) e `futuro` (+1 ora). Rischio esaminato: un test che passa anche su HEAD. Su HEAD fallisce («0 riusciti»). Uccisi i mutanti «limite alto tolto», «limite basso tolto», «finestra 48 h» e «filtro tolto». Esito: ok.
- `tests/test_unit_voice_server.py:4456`: un «ko» annunciato toglie un non riuscito. Uccisi i mutanti «elif ko tolto» e «ko conta come ok». Esito: ok, **R-1048-2 chiusa**.
- `tests/test_unit_voice_server.py:4458`: `{"stato":"ok"}` senza fine, `"x"` e `None` non tolgono niente. Esito: ok.
- Contesto, `modules/voice/server.py:1442`: unico chiamante, con `annunciati=jobs` della prima chiamata e `_saluto` calcolato una volta per richiesta. Un compito che finisce durante il turno non è né nel conto né sottratto, quindi non nasce un doppione. Esito: ok.

**Finding**
- **R-1049-1 BASSA**: la finestra è provata solo agli estremi: 30 ore fa (fuori) e 10-30 secondi fa (dentro). I mutanti «finestra di 2 ore» (`adesso - 2*3600`) e «ore*60» sopravvivono a tutta la suite voice_server + cassetta + contesto: 570 passed più 2 rossi di cassetta, che falliscono anche senza mutante nella cartella esportata (check-ignore fuori da git) e nel repo passano. Quindi il caso reale del bot V-3, un compito a voce finito di notte (per esempio 6 ore fa), può tornare a essere contato due volte senza che un test lo veda. Basta un annunciato con `fine = adesso - 23*3600` dentro il conto.
- **R-1049-2 COSMETICA**:
  - il mutante «margine 120→0» sopravvive, ma è quasi equivalente;
  - `max(0, …)` non ha test: conta solo quando `resoconto` non si legge e `da_leggere` riesce, e allora uscirebbe «-1 riusciti»;
  - `_ore()` è un intero mentre `resoconto` usa float(RESOCONTO_ORE), e `adesso` viene preso dopo `resoconto` (scarti di microsecondi). Più robusto passare `ore` a `resoconto` (resto di R-1047-4);
  - in fondo a `tests/test_unit_voice_server.py` c'è ancora la riga vuota in più (resto di R-1048-3).

**Coerenza col progetto**: nessuno slicing della history, nessun output di tool simulato, nessun guardrail toccato (cap a 10 iterazioni, `_get_window`, cap 8k). La regola §9 regge: c'è ancora il try esterno con log e `""`. La modifica resta nella lista bianca: solo numeri, nessun testo del modello.

**Test lanciati da me**
- Filtrati su buongiorno, f32 e prima_frase: 44 passed.
- Suite intera voice_server + cassetta + contesto nel repo: **572 passed** (571 più quello nuovo).
- 12 mutanti sulla copia esportata dell'indice: 8 uccisi, 4 vivi (finestra 2 h, finestra in minuti, margine 0, max(0) tolto).

**Rischio escluso**: non ho verificato il comportamento sul Mac (server voce vero dietro launchctl, orologio reale, file `.gas_sottofondo` veri), perché qui non si riproduce. Non ho rilanciato la suite del kernel né quella di sottofondo: il diff non tocca `gas.py` né `modules/sottofondo/`. Le righe [agent-proxy] (host «x») comparse durante pytest non le attribuisco al diff, come da lezione #1039.

**Memoria**: ho aggiunto la riga #1049 e una lezione, cioè provare una finestra anche con un elemento dentro ma lontano da «adesso». Sono committate con `scripts/commit_memoria_revisore.sh` nel commit 98696c5c. Quindi **HEAD ora è 98696c5c**, non più 09306444. Il diff staged è intatto, con lo stesso sha256 c8c79f38…, e va rigenerato il marcatore con `bash scripts/segna_review_ok.sh` prima del commit.

File rilevanti:
- /home/user/Gas/modules/voice/buongiorno.py
- /home/user/Gas/tests/test_unit_voice_server.py
- /home/user/Gas/modules/sottofondo/__init__.py
- /home/user/Gas/.claude/agents/memoria_revisore.md
- Copie di lavoro: /tmp/claude-0/s/503663808920/scratchpad/rev1049_idx (indice esportato), /tmp/claude-0/s/503663808920/scratchpad/rev1049_head (HEAD esportato), script in /tmp/claude-0/s/503663808920/scratchpad/rev1049_script/mut.py e /tmp/claude-0/s/503663808920/scratchpad/rev1049_script/sonda.py

## §5 DELTA TEST DEL MOTORE

- `gas.py` non toccato; la suite del kernel non usa il server voce.
- `tests/test_unit_voice_server.py`: 4 test nuovi del buongiorno, uno aggiornato.
- voice_server + cassetta + voice_contesto: 571 passed su 09306444, 572 passed sull'head 8296f193 (`572 passed in 325.90s`).
- Nessun FAIL.

## §6 STATO CI

Run del branch `claude/voce-buongiorno-basse` alla scrittura (`gh api …/actions/runs?branch=claude/voce-buongiorno-basse`):

```
50385779181 verifica-bot 8296f193 completed skipped
50385736624 CI 8296f193 in_progress null
```

Mappatura commit→run:
- 8296f193 (head del push): run CI 50385736624, in corso alla scrittura dell'handoff; verifica-bot 50385779181 skipped (etichetta `verifica` non ancora messa).
- 98696c5c, 09306444, 39b3bb25: nessuna run su questo SHA (pushati insieme all'head; il loro albero è compreso in quello di 8296f193).
- Commit di fine-task (questo handoff): run non ancora disponibile alla scrittura dell'handoff.

## §7 RISERVE APERTE

- R-1049-1 BASSA: la finestra della sottrazione è provata solo agli estremi (30 ore fa, fra 1 ora); sopravvivono i mutanti «finestra di 2 ore» e «ore*60». Serve un annunciato con fine 23 ore fa.
- R-1049-2 COSMETICA: mutante del margine di 120 s, `max(0, …)` senza test, `_ore()` intero contro il float di `resoconto`, riga vuota in più in fondo al file di test.
- R-1048-3 COSMETICA (dal verdetto #1048).
- R-1047-3 e R-1047-4 COSMETICHE (dalla #520).
- Ramo «un solo MP3» senza test.

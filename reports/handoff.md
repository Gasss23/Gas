# HANDOFF — Dossier di fine sessione

**Sessione:** 2026-12-22, ripresa il 2026-12-26 e il 2026-12-29. FETTA DI SICUREZZA: ingresso di `claude -p` reso inerte (sotto-chat latenza voce di M1, ramo `claude/cli-ingresso-inerte`).

---

## §0 DECISIONI UMANE RICHIESTE

1. **Fetta di sicurezza.** Il secondo passaggio di M1 su 6213e2a3 è BOCCIATO, con S-1 ALTA (https://github.com/Gasss23/Gas/pull/548#issuecomment-8082528532). La correzione è in 0c939adf. Il 29-12 ho rimergiato main e corretto il rosso di handoff-check. M1 rifà il secondo passaggio e, se è OK, mergia lui.
2. La #545 è già su main (cb8b424f). Questo ramo l'ha rimergiata.

---

## §1 SCOPE & ESITO FETTE

- Verifica esterna sulla #545: ha trovato un comportamento PREESISTENTE di `claude -p`. Una «@» a inizio parola nel testo su stdin viene trattata come un riferimento, anche quando il testo viene da terzi (risultati degli strumenti). Confermato con la CLI vera, sia nel testo scritto sia a voce. Il file di sistema non viene espanso.
- Correzione: «@» a inizio parola → «＠» in tutto il testo su stdin; nelle uscite «＠» → «@».
- Prove con la CLI vera: 16 su 16 senza fuga dopo la correzione; la copia di un file con `@property` resta giusta.
- Dopo il secondo passaggio di M1:
  - rimergiato main, che ora contiene la #545, tenendo tutti e due i gruppi di test;
  - S-2: 3 test della strada voce (`_blocco_sistema`, a freddo, col pronto, ripresa a freddo) con «@» nel sistema e in un risultato di strumento;
  - S-1: limite dichiarato (ogni «＠» in uscita torna «@»);
  - S-3: casi a capo, tab, 。、？, virgolette, NBSP;
  - S-4: versioni della CLI nel commento;
  - frase del file di sistema riscritta senza «@».
- 26-12, dopo il BOCCIATO del secondo passaggio su 6213e2a3:
  - S-1 ALTA riprodotta con la CLI 2.1.358 e un'API finta: una «@» seguita da U+001C-U+001F o U+0085 veniva espansa;
  - correzione: `(?<![A-Za-z0-9])@`, senza controllo su cosa segue;
  - 211 casi con la CLI vera, 0 fughe; sonda `reports/sonde_ingresso_cli.py` con 88 casi e 0 fughe;
  - S-2: oracolo senza regex su 0x0000-0x30FF e test del ripiego senza `--input-format`.

---

## §2 GIT DIFF --STAT (sessione)

`git diff --stat` contro `origin/main` (che ora contiene la #545 e la #546); per `reports/handoff.md` i conteggi sono «n/d», perché il file cambia nel commit che lo contiene.

```
 .claude/agents/memoria_revisore.md |  11 ++
 brains/claude_cli.py               |  51 +++++-
 reports/bacheca.md                 |   1 +
 reports/diff_sessione.md           |  22 +--
 reports/handoff.md                 | n/d
 reports/sonde_ingresso_cli.py      |  97 ++++++++++
 reports/stato_progetto.md          |   1 +
 reports/ultimo_report.md           |  77 ++++----
 tests/test_unit_claude_cli.py      | 166 +++++++++++++++++
```

---

## §3 GIT LOG --ONELINE (sessione)

`git log --oneline` dalla base, più il commit che contiene questo handoff.

```
(questo commit) docs(report): verdetto di seguito #1090-L riemesso con le citazioni (handoff-check)
b9eada74 Merge origin/main in claude/cli-ingresso-inerte (29-12)
0c939adf fix(cervello): «@» inerte anche coi caratteri di controllo (S-1 del secondo passaggio)
6213e2a3 Merge origin/main in claude/cli-ingresso-inerte (conflitti solo in report e memorie, risolti da M1)
756f2d52 Merge origin/main (#545, #546) in claude/cli-ingresso-inerte, richieste del secondo passaggio
9e458e06 docs(report): riserve della verifica esterna (#548)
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


Review #1086-L (dopo il merge di main e le richieste del secondo passaggio), primo giro:

## VERDETTO: APPROVATO CON RISERVE

Le citazioni si riferiscono al worktree /tmp/claude-0/s/587668410355/scratchpad/wt3, dentro il merge staged di origin/main in `claude/cli-ingresso-inerte`.

**Elementi del diff esaminati**

1. `brains/claude_cli.py:147`: il regex `(?<!\w)@(?=\S)` trasforma in «＠» ogni «@» che non segue una lettera o una cifra.
   - Rischio: in Python `\w` copre anche lettere non latine (Unicode), mentre la CLI potrebbe considerare inizio parola anche ciò che segue un carattere non latino. In quel caso un testo come «日@/etc/passwd» passerebbe.
   - Verifica: ho lanciato sonde reali su Claude Code 2.1.355 installato qui, con un file che contiene una parola segreta. Con «日@seg.txt», «é@seg.txt» e «_@seg.txt» la CLI non legge il file (risposta «NIENTE»). Con « @seg.txt», cioè dopo uno spazio, lo legge (risposta «ZEBRA42»).
   - Ho controllato anche i casi U+200B, U+3000, U+2028 e «[@»: diventano tutti «＠».
   - Esito: ok.
2. `brains/claude_cli.py:195`: `_blocco_sistema` passa da `_senza_codice` e quindi da `_inerte`. A voce l'ingresso è `_blocco_sistema(base) + _trascrizione` (`brains/claude_cli.py:816-818`) e diventa la riga stream-json in `brains/claude_cli.py:975`.
   - Il processo pronto e la ripresa a freddo riusano la stessa variabile `stdin`. Anche il ripiego su `--input-format` ricostruisce l'ingresso con `_trascrizione`, quindi resta inerte.
   - Rischio: una strada della #545 rimasta fuori dal filtro dopo il merge.
   - Esito: ok.
3. `brains/claude_cli.py:179`: `_attributo` sostituisce con «_» anche la «@» negli attributi id e nome dei blocchi. Rischio: un id o un nome scelto da terzi che apre un riferimento. Esito: ok.
4. `brains/claude_cli.py:154`: `_di_nuovo_chiocciola` riporta «＠» a «@», anche dentro dizionari annidati e nelle chiavi. Si applica agli anticipi (`brains/claude_cli.py:478`), al testo finale e agli argomenti (`brains/claude_cli.py:1011`).
   - Il limite S-1 è dichiarato nella docstring: torna «@» anche una «＠» che c'era già nel dato.
   - In teoria due chiavi «＠k» e «@k» possono fondersi in una, ma l'effetto è trascurabile e non tocca la sicurezza.
   - Esito: ok.
5. `brains/claude_cli.py:122`: la frase riformulata in `_ISTRUZIONI_FORMATO` usa «＠» al posto di «@». Ho verificato che né `_ISTRUZIONI_FORMATO` né `_ISTRUZIONI_SISTEMA_IN_INGRESSO` contengono più una «@» a inizio parola. Esito: ok.
6. `tests/test_unit_claude_cli.py:820`: risoluzione del conflitto.
   - Ho confrontato i nomi dei test con `git show origin/main:tests/test_unit_claude_cli.py`: ci sono tutti quelli di main più 8 nuovi.
   - Il diff contro main non ha nessuna riga tolta, e non restano marcatori di conflitto nei due file.
   - `brains/claude_cli.py` differisce da main solo per i pezzi dell'ingresso inerte (+49/−8).
   - Rilanciato: 129 passed.
   - Esito: ok.
7. `tests/test_unit_claude_cli.py:1272`: S-2, cioè il test della strada voce a freddo e col processo pronto.
   - Ho verificato che il secondo processo è davvero quello pronto (stesso pid) e che né il messaggio né il file di sistema contengono «@» aperte.
   - Riserva cosmetica: l'assert `json.loads(json.dumps(letto["msg"])) == letto["msg"]` (`tests/test_unit_claude_cli.py:1282`) è sempre vero e non controlla niente.
8. `tests/test_unit_claude_cli.py:1286`: test della ripresa a freddo. Verifica che il turno riesce («ciao») e che i due ingressi registrati sono inerti. Riserva bassa: non verifica che il secondo ingresso venga dal nuovo processo a freddo (pid diverso dal pronto). Oggi è vero per come è fatto il finto, ma il test non lo fissa.

**Finding**

- **R-1086L-1 (COSMETICA)**: l'assert tautologico in `tests/test_unit_claude_cli.py:1282`. Va tolto oppure sostituito con un controllo reale.
- **R-1086L-2 (BASSA)**: `tests/test_unit_claude_cli.py:1286` non verifica il pid del processo di ripresa. Basta aggiungere che il pid del secondo ingresso è diverso da quello del processo pronto morto.

**Altro verificato con una sonda reale**: una «@» dentro `--system-prompt-file` non viene risolta dalla CLI 2.1.355 (risposta «NIENTE»). Quindi il system prompt di Gas fuori dalla voce, e quello del ripiego, possono restare senza filtro.

**Cosa NON ho verificato**
- Il comportamento della CLI su versioni diverse dalla 2.1.355 e sul Mac: qui c'è solo la CLI del cloud.
- La CLI vera in modalità `--input-format stream-json`: le sonde le ho fatte con l'ingresso di testo. Con stream-json ho usato solo il `claude` finto dei test.
- Il caso in cui un anticipo arrivi con «＠» scritto come escape `\uff20` e spezzato tra due pezzi del flusso: dipende da `_stringa_parziale`, che non ho letto.
- I file di main non legati alla #548 (`clients/voice/ascolto.py`, `tests/test_unit_voce_ascolto.py`, i report): arrivano dal merge e non li ho rivisti.

**Memoria**: ho aggiunto la riga #1086-L e una lezione (sui caratteri non latini prima della «@») in /tmp/claude-0/s/587668410355/scratchpad/wt3/.claude/agents/memoria_revisore.md. Non ho committato niente. Lo script di commit della memoria non ha creato commit, presumo per il merge in corso: HEAD resta 9e458e06. Il file ora risulta modificato ma non staged (`MM`), quindi va aggiunto all'indice prima di chiudere il merge.

Review #1086-L, conferma dopo le correzioni:

## VERDETTO: APPROVATO
Le citazioni si riferiscono al worktree /tmp/claude-0/s/587668410355/scratchpad/wt3 (PR #548, merge staged di origin/main). Le due riserve del giro precedente sono chiuse.

**Elementi esaminati**

1. `tests/test_unit_claude_cli.py:1278`: il test a freddo e col processo pronto non ha più l'assert sempre vero.
   - Resta il controllo sostanziale: il secondo ingresso viene dal processo pronto (stesso pid) e `_nessun_riferimento` passa su messaggio e file di sistema.
   - Esito: ok, R-1086L-1 chiusa.
2. `tests/test_unit_claude_cli.py:1293`: il test della ripresa a freddo ora verifica che il secondo ingresso registrato viene da un processo diverso da quello pronto morto.
   - `tests/test_unit_claude_cli.py:1294` aggiunge che il processo pronto è uscito con codice 1, cioè è morto davvero.
   - Rischio: un test che passa anche senza ripresa a freddo. Escluso: senza ripresa il registro avrebbe una sola riga, oppure il pid del pronto.
   - Esito: ok, R-1086L-2 chiusa.
3. `brains/claude_cli.py:195`: rispetto al giro precedente il codice del motore non è cambiato, e la strada voce resta coperta (`_blocco_sistema` → `_senza_codice` → `_inerte`). Esito: ok.

Ho rilanciato `tests/test_unit_claude_cli.py`: 129 passed.

**Cosa NON ho verificato**
- La CLI vera con `--input-format stream-json` e le versioni diverse dalla 2.1.355: vale quanto detto nel giro precedente.
- Il motivo per cui il processo pronto esce proprio con 1: dipende dal `claude` finto (`sys.exit(1)`), non dalla CLI vera.

**Memoria**: ho aggiunto la riga di chiusura #1086-L in /tmp/claude-0/s/587668410355/scratchpad/wt3/.claude/agents/memoria_revisore.md e l'ho messa in staging con `git add`. Non ho committato niente.


Review #1090-L (26-12, correzione di S-1 dopo il BOCCIATO del secondo passaggio), primo giro:

## VERDETTO: APPROVATO CON RISERVE

Review #1090-L sulla PR #548 (fetta di sicurezza), ramo `claude/cli-ingresso-inerte`. Diff staged: 3 file, +154/−10. Lo sha256 del diff, misurato prima della riga di memoria, è `38cd1875ce2c…`. `git diff --check` non segnala nulla. Ho letto CLAUDE.md, `reports/stato_progetto.md` e la mia memoria.

**Elementi del diff esaminati**

1. `brains/claude_cli.py:149` — la nuova regex `(?<![A-Za-z0-9])@` trasforma in «＠» ogni «@» che non segue una lettera o cifra ASCII, qualunque carattere venga dopo.
   - Rischio esaminato: una «@» resta aperta per colpa delle classi `\w`/`\s` di Python, diverse da quelle della CLI.
   - Prove fatte:
     - Ho rilanciato la tua sonda: il controllo grezzo dà fuga in tutte e due le modalità, gli 88 casi danno 0 fughe.
     - Ho scritto una sonda mia che usa i flag veri di `comando()`, la trascrizione vera e la riga stream-json vera (`ensure_ascii=False`), contro la CLI 2.1.358 e un'API finta. Casi provati, sia a testo sia in stream-json: «@» seguita da \x1c, «@» seguita da \x85, `café@`, `mario@`, U+2028, «(@~», tab. Risultato: 0 fughe, e il testo grezzo invece fuga.
     - Le email (`mario@…`) passano intatte e la CLI non le apre.
   - Esito: ok.
2. `brains/claude_cli.py:171` e `brains/claude_cli.py:212` — `_senza_codice` → `_inerte` è l'unica strada verso stdin. La usano `_trascrizione` e `_blocco_sistema` (`brains/claude_cli.py:196`).
   - Rischio esaminato: una strada che arriva su stdin senza passare dal filtro.
   - Verifica: a freddo, il processo pronto e la ripresa a freddo riusano la stessa variabile `stdin`, preparata in `brains/claude_cli.py:818`. Il ripiego senza `--input-format` la ricostruisce con `_trascrizione` (`brains/claude_cli.py:854`). Gli attributi id e nome passano da `_attributo` (`brains/claude_cli.py:179`), che sostituisce anche la «@». La riga finale fissa non contiene «@».
   - Esito: ok.
3. `brains/claude_cli.py:156` — `_di_nuovo_chiocciola` riporta «＠» a «@» nelle risposte e negli argomenti.
   - Rischio esaminato: ora le conversioni sono di più (`café@`, `a_@`, una «@» da sola), quindi il modello può ricopiare «＠» più spesso.
   - Verifica: nelle risposte e negli argomenti torna «@», e al turno dopo `_inerte` la rende di nuovo inerte. Nessun effetto sulla sicurezza.
   - Esito: ok.
4. `tests/test_unit_claude_cli.py:1271` (insieme all'oracolo `_rif_aperto` poco sopra e al test del ripiego `tests/test_unit_claude_cli.py:1325`) — controlla ogni carattere da 0x0000 a 0x30FF, prima e dopo la «@».
   - Rischio esaminato: test che non distinguono la regex giusta da una quasi uguale.
   - Verifica: ho provato 5 regex alternative al posto di quella giusta (la vecchia, il suggerimento di M1, `[A-Za-z0-9_]`, `[^\W_]`, `(?<!\w)@`). Tutte fanno fallire i test.
   - Esito: ok, salvo R-1090L-1.
5. `reports/sonde_ingresso_cli.py:52` — la sonda rilanciabile.
   - Rischio esaminato: la sonda prova una strada diversa da quella di produzione.
   - Verifica: usa flag ridotti e `json.dumps` con `ensure_ascii=True`. La mia sonda coi flag veri dà lo stesso risultato.
   - Esito: riserva R-1090L-2.

**Riserve**

- **R-1090L-1 BASSA**: l'oracolo `_rif_aperto` non usa la regex del codice, quindi S-2 è chiusa nella forma. Però applica la stessa regola che il codice dichiara: verifica la specifica, non quello che fa la CLI. La prova vera resta la sonda, che non gira in CI. Va dichiarato in `reports/stato_progetto.md`.
- **R-1090L-2 COSMETICA**:
  - `reports/sonde_ingresso_cli.py:19` importa `string` senza usarlo.
  - La sonda usa flag ridotti e `ensure_ascii=True` invece di `comando()` e `_messaggio_stream`. Conviene allinearla al codice di produzione.

**Rischi esclusi**

- Non ho rifatto la scansione completa `--tutti` (circa 3000 lanci della CLI). Ho coperto i caratteri della S-1 e quelli di confine con la tua sonda e con la mia.
- Non ho controllato le versioni della CLI diverse dalla 2.1.358, quella del Mac compresa.
- Non ho rilanciato `tests/test_unit_kernel.py`: il diff non tocca il kernel, e i 1445 test verdi sono una tua dichiarazione.
- Il file di sistema (`--system-prompt-file`) non fa parte di questo diff e non l'ho riesaminato.

La riga #1090-L e due lezioni sono in coda a `/tmp/claude-0/s/587668410355/scratchpad/wt3/.claude/agents/memoria_revisore.md`, che ho aggiunto all'indice con `git add`. Non ho committato. La mia sonda è in `/tmp/claude-0/s/587668410355/scratchpad/miasonda/s.py`.

Review #1090-L, seguito dopo la correzione di R-1090L-2 (riemesso il 29-12 dallo stesso revisore sul codice invariato, con le citazioni chieste dal gate handoff-check; il testo del 26-12 citava una sola riga di codice):

## VERDETTO: APPROVATO CON RISERVE

Riemesso il verdetto di seguito #1090-L sulla PR #548. HEAD attuale del worktree wt3: b9eada74, il merge di main sopra 0c939adf. Tra 0c939adf e HEAD non cambia nulla in `brains/claude_cli.py`, `tests/test_unit_claude_cli.py` e `reports/sonde_ingresso_cli.py` (`git diff --stat` vuoto). I 140 test della CLI passano ancora. Ho ricontrollato i numeri di riga sul file attuale.

**Elementi del diff esaminati**

1. `brains/claude_cli.py:149` — il filtro `(?<![A-Za-z0-9])@` trasforma in «＠» ogni «@» che non segue una lettera o cifra ASCII.
   - Rischio esaminato: una «@» aperta arriva alla CLI.
   - Verifica: il filtro è uguale a quello già approvato. Tutto quello che va su stdin passa da `_senza_codice` → `_inerte` (`brains/claude_cli.py:171`). Lo fanno l'ingresso preparato in `brains/claude_cli.py:818` e il ripiego senza `--input-format`, che lo ricostruisce in `brains/claude_cli.py:854`.
   - Esito: ok.
2. `tests/test_unit_claude_cli.py:1264` — l'oracolo `_rif_aperto` non usa espressioni regolari. Lo applica `tests/test_unit_claude_cli.py:1271` a ogni carattere da 0x0000 a 0x30FF, prima e dopo la «@».
   - Rischio esaminato: l'oracolo copia il codice e quindi non prova niente.
   - Verifica: è indipendente dalla regex del codice. Le 5 regex «quasi uguali» provate al posto di quella giusta fanno tutte fallire i test.
   - Esito: riserva R-1090L-1.
3. `tests/test_unit_claude_cli.py:1325` — il test del ripiego senza `--input-format`.
   - Rischio esaminato: nella seconda chiamata, a testo, passa una «@» aperta seguita da \x85, \x1c o U+2028.
   - Verifica: controlla lo stdin di tutte e due le chiamate e che nella seconda manchi `--input-format`.
   - Esito: ok.
4. `reports/sonde_ingresso_cli.py:53` — in stream-json la sonda manda la riga vera del codice, `_messaggio_stream`. Gli import inutili sono stati tolti.
   - Verifica: l'ho rilanciata io prima del merge di main. Il testo grezzo esce in tutte e due le modalità (fuga), e gli 88 casi danno 0 fughe.
   - Esito: ok.

**Riserve aperte**

- **R-1090L-1 BASSA**: l'oracolo dei test ripete la regola del codice, non il comportamento della CLI. La prova vera è la sonda, che in CI non gira. Va dichiarata in `reports/stato_progetto.md`.
- **Resto di R-1090L-2 COSMETICA**: la sonda lancia ancora la CLI con meno opzioni di quelle di `comando()`. Mancano `--json-schema`, `--strict-mcp-config`, `--disable-slash-commands` e `--system-prompt-file`. La mia sonda con le opzioni vere aveva dato 0 fughe.

**Non verificato**

- Non ho rilanciato la sonda dopo il merge: il codice che controlla è identico.
- Non ho provato versioni della CLI diverse dalla 2.1.358, compresa quella del Mac.
- Non ho rifatto la scansione completa `--tutti` (circa 3000 lanci).

Nessun file toccato in questo giro e niente commit.


Review #1130-L (29-12, merge di main nell'head 0c939adf):

## VERDETTO: APPROVATO

Giro #1130-L, PR #548 (fetta di sicurezza): merge in corso di origin/main nell'head 0c939adf, nel worktree /tmp/claude-0/s/587668410355/scratchpad/wt3. Prima di aggiungere la mia riga di memoria, lo SHA-256 del diff staged era 200fa8cc…

**1. Le modifiche di main ai due file non vanno perse**
- `git diff <merge-base> origin/main` (merge-base ea95cc08) è vuoto per `brains/claude_cli.py` e `tests/test_unit_claude_cli.py`: dall'ultimo merge main non ha toccato i due file, quindi non c'è niente che si possa perdere.
- Sui due file l'indice è uguale a HEAD: 0 righe di differenza, cioè il codice già revisionato in #1090-L.
- `git diff origin/main -- brains/ tests/ modules/ gas.py` contiene solo `brains/claude_cli.py` (+51/−8) e `tests/test_unit_claude_cli.py` (+166).
- Gli altri file di codice staged (gas.py, modules/gabbia, proxy, crm, i test di main) arrivano da main e non differiscono da origin/main.
- `git ls-files -u` è vuoto e `git diff --cached --check` è pulito.

**2. Ogni strada verso lo stdin della CLI passa ancora da `_senza_codice` → `_inerte`**
- `brains/claude_cli.py:149`: la regex `_RIFERIMENTO_CLI = (?<![A-Za-z0-9])@` rende inerte ogni «@» non preceduta da una lettera o cifra ASCII. Rischio esaminato: caratteri di controllo e spazi Unicode dopo la «@» (U+001C-U+001F, U+0085), che l'S-1 aveva trovato. Il lookbehind non guarda cosa segue la «@», quindi questi caratteri non possono aggirarla. Esito: ok.
- `brains/claude_cli.py:171`: `_senza_codice` chiama `_inerte` dopo aver tolto il codice. Chi la usa:
  - `brains/claude_cli.py:197`: il blocco di sistema della voce;
  - `brains/claude_cli.py:223`: i messaggi dell'utente;
  - `brains/claude_cli.py:232`: le risposte del modello, compresi gli argomenti delle chiamate serializzati in JSON;
  - `brains/claude_cli.py:236`: i risultati degli strumenti.
  - Gli attributi id e nome passano da `_attributo`, che ora cambia anche la «@» in «_».
  - Il ripiego della voce (righe 850-858) rifà `_trascrizione`, e `_messaggio_stream` incapsula testo già inerte.
  - Esito: ok, nessun bypass.
- `brains/claude_cli.py:1015` e `brains/claude_cli.py:480`: `_di_nuovo_chiocciola` vale solo in uscita (risposta e argomenti). Rischio esaminato: che riapra un riferimento. Non può: al turno dopo la trascrizione lo rende di nuovo inerte. Esito: ok.
- `tests/test_unit_claude_cli.py:1264`: l'oracolo `_rif_aperto` è scritto senza usare la regex del codice. `tests/test_unit_claude_cli.py:1271` lo prova su tutti i caratteri da U+0000 a U+30FF, sia prima sia dopo la «@». Rischio esaminato: un oracolo che ricopia la regex e quindi non prova niente. Non è così. Esito: ok.
- `tests/test_unit_claude_cli.py:820`: ci sono i casi U+0085 e U+001C-U+001F del secondo passaggio. Esito: ok.

**3. Test**: `pytest -q tests/test_unit_claude_cli.py` dà 140 passed, uguale al tuo numero.

**Finding**: nessuno.

**Cosa non ho verificato**
- Non ho rilanciato la suite del kernel (tu dichiari 1453 PASS): il codice di main è fuso senza modifiche ed è già verde su main.
- Non ho controllato sulla CLI vera se la «@» viene espansa nel file del system prompt. Quel file non passa da stdin, è fuori dal perimetro della #548 e non si può riprodurre qui senza la CLI.

Ho aggiunto la riga #1130-L in coda a /tmp/claude-0/s/587668410355/scratchpad/wt3/.claude/agents/memoria_revisore.md e fatto `git add`, senza committare. Dopo l'aggiunta lo SHA del diff staged cambia: va ricalcolato prima di `segna_review_ok.sh`.

---

## §5 DELTA TEST DEL MOTORE

- `tests/test_unit_claude_cli.py`: da 77 a 89 passed (12 nuovi); dopo il merge di main (che porta i test della #545) e i test del secondo passaggio: 129 passed; dopo la correzione di S-1 (26-12): 140 passed.
- Dopo il merge di main del 29-12: `tests/test_unit_claude_cli.py` 140 passed; `python tests/test_unit_kernel.py` 1453 PASS, 0 FAIL (main ha aggiunto test). Con `tests/test_unit_crm.py`: 342 passed (conteggio della verifica esterna, V-3).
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

- Secondo passaggio di M1 (APPROVATO CON RISERVE): S-1 BASSA, dichiarata come limite; S-2 (conflitti e test della strada voce), fatta; S-3/S-4 COSMETICHE, fatte.
- Nessuna riserva aperta del revisore: R-1080L-1 MEDIA è chiusa in #1083-L; R-1086L-1 COSMETICA e R-1086L-2 BASSA (test) corrette nello stesso giro.
- Secondo passaggio su 6213e2a3: S-1 ALTA, corretta; S-2 BASSA, fatta (R-1090L-1: l'oracolo verifica la regola dichiarata, la prova sulla CLI è la sonda, che non gira in CI); S-3 COSMETICA, limite dichiarato. Resto di R-1090L-2 COSMETICA: la sonda lancia la CLI con meno opzioni di `comando()` (la sonda del revisore con le opzioni vere: 0 fughe).
- Bot su 0c939adf (verifica-bot failure, BOCCIATO):
  - V-1 ALTA: handoff-check rosso, perché l'ultimo verdetto del §4 citava una sola riga di codice del diff. Chiusa: ora l'ultimo blocco è il #1130-L, con più citazioni.
  - V-2 BASSA: righe incoerenti in `reports/stato_progetto.md` (PR aperte vecchie, doppione della #545). Chiusa al merge di main.
- Limite: prove fatte solo con le CLI del cloud (2.1.354, 2.1.355, 2.1.358), non con quella del Mac.

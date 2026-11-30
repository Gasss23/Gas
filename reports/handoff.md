# HANDOFF — Dossier di fine sessione

**Sessione:** 2026-11-30 — Bot di verifica: il codice tra backtick in un finding BASSO non è una gravità (via stretta, PR #429; sotto-chat di M1, lavoro «fantasma»: niente merge)

---

## §0 DECISIONI UMANE RICHIESTE

1. Merge della PR #429 (https://github.com/Gasss23/Gas/pull/429) OPPURE della PR alternativa #424 (https://github.com/Gasss23/Gas/pull/424): toccano le stesse righe di `scripts/bot_esito.py`, se ne mergia una sola. La #429 è la via stretta scelta da M1 (non chiude i falsi rossi veri #411 e #394); la #424 li chiude (pro e contro in `reports/stato_progetto.md`). Macchina del bot: check `verifica-bot` neutral, decide l'operatore (CLAUDE.md §10).

---

## §1 SCOPE & ESITO FETTE

- **A — via stretta: codice tra backtick nei finding minori**: `FATTA` — 1fa537a5, 4047cbda, d96d1bbd, 7868f734; revisore #890-BOT → #891-BOT → #892-BOT → #893-BOT APPROVATO.
- **#411 (e6d30207)**: `SALTATA — limite dichiarato della via stretta: il bot usava virgolette dritte, non esentate (#342); fissato da un test`.
- **#394 (73dbff1b)**: `SALTATA — resta aperto per decisione di M1 (decide l'operatore fra #429 e #424); fissato da un test`.
- **B — alternativa «gravità dall'etichetta»**: `DEFERITA — PR #424, altro ramo`.
- **C — macchina dei merge delle richieste in MACCHINA_BOT**: `DEFERITA — PR #428, altro ramo`.

---

## §2 GIT DIFF --STAT (sessione)

```
 .claude/agents/memoria_revisore.md                |   7 ++++
 reports/bacheca.md                                |   1 +
 reports/diff_sessione.md                          |  20 +++++------
 reports/handoff.md                                | n/d
 reports/stato_progetto.md                         |   8 ++++-
 reports/ultimo_report.md                          |  29 ++++++++--------
 scripts/bot_esito.py                              |  79 +++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++------
 tests/dati_verifica_bot/verdetto_394_73dbff1b.txt |  31 +++++++++++++++++++++++++++++++
 tests/dati_verifica_bot/verdetto_411_e6d30207.txt |  32 ++++++++++++++++++++++++++++++++
 tests/test_unit_verifica_bot.py                   | 158 ++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++
```

NB: regola «n/d» — il conteggio di `reports/handoff.md` non è misurabile mentre lo si scrive; tolta la riga di totale.

## §3 GIT LOG --ONELINE (sessione)

```
ac84b3da docs(fine-task): report e handoff — via stretta del classificatore del bot (PR #429)
7868f734 fix(bot): chiusa R-892-1 della via stretta (backtick che il Markdown accoppia diversamente)
bbf60ee7 chore(revisore): memoria review #893 — APPROVATO
d96d1bbd fix(bot): chiuse R-891-1/2 della via stretta (backtick di fila, id dentro il codice)
3d7d46bd chore(revisore): memoria review #892 — APPROVATO CON RISERVE
4047cbda fix(bot): chiuse R-890-1/2/3 della via stretta (backtick accoppiati come nel Markdown)
b0454ef1 chore(revisore): memoria review #891 — APPROVATO CON RISERVE
1fa537a5 fix(bot): codice tra backtick nei finding minori non è una gravità (via stretta)
e3b776d6 chore(revisore): memoria review #890 — APPROVATO CON RISERVE
```

NB: il commit di fine-task che contiene questo file non compare in questo log, per costruzione.

## §4 VERDETTO DEL REVISORE (per commit motore)

### Commit 1fa537a5 — review #890-BOT (verdetto integrale)

## VERDETTO: APPROVATO CON RISERVE

Ho revisionato il diff staged sul ramo claude/bot-codice-citato (via stretta per il falso rosso #411). L'hash del gate è b0432faf…, ricalcolato con scripts/hash_diff_staged.sh, e dopo il commit della memoria è rimasto lo stesso. Letture obbligatorie fatte: CLAUDE.md (sezioni 5, 8, 9 e 10), reports/stato_progetto.md, la memoria del revisore, comprese #888-BOT e #889-BOT lette dal ramo claude/bot-gravita-etichetta.

**Le tre richieste di M1**
- **(1) solo il testo fra backtick, solo nei finding BASSA o COSMETICA:** rispettata nel caso normale, ma non sempre. In due forme viene esentato anche testo che sta fuori dai backtick (R-890-1 e R-890-2 qui sotto). Le virgolette dritte e alte non sono esentate, come da scelta #342.
- **Caso #411:** il testo vero usa virgolette dritte, `(assert "riserve ALTA/MEDIA" not in f)`, senza backtick. Quindi resta un limite e non si chiude, come dichiarato.
- **(2) zero regressioni:** nel diff dei test non c'è nessuna riga tolta. Su main passano 632 test, sulla copia dell'indice 683 (632 + 51 nuovi).
- **(3) #394 resta aperto:** sì, il test lo fissa.

**Elementi del diff esaminati**
- `scripts/bot_esito.py:201` — `_CODICE_CITATO` toglie il codice tra backtick. Rischio esaminato: un backtick sbagliato viene scartato e il suo backtick di chiusura si accoppia col successivo. Esito: **riserva R-890-1**.
- `scripts/bot_esito.py:216` — `_senza_codice_nei_minori` lavora riga per riga e applica l'esenzione solo dopo l'etichetta. Rischio esaminato: il taglio della riga fa accoppiare male i backtick (lezione R-889-1). L'etichetta non può contenere backtick, quindi l'accoppiamento è quello della riga intera. Esito: ok. Esiste però **R-890-2**: un secondo id scritto fuori dal backtick non ferma l'esenzione.
- `scripts/bot_esito.py:196` — `_ETICHETTA_MINORE` ha un solo quantificatore. Rischio esaminato: tempo quadratico (lezione R-888-2). Misurato lineare: 200.000 caratteri in meno di 5 ms, prefisso lungo 2,9 ms. Esito: ok.
- `scripts/bot_esito.py:204` — `_id_minori` tiene solo gli id che nel campo hanno una sola gravità, BASSA o COSMETICA. Rischio esaminato: id misti, invisibili, voci che non sono dizionari (arrivano qui già scartati). Esito: ok.
- `scripts/bot_esito.py:320` — la regola delle parentesi (R-159-3) resta sulla sezione non toccata. Rischio esaminato: l'invarianza dichiarata non è protetta da nessun test. Esito: **riserva R-890-3**.
- `scripts/bot_esito.py:523` — `decidi` passa gli id minori ai due passaggi, sul testo pulito e sul testo grezzo. Rischio esaminato: un invisibile nell'etichetta. Il passaggio sul grezzo ricade sulle regole di prima: «V-1 (BAS<U+200B>SA) — `MEDIA`» resta COMMENT. Esito: ok.
- `tests/test_unit_verifica_bot.py:1586` — test di #411 col testo vero e con i backtick. `tests/dati_verifica_bot/verdetto_411_e6d30207.txt:18` — la fixture è identica al corpus e alla PR #424. Esito: ok.

**Riserve**
1. **R-890-1 BASSA, verso non sicuro (stessa famiglia di R-889-1).** Il codice scarta un tratto tra backtick che contiene un id, o che supera 80 caratteri. Poi riparte dal backtick di chiusura di quel tratto e lo accoppia col successivo, così il testo fuori dal codice viene trattato come codice. Due esempi provati, con il campo V-1 BASSA:
   - «V-1 (BASSA) — come `V-2`, il ramo resta MEDIA: vedi `f`»
   - «V-1 (BASSA) — il test `<85 caratteri>` è MEDIA: vedi `f`»

   Entrambi danno APPROVE allo staged e COMMENT su main. Va contro la richiesta di M1 «solo il testo fra backtick» e contro il modo in cui il Markdown accoppia i backtick. Nel corpus il caso non compare: 0 righe su 871.
2. **R-890-2 BASSA, verso non sicuro.** La forma R-888-1 non è coperta: vale solo se l'id sta dentro il backtick, non se sta fuori. Con V-2 assente dal campo danno APPROVE allo staged e COMMENT su main:
   - «x; V-2 — `MEDIA`»
   - «x; V-2: `grave` rompe main»
   - «x; V-2 (`MEDIA`) rompe main»

   Nell'ultima la regola delle parentesi non vede la gravità perché sta tra backtick.
3. **R-890-3 BASSA.** Il mutante «anche le parentesi» non è equivalente. Su «V-1 (BASSA) — x; V-2 `(MEDIA)` rompe main» lo staged dà COMMENT e il mutante APPROVE, con 683 test verdi. Manca il test che protegge l'invarianza della regola delle parentesi.
4. **Note cosmetiche, in una riga.** Il test «V-1 (BAS<U+200B>SA) — `x` grave» blocca per la parola «grave» fuori dal backtick, non per l'invisibile: serve la forma «— `MEDIA`». Il commento a `scripts/bot_esito.py:191` dice che escludere l'id fa vedere «`V-2 (MEDIA)`» alla regola delle parentesi, ma quella regola lo vede comunque.

**Correzione provata su una copia, consigliata in questa PR prima di passarla all'operatore**
- Accoppiare ogni tratto con `` `([^`\r\n]+)` `` e decidere l'esenzione nella funzione di sostituzione: si esenta solo un tratto di al massimo 80 caratteri, senza id dentro, che finisce prima del primo id fuori dal codice.
- Risultato: 683 test verdi; tutti i casi di R-890-1 e R-890-2 tornano COMMENT; «il test `riserve ALTA/MEDIA` lo fissa» resta APPROVE; sui 401 verdetti veri 0 esiti cambiati.
- Con questa correzione il mutante di R-890-3 diventa equivalente su quella forma. Il test va aggiunto comunque.

**Prove rifatte da me**
- 683 test verdi sulla copia dell'indice, 632 su main.
- `confronto.py` sui 401 verdetti veri: 0 esiti cambiati. Il file `scripts/bot_esito.py` nel working tree coincide con l'indice; le uniche modifiche non staged sono `reports/diff_sessione.md` e `reports/ultimo_report.md`.
- Le due fixture sono identiche byte per byte al corpus e alla #424.
- Il mutante «anche a capo» è davvero equivalente: la riga è già divisa prima della sostituzione.

**Cosa non ho verificato:** il comportamento nel workflow vero di GitHub (check `verifica-bot`), perché qui non è riproducibile. La PR tocca la macchina del bot, quindi il check sarà neutral e il merge lo decide l'operatore. Non ho rifatto gli altri 12 mutanti dell'agente: li ho solo letti, e ho eseguito soltanto quello delle parentesi.

**Wall of Shame:** niente slicing della history, niente output di tool simulato. Nessuna nuova eccezione possibile: `_id_minori` riceve voci già validate.

**Memoria aggiornata:** riga `#890-BOT` e una lezione nuova (una regex che rifiuta un tratto delimitato riparte dal delimitatore di chiusura). Commit e3b776d6 fatto con `scripts/commit_memoria_revisore.sh`; l'indice staged è intatto.

File utili:
- /home/user/Gas/.claude/agents/memoria_revisore.md
- /tmp/claude-0/-home-user-Gas/9f559db5-e5db-51c1-9c6f-7316f8e7adce/scratchpad/sonde890.py (le sonde A–G, main contro staged)
- /tmp/claude-0/-home-user-Gas/9f559db5-e5db-51c1-9c6f-7316f8e7adce/scratchpad/fix890/scripts/bot_esito.py (la correzione proposta)
- /tmp/claude-0/-home-user-Gas/9f559db5-e5db-51c1-9c6f-7316f8e7adce/scratchpad/esposizione890.py (misura sul corpus)
- /tmp/claude-0/-home-user-Gas/9f559db5-e5db-51c1-9c6f-7316f8e7adce/scratchpad/sonda_paren890.py (il mutante delle parentesi)

NB: nel testo originale del verdetto #890-BOT il carattere invisibile U+200B compariva vero dentro «BASSA»; qui è scritto come <U+200B> (regola del prompt del bot, caso #297), il resto è identico.

### Commit 4047cbda — review #891-BOT (verdetto integrale)

## VERDETTO: APPROVATO CON RISERVE

Ri-review #891-BOT del diff staged su claude/bot-codice-citato (HEAD 1fa537a5, hash del gate f43d217a…, ricontrollato dopo il commit della memoria: invariato). Ho finito la review prima del tuo messaggio, quindi non c'era niente da riprendere. Ho letto prima CLAUDE.md (sez. 5), il punto «falsi rossi del classificatore» di reports/stato_progetto.md e la memoria.

**Elementi del diff esaminati**
- `scripts/bot_esito.py:204`: `_CODICE_CITATO` ora accoppia ogni tratto e decide l'esenzione nella funzione di sostituzione (`scripts/bot_esito.py:232`). Rischio: un tratto rifiutato che sposta le coppie dopo (R-890-1). Esito **ok**. Su «come `V-2`, il ramo resta MEDIA: vedi `f`» e sul caso del tratto oltre 85 caratteri si torna a COMMENT, come su main (HEAD dava APPROVE).
- `scripts/bot_esito.py:230`: taglio al primo id fuori dal codice, cercato sul corpo con i tratti coperti. Rischio: un secondo finding sulla riga (R-890-2). Esito **ok**. «x; V-2 — `MEDIA`», «x; V-2: `grave`…» e «x; V-2 (`MEDIA`)…» danno COMMENT, anche con id minuscolo o F-.
- `tests/test_unit_verifica_bot.py:1654`, con i casi fino a `tests/test_unit_verifica_bot.py:1659`: i 5 test nuovi. Esito **ok**. Con il bot_esito di HEAD su una copia: 5 failed, 684 passed. Con il diff staged: 689 passed.
- `tests/test_unit_verifica_bot.py:1633`: il test dell'invisibile («(BAS<U+200B>SA) — `MEDIA`»). Esito **ok**. Ora uccide il mutante «testo grezzo ripulito dagli invisibili» (18 failed, compreso questo caso). Il vecchio «`x` grave» bloccava per «grave» scritto fuori dal backtick.
- `tests/test_unit_verifica_bot.py:1661`: il test di R-890-3. Esito **riserva**, vedi R-891-2.
- `scripts/bot_esito.py:192`: il commento in testa al blocco dice che i backtick si accoppiano «come nel Markdown». Esito **riserva**, vedi R-891-1.
- Contesto: `scripts/bot_esito.py:332` (regola delle parentesi R-159-3, applicata al testo non toccato). Esito **ok**, conferma la scelta del commento.

**Altre prove**
- Sui 401 verdetti veri: 0 esiti cambiati contro main e 0 contro HEAD.
- Tempo lineare su righe da 100-200 mila caratteri: al massimo 0,02 s.
- I file del diff non toccano storia, tool o provider, quindi Wall of Shame e guardrail non sono in gioco.

**Riserve (BASSE, da tracciare in stato_progetto.md)**
- **R-891-1 BASSA** (lascia passare quello che main blocca, come R-890-1; c'era già a HEAD). Due o più backtick di fila non si accoppiano come nel Markdown: il secondo backtick di «``» apre un tratto. Questi casi danno APPROVE, su main COMMENT:
  - «V-1 (BASSA) — la regex `` `([^`]+)` `` resta MEDIA, vedi `f`» (plausibile proprio in un verdetto su questa PR)
  - «``a`b`` il ramo resta MEDIA: vedi `f`»
  - «la stringa `` resta MEDIA: vedi `f`»
  - «```x``` MEDIA `f`»

  Correzione provata su copia: nessuna esenzione se il corpo contiene «``». Risultato: 689 passed, corpus 0 cambiati, tutti i casi tornano COMMENT. Servono anche i test.
- **R-891-2 BASSA** (R-890-3 non è chiusa davvero). Con il taglio di R-890-2, `(MEDIA)` dopo V-2 non viene più esentato comunque. Così il test di `tests/test_unit_verifica_bot.py:1661` non distingue più il mutante «anche le parentesi»: col mutante la suite dà 689 passed. Il caso che lo uccide è «V-1 (BASSA) — x `PR-2 (MEDIA)` y»: COMMENT con il diff, APPROVE col mutante.

**Cosmetiche**
- «x; `V-2` — `ALTA`» dà APPROVE (su main COMMENT; a HEAD COMMENT solo per il difetto di R-890-1): un id dentro il codice non fa scattare il taglio. Basta cercarlo sul corpo invece che su `fuori` alla riga 230: 689 passed, corpus 0 cambiati.
- Un id col trattino Unicode (V‑2, U+2011) non fa scattare il taglio. Vale anche per tutte le altre regole che cercano gli id.

**Non verificato**
- Il comportamento nel workflow verifica-bot vero su GitHub (pubblicazione del check, esito neutral sulla macchina del bot): non si riproduce qui, ho provato solo `decidi` in locale.
- Altri casi di Markdown oltre ai backtick (blocchi di codice delimitati da ``` aperti dentro una riga di finding, escape con barra rovesciata).

**Memoria**
- Scritta e committata la riga #891-BOT con una lezione nuova: provare un accoppiatore «come nel Markdown» su due o più delimitatori di fila; riprovare un mutante dopo ogni correzione successiva.
- Commit b0454ef1 (`git commit -o` del solo `/home/user/Gas/.claude/agents/memoria_revisore.md`). L'index del diff staged è rimasto intatto (hash f43d217a).

Le sonde stanno in `/tmp/claude-0/-home-user-Gas/9f559db5-e5db-51c1-9c6f-7316f8e7adce/scratchpad/rev891/sonde.py`. Il confronto sui 401 verdetti è `/tmp/claude-0/-home-user-Gas/9f559db5-e5db-51c1-9c6f-7316f8e7adce/scratchpad/rev891/conf.py`, da lanciare con: classificatore A, classificatore B, cartella corpus. Le due varianti di correzione sono `/tmp/claude-0/-home-user-Gas/9f559db5-e5db-51c1-9c6f-7316f8e7adce/scratchpad/rev891/bot_A.py` (R-891-1) e `/tmp/claude-0/-home-user-Gas/9f559db5-e5db-51c1-9c6f-7316f8e7adce/scratchpad/rev891/bot_B.py` (cosmetica dell'id dentro il codice).

NB: come sopra, l'invisibile U+200B del verdetto originale è scritto come <U+200B>.

### Commit d96d1bbd — review #892-BOT (verdetto integrale)

## VERDETTO: APPROVATO CON RISERVE

Review #892-BOT del diff staged sul ramo claude/bot-codice-citato (HEAD 4047cbda; hash del gate c3035491…, ricontrollato dopo il commit della memoria: invariato). Prima della review ho letto CLAUDE.md (sez. 5), lo stato del progetto (punto «falsi rossi del classificatore») e la memoria. Ho verificato tutte le tue affermazioni: 695 passed; col bot_esito di HEAD 5 failed e 690 passed; sui 401 verdetti veri 0 esiti cambiati, sia contro main sia contro HEAD.

**Elementi del diff esaminati**
- `scripts/bot_esito.py:229` — nessuna esenzione se il corpo contiene «``» (R-891-1). Rischio esaminato: coppie di backtick sfasate. Esito: **ok**. I 4 casi tornano COMMENT. Il mutante senza questo controllo dà 4 failed, quindi i test lo coprono.
- `scripts/bot_esito.py:232` — il taglio cerca `_ID_FINDING` sul corpo, anche dentro il codice. Rischio esaminato: un secondo finding scritto come «`V-2` — `ALTA`». Esito: **ok**. Il caso dà COMMENT. Il mutante con il «corpo coperto» del giro precedente dà 1 failed.
- `tests/test_unit_verifica_bot.py:1662` — il test «x `PR-2 (MEDIA)` y» (R-891-2). Esito: **ok**. Il mutante «anche le parentesi» dà 1 failed, quindi R-890-3 ora è chiusa davvero.
- `tests/test_unit_verifica_bot.py:1664` e `tests/test_unit_verifica_bot.py:1669` — i casi di R-891-1 e della cosmetica sull'id. Esito: **ok**. Sono le stesse frasi delle mie sonde.
- `scripts/bot_esito.py:190` — il commento in testa al blocco. Esito: **riserva cosmetica**, vedi sotto.
- Prove di contorno: tempo lineare (nessun quantificatore nuovo); i file toccati non riguardano storia, tool o provider.

**Riserve**
- **R-892-1 BASSA** (stessa classe di R-891-1: lascia passare quello che main blocca). In Markdown un backtick con la barra davanti («\`») è un carattere normale, ma qui apre un tratto di codice. Due esempi danno APPROVE, mentre main dà COMMENT:
  - «V-1 (BASSA) — il carattere \` resta MEDIA: vedi `f`»
  - «V-1 (BASSA) — il backtick \` qui il difetto è grave, vedi `f`»

  Correzione provata su una copia: alla riga 229 `if "``" in corpo or "\\`" in corpo:`. Risultato: 695 passed, 0 esiti cambiati sul corpus (nel corpus non c'è nessuna riga con «\`»), e i due casi tornano COMMENT. Vanno aggiunti i due test.

**Cosmetiche**
- Un backtick dentro un tag HTML o un link tra parentesi angolari fa lo stesso effetto. Esempi: «<span title='`'> resta MEDIA: vedi `f`» e «<http://x/`y> resta MEDIA: vedi `f`» danno APPROVE, main COMMENT. Sono casi forzati. Per chiudere la classe una volta sola si può usare una regola unica «nel dubbio niente esenzione» che copra blocchi di backtick, backtick con la barra davanti, e i tag HTML o link con dentro un backtick.
- `scripts/bot_esito.py:190`: il commento dice ancora «id scritto fuori dal codice», ma ora conta anche l'id dentro il codice. Il suo stesso esempio «`V-2` — `ALTA`» lo contraddice.
- `scripts/bot_esito.py:236`: la condizione `not _ID_FINDING.search(c.group(1))` ora è ridondante, perché il taglio al primo id copre già quel caso. Il mutante senza la condizione dà 695 passed e 0 cambiati sul corpus. È una difesa in più, innocua: si può tenere.

**Rischio escluso**
- Non ho verificato il comportamento nel workflow verifica-bot vero su GitHub (pubblicazione del check, neutral sulla macchina del bot): non si riproduce qui, ho provato solo `decidi` in locale.
- Ho provato solo le forme Markdown elencate. Altre estensioni (per esempio i delimitatori GFM dentro le tabelle) non le ho provate.

**Memoria**
- Scritta e committata la riga #892-BOT, con una lezione nuova: su un accoppiatore di delimitatori va chiusa tutta la classe in una volta, non un caso per giro. Commit 3d7d46bd, fatto con `git commit -o` del solo `/home/user/Gas/.claude/agents/memoria_revisore.md`; l'index staged è intatto (hash c3035491).

**File di prova**
- Sonde: `/tmp/claude-0/-home-user-Gas/9f559db5-e5db-51c1-9c6f-7316f8e7adce/scratchpad/rev891/r892/sonde.py`
- Variante con la correzione di R-892-1: `/tmp/claude-0/-home-user-Gas/9f559db5-e5db-51c1-9c6f-7316f8e7adce/scratchpad/rev891/r892/bot_E.py`
- Confronto sul corpus: `/tmp/claude-0/-home-user-Gas/9f559db5-e5db-51c1-9c6f-7316f8e7adce/scratchpad/rev891/conf.py`

### Commit 7868f734 — review #893-BOT (verdetto integrale)

## VERDETTO: APPROVATO

Review #893-BOT del diff staged su claude/bot-codice-citato (HEAD d96d1bbd, hash del gate 1fde970f…). L'hash è invariato dopo il commit della memoria. Prima della review ho riletto CLAUDE.md (sez. 5), lo stato del progetto e la memoria. Ho ricontrollato le tue prove: 699 passed; con il bot_esito di HEAD 4 failed, 695 passed; sui 401 verdetti veri 0 esiti cambiati, sia contro main sia contro HEAD.

**Elementi del diff esaminati**
- `scripts/bot_esito.py:212` — `_BACKTICK_DUBBIO` copre tre casi: due o più backtick di fila, «\`», e un backtick dopo «<» senza «>» in mezzo. Rischio esaminato: alternative senza test e costo della regex. Esito: **ok**.
  - Ogni alternativa ha il suo test: togliendo «``» → 4 failed, «\`» → 2 failed, «<…`» → 2 failed.
  - Il tempo resta lineare: righe da 100.000 «<», «\» o «`» → al massimo 6 ms.
- `scripts/bot_esito.py:235` — con un backtick dubbio nel corpo non si esenta niente. Rischio esaminato: la stessa riga letta senza i caratteri invisibili e così com'è. Esito: **ok**. Togliere caratteri non crea backtick dubbi dove prima non c'erano, e le due letture si sommano, quindi si sbaglia solo dal lato prudente.
  - «se x < 3 il test `MEDIA`» ora dà COMMENT: un «<» senza «>» toglie l'esenzione. È un effetto prudente, e sul corpus non cambia nessun esito.
  - I casi voluti restano APPROVE: «`riserve ALTA/MEDIA`», «<U+200B> nel test `MEDIA`», «`a` -> `MEDIA`».
- `tests/test_unit_verifica_bot.py:1671`, `tests/test_unit_verifica_bot.py:1673`, `tests/test_unit_verifica_bot.py:1674` — i casi di R-892-1 e i due cosmetici (tag HTML, link fra parentesi angolari). Esito: **ok**. Sono le frasi delle mie sonde e falliscono con HEAD.
- `scripts/bot_esito.py:191` — il commento in testa al blocco. Esito: **ok, con una nota cosmetica** (sotto).

R-892-1 e le cosmetiche della #892 sono chiuse.

**Note cosmetiche (non bloccano)**
- Il controllo è fatto riga per riga. Un backtick spaiato su una riga si accoppia, nel Markdown, con il primo backtick della riga dopo, se le due righe stanno nello stesso paragrafo. Esempio: «V-1 (BASSA) — il carattere ` è citato», a capo, «V-2 (COSMETICA) — vedi` resta MEDIA `f`» dà APPROVE, mentre main dà COMMENT. È un caso artificioso: basta dichiararlo come limite, oppure non esentare quando la riga precedente dello stesso paragrafo ha un numero dispari di backtick.
- Alla riga 191 il commento dice ancora «id scritto fuori dal codice» subito prima di «dentro o fuori dal codice».
- Ho tenuto conto della tua scelta di lasciare la condizione ridondante sull'id dentro il tratto: va bene come difesa in più.

**Rischio escluso**
- Non ho verificato il workflow verifica-bot vero su GitHub (pubblicazione del check, neutral sulla macchina del bot): non si riproduce qui, ho provato solo `decidi` in locale.
- Non ho provato le estensioni Markdown di GitHub (tabelle, note a piè di pagina).
- Ho provato i link `[a](x`y)` solo per confermare che lì le coppie di backtick valgono come nel Markdown: va bene così.

**Memoria**
- Ho scritto e committato la riga #892-BOT → #893-BOT, senza lezioni nuove. Commit bbf60ee7, fatto con `git commit -o` del solo `/home/user/Gas/.claude/agents/memoria_revisore.md`; l'index staged è intatto.

**File di prova**
- `/tmp/claude-0/-home-user-Gas/9f559db5-e5db-51c1-9c6f-7316f8e7adce/scratchpad/rev891/r893/` (copie del classificatore staged, HEAD e main, più i mutanti `repoA`, `repoB`, `repoC`)
- Confronto sul corpus: `/tmp/claude-0/-home-user-Gas/9f559db5-e5db-51c1-9c6f-7316f8e7adce/scratchpad/rev891/conf.py`

## §5 DELTA TEST DEL MOTORE

- `tests/test_unit_verifica_bot.py`: 632 → 683 (1fa537a5) → 689 (4047cbda) → 695 (d96d1bbd) → 699 (7868f734). `python3 -m pytest -q tests/test_unit_verifica_bot.py` → `699 passed in 4.81s`. Nessun test esistente modificato o tolto.
- Sui 401 verdetti veri del bot (PR #300-#414): 0 esiti cambiati rispetto a main.
- Nessuna modifica a gas.py: suite del kernel non toccata.

## §6 STATO CI

- 1fa537a5, 4047cbda, d96d1bbd e i commit della memoria e3b776d6, b0454ef1, 3d7d46bd, bbf60ee7: nessuna run su questi SHA (pushati tutti insieme a 7868f734).
- 7868f734: run 46434509097 (CI) in_progress alla scrittura; run 46434522992 (verifica-bot) skipped (etichetta `verifica` non ancora messa).
- ac84b3da: run 46435120693 (CI) in_progress alla scrittura; run 46435137097 (verifica-bot) success del workflow, ma il check `verifica-bot` dell'App è **failure** «finding MEDIA» su un verdetto di sole BASSE: falso rosso («come bloccante» minuscolo in V-2 BASSA), vedi §7. NO definitivo su quello SHA.
- commit di fine-task di questo giro: run non ancora disponibile alla scrittura dell'handoff (`gh run list` non è disponibile qui; si legge con `gh api`).

## §7 RISERVE APERTE

- Limite dichiarato della via stretta: #411 vero (virgolette dritte) e #394 restano falsi rossi; decide l'operatore fra #429 e #424.
- Falso rosso del bot sulla #429 stessa (ac84b3da): «come bloccante» minuscolo in V-2 (BASSA) → failure «finding MEDIA». Main e #429 lo bloccano, #424 no. Verifica esterna #429 (https://github.com/Gasss23/Gas/pull/429#issuecomment-7280908039): APPROVATO CON RISERVE, nessun ALTA/MEDIA.
- **R-429B-1 BASSA** (V-1 del bot su ac84b3da): backtick accoppiati riga per riga, mentre il Markdown li accoppia sul paragrafo; fix proposto: nessuna esenzione se la riga sopra dello stesso paragrafo ha un numero dispari di backtick.
- **R-429B-2 BASSA** (V-2 del bot su ac84b3da): un id col trattino Unicode («V‑2», U+2010-U+2015, U+2212) non fa scattare il taglio.
- Nota cosmetica #893-BOT: un backtick spaiato su una riga si accoppia nel Markdown con quello della riga dopo dello stesso paragrafo; qui il controllo è riga per riga (caso artificioso, limite dichiarato).
- Nota cosmetica #893-BOT: un «<» senza «>» nel corpo toglie l'esenzione (verso prudente).
- Nota cosmetica #891-BOT: un id col trattino Unicode (V‑2, U+2011) non fa scattare il taglio (come per le altre regole che cercano gli id).
- Preesistente: regola R-159-3 (`_FINDING_GRAVITA`) quadratica su righe lunghe con tanti id senza parentesi.

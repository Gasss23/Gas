# HANDOFF — Dossier di fine sessione

**Sessione:** 2026-12-18, aggiornata con main il 2026-12-19 (dopo la #526 e dopo la #528) per il «Mergia tutte» — falso rosso del bot: gravità di altre verifiche solo tra «» nel prompt (sotto-chat di M1)

---

## §0 DECISIONI UMANE RICHIESTE

1. Merge della PR #510 (https://github.com/Gasss23/Gas/pull/510) secondo CLAUDE.md §10 (numero e URL da `gh api repos/Gasss23/Gas/pulls`, POST del 18-12). Tocca la macchina del bot: check `verifica-bot` neutral, il merge lo decide l'operatore. 19-12: l'operatore ha detto «Mergia tutte»; la PR è aggiornata con main (merge 809d23a9, review #1067-BOT-merge; poi merge fee991b0 dopo la #528, solo report) e la mergia M1 con la CI verde.

---

## §1 SCOPE & ESITO FETTE

- **Fetta 1 — Falso rosso della #494: regola nel prompt del bot (opzione A, decisione di M1)**: `FATTA`
- **Fetta 2 — Test della regola e delle forme che passano o bloccano**: `FATTA`
- **Allentare il classificatore (opzione B)**: `SALTATA — esclusa da M1`
- **Fetta 3 — merge di main (dopo la #526) nella PR (19-12, «Mergia tutte», ordine di M1)**: `FATTA` (review #1067-BOT-merge); R-1067BOTm-1 cosmetica sistemata nello stato.
- **Fetta 4 — merge di main (dopo la #528) nella PR (19-12, M1)**: `FATTA`; solo report, memoria e bacheca: revisore non richiesto (nessun file del perimetro nel merge).

---

## §2 GIT DIFF --STAT (sessione)

BASE = 807090e7 (merge-base con main: main dopo la #528, entrata nel ramo col merge fee991b0; prima 4207fd6c, dopo la #526, col merge 809d23a9; prima ancora 70ce3b92).

```
 .claude/agents/memoria_revisore.md |   8 +++++++
 .github/workflows/verifica-bot.yml |   6 ++++++
 reports/bacheca.md                 |   1 +
 reports/diff_sessione.md           |  15 ++++++++-----
 reports/handoff.md                 | n/d
 reports/stato_progetto.md          |   7 +++---
 reports/ultimo_report.md           |  31 +++++++++++++++------------
 tests/test_unit_verifica_bot.py    |  36 +++++++++++++++++++++++++++++++
```

NB: la riga di `reports/handoff.md` porta `n/d` (il suo conteggio non è misurabile mentre si scrive) e la riga di totale è tolta (regola «n/d», decisione dell'operatore del 2026-10-24).

## §3 GIT LOG --ONELINE (sessione)

```
fee991b0 Merge di main (dopo la #528) nella #510
35352a11 docs(fine-task): report della #510 dopo il merge di main
809d23a9 Merge di main (dopo la #526) nella #510
ad8cd47d docs(fine-task): report della fetta falso rosso del bot, PR #510
608de609 chore(revisore): memoria review #1029 — APPROVATO CON RISERVE
8bb4b398 fix(bot): regola della gravità di altre verifiche, una parola minuscola tra «», mai a inizio riga
736e01ab chore(revisore): memoria review #1026 — APPROVATO CON RISERVE
a45f30be fix(bot): prompt, gravità di altre verifiche solo tra «» (falso rosso della #494)
```

NB: il commit di fine-task che contiene questo file non compare in questo log, per costruzione.

## §4 VERDETTO DEL REVISORE (per commit motore)

Commit a45f30be (`.github/workflows/verifica-bot.yml`, `tests/test_unit_verifica_bot.py`): review #1024-BOT sul primo diff e #1026-BOT sul diff committato, verdetti integrali:

## VERDETTO: APPROVATO CON RISERVE

Review #1024-BOT sul diff staged nel worktree /tmp/claude-0/s/503663808920/scratchpad/wtbot, ramo `claude/bot-gravita-maiuscola` sopra 70ce3b92. Tocca 2 file, +26/−0. Lo sha256 del diff staged è 7e779b60…, uguale alla copia /tmp/claude-0/s/503663808920/staged1024b.diff, e non è cambiato dopo che ho scritto la memoria.

Letture fatte prima della review: CLAUDE.md, reports/stato_progetto.md (solo le parti che servivano: #494, falsi rossi, macchina del bot) e la memoria. Dalla memoria ho applicato le lezioni R-992BOT-1, #888-BOT, #895-BOT, #986/#987-BOT e quella del 2026-12-15: confrontare il prompt reso da YAML con tutti i rilevatori.

**Elementi del diff esaminati**

- `.github/workflows/verifica-bot.yml:149` — regola nuova nel prompt: la gravità dei finding di altre verifiche o di altre PR va in minuscolo o tra «», mai in maiuscolo.
  - Rischio esaminato: falsi rossi quando il bot cita la regola. Prova: ho citato la regola resa da YAML intera, riga per riga, con i prefissi `>`, `-`, dentro un recinto ``` e tra "…" o `…`. Ogni volta, sia in una V-1 (BASSA) sia nella RACCOMANDAZIONE di un APPROVATO, l'esito è APPROVE e `merge_autonomo` dà True. `_RIGA_TITOLO` sul prompt reso: 0 righe. Nessun tag `<`, nessun carattere invisibile: fuori dall'ASCII ci sono solo « » à è ì —. Il grep `^\W*verifica esterna` sul diff, righe aggiunte e di contesto, non trova niente.
  - Esito: **ok**.
- `.github/workflows/verifica-bot.yml:150` — la frase «scrivila in minuscolo o tra «»».
  - Rischio esaminato: è una promessa di «non blocca» più larga di quello che il classificatore fa davvero.
  - Esito: **riserva R-1024BOT-1 (BASSA)**, dettagli sotto.
- `tests/test_unit_verifica_bot.py:2066` — la riga vera con «MEDIA» resta COMMENT.
  - Rischio esaminato: test vuoto o diagnosi sbagliata. Ho preso il verdetto VERO del bot sulla #494 (/tmp/claude-0/s/503663808920/scratchpad/bot494.txt) e cambiato solo la parola: con MEDIA dà COMMENT, con «media», media o «MEDIA» dà APPROVE. Quindi la maiuscola era l'unica causa, e se il bot avesse seguito la regola la #494 sarebbe stata verde.
  - Mutanti, tutti uccisi dal test nuovo:
    - esempio del prompt scritto «(media)»;
    - «gravità media»;
    - MEDIA nudo;
    - regola tolta;
    - classificatore senza nessun controllo delle maiuscole (`scripts/bot_esito.py:153` più il controllo delle maiuscole nel corpo: 50 test falliscono).
  - Esito: **ok**.
- `tests/test_unit_verifica_bot.py:2067` — assert con «media» tra «».
  - Rischio esaminato: questo assert prova anche la metà «tra «»» della regola? No. Il minuscolo passa comunque nel corpo di un finding minore, quindi l'assert è ridondante con quello di `tests/test_unit_verifica_bot.py:2068`. Il mutante «citazioni brevi non esenti nel corpo» sopravvive al test nuovo e lo uccidono solo test vecchi, come `test_citazione_breve_di_una_parola`.
  - Esito: **riserva COSMETICA**: usare «MEDIA» maiuscolo tra «».
- `tests/test_unit_verifica_bot.py:2069` — citare la regola nuova non blocca (R-992BOT-1).
  - Rischio esaminato: la prova copre solo la regola appiattita su una riga. Ho rifatto la prova riga per riga (vedi sopra).
  - Esito: **ok**.
- `scripts/bot_esito.py:445` (contesto, file non toccato) — `_RISERVA_REGISTRATA`.
  - Rischio esaminato: conflitto tra la regola nuova e quella vecchia «R-203-1 (ALTA, preesistente)» di `.github/workflows/verifica-bot.yml:169`. Le due regole si contraddicono, ma entrambe le forme passano: (MEDIA, preesistente), (media, preesistente) e («media», preesistente) danno tutte APPROVE.
  - Esito: **riserva COSMETICA**: chiarire nel prompt quale delle due vale.

**Riserva R-1024BOT-1 (BASSA): «in minuscolo» non basta**

Il minuscolo blocca ancora in quattro contesti, provati con `decidi` sulla copia dell'indice:

1. **Tra parentesi**: «V-2 della verifica esterna #490 (media)» e «(«media»)» danno COMMENT. Lo decide `_PARENTESI_GRAVE` (`scripts/bot_esito.py:268`). La forma è probabile, perché il prompt insegna la gravità tra parentesi (`.github/workflows/verifica-bot.yml:146`).
2. **Dopo «gravità»**: «era di gravità media» dà COMMENT (`scripts/bot_esito.py:273`).
3. **Dopo un id con un separatore**: «V-2 della verifica esterna #490 — media» dà COMMENT (`scripts/bot_esito.py:276`).
4. **Su una riga che apre con un id**: «V-2 della verifica esterna #490 l'aveva lasciata media.» dà COMMENT (`scripts/bot_esito.py:156`). È proprio la forma di citazione che il prompt prescrive a `.github/workflows/verifica-bot.yml:176`.

In tutti e quattro i casi la gravità tra «» e fuori da parentesi passa: «gravità «media»», «V-2 …: «media»», «… lasciata «MEDIA»».

Non è una regressione: prima la maiuscola bloccava ovunque. È un falso rosso prudente, nessun buco di sicurezza.

Correzione suggerita: «scrivila solo tra «», fuori da parentesi (per esempio …«media»), mai in maiuscolo». Più un caso nel test con la riga «V-2 della verifica esterna #490 … «media»».

**Il bot può nascondere una gravità vera?** Rischio escluso. Il campo strutturato decide da solo: campo MEDIA con testo «V-1 (media)» o «V-1 (BASSA)» dà COMMENT in entrambi i casi (sonda mia). La regola riguarda solo i finding di altre verifiche o PR. Un problema ancora aperto resta un finding del bot, con la sua gravità nel campo.

**Rischio residuo su questa PR (non è un finding)**: il bot rivede questa PR col prompt di main, cioè quello vecchio, e la PR parla di «MEDIA». Se nel corpo di un suo finding BASSO scrive per esempio «la riga con MEDIA resta COMMENT», il check va in failure: con un «no» del bot non è neutral nemmeno sulla macchina del bot. Il diff non può evitarlo. Nel diff le maiuscole stanno solo tra «» o tra virgolette dritte.

**Esiti**
- `pytest tests/test_unit_verifica_bot.py` sull'indice esportato: 1042 passed, come dichiarato.
- `git diff --staged --check`: pulito.
- Righe aggiunte: tutte entro i 100 caratteri.

**Rischio escluso (non verificato)**: non ho visto come si comporta davvero il modello del bot col prompt nuovo, cioè se scrive la gravità tra «» e fuori da parentesi. Si vedrà solo dopo il merge (pull_request_target legge il prompt da main) su un giro reale. Non verificata nemmeno la CI su GitHub: questo ramo non ha ancora una PR.

**Memoria**: ho aggiunto in coda a /tmp/claude-0/s/503663808920/scratchpad/wtbot/.claude/agents/memoria_revisore.md, solo nel working tree e non in stage, la riga `#1024-BOT — 2026-12-18 — APPROVATO CON RISERVE — …` e una lezione nuova datata 2026-12-18: una promessa «non blocca» del prompt va provata in ogni contesto (parentesi, dopo «gravità», dopo un id, riga che apre con un id). Non ho lanciato `scripts/commit_memoria_revisore.sh`, perché mi hai chiesto di non committare.

File utili:
- /tmp/claude-0/s/503663808920/scratchpad/r1024b/sonda.py e /tmp/claude-0/s/503663808920/scratchpad/r1024b/sonda2.py (le sonde)
- /tmp/claude-0/s/503663808920/scratchpad/r1024b/mut.sh (i mutanti)

## VERDETTO: APPROVATO CON RISERVE

Review #1026-BOT, secondo giro della #1024-BOT. Ho esaminato il diff staged nel worktree /tmp/claude-0/s/503663808920/scratchpad/wtbot, ramo `claude/bot-gravita-maiuscola` sopra 70ce3b92: 2 file, +38/−0. Lo sha256 del diff staged è fa08faae…, uguale alla copia /tmp/claude-0/s/503663808920/staged1026b.diff, e non è cambiato durante la review. `scripts/bot_esito.py` è identico a HEAD, quindi il classificatore non è stato toccato, come aveva deciso M1. Prima della review ho letto CLAUDE.md, reports/stato_progetto.md e la memoria del revisore: la #1024-BOT e le lezioni sul classificatore (righe 1238, 2052, 2055, 2330, 2493).

**Elementi del diff esaminati**

- `.github/workflows/verifica-bot.yml:149-154` — regola nuova del prompt: la gravità delle altre verifiche va scritta «solo tra «» e fuori da parentesi», «mai nuda né tra parentesi». Ho controllato la regola come esce da YAML (righe 24-29 del prompt reso, espressioni `${{ }}` sostituite) contro ogni rilevatore. Righe di titolo (`_RIGA_TITOLO`): 0 nel prompt intero. A capo nascosti (`_A_CAPO_NASCOSTO`): 0 nella regola. Ho citato la regola in una V-1 (BASSA) intera, riga per riga (anche con i prefissi «> », «- » e due spazi), in un blocco ```, tra " " e tra ` `, e ogni riga da sola o dopo un a capo: sempre APPROVE. Nella RACCOMANDAZIONE di un APPROVATO, intera e riga per riga (anche con >): APPROVE e merge_autonomo True. Esito: ok. R-1024BOT-1 è chiusa: «media» tra «» passa dopo «gravità», dopo un id con separatore e su una riga che apre con un id («V-1 della verifica esterna #478 era «media»», cioè la forma che il prompt stesso prescrive).
- `.github/workflows/verifica-bot.yml:153` — rimanda le riserve già registrate alla forma «R-203-1 (ALTA, preesistente)» di `.github/workflows/verifica-bot.yml:170-172`. Rischio esaminato: un conflitto tra le due regole. «V-1 (BASSA) — vedi R-203-1 (ALTA, preesistente).», la stessa forma su una riga a sé e in RACCOMANDAZIONE di un APPROVATO, e accanto a «media» danno APPROVE e merge_autonomo True. Esito: ok, la COSMETICA del giro #1024 è chiusa.
- Ho sondato la promessa della regola con 1200 casi: 20 contesti × 10 gravità tra «» × 6 posizioni (stessa riga, a capo, elenco, riga V-2, NON VERIFICATO, RACCOMANDAZIONE). Non danno APPROVE solo 28 casi, di due tipi:
  - la gravità che apre una parentesi, «(«media» …)»: è vietata dalla regola, coerente;
  - una citazione che APRE la riga: **R-1026BOT-1 BASSA**, vedi sotto.
- `tests/test_unit_verifica_bot.py:2057` — il docstring dice che, scritta tra «» e fuori da parentesi, la gravità «passa in ogni contesto». Esito: riserva, è falso. `scripts/bot_esito.py:181` (citazione di contesto, `_senza_citazioni_riga`, R-691) esenta le «…» solo DOPO la prima lettera della riga. Quindi una riga del corpo che si apre con «MEDIA», «ALTA», «HIGH» o «CRITICA» maiuscole dà COMMENT, anche dopo «1.», «-» o «>». Lo stesso vale per «media gravità» e «gravità media» in minuscolo, che aprono la riga. A metà riga le stesse forme passano. Una parola sola in minuscolo tra «» passa ovunque fuori da parentesi, anche quando apre la riga (sondati «media» e «grave»).
- `tests/test_unit_verifica_bot.py:2060-2063` — assert sul testo della regola. Ho provato 8 mutanti del prompt: 6 sono uccisi dal test nuovo (esempio «(media)», esempio «MEDIA» nudo, tolto «fuori da parentesi», tolto «mai nuda né tra parentesi», tolta la frase su R-203-1, «(MEDIA)» nella regola). Il mutante «R-203-1 (ALTA)» nella regola sopravvive com'è giusto, perché quella è proprio la forma prescritta. Resta vivo «l'aveva lasciata media)», con l'esempio nudo, che contraddirebbe la regola. Esito: COSMETICA.
- `tests/test_unit_verifica_bot.py:2068-2079` — la #494 vera («MEDIA» nudo) dà COMMENT; «MEDIA» e «media» tra «» danno APPROVE; i tre contesti di R-1024BOT-1 danno APPROVE; «(media)» e «gravità media» danno COMMENT. Rischio esaminato: che il test fissi il comportamento prudente in modo implicito. Esito: ok, il commento lo dichiara, e chi allenterà il classificatore dovrà toccare il test di proposito.
- `tests/test_unit_verifica_bot.py:2081-2083` — R-992BOT-1: la regola citata fino a «come detto più sotto.» dà APPROVE. Esito: ok; se la frase sparisce, il test dà errore.
- `.github/workflows/verifica-bot.yml:150-151` — l'esempio «(per esempio: … «media»)» sta dentro una parentesi, mentre la regola chiede «fuori da parentesi». Passa, perché la gravità non apre la parentesi. Esito: COSMETICA, è un'incoerenza di forma.

**Esecuzione**: `pytest tests/test_unit_verifica_bot.py` sull'indice esportato dà 1042 passed, uguale al dato dell'agente. I 4 test di `tests/test_unit_esecutore.py` selezionati con `-k verifica` passano.

**Riserve**
- **R-1026BOT-1 BASSA**: una citazione «…» che apre la riga non è esente (`scripts/bot_esito.py:181`). Bloccano quindi la gravità maiuscola tra «» e le frasi di più parole come «gravità media», se aprono la riga. La regola e il docstring (`tests/test_unit_verifica_bot.py:2057`) promettono più di quanto il classificatore conceda. La probabilità è bassa, ma nella #494 il bot ha già ignorato la regola del maiuscolo di `.github/workflows/verifica-bot.yml:147-148`. Si risolve solo col prompt, senza toccare il classificatore: aggiungere «una parola sola, in minuscolo» (oppure «mai a inizio riga»), correggere il docstring e aggiungere un assert COMMENT per ««MEDIA» …» che apre la riga.
- **COSMETICA**: manca un assert che l'esempio del prompt sia tra «» (il mutante «lasciata media)» sopravvive).
- **COSMETICA**: l'esempio sta dentro «(per esempio: …)» mentre la regola dice «fuori da parentesi».

**Rischi esclusi (non verificati)**
- Non so se il modello del bot rispetterà davvero la regola: il bot gira col prompt di main solo dopo il merge, e qui non si può riprodurre (niente esecuzione del workflow su GitHub Actions).
- Non ho rifatto la prova sul testo vero del bot (bot494.txt): il classificatore è identico a HEAD, quindi il suo esito non cambia rispetto alla #1024-BOT.
- Non ho eseguito la suite intera: il delta tocca solo il prompt YAML e un file di test, e gli unici altri test che leggono il workflow (quelli di `tests/test_unit_esecutore.py` con `-k verifica`) li ho eseguiti.

**Memoria**: riga `#1026-BOT` più una lezione aggiunte in coda a /tmp/claude-0/s/503663808920/scratchpad/wtbot/.claude/agents/memoria_revisore.md, solo nel working tree. Non l'ho messa in stage e non ho lanciato `scripts/commit_memoria_revisore.sh`, come mi hai chiesto. L'indice è invariato: memoria « M » non in stage, gli altri due file in stage come prima. Le sonde sono in /tmp/claude-0/s/503663808920/scratchpad/sonde1026/ (sonda.py, sonda2.py, sonda3.py, sonda4.py).

Commit 8bb4b398 (R-1026BOT-1): review #1029-BOT, verdetto integrale:

## VERDETTO: APPROVATO CON RISERVE

Review #1029-BOT, terzo giro dopo la #1024-BOT e la #1026-BOT. Diff staged sul ramo `claude/bot-gravita-maiuscola` sopra 736e01ab: 2 file, +14/−10. Lo sha256 del diff staged comincia con 8dfe1975, uguale alla copia /tmp/claude-0/s/503663808920/staged1029b.diff. `scripts/bot_esito.py` è identico a HEAD: il classificatore non è cambiato, decisione di M1 rispettata. Prima della review ho letto CLAUDE.md, lo stato del progetto e la memoria del worktree, comprese le righe #1024-BOT e #1026-BOT.

**Elementi del diff esaminati**

1. `.github/workflows/verifica-bot.yml:149-154` (righe 24-29 del prompt reso)
   - Cosa fa: la nuova regola chiede la gravità di altre verifiche tra «», con una parola sola in minuscolo, a metà frase e fuori da parentesi. Vieta la forma nuda, la parentesi e l'inizio riga.
   - Rischio esaminato: R-992BOT-1, cioè che il bot citi la regola resa da YAML e prenda un falso rosso. Ho rifatto la prova riga per riga.
     - 146 casi: regola intera, riga per riga, coi prefissi `>`, `-`, `1.`, `*` e due spazi, tra `"`, backtick e «», dentro ```, e ogni riga da sola (sia dopo l'etichetta, sia come riga a sé).
     - Ogni caso è provato due volte: nel corpo di una V-1 (BASSA) e nella RACCOMANDAZIONE di un APPROVATO.
     - Risultato: sempre APPROVE, e nell'APPROVATO `merge_autonomo` è sempre True.
     - Ho aggiunto 752 riflussi della regola appiattita (larghezze da 12 a 199 colonne, 4 prefissi), anche come prima riga del corpo: 0 KO.
     - Nel blocco: 0 righe titolo e 0 a capo nascosti.
   - R-1026BOT-1 è chiusa. La regola vieta ora proprio le forme che bloccavano: maiuscola, più parole, citazione che apre la riga. Prescrive solo la forma che la matrice della #1026-BOT (1200 casi) dà per esente in ogni contesto fuori da parentesi. Quella matrice vale ancora perché il classificatore non è cambiato.
   - Esito: ok.

2. `tests/test_unit_verifica_bot.py:2065`
   - Cosa fa: controlla che l'esempio del prompt sia tra «» e col punto.
   - Rischio esaminato: mutanti sul prompt.
     - Uccisi: esempio nudo («lasciata media.»), esempio «MEDIA», tolto «mai a inizio riga», tolto «una parola sola in minuscolo», tolto «a metà frase», «in maiuscolo» al posto di «in minuscolo», tolto «falso rosso della #494».
     - Vivo, ma innocuo: l'esempio rimesso dentro una parentesi «(… «media».)». Passa comunque.
   - Esito: ok.

3. `tests/test_unit_verifica_bot.py:2082`
   - Cosa fa: nuovo caso COMMENT, una riga del corpo che apre con ««MEDIA» …».
   - Rischio esaminato: che l'assert sia vuoto. Ho mutato il classificatore (contesto: `scripts/bot_esito.py:181`) perché esenti anche la citazione che apre la riga. Il nuovo assert lo uccide da solo (APPROVE invece di COMMENT); lo uccidono anche i test vecchi.
   - Esito: ok.

4. `tests/test_unit_verifica_bot.py:2056-2058`
   - Cosa fa: docstring corretto.
   - Rischio esaminato: che prometta più della prova. Ora dice «scritta così passa», con le due eccezioni R-1024BOT-1 e R-1026BOT-1, e corrisponde a quanto provato.
   - Esito: ok.

5. `tests/test_unit_verifica_bot.py:2084-2087`
   - Cosa fa: il test R-992BOT-1 cita la regola appiattita (`piatto`).
   - Rischio esaminato: mutante che aggiunge al prompt una riga resa che APRE con «MEDIA». Sopravvive (1042 passed), perché nel testo appiattito «MEDIA» finisce a metà riga.
   - Esito: riserva COSMETICA R-1029BOT-1.

6. `tests/test_unit_verifica_bot.py:2079`
   - Cosa fa: commento sopra i casi COMMENT.
   - Rischio esaminato: coerenza col prompt e coi casi. Il commento cita «solo tra «»», che non è più nel prompt (0 occorrenze), e dice «fuori da «»», mentre il terzo caso è dentro «» a inizio riga.
   - Esito: riserva COSMETICA R-1029BOT-2.

7. `.github/workflows/verifica-bot.yml:150` e `.github/workflows/verifica-bot.yml:153`
   - Cosa fanno: la formula «a metà frase» e la frase «scritta così può bloccare».
   - Rischio esaminato: chiarezza per il bot.
     - L'esempio (`.github/workflows/verifica-bot.yml:151`) mette «media» a FINE frase, quindi «a metà frase» lo contraddice alla lettera. È comunque ridondante con «mai a inizio riga».
     - «scritta così» è meno chiaro del vecchio «fuori da «»»: si potrebbe riferire all'esempio appena prima.
     - Nessun effetto sul classificatore: le due forme sono più strette del necessario.
   - Esito: riserva COSMETICA R-1029BOT-3.

**Prove eseguite**
- `pytest tests/test_unit_verifica_bot.py` sull'indice esportato: 1042 passed. Conferma il tuo numero.
- Gli script delle prove sono in /tmp/claude-0/s/503663808920/scratchpad/probe1029/ (sonda.py, reflow.py, mutanti.py).
- Dopo i mutanti la copia esportata è stata ripristinata (`bot_esito.py` identico al worktree).

**Riserve (solo COSMETICHE, nessuna ALTA, MEDIA o BASSA)**
- R-1029BOT-1 COSMETICA: il test R-992BOT-1 lavora solo sul testo appiattito. Va fatto anche sulle righe del prompt reso (`PROMPT.split("\n")`, ogni riga col suo prefisso), così chi rimette a capo il prompt in futuro non può portare una gravità all'inizio di una riga senza che un test lo veda.
- R-1029BOT-2 COSMETICA: commento superato in `tests/test_unit_verifica_bot.py:2079`.
- R-1029BOT-3 COSMETICA: «a metà frase» contro l'esempio a fine frase, e «scritta così» poco chiaro, in `.github/workflows/verifica-bot.yml:150` e `.github/workflows/verifica-bot.yml:153`.

**Coerenza col progetto**
- Il rimedio sta solo nel prompt: guardrail e classificatore intatti, nessun allentamento, quindi resta il lato prudente.
- Wall of Shame non pertinente: nessun codice del motore, niente slicing della history, nessuna simulazione di tool.
- Entrambi i file sono nella lista della macchina del bot (`MACCHINA_BOT`: `.github/` e `tests/test_unit_verifica_bot.py`). Il check `verifica-bot` sarà neutral e il merge lo decide l'operatore, non il merge autonomo.

**Rischi esplicitamente esclusi**
- Non ho verificato se il bot vero (LLM) seguirà la regola: non si riproduce in dev, servono la GitHub App e dei token. Ho provato solo che le forme prescritte, e la citazione della regola, non bloccano il classificatore.
- Non ho controllato la coerenza della regola con `.claude/verifica_esterna.md`, che non è toccato dal diff.
- Non ho rieseguito kernel e altre suite: codice disgiunto.
- Esiste un caso preesistente, non introdotto da questo delta: il bot che cita righe di test con `"MEDIA"` maiuscolo fra virgolette dritte su una riga a sé (per esempio `riga.format(g="MEDIA")`, già presente dalla #1024-BOT) resta bloccante con le regole di prima.

**Memoria**
- In coda a /tmp/claude-0/s/503663808920/scratchpad/wtbot/.claude/agents/memoria_revisore.md ho aggiunto la riga «#1029-BOT — 2026-12-18 — APPROVATO CON RISERVE — …» e una lezione nuova: il test «il bot cita la regola» va fatto anche riga per riga sul prompt reso, non solo sul testo appiattito.
- Il file è modificato solo nel working tree. Come mi hai chiesto non è in stage e non è committato, e non ho lanciato `scripts/commit_memoria_revisore.sh`. L'indice è intatto: il diff staged ha ancora lo sha256 che comincia con 8dfe1975.

Merge 809d23a9 — merge di main 4207fd6c (dopo la #526), review #1067-BOT-merge (verdetto integrale).

Nota dell'agente, fuori dal verdetto: il merge è stato committato col marcatore dell'indice revisionato (5499074b contro HEAD), senza la riga della memoria; quella riga è entrata nel commit di fine-task insieme ai report. R-1067BOTm-1 è sistemata nello stato in quel commit (la riga #510 citata sotto ha cambiato contenuto, non numero).

## VERDETTO: APPROVATO CON RISERVE

Review del merge staged di origin/main 4207fd6c (main dopo la #526) dentro `claude/bot-gravita-maiuscola` ad8cd47d (PR #510), base 70ce3b92, nel worktree /tmp/claude-0/s/503663808920/scratchpad/wtbot. Prima della riga di memoria ho misurato lo sha256 del diff staged: 5499074b contro HEAD, 63433791 contro MERGE_HEAD. Lo sha contro HEAD è uguale anche dopo. Worktree = indice, `ls-files -u` vuoto, nessun marcatore di conflitto.

Letture fatte: CLAUDE.md (§5, §8, §10), reports/stato_progetto.md (letto per sezioni), .claude/agents/memoria_revisore.md (lezioni sui merge, righe -BOT, coda del file).

**Elementi del diff esaminati**
- `.github/workflows/verifica-bot.yml:149` — regola nuova del prompt (righe 149-154): la gravità di altre verifiche va scritta tra «», una parola in minuscolo, non a inizio riga. Rischio: incoerenza col classificatore di main o col modo in cui main vede il workflow. Main non tocca dalla base né questo file né `scripts/bot_esito.py`. Il blob staged è uguale a HEAD. La forma chiesta è proprio quella che `_CITAZIONE_BREVE` esenta (`scripts/bot_esito.py:175`, contesto). `MACCHINA_BOT` (`scripts/bot_esito.py:57`, contesto) contiene `.github/`, quindi il check resta neutral e il merge lo decide l'operatore. YAML valido (lo carica il test). — **ok**
- `tests/test_unit_verifica_bot.py:2053` — test della #494: controlla il testo del prompt, il caso vero dà COMMENT, le forme tra «» danno APPROVE, quelle fuori da «» danno COMMENT (`tests/test_unit_verifica_bot.py:2080`), e citare la regola non blocca (`tests/test_unit_verifica_bot.py:2085`). Rischio: test che passa anche senza la correzione. Prova di mutazione sull'albero dell'indice: col prompt di main il test fallisce; col prompt del ramo la suite del bot dà 1042 passati. Suite bot + handoff nel worktree: 1086 passati. — **ok**
- `reports/stato_progetto.md:106` e `reports/stato_progetto.md:143` — riga #510 e riserve della #526 (mergiata). Rischio: fatti non veri o riserve perse. Controllati via API: #526 merged, commit 4207fd6c, head acf06eac. La review 6420768910 su acf06eac ha la V-1 BASSA sulla mezzanotte. La review 6420387247 su d9126b21 (#519) ha la V-2 BASSA su `_in_pausa`. #510 e #528 aperte. issuecomment-7834737823 ha V-1 e V-2 BASSE. — **riserva cosmetica** (sotto)

**Provenienza dei file (controllo a tre vie su 50 file)**
- I 42 file toccati solo da main (gas.py, modules/, clients/voice, ci.yml, perimetro, scripts/telegram, test) sono uguali a MERGE_HEAD.
- verifica-bot.yml e test_unit_verifica_bot.py sono uguali a HEAD.
- handoff, ultimo_report e diff_sessione sono uguali a HEAD.
- Memoria e bacheca sono un'unione esatta: nessuna riga persa da uno dei due lati, nessuna riga inventata.
- I 5 avvisi «new blank line at EOF» di `--check` stanno tutti in file presi così come sono da main: non li introduce il merge.

**Riserve**
- R-1067BOTm-1 (COSMETICA): la riga #510 dello stato non cita il verdetto del bot sull'head ad8cd47d (pullrequestreview-6407072836, neutral, APPROVATO CON RISERVE, V-1/V-2/V-3 COSMETICHE, uguali a R-1029BOT-1/3/2). Non cita nemmeno la V-3 COSMETICA della verifica esterna (uguale a R-1029BOT-3/1). Non ci sono riserve nuove: manca solo la fonte. Si sistema aggiungendo l'id al fine-task.
- Processo: dopo il push serve un nuovo giro del bot sulla nuova head (etichetta `verifica`). Il check resterà neutral: decide l'operatore (il suo «Mergia tutte» è già registrato).

**Rischi esclusi (cosa NON ho verificato)**
- Suite completa sull'albero unito non lanciata. Motivo: tutti i file di codice sono identici byte per byte a main (già revisionato sulle sue PR), salvo i due file del bot, che main non tocca.
- Se il bot vero segue la regola nuova non si può provare qui: serve un giro reale dopo il merge (è la V-1 della verifica esterna).
- Contenuto di handoff, ultimo_report e diff_sessione non revisionato: li riscrivi tu nel fine-task.

**Memoria**
Riga scritta con Edit in /tmp/claude-0/s/503663808920/scratchpad/wtbot/.claude/agents/memoria_revisore.md: `#1067-BOT-merge — 2026-12-19 — APPROVATO CON RISERVE — …`, più una lezione datata (cercare anche il verdetto del bot sull'head della PR che si aggiorna). Il file è modificato ma non in staging (stato MM): va aggiunto all'indice prima del commit, e il marcatore va rifatto con `bash scripts/segna_review_ok.sh` sul diff finale. Come chiesto, non ho committato e non ho lanciato commit_memoria_revisore.sh.

Effetto collaterale innocuo: per la prova di mutazione ho fatto `git write-tree`, che scrive un oggetto albero nel database di git ma non tocca ref né indice. La copia usata per la prova sta in /tmp/claude-0/s/503663808920/scratchpad/mut1067.


Merge fee991b0 — merge di main 807090e7 (dopo la #528): nessun file del perimetro di review (solo `reports/`, memoria del revisore e bacheca), revisore non richiesto.

## §5 DELTA TEST DEL MOTORE

- Nessuna modifica a `gas.py` né ai test del kernel.
- Dopo il merge di main (19-12, 809d23a9): `tests/test_unit_verifica_bot.py` + `tests/test_unit_handoff_check.py` `1086 passed in 20.01s`; prova di mutazione del revisore #1067-BOT-merge (col prompt di main il test della #494 fallisce).
- `tests/test_unit_verifica_bot.py`: 1041 → 1042 passed (test nuovo `test_494_gravita_di_una_verifica_vecchia_nel_corpo`), 0 FAIL.

## §6 STATO CI

Run sul branch al momento della scrittura (`gh api repos/Gasss23/Gas/actions/runs?branch=claude/bot-gravita-maiuscola`):

```
50429444662 verifica-bot 35352a11 completed success
50429441483 CI 35352a11 completed success
50255478903 verifica-bot ad8cd47d completed success
```

- 35352a11 (fine-task dopo il primo merge di main): CI success (unit-suite, handoff-check); check `verifica-bot` neutral (macchina del bot), verdetto APPROVATO CON RISERVE con sole cosmetiche già note.
- 809d23a9 (primo merge di main): nessuna run su questo SHA (pushato insieme a 35352a11, testato nell'albero di 35352a11).
- ad8cd47d (fine-task del 18-12): CI success.
- 608de609, a45f30be, 736e01ab, 8bb4b398: testati sulle teste dei loro giri (vedi la storia degli handoff).
- fee991b0 (secondo merge di main) e il commit di fine-task di questo giro: run non ancora disponibile alla scrittura dell'handoff.

## §7 RISERVE APERTE

- Bot sull'head ad8cd47d (pullrequestreview-6407072836, neutral, APPROVATO CON RISERVE): V-1/V-2/V-3 COSMETICHE = R-1029BOT-1/3/2. Verifica esterna (issuecomment-7834737823): V-1 BASSA (solo un'istruzione al modello, si vedrà sui giri veri), V-2 BASSA (una gravità tra «» passa ovunque fuori da parentesi anche se riferita a un finding aperto: compromesso dichiarato), V-3 COSMETICA = R-1029BOT-3/1.
- R-1067BOTm-1 COSMETICA: sistemata nello stato in questo commit.
- R-1029BOT-1 COSMETICA: il test «il bot cita la regola» lavora solo sul testo appiattito, non sulle righe del prompt reso.
- R-1029BOT-2 COSMETICA: commento superato nel test.
- R-1029BOT-3 COSMETICA: «a metà frase» contro l'esempio a fine frase; «scritta così» poco chiaro.
- Chiuse: R-1024BOT-1, R-1026BOT-1 (BASSE) e le cosmetiche della #1024-BOT e #1026-BOT.
- Limiti: la regola vale dal merge; caso preesistente del bot che cita righe di test con la gravità maiuscola tra virgolette dritte su una riga a sé.

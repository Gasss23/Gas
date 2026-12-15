# HANDOFF — Dossier di fine sessione

**Sessione:** 2026-12-15 — Bot: R-991BOT-1 e forma fissa delle citazioni (PR #485, sotto-chat di M1)

---

## §0 DECISIONI UMANE RICHIESTE

1. Merge della PR #485 (https://github.com/Gasss23/Gas/pull/485). Numero e URL vengono dall'API (`gh api repos/Gasss23/Gas/pulls`, POST di questo giro). La PR tocca la macchina del bot, quindi il check è neutral e il merge lo decide l'operatore, tramite M1 (CLAUDE.md §10).

---

## §1 SCOPE & ESITO FETTE

- **Fetta 1 — R-991BOT-1** (chiusura decisa da M1): `FATTA` (e18143b8). `merge_autonomo` dice no con un a capo nascosto seguito da testo, con un commento HTML o con un tag che va a capo, cercati sul testo grezzo.
- **Fetta 2 — forma fissa delle citazioni nel prompt** (V-2 del bot sulla #480 su 88e455d3): `FATTA` (e18143b8). Un test controlla che nessuna riga del prompt sembri un titolo.
- **Fetta 3 — test sull'uid dell'orfano del backup**: `DEFERITA` — `_togli_provvisorio_orfano` arriva con la #482, non ancora mergiata. Va in una PR dopo il suo merge.
- **Fetta 4 — 4 BASSE del secondo passaggio di M1 sulla #482**: `DEFERITA` — stessa ragione e stessa PR della fetta 3.

---

## §2 GIT DIFF --STAT (sessione)

```
 .claude/agents/memoria_revisore.md |   6 ++++++
 .github/workflows/verifica-bot.yml |   5 +++++
 reports/diff_sessione.md           |  22 ++++++++++++++++------
 reports/handoff.md                 | n/d
 reports/stato_progetto.md          |  24 +++++++++++++++---------
 reports/ultimo_report.md           |  58 ++++++++++++++++++++++++++++++++++++++++++++++------------
 scripts/bot_esito.py               |  17 +++++++++++++++++
 tests/test_unit_verifica_bot.py    |  63 +++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++
```

NB (regola «n/d»): il conteggio di `reports/handoff.md` non si può misurare mentre lo si scrive. Per questo la sua riga dice n/d e la riga di totale è tolta. Gli altri conteggi vengono da `git diff --cached --stat=400 d441e4d4` con i report in stage. La base è il merge-base con main dopo il riallineamento.

## §3 GIT LOG --ONELINE (sessione)

```
f1bd0f7b fix(bot): V-1 del bot sulla #485 — _A_CAPO_NASCOSTO cercata anche sul testo pulito (un tag spezzato da un invisibile diventa un <br> vero)
ca4ec8b9 chore(revisore): memoria review #994 — APPROVATO
7b2cc863 Merge di origin/main d441e4d4 (#484, solo documenti) nel ramo della #485: stato unito a mano (regola 3), log di sessione del ramo
32681e82 docs(fine-task): #485, report, stato e handoff con i verdetti #992-BOT e #993-BOT
e18143b8 fix(bot): R-991BOT-1 — merge autonomo «no» con un a capo nascosto (\r, VT, FF, NEL, U+2028/U+2029 seguiti da testo) o un tag HTML che va a capo; prompt: i finding passati si citano come «V-1 della verifica esterna #N», mai a inizio riga (falsi rossi #479 e #480)
d402d48b chore(revisore): memoria review #993 — APPROVATO
58a53cd5 chore(revisore): memoria review #992 — APPROVATO CON RISERVE
```

NB: il commit di fine-task che contiene questo file non compare in questo log, per costruzione. 32681e82 è il fine-task del primo giro. 7b2cc863 è il merge di origin/main d441e4d4 (#484, solo documenti): stato unito, log di sessione del ramo tenuti, nessun file del perimetro.

## §4 VERDETTO DEL REVISORE (per commit motore)

Due commit toccano la macchina del bot:
- e18143b8, coperto dalla review #992-BOT sul primo diff e dalla #993-BOT sul delta che chiude R-992BOT-1;
- f1bd0f7b, coperto dalla review #994-BOT (V-1 del bot su 32681e82).

Verdetti integrali, incollati:

### Review #992-BOT

## VERDETTO: APPROVATO CON RISERVE

Review #992-BOT. Ramo `claude/bot-citazioni-r991`, diff staged sopra ffa92163: 3 file, +73/−0, sha256 7a028f7c. L'indice coincide con il working tree e l'hash era lo stesso prima e dopo la review. Letture fatte: CLAUDE.md (sez. 5, 8, 10), lo stato del progetto (#480) e la memoria, comprese le righe #990-BOT e #991-BOT che stanno sul ramo della #480.

**Elementi del diff esaminati**

1. `scripts/bot_esito.py:766` — la nuova `_A_CAPO_NASCOSTO`.
   - Rischio: chiude R-991BOT-1 senza togliere il merge autonomo ai verdetti puliti veri? Esito: **ok**.
   - Cache rifatta: 290 verdetti, di cui 3 APPROVATO puliti. La mia regex del #991 avrebbe tolto il merge autonomo alla #459 (2659f842, `<file>`). Con la nuova restano True tutti e 3 (#459, #468, #481).
   - La nuova scatta su 2 verdetti su 290, entrambi APPROVATO CON RISERVE, che citano `<!--` (#409 35c67d25, #449 4bec7c2d). La vecchia scattava su 82 su 290.
   - Sonde che danno merge False con `decidi` APPROVE: `<br>`, `</p>`, `\r`, `\r\r\n`, `<DIV x>`, `<details>`, `` `<br>` `` tra backtick, `0<p<1`. È il lato prudente.
   - Sonde che restano True: CRLF, `\r` in fondo, `<h7>`, `<wbr>`, `<img>`, `&#13;`, `&#x2028;`, `\x1c`, `<branch>`/`<param>`/`<thr>`. Nessuna è un vettore: il testo pubblicato sta in un recinto ``` passato da `_mostra_invisibili` (contesto: `scripts/bot_esito.py:845`). Lì i tag si vedono come testo e VT, FF, NEL, U+2028 e U+2029 diventano `<U+XXXX>`. L'unico a capo che si vede davvero è il `\r` da solo: `_invisibile` lo esclude (`scripts/bot_esito.py:529`) e CommonMark lo tratta come fine riga. Tag e controlli sono quindi prudenza sul significato, come ha deciso M1.
   - Tempo lineare: 80k caratteri in ≤0,016 s.

2. `scripts/bot_esito.py:792` — il controllo sul testo grezzo prima di `_senza_invisibili`.
   - Rischio: ordine sbagliato, perché la pulizia toglierebbe i Cc, Zl e Zp. Esito: **ok**.
   - Mutante «controllo dopo la pulizia»: falliscono **5** test (VT, FF, NEL, U+2028, U+2029), non 6 come nella tua tabella. Rifatto anche su tutta la suite verifica_bot + gasmerge: sempre 5.
   - Sono uccisi anche «senza `\b`», «senza commento», «senza `/`» e «senza `re.I`».
   - Unico chiamante di `merge_autonomo`: `scripts/bot_esito.py:945`.

3. `.github/workflows/verifica-bot.yml:166` — la regola nuova del prompt (righe 166-170).
   - Rischio: conflitto con la #480 o con il parser. Esito: **ok**.
   - Il prompt è più severo di `_RIGA_TITOLO` (`scripts/bot_esito.py:111`): «1. Verifica esterna» non è un titolo per il parser, ma il prompt lo vieta comunque.
   - YAML valido; tutte le righe aggiunte sono ≤100 caratteri (conteggio in caratteri).
   - La patch si applica pulita sopra la #480 (88e455d3) e lì passano 1135 test (1115 + 20).

4. `tests/test_unit_verifica_bot.py:2068` (`NASCOSTI_991`), `tests/test_unit_verifica_bot.py:2103` (segnaposto e CRLF), `tests/test_unit_verifica_bot.py:1189` (prompt).
   - Rischio: test che non provano la causa. Esito: **ok**. Il caso con la controprova (stesso testo senza la riga dà merge True) isola davvero il controllo.
   - Sull'indice esportato: 1071 passed; `test_unit_esecutore` 123 passed. Nessuna delle 8 fixture vere in `tests/dati_verifica_bot` fa scattare la regex.

5. `.github/workflows/verifica-bot.yml:169` e `tests/test_unit_verifica_bot.py:2066` — righe che possono attirare un falso rosso. Esito: **riserva** (R-992BOT-1 qui sotto).

**Riserve**

- **R-992BOT-1 (BASSA)**: due righe del diff, dopo alcuni segni, cominciano con «verifica esterna».
  - Sono `"verifica esterna" (falsi rossi …` nel prompt e `# «VERIFICA ESTERNA», dopo un a capo …` nel commento del test.
  - Il workflow parte con `pull_request_target`, quindi sulla PR di questa fetta il bot usa il prompt di **main**, senza la regola nuova.
  - Se il bot cita quelle righe una per una, come ha fatto sulla #480 a 78ff7991 (righe «  - «- Verifica esterna #478 V-1…»», verificato nella cache), `_RIGA_TITOLO` le legge come titoli fuori formato. Risultato: COMMENT definitivo su quello SHA.
  - Correzione provata in copia: ho riformattato le due righe in modo che «con "verifica esterna"» e «comincia con «VERIFICA ESTERNA»» stiano a metà riga. Dopo, il PROMPT non contiene più titoli, la riga più lunga è di 95 caratteri, il test del prompt passa (lavora sul testo con gli spazi uniti) e la suite dà 1071 passed.
  - Facoltativo: un test con `assert not be._RIGA_TITOLO.search(PROMPT)`.

- **COSMETICHE**:
  - La lista dei tag è fissata dai test solo per br, p, li e div: i mutanti che tolgono ul, `h[1-6]` o details sopravvivono. Basterebbe un parametro sull'intera lista.
  - La tabella dei mutanti dice 6 per «dopo la pulizia», ma sono 5.
  - Né la docstring di `merge_autonomo` né la frase «NO, ci sono riserve» di `componi_corpo` nominano la causa nuova. La frase imprecisa c'era già, come per R-976BOTM-1.

**Non verificato**

- La resa nel browser di U+2028, VT, FF e NEL non l'ho controllata: nel corpo pubblicato diventano comunque `<U+XXXX>`.
- Non ho visto il comportamento del bot vero su questa PR: non si riproduce qui.
- Non ho eseguito la suite intera del kernel: ho eseguito solo verifica_bot, gasmerge ed esecutore, perché il diff non tocca gas.py, brains/ o modules/.
- Il test dell'orfano del backup (#482) è fuori da questo diff, come dichiarato.

**Note**

- La memoria è committata da `scripts/commit_memoria_revisore.sh`: commit 58a53cd5 sopra ffa92163, quindi HEAD si è spostato. Il diff staged è rimasto uguale (7a028f7c).
- Ho aggiunto una lezione in memoria: cercare nel diff le righe che rispondono a `^\W*verifica esterna`.
- Ricordati di scrivere in `reports/stato_progetto.md` la chiusura di R-991BOT-1, che oggi nello stato non c'è.
- Il worktree `/tmp/claude-0/s/018909214455/scratchpad/wt480` è tuo e non l'ho toccato. I miei file temporanei sono in `/tmp/claude-0/s/018909214455/scratchpad/rev992`.

---

### Review #993-BOT

## VERDETTO: APPROVATO

Review #993-BOT: controllo del delta rispetto alla #992-BOT. Ramo `claude/bot-citazioni-r991`, diff staged sopra 58a53cd5: 3 file, +81/−0, sha256 del diff staged c043e3b9. L'indice coincide col working tree (nessuna modifica fuori dallo staging). Prima della review ho letto CLAUDE.md (sez. 5, 8, 10), `reports/stato_progetto.md` e la mia memoria.

**Elementi del diff esaminati**
- `.github/workflows/verifica-bot.yml:166` — nuova regola del prompt sulla forma delle citazioni. Rischio: che una riga del prompt sembri un titolo quando il bot la cita. Ho riletto il PROMPT così come lo produce lo YAML e l'ho passato a `_RIGA_TITOLO`: zero titoli. Esito: ok.
- `.github/workflows/verifica-bot.yml:169` — la riga ora comincia con «parole "verifica esterna"…», quindi `^\W*VERIFICA ESTERNA\b` non risponde più. R-992BOT-1 è chiusa. Ho cercato `^.\W*verifica esterna` in tutto il diff, righe aggiunte e di contesto: nessun risultato. Esito: ok.
- `.github/workflows/verifica-bot.yml:170` — «mai tag HTML come <br> o <p>». Rischio: `_A_CAPO_NASCOSTO` trova nel prompt «<br» e «<p», quindi un verdetto del bot che cita questa riga perde il merge autonomo. È il lato prudente: decide l'operatore, nessun merge sbagliato. In pratica non pesa, perché le PR sulla macchina del bot sono già `neutral`. Esito: ok (solo osservazione, non è una riserva).
- `tests/test_unit_verifica_bot.py:1200` — `assert not be._RIGA_TITOLO.search(PROMPT)`. Rischio: un'asserzione che non uccide niente. Mutante «prompt con riga che comincia con "verifica esterna"» → 1 failed, quindi l'asserzione funziona. Esito: ok.
- `tests/test_unit_verifica_bot.py:2069` — commento di `NASCOSTI_991` riformattato. Rischio: che una riga sembri ancora un titolo. Ora la riga comincia con «# parole del titolo», quindi non risponde. Esito: ok.
- `tests/test_unit_verifica_bot.py:2089` — un caso per ciascun tag di `_A_CAPO_NASCOSTO`, con la controprova senza la riga (stesso verdetto, merge autonomo True). Rischio: lista dei tag senza test, cioè la mia cosmetica del #992. Mutanti rifatti da me (file ripristinati, `cmp` ok): senza ul → 1 failed, senza h[1-6] → 2 failed, senza details → 1 failed, senza th (thead resta) → 1 failed. Tutti uccisi. Esito: ok, la cosmetica del #992 sulla lista è chiusa.
- `scripts/bot_esito.py:766` e `scripts/bot_esito.py:792` — invariati rispetto al #992 (controllo sul testo grezzo prima di `_senza_invisibili`). Li ho controllati di nuovo solo come contesto. Esito: ok.

**Prove eseguite da me** (sull'indice esportato in /tmp/claude-0/s/018909214455/scratchpad/idx993)
- `test_unit_verifica_bot.py` + `test_unit_gasmerge.py`: 1101 passed, come hai dichiarato.
- Righe aggiunte: nessuna supera i 100 caratteri e nessuna risponde a `_RIGA_TITOLO`.
- Lo YAML si carica e non ci sono espressioni `${{ }}` nuove: nessuna nuova superficie di injection in `pull_request_target`.

**Wall of Shame e guardrail**: il diff non tocca il motore (gas.py, brains/, modules/). Niente slicing della history, niente simulazione dei tool, i provider non sono toccati. Il test di round-trip agentico (sez. 7) non serve.

**Rischi esclusi (non verificati)**
- Comportamento reale del bot su questa PR non verificato: usa il prompt di main (`pull_request_target`) e potrebbe riscrivere a modo suo una citazione, mettendo all'inizio di una riga il testo citato nella docstring di `tests/test_unit_verifica_bot.py:1189` («- Verifica esterna #478 V-1: VERO»). Non si può riprodurre in dev. Il rischio residuo è un falso rosso, quindi la decisione va all'operatore, mai un merge sbagliato.
- Suite del kernel non rieseguita: il diff non tocca il motore.

**Note per il fine-task (non sono riserve nuove)**
- Le cosmetiche del #992 (docstring di `merge_autonomo` e frase «NO, ci sono riserve» in `componi_corpo`, che non nominano la causa nuova) restano aperte. Come hai detto, vanno tracciate nello stato.
- R-992BOT-1 e R-991BOT-1 vanno chiuse nello stato.
- Correzione da riportare: il mutante «dopo la pulizia» dà 5 failed, non 6.

**Memoria**: aggiunte la riga contatore #993-BOT e una lezione (sondare il PROMPT reso da YAML contro OGNI rilevatore di bot_esito, non solo quello della fetta). Commit atomico d402d48b con `scripts/commit_memoria_revisore.sh`. Lo staging è intatto: 3 file, sha256 c043e3b9 uguale a prima.

File rilevanti:
- /home/user/Gas/.github/workflows/verifica-bot.yml
- /home/user/Gas/tests/test_unit_verifica_bot.py
- /home/user/Gas/scripts/bot_esito.py
- /home/user/Gas/.claude/agents/memoria_revisore.md

---

### Review #994-BOT

## VERDETTO: APPROVATO

Review #994-BOT. È un delta sulla PR #485, ramo `claude/bot-citazioni-r991`: 2 file staged, +4/−0. L'indice coincide col working tree e lo sha256 del diff staged è e4d92913, uguale prima e dopo la review. Prima di revisionare ho letto CLAUDE.md (sez. 5, 8, 9, 10), reports/stato_progetto.md e la mia memoria (fino al #993-BOT).

**Elementi del diff esaminati**
- `scripts/bot_esito.py:795` — Aggiunge un secondo `_A_CAPO_NASCOSTO.search` sul testo già passato da `_senza_invisibili`.
  - Rischio esaminato: il nuovo controllo potrebbe creare falsi positivi o lasciare buchi.
  - Ho confrontato HEAD e indice sugli stessi casi. Passano da merge True a False solo i tag e i commenti spezzati da un invisibile: «<b​r>», «<⁠p>», «</​p>», «<!​--», soft hyphen, selettore U+FE0F, bidi U+202E. Restano True «<​branch>», «<​file>» e «b + U+0301 + r» (Mn non viene tolto).
  - Il primo controllo sul testo grezzo serve ancora: VT, FF, NEL, U+2028 e U+2029 sono tolti dalla pulizia e il secondo non li vedrebbe più.
  - Esito: ok.
- `tests/test_unit_verifica_bot.py:2085` e `tests/test_unit_verifica_bot.py:2086` — Due casi nuovi in `NASCOSTI_991`.
  - Rischio esaminato: test che non distinguono il codice nuovo dal vecchio.
  - Ho rifatto il mutante «senza secondo controllo» sull'indice esportato: 2 failed, proprio sull'asserzione di `tests/test_unit_verifica_bot.py:2100`. Poi ho ripristinato il file (cmp ok).
  - Esito: ok.
- Contesto: `scripts/bot_esito.py:792` (controllo sul grezzo, invariato) e `scripts/bot_esito.py:533` (`_senza_invisibili`, toglie Cf/Cn/Co/Cs/Zl/Zp e i Cc tranne \n\r\t). L'ordine grezzo → pulizia → pulito è corretto.

**Prove**
- verifica_bot + gasmerge sull'indice esportato: 1103 passed.
- Il merge 7b2cc863 tocca solo reports/stato_progetto.md rispetto a 32681e82. Rispetto a main d441e4d4, il codice coincide con i 3 file approvati al #993.
- Nessuna riga del diff risponde a `^\W*verifica esterna` (lezione R-992BOT-1). `git diff --check` è pulito.
- Wall of Shame non toccato: niente history, niente tool simulati, nessun guardrail del motore coinvolto. La modifica va dal lato prudente: nel dubbio il merge lo decide l'operatore.

**Note (non bloccanti)**
- COSMETICA: il commento del blocco a `scripts/bot_esito.py:764` dice ancora «nel testo GREZZO», mentre ora il controllo gira anche sul testo pulito. Si può unire alla cosmetica già aperta sulla docstring di `merge_autonomo` (dal #992).
- Osservazione su codice che c'era già prima (#992), dal lato prudente: sul testo grezzo un invisibile subito dopo un nome di tag fa da `\b`. Per esempio «<p​ath>» dà merge False già a HEAD. Non viene da questo delta.

**Cosa NON ho verificato**
- La unit-suite completa: ho lanciato solo verifica_bot + gasmerge, perché il delta tocca solo `bot_esito.py` e i suoi test.
- Il comportamento del bot dal vivo sulla PR: gira col prompt di main tramite pull_request_target, non riproducibile qui.
- La cache dei 290 verdetti reali del #992: qui non è disponibile. Il secondo controllo cambia l'esito solo se c'è un invisibile dentro il nome di un tag o di un commento, caso raro.

**Memoria**
- Ho aggiunto la riga #994-BOT e una lezione in /home/user/Gas/.claude/agents/memoria_revisore.md: un rilevatore di forme messo sul testo grezzo va ripetuto anche sul testo pulito.
- Commit ca4ec8b9 con `scripts/commit_memoria_revisore.sh`. Ora HEAD è ca4ec8b9 e il diff staged (2 file, sha e4d92913) è intatto, pronto per `scripts/segna_review_ok.sh`.

File rilevanti:
- /home/user/Gas/scripts/bot_esito.py
- /home/user/Gas/tests/test_unit_verifica_bot.py
- /home/user/Gas/.claude/agents/memoria_revisore.md

## §5 DELTA TEST DEL MOTORE

- `tests/test_unit_verifica_bot.py` + `tests/test_unit_gasmerge.py`: 1051 passed su main (ffa92163; d441e4d4 è solo documenti), poi 1103 passed sul ramo, cioè +52.
- Uscita reale sull'head f1bd0f7b con i report in stage: `1103 passed in 35.64s`.
- Kernel e motore non toccati: il diff riguarda solo `scripts/bot_esito.py`, il prompt del workflow e i loro test.
- Mutanti uccisi:
  - senza controllo: 13 al #992; con i casi per tag aggiunti al #993 sono 43 (V-2 della verifica esterna);
  - controllo dopo la pulizia: 5;
  - senza gli a capo strani: 7;
  - `\r` qualsiasi: 2;
  - senza commenti: 2;
  - senza chiusure: 2;
  - senza `\b`: 1;
  - senza ul: 1; senza h[1-6]: 2; senza details: 1;
  - prompt con una riga-titolo: 1;
  - senza il secondo controllo, sul testo pulito: 2.

## §6 STATO CI

Run del ramo alla scrittura, dall'API (`gh api repos/Gasss23/Gas/actions/runs?branch=claude/bot-citazioni-r991&per_page=4`; `gh run list` non è disponibile qui, solo REST):

```
completed	success	Bot: R-991BOT-1 (merge autonomo «no» con un a capo nascosto) e forma f	verifica-bot	claude/bot-citazioni-r991	pull_request_target	49625721796	32681e82
completed	skipped	Bot: R-991BOT-1 (merge autonomo «no» con un a capo nascosto) e forma f	verifica-bot	claude/bot-citazioni-r991	pull_request_target	49625702986	32681e82
in_progress	null	docs(fine-task): #485, report, stato e handoff con i verdetti #992-BO…	CI	claude/bot-citazioni-r991	push	49625696161	32681e82
completed	skipped	Bot: R-991BOT-1 (merge autonomo «no» con un a capo nascosto) e forma f	verifica-bot	claude/bot-citazioni-r991	pull_request_target	49625356533	e18143b8
```

Mappatura commit → run:
- 58a53cd5, d402d48b: nessuna run su questi SHA. Sono stati pushati insieme a e18143b8.
- e18143b8: CI 49625347615, fuori dall'elenco qui sopra, che mostra le ultime 4. Bot 49625356533 skipped: l'etichetta è stata messa dopo il fine-task.
- 32681e82 (fine-task del primo giro): CI 49625696161, con `handoff-check` success e `unit-suite` in corso alla scrittura. Bot 49625721796: Bot neutral, APPROVATO CON RISERVE, con V-1 BASSA chiusa da f1bd0f7b (vedi §7).
- 7b2cc863, ca4ec8b9, f1bd0f7b e il commit di fine-task: run non ancora disponibile alla scrittura dell'handoff (non ancora pushati).

## §7 RISERVE APERTE

- COSMETICHE (#992-BOT, #994-BOT): la docstring di `merge_autonomo` e la frase «NO, ci sono riserve» di `componi_corpo` non nominano la causa nuova. Il commento del blocco di `_A_CAPO_NASCOSTO` dice ancora «nel testo GREZZO».
- Verdetti su 32681e82:
  - Bot, V-1 BASSA: tag spezzato da un invisibile. Chiusa da f1bd0f7b.
  - Verifica esterna (commento 7746957854):
    - V-1 MEDIA, conflitto con main: chiusa dal merge 7b2cc863;
    - V-2 BASSA, numero del mutante: corretta nel §5;
    - V-3 BASSA = rischio residuo qui sotto;
    - V-4 COSMETICA = la prima voce.
- Limite dichiarato, dal lato prudente: tolgono il merge autonomo
  - un segnaposto che comincia con un nome di tag seguito da un confine («<main-x>»);
  - la riga del prompt che cita «<br> o <p>», se il bot la ricopia.
- Rischio residuo: su questa PR il bot usa il prompt di main e potrebbe citare a inizio riga un esempio dei test, con il falso rosso «verdetto ambiguo». Decide l'operatore, mai un merge sbagliato.
- Fuori da questa PR, per dopo il merge della #482:
  - il test sull'uid dell'orfano;
  - le 4 BASSE di M1: SIGTERM tra `signal.signal` e `prima[sg]`; nessun avviso nel ripristino; test mancanti (provvisorio recente che resta, orfano link o di altro uid, unlink che fallisce, dev/ino cambiato); una riga di docstring lunga.

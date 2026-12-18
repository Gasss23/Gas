# HANDOFF — Dossier di fine sessione

**Sessione:** 2026-12-17 — CRM: deal forex sbagliato tolto dal CRM del Mac (decisione 27); main 57bb9871, 3004caf0 (#492), 3cd44faf (#495) 1ec9cf8e (#488, #496) e 6fe062ed (#497) uniti nella PR #493 (chat CRM)

---

## §0 DECISIONI UMANE RICHIESTE

1. Merge della PR #493 (https://github.com/Gasss23/Gas/pull/493): report, stato e memoria del revisore, nessun codice nuovo rispetto a main. Col merge autonomo esteso (CLAUDE.md §10, decisione del 17-12) la mergia l'agente se il bot dà success con sole riserve BASSE o COSMETICHE, CI verde, nessun conflitto e token non admin; con una MEDIA o ALTA decide l'operatore. Non è una fetta di sicurezza (solo documenti).
2. Sul Mac (anche per #495 e #497 bot Telegram, #488 compito in sottofondo, #496 server voce): `git pull` in `~/Gas`, riavvio di server voce e ascolto (`launchctl kickstart -k`), bot Telegram spento e riacceso (uno solo). R-1004-2, dettagli in «Da fare sul Mac» dello stato.
3. Le cifre del deal CPA e di quello misto rebate + CPA, all'agente in chat, quando ci sono.

---

## §1 SCOPE & ESITO FETTE

- **Fetta 1 — Deal forex sbagliato tolto**: `FATTA`. Comando una tantum (transazione e diario del CRM), provato su un database di prova poi cancellato; toglie solo quel deal, solo se spento e mai usato da un cliente. Verificato con `deal-elenco` incollato dall'operatore in chat il 17-12: restano 2 deal rebate. Chiude la V-1 BASSA del bot sulla #493.
- **Fetta 2 — Merge di main 57bb9871** (la #493 era in conflitto dopo #487 e #489): `FATTA`, f98068e7, review #1004-MERGE-CRM APPROVATO CON RISERVE. Log di sessione tenuti dal ramo (regola 3).
- **Fetta 2bis — Merge di main 3004caf0** (#492, solo documenti: CLAUDE.md §10, bacheca, stato): `FATTA`, aceb20cd, senza review (nessun file del perimetro). Serve perché il ruleset `main-lock` ha `strict=true`: il merge su 7024151b è stato rifiutato con «3 of 3 required status checks are expected» (ramo indietro). Il sottotitolo «Mergiate dal 10 al 17-12» chiude la V-1 COSMETICA del bot su 7024151b; la V-2 COSMETICA (stato oltre le 100 righe) resta per la prossima pulizia.
- **Fetta 2ter — Merge di main 3cd44faf** (#495, firme a voce: porta `modules/telegram/bot.py` e i suoi test, identici a main): `FATTA`, 53c8d429, review #1005-MERGE-CRM APPROVATO CON RISERVE. Conflitti: log di sessione dal ramo, memoria del revisore in unione, stato con «PR aperte» dall'API e verdetto finale del bot sulla #495. Riserve R-1005-1/2 nello stato; §0 qui allineato alla regola estesa (V-1 BASSA del bot su 0296d288).
- **Fetta 2quater — Merge di main 1ec9cf8e** (#488 compito in sottofondo, #496 token di sessione del server voce; file del perimetro identici a main): `FATTA`, 6fa44344, review #1008-MERGE-CRM APPROVATO CON RISERVE (R-1008-1 BASSA, riportata nello stato). Chiude la V-1 MEDIA (PR in conflitto con main) e la V-2 BASSA (#488 tra le aperte) del bot su c25db95e. Prima, in c25db95e: IP d'esempio della review #1005 sostituito con «<IP-redatto>» (gate IP).
- **Fetta 2quinquies — Merge di main 6fe062ed** (#497 firme a voce; `modules/telegram/bot.py` e test identici a main): `FATTA`, 87c2cb22, review #1010-MERGE-CRM APPROVATO CON RISERVE (R-1010-1/2/4 BASSE, R-1010-3 COSMETICA, nello stato). Chiude la V-1 MEDIA (conflitto) e la V-2 BASSA (#497 tra le aperte) del bot su dedc796e; la V-3 BASSA (lo SHA ee90aa80 nel §3 e nel §6 è un albero, non un commit) è corretta in 6b1d6131.
- **Fetta 3 — Stato del progetto**: `FATTA`. Riserve R-1004-1/2/3 e cosmetiche della review #1004 portate nello stato.
- **Fetta 4 — Note del bot sulla #493 su 667689d2**: `FATTA`. V-1 chiusa (fetta 1); V-2 COSMETICA falsa (la regola «Fatti sul Mac dell'operatore» è in CLAUDE.md riga 29, nel §3, conferma del revisore #1004); V-3 COSMETICA chiusa (riga «Ultimo aggiornamento»).
- **Fetta 5 — Comando «togli deal» nel CRM**: `SALTATA` — scelta dell'operatore.
- **Fetta 6 — Deal CPA e misto rebate + CPA**: `DEFERITA` — in trattativa.

---

## §2 GIT DIFF --STAT (sessione)

```
 .claude/agents/memoria_revisore.md |  8 ++++++
 reports/diff_sessione.md           | 25 +++++-------------
 reports/handoff.md                 | n/d
 reports/stato_progetto.md          | 54 ++++++++++++++++++++++++--------------
 reports/ultimo_report.md           | 34 +++++++++++-------------
```

NB: regola «n/d»: il conteggio di `reports/handoff.md` non si può misurare mentre il file si sta scrivendo, quindi la sua riga dice `n/d` e la riga del totale è tolta. Base: `6fe062ed5800e22bf1de3522568a06f1a4dbefc7` (main, merge della #497), merge-base del ramo dopo 87c2cb22.

## §3 GIT LOG --ONELINE (sessione)

```
87c2cb22 Merge origin/main (6fe062ed, #497) nel ramo della #493
dedc796e docs(fine-task): #493 riallineata a main 1ec9cf8e (#488, #496), riserve R-1008 e verdetto del bot su c25db95e nello stato
6fa44344 Merge origin/main (1ec9cf8e, #488 e #496) nel ramo della #493
c25db95e docs(fine-task): IP d'esempio della sonda #1005 sostituito con <IP-redatto> (gate IP)
6b1d6131 docs(fine-task): #493 riallineata a main 3cd44faf (#495), riserve R-1005 nello stato, §0 alla regola estesa
53c8d429 Merge origin/main (3cd44faf, #495) nel ramo della #493
0296d288 docs(fine-task): #493 riallineata a main 3004caf0 (#492), run su 7024151b nell'handoff
aceb20cd Merge origin/main (3004caf0, #492) nel ramo della #493
7024151b docs(fine-task): merge di main nella #493, riserve della review #1004 nello stato, pull del Mac da fare
f98068e7 Merge origin/main (57bb9871) nel ramo della #493
667689d2 docs(fine-task): report del deal forex sbagliato tolto dal CRM del Mac (PR #493, senza cifre)
602b2ca1 docs(stato): deal forex sbagliato tolto dal CRM del Mac il 17-12 (comando una tantum; cifre solo nel CRM)
```

NB: il commit di fine-task che contiene questo file non compare in questo log, per costruzione. Il suo hash è nel `git log` del branch dopo il push.

## §4 VERDETTO DEL REVISORE (per commit motore)

Nessun diff motore della sessione rispetto a main. Il merge f98068e7 portava file del perimetro da main (bot Telegram, cancello, test) e ha avuto la review qui sotto, incollata integrale. Le righe di `reports/stato_progetto.md` citate nella #1004 sono quelle di f98068e7: i commit dopo le spostano di poche righe. Il merge 53c8d429 (#495, `modules/telegram/bot.py` e test) ha la sua review, #1005, incollata integrale dopo la prima; il merge 6fa44344 (#488 e #496: gas.py, sottofondo, server voce, test) ha la #1008, incollata per terza; il merge 87c2cb22 (#497: bot Telegram e test) ha la #1010, incollata per quarta (senza le note operative per l'agente che il revisore ha scritto fuori dal verdetto).

### Review #1004-MERGE-CRM (APPROVATO CON RISERVE, merge f98068e7 di main 57bb9871, sha256 cfc60472)

## VERDETTO: APPROVATO CON RISERVE

Review #1004-MERGE-CRM (chat CRM). Il numero è quello libero: #998-#1003 sono già usati su altri rami. Oggetto: il merge in corso di origin/main 57bb9871 in `claude/nifty-galileo-3k7kbm` (PR #493, HEAD 667689d2, base 888fb5b3). Diff staged: 8 file, +713/−14, sha256 cfc60472, uguale prima e dopo la review.

Letture obbligatorie fatte: CLAUDE.md (sezioni 3, 5, 8, 9, 10), lo stato (sezioni toccate) e la memoria del revisore (lezioni sui merge e su R-924CRM-1).

**Elementi del diff esaminati**
- `modules/telegram/bot.py:120` — è il segno `_filtro_rete_rotto_detto`, letto e scritto senza lock (V-1 della #483). Rischio esaminato: che il file arrivato da main sia stato alterato nella risoluzione. Esito: **ok**. Il blob nell'indice (86b000d2) è uguale a quello di MERGE_HEAD, e la riga dello stato che riporta quella V-1 descrive il codice com'è.
- `modules/telegram/bot.py:1416` — è l'`except` esterno di `_firma_a_voce`, che restituisce False. Rischio esaminato: che sia fedele alla V-3 del bot su 56856e21 riportata nello stato. Esito: **ok**. Un'eccezione dopo un `resolve_approval` riuscito manda davvero il «Procedi» al turno normale, ed è BASSA come dice lo stato. Il ripiego è nella #495.
- `modules/gate/gate.py:902` — è `firmabile_a_voce`, la lista bianca che contiene solo `avvisa_operatore`. Rischio esaminato: un'eccezione propagata (regola §9 di CLAUDE.md). Esito: **ok**. Con `except` restituisce False, quindi si resta ai soli bottoni. Il blob è identico a main (44c449cd).
- `tests/test_unit_telegram_voce.py:1` — è il file dei test della voce, uguale a main. Rischio esaminato: una regressione nell'albero unito. Esito: **ok**. L'ho rilanciato: 127 passed. Su main 57bb9871 la CI è verde (unit-suite e handoff-check success).
- Citazioni di contesto:
  - `reports/stato_progetto.md:108` e `reports/stato_progetto.md:115` — il blocco dei verdetti finali e la riga #489. Esito: **ok**. Li ho confrontati con `pulls/N/reviews` sugli head c9e0a66e, 41a2f8a5, bb330e56 e 56856e21, e con l'esito APPROVATO senza finding sulla #486.
  - `reports/stato_progetto.md:221` — la riga del CRM. Esito: **ok**. Chiude la V-1 del bot sulla #493 col `deal-elenco` incollato dall'operatore. Nessuna cifra.

**I quattro controlli chiesti**
1. **Motore e test**: ogni file del perimetro (gas.py, brains/, modules/, tests/, scripts/, .github/, .claude/) ha nell'indice lo stesso blob di origin/main. Il ramo tocca solo 4 report. L'indice differisce da main solo in stato, handoff, ultimo_report e diff_sessione, e i tre report di sessione sono uguali a HEAD (regola 3).
2. **Memoria**: base e HEAD hanno lo stesso blob (d5077e13), l'indice è uguale a main (289ebb70, +5 righe). Unione esatta, 0 marcatori, nessuna voce in conflitto.
3. **Stato**:
   - Le 3 righe aggiunte da main ci sono tutte. Le due «PR aperte» di #487 e #489 sono tolte correttamente perché mergiate, e la riga delle riserve della #489 è rietichettata.
   - Gli SHA di merge sono confermati via API: 888fb5b3, 5c90f36a, 8232d588, be051c92, 57bb9871.
   - «PR aperte» coincide con l'API (9 PR) e «Su main» ha tutte le PR da #440 a #489.
   - Il contenuto della V-1 della #487 (ElevenLabs) è passato alla V-1 della #489, chiusa nella #495: va bene.
   - Il blocco nuovo sta dopo il titolo della sezione e la struttura «Tutte BASSE…» è la stessa di main.
4. **Privacy**: grep su diff staged, diff del ramo, stato intero e report di sessione: nessun nome del broker, nessuna sigla dei conti, nessuna cifra, niente «per lotto», nessuna email o telefono.

**Riserve (tutte BASSE, da tracciare nello stato)**
- **R-1004-1**: la #483 viene segnata mergiata con «riserve in Riserve aperte», ma arrivano solo la V-1 e la V-2 del bot. I limiti dichiarati nel §7 dell'handoff della #483 (`git show 888fb5b3:reports/handoff.md`) non sono in nessuna riga dello stato:
  - il canale di circa 1,6 bit per simbolo So nel DB (resto di R-991LEZ-1);
  - U+1D159 accettato;
  - Cn che dipende dalla versione Unicode del Python, da controllare sul Mac e sul VPS (V-3 della verifica esterna);
  - NBSP, U+3000, U+2009 e U+200A accettati;
  - ZWJ e keycap rifiutati;
  - i mutanti U+FFA0 ed «elif».

  In più, `reports/stato_progetto.md:114` (riga #472) dice ancora «Ancora aperte dalla #472…» per cose che la #483 chiude. Il buco c'era già su main, ma questo è il merge che dichiara le riserve portate.
- **R-1004-2**: in «Da fare sul Mac» (`reports/stato_progetto.md:202`) manca il pull. L'ultimo SHA registrato del Mac è d1297918 (15-12). Da allora main ha cambiato gas.py, modules/memory/store.py, modules/telegram/bot.py, modules/gate/gate.py e modules/backup/cifrato.py. Servono `git pull` in `~/Gas` e il riavvio di bot Telegram, server voce e ascolto (lezione del 2026-12-11 e CLAUDE.md §3 punto 6). Va messo anche nel riepilogo finale all'operatore.
- **R-1004-3**: la riga «PR aperte» di main sulla #489 diceva «poi verifica esterna e secondo passaggio di M1»; il merge la toglie senza registrare l'esito. Né il secondo passaggio di M1 né la seconda verifica esterna (commento 7818308167: V-2 omoglifi, non dichiarati nel §4g del design) sono nello stato. I loro esiti vivono solo sulla #495, ancora aperta. Basta una riga nella voce #489 tipo «secondo passaggio di M1 e verifica esterna su d87f285c: esiti BASSI, chiusi nella #495 (aperta)». Avviso: la #493 e la #495 riscrivono la stessa riga #489 dello stato, quindi chi mergia per secondo avrà un conflitto.

**Cosmetiche**
- La V-2 del bot sulla #493 è falsa: la regola «Fatti sul Mac dell'operatore» sta in CLAUDE.md riga 29, dentro il §3. Nessuna azione.
- La V-2 della #485 nello stato dice «verdetto su 53aaa598 mai portato nello stato», ma il suo contenuto coincide con la V-2 e la V-3 su 41a2f8a5, già riportate.
- La riga 174 dello stato elenca ancora R-991BOT-1 sotto la #480 come aperta, anche se la #485 l'ha chiusa.
- Handoff, ultimo_report e diff_sessione (tenuti come nel ramo) non descrivono ancora questo merge. Il fine-task deve aggiornare §2, §3 e §6, altrimenti si ripete la V-1 del bot sulla #485.

**Rischi esclusi, cioè non verificati**
- Il kernel completo non l'ho rilanciato. Mi fido del 1396/0 del chiamante perché i file del motore sono identici bit per bit a main, la cui unit-suite è success.
- Lo stato reale del Mac (SHA di `~/Gas`, servizi attivi, la riga di diario «Deal #N tolto») non è verificabile da qui.
- Non ho controllato il testo delle notizie in bacheca.

**Memoria**
In `/home/user/Gas/.claude/agents/memoria_revisore.md` ho aggiunto la riga `#1004-MERGE-CRM` più una lezione (per una PR che sta nella base, il §7 da confrontare è quello dell'handoff della base). L'ho scritta con Edit e l'ho lasciata NON in stage, come chiesto. Non ho lanciato lo script di commit, perché durante un merge non può funzionare. Va messa in stage prima di `segna_review_ok.sh`, altrimenti lo SHA del marcatore non corrisponde.

### Review #1005-MERGE-CRM (APPROVATO CON RISERVE, merge 53c8d429 di main 3cd44faf, sha256 b4845522)

(Unica modifica al testo del revisore: l'IP d'esempio della sua sonda è sostituito con «<IP-redatto>», come chiede il gate IP di `scripts/fine_task_finale.sh`; idem nella sua riga di memoria.)

## VERDETTO: APPROVATO CON RISERVE

Review #1005-MERGE-CRM. Oggetto: merge in corso (non committato) di origin/main 3cd44faf (#495) in `claude/nifty-galileo-3k7kbm` (PR #493). HEAD 0296d288, merge-base 3004caf0, 6 file +174/−45. Lo sha256 del diff staged che ho esaminato è b4845522 e non è cambiato durante la review.

Letture fatte prima di iniziare: CLAUDE.md (sez. 5, 8, 10), lo stato (sezioni toccate) e le lezioni della mia memoria sui merge (R-924CRM-1, 1909/1911, 1947, 2191, 2237, 2246).

**Elementi del diff esaminati**
- `modules/telegram/bot.py:1302`: filtro dell'alfabeto del testo letto a voce (ASCII + 0xC0-0xFF + segni ammessi). Rischio esaminato: che il blob nell'indice sia diverso da main, o che una riserva del primo giro sulla #495 sia ancora aperta. Esito: **ok** sul merge, perché il blob e176cb5a è uguale a main e al worktree e il ramo non ha mai toccato il file (base→HEAD = solo 4 report + memoria). **Riserva** sul tracciamento: la sonda conferma che «3×2 offerte», «Ðaniel ok», «þing» e «<IP-redatto> ok» passano ancora (vedi R-1005-1).
- `modules/telegram/bot.py:1253`: `prendi_di`, la firma chiusa solo dal suo mittente (V-2 del bot sull'head della #495). Rischio esaminato: che lo stato descriva un comportamento diverso dal codice arrivato. Esito: **ok**. La V-2 dice che una firma aperta da A può essere sovrascritta in silenzio da B; lo stato la riporta come «in lavorazione nella #497», e il body della #497 lo conferma.
- `tests/test_unit_telegram_voce.py:935` e `tests/test_unit_telegram_voce.py:1195`: test sul mittente diverso che non firma e non chiude la firma. Rischio esaminato: blob diverso da main o test rotti nell'albero unito. Esito: **ok**. Il blob cad8496d è uguale a main; voce + CRM danno 388 passed, rilanciati da me (uguale al dato del chiamante).
- `tests/test_unit_telegram_voce.py:1134`: test sul ripiego dopo `resolve_approval`. Rischio esaminato: che la chiusura della V-3 del bot #489 su 56856e21, scritta nello stato, non sia vera. Esito: **ok**.
- Contesto: `.claude/agents/memoria_revisore.md:2386`, la riga #1004 del ramo. Unione esatta: indice − main = le 2 righe #1004 del ramo; indice − HEAD = le 5 righe #998/#999/#1000-VOCE di main nell'ordine giusto. Nessun marcatore di conflitto e doppioni invariati (3 su ogni lato). Esito: **ok**.

**I tre controlli che mi hai chiesto**
- **(a) Perimetro**: l'albero dell'indice (`write-tree`) differisce da main SOLO nei 5 file toccati dal ramo (memoria, stato, handoff, ultimo_report, diff_sessione). Tutto il perimetro è identico a main. Esito: **ok**.
- **(b) Memoria**: unione esatta, nessuna riga persa. Esito: **ok**.
- **(c) Stato**:
  - Le due sole righe cambiate da main (PR aperte #495/#487/#489, riga #489) sono assorbite. Main ha tolto apposta voci chiuse (#997, prima verifica esterna della #489 chiusa o voluta), quindi nulla di sostanza è andato perso.
  - «PR aperte»: 8 PR, uguali all'API (#488 #490 #491 #493 #494 #496 #497 #413).
  - #495: mergiata 2026-12-17T23:53Z, merge 3cd44faf, head 8161a4cd. Review del bot 6402222311 riportata fedelmente (V-1 BASSA, V-2 BASSA, V-3 COSMETICA).
  - Seconda verifica esterna della #489 (commento 7818308167), confrontata col commento: V-1..V-4 e la cosmetica coerenti. Con questo R-1004-3 è chiusa.
  - Privacy: nelle righe aggiunte nessuna cifra né nome del broker.
  - CI di main su 3cd44faf: unit-suite e handoff-check success.

**Riserve**
- **R-1005-1 BASSA**: le riserve del PRIMO giro sulla #495 non sono nello stato. Sono:
  - bot su 50e2fc3f (review 6401712591), V-1 BASSA: × e ÷ ammessi dal range di `modules/telegram/bot.py:1302`;
  - verifica esterna #495 (commento 7823795423), V-2 BASSA: Ð/ð/Þ/þ simili ad ASCII («Ðaniel ok» passa);
  - stessa verifica, V-3 COSMETICA: IP e «x.y.z»;
  - stessa verifica, V-4 COSMETICA: «NON registrata» senza test.

  L'head finale 8161a4cd è solo un merge di main, quindi il codice non è cambiato e il bot non le ripete. La sonda conferma che sono ancora aperte su main. La #497 le lavora (il suo body cita «niente ×, ÷, Ð, ß, Ø», IP nudi e il test «NON registrata»), ma lo stato non lo dice: se la #497 non entra, si perdono. Fix: una frase nella riga #489 dello stato, dopo il verdetto del bot sull'head della #495. La V-1 della stessa verifica (#492 non ancora su main) è superata: la #492 (3004caf0) è entrata prima della #495.
- **R-1005-2 BASSA**: i verdetti sull'head della PR stessa non sono nello stato (lezione 1947). Si tratta del bot su 0296d288 (review 6402350482): V-1 BASSA, il §0 dell'handoff dice «APPROVATO senza riserve la mergia l'agente» e contraddice la regola estesa di CLAUDE.md §10; V-2 COSMETICA, lo stato a 241 righe contro un tetto di ~100, e questo merge lo porta a 242. Fix nel fine-task: §0 allineato alla regola estesa e una riga che registri V-1 e V-2.
- **COSMETICA**: «Su main (3cd44faf, 18 dicembre)», in ora italiana, contro il sottotitolo «Mergiate dal 10 al 17-12» e «#495 mergiata il 17-12», in UTC. È la stessa classe della V-1 COSMETICA del bot su 7024151b: conviene una sola convenzione.

**Rischio escluso**: il kernel (`tests/test_unit_kernel.py`) non l'ho rilanciato. Il motivo è che `gas.py` e tutto il perimetro dell'indice sono identici a main, la cui unit-suite è verde su 3cd44faf. Non ho verificato neppure il secondo passaggio di M1 sulla #495 (citato solo nel body della #497, non su GitHub) né il comportamento sul Mac (pull e riavvii): non sono riproducibili da qui.

---

Riga contatore scritta con Edit in `/home/user/Gas/.claude/agents/memoria_revisore.md`, NON in stage, con una lezione nuova (leggere anche i giri del bot e della verifica esterna prima dell'head finale). Nient'altro modificato, nessun commit: il diff staged resta b4845522. Prima di `segna_review_ok.sh` devi mettere in stage la memoria.

### Review #1008-MERGE-CRM (APPROVATO CON RISERVE, merge 6fa44344 di main 1ec9cf8e, sha256 d952f9f3)

## VERDETTO: APPROVATO CON RISERVE

Review **#1008-MERGE-CRM** (chat CRM). Il merge di origin/main 1ec9cf8e (#488, #496) in `claude/nifty-galileo-3k7kbm` è ancora in corso: PR #493, HEAD c25db95e, merge-base 3cd44faf. Il numero #1008 è il primo libero: #1006 e #1007 sono già usati come `-R7-merge` su `claude/prova-m1-robustezza`. Prima delle review ho letto CLAUDE.md (§5, §8, §10), lo stato dall'indice e la memoria. Diff staged: sha256 d952f9f3, uguale prima e dopo la mia riga.

**Controlli chiesti**
- **(a) File del perimetro: ok.**
  - I 6 file del perimetro hanno nell'indice lo stesso blob di origin/main. Lo stesso vale per `reports/roadmap.md` e `reports/proposta_voce_sicura.md`.
  - Il ramo non li tocca: HEAD = base su tutti.
  - L'albero dell'indice differisce da main solo nei 5 file del ramo: memoria, stato, handoff, ultimo_report, diff_sessione.
- **(b) Memoria: ok.**
  - L'indice coincide con un `git merge-file` pulito.
  - Indice − main = le 4 righe #1004/#1005 del ramo; indice − HEAD = le 15 righe #998–#1003-R7-merge di main.
  - 0 marcatori di conflitto; U+2028 3 e 3; doppioni 3 e 3, invariati.
- **(c) Stato: ok, con le riserve sotto.**
  - Ogni riga che main ha aggiunto è stata assorbita o sostituita:
    - i doppioni #483, #485, #486, #487, #489 «17-12» sono già presenti nella forma del ramo;
    - la riga #496 passa da «aperta» a «mergiata» con il testo delle riserve identico;
    - per #487, «Chiusa dalla #495» è vero: la riga R8 della roadmap è già corretta a 3cd44faf;
    - per #483, il rimando alla riga R-1004-1 trova la voce.
  - L'informazione «client non toccati» della riga aperta #496 di main resta in `reports/roadmap.md:253`.
  - «PR aperte» = 6 secondo l'API: #490, #491, #493, #494, #497, #413. #490, #491 e #494 risultano davvero `dirty`.
  - I verdetti finali del bot sono riportati fedelmente: #488 su 83d16430 (review 6402405438) V-1 e V-2 BASSE; #496 su 91e76beb (review 6402570327) V-1 e V-2 BASSE, V-3 e V-4 COSMETICHE.
  - Privacy (decisione 27): nessuna cifra né nome del broker nelle righe aggiunte.
- **(d) Indirizzi IP:** nessun IP letterale in questo verdetto né nella riga di memoria.
- **Test:** sull'albero unito voice_server + sottofondo = 500 passed. CI di main su 1ec9cf8e: unit-suite e handoff-check success.

**Elementi del diff esaminati**
1. `gas.py:6341` — il segnale `turno_al_tetto_chiamate` si azzera a inizio `run_turn`. Rischio esaminato: §8 indebolito. Il ciclo `for _ in range(10)` è intatto (`gas.py:6550`), `MAX_CHIAMATE_TURNO = 10` (`gas.py:2749`), e il diff non contiene slicing `[-N:]`. Esito: **ok**.
2. `modules/sottofondo/__init__.py:817` — la continuazione parte solo con avanzamento stretto (`_da_fare(piano) < da_fare_prima`). Rischio esaminato: ciclo senza fine. Il blob è identico a main, già rivisto in #992-R7. Esito: **ok**.
3. `modules/voice/server.py:987` — `_chiudi_sessione` fa `pop`. È la V-1 BASSA del bot sull'head finale della #496, riportata nello stato. Esito: **ok**.
4. `modules/voice/server.py:893` e `modules/voice/server.py:683` — la docstring di `_autorizza` cita ancora solo 403/429/401 «token sbagliato», e `_sessione_secondi` taglia oltre 168 ore senza `log.warning`. È la V-2 COSMETICA del bot #496 su 15f2759b, ancora vera nel codice e assente dallo stato. Esito: **riserva** (R-1008-1).
5. `tests/test_unit_kernel.py:16388` — l'etichetta di T129a fa pensare al for-else di `gas.py:6863`, che nella suite del kernel non è coperto (lo copre solo il round-trip del sottofondo). È la V-3 COSMETICA del bot #488 su a2f52889, ripetuta due volte dalla verifica esterna e presente nel §7 dell'handoff 83df60eb. Non è nello stato. Esito: **riserva** (R-1008-1).

**Riserve**
- **R-1008-1 BASSA** (recidiva della lezione 2026-12-18 e della regola 3 di `reports/lavoro_parallelo.md`): le COSMETICHE dei giri prima dell'head finale non sono nello stato. Sono:
  - bot #488 su a2f52889: V-2 (descrizione della PR con T127 invece di T129) e V-3 (etichetta di T129a);
  - bot #496 su 15f2759b: V-2 (docstring di `_autorizza` e tetto delle 168 ore senza avviso).

  Il §7 della #488 era già stato scartato su main dal merge della #496 (15f2759b), quindi non lo mostrava né main né il ramo.
- **COSMETICHE**:
  - Date di merge: l'API dà #488 mergiata il 2026-12-18 alle 00:07:30Z e #496 alle 00:33:13Z. Nello stato c'è «#496 (mergiata il 17-12, 1ec9cf8e)», e il sottotitolo «Mergiate dal 10 al 17-12» non le copre.
  - L'intestazione perde 3 voci di storia di main («#488 riallineata a main 3cd44faf…», «…57bb9871…», «prova M1 in locale…»). La storia resta in git.
  - La riga #493 di «PR aperte» cita solo il bot su 0296d288. Manca quello sull'head attuale c25db95e (review 6402558411, failure): V-1 MEDIA (conflitto con main) e V-2 BASSA (#488 ancora tra le aperte) sono chiuse da questo merge. V-3 COSMETICA (stato oltre 100 righe) resta: ora sono 247. Va scritto nell'handoff del fine-task, perché il bot sul nuovo head lo veda.

**Rischi esclusi (non verificati)**
- Comportamento sul Mac dopo `git pull` e i riavvii di voce, ascolto e bot con il codice di #488 e #496, compreso `time.monotonic()` in sospensione: non riproducibile qui.
- Suite del kernel non rilanciata da me. Il codice è identico a main 1ec9cf8e, che ha unit-suite success; il chiamante dichiara 1400/0.
- telegram_voce e CRM non rilanciati: file identici a main e non toccati dal merge.

**Memoria**: aggiunte con Edit in coda a `/home/user/Gas/.claude/agents/memoria_revisore.md` la riga `#1008-MERGE-CRM — 2026-12-18 — APPROVATO CON RISERVE — …` e una lezione: il §7 di una PR arrivata può essere già stato scartato da un merge precedente su main, quindi va letto con `git show <merge di quella PR>:reports/handoff.md` per ogni PR arrivata. La riga è lasciata **fuori dallo stage**, il diff staged è ancora d952f9f3, nessun commit.

### Review #1010-MERGE-CRM (APPROVATO CON RISERVE, merge 87c2cb22 di main 6fe062ed, sha256 5e841031)

## VERDETTO: APPROVATO CON RISERVE

Review **#1010-MERGE-CRM**: merge in corso, non ancora committato, di origin/main 6fe062ed (porta la #497) nel ramo `claude/nifty-galileo-3k7kbm` (PR #493 della chat CRM, HEAD dedc796e, base 1ec9cf8e). Il diff staged ha 5 file (+161/−38) e lo sha256 comincia con 5e841031; l'ho ricalcolato prima e dopo la review ed è rimasto uguale. Letture fatte: CLAUDE.md §5, il diff di `reports/stato_progetto.md` con le righe 61-123, la memoria del revisore (lezioni dal 2026-12-11, soprattutto la #1005 sui giri prima dell'head e quella del 2026-12-15 sulle chiusure da provare pezzo per pezzo). Il numero #1009 è già preso da -R7-merge su `claude/sottofondo-da-telegram`; #1010 è libero su tutti i rami remoti.

**Elementi del diff esaminati**
- `modules/telegram/bot.py:1235`: è la regex `_INDIRIZZO_RE` arrivata da main. Il blob è identico a origin/main (b3a68ab1), e lo stesso vale per il test e per il design. Rischio esaminato: che le chiusure attribuite alla #497 non siano vere. Sonda sull'indice esportato: gli IP a quattro numeri e «esempio_.it» vanno ai bottoni. Restano invece rileggibili a voce: «vedi x.y.z», «server fe80::1 giù», «localhost:8080 giù», «host 127.1 giù», «ip 2130706433». Esito: ok sul codice, **riserva** sullo stato (R-1010-1, R-1010-2).
- `modules/telegram/bot.py:1319`: il filtro `_ACCENTATE_AMMESSE` (`modules/telegram/bot.py:1240`). Rischio esaminato: che ×, ÷ e Ð passino ancora o che venga rifiutato l'italiano comune. Sonda: «Ðaniel ok», «3×2», «10÷2», «Þor» e «ß» vanno ai bottoni; «È arrivata la mail di Niccolò» resta rileggibile. Esito: ok.
- `modules/telegram/bot.py:1361`: una firma a voce aperta da un altro membro non viene sovrascritta, perché `aperta()` legge con scadenza (`modules/telegram/bot.py:1280`). Il test è in `tests/test_unit_telegram_voce.py:1222`. Esito: ok, la chiusura della V-2 del bot sulla #495 è vera.
- `tests/test_unit_telegram_voce.py:1234`: il test del ripiego «NON registrata» c'è e passa. La lista parametrizzata di `tests/test_unit_telegram_voce.py:1248` contiene ×, ÷, Ð, Ø e ß. Esito: ok.
- `modules/telegram/bot.py:1460`: la condizione `not comandi_ok` è un ramo morto. Con comandi_ok falso, `modules/telegram/bot.py:1430` mette `attesa = None`, quindi questo `else` non si raggiunge mai. È la COSMETICA del bot sulla #497 su 3d1eefb4 e su 1064ba32: è ancora nel codice e non è tracciata. Esito: **riserva** (R-1010-2).
- `.claude/agents/memoria_revisore.md:2401`: l'unione è esatta. L'indice è HEAD (2406 righe) più le righe 2401-2405 di main, i prefissi comuni sono uguali alla base, non ci sono marcatori di conflitto. Esito: ok.
- Perimetro: `git diff --cached MERGE_HEAD` contiene solo la memoria e 4 report; `.claude/perimetro_review.txt` è uguale a main; nessun file del perimetro differisce da main. Esito: ok.
- `reports/stato_progetto.md:61` e `reports/stato_progetto.md:110`: la #497 sta in «Su main», con un rimando a una voce che esiste davvero. Le V-1 e V-2 COSMETICHE del bot su bdace514 (review 6402872148) sono riportate fedelmente e il link è giusto. Ogni riga aggiunta da main è presente o sostituita di proposito; l'unica sostituita è la riga #497 di «PR aperte», che perde «esempio_.it» e il rimando «#1001-VOCE → #1002-VOCE» (cosmetico). «PR aperte» corrisponde all'API (#490, #491, #493, #494, #498, #413). Niente cifre né nome del broker; nessun IPv4 diverso dal loopback nelle righe del diff. Esito: ok, salvo le riserve qui sotto.
- Test sull'albero dell'indice esportato: voce + CRM 404 passed. Kernel 1400 PASS / 0 FAIL in ambiente pulito (`env -i`), con T78p PASS (lezione #965/#986, dopo ogni modifica a bot.py).

**Riserve (tutte BASSE o COSMETICHE, da tracciare in stato_progetto.md)**
- **R-1010-1 BASSA**: `reports/stato_progetto.md:123` dice che la #497 chiude la V-3 COSMETICA della verifica esterna sulla #495 («IP e x.y.z»). È vero per gli IP a quattro numeri, ma è falso per «x.y.z» (dominio con estensione di una sola lettera), che passa ancora (sonda qui sopra). Correzione: «chiusa per gli IP; resta "x.y.z" (estensione di una lettera)».
- **R-1010-2 BASSA**: mancano i giri della #497 prima dell'head (lezione #1005, R-924CRM-1). Sono:
  - bot su 3d1eefb4 (review 6402482802), V-2 BASSA: IPv6 e «host:porta» passano, mentre la docstring (`modules/telegram/bot.py:1301`) e il design §4g dicono «indirizzi IP» senza limiti. È anche la BASSA teorica IPv6 del #1001-VOCE, che l'handoff della #497 dà per «deferita» ma che non compare in nessuna voce dello stato né tra i limiti del design;
  - bot su 3d1eefb4, V-3 COSMETICA: il motivo «firma di un altro membro» viene dato prima della classificazione, più il ramo morto a `modules/telegram/bot.py:1460`;
  - bot su 1064ba32 (review 6402650246), V-3 COSMETICA: due righe lunghe nel design §4g, più lo stesso ramo morto;
  - verifica esterna della #497 (commento 7825367600), V-1 BASSA: «127.1» e «2130706433» passano, e la verifica chiede esplicitamente di tracciarla nello stato; V-2 BASSA: una versione a quattro numeri va ai bottoni (dal lato sicuro).

  La V-1 del bot su 1064ba32 (report sulla #496) è superata. Correzione: aggiungere tutto alla voce della #497 in «Riserve aperte», riga 110.
- **R-1010-3 COSMETICA**: `reports/stato_progetto.md:76` dice «controllato alle 01:15 UTC», ma durante le mie sonde l'header Date di GitHub diceva 01:05 UTC: l'ora scritta è nel futuro. Correzione: mettere l'ora vera della chiamata.
- **R-1010-4 BASSA**: la riga #493 (`reports/stato_progetto.md:79`) non riporta il verdetto del bot su dedc796e (review 6402993651, 01:01:41Z, failure). Lì la V-1 MEDIA (conflitto) e la V-2 BASSA (#497 tra le aperte) sono chiuse da questo merge. La V-3 BASSA dice che l'handoff cita ee90aa80 nel §3 e nel §6: `git cat-file -t ee90aa80` risponde «tree», il commit vero è 6b1d6131. La V-4 COSMETICA riguarda le righe dello stato (ora 249). Correzione nel fine-task: riportare il verdetto nello stato e correggere lo SHA nell'handoff.

**Note fuori dal diff**
- COSMETICA di main: la riga contatore #1006-VOCE-merge manca dalla memoria di main. L'handoff di main dice che è stata scritta solo in un file dello scratchpad, quindi il contatore ha un buco. Va tracciata o aggiunta con una nota.
- La riga #490/#491/#494 dice di nuovo «Da riallineare dopo la #488» invece di «in conflitto con main». Sono vere tutte e due (l'API le dà dirty), quindi ok.

**Rischi esclusi (non verificati)**
- Comportamento reale su Telegram (campi di inoltro veri, trascrizione di Groq) e sul Mac: qui non si può riprodurre. Il bot.py è comunque il blob di main, già passato dalle review #1001..#1004-VOCE.
- I log di sessione presi con `--ours` (handoff, ultimo_report, diff_sessione): non cambiano rispetto al ramo e li rifà il fine-task, quindi non li ho verificati.
- CI sull'head del merge: non esiste ancora.

## §5 DELTA TEST DEL MOTORE

Nessuna modifica a gas.py/tests/ rispetto a main. Sull'albero unito f98068e7 (main 57bb9871): voce Telegram + CRM 368 passed; kernel 1396 PASS, 0 FAIL. Sull'albero unito 53c8d429 (main 3cd44faf): voce Telegram + CRM 388 passed. Sull'albero unito 6fa44344 (main 1ec9cf8e, con #488 e #496): `pytest tests/test_unit_sottofondo.py tests/test_unit_voice_server.py tests/test_unit_telegram_voce.py tests/test_unit_crm.py` 888 passed; `HF_HUB_OFFLINE=1 python tests/test_unit_kernel.py` 1400 PASS, 0 FAIL (il revisore #1008 ha rilanciato server voce + sottofondo: 500 passed). Sull'albero unito 87c2cb22 (main 6fe062ed, con la #497): voce Telegram + CRM 404 passed; il revisore #1010 ha rilanciato il kernel in ambiente pulito: 1400 PASS, 0 FAIL.

## §6 STATO CI

Run sul ramo alla scrittura (`gh api repos/Gasss23/Gas/actions/runs?branch=claude/nifty-galileo-3k7kbm`):

```
50197227795 verifica-bot dedc796e completed success pull_request_target
50197223865 CI dedc796e completed success push
50190056839 verifica-bot c25db95e completed success pull_request_target
50190054204 CI c25db95e completed success push
```

Mappatura commit → run:
- `dedc796e`: CI success (unit-suite e handoff-check); verifica-bot failure (https://github.com/Gasss23/Gas/pull/493#pullrequestreview-6402993651): V-1 MEDIA, conflitto con main dopo la #497 (chiusa dal merge 87c2cb22); V-2 BASSA, #497 tra le aperte (chiusa); V-3 BASSA, SHA ee90aa80 (corretto in 6b1d6131); V-4 COSMETICA, stato lungo (aperta).
- `c25db95e`: CI success (unit-suite e handoff-check); verifica-bot failure (https://github.com/Gasss23/Gas/pull/493#pullrequestreview-6402558411): V-1 MEDIA, PR in conflitto con main dopo la #488 (chiusa dal merge 6fa44344); V-2 BASSA, #488 tra le aperte (chiusa, stato rifatto dall'API); V-3 COSMETICA, stato oltre le 100 righe (aperta).
- `0296d288`: CI success; verifica-bot success, APPROVATO CON RISERVE (https://github.com/Gasss23/Gas/pull/493#pullrequestreview-6402350482): V-1 BASSA chiusa in 6b1d6131 (§0 alla regola estesa), V-2 COSMETICA aperta (stato lungo).
- `7024151b`: CI success; verifica-bot success, APPROVATO CON RISERVE (https://github.com/Gasss23/Gas/pull/493#pullrequestreview-6402201510); merge rifiutato da GitHub perché il ramo era indietro (`main-lock` con `strict=true`).
- `87c2cb22` e il commit che contiene questo file: run non ancora disponibili alla scrittura dell'handoff (si pushano insieme).

## §7 RISERVE APERTE

- R-1004-1, R-1004-2, R-1004-3 (BASSE): portate nello stato in questo commit (limiti della #483 in cima a «Riserve aperte»; pull del Mac in «Da fare sul Mac»; esiti del secondo passaggio di M1 e della seconda verifica esterna nella riga #489). La R-1004-2 resta aperta finché l'operatore non fa il pull sul Mac.
- R-1010-1/2/4 BASSE e R-1010-3 COSMETICA: nello stato (riga #489 per «x.y.z», riga del verdetto della #497 per i giri prima dell'head, riga #493 per il bot su dedc796e, ora di «PR aperte»).
- R-1008-1 BASSA: cosmetiche dei giri prima dell'head finale di #488 e #496, ora nello stato (righe #496 di «Riserve aperte»).
- R-1005-1 BASSA: riserve del primo giro sulla #495 (× e ÷, Ð/ð/Þ/þ, IP, «NON registrata» senza test) ancora aperte su main, nello stato nella riga #489; le lavora la #497.
- R-1005-2 BASSA: verdetto del bot su 0296d288 ora nello stato (riga #493 di «PR aperte»); il §0 qui è allineato.
- V-2 COSMETICA del bot su 7024151b e su 0296d288 (V-3 su c25db95e, ora 247 righe): `reports/stato_progetto.md` oltre le 100 righe (241): spostare nello storico le PR mergiate e le riserve chiuse alla prossima pulizia.
- Restano quelle della #466 nello stato (voce «CRM #466»).

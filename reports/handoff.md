# HANDOFF — Dossier di fine sessione

**Sessione:** 2026-12-11 — Bot: falso rosso con «Nessun finding ALTA o MEDIA.» (sotto-chat di M1). Ramo `claude/bot-nessun-finding`, da main d9816b6a.

---

## §0 DECISIONI UMANE RICHIESTE

1. Merge della PR #469 (https://github.com/Gasss23/Gas/pull/469). È macchina del bot: il check sarà neutral e il merge lo decide l'operatore.

La PR è stata creata con `gh api repos/Gasss23/Gas/pulls -X POST`, che ha risposto `469` e `https://github.com/Gasss23/Gas/pull/469`.

---

## §1 SCOPE & ESITO FETTE

- **Fetta 1 — Falso rosso del bot**: `FATTA`. `_RIGA_NESSUN_GRAVE` toglie solo la riga intera; regex lineare; test `TestNessunFindingGrave`.

---

## §2 GIT DIFF --STAT (sessione)

```
 .claude/agents/memoria_revisore.md |   9 ++++++
 reports/bacheca.md                 |   1 +
 reports/diff_sessione.md           |  24 ++++++++-------
 reports/handoff.md                 | n/d
 reports/stato_progetto.md          |  17 ++++++-----
 reports/ultimo_report.md           |  74 +++++++++++++++++-----------------------------
 scripts/bot_esito.py               |  16 ++++++++++
 tests/test_unit_verifica_bot.py    |  63 ++++++++++++++++++++++++++++++++++++++++
```

NB: la riga di `reports/handoff.md` porta `n/d` e manca la riga di totale (regola «n/d» del §2). Le barre lunghe sono accorciate; i numeri sono quelli reali.

## §3 GIT LOG --ONELINE (sessione)

```
3a1b6be8 Merge di origin/main f9650465 (#474, #473, #470) nel ramo della #469: memoria e bacheca unite, test del bot uniti, stato con #470 tra le mergiate e la voce #469 del ramo, report del ramo (regola 3, review #976-BOT-merge)
f9a7c607 Merge di origin/main 6486c86c (#466) nel ramo della #469: memoria e bacheca unite, stato con #466 tra le mergiate e la voce #469 del ramo, report del ramo (regola 3, review #971-BOT-merge)
e6ecece6 docs(fine-task): #469, report dopo il merge di main 9fa54d9e (review #964-BOT-merge), riserve del bot nello stato
d41a2e5d Merge di origin/main 9fa54d9e (#467) nel ramo della #469: memoria unita, stato con #467 tra le mergiate e le riserve del bot sulla #469, report del ramo (regola 3, review #964-BOT-merge)
05e31774 docs(fine-task): #469, report dopo il merge di main 4e741caf (#465)
d9885c0c Merge di origin/main 4e741caf (#465) nel ramo della #469: bacheca con le due notizie dell'11-12, stato di main più la riga del ramo (regola 3)
e6076446 docs(fine-task): report della PR #469, falso rosso del bot
623af889 fix(bot): «Nessun finding ALTA o MEDIA.» non è più letta come gravità (falso rosso #464)
9aec033b chore(revisore): memoria review #957 — APPROVATO
cee445b3 chore(revisore): memoria review #956 — APPROVATO CON RISERVE
```

NB: il commit di fine-task che contiene questo file non compare in questo log, per costruzione.

## §4 VERDETTO DEL REVISORE (per commit motore)

Due verdetti integrali, sullo stesso diff staged: il #956-BOT sul primo diff, il #957-BOT sulle correzioni. Il commit unico è 623af889.

### Review #956-BOT

## VERDETTO: APPROVATO CON RISERVE

Review #956-BOT: falso rosso della #464 sulla frase «Nessun finding ALTA o MEDIA.». Diff staged su `claude/bot-nessun-finding` sopra d9816b6a: 4 file, +70. Lo sha256 del diff (ceb2174b…) è uguale prima e dopo la review.

**Elementi esaminati**

- `scripts/bot_esito.py:459` — il filtro `_RIGA_NESSUN_GRAVE` (definito a `scripts/bot_esito.py:446`) gira all'inizio di `_gravita_nel_testo`. Rischio: un buco che fa passare una gravità vera. Esito: **ok, nessun buco trovato**.
  - Il controllo dei bidi (`scripts/bot_esito.py:661`) e `_invisibili_su_gravita` (`scripts/bot_esito.py:663`) girano prima del filtro, sul testo grezzo. Un RLO, o un invisibile attaccato a una gravità, danno COMMENT prima ancora di arrivarci.
  - Le classi di caratteri della regex contengono solo spazio, tab, `>*_•-`, lettere, `/ , . \r`: nessun invisibile e nessun separatore di riga. Sul testo grezzo quindi la riga si toglie solo se è pulita. `decidi` unisce le gravità trovate nel testo ripulito e in quello grezzo, per cui un invisibile può dare solo un falso rosso, mai un sì.
  - Ho provato 14 sonde attraverso `decidi`: ZWSP, LS (U+2028), NEL, FF, VT, CR in mezzo alla riga seguiti da un «V-5 (MEDIA)» vero, NBSP, RLO, CRLF, tab e grassetto. Danno tutte COMMENT, salvo le varianti legittime della frase.
  - Il campo strutturato decide comunque. `merge_autonomo` resta False con la frase, perché controlla la sezione FINDING senza filtro: è la scelta prudente.
- Suite: `test_unit_verifica_bot` + `test_unit_gasmerge` = 1015 passed (889 + 126), come dichiarato. Mutante «filtro tolto»: 7 FAIL in `TestNessunFindingGrave`.

**Riserve**

- **R-956BOT-1 BASSA (tempo, la domanda sul rischio quadratico).** La coda `[ \t]*\.?[ \t*_]*` (`scripts/bot_esito.py:448`) è quadratica: quando il punto manca restano due quantificatori di fila su classi che si sovrappongono. Misure con «Nessun finding ALTA» + N spazi + «x»:
  - con 16000 spazi, `decidi` impiega 5,4 s sul ramo contro 58 ms su main;
  - con 64000 spazi, la sola regex impiega 40 s;
  - il verdetto può arrivare a 1 MB, quindi il caso peggiore sono ore, contro un job da 45 minuti.

  È un blocco che sbaglia sul lato sicuro (nessun sì sbagliato), ma lascia fermare il check con un testo apposta. Correzione: `(?:[ \t]*\.)?[ \t*_]*`. È lo stesso linguaggio (12 righe di prova con esito identico) e lineare: 256000 spazi in 11 ms. Va aggiunto un `test_tempo_lineare_*` come quelli che il file ha già. Conviene farlo prima del merge: è il caso della lezione del 2026-12-06.
- **R-956BOT-2 BASSA (test).** `test_finding_vero_resta_bloccante` (`tests/test_unit_verifica_bot.py:2236`) mette «V-5 MEDIA» anche nel campo strutturato, quindi il COMMENT viene da lì. Con un mutante che ignora del tutto il testo libero (`return set()`) il test resta verde. Per provare il percorso del testo, nel campo strutturato vanno messe solo BASSE. Il percorso a livello di funzione è già coperto da `test_frase_con_altro_resta_bloccante`.

**Nota.** «Nessuna ALTA, MEDIA.» passa (caso del test a `tests/test_unit_verifica_bot.py:2219`). La virgola si può leggere come «non ALTA, ma MEDIA»: col criterio «nel dubbio blocca», conviene toglierla dai separatori ammessi e tenere «/», «o», «e», «né».

**Coerenza col progetto**

La correzione è stretta: toglie solo le righe che sono per intero quella frase. Tiene «NESSUN» tutto maiuscolo come bloccante e non tocca le altre difese. È macchina del bot (neutral): il merge lo decide l'operatore.

**Rischio escluso**

Non ho provato il workflow vero su GitHub (timeout del job, pubblicazione del check), perché non si riproduce qui. I tempi li ho misurati in locale con Python 3.13. Non ho rivisto i report del diff (bacheca, stato), che sono fuori dal perimetro.

**Memoria**

Riga #956-BOT e una lezione sulla regex quadratica aggiunte a `/home/user/Gas/.claude/agents/memoria_revisore.md`, committate da sole col commit cee445b3 (non c'era un merge in corso). L'indice è rimasto intatto.

Le sonde sono in `/tmp/claude-0/s/018909214455/scratchpad/sonde_bot.py` e `/tmp/claude-0/s/018909214455/scratchpad/redos3.py`.

### Review #957-BOT

## VERDETTO: APPROVATO

Review #957-BOT: delta sulle riserve del #956, stesso ramo `claude/bot-nessun-finding`. Diff staged: 4 file, +81. Lo sha256 del diff (16bb19c5…) è uguale prima e dopo la review.

**Elementi esaminati**

- `scripts/bot_esito.py:449` — la coda della regex ora è `(?:[ \t]*\.)?[ \t*_]*`. Rischio: che resti quadratica o che cambi cosa viene tolto. Esito: **ok, R-956BOT-1 chiusa**.
  - Con 200000 spazi la sola regex impiega 8 ms, `decidi` intero 0,9 s. Prima, con 16000 spazi, `decidi` impiegava 5,4 s.
  - Ho provato anche le varianti con «o» in mezzo, con «.» seguito da `*`, e «Nessun» + spazi: restano tutte lineari.
  - Le righe di prova: quelle legittime vengono ancora tolte (compresi CRLF, tab e grassetto); «NESSUN», la frase seguita da altro testo e la virgola restano bloccanti.
- `tests/test_unit_verifica_bot.py:2247` — `test_tempo_lineare_frase`, tre code con 200000 spazi. Esito: **ok**.
  - Sul codice nuovo impiega 0,05 s contro una soglia di 2 s: margine di 40 volte anche su un runner lento.
  - Con la vecchia coda, `_gravita_nel_testo` impiega già 3 s a 16000 spazi e 11,5 s a 32000. A 200000 supera la soglia di centinaia di volte, quindi il test la uccide. Il run completo del mutante a 200000 spazi l'ho fermato io dopo la misura, perché durava minuti.
- `tests/test_unit_verifica_bot.py:2236` — `test_finding_vero_resta_bloccante` ora ha solo BASSE nel campo strutturato. Esito: **ok, R-956BOT-2 chiusa**. Col mutante che ignora il testo libero (`return set()`) questo test va in FAIL, insieme ad altri 11 della classe.
- **Virgola tolta dai separatori.** «Nessuna ALTA, MEDIA.» ora dà COMMENT, e «Nessun finding ALTA, MEDIA» è fra i casi bloccanti (`tests/test_unit_verifica_bot.py:2230`). Le 14 sonde del #956 sugli invisibili, attraverso `decidi`, danno lo stesso esito di prima (ZWSP, LS, NEL, FF, VT, CR, NBSP, RLO, CRLF).
- Suite `test_unit_verifica_bot`: 892 passed, uguale al dichiarato.

**Nota COSMETICA**: la riga 444 del commento in `scripts/bot_esito.py` è lunga 151 caratteri; le altre stanno sotto i 100.

**Coerenza col progetto**

La correzione resta stretta e prudente: nel dubbio blocca. Bidi e invisibili restano controllati prima del filtro, il campo strutturato decide comunque, e `merge_autonomo` resta False con la frase. È macchina del bot (neutral): il merge lo decide l'operatore.

**Rischio escluso**

Non ho provato i tempi sul runner GitHub reale: li ho misurati qui con Python 3.13, e il margine di 40 volte copre runner lenti. Non ho rivisto le righe di bacheca e stato, che sono fuori dal perimetro.

**Memoria**

Riga #957-BOT aggiunta a `/home/user/Gas/.claude/agents/memoria_revisore.md`, committata da sola col commit 9aec033b (non c'era un merge in corso). L'indice è rimasto intatto.


### Review #964-BOT-merge

## VERDETTO: APPROVATO

Review #964-BOT-merge: merge in corso di origin/main 9fa54d9e (#467) in `claude/bot-nessun-finding` (PR #469, HEAD 05e31774, base 4e741caf), nel worktree della sessione. Ho letto prima CLAUDE.md, `reports/stato_progetto.md` e la memoria del revisore. Lo sha256 del diff staged (b832122f contro HEAD, 11e09aa9 contro main) è uguale prima e dopo la review: l'indice non è stato toccato.

**Controllo a tre vie per blob.** Indice, HEAD e main hanno gli stessi 326 file, nessuno aggiunto o tolto. Non ci sono voci non risolte né marcatori. Solo memoria e stato differiscono da entrambi i lati, ed è previsto.

**Elementi del diff esaminati**
- `scripts/bot_esito.py:447` — regex `_RIGA_NESSUN_GRAVE` con la coda lineare `(?:[ \t]*\.)?`. Rischio: che il merge riporti la vecchia coda quadratica o perda la correzione. Il blob nell'indice (6146a5bc) è quello di HEAD e main non tocca il file. **ok**
- `scripts/bot_esito.py:460` — filtro all'inizio di `_gravita_nel_testo`. Rischio: interazione col codice della #467 portato da main. Il motore non importa bot_esito; l'unico riferimento è un docstring in `modules/sviluppo/esiti.py:81`. **ok**
- `tests/test_unit_verifica_bot.py:2236` e `tests/test_unit_verifica_bot.py:2247` — test della R-956BOT-2 e test del tempo lineare. Rischio: test persi o doppi. Il blob è quello di HEAD (a7d0b676). Sull'indice esportato `test_unit_verifica_bot.py` + `test_unit_gasmerge.py` danno **1018 passed** (892 + 126). **ok**
- `gas.py:124` (`_CATEGORIE_VIA_PIN` con Cs) e `modules/memory/store.py:867` (segno «non fidato» nella transazione), contesto arrivato da main. Rischio: lato di main alterato. I blob sono quelli di main (bf370ad1, 93e5028f), come `tests/test_unit_kernel.py` (0f4575d0). Sull'indice esportato il kernel dà **1353 PASS, 0 FAIL, rc 0**. **ok**
- `reports/stato_progetto.md:54` — voce **#469**. Rischio: riserve del bot riportate male. L'ho confrontata col verdetto integrale del bot su 05e31774 letto su GitHub (review 6302262179): V-1 BASSA, V-2 e V-3 COSMETICHE corrispondono. Ho anche sondato V-1 sull'indice: «1. Nessun…», l'NBSP e «di gravità» sono ancora letti come ALTA/MEDIA, quindi l'errore resta dal lato prudente, come scritto. **ok**
- `reports/stato_progetto.md:34` — #467 (9fa54d9e) fra le mergiate e tolta dalle aperte. Intestazione «Su main (9fa54d9e, 11 dicembre)»; elenco controllato «poi #465 e #467». Indice−main sono solo queste modifiche più la voce #469; indice−HEAD sono solo le righe di main. Su GitHub la #467 risulta merged col commit 9fa54d9e. **ok**

**Altri controlli**
- Memoria: unione esatta di base, 7 righe di main (#965-CN…#969-CN, con lezione e riemissione) e 3 del ramo (#956-BOT con la sua lezione, #957-BOT).
- Log di sessione (handoff, ultimo_report, diff_sessione): uguali a HEAD. Per la regola 3 di `reports/lavoro_parallelo.md`, le riserve e le decisioni del lato scartato devono stare nello stato. Ci sono: decisione 9, merge della #467, riserve della #467 nella voce «R6 pin-campi».
- Bot sull'head finale della #467 (6742d4dc): la V-1 BASSA riguarda i log della #467, che escono di scena con questo merge; la V-2 COSMETICA (intestazione) è chiusa qui.
- Bacheca: uguale a HEAD, main non la tocca.

**Rischi esclusi (non verificati)**
- La «decisione di M1 dell'11-12» di rimandare la V-1 a una fetta dopo non è nel repo: la prendo come affermazione dell'agente. È coerente con la raccomandazione del bot.
- La CI sul commit di merge: il commit non esiste ancora.
- Il codice non l'ho revisionato di nuovo. Quello della #467 è passato da #965…#969-CN, quello della #469 da #956/#957-BOT; qui ho solo controllato che il merge porti i blob giusti.
- Suite del server e shellcheck: il merge non tocca file di quell'area.

**Cosmetiche (nessuna azione richiesta)**
- `reports/stato_progetto.md` ha 155 righe contro un tetto di 100: problema ereditato, già segnalato dal bot sulla #467.
- In memoria le righe sono in ordine di blocco (main, poi il ramo), non di numero come chiede la regola 3: è la stessa scelta dei merge precedenti.

**Memoria del revisore**

Riga `#964-BOT-merge — 2026-12-11 — APPROVATO — … Nessuna lezione nuova.` aggiunta in coda a `.claude/agents/memoria_revisore.md` del worktree, solo nel working tree (merge in corso, non in staging, non committata).

### Review #971-BOT-merge

## VERDETTO: APPROVATO CON RISERVE

Review #971-BOT-merge: merge in corso di origin/main 6486c86c (#466 CRM, deal per broker) in `claude/bot-nessun-finding` (PR #469), HEAD e6ecece6, base 9fa54d9e, nel worktree della sessione. Lo sha256 del diff staged (c59154f6 contro HEAD, 825fe045 contro main) è uguale prima e dopo la review. Prima ho letto CLAUDE.md (§5), `reports/stato_progetto.md` e la mia memoria.

**Controllo a tre vie per blob, sui 326 file.** Nessun file aggiunto o tolto, nessuna voce non risolta, nessun marcatore.
- File solo di main, uguali a main: `.gitignore`, `modules/crm/*` (8 file), `reports/crm/decisioni.md`, `reports/crm/guida.md`, `reports/roadmap.md`, `tests/test_unit_crm.py`.
- File del ramo, uguali a HEAD: `scripts/bot_esito.py`, `tests/test_unit_verifica_bot.py`.
- Log di sessione (handoff, ultimo_report, diff_sessione): uguali a HEAD (regola 3).
- Memoria: main più le 4 righe del ramo in coda. Unione esatta, nessuna riga della base sparita (verifica per numero di riga).
- Bacheca: main più la riga della sotto-chat di M1. Unione esatta.
- Stato contro main, solo 4 differenze:
  - intestazione «Su main (6486c86c, 12 dicembre)» e «Ultimo aggiornamento» del 12-12;
  - #466 tra le mergiate;
  - #466 tolta dalle aperte;
  - al posto della riga corta di main, la riga **#469** uguale a HEAD (riserve del bot su 05e31774).

  «Da fare sul Mac» è quello di main: copre già la #467 e il passo dopo il merge della #466 (`git pull` e `installa.sh`).

**Elementi del diff esaminati**
1. `scripts/bot_esito.py:447` — regex `_RIGA_NESSUN_GRAVE` del ramo. Rischio: persa o alterata nel merge. Esito: **ok**, blob uguale a HEAD.
2. `scripts/bot_esito.py:460` — filtro in `_gravita_nel_testo`. Rischio: interferenze con la #466. Esito: **ok**, il CRM non importa `bot_esito` e main non tocca il file.
3. `scripts/bot_esito.py:688` — controllo «APPROVATO CON RISERVE senza finding → incoerente». Rischio: che la #469 debba coprire anche il falso rosso CRM. Esito: non lo copre (vedi sotto).
4. `tests/test_unit_verifica_bot.py:444` — `test_con_riserve_senza_finding` fissa quel comportamento come voluto. Esito: **ok**.
5. `modules/crm/store.py:269` e `modules/crm/store.py:279` — tabelle `crm_broker` e `crm_deal` con `CREATE TABLE IF NOT EXISTS`. Rischio: blob diverso da main. Esito: **ok**, uguale a main.
6. `.gitignore:79` — regola `deal*.json`. Rischio: che nasconda un file già nel repo. Esito: **ok**, nessun file tracciato corrisponde.
7. `tests/test_unit_crm.py:3957` — test dei deal, uguale a main. Esito: **ok**, la suite passa sull'indice.
8. Contesto, `.github/workflows/verifica-bot.yml:144`: il prompt del bot non dice che il suo check `verifica-bot` è sempre in corso mentre verifica, né che un «CON RISERVE» richiede almeno un finding V-n.

**La riga della bacheca su 8b360d64 è un altro caso, non coperto dalla #469.** Ho letto il check su GitHub: il bot ha dato APPROVATO CON RISERVE con `finding=[]`, e l'unica riserva era procedurale (unit-suite e `verifica-bot`, cioè il suo stesso check, ancora in corso). Il testo non contiene «Nessun finding ALTA o MEDIA».
- Il classificatore si ferma a `scripts/bot_esito.py:688`, prima di `_gravita_nel_testo` e quindi prima della correzione della #469.
- Prova sull'indice con il testo vero:
  - `finding=[]` dà COMMENT «incoerente»;
  - `_gravita_nel_testo` restituisce un insieme vuoto;
  - lo stesso testo con una V-1 BASSA darebbe APPROVE.

Il controllo è voluto (test al punto 4) e non va allentato. Il rimedio sta nel prompt del bot: mettere le attese sui check in NON VERIFICATO, oppure chiedere una V-n BASSA. Tocca la macchina del bot, quindi decide l'operatore. Può ripetersi, perché il bot vede sempre il proprio check in corso.

**Suite sull'indice** (esportato con checkout-index)
- `test_unit_verifica_bot` + `test_unit_gasmerge` + `test_unit_crm`: 1259 passed.
- Kernel con `HF_HUB_OFFLINE=1`: 1353 PASS, 0 FAIL, rc 0. Il primo giro aveva dato 1 FAIL su T79a («0 file»): era un mio artefatto, perché la cartella esportata aveva un `git init` senza file tracciati. Rifatto dopo `git add -A`: verde.

**Riserve**
- BASSA: «PR aperte» dice «ricontrollata il 12-12», ma su GitHub sono aperte anche la #471 (chat CRM, «Stato: #466 mergiata…», tocca lo stesso `reports/stato_progetto.md`, quindi un conflitto con la #469 è probabile) e la #472 (lezioni), aperte l'11-12. La mancanza viene da main, ma il ricontrollo dichiarato non l'ha corretta.
- COSMETICHE:
  - «il 12-12 anche #466», mentre `merged_at` è 2026-12-11T16:50 UTC;
  - «Prossimi passi», punto 6: dice ancora «merge della #466» (testo di main);
  - la catena «Ultimo aggiornamento» perde la voce dell'11-12 del ramo;
  - lo stato ha 160 righe contro un tetto di 100 (ereditato).

**Rischi esclusi**
- Comportamento del CRM sul Mac (`installa.sh`, `deal-importa` con le cifre vere): non riproducibile qui; i file sono identici a main, già revisionato dalla sua chat.
- Bot e CI su questo merge: non rilanciati, lo SHA del merge non esiste ancora.
- Codice della #466: non rivisto nel merito; è identico blob per blob a main 6486c86c, ho controllato solo come si combina col ramo.

**Memoria**

Riga `#971-BOT-merge` e 2 lezioni (il bot vede il proprio check in corso; fare `git add -A` prima di far girare il kernel sull'indice esportato) in coda a `.claude/agents/memoria_revisore.md` del worktree, solo nel working tree. Non è in staging e non è committata; l'indice è rimasto quello di prima (sha c59154f6 prima e dopo).

### Review #976-BOT-merge

## VERDETTO: APPROVATO CON RISERVE

**Review #976-BOT-merge.** Merge in corso di origin/main f9650465 (#474, #473, #470) in `claude/bot-nessun-finding` (PR #469). HEAD 1141dd2e, base 6486c86c. SHA-256 del diff staged, misurato prima di scrivere la riga di memoria: b1bf87bd contro HEAD, 461e9e4b contro main. Dopo la scrittura l'indice è rimasto uguale (b1bf87bd).

Nessun conflitto rimasto: `git ls-files -u` vuoto, `--check` pulito, indice uguale al working tree salvo la riga di memoria, che sta solo nel working tree.

**Controllo a tre vie per blob**
- File solo di main, identici a main: `modules/telegram/bot.py`, `tests/test_unit_telegram_voce.py`, `.github/workflows/verifica-bot.yml`, `tests/dati_verifica_bot/verdetto_466_8b360d64.txt`, `modules/backup/cifrato.py`, `tests/test_unit_backup_cifrato.py`, `reports/setup_backup_cifrato.md`, `reports/roadmap.md`.
- `scripts/bot_esito.py` identico a HEAD.
- Log di sessione (handoff, ultimo_report, diff_sessione) identici a HEAD (regola 3).
- Memoria e bacheca, unioni esatte:
  - memoria: 2278 righe = HEAD + main − base; i 3 doppioni sono invariati e vengono dalla base;
  - bacheca: 57 righe;
  - su entrambe, indice − main = base→HEAD e indice − HEAD = base→main, riga per riga.

**Elementi del diff esaminati**
- `tests/test_unit_verifica_bot.py:2228` — `TestNessunFindingGrave` del ramo, fusa in automatico con i test della #473 (`tests/test_unit_verifica_bot.py:1386` prompt e `tests/test_unit_verifica_bot.py:1683` verdetto 466). Rischio: perdite o doppioni nella fusione automatica. Esito: ok.
  - indice − main = base→HEAD e indice − HEAD = base→main, riga per riga (63 e 35 righe);
  - `git merge-file` a tre vie dà un file identico all'indice;
  - all'AST non ci sono classi né test doppi.
- `scripts/bot_esito.py:460` (il filtro toglie la riga «Nessun finding ALTA o MEDIA.»), letto insieme al prompt della #473 (`.github/workflows/verifica-bot.yml:156`, contesto). Rischio: contraddizione tra prompt e filtro. Esito: ok. Provato sull'indice esportato col verdetto vero della #466:
  - «CON RISERVE» senza finding, con o senza la frase → COMMENT «incoerente» (`scripts/bot_esito.py:689`). Il controllo scatta prima del filtro, quindi il filtro non tocca il caso che il prompt vieta;
  - «CON RISERVE» + V-1 BASSA + la frase → APPROVE, senza merge autonomo;
  - «APPROVATO» senza finding → APPROVE con merge autonomo;
  - «APPROVATO» senza finding ma con la frase → APPROVE, merge autonomo False (lato prudente).

  Il prompt già sconsiglia ALTA/MEDIA dopo «FINDING:» (riga 147): il filtro tollera la frase, non la incoraggia.
- `scripts/bot_esito.py:783` — in `merge_autonomo` il «no» con la frase si regge solo su `_GRAVITA_DOPO_FINDING`. Rischio: un test mancante. Esito: riserva (R-976BOTM-1). Il test esistente (`tests/test_unit_verifica_bot.py:2126`) mette la frase sulla riga «FINDING:», che il filtro non tocca.

**Stato:** tutte le modifiche chieste ci sono:
- intestazione «f9650465, 14 dicembre» e «Ultimo aggiornamento» del 14-12;
- #470 fra le mergiate e tolta dalle aperte;
- «PR aperte» uguale a GitHub (API, 14-12): #472, #471, #469, #468, #413;
- voce #469 identica a HEAD;
- R-948R6M-2 chiusa dalla #470;
- #470 nel «Subito, una volta».

Controllo per identificativo (#N, R-, S470-), sezione per sezione: nessuno perso da HEAD o da main. §0 e §7 dell'handoff di main, scartato per la regola 3, sono coperti. Sulla #470 non ci sono verifiche esterne dopo bbdd529e.

**Suite sull'indice esportato**
- `test_unit_verifica_bot` + `test_unit_gasmerge` + `test_unit_backup_cifrato` + `test_unit_telegram_voce`: 1165 passed.
- `HF_HUB_OFFLINE=1 python tests/test_unit_kernel.py` (dopo `git init` e `git add -A`): 1353 PASS, 0 FAIL, rc 0.
- Nel diff niente slicing della history né simulazione di tool; `gas.py`, `brains/` e `modules/memory/` non toccati.
- CI verde su 963815f9 (head finale della #470) e su 1141dd2e (HEAD); su main f9650465 ancora in corso.

**Riserve**
- **R-976BOTM-1 BASSA (stato e test, del ramo).** Nello stato manca il verdetto del bot su 1141dd2e, l'HEAD della #469 (12-12, neutral, APPROVATO CON RISERVE). La sua V-1 BASSA: nessun test fissa il «no» al merge autonomo quando «Nessun finding ALTA o MEDIA.» sta su una riga a sé.
  - Confermata col mutante: applicando il filtro anche in `merge_autonomo` la suite resta verde (894 passed) e quel verdetto diventa merge autonomo True.
  - Dopo la #473, che spinge il bot verso «APPROVATO» senza finding, è il caso frequente.
  - Fix: una riga nella voce #469 dello stato; nel test, il caso proposto dal bot dentro `test_con_riserve_o_dubbi_decide_l_operatore`.
- **R-976BOTM-2 BASSA (stato).** La voce #469 dice ancora «Il rimedio sta nel prompt del bot, quindi decide l'operatore» per il falso rosso su 8b360d64. Quel rimedio è arrivato proprio con questo merge (#473, 8a107ed3): va scritto «rimedio nella #473, mergiata il 14-12».
- **COSMETICA.** La voce #470 non cita il bot sull'head finale 963815f9 (success, APPROVATO CON RISERVE). La sua V-1 COSMETICA (descrizione della PR) è superata col merge; la V-2 COSMETICA = S470-4, già nello stato. Il bot su e6ecece6 ripete V-1/V-2 di 05e31774, già presenti.

**Rischi esclusi (non verificati)**
- L'esito della CI su main f9650465: ancora in corso.
- Il numero #976 è preso dai rami remoti locali senza `git fetch`, per non spostare `origin/main` durante il merge.
- Un giro vero del bot col prompt nuovo: non riproducibile qui; le sonde chiamano `decidi` e `merge_autonomo` direttamente.

**Memoria.** Riga #976-BOT-merge e una lezione (2026-12-14) in coda a `/home/user/Gas/.claude/agents/memoria_revisore.md`, solo nel working tree: non in staging, non committate.

## §5 DELTA TEST DEL MOTORE

Dopo il merge di main f9650465 (#474, #473, #470), sull'indice del merge (review #976-BOT-merge): kernel `1353 PASS, 0 FAIL`; verifica_bot + gasmerge + backup cifrato + voce Telegram `1165 passed`.

Dopo il merge di main 6486c86c (#466), sull'indice del merge (review #971-BOT-merge): kernel `1353 PASS, 0 FAIL`; verifica_bot + gasmerge + CRM `1259 passed`.

Dopo il merge di main 9fa54d9e (#467), sull'indice del merge (review #964-BOT-merge): kernel `1353 PASS, 0 FAIL`, verifica_bot + gasmerge `1018 passed`.

Nessuna modifica a gas.py né a `tests/test_unit_kernel.py`: il kernel non cambia. Le suite toccate, girate qui:

```
tests/test_unit_verifica_bot.py: 892 passed
tests/test_unit_gasmerge.py: 126 passed
```

## §6 STATO CI

Output reale (`gh api repos/Gasss23/Gas/actions/runs?branch=claude/bot-nessun-finding`) alla scrittura dell'handoff, dopo il riallineamento a main f9650465:

```
48910420611	verifica-bot	pull_request_target	1141dd2e	completed	success
48910417721	CI	push	1141dd2e	completed	success
48826888006	verifica-bot	pull_request_target	e6ecece6	completed	success
48826882645	CI	push	e6ecece6	completed	success
```

Mappatura commit → run:
- 1141dd2e e i commit prima: le run elencate sopra e nei giri prima. Su 1141dd2e: bot neutral (APPROVATO CON RISERVE), CI success.
- 3a1b6be8 (merge di main f9650465) e il commit di fine task: pushati insieme, quindi run non ancora disponibile alla scrittura dell'handoff.

## §7 RISERVE APERTE

- Merge con main f9650465 (#976-BOT-merge):
  - R-976BOTM-1: il verdetto del bot su 1141dd2e è ora nello stato, nella voce #469. La sua V-1 BASSA (nessun test sul «no» al merge autonomo con la frase su una riga a sé, confermata col mutante) va nella fetta dopo, per decisione di M1.
  - R-976BOTM-2: chiusa in questo fine task, il rimedio al falso rosso CRM è la #473.
  - COSMETICA, bot su 963815f9 della #470: chiusa nello stato.

- Merge con main 6486c86c (#971-BOT-merge):
  - BASSA (#471 e #472 mancanti tra le aperte): chiusa in questo fine task.
  - COSMETICHE «il 12-12 anche #466» e «Prossimi passi»: chiuse con le righe della PR #471.
  - Restano due COSMETICHE ereditate: la catena «Ultimo aggiornamento» e lo stato oltre le 100 righe.
- Falso rosso CRM su 8b360d64 («CON RISERVE» senza finding V-n): è un altro caso, non coperto da questa PR. Il rimedio sta nel prompt del bot e lo decide l'operatore; è scritto nella voce #469 dello stato.

- Bot su 05e31774: APPROVATO CON RISERVE (check neutral, macchina del bot).
  - V-1 BASSA: il filtro copre poche forme della frase (non «1. Nessun…», non l'NBSP); sbaglia solo dal lato prudente. Fetta dopo, per decisione di M1 dell'11-12; tracciata nello stato.
  - V-2 COSMETICA: riga di commento lunga, già sotto.
  - V-3 COSMETICA: il §6 dava «in corso» per la run 48821190203, il cui job handoff-check era già fallito su 623af889. Era un fallimento intermedio e atteso, risolto in e6076446.
- Merge con main 9fa54d9e (#964-BOT-merge): nessuna riserva.

- Verifica esterna su e6076446: APPROVATO (https://github.com/Gasss23/Gas/pull/469#issuecomment-7626712749). Due note cosmetiche: la riga 444 lunga, già sopra; il §6 con le run in corso, aggiornato qui.
- Merge con main 4e741caf: solo report e CLAUDE.md dal lato di main, nessuna riserva.

- R-956BOT-1 e R-956BOT-2: chiuse prima del commit (#957-BOT).
- Cosmetica #957: la riga 444 del commento in `scripts/bot_esito.py` è lunga 151 caratteri.

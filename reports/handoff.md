# HANDOFF — Dossier di fine sessione

**Sessione:** 2026-12-28 — comandi sul Mac, fetta 5: Gas apre la pull request con le modifiche di un lavoro (sotto-chat di M1; `reports/proposta_comandi_mac.md` §7 e §8, decisione 6)

---

## §0 DECISIONI UMANE RICHIESTE

1. Merge della PR #564 (https://github.com/Gasss23/Gas/pull/564): **basta questo**. Il ramo contiene per intero #561 e #562 ed è allineato a main; GitHub segna mergiate anche quelle. È una fetta di sicurezza e tocca `scripts/` e `.github/`: `verifica-bot` sarà neutral, quindi il merge lo decide l'operatore (CLAUDE.md §10), dopo il secondo passaggio di M1 su questa testa.
2. Perché uno solo: M1 il 28-12 ha chiesto i rilievi S-1 e S-2 chiusi prima del primo lavoro vero, e sono chiusi qui, non nella #562. La #561 da sola non si può mergiare (`verifica-bot` rosso per due MEDIE corrette nella #562). In alternativa si può mergiare prima la #562, già pronta; poi questa va riallineata e rifà CI e bot.
3. Account GitHub di Gas: se si vuole usare `/proponi`, l'operatore crea un secondo account GitHub per Gas, il suo fork e un token classico col solo permesso `public_repo` (passi in `scripts/gabbia/LEGGIMI.md`). Senza, tutto il resto funziona e il comando non viene proposto.
4. Regola di merge per il codice di Gas (§8 della proposta, ancora da confermare): quando un agente riprende una PR di Gas, il merge resta all'operatore anche col verdetto pulito. Raccomandazione: sì.
5. PR aperte da Gas da solo, senza il comando dell'operatore (di notte, al massimo 10): non costruite. È una scelta a parte, da fare dopo le prime PR chieste a mano.

---

## §1 SCOPE & ESITO FETTE

- **Gas apre la PR** (decisione 6): `FATTA`. `modules/gabbia/proposta.py`, comandi `/proponi_…` su Telegram e `python3 gas.py proponi g-…`. Account GitHub separato con un fork: da lì può proporre, non mergiare. Prima di usare il token Gas controlla che abbia solo quel permesso e che non possa scrivere su `Gasss23/Gas`. La PR è uguale byte per byte alle modifiche che l'operatore ha letto. Compito e risposta non ci vanno.
- **Un occhio umano prima della PR** (requisito R-1107G-3): `FATTA`. La PR la chiede l'operatore, e il comando arriva solo dopo il file. In più Gas cerca i segreti anche nelle codifiche comuni.
- **Rilievi del secondo passaggio di M1 sulla #562** (https://github.com/Gasss23/Gas/pull/562#issuecomment-8119660142), quattro BASSE: `FATTE`. S-1: collegamenti, permessi, file cancellati e delicati vengono per primi, col motivo. S-2: quello che viene dalla gabbia sta sotto una riga di confine, con una barra davanti e i comandi non toccabili. S-3: se il messaggio con gli avvisi non arriva, il file non parte. S-4: coperti i nomi dei siti che contengono il token; il limite del token codificato è scritto nel LEGGIMI.
- **Secondo passaggio di M1 sulla #561** (https://github.com/Gasss23/Gas/pull/561#issuecomment-8119668972): S-1 `FATTA` per la parte del codice (tolto `api.github.com` dall'elenco dei siti; la guida chiede di provare la revoca del token prima di crearlo, perché la documentazione ufficiale non dice come), S-2 `FATTA` (primi nomi dei file esclusi da `.gitignore`), S-3 `FATTA` (il lavoro si ferma con meno di 5 GB liberi). S-4 (l'isolamento vero) si prova solo sul Mac.
- **Verifica esterna sulla #562 su 7879f1da: APPROVATO CON RISERVE** (https://github.com/Gasss23/Gas/pull/562#issuecomment-8120395509), nessuna ALTA o MEDIA: V-1 BASSA (`/blocca!` non riconosciuto) e V-4 COSMETICA (una pipe con nome ferma la raccolta) `FATTE` qui; V-2 BASSA (descrizione della PR) corretta nella PR; V-3 COSMETICA (ogni merge fa ripartire i controlli della PR dopo) risolta dalla decisione 2.
- **Bot sulla #562 su 7879f1da: APPROVATO CON RISERVE** (https://github.com/Gasss23/Gas/pull/562#pullrequestreview-6521197010), una BASSA (la stessa descrizione) e una COSMETICA (due invii inutili), `FATTA` qui.
- **Verifica esterna e bot sulla #561 su 44b21dc1: APPROVATO CON RISERVE** (https://github.com/Gasss23/Gas/pull/561#issuecomment-8120189241, https://github.com/Gasss23/Gas/pull/561#pullrequestreview-6521229725): le MEDIE sono le due già note, corrette nella #562.
- **Cancello**: `FATTA`. Il nome del token di Claude della gabbia non era fra quelli negati al modello; ora sì.
- **«Fermati» a voce**: `DEFERITA — zona della chat Voce, da assegnare`.
- **Verifica esterna su b0c50e7c: APPROVATO CON RISERVE** (https://github.com/Gasss23/Gas/pull/564#issuecomment-8121799481), nessuna ALTA o MEDIA: `CORRETTE` in ec2c53c9 (review #1132-G). V-1 BASSA: i segreti si cercano in quello che la PR aggiunge, non nelle righe intorno. V-2..V-5 COSMETICHE: carattere invisibile nel nome di un file vuoto, `/lavora.py …` che faceva partire un lavoro, due cartelle in più fra le delicate, token di Claude illeggibile detto. V-6 COSMETICA: limite dichiarato nel LEGGIMI (durante `/proponi` il bot non legge altri messaggi).
- **Riserve delle review #1131-G e #1132-G**: `FATTE` in ec2c53c9 e 00012505. Lo spazio sul disco si controlla anche durante la raccolta.
- **Test instabile della voce** (CI rossa della #562, run 52384647514): `FATTA` in 00012505, solo il test; segnalato in `reports/bacheca.md`.
- **Riallineamento a main** (#560, #559) attraverso la #562: `FATTA` in 6cd4388d (solo report) e 206be71d (review #1134-G).
- **Rilievi bassi di M1 sulla sonda (#560: S-2..S-6)**: `DEFERITI — fetta a parte sulla sonda`.

---

## §2 GIT DIFF --STAT (sessione)

BASE = db9f6b12 (merge-base con main; il diff comprende #561 e #562).

```
 .claude/agents/memoria_revisore.md |   58 ++++++++++++++
 .github/workflows/ci.yml           |    2 +-
 .gitignore                         |    2 +
 gas.py                             |  111 +++++++++++++++++++++++++-
 modules/gabbia/__init__.py         |   27 ++++---
 modules/gabbia/lavoro.py           |  992 ++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++
 modules/gabbia/proposta.py         |  258 +++++++++++++++++++++++++++++++++++++++++++++++++++++++++++
 modules/gabbia/rete.py             |   15 ++--
 modules/gate/gate.py               |    3 +-
 modules/sottofondo/__init__.py     |   18 ++++-
 modules/telegram/bot.py            |  127 +++++++++++++++++++++++++++--
 modules/web/proxy.py               |   53 ++++++++++---
 reports/bacheca.md                 |    1 +
 reports/diff_sessione.md           |   27 +++----
 reports/handoff.md                 | n/d
 reports/proposta_comandi_mac.md    |   76 +++++++++++-------
 reports/roadmap.md                 |    4 +-
 reports/stato_progetto.md          |   85 +++++++++++++-------
 reports/stato_storico.md           |   25 ++++++
 reports/ultimo_report.md           |   73 ++++++-----------
 scripts/gabbia/LEGGIMI.md          |  138 +++++++++++++++++++++++++++++---
 tests/conftest.py                  |   12 +++
 tests/test_unit_gabbia.py          |   68 +++++++++++++---
 tests/test_unit_gabbia_lavoro.py   | 1561 ++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++
 tests/test_unit_gabbia_proposta.py |  452 +++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++
 tests/test_unit_gate.py            |    2 +
 tests/test_unit_kernel.py          |    4 +
 tests/test_unit_sottofondo.py      |   20 +++++
 tests/test_unit_telegram_voce.py   |    3 +
 tests/test_unit_voce_ascolto.py    |    6 +-
 tests/test_unit_web_proxy.py       |  113 ++++++++++++++++++++++++++
```

NB: la riga di `reports/handoff.md` porta `n/d` (il suo conteggio non è misurabile mentre si scrive) e la riga di totale è tolta (regola «n/d», decisione dell'operatore del 2026-10-24).

## §3 GIT LOG --ONELINE (sessione)

```
7ad01b1c docs(fine-task): gabbia installata sul Mac (M1, 28-12), basta mergiare la #564, stato e report
4fdef3a0 docs(fine-task): #564 dopo la verifica esterna e riallineata a main, verdetti #1132-G e #1134-G, stato e report
00012505 fix(gabbia): «/lavora ?» risponde con l'uso; test instabile della registrazione della voce
206be71d Merge della #562 riallineata a main (#559) in claude/mac-gabbia-fetta5
074d18ab chore(revisore): memoria review #1132-G
ec2c53c9 fix(gabbia): note della verifica esterna sulla #564 e riserve della review #1131-G
25a12345 docs(fine-task): #562 riallineata a main dopo la #559, verdetto #1133-G, CI rossa spiegata, stato e report
ea625449 Merge origin/main (#559, regole del secondo passaggio) in claude/mac-gabbia-fetta4
6cd4388d Merge della #562 riallineata a main (#560) in claude/mac-gabbia-fetta5
6c6f63c2 docs(fine-task): #562 riallineata a main dopo la #560, giri del bot e della verifica esterna, stato e report
5cfa8af8 Merge origin/main (#560) in claude/mac-gabbia-fetta4
b0c50e7c docs(fine-task): fetta 5 dei comandi sul Mac (#564), verdetti #1130-G e #1131-G, stato e report
01abaa3d fix(gabbia): riserve della review #1130-G e tre punti di M1 sulla #561
7ffe850f feat(gabbia): fetta 5 dei comandi sul Mac — Gas apre la pull request da un account suo
7879f1da docs(fine-task): #562 riallineata a main dopo #556 e #558, verdetto #1129-G, secondi passaggi di M1, stato e report
cb4246de fix(gabbia): niente pezzi di token nella lamentela di git tagliata; due testi
0d655f7e Merge della #561 riallineata a main (#556, #558) in claude/mac-gabbia-fetta4
44b21dc1 docs(fine-task): #561 riallineata a main dopo #556 e #558, verdetto #1128-G, stato e report
9115e473 fix(gabbia): la sonda prova anche le cartelle temporanee degli utenti e il volume dati
0217f2de Merge della #560 riallineata a main (#556, #558) in claude/mac-gabbia-fetta3
26f0c55a docs(fine-task): #562 dopo le verifiche esterne su c93a274a e 1f44cfef, verdetto #1126-G, stato e report
4373020a fix(gabbia): un avviso di git non butta più il lavoro; le modifiche vanno solo a chi le ha chieste
c93a274a docs(fine-task): #562 riallineata, ultime note chiuse, verdetti da #1123-G a #1125-G, stato e report
bff5214f fix(gabbia): /coda e «a che punto sei?» nominano il lavoro nella gabbia; suite isolate dai lavori veri
af18b5fd Merge della #561 riallineata (main con #544, #542, #555; #560) in claude/mac-gabbia-fetta4
1f44cfef docs(fine-task): #561 riallineata, note sulla #560 chiuse, verdetti #1121-G e #1122-G, stato e report
06c28e2c fix(gabbia): il proxy tiene la porta anche su ::1; note di bot e verifica esterna sulla #560
73169589 Merge della #560 riallineata a main (#544, #542, #555) in claude/mac-gabbia-fetta3
129ada9e docs(fine-task): #562 dopo il secondo giro di verifica esterna, verdetti #1118-G e #1119-G, stato e report
5ed98b27 fix(gabbia): la raccolta si ferma se non vede tutto, e dice perché
bb6fe6db docs(fine-task): #562 dopo la verifica esterna, verdetti #1116-G e #1117-G, stato e report
e13b1812 Merge claude/mac-gabbia-fetta3 (eb7fce35) in claude/mac-gabbia-fetta4: codice già portato in 1330db70, conflitti solo nei report
312cc9eb chore(revisore): memoria review #1117-G
1330db70 fix(gabbia): la base del confronto la manda Gas, chi lavora non può più nascondere modifiche
eb7fce35 docs(fine-task): #561, data del segno di arresto, verdetto #1115-G, stato e report
245f1821 fix(gabbia): la data del segno di arresto la scrive Gas, non il file system
0a4f4f38 docs(fine-task): fetta 4 dei comandi sul Mac (#562), verdetti #1109-G, #1112-G, #1113-G e #1114-G, stato e report
d55caf43 Merge claude/mac-gabbia-fetta3 (solo report) in claude/mac-gabbia-fetta4
b9174131 chore(revisore): memoria review #1114-G
f426baa9 fix(gabbia): arresto anche se muore chi segue il lavoro, finestra chiusa e spegnimento come «ferma»
94e7c9af feat(gabbia): fetta 4 dei comandi sul Mac — le modifiche fatte da Gas arrivano su Telegram
45dd288c docs(fine-task): #561, verdetto #1106-G vero al posto della copia del #1107-G, esito del secondo giro di verifica esterna
076748e4 docs(fine-task): #561 dopo la verifica esterna, verdetti #1110-G e #1111-G, stato e report
3bf8a073 fix(gabbia): punti della verifica esterna #561 — ferma dal terminale, Ctrl-C, cartella unica
be30754b test(gabbia): la copia vecchia del test è già passata al gruppo (CI rossa da utente normale)
c026c037 docs(fine-task): fetta 3 dei comandi sul Mac (#561), verdetti da #1103-G a #1108-G, stato e report
54834d70 feat(gabbia): fetta 3 dei comandi sul Mac — Gas lavora sul proprio codice in una copia dentro la gabbia
```

NB: il commit di fine-task che contiene questo file non compare in questo log, per costruzione.

## §4 VERDETTO DEL REVISORE (per commit motore)

Commit 7ffe850f (fetta 5): review #1130-G. Commit 01abaa3d (riserve della #1130-G e tre punti di M1 sulla #561): review #1131-G. Merge 6cd4388d (#562 riallineata dopo la #560): solo report, nessuna review. Commit ec2c53c9 (note della verifica esterna): review #1132-G. Merge 206be71d (#562 riallineata dopo la #559) e commit 00012505 (ultime cosmetiche, test della voce): review #1134-G, un verdetto solo per i due diff in fila. La #1133-G è nell'handoff della #562. Verdetti integrali; tolte solo le note per chi committa, che il revisore ha messo fuori dal verdetto.

I commit di #560, #561 e #562 compresi nel ramo hanno i loro verdetti negli handoff di quelle PR (`git show 45f260da:reports/handoff.md`, `git show 44b21dc1:reports/handoff.md`, `git show 25a12345:reports/handoff.md`, §4).

Review #1130-G:

## VERDETTO: APPROVATO CON RISERVE

Review #1130-G — fetta 5 dei comandi sul Mac (la pull request di Gas da un suo fork), fetta di sicurezza. Diff in stage di `claude/mac-gabbia-fetta5` su 7879f1da: 12 file, +965/−83, sha256 3b978eee67aed5ff42d86056c1d908fa494f0528d31dad8cb5d648ef16fcab9f, uguale prima e dopo la review. Nessuna ALTA o MEDIA: tre BASSE e due COSMETICHE.

**Prove fatte** (in una copia esportata dall'indice)
- Kernel: 1453 PASS, 0 FAIL. `test_unit_gabbia_proposta` + `test_unit_gabbia_lavoro`: 299 passed, 1 skipped. `test_unit_telegram_voce` + `test_unit_gate` + `test_unit_gabbia`: 1235 passed, 2 skipped.
- 150 diff casuali: file vuoti, CRLF, binari, collegamenti, permessi, nomi con a capo, virgolette ed emoji, cartelle diventate file. Tutti applicati e ricalcolati uguali byte per byte.
- `git push` vero contro un server locale (401, 403, rimando a un altro host). Il token non compare mai in stderr, nell'errore o su disco, e non arriva all'altro host.
- 24 mutanti miei: 21 uccisi, 3 vivi (R-1130G-5).

**Elementi esaminati**
- `modules/gabbia/proposta.py:94` — accetta solo un token classico con esattamente `public_repo`; poi controlla che non possa scrivere su `Gasss23/Gas` e che il fork sia quello giusto — rischio: un token che può anche mergiare — ok. Tre mutanti su questi controlli, tutti uccisi.
- `modules/gabbia/proposta.py:169` — il diff ricalcolato deve essere uguale a quello mandato — rischio: un diff ostile che passa e fa altro — ok. Con `--full-index` e un commit con un solo genitore, dalle modifiche del lavoro non può uscire altro.
- `modules/gabbia/proposta.py:143` — git senza configurazione, hook o credenziali dell'operatore; il token sta solo nell'ambiente del push — rischio: token negli argomenti, nel log o verso un altro host — ok.
- `modules/gabbia/proposta.py:137` — ricerca dei segreti nel diff — rischio: file binari — riserva R-1130G-1.
- `modules/gabbia/proposta.py:207` — il commit di partenza deve essere su GitHub — rischio: storia non pubblica, base diversa da `main` — ok per la storia privata, riserva R-1130G-2 per la base.
- `modules/telegram/bot.py:1121` — `/blocca` vale con punteggiatura o testo attaccati, `/sblocca` e `/ferma` no — rischio: un arresto che non parte — ok. Provate 34 forme: `/blocca` parte sempre, tranne `/blocca_`, `/blocca2`, `/bloccaà`, `/ blocca` e il comando per un altro bot. `/ferma` con altro testo risponde che non ha fermato niente.
- `modules/telegram/bot.py:540` — testo della gabbia mostrato come codice, conti in unità UTF-16 — rischio: posizioni sbagliate con le emoji o dopo il taglio a 4096 — ok.
- `modules/gabbia/lavoro.py:950` — barra staccata dai comandi nel testo della gabbia — rischio: comandi toccabili scritti da chi ha lavorato — ok su 16 forme.
- `gas.py:9026` — il file parte solo se è arrivato il messaggio con gli avvisi; l'invito a `/proponi_…` solo dopo il file — ok, mutanti uccisi.
- `modules/gate/gate.py:395` — `claude_gabbia_token` ora coperto dal cancello — ok.

**Riserve**
- **R-1130G-1 BASSA** (`modules/gabbia/proposta.py:137`, `modules/gabbia/lavoro.py:813`): i segreti nei file binari non si vedono.
  - Riprodotto. Il token di Claude in base64 dentro `dati.bin` passa la raccolta, e la ricerca non lo trova nel diff compresso. In base64, al contrario o in esadecimale dentro un binario, la PR si apre.
  - La difesa della fetta è «un occhio umano no» (R-1107G-3), ma un binario l'operatore non lo può leggere. Il messaggio dice quanti sono, non quali.
  - È BASSA perché chi lavora nella gabbia può già mandare fuori quel token dai siti permessi (S-1 della #561). Come quella, diventa MEDIA se il token non si può revocare da solo.
  - È però il requisito di questa fetta, quindi va chiusa prima del merge: rifiutare la PR se il diff ha un `GIT binary patch`, oppure cercare i segreti anche nel diff ricalcolato con `--text`.
- **R-1130G-2 BASSA** (`modules/gabbia/proposta.py:207`): il controllo prova che il commit è pubblico, non che è in `main`.
  - Se `~/Gas` è su un ramo già spinto ma non mergiato, la PR contiene anche le modifiche di quel ramo. Riprodotto: la descrizione dice «file cambiati: 1», la PR ne ha 2. Può succedere, perché l'agente di sviluppo lavora in `~/Gas`.
  - Non esce niente di privato, ma non è più «quello che l'operatore ha letto». Correzione: chiedere a GitHub il confronto fra il commit e `main`, e accettare solo un commit già in `main`.
- **R-1130G-3 BASSA** (`gas.py:9037`, `modules/gabbia/proposta.py:186`, `modules/gabbia/proposta.py:245`): tre testi dicono che il merge resta dell'operatore, ma nessuna regola in vigore lo garantisce.
  - Quando un agente riprende la PR in un ramo del repo, CLAUDE.md §10 gli permette di mergiarla da solo col verdetto pulito. La regola che lo vieta è ancora «da confermare» (stato, voce 16).
  - `reports/proposta_comandi_mac.md:358` dice ancora «Si impone nel codice della fetta 5», e qui non c'è. La domanda va messa in cima all'handoff, nelle decisioni dell'operatore, e la frase va corretta.
- **R-1130G-4 COSMETICA** (`modules/gabbia/lavoro.py:917`): resta un caso della S-1 della #562. Con 15 file da guardare dai nomi lunghi pieni di emoji, e dieci siti rifiutati, il taglio a 4096 ne mostra 12 e il messaggio dice solo «15». Basta accorciare i nomi in unità UTF-16.
- **R-1130G-5 COSMETICA**:
  - una PR già chiusa o mergiata viene annunciata come «PR aperta» (`modules/gabbia/proposta.py:239`);
  - `pytest.ini`, `pyproject.toml`, `setup.cfg` e `tox.ini` non sono fra i file delicati, ma cambiano come girano i test (`modules/gabbia/lavoro.py:840`);
  - tre mutanti vivi: push forzato (`modules/gabbia/proposta.py:215`), stderr di git nel log (`modules/gabbia/proposta.py:220`), testo dell'eccezione nel log (`modules/gabbia/proposta.py:230`).

**Coerenza col progetto**: la strada (a) del §8 è rispettata ed è più stretta della decisione 6, perché la PR la chiede l'operatore. L'apertura automatica di notte è rimandata e dichiarata. Nessuno slicing della cronologia, nessun output simulato, guardrail del kernel non toccati, eccezioni intercettate (§9).

**Rischio escluso, non verificato**
- GitHub vero: regole sui token, rifiuto dei workflow, assenza dei controlli obbligatori sulle PR da fork. Non c'è un token, e qui l'API è finta.
- Telegram vero: che dentro un blocco di codice link e comandi non siano toccabili.
- macOS: git di Homebrew o di Apple, `wc`, `find`.
- Il giro da utente senza privilegi: la cartella di prova è chiusa a tutti tranne root.

Review #1131-G:

## VERDETTO: APPROVATO CON RISERVE

Review #1131-G — chiusura delle riserve della #1130-G e delle richieste S-1 e S-3 di M1 sulla #561. Diff in stage di `claude/mac-gabbia-fetta5` su 7ffe850f: 9 file, +173/−64, sha256 00150b79ff5ed8ff79fddad645af2a49d948ddd351301b88122259ee678782f4, uguale prima e dopo la review. Nessuna ALTA o MEDIA: una BASSA e due COSMETICHE.

**Prove fatte** (in una copia esportata dall'indice)
- Kernel: 1453 PASS, 0 FAIL. Suite gabbia, gabbia_lavoro, gabbia_proposta, telegram_voce e gate: 1549 passed, 3 skipped.
- 16 mutanti miei sul codice nuovo: tutti uccisi, compresi i tre che nella #1130-G erano vivi.
- Rifatti i 150 diff casuali della #1130-G: o la PR è uguale byte per byte, o viene rifiutata perché non si legge.
- Confronto con `main` letto dall'API vera di GitHub, in sola lettura: `main` dà `identical`, un vecchio commit di `main` dà `ahead`, la testa della #562 dà `behind` (quindi rifiutata), un commit inesistente dà 404. Il verso della chiamata è giusto.

**Elementi esaminati**
- `modules/gabbia/proposta.py:201` — niente PR con file binari o caratteri invisibili — rischio: segreto che nessuno può leggere — ok, R-1130G-1 chiusa. Il controllo viene prima di ogni chiamata a GitHub.
- `modules/gabbia/proposta.py:212` — il codice di partenza dev'essere già in `main` — rischio: modifiche mai lette dentro la PR — ok, R-1130G-2 chiusa. Il caso della #1130-G ora viene rifiutato e sul fork non arriva nessun ramo.
- `modules/gabbia/proposta.py:251` — una PR già chiusa viene detta come tale — ok, R-1130G-5 chiusa con i file di configurazione dei test (`modules/gabbia/lavoro.py:843`) e i tre test mancanti.
- `gas.py:9035` — nessun invito a `/proponi_…` nei casi che la PR rifiuterebbe — rischio: due criteri diversi — ok, sono gli stessi.
- `gas.py:9017` — nomi non ASCII tagliati a 50 caratteri — rischio: file da guardare tagliati via — riserva R-1131G-2.
- `modules/gabbia/lavoro.py:719` — il lavoro si ferma con meno di 5 GB liberi — rischio: disco pieno anche dopo l'arresto — riserva R-1131G-1.
- `modules/gabbia/rete.py:29` — tolto `api.github.com`, col test che lo vieta — rischio: qualcosa che lo usa dentro la gabbia — ok: nel repo non lo usa niente dalla gabbia.
- R-1130G-3: tolta la promessa sul merge dai tre testi, e la proposta dice che oggi nessuna regola lo impone. Resta la domanda all'operatore in cima all'handoff.

**Riserve**
- **R-1131G-1 BASSA** (`modules/gabbia/lavoro.py:765`): il controllo dei 5 GB vale solo mentre lavora `claude`, non durante la raccolta delle modifiche, che scrive molto.
  - Misurato: con 1,5 GB di dati casuali lasciati nella copia, la raccolta ne ha scritti altri 3,4 in 98 secondi. Su un Mac più veloce, partendo da 5 GB liberi, il disco può riempirsi per un po'.
  - È BASSA perché si ripulisce da sola in pochi minuti e prima non c'era nessun limite.
  - Correzione: guardare lo spazio anche nella funzione di arresto della raccolta, con una soglia più bassa (per esempio 1 GB).
  - In quel caso le modifiche si perdono, perché superano i 5 MB: «tenendo le modifiche» vale solo se i file grossi sono fuori dal repo o esclusi da `.gitignore`.
- **R-1131G-2 COSMETICA** (`gas.py:9017`): il commento dice che i quindici nomi «ci stanno sempre». Con ogni avviso acceso, dieci siti rifiutati e quindici file binari, delicati e coi permessi cambiati, se ne vedono 13. Basta togliere «sempre», o mostrare meno siti quando i file da guardare sono tanti.
- **R-1131G-3 COSMETICA** (`scripts/gabbia/LEGGIMI.md:58`): la prova di revoca lancia `claude -p "ciao"` senza dire da dove. In `~/Gas` partono gli hook del progetto, e quello di fine sessione può spingere il ramo corrente. Va detto di lanciarla da una cartella vuota, per esempio dopo `cd "$(mktemp -d)"`.

**Coerenza col progetto**: le tre richieste di M1 stringono la gabbia e non toccano guardrail, cancello o sandbox. Nessuno slicing della cronologia, nessun output simulato, eccezioni intercettate (§9).

**Rischio escluso, non verificato**
- La revoca vera di un token di Claude: serve l'account dell'operatore, e la fonte del percorso è di terzi, come dice il LEGGIMI.
- macOS: lo spazio libero su APFS può risultare più basso di quello mostrato dal Finder.
- GitHub in scrittura e Telegram vero.
- Il giro da utente senza privilegi: la mia cartella di prova è chiusa a tutti tranne root.

Review #1132-G:

## VERDETTO: APPROVATO CON RISERVE

Review #1132-G — PR #564, note V-1…V-5 della verifica esterna (issuecomment-8121799481) e riserve della #1131-G. Diff in stage di `claude/mac-gabbia-fetta5` su 6cd4388d: 7 file, +78/−19, sha256 9130c8c8280cc7aac7d2bf333f2749f8e450979fcb4492650f6ed58faac515da, uguale prima e dopo la review. Nessuna ALTA, MEDIA o BASSA: due COSMETICHE.

**La domanda principale: V-1 non apre un buco.**
- Ho confrontato la regola vecchia e la nuova su 689 diff fatti da git, ognuno con un segreto aggiunto: com'è, al contrario, in esadecimale o in base64, spezzato fino a tre righe, con fine riga Unix o Windows, nel nome di un file o nella destinazione di un collegamento. La vecchia ne trova 689, la nuova 689.
- La nuova trova anche un caso che prima sfuggiva: il segreto spezzato attorno a una riga che c'era già.
- Le righe non più guardate (contesto e righe tolte) vengono dal commit di partenza, che dev'essere già in `main`, e il diff ricalcolato dev'essere uguale byte per byte. Quindi sono già pubbliche.
- Il token di Claude nel diff viene ancora cercato ovunque alla raccolta, contesto compreso.

**Prove fatte** (in una copia esportata dall'indice)
- Kernel: 1453 PASS, 0 FAIL. Suite gabbia, gabbia_lavoro, gabbia_proposta, telegram_voce e gate: 1558 passed, 3 skipped.
- Rifatti i 150 diff casuali: PR uguale byte per byte, oppure rifiutata perché non si legge.
- 16 mutanti miei: 13 uccisi, 3 vivi (nelle riserve).
- Merge 6cd4388d: fuori da `reports/` nessuna differenza da b0c50e7c, e `main` 39a7086d è dentro.

**Elementi esaminati**
- `modules/gabbia/proposta.py:142` — segreti cercati solo in righe aggiunte e nomi — rischio: un segreto che ora passa — ok. Una modifica accanto a una chiave finta già nel repo ora apre la PR.
- `modules/gabbia/lavoro.py:837` — caratteri invisibili cercati anche nei nomi — rischio: file vuoto con un nome ingannevole — ok, provato fino a `proponi`: rifiutato. Nessun file del repo ha oggi un nome così.
- `modules/gabbia/proposta.py:208` — token di Claude presente ma illeggibile: PR non aperta — rischio: controllo saltato in silenzio — ok, mutanti uccisi in entrambi i versi.
- `modules/gabbia/lavoro.py:770` — spazio controllato anche durante la raccolta, a 1 GB — rischio: disco pieno dopo l'arresto — ok, R-1131G-1 chiusa.
- `modules/telegram/bot.py:1141` — `/lavora` vale solo seguito da spazio o fine testo — rischio: lavori a pagamento partiti per sbaglio, o `/blocca!` rotto — ok: `/lavora.py…` e `/lavora, anzi no` non partono, `/blocca!` resta com'era.
- `modules/telegram/bot.py:1543` — compito vuoto — riserva R-1132G-1.
- `modules/gabbia/lavoro.py:855` — `modules/memory` e `modules/sottofondo` fra i delicati — ok.
- R-1131G-2 e R-1131G-3: commento corretto, e la prova di revoca parte da una cartella vuota — chiuse.

**Riserve**
- **R-1132G-1 COSMETICA** (`modules/telegram/bot.py:1543`): tolto il controllo che ci fosse almeno una lettera, `/lavora ?` e `/lavora ...` fanno partire un lavoro a pagamento col compito «?». Prima di questo diff rispondevano con l'uso. Riprodotto. Basta rimettere `not re.search(r"\w", gabbia[1])`: con quella riga i test restano verdi.
- **R-1132G-2 COSMETICA**: due difese funzionano, ma nessun test le tiene ferme:
  - il segreto spezzato su righe con fine riga Windows (`modules/gabbia/proposta.py:142`);
  - il nome invisibile di un file vuoto dentro `proponi` (`modules/gabbia/proposta.py:204`).

**Coerenza col progetto**: le modifiche stringono o correggono falsi rifiuti; cancello, sandbox e guardrail del kernel non sono toccati. Nessuno slicing della cronologia, nessun output simulato, eccezioni intercettate (§9).

**Rischio escluso, non verificato**
- GitHub in scrittura, Telegram vero e macOS: non disponibili qui.
- Il giro da utente senza privilegi: la mia cartella di prova è chiusa a tutti tranne root.
- Il codice della #560 già su `main` non è stato riletto: ho solo controllato che il merge non cambi niente fuori da `reports/`.

Review #1134-G:

## VERDETTO: APPROVATO CON RISERVE

Review #1134-G — PR #564, due diff in fila. Nessuna ALTA, MEDIA o BASSA: una COSMETICA, solo in un report.
- **A**: merge in stage di `claude/mac-gabbia-fetta4` 25a12345 (#562 riallineata a `main` db9f6b12) su 074d18ab. 6 file, +21/−14, sha256 a2da29fcdd028058db84b041b50f977ac98cfd4b6c7fd39acc4ef8eae82080c4, uguale prima e dopo.
- **B**: `ultime5.patch`, sha256 4a446576e903c37be5dbdb7d7f7399fccf9fc58a5197ea8386e56e5e482a0cc3, 4 file. Applicata da me sopra A, dà gli stessi file della copia preparata.

**Diff A: il merge è pulito**
- `CLAUDE.md` e `.claude/commands/fine-task.md` sono identici a `main`. Nessun file di codice, test, script o CI cambia rispetto al ramo.
- Memoria del revisore: nessuna riga persa o doppia da nessuna delle due parti. Nessun conflitto rimasto, nessun marcatore.
- Stato: è quello del ramo più le righe della #562 e della #559. Le sei righe della #562 che mancano sono le versioni vecchie di voci che il ramo aveva già aggiornato.
- Fatti controllati via API in sola lettura: PR aperte, i tre verdetti del bot citati (commit e livello), la run 52384647514 (rossa, su 6c6f63c2).
- La R-1133G-1 è chiusa: la proposta ora dice che il secondo passaggio lo lancia M1.

**Diff B: le due riserve sono chiuse**
- Su A+B, kernel: 1453 PASS, 0 FAIL. Suite gabbia, gabbia_lavoro, gabbia_proposta, telegram_voce, gate e voce_ascolto: 2018 passed, 3 skipped.
- I tre mutanti rimasti vivi nella #1132-G ora muoiono tutti.
- Test della voce: ho fatto scattare l'orologio a ogni chiamata, cioè il caso raro della CI reso certo. Il test vecchio è rosso, quello nuovo è verde. La causa indicata è quella giusta.

**Elementi esaminati**
- `modules/telegram/bot.py:1543` — `/lavora` senza nemmeno una lettera risponde con l'uso — rischio: un lavoro a pagamento partito per sbaglio — ok, R-1132G-1 chiusa: `/lavora ?` e `/lavora ...` non lanciano niente.
- `modules/gabbia/proposta.py:142` — segreto spezzato su righe con fine riga Windows — rischio: difesa senza test — ok, ora un test la tiene ferma.
- `modules/gabbia/proposta.py:204` — nome invisibile di un file vuoto rifiutato dalla PR — rischio: difesa senza test — ok, ora un test la tiene ferma. R-1132G-2 chiusa.
- `tests/test_unit_voce_ascolto.py:4056` — ora ferma nel test della registrazione — rischio: nascondere un difetto vero — ok: controlla ancora numero e nomi dei file, e il codice della voce non cambia.

**Riserve**
- **R-1134G-1 COSMETICA** (`reports/stato_progetto.md:167`): per esiti e riserve delle review della #564 lo stato rimanda all'handoff, che però viene scartato al merge successivo. Oggi non si perde niente, perché le riserve sono corrette e la domanda sul «mergia» è già scritta alla riga dopo. Basta aggiungere «tutte corrette», oppure elencare lì quelle che restano.

**Coerenza col progetto**: il merge porta nel ramo la regola nuova di CLAUDE.md §3-E, già su `main`. Questa è una fetta di sicurezza, quindi prima del merge serve il secondo passaggio lanciato da M1, e un MEDIA o un ALTA lo blocca. Nessuno slicing della cronologia, nessun output simulato, guardrail non toccati.

**Rischio escluso, non verificato**
- La CI sull'albero unito: parte solo col push.
- macOS, GitHub in scrittura e Telegram vero: non disponibili qui.
- Il giro da utente senza privilegi: la mia cartella di prova è chiusa a tutti tranne root.
- Il contenuto della #559: ho controllato solo che sia uguale a `main`.

## §5 DELTA TEST DEL MOTORE

- `tests/test_unit_gabbia_proposta.py` (nuovo): `91 passed`. Veri: git, il repo di partenza, il fork. Finta: l'API di GitHub.
- `tests/test_unit_gabbia_lavoro.py`: `194 passed, 1 skipped` (#562) → `233 passed, 1 skipped`.
- Insieme largo (telegram, sottofondo, claude_cli, gate, voce, manutenzione, dotenv, richieste, web_proxy, gabbia, gabbia_lavoro, gabbia_proposta): `3167 passed, 4 skipped`.
- gabbia + gabbia_lavoro + gabbia_proposta da utente senza privilegi (uid 65534): `469 passed, 1 skipped`.
- Kernel: `=== RIEPILOGO: 1453 PASS, 0 FAIL ===`, uguale alla #562.
- `tests/test_unit_voce_ascolto.py`: `459 passed`, invariato; con l'orologio che scatta a ogni chiamata il test vecchio è rosso e quello nuovo verde (prova del revisore).
- Circa 110 mutanti miei sul codice nuovo: tutti uccisi, dopo aver aggiunto i test o tolto il codice che non serviva.

## §6 STATO CI

Run sul ramo al momento della scrittura (`gh api repos/Gasss23/Gas/actions/runs?branch=claude/mac-gabbia-fetta5`):

```
52391055709 verifica-bot 7ad01b1c completed skipped
52391051071 CI 7ad01b1c in_progress null
52390186830 verifica-bot 4fdef3a0 completed skipped
52390184586 CI 4fdef3a0 in_progress null
52114133871 verifica-bot b0c50e7c completed skipped
52114130745 CI b0c50e7c completed success
52113956296 verifica-bot 01abaa3d completed skipped
52113950952 CI 01abaa3d completed failure
```

- 7ffe850f (fetta 5): nessuna run su questo SHA; il suo albero, con le correzioni, lo prova la run di 01abaa3d, dello stesso push.
- 01abaa3d: run propria; `unit-suite` verde, `handoff-check` rosso, atteso (l'handoff era nel commit dopo).
- b0c50e7c (report): run propria, verde.
- 6cd4388d, ec2c53c9, 074d18ab (memoria del revisore), 206be71d e 00012505: nessuna run su questi SHA; il loro albero lo prova la run di 4fdef3a0, dello stesso push.
- 4fdef3a0 e 7ad01b1c (report, stesso codice): run in corso alla scrittura.
- Commit di questo giro: run non ancora disponibile alla scrittura dell'handoff.
- I commit di #560, #561 e #562 hanno le loro run nei loro handoff; la CI rossa su 6c6f63c2 della #562 è il test instabile corretto qui.
- Bot: parte con l'etichetta `verifica`, messa dopo questo push.

## §7 RISERVE APERTE

- R-1130G-3 BASSA, resto: nessuna regola impone che il merge del codice scritto da Gas aspetti l'operatore. È la decisione 4 del §0.
- S-1 del secondo passaggio di M1 sulla #561, resto: tolto `api.github.com` dall'elenco, ma verso `github.com` e i registri il token di Claude della gabbia può ancora uscire. Diventa MEDIA se non si può revocare: è la prova da fare prima di crearlo.
- S-4 della #562, resto dichiarato: nelle modifiche e nel messaggio il token codificato apposta non si riconosce; prima di una PR si cercano anche le codifiche comuni.
- Secondo passaggio di M1 su questa PR: da fare sulla testa di questo push. Verifica esterna su 4fdef3a0, stesso codice: in corso.
- V-1 BASSA del bot sulla #562 su 25a12345 (https://github.com/Gasss23/Gas/pull/562#pullrequestreview-6536709760): `ferma` su un lavoro rimasto senza chi lo segue uccide anche i comandi di un doctor in corso, che dà un FAIL falso (verso sicuro). V-2 COSMETICA: le suite isolano la cartella dei lavori, non il comando che uccide i processi. Nella fetta sulla sonda.
- V-6 COSMETICA della verifica esterna: durante `/proponi` il bot non legge altri messaggi, quindi `/ferma` e `/blocca` da Telegram aspettano (dal terminale no).
- Limiti dichiarati: GitHub vero, Telegram vero e macOS non provati da qui; l'API di GitHub nei test è finta. Che Telegram non renda toccabili i link dentro un blocco di codice non è stato possibile leggerlo nella documentazione (sito non raggiungibile da qui): i comandi hanno la barra staccata, i link no. Il token codificato in un modo non comune passa i controlli: per questo la PR la chiede chi ha letto le modifiche.
- Aperte dalle PR sotto: quelle del §7 della #562, meno le BASSE S-1..S-4 di M1, chiuse qui.

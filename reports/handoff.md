# HANDOFF — Dossier di fine sessione

**Sessione:** 2026-12-29 — comandi sul Mac, fetta 6: la sonda prova di più, note basse della gabbia (sotto-chat di M1; `reports/proposta_comandi_mac.md` §7)

---

## §0 DECISIONI UMANE RICHIESTE

1. Merge della PR #567 (https://github.com/Gasss23/Gas/pull/567): **basta questo**. Il ramo contiene per intero #561, #562 e #564 ed è allineato a main (con #568 e #569): GitHub segna mergiate anche quelle. La #564 da sola ora ha conflitti con main e non va riallineata. È una fetta di sicurezza e tocca `scripts/` e `.github/`: `verifica-bot` sarà neutral, quindi il merge lo decide l'operatore (CLAUDE.md §10). Prima servono, su questa testa: CI, bot e verifica esterna; il controllo di M1 che la sua MEDIA sulla #564 (S-1, https://github.com/Gasss23/Gas/pull/564#issuecomment-8165894581) è chiusa; la prova della sonda sul Mac («Da fare sul Mac» nello stato), che non installa niente e non tocca `~/Gas`.
2. PR a parte sulla macchina di controllo, da assegnare (M1): `python3 -I -c` al posto di `python3 -c` in `.claude/hooks/promemoria_end.sh` e `.claude/hooks/review_gate.sh`. Oggi un ramo con una cartella `json/` nella radice fa girare il suo codice al primo hook. Raccomandazione: sì, prima di riprendere PR di altri.
3. Account GitHub di Gas, solo se si vuole usare `/proponi`: secondo account, fork e token classico col solo `public_repo` (passi in `scripts/gabbia/LEGGIMI.md`). Senza, il resto funziona e il comando non viene proposto.
4. Regola di merge per il codice di Gas (§8 della proposta): quando un agente riprende una PR di Gas, il merge resta all'operatore anche col verdetto pulito. Raccomandazione: sì.
5. PR aperte da Gas da solo, di notte: non costruite, scelta a parte dopo le prime PR chieste a mano.

---

## §1 SCOPE & ESITO FETTE

- **Bot (https://github.com/Gasss23/Gas/pull/567#pullrequestreview-6538522605) e verifica esterna (https://github.com/Gasss23/Gas/pull/567#issuecomment-8170422405) su 76fd40d6: APPROVATO CON RISERVE**, nessuna ALTA o MEDIA: `CHIUSE` in 663bf546.
  - Bot V-1 e verifica esterna V-2, BASSE: `/proponi_…` prepara la PR in un processo a parte e l'esito arriva in privato; prima il bot Telegram non leggeva altri messaggi, `/blocca` compreso.
  - Verifica esterna V-1 BASSA: un pacchetto in una cartella di `scripts/`, che prenderebbe il posto di uno script di controllo, non si propone.
  - Verifica esterna V-3 e V-4 e bot V-2, COSMETICHE: disco pieno alla copia di prova, caratteri ad uso privato, un nome pubblico e una riga lunga.
- **Secondo passaggio di M1 sulla #567 su 9dd6ff71, APPROVATO CON RISERVE** (https://github.com/Gasss23/Gas/pull/567#issuecomment-8169162289), solo note basse: `CHIUSE` in c8d957a6. S-1 BASSA: la sonda prova anche `::1`. S-2 BASSA: conta come diniego solo l'uscita di `curl` per «non connesso», con un controllo positivo, e il messaggio dice cosa è successo. S-3 COSMETICA: solo gli errori del computer danno «non provata».
- **Secondo passaggio di M1 sulla #564 su b95d5827** (https://github.com/Gasss23/Gas/pull/564#issuecomment-8165894581), una MEDIA che bloccava il merge: corretta in 79284f04, che è in questo ramo. **M1 deve ancora confermarlo su questa testa**.
- **La sonda prova di più** (secondo passaggio di M1 sulla #560, https://github.com/Gasss23/Gas/pull/560#issuecomment-8119724444): `FATTA`. S-2: socket Unix nella copia, indirizzo IP, altra porta e un altro nome nel tunnel di un sito permesso. S-3: con la porta occupata il doctor dice come sapere chi la tiene. S-4: limite scritto in `modules/web/proxy.py`. S-6: i file scritti fuori da una gabbia bucata, che solo l'amministratore può togliere, vengono nominati.
- **S-5 di M1 sulla #560** (cartella madre che è un collegamento, COSMETICA): `DEFERITA — cambia scripts/gabbia/lancia.sh, quindi chiede di reinstallare la gabbia con la password dell'operatore; al prossimo cambio di quel file`.
- **Bot sulla #564 su 528b5656, APPROVATO CON RISERVE** (https://github.com/Gasss23/Gas/pull/564#pullrequestreview-6537683151): `CHIUSE`. V-1 BASSA: i file sciolti in `scripts/`, la catena di controllo, non si propongono. V-2 BASSA (anche R-1137G-1): i report con regole e decisioni sono fra i file da guardare. V-3 COSMETICA: al posto di un comando che sarebbe rifiutato Gas dice il perché.
- **Verifica esterna sulla #564 su 528b5656, APPROVATO CON RISERVE** (https://github.com/Gasss23/Gas/pull/564#issuecomment-8167847611), nessuna ALTA o MEDIA: `CHIUSE`. V-1 BASSA: altri caratteri che non si vedono, tabulazioni in mezzo alle righe, fine riga mescolati. V-2 BASSA e V-4 COSMETICA: come V-1, V-2 e V-3 del bot. V-3 COSMETICA: un `/proponi` scritto a metà riceve l'uso. V-5 COSMETICA: commento sul tetto, misura giusta.
- **Bot sulla #562 su 25a12345** (https://github.com/Gasss23/Gas/pull/562#pullrequestreview-6536709760): `CHIUSE`. V-1 BASSA: `ferma` su un lavoro rimasto senza chi lo segue prende il turno della gabbia prima di uccidere; con un doctor in corso non uccide e lo dice. V-2 COSMETICA: la docstring di `tests/conftest.py` dice cosa isola davvero.

---

## §2 GIT DIFF --STAT (sessione)

BASE = d1850a26 (merge-base con main; il diff comprende #561, #562 e #564).

```
 .claude/agents/memoria_revisore.md |   71 ++++++++++++++++
 .github/workflows/ci.yml           |    2 +-
 .gitignore                         |    2 +
 gas.py                             |  126 +++++++++++++++++++++++++++-
 modules/gabbia/__init__.py         |  150 ++++++++++++++++++++++++---------
 modules/gabbia/lavoro.py           | 1038 +++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++
 modules/gabbia/proposta.py         |  324 ++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++
 modules/gabbia/rete.py             |   15 ++--
 modules/gate/gate.py               |    3 +-
 modules/sottofondo/__init__.py     |   18 +++-
 modules/telegram/bot.py            |  130 +++++++++++++++++++++++++++--
 modules/web/proxy.py               |   55 ++++++++++---
 reports/bacheca.md                 |    1 +
 reports/diff_sessione.md           |   22 +++--
 reports/handoff.md                 | n/d
 reports/proposta_comandi_mac.md    |   77 ++++++++++-------
 reports/roadmap.md                 |    4 +-
 reports/stato_progetto.md          |   91 ++++++++++++++------
 reports/stato_storico.md           |   25 ++++++
 reports/ultimo_report.md           |   72 ++++++++--------
 scripts/gabbia/LEGGIMI.md          |  168 +++++++++++++++++++++++++++++++++----
 tests/conftest.py                  |   13 +++
 tests/test_unit_gabbia.py          |  260 ++++++++++++++++++++++++++++++++++++++++++++++++++++------
 tests/test_unit_gabbia_lavoro.py   | 1616 ++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++
 tests/test_unit_gabbia_proposta.py |  636 ++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++
 tests/test_unit_gate.py            |    2 +
 tests/test_unit_kernel.py          |    4 +
 tests/test_unit_sottofondo.py      |   20 +++++
 tests/test_unit_telegram_voce.py   |    3 +
 tests/test_unit_voce_ascolto.py    |    6 +-
 tests/test_unit_web_proxy.py       |  113 +++++++++++++++++++++++++
```

NB: la riga di `reports/handoff.md` porta `n/d` (il suo conteggio non è misurabile mentre si scrive) e la riga di totale è tolta (regola «n/d», decisione dell'operatore del 24-10).

## §3 GIT LOG --ONELINE (sessione)

```
19bd54b8 Merge origin/main (#569) in claude/mac-gabbia-fetta6: solo report
663bf546 fix(gabbia): la PR di Gas si prepara in un processo a parte; note di bot e verifica esterna sulla #567
76fd40d6 docs(fine-task): #567 da sola al posto di #561, #562 e #564, note di M1 chiuse, verdetti #1141-G e #1142-G, stato e report
577aaa8a Merge origin/main (#568) in claude/mac-gabbia-fetta6: solo report
c8d957a6 fix(gabbia): la sonda prova anche ::1 e conta come diniego solo il «non connesso» di curl
9dd6ff71 docs(fine-task): fetta 6 dei comandi sul Mac (#567, in bozza), verdetti da #1138-G a #1140-G, giri sulla #564, stato e report
c8428204 docs(gabbia): commento sul tetto degli spazi strani, misura giusta (R-1139G-1)
ae9b62f7 fix(gabbia): la sonda prova anche IP, altre porte, socket Unix e nomi scambiati; note basse sulla PR di Gas
528b5656 docs(fine-task): #564 dopo il secondo passaggio di M1, verdetti da #1135-G a #1137-G, main unito, stato e report
4b2a885d Merge origin/main (#565, #566) in claude/mac-gabbia-fetta5: solo report
79284f04 fix(gabbia): Gas non propone file che agiscono appena scaricato il ramo; comando legato alle modifiche lette
a1777c16 Merge origin/main (#563, CRM) in claude/mac-gabbia-fetta5
b95d5827 docs(fine-task): #564, run e commit aggiornati nell'handoff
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

NB: il commit di fine-task che contiene questo file non compare in questo log, per costruzione. Di questa fetta sono ae9b62f7, c8428204, 9dd6ff71, c8d957a6, 577aaa8a, 76fd40d6, 663bf546 e 19bd54b8; gli altri sono della #564 e delle PR sotto.

## §4 VERDETTO DEL REVISORE (per commit motore)

Commit ae9b62f7 (tutta la fetta): review #1138-G su una prima versione, mai messa in un commit, e #1139-G su quella committata. Commit c8428204 (un commento): review #1140-G. Commit c8d957a6 (secondo passaggio di M1): review #1141-G su una prima versione, mai messa in un commit, e #1142-G su quella committata. Commit 663bf546 (note del bot e della verifica esterna su 76fd40d6): review #1143-G su una prima versione, mai messa in un commit, e #1144-G su quella committata. Merge 577aaa8a (#568 da main) e 19bd54b8 (#569 da main): solo report, nessuna review. Verdetti integrali; tolte solo le note per chi committa, che il revisore ha messo fuori dal verdetto.

I commit della #564 compresi nel ramo hanno i loro verdetti nel suo handoff (`git show 528b5656:reports/handoff.md`, §4).

Review #1138-G (prima versione, mai messa in un commit):

## VERDETTO: APPROVATO CON RISERVE

Review #1138-G — fetta nuova, chiude le note basse rimaste sulla gabbia. Diff in stage di `claude/mac-gabbia-fetta6` su 528b5656: 10 file, +209/−61, sha256 341a6a127d77b59a8f3f32408c05b093d8499aabc41aa80cf52a8f3ee338f4f7, uguale prima e dopo la review. Nessuna ALTA o MEDIA: una BASSA e una COSMETICA.

**Le tre cose che mi hai chiesto**
- **FAIL falso sul Mac vero**: non ne ho trovati, ma da qui il Mac non si prova.
  - Il percorso del socket è di 45 caratteri, il tetto è 104.
  - Il socket lo può togliere l'altro utente, perché la cartella della copia è scrivibile dal gruppo; se la sonda si interrompe lo toglie quella dopo.
  - Tempi: con l'orologio finto e 0,8 secondi per comando la sonda dura 28,8 secondi su 45, senza le cartelle vietate vere. Anche contandole (circa 48 comandi) resta sotto.
  - L'unico FAIL falso possibile è un curl di Apple senza socket Unix. È il verso sicuro, e si controlla con un comando (nota 1).
- **Conto dei collegamenti**: giusto. Il secondo è atteso solo dalla prova del nome diverso; prima, un collegamento in più dà ancora FAIL. Tutti i mutanti su questo conto sono morti.
- **`ferma`**: ridà sempre turno e lucchetto. Provato con kill riuscito, rifiutato, `OSError`, `RuntimeError` e porta occupata.

**Elementi esaminati**
- `modules/gabbia/lavoro.py:294` — il turno preso prima del kill — rischio: uccidere i comandi di un doctor, o restare col turno in mano — ok. Se la porta è occupata non uccide e indica «blocca».
- `modules/gabbia/__init__.py:578` — un altro nome nel tunnel di un sito permesso — rischio: controllo che passa anche se il proxy lascia passare — ok, provato col curl vero di Linux e con un proxy guasto.
- `modules/gabbia/__init__.py:559` — socket Unix, compreso il curl che non conosce l'opzione — ok.
- `modules/gabbia/__init__.py:555` — permessi del socket nella copia — riserva R-1138G-1.
- `modules/gabbia/__init__.py:658` — resti scritti fuori da una gabbia bucata, nominati anche quando la sonda va bene — rischio: nomi ostili nel messaggio — ok, il formato del nome è fisso.
- `modules/gabbia/proposta.py:67` — i file sciolti in `scripts/` non si propongono — rischio: falsi rifiuti — ok: nessuna delle ultime 400 modifiche di `main` li tocca.
- `modules/gabbia/proposta.py:196` e `gas.py:9035` — `perche_no` usato sia da Gas sia da `proponi` — rischio: due criteri diversi — ok, è la stessa funzione.
- `modules/gabbia/lavoro.py:881` — report con regole e decisioni fra i file da guardare — ok, R-1137G-1 chiusa.
- `modules/web/proxy.py:34` — limite sul messaggio TLS ripetuto — ok, corrisponde al codice.
- `tests/conftest.py:68` — la docstring ora dice cosa isola davvero — ok.

**Riserve**
- **R-1138G-1 BASSA** (`modules/gabbia/__init__.py:555`): la sonda crea il socket nella copia **dopo** averla passata all'altro utente, e poi ne cambia i permessi seguendo i collegamenti.
  - Se fra i due passi un processo di quell'utente sostituisce `.s` con un collegamento, il file a cui punta diventa scrivibile da tutti. Riprodotto: un file 0600 dell'operatore è diventato 0666.
  - È la regola 2 del §5 (`reports/proposta_comandi_mac.md:210`): il kernel non scrive nella copia dopo il passaggio.
  - È BASSA perché all'inizio la sonda uccide tutti i processi di quell'utente: servirebbe un resto di un lavoro che sfugge al kill proprio in quel momento.
  - Correzione provata: `os.chmod(copia / ".s", 0o666, follow_symlinks=False)`. Il file resta 0600 e le prove della gabbia restano verdi (156 passed, 2 skipped). Creare il socket prima del passaggio invece non va: se la gabbia è rotta, `.s` resta lì.
- **R-1138G-2 COSMETICA**:
  - `lsof` senza `sudo`, per quanto ne so, sul Mac mostra solo i programmi del proprio utente. Se la porta la tiene un altro, il comando indicato (`modules/gabbia/__init__.py:429`) non dice niente: meglio `sudo lsof`, lì e nel LEGGIMI;
  - se il proxy ha già lasciato passare il nome sbagliato ma curl non risponde, la sonda dice «non provata» e non FAIL (`modules/gabbia/__init__.py:600`), mentre il fatto si vede. Caso raro, perché curl ha un tempo massimo di 5 secondi.

**Prove fatte** (in copie esportate dall'indice)
- Kernel: 1453 PASS, 0 FAIL. Suite gabbia, gabbia_lavoro, gabbia_proposta, telegram_voce, gate e web_proxy: 1796 passed, 4 skipped.
- 14 mutanti miei: 12 uccisi. I due vivi non contano: uno viene ripreso dal controllo successivo, l'altro lascia solo un socket non chiuso.

**Coerenza col progetto**: chiude note già tracciate, non allarga niente. La S-5 di M1 è rimandata con un motivo che condivido: per una cosmetica servirebbe la password dell'operatore. Nessuno slicing della cronologia, nessun output simulato, guardrail del kernel non toccati, eccezioni intercettate (§9).

**Rischio escluso, non verificato**
- macOS: Seatbelt con un socket Unix, curl di Apple, `find`, `lsof`, durata vera della sonda.
- Il giro da utente senza privilegi: la mia cartella di prova è chiusa a tutti tranne root.
- La porta occupata solo su `::1`: qui IPv6 non c'è.

Review #1139-G:

## VERDETTO: APPROVATO CON RISERVE

Review #1139-G — riserve della #1138-G e verifica esterna sulla #564 (issuecomment-8167847611). Diff in stage di `claude/mac-gabbia-fetta6` su 528b5656, che comprende quello della #1138-G: 11 file, +270/−74, sha256 d598f2dcecc0860328d402a09cbb0a9c4dae3d63d05d4f1d1832ac48b40e243c, uguale prima e dopo la review. Nessuna ALTA, MEDIA o BASSA: resta una COSMETICA, un commento.

**Cosa è chiuso**
- **R-1138G-1**: col socket sostituito da un collegamento, il file dell'operatore resta 0600. Il test muore senza la correzione.
- **R-1138G-2**: `sudo lsof` nel messaggio e nel LEGGIMI; un nome sbagliato già passato dà un difetto anche se curl tace.
- **V-1 della verifica esterna**: ho provato tutti i caratteri che lo standard Unicode dice di non mostrare (17 intervalli). Nessuno passa più. Rifiutati anche spazi e tabulazioni alternati fra le parole, e fine riga mescolati.
- **V-3**: `/proponi g-…`, `/proponi_<id>` e il comando seguito da altro testo rispondono con l'uso.
- **V-2 e V-4**: già chiuse nella #1138-G. **V-5**: non ancora, vedi la riserva.

**Falsi rifiuti: rischio basso per un lavoro vero**
- Fuori da `reports/` e `.claude/` gli spazi strani sono **zero** in tutte le modifiche di `main` che ho potuto contare: 138 singole e 135 PR intere.
- Sulle stesse cartelle, 4 PR su 139 sarebbero rifiutate, tutte per caratteri invisibili veri scritti nel codice o nei test.
- Con `reports/` dentro sono 34 su 178. Le otto che ho aperto vengono da `reports/handoff.md` e dalla memoria del revisore, come dici tu.

**Elementi esaminati**
- `modules/gabbia/lavoro.py:845` — intervalli di caratteri allargati — rischio: bloccare testo normale — ok.
- `modules/gabbia/lavoro.py:863` — fine riga mescolati, contati file per file — rischio: rifiutare un file tutto di Windows — ok: un file così conta uno, non uno per riga.
- `modules/gabbia/lavoro.py:867` — tabulazioni in mezzo alle righe — rischio: rifiutare il rientro — ok, quelle a inizio riga non contano.
- `modules/gabbia/__init__.py:556` — permessi del socket senza seguire collegamenti — ok.
- `modules/gabbia/__init__.py:603` — nome scambiato visto anche senza risposta di curl — rischio: FAIL falso — ok: se il proxy ha rifiutato non arriva nessun byte.
- `modules/telegram/bot.py:1126` — `/proponi` scritto a metà — rischio: rispondere a comandi di altri bot o a testo normale — ok su 15 forme.

**Riserva**
- **R-1139G-1 COSMETICA** (`modules/gabbia/lavoro.py:840`): il commento sul tetto dice ancora «al più 7», ma quel numero era del conto vecchio. Col conto nuovo il massimo è 28 nelle modifiche singole e 60 nelle PR intere, tutto in `reports/handoff.md`. Testo giusto: «fuori da `reports/` nelle modifiche di main non ce n'è nessuno». È quello che chiedeva la V-5.

**Prove fatte** (in copie esportate dall'indice)
- Kernel: 1453 PASS, 0 FAIL. Suite gabbia, gabbia_lavoro, gabbia_proposta, telegram_voce, gate e web_proxy: 1815 passed, 4 skipped.
- 10 mutanti miei sul codice nuovo: tutti uccisi.
- Tempi: al più 2 secondi su 5 MB, nella forma peggiore fra cinque.

**Coerenza col progetto**: chiude solo note basse e stringe i controlli. Nessuno slicing della cronologia, nessun output simulato, guardrail del kernel non toccati, eccezioni intercettate (§9).

**Rischio escluso, non verificato**
- macOS: Seatbelt, curl di Apple, `lsof`, durata vera della sonda.
- Come GitHub e Telegram mostrano davvero quei caratteri.
- Il giro da utente senza privilegi: la mia cartella di prova è chiusa a tutti tranne root.
- La storia completa di `main`: questo clone è parziale, quindi le PR intere sono 178 e non tutte.

Review #1140-G:

## VERDETTO: APPROVATO

Review #1140-G — solo il commento della R-1139G-1. Diff in stage di `claude/mac-gabbia-fetta6` su ae9b62f7: 1 file, +1/−1, sha256 f84e2458c1a520f70eabf717f001b9d707113dca9cf77e382b34df7134805a25, uguale prima e dopo la review. Nessuna riserva nuova; la R-1139G-1 è chiusa, e con lei la V-5 della verifica esterna.

**Elementi esaminati**
- `modules/gabbia/lavoro.py:840` — il commento sul tetto ora dice che nelle modifiche di `main`, fuori da `reports/` e `.claude/`, spazi strani non ce n'è nessuno — rischio: un'altra affermazione sbagliata — ok, è vero. Ho rimisurato togliendo solo `reports/`: zero in 330 modifiche singole (fra le ultime 600) e zero in 144 PR intere, anche contando `.claude/`.
- `modules/gabbia/lavoro.py:868` — il confronto col tetto — rischio: codice cambiato insieme al commento — ok: il valore resta 20 e la riga è la stessa.

**Prove fatte**
- L'albero in stage è uguale a quello della #1139-G tranne questa riga: ae9b62f7 contiene quel diff così com'era.
- I test del conto e dei caratteri invisibili: 75 passed.

**Rischio escluso, non verificato**
- Le modifiche di `main` più vecchie: questo clone è parziale, quindi il commento vale per la storia che si vede da qui.
- Le modifiche con caratteri invisibili veri: vengono rifiutate prima del conto, quindi non sono nella misura.
- Kernel e insieme largo non rilanciati, perché non cambia nessuna istruzione.

Review #1141-G (prima versione, mai messa in un commit):

## VERDETTO: APPROVATO CON RISERVE

Review #1141-G — PR #567, chiusura del secondo passaggio di M1 (issuecomment-8169162289). Diff in stage di `claude/mac-gabbia-fetta6` su 9dd6ff71: 3 file, +113/−39, sha256 a21ec6c47307b59a2752585048af51f31e02fcc9a89dc32635910a939e1bfe66, uguale prima e dopo la review. S-1, S-2 e S-3 sono chiuse. Nessuna ALTA, MEDIA o BASSA: due COSMETICHE.

**Rischio di FAIL falso sul Mac vero**
- **curl esce 7 quando la connessione è negata?** Sì, per quanto si può provare da qui. Ho fatto rifiutare al curl vero sia la connessione sia la creazione del socket, con i due errori possibili («operazione non permessa» e «permesso negato»). Su `127.0.0.1`, `::1` e socket Unix esce sempre 7.
- **Il codice arriva intatto da sudo e dal lanciatore?** Sì. Il lanciatore passa il controllo al programma senza restare in mezzo, e sul Mac la sonda della #560 è già OK dal 28-12, con prove che dipendono da quei codici. Profilo e lanciatore sono gli stessi installati.
- **`127.0.0.1` e socket Unix**: rischio basso. Sul Mac curl raggiunge già il proxy su `127.0.0.1` dalla gabbia, quindi quell'indirizzo lo risolve.
- **`::1`**: è il punto non provato. Per quanto ricordo, il curl di Apple passa dal risolutore di sistema anche per gli indirizzi numerici. Se nella gabbia non risolve `::1` uscirebbe 6, e il doctor darebbe un FAIL falso. Il messaggio lo direbbe («curl esce 6»), ma nessun lavoro partirebbe. Si prova prima del merge: nota 1.
- **Quali errori del sistema diventano FAIL**: ne ho provati 19. Disco pieno, quota, troppi file aperti, memoria, errore di lettura e disco in sola lettura restano «non provata». Gli altri danno FAIL, ed è quasi sempre giusto: due eccezioni nella riserva R-1141G-1.

**Elementi esaminati**
- `modules/gabbia/__init__.py:573` — seconda prova su `::1` — rischio: saltarla quando non si deve — ok: si salta solo se IPv6 è spento. Permesso negato o altri errori danno FAIL.
- `modules/gabbia/__init__.py:570` — conta solo l'uscita 7 — rischio: diniego falso — ok, mutante ucciso.
- `modules/gabbia/__init__.py:249` — controllo positivo — rischio: una connessione del kernel scambiata per una della gabbia — ok, viene consumata prima di lanciare curl.
- `modules/gabbia/__init__.py:630` — connessioni guardate anche quando un comando tace — ok, su tutti gli ascoltatori.
- `modules/gabbia/__init__.py:397` — errori del computer separati dagli altri — riserva R-1141G-1.

**Riserve**
- **R-1141G-1 COSMETICA** (`modules/gabbia/__init__.py:103`): mancano `ENOBUFS` ed `EAGAIN`, che sono risorse del computer finite e ora danno un FAIL falso, anche se raro. E il messaggio dice «sonda fallita: OSError» senza dire quale: adesso che blocca i lavori conviene aggiungere il nome dell'errore (`errno.errorcode`).
- **R-1141G-2 COSMETICA** (`modules/gabbia/__init__.py:577`): la regola che `127.0.0.1` non si salta mai è giusta ma non ha un test. Togliendo `ascolti and` le prove restano verdi, e una sonda senza nessuna prova di rete diretta passerebbe.

**Prove fatte** (in copie esportate dall'indice)
- Kernel: 1453 PASS, 0 FAIL. Suite gabbia, gabbia_lavoro e web_proxy: 593 passed, 5 skipped.
- 10 mutanti miei: 9 uccisi, 1 vivo (R-1141G-2).

**Coerenza col progetto**: segue le correzioni chieste da M1 e stringe la sonda, nel verso sicuro. Nessuno slicing della cronologia, nessun output simulato, guardrail del kernel non toccati, eccezioni intercettate (§9).

**Rischio escluso, non verificato**
- macOS: Seatbelt, curl di Apple e `::1`.
- `::1` anche qui, perché IPv6 manca: il percorso è provato solo con un altro indirizzo locale.
- Il giro da utente senza privilegi: la mia cartella di prova è chiusa a tutti tranne root.

Review #1142-G:

## VERDETTO: APPROVATO

Review #1142-G — PR #567, chiusura delle due cosmetiche della #1141-G. Diff in stage di `claude/mac-gabbia-fetta6` su 9dd6ff71, che comprende quello della #1141-G: 3 file, +128/−39, sha256 19603a3d414bf9eb72728e829af69832c07b57615ecdef1aec36a1c79da53f39, uguale prima e dopo la review. Nessuna riserva nuova.

Rispetto alla #1141-G cambiano solo tre righe di `modules/gabbia/__init__.py` e i test: per il resto vale quel verdetto.

**Elementi esaminati**
- `modules/gabbia/__init__.py:104` — `ENOBUFS` ed `EAGAIN` fra gli errori del computer — rischio: FAIL falso con le risorse finite — ok, R-1141G-1 chiusa: ora danno «non provata».
- `modules/gabbia/__init__.py:397` — il messaggio dice quale errore — rischio: un errore senza numero che rompe il testo, o il prefisso «non provata» cambiato — ok: senza numero resta il solo tipo. Il prefisso, che doctor e lavori leggono, è lo stesso.
- `modules/gabbia/__init__.py:578` — `127.0.0.1` non si salta mai — rischio: una sonda senza prova di rete diretta — ok, R-1141G-2 chiusa: il mutante che prima viveva ora muore.
- `tests/test_unit_gabbia.py:1022` — un test solo per sei casi d'errore — ok, controlla il messaggio intero.

**Prove fatte** (in copie esportate dall'indice)
- Rifatte le 21 prove sugli errori della #1141-G: i nove errori del computer danno «non provata», gli altri un difetto col loro nome.
- Suite gabbia e gabbia_lavoro: 486 passed, 4 skipped.
- 5 mutanti sulle righe nuove: tutti uccisi.

**Rischio escluso, non verificato**
- macOS e `::1`: restano da provare con la sonda nuova sul Mac, da una copia a parte, prima del merge.
- Kernel e insieme largo non rilanciati: le righe cambiate sono solo nella sonda, e nella #1141-G il kernel era 1453 PASS.
- Il giro da utente senza privilegi: la mia cartella di prova è chiusa a tutti tranne root.

Review #1143-G (prima versione, mai messa in un commit):

## VERDETTO: APPROVATO CON RISERVE

Review #1143-G — note basse sulla #567 (bot pullrequestreview-6538522605, verifica esterna issuecomment-8170422405). Diff in stage di `claude/mac-gabbia-fetta7` su 76fd40d6: 11 file, +111/−37, sha256 37bbe5a12325102e05908e88e1c108a2bfc8095e2a6e0ac2770fd068cb3e59e2, uguale prima e dopo la review. Le sei note sono chiuse. Nessuna ALTA o MEDIA: una BASSA nuova, da chiudere prima del primo `/proponi` vero, e una COSMETICA.

**Le quattro cose che mi hai chiesto**
- **Chi può mandare l'esito a un altro**: nessuno da Telegram. L'ID è quello di chi ha scritto il comando, già controllato. Dal terminale `--chi` accetta solo un ID ammesso: provato col `gas.py` vero, un altro ID viene rifiutato e resta nel log.
- **Due tocchi di fila**: qui c'è un difetto, vedi R-1143G-1.
- **Segreti negli argomenti**: nessuno. Ci sono solo id del lavoro, impronta e ID Telegram, letti da un processo vero lanciato in prova.
- **`lavoro.avvia` è neutro?** Sì: stesso comando, stesso ingresso, sessione sua, nessun processo zombie. L'unica differenza è in meglio: il figlio viene raccolto anche se la scrittura del compito fallisce.

**Elementi esaminati**
- `modules/gabbia/proposta.py:237` — PR in un processo a parte — rischio: bot fermo con GitHub lento — ok: risponde in un millesimo di secondo, senza rete. Con id sbagliato o token mancante risponde subito, senza processo.
- `modules/gabbia/proposta.py:68` — pacchetti nelle cartelle di `scripts/` — rischio: il nome di uno script di controllo preso da un pacchetto — ok. Oggi nel repo non ce n'è nessuno, quindi nessun falso rifiuto.
- `modules/gabbia/lavoro.py:1009` — lancio in comune con `/lavora` — ok.
- `modules/gabbia/lavoro.py:846` — caratteri ad uso privato e U+1D159 — rischio: falsi rifiuti — ok: fuori da `reports/` e `.claude/` restano 4 PR su 139, le stesse di prima.
- `modules/gabbia/__init__.py:182` — disco pieno alla copia di prova — ok: «non provata» solo per la sonda; per i lavori resta com'era.
- `gas.py:9056` — lettura di `--chi` — rischio: valori strani — ok: negativi, zero, testo e argomenti in più rispondono con l'uso.
- `modules/web/proxy.py:84` — `IPV6` pubblica — ok, nessun uso rimasto del nome vecchio.

**Riserve**
- **R-1143G-1 BASSA** (`modules/gabbia/proposta.py:283`): prima il bot faceva una PR alla volta, ora due tocchi di fila girano insieme.
  - Provato con due processi veri e git vero (API finta): **25 volte su 25** il secondo risponde «GitHub ha rifiutato il ramo… premi Sync fork», mentre la PR è aperta.
  - Nessun danno: il ramo e la PR sono uno solo. Ma l'operatore riceve un errore falso, con un'azione da fare che non serve.
  - Contraddice la promessa in testa al modulo («rifarlo è innocuo») e il caso del doppio tocco, oggi provato solo uno dopo l'altro.
  - Correzione provata: un lucchetto su un file di `.gas_gabbia` attorno a push e apertura della PR. Il secondo aspetta e trova la PR aperta: 50 risposte giuste su 50, e i 148 test della proposta restano verdi.
- **R-1143G-2 COSMETICA** (`gas.py:9061`): se il messaggio privato non arriva, per esempio a chi scrive da un gruppo e non ha mai aperto la chat, l'esito finisce solo nel log e la persona resta con «Ricevuto». `/lavora` in quel caso manda un avviso generico: basta fare lo stesso.

**Prove fatte** (in copie esportate dall'indice)
- Kernel: 1453 PASS, 0 FAIL. Suite gabbia, gabbia_lavoro, gabbia_proposta, telegram_voce e web_proxy: 984 passed, 5 skipped.
- 8 mutanti miei: tutti uccisi.

**Coerenza col progetto**: `/blocca` e `/ferma` non aspettano più GitHub, che è il verso della decisione 5. Nessuno slicing della cronologia, nessun output simulato, guardrail del kernel non toccati, eccezioni intercettate (§9).

**Rischio escluso, non verificato**
- GitHub vero: come risponde a due push insieme dello stesso ramo. Qui il fork è un repo locale.
- Telegram vero, macOS, e il riavvio del bot da `launchd` con una PR in preparazione.
- Il giro da utente senza privilegi: la mia cartella di prova è chiusa a tutti tranne root.

Review #1144-G:

## VERDETTO: APPROVATO

Review #1144-G — chiusura delle riserve della #1143-G. Diff in stage di `claude/mac-gabbia-fetta7` su 76fd40d6, che comprende quello della #1143-G: 11 file, +164/−45, sha256 57c6c5f1d182c3c19d7cf8696996897a64c20a23d64fce4988fcca4b5267cd91, uguale prima e dopo la review. Nessuna riserva nuova. Per quello che non è cambiato vale il verdetto della #1143-G.

**Riserve chiuse**
- **R-1143G-1 BASSA**: con due processi veri e git vero, 50 risposte giuste su 50. Prima, sulla stessa prova, 25 su 50 erano errori falsi. Il ramo resta uno solo.
- **R-1143G-2 COSMETICA**: se il messaggio privato non arriva parte un avviso generico, senza l'esito, che dice come vederlo.

**Elementi esaminati**
- `modules/gabbia/proposta.py:284` — il turno attorno a commit, push e apertura — rischio: turno che resta preso — ok: si libera alla fine, con un errore e anche se il primo processo viene ucciso. I comandi git non lo ereditano.
- `modules/gabbia/proposta.py:61` — attesa di 300 secondi — rischio: scadere mentre la prima PR sta ancora lavorando — ok nei casi normali: push e chiamate a GitHub dopo il turno hanno al più 120 secondi in tutto. Se scade, la risposta è chiara e rifare il comando è innocuo.
- `modules/gabbia/lavoro.py:220` — il nuovo parametro `nome` — rischio: cambiare il lucchetto dei lavori — ok: il default è quello di prima, e una PR in preparazione non blocca `/lavora`. Un collegamento al posto del file viene rifiutato; permessi 0600.
- `gas.py:9064` — avviso generico a tutti gli ammessi — rischio: esito mostrato ad altri — ok, il testo è fisso.
- `scripts/gabbia/LEGGIMI.md:140` — `/blocca` non ferma una PR in preparazione — ok, corrisponde al codice.

**Prove fatte** (in copie esportate dall'indice)
- Suite gabbia, gabbia_lavoro, gabbia_proposta e telegram_voce: 873 passed, 4 skipped.
- 5 mutanti miei su turno e avviso: tutti uccisi.
- Rifatte le prove della #1143-G su processo vero, argomenti e destinatario: stessi esiti.

**Coerenza col progetto**: il comando risponde subito e resta innocuo da ripetere, come promette il modulo. Nessuno slicing della cronologia, nessun output simulato, guardrail del kernel non toccati, eccezioni intercettate (§9).

**Rischio escluso, non verificato**
- GitHub e Telegram veri, macOS.
- Kernel non rilanciato: era 1453 PASS nella #1143-G, e da allora in `gas.py` cambia solo `proponi_cmd`.
- Il giro da utente senza privilegi: la mia cartella di prova è chiusa a tutti tranne root.

## §5 DELTA TEST DEL MOTORE

Prima = testa della #564 (528b5656), dopo = albero di 663bf546.

- `tests/test_unit_gabbia.py`: `143 passed, 2 skipped` → `175 passed, 3 skipped` (uno manca di IPv6 su questo computer: in CI gira). Una prova usa il curl vero di Linux contro il proxy vero.
- `tests/test_unit_gabbia_lavoro.py`: `296 passed, 1 skipped` → `317 passed, 1 skipped`.
- `tests/test_unit_gabbia_proposta.py`: `129 passed` → `150 passed`. Il doppio tocco si prova con due processi veri e git vero.
- Insieme largo (le suite `test_unit_` di telegram, sottofondo, claude_cli, gate, voce, voice, manutenzione, dotenv, richieste, web_proxy e gabbia, 19 file): `3600 passed, 4 skipped` → `3674 passed, 5 skipped`.
- gabbia + gabbia_lavoro + gabbia_proposta da utente senza privilegi (uid 65534): `570 passed, 1 skipped` → `644 passed, 2 skipped`.
- Kernel: `=== RIEPILOGO: 1453 PASS, 0 FAIL ===`, invariato.
- 69 mutanti miei sul codice nuovo: 68 uccisi. Uno, le parentesi quadre di un indirizzo IPv6, si vede solo dove IPv6 c'è.

## §6 STATO CI

Run sul ramo al momento della scrittura (`gh api repos/Gasss23/Gas/actions/runs?branch=claude/mac-gabbia-fetta6`):

```
52420576796 verifica-bot 76fd40d6 completed cancelled
52420577796 verifica-bot 76fd40d6 completed success
52420505199 verifica-bot 76fd40d6 completed skipped
52420502884 CI 76fd40d6 completed success
52412691629 verifica-bot 9dd6ff71 completed skipped
52412689477 CI 9dd6ff71 completed success
52412530692 verifica-bot c8428204 completed skipped
52412525153 CI c8428204 completed success
```

- ae9b62f7: nessuna run su questo SHA; viaggia nello stesso push di c8428204.
- c8428204, 9dd6ff71 e 76fd40d6: run proprie, verdi; `verifica-bot` neutral su 76fd40d6 (un primo giro si è annullato, ne erano partiti due insieme).
- c8d957a6 e 577aaa8a: nessuna run su questi SHA; il loro albero lo prova la run di 76fd40d6, dello stesso push.
- 663bf546 e 19bd54b8: nessuna run su questi SHA; viaggiano nello stesso push di questo commit di report, e il loro albero lo prova la sua run.
- Commit di questo giro: run non ancora disponibile alla scrittura dell'handoff.
- 528b5656 (testa della #564): run 52404833085, verde; `verifica-bot` neutral.
- Bot: APPROVATO CON RISERVE su 76fd40d6 (https://github.com/Gasss23/Gas/pull/567#pullrequestreview-6538522605); riparte da solo su questo push.

## §7 RISERVE APERTE

- Da fare su questa testa: CI, bot, verifica esterna, conferma di M1 che la MEDIA S-1 della #564 è chiusa.
- S-5 di M1 sulla #560, COSMETICA: aspetta il prossimo cambio di `lancia.sh`.
- Hook con `python3 -c` senza `-I`: PR a parte, decisione 2 del §0.
- **Prova sul Mac prima del merge** (M1, comandi nello stato): la sonda nuova da una copia a parte deve rispondere `(True, …)`. Il punto incerto è `::1`: se il `curl` di Apple nella gabbia non lo risolve esce 6, il doctor darebbe un FAIL falso e i lavori non partirebbero. In quel caso non si mergia e si corregge la prova.
- Limite dichiarato: una chiave può essere scritta anche in un testo che sembra normale; il LEGGIMI lo dice.
- macOS, GitHub vero e Telegram vero non provati da qui.
- Aperte dalla #564: quelle del §7 del suo handoff (`git show 528b5656:reports/handoff.md`), meno R-1137G-1 e V-1 e V-2 del bot sulla #562, chiuse qui.

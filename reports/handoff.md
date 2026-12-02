# HANDOFF — Dossier di fine sessione

**Sessione:** 2026-11-30 → 2026-12-02 — Voce: interruzione mentre Gas parla col modello ehi_jarvis_it (fetta 2 della notte, sotto-chat Voce italiano di M1), PR #425

---

## §0 DECISIONI UMANE RICHIESTE

1. Merge della PR #425 (https://github.com/Gasss23/Gas/pull/425). Numero e URL dall'output di `gh api repos/Gasss23/Gas/pulls -X POST`, perché qui `gh pr` non è disponibile. L'operatore ha detto «mergia» (via M1, 30-11): mergia M1 dopo questo riallineamento (merge di main 3519fc04, review #912-VI APPROVATO CON RISERVE, solo documenti). È solo documentazione; revisore del contenuto #908-VI APPROVATO.
2. Soglie dell'interruzione col modello italiano: decide l'operatore dopo la prova sul Mac. Si può lasciare 0,8 su 3 oppure provare `GAS_ASCOLTO_BLOCCHI_INTERRUZIONE=2` o `1` (vedi `reports/voce_simulazione_2026-11-23/modello_italiano/interruzione.md`).

---

## §1 SCOPE & ESITO FETTE

- **Fetta 2 — misura dell'interruzione col modello italiano (R-854-3)**: `FATTA` — 4658cf0a; revisore #907-VI APPROVATO CON RISERVE (chiuse nello stesso diff), #908-VI APPROVATO.
- **Riallineamento con main (2-12)**: `FATTA` — 3519fc04; conflitti solo nei report e nella memoria del revisore; review #912-VI APPROVATO CON RISERVE (R-912VI-1/2/3 chiuse nel commit dei report).
- **Fetta 1 — riserve BASSE del ripiego**: `FATTA` in PR #422, mergiata il 30-11 (5c7d741c).
- **Fetta 3 — sha256 del modello nei risultati**: `DEFERITA — PR a parte`.

---

## §2 GIT DIFF --STAT (sessione)

```
 .claude/agents/memoria_revisore.md                                               |    5 +
 reports/bacheca.md                                                               |    2 +-
 reports/diff_sessione.md                                                         |   20 ++-
 reports/handoff.md | n/d
 reports/stato_progetto.md                                                        |    4 +-
 reports/ultimo_report.md                                                         |   42 +++--
 reports/voce_simulazione_2026-11-23/modello_italiano/LEGGIMI.md                  |    3 +-
 reports/voce_simulazione_2026-11-23/modello_italiano/interruzione.md             |   98 +++++++++++
 reports/voce_simulazione_2026-11-23/modello_italiano/ris/interruzione.json       | 3008 ++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++
 reports/voce_simulazione_2026-11-23/modello_italiano/ris/interruzione_frasi.json | 1132 +++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++
 reports/voce_simulazione_2026-11-23/modello_italiano/script/interruzione.py      |  481 ++++++++++++++++++++++++++++++++++++++++++++++++++
```

NB: regola «n/d» — il conteggio di `reports/handoff.md` non è misurabile mentre lo si scrive; tolta la riga di totale.

## §3 GIT LOG --ONELINE (sessione)

```
3519fc04 Merge di origin/main (PR #415–#418, #422–#424, #426–#428, #431–#434 mergiate) nel ramo della #425: conflitti solo nei report e nella memoria del revisore
a119a981 docs(fine-task): report e handoff — voce, interruzione col modello italiano (PR #425)
4658cf0a docs(voce): interruzione mentre Gas parla misurata col modello ehi_jarvis_it (R-854-3)
d721bc6d chore(revisore): memoria review #908 — APPROVATO
8e64a1ce chore(revisore): memoria review #907 — APPROVATO CON RISERVE
```

NB: il commit di fine-task che contiene questo file non compare in questo log, per costruzione.

## §4 VERDETTO DEL REVISORE (per commit motore)

Nessun diff motore: il ramo tocca solo `reports/` (e la memoria del revisore). Il revisore l'ha usato lo stesso, perché M1 lo chiede su ogni commit. Sotto i due verdetti integrali sul commit 4658cf0a, poi quello sul merge di main 3519fc04 (#912-VI). Dopo #908-VI è entrata nel commit dei report la sua nota cosmetica (cautele «stima alta» e «79 frasi» nel LEGGIMI e nello stato), con le parole che lui stesso suggeriva.

## VERDETTO: APPROVATO CON RISERVE

Review #907-VI: la misura di R-854-3, cioè l'interruzione mentre Gas parla col modello ehi_jarvis_it, in simulazione. Diff staged su claude/voce-interruzione-italiano, 6 file, solo reports/, +4686/−2. Nessun file del motore toccato e nessuna soglia cambiata. Lette prima CLAUDE.md, la voce del modello italiano in reports/stato_progetto.md e la memoria del revisore.

**Cosa ho rifatto e controllato**
- **Griglia**: l'ho rifatta dai dati dello scratchpad con `interruzione.py griglia`. Il file che esce è identico byte per byte a `ris/interruzione.json`. Anche `ris/interruzione_frasi.json` è identico a `int/frasi.json`.
- **Tabella principale**: tutte e 6 le righe coincidono col json (57/360, 27/53, 22/100, 8/207, 34/ora; hey_jarvis 1/360 e 0,5/ora). Coincidono anche le percentuali arrotondate.
- **Numeri nel testo**: tornano tutti.
  - distanze 17/14/2 e 10/7/7;
  - +9 punti di prese, +24 nelle pause, 263/34 = 7,7;
  - per voce: paola 42–54/ora, riccardo 48, espeak 6;
  - massimi sulle risposte normali 0,0146 (ehi_jarvis_it) e 0,986 (hey_jarvis su riccardo −6 dB, 3/ora = 1 scatto in 20 minuti).
- **Tabella delle frasi**: coincide (ehi gianni 12/7, hey jervis 7/4, ehi charlie 5/2, hey jealous 4/2, hey jasmine 8/0, hey chavez 5/0, «ehi gianni è arrivato» 2/0; hey_jarvis su «hey chavez» 8/18).
- **Ciclo vero**: l'ho rilanciato su 2 flussi che l'autore non aveva controllato, uno della prova dura. Escono 8 = 8 e 13 = 13, negli stessi blocchi. 8 scatti in 10 minuti fanno 48/ora, come nel json.
- **Impronta del modello e ambiente**: lo sha256 del modello è lo stesso nel repo, nella copia dello scratchpad e in `clients/voice/modelli/LEGGIMI.md`. Le versioni dichiarate coincidono col venv. Il «0 su 180» del 23/11 c'è davvero in `risultati/interr_f4.txt`.

**Elementi del diff esaminati**
- `reports/voce_simulazione_2026-11-23/modello_italiano/script/interruzione.py:277` — `_scatti` conta i blocchi di fila sopra soglia e riparte da zero dopo uno scatto. Rischio esaminato: che non sia la regola vera. Ho confrontato con `clients/voice/ascolto.py:897` (contesto): la logica è la stessa, e il ciclo vero rifatto su 2 flussi dà gli stessi scatti — ok.
- `reports/voce_simulazione_2026-11-23/modello_italiano/script/interruzione.py:237` — un assert controlla che `modello_della_parola` dia il file in `.gas_voce/modelli`. Rischio esaminato: un ripiego silenzioso su hey_jarvis, che falserebbe tutto. L'assert lo esclude, e i permessi 0700/0600 passano il controllo del file fidato — ok.
- `reports/voce_simulazione_2026-11-23/modello_italiano/script/interruzione.py:205` — la copertura della chiamata (blocchi da 20 ms sopra −40 dB, misurati sulla voce di Gas prima di aggiungere il rumore). Rischio esaminato: una classificazione pausa/sopra falsata. Sulle 53 «pause», 24 hanno copertura 0. La soglia sta sotto il rumore della stanza (25 contro 40), ma con RT60 0,4 s sposta la coda di circa 0,03 s: effetto trascurabile — ok.
- `reports/voce_simulazione_2026-11-23/modello_italiano/script/interruzione.py:271` — la finestra della presa va da 0,1 s prima dell'INIZIO a 1,2 s dopo la fine, come `interr_f4.py`. Le finestre di due chiamate non si sovrappongono (al massimo 7,7 s su segmenti da 8 s) — ok nel codice, riserva nel testo (F3).
- `reports/voce_simulazione_2026-11-23/modello_italiano/interruzione.md:14` — «pause di 0,3–0,8 s, come le risposte a pezzi»: affermato senza misura — riserva (F1).
- `reports/voce_simulazione_2026-11-23/modello_italiano/interruzione.md:61` — «un 1 blocco diventerebbe sicuro» — riserva (F2).
- `reports/voce_simulazione_2026-11-23/modello_italiano/LEGGIMI.md:46` e `reports/stato_progetto.md:395` — le righe riassuntive coincidono col rapporto e coi json — ok.

**Finding**
1. **R-907VI-1 BASSA** — modello delle pause non dichiarato tra i limiti.
   - Il 16% di prese e il 51% nelle pause dipendono da come sono simulate le pause: 0,3–0,8 s, microfono letto di continuo, conto dei blocchi mai azzerato tra una frase e l'altra.
   - Nel client vero è diverso:
     - `_ascolta_mentre_suona` riparte con `sopra = 0` a ogni pezzo (`clients/voice/ascolto.py:874`);
     - fra un pezzo e l'altro il microfono non viene letto, quindi il buffer di sounddevice può andare in overflow (`clients/voice/ascolto.py:1364`).
   - Le conclusioni puntano proprio sulle pause. Va scritto nei limiti, e nella prova sul Mac va inclusa la chiamata detta esattamente tra due frasi.
2. **R-907VI-2 BASSA** — il campione delle «2 ore» non è dichiarato.
   - Le «2 ore di risposte normali» sono 79 frasi diverse (35 + 31 + 13) ripetute con 3 voci. Lo «0 all'ora» vale per quelle frasi: non è un tasso.
   - La prova più forte è il margine (massimo 0,015), già scritto alla riga 40: va detto nei limiti.
   - Nella proposta 3, «diventerebbe sicuro» va oltre i dati: sono state provate solo 28 frasi quasi-omofone. Meglio «più sicuro con le frasi provate».
3. **COSMETICA** — `interruzione.md:22` e la docstring di `interruzione.py:266` dicono «0,1 s prima … della fine». La finestra parte invece da 0,1 s prima dell'inizio della chiamata.
4. **COSMETICA** — `interruzione.md:3`: «hey_jarvis … si interrompe quasi mai (1 su 360)» manca del «non» ed è ambiguo. L'1 su 360 sono le prese, non le auto-interruzioni.
5. **COSMETICA** — `interruzione.md:67` dice che paola è nei positivi dell'addestramento, ma tace che anche espeak it+m1, l'altra voce di Gas, lo è (`testi.py:106`). L'effetto è minimo: espeak dà 6/ora.
6. **COSMETICA** — igiene dello script:
   - un `mkdtemp` mai tolto per ogni rilevatore: ho trovato 1034 cartelle `/tmp/tmp*/.gas_voce` lasciate dalle esecuzioni;
   - `sys.path.insert` ripetuto a ogni chiamata;
   - file aperti con `open()` senza chiuderli;
   - un import inutile con un commento sbagliato («piper la usa», `interruzione.py:402`).

Conclusioni e proposta, nel complesso: lasciare 0,8 su 3 e provare 2 o 1 blocco sul Mac è sostenuto dai numeri. I rischi sono dichiarati, e la scelta resta all'operatore. Il limite «sopra la voce l'interruzione non funziona» regge comunque: ogni errore di classificazione sposta il valore verso l'alto, non verso il basso.

**Rischi esclusi (non verificati)**
- Non ho rigenerato audio e tracce da zero (piper, espeak, scaricamento delle voci): ho ricontrollato griglia, frasi e ciclo vero sugli artefatti già generati dello scratchpad, non la generazione.
- La frequenza delle pause e il livello dell'eco sul Mac non sono verificabili qui.

Memoria del revisore aggiornata (riga #907-VI più 1 lezione) e committata da sola con `scripts/commit_memoria_revisore.sh` (commit 8e64a1ce). Il diff staged è rimasto intatto (6 file). Non ho toccato modules/sviluppo/, modules/telegram/, scripts/bot_esito.py né modules/voice/server.py.

File:
- /home/user/Gas/reports/voce_simulazione_2026-11-23/modello_italiano/interruzione.md
- /home/user/Gas/reports/voce_simulazione_2026-11-23/modello_italiano/script/interruzione.py
- /home/user/Gas/.claude/agents/memoria_revisore.md
- /tmp/claude-0/-home-user-Gas/30dfce8c-228c-5392-bc5b-3966586914c4/scratchpad/rev907/griglia.json (la griglia rifatta)

## VERDETTO: APPROVATO

Review #908-VI. È il secondo giro sul diff staged del ramo `claude/voce-interruzione-italiano`. Il diff tocca solo reports/: 6 file, +4719/−2. Le due riserve basse della #907-VI sono chiuse. Resta una sola nota cosmetica, che non blocca.

**Letture obbligatorie fatte**: CLAUDE.md (sez. 5, 8, 9, 10); reports/stato_progetto.md (voce «Voce, modello italiano», riga 395); .claude/agents/memoria_revisore.md (le lezioni recenti, compresa quella del 2026-11-30 sulle «N ore» e sul modello di pausa).

### Elementi del diff esaminati
1. `reports/voce_simulazione_2026-11-23/modello_italiano/interruzione.md:68`
   - **Cosa fa**: il modello delle pause entra nei limiti (R-907VI-1).
   - **Rischio esaminato**: che la descrizione del client vero sia sbagliata.
   - **Esito: ok.** L'ho confrontata col codice in `clients/voice/ascolto.py:874`: `sopra = 0` riparte a ogni chiamata di `_ascolta_mentre_suona`, cioè a ogni frase. Fra un pezzo e l'altro il ciclo resta fermo su `next(pezzi)` e il microfono non viene letto: è una lettura bloccante di sounddevice e i dati aspettano nel buffer. Il testo a `interruzione.md:73` lo descrive correttamente. Va bene anche il verso «stima alta»: le due differenze col client vero possono solo far perdere blocchi del conto.
2. `reports/voce_simulazione_2026-11-23/modello_italiano/interruzione.md:74`
   - **Cosa fa**: le «2 ore» diventano un campione di 79 frasi (R-907VI-2).
   - **Rischio esaminato**: che il conto delle frasi sia sbagliato.
   - **Esito: ok.** Ho caricato lo script staged. RISPOSTE ha 35 frasi, FRASI_IT 31, FRASI_TV 13: 79 in tutto, tutte diverse, nessuna con «jarvis». Il massimo sui flussi `gas_*` è 0,0146 (paola −6 dB), arrotondato a 0,015.
3. `reports/voce_simulazione_2026-11-23/modello_italiano/interruzione.md:61`
   - **Cosa fa**: la proposta 3 ora dice «più sicuro con le frasi provate (28 quasi-omofoni)».
   - **Esito: ok.** QUASI_DI_GAS ha 28 voci, tutte diverse. In `ris/interruzione_frasi.json` 7 frasi hanno almeno un blocco sopra 0,8 e 21 danno zero: torna con la tabella e con «tutte le altre danno 0». Confermato anche «hey chavez» con hey_jarvis: 8 su 18 per 3 blocchi.
4. `reports/voce_simulazione_2026-11-23/modello_italiano/interruzione.md:22`
   - **Cosa fa**: definisce la finestra della presa.
   - **Esito: ok.** Coincide col codice di `reports/voce_simulazione_2026-11-23/modello_italiano/script/interruzione.py:298` (`inizio - 0.1`, `fine + 1.2`) e col suo docstring.
5. `reports/voce_simulazione_2026-11-23/modello_italiano/interruzione.md:67`
   - **Cosa fa**: dice che paola ed espeak it+m1 stanno nei positivi dell'addestramento.
   - **Esito: ok.** Lo confermano `ESPEAK_IT_TRAIN` in `script/testi.py` e il LEGGIMI («piper paola» nei positivi). Anche le cifre 42–54/h per paola, 48 per riccardo (entrambi i volumi) e 6 per espeak coincidono con `auto_ora_per_flusso` a 0,8 su 3.
6. `reports/voce_simulazione_2026-11-23/modello_italiano/script/interruzione.py:241`
   - **Cosa fa**: crea una sola radice temporanea, tolta da `atexit.register(shutil.rmtree, radice, True)`.
   - **Rischio esaminato**: cartelle rimaste in /tmp, o una firma di rmtree sbagliata su Python 3.13.
   - **Esito: ok.** Dopo la mia esecuzione di `vero` restano 0 cartelle `/tmp/gas_interruzione_*`, e 0 `/tmp/tmp*/.gas_voce`. Nessun import inutile. `sys.path` viene toccato una volta (riga 44, più `_ascolto` con controllo di presenza). I json si leggono e si scrivono con `with` (righe 170-177).
7. **Riproducibilità, rifatta da me** con lo script staged (worktree uguale all'indice):
   - `griglia` sugli artefatti del chiamante dà un file identico byte per byte a `ris/interruzione.json`.
   - Il cmp dei due file di verifica del chiamante coi json staged dà uguale per entrambi. Gli artefatti sono stati scritti dopo l'ultima modifica dello script (00:25:25 e 00:28:33, contro 00:25:16).
   - `vero` su 2 flussi mai provati prima, con `clients/voice/ascolto.py` uguale a 4c6b658: quasi_piper_riccardo_-6dB 8 = 8 e quasi_espeak_m1_0dB 1 = 1, con `uguali: True`.
   - Righe della tabella e distanze dell'operatore (17/14/2 e 10/7/7 su 60) coincidono col log della griglia.

### Finding
- **R-908VI-1 COSMETICA**: le cautele aggiunte stanno solo in interruzione.md. I riassunti che l'operatore legge per primi non le hanno:
  - `reports/voce_simulazione_2026-11-23/modello_italiano/LEGGIMI.md:46` dice «Gas non si interrompe mai da solo nelle risposte normali» e dà il «51%» senza «stima alta»;
  - `reports/stato_progetto.md:395` dà «pause 51%» senza cautela.
  - **Correzione suggerita**: «nelle risposte normali provate (79 frasi)» e «51%, stima alta».
- Nota non bloccante: `_radice_col_modello` tiene in memoria la radice senza guardare `repo`. Con un solo repo per esecuzione non ha effetti.

### Rischi esclusi (non verificati)
- Non ho rigenerato flussi e tracce (piper/espeak, ore di calcolo) e non ho rifatto `frasi` (1008 caricamenti del modello). Per `frasi` mi baso sul cmp dell'artefatto del chiamante, prodotto dopo l'ultima modifica dello script.
- Non sono verificabili qui le pause reali fra le frasi di ElevenLabs né il traboccare del buffer di sounddevice sul Mac: restano affidati alla prova sul Mac, come dichiarato nei limiti.

### Contatore
Riga `#908-VI — 2026-11-30 — APPROVATO — …` aggiunta in coda a /home/user/Gas/.claude/agents/memoria_revisore.md e committata con `scripts/commit_memoria_revisore.sh` (commit d721bc6d, solo quel file). L'indice del diff sotto review è intatto: 6 file, +4719/−2. Nessuna lezione nuova.

## VERDETTO: APPROVATO CON RISERVE

Review #912-VI (sotto-chat Voce italiano). Oggetto: il merge in corso, non ancora committato, di origin/main 69a4bd79 (con #415–#418, #422–#424, #426–#428, #431–#434) nel ramo `claude/voce-interruzione-italiano` (PR #425). HEAD a119a981, merge-base 4c6b6589. In stage rispetto a HEAD: 47 file, +6257/−283. Lo sha256 del diff staged, preso prima della mia riga di memoria, comincia con f0ba976c.

Letture obbligatorie fatte: CLAUDE.md (sez. 1, 5, 8, 10), stato_progetto (righe 4, 401, 413, 414), memoria del revisore (lezioni #899, #901, #902, #903 sulla regola 3), regola 3 di `reports/lavoro_parallelo.md`.

**Controlli meccanici**
- `git ls-files -u` è vuoto. `--check` è pulito. Nessun marcatore di conflitto. Nessun carattere Cf o CR nelle righe aggiunte. Indice e working tree coincidono (prima della mia riga di memoria).
- `git diff --cached origin/main` tocca **solo i 10 file della #425**: i 5 file sotto `modello_italiano/`, stato, memoria e i 3 report. L'albero del codice è identico a quello di main.

**Elementi del diff esaminati**
1. `clients/voice/ascolto.py:866`: è `_ascolta_mentre_suona`, che lo script della misura usa per il ciclo vero (`reports/voce_simulazione_2026-11-23/modello_italiano/script/interruzione.py:413`). Rischio esaminato: le modifiche di main (+113/−15, #422: `nome_pulito`, `soglia_della_parola`, `_regolazioni`) potevano rompere lo script o cambiare la regola misurata. Nel diff staged rispetto alla base non c'è nessuna riga su `Ascolto`, `_ascolta_mentre_suona` o `_blocchi_letti`. Restano uguali anche le firme di `clients/voice/ascolto.py:432` (`Ascolto.__init__`) e `clients/voice/ascolto.py:1476` (`modello_della_parola`), e quella di `rilevatore_openwakeword`. Esito: **ok**.
2. `.github/workflows/ci.yml:383`: è il job handoff-check, che confronta i file del §2 con il diff dal merge-base, cioè dal commit di main (contesto: `scripts/check_handoff.py:50`). Rischio esaminato: dopo il merge il §2 dell'handoff tenuto da questo ramo non torna più. Il §2 elenca esattamente i 10 file di `git diff --cached origin/main`, e il controllo guarda solo i nomi, non i conteggi. Nessun file del perimetro compare nel diff rispetto a main, quindi il gate B non chiede verdetti. Esito: **ok**.
3. `reports/stato_progetto.md:401`: unione a mano. Rischio esaminato: perdere righe di uno dei due lati. Ho preso la riga di main e ci ho applicato per sostituzione di stringa la sola modifica del ramo (base:395 → HEAD:395, «R-854-3 BASSA (interruzione non misurata), R-857-1» → «… misurata il 29-30/11 …; R-857-1»). Il risultato è uguale byte per byte all'indice. Per il resto l'indice coincide con main: stesso numero di righe, unica differenza la riga 401. Esito: **ok**.
4. `.claude/agents/memoria_revisore.md`: main (1934 righe) è prefisso esatto dell'indice, poi seguono solo le 3 righe del ramo (#907-VI, la lezione, #908-VI). La base è prefisso esatto di HEAD. Nessuna riga persa né estranea. Esito: **ok**.
5. `reports/handoff.md:9`, ultimo_report e diff_sessione: sono uguali a HEAD (confrontati a blob). Regola 3 su quelli scartati, cioè quelli di main della #427: il loro §0 era il merge della #427, fatto (69a4bd79). Ho controllato le loro riserve una per una: R-896R7-1/2, R-903MR7-1/2 (corrette su main, `reports/stato_progetto.md:413` ora dice «mitigata»), il tetto troncato a 30 giorni, i tre guasti, il GIL, bot #408 V-3, e523d0c1 V-1/V-2, ve #414 V-4. Sono tutte già nello stato. Esito: **ok**.
6. `reports/voce_simulazione_2026-11-23/modello_italiano/interruzione.md:7` contro `reports/ultimo_report.md:14` e `reports/handoff.md:162`: vedi R-912VI-1. Esito: **riserva**.

**Test**: `tests/test_unit_voce_ascolto.py` dà 418 passed con il venv della scratchpad, come dichiarato. Il working tree resta pulito dopo i test.

**Finding**
- **R-912VI-1 BASSA-doc**: i verdetti arrivati sull'head a119a981 della #425 stessa, dopo il suo handoff, non stanno in nessun file del repo. Ho controllato via API.
  - Bot (APPROVATO CON RISERVE), V-1 COSMETICA: è ancora vera. `interruzione.md:7` dice «5 flussi» ed elenca 5 confronti, mentre `ultimo_report.md:14` e `handoff.md:162` dicono «6 flussi».
  - Verifica esterna #425 (commento del 30-11):
    - V-1 BASSA: i check non erano ancora finiti. Poi unit-suite e verifica-bot sono andati success, quindi è chiusa.
    - V-2 BASSA: i 5 controlli dell'autore non si possono rifare, perché l'audio non è in git.
    - V-3 BASSA: il 16% viene da una sola voce espeak. È già dichiarato come stima.
    - V-4 COSMETICA: «mai interrotto» su un campione di 79 frasi.
    - V-5 COSMETICA: §1 dice «#422 verde». Superata, la #422 è mergiata.
  - Correzione: una frase nella riga 401 dello stato (verdetti sull'head a119a981, V-1 bot ancora aperta) e «5 flussi dell'autore più 4 del revisore» in ultimo_report e handoff. Si può fare nello stesso commit del merge o in quello successivo dei report.
- **R-912VI-2 COSMETICA**: i 3 report tenuti dal ramo non parlano del merge. Il §0 di `reports/handoff.md:9` dice ancora «niente merge: decide l'operatore», ma l'operatore ha detto «mergia»: lo registra `reports/stato_progetto.md:401`. In §1, §3 e §4 non ci sono né il merge né la review #912-VI. Precedente: la #427 aggiornò i report dopo il proprio merge (ec5f19eb).
- **R-912VI-3 COSMETICA** (lato main, preso intero col merge):
  - `reports/stato_progetto.md:414` non scrive «#427 MERGIATA il 2-12, 69a4bd79».
  - Il bot sull'head finale ec5f19eb della #427 ha dato V-1 BASSA (unit-suite in corso) e non sta in nessun file. È chiusa nei fatti: unit-suite success alle 02:45:27, merge alle 02:45:55.
  - `reports/bacheca.md:25` è una riga di questa stessa sotto-chat e dice ancora «PR #422 non mergiata». Per la regola 5 della bacheca va spostata in «Chiuse».

**Rischi esclusi (non verificati)**
- Non ho rieseguito lo script della misura: servono piper, openWakeWord e l'audio, che non è in git. Ho verificato solo che sia compatibile con l'API di `ascolto.py` di main, leggendo il codice.
- Non ho lanciato la suite del kernel né le altre suite: l'albero del codice è identico a main. Però al momento della review la unit-suite su main 69a4bd79 era ancora in corso (handoff-check success): il suo esito non è verificato.
- Il «mergia» dell'operatore per la #425 l'ho visto solo come riferito da M1 nello stato (riga 401) e dal chiamante, non in un messaggio dell'operatore.

**Memoria**: ho aggiunto in coda a `/home/user/Gas/.claude/agents/memoria_revisore.md` la riga contatore `#912-VI — 2026-12-02 — APPROVATO CON RISERVE — …` (numero scelto così: `#909-VI`…`#911-VI` esistono già sul ramo `claude/voce-sha256-modello`) e una lezione: la #902 vale per ogni riallineamento, quindi anche i verdetti di bot e verifica esterna già arrivati sull'head della PR che si riallinea vanno portati nello stato. Come chiesto, non ho lanciato `commit_memoria_revisore.sh` (merge in corso). Le 2 righe sono nel working tree e vanno messe in stage prima del commit del merge, perché adesso l'indice è diverso dal working tree solo per quelle. Non ho toccato `modules/sviluppo/`, `modules/telegram/`, `scripts/bot_esito.py` né `modules/voice/server.py`.

## §5 DELTA TEST DEL MOTORE

Nessuna modifica a gas.py/tests/ (ramo solo `reports/`; dopo il merge di main il codice è identico a main). Dopo il merge: `python -m pytest tests/test_unit_voce_ascolto.py -q` → `418 passed in 38.17s`. Controlli dello script della misura: la griglia e la prova frase per frase, rifatte con lo script finale, sono identiche byte per byte ai json committati; `vero` (ciclo vero) coincide con la griglia su 6 flussi.

## §6 STATO CI

- 8e64a1ce, d721bc6d: nessuna run su questi SHA (pushati insieme a 4658cf0a).
- a119a981 (head prima del riallineamento): unit-suite success, handoff-check success, verifica-bot success (bot APPROVATO CON RISERVE, V-1 COSMETICA chiusa ora).
- 3519fc04 (merge di main) e il commit di fine-task: run non ancora disponibile alla scrittura dell'handoff (pushati insieme). Letto con `gh api repos/Gasss23/Gas/commits/<sha>/check-runs` (qui `gh run list` non è disponibile).

## §7 RISERVE APERTE

- R-912VI-1 BASSA — chiusa: verdetti di bot e verifica esterna sull'head a119a981 riportati in `reports/stato_progetto.md` (riga «Voce, modello italiano»); il rapporto elenca 6 controlli col ciclo vero.
- R-912VI-2 COSMETICA — chiusa: report e handoff aggiornati al merge.
- R-912VI-3 COSMETICA — chiusa: #427 mergiata nello stato (con la V-1 del bot sull'head finale), notizia della #422 spostata in «Chiuse» nella bacheca.
- Aperte dalla verifica esterna sull'head a119a981 (dichiarate): V-2 BASSA controlli dell'autore non rifacibili dal clone; V-3 BASSA una sola voce espeak per l'operatore.
- R-908VI-1 COSMETICA — applicata nel commit dei report (LEGGIMI e stato con «stima alta» e «79 frasi»).
- Nota non bloccante #908-VI — `_radice_col_modello` non guarda `repo` (un solo repo per esecuzione).
- Limiti dichiarati della misura: voci non ElevenLabs, casse e stanza simulate, pause modellate, prova dura fatta solo di quasi-omofoni. La prova vera è sul Mac.
- Chiuse: R-907VI-1, R-907VI-2 e le cosmetiche 3-6 della #907-VI; R-854-3 misurata (scelta delle soglie all'operatore).

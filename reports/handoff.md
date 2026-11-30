# HANDOFF — Dossier di fine sessione

**Sessione:** 2026-11-30 — Voce: interruzione mentre Gas parla col modello ehi_jarvis_it (fetta 2 della notte, sotto-chat Voce italiano di M1), PR #425

---

## §0 DECISIONI UMANE RICHIESTE

1. Merge della PR #425 (https://github.com/Gasss23/Gas/pull/425). Numero e URL dall'output di `gh api repos/Gasss23/Gas/pulls -X POST`, perché qui `gh pr` non è disponibile. Per la regola della notte (29/11) niente merge: decide l'operatore. È solo documentazione; revisore #908-VI APPROVATO.
2. Soglie dell'interruzione col modello italiano: decide l'operatore dopo la prova sul Mac. Si può lasciare 0,8 su 3 oppure provare `GAS_ASCOLTO_BLOCCHI_INTERRUZIONE=2` o `1` (vedi `reports/voce_simulazione_2026-11-23/modello_italiano/interruzione.md`).

---

## §1 SCOPE & ESITO FETTE

- **Fetta 2 — misura dell'interruzione col modello italiano (R-854-3)**: `FATTA` — 4658cf0a; revisore #907-VI APPROVATO CON RISERVE (chiuse nello stesso diff), #908-VI APPROVATO.
- **Fetta 1 — riserve BASSE del ripiego**: `FATTA` in PR #422 (ramo `claude/voce-ripiego-modello`, verde), fuori da questo ramo.
- **Fetta 3 — sha256 del modello nei risultati**: `DEFERITA — PR a parte`.

---

## §2 GIT DIFF --STAT (sessione)

```
 .claude/agents/memoria_revisore.md                                               |    3 +
 reports/diff_sessione.md                                                         |   24 +--
 reports/handoff.md | n/d
 reports/stato_progetto.md                                                        |    2 +-
 reports/ultimo_report.md                                                         |   38 ++--
 reports/voce_simulazione_2026-11-23/modello_italiano/LEGGIMI.md                  |    3 +-
 reports/voce_simulazione_2026-11-23/modello_italiano/interruzione.md             |   95 ++++++++++
 reports/voce_simulazione_2026-11-23/modello_italiano/ris/interruzione.json       | 3008 ++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++
 reports/voce_simulazione_2026-11-23/modello_italiano/ris/interruzione_frasi.json | 1132 +++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++
 reports/voce_simulazione_2026-11-23/modello_italiano/script/interruzione.py      |  481 ++++++++++++++++++++++++++++++++++++++++++++++++++
```

NB: regola «n/d» — il conteggio di `reports/handoff.md` non è misurabile mentre lo si scrive; tolta la riga di totale.

## §3 GIT LOG --ONELINE (sessione)

```
4658cf0a docs(voce): interruzione mentre Gas parla misurata col modello ehi_jarvis_it (R-854-3)
d721bc6d chore(revisore): memoria review #908 — APPROVATO
8e64a1ce chore(revisore): memoria review #907 — APPROVATO CON RISERVE
```

NB: il commit di fine-task che contiene questo file non compare in questo log, per costruzione.

## §4 VERDETTO DEL REVISORE (per commit motore)

Nessun diff motore: il ramo tocca solo `reports/` (e la memoria del revisore). Il revisore l'ha usato lo stesso, perché M1 lo chiede su ogni commit. Sotto i due verdetti integrali sul commit 4658cf0a. Dopo #908-VI è entrata nel commit dei report la sua nota cosmetica (cautele «stima alta» e «79 frasi» nel LEGGIMI e nello stato), con le parole che lui stesso suggeriva.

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

## §5 DELTA TEST DEL MOTORE

Nessuna modifica a gas.py/tests/ (ramo solo `reports/`). Controlli dello script della misura: la griglia e la prova frase per frase, rifatte con lo script finale, sono identiche byte per byte ai json committati; `vero` (ciclo vero) coincide con la griglia su 6 flussi.

## §6 STATO CI

- 8e64a1ce, d721bc6d: nessuna run su questi SHA (pushati insieme a 4658cf0a).
- 4658cf0a: run «CI» in_progress alla scrittura dell'handoff; «verifica-bot» skipped (etichetta `verifica` non ancora messa). Letto con `gh api repos/Gasss23/Gas/actions/runs?branch=claude/voce-interruzione-italiano` (qui `gh run list` non è disponibile).
- Commit di fine-task: run non ancora disponibile alla scrittura dell'handoff.

## §7 RISERVE APERTE

- R-908VI-1 COSMETICA — applicata nel commit dei report (LEGGIMI e stato con «stima alta» e «79 frasi»).
- Nota non bloccante #908-VI — `_radice_col_modello` non guarda `repo` (un solo repo per esecuzione).
- Limiti dichiarati della misura: voci non ElevenLabs, casse e stanza simulate, pause modellate, prova dura fatta solo di quasi-omofoni. La prova vera è sul Mac.
- Chiuse: R-907VI-1, R-907VI-2 e le cosmetiche 3-6 della #907-VI; R-854-3 misurata (scelta delle soglie all'operatore).

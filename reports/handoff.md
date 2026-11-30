# HANDOFF — Dossier di fine sessione

**Sessione:** 2026-11-30 — Voce: sha256 del modello valutato nei risultati, legame provato col file consegnato (fetta 3, sotto-chat Voce italiano di M1), PR #430

---

## §0 DECISIONI UMANE RICHIESTE

1. Merge della PR #430 (https://github.com/Gasss23/Gas/pull/430). Numero e URL vengono dall'output di `gh api repos/Gasss23/Gas/pulls -X POST`, perché qui `gh pr` non è disponibile. Decide l'operatore. La PR è solo documentazione e script di valutazione in `reports/`. Revisore #911-VI APPROVATO.

---

## §1 SCOPE & ESITO FETTE

- **Fetta 3 — sha256 del modello nei risultati (V-3 2ª verifica esterna #405)**: `FATTA` — 4069746e. Revisore #909-VI e #910-VI APPROVATO CON RISERVE (chiuse nello stesso diff), #911-VI APPROVATO.
- **Fetta 1 (PR #422)** e **fetta 2 (PR #425)**: `FATTA`, fuori da questo ramo.

---

## §2 GIT DIFF --STAT (sessione)

```
 .claude/agents/memoria_revisore.md                                                         |   6 ++++++
 reports/diff_sessione.md                                                                   |  25 +++++++++++++------------
 reports/handoff.md | n/d
 reports/stato_progetto.md                                                                  |   2 +-
 reports/ultimo_report.md                                                                   |  28 ++++++++++++++--------------
 reports/voce_simulazione_2026-11-23/modello_italiano/LEGGIMI.md                            |   3 +++
 reports/voce_simulazione_2026-11-23/modello_italiano/legame_sha256.md                      |  51 +++++++++++++++++++++++++++++++++++++++++++++++++++
 reports/voce_simulazione_2026-11-23/modello_italiano/ris/griglia_ehi_jarvis_it_A_H_f1.json |   1 +
 reports/voce_simulazione_2026-11-23/modello_italiano/ris/validazione_sha256.txt            |   2 ++
 reports/voce_simulazione_2026-11-23/modello_italiano/script/quasi_prova.py                 |   4 +++-
 reports/voce_simulazione_2026-11-23/modello_italiano/script/valuta.py                      | 114 +++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++---------
```

NB: regola «n/d» — il conteggio di `reports/handoff.md` non è misurabile mentre lo si scrive; tolta la riga di totale.

## §3 GIT LOG --ONELINE (sessione)

```
4069746e docs(voce): sha256 del modello valutato nei risultati e legame provato col file consegnato (V-3 2ª verifica esterna #405)
bed4f58a chore(revisore): memoria review #911 — APPROVATO
6fb865de chore(revisore): memoria review #910 — APPROVATO CON RISERVE
a77bc38d chore(revisore): memoria review #909 — APPROVATO CON RISERVE
```

NB: il commit di fine-task che contiene questo file non compare in questo log, per costruzione.

## §4 VERDETTO DEL REVISORE (per commit motore)

Nessun diff motore: il ramo tocca solo `reports/` e la memoria del revisore. Il revisore l'ho usato lo stesso, perché M1 lo chiede su ogni commit. Sotto i tre verdetti integrali sul commit 4069746e.

## VERDETTO: APPROVATO CON RISERVE

Review #909-VI (sotto-chat Voce italiano di M1). Diff staged sul ramo `claude/voce-sha256-modello`: 7 file, +144/−11, solo `reports/`. Letture obbligatorie fatte: CLAUDE.md §5, la voce del modello italiano in stato_progetto.md, la memoria del revisore (comprese le voci -VI dei rami fratelli, fino alla #908-VI). Il testo originale di V-3 l'ho letto dal commento sulla PR #405.

**Elementi del diff esaminati**
- `reports/voce_simulazione_2026-11-23/modello_italiano/script/valuta.py:77` — prepara() copia il `.onnx` in `.gas_voce/modelli` (cartella 700, file 600, come scripts/voce/installa.sh:152-153), lo chiama per nome e verifica che `modello_della_parola` restituisca proprio quel file.
  - Rischio esaminato: una valutazione che finisce in silenzio su hey_jarvis.
  - Provato: con `Ehi-Jarvis.onnx` l'assert scatta («… ma hey_jarvis»), con `ehi_jarvis_it.onnx` passa.
  - Confermato da me su clients/voice/ascolto.py:1478 che su main un percorso dà davvero hey_jarvis. valuta.py mette i log a ERROR, quindi «in silenzio» è vero.
  - Esito: ok.
- `reports/voce_simulazione_2026-11-23/modello_italiano/script/valuta.py:159` — griglia si ferma se sotto lo stesso tag ci sono tracce di file diversi. Provato con una traccia con sha256 e una senza: AssertionError con le due impronte. Esito: ok.
- `reports/voce_simulazione_2026-11-23/modello_italiano/script/valuta.py:195` — `confronta`: per ogni voce controlla chiamate prese per distanza, falsi, ore e latenza.
  - Mutanti sulla griglia nuova (latenza +1e-6, una chiamata in meno, latenza None): 3 su 3 dati «diverse».
  - Esito: ok.
- `reports/voce_simulazione_2026-11-23/modello_italiano/script/valuta.py:93` — lo sha256 viene salvato nel `.npz`. Ho controllato i `.npz` dell'agente: contengono `raw` e `sha256` = 88430a55…a86. Esito: ok.
- `reports/voce_simulazione_2026-11-23/modello_italiano/legame_sha256.md:22` — l'affermazione del legame. L'ho rifatta da capo:
  - gli artefatti in leg/ erano stati prodotti con una versione PRECEDENTE di valuta.py: il valuta.py della copia è stato modificato alle 00:20:33, la run era finita alle 00:20:07;
  - ho rilanciato tracce A e H con lo script staged, nella mia cartella: la griglia esce identica byte per byte a quella staged;
  - confronta dà 14/14 con v7, 0/14 con v6 e 0/14 anche con hey_jarvis (controllo in più, fatto da me);
  - validazione: identica byte per byte, e le righe coincidono con validazione_v6_v7.txt e ris_validazione_heyjarvis.txt;
  - sha256 del file consegnato verificato a HEAD; ascolto.py della copia identico a origin/main 4c6b6589;
  - numeri: A a 0,5 = 30/30, 30/30, 26/30, 14/30 (100/100/87/47%); H = 2 falsi in 5,674 h = 0,35/h; durate 30,6 e 340,4 minuti.
  - Esito: ok, con le riserve sotto.
- `reports/voce_simulazione_2026-11-23/modello_italiano/script/quasi_prova.py:48` — sha256 nel titolo. `from valuta import …` funziona (la cartella dello script è in sys.path); gli effetti collaterali dell'import (GAS_NO_DOTENV, livello dei log) non contano qui. Esito: ok.

**Finding**
- **R-909VI-1 BASSA (limiti dichiarati incompleti)** — `reports/voce_simulazione_2026-11-23/modello_italiano/legame_sha256.md:24`.
  - «Non rifatto» elenca B, C, D, G e le griglie a 4 fasi, ma non `ris/quasi_v7.txt`. Da lì vengono «ehi, chi è jarvis» 50% contro 12% di `clients/voice/modelli/LEGGIMI.md:19` e la tabella dei quasi-omofoni del LEGGIMI del modello italiano.
  - Inoltre `reports/stato_progetto.md:395` dice che V-3 è «chiusa» senza dire che il legame vale solo per A, H e validazione.
  - Correzione: aggiungere quasi_v7 a «Non rifatto» e scrivere nello stato «chiusa per A, H e validazione».
- **R-909VI-2 BASSA (metà di V-3 non trattata)** — V-3 diceva anche: «0 falsi/ora su 10,7 h è un limite superiore debole, non una prova di assenza».
  - `reports/voce_simulazione_2026-11-23/modello_italiano/legame_sha256.md:7` ripete «0 falsi all'ora a ogni soglia» senza dare il limite.
  - Basta una riga: con 0 eventi in 10,7 h, al 95% il tasso sta sotto circa 0,28/h (regola del 3).
- **COSMETICHE**
  - Nello stato «14 su 14 griglie» sono in realtà 14 voci (2 flussi × 7 soglie). Le 7 voci di H sono interi piccoli (2-3 falsi) e distinguono poco: la prova sta nelle 7 latenze di A, uguali fino a 1e-9. Va scritto in una riga.
  - Le tracce non si rifanno identiche byte per byte. openWakeWord parte con un buffer casuale (`np.random` nel suo utils.py): rifatte da me, differiscono nei blocchi 5-14 di A e di H, al massimo di 6e-5, e nessuna supera una soglia in modo diverso. Dato che il `.npz` ora porta lo sha256, conviene scrivere che il legame si prova sulle griglie, non confrontando i raw.
  - Script:
    - per i modelli pronti manca l'assert simmetrico (con un `<repo>/.gas_voce/modelli/hey_jarvis.onnx` lo sha256 sarebbe sbagliato);
    - `file_del_modello("hey_jarvis_v0.1")` alza uno StopIteration nudo (`reports/voce_simulazione_2026-11-23/modello_italiano/script/valuta.py:52`);
    - il mkdtemp non viene mai tolto (`reports/voce_simulazione_2026-11-23/modello_italiano/script/valuta.py:67`, lezione #907-VI);
    - il file viene letto due volte (impronta e copia);
    - gli assert non valgono con `python -O`.

Antipattern del Wall of Shame: nessuno (né slicing della history né simulazione di tool; fuori dal motore). 0 caratteri invisibili (categoria C*) nel diff, `git diff --check` pulito.

**Rischio esplicitamente escluso**
- Non ho rieseguito `quasi_prova.py`: servono voci piper/libritts che qui non ci sono, quindi la riga dello sha256 nel titolo l'ho controllata solo con l'import e con `file_del_modello`.
- Non ho rigenerato i flussi A e H dai semi: ho usato quelli dell'agente in leg/flussi. Il legame regge comunque, perché le griglie pubblicate di v7 (24/11) coincidono fino a 1e-9 con flussi rigenerati oggi.
- B, C, D, G e le 4 fasi non sono riprovati né da loro né da me.

**Memoria**: riga #909-VI e una lezione aggiunte in /home/user/Gas/.claude/agents/memoria_revisore.md, commit a77bc38d (solo quel file; l'indice staged è rimasto intatto).

**Artefatti della review**: /tmp/claude-0/-home-user-Gas/30dfce8c-228c-5392-bc5b-3966586914c4/scratchpad/rev909vi/
- griglia_mia.json: dalle mie tracce, identica a quella staged;
- tracce/: le mie tracce A e H;
- mut.json: i mutanti di confronta.

## VERDETTO: APPROVATO CON RISERVE

Review #910-VI. È il secondo giro sul diff staged del ramo `claude/voce-sha256-modello`: 7 file, tutti in reports/, +161/−11, niente di non staged, 0 caratteri invisibili nelle righe aggiunte. Il motore non è toccato e il Wall of Shame non c'entra (niente history, niente tool). Le riserve di #909-VI sono chiuse. Una delle correzioni dichiarate però è a metà (R-910VI-1).

**Elementi del diff esaminati**
- `reports/voce_simulazione_2026-11-23/modello_italiano/legame_sha256.md:3` — dice che il legame vale solo per A, H e la validazione. Al rigo 25 `quasi_v7` è in «Non rifatto». Anche `reports/voce_simulazione_2026-11-23/modello_italiano/LEGGIMI.md:61` e `reports/stato_progetto.md:395` elencano i non rifatti (B, C, D, G, quasi_v7, 4 fasi). Rischio: dichiarare chiuso più di quanto provato. Esito: ok, **R-909VI-1 chiusa**.
- `reports/voce_simulazione_2026-11-23/modello_italiano/legame_sha256.md:7` — limite al 95% con la regola del 3: 3/10,7 = 0,280/h (il valore esatto, −ln 0,05/10,7, è 0,280). Vale per tutte e 7 le soglie, perché a 0,3 i falsi sono già 0. Rischio: conto sbagliato. Esito: ok, **R-909VI-2 chiusa**.
- `reports/voce_simulazione_2026-11-23/modello_italiano/script/valuta.py:49` — `file_del_modello` accetta `hey_jarvis` e `hey_jarvis_v0.1` (stesso file, sha `94a13cfe…`). Su `inesistente` e su `hey` si ferma con «modello pronto … non trovato», senza StopIteration. Esito: ok.
- `reports/voce_simulazione_2026-11-23/modello_italiano/script/valuta.py:66` — `prepara` usa una radice temporanea, registrata con atexit al rigo 73. I controlli sono raise SystemExit: rigo 78 per i modelli pronti, rigo 90 per i `.onnx`. Provato:
  - `hey_jarvis` e `hey_jarvis_v0.1` passano;
  - `ehi_jarvis_it.onnx` usa `/tmp/gas_valuta_*/.gas_voce/modelli/ehi_jarvis_it.onnx`;
  - `Ehi-Jarvis.onnx` si ferma con «l'ascolto non usa … ma hey_jarvis»;
  - dopo 8 prove, anche quelle finite con SystemExit, non resta nessuna cartella `/tmp/gas_valuta_*`.

  Contesto: `clients/voice/ascolto.py:1479` fa passare com'è un nome pronto con la versione. Esito: ok.
- `reports/voce_simulazione_2026-11-23/modello_italiano/script/valuta.py:173` — il controllo «tracce di modelli diversi sotto lo stesso tag» è ancora un `assert`. Rischio: python -O lo toglie. Esito: **riserva** (R-910VI-1).
- `reports/voce_simulazione_2026-11-23/modello_italiano/script/quasi_prova.py:47` — lo sha256 del file accanto al titolo. Per un percorso `.onnx` è lo stesso file che openWakeWord carica. Per `hey_jarvis` la risoluzione è coerente: c'è un solo file pronto. Esito: ok (l'import dentro il ciclo è solo cosmetico).

**Riprova indipendente** (script staged, copia pulita di HEAD, scratchpad `/tmp/claude-0/-home-user-Gas/30dfce8c-228c-5392-bc5b-3966586914c4/scratchpad/rev910vi/`)
- Ho rifatto la traccia A di ehi_jarvis_it (sha `88430a55…`) e l'ho unita alla traccia H della mia #909-VI. La griglia esce **identica byte per byte** a `ris/griglia_ehi_jarvis_it_A_H_f1.json` staged.
- `confronta` dà 14/14 con v7, 0/14 con v6 e 0/14 con hey_jarvis.
- A 0,5 i numeri sono quelli di `clients/voice/modelli/LEGGIMI.md:14`: A 100/100/87/47%, H 0,352/h.
- La validazione rifatta (24 s) è identica a `ris/validazione_sha256.txt`.
- Artefatti dell'agente: `valuta.py` modificato alle 14:14:32, tracce A alle 14:15-14:16, quindi con lo script finale. La traccia H di leg2 è una copia della run delle 00:xx. È coerente con quello che l'agente ha dichiarato («tracce A rifatte»).

**Finding**
- **R-910VI-1 BASSA** — `griglia` usa ancora `assert` (`reports/voce_simulazione_2026-11-23/modello_italiano/script/valuta.py:173`), mentre la consegna dice «controlli con raise SystemExit invece di assert». Con python -O, una cartella con tracce di ehi_jarvis_it e hey_jarvis dà una griglia con lo sha256 di hey_jarvis sopra i numeri di ehi_jarvis_it (provato). È proprio il legame sbagliato e silenzioso che V-3 vuole impedire. Correzione di una riga: `if len(impronte) != 1: raise SystemExit(...)`.
- **COSMETICA 1** — Un modello pronto elencato da `get_pretrained_model_paths` ma non scaricato (qui `alexa`) dà un FileNotFoundError grezzo, non un messaggio chiaro.
- **COSMETICA 2** — `reports/voce_simulazione_2026-11-23/modello_italiano/legame_sha256.md:51` scrive «al massimo di 6e-5». Vale per la coppia di #909-VI; fra altre run arriva a 7,7e-5, sempre nei blocchi 5-14. Meglio «dell'ordine di 1e-4».

**Rischio escluso**: non ho rigenerato i flussi A e H dai semi (`gen_flussi.py`, `mls.py`) e ho usato quelli della cartella leg dell'agente. Il 14/14 con v7 lega insieme file e flussi, ma i comandi della sezione «Rifarlo» non sono stati rieseguiti da zero. Restano non verificati anche B, C, D, G, quasi_v7 e le 4 fasi, come il documento ora dichiara.

Memoria: riga #910-VI e una lezione aggiunte in `/home/user/Gas/.claude/agents/memoria_revisore.md`, committate da sole (6fb865de). L'indice staged è intatto: 7 file.

## VERDETTO: APPROVATO

Review #911-VI, terzo giro. Diff staged su `claude/voce-sha256-modello`: 7 file, tutti sotto reports/, +166/−11. Ho guardato soprattutto il delta rispetto alla copia di #910-VI, che si trova in /tmp/claude-0/-home-user-Gas/30dfce8c-228c-5392-bc5b-3966586914c4/scratchpad/rev910vi/script/valuta.py. In valuta.py sono cambiati solo due punti, in quasi_prova.py niente.

**Elementi del diff esaminati**
- `reports/voce_simulazione_2026-11-23/modello_italiano/script/valuta.py:177`: in griglia, `if len(impronte) != 1: raise SystemExit(...)` prende il posto dell'assert. Ho controllato se il legame sha256 regge con `python -O` → **ok**. Ho cercato «assert» con grep in valuta.py e quasi_prova.py staged: non ce n'è più nessuno. Prova con `python -O` sulle tracce miste (A_chiamate con ehi_jarvis_it `88430a55…`, A2 con hey_jarvis `94a13cfe…`): exit 1, stdout vuoto, il messaggio riporta le due impronte. Con una sola impronta, a 0,3/0,5/0,9 su A, il risultato è identico voce per voce alla griglia staged, e lo sha256 coincide. La griglia staged resta valida, perché il percorso che produce l'output non è cambiato.
- `reports/voce_simulazione_2026-11-23/modello_italiano/script/valuta.py:99`: in tracce c'è ora un try/except OSError attorno a `file_del_modello(...).read_bytes()`. Ho controllato se l'errore resta grezzo e se rimangono cartelle temporanee → **ok**. Con «alexa» (elencato in openWakeWord ma non scaricato) esce «file del modello alexa non leggibile (FileNotFoundError): scaricalo o controlla il percorso», exit 1. Stesso messaggio con un `.onnx` che non esiste. Con «inesistente» e con una cartella esce «modello pronto … non trovato», exit 1. Dopo le prove non resta nessuna cartella /tmp/gas_valuta_*. L'eccezione catturata è giusta: copre anche IsADirectoryError e PermissionError.
- `reports/voce_simulazione_2026-11-23/modello_italiano/legame_sha256.md:51`: la frase «dell'ordine di 1e-4 (6e-5 e 7,7e-5 in due prove)». Ho controllato se i numeri sono veri → **ok**. Ho misurato sulle tracce A che avevo nel scratchpad: traccia di #909-VI contro la mia di #910-VI 6,03e-5, contro leg2 7,74e-5. Fra tutte le coppie i valori vanno da 5,2e-5 a 7,7e-5, sempre e solo nei blocchi 5-14.

**Finding**
1. R-910VI-1 (BASSA): **CHIUSA**, vedi il primo elemento.
2. Cosmetica di #910-VI su alexa: **CHIUSA in tracce**, vedi il secondo elemento.
3. Cosmetica di #910-VI sui numeri 6e-5 / 7,7e-5: **CHIUSA**, vedi il terzo elemento.
4. COSMETICA, nuova: in validazione e in quasi_prova un modello pronto non scaricato dà ancora l'errore grezzo. Con «alexa» validazione (`reports/voce_simulazione_2026-11-23/modello_italiano/script/valuta.py:192`) dà `onnxruntime ... NoSuchFile`: l'ho provato, e il messaggio comunque nomina il file mancante. Per quasi_prova (`reports/voce_simulazione_2026-11-23/modello_italiano/script/quasi_prova.py:48`) l'ho solo letto, non eseguito: `sha256_di` darebbe FileNotFoundError. La correzione dichiarata era «in tracce», quindi la dichiarazione è esatta.
5. COSMETICA, c'era già prima: tracce crea la cartella delle tracce (`reports/voce_simulazione_2026-11-23/modello_italiano/script/valuta.py:98`) prima di controllare il modello. Restano quindi cartelle vuote (alexa_f1, nonce_f1, inesistente_f1). Con un percorso senza `.onnx`, `tag_di` restituisce il percorso intero e la cartella nasce in `<percorso>_f1`, fuori dalla cartella delle tracce: l'ho provato, e ho tolto io quella cartella.
6. COSMETICA: griglia senza nomi di flusso si ferma con «tracce di modelli diversi sotto x: set()». Si ferma comunque, che è la cosa sicura, ma il messaggio è fuorviante.

**Rischi esclusi**
- Le tracce H e la validazione intera non le ho rifatte con il delta. Il delta non tocca né la creazione delle tracce né la validazione, e in #910-VI le avevo già rifatte (griglia identica byte per byte e validazione identica).
- Non ho confrontato riga per riga LEGGIMI.md e stato_progetto.md con la versione staged di #910-VI. Non ne avevo una copia, solo quella di HEAD. Per legame_sha256.md ho verificato solo la frase sui numeri.
- Prova sul Mac non fatta: non si può riprodurre qui.

**Memoria**: riga #911-VI e una lezione aggiunte in /home/user/Gas/.claude/agents/memoria_revisore.md, committate da sole (bed4f58a). L'indice staged non è stato toccato: sempre 7 file, +166/−11.

## §5 DELTA TEST DEL MOTORE

Nessuna modifica a gas.py/tests/ (ramo solo `reports/`). Controlli dello script di valutazione: `confronta` della griglia nuova (A con tracce rifatte dallo script finale, H) contro v7 → `{"uguali": 14, "diverse": 0, "mancanti": 0}`; contro v6 → 0 uguali su 14; `python -O valuta.py griglia` con tracce miste si ferma; «alexa» non scaricato dà un messaggio chiaro; nessuna cartella `/tmp/gas_valuta_*` rimasta.

## §6 STATO CI

- a77bc38d, 6fb865de, bed4f58a: nessuna run su questi SHA (pushati insieme a 4069746e).
- 4069746e: run del push in corso alla scrittura dell'handoff; «verifica-bot» non ancora partito (etichetta `verifica` da mettere). Letto con `gh api` (qui `gh run list` non è disponibile).
- Commit di fine-task: run non ancora disponibile alla scrittura dell'handoff.

## §7 RISERVE APERTE

- COSMETICHE #911-VI: in `validazione` e in `quasi_prova` un modello pronto non scaricato dà l'errore grezzo; `tracce` crea la cartella prima di controllare il modello; `griglia` senza flussi dà un messaggio fuorviante (ma si ferma).
- Limiti dichiarati: non rifatti B, C, D, G, `quasi_v7` e le 4 fasi; 0 falsi della validazione = tasso sotto ~0,28/h al 95%.
- Chiuse: V-3 della 2ª verifica esterna #405 (per A, H e validazione), R-909VI-1, R-909VI-2, R-910VI-1 e le cosmetiche di #909-VI e #910-VI.

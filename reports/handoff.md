# HANDOFF — Dossier di fine sessione

**Sessione:** 2026-11-30 → 2026-12-02 — R7: riserve BASSE del sottofondo e note della #426 (sotto-chat di M1), PR #431; riallineata a main il 2-12 dopo il merge della #426

---

## §0 DECISIONI UMANE RICHIESTE

1. Merge della PR #431 (https://github.com/Gasss23/Gas/pull/431). Numero e URL presi dall'output di `gh api repos/Gasss23/Gas/pulls -X POST` (qui `gh pr` non c'è). L'operatore ha detto «mergia» (riferito da M1 il 30-11); il merge lo fa M1, una PR alla volta. La #426 che conteneva è mergiata (2-12, 39bbc0e2); ramo riallineato a main (merge 5b750f67, review #902-MERGE-R7 APPROVATO CON RISERVE, solo documenti, chiuse nel merge). Revisore del codice #898-R7 APPROVATO CON RISERVE.

---

## §1 SCOPE & ESITO FETTE

- **Riserve BASSE del sottofondo (R7 fetta 4: R-853R7-1/2/3, V-1 bot #402; arresto del tetto duro indipendente dalla rete) e note della #426 (bot V-1/V-2, R-892R7-1/2)**: `FATTA` — 5be4d117, 5a3ce194; revisore #894-R7 → #897-R7 → #898-R7 APPROVATO CON RISERVE.
- **R7 fetta 5 (PR #426)**: `FATTA` — mergiata su main il 2-12 (39bbc0e2); il suo handoff è nella storia di main.
- **Merge di origin/main (con la #426) nel ramo, 2-12**: `FATTA` — 5b750f67; conflitti solo nei report, nella bacheca e nella memoria (regola 3); review #902-MERGE-R7 APPROVATO CON RISERVE (riserve di documenti chiuse nello stesso commit).
- **Riserve BASSE del giro di notte (PR #427)**: `FATTA` in un'altra PR, da riallineare dopo questa.
- **R-898R7-2 BASSA (preesistente: logging in `_termina_processo` se killpg fallisce)**: `DEFERITA — fuori dal diff, quasi irraggiungibile; in reports/stato_progetto.md`.

---

## §2 GIT DIFF --STAT (sessione)

```
 .claude/agents/memoria_revisore.md |   9 ++++++++
 gas.py                             |  19 +++++++++++++--
 modules/gate/gate.py               |   6 ++++-
 modules/sottofondo/__init__.py     | 104 ++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++-----------
 reports/bacheca.md                 |   1 +
 reports/diff_sessione.md           |  18 +++++++--------
 reports/handoff.md                 | n/d
 reports/piano_r7_fetta5.md         |   4 +++-
 reports/stato_progetto.md          |   6 ++---
 reports/ultimo_report.md           |  29 ++++++++++++-----------
 tests/test_unit_sottofondo.py      | 232 +++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++-
```

NB: regola «n/d» — il conteggio di `reports/handoff.md` non è misurabile mentre lo si scrive; tolta la riga di totale.

## §3 GIT LOG --ONELINE (sessione)

```
5b750f67 Merge di origin/main (con la PR #426 mergiata) nella PR #431
91b6b3fa docs(fine-task): riserve BASSE del sottofondo e note della #426, report, handoff e stato del progetto (PR #431)
5a3ce194 fix(sottofondo): traccia dell'arresto di sicurezza anche in gas_debug.log, test isolati dal log vero
12ca1d5b chore(revisore): memoria review #898 — APPROVATO CON RISERVE
3d420182 chore(revisore): memoria review #897 — APPROVATO CON RISERVE
5be4d117 fix(sottofondo): riserve BASSE della R7 fetta 4 e della PR #426
e9b8e11f chore(revisore): memoria review #894 — APPROVATO CON RISERVE
```

NB: il commit di fine-task che contiene questo file non compare in questo log, per costruzione. I commit della #426 (f206f2b7 … 094dfb49) sono su main dal merge 39bbc0e2 e non sono più in questo intervallo.

## §4 VERDETTO DEL REVISORE (per commit motore)

Commit 5be4d117: review #894-R7. Commit 5a3ce194: review #897-R7 (primo giro) e #898-R7 (secondo giro, sul diff committato). Merge 5b750f67: review #902-MERGE-R7. I verdetti della #426 (#888-R7, #890-R7, #892-R7, #899-MERGE-R7, #901-MERGE-R7) sono nel suo handoff, su main. Verdetti integrali, incollati (tolta solo l'indentazione del passaggio fra agenti; un carattere invisibile letterale è scritto come «[U+XXXX]»).

### Review #894-R7 (commit 5be4d117)

## VERDETTO: APPROVATO CON RISERVE

Review #894-R7 del diff staged sul ramo claude/r7-sottofondo-riserve, partito da ed6a6255: 5 file, +301/−18, sha256 del diff 5e3ef6a6…. Il diff staged non è cambiato dopo il commit della memoria.

Letture fatte, nell'ordine: CLAUDE.md (§5, §8, §9 e roadmap), le voci R7 fetta 4 e fetta 5 in reports/stato_progetto.md (righe 407 e 409), la memoria del revisore (#852/#853/#866/#867-R7 e #888/#890/#892-R7).

**Elementi del diff esaminati**
- `modules/sottofondo/__init__.py:136`: la durata massima non supera più `TETTO_TIMER_S` (30 giorni); un valore non finito torna al default. Rischio: il timer scatta prima della durata dichiarata (R-853R7-1). Esito: ok.
- `modules/sottofondo/__init__.py:1162`: il timer di sicurezza da 60 s si arma prima di `logging.warning`, di annulla e dell'avviso. La funzione di arresto è presa al momento dell'armo e il timer si toglie nel finally prima di `_termina_processo`. Rischio: processo appeso sull'avviso (DNS) o sul lock del log. Esito: ok.
  - Sonda reale in un processo separato (gruppo proprio, avviso e turno appesi): rc −15 in 3,08 s, compito «ko», il figlio `sleep` dello stesso gruppo è morto.
- `modules/sottofondo/__init__.py:1231`: nel ramo «già chiuso dal timer» il thread principale aspetta il timer per `ATTESA_AVVISO_DURO_S + 30` invece di uscire (R-853R7-2). Rischio: thread demone congelato a metà avviso. Esito: ok.
  - Sonda reale: il turno finisce a 2,3 s mentre l'avviso del timer è appeso; il principale aspetta e il timer di sicurezza chiude con rc −15 a 3,08 s.
  - Il test della finestra (`tests/test_unit_sottofondo.py:2130`) prende i mutanti «join tolto» e «gia_chiuso ignorato» (R-853R7-3).
- `modules/sottofondo/__init__.py:1097`: `os.write(2, …)` senza logging. Rischio: dove va davvero questa traccia. Esito: **riserva R-894R7-1**, vedi sotto.
- `modules/sottofondo/__init__.py:1036`: `_titolo` misura il titolo nella forma che vede Telegram e lo taglia con `tronca_visibile` (R-892R7-1). Esito: ok.
  - Fuzz di 30000 titoli con tag, U+FE0F, surrogati, «<», \r e \n: 0 sopra 80 caratteri resi, 0 cambi per i titoli già sotto il tetto.
  - La lettura a voce (`modules/sottofondo/__init__.py:1319`) resta su `_breve`, come voluto.
- `modules/sottofondo/__init__.py:634`: U+0338 aggiunto al ripiego di `_visibile` (R-892R7-2). Esito: ok. Confronto su tutti i code point (range(0x110000)) contro `rendi_visibili`: nessun punto in cui il ripiego è più lasco; è più stretto solo su \t e \n.
- `gas.py:5302`: niente piano con meno del 10% del tetto del forte rimasto, col conto illeggibile o con `_forte_senza_conto` (bot #426 V-1). Rischio: eccezione fuori dal try. Esito: ok. `_leggi_uso_claude_cli` e `_env_float` non sollevano, e chi lo chiama (`_prepara_piano`) ha comunque il suo try (§9).
- `modules/gate/gate.py:98` e `modules/gate/gate.py:796`: `SEGNA_PASSO_MAX = 6` al posto di 99, usato anche dal diario (`gas.py:2938`); il test `tests/test_unit_sottofondo.py:2200` lo tiene uguale a `PIANO_PASSI_MAX` (bot #426 V-2). Il cancello diventa più stretto, non più lasco. Esito: ok.
- Docstring di `_termina_processo` (V-1 bot #402): è vera. Il browser parte solo su Linux dentro bwrap con `--die-with-parent` (`modules/web/browser.py:350`); sul Mac è spento.

**Prove (su una copia dell'indice, venv della scratchpad)**
- Test pytest di sottofondo, gate e notte: 1285 passed; manutenzione e avvisa_operatore: 93 passed. Totale 1378, come dichiarato.
- Kernel: 1210 PASS, 0 FAIL.
- Nessun invisibile nelle righe aggiunte, `git diff --check` pulito, nessuno slicing `[-N:]`. Cap delle 10 iterazioni e `_get_window` non toccati.
- Mutanti ripetuti da me, tutti presi: join tolto, gia_chiuso ignorato, timer di sicurezza non tolto, timer non armato, funzione presa allo scatto, U+0338 tolto, join a ATTESA−30.

**Finding**
- **R-894R7-1 BASSA**: la riga di `_arresto_di_sicurezza` va sul fd 2, ma il processo del compito parte con `stderr=subprocess.DEVNULL` (`modules/sottofondo/__init__.py:960`).
  - In produzione l'arresto di sicurezza non lascia traccia: in gas_debug.log resta solo «durata massima raggiunta», il compito è «ko» e l'operatore non sa che l'avviso è rimasto appeso.
  - Nel giro di notte invece lo stderr va al log di launchd (StandardErrorPath).
  - Rimedio: scrivere la riga in gas_debug.log con `os.open(O_WRONLY|O_APPEND|O_CREAT)` più `os.write` (nessun lock di Python), oppure dichiararlo.
- **R-894R7-2 COSMETICA**, mutanti vivi sui bordi:
  - `tronca_visibile(titolo, 80)` dà 81 caratteri (per esempio «[U+200B]»+«x»×79) e non è preso: il titolo del test fatto di soli tag taglia sul confine sia a 79 sia a 80.
  - Margine con `>` al posto di `>=`.
  - `_forte_senza_conto` tolto: quasi equivalente, perché `run_turn` ferma comunque il forte.
  - `max(60.0, …)` → `max(0.0, …)`: il pavimento c'era già prima ed era già senza test.
- **R-894R7-3 COSMETICA**: il log «niente piano, tetto del cervello forte quasi finito» esce anche col conto illeggibile o con `_forte_senza_conto`; il testo è impreciso.

**Rischio escluso**
- Non ho verificato sul Mac dell'operatore (launchd, macOS) né con un vero DNS appeso o un vero Telegram: le sonde girano su Linux, con l'appeso simulato da `time.sleep`.
- Non ho verificato se il 10% di 4,60 USD basta davvero a coprire il compito dopo il piano: una sola chiamata a Opus può costare di più. Il margine è un'euristica, non una garanzia.

**Nota di processo**: `reports/stato_progetto.md` deve ancora segnare come chiuse R-853R7-1/2/3, R-892R7-1/2 e V-1 bot #402, e registrare le nuove R-894R7-1/2/3.

Memoria: riga `#894-R7` e una lezione (fd 2 verso /dev/null; test di taglio che deve cadere su un carattere normale) aggiunte in /home/user/Gas/.claude/agents/memoria_revisore.md e committate da sole con lo script (e9b8e11f). L'index staged è rimasto intatto.

### Review #897-R7 (primo giro sulle riserve #894-R7, diff poi corretto)

## VERDETTO: APPROVATO CON RISERVE

Review #897-R7. Ramo claude/r7-sottofondo-riserve, base 5be4d117. Diff staged di 3 file, +49/−12, sha256 80ddd6d2…; lo staging è rimasto intatto. Prima ho letto CLAUDE.md (§5, §8, §9), lo stato del progetto e la mia memoria. Nel diff non c'è slicing della storia, non c'è simulazione di tool, i guardrail non sono toccati e non ci sono caratteri invisibili (0 caratteri di categoria C).

**Elementi del diff esaminati**
- `modules/sottofondo/__init__.py:1091` — `LOG_KERNEL` punta alla cartella di gas.py, cioè la stessa di `_LOG_PATH` in gas.py, che è un file di contesto. Rischio esaminato: che il percorso finisca in una cartella diversa da quella del log del kernel. Esito: ok.
- `modules/sottofondo/__init__.py:1110` — os.open con O_APPEND|O_CREAT e permessi 0600, scrittura con os.write e chiusura in un finally, il tutto dentro un try. Rischi esaminati: cartella che manca, file non scrivibile, fd 2 chiuso. In tutti i casi l'errore viene preso e termina() parte lo stesso. Nessun lock di Python. Esito: ok. R-894R7-1 è chiusa.
- `modules/sottofondo/__init__.py:1103` — la riga di traccia (strftime + encode) ora viene costruita fuori dal try, mentre prima la codifica stava dentro. Rischio esaminato: un'eccezione lì salterebbe termina(). Esito: riserva R-897R7-2.
- `tests/test_unit_sottofondo.py:2021` — titolo «U+200B» + «x»×79: diventa 80 caratteri resi e finisce con «…». Esito: ok, il mutante tronca_visibile(…, 80) viene preso. R-894R7-2 è chiusa.
- `tests/test_unit_sottofondo.py:2118` — il test con `scrivi` e `log` iniettati controlla l'ordine (stderr, poi log, poi uscita) e la riga in coda al file. Esito: ok.
- `gas.py:5302` e `gas.py:5307` — la condizione è stata divisa in due rami. La logica resta equivalente: senza conto, conto illeggibile o tetto quasi finito si torna sempre "" senza chiamare il modello. Il comportamento è coperto da `tests/test_unit_sottofondo.py:2200`. Esito: ok. R-894R7-3 è chiusa.
- Contesto: `modules/manutenzione/__init__.py:44`, l'unico lettore del formato del log (_RIGA_TEMPI). Legge solo le righe INFO, quindi la mancanza dei millisecondi non lo tocca. Esito: ok.

**Prove eseguite** (su una copia dell'indice nella scratchpad, con il venv della scratchpad)
- Suite del sottofondo: 215 passed.
- Suite del kernel: 1210 PASS, 0 FAIL.
- Mutanti presi: taglio a 80, scrittura nel log tolta, scrittura su stderr tolta.
- Mutanti sopravvissuti:
  - percorso di default relativo («gas_debug.log» nella cartella di avvio): vedi R-897R7-1;
  - os.close tolto: irrilevante, il processo sta terminando.

**Finding**
- **R-897R7-1 BASSA** — Due test passano dal percorso di default e scrivono nel gas_debug.log VERO accanto a gas.py la riga d'allarme «sottofondo: avviso del tetto duro appeso: processo fermato dal timer di sicurezza».
  - I test sono `tests/test_unit_sottofondo.py:2050` (timer vero) e la chiamata a `tests/test_unit_sottofondo.py:2114`.
  - Provato sulla copia: 2 righe a ogni giro della suite.
  - Sul Mac la suite gira in ~/Gas, che è anche la cartella di lavoro di Gas: chi legge il log troverebbe arresti di sicurezza finti.
  - In più il collegamento log=None → LOG_KERNEL non è provato da nessun test: il mutante col percorso relativo sopravvive.
  - Correzione: in quei due test `monkeypatch.setattr(sf, "LOG_KERNEL", tmp_path / "gas_debug.log")` e controllo della riga nel file. Chiude entrambe le cose.
- **R-897R7-2 COSMETICA** — Alla riga `modules/sottofondo/__init__.py:1103` strftime ed encode stanno fuori dal try. Un'eccezione lì (orologio assurdo, in pratica irraggiungibile) salterebbe termina(), proprio nella funzione di ultima difesa. Correzione: mettere termina() in un finally, oppure costruire la riga dentro il try con un ripiego.
- **R-897R7-3 COSMETICA** — Il formato della riga non ha i «,mmm» di asctime: nessun lettore ne risente. Due note minori:
  - la traccia non porta l'id del compito;
  - lo stderr viene scritto prima del log: su una pipe piena bloccherebbe prima del log. Nel lancio reale (`avvia`) lo stderr è /dev/null.

**Rischio escluso** — Non ho verificato il comportamento reale sul Mac e sul VPS: un processo `gas.py sottofondo` davvero appeso sul DNS e una rotazione del log fatta da un altro processo nello stesso momento. Non si riproducono qui. Ho controllato solo per lettura che O_APPEND scrive sul file corrente e che il RotatingFileHandler resta indipendente.

**Memoria** — Ho aggiunto in coda a `/home/user/Gas/.claude/agents/memoria_revisore.md` la riga contatore #897-R7 e 2 lezioni (default verso file di runtime nei test; finally nelle funzioni di ultima difesa). L'ho committata da sola con `scripts/commit_memoria_revisore.sh`: commit 3d420182, contiene solo quel file.

La cartella scratchpad/notte non è stata toccata. La copia di lavoro è in `/tmp/claude-0/-home-user-Gas/6b6665e9-5065-5edc-9b16-911004c2f355/scratchpad/idx897`, l'output del kernel in `/tmp/claude-0/-home-user-Gas/6b6665e9-5065-5edc-9b16-911004c2f355/scratchpad/kernel897.txt`.

### Review #898-R7 (secondo giro, diff committato in 5a3ce194)

## VERDETTO: APPROVATO CON RISERVE

Review #898-R7. Ramo `claude/r7-sottofondo-riserve`, con il diff staged sopra 3d420182 (3 file, +59/−13). Lo sha256 di `git diff --cached` è ae14a3d7023afbea3aa9e6de956eb99e3a4e434895cb07a905512c06603d3b9f. Prima di scrivere ho letto CLAUDE.md (§5, §8, §9), stato_progetto.md (solo le parti che servivano) e la mia memoria (le lezioni #888-#897 del sottofondo). gas.py è identico alla copia della #897 (l'ho confrontato con diff): cambiano solo il modulo e i test.

**Elementi del diff esaminati**
- `modules/sottofondo/__init__.py:1103` — la costruzione della riga (strftime + encode) è tornata dentro il try esterno, e ognuna delle due scritture ha il suo try. Rischio: una regressione della garanzia di uscita (R-897R7-2). Ho fatto una sonda con strftime che solleva: termina parte, il file di log non viene creato, nessuna eccezione esce. Esito: ok.
- `modules/sottofondo/__init__.py:1120` — `finally: termina()`. Rischio: uscita saltata su BaseException. Sonda: un KeyboardInterrupt sollevato da `scrivi` dà l'ordine ['fermo', 'KI uscito'], cioè termina parte e poi l'eccezione esce. Il mutante «finally → termina dopo il try» però sopravvive: con `except Exception: pass` le due forme si comportano in modo diverso solo per BaseException, e nessun test la prova. Esito: riserva cosmetica (R-898R7-1).
- `modules/sottofondo/__init__.py:1111` — `os.open(log or LOG_KERNEL, O_WRONLY|O_APPEND|O_CREAT, 0o600)`. Rischi: un percorso relativo e il file del log scritto insieme al gestore di logging. Il globale viene letto al momento della chiamata, quindi monkeypatch funziona. Con O_APPEND la scrittura va in coda anche col FileHandler aperto. Sonda: il file nuovo nasce con permessi 0o600 e una riga nel formato del log. Esito: ok.
- `tests/test_unit_sottofondo.py:2057` e `tests/test_unit_sottofondo.py:2096` — i due test che passano dal default ora reindirizzano LOG_KERNEL in tmp_path. Rischio: righe d'allarme finte nel gas_debug.log vero. Ho fatto 4 giri completi della suite sulla copia dell'indice: 0 righe «processo fermato dal timer» nel log della copia, e il log vero è rimasto a 4 per tutta la review. Esito: ok, R-897R7-1 chiusa.
- `tests/test_unit_sottofondo.py:2086` — il test col timer vero controlla che la riga arrivi in LOG_KERNEL. Prova il collegamento log=None → LOG_KERNEL: il mutante «default relativo» e il mutante «log ignorato» ora vengono presi. Non c'è race: `fermato` scatta in termina, dopo le scritture. Esito: ok.
- `tests/test_unit_sottofondo.py:2148` — fissa la costante LOG_KERNEL su `parents[2]`, cioè la cartella di gas.py, uguale a `_LOG_PATH` (gas.py:62). Il mutante parents[1] viene preso. Esito: ok.
- `gas.py:5302` — il motivo «conto illeggibile» è separato da «tetto quasi finito». La condizione è equivalente a prima e non c'è slicing della history (lo swap della storia è preesistente). Esito: ok.

**Verifiche eseguite** (su una copia dell'indice nella scratchpad, con il venv che ha openai; la cartella notte non è stata toccata)
- `tests/test_unit_sottofondo.py`: 215 passed, 4 giri.
- `tests/test_unit_kernel.py`: 1210 PASS, 0 FAIL.
- Mutanti presi: 6 su 8 (default relativo, log ignorato, parents[1], niente scrittura nel log, niente stderr, termina prima delle scritture).
- Mutanti vivi: 2 («finally → dopo», «senza os.close»). Il secondo era già noto dalla #897 ed è trascurabile: un solo fd perso, in un processo che sta per morire.
- Wall of Shame (CLAUDE.md §5): niente slicing e niente simulazione di tool. Cap e guardrail non toccati.

**Finding**
- **R-898R7-1 COSMETICA**: nessun test prova la garanzia del finally (R-897R7-2), e il mutante che la toglie sopravvive. Basterebbe un caso con `scrivi` che solleva KeyboardInterrupt, controllando che termina sia chiamato e che l'eccezione esca.
- **R-898R7-2 BASSA, preesistente e fuori dal diff**: `modules/sottofondo/__init__.py:1082`. Se killpg fallisce, `_termina_processo` chiama `logging.warning` prima di `os._exit(1)`. Lo fa proprio sul percorso dell'arresto di sicurezza, dove il lock del gestore del log può tenerlo il thread appeso: la cosa che la docstring di `_arresto_di_sicurezza` dice di evitare. In pratica è quasi irraggiungibile, perché killpg sul proprio gruppo con sé stessi dentro non fallisce. Il rimedio sarebbe un `os.write(2, …)` al posto del logging. Non blocca il merge.
- R-897R7-3 (niente millisecondi) resta come dichiarata: nessun lettore la usa.

**Rischio escluso**: non ho verificato il comportamento reale sul Mac o sulla VPS di un processo di sottofondo con lo stderr su /dev/null e un thread davvero appeso sul lock del log. In dev non si riproduce senza il lancio vero con `avvia` e con la rete bloccata: la traccia nel log è provata solo con un timer vero dentro pytest. Non ho riletto per intero le 990 righe di stato_progetto.md (solo le parti R7, per la disciplina token del §11).

Memoria: ho aggiunto la riga `#898-R7` e una lezione a `/home/user/Gas/.claude/agents/memoria_revisore.md`, committate con `scripts/commit_memoria_revisore.sh` (commit 12ca1d5b, solo quel file). L'index staged dei 3 file è intatto.

### Review #902-MERGE-R7 (merge di origin/main 39bbc0e2, commit 5b750f67)

## VERDETTO: APPROVATO CON RISERVE

Review #902-MERGE-R7 (sotto-chat R7 di M1). È il merge in corso, non ancora committato, di origin/main 39bbc0e2 nel ramo claude/r7-sottofondo-riserve (PR #431, HEAD 91b6b3fa, merge-base ed6a6255). Il diff in stage rispetto a HEAD ha 40 file, +4714/−241; lo sha256 del diff staged era 753f0650… prima della mia riga di memoria. Prima della review ho letto CLAUDE.md (§5, §8, §9), la regola 3 di reports/lavoro_parallelo.md, le voci R7 di reports/stato_progetto.md e la memoria, in particolare le lezioni della #899 e della #901 sulla regola 3 e sul commit_id dell'ultima review del bot.

**Controlli meccanici**
- `git ls-files -u` è vuoto, `git diff --check` è pulito, nessun marcatore di conflitto.
- Nelle righe aggiunte di stato, bacheca e memoria non ci sono caratteri invisibili (Cf/Cc) né CR.
- Working tree uguale all'indice, salvo la mia riga di memoria.

**Elementi del diff esaminati**

1. `gas.py:43` — import di `SEGNA_PASSO_MAX` dal cancello, che serve al diario a `gas.py:2985`. Rischio esaminato: il merge automatico perde o duplica le parti della #431. Esito ok. Ho rifatto `git merge-file` a tre vie (HEAD, base, MERGE_HEAD) e il risultato è identico byte per byte all'indice. Ho controllato i due delta separatamente:
   - indice − MERGE_HEAD su gas.py è esattamente HEAD − base, cioè le righe della #431;
   - indice − HEAD è esattamente MERGE_HEAD − base, cioè le novità di main.
2. `gas.py:5386` — `PIANO_MARGINE_TETTO` e il controllo del tetto del forte in `piano_sottofondo` (`gas.py:5401`). Rischio esaminato: main ha cambiato `_leggi_uso_claude_cli`, `_tetto_claude_cli_usd` o `_forte_senza_conto` sotto la #431. Esito ok: i tronconi di main su gas.py sono sei (prompt a :436, `_togli_tag_esito` a `gas.py:1552`, riepilogo a `gas.py:2044`, clear a `gas.py:2488`, firme a :4021 e :4281) e nessuno tocca queste funzioni né il sottofondo.
3. File toccati da un lato solo. Rischio esaminato: un file portato con la versione sbagliata. Esito ok:
   - i 36 file cambiati solo su main sono identici a MERGE_HEAD, blob per blob (#415–#418, #422, #423, #424, #428, #432–#434, i merge della #426);
   - i 4 file solo della #431 sono identici a HEAD: `modules/gate/gate.py:98`, `modules/sottofondo/__init__.py`, `tests/test_unit_sottofondo.py`, `reports/piano_r7_fetta5.md`;
   - handoff, ultimo_report e diff_sessione sono quelli di HEAD.
   - Ho anche controllato `modules/telegram/bot.py`, cambiato da main: le modifiche non toccano `rendi_visibili` né `tronca_visibile`, che il sottofondo usa.
4. `.claude/agents/memoria_revisore.md:1910` — Rischio esaminato: righe perse o in disordine. Esito ok: il file è main più le 7 righe nostre (#894-R7, #897-R7, #898-R7 con le loro lezioni), messe prima di #899-MERGE-R7 e #901-MERGE-R7. Nessuna riga persa né estranea, a capo finale presente.
5. `reports/bacheca.md:26` — Esito ok: main più la nostra notizia, in ordine di data.
6. `reports/stato_progetto.md:413` — Rischio esaminato: righe di main perse nell'unione a mano. Esito ok:
   - l'indice è uguale a main salvo le righe 4, 413 e 415, che main non aveva toccato (`theirs[412] == base[406]`);
   - la riga 413 è la nostra con sole aggiunte (MERGIATA il 2-12 39bbc0e2, frase dei 1000 caratteri, ultimi verdetti del bot);
   - fatti verificati sul codice: `modules/telegram/avviso.py:35` `TESTO_MAX = 1000`, `pulisci` a `modules/telegram/avviso.py:85`, `MAX_CHIAMATE_TURNO` a `gas.py:2373`, «Limiti dichiarati» in `reports/piano_r7_fetta5.md:49`.
7. Regola 3: l'handoff che scarti è quello della #426. Esito ok. Verificato su GitHub:
   - 5 review del bot sulla #426: ed6a6255, 1ee352c7 e 094dfb49 concluse; 99c38599 e 9d348907 annullate. L'ultima è delle 01:30, il merge delle 01:33.
   - 1 commento di verifica esterna (ve #426 V-1 = R-892R7-1, V-2 = R-888R7-4, V-3 = R-892R7-2).
   - V-1 e V-2 su 094dfb49 e V-1/V-2/V-3 su ed6a6255 sono nello stato.
   - Dal §0/§1/§7 dell'handoff della #426: merge fatto; `GAS_SOTTOFONDO_PIANO=0` nella riga 413; R-892R7-1/2 chiuse nella #431; R-888R7-4/5 dichiarate; R-853R7-2/3 e la docstring chiuse alla riga 415; riserve #414/#418/#422/#424 nelle righe di main rimaste intatte. Non manca nulla.

**Test**, su una copia dell'indice:
- sottofondo, gate, esecutore, cassetta, avvisa_operatore, manutenzione e notte: 1586 passed;
- crm, verifica_bot e voce_ascolto: 1449 passed. Insieme fanno 3035, come i tuoi;
- esiti, richieste, telegram_voce e claude_cli: 277 passed;
- kernel: 1224 PASS, 1 FAIL. Il FAIL è T31g: qui manca fastembed (verificato), è un problema dell'ambiente e il codice non è toccato. Tu hai 1225/0 perché da te fastembed c'è.

**Riserve**

- **R-902MR7-1 BASSA-doc** — I verdetti sulla #431 stessa non sono in nessun file del repo. L'handoff del ramo è stato scritto prima di loro e il fine-task lo riscriverà.
  - Bot su 91b6b3fa, V-1 COSMETICA: `piano_sottofondo` legge il conto fuori dal suo try, contro la docstring «Mai eccezioni». `p.exists()` sta fuori dal try a `gas.py:1453`. Oggi è innocuo perché `_prepara_piano` cattura tutto (`modules/sottofondo/__init__.py:710`).
  - ve #431 V-2 BASSA: `GAS_SOTTOFONDO_MAX_MIN` oltre 30 giorni ora viene limitato. È un effetto per l'operatore; alla riga 415 c'è solo «durata massima al più 30 giorni».
  - ve #431 V-1 (ordine di merge) e V-3 (CI non finita): superate ora che la #426 è mergiata, ma vanno scritte come tali.
  - Fix: aggiungerle alla riga 413 dello stato e al §7 del nuovo handoff.
- **R-902MR7-2 COSMETICA** — `reports/stato_progetto.md:413` dice «su 1ee352c7 e su 094dfb49 V-1 BASSA — un `segna_passo` arrivato da solo…». Il finding su `segna_passo` è nato su 1ee352c7. Il V-1 su 094dfb49 dice invece che le riserve del bot non erano in nessun file (chiusa da questa stessa nota). Proposta: «su 1ee352c7 V-1 BASSA — …; su 094dfb49 V-1 BASSA (queste riserve non erano in nessun file: riportate qui) e V-2 COSMETICA (frase dei 1000 caratteri: corretta)».
- **R-902MR7-3 COSMETICA** — Restano due frasi superate dal merge della #426: «la fetta 5 … è la PR #426» in `reports/stato_progetto.md:415` e «Mergiare dopo la #426» in `reports/bacheca.md:26`. Basta aggiungere «mergiata il 2-12».

Le tre riserve sono solo di documenti: non riguardano il codice né i guardrail. `_get_window`, il tetto di 10 chiamate e la regola «solo il forte» non sono toccati dal merge.

**Rischi esclusi (non verificati)**
- CI sul commit di merge: il commit non esiste ancora.
- Comportamento reale con `claude -p` e Telegram: non riproducibile qui.
- Verdetti su GitHub delle PR di main diverse dalla #426: non li ho riletti. Le loro righe nello stato sono identiche a main e le avevano già controllate la #899 e la #901.
- Suite `test_unit_web_browser`: non lanciata, già nota come rossa qui per bwrap assente.

**Memoria**
- In `.claude/agents/memoria_revisore.md` ho aggiunto, nel working tree, la riga contatore #902-MERGE-R7 e una lezione.
- `bash scripts/commit_memoria_revisore.sh` è fallito in modo sicuro: con un merge in corso git non permette un commit parziale («cannot do a partial commit during a merge»). L'avviso è in gas_debug.log, l'indice è intatto e MERGE_HEAD è ancora presente.
- Prima del segno devi fare `git add` del file di memoria, poi rigenerare il marcatore: con la memoria in stage lo sha cambia rispetto a 753f0650…

**Da aggiornare nel fine-task** (non è un finding): handoff, ultimo_report e diff_sessione del ramo dicono ancora «Merge della #431 DOPO la #426» e non contengono questo merge né questo verdetto.

Nota dell'agente principale: R-902MR7-1/2/3 portate in `reports/stato_progetto.md` e in `reports/bacheca.md` nello stesso commit del merge 5b750f67, prima del segno; handoff, ultimo_report e diff_sessione aggiornati in questo fine-task.

## §5 DELTA TEST DEL MOTORE

- `tests/test_unit_sottofondo.py`: 206 (fine della #426) → 215 (5a3ce194). Con `tests/test_unit_gate.py`: `1038 passed` → `1047 passed` (5be4d117).
- Sul merge 5b750f67: sottofondo + gate + crm + verifica_bot + esecutore + cassetta + voce_ascolto + notte + manutenzione + avvisa_operatore `3035 passed`; kernel `1225 PASS, 0 FAIL` (main ha aggiunto test: prima 1210).
- Tutte le altre suite pytest verdi tranne `tests/test_unit_web_browser.py`: rossi identici anche su origin/main in questo container (bwrap assente), fuori scope.

## §6 STATO CI

`gh run list` non è disponibile qui (solo `gh api`): check-run lette con `gh api repos/Gasss23/Gas/commits/<sha>/check-runs`.

- e9b8e11f, 3d420182, 12ca1d5b: nessuna run su questi SHA (pushati insieme al commit successivo).
- 5be4d117: unit-suite success, handoff-check success.
- 5a3ce194: unit-suite success, handoff-check success; esito/verifica/smista skipped (etichetta `verifica` non ancora messa).
- 91b6b3fa (fine-task precedente): unit-suite, handoff-check e verifica-bot success; esito, verifica e smista success (più le run skipped di prima dell'etichetta).
- 5b750f67 (merge di main): handoff-check failure, perché l'handoff era ancora quello di 91b6b3fa e non conteneva il merge (lo corregge questo fine-task); unit-suite e verifica in_progress alla scrittura; smista success.
- Commit di fine-task con questo handoff: run non ancora disponibile alla scrittura dell'handoff.

## §7 RISERVE APERTE

- **R-898R7-2 BASSA** (preesistente, fuori dal diff): se killpg fallisce, `_termina_processo` usa logging, che il thread appeso può tenere bloccato (quasi irraggiungibile).
- COSMETICHE: R-897R7-3 (riga di traccia senza millisecondi né id del compito), R-898R7-1 (nessun test della garanzia del finally con KeyboardInterrupt), R-894R7-2 in parte (margine `>`/`>=` e pavimento dei 60 s senza test).
- Bot su 91b6b3fa V-1 COSMETICA: `piano_sottofondo` legge il conto del forte fuori dal suo try (oggi innocuo: lo cattura `_prepara_piano`).
- Verifica esterna #431 V-2 BASSA: `GAS_SOTTOFONDO_MAX_MIN` oltre 43200 minuti ora vale 30 giorni (cambio voluto, R-853R7-1). V-1 (ordine di merge) e V-3 (CI non finita) superate col merge della #426.
- Dalla #426 (su main): R-888R7-4 BASSA dichiarata, R-888R7-5 COSMETICA dichiarata; bot su 1ee352c7 V-1 BASSA (un `segna_passo` da solo consuma una delle 10 chiamate del turno: dichiarato).
- Chiuse: R-853R7-1/2/3, V-1 bot #402, bot #426 V-1/V-2, R-892R7-1/2, R-894R7-1/3, R-897R7-1/2, R-902MR7-1/2/3.

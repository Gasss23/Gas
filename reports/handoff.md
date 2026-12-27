# HANDOFF — Dossier di fine sessione

**Sessione:** 2026-12-24 — Affidabilità dell'ascolto, fetta (d): trascrizioni in un file locale (sotto-chat voce di M1)

---

## §0 DECISIONI UMANE RICHIESTE

1. Merge di questa PR: l'operatore la guarda prima del merge (M1, 24-12).
2. Dopo il merge sul Mac: `git pull` in `~/Gas`, `GAS_VOCE_LOG_TRASCRIZIONE=1` nel `.env`, riavvio del server voce; le trascrizioni stanno in `~/.gas_trascrizioni/trascrizioni.log`.

---

## §1 SCOPE & ESITO FETTE

- **(d) Trascrizioni di Groq in `~/.gas_trascrizioni/trascrizioni.log`, a richiesta**: `FATTA`
- **Note del bot e delle verifiche esterne su 3c5b58b0 (cancellazione documentata, FIFO, caratteri di controllo, test)**: `FATTA` (beefc24c)
- **Bot su 08bdaf9f V-1 MEDIA (file leggibile dagli strumenti di Gas) e V-2 BASSA (test)**: `FATTA` (file fuori dalla cartella di Gas)
- **Verifica esterna su 5b74d462 V-1 MEDIA (le suite di test potevano scrivere nel file vero delle trascrizioni se la variabile era accesa nella shell)**: `FATTA` (d858850f)

---

## §2 GIT DIFF --STAT (sessione)

BASE = f02bf36f (main dopo l'ultimo merge di main nel ramo: #542, #555, #544).

```
 .claude/agents/memoria_revisore.md |  10 +++++++
 modules/voice/server.py            |  84 +++++++++++++++++++++++++++++++++++++++++++++++++++++-
 reports/diff_sessione.md           |  22 ++++++---------
 reports/handoff.md                 | n/d
 reports/stato_progetto.md          |   5 ++--
 reports/ultimo_report.md           |  59 +++++++++-----------------------------
 scripts/voce/LEGGIMI.md            |  12 ++++++--
 tests/conftest.py                  |   4 +++
 tests/test_unit_voice_server.py    | 176 +++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++
```

NB: la riga di `reports/handoff.md` porta `n/d` e la riga di totale è tolta (regola «n/d», 2026-10-24).

## §3 GIT LOG --ONELINE (sessione)

```
89f0b72 merge: main nel ramo (#542, #555, #544; conflitto dei test risolto tenendo entrambi; review di merge #1072-S APPROVATO)
8911191 Merge origin/main in claude/voce-trascrizioni-locali (conflitti solo in report e memorie, risolti da M1)
2ca7af4 docs(fine-task): report della #556 dopo la V-1 MEDIA della verifica esterna
d858850 fix(test): le suite non scrivono mai nel file vero delle trascrizioni (verifica esterna #556 V-1 MEDIA)
8505f2f chore(revisore): memoria review #1071 — APPROVATO
fa6743d merge: main nel ramo (#554, codice CRM; review di merge #1070-S APPROVATO)
5b74d46 docs(fine-task): handoff della #556 dopo le note chiuse
2aa4682 docs(fine-task): report della #556 dopo le note chiuse
beefc24 fix(voce): trascrizioni, note del bot e delle verifiche esterne (cancellazione documentata, FIFO, caratteri di controllo)
63dda32 chore(revisore): memoria review #1068 — APPROVATO CON RISERVE
3c5b58b docs(fine-task): report della #556 col file fuori dalla cartella di Gas
70c71b8 fix(voce): file delle trascrizioni fuori dalla cartella di Gas (bot #556 V-1 MEDIA)
fb5efea chore(revisore): memoria review #1065 — APPROVATO CON RISERVE
08bdaf9 docs(fine-task): handoff della fetta (d)
c20cd7d docs(fine-task): report della fetta (d), trascrizioni in un file locale
71f7557 chore(revisore): memoria review #1064 — APPROVATO CON RISERVE
0ad3d31 feat(voce): trascrizioni di Groq in un file solo locale, a richiesta (GAS_VOCE_LOG_TRASCRIZIONE)
```

NB: il commit di fine-task che contiene questo file non compare in questo log, per costruzione.

## §4 VERDETTO DEL REVISORE (per commit motore)

Commit 0ad3d31a (`modules/voice/server.py`, test): review #1061-S, verdetto integrale:

## VERDETTO: APPROVATO CON RISERVE

Review #1061-S. Ho esaminato il diff staged in /tmp/claude-0/-home-user-Gas/bbb95bff-21f7-5fb1-9612-e74ec6e464ca/scratchpad/wttra: branch claude/voce-trascrizioni-locali sopra 2fa5eee3, 2 file, +118/−1. Prima ho letto CLAUDE.md §5, le parti sulla voce di reports/stato_progetto.md e la mia memoria. Il diff non tocca la history, run_turn né il cap delle 10 iterazioni, e non simula output dei tool. Nessun antipattern del Wall of Shame.

**Elementi del diff esaminati**
- `modules/voice/server.py:122` — `_log_trascrizioni_acceso()`: il default è "" e accetta solo 1/on/si/sì/yes/true. Rischio: che sia acceso di default. Il mio mutante con default "1" viene ucciso da test_trascrizioni_spente_di_default. **ok**
- `modules/voice/server.py:127` — `scrivi_trascrizione()`. Rischi esaminati:
  - **§9**: tutto il corpo sta in un try/except Exception. Il warning contiene solo `type(exc).__name__`, e anche il mutante «testo nel warning» viene ucciso. `log` è definito dopo la funzione ma viene risolto quando la funzione gira: ok.
  - **Tetto**: testo su una riga sola, al massimo 500 caratteri. Il mutante senza tetto viene ucciso.
  - **Rotazione**: os.replace verso .1 (rename non segue un symlink sulla destinazione). Il mutante senza rotazione viene ucciso.
  - **Root**: è kernel.root, cioè `Path(...).resolve()`, quindi il file finisce sotto la radice giusta. Con root None si ripiega sulla cartella corrente: va bene solo perché il kernel ha sempre una root.
  - Esito: **riserva** (vedi R-1061S-1/2/3 sotto).
- `modules/voice/server.py:1865` — ramo TrascrizioneAllucinata, `exc.testo`. L'attributo esiste: TrascrizioneAllucinata è una sottoclasse senza `__init__` proprio ed eredita `testo` e `motivo` da `modules/voice/stt.py:214` (citazione di contesto). La chiamata non lancia mai eccezioni, quindi il flusso non cambia: `_chiudi_seguito` e `return None` restano come prima. **ok**
- `modules/voice/server.py:1880` e `modules/voice/server.py:1902` — rami Incerta e ok/vuota. Il server continua a loggare solo il motivo. `self._seguito()` è sola lettura degli header, quindi chiamarlo una volta in più non ha effetti. Il ramo GroqSTTError/OSError non scrive nulla perché lì non c'è testo. **ok**
- `tests/test_unit_voice_server.py:4895` — il test dal server controlla con caplog a livello INFO che «che ore sono» non compaia nel log. Il mutante «log.info del testo» viene ucciso. **ok**

**Riserve (tutte BASSE, provate con una sonda reale)**
- **R-1061S-1**: se `trascrizioni.log` esiste già a 644, resta 644 (verificato). `os.open` applica il modo 0o600 solo quando crea il file. Correzione proposta: `os.fchmod(fd, 0o600)` subito dopo l'apertura.
- **R-1061S-2**: manca O_NOFOLLOW. Un symlink messo al posto del file viene seguito: ho provato a scriverci attraverso e la riga è finita nel bersaglio. Per sfruttarlo serve un attaccante con lo stesso utente, perché la cartella creata è 0700. Correzione proposta: aggiungere `os.O_NOFOLLOW` ai flag.
- **R-1061S-3**: `mkdir(mode=0o700, exist_ok=True)` non stringe i permessi di una `.gas_voce/` che esiste già con permessi larghi. Va considerato perché la stessa cartella la usano anche ascolto.log e registra_voce.py. Correzione proposta: chmod 0700 best-effort, oppure dichiarare il limite.

**Altre verifiche**
- `.gas_voce/` era già in .gitignore, alla riga 23, prima di questo diff.
- Test: i 6 mirati passano; ho rilanciato voice_server + telegram_voce e il risultato è 592 passed, 0 failed.
- Mutanti miei: 5 su 5 uccisi (acceso di default, testo nel log del server, niente rotazione, niente tetto, testo nel warning).
- Durante la sonda ho creato `.gas_voce/` nel worktree e poi l'ho rimossa. Il worktree è pulito: restano solo i 2 file staged.

**Rischi esclusi**
- Comportamento sul Mac (permessi reali di una `.gas_voce/` già creata dall'ascolto, umask di launchd): non verificabile da qui.
- Gara tra due thread sulla rotazione: non provata. Al peggio si perde una riga.
- Non ho verificato se i motivi di TrascrizioneIncerta possano mai contenere parlato: dal codice sono stringhe fisse, ma non li ho elencati uno per uno.

Memoria aggiornata (riga #1061-S più una lezione su os.open/O_NOFOLLOW/fchmod), commit 04028de4 in /home/user/Gas/.claude/agents/memoria_revisore.md.

Stesso commit, dopo le correzioni di R-1061S-1/2/3: review #1064-S, verdetto integrale:

## VERDETTO: APPROVATO CON RISERVE

Review #1064-S, delta su #1061-S. Il diff staged in /tmp/claude-0/-home-user-Gas/bbb95bff-21f7-5fb1-9612-e74ec6e464ca/scratchpad/wttra coincide con dtra2.diff (sha256 9e695005…). Il delta non tocca la history, run_turn né il cap delle 10 iterazioni, e non simula output dei tool. Nessun antipattern del Wall of Shame.

**Elementi del diff esaminati**
- `modules/voice/server.py:136` — chmod 0700 best-effort di `.gas_voce` subito dopo mkdir. Rischio esaminato: rompere il client di ascolto, che scrive `.gas_voce/ascolto.log`. Non lo rompe:
  - `scripts/voce/installa.sh:153` e `scripts/voce/installa.sh:202` (contesto) fanno già `chmod 700` della stessa cartella;
  - registra_voce.py fa lo stesso;
  - server, ascolto e il log StandardOutPath di `scripts/voce/com.gas.ascolto.plist:24` (contesto) girano come LaunchAgent dello stesso utente, e il proprietario con 0700 conserva rwx.
  - Un OSError viene ignorato.
  - Il mutante «niente chmod della cartella» viene ucciso. Esito: **ok**
- `modules/voice/server.py:150` — open con `getattr(os, "O_NOFOLLOW", 0)`. Rischio: symlink al posto del file. Nel test il symlink viene rifiutato, ELOOP finisce nell'except §9 (warning col solo nome del tipo, return False) e il bersaglio resta vuoto. Il mutante «niente O_NOFOLLOW» viene ucciso. Esito: **ok**
- `modules/voice/server.py:153` — `os.fchmod(fd, 0o600)` prima della write. Rischio: file preesistente a 644. Il test verifica che torni 600. Il mutante «niente fchmod» viene ucciso. Il mutante «fchmod dopo la write» sopravvive, ma è equivalente: lo stato finale è lo stesso. Esito: **ok**
- `tests/test_unit_voice_server.py:4918` — nuovo test che copre file 644→600, cartella 755→700 e symlink rifiutato col bersaglio intatto. Esito: **ok**

**Riserva (BASSA)**
- **R-1064S-1**: O_NOFOLLOW protegge solo l'ultimo componente del percorso. Se `.gas_voce` stessa fosse un symlink, mkdir con exist_ok, chmod e open lo seguirebbero. Per sfruttarlo serve un attaccante con lo stesso utente. Basta dichiararla.

**Test e mutanti**
- «trascrizion»: 7 passati.
- tests/test_unit_voice_server.py intera: 362 passati, 0 falliti.
- Mutanti chiesti: 3 su 3 uccisi.

**Rischi esclusi**
- Permessi e umask reali sul Mac, e un `.gas_voce` già esistente lì con un proprietario diverso: non verificabili da qui.
- Comportamento dove O_NOFOLLOW manca (getattr restituisce 0): solo Windows, non provato.

**Memoria: NON committata, serve un tuo passo.** Ho aggiunto nel worktree, in /tmp/claude-0/-home-user-Gas/bbb95bff-21f7-5fb1-9612-e74ec6e464ca/scratchpad/wttra/.claude/agents/memoria_revisore.md, la riga #1061-S con la sua lezione, presa dal commit 04028de4, e la riga #1064-S. Il file è modificato ma non staged. Quando ho lanciato `bash scripts/commit_memoria_revisore.sh` dentro wttra, l'hook del gate di review ha bloccato il comando: il diff staged del motore è ancora senza `.claude/.review_ok`. Non ho creato io il marcatore. Dopo `bash scripts/segna_review_ok.sh` rilancia dentro wttra:
```
bash scripts/commit_memoria_revisore.sh
```
In alternativa la memoria entra nel commit della fetta. Il commit 04028de4 fatto per errore in /home/user/Gas, sul branch claude/voce-sessione-basse2, resta lì.

Commit 70c71b8d (`modules/voice/server.py`, test): review #1065-S, verdetto integrale:

## VERDETTO: APPROVATO CON RISERVE

Review #1065-S (PR #556, worktree /tmp/claude-0/-home-user-Gas/bbb95bff-21f7-5fb1-9612-e74ec6e464ca/scratchpad/wttra). Il diff staged è identico a dtra3.diff: 3 file, +98/−41, sopra 08bdaf9f. La V-1 MEDIA del bot è chiusa. Il delta non tocca history, run_turn, cap delle iterazioni né il gate. Nessun antipattern del Wall of Shame.

**Elementi del diff esaminati**
- `modules/voice/server.py:123` — `percorso_trascrizioni()` restituisce `Path.home() / ".gas_trascrizioni/trascrizioni.log"`. Sul Mac la root è ~/Gas e il file sta in ~/.gas_trascrizioni, cioè accanto alla root e non dentro. Il server voce gira come LaunchAgent dell'utente, quindi HOME è quello dell'operatore. Esito: **ok**
- `modules/voice/server.py:145` — guardia `percorso.resolve().is_relative_to(Path(root).resolve())`, controllata prima di mkdir. Ho provato con una sonda:
  - ~/.gas_trascrizioni come symlink verso una cartella dentro la root → False, nella root non viene scritto nulla;
  - HOME come symlink alla root → False.
  - I mutanti «sotto la root» (con e senza guardia) e «senza guardia» vengono uccisi.
  - Esito: **riserva** R-1065S-1, sotto.
- `tests/test_unit_voice_server.py` — il test `test_trascrizioni_fuori_dalla_cartella_di_gas` crea il kernel con GasKernel.__new__ impostando solo root. Funziona perché `gas.py:3019` (contesto) nega per confinamento prima di arrivare alla denylist, e restituisce None senza toccare altri attributi. Esito: **ok**

**Altri percorsi verso $HOME (contesto, file non toccati)**
- read_file, leggi_righe, elenca_cartella, cerca_testo e conta_file passano tutti dallo stesso controllo, `gas.py:3657` (_risolvi_lettura → _safe_path).
- Le visite di cartella non seguono i symlink: `gas.py:3791` usa `is_dir(follow_symlinks=False)`.
- run_command ha `SHELL_ALLOWLIST` vuota (`gas.py:3150`, non offerto al modello), e comunque `gas.py:3230` passa ogni argomento, dopo expanduser, da _safe_path.
- ricorda legge solo i DB della memoria.
- Nessun glob, rglob o Path.home negli strumenti esposti al modello.

**Riserve**
- **R-1065S-1 BASSA**: il mutante «guardia senza resolve()» sopravvive, 16 test su 16 verdi. Manca un test col symlink ~/.gas_trascrizioni → dentro la root. Il codice è giusto, il test no.
- **R-1065S-2 COSMETICA**: con root None la guardia salta. I tre chiamanti passano sempre kernel.root, quindi oggi non succede.

**Test**: «trascrizion» 16 su 16; tests/test_unit_voice_server.py intera 371 passati, 0 falliti. Mutanti eseguiti su copie temporanee in cartelle mktemp, poi cancellate; il worktree non è stato toccato.

**Rischi esclusi**
- HOME reale del LaunchAgent e permessi sul Mac: non verificabili da qui.
- Gara tra il controllo della guardia e un symlink piantato dopo (TOCTOU): richiede lo stesso utente, quindi non provata.
- Lettura del file da parte di altri processi locali dell'utente fuori da Gas: fuori dal modello di minaccia.

Memoria aggiornata e committata dentro wttra: riga #1065-S più una lezione, commit fb5efea1. Questa volta il commit è passato. Restano staged i 3 file della fetta, che non ho toccato.

Commit beefc24c (`modules/voice/server.py`, test, LEGGIMI): review #1068-S, verdetto integrale:

## VERDETTO: APPROVATO CON RISERVE

Review #1068-S (PR #556, worktree /tmp/claude-0/-home-user-Gas/bbb95bff-21f7-5fb1-9612-e74ec6e464ca/scratchpad/wttra). Il diff staged è identico a dtra4.diff: 4 file, +53/−4, sopra 3c5b58b0. Il diff non tocca history, run_turn, cap delle iterazioni né gate, e non simula output dei tool.

**Elementi del diff esaminati**
- `modules/voice/server.py:165` — i caratteri non stampabili diventano spazi, prima della join e del tetto. Rischio: perdere accenti o caratteri tipografici. Ho provato `isprintable()`: tiene àèé, ÀÉ, «», “”, €, ñ, ß ed emoji. Trasforma in spazio solo NBSP e U+200B, il che è innocuo. Il mutante «niente sanificazione» viene ucciso. Esito: **ok**
- `modules/voice/server.py:173` — aggiunto O_NONBLOCK ai flag. Su un file regolare Linux e macOS lo ignorano in scrittura, quindi nessun cambio. Su un FIFO senza lettore l'apertura dà ENXIO → OSError → False. Il mutante «niente O_NONBLOCK» viene ucciso, perché il test fa scadere il thread. Esito: **ok**
- `modules/voice/server.py:176` — controllo fstat S_ISREG. Ho provato con una sonda un FIFO con un lettore aperto: il controllo rifiuta (False) e il lettore non riceve nulla. Il mutante «niente S_ISREG» però sopravvive (vedi R-1068S-1). Esito: **riserva**
- `tests/test_unit_voice_server.py:4989` — test FIFO e caratteri di controllo, più `tests/test_unit_voice_server.py:5011`, test dal server con HOME dentro la root. Esito: **ok**
- `scripts/voce/LEGGIMI.md:196` e la lista delle variabili d'ambiente in `modules/voice/server.py:48` — dicono che spegnere l'interruttore non cancella il file e danno `rm -r ~/.gas_trascrizioni`, coerente col codice. Esito: **ok**

**Riserve**
- **R-1068S-1 BASSA**: il mutante «niente S_ISREG» sopravvive, 18 test su 18 verdi. Il test FIFO non ha un lettore, quindi l'apertura fallisce prima di arrivare al controllo. Basterebbe aprire il FIFO in lettura (`O_RDONLY|O_NONBLOCK`) prima della chiamata e verificare False e lettura vuota.
- **COSMETICA**: `import stat as _stat` dentro la funzione invece che in testa al modulo.

**Test e mutanti**: «trascrizion» 18 su 18. Mutanti eseguiti su copie mktemp poi cancellate, mai nel worktree. Non ho rilanciato l'intera tests/test_unit_voice_server.py: questo giro tocca solo la funzione e due test nuovi, e l'ultimo giro completo (#1065-S) aveva dato 371/0.

**Rischi esclusi**
- Comportamento reale su macOS: verificato solo su Linux. O_NONBLOCK sui file regolari e ENXIO sul FIFO senza lettore sono POSIX, ma non li ho provati sul Mac.
- Device node al posto del file: crearlo richiede privilegi, quindi non provato.

Memoria aggiornata e committata dentro wttra: riga #1068-S più una lezione, commit 63dda322. I 4 file della fetta restano staged e non li ho toccati.

Commit d858850f (`tests/conftest.py`, test, LEGGIMI): review #1071-S, verdetto integrale:

## VERDETTO: APPROVATO

Review #1071-S (PR #556, worktree /tmp/claude-0/-home-user-Gas/bbb95bff-21f7-5fb1-9612-e74ec6e464ca/scratchpad/wttra). Il diff staged è identico a dtra5.diff: 4 file, +17/−4, sopra fa6743de. La V-1 MEDIA della verifica esterna su 5b74d462 è chiusa, e ho provato che il rischio era reale. Il diff non tocca il motore runtime: nessun effetto su history, run_turn o guardrail.

**Elementi del diff esaminati**
- `tests/conftest.py:47` — `monkeypatch.delenv("GAS_VOCE_LOG_TRASCRIZIONE")` nell'autouse `_tetto_voce_isolato`. Il conftest è quello della radice dei test, quindi vale per tutte le suite. Rischio: che un `.env` riaccenda la variabile durante un test. Non succede: `tests/conftest.py:11` (contesto) imposta già `GAS_NO_DOTENV=1`, che spegne sia `_carica_dotenv` sia `_carica_env` del server voce (`modules/voice/server.py:2163`, contesto). Esito: **ok**
- `tests/test_unit_voice_server.py:5021` — il nuovo test verifica che la variabile non ci sia dentro i test. Il mutante «togli il delenv», eseguito su un export separato, lo fa diventare rosso. Esito: **ok**
- Ordine delle fixture: gli autouse si istanziano prima del corpo del test. Gli 11 test delle trascrizioni (da `tests/test_unit_voice_server.py:4873` a `tests/test_unit_voice_server.py:5011`) chiamano tutti `monkeypatch.setenv("GAS_VOCE_LOG_TRASCRIZIONE", …)` nel proprio corpo, quindi dopo il delenv. Fa eccezione `test_trascrizioni_spente_di_default`, che si appoggia apposta allo spegnimento. La fixture `casa` cambia solo HOME. Esito: **ok**
- `scripts/voce/LEGGIMI.md:215` — «Nessun audio delle richieste viene salvato» più il rimando all'interruttore, coerente col codice. Esito: **ok**

**Prova richiesta**: export dell'indice (`git checkout-index`) in una cartella temporanea, con HOME finta, `GAS_VOCE_LOG_TRASCRIZIONE=1` esportata e in più un `.env` che la accende.
- tests/test_unit_voice_server.py + tests/test_unit_telegram_voce.py: 605 passati, 0 falliti.
- Nella HOME finta non è stato scritto nessun trascrizioni.log; ci sono solo .config e .local.

**Mutante «togli il delenv»**, sullo stesso tipo di export: 1 test rosso (quello nuovo) e 57 righe di frasi di prova scritte in `~/.gas_trascrizioni/trascrizioni.log` della HOME finta. Senza la correzione il file vero dell'operatore si sarebbe davvero riempito: mutante ucciso. Export cancellato, worktree mai toccato.

**Rischi esclusi**
- Suite fuori da tests/ (non ce ne sono di note) o test lanciati con un conftest diverso: non verificato.
- Esecuzione reale sul Mac con lo `~/.zshrc` dell'operatore: non riproducibile qui. La prova l'ho fatta simulando l'export in ambiente.

Nessuna riserva nuova. Restano tracciate R-1068S-1 BASSA e le COSMETICHE nella riga di reports/stato_progetto.md.

Memoria committata dentro wttra (nessun merge in corso): riga #1071-S più una lezione, commit 8505f2f4. I 4 file della fetta restano staged e non li ho toccati.

Merge fa6743de (main con #554, codice CRM): review di merge #1070-S (una per #542, #555, #556), verdetto integrale:

## VERDETTO: APPROVATO

Review #1070-S: merge staged di origin/main c22b2f40 (#554, invio del CRM) in tre rami voce. Base comune 2fa5eee3. Gli head sono: wttra (#556) 5b74d462, wtasc (#555) 62d12095, wtv1 (#542) 117305f1. In tutti e tre i worktree `git ls-files -u` è vuoto e non ci sono marcatori di conflitto.

**Cosa arriva da main e con cosa si tocca (1)**
- Dalla base, main cambia solo questi file: .gitignore, modules/crm/*, tests/test_unit_crm.py, reports/crm/*, report e memoria. Non tocca gas.py, modules/voice, clients, brains né i test della voce. I rami non toccano modules/crm. Quindi i file modificati dalle due parti non si sovrappongono.
- In tutti e tre i worktree il codice CRM nell'indice (`__main__`, invio, messaggi, motore, store), il suo test e reports/crm/* sono blob identici a MERGE_HEAD.
- `.gitignore` aggiunge solo `.gas_crm_invio*`. Le voci `.gas_voce/`, `.gas_voce_buongiorno*` e `.gas_voce_uso.json*` restano intatte. Le trascrizioni di #556 vanno in `~/.gas_trascrizioni/`, fuori dal repo.
- `messaggi.componi` cambia firma (si aggiunge `modello_di`), ma l'unico chiamante è modules/crm/motore.py, che arriva anch'esso da main. In gas.py c'è solo un `_componi` locale, non collegato. gas.py importa dal CRM solo `percorso_db`, `CRMStore`, `ErroreCRM`, `identita_clienti` e `agente`, e nessuno di questi viene tolto.

**Citazioni per worktree**

wtv1 (#542):
- gas.py:1603 — `e_si_al_via`, che riconosce il «sì» al «Vado?». Rischio esaminato: un helper condiviso modificato da main. Main non tocca gas.py, kernel 1453/0 — ok.
- gas.py:2787 — `annulla_via`, che azzera lo stato del via. Rischio esaminato: un'interazione con i tool CRM del kernel. Nessuna (righe 2201-2208 invariate rispetto a HEAD) — ok.
- modules/voice/server.py:217 — `chiede_avanzamento`. Rischio esaminato: il server cambiato dal merge. Il file è uguale a HEAD — ok.
- modules/voice/server.py:487 — `testo_tts_col_vado`. Rischio esaminato: lo stesso. voice_server + crm 701 passati — ok.

wttra (#556):
- modules/voice/server.py:127 — `percorso_trascrizioni`, in `~/.gas_trascrizioni`. Rischio esaminato: il .gitignore di main che riguarda `.gas_voce` o le trascrizioni. Il percorso è fuori dal repo e le voci `.gas_voce` sono intatte — ok.
- modules/voice/server.py:139 — `scrivi_trascrizione`, chiamata alle righe 1900, 1913 e 1935. Rischio esaminato: il server cambiato dal merge. Il file è uguale a HEAD, 689 passati — ok.

wtasc (#555):
- clients/voice/ascolto.py:259 — `MUTO_ATTESA_MAX_S`. Rischio esaminato: un'interazione col CRM. Nessuna, il client non importa nulla dal CRM — ok.
- clients/voice/ascolto.py:801 — `_motivo_perso`. Rischio esaminato: il file cambiato dal merge. Il file è uguale a HEAD, voce_ascolto + crm 775 passati — ok.

**Report risolti (2)**
- Stato: l'indice è uguale a main più la riga del proprio ramo. In wtv1 c'è in più la riga «Priorità V1-V5», che sta in HEAD e non in base né in main. Non si perde nessuna riga di HEAD né di main. Le 4 righe di base che mancano le ha tolte main stesso.
- Memoria e bacheca: nessuna riga persa né da HEAD né da main.
- Log di sessione (handoff, ultimo_report, diff_sessione): uguali a HEAD, come deciso.

**Test**, sull'export dell'indice (checkout-index), uno dopo l'altro:
- wtv1: test_unit_kernel 1453 PASS, 0 FAIL; voice_server + crm 701 passati.
- wttra: voice_server + crm 689 passati.
- wtasc: voce_ascolto + crm 775 passati.

**Cosa non ho verificato**: il comportamento sul Mac (LaunchAgent della voce e invio reale del CRM con WhatsApp) e la CI a merge concluso. Il primo non è riproducibile qui; la seconda arriva solo dopo il commit. Non ho rifatto la review del contenuto di #554, che ha avuto già la sua review su main: ho controllato solo che arrivi identico.

**Memoria**: riga `#1070-S` aggiunta in coda a /tmp/claude-0/-home-user-Gas/bbb95bff-21f7-5fb1-9612-e74ec6e464ca/scratchpad/wtasc/.claude/agents/memoria_revisore.md. Non è in staging (lo stato è MM) e non ho committato nulla. Nessuna lezione nuova.

Gli export usati per i test sono in /tmp/claude-0/-home-user-Gas/bbb95bff-21f7-5fb1-9612-e74ec6e464ca/scratchpad/exp1070_wtv1, /tmp/claude-0/-home-user-Gas/bbb95bff-21f7-5fb1-9612-e74ec6e464ca/scratchpad/exp1070_wttra e /tmp/claude-0/-home-user-Gas/bbb95bff-21f7-5fb1-9612-e74ec6e464ca/scratchpad/exp1070_wtasc.

Merge 89f0b72 (main con #542, #555, #544; conflitto in tests/test_unit_voice_server.py): review di merge #1072-S, verdetto integrale:

## VERDETTO: APPROVATO

Review #1072-S: è la review di merge della PR #556. Ho controllato il merge staged di origin/main f02bf36 (che porta #542 V1, #555 ascolto e tasto, #544 gabbia) su 8911191b, nel worktree wttra. Lo sha256 del diff staged, misurato con scripts/hash_diff_staged.sh, è dbd30f81…6ea3. Nell'indice non ci sono marcatori di conflitto. Il tuo avviso su `openai` l'ho visto: i test li ho lanciati dopo, e la raccolta non ha dato nessun errore.

**Elementi del diff esaminati**
- `tests/test_unit_voice_server.py:4877` — è la fixture `casa` della #556, cioè la HOME finta fuori dalla root, nel blocco delle trascrizioni. Il rischio era che il conflitto risolto a mano perdesse o duplicasse dei test, o che la fixture si scontrasse con quelle della V1. Ho confrontato le funzioni a livello di modulo: 189 nella base, 202 nel ramo, 207 in main. L'indice ne ha 220, cioè esattamente l'unione: nessun test perso, nessun nome doppio (l'unico nome ripetuto, `codice =`, sta dentro due script incorporati ed era già così nella base). `casa` è definita una sola volta. `_compito_in_corso` (`tests/test_unit_voice_server.py:5053`, dalla V1) ha un nome diverso e non si sovrappone a `_compito_finito` (`tests/test_unit_voice_server.py:1736`). Esito: ok.
- `modules/voice/server.py:139` — è `scrivi_trascrizione`, chiamata da `_do_stt` (`modules/voice/server.py:2076`). Il rischio era che il merge automatico mescolasse le funzioni delle trascrizioni col codice V1. Ho confrontato due differenze: quella tra la base e HEAD su server.py, e quella tra main e l'indice sullo stesso file. Sono identiche riga per riga, quindi rispetto a main l'indice aggiunge solo le 84 righe della #556. La V1 della #542 non tocca `_do_stt`: le sue risposte fisse («a che punto sei?», `RISPOSTA_VIA_SEGUITO`, vedi `modules/voice/server.py:1470`) arrivano dopo la trascrizione, e quindi anche quelle richieste finiscono nel file quando è acceso, come prevede il disegno. Esito: ok.
- `tests/conftest.py:47` — contesto, file non toccato dal merge: il delenv di `GAS_VOCE_LOG_TRASCRIZIONE` nell'autouse è ancora lì. Prova sull'export con la variabile esportata e una HOME finta: 108 test (filtro trascri, v1, avanzamento, vado) verdi e nessun file scritto nella HOME. Esito: ok.
- `scripts/voce/LEGGIMI.md:185` — sezione del tasto (dalla #555), seguita dalla sezione Privacy, che contiene sia il punto «Trascrizioni su disco» sia la nota «Il testo trascritto si salva solo se accendi…». Nessun doppione, l'ordine è coerente. Esito: ok.
- Tutto il resto (gas.py, clients/, modules/gabbia, modules/sottofondo, tests/test_unit_kernel.py, tests/test_unit_voce_ascolto.py, tests/test_unit_gabbia.py, .github/workflows/ci.yml, .gitignore) è identico al blob di main: nessuna differenza tra l'indice e MERGE_HEAD. Le righe della memoria e dello stato sono l'unione delle due parti: 0 righe perse da HEAD e 0 da main.

**Test sull'export dell'indice** (git checkout-index in una cartella temporanea, HOME finta, GAS_NO_DOTENV=1; il worktree non l'ho toccato)
- py_compile su gas.py, server.py e ascolto.py: ok.
- voice_server + telegram_voce + voce_ascolto: 1094 passati, 0 falliti.
- kernel: 1453 PASS, 0 FAIL.
- gabbia: 64 passati, 2 saltati.

**Note (non bloccanti)**
- R-1072S-1 COSMETICA: in `reports/stato_progetto.md:151` e `reports/stato_progetto.md:152` le voci arrivate da main dicono ancora «ramo `claude/voce-ascolto-affidabile`» e «ramo `claude/voce-v1-progetto`», ma quelle PR sono mergiate (#555 e #542). La riga 152 ha anche uno spazio in fondo, già presente in main. Tocca a te quando aggiorni i report.

**Cosa non ho verificato**
- Non ho rifatto mutanti sulle trascrizioni. Il merge non cambia una riga della #556 rispetto al ramo già revisionato (#1061-S…#1071-S, mutante del conftest ucciso in #1071-S), quindi il valore aggiunto sarebbe stato nullo.
- Il comportamento sul Mac (tasto SIGUSR1 e trascrizioni vere di Groq) non l'ho provato: dal container non si può riprodurre.
- La suite CRM non l'ho rilanciata: il merge non la tocca.

**Riga per la memoria** (non l'ho scritta: il merge è in corso, la aggiungi tu)
```
#1072-S — 2026-12-26 — APPROVATO — merge staged di origin/main f02bf36 (#542 V1, #555 ascolto/tasto, #544 gabbia) in claude/voce-trascrizioni-locali su 8911191b (#556), sha256 dbd30f81 (scripts/hash_diff_staged.sh): test_unit_voice_server = unione esatta (base 189, ramo 202, main 207, indice 220, nessun doppione; casa e _compito_in_corso distinti); server.py: delta indice−main identico riga per riga a delta ramo−base (+84, solo trascrizioni; V1 non tocca _do_stt); gas.py, clients, gabbia, sottofondo, test kernel/ascolto/gabbia, ci.yml, .gitignore = blob di main; memoria e stato senza righe perse; delenv nel conftest presente. Su export dell'indice: voice_server+telegram_voce+voce_ascolto 1094/0, kernel 1453/0, gabbia 64 (2 skip); con GAS_VOCE_LOG_TRASCRIZIONE esportata nessun file nella HOME finta. R-1072S-1 COSMETICA: stato_progetto.md:151-152 chiama ancora «ramo» la #555 e la #542 già mergiate (spazio in fondo alla 152, da main). Nessuna lezione nuova.
```

## §5 DELTA TEST DEL MOTORE

- Dopo il merge 89f0b72 (main con #542, #555, #544): voice_server + telegram_voce + voce_ascolto 1094 passed; voice_server da solo 374 passed (19 «trascrizion») dopo d858850f.
- `tests/test_unit_voice_server.py`: 373 passed dopo beefc24c (18 test «trascrizion»); 371 prima; voice_server + telegram_voce 602 passed dopo 70c71b8d; prima 362 passed; voice_server + telegram_voce 592 passed prima delle correzioni di #1064-S.
- Dopo d858850f (prova del revisore #1071-S su export dell'indice, HOME finta, variabile accesa e `.env` che la accende): voice_server + telegram_voce 605 passed, nessun file di trascrizioni scritto; mutante «togli il delenv» ucciso.
- Mutanti del revisore: #1061-S 5 su 5, #1064-S 3 su 3, #1071-S 1 su 1.

## §6 STATO CI

Su 08bdaf9f: handoff-check success; verifica-bot failure (BOCCIATO: V-1 MEDIA, file delle trascrizioni leggibile dagli strumenti di Gas) → 70c71b8d. Sul nuovo head la CI riparte col push di fine-task. Su 3c5b58b0: unit-suite, handoff-check, verifica-bot success (bot APPROVATO CON RISERVE, solo BASSA/COSMETICA); verifica esterna (https://github.com/Gasss23/Gas/pull/556#issuecomment-8040288472) APPROVATO CON RISERVE, nessuna ALTA/MEDIA; le loro note chiuse in beefc24c. Poi main è avanzato con la #554 (codice CRM): merge fa6743de con review di merge #1070-S APPROVATO. Verifica esterna su 5b74d462 (https://github.com/Gasss23/Gas/pull/556#issuecomment-8041284674): APPROVATO CON RISERVE con V-1 MEDIA (le suite potevano scrivere nel file vero con la variabile accesa nella shell), chiusa in d858850f (review #1071-S APPROVATO). Sul nuovo head la CI riparte col push di fine-task. Su 2ca7af42: unit-suite e handoff-check success, verifica-bot neutral (APPROVATO CON RISERVE, solo BASSE); verifica esterna (https://github.com/Gasss23/Gas/pull/556#issuecomment-8042501416) APPROVATO CON RISERVE, nessuna ALTA/MEDIA. Su 8911191b (merge di M1): CI verde, bot neutral con solo BASSE. Poi main è avanzato con #542, #555, #544: merge 89f0b72 con review #1072-S APPROVATO; sul nuovo head la CI riparte col push.

## §7 RISERVE APERTE

- R-1064S-1 BASSA: una `.gas_voce` che fosse essa stessa un symlink verrebbe seguita (serve un attaccante con lo stesso utente).
- Non verificato sul Mac (permessi e umask reali).
- R-1065S-1 BASSA: manca il test del symlink ~/.gas_trascrizioni → dentro la root (il codice lo gestisce).
- R-1065S-2 COSMETICA: con root None la guardia salta (i chiamanti passano sempre kernel.root).
- Verifica esterna su 2ca7af42: V-2 BASSA (nessun test dell'esito «ok» con X-Gas-Seguito), V-4/V-5 COSMETICHE (frase del LEGGIMI, riga dello stato, hard link dentro la root non visto dalla guardia: serve lo stesso utente).
- R-1072S-1 COSMETICA: righe dello stato che chiamavano «ramo» #555 e #542 già mergiate (corretta in questo commit).
- R-1068S-1 BASSA: il controllo «solo file regolare» non ha un test col lettore del FIFO aperto.
- COSMETICHE: ordine del codice nel modulo, `import stat` nella funzione, copia .1 a 644 se il file esisteva già largo.

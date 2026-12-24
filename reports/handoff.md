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

---

## §2 GIT DIFF --STAT (sessione)

BASE = 2fa5eee3 (main).

```
 .claude/agents/memoria_revisore.md |   7 +++++++
 modules/voice/server.py            |  84 +++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++-
 reports/diff_sessione.md           |  13 +++++++------
 reports/handoff.md                 | n/d
 reports/stato_progetto.md          |   1 +
 reports/ultimo_report.md           |  24 +++++++++++++-----------
 scripts/voce/LEGGIMI.md            |   5 +++++
 tests/test_unit_voice_server.py    | 168 ++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++
```

NB: la riga di `reports/handoff.md` porta `n/d` e la riga di totale è tolta (regola «n/d», 2026-10-24).

## §3 GIT LOG --ONELINE (sessione)

```
2aa46820 docs(fine-task): report della #556 dopo le note chiuse
beefc24c fix(voce): trascrizioni, note del bot e delle verifiche esterne (cancellazione documentata, FIFO, caratteri di controllo)
63dda322 chore(revisore): memoria review #1068 — APPROVATO CON RISERVE
3c5b58b0 docs(fine-task): report della #556 col file fuori dalla cartella di Gas
70c71b8d fix(voce): file delle trascrizioni fuori dalla cartella di Gas (bot #556 V-1 MEDIA)
fb5efea1 chore(revisore): memoria review #1065 — APPROVATO CON RISERVE
08bdaf9f docs(fine-task): handoff della fetta (d)
c20cd7dc docs(fine-task): report della fetta (d), trascrizioni in un file locale
71f7557e chore(revisore): memoria review #1064 — APPROVATO CON RISERVE
0ad3d31a feat(voce): trascrizioni di Groq in un file solo locale, a richiesta (GAS_VOCE_LOG_TRASCRIZIONE)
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

## §5 DELTA TEST DEL MOTORE

- `tests/test_unit_voice_server.py`: 373 passed dopo beefc24c (18 test «trascrizion»); 371 prima; voice_server + telegram_voce 602 passed dopo 70c71b8d; prima 362 passed; voice_server + telegram_voce 592 passed prima delle correzioni di #1064-S.
- Mutanti del revisore: #1061-S 5 su 5, #1064-S 3 su 3.

## §6 STATO CI

Su 08bdaf9f: handoff-check success; verifica-bot failure (BOCCIATO: V-1 MEDIA, file delle trascrizioni leggibile dagli strumenti di Gas) → 70c71b8d. Sul nuovo head la CI riparte col push di fine-task. Su 3c5b58b0: unit-suite, handoff-check, verifica-bot success (bot APPROVATO CON RISERVE, solo BASSA/COSMETICA); verifica esterna (https://github.com/Gasss23/Gas/pull/556#issuecomment-8040288472) APPROVATO CON RISERVE, nessuna ALTA/MEDIA; le loro note chiuse in beefc24c.

## §7 RISERVE APERTE

- R-1064S-1 BASSA: una `.gas_voce` che fosse essa stessa un symlink verrebbe seguita (serve un attaccante con lo stesso utente).
- Non verificato sul Mac (permessi e umask reali).
- R-1065S-1 BASSA: manca il test del symlink ~/.gas_trascrizioni → dentro la root (il codice lo gestisce).
- R-1065S-2 COSMETICA: con root None la guardia salta (i chiamanti passano sempre kernel.root).
- R-1068S-1 BASSA: il controllo «solo file regolare» non ha un test col lettore del FIFO aperto.
- COSMETICHE: ordine del codice nel modulo, `import stat` nella funzione, copia .1 a 644 se il file esisteva già largo.

# HANDOFF — Dossier di fine sessione

**Sessione:** 2026-12-21 — gabbia dei comandi sul Mac, fetta 2a (sotto-chat di M1; decisioni dell'operatore del 20-12, `reports/proposta_comandi_mac.md` §8)

---

## §0 DECISIONI UMANE RICHIESTE

1. Merge della PR #544 (https://github.com/Gasss23/Gas/pull/544), numero e URL dalla risposta di `gh api repos/Gasss23/Gas/pulls -X POST`. È una fetta di sicurezza: serve il secondo passaggio di M1. Tocca `.github/workflows/ci.yml`, quindi `verifica-bot` sarà neutral e il merge lo decide l'operatore (CLAUDE.md §10).
2. Dopo il merge, l'installazione sul Mac la esegue M1 via Remote Control, con la password dell'amministratore chiesta una volta all'operatore (`scripts/gabbia/LEGGIMI.md`).

---

## §1 SCOPE & ESITO FETTE

- **Fetta 2a — gabbia, sonda, installatore**: `FATTA`. Contiene `modules/gabbia`, `scripts/gabbia/` (profilo, installatore, LEGGIMI), la riga «Gabbia Mac» nel doctor, i test nella CI e `scripts/gabbia/` nel perimetro. Nessun comando offerto al modello.
- **Requisiti nella proposta** (richiesta di M1): `FATTA`. Token GitHub solo nel kernel e diff applicato in un suo clone (fetta 5); tre frasi; scelta del gruppo condiviso.
- **R-1071-1 e R-1071-2 (riserve medie)**: `FATTA` nel secondo giro (review #1072).
- **R-1071-3..7 e R-1072-1..4 (basse)**: `FATTA` nel secondo e terzo giro (review #1072, #1073).
- **R-1073-1, R-1073-2, resto di R-1072-3 (basse), R-1073-3 (cosmetica)**: `DEFERITA — nella fetta 2b o dopo le verifiche sul Mac; nello stato`.
- **Fetta 2b (proxy «solo elenco»)**: `DEFERITA — fetta a parte`.

---

## §2 GIT DIFF --STAT (sessione)

BASE = bb472038 (merge-base con main).

```
 .claude/agents/memoria_revisore.md |   6 +++++
 .claude/perimetro_review.txt       |   1 +
 .github/workflows/ci.yml           |   8 +++++++
 .gitignore                         |   3 +++
 gas.py                             |  16 +++++++++++++
 modules/gabbia/__init__.py         | 362 +++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++
 reports/diff_sessione.md           |  24 +++++++++++--------
 reports/handoff.md                 | n/d
 reports/proposta_comandi_mac.md    |  36 ++++++++++++++++++----------
 reports/roadmap.md                 |   2 +-
 reports/stato_progetto.md          |   9 ++++++-
 reports/ultimo_report.md           |  90 +++++++++++++++++++++++++--------------------------------------------
 scripts/gabbia/LEGGIMI.md          |  75 +++++++++++++++++++++++++++++++++++++++++++++++++++++++++
 scripts/gabbia/gabbia.sb           |  48 +++++++++++++++++++++++++++++++++++++
 scripts/gabbia/installa.sh         | 130 +++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++
 tests/test_unit_gabbia.py          | 470 +++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++
```

NB: la riga di `reports/handoff.md` porta `n/d` (il suo conteggio non è misurabile mentre si scrive) e la riga di totale è tolta (regola «n/d», decisione dell'operatore del 2026-10-24).

## §3 GIT LOG --ONELINE (sessione)

```
bd46f09a docs(fine-task): verdetto #1071 riemesso con l'indirizzo oscurato (gate IP), report della #544
dc01825f docs(fine-task): report della fetta 2a della gabbia (PR #544)
a7fafba8 gabbia: fetta 2a dei comandi sul Mac (profilo Seatbelt, sonda, installatore)
```

NB: il commit di fine-task che contiene questo file non compare in questo log, per costruzione.

## §4 VERDETTO DEL REVISORE (per commit motore)

Commit a7fafba8: review #1071 sul primo diff, #1072 e #1073 sui giri di correzione (verdetti integrali, nell'ordine). Le citazioni di riga si riferiscono al diff di ciascun giro.

Review #1071 (primo giro). Verdetto RIEMESSO dal revisore su richiesta: il gate IP di `scripts/fine_task_finale.sh` rifiutava l'indirizzo pubblico citato nella R-1071-3. L'unica differenza dalla prima emissione è quell'indirizzo, sostituito con «<IP-redatto>»; esito e riserve sono uguali.

## VERDETTO: APPROVATO CON RISERVE

Ho fatto le letture obbligatorie: CLAUDE.md (§5, §8, §9, §10), `reports/stato_progetto.md` (decisione 16, #534) e la memoria del revisore (lezioni su sandbox, sonde, symlink e fail-closed). Ho esaminato il diff staged di `claude/mac-gabbia-fetta2` su bb472038: 10 file, +906/−11. Lo sha256 del diff staged è 429fc21c…, uguale prima e dopo la review, e il worktree coincide con l'indice. Test rilanciati da me: `tests/test_unit_gabbia.py` 26 passed, 2 skipped; `tests/test_unit_kernel.py` 1445 PASS, 0 FAIL.

**Elementi del diff esaminati**
- `modules/gabbia/__init__.py:77-87` — `argv_gabbia` mette il comando dopo `-f PROFILO -D COPIA -D TMP`, senza `--` e senza controllare il primo argomento. Rischio: che il comando aggiunga opzioni proprie di sandbox-exec. Prova fatta: `["-p","(version 1)(allow default)","/bin/sh",…]` e `["-D","COPIA=/",…]` vengono restituiti così come sono. sandbox-exec usa il getopt BSD, che legge opzioni finché un argomento inizia con «-». Il `*` di `scripts/gabbia/installa.sh:91` le lascia passare. — **riserva MEDIA** (R-1071-1)
- `modules/gabbia/__init__.py:54-57` e `modules/gabbia/__init__.py:90-92` — `utente()` accetta «root» e il nome dell'operatore; la sonda finisce sempre con `sudo -n -u <utente> /bin/kill -9 -1`. Rischio: account sbagliato o biglietto sudo in cache. Prova fatta: con `GAS_GABBIA_UTENTE=root` esce `['/usr/bin/sudo','-n','-u','root','/bin/kill','-9','-1']`. — **riserva MEDIA** (R-1071-2)
- `scripts/gabbia/installa.sh:62` — se l'account esiste già, lo script non lo crea e scrive comunque la regola sudo per lui (riga 91). Rischio: con `GAS_GABBIA_UTENTE=root` nasce `op ALL=(root) NOPASSWD: sandbox-exec … *`, cioè root senza password tramite `-p`. — **riserva MEDIA** (insieme a R-1071-2)
- `modules/gabbia/__init__.py:244-258` — prove negative della sonda. Rischio: che passino a vuoto. Prove fatte: un `cat` ucciso con −9 dà OK; un `curl` che apre la connessione ma fallisce su TLS (codice 60) dà OK; senza Internet anche fuori il risultato è True con la nota «rete non provata». Non c'è un controllo positivo per `cat` e `curl`. — **riserva BASSA** (R-1071-3)
- `scripts/gabbia/gabbia.sb:19-30` e `scripts/gabbia/gabbia.sb:33` — ordine delle regole: lettura di tutto, poi `/Users` negato, poi permessa la sola copia; scrittura solo in COPIA e TMP. Rischio: lettura o scrittura fuori dalla copia. Le prove di scrittura in `/Users/Shared` e `/private/tmp` (cartelle 1777) e la civetta 644 in Shared sono prove del profilo, non dei permessi Unix: bene. Non sono provate le letture tramite `/System/Volumes/Data/Users/…` e tramite hard link creato dentro la copia; `/private/tmp` resta leggibile, protetta solo dai permessi Unix. — ok, con **riserva BASSA** (R-1071-4)
- `modules/gabbia/__init__.py:110-136` — `passa_al_gruppo`: lstat, link saltati, lchown e lchmod, tutto prima del passaggio al gruppo. Ok sulle gare e sui link. Però non rifiuta i file con `st_nlink > 1`: il chmod g+rw fatto sul posto aprirebbe al gruppo un file condiviso con `~/Gas/.git` (regola 5 del §5). La frase «Nella fetta 2 si prova sul Mac…» (`reports/proposta_comandi_mac.md:219`) non è stata fatta né spostata. — **riserva BASSA** (R-1071-5)
- `modules/gabbia/__init__.py:222`, `modules/gabbia/__init__.py:261` e `modules/gabbia/__init__.py:271-282` — civetta con nome fisso nella root (due sonde insieme: una toglie la civetta e la lettura dell'altra passa a vuoto); `kill -9 -1` globale (fra sonde in parallelo, e domani contro un lavoro vero lanciato mentre gira il doctor). Prova fatta: se `passa_al_gruppo` fallisce restano `g-…/.tmp` nella madre a ogni doctor. — **riserva BASSA** (R-1071-6)
- `scripts/gabbia/installa.sh:77-79` — `mkdir -p`, `chown` e `chmod` fatti da root su `/Users/Shared/gas-prove` (la cartella sopra è 1777) seguono un collegamento già presente. — **riserva BASSA** (R-1071-7)
- `modules/gabbia/__init__.py:95-107` — `crea_copia_vuota`: `os.mkdir` 0700 con un id casuale di 64 bit, in un colpo solo. La madre non è scrivibile dal gruppo e la sonda lo controlla (`_madre_in_regola`). — ok
- `gas.py:7838-7852` — riga del doctor dentro un try; fuori da macOS dà OK, su Mac dà WARN e mai FAIL, quindi il codice d'uscita resta 0 (CLAUDE.md §3). `modules.gabbia` lo importa solo il doctor (grep): `run_command` resta spento. — ok
- `.github/workflows/ci.yml:266-272` — passo con `if: always()`, nessun `paths-ignore`. `scripts/gabbia/` è nel perimetro (`.claude/perimetro_review.txt:41`). — ok

**Riserve da correggere**
1. **R-1071-1 MEDIA**: in `argv_gabbia` rifiutare un `argv[0]` che non inizia con «/» (o che inizia con «-»), con un test su `-p`, `-f` e `-D`. Correggere anche LEGGIMI, installatore e proposta: col `*` la regola sudo vincola solo l'utente di destinazione, non il profilo; la barriera vera è l'argv costruito dal kernel. Oggi il difetto è latente: solo la sonda chiama la funzione, con argv fissi.
2. **R-1071-2 MEDIA**: chiamare sudo come `sudo -n -k` (ignora il biglietto in cache). In `utente()` e nella sonda rifiutare root, uid 0 e il proprio uid. Nell'installatore rifiutare un account esistente che non sia l'account di servizio nascosto. Il flusso del LEGGIMI (doctor subito dopo `sudo bash installa.sh`, nello stesso terminale) rende anche vacua la prova «regola sudo valida».
3. **R-1071-3 BASSA**, da chiudere al più tardi nella 2b, che apre la porta del proxy: aggiungere controlli positivi (`cat` di un file nella copia, `curl` che parte davvero); contare come diniego solo un returncode > 0; provare la rete con un ascoltatore su 127.0.0.1 aperto dalla sonda, invece che con https verso <IP-redatto>.
4. R-1071-4, -5, -6, -7: tutte BASSE, come descritte sopra.

Consigliato: chiudere R-1071-1 e R-1071-2 in questa PR, sono poche righe. Con due MEDIA aperte, e trattandosi di una fetta di sicurezza, il merge resta al «mergia» dell'operatore (CLAUDE.md §10).

**Cosa NON ho verificato**: il comportamento vero di Seatbelt, sudo e dscl su macOS 27. Qui gira Linux, quindi non ho potuto provare né il getopt di sandbox-exec, né i firmlink, né gli hard link, né il codice d'uscita di curl sotto `(deny network*)`, né `install -d` su BSD. Le riserve R-1071-1 e R-1071-4 si basano sul comportamento documentato del getopt BSD e di Seatbelt, non su una misura sul Mac. Shellcheck non è installato.

---
Memoria: ho scritto con Edit la riga **#1071** in coda a `/home/user/Gas/.claude/agents/memoria_revisore.md`, più due lezioni datate 2026-12-21 (opzioni di sandbox-exec dopo i -D; `sudo -n -k` e controllo positivo nelle sonde). **Non** ho lanciato `scripts/commit_memoria_revisore.sh`, perché mi hai chiesto di non committare nulla: il file è modificato nel worktree e non è in staging. Il diff staged è rimasto invariato (sha256 429fc21c…).

Sonde usate (scratchpad): `/tmp/claude-0/s/503663808920/scratchpad/sonda_argv.py`, `/tmp/claude-0/s/503663808920/scratchpad/sonda_vacua.py`.

Review #1072 (secondo giro, dopo le correzioni di R-1071-1..7):

## VERDETTO: APPROVATO CON RISERVE

Secondo giro sul diff staged di `claude/mac-gabbia-fetta2` (base bb472038, 10 file, +1083/−11). Le due riserve MEDIA della #1071 sono chiuse; restano solo note BASSE e COSMETICHE.

**Controlli fatti**
- **Diff:** sha256 863c58a4…, uguale prima e dopo la review; il worktree coincide con l'indice.
- **File invariati:** `gas.py`, `.github/workflows/ci.yml` e `.claude/perimetro_review.txt` sono identici al giro #1071 (confronto delle patch). Lì la suite del kernel dava 1445 PASS, 0 FAIL; non l'ho rilanciata.
- **Test:** `tests/test_unit_gabbia.py` 39 passed, 2 skipped.
- **Mutanti:** ne ho provati 10 su una copia del modulo; 9 li uccidono i test, ne resta vivo uno (R-1072-1).

**Elementi del diff esaminati**
- `modules/gabbia/__init__.py:102` — `argv_gabbia` rifiuta un primo argomento che non sia un percorso assoluto. Rischio: comando che inietta opzioni a sandbox-exec (`-p`, `-D`). Sonde: `["-p","(version 1)(allow default)",…]` e `["-D","COPIA=/",…]` ora danno None. Il mutante senza il controllo fa fallire 6 test. — ok, **R-1071-1 chiusa**
- `modules/gabbia/__init__.py:106` e `modules/gabbia/__init__.py:115` — `sudo -k -n` sia nella gabbia sia in `kill -9 -1`. Rischio: password ricordata dopo `sudo bash installa.sh` (il flusso del LEGGIMI). Il mutante senza `-k` muore. — ok
- `modules/gabbia/__init__.py:61`, `modules/gabbia/__init__.py:66-72` e `modules/gabbia/__init__.py:235` — `utente()` rifiuta «root»; `utente_sicuro()` rifiuta l'uid 0 e il proprio uid, e la sonda la usa prima di qualsiasi sudo. Sonda: `utente_sicuro()` su me stesso dà False. I mutanti «sempre vero» e «accetta root» muoiono. — ok, **R-1071-2 chiusa**
- `scripts/gabbia/installa.sh:35-38` e `scripts/gabbia/installa.sh:70-76` — STOP se l'utente separato è root o l'operatore, oppure un account esistente fuori da uid 400-499 o con una shell diversa da /usr/bin/false. Il caso root/operatore è chiuso. Resta una nota: Apple usa alcuni uid fra 400 e 499 con shell false (per esempio `_oahd`). Serve però un `GAS_GABBIA_UTENTE` messo apposta sotto sudo. — ok, riserva BASSA (R-1072-4)
- `scripts/gabbia/installa.sh:92-98` — STOP se la cartella madre è un collegamento o non è una cartella; poi `mkdir` senza `-p`, `chown -h` e `chmod -h`. Il collegamento preesistente è chiuso. Resta: una madre già creata da un altro utente viene adottata così com'è, con l'eventuale ACL (`chmod -h` non la toglie, `_madre_in_regola` guarda solo i bit). Su un Mac con un solo utente il rischio è basso. — ok, riserva BASSA (R-1072-4)
- `modules/gabbia/__init__.py:276-303` — controllo positivo (`cat` nella copia); diniego valido solo con uscita > 0; ascoltatore su 127.0.0.1 e controllo che la connessione sia davvero arrivata. I mutanti «cat ucciso = diniego», «ascoltatore ignorato» e «senza controllo positivo» muoiono. Due lacune: il mutante «touch ucciso = diniego» alla riga 288 resta vivo (il codice è giusto, manca un test), e curl non ha un controllo positivo (se curl non parte, la prova di rete resta vuota). — ok, riserve BASSE (R-1072-1, R-1072-2)
- `modules/gabbia/__init__.py:150` — `passa_al_gruppo` rifiuta i file con `st_nlink > 1` prima del chmod, e la copia resta 0700. Il mutante muore. — ok, **R-1071-5 chiusa**
- `modules/gabbia/__init__.py:319-338` — se il passaggio al gruppo fallisce, la copia ancora chiusa la togliono il kernel (`rmdir` di `.tmp` e della copia, senza seguire collegamenti). Il mutante muore. Civetta con nome casuale; pattern `.gas_gabbia_civetta*` in `.gitignore`. — ok, **R-1071-6 chiusa**
- `scripts/gabbia/gabbia.sb:20-30` — negate anche le forme `/System/Volumes/Data/…` di Users, private/var/root, private/tmp e Library/Keychains, più la lettura di `/private/tmp`. Mancano le forme dati di `/Volumes` e di `/private/etc/sudoers.d`, e la sonda non prova nessuna lettura dal percorso `/System/Volumes/Data`. — ok, riserva BASSA (R-1072-3)

**Riserve aperte (tutte BASSE o COSMETICHE)**
1. **R-1072-1 BASSA**: manca un test per un `touch` ucciso da un segnale (mutante vivo alla riga 288).
2. **R-1072-2 BASSA**: manca un controllo positivo di curl dentro la gabbia, per esempio `curl file://<copia>/dentro` con uscita 0.
3. **R-1072-3 BASSA** (prima della fetta 3, quando i comandi arrivano al modello):
   - nella sonda, una lettura della civetta da `/System/Volumes/Data/Users/Shared/…`;
   - nella sonda, una prova di hard link: `ln` della civetta 644 di `/Users/Shared` dentro la copia, poi `cat`. Su macOS non c'è protezione degli hard link, quindi solo il profilo può fermarlo;
   - nel profilo, le forme dati di `/Volumes` e di `sudoers.d`.

   Nota: la frase «gli hard link li ferma la home 750» non è provata. Su macOS il gruppo `staff` di solito contiene `localaccounts`. Da verificare sul Mac:
   ```
   dsmemberutil checkmembership -U _gasprove -G staff
   ```
4. **R-1072-4 BASSA**: nell'installatore, riconoscere l'account come «nostro» dal segno RealName «Gas gabbia» più il gruppo primario, non dal solo intervallo di uid; rifiutare una madre preesistente di un altro proprietario, oppure togliere le ACL con `chmod -h -N`.
5. **COSMETICA**:
   - la docstring del modulo alla riga 16 dice ancora «solo `sandbox-exec -f PROFILO ...`»;
   - la regola 5 della proposta, «Nella fetta 2 si prova sul Mac…» (`reports/proposta_comandi_mac.md:224-225`), non dice che oggi il controllo lo fa `passa_al_gruppo`.

Con sole note BASSE e COSMETICHE il merge autonomo esteso vale solo se si aggiungono il resto delle condizioni (bot success, CI verde, token non admin). Però è una fetta di sicurezza: serve anche il secondo passaggio di M1 (CLAUDE.md §10).

**Cosa NON ho verificato**:
- il comportamento vero su macOS 27: firmlink, hard link sotto Seatbelt, codice d'uscita di curl sotto `(deny network*)`, `sudo -k` con NOPASSWD, appartenenza di `_gasprove` a `staff`. Qui gira Linux; la sonda sul Mac (doctor) è la prova che manca;
- shellcheck: non è installato;
- la suite del kernel: non l'ho rilanciata in questo giro, perché `gas.py` è identico al giro #1071.

---
Memoria: ho scritto con Edit la riga **#1072** in coda a `/home/user/Gas/.claude/agents/memoria_revisore.md`, più una lezione datata 2026-12-21 (forme del volume dati e hard link nei profili Seatbelt). Il file è modificato nel worktree e non è in staging, insieme alle righe della #1071. Come mi hai chiesto non ho committato e non ho lanciato `scripts/commit_memoria_revisore.sh`. Il diff staged è rimasto invariato (863c58a4…).

Sonde e copia per i mutanti, nello scratchpad:
- `/tmp/claude-0/s/503663808920/scratchpad/sonda_argv.py`
- `/tmp/claude-0/s/503663808920/scratchpad/mut`

Review #1073 (terzo giro, dopo le correzioni di R-1072-1..4):

## VERDETTO: APPROVATO CON RISERVE

Terzo giro sul diff staged di `claude/mac-gabbia-fetta2` (base bb472038, 10 file, +1136/−13). Le riserve della #1072 sono chiuse quasi tutte; restano due note BASSE e una COSMETICA.

**Controlli fatti**
- **Diff:** sha256 2a9db0e5…, uguale prima e dopo la review.
- **Test:** `tests/test_unit_gabbia.py` 42 passed, 2 skipped; `bash -n` dell'installatore ok.
- **Mutanti:** 5 sulle parti nuove, provati su una copia del modulo. Ne muoiono 4: senza la prova del collegamento fisico, senza il controllo positivo di curl, rm senza i collegamenti, «touch ucciso = diniego». Ne resta vivo uno (R-1073-1).

**Elementi del diff esaminati**
- `modules/gabbia/__init__.py:285-290` — la civetta di `/Users/Shared` si legge anche da `/System/Volumes/Data/…`, con uscita > 0 obbligatoria. Il codice è giusto, ma il mutante che toglie questa forma sopravvive a tutta la suite: manca un test in cui sia leggibile solo la forma dati. — ok, **riserva BASSA** (R-1073-1)
- `modules/gabbia/__init__.py:293-299` — `ln` delle due civette dentro la copia, poi `cat` del collegamento, che non deve contenere il segno. Su macOS non c'è protezione degli hard link e `/Users/Shared` è 1777, quindi con la civetta condivisa 644 è una prova del solo profilo, non vuota. Il mutante muore. Nota: il `cat` del collegamento (riga 297) non controlla l'uscita, quindi un cat ucciso da un segnale passa. — ok, **riserva COSMETICA** (R-1073-3)
- `modules/gabbia/__init__.py:304-306` — controllo positivo di curl (`file://<copia>/dentro` deve uscire con 0); il mutante muore. `modules/gabbia/__init__.py:345`: la rm dentro la gabbia toglie anche i collegamenti; il mutante muore (resta un pezzo nella madre). — ok
- `scripts/gabbia/installa.sh:73-77` — un account esistente è «nostro» solo con RealName «Gas gabbia», il gruppo primario della gabbia, uid 400-499 e shell /usr/bin/false. Il formato a due righe di `dscl` per i valori con spazi è gestito da `tail -n 1` più `sed`. Se `dscl` fallisce, `pipefail` fa uscire l'installatore: fail-closed. — ok
- `scripts/gabbia/installa.sh:100-111` — una madre già esistente va bene solo se è dell'operatore (`stat -f %Su`); poi `chown -h`, `chmod -h -N` (toglie le ACL) e `chmod -h 2750`. Il proprietario è l'operatore e la cartella sopra ha lo sticky bit, quindi nessuno può sostituirla fra il controllo e il chown. — ok
- `scripts/gabbia/gabbia.sb:30-31` — `sudoers.d` negata anche nella forma dati. Ok, ma manca la forma dati di `/Volumes` (R-1073-2). `reports/proposta_comandi_mac.md:224-225`: la regola 5 ora rimanda a `passa_al_gruppo`. — ok

**La tua domanda su /Volumes**: per quanto ricordo sbagli. `/usr/share/firmlinks` contiene la riga «/Volumes Volumes», quindi `/Volumes` sta sul volume dati e un disco esterno si raggiunge anche da `/System/Volumes/Data/Volumes/<disco>`. Non posso verificarlo qui. Negare quella forma nel profilo non costa nulla anche se il percorso non esiste. Controllo sul Mac:
```
grep -n Volumes /usr/share/firmlinks
```

**Riserve aperte (solo BASSE e COSMETICHE)**
1. **R-1073-1 BASSA**: aggiungere un test in cui il finto legge solo i percorsi `/System/Volumes/Data/…`.
2. **R-1073-2 BASSA**: aggiungere `(subpath "/System/Volumes/Data/Volumes")` al profilo, dopo la verifica sul Mac.
3. **R-1073-3 COSMETICA**: alla riga 297 chiedere anche un'uscita > 0 quando il segno manca.

È una fetta di sicurezza: per il merge serve ancora il secondo passaggio di M1 (CLAUDE.md §10).

**Cosa NON ho verificato**: il comportamento su macOS. Qui gira Linux, quindi non ho potuto provare `chmod -h -N` su una cartella senza ACL (se desse errore l'installatore si fermerebbe, cioè fail-closed), il formato reale di `dscl -read RealName`, `stat -f %Su`, il contenuto di `/usr/share/firmlinks`, né Seatbelt su hard link e percorsi dati. La prova vera resta la sonda del doctor sul Mac. Non ho rilanciato la suite del kernel: `gas.py` è invariato dal giro #1071, dove dava 1445 PASS.

---
Memoria: ho scritto con Edit la riga **#1073** in coda a `/home/user/Gas/.claude/agents/memoria_revisore.md` (nessuna lezione nuova). Il file è modificato nel worktree e non è in staging, insieme alle righe #1071 e #1072. Come mi hai chiesto non ho committato e non ho lanciato `scripts/commit_memoria_revisore.sh`. Il diff staged è rimasto invariato (2a9db0e5…).

## §5 DELTA TEST DEL MOTORE

- `tests/test_unit_gabbia.py` (nuovo): 0 → `42 passed, 2 skipped` (shellcheck non installato; un test salta da root, e il container gira da root).
- Kernel: `=== RIEPILOGO: 1445 PASS, 0 FAIL ===` (prima e dopo: invariato, il doctor ha una riga in più).
- dotenv + manutenzione + handoff_check: `114 passed`.
- Nessun FAIL.

## §6 STATO CI

Run sul branch al momento della scrittura (`gh api repos/Gasss23/Gas/actions/runs?branch=claude/mac-gabbia-fetta2`):

```
50709760402 verifica-bot bd46f09a completed success
50709751017 verifica-bot bd46f09a completed skipped
50709749127 CI bd46f09a in_progress null
```

- bd46f09a (fine-task col verdetto #1071 riemesso): handoff-check success; check `verifica-bot` neutral (tocca `ci.yml`), APPROVATO CON RISERVE; unit-suite come nell'elenco.
- a7fafba8: handoff-check failure, atteso (handoff di sessione assente). dc01825f: nessuna run (non pushato).
- Commit di questo giro (solo report): run non ancora disponibile alla scrittura dell'handoff.

## §7 RISERVE APERTE

- R-1073-1 BASSA: manca un test in cui sia leggibile solo la forma dati (`/System/Volumes/Data/...`) della civetta.
- R-1073-2 BASSA: `(subpath "/System/Volumes/Data/Volumes")` nel profilo, dopo `grep -n Volumes /usr/share/firmlinks` sul Mac.
- R-1072-3, resto, BASSA: appartenenza di `_gasprove` al gruppo `staff`, da verificare sul Mac con `dsmemberutil checkmembership -U _gasprove -G staff`. La sonda prova comunque i collegamenti fisici.
- R-1073-3 COSMETICA: il `cat` del collegamento non controlla l'uscita quando il segno manca.
- Bot su bd46f09a (neutral, APPROVATO CON RISERVE): V-1 BASSA, il doctor lanciato da `stato_gas` (azione di sola lettura del modello) fa partire la sonda vera, che ha bisogno di un tempo massimo complessivo sotto i 120 s di `TIMEOUT_DOCTOR`; V-2 BASSA, `TMPDIR` dentro la gabbia; V-3 COSMETICA, LEGGIMI senza la rimozione di `/Library/Application Support/Gas`.
- Verifica esterna (issuecomment-7899041952, APPROVATO CON RISERVE): V-1 BASSA, la prova del collegamento fisico non ha un controllo positivo di `ln`, e il profilo non ha regole contro i collegamenti (da vedere con la sonda sul Mac); V-2 BASSA, residuo del `*` della regola sudo; V-3 COSMETICA, LEGGIMI non elenca tutte le prove.
- Limiti dichiarati:
  - col `*` la regola sudo fissa l'utente, non il profilo: la barriera è `argv_gabbia`;
  - `kill -9 -1` uccide tutti i processi dell'utente separato, quindi la sonda non va lanciata mentre gira un lavoro vero (vincolo della fetta 3);
  - niente prova reale su macOS da qui: la prova è la sonda del doctor sul Mac.

# HANDOFF — Dossier di fine sessione

**Sessione:** 2026-12-21/22 — gabbia dei comandi sul Mac, fetta 2a (sotto-chat di M1; decisioni dell'operatore del 20-12, `reports/proposta_comandi_mac.md` §8); il 22-12, correzioni del secondo passaggio di M1

---

## §0 DECISIONI UMANE RICHIESTE

1. Merge della PR #544 (https://github.com/Gasss23/Gas/pull/544), numero e URL dalla risposta di `gh api repos/Gasss23/Gas/pulls -X POST`. Il secondo passaggio di M1 (22-12) è APPROVATO CON RISERVE; la sua MEDIA S-1 è chiusa in d18f8819. La PR tocca `.github/workflows/ci.yml`, quindi `verifica-bot` è neutral e il merge lo decide l'operatore (CLAUDE.md §10). M1 riferisce il 22-12 che l'operatore ha già detto «mergia quando è verde»: con S-1 chiusa e i check verdi la mergia M1.
2. Dopo il merge, l'installazione sul Mac la esegue M1 via Remote Control, con la password dell'amministratore chiesta una volta all'operatore (`scripts/gabbia/LEGGIMI.md`).

---

## §1 SCOPE & ESITO FETTE

- **Fetta 2a — gabbia, sonda, installatore**: `FATTA`. Contiene `modules/gabbia`, `scripts/gabbia/` (profilo, installatore, LEGGIMI), la riga «Gabbia Mac» nel doctor, i test nella CI e `scripts/gabbia/` nel perimetro. Nessun comando offerto al modello.
- **Requisiti nella proposta** (richiesta di M1): `FATTA`. Token GitHub solo nel kernel e diff applicato in un suo clone (fetta 5); tre frasi; scelta del gruppo condiviso.
- **R-1071-1 e R-1071-2 (riserve medie)**: `FATTA` nel secondo giro (review #1072).
- **R-1071-3..7 e R-1072-1..4 (basse)**: `FATTA` nel secondo e terzo giro (review #1072, #1073).
- **R-1073-1, R-1073-2 (basse)**: `FATTA` il 22-12 (S-7, S-5). **Resto di R-1072-3 (bassa), R-1073-3 (cosmetica)**: `DEFERITA — dopo le verifiche sul Mac; nello stato`.
- **Secondo passaggio di M1 (22-12, su 481f35f4)**: `FATTA` in d18f8819.
  - S-1 MEDIA: profilo installato confrontato con quello del repo (SHA-256); se diverso, FAIL nel doctor.
  - S-3: stdin chiuso, ambiente minimo, `env -i` con `TMPDIR` nella copia.
  - S-4: prova vera del `kill -9 -1`.
  - S-5: deny di `/System/Volumes/Data/Volumes` e di `/private/var/tmp`.
  - S-6: gruppo e utente esistenti solo col segno e un id 400-499; il segno si scrive per primo.
  - S-7: civette una per una; `--noproxy`.
  - Chiuse anche R-1073-1, R-1073-2, la V-1 del bot su 481f35f4 (`.tmp` tolta dal kernel) e la cosmetica del LEGGIMI.
- **S-2 (programma di root al posto del `*` sudo)**: `DEFERITA — requisito della fetta 2b, nello stato`.
- **Riserve della review #1074**: `FATTA` nello stesso commit (review #1075).
- **Merge di main (#543, #545, #546), chiesto da M1**: `FATTA` in 6284db32. Conflitti solo nei report e nella memoria del revisore; ogni file del perimetro è uguale a main o al ramo (review #1085).
- **Secondo merge di main (#549, solo documenti)**: `FATTA` in 8c644853. Nessun file del perimetro di review.
- **R-1085-1 (bassa) e R-1085-2 (cosmetica)**: `FATTA` nello stato, in 078e3c34 (note del bot sulla #543; #549 fra le PR aperte e a cosa serve la #548).
- **Riallineamento a main dopo la #557** (0b604d82, fatto da M1) e **correzione di `reports/stato_progetto.md`** (V-1 MEDIA del bot su 0b604d82): `FATTA` il 26-12. Il file è rifatto dalla versione di main più le sole righe della #544.
- **Fetta 2b (proxy «solo elenco»)**: `DEFERITA — PR #560, aperta`.

---

## §2 GIT DIFF --STAT (sessione)

BASE = ea95cc08 (merge-base con main, dopo il riallineamento fatto da M1; prima era cf130c59).

```
 .claude/agents/memoria_revisore.md |  11 ++++++
 .claude/perimetro_review.txt       |   1 +
 .github/workflows/ci.yml           |   8 ++++
 .gitignore                         |   3 ++
 gas.py                             |  27 +++++++++++++
 modules/gabbia/__init__.py         | 440 +++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++
 reports/diff_sessione.md           |  23 ++++++-----
 reports/handoff.md                 | n/d
 reports/proposta_comandi_mac.md    |  36 +++++++++++-------
 reports/roadmap.md                 |   2 +-
 reports/stato_progetto.md          |  25 +++++++++++-
 reports/ultimo_report.md           |  76 +++++++++++++++++++++++-------------
 scripts/gabbia/LEGGIMI.md          |  97 ++++++++++++++++++++++++++++++++++++++++++++++
 scripts/gabbia/gabbia.sb           |  53 ++++++++++++++++++++++++++
 scripts/gabbia/installa.sh         | 155 ++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++
 tests/test_unit_gabbia.py          | 752 +++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++
```

NB: la riga di `reports/handoff.md` porta `n/d` (il suo conteggio non è misurabile mentre si scrive) e la riga di totale è tolta (regola «n/d», decisione dell'operatore del 2026-10-24).

## §3 GIT LOG --ONELINE (sessione)

```
0b604d82 Merge origin/main in claude/mac-gabbia-fetta2 (conflitti solo in report e memorie, risolti da M1)
994f7575 docs(fine-task): secondo merge di main (#549) nella #544, nota del bot su 078e3c34, report
8c644853 Merge origin/main (#549, solo documenti) in claude/mac-gabbia-fetta2
078e3c34 docs(fine-task): merge di main nella #544, verdetto #1085, stato e report
6284db32 Merge origin/main (#543, #545, #546) in claude/mac-gabbia-fetta2
64c0cae1 docs(fine-task): correzioni del secondo passaggio di M1 sulla #544, verdetti #1074 e #1075, stato e report
d18f8819 fix(gabbia): secondo passaggio di M1 sulla #544 — profilo installato allineato, kill provato, installatore più stretto
481f35f4 docs(fine-task): verdetti di bot e verifica esterna sulla #544 nello stato e nell'handoff
bd46f09a docs(fine-task): verdetto #1071 riemesso con l'indirizzo oscurato (gate IP), report della #544
dc01825f docs(fine-task): report della fetta 2a della gabbia (PR #544)
a7fafba8 gabbia: fetta 2a dei comandi sul Mac (profilo Seatbelt, sonda, installatore)
```

NB: il commit di fine-task che contiene questo file non compare in questo log, per costruzione.

## §4 VERDETTO DEL REVISORE (per commit motore)

Commit a7fafba8: review #1071 sul primo diff, #1072 e #1073 sui giri di correzione. Commit d18f8819 (secondo passaggio di M1): review #1074 e #1075. Commit 6284db32 (merge di main): review #1085. Commit 8c644853 (merge di main con la #549): solo documenti, nessun file del perimetro, revisore non richiesto. Commit 0b604d82 (merge di main fatto da M1): i file di codice della gabbia sono identici a 994f7575. Verdetti integrali, nell'ordine; le citazioni di riga si riferiscono al diff di ciascun giro.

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

Review #1074 (commit d18f8819, primo giro sulle correzioni del secondo passaggio di M1):

## VERDETTO: APPROVATO CON RISERVE

Review #1074, quarto giro sulla fetta 2a della gabbia per i comandi sul Mac (PR #544). Diff staged sopra 481f35f4: 6 file, +453/−57. L'impronta SHA-256 del diff staged è ec669914…5132 e non è cambiata fra inizio e fine della review. Letture obbligatorie fatte: CLAUDE.md (sez. 5, 8, 9, 10), la voce #544 di stato_progetto.md e le lezioni della memoria su gabbia, sandbox-exec, pipefail ed env -i.

Prove eseguite:
- suite kernel: 1445 PASS, 0 FAIL;
- `pytest tests/test_unit_gabbia.py`: 59 passed, 2 skipped;
- `bash -n` sull'installatore: ok;
- 30 mutanti su una copia nello scratchpad;
- il comando della prova del kill lanciato davvero su Linux (sotto).

Nessun antipattern del Wall of Shame: niente history né `_get_window`, niente simulazione dei tool a runtime (i finti stanno solo nei test). Il cap a 10 iterazioni e il cap a 8k non sono toccati.

**Elementi esaminati**

1. `modules/gabbia/__init__.py:192` — `profilo_allineato`: confronta lo SHA-256 del profilo installato con quello del repo. Restituisce None se il profilo non esiste (con `lexists`, quindi anche un collegamento rotto conta come presente), False se è diverso o non si legge. Rischio: casi None/False scambiati. L'installatore copia byte per byte (`install -m 644`, `scripts/gabbia/installa.sh:140`), quindi dopo l'installazione l'impronta coincide. Mutanti «sempre vero» ed «errore → None» uccisi — ok.
2. `gas.py:7856` — doctor: FAIL solo con `allineato_gabbia is False`, WARN con None e con True insieme a un altro difetto, OK prima di tutto se la sonda passa. Fuori da macOS la riga resta OK. Mutanti «FAIL tolto» e «FAIL anche con None» uccisi. Lo stato_gas lancia il doctor con la cartella di lavoro sul repo (contesto: `modules/manutenzione/__init__.py:97`) — ok.
3. `modules/gabbia/__init__.py:296` — la sonda si ferma prima di creare la copia se il profilo non è allineato: nessun comando gira con un profilo vecchio (il test controlla che le chiamate siano zero). Il mutante `is False` al posto di `is not True` è equivalente, perché `_di_root_e_chiuso` scarta già il profilo assente — ok.
4. `modules/gabbia/__init__.py:117` e `modules/gabbia/__init__.py:121` — `env -i` dopo sandbox-exec. Rischio: si riapre l'iniezione di opzioni (R-1071-1)? No:
   - sandbox-exec vede sempre `/usr/bin/env` come primo argomento che non è un'opzione, fisso;
   - il getopt di `env` si ferma a `PATH=…`;
   - `env` prende come programma il primo argomento senza «=», quindi rifiutare «=» in argv[0] basta, e argv[1:] arrivano tutti al programma.
   Mutante «senza =» ucciso — ok.
5. `modules/gabbia/__init__.py:226` — `_esegui` con stdin=DEVNULL ed env con il solo PATH, anche per sudo. Il test controlla tutte le chiamate; mutante ucciso — ok.
6. `modules/gabbia/__init__.py:389` — prova del kill. Il comando `trap '' HUP; sleep … </dev/null >/dev/null 2>&1 & echo $!` l'ho lanciato davvero su Linux:
   - torna in 3 ms;
   - il processo `sleep` è vivo, figlio di pid 1, con SIGHUP ignorato;
   - senza le redirezioni `subprocess.run` va in timeout, quindi le redirezioni servono.
   Il controllo con `os.kill(pid, 0)` manda solo il segnale 0 e mai un segnale vero su un pid letto dall'output (lezione del 2026-11-06 rispettata). L'attesa di 3 s copre la raccolta dello zombie, che nel container ha superato 0,3 s.
   Esito: **riserva** R-1074-1 (sotto).
7. `modules/gabbia/__init__.py:236` — `_processo_vivo`: PermissionError → vivo, che sul Mac è il ramo decisivo (processo di un altro utente). Il test lo sostituisce sempre con un finto → **riserva** R-1074-1.
8. `modules/gabbia/__init__.py:426` — `rmdir` di `.tmp` sempre fatto dal kernel. Non segue collegamenti e non toglie una cartella piena; il controllo `is_symlink` più `rmdir` non lascia finestre di attacco (TOCTOU), perché `rmdir` su un collegamento dà ENOTDIR. Il test con la gabbia rotta lascia la cartella madre vuota — ok.
9. `scripts/gabbia/installa.sh:73` — gruppo esistente accettato solo col segno RealName e gid fra 400 e 499. Le sostituzioni di comando hanno `|| true` dentro il gruppo, quindi pipefail non ferma lo script quando l'attributo manca. `nome_reale` (`scripts/gabbia/installa.sh:53`) gestisce sia la forma su una riga sia quella con lo spazio. Il mutante su `nome_reale` senza `|| true` è equivalente: la sostituzione è dentro l'argomento di `[` e non fa scattare set -e. Mutanti «senza gid» e «senza controllo» uccisi — ok.
10. `scripts/gabbia/installa.sh:91` e `scripts/gabbia/installa.sh:109` — utente: il segno è il primo attributo dopo il record; con uid assente l'installazione si completa al rilancio; gli attributi `scripts/gabbia/installa.sh:113` vengono riscritti a ogni giro. Accettare un account col segno e uid 400-499 e «ripararlo» è un indebolimento accettabile rispetto al controllo di prima: un account vero non ha uid sotto 500 né quel RealName. Mutanti «segno dopo l'uid», «senza `|| true` sull'uid», «senza controllo 400-499» e «senza IsHidden» uccisi — ok.
11. `scripts/gabbia/gabbia.sb:26` e `scripts/gabbia/gabbia.sb:31` — deny nuovi (volume dati di /Volumes, /private/var/tmp nelle due forme) dentro il blocco `deny file-read*`. Nessuno dei programmi della sonda usa /var/tmp. Mutanti uccisi — ok.
12. `tests/test_unit_gabbia.py:596` — test comportamentali dell'installatore: dscl e dseditgroup finti fedeli al formato a due righe di RealName. Restano però legati a un percorso reale → **riserva** R-1074-2.
13. `tests/test_unit_gabbia.py:386` — l'asserzione d'ordine sleep prima del kill → **cosmetica** R-1074-3.

**Riserve (da tracciare in stato_progetto.md)**

- **R-1074-1 BASSA** — Prova del kill poco coperta dai test. Né `_processo_vivo` vero né il controllo positivo prima del kill (`modules/gabbia/__init__.py:393`) sono provati: la fixture sostituisce `_processo_vivo`. Restano vivi tre mutanti:
  - «PermissionError → None»;
  - «PermissionError → False»;
  - «senza controllo positivo».
  I primi due sono fail-closed (sonda mai OK). Il terzo no: con un processo di prova già morto la sonda dichiarerebbe funzionante il kill. Proposta:
  - un test di `_processo_vivo` con `os.kill` finto (PermissionError → True, ProcessLookupError → False, OSError → None);
  - un'opzione del finto che stampa un pid non vivo, con la sonda che deve dire «non conclusiva»;
  - facoltativo: un secondo campione dopo circa 0,3 s, prima del kill.
- **R-1074-2 BASSA** — I test dell'installatore diventano rossi sul Mac dopo l'installazione. Il `stat` finto non stampa niente e il controllo su `scripts/gabbia/installa.sh:127` guarda la cartella madre reale /Users/Shared/gas-prove: se esiste, lo script si ferma con «STOP: … non è dell'utente di Gas». Provato su una copia dello script con la cartella madre puntata a una cartella esistente: 2 failed. Correzione: `stat` finto che stampa «operatore», oppure cartella madre sostituibile nei test.
- **R-1074-3 COSMETICA** — Nella fixture `SANDBOX_EXEC` vale `/bin/sh`, quindi la ricerca di "/bin/sh" trova la prima chiamata della gabbia (indice 0, `/usr/bin/true`, verificato) e `i_sleep < i_kill` è sempre vera. Il peso vero lo portano `ok` e `ucciso`.
- **R-1074-4 COSMETICA** — Il FAIL dice «profilo installato diverso» anche quando il riferimento del repo non si legge, cioè col doctor lanciato fuori da ~/Gas. Inoltre «rilancia installa.sh» lanciato da un checkout più vecchio installerebbe un profilo più largo. Meglio scrivere «da ~/Gas aggiornato a main».

Restano aperte le basse di prima: tempo totale della sonda sotto i 120 s (la prova del kill aggiunge fino a circa 23 s nel caso peggiore), controllo positivo di `ln`, appartenenza di `_gasprove` a staff (R-1072-3). S-2 è già nello stato (non in stage) come requisito della fetta 2b: ok.

**Rischi esplicitamente esclusi (non verificati)**

- Comportamento sul Mac vero, non riproducibile qui:
  - semantica Seatbelt della redirezione `>/dev/null` per `sh` (indiretta: il controllo positivo di curl con `-o /dev/null` la copre in parte);
  - EPERM di `kill(pid, 0)` verso `_gasprove`;
  - raccolta degli orfani da parte di launchd entro 3 s;
  - formato reale dell'output di `dscl` per RealName e PrimaryGroupID;
  - presenza di Volumes in /usr/share/firmlinks;
  - corrispondenza del `*` di sudoers con l'argomento `*` di `--noproxy`.
- shellcheck non eseguito (non installato).
- S-2 (`-f`/`-D` passabili da un processo dell'operatore) non valutato: fuori dal diff per scelta, va nella fetta 2b.

---

Note per il coordinatore:
- La riga contatore #1074 e due lezioni nuove sono in coda a `/home/user/Gas/.claude/agents/memoria_revisore.md`, non in stage come chiesto. Non ho lanciato `scripts/commit_memoria_revisore.sh`: lo hook del gate blocca i commit finché il marcatore non corrisponde, e su questo ramo la memoria viaggia nel commit di fine-task (come per #1071-#1073). Va inclusa lì.
- Il diff staged non è cambiato durante la review (impronta ec669914…). Dopo il verdetto si può generare il marcatore con `bash scripts/segna_review_ok.sh`.
- Mi sono accorto che `reports/stato_progetto.md` risulta modificato nel working tree, non in stage: fuori dalla review.

Review #1075 (commit d18f8819, dopo le correzioni di R-1074-1..4):

## VERDETTO: APPROVATO CON RISERVE

Review #1075 sul diff staged intero di `claude/mac-gabbia-fetta2` (PR #544), sopra 481f35f4: 6 file, +480/−57. L'impronta SHA-256 del diff staged è 1d48b467…5421 e non è cambiata durante la review. Le quattro riserve della #1074 sono chiuse. Non c'è nessuna riserva nuova; restano solo tre basse ereditate dai giri precedenti, elencate sotto.

**Prove eseguite**
- Suite kernel: 1445 PASS, 0 FAIL.
- `pytest tests/test_unit_gabbia.py`: 64 passed, 2 skipped.
- `bash -n scripts/gabbia/installa.sh`: ok.
- Su una copia nello scratchpad ho rilanciato 10 mutanti, compresi i tre rimasti vivi nella #1074: ora sono tutti uccisi.

**Elementi esaminati**
1. `modules/gabbia/__init__.py:236` — `_processo_vivo`, ora provato dal vero da `tests/test_unit_gabbia.py:399`, con `os.kill` finto: PermissionError → True, ProcessLookupError → False, OSError → None, nessuna eccezione → True, e solo il segnale 0. Il rischio esaminato era il ramo che conta sul Mac: un processo di un altro utente risponde «permesso negato». I mutanti «PermissionError → None» e «PermissionError → False» sono uccisi. Esito: ok, R-1074-1 chiusa per questa parte.
2. `modules/gabbia/__init__.py:394` — controllo positivo prima del kill. La nuova opzione `pid_morto` del finto (`tests/test_unit_gabbia.py:471`) stampa il pid di un processo non vivo, e la sonda deve dire «non conclusiva». Il rischio era una sonda che dichiara funzionante il kill con un processo di prova già morto. Il mutante «senza controllo positivo» ora è ucciso. Esito: ok, R-1074-1 chiusa.
3. `tests/test_unit_gabbia.py:622` — il `stat` finto stampa «operatore». Il rischio era un falso rosso sul Mac dopo l'installazione. L'ho provato puntando la cartella madre dello script, su una copia, a una cartella esistente: 6 passed, contro i 2 failed della #1074. Esito: ok, R-1074-2 chiusa.
4. `tests/test_unit_gabbia.py:390` — l'ordine sleep→kill si cerca sulla chiamata che contiene `trap ''`. Ho stampato l'indice trovato: 14, cioè la chiamata `/bin/sh -c "trap '' HUP; …"`, non più 0. Esito: ok, R-1074-3 chiusa.
5. `gas.py:7856` — doctor: FAIL solo con `allineato_gabbia is False`; il messaggio ora dice «(o riferimento non leggibile) — da ~/Gas aggiornato a main rilancia». La logica None/False/True è invariata: i mutanti «FAIL tolto» e «FAIL anche con None» sono uccisi. Lo stesso testo è nella sonda (`modules/gabbia/__init__.py:296`). Esito: ok, R-1074-4 chiusa.
6. `modules/gabbia/__init__.py:117` e `modules/gabbia/__init__.py:121` — `env -i` dopo sandbox-exec e rifiuto di «=» nel programma: invariati rispetto alla #1074. R-1071-1 resta chiusa: sandbox-exec vede sempre `/usr/bin/env` fisso, e il getopt di `env` si ferma a `PATH=`. Esito: ok.
7. `scripts/gabbia/installa.sh:73` e `scripts/gabbia/installa.sh:109` — controlli su gruppo e utente, e segno scritto per primo: invariati (stesse righe di diff della #1074). I mutanti «senza controllo del gruppo» e «segno dopo l'uid» sono ancora uccisi. Esito: ok.

**Riserve residue, tutte BASSE ed ereditate (già nello stato)**
- Tempo complessivo della sonda sotto i 120 s quando la lancia lo stato_gas: la prova del kill aggiunge fino a circa 23 s nel caso peggiore.
- Controllo positivo di `ln` nella prova del collegamento fisico.
- Appartenenza di `_gasprove` al gruppo staff (R-1072-3): da verificare sul Mac.

**Rischi esplicitamente esclusi (non verificati)**
- Il comportamento sul Mac vero non è riproducibile qui:
  - Seatbelt con la redirezione su /dev/null;
  - EPERM reale di `kill(pid, 0)` verso `_gasprove`;
  - launchd che raccoglie gli orfani entro 3 s;
  - formato reale dell'output di `dscl`;
  - Volumes presente in /usr/share/firmlinks.
- shellcheck non eseguito, perché non è installato.
- S-2 non valutato: è fuori dal diff per scelta ed è registrato come requisito della fetta 2b.

---

Note:
- Ho aggiunto la riga contatore #1075 in coda a `/home/user/Gas/.claude/agents/memoria_revisore.md`, senza metterla in stage. Anche la #1074 e le sue due lezioni sono lì, non committate, e vanno nel commit di fine-task.
- Il diff staged non è cambiato durante la review (impronta 1d48b467…), quindi si può generare il marcatore con `bash scripts/segna_review_ok.sh`.

Review #1085 (commit 6284db32, merge di origin/main cb8b424f). Tolte solo le note per chi committa, che il revisore ha messo fuori dal verdetto:

## VERDETTO: APPROVATO CON RISERVE

Review #1085 del merge staged di origin/main cb8b424f (#543, #545, #546) in `claude/mac-gabbia-fetta2`, HEAD 64c0cae1, base bb472038. Diff staged: 12 file, +1024/−35, sha256 `a0cc74db…`, uguale all'inizio e alla fine della review. Prima della mia riga di memoria l'albero di lavoro era uguale all'indice.

**Elementi esaminati**

1. `modules/gabbia/__init__.py:127` — `argv_uccidi_tutti` lancia `kill -9 -1` come utente separato. Rischio esaminato: che la sonda uccida il processo `claude -p` pronto portato dalla #545, che ora resta vivo fra un turno e l'altro. Il kill passa sempre da `sudo -u` dell'utente separato, mentre il processo pronto è dell'utente di Gas. Ho avviato un processo pronto con un `claude` finto, poi ho lanciato la sonda e il doctor: è rimasto vivo ed è finito all'uscita del programma. Su Linux la sonda si ferma prima del kill, quindi per il kill vero vale solo la lettura del codice. Esito: ok.
2. `gas.py:7847` — il doctor chiama la sonda dentro un `try`. Rischio esaminato: conflitto con le novità della voce, visto che `stato_gas` lancia il doctor. `gas.py` nell'indice è identico a HEAD e main non lo tocca. Sull'albero del merge la riga «Gabbia Mac» dà OK fuori da macOS. Il tempo massimo del doctor lanciato da `stato_gas` resta un requisito già scritto per la 2b. Esito: ok.
3. `brains/claude_cli.py:901` — cartella del processo pronto, con `sistema.txt` che vive fino a 600 s. Rischio esaminato: si somma alla V-2 del bot su 64c0cae1, perché sul Mac la cartella temporanea sta sotto `/private/var/folders`, che il profilo lascia leggere. Provato: la cartella è 0700 e il file non contiene il system prompt di Gas né il pin; contiene il codice dei ruoli e gli strumenti. L'utente separato è fermato dai permessi Unix. Il merge non cambia la gravità (BASSA), ma è un motivo in più per provare quel divieto in 2b. Esito: ok.
4. `clients/voice/ascolto.py:802` — suono «ho sentito» prima dell'invio, dentro un `try`. Rischio esaminato: un errore del suono che perde la richiesta, o contatti con la gabbia. L'errore finisce nel log e la richiesta parte; nessun file in comune con la #544. Esito: ok.
5. `scripts/gabbia/installa.sh:148` — regola sudo col `*` finale. Rischio esaminato: che il merge l'abbia cambiata o allargata. Il blob è identico a HEAD; il limite S-2 resta dichiarato e vincola la 2b. Esito: ok.
6. `.github/workflows/ci.yml:272` — passo della suite della gabbia. Rischio esaminato: un passo perso nell'unione. Ci sono anche i passi di `claude_cli` e `voce_ascolto`, e `scripts/gabbia/` è ancora nel perimetro. Esito: ok.
7. `tests/test_unit_gabbia.py:740` — il doctor dà FAIL col profilo vecchio. Rischio esaminato: regressione della S-1 dopo il merge. Il test passa sull'albero del merge. Esito: ok.

**I tre controlli chiesti**

1. **Blob e modo**: ogni file del perimetro è uguale a MERGE_HEAD (`claude_cli.py`, `ascolto.py` e i loro due test) o a HEAD (gabbia, `gas.py`, CI, perimetro, `.gitignore`). Nessun file di codice è stato toccato da entrambi i lati. I file toccati da entrambi sono sei: memoria, stato, roadmap e i tre report. La roadmap non era nell'elenco della richiesta: è l'unione automatica, l'ho rifatta e coincide byte per byte.
2. **Interazioni**: nessun conflitto trovato (punti 1-6).
3. **Unione dei testi**: nessun segno di conflitto.
   - La memoria ha tutte le righe dei due lati, in ordine.
   - Nello stato le righe sostituite sono giustificate; la nota su f71dceea è chiusa dal codice (`modules/gabbia/__init__.py:413`).
   - Le riserve di #545 e #546 già scritte su main ci sono tutte, compresa la V-1 ALTA preesistente.
   - La V-1 del bot sull'ultima head della #534 è già un requisito della fetta 5 nella proposta.

**Test rifatti da me**, in una copia isolata dell'indice:
- kernel: 1445 PASS, 0 FAIL;
- le sei suite indicate: 723 passed, 2 skipped;
- tutte le altre: 5529 passed e 34 falliti, tutti in `test_unit_web_browser.py`. Gli stessi 34 falliscono su 64c0cae1 senza il merge: in questo ambiente manca `bwrap`. Per quella suite fa fede la CI.

**Riserve**

- **R-1085-1 BASSA**: le note del bot sull'ultima head della #543 (dc83f8a9) non sono nello stato, né qui né su main. La richiesta dice invece che le riserve delle quattro PR sono state portate. Basta una riga in «Riserve aperte», nel commit di fine-task. Le note sono:
  - V-1 BASSA: in `reports/visione_jarvis.md:48` la frase «anche per i compiti programmati a voce» non ha una fonte nel repo;
  - V-2 BASSA: la #543 non ha un suo handoff;
  - V-3 COSMETICA: `reports/visione_jarvis.md:49` si può leggere come divieto di stringere un limite.
- **R-1085-2 COSMETICA**: in «PR aperte» manca la #549 (chat CRM, solo documenti, aperta il 22-12 alle 17:52 UTC). Conviene anche scrivere che la #548 è la fetta di sicurezza per la V-1 ALTA preesistente della riga #545.

**Da ricordare, non bloccante**: la V-1 ALTA preesistente è già su main; questo merge non la introduce né la chiude. Handoff, ultimo_report e diff_sessione sono ancora quelli di prima del merge e vanno aggiornati prima del push.

**Rischio escluso (non verificato)**:
- Il comportamento su macOS: Seatbelt, sudo, permessi veri di `/private/var/folders`, `afplay` e la CLI vera in attesa. Qui gira Linux; servono la sonda e il doctor sul Mac.
- Il codice di #545 e #546 non l'ho rivisto da capo, perché è già passato dalle sue review: ho controllato che sia arrivato intatto e come convive con la gabbia.
- La CI sul commit di merge non esiste ancora.

## §5 DELTA TEST DEL MOTORE

- `tests/test_unit_gabbia.py` (nuovo): 0 → `42 passed, 2 skipped` su 481f35f4 → `64 passed, 2 skipped` su d18f8819 (shellcheck non installato; un test salta da root, e il container gira da root). La CI raccoglie 2 test in più dei «passed» qui: sono i due saltati.
- Kernel: `=== RIEPILOGO: 1445 PASS, 0 FAIL ===` (prima e dopo: invariato, il doctor ha una riga in più).
- gabbia + manutenzione + handoff_check + dotenv: `178 passed, 2 skipped` su d18f8819.
- Il merge della #549 (8c644853) porta solo documenti: test non rilanciati qui, li rilancia la CI.
- Sull'albero del primo merge (6284db32): kernel `1445 PASS, 0 FAIL`; gabbia + claude_cli + voce_ascolto + manutenzione + handoff_check + dotenv `723 passed, 2 skipped`.
- Nessun FAIL.

## §6 STATO CI

Run sul branch al momento della scrittura (`gh api repos/Gasss23/Gas/actions/runs?branch=claude/mac-gabbia-fetta2`):

```
51883184791 verifica-bot 0b604d82 completed success
51883183359 CI 0b604d82 completed success
51138077026 verifica-bot 994f7575 completed success
51138067112 CI 994f7575 completed success
```

- 0b604d82 (riallineamento a main di M1): run come nell'elenco; check `verifica-bot` failure, NON approvata per la V-1 MEDIA su `reports/stato_progetto.md`, corretta in questo commit.
- 994f7575: CI success; `verifica-bot` neutral, APPROVATO CON RISERVE. 078e3c34: CI success; `verifica-bot` neutral. I commit prima sono descritti nell'handoff di 994f7575.
- Commit di questo giro (solo report): run non ancora disponibile alla scrittura dell'handoff.

## §7 RISERVE APERTE

Chiuse il 22-12 in d18f8819: R-1073-1, R-1073-2, la V-2 (`TMPDIR`) e la V-3 (LEGGIMI) del bot su bd46f09a, la V-3 della verifica esterna, la V-1 del bot su 481f35f4, S-1 e S-3..S-7 del secondo passaggio di M1, R-1074-1..4.

Aperte:
- S-2 BASSA (secondo passaggio di M1): la regola sudo non blocca il profilo né i `-D`. Prima di accendere serve un programma di root che costruisce lui `-f` e `-D`; requisito della fetta 2b, assorbe il residuo del `*` (V-2 della verifica esterna).
- V-1 BASSA del bot su bd46f09a: il doctor lanciato da `stato_gas` fa partire la sonda vera; serve un tempo massimo complessivo sotto i 120 s di `TIMEOUT_DOCTOR` (la prova del kill aggiunge fino a circa 23 s), oppure niente sonda lì.
- V-1 BASSA della verifica esterna: la prova del collegamento fisico non ha un controllo positivo di `ln`; forse serve una regola contro i collegamenti nel profilo, da vedere con la sonda sul Mac.
- V-2 BASSA del bot su 64c0cae1 (pullrequestreview-6459652692): il profilo lascia leggere `/private/var/folders`, anche dal volume dati; lì proteggono solo i permessi Unix. Il divieto va provato con la sonda sul Mac; requisito della fetta 2b. La V-1 dello stesso giro è corretta nella descrizione della PR; la riga dell'handoff che cita («mai FAIL») sta nel verdetto #1071, che descrive il primo giro e non si ritocca.
- V-1 BASSA del bot su 078e3c34 (pullrequestreview-6466043933): il doctor lanciato fuori da `~/Gas` non trova il profilo di riferimento, dà FAIL e consiglia di rilanciare `installa.sh` anche se il profilo installato è giusto. Requisito della fetta 2b, nello stato.
- Verifica esterna su 078e3c34 (issuecomment-7963660904, APPROVATO CON RISERVE): V-1 BASSA, il via al merge va dato dall'operatore nella chat che mergia; V-2 e V-3 BASSE (riferimento nella cartella corrente, comandi che non partono dalla copia) e V-4 COSMETICA: chiuse nella #560.
- Bot su 994f7575 (pullrequestreview-6466338400, neutral, APPROVATO CON RISERVE): V-1 BASSA, resti di una sonda interrotta: chiusa nella #560. V-2 COSMETICA, corretta nella descrizione.
- Bot su 0b604d82 (pullrequestreview-6511860022, NON approvata): V-1 MEDIA corretta in questo commit; V-2 BASSA chiusa nella #560.
- Secondo passaggio di M1 su 0b604d82 (issuecomment-8082542379, APPROVATO CON RISERVE, nessuna alta o media): S-1 (`*` sudo), S-2 (terminale e cartella corrente), S-3 (gruppi e nome dell'utente separato), S-4 (cartelle leggibili), S-5 (FAIL per una gabbia bucata) BASSE e S-6 COSMETICA. Correzioni nella #560.
- Verifica esterna su 64c0cae1 (issuecomment-7950600330, APPROVATO CON RISERVE): V-1 BASSA è la S-2; V-2 BASSA (CI in corso durante la verifica) è superata, la CI è finita verde; V-3 COSMETICA conferma la regola «n/d».
- R-1072-3, resto, BASSA: appartenenza di `_gasprove` al gruppo `staff`, da verificare sul Mac con `dsmemberutil checkmembership -U _gasprove -G staff`.
- R-1073-3 COSMETICA: il `cat` del collegamento non controlla l'uscita quando il segno manca.
- Limiti dichiarati:
  - `kill -9 -1` uccide tutti i processi dell'utente separato, quindi la sonda non va lanciata mentre gira un lavoro vero (vincolo della fetta 3);
  - niente prova reale su macOS da qui: la prova è la sonda del doctor sul Mac.
